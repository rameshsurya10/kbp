"""Paperback wrap + eBook front for Large Print Word Search for Adults, Volume 2.

Art: cover/concepts/ws2-cover-art-v1.png, a text-free photo (if AI-made, disclose on KDP). Same layout as
Volume 1 so the two read as one series; the photo must differ from Volume 1 and keep clear sky in the top 45%. Every word is drawn live at 300 DPI, with a soft halo so it reads over the sky.

KDP geometry: 8.5 x 11 trim, 0.125 in bleed, B&W interior on white paper -> spine = pages x 0.002252 in.
Copy rules (account posture): true counts only; no superlatives or spiritual/health promises; the cover subtitle
is the KDP subtitle; nothing in the barcode zone (bottom-right of the back), which is audited.

    python3 cover/ws_cover.py --concepts           # every title design (full size + Amazon thumbnail) + the back
    python3 cover/ws_cover.py --title A-sun      # the wrap, page count read from the interior PDF
    python3 cover/ws_cover.py --concepts --art PATH   # layout preview on another photo (concept sheet only)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

COVER = Path(__file__).resolve().parent
BOOK = COVER.parent
KBP = BOOK.parent.parent
FONTS = KBP / "fonts"
ANTON = KBP / "LogicPuzzles" / "Book-01-Logic-Grid" / "cover" / "fonts" / "Anton-Regular.ttf"
ART = COVER / "concepts" / "ws2-gpt-bg-v1.png"        # text-free twin of ws2-gpt-front-v1.png
OUT = BOOK / "output"
INTERIOR = OUT / "WordSearch-Book2-Interior.pdf"
SLUG = "WordSearch-Book2"

DPI = 300
TW, TH = round(8.5 * DPI), round(11 * DPI)
B = round(0.125 * DPI)
MARGIN = round(0.5 * DPI)
EDGE = round(0.375 * DPI)
IN_PER_PAGE = 0.002252
SPINE_END = round(0.40 * DPI)
SPINE_FOLD = round(0.0625 * DPI) + 6
BARCODE = (round(2.4 * DPI), round(1.6 * DPI))
BARCODE_INSET = round(0.25 * DPI)
EBOOK_W = 1600
GLOW_TOP = 0.47                      # fraction of the front that is empty glow; type must end above it

BROWN = (40, 40, 40)                 # only used as the probe color in sized_to
NAVY = (18, 42, 92)
SUN = (255, 204, 40)
ORANGE = (232, 96, 28)
GOLD = (255, 204, 40)
CREAM = (255, 250, 236)
WHITE = (255, 255, 255)
HALO = (18, 42, 92)

# ---- copy (must match KDP-LISTING.md) ----
SUBTITLE = ("100 New Easy-to-Read Puzzles on Everyday Themes", "with Big Letters and Full Answers")
AUTHOR = "GRACE WHITFIELD"
VOLUME = "VOLUME 2"
TAG_LINE = f"FOR ADULTS  \u00b7  {VOLUME}"
SPINE_TITLE = f"LARGE PRINT WORD SEARCH FOR ADULTS  \u00b7  {VOLUME}"
HEADLINE = ("A sunny seat, a sharp pencil,", "and a hundred new words to find.")
BLURB = ("Volume 2 brings 100 brand-new themes: the bakery, Main Street, island hopping, the art museum, "
         "the county fair and many more. Find every word on the list, tick it off, "
         "then turn the page.")
BULLETS = [
    "100 original word search puzzles, one per page",
    "Large 15 x 15 grids with big, clear letters",
    "Puzzles 1 to 50 read forward only; 51 to 100 run in all eight directions",
    "Every page printed in 16-point type or larger",
    "Full answer keys at the back of the book",
]


def font(path: Path, size: int, var: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size)
    if var:
        f.set_variation_by_name(var)
    return f


def playfair(size, var="Black"):
    return font(FONTS / "PlayfairDisplay.ttf", size, var)


def playfair_i(size, var="Bold Italic"):
    return font(FONTS / "PlayfairDisplay-Italic.ttf", size, var)


def mont(size, var="Bold"):
    return font(FONTS / "Montserrat.ttf", size, var)


def anton(size, var=None):
    return font(ANTON, size)


# ---------- helpers ----------
def cover_crop(im: Image.Image, w: int, h: int, focus_y: float) -> Image.Image:
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = round((im.height - h) * focus_y)
    return im.crop((x, y, x + w, y + h))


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


def text_layer(text: str, f, fill, tracking: int = 0) -> Image.Image:
    probe = ImageDraw.Draw(Image.new("L", (1, 1)))
    widths = [probe.textlength(ch, font=f) for ch in text] if tracking else []
    w = int(sum(widths) + tracking * (len(text) - 1) if tracking else probe.textlength(text, font=f)) + 8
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


def sized_to(text: str, maker, width: int, var=None, tracking: int = 0):
    lo, hi = 10, 900
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if text_layer(text, maker(mid, var) if var else maker(mid), BROWN, tracking).width <= width:
            lo = mid
        else:
            hi = mid - 1
    return maker(lo, var) if var else maker(lo)


def place(im, layer, y, x0, x1, boxes, halo=HALO, blur=14, strength=0.9) -> int:
    """Centre `layer` between x0 and x1 at top y, over a soft halo (light on the front, dark on the back)."""
    x = x0 + (x1 - x0 - layer.width) // 2
    if blur:
        a = Image.new("L", im.size, 0)
        a.paste(layer.getchannel("A").point(lambda v: v * strength), (x, y + 3))
        im.paste(Image.new("RGB", im.size, halo), (0, 0), a.filter(ImageFilter.GaussianBlur(blur)))
    im.paste(layer, (x, y), layer)
    boxes.append((x, y, x + layer.width, y + layer.height))
    return y + layer.height


def rule_pair(im, y, x0, x1, gap_w, color, thick=5, length=150):
    d = ImageDraw.Draw(im)
    mid = (x0 + x1) // 2
    for a, b in ((mid - gap_w // 2 - 40 - length, mid - gap_w // 2 - 40),
                 (mid + gap_w // 2 + 40, mid + gap_w // 2 + 40 + length)):
        d.rectangle((a, y, b, y + thick), fill=color)


def subtitle_and_author(im, y, x0, x1, boxes, f1, f2, author_font, author_fill) -> int:
    for line, f in zip(SUBTITLE, (f1, f2)):
        y = place(im, text_layer(line, f, BROWN), y, x0, x1, boxes, blur=10) + 18
    return place(im, text_layer(AUTHOR, author_font, author_fill, tracking=22), y + 40, x0, x1, boxes, blur=10)


# ---------- title designs (all the bold condensed T2 family the user picked for both earlier books) ----------
def _t2(im, oy, boxes, word, search, label, tag, sub, author, halo):
    """LARGE PRINT label / WORD SEARCH (one line) / FOR ADULTS / subtitle / author, over the sky."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 30
    lab = text_layer("LARGE PRINT", mont(88, "Black"), label, tracking=36)
    rule_pair(im, y + lab.height // 2 - 2, x0, x1, lab.width, label)
    y = place(im, lab, y, x0, x1, boxes, halo=halo, blur=10, strength=0.7) + 30
    f = sized_to("WORD SEARCH", anton, round(w * 0.96))
    a, b = text_layer("WORD ", f, word), text_layer("SEARCH", f, search)
    gap = round(f.size * 0.22)
    line = Image.new("RGBA", (a.width + gap + b.width, max(a.height, b.height)), (0, 0, 0, 0))
    line.paste(a, (0, line.height - a.height), a)
    line.paste(b, (a.width + gap, line.height - b.height), b)
    y = place(im, line, y, x0, x1, boxes, halo=halo, blur=18, strength=0.75) + 24
    t = text_layer(TAG_LINE, mont(72, "Bold"), tag, tracking=40)
    rule_pair(im, y + 10 + t.height // 2 - 2, x0, x1, t.width, tag)
    y = place(im, t, y + 10, x0, x1, boxes, halo=halo, blur=10, strength=0.7) + 52
    for line, f in zip(SUBTITLE, (mont(56, "SemiBold"), mont(52, "Medium"))):
        y = place(im, text_layer(line, f, sub), y, x0, x1, boxes, halo=halo, blur=10, strength=0.7) + 16
    return place(im, text_layer(AUTHOR, mont(66, "Bold"), author, tracking=22), y + 36, x0, x1, boxes,
                 halo=halo, blur=10, strength=0.7)


def title_sun(im, oy, boxes):
    """White WORD, sunflower-yellow SEARCH, soft navy glow: reads like the sunshine in the photo."""
    return _t2(im, oy, boxes, WHITE, SUN, WHITE, WHITE, WHITE, SUN, NAVY)


def title_navy(im, oy, boxes):
    """Deep navy WORD, zinnia-orange SEARCH, light glow: highest contrast at thumbnail size."""
    return _t2(im, oy, boxes, NAVY, ORANGE, NAVY, NAVY, NAVY, ORANGE, (235, 246, 255))


def title_mix(im, oy, boxes):
    """White WORD SEARCH block, orange labels: bright and playful."""
    return _t2(im, oy, boxes, WHITE, WHITE, SUN, SUN, WHITE, SUN, NAVY)


def volume_badge(im, cx, cy, d, boxes, fill=ORANGE, ring=WHITE, ink=WHITE) -> None:
    """Round VOLUME n badge: solid disc, white ring, soft shadow, VOLUME over a big numeral."""
    r = d // 2
    shadow = Image.new("L", im.size, 0)
    ImageDraw.Draw(shadow).ellipse((cx - r + 10, cy - r + 16, cx + r + 10, cy + r + 16), fill=110)
    im.paste(Image.new("RGB", im.size, (20, 30, 50)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
    dr = ImageDraw.Draw(im)
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ring)
    inset = round(d * 0.035)
    dr.ellipse((cx - r + inset, cy - r + inset, cx + r - inset, cy + r - inset), fill=fill)
    word, num = VOLUME.split()
    w_layer = text_layer(word, sized_to(word, mont, round(d * 0.62), "Black"), ink)
    n_layer = text_layer(num, mont(round(d * 0.46), "Black"), ink)
    gap = round(d * 0.05)
    y = cy - (w_layer.height + gap + n_layer.height) // 2
    for lay in (w_layer, n_layer):
        im.paste(lay, (cx - lay.width // 2, y), lay)
        y += lay.height + gap
    boxes.append((cx - r, cy - r, cx + r, cy + r))


def title_gpt(im, oy, boxes):
    """The user-approved ChatGPT design (cover/concepts/ws2-gpt-front-v1.png) rebuilt as live 300 DPI type:
    navy LARGE PRINT, huge orange WORD SEARCH, navy FOR ADULTS between orange rules, navy subtitle,
    an orange VOLUME 2 badge on the right and the author across the table at the foot."""
    x0, x1 = MARGIN, TW - MARGIN
    glow = (255, 255, 255)
    y = oy + MARGIN + 20
    y = place(im, text_layer("LARGE PRINT", sized_to("LARGE PRINT", mont, round(TW * 0.56), "Black"), NAVY),
              y, x0, x1, boxes, halo=glow, blur=12, strength=0.55) + round(TH * 0.018)
    y = place(im, text_layer("WORD SEARCH", sized_to("WORD SEARCH", anton, round(TW * 0.80)), ORANGE),
              y, x0, x1, boxes, halo=glow, blur=16, strength=0.6) + round(TH * 0.02)
    tag = text_layer("FOR ADULTS", sized_to("FOR ADULTS", mont, round(TW * 0.46), "ExtraBold"), NAVY)
    rule_pair(im, y + tag.height // 2 - 6, x0, x1, tag.width, ORANGE, thick=12, length=230)
    y = place(im, tag, y, x0, x1, boxes, halo=glow, blur=12, strength=0.55) + round(TH * 0.02)
    fs = mont(90, "Bold")
    for line in wrap(", ".join(SUBTITLE), fs, round(TW * 0.70)):          # the KDP subtitle, comma included
        y = place(im, text_layer(line, fs, NAVY), y, x0, x1, boxes, halo=glow, blur=10, strength=0.6) + 22
    volume_badge(im, round(TW * 0.80), oy + round(TH * 0.465), round(TW * 0.27), boxes)
    author = text_layer(AUTHOR, sized_to(AUTHOR, mont, round(TW * 0.58), "ExtraBold"), NAVY)
    place(im, author, oy + TH - MARGIN - author.height, x0, x1, boxes, halo=glow, blur=14, strength=0.75)
    return y


TITLES = {"A-sun": title_sun, "B-navy": title_navy, "C-white": title_mix, "G-gpt": title_gpt}
ACTIVE_TITLE = "G-gpt"             # user chose the ChatGPT design, rebuilt at 300 DPI (2026-12-14)


# ---------- panels ----------
def front(key: str, bleed_top=0, bleed_bottom=0, bleed_outer=0):
    W, H = TW + bleed_outer, TH + bleed_top + bleed_bottom
    im = cover_crop(Image.open(ART).convert("RGB"), W, H, focus_y=0.5)
    boxes: list = []
    bottom = TITLES[key](im, bleed_top, boxes)
    if bottom > bleed_top + TH * GLOW_TOP + 60:
        raise SystemExit(f"{key}: type runs into the photo's objects ({(bottom - bleed_top) / TH:.2f} of the height)")
    return im, boxes


def back_panel():
    """Mirrored, deeply blurred, darkened photo with cream type: same light, readable copy."""
    w, h = TW + B, TH + 2 * B
    src = cover_crop(Image.open(ART).convert("RGB"), w, h, focus_y=0.5).transpose(Image.FLIP_LEFT_RIGHT)
    im = ImageEnhance.Brightness(src.filter(ImageFilter.GaussianBlur(45))).enhance(0.42)
    boxes: list = []
    dark = (20, 10, 4)
    x0, x1 = B + EDGE + 70, B + TW - EDGE - 70
    y = B + EDGE + 120
    hf = min((sized_to(h, playfair_i, round((x1 - x0) * 0.9), "Bold Italic") for h in HEADLINE), key=lambda f: f.size)
    for h, color in zip(HEADLINE, (CREAM, (240, 190, 90))):
        y = place(im, text_layer(h, hf, color), y, x0, x1, boxes, halo=dark) + 20
    y += 70
    fb = mont(58, "Medium")
    for line in wrap(BLURB, fb, x1 - x0):
        y = place(im, text_layer(line, fb, CREAM), y, x0, x1, boxes, halo=dark, blur=6) + 26
    y += 80
    tag = text_layer("INSIDE THIS BOOK", mont(56, "Bold"), (240, 190, 90), tracking=24)
    rule_pair(im, y + tag.height // 2 - 2, x0, x1, tag.width, (240, 190, 90))
    y = place(im, tag, y, x0, x1, boxes, halo=dark, blur=6) + 80
    d = ImageDraw.Draw(im)
    fl = mont(54, "Medium")
    for b in BULLETS:
        d.ellipse((x0 + 14, y + 18, x0 + 40, y + 44), fill=(240, 190, 90))
        for line in wrap(b, fl, x1 - x0 - 90):
            lay = text_layer(line, fl, CREAM)
            im.paste(lay, (x0 + 80, y), lay)
            boxes.append((x0 + 80, y, x0 + 80 + lay.width, y + lay.height))
            y += 74
        y += 34
    bx0 = B + TW - BARCODE_INSET - BARCODE[0]
    fx0, fx1 = x0, bx0 - 90
    fy0, fy1 = y + 40, B + TH - EDGE - 20
    if fy1 - fy0 > 420:                                       # framed sharp inset of the photo, left of the barcode
        photo = cover_crop(Image.open(ART).convert("RGB"), fx1 - fx0, fy1 - fy0, focus_y=0.78)
        d.rectangle((fx0 - 14, fy0 - 14, fx1 + 14, fy1 + 14), fill=CREAM)
        im.paste(photo, (fx0, fy0))
    return im, boxes


def spine_panel(sw: int, bg: tuple):
    im = Image.new("RGB", (sw, TH + 2 * B), bg)
    title, author = SPINE_TITLE, AUTHOR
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
    for text, f, fill, right in ((title, tf, CREAM, False), (author, af, (240, 190, 90), True)):
        bb = sd.textbbox((0, 0), text, font=f)
        x = run - (bb[2] - bb[0]) - bb[0] if right else -bb[0]
        sd.text((x, (sw - (bb[3] - bb[1])) / 2 - bb[1]), text, font=f, fill=fill)
    rot = strip.rotate(-90, expand=True)
    im.paste(rot, (0, B + SPINE_END))
    ref = Image.new("RGB", (1, 1), bg).convert("L").getpixel((0, 0))
    bb = Image.eval(rot.convert("L"), lambda v: 255 if abs(v - ref) > 6 else 0).getbbox()
    return im, (SPINE_END + bb[1], TH - (SPINE_END + bb[3]))


def page_count() -> int:
    info = subprocess.run(["pdfinfo", str(INTERIOR)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info).group(1))


def build(key: str) -> dict:
    pages = page_count()
    spine_in = round(pages * IN_PER_PAGE, 4)
    sw = round(spine_in * DPI)
    back, back_boxes = back_panel()
    edge = back.crop((back.width - 60, 0, back.width, back.height)).resize((1, 1), Image.BOX).getpixel((0, 0))
    bg = tuple(round(c * 0.8) for c in edge)
    spine, (sp_top, sp_bot) = spine_panel(sw, bg)
    fr, front_boxes = front(key, bleed_top=B, bleed_bottom=B, bleed_outer=B)
    W, H = round((2 * 8.5 + spine_in + 0.25) * DPI), round(11.25 * DPI)
    img = Image.new("RGB", (back.width + sw + fr.width, H), WHITE)
    for part, x in ((back, 0), (spine, back.width), (fr, back.width + sw)):
        img.paste(part, (x, 0))
    img = img.crop((0, 0, W, H))
    zx1, zy1 = B + TW - BARCODE_INSET, B + TH - BARCODE_INSET
    zone = (zx1 - BARCODE[0], zy1 - BARCODE[1], zx1, zy1)
    barcode_ok = not any(b[0] < zone[2] and b[2] > zone[0] and b[1] < zone[3] and b[3] > zone[1] for b in back_boxes)
    front_ok = all(MARGIN - 2 <= b[0] and b[2] <= TW - MARGIN + 2 and B + MARGIN <= b[1] and b[3] <= B + TH - MARGIN
                   for b in front_boxes)
    back_ok = all(B + EDGE <= b[0] and b[2] <= B + TW - EDGE and b[3] <= B + TH - EDGE for b in back_boxes)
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
    panels = [front(k)[0] for k in TITLES] + [back_panel()[0].crop((B, B, B + TW, B + TH))]
    sheet = Image.new("RGB", (len(panels) * (w + 40) + 40, h + 330), WHITE)
    for i, p in enumerate(panels):
        x = 40 + i * (w + 40)
        sheet.paste(p.resize((w, h), Image.LANCZOS), (x, 30))
        if i < len(TITLES):
            sheet.paste(p.resize((150, round(150 * TH / TW)), Image.LANCZOS), (x + (w - 150) // 2, h + 60))
    out = COVER / "concepts" / "title-sheet.jpg"
    sheet.save(out, quality=90)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--concepts", action="store_true")
    ap.add_argument("--title", choices=list(TITLES), default=ACTIVE_TITLE)
    ap.add_argument("--art", type=Path, help="preview on another photo; only with --concepts")
    a = ap.parse_args()
    if a.art and not a.concepts:
        ap.error("--art is for layout previews only; the wrap always uses ART")
    global ART
    ART = a.art or ART
    if not ART.exists():
        raise SystemExit(f"cover photo missing: {ART}")
    if a.concepts:
        print(concept_sheet())
        return 0
    report = build(a.title)
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
