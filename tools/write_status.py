"""Record how a daily job went, for "Automations: last results" in Pages CMS.

Usage: python3 tools/write_status.py <job> <outcome> <log file>
  job      latest_videos or podcast
  outcome  success, failure, cancelled, skipped or off
  log file the job's printed output (may be missing)

The file is rewritten only when the result or details change, so a quiet day
makes no commit. Uses only the standard library (no PyYAML on the runner).
"""
import datetime
import json
import os
import re
import sys

OUT = "_data/automation_status.yml"
JOBS = ["latest_videos", "podcast"]
FIELDS = ["checked", "result", "details"]
HEADER = (
    "# Filled in by the site's daily jobs, only when a result changes.\n"
    "# Changes here do nothing.\n"
)
RUNS = "https://github.com/{repo}/actions"
# Control characters, DEL, C1 controls, byte-order marks and non-characters.
BAD_CHARS = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f\ufeff\ufffe\uffff]")


def read_status(path):
    """Read the file this script writes (one level of keys, JSON-quoted values)."""
    status = {job: {} for job in JOBS}
    if not os.path.exists(path):
        return status
    # Pages CMS may rewrite the file in its own style: unquoted values, long
    # values folded onto indented lines, or "key: |-" blocks. Collect each
    # value's pieces first, then decode it.
    pieces = {}  # (job, key) -> [style, first, more lines...]
    job, key = None, None
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            if job and key and (line.startswith("    ") or (not line.strip() and pieces[(job, key)][0] in "|>")):
                pieces[(job, key)].append(line.strip())
                continue
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if not line.startswith(" ") and line.rstrip().endswith(":"):
                job, key = line.strip()[:-1], None
                status.setdefault(job, {})
            elif job and ":" in line:
                key, _, value = line.strip().partition(":")
                value = value.strip()
                if value in ("|", "|-", ">", ">-"):
                    pieces[(job, key)] = [value[0]]
                else:
                    pieces[(job, key)] = ["plain", value]
    for (job, key), (style, *parts) in pieces.items():
        if style == "|":
            value = "\n".join(parts)
        elif style == ">":
            value = " ".join(p for p in parts if p)
        else:
            value = " ".join(p for p in parts if p)
            try:
                value = json.loads(value) if value else ""
            except ValueError:
                value = value.strip("'\"")
        status[job][key] = str(value).strip()
    return status


def write_status(path, status):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(HEADER)
        for job in JOBS:
            fh.write(f"{job}:\n")
            for key in FIELDS:
                value = status.get(job, {}).get(key, "")
                fh.write(f"  {key}: {json.dumps(value, ensure_ascii=False)}\n")


def summarize(outcome, lines, runs_url):
    last = lines[-1] if lines else ""
    if outcome == "off":
        return "Off", last or "Off in Site settings. Nothing to do."
    if outcome == "success":
        if last.startswith("Off in Site settings"):
            return "Off", last
        if last.startswith("No feed address"):
            return "Not set up", last
        return "Working", last or "Ran without problems."
    if outcome in ("cancelled", "skipped"):
        return "Stopped", f"The run was {outcome} before it finished. See every run: {runs_url}"
    tail = " ".join(lines[-3:])[-400:].strip() or "The job stopped with an error."
    return "Problem", f"{tail} See every run: {runs_url}"


def clean(text):
    """Drop characters the site's YAML reader refuses, and outer spaces."""
    return BAD_CHARS.sub("", text).strip()


def main(argv):
    if len(argv) != 4 or argv[1] not in JOBS:
        print(__doc__)
        return 2
    job, outcome, log = argv[1], argv[2], argv[3]
    lines = []
    if os.path.exists(log):
        with open(log, encoding="utf-8", errors="replace") as fh:
            lines = [ln.strip() for ln in fh if ln.strip()]
    runs_url = RUNS.format(repo=os.environ.get("GITHUB_REPOSITORY", "tepsterstips/tepsters-tips"))
    result, details = summarize(outcome, lines, runs_url)
    details = clean(details[-500:] if len(details) > 500 else details)

    status = read_status(OUT)
    old = status.get(job, {})
    if old.get("result") == result and old.get("details") == details:
        print(f"{job}: still {result!r}; nothing to save.")
        return 0
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    status[job] = {"checked": now, "result": result, "details": details}
    write_status(OUT, status)
    print(f"{job}: saved {result!r}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
