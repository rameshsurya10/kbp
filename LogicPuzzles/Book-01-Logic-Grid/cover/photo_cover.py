"""Photo cover: the table photo untouched, with type set in its empty wooden space (user's direction 2026-12-11:
"don't add any color, just the text at the top empty space"). The back continues the same wood, with no panels.

    python3 cover/photo_cover.py                 # build the wrap with ACTIVE_TITLE
    python3 cover/photo_cover.py --concepts      # front of every title design + the back, side by side

Shared geometry, copy and audits come from cover_wrap.py.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from cover_wrap import (AUTHOR, B, BARCODE, BARCODE_INSET, BAND, BLURB, BULLETS, DPI, EBOOK_W, EDGE, FONTS,
                        HEADLINE, IN_PER_PAGE, MARGIN, OUT, SLUG, SPINE_END, SPINE_FOLD, SUBTITLE, TH, TW,
                        cover_crop, page_count, wrap)

COVER = Path(__file__).resolve().parent
ART = COVER / "concepts" / "table-photo-v1.png"
ANTON = COVER / "fonts" / "Anton-Regular.ttf"
WHITE = (255, 255, 255)
GOLD = (255, 200, 60)
SHADOW = (24, 12, 4)
WOOD_TOP = 0.40                  # fraction of the front trim that is empty wood (the type must stay above it)
ACTIVE_TITLE = "T2-bold"


def font(path: Path, size: int, var: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size)
    if var:
        f.set_variation_by_name(var)
    return f


def playfair(size, var="Black"):
    return font(FONTS / "PlayfairDisplay.ttf", size, var)


def playfair_i(size, var="Italic"):
    return font(FONTS / "PlayfairDisplay-Italic.ttf", size, var)


def mont(size, var="Bold"):
    return font(FONTS / "Montserrat.ttf", size, var)


def anton(size, var=None):
    return font(ANTON, size)


# ---------- type setting ----------
def text_layer(text: str, f, fill, tracking: int = 0) -> Image.Image:
    """Text as a tight RGBA layer; `tracking` adds letter-spacing in px."""
    probe = ImageDraw.Draw(Image.new("L", (1, 1)))
    if tracking:
        widths = [probe.textlength(ch, font=f) for ch in text]
        w = int(sum(widths) + tracking * (len(text) - 1)) + 8
    else:
        w = int(probe.textlength(text, font=f)) + 8
    asc, desc = f.getmetrics()
    layer = Image.new("RGBA", (w, asc + desc + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if tracking:
        x = 0.0
        for ch, cw in zip(text, widths):
            d.text((x, 0), ch, font=f, fill=fill)
            x += cw + tracking
    else:
        d.text((0, 0), text, font=f, fill=fill)
    return layer.crop(layer.getbbox())


def sized_to(text: str, maker, width: int, var=None, tracking: int = 0) -> ImageFont.FreeTypeFont:
    """Largest font whose rendered text is at most `width` px wide."""
    lo, hi = 10, 900
    while lo < hi:
        mid = (lo + hi + 1) // 2
        f = maker(mid, var) if var else maker(mid)
        if text_layer(text, f, WHITE, tracking).width <= width:
            lo = mid
        else:
            hi = mid - 1
    return maker(lo, var) if var else maker(lo)


def place(im: Image.Image, layer: Image.Image, y: int, x0: int, x1: int, boxes: list, blur: int = 12) -> int:
    """Centre `layer` between x0 and x1 at top y with a soft shadow; returns its bottom."""
    x = x0 + (x1 - x0 - layer.width) // 2
    if blur:
        a = Image.new("L", im.size, 0)
        a.paste(layer.getchannel("A").point(lambda v: v * 0.85), (x + 5, y + 7))
        im.paste(Image.new("RGB", im.size, SHADOW), (0, 0), a.filter(ImageFilter.GaussianBlur(blur)))
    im.paste(layer, (x, y), layer)
    boxes.append((x, y, x + layer.width, y + layer.height))
    return y + layer.height


def rule_pair(im, y, x0, x1, gap_w, color, boxes, thick=5):
    """Two short rules flanking a centred gap of gap_w px (around a letter-spaced label)."""
    d = ImageDraw.Draw(im)
    mid = (x0 + x1) // 2
    length = 150
    for a, b in ((mid - gap_w // 2 - 40 - length, mid - gap_w // 2 - 40), (mid + gap_w // 2 + 40, mid + gap_w // 2 + 40 + length)):
        d.rectangle((a, y, b, y + thick), fill=color)


# ---------- the three title designs ----------
def title_t1(im, oy, boxes):
    """Classic: spaced caps label, huge serif 'Puzzles', gold spaced tagline, italic subtitle."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 40
    lab = text_layer("LOGIC GRID", mont(165, "Bold"), WHITE, tracking=34)
    y = place(im, lab, y, x0, x1, boxes) + 20
    y = place(im, text_layer("Puzzles", sized_to("Puzzles", playfair, round(w * 0.86)), WHITE), y, x0, x1, boxes) + 50
    tag = text_layer(BAND, mont(66, "Bold"), GOLD, tracking=30)
    rule_pair(im, y + tag.height // 2 - 2, x0, x1, tag.width, GOLD, boxes)
    y = place(im, tag, y, x0, x1, boxes, blur=8) + 70
    for line in SUBTITLE:
        y = place(im, text_layer(line, playfair_i(64), WHITE), y, x0, x1, boxes, blur=8) + 22
    return place(im, text_layer(AUTHOR, mont(64, "SemiBold"), WHITE, tracking=22), y + 45, x0, x1, boxes, blur=8)


def title_t2(im, oy, boxes):
    """Bold: condensed caps block, both lines set to the same width, white over gold."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 30
    for text, color in (("LOGIC GRID", WHITE), ("PUZZLES", GOLD)):
        y = place(im, text_layer(text, sized_to(text, anton, round(w * 0.58)), color), y, x0, x1, boxes, blur=14) + 30
    tag = text_layer(BAND, mont(76, "Bold"), WHITE, tracking=40)
    rule_pair(im, y + 10 + tag.height // 2 - 2, x0, x1, tag.width, WHITE, boxes)
    y = place(im, tag, y + 10, x0, x1, boxes, blur=8) + 64
    for line, var in zip(SUBTITLE, ("SemiBold", "Medium")):
        y = place(im, text_layer(line, mont(58, var), WHITE), y, x0, x1, boxes, blur=8) + 20
    return place(im, text_layer(AUTHOR, mont(66, "Bold"), GOLD, tracking=24), y + 45, x0, x1, boxes, blur=8)


def title_t3(im, oy, boxes):
    """Elegant: all-serif, 'Logic Grid' upright, 'Puzzles' gold italic, small-caps sans details."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 30
    y = place(im, text_layer("Logic Grid", sized_to("Logic Grid", playfair, round(w * 0.82)), WHITE), y, x0, x1, boxes) + 10
    y = place(im, text_layer("Puzzles", sized_to("Puzzles", playfair_i, round(w * 0.62), "Black Italic"), GOLD),
              y, x0, x1, boxes) + 40
    y = place(im, text_layer("for Adults", playfair_i(92, "SemiBold Italic"), WHITE), y, x0, x1, boxes) + 60
    for line in SUBTITLE:
        y = place(im, text_layer(line.upper(), mont(40, "SemiBold"), WHITE, tracking=6), y, x0, x1, boxes, blur=8) + 22
    return place(im, text_layer(AUTHOR, playfair(64, "Bold"), WHITE, tracking=14), y + 45, x0, x1, boxes, blur=8)


TITLES = {"T1-serif": title_t1, "T2-bold": title_t2, "T3-elegant": title_t3}
HEAD_FONT = {"T1-serif": lambda s: playfair(s), "T2-bold": anton, "T3-elegant": lambda s: playfair(s)}


# ---------- panels ----------
def front(key: str, bleed_top=0, bleed_bottom=0, bleed_outer=0) -> tuple[Image.Image, list]:
    W, H = TW + bleed_outer, TH + bleed_top + bleed_bottom
    im = cover_crop(Image.open(ART).convert("RGB"), W, H, focus_y=0.25)
    boxes: list = []
    bottom = TITLES[key](im, bleed_top, boxes)
    if bottom > bleed_top + TH * WOOD_TOP + 60:
        raise SystemExit(f"{key}: type runs past the empty wood ({(bottom - bleed_top) / TH:.2f} of the height)")
    return im, boxes


def backdrop(w: int, h: int) -> Image.Image:
    """The front photo, mirrored, deeply blurred and dimmed: same light and wood, no seams, readable text."""
    src = cover_crop(Image.open(ART).convert("RGB"), w, h, focus_y=0.25).transpose(Image.FLIP_LEFT_RIGHT)
    return ImageEnhance.Brightness(src.filter(ImageFilter.GaussianBlur(45))).enhance(0.48)


def back_panel(key: str) -> tuple[Image.Image, list]:
    im = backdrop(TW + B, TH + 2 * B)
    boxes: list = []
    x0, x1 = B + EDGE + 70, B + TW - EDGE - 70
    y = B + EDGE + 120
    heads = [h if h.endswith(".") else h + "." for h in HEADLINE.split(". ")]
    if key == "T2-bold":
        heads = [h.upper() for h in heads]
    hf = min((sized_to(h, HEAD_FONT[key], round((x1 - x0) * 0.9)) for h in heads), key=lambda f: f.size)
    for h, color in zip(heads, (WHITE, GOLD)):
        y = place(im, text_layer(h, hf, color), y, x0, x1, boxes) + 24
    y += 70
    d = ImageDraw.Draw(im)
    fb = mont(60, "Medium")
    for line in wrap(BLURB, fb, x1 - x0):
        y = place(im, text_layer(line, fb, WHITE), y, x0, x1, boxes, blur=6) + 28
    y += 80
    tag = text_layer("INSIDE THIS BOOK", mont(58, "Bold"), GOLD, tracking=24)
    rule_pair(im, y + tag.height // 2 - 2, x0, x1, tag.width, GOLD, boxes)
    y = place(im, tag, y, x0, x1, boxes, blur=6) + 80
    fl = mont(56, "Medium")
    for b in BULLETS:
        lines = wrap(b, fl, x1 - x0 - 90)
        d.ellipse((x0 + 14, y + 18, x0 + 40, y + 44), fill=GOLD)
        for line in lines:
            lay = text_layer(line, fl, WHITE)
            im.paste(lay, (x0 + 80, y), lay)
            boxes.append((x0 + 80, y, x0 + 80 + lay.width, y + lay.height))
            y += 78
        y += 36
    # framed, sharp crop of the puzzle sheet, left of the barcode zone
    bx0 = B + TW - BARCODE_INSET - BARCODE[0]
    fx0, fx1 = x0, bx0 - 90
    fy0, fy1 = y + 40, B + TH - EDGE - 20
    assert fy1 - fy0 > 500, "back copy leaves no room for the photo"
    photo = cover_crop(Image.open(ART).convert("RGB"), fx1 - fx0, fy1 - fy0, focus_y=0.78)
    d.rectangle((fx0 - 14, fy0 - 14, fx1 + 14, fy1 + 14), fill=WHITE)
    im.paste(photo, (fx0, fy0))
    return im, boxes


def spine_panel(sw: int, bg: tuple, key: str) -> tuple[Image.Image, tuple[int, int]]:
    im = Image.new("RGB", (sw, TH + 2 * B), bg)
    title, author = "LOGIC GRID PUZZLES FOR ADULTS", "HOLLIS GRANT"
    run = TH - 2 * SPINE_END
    size = round((sw - 2 * SPINE_FOLD) * 0.62)
    probe = ImageDraw.Draw(im)
    while True:
        tf, af = mont(size, "Black"), mont(round(size * 0.8), "SemiBold")
        if probe.textlength(title, font=tf) + probe.textlength(author, font=af) + 160 <= run:
            break
        size -= 2
    strip = Image.new("RGB", (run, sw), bg)
    sd = ImageDraw.Draw(strip)
    for text, f, fill, right in ((title, tf, WHITE, False), (author, af, GOLD, True)):
        bb = sd.textbbox((0, 0), text, font=f)
        x = run - (bb[2] - bb[0]) - bb[0] if right else -bb[0]
        sd.text((x, (sw - (bb[3] - bb[1])) / 2 - bb[1]), text, font=f, fill=fill)
    rot = strip.rotate(-90, expand=True)
    im.paste(rot, (0, B + SPINE_END))
    ref = Image.new("RGB", (1, 1), bg).convert("L").getpixel((0, 0))
    bb = Image.eval(rot.convert("L"), lambda v: 255 if abs(v - ref) > 6 else 0).getbbox()
    return im, (SPINE_END + bb[1], TH - (SPINE_END + bb[3]))


def build(key: str) -> dict:
    pages = page_count()
    spine_in = round(pages * IN_PER_PAGE, 4)
    sw = round(spine_in * DPI)
    back, back_boxes = back_panel(key)
    edge = back.crop((back.width - 60, 0, back.width, back.height)).resize((1, 1), Image.BOX).getpixel((0, 0))
    bg = tuple(round(c * 0.8) for c in edge)          # spine = the back's own edge tone, a shade deeper
    spine, (sp_top, sp_bot) = spine_panel(sw, bg, key)
    fr, front_boxes = front(key, bleed_top=B, bleed_bottom=B, bleed_outer=B)
    W, H = round((2 * 8.5 + spine_in + 0.25) * DPI), round(11.25 * DPI)
    img = Image.new("RGB", (back.width + sw + fr.width, H), WHITE)
    for part, x in ((back, 0), (spine, back.width), (fr, back.width + sw)):
        img.paste(part, (x, 0))
    img = img.crop((0, 0, W, H))
    zx1, zy1 = B + TW - BARCODE_INSET, B + TH - BARCODE_INSET
    zone = (zx1 - BARCODE[0], zy1 - BARCODE[1], zx1, zy1)
    barcode_ok = not any(bx[0] < zone[2] and bx[2] > zone[0] and bx[1] < zone[3] and bx[3] > zone[1]
                         for bx in back_boxes)
    front_ok = all(MARGIN - 2 <= bx[0] and bx[2] <= TW - MARGIN + 2 and B + MARGIN <= bx[1] and bx[3] <= B + TH - MARGIN
                   for bx in front_boxes)
    back_ok = all(B + EDGE <= bx[0] and bx[2] <= B + TW - EDGE and bx[3] <= B + TH - EDGE for bx in back_boxes)
    spine_ok = min(sp_top, sp_bot) >= round(0.375 * DPI)
    report = {"title": key, "pages": pages, "spine_in": spine_in, "size_px": [W, H],
              "barcode_zone_free_of_text": barcode_ok, "front_text_inside_0.5in": front_ok,
              "back_text_inside_0.375in": back_ok,
              "spine_text_clearance_in": [round(sp_top / DPI, 3), round(sp_bot / DPI, 3)], "spine_clearance_ok": spine_ok}
    OUT.mkdir(exist_ok=True)
    img.save(OUT / f"{SLUG}-Cover-Wrap.pdf", resolution=DPI)
    img.resize((W // 4, H // 4), Image.LANCZOS).save(OUT / f"{SLUG}-Cover-Wrap-preview.jpg", quality=88)
    thumb, _ = front(key)
    thumb.resize((EBOOK_W, round(EBOOK_W * TH / TW)), Image.LANCZOS).save(
        OUT / f"{SLUG}-Cover-Front.jpg", quality=92, dpi=(DPI, DPI))
    (OUT / "cover-audit.json").write_text(json.dumps(report, indent=2))
    report["ok"] = all([barcode_ok, front_ok, back_ok, spine_ok])
    return report


def concept_sheet() -> Path:
    w, h = TW // 3, TH // 3
    panels = [front(k)[0] for k in TITLES] + [back_panel(ACTIVE_TITLE)[0].crop((B, B, B + TW, B + TH))]
    sheet = Image.new("RGB", (len(panels) * (w + 40) + 40, h + 330), WHITE)
    for i, p in enumerate(panels):
        x = 40 + i * (w + 40)
        sheet.paste(p.resize((w, h), Image.LANCZOS), (x, 30))
        if i < len(TITLES):
            sheet.paste(p.resize((150, round(150 * TH / TW)), Image.LANCZOS), (x + (w - 150) // 2, h + 60))
    out = COVER / "concepts" / "photo-title-sheet.jpg"
    sheet.save(out, quality=90)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--concepts", action="store_true")
    ap.add_argument("--title", choices=list(TITLES), default=ACTIVE_TITLE)
    a = ap.parse_args()
    if a.concepts:
        print(concept_sheet())
        return 0
    report = build(a.title)
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
