#!/usr/bin/env python3
"""
SinoCareRoute Backlink Health Checker
Reads backlinks/directories.csv, checks every row with a live_url:
  - Verifies HTTP status (200 OK vs 404/broken)
  - Checks if sinocareroute.com appears on the page
  - Detects whether the anchor tag is dofollow or nofollow
  - Updates last_checked date in CSV

Run: python3 backlinks/check_backlinks.py
"""

import csv
import datetime
import re
import urllib.request
from pathlib import Path

CSV_PATH = Path(__file__).parent / "directories.csv"
TARGET_DOMAIN = "sinocareroute.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
}


def inspect_url(url: str) -> tuple[str, str]:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", errors="ignore")
        if TARGET_DOMAIN not in body.lower():
            return (f"HTTP {status}", "LINK_MISSING")
        # Check rel attribute on anchor pointing to sinocareroute.com
        anchors = re.findall(r"<a\b[^>]*sinocareroute\.com[^>]*>", body, re.I)
        if not anchors:
            return (f"HTTP {status}", "MENTION_ONLY")
        is_nofollow = all("nofollow" in a.lower() for a in anchors)
        return (f"HTTP {status}", "nofollow" if is_nofollow else "dofollow")
    except Exception as exc:
        return ("ERROR", str(exc)[:60])


def main():
    rows = []
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            rows.append(row)

    today = datetime.date.today().isoformat()
    checked = 0
    live_dofollow = 0
    live_nofollow = 0

    print(f"{'Site':24s} | {'Status':10s} | {'Link Check':14s} | URL")
    print("-" * 90)

    for row in rows:
        live_url = (row.get("live_url") or "").strip()
        if not live_url or live_url in ("https://github.com/", "https://www.pinterest.com/"):
            continue
        checked += 1
        http_status, link_type = inspect_url(live_url)
        row["last_checked"] = today
        if link_type == "dofollow":
            row["status"] = "live_dofollow"
            live_dofollow += 1
        elif link_type == "nofollow":
            row["status"] = "live_nofollow"
            live_nofollow += 1
        print(f"{row['site_name'][:24]:24s} | {http_status:10s} | {link_type:14s} | {live_url}")

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print("-" * 90)
    print(f"Checked {checked} live URLs | DoFollow: {live_dofollow} | NoFollow: {live_nofollow}")


if __name__ == "__main__":
    main()
