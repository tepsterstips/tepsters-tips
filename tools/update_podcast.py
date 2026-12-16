#!/usr/bin/env python3
"""Fill in _data/podcast_feed.json from the podcast's RSS feed.

The Podcast page lists the episodes typed into "Podcast episodes" in Pages CMS
and, when "Fill in new episodes from the feed every morning" is on in Site
settings, the episodes in this file too. The GitHub Actions workflow in
.github/workflows/update-podcast.yml runs this script every morning and when
Site settings change. Anyone can also run it by hand:

    python3 tools/update_podcast.py

It uses only the Python standard library and the feed itself (any podcast
host's public RSS feed), so it needs no key and no account. If the feed can't
be read, the file is left as it was and the script says why.
"""
import html
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "_data", "podcast_feed.json")
HEADERS = {"User-Agent": "tepsters-tips-site-updater"}
ITUNES = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"
MAX_BYTES = 15 * 1024 * 1024
MAX_EPISODES = 100


def setting(block, key):
    """A value from a top-level block of _config.yml, e.g. podcast: feed_url:."""
    with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    inside = False
    for line in lines:
        if re.match(r"^\S", line):
            inside = line.split("#", 1)[0].strip() == f"{block}:"
            continue
        if inside:
            m = re.match(rf"^\s+{re.escape(key)}:\s*(.*)$", line)
            if m:
                value = m.group(1).strip()
                if value[:1] in "\"'":
                    q = value[0]
                    return value[1:].split(q, 1)[0]
                return value.split(" #", 1)[0].strip()
    return ""


def text_of(el, tag):
    found = el.find(tag)
    return (found.text or "").strip() if found is not None and found.text else ""


SAFE_URL = re.compile(r"^https?://[^\s\"'<>`]+$")


def safe_url(url):
    """A plain web address, or "" (nothing that could break out of an attribute)."""
    url = (url or "").strip()
    return url if SAFE_URL.match(url) else ""


def plain(words, limit=320):
    """HTML show notes to a short plain sentence or two."""
    words = words or ""
    for _ in range(2):  # notes are sometimes escaped twice
        words = re.sub(r"<[^>]*>", " ", html.unescape(words))
    words = re.sub(r"\s+", " ", words).strip()
    if len(words) > limit:
        words = words[:limit].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
    return words


def main():
    if setting("podcast", "update_from_feed").lower() != "true":
        print("Off in Site settings (Podcast, fill in new episodes from the feed). Nothing to do.")
        return 0
    url = setting("podcast", "feed_url")
    if not url:
        print("No feed address in Site settings (Podcast, feed address). Nothing to do.")
        return 0
    if not url.startswith("https://"):
        print(f"The feed address must start with https:// (it is {url!r}).")
        return 1
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            print("The feed is too large to read.")
            return 1
        root = ET.fromstring(data)
    except Exception as exc:  # network or XML trouble: keep the old file
        print(f"Could not read the feed at {url}: {exc}")
        return 1
    channel = root.find("channel")
    if channel is None:
        print("That address is not a podcast RSS feed (no <channel>).")
        return 1
    episodes = []
    for item in channel.findall("item"):
        title = plain(text_of(item, "title"), 200)
        enclosure = item.find("enclosure")
        audio = safe_url(enclosure.get("url", "")) if enclosure is not None else ""
        link = safe_url(text_of(item, "link")) or audio
        if not title or not link:
            continue
        date = ""
        published = text_of(item, "pubDate")
        if published:
            try:
                date = parsedate_to_datetime(published).date().isoformat()
            except (TypeError, ValueError):
                date = ""
        summary = text_of(item, f"{ITUNES}summary") or text_of(item, "description")
        episodes.append({
            "title": title,
            "date": date,
            "url": link,
            "audio": audio if audio.startswith("https://") else "",
            "duration": text_of(item, f"{ITUNES}duration"),
            "description": plain(summary),
        })
    episodes.sort(key=lambda e: e["date"], reverse=True)
    episodes = episodes[:MAX_EPISODES]
    if not episodes:
        print("The feed has no episodes yet. Nothing changed.")
        return 0
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(episodes, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"Saved {len(episodes)} episodes from the feed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
