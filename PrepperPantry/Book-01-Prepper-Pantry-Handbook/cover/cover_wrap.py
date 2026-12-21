"""Paperback wrap + eBook cover for The Prepper Pantry Handbook (Plain Pantry Kitchen, Book 3).

Art: cover/front-art.png, a text-free ChatGPT image (AI-generated, disclose on KDP) in the
geometric style the user picked on 2026-12-08: white top, orange diagonal bands, dark teal
trapezoid with a pantry shelf. Every word is drawn live at 300 DPI by this script.

KDP geometry: 8.5 x 11 trim, 0.125 in bleed, B&W interior on white paper
-> spine = pages x 0.002252 in (re-confirm on kdp.amazon.com/cover-calculator).
Page count is read from the built interior PDF so the spine can't drift.

Copy rules (account posture): true counts only (100 recipes, ~80 chart rows, 5 worksheets);
no superlatives, no "tested", no fear marketing, no health or money promises; the cover
subtitle is the first clause of the KDP subtitle, word for word; no barcode/white box
(KDP adds its own bottom-right of the back; that zone is kept clear and audited).

    python3 cover/cover_wrap.py
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BOOK = Path(__file__).resolve().parent.parent
FONTS = BOOK.parent.parent / "fonts"
ART = Path(__file__).resolve().parent / "front-art.png"
OUT = BOOK / "output"
INTERIOR = OUT / "PrepperPantry-Book1-interior.pdf"
SLUG = "PrepperPantry-Book1"

DPI = 300
TW, TH = round(8.5 * DPI), round(11 * DPI)
B = round(0.125 * DPI)
MARGIN = round(0.5 * DPI)               # front live text inside trim (KDP min 0.25 in)
EDGE = round(0.375 * DPI)               # back text from trim edges
IN_PER_PAGE = 0.002252                  # B&W, white paper
SPINE_END = round(0.40 * DPI)           # KDP min 0.375 in from trimmed top/bottom; keep margin
SPINE_FOLD = round(0.0625 * DPI) + 6    # spine text from each fold
BARCODE = (round(2.4 * DPI), round(1.6 * DPI))
BARCODE_INSET = round(0.25 * DPI)
EBOOK_W = 1600

TEAL = (9, 93, 93)                      # sampled from the user's design (cover/concepts/user-approved-design-ref.png)
ORANGE = (243, 151, 29)
TITLE_ORANGE = (229, 93, 1)
WHITE = (255, 255, 255)
INK = (34, 52, 52)

TITLE_LINES = ("THE PREPPER", "PANTRY HANDBOOK")
COVER_SUBTITLE = "A Step-by-Step Plan to Build a 3-Month to 1-Year Food Supply on a Grocery Budget"
AUTHOR = "RUTH ANN HARLOW"
BADGE = "100 PANTRY RECIPES + SHELF-LIFE CHARTS"
SERIES = "PLAIN PANTRY KITCHEN · BOOK 3"

HEADLINE = "Store what you eat.\nEat what you store."
BLURB = ("A food supply only helps if it is still good when you need it. This handbook shows you how "
         "to build one a grocery trip at a time, store it so it keeps, and cook from it every week "
         "so nothing goes to waste.")
BULLETS = [
    "A build-up plan: a few days, two weeks, three months, up to one year",
    "How much to store per person, worked out from a 2,000-calorie day",
    "A Shelf-Life Chart for about 80 staples from USDA FoodKeeper data",
    "Water storage, can safety, containers, oxygen absorbers and pests",
    "A first-in, first-out rotation system and 5 printable worksheets",
    "100 recipes from shelf-stable staples, each listing the water it needs",
    "Calories, protein, carbs, fat and fiber per serving from USDA data",
]
DISCLAIMER = ("Storage times and safety guidance come from USDA, FDA, EPA, CDC and Ready.gov, cited in "
              "the book. Home canning is not covered. Nutrition values are estimates for the listed "
              "ingredients. This book is general information, not medical or dietary advice.")


# ---------- drawing helpers ----------
def font(name: str, size: int, var: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if var:
        try:
            f.set_variation_by_name(var)
        except (OSError, ValueError):
            pass
    return f








def sans(size, weight="Montserrat-Bold.ttf"):
    return font(weight, size)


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


def centered(d, y, text, f, fill, x0, x1, boxes, shadow=None):
    w = d.textlength(text, font=f)
    x = x0 + (x1 - x0 - w) / 2
    if shadow:
        d.text((x + 5, y + 6), text, font=f, fill=shadow)
    d.text((x, y), text, font=f, fill=fill)
    bb = d.textbbox((x, y), text, font=f)
    boxes.append(bb)
    return bb[3]


def cover_crop(im: Image.Image, w: int, h: int, focus_y: float) -> Image.Image:
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = round((im.height - h) * focus_y)
    return im.crop((x, y, x + w, y + h))





# ---------- wave geometry (fractions of the trim, from the user's design) ----------
def bezier(p0, p1, p2, p3, n=200):
    """Points of a cubic Bezier through (x, y) fractions."""
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts.append(tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d
                         for a, b, c, d in zip(p0, p1, p2, p3)))
    return pts


TOP_WAVE = bezier((0, 0.45), (0.25, 0.33), (0.60, 0.37), (1.0, 0.265))
PHOTO_TOP = 0.355                                     # trim fraction where the photo starts
BOTTOM_WAVE = bezier((0, 0.852), (0.35, 0.828), (0.70, 0.842), (1.0, 0.802))


def wave(curve, W, y0, H, dy=0.0, thick=lambda x: 0.0):
    """Polyline of `curve` scaled to a W x H trim at y offset y0, shifted down by dy + thick(x)."""
    return [(round(x * W), y0 + round((y + dy + thick(x)) * H)) for x, y in curve]


def band(top, bottom):
    return top + bottom[::-1]


# ---------- panels ----------
def front(bleed_top: int = 0, bleed_bottom: int = 0, bleed_outer: int = 0) -> tuple[Image.Image, list]:
    """Front cover; with bleed args it is drawn larger and the trim origin is offset.

    Layout recreated from the user's design: white top with the title; an orange stripe and a
    teal band sweeping up left->right; the pantry photo between that wave and a lower wave;
    a teal base with the claim line, a white rule and the author.
    """
    W, H = TW + bleed_outer, TH + bleed_top + bleed_bottom
    oy = bleed_top
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)

    def tw(curve, dy=0.0, thick=lambda x: 0.0):
        return wave(curve, W, oy, TH, dy, thick)

    # photo between the waves (extends under the bands so no white seams)
    edge = lambda x: 0.067 - 0.03 * x                  # noqa: E731  teal band's lower edge offset
    photo_top = tw(TOP_WAVE, 0.0, edge)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(band(photo_top, tw(BOTTOM_WAVE, 0.02)), fill=255)
    # photo placed so the two jar shelves sit between the waves (as in the user's design);
    # the gap above it is filled by stretching the photo's dark wooden top edge
    py = oy + round(TH * PHOTO_TOP)
    src = Image.open(ART).convert("RGB")
    photo = src.resize((W, round(src.height * W / src.width)), Image.LANCZOS)
    layer = Image.new("RGB", (W, H), WHITE)
    layer.paste(photo.crop((0, 0, W, 24)).resize((W, py)), (0, 0))
    layer.paste(photo, (0, py))
    im.paste(layer, (0, 0), mask)
    # top wave: orange stripe, white gap, teal band (thick on the left, thin on the right), white edge
    d.polygon(band(tw(TOP_WAVE), tw(TOP_WAVE, 0.016)), fill=ORANGE)
    d.polygon(band(tw(TOP_WAVE, 0.022), tw(TOP_WAVE, 0.0, edge)), fill=TEAL)
    d.line(tw(TOP_WAVE, 0.0, edge), fill=WHITE, width=10)
    # bottom wave: white edge, orange stripe, teal base
    d.line(tw(BOTTOM_WAVE, -0.004), fill=WHITE, width=10)
    d.polygon(band(tw(BOTTOM_WAVE), tw(BOTTOM_WAVE, 0.012)), fill=ORANGE)
    base = tw(BOTTOM_WAVE, 0.012)
    d.polygon(base + [(W, H), (0, H)], fill=TEAL)

    boxes: list = []
    x0, x1 = MARGIN, TW - MARGIN
    y = oy + 230
    for line in TITLE_LINES:
        f = sans(330, "Montserrat-Black.ttf")
        while d.textlength(line, font=f) > x1 - x0:
            f = sans(f.size - 6, "Montserrat-Black.ttf")
        y = centered(d, y, line, f, TITLE_ORANGE, x0, x1, boxes) + 45
    y += 15
    fs = sans(70, "Montserrat-Bold.ttf")
    lines = wrap(COVER_SUBTITLE.upper(), fs, x1 - x0 - 120)
    for i, line in enumerate(lines):
        top = y
        y = centered(d, y, line, fs, TEAL, x0, x1, boxes) + 24
        if i == len(lines) - 1:                         # flanking rules on the last line
            lw = d.textlength(line, font=fs)
            mid = (top + y - 24) // 2 + 6
            d.rectangle((x0 + 30, mid - 3, (TW - lw) / 2 - 50, mid + 3), fill=TEAL)
            d.rectangle(((TW + lw) / 2 + 50, mid - 3, x1 - 30, mid + 3), fill=TEAL)
    # base text
    by = oy + round(TH * 0.855)
    fb = sans(84, "Montserrat-Black.ttf")
    while d.textlength(BADGE, font=fb) > x1 - x0 - 40:
        fb = sans(fb.size - 2, "Montserrat-Black.ttf")
    by = centered(d, by, BADGE, fb, ORANGE, x0, x1, boxes)
    d.rectangle((TW // 2 - 560, by + 45, TW // 2 + 560, by + 51), fill=WHITE)
    centered(d, by + 90, AUTHOR, sans(128, "Montserrat-Black.ttf"), WHITE, x0, x1, boxes)
    return im, boxes


def back_panel() -> tuple[Image.Image, list]:
    im = Image.new("RGB", (TW + B, TH + 2 * B), WHITE)
    d = ImageDraw.Draw(im)
    boxes: list = []
    x0, x1 = B + EDGE + 40, B + TW - EDGE - 40
    # echo of the front geometry: the lower wave, raised, as the back's base
    def bw(dy=0.0):
        return [(round(x * im.width), B + round((y - 0.07 + dy) * TH)) for x, y in BOTTOM_WAVE]
    d.polygon(band(bw(-0.030), bw(-0.014)), fill=ORANGE)
    d.polygon(bw() + [(im.width, im.height), (0, im.height)], fill=TEAL)
    ty_r = min(y for _, y in bw(-0.030))
    y = B + EDGE + 60
    for line in HEADLINE.split("\n"):
        y = centered(d, y, line.upper(), sans(110, "Montserrat-Black.ttf"), TITLE_ORANGE, x0, x1, boxes) + 24
    y += 50
    fb = sans(56, "Montserrat-Medium.ttf")
    for line in wrap(BLURB, fb, x1 - x0):
        d.text((x0, y), line, font=fb, fill=INK)
        boxes.append(d.textbbox((x0, y), line, font=fb))
        y += 82
    y += 70
    d.text((x0, y), "INSIDE YOU'LL FIND", font=sans(64, "Montserrat-Black.ttf"), fill=TEAL)
    y += 110
    fl = sans(52, "Montserrat-Medium.ttf")
    for b in BULLETS:
        d.rectangle((x0 + 8, y + 18, x0 + 38, y + 48), fill=ORANGE)
        for line in wrap(b, fl, x1 - x0 - 80):
            d.text((x0 + 70, y), line, font=fl, fill=INK)
            boxes.append(d.textbbox((x0 + 70, y), line, font=fl))
            y += 70
        y += 26
    # photo strip (lower shelves of the same picture) fills the space above the band
    y += 30
    strip_h = ty_r - 260 - y
    assert strip_h > 300, "back copy runs into the orange band"
    strip = cover_crop(Image.open(ART).convert("RGB"), x1 - x0, strip_h, focus_y=0.70)
    d.rectangle((x0 - 10, y - 10, x1 + 10, y + strip_h + 10), fill=ORANGE)
    im.paste(strip, (x0, y))
    bx0 = B + TW - BARCODE_INSET - BARCODE[0]
    fd = sans(34, "Montserrat-Medium.ttf")
    lines = wrap(DISCLAIMER, fd, bx0 - 60 - x0)
    dy = B + TH - EDGE - len(lines) * 46
    d.text((x0, dy - 100), SERIES, font=sans(44, "Montserrat-Bold.ttf"), fill=ORANGE)
    boxes.append(d.textbbox((x0, dy - 100), SERIES, font=sans(44, "Montserrat-Bold.ttf")))
    for line in lines:
        d.text((x0, dy), line, font=fd, fill=WHITE)
        boxes.append(d.textbbox((x0, dy), line, font=fd))
        dy += 46
    return im, boxes


def spine_panel(sw: int) -> tuple[Image.Image, tuple[int, int]]:
    """Returns the spine and the measured (top, bottom) clearance of its text from the trim, in px."""
    im = Image.new("RGB", (sw, TH + 2 * B), TEAL)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, sw, B + 40), fill=ORANGE)
    d.rectangle((0, B + TH - 40, sw, TH + 2 * B), fill=ORANGE)
    title, author = "THE PREPPER PANTRY HANDBOOK", "HARLOW"
    run = TH - 2 * SPINE_END
    size = round((sw - 2 * SPINE_FOLD) * 0.8)
    while True:
        tf, af = sans(size, "Montserrat-Black.ttf"), sans(round(size * 0.8), "Montserrat-Bold.ttf")
        tl, al = d.textlength(title, font=tf), d.textlength(author, font=af)
        if tl + al + 120 <= run:
            break
        size -= 2
    strip = Image.new("RGB", (run, sw), TEAL)          # drawn horizontally, rotated to read top-to-bottom
    sd = ImageDraw.Draw(strip)
    tb = sd.textbbox((0, 0), title, font=tf)
    sd.text((0, (sw - (tb[3] - tb[1])) / 2 - tb[1]), title, font=tf, fill=WHITE)
    ab = sd.textbbox((0, 0), author, font=af)
    sd.text((run - al, (sw - (ab[3] - ab[1])) / 2 - ab[1]), author, font=af, fill=ORANGE)
    rot = strip.rotate(-90, expand=True)
    im.paste(rot, (0, B + SPINE_END))
    # measure the real glyph pixels (anchors lie; rendered pixels don't)
    diff = Image.eval(rot.convert("L"), lambda v: 255 if v != Image.new("RGB", (1, 1), TEAL).convert("L").getpixel((0, 0)) else 0)
    bb = diff.getbbox()
    top = SPINE_END + bb[1]
    bottom = TH - (SPINE_END + bb[3])
    return im, (top, bottom)


def page_count() -> int:
    info = subprocess.run(["pdfinfo", str(INTERIOR)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info).group(1))


def main() -> int:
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
    report = {
        "pages": pages, "spine_in": spine_in, "spine_px": sw,
        "full_in": [round(W / DPI, 4), round(H / DPI, 4)], "size_px": [W, H],
        "barcode_zone_clear": len(zone) == 1,
        "front_text_inside_0.5in": front_ok,
        "back_text_inside_0.375in": back_ok,
        "spine_text_clearance_in": [round(sp_top / DPI, 3), round(sp_bot / DPI, 3)],
    }
    spine_ok = min(sp_top, sp_bot) >= round(0.375 * DPI)
    report["spine_clearance_ok"] = spine_ok
    OUT.mkdir(exist_ok=True)
    wrap_img.save(OUT / f"{SLUG}-Cover-Wrap.pdf", resolution=DPI)
    wrap_img.resize((W // 4, H // 4), Image.LANCZOS).save(OUT / f"{SLUG}-Cover-Wrap-preview.jpg", quality=88)
    ebook, _ = front()
    ebook.resize((EBOOK_W, round(EBOOK_W * TH / TW)), Image.LANCZOS).save(
        OUT / f"{SLUG}-Cover-eBook.jpg", quality=92, dpi=(DPI, DPI))
    (OUT / "cover-audit.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return 0 if all([report["barcode_zone_clear"], front_ok, back_ok, spine_ok]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
