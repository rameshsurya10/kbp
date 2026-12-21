"""Paperback wrap + thumbnail for Logic Grid Puzzles for Adults (Book 1).

Art: cover/front-art.png, a text-free ChatGPT 3D render (AI-generated; disclose on KDP) in ChatGPT's
recommended "Colorful Brain Challenge" style: yellow ground, glossy logic grid, floating cubes.
Every word is drawn live at 300 DPI.

KDP geometry: 8.5 x 11 trim, 0.125 in bleed, B&W interior on white paper
-> spine = pages x 0.002252 in. Page count is read from the built interior PDF.

Copy rules (account posture): true counts only (120 puzzles: 30/40/30/20); no superlatives,
no health or "brain power" promises; the cover subtitle is the KDP subtitle's opening words;
no barcode box (KDP adds its own bottom-right of the back; that zone is kept clear and audited).

    python3 cover/cover_wrap.py
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

COVER = Path(__file__).resolve().parent
BOOK = COVER.parent
FONTS = BOOK.parent.parent / "fonts"
OUT = BOOK / "output"
INTERIOR = OUT / "LogicGrid-Book1-Interior.pdf"
SLUG = "LogicGrid-Book1"

DPI = 300
TW, TH = round(8.5 * DPI), round(11 * DPI)
B = round(0.125 * DPI)
MARGIN = round(0.5 * DPI)               # front live text inside trim
EDGE = round(0.375 * DPI)               # back text from trim edges
IN_PER_PAGE = 0.002252                  # B&W, white paper
SPINE_END = round(0.40 * DPI)           # KDP min 0.375 in from trimmed top/bottom
SPINE_FOLD = round(0.0625 * DPI) + 6
BARCODE = (round(2.4 * DPI), round(1.6 * DPI))
BARCODE_INSET = round(0.25 * DPI)
EBOOK_W = 1600

WHITE = (255, 255, 255)
TITLE_LINES = ("LOGIC GRID", "PUZZLES")


@dataclass(frozen=True)
class Style:
    """One cover look: its ChatGPT art (cover/concepts/) and the colors every panel uses."""
    art: Path
    focus: float                        # vertical crop focus of the art on the front
    title1: tuple                       # "LOGIC GRID"
    title2: tuple                       # "PUZZLES"
    title_shadow: tuple
    pill_bg: tuple                      # FOR ADULTS pill
    pill_fg: tuple
    badge_bg: tuple
    badge_fg: tuple
    badge_sub: tuple                    # EASY TO EXPERT
    base: tuple                         # front base band, back and spine background
    rule: tuple                         # thin rules on the front base
    accent: tuple                       # second subtitle line, back headings, spine author


ART_DIR = COVER / "concepts"
STYLES = {
    "A-yellow": Style(ART_DIR / "art-A-yellow.png", 0.55, (23, 37, 84), (255, 112, 67), WHITE,
                      (23, 37, 84), (255, 212, 59), (255, 112, 67), WHITE, (23, 37, 84),
                      (23, 37, 84), (255, 112, 67), (255, 212, 59)),
    "B-midnight": Style(ART_DIR / "art-B-midnight.png", 0.55, WHITE, (53, 214, 232), (0, 0, 0),
                        (255, 159, 67), (20, 43, 74), (255, 159, 67), WHITE, (20, 43, 74),
                        (12, 26, 46), (53, 214, 232), (53, 214, 232)),
    "C-detective": Style(ART_DIR / "art-C-detective.png", 0.55, WHITE, (255, 212, 59), (40, 10, 70),
                         (32, 201, 176), WHITE, (255, 212, 59), (75, 30, 122), (75, 30, 122),
                         (45, 15, 80), (255, 212, 59), (255, 212, 59)),
}
ACTIVE_STYLE = "A-yellow"   # colored concepts only; the chosen photo cover is built by photo_cover.py
S = STYLES[ACTIVE_STYLE]
BAND = "FOR ADULTS"
BADGE = ("120", "PUZZLES", "EASY TO EXPERT")
SUBTITLE = ("120 Original Brain Teasers from Easy to Expert", "with a Step-by-Step Solving Guide and Full Answers")
AUTHOR = "HOLLIS GRANT"

HEADLINE = "Pour a coffee. Pick up a pencil."
BLURB = ("Each puzzle is a small mystery: a short story, a handful of clues and a grid. Work out who baked "
         "which pie, who caught the biggest fish, or who sat where at the corner diner, using nothing but "
         "careful reasoning.")
BULLETS = [
    "120 original logic grid puzzles: 30 Easy, 40 Medium, 30 Hard and 20 Expert",
    "Every puzzle has exactly one solution and can be solved by logic alone, with no guessing",
    "A How to Solve guide with a fully worked example",
    "Large 8.5 x 11 pages with roomy grids for pencil marks",
    "Hard and Expert puzzles each get a two-page spread with a large grid",
    "Full answers at the back of the book",
]


# ---------- helpers ----------
def sans(size: int, weight: str = "Montserrat-Bold.ttf") -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / weight), size)


def wrap(text: str, f, max_w: int) -> list[str]:
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def fit(text: str, maker, size: int, max_w: int):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    f = maker(size)
    while d.textlength(text, font=f) > max_w:
        size -= 4
        f = maker(size)
    return f


def centered(d, y, text, f, fill, x0, x1, boxes, shadow=None) -> int:
    """Draw text centred in [x0, x1] with its glyph top at y; return the glyph bottom."""
    bb = d.textbbox((0, 0), text, font=f)
    x = x0 + (x1 - x0 - (bb[2] - bb[0])) / 2 - bb[0]
    ty = y - bb[1]
    if shadow:
        d.text((x + 8, ty + 10), text, font=f, fill=shadow)
    d.text((x, ty), text, font=f, fill=fill)
    box = d.textbbox((x, ty), text, font=f)
    boxes.append(box)
    return box[3]


def cover_crop(im: Image.Image, w: int, h: int, focus_y: float) -> Image.Image:
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = round((im.height - h) * focus_y)
    return im.crop((x, y, x + w, y + h))


# ---------- panels ----------
def front(bleed_top: int = 0, bleed_bottom: int = 0, bleed_outer: int = 0) -> tuple[Image.Image, list]:
    """Front cover; with bleed args it is drawn larger and the trim origin is offset."""
    W, H = TW + bleed_outer, TH + bleed_top + bleed_bottom
    oy = bleed_top
    im = cover_crop(Image.open(S.art).convert("RGB"), W, H, focus_y=S.focus)
    d = ImageDraw.Draw(im)
    boxes: list = []
    x0, x1 = MARGIN, TW - MARGIN
    black = lambda s: sans(s, "Montserrat-Black.ttf")       # noqa: E731

    y = oy + 170
    for text, color in zip(TITLE_LINES, (S.title1, S.title2)):
        f = fit(text, black, 420, x1 - x0)
        y = centered(d, y, text, f, color, x0, x1, boxes, shadow=S.title_shadow) + 60
    # navy pill: FOR ADULTS
    pf = black(120)
    bb = d.textbbox((0, 0), BAND, font=pf)
    pw, ph = (bb[2] - bb[0]) + 200, (bb[3] - bb[1]) + 90
    px = (TW - pw) // 2
    d.rounded_rectangle((px, y, px + pw, y + ph), radius=ph // 2, fill=S.pill_bg)
    centered(d, y + 45, BAND, pf, S.pill_fg, px, px + pw, boxes)
    pill_bottom = y + ph

    # coral badge, left, below the pill (over plain yellow)
    r = 300
    cx, cy = MARGIN + r + 10, pill_bottom + r + 70
    d.ellipse((cx - r + 12, cy - r + 16, cx + r + 12, cy + r + 16), fill=(205, 160, 30))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=S.badge_bg)
    d.ellipse((cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26), outline=S.badge_fg, width=8)
    ty = cy - 215
    ty = centered(d, ty, BADGE[0], black(210), S.badge_fg, cx - r, cx + r, boxes) + 24
    ty = centered(d, ty, BADGE[1], black(84), S.badge_fg, cx - r, cx + r, boxes) + 22
    centered(d, ty, BADGE[2], black(40), S.badge_sub, cx - r, cx + r, boxes)

    # navy base band with subtitle and author
    f1 = fit(SUBTITLE[0], black, 72, x1 - x0)
    f2 = fit(SUBTITLE[1], lambda s: sans(s, "Montserrat-Bold.ttf"), 58, x1 - x0)
    base_top = oy + TH - MARGIN - 470
    d.rectangle((0, base_top - 70, W, H), fill=S.base)
    d.rectangle((0, base_top - 70, W, base_top - 56), fill=S.rule)
    y = centered(d, base_top, SUBTITLE[0], f1, WHITE, x0, x1, boxes) + 30
    y = centered(d, y, SUBTITLE[1], f2, S.accent, x0, x1, boxes) + 60
    d.rectangle((TW // 2 - 420, y, TW // 2 + 420, y + 5), fill=S.rule)
    centered(d, y + 50, AUTHOR, black(130), WHITE, x0, x1, boxes)
    return im, boxes


def back_panel() -> tuple[Image.Image, list]:
    im = Image.new("RGB", (TW + B, TH + 2 * B), S.base)
    d = ImageDraw.Draw(im)
    boxes: list = []
    x0, x1 = B + EDGE + 60, B + TW - EDGE - 60
    y = B + EDGE + 90
    y = centered(d, y, HEADLINE.upper(), fit(HEADLINE.upper(), lambda z: sans(z, "Montserrat-Black.ttf"), 120, x1 - x0), S.accent, x0, x1, boxes) + 80
    fb = sans(56, "Montserrat-Medium.ttf")
    for line in wrap(BLURB, fb, x1 - x0):
        d.text((x0, y), line, font=fb, fill=WHITE)
        boxes.append(d.textbbox((x0, y), line, font=fb))
        y += 84
    y += 70
    head = "INSIDE THIS BOOK"
    d.text((x0, y), head, font=sans(64, "Montserrat-Black.ttf"), fill=S.accent)
    boxes.append(d.textbbox((x0, y), head, font=sans(64, "Montserrat-Black.ttf")))
    y += 115
    fl = sans(52, "Montserrat-Medium.ttf")
    for b in BULLETS:
        d.rectangle((x0 + 8, y + 18, x0 + 38, y + 48), fill=S.accent)
        for line in wrap(b, fl, x1 - x0 - 80):
            d.text((x0 + 70, y), line, font=fl, fill=WHITE)
            boxes.append(d.textbbox((x0 + 70, y), line, font=fl))
            y += 72
        y += 26
    # photo strip: the puzzle sheet from the same picture, left of the barcode zone
    y += 40
    bx0 = B + TW - BARCODE_INSET - BARCODE[0]
    sx1 = bx0 - 80
    sh = B + TH - EDGE - y
    assert sh > 500, "back copy leaves no room for the photo strip"
    strip = cover_crop(Image.open(S.art).convert("RGB"), sx1 - x0, sh, focus_y=0.75)
    d.rectangle((x0 - 12, y - 12, sx1 + 12, y + sh + 12), fill=S.accent)
    im.paste(strip, (x0, y))
    return im, boxes


def spine_panel(sw: int) -> tuple[Image.Image, tuple[int, int]]:
    """Returns the spine and the measured (top, bottom) clearance of its text from the trim, in px."""
    im = Image.new("RGB", (sw, TH + 2 * B), S.base)
    title, author = "LOGIC GRID PUZZLES FOR ADULTS", "GRANT"
    run = TH - 2 * SPINE_END
    size = round((sw - 2 * SPINE_FOLD) * 0.9)
    d = ImageDraw.Draw(im)
    while True:
        tf, af = sans(size, "Montserrat-Black.ttf"), sans(round(size * 0.85), "Montserrat-Black.ttf")
        tl, al = d.textlength(title, font=tf), d.textlength(author, font=af)
        if tl + al + 150 <= run:
            break
        size -= 2
    strip = Image.new("RGB", (run, sw), S.base)
    sd = ImageDraw.Draw(strip)
    tb = sd.textbbox((0, 0), title, font=tf)
    sd.text((0, (sw - (tb[3] - tb[1])) / 2 - tb[1]), title, font=tf, fill=WHITE)
    ab = sd.textbbox((0, 0), author, font=af)
    sd.text((run - al, (sw - (ab[3] - ab[1])) / 2 - ab[1]), author, font=af, fill=S.accent)
    rot = strip.rotate(-90, expand=True)
    im.paste(rot, (0, B + SPINE_END))
    bg = Image.new("RGB", (1, 1), S.base).convert("L").getpixel((0, 0))
    bb = Image.eval(rot.convert("L"), lambda v: 255 if v != bg else 0).getbbox()
    return im, (SPINE_END + bb[1], TH - (SPINE_END + bb[3]))


def page_count() -> int:
    info = subprocess.run(["pdfinfo", str(INTERIOR)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info).group(1))


def concept_sheet() -> Path:
    """Front of every style at full size and at Amazon-thumbnail size, side by side."""
    global S
    fronts = []
    for key, st in STYLES.items():
        S = st
        fr, _ = front()
        fr.convert("RGB").resize((TW // 3, TH // 3), Image.LANCZOS).save(ART_DIR / f"front-{key}.jpg", quality=90)
        fronts.append(fr)
    w, h = TW // 3, TH // 3
    sheet = Image.new("RGB", (len(fronts) * (w + 40) + 40, h + 330), WHITE)
    for i, fr in enumerate(fronts):
        x = 40 + i * (w + 40)
        sheet.paste(fr.resize((w, h), Image.LANCZOS), (x, 30))
        sheet.paste(fr.resize((150, round(150 * TH / TW)), Image.LANCZOS), (x + (w - 150) // 2, h + 60))
    out = ART_DIR / "concept-sheet.jpg"
    sheet.save(out, quality=90)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--concepts", action="store_true", help="render every style's front side by side")
    if ap.parse_args().concepts:
        print(concept_sheet())
        return 0
    pages = page_count()
    spine_in = round(pages * IN_PER_PAGE, 4)
    sw = round(spine_in * DPI)
    back, back_boxes = back_panel()
    spine, (sp_top, sp_bot) = spine_panel(sw)
    fr, front_boxes = front(bleed_top=B, bleed_bottom=B, bleed_outer=B)
    W, H = round((2 * 8.5 + spine_in + 0.25) * DPI), round(11.25 * DPI)
    wrap_img = Image.new("RGB", (back.width + sw + fr.width, H), WHITE)
    wrap_img.paste(back, (0, 0))
    wrap_img.paste(spine, (back.width, 0))
    wrap_img.paste(fr, (back.width + sw, 0))
    wrap_img = wrap_img.crop((0, 0, W, H))

    bx1, by1 = B + TW - BARCODE_INSET, B + TH - BARCODE_INSET
    zone = wrap_img.crop((bx1 - BARCODE[0], by1 - BARCODE[1], bx1, by1)).getcolors(1 << 20)
    front_ok = all(MARGIN - 2 <= bx[0] and bx[2] <= TW - MARGIN + 2 and B + MARGIN <= bx[1] and bx[3] <= B + TH - MARGIN
                   for bx in front_boxes)
    back_ok = all(B + EDGE <= bx[0] and bx[2] <= B + TW - EDGE and bx[3] <= B + TH - EDGE for bx in back_boxes)
    spine_ok = min(sp_top, sp_bot) >= round(0.375 * DPI)
    report = {
        "pages": pages, "spine_in": spine_in, "spine_px": sw,
        "full_in": [round(W / DPI, 4), round(H / DPI, 4)], "size_px": [W, H],
        "barcode_zone_clear": zone is not None and len(zone) == 1,
        "front_text_inside_0.5in": front_ok,
        "back_text_inside_0.375in": back_ok,
        "spine_text_clearance_in": [round(sp_top / DPI, 3), round(sp_bot / DPI, 3)],
        "spine_clearance_ok": spine_ok,
    }
    OUT.mkdir(exist_ok=True)
    wrap_img.save(OUT / f"{SLUG}-Cover-Wrap.pdf", resolution=DPI)
    wrap_img.resize((W // 4, H // 4), Image.LANCZOS).save(OUT / f"{SLUG}-Cover-Wrap-preview.jpg", quality=88)
    thumb, _ = front()
    thumb.resize((EBOOK_W, round(EBOOK_W * TH / TW)), Image.LANCZOS).save(
        OUT / f"{SLUG}-Cover-Front.jpg", quality=92, dpi=(DPI, DPI))
    (OUT / "cover-audit.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return 0 if all([report["barcode_zone_clear"], front_ok, back_ok, spine_ok]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
