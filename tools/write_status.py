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
import sys

OUT = "_data/automation_status.yml"
JOBS = ["latest_videos", "podcast"]
FIELDS = ["checked", "result", "details"]
HEADER = (
    "# Filled in by the site's daily jobs, only when a result changes.\n"
    "# Changes here do nothing.\n"
)
RUNS = "https://github.com/{repo}/actions"


def read_status(path):
    """Read the file this script writes (one level of keys, JSON-quoted values)."""
    status = {job: {} for job in JOBS}
    if not os.path.exists(path):
        return status
    job, block_key, block = None, None, []

    def end_block():
        if job and block_key:
            status[job][block_key] = "\n".join(block)

    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            # Lines of a "key: |-" block (Pages CMS writes long text this way).
            if block_key and (line.startswith("    ") or not line.strip()):
                block.append(line.strip())
                continue
            end_block()
            block_key, block = None, []
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if not line.startswith(" ") and line.rstrip().endswith(":"):
                job = line.strip()[:-1]
                status.setdefault(job, {})
            elif job and ":" in line:
                key, _, value = line.strip().partition(":")
                value = value.strip()
                if value in ("|", "|-", ">", ">-"):
                    block_key = key
                    continue
                try:
                    status[job][key] = json.loads(value) if value else ""
                except ValueError:
                    status[job][key] = value.strip("'\"")
    end_block()
    for job in status:
        for key in status[job]:
            status[job][key] = str(status[job][key]).strip()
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
    tail = " ".join(lines[-3:]) or "The job stopped with an error."
    return "Problem", f"{tail} See every run: {runs_url}"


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
    details = details[:500]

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
