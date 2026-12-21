"""Code-drawn grayscale line diagrams (300 DPI) for the B&W interior.

    python3 -m tools.diagrams          # writes art/diagrams/*.png

Filled into prose at build time via {{DIAGRAM_<KEY>}} (see generate_book.py).
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BOOK = Path(__file__).resolve().parent.parent
OUT = BOOK / "art" / "diagrams"
FONTS = BOOK.parent.parent / "fonts"
DPI = 300
INK, MID, LIGHT, PAPER = 30, 120, 225, 255
LINE = 6  # px at 300 DPI = 0.02 in
TEXT_WIDTH_IN = 7.25  # 8.5 in trim - 0.75 inside - 0.5 outside; diagrams print full width at 300 DPI

DIAGRAMS: dict[str, dict] = {
    "ladder": {"width_in": TEXT_WIDTH_IN, "height_in": 3.0, "alt": "The build-up ladder: a few days, two weeks, three months, up to one year"},
    "shelf": {"width_in": TEXT_WIDTH_IN, "height_in": 4.35, "alt": "Shelf layout: light items on top, cans in front-to-back rows, buckets on the bottom shelf"},
    "bucket": {"width_in": TEXT_WIDTH_IN, "height_in": 4.0, "alt": "A food-grade bucket packed with a sealed bag, oxygen absorbers for dry foods, and a label"},
}


def _font(size_pt: float, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "Montserrat-Bold.ttf" if bold else "Montserrat-Medium.ttf"
    return ImageFont.truetype(str(FONTS / name), int(size_pt * DPI / 72))


def _canvas(key: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    d = DIAGRAMS[key]
    im = Image.new("L", (int(d["width_in"] * DPI), int(d["height_in"] * DPI)), PAPER)
    return im, ImageDraw.Draw(im)


def _centered(dr: ImageDraw.ImageDraw, cx: float, y: float, text: str, font) -> None:
    w = dr.textlength(text, font=font)
    dr.text((cx - w / 2, y), text, font=font, fill=INK)


def _arrow(dr: ImageDraw.ImageDraw, x0: float, y0: float, x1: float, y1: float) -> None:
    dr.line((x0, y0, x1, y1), fill=INK, width=LINE)
    s = 1 if x1 >= x0 else -1
    dr.polygon([(x1, y1), (x1 - s * 30, y1 - 18), (x1 - s * 30, y1 + 18)], fill=INK)


def ladder() -> Image.Image:
    im, dr = _canvas("ladder")
    W, H = im.size
    rungs = [("A few days", "little cooking"), ("2 weeks", "add staples"),
             ("3 months", "bulk + rotation"), ("Up to 1 year", "containers + plan")]
    n, base, top = len(rungs), H - 90, 120
    step_w = (W - 120) / n
    big, small = _font(11, bold=True), _font(8.5)
    for i, (label, sub) in enumerate(rungs):
        x0 = 60 + i * step_w
        y0 = base - (i + 1) * (base - top) / n
        dr.rectangle((x0, y0, x0 + step_w - 16, base), fill=LIGHT if i % 2 else 240, outline=INK, width=LINE)
        _centered(dr, x0 + step_w / 2 - 8, y0 + 24, label, big)
        _centered(dr, x0 + step_w / 2 - 8, y0 + 24 + big.size * 1.3, sub, small)
    dr.line((40, base, W - 40, base), fill=INK, width=LINE)
    _arrow(dr, 80, 70, W - 120, 70)
    dr.text((80, 6), "Climb one rung at a time", font=small, fill=MID)
    return im


def shelf() -> Image.Image:
    im, dr = _canvas("shelf")
    W, H = im.size
    left, right, top, bottom = 60, int(W * 0.66), 40, H - 100
    big, small = _font(9.5, bold=True), _font(8.5)
    levels = [("TOP", "Light items you use often", "pasta, oats, crackers, spices"),
              ("EYE LEVEL", "Cans in rows, front to back", "one kind of food per row"),
              ("BOTTOM", "Heavy buckets, off the floor", "rice, flour, beans, sugar")]
    h = (bottom - top) / len(levels)
    for i, (tag, line1, line2) in enumerate(levels):
        y0, y1 = top + i * h, top + (i + 1) * h
        dr.rectangle((left, y0, right, y1), outline=INK, width=LINE)
        if i == 0:      # boxes
            for k in range(6):
                bx = left + 30 + k * 150
                dr.rectangle((bx, y1 - 190 + (k % 2) * 30, bx + 110, y1 - 8), fill=LIGHT, outline=INK, width=4)
        elif i == 1:    # cans seen from the front, with an arrow front -> back
            for k in range(8):
                cx = left + 70 + k * 120
                dr.ellipse((cx - 45, y1 - 170, cx + 45, y1 - 140), outline=INK, width=4)
                dr.rectangle((cx - 45, y1 - 155, cx + 45, y1 - 8), fill=LIGHT, outline=INK, width=4)
        else:           # buckets on a board
            dr.rectangle((left + 10, y1 - 30, right - 10, y1 - 8), fill=MID)
            for k in range(4):
                bx = left + 50 + k * 230
                dr.polygon([(bx, y1 - 240), (bx + 180, y1 - 240), (bx + 160, y1 - 30), (bx + 20, y1 - 30)],
                           fill=LIGHT, outline=INK)
                dr.rectangle((bx - 10, y1 - 262, bx + 190, y1 - 240), fill=INK)
        tx = right + 40
        dr.text((tx, y0 + 30), tag, font=small, fill=MID)
        dr.text((tx, y0 + 30 + small.size * 1.4), line1, font=big, fill=INK)
        dr.text((tx, y0 + 30 + small.size * 1.4 + big.size * 1.3), line2, font=small, fill=INK)
    note = _font(8.5, bold=True)
    dr.text((left, bottom + 20), "New food goes to the BACK.  Take from the FRONT.", font=note, fill=INK)
    return im


def bucket() -> Image.Image:
    im, dr = _canvas("bucket")
    W, H = im.size
    bx0, bx1, by0, by1 = 160, 760, 150, H - 70
    # bucket body (slight taper) and lid
    dr.polygon([(bx0, by0), (bx1, by0), (bx1 - 50, by1), (bx0 + 50, by1)], fill=PAPER, outline=INK)
    dr.line([(bx0, by0), (bx0 + 50, by1), (bx1 - 50, by1), (bx1, by0)], fill=INK, width=LINE)
    dr.rectangle((bx0 - 25, by0 - 45, bx1 + 25, by0), fill=INK)
    # bag inside, folded over at the top, with food fill
    dr.rectangle((bx0 + 70, by0 + 60, bx1 - 70, by1 - 30), fill=LIGHT, outline=MID, width=4)
    dr.rectangle((bx0 + 70, by0 + 60, bx1 - 70, by0 + 110), fill=PAPER, outline=MID, width=4)
    for k in range(3):          # oxygen absorber packets near the top of the food
        px = bx0 + 150 + k * 140
        dr.rectangle((px, by0 + 250, px + 90, by0 + 310), fill=PAPER, outline=INK, width=4)
    # label on the bucket front
    dr.rectangle((bx0 + 170, by1 - 220, bx1 - 170, by1 - 110), fill=PAPER, outline=INK, width=4)
    lab = _font(8, bold=True)
    _centered(dr, (bx0 + bx1) / 2, by1 - 205, "RICE", lab)
    _centered(dr, (bx0 + bx1) / 2, by1 - 205 + lab.size * 1.3, "filled 12/26", _font(8))
    callouts = [(by0 - 25, "Lid sealed tight", "food-grade bucket and lid"),
                (by0 + 85, "Bag sealed inside", "keeps out air and moisture"),
                (by0 + 280, "Oxygen absorbers", "DRY foods only (Chapter 6)"),
                (by1 - 165, "Label every container", "contents + fill date")]
    big, small = _font(9.5, bold=True), _font(8.5)
    for y, t1, t2 in callouts:
        dr.line((bx1 - 40, y, bx1 + 140, y), fill=INK, width=4)
        dr.ellipse((bx1 - 52, y - 12, bx1 - 28, y + 12), fill=INK)
        dr.text((bx1 + 160, y - big.size * 0.8), t1, font=big, fill=INK)
        dr.text((bx1 + 160, y - big.size * 0.8 + big.size * 1.25), t2, font=small, fill=INK)
    return im


DRAW = {"ladder": ladder, "shelf": shelf, "bucket": bucket}


def build_all(out: Path = OUT) -> dict[str, Path]:
    out.mkdir(parents=True, exist_ok=True)
    paths = {}
    for key in DIAGRAMS:
        p = out / f"{key}.png"
        DRAW[key]().save(p, dpi=(DPI, DPI))
        paths[key] = p
    return paths


def image_md(key: str, out: Path = OUT) -> str:
    """Paths are book-relative (like art/raw/ in the series) so the PDF and DOCX builds resolve them the same way."""
    d = DIAGRAMS[key]
    png = out / f"{key}.png"
    src = png.relative_to(BOOK) if png.is_relative_to(BOOK) else png
    return f'::: {{.diagram}}\n![{d["alt"]}]({src.as_posix()}){{width=100%}}\n:::\n'


if __name__ == "__main__":
    for k, p in build_all(Path(sys.argv[1]) if len(sys.argv) > 1 else OUT).items():
        print(k, p)
