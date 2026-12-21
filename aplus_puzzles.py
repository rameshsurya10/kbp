#!/usr/bin/env python3
"""Build KDP A+ Content images for the puzzle books (Logic Grid, Large Print
Word Search, Bible Word Search).

Reuses the layout helpers in aplus_images.py. Every image is made from the
book's own text-free cover art, its real interior pages, and its eBook-style
front cover. Tiles carry only a number + short label; every number is a fact
stated in the book's KDP-LISTING.md and checked against the interior PDF.

Usage:  python3 aplus_puzzles.py [logic|wordsearch|bible|bible2 ...]
Output: <book>/aplus/*.jpg  plus  <book>/aplus/_contact.jpg for review.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from aplus_images import (JPEG_QUALITY, book_mockup, contact_sheet, contain, cover_fit,
                          fade_panel, fit_text, page_square, size)

ROOT = Path(__file__).resolve().parent
LOGIC = ROOT / "LogicPuzzles/Book-01-Logic-Grid"
WORDS = ROOT / "WordSearch/Book-01-Large-Print"
BIBLE = ROOT / "BibleWordSearch/Book-01-Large-Print"
BIBLE2 = ROOT / "BibleWordSearch/Book-02-Large-Print"

# Per-book config. pages = 1-based interior PDF page numbers (checked with pdftotext).
BOOKS = {
    "logic": {
        "dir": LOGIC,
        "art": LOGIC / "cover/concepts/table-photo-v1.png", "art_focus": 0.66,
        "cover": LOGIC / "output/LogicGrid-Book1-Cover-Front.jpg",
        "pdf": LOGIC / "output/LogicGrid-Book1-Interior.pdf",
        "accent": "#b5651d", "panel": "#fbf5ec", "ink": "#2b2119",
        "headline": "Logic Grid Puzzles for Adults",
        "sub": "120 PUZZLES  ·  EASY TO EXPERT  ·  FULL ANSWERS",
        "tiles": [("120", "ORIGINAL PUZZLES"), ("4", "LEVELS, EASY TO EXPERT"), ("1", "SOLUTION EACH")],
        "four": {"howto": 4, "easy": 8, "hardgrid": 129, "answers": 190},
        "single": 128,
    },
    "wordsearch": {
        "dir": WORDS,
        "art": WORDS / "cover/concepts/ws-cover-art-v1.png", "art_focus": 0.68,
        "cover": WORDS / "output/WordSearch-Book1-Cover-Front.jpg",
        "pdf": WORDS / "output/WordSearch-Book1-Interior.pdf",
        "accent": "#1f3a6b", "panel": "#f6f8fb", "ink": "#1d2433",
        "headline": "Large Print Word Search for Adults",
        "sub": "100 PUZZLES  ·  22-POINT GRID LETTERS  ·  FULL ANSWERS",
        "tiles": [("100", "EVERYDAY THEMES"), ("22 pt", "GRID LETTERS"), ("15×15", "ROOMY GRIDS")],
        "four": {"howto": 8, "gentle": 10, "challenging": 80, "answers": 120},
        "single": 20,
        "gpt": "aplus/gpt",
    },
    "bible": {
        "dir": BIBLE,
        "art": BIBLE / "cover/concepts/bible-cover-art-v1.png", "art_focus": 0.66,
        "cover": BIBLE / "output/BibleWordSearch-Book1-Cover-Front.jpg",
        "pdf": BIBLE / "output/BibleWS-Book1-Interior.pdf",
        "accent": "#7a1f2b", "panel": "#fbf6ee", "ink": "#2b2119",
        "headline": "Large Print Bible Word Search",
        "sub": "100 KJV PUZZLES  ·  GENESIS TO REVELATION",
        "tiles": [("100", "KJV PUZZLES"), ("22 pt", "GRID LETTERS"), ("15×15", "ROOMY GRIDS")],
        "four": {"howto": 7, "gentle": 13, "challenging": 80, "answers": 120},
        "single": 40,
        "gpt": "aplus/gpt",
    },
    # Vol 2: same page layout as Vol 1; reuses Vol 1's text-free GPT photos so the series matches.
    "bible2": {
        "dir": BIBLE2,
        "art": BIBLE2 / "cover/concepts/bible2-gpt-bg-v1.png", "art_focus": 0.66,
        "cover": BIBLE2 / "output/BibleWordSearch-Book2-Cover-Front.jpg",
        "pdf": BIBLE2 / "output/BibleWS-Book2-Interior.pdf",
        "accent": "#7a1f2b", "panel": "#fbf6ee", "ink": "#2b2119",
        "headline": "Large Print Bible Word Search, Volume 2",
        "sub": "100 NEW KJV PUZZLES  ·  GENESIS TO REVELATION",
        "tiles": [("100", "NEW KJV PUZZLES"), ("22 pt", "GRID LETTERS"), ("15×15", "ROOMY GRIDS")],
        "four": {"howto": 7, "gentle": 13, "challenging": 80, "answers": 120},
        "single": 40,
        "gpt": BIBLE / "aplus/gpt",
    },
}
CHART_PAIR = ("wordsearch", "bible")   # same author: each book's chart shows both


def gpt_art(cfg: dict, name: str) -> Path | None:
    """Text-free ChatGPT photo for this slot (header, tile1-3, life), if the book has one."""
    if "gpt" not in cfg:
        return None
    path = cfg["dir"] / cfg["gpt"] / f"{name}.png"
    return path if path.exists() else None


def photo_tile(big: str, label: str, cfg: dict, art: Path) -> Image.Image:
    """Photo background with a soft panel carrying the number + short label."""
    w, h = target = size("square")
    im = cover_fit(Image.open(art).convert("RGB"), target).convert("RGBA")
    pw, ph = int(w * 0.74), int(h * 0.46)
    x0, y0 = (w - pw) // 2, int(h * 0.47)
    shadow = Image.new("RGBA", target, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([x0 + 6, y0 + 10, x0 + pw + 6, y0 + ph + 10], 28, fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, shadow.filter(ImageFilter.GaussianBlur(12)))
    panel = Image.new("RGBA", target, (0, 0, 0, 0))
    r, g, b = Image.new("RGB", (1, 1), cfg["panel"]).getpixel((0, 0))
    ImageDraw.Draw(panel).rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 28, fill=(r, g, b, 236),
                                            outline=cfg["accent"], width=5)
    im = Image.alpha_composite(im, panel).convert("RGB")
    d = ImageDraw.Draw(im)
    big_font, _ = fit_text(d, big, "Montserrat-Black.ttf", int(pw * 0.86), 1, int(ph * 0.48))
    d.text((w / 2, y0 + ph * 0.38), big, font=big_font, fill=cfg["accent"], anchor="mm")
    lab_font, lines = fit_text(d, label, "Montserrat-Bold.ttf", int(pw * 0.86), 2, int(ph * 0.13))
    y = y0 + ph * (0.78 if len(lines) == 1 else 0.72)
    for ln in lines:
        d.text((w / 2, y), ln, font=lab_font, fill=cfg["ink"], anchor="mm")
        y += lab_font.size * 1.2
    return im


def life_with_page(art: Path, pdf: Path, page: int) -> Image.Image:
    """Lifestyle photo with a real interior page shown as a tilted card, lower right."""
    w, h = target = size("square")
    im = cover_fit(Image.open(art).convert("RGB"), target, 0.45).convert("RGBA")
    card_side = int(w * 0.46)
    card = page_square(pdf, page, (card_side, card_side))
    border = max(6, card_side // 40)
    framed = Image.new("RGBA", (card_side + 2 * border, card_side + 2 * border), (255, 255, 255, 255))
    framed.paste(card, (border, border))
    framed = framed.rotate(4, resample=Image.BICUBIC, expand=True)
    x, y = w - framed.width - int(w * 0.03), h - framed.height - int(h * 0.03)
    shadow = Image.new("RGBA", target, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 110), (x + 8, y + 12), framed.split()[3])
    im = Image.alpha_composite(im, shadow.filter(ImageFilter.GaussianBlur(10)))
    im.paste(framed, (x, y), framed)
    return im.convert("RGB")


def tile(big: str, label: str, cfg: dict) -> Image.Image:
    """Number + short label tile in the book's own colours (no sentences)."""
    w, h = target = size("square")
    im = Image.new("RGB", target, cfg["panel"])
    d = ImageDraw.Draw(im)
    d.rectangle([14, 14, w - 15, h - 15], outline=cfg["accent"], width=6)
    big_font, _ = fit_text(d, big, "Montserrat-Black.ttf", int(w * 0.78), 1, int(h * 0.30))
    d.text((w / 2, h * 0.44), big, font=big_font, fill=cfg["accent"], anchor="mm")
    d.line([(w * 0.3, h * 0.62), (w * 0.7, h * 0.62)], fill=cfg["ink"], width=3)
    lab_font, lines = fit_text(d, label, "Montserrat-Bold.ttf", int(w * 0.82), 2, int(h * 0.075))
    y = h * (0.73 if len(lines) == 1 else 0.70)
    for ln in lines:
        d.text((w / 2, y), ln, font=lab_font, fill=cfg["ink"], anchor="mm")
        y += lab_font.size * 1.25
    return im


def header(cfg: dict) -> Image.Image:
    """Text-free cover art, faded panel on the left with headline + book mockup."""
    w, h = target = size("header")
    frac = 0.50
    art = gpt_art(cfg, "header")
    scene = cover_fit(Image.open(art or cfg["art"]).convert("RGB"), target, 0.5 if art else cfg["art_focus"])
    im = fade_panel(scene, cfg["panel"], frac)
    d = ImageDraw.Draw(im)
    x0, text_w = int(w * 0.045), int(w * frac * 0.80)
    fnt, lines = fit_text(d, cfg["headline"], "PlayfairDisplay.ttf", text_w, 2, int(h * 0.085))
    if fnt.size < h * 0.062:
        fnt, lines = fit_text(d, cfg["headline"], "PlayfairDisplay.ttf", text_w, 3, int(h * 0.085))
    y = int(h * 0.07)
    for ln in lines:
        d.text((x0, y), ln, font=fnt, fill=cfg["accent"])
        y += int(fnt.size * 1.15)
    y += int(fnt.size * 0.22) + int(h * 0.02)
    d.rectangle([x0, y, x0 + int(w * 0.08), y + max(4, h // 160)], fill=cfg["accent"])
    y += int(h * 0.035)
    sfnt, slines = fit_text(d, cfg["sub"], "Montserrat-Bold.ttf", text_w, 2, int(h * 0.032))
    for ln in slines:
        d.text((x0, y), ln, font=sfnt, fill=cfg["ink"])
        y += int(sfnt.size * 1.4)
    mock = book_mockup(cfg["cover"], int(h - y - h * 0.04))
    im.paste(mock, (x0 - mock.height // 14, y - mock.height // 30), mock)
    return im


def build(name: str) -> dict[str, Image.Image]:
    cfg = BOOKS[name]
    pdf = cfg["pdf"]
    images = {"m1-header": header(cfg)}
    for i, (big, label) in enumerate(cfg["tiles"], 1):
        art = gpt_art(cfg, f"tile{i}")
        images[f"m2-tile-{i}"] = photo_tile(big, label, cfg, art) if art else tile(big, label, cfg)
    for key, page in cfg["four"].items():
        images[f"m3-page-{key}"] = page_square(pdf, page, size("four"))
    life = gpt_art(cfg, "life")
    images["m4-page-large"] = (life_with_page(life, pdf, cfg["single"]) if life
                               else page_square(pdf, cfg["single"], size("square")))
    if name in CHART_PAIR:
        for other in CHART_PAIR:
            images[f"m5-chart-{other}"] = contain(Image.open(BOOKS[other]["cover"]).convert("RGB"),
                                                  size("chart"), pad=0.02)
    return images


def main(names: list[str]) -> None:
    for name in names or list(BOOKS):
        out = BOOKS[name]["dir"] / "aplus"
        out.mkdir(exist_ok=True)
        images = build(name)
        for key, im in images.items():
            im.convert("RGB").save(out / f"{key}.jpg", quality=JPEG_QUALITY)
        contact_sheet(images).save(out / "_contact.jpg", quality=80)
        print(f"{name}: {len(images)} images -> {out}")


if __name__ == "__main__":
    unknown = set(sys.argv[1:]) - BOOKS.keys()
    if unknown:
        sys.exit(f"unknown book(s): {', '.join(sorted(unknown))}; choose from {', '.join(BOOKS)}")
    main(sys.argv[1:])
