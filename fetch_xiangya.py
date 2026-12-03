#!/usr/bin/env python3
"""Fetch a real CC-licensed Xiangya Hospital photo from Wikimedia Commons."""

import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/adam/code/apple/goToChina/web/images")
HEADERS = {
    "User-Agent": "SinoCareRouteBot/1.0 (https://sinocareroute.com; contact@sinocareroute.com)"
}


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    cat = api_get(
        {
            "action": "query",
            "list": "categorymembers",
            "cmtitle": "Category:Xiangya Hospital of Central South University",
            "cmtype": "file",
            "cmlimit": "20",
            "format": "json",
        }
    )
    members = [m["title"] for m in cat.get("query", {}).get("categorymembers", [])]
    if not members:
        raise RuntimeError("No files found in Xiangya Hospital category")

    # Prefer modern exterior / main building JPG
    chosen = next(
        (m for m in members if m.lower().endswith(".jpg") and ("xiangya" in m.lower() or "湘雅" in m)),
        members[0],
    )
    info_resp = api_get(
        {
            "action": "query",
            "titles": chosen,
            "prop": "imageinfo",
            "iiprop": "url|extmetadata",
            "iiurlwidth": "1280",
            "format": "json",
        }
    )
    page = next(iter(info_resp["query"]["pages"].values()))
    info = page["imageinfo"][0]
    meta = info.get("extmetadata", {})
    lic = meta.get("LicenseShortName", {}).get("value", "CC BY-SA")
    thumb = info.get("thumburl") or info["url"]

    req = urllib.request.Request(thumb, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()

    out_path = OUT_DIR / "changsha-xiangya.jpg"
    out_path.write_bytes(data)

    attr_path = OUT_DIR / "attributions.json"
    attrs = json.loads(attr_path.read_text(encoding="utf-8")) if attr_path.exists() else {}
    attrs["changsha-xiangya.jpg"] = {
        "wiki_file": chosen.replace("File:", ""),
        "license": lic,
        "source_url": info.get("descriptionurl", ""),
    }
    attr_path.write_text(json.dumps(attrs, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"OK | {len(data):7,d} bytes | {lic} | {chosen}")


if __name__ == "__main__":
    main()
