#!/usr/bin/env python3
"""Download real, CC-licensed hospital photos from Wikimedia Commons and save attribution metadata."""

import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/adam/code/apple/goToChina/web/images")
OUT_DIR.mkdir(parents=True, exist_ok=True)

TARGETS = {
    "beijing-pumch.jpg": "Old building of Peking Union Medical College Hospital (20180821142741).jpg",
    "shanghai-huashan.jpg": "Huashan Hospital Shanghai.JPG",
    "shanghai-ruijin.jpg": "Out-patient Department of Ruijin Hospital shanghai, Jun 2020.jpg",
    "guangzhou-zhongshan-eye.jpg": "ZHONGSHAN OPHTHALMIC CENTER, SUN YAT-SEN UNIVERSITY.jpg",
    "beijing-guanganmen.jpg": "Guang'anmen Hospital (20250517184238).jpg",
    "hainan-boao.jpg": "20211025 Boao Evergrande International Hospital.jpg",
    "shenzhen-futian.jpg": "Futian Hospital Inpatient Department Building North.JPG",
}

HEADERS = {
    "User-Agent": "SinoCareRouteBot/1.0 (https://sinocareroute.com; contact@sinocareroute.com)"
}


def fetch_file_info(filename: str) -> dict:
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "titles": f"File:{filename}",
            "prop": "imageinfo",
            "iiprop": "url|extmetadata",
            "iiurlwidth": "1280",
            "format": "json",
        }
    )
    url = f"https://commons.wikimedia.org/w/api.php?{params}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    pages = data["query"]["pages"]
    page = next(iter(pages.values()))
    info = page["imageinfo"][0]
    meta = info.get("extmetadata", {})
    return {
        "thumburl": info.get("thumburl") or info["url"],
        "descriptionurl": info.get("descriptionurl", ""),
        "license": meta.get("LicenseShortName", {}).get("value", "CC BY-SA"),
        "artist": meta.get("Artist", {}).get("value", "Wikimedia Commons contributor"),
    }


def main():
    attributions = {}
    for local_name, wiki_file in TARGETS.items():
        info = fetch_file_info(wiki_file)
        req = urllib.request.Request(info["thumburl"], headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            content = resp.read()
        out_path = OUT_DIR / local_name
        out_path.write_bytes(content)
        attributions[local_name] = {
            "wiki_file": wiki_file,
            "license": info["license"],
            "source_url": info["descriptionurl"],
        }
        print(f"OK | {len(content):7,d} bytes | {info['license']:14s} | {local_name}")

    (OUT_DIR / "attributions.json").write_text(
        json.dumps(attributions, indent=2, ensure_ascii=False), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
