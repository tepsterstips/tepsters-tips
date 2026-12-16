#!/usr/bin/env python3
"""Refresh _data/latest_videos.json from the Tepsters Tips YouTube feed.

The site shows "latest videos" from that file. The GitHub Actions workflow in
.github/workflows/update-latest-videos.yml runs this script every morning when
"Update the latest videos every morning" is on in Site settings (Pages CMS).
Anyone can also run it by hand:

    python3 tools/update_latest_videos.py

It uses only the Python standard library and YouTube's public RSS feed, so it
needs no API key and no account. Shorts are kept but marked "short": true; the
site leaves them out of the main video grids because their thumbnails are tall.
"""
import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DEFAULT_CHANNEL_ID = "UCqxrF6Uzh3DorrOeUPwYyAg"


def channel_id_from_settings():
    """The channel id from Site settings (youtube: channel_id: in _config.yml)."""
    try:
        with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return DEFAULT_CHANNEL_ID
    match = re.search(r"^\s+channel_id:\s*[\"']?(UC[\w-]+)", text, re.M)
    return match.group(1) if match else DEFAULT_CHANNEL_ID


CHANNEL_ID = channel_id_from_settings()
FEED = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
OUT = os.path.join(ROOT, "_data", "latest_videos.json")
NS = {
    "a": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/",
}
HEADERS = {"User-Agent": "tepsters-tips-site-updater"}


def fetch(url, method="GET"):
    req = urllib.request.Request(url, headers=HEADERS, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status, resp.read() if method == "GET" else b""


def has_large_thumbnail(video_id):
    try:
        status, _ = fetch(f"https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg", "HEAD")
        return status == 200
    except Exception:
        return False


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else None
    if source:
        with open(source, "rb") as fh:
            xml = fh.read()
    else:
        _, xml = fetch(FEED)
    root = ET.fromstring(xml)
    videos = []
    for entry in root.findall("a:entry", NS):
        vid = entry.findtext("yt:videoId", namespaces=NS)
        title = (entry.findtext("a:title", namespaces=NS) or "").strip()
        published = (entry.findtext("a:published", namespaces=NS) or "")[:10]
        link = entry.find("a:link", NS)
        href = link.get("href") if link is not None else f"https://www.youtube.com/watch?v={vid}"
        short = "/shorts/" in href
        hq = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
        large = f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
        videos.append(
            {
                "id": vid,
                "title": title,
                "published": published,
                "url": href if short else f"https://www.youtube.com/watch?v={vid}",
                "short": short,
                "thumbnail": hq,
                "thumbnail_large": large if (not short and has_large_thumbnail(vid)) else hq,
            }
        )
    if not videos:
        sys.exit("The feed had no videos; leaving the old file unchanged.")
    out = os.path.abspath(OUT)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(videos, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"Saved the {len(videos)} newest videos from YouTube.")


if __name__ == "__main__":
    main()
