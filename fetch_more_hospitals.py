#!/usr/bin/env python3
"""Download 4 additional real CC-licensed Chinese hospital photos from Wikimedia Commons."""

import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/adam/code/apple/goToChina/web/images")
HEADERS = {
    "User-Agent": "SinoCareRouteBot/1.0 (https://sinocareroute.com; contact@sinocareroute.com)"
}

TARGETS = {
    "hangzhou-srrsh.jpg": "Sir Run Run Shaw Hospital Tower 1.jpg",
    "chengdu-westchina.jpg": "West China Hospital 01 2014-09.JPG",
    "wuhan-tongji.jpg": "Wuhan Tongji Hospital.jpg",
    "nanjing-drumtower.jpg": "Gulou Hospital 21 2012-11.JPG",
}


def fetch_file_info(filename: str) -> dict:
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "titles": f"File:{filename}",
            "prop": "imageinfo",
            "iiprop": "url|extmetadata",
            "iiurlwidth": "960",
            "format": "json",
        }
    )
    url = f"https://commons.wikimedia.org/w/api.php?{params}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    page = next(iter(data["query"]["pages"].values()))
    info = page["imageinfo"][0]
    meta = info.get("extmetadata", {})
    return {
        "thumburl": info.get("thumburl") or info["url"],
        "descriptionurl": info.get("descriptionurl", ""),
        "license": meta.get("LicenseShortName", {}).get("value", "CC BY-SA"),
    }


def main():
    attr_path = OUT_DIR / "attributions.json"
    attrs = json.loads(attr_path.read_text(encoding="utf-8")) if attr_path.exists() else {}

    for local_name, wiki_file in TARGETS.items():
        info = fetch_file_info(wiki_file)
        req = urllib.request.Request(info["thumburl"], headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            content = resp.read()
        (OUT_DIR / local_name).write_bytes(content)
        attrs[local_name] = {
            "wiki_file": wiki_file,
            "license": info["license"],
            "source_url": info["descriptionurl"],
        }
        print(f"OK | {len(content):7,d} bytes | {info['license']:14s} | {local_name}")

    attr_path.write_text(json.dumps(attrs, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
