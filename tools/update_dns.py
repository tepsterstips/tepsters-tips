#!/usr/bin/env python3
"""Send the domain records typed into Pages CMS (Settings > Domain records) to Porkbun.

.github/workflows/update-dns.yml runs this whenever _data/dns.yml changes. The
workflow turns that file into JSON first (with Ruby, the same YAML reader the
site uses) and passes the JSON file's path:

    python3 tools/update_dns.py dns.json

Safety rules, so a typo can't take the website or email down:
  * Nothing is sent unless "Send these records to Porkbun" is on.
  * "Test run only" (on until switched off) asks Porkbun to check each change
    without making it (the API's dryRun).
  * Nothing is ever deleted. A TXT, MX, A or AAAA record is added next to the
    ones already there and an existing one is never changed; a CNAME is the
    one kind that is updated in place, because a name can have only one.
  * The records that keep the website working (A, AAAA, ALIAS and CNAME on the
    domain itself and on www) are refused, as are NS and SOA.
  * Every record is checked before anything is sent; one problem stops the run.

The API keys come from the repository secrets PORKBUN_API_KEY and
PORKBUN_SECRET_API_KEY and are never printed. The result is written to
_data/dns_status.yml (shown in the editor) and to the run's summary.
"""
import datetime
import ipaddress
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
STATUS = os.path.join(ROOT, "_data", "dns_status.yml")
API = "https://api.porkbun.com/api/json/v3"
TYPES = ("TXT", "MX", "CNAME", "A", "AAAA")
PROTECTED_NAMES = ("", "www")
PROTECTED_TYPES = ("A", "AAAA", "CNAME", "ALIAS")
LABEL = re.compile(r"^[a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?$")
DOMAIN = re.compile(r"^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")
HOST = re.compile(r"^([a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?\.)+[a-z]{2,63}\.?$")

lines = []


def say(text):
    print(text)
    lines.append(text)


def api_base():
    base = os.environ.get("PORKBUN_API_BASE", "")
    # Only a local test server may stand in for Porkbun.
    return base.rstrip("/") if base.startswith("http://127.0.0.1:") else API


def call(path, body, keys):
    data = json.dumps(dict(body, apikey=keys[0], secretapikey=keys[1])).encode()
    for attempt in (1, 2):
        req = urllib.request.Request(api_base() + path, data=data, method="POST",
                                     headers={"Content-Type": "application/json",
                                              "User-Agent": "tepsters-tips-site-updater"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read() or b"{}")
        except urllib.error.HTTPError as err:
            if err.code == 429 and attempt == 1:
                wait = min(int(err.headers.get("Retry-After", "5") or 5), 30)
                time.sleep(wait)
                continue
            try:
                return json.loads(err.read() or b"{}")
            except ValueError:
                return {"status": "ERROR", "message": f"HTTP {err.code}"}
        except (urllib.error.URLError, TimeoutError, ValueError) as err:
            return {"status": "ERROR", "message": f"Could not reach Porkbun: {err}"}
    return {"status": "ERROR", "message": "Porkbun asked to slow down twice."}


def clean_name(raw, domain):
    name = str(raw if raw is not None else "").strip().lower().rstrip(".")
    if name in ("@", domain):
        return ""
    if name.endswith("." + domain):
        name = name[: -len(domain) - 1]
    return name


def check(records, domain):
    """Turn the editor's records into clean ones, or list what's wrong."""
    wanted, problems = [], []
    for n, rec in enumerate(records or [], 1):
        if not isinstance(rec, dict) or rec.get("hide") is True:
            continue
        rtype = str(rec.get("type") or "").strip().upper()
        name = clean_name(rec.get("name"), domain)
        content = str(rec.get("content") if rec.get("content") is not None else "").strip()
        where = f"Record {n} ({rtype or 'no type'} {name or domain})"
        if rtype not in TYPES:
            problems.append(f"{where}: the type must be one of {', '.join(TYPES)}.")
            continue
        if name in PROTECTED_NAMES and rtype in PROTECTED_TYPES:
            problems.append(f"{where}: this record keeps the website working, so it can only be changed at Porkbun.")
            continue
        if name and not all(LABEL.match(part) for part in name.split(".")):
            problems.append(f"{where}: the host may use only letters, numbers, - and _ (or be empty for the domain itself).")
            continue
        if not content or "\n" in content:
            problems.append(f"{where}: the value is empty or has more than one line.")
            continue
        if rtype == "A":
            try:
                ipaddress.IPv4Address(content)
            except ValueError:
                problems.append(f"{where}: an A record's value must be an address like 192.0.2.10.")
                continue
        if rtype == "AAAA":
            try:
                ipaddress.IPv6Address(content)
            except ValueError:
                problems.append(f"{where}: an AAAA record's value must be an address like 2001:db8::10.")
                continue
        if rtype in ("CNAME", "MX"):
            content = content.lower().rstrip(".")
            if not HOST.match(content):
                problems.append(f"{where}: the value must be a name like mail.example.com.")
                continue
        if rtype == "TXT" and len(content) > 2000:
            problems.append(f"{where}: the value is too long.")
            continue
        try:
            ttl = int(rec.get("ttl") or 600)
        except (TypeError, ValueError):
            ttl = -1
        if ttl < 600 or ttl > 86400:
            problems.append(f"{where}: the time to live must be between 600 and 86400 seconds.")
            continue
        prio = None
        if rtype == "MX":
            try:
                prio = int(rec.get("priority"))
            except (TypeError, ValueError):
                prio = -1
            if prio < 0 or prio > 65535:
                problems.append(f"{where}: an MX record needs a priority (a number, usually 10).")
                continue
        wanted.append({"type": rtype, "name": name, "content": content, "ttl": ttl, "prio": prio})
    return wanted, problems


def same_content(rtype, a, b):
    a, b = str(a).strip(), str(b).strip()
    if rtype in ("CNAME", "MX"):
        return a.lower().rstrip(".") == b.lower().rstrip(".")
    if rtype == "TXT":
        return a.strip('"') == b.strip('"')
    return a == b


def write_status(test_only, ok, head=None):
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    if head is None:
        head = "Test run" if test_only else "Sent to Porkbun"
        head += ": all done" if ok else ": something needs a look (see the details)"
    body = "\n".join(lines) or "(nothing to report)"
    with open(STATUS, "w", encoding="utf-8") as fh:
        fh.write("# Filled in by the site after each run of Domain records. Changes here do nothing.\n")
        fh.write(f"checked: {json.dumps(now, ensure_ascii=False)}\n")
        fh.write(f"result: {json.dumps(head, ensure_ascii=False)}\n")
        fh.write("details: |-\n")
        for line in body.splitlines():
            fh.write(f"  {line}\n")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(f"## Domain records: {head}\n\n")
            fh.write("\n".join(f"- {line}" for line in lines) + "\n")


def main(path):
    with open(path, encoding="utf-8") as fh:
        conf = json.load(fh) or {}
    if conf.get("enabled") is not True:
        say('"Send these records to Porkbun" is off, so nothing was sent. Turn it on and save to send them.')
        write_status(True, True, head="Off: nothing sent")
        return 0
    test_only = conf.get("test_only") is not False
    domain = str(conf.get("domain") or "").strip().lower().rstrip(".")
    if not DOMAIN.match(domain):
        say(f"The domain {domain!r} doesn't look like a domain name (e.g. example.com).")
        write_status(test_only, False)
        return 1
    keys = (os.environ.get("PORKBUN_API_KEY", ""), os.environ.get("PORKBUN_SECRET_API_KEY", ""))
    if not all(keys):
        say("Not set up yet: add the repository secrets PORKBUN_API_KEY and PORKBUN_SECRET_API_KEY (setup checklist, step 16).")
        write_status(test_only, False)
        return 1
    wanted, problems = check(conf.get("records"), domain)
    if problems:
        for p in problems:
            say(p)
        say("Nothing was sent: fix the records above and save again.")
        write_status(test_only, False)
        return 1
    if not wanted:
        say("There are no records to send.")
        write_status(test_only, True)
        return 0

    found = call(f"/dns/retrieve/{domain}", {}, keys)
    if found.get("status") != "SUCCESS":
        say(f"Porkbun said: {found.get('message') or found.get('code') or 'no answer'}. "
            "Check that API access is on for this domain at Porkbun and that the keys are right.")
        write_status(test_only, False)
        return 1
    existing = found.get("records") or []
    ok = True
    for rec in wanted:
        full = f"{rec['name']}.{domain}" if rec["name"] else domain
        label = f"{rec['type']} {full} → {rec['content']}"
        same = [r for r in existing if str(r.get("type", "")).upper() == rec["type"]
                and str(r.get("name", "")).lower().rstrip(".") == full]
        if any(same_content(rec["type"], r.get("content", ""), rec["content"])
               and (rec["prio"] is None or str(r.get("prio", "")) == str(rec["prio"])) for r in same):
            say(f"Already there: {label}")
            continue
        body = {"content": rec["content"], "ttl": str(rec["ttl"])}
        if rec["prio"] is not None:
            body["prio"] = str(rec["prio"])
        if test_only:
            body["dryRun"] = True
        if rec["type"] == "CNAME" and same:
            path = f"/dns/editByNameType/{domain}/CNAME/{urllib.parse.quote(rec['name'], safe='')}"
            verb = "Would change" if test_only else "Changed"
        else:
            body.update({"name": rec["name"], "type": rec["type"]})
            path = f"/dns/create/{domain}"
            verb = "Would add" if test_only else "Added"
        answer = call(path, body, keys)
        if answer.get("status") == "SUCCESS":
            say(f"{verb}: {label}")
            for warning in answer.get("warnings") or []:
                say(f"  Porkbun's note: {warning}")
        else:
            ok = False
            say(f"Could not send {label}: {answer.get('message') or answer.get('code') or 'no answer'}")
        time.sleep(0.3)
    if test_only:
        say("This was a test run: nothing changed. Turn off \"Test run only\" and save to make the changes.")
    write_status(test_only, ok)
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
