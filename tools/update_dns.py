#!/usr/bin/env python3
"""Send the domain records typed into Pages CMS (Settings > Domain records) to Porkbun.

.github/workflows/update-dns.yml runs this whenever _data/dns.yml changes. The
workflow turns that file into JSON first (with Ruby, the same YAML reader the
site uses) and passes the JSON file's path:

    python3 tools/update_dns.py dns.json

Safety rules, so a typo can't take the website or email down:
  * Nothing is sent unless "Send these records to Porkbun" is on.
  * "Test run only" (on until switched off) reads the domain's records from
    Porkbun and lists what would be added, without sending any change.
  * Records are only ever added. Nothing at Porkbun is deleted or changed.
  * A record that would clash with one already there is refused, with the
    reason: a CNAME on a host that already has records, a second SPF record
    (v=spf1) or a second DMARC record (v=DMARC1) on the same host. An MX next
    to existing ones is added with a note, since email can then be split.
  * The records that keep the website working (A, AAAA, ALIAS and CNAME on the
    domain itself and on www) are refused, as are NS and SOA.
  * Every record is checked, against the rules and against what is already at
    Porkbun, before anything is sent; one problem stops the run.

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
                try:
                    wait = min(max(int(err.headers.get("Retry-After") or 5), 1), 30)
                except ValueError:  # an HTTP date instead of seconds
                    wait = 5
                time.sleep(wait)
                continue
            try:
                return json.loads(err.read() or b"{}")
            except ValueError:
                return {"status": "ERROR", "message": f"HTTP {err.code}"}
        except (urllib.error.URLError, TimeoutError, ValueError) as err:
            return {"status": "ERROR", "message": f"Could not reach Porkbun: {err}"}
    return {"status": "ERROR", "message": "No answer from Porkbun."}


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
        if rtype == "TXT" and len(content) >= 2 and content[0] == content[-1] == '"' and '"' not in content[1:-1]:
            content = content[1:-1].strip()  # pasted with its quotes: send the words only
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


NOT_SENT = "Nothing sent: something needs a look (see the details)"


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
        write_status(test_only, False, NOT_SENT)
        return 1
    keys = (os.environ.get("PORKBUN_API_KEY", ""), os.environ.get("PORKBUN_SECRET_API_KEY", ""))
    if not all(keys):
        say("Not set up yet: add the repository secrets PORKBUN_API_KEY and PORKBUN_SECRET_API_KEY (setup checklist, step 16).")
        write_status(test_only, False, NOT_SENT)
        return 1
    wanted, problems = check(conf.get("records"), domain)
    if problems:
        for p in problems:
            say(p)
        say("Nothing was sent: fix the records above and save again.")
        write_status(test_only, False, NOT_SENT)
        return 1
    if not wanted:
        say("There are no records to send.")
        write_status(test_only, True)
        return 0

    found = call(f"/dns/retrieve/{domain}", {}, keys)
    if found.get("status") != "SUCCESS":
        say(f"Porkbun said: {found.get('message') or found.get('code') or 'no answer'}. "
            "Check that API access is on for this domain at Porkbun and that the keys are right.")
        write_status(test_only, False, NOT_SENT)
        return 1
    existing = found.get("records") or []

    def at(full, rtype=None):
        return [r for r in existing if str(r.get("name", "")).lower().rstrip(".") == full
                and (rtype is None or str(r.get("type", "")).upper() == rtype)]

    def starts(value, tag):
        return str(value).strip().strip('"').strip().lower().startswith(tag)

    # First pass: decide what to do with each record and find clashes, so a
    # problem stops the run before anything is sent.
    plan, clashes = [], []
    for rec in wanted:
        full = f"{rec['name']}.{domain}" if rec["name"] else domain
        label = f"{rec['type']} {full} → {rec['content']}"
        same = at(full, rec["type"])
        if any(same_content(rec["type"], r.get("content", ""), rec["content"])
               and (rec["prio"] is None or str(r.get("prio", "")) == str(rec["prio"])) for r in same):
            plan.append((rec, label, "there", None))
            continue
        if rec["type"] == "CNAME" and at(full):
            have = ", ".join(sorted({f"{r.get('type')} {r.get('content')}" for r in at(full)}))
            clashes.append(f"{label}: {full} already has records ({have}). A CNAME can't share its host, "
                           "so change it at Porkbun (Domain Management, Details, DNS).")
            continue
        if rec["type"] != "CNAME" and at(full, "CNAME"):
            clashes.append(f"{label}: {full} is a CNAME at Porkbun, so it can't have other records. "
                           "Change it at Porkbun if the service asks you to.")
            continue
        for tag, what in (("v=spf1", "an SPF"), ("v=dmarc1", "a DMARC")):
            if rec["type"] == "TXT" and starts(rec["content"], tag):
                old = [r for r in same if starts(r.get("content", ""), tag)]
                if old:
                    clashes.append(f"{label}: {full} already has {what} record ({old[0].get('content')}). "
                                   f"It may have only one, so combine the two into one at Porkbun.")
                    break
        else:
            note = None
            if rec["type"] == "MX" and same:
                have = ", ".join(sorted({str(r.get("content")) for r in same}))
                note = (f"  Note: {full} already has MX records ({have}). Email may be split between "
                        "them; if the new service says so, remove the old ones at Porkbun.")
            plan.append((rec, label, "add", note))
    if clashes:
        for c in clashes:
            say(c)
        say("Nothing was sent: fix or remove the records above and save again.")
        write_status(test_only, False, NOT_SENT)
        return 1

    ok = True
    for rec, label, action, note in plan:
        if action == "there":
            say(f"Already there: {label}")
            continue
        if test_only:
            say(f"Would add: {label}")
        else:
            body = {"name": rec["name"], "type": rec["type"], "content": rec["content"], "ttl": str(rec["ttl"])}
            if rec["prio"] is not None:
                body["prio"] = str(rec["prio"])
            answer = call(f"/dns/create/{domain}", body, keys)
            if answer.get("status") == "SUCCESS":
                say(f"Added: {label}")
                for warning in answer.get("warnings") or []:
                    say(f"  Porkbun's note: {warning}")
            else:
                ok = False
                say(f"Could not add {label}: {answer.get('message') or answer.get('code') or 'no answer'}")
            time.sleep(0.3)
        if note:
            say(note)
    if test_only:
        say("This was a test run: the keys work and nothing changed. Turn off \"Test run only\" and save to add them.")
    write_status(test_only, ok)
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
