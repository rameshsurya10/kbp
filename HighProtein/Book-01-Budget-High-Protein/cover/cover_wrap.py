"""Full paperback wrap + eBook cover for The Budget High-Protein Cookbook (Plain Pantry Kitchen, Book 2).

Front = concept D (approved by the user 2026-12-01): the user's own watercolor
cover/front-art.png with live type. Back + spine drawn here.

KDP geometry: 8.5 x 11 trim, 0.125 in bleed, STANDARD COLOR ink on white paper
-> spine = pages x 0.002252 in (re-confirm on kdp.amazon.com/cover-calculator).
Page count is read from the built interior PDF so the spine can't drift.

Copy rules: true counts only (120 mixes, 40 jar meals, 40/40 stovetop + slow
cooker, verified from recipes/ 2026-12-01); no superlatives; never "tested";
"Amish-style", never an Amish author; no barcode/white box (KDP adds its own,
bottom-right of back — that zone is kept clear and audited).

    python3 cover/cover_wrap.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cover_concepts as cc  # noqa: E402
from cover_concepts import BUTTER, CREAM, INK, RED, centered, sans, serif, serif_it, wrap  # noqa: E402

BOOK = cc.BOOK
OUT = BOOK / "output"
INTERIOR = OUT / "HighProtein-Book1-interior.pdf"
SLUG = "HighProtein-Book1"
DPI = 300
IN_PER_PAGE = 0.002252                 # standard color, white paper
TW, TH = cc.TW, cc.TH
B = round(0.125 * DPI)
EDGE = round(0.375 * DPI)              # text from trim edges (KDP min 0.25 in)
SPINE_END = round(0.40 * DPI)          # KDP min 0.375 in; antialiased edges measured 0.373 at 0.375 -> keep margin
SPINE_FOLD = round(0.0625 * DPI) + 6   # spine text from each fold
BARCODE = (round(2.4 * DPI), round(1.6 * DPI))
BARCODE_INSET = round(0.25 * DPI)
EBOOK_W = 1600

HEADLINE = "Real food. Real protein.\nEveryday grocery prices."
BLURB = ("Eggs, cottage cheese, Greek yogurt, chicken thighs, ground turkey, canned tuna, beans "
         "and lentils: the protein that is already in your cart. These 100 filling recipes turn "
         "those staples into breakfasts, bowls, dinners and snacks your whole family will eat.")
BULLETS = [
    "100 recipes, every one with 25 grams of protein or more per serving",
    "Calories, protein, carbs, fat and fiber for every recipe, calculated from USDA data",
    "No protein powder needed: just everyday grocery-store food",
    "Breakfasts, bowls, chicken, beef and pork, fish, meatless, slow cooker, sheet pan and snacks",
    "Meal-prep, freezer-friendly and 30-minute recipes clearly marked",
    "A full-color picture of every recipe, a Recipes at a Glance table and a full index",
]
DISCLAIMER = ("Nutrition values are estimates calculated from USDA FoodData Central for the listed "
              "ingredients and will vary with brands and portions. This book is not medical or "
              "dietary advice; talk with your doctor or a registered dietitian about your own needs.")
THUMBS = ["r-cottage-cheese-oat-pancakes", "r-chicken-thigh-burrito-bowls-brown-rice", "r-lean-beef-kidney-bean-chili"]


def page_count() -> int:
    info = subprocess.run(["pdfinfo", str(INTERIOR)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info).group(1))


def back_panel() -> tuple[Image.Image, list]:
    """Back at trim + bleed on the outer edge; returns (image, text boxes in panel coords)."""
    im = Image.new("RGB", (TW + B, TH + 2 * B), CREAM)
    d = ImageDraw.Draw(im)
    boxes = []
    x0, x1 = B + EDGE + 40, B + TW - EDGE - 40        # left bleed is on the outside
    # red top band + headline
    d.rectangle((0, 0, im.width, B + 620), fill=RED)
    d.rectangle((0, B + 620, im.width, B + 636), fill=BUTTER)
    y = B + EDGE + 20
    for line in HEADLINE.split("\n"):
        y = centered(d, y, line, serif_it(118), CREAM, x0, x1) + 24
        boxes.append(("headline", x0, y))
    # blurb
    y = B + 720
    f = cc.font("PlayfairDisplay.ttf", 62, "Regular")
    for line in wrap(BLURB, f, x1 - x0):
        d.text((x0, y), line, font=f, fill=INK)
        y += 86
    boxes.append(("blurb", x0, y))
    # thumbnails
    y += 50
    gap = 36
    tw = (x1 - x0 - 2 * gap) // 3
    th = round(tw * 2 / 3)
    for i, k in enumerate(THUMBS):
        tx = x0 + i * (tw + gap)
        d.rectangle((tx - 8, y - 8, tx + tw + 8, y + th + 8), fill=RED)
        im.paste(cc.cover_crop(BOOK / "art" / "raw" / f"{k}.png", tw, th, 0.55), (tx, y))
    y += th + 70
    # inside list
    d.text((x0, y), "INSIDE YOU'LL FIND", font=sans(60, "Montserrat-Black.ttf"), fill=RED)
    y += 100
    fb = sans(50, "Montserrat-Medium.ttf")
    for b in BULLETS:
        lines = wrap(b, fb, x1 - x0 - 80)
        d.ellipse((x0 + 8, y + 18, x0 + 38, y + 48), fill=BUTTER, outline=RED, width=4)
        for line in lines:
            d.text((x0 + 70, y), line, font=fb, fill=INK)
            y += 66
        y += 22
    boxes.append(("bullets", x0, y))
    # disclaimer (left of the barcode zone) + author
    bx0 = B + TW - BARCODE_INSET - BARCODE[0]
    fd = sans(34, "Montserrat-Medium.ttf")
    dy = B + TH - EDGE - 6 * 46
    for line in wrap(DISCLAIMER, fd, bx0 - 60 - x0):
        d.text((x0, dy), line, font=fd, fill=(110, 90, 75))
        dy += 46
    boxes.append(("disclaimer", bx0 - 60, dy))
    d.text((x0, B + TH - EDGE - 6 * 46 - 110), "PLAIN PANTRY KITCHEN · BOOK 2",
           font=sans(44, "Montserrat-Bold.ttf"), fill=RED)
    return im, boxes


def spine_panel(sw: int) -> Image.Image:
    im = Image.new("RGB", (sw, TH + 2 * B), RED)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, sw, B + 40), fill=BUTTER)
    d.rectangle((0, B + TH - 40, sw, TH + 2 * B), fill=BUTTER)
    avail_h = sw - 2 * SPINE_FOLD                   # glyph height budget
    title = "THE BUDGET HIGH-PROTEIN COOKBOOK"
    author = "HARLOW"
    size = round(avail_h * 0.62)
    tf, af = serif(size), sans(round(size * 0.85), "Montserrat-Bold.ttf")
    tl = d.textlength(title, font=tf)
    al = d.textlength(author, font=af)
    run = TH - 2 * SPINE_END
    while tl + al + 140 > run:                      # shrink until it fits between the end clearances
        size -= 2
        tf, af = serif(size), sans(round(size * 0.85), "Montserrat-Bold.ttf")
        tl, al = d.textlength(title, font=tf), d.textlength(author, font=af)
    strip = Image.new("RGB", (run, sw), RED)        # draw horizontally, then rotate (reads top-to-bottom)
    sd = ImageDraw.Draw(strip)
    tb = sd.textbbox((0, 0), title, font=tf)
    sd.text((0, (sw - (tb[3] - tb[1])) / 2 - tb[1]), title, font=tf, fill=CREAM)
    ab = sd.textbbox((0, 0), author, font=af)
    sd.text((run - al, (sw - (ab[3] - ab[1])) / 2 - ab[1]), author, font=af, fill=BUTTER)
    im.paste(strip.rotate(-90, expand=True), (0, B + SPINE_END))
    return im


def front_panel() -> Image.Image:
    """Concept D, re-rendered with bleed on top, bottom and outer edge."""
    front = cc.concept_d()                          # trim size
    art = cc.cover_crop(Path(cc.__file__).parent / "front-art.png", TW + B, TH + 2 * B, focus_y=0.6)
    art.paste(front, (0, B))                        # bleed = art (top/right) ...
    d = ImageDraw.Draw(art)
    d.rectangle((0, B + TH, art.width, art.height), fill=RED)   # ... and the red band continued below trim
    return art


def audit(wrap_img: Image.Image, back_boxes, sw: int) -> dict:
    """Barcode zone must be plain background; all back text inside the safe area."""
    bx1 = B + TW - BARCODE_INSET
    by1 = B + TH - BARCODE_INSET
    zone = wrap_img.crop((bx1 - BARCODE[0], by1 - BARCODE[1], bx1, by1)).getcolors(1 << 20)
    return {
        "size_px": wrap_img.size,
        "spine_px": sw,
        "barcode_zone_colours": len(zone),
        "barcode_zone_clear": len(zone) == 1,
        "back_text_bottom_y": max(b[2] for b in back_boxes),
        "safe_bottom_y": B + TH - EDGE,
    }


def main() -> int:
    pages = page_count()
    spine_in = round(pages * IN_PER_PAGE, 4)
    sw = round(spine_in * DPI)
    back, boxes = back_panel()
    spine = spine_panel(sw)
    front = front_panel()
    W, H = back.width + sw + front.width, TH + 2 * B
    wrap_img = Image.new("RGB", (W, H), CREAM)
    wrap_img.paste(back, (0, 0))
    wrap_img.paste(spine, (back.width, 0))
    wrap_img.paste(front, (back.width + sw, 0))
    # bleed is 37.5 px; trim the rounding pixel off the outer front/bottom bleed so the PDF is exact
    exact = (round((2 * 8.5 + spine_in + 0.25) * DPI), round(11.25 * DPI))
    wrap_img = wrap_img.crop((0, 0, *exact))
    W, H = exact
    report = audit(wrap_img, boxes, sw)
    report.update(pages=pages, spine_in=spine_in, trim_in=[8.5, 11], bleed_in=0.125,
                  full_in=[round(W / DPI, 4), round(H / DPI, 4)])
    OUT.mkdir(exist_ok=True)
    wrap_img.save(OUT / f"{SLUG}-Cover-Wrap.pdf", resolution=DPI)
    wrap_img.resize((W // 4, H // 4), Image.LANCZOS).save(OUT / f"{SLUG}-Cover-Wrap-preview.jpg", quality=88)
    ebook = cc.concept_d().resize((EBOOK_W, round(EBOOK_W * TH / TW)), Image.LANCZOS)
    ebook.save(OUT / f"{SLUG}-Cover-eBook.jpg", quality=92, dpi=(DPI, DPI))
    (OUT / "cover-audit.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    ok = report["barcode_zone_clear"] and report["back_text_bottom_y"] <= report["safe_bottom_y"]
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
