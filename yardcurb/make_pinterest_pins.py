#!/usr/bin/env python3
"""
YardCurb Pinterest 2:3 (1000x1500) Viral Pin Batch Generator
Generates crisp vertical Before/After comparison posters + pins_copy.csv
for daily Pinterest / Reddit / TikTok traffic acquisition.

Run: python3 make_pinterest_pins.py
Output: marketing/pinterest/*.jpg + marketing/pinterest/pins_copy.csv
"""

import base64
import csv
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

ROOT = Path(__file__).parent
IMG_DIR = ROOT / "web" / "images"
OUT_DIR = ROOT / "marketing" / "pinterest"
OUT_DIR.mkdir(parents=True, exist_ok=True)

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/SFNS.ttf",
]
FONT_REG_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
]


def load_font(size: int, bold: bool = True):
    paths = FONT_CANDIDATES if bold else FONT_REG_CANDIDATES
    for p in paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def cover_crop(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    src_ratio = img.width / img.height
    dst_ratio = target_w / target_h
    if src_ratio > dst_ratio:
        new_w = int(img.height * dst_ratio)
        left = (img.width - new_w) // 2
        img = img.crop((left, 0, left + new_w, img.height))
    else:
        new_h = int(img.width / dst_ratio)
        top = (img.height - new_h) // 2
        img = img.crop((0, top, img.width, top + new_h))
    return img.resize((target_w, target_h), Image.Resampling.LANCZOS)


PINS = [
    {
        "file": "pin-01-front-yard-curb-appeal.jpg",
        "before": "front-before.jpg",
        "after": "front-after.jpg",
        "eyebrow": "FRONT YARD MAKEOVER · USDA ZONE 7B",
        "headline": "Curb Appeal Before & After",
        "sub": "Native grasses, curved stone beds & brass path lights · Est. DIY $1,360",
        "swatches": [("#1F5E3B", "Native Evergreens"), ("#7C6FA6", "Salvia & Lavender"), ("#8C7B6B", "Flagstone Edge")],
        "url": "https://yardcurb.app/tools/curb-appeal-ai",
        "pin_title": "Front Yard Landscaping Before and After (Low Maintenance Native Plants + DIY Budget)",
        "pin_desc": "See how curved stone mulch beds, ornamental grasses, lavender, and warm pathway lights transform a patchy suburban front lawn without touching the house. Preview your own yard free (2 renders, no subscription) at yardcurb.app.",
    },
    {
        "file": "pin-02-backyard-fire-pit-pergola.jpg",
        "before": "backyard-before.jpg",
        "after": "backyard-after.jpg",
        "eyebrow": "BACKYARD PATIO · FIRE PIT + CEDAR PERGOLA",
        "headline": "Empty Lawn to Cozy Fire Pit Patio",
        "sub": "Flagstone pavers, stone fire pit, cedar pergola & string lights · DIY $2,100+",
        "swatches": [("#9E6B43", "Cedar Pergola"), ("#8F8A80", "Flagstone Pavers"), ("#2F5D3A", "Fence Hydrangeas")],
        "url": "https://yardcurb.app/tools/online-patio-design",
        "pin_title": "Backyard Patio & Stone Fire Pit Before and After Makeover Idea",
        "pin_desc": "Turn an empty fenced backyard into a flagstone patio with a circular stone fire pit, Adirondack chairs, and a cedar pergola. Upload your own backyard photo at yardcurb.app for 2 free structure-locked designs + DIY budget.",
    },
    {
        "file": "pin-03-sw-7008-alabaster-exterior-paint.jpg",
        "before": "front-before.jpg",
        "after": "exterior-after.jpg",
        "eyebrow": "SHERWIN-WILLIAMS EXTERIOR PAINT VISUALIZER",
        "headline": "SW 7008 Alabaster + Iron Ore Trim",
        "sub": "Warm off-white siding, charcoal trim & cedar garage door · Paint DIY ~$850",
        "swatches": [("#EDEAE0", "SW 7008 Alabaster"), ("#434341", "SW 7069 Iron Ore"), ("#9E6B43", "Warm Cedar Door")],
        "url": "https://yardcurb.app/paint/sw-7008-alabaster-exterior",
        "pin_title": "Sherwin-Williams SW 7008 Alabaster & SW 7069 Iron Ore House Exterior Before and After",
        "pin_desc": "Thinking about painting your beige suburban house? Preview Sherwin-Williams SW 7008 Alabaster with SW 7069 Iron Ore dark trim and a warm cedar garage door on your own house photo free (2 renders) at yardcurb.app.",
    },
]


def make_pin(cfg: dict):
    W, H = 1000, 1500
    canvas = Image.new("RGB", (W, H), "#F8F7F4")
    draw = ImageDraw.Draw(canvas)

    # Top header band
    draw.rectangle([(0, 0), (W, 210)], fill="#FFFFFF")
    f_eyebrow = load_font(22, bold=True)
    f_title = load_font(48, bold=True)
    f_sub = load_font(24, bold=False)
    f_badge = load_font(24, bold=True)
    f_swatch = load_font(20, bold=True)

    draw.text((48, 36), cfg["eyebrow"], fill="#1F5E3B", font=f_eyebrow)
    draw.text((48, 74), cfg["headline"], fill="#141413", font=f_title)
    draw.text((48, 142), cfg["sub"], fill="#52524E", font=f_sub)

    # Before image (top half)
    img_w, img_h = 920, 520
    before = cover_crop(Image.open(IMG_DIR / cfg["before"]).convert("RGB"), img_w, img_h)
    after = cover_crop(Image.open(IMG_DIR / cfg["after"]).convert("RGB"), img_w, img_h)

    canvas.paste(before, (40, 228))
    draw.rounded_rectangle([(62, 248), (198, 294)], radius=20, fill="#141413")
    draw.text((88, 258), "BEFORE", fill="#FFFFFF", font=f_badge)

    # After image (bottom half)
    canvas.paste(after, (40, 768))
    draw.rounded_rectangle([(62, 788), (210, 834)], radius=20, fill="#1F5E3B")
    draw.text((86, 798), "AFTER · AI", fill="#FFFFFF", font=f_badge)

    # Bottom Swatch + CTA bar
    draw.rectangle([(0, 1308), (W, H)], fill="#FFFFFF")
    x = 48
    for hex_code, label in cfg["swatches"]:
        draw.rounded_rectangle([(x, 1334), (x + 36, 1370)], radius=8, fill=hex_code, outline="#CECBC2", width=2)
        draw.text((x + 48, 1340), label, fill="#141413", font=f_swatch)
        x += 305

    draw.rounded_rectangle([(48, 1404), (952, 1468)], radius=14, fill="#1F5E3B")
    draw.text((145, 1422), "Try 2 Free Renders on Your House  ->  yardcurb.app", fill="#FFFFFF", font=load_font(28, bold=True))

    out_path = OUT_DIR / cfg["file"]
    canvas.save(out_path, "JPEG", quality=92, optimize=True)
    print(f"Created {out_path.name} ({out_path.stat().st_size // 1024} KB)")


def main():
    csv_path = OUT_DIR / "pins_copy.csv"
    html_cards = []
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["image_file", "pin_title", "pin_description", "destination_url"])
        for cfg in PINS:
            if HAS_PIL:
                make_pin(cfg)
            writer.writerow([cfg["file"], cfg["pin_title"], cfg["pin_desc"], cfg["url"]])
            b_b64 = base64.b64encode((IMG_DIR / cfg["before"]).read_bytes()).decode("ascii")
            a_b64 = base64.b64encode((IMG_DIR / cfg["after"]).read_bytes()).decode("ascii")
            sw_html = "".join(
                f'<span style="display:inline-flex;align-items:center;gap:8px;font-size:16px;font-weight:600;"><span style="width:22px;height:22px;border-radius:6px;background:{hx};border:1px solid #CECBC2;display:inline-block;"></span>{lbl}</span>'
                for hx, lbl in cfg["swatches"]
            )
            html_cards.append(f"""
            <div style="width:500px;background:#F8F7F4;border:1px solid #E4E2DC;border-radius:16px;overflow:hidden;font-family:-apple-system,sans-serif;">
              <div style="background:#FFF;padding:20px 24px;">
                <div style="color:#1F5E3B;font-size:12px;font-weight:700;letter-spacing:0.04em;">{cfg['eyebrow']}</div>
                <div style="color:#141413;font-size:26px;font-weight:700;margin-top:4px;">{cfg['headline']}</div>
                <div style="color:#52524E;font-size:13px;margin-top:4px;">{cfg['sub']}</div>
              </div>
              <div style="padding:12px 20px;display:flex;flex-direction:column;gap:12px;">
                <div style="position:relative;"><img src="data:image/jpeg;base64,{b_b64}" style="width:100%;height:260px;object-fit:cover;border-radius:10px;"><span style="position:absolute;top:10px;left:10px;background:#141413;color:#FFF;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;">BEFORE</span></div>
                <div style="position:relative;"><img src="data:image/jpeg;base64,{a_b64}" style="width:100%;height:260px;object-fit:cover;border-radius:10px;"><span style="position:absolute;top:10px;left:10px;background:#1F5E3B;color:#FFF;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;">AFTER · AI</span></div>
              </div>
              <div style="background:#FFF;padding:16px 24px;display:flex;flex-direction:column;gap:12px;">
                <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;">{sw_html}</div>
                <div style="background:#1F5E3B;color:#FFF;text-align:center;padding:12px;border-radius:10px;font-weight:700;font-size:15px;">Try 2 Free Renders on Your House → yardcurb.app</div>
              </div>
            </div>""")

    preview_path = OUT_DIR / "preview_all_pins.html"
    preview_path.write_text(
        "<!DOCTYPE html><html><body style='background:#EAE8E3;padding:32px;display:flex;gap:24px;flex-wrap:wrap;'>"
        + "".join(html_cards)
        + "</body></html>",
        encoding="utf-8",
    )
    print(f"Wrote Pinterest copy sheet: {csv_path} and visual preview: {preview_path} (PIL JPEG export: {HAS_PIL})")


if __name__ == "__main__":
    main()
