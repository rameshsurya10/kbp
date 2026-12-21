"""Paperback wrap + eBook front for Large Print Bible Word Search for Adults, Volume 2.

Art: cover/concepts/bible2-cover-art-v1.png, a text-free photo (if AI-made, disclose on KDP). Same layout as
Volume 1 so the two read as one series; the photo must differ from Volume 1 and keep an empty glow in the top 45%.
Every word is drawn live at 300 DPI. The glow is bright, so type is dark (brown / burgundy) with a soft light halo.

KDP geometry: 8.5 x 11 trim, 0.125 in bleed, B&W interior on white paper -> spine = pages x 0.002252 in.
Copy rules (account posture): true counts only; no superlatives or spiritual/health promises; the cover subtitle
is the KDP subtitle; nothing in the barcode zone (bottom-right of the back), which is audited.

    python3 cover/bible_cover.py --concepts        # every title design (full size + Amazon thumbnail) + the back
    python3 cover/bible_cover.py --title T1-classic # the wrap, page count read from the interior PDF
    python3 cover/bible_cover.py --concepts --art PATH   # layout preview on another photo (concept sheet only)
"""
from __future__ import annotations

import argparse
import io
import json
import re
import subprocess
from functools import cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

COVER = Path(__file__).resolve().parent
BOOK = COVER.parent
KBP = BOOK.parent.parent
FONTS = KBP / "fonts"
ANTON = KBP / "LogicPuzzles" / "Book-01-Logic-Grid" / "cover" / "fonts" / "Anton-Regular.ttf"
ART = COVER / "concepts" / "bible2-gpt-bg-v1.png"      # text-free twin of bible2-gpt-front-v1.png
OUT = BOOK / "output"
INTERIOR = OUT / "BibleWS-Book2-Interior.pdf"
SLUG = "BibleWordSearch-Book2"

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
GLOW_LIMIT = {"G-gpt": 0.55}        # the approved ChatGPT layout runs its subtitle a little lower

BROWN = (58, 32, 16)
BURGUNDY = (128, 24, 36)
GOLD = (176, 122, 30)
CREAM = (255, 246, 224)
WHITE = (255, 255, 255)
HALO = (255, 244, 214)

# ---- copy (must match KDP-LISTING.md) ----
SUBTITLE = ("100 New KJV Puzzles from Genesis to Revelation", "with Easy-to-Read Grids and Full Answers")
AUTHOR = "GRACE WHITFIELD"
VOLUME = "VOLUME 2"
TAG_LINE = f"FOR ADULTS  \u00b7  {VOLUME}"
SPINE_TITLE = f"LARGE PRINT BIBLE WORD SEARCH FOR ADULTS  \u00b7  {VOLUME}"
HEADLINE = ("A pencil, a quiet moment,", "and the words of Scripture.")
BLURB = ("Volume 2 brings 100 new passages of the King James Bible, from Enoch in Genesis to the river of "
         "life in Revelation. Look up the chapter, read it, then find the names, places and words from it "
         "hidden in the grid.")
BULLETS = [
    "100 new word search puzzles drawn from the King James Version",
    "Large 15 x 15 grids with big, clear letters",
    "Puzzles 1 to 50 read forward only; 51 to 100 run in all eight directions",
    "A chapter reference with every puzzle, so you can read the passage",
    "Full answer keys at the back of the book",
]


def font(path: Path, size: int, var: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size)
    if var:
        f.set_variation_by_name(var)
    return f


def playfair(size, var="Black"):
    return font(FONTS / "PlayfairDisplay.ttf", size, var)


@cache
def _playfair_lining() -> bytes:
    """Playfair defaults to old-style digits; Pillow without raqm can't turn on 'lnum', so point 0-9 at the .lf glyphs."""
    from fontTools.ttLib import TTFont
    names = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")
    f = TTFont(str(FONTS / "PlayfairDisplay.ttf"))
    for table in f["cmap"].tables:
        if table.isUnicode():
            for i, n in enumerate(names):
                table.cmap[ord("0") + i] = f"{n}.lf"
    buf = io.BytesIO()
    f.save(buf)
    return buf.getvalue()


def playfair_lf(size, var="Bold"):
    f = ImageFont.truetype(io.BytesIO(_playfair_lining()), size)
    f.set_variation_by_name(var)
    return f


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


# ---------- title designs ----------
def title_t1(im, oy, boxes):
    """Classic: spaced LARGE PRINT label, serif 'Bible' + 'Word Search', burgundy italic 'for Adults'."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 40
    lab = text_layer("LARGE PRINT", mont(92, "Bold"), BURGUNDY, tracking=30)
    rule_pair(im, y + lab.height // 2 - 2, x0, x1, lab.width, BURGUNDY)
    y = place(im, lab, y, x0, x1, boxes, blur=8) + 40
    y = place(im, text_layer("Bible", sized_to("Bible", playfair, round(w * 0.52)), BROWN), y, x0, x1, boxes) + 10
    y = place(im, text_layer("Word Search", sized_to("Word Search", playfair, round(w * 0.90)), BROWN),
              y, x0, x1, boxes) + 20
    y = place(im, text_layer("for Adults", playfair_i(120), BURGUNDY), y, x0, x1, boxes) + 50
    return subtitle_and_author(im, y, x0, x1, boxes, playfair_i(60, "SemiBold Italic"), playfair_i(54, "Italic"),
                               mont(64, "Bold"), BURGUNDY)


def title_t2(im, oy, boxes):
    """Bold: condensed caps block (like the logic book's T2), brown over burgundy."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 30
    lab = text_layer("LARGE PRINT", mont(84, "Black"), BURGUNDY, tracking=36)
    rule_pair(im, y + lab.height // 2 - 2, x0, x1, lab.width, BURGUNDY)
    y = place(im, lab, y, x0, x1, boxes, blur=8) + 36
    for text, color, share in (("BIBLE", BROWN, 0.50), ("WORD SEARCH", BURGUNDY, 0.86)):
        y = place(im, text_layer(text, sized_to(text, anton, round(w * share)), color), y, x0, x1, boxes) + 26
    tag = text_layer(TAG_LINE, mont(70, "Bold"), BROWN, tracking=40)
    rule_pair(im, y + 10 + tag.height // 2 - 2, x0, x1, tag.width, BROWN)
    y = place(im, tag, y + 10, x0, x1, boxes, blur=8) + 56
    return subtitle_and_author(im, y, x0, x1, boxes, mont(54, "SemiBold"), mont(50, "Medium"),
                               mont(64, "Bold"), BURGUNDY)


def title_t3(im, oy, boxes):
    """Elegant: 'Large Print' gold italic script line, big serif caps title, small-caps details."""
    x0, x1 = MARGIN, TW - MARGIN
    w = x1 - x0
    y = oy + MARGIN + 30
    y = place(im, text_layer("Large Print", playfair_i(130, "Bold Italic"), BURGUNDY), y, x0, x1, boxes) + 24
    y = place(im, text_layer("BIBLE", sized_to("BIBLE", playfair, round(w * 0.62), "Bold", tracking=30), BROWN,
                             tracking=30), y, x0, x1, boxes) + 14
    y = place(im, text_layer("WORD SEARCH", sized_to("WORD SEARCH", playfair, round(w * 0.88), "Bold", tracking=14),
                             BROWN, tracking=14), y, x0, x1, boxes) + 30
    y = place(im, text_layer("for Adults", playfair_i(96, "SemiBold Italic"), BURGUNDY), y, x0, x1, boxes) + 50
    return subtitle_and_author(im, y, x0, x1, boxes, mont(44, "SemiBold"), mont(42, "Medium"),
                               playfair(64, "Bold"), BROWN)


def volume_badge(im, cx, cy, d, boxes, fill=BURGUNDY, ring=GOLD, ink=WHITE) -> None:
    """Round VOLUME n badge: solid disc, gold ring, soft shadow, VOLUME over a big numeral."""
    r = d // 2
    shadow = Image.new("L", im.size, 0)
    ImageDraw.Draw(shadow).ellipse((cx - r + 10, cy - r + 16, cx + r + 10, cy + r + 16), fill=110)
    im.paste(Image.new("RGB", im.size, (40, 20, 10)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
    dr = ImageDraw.Draw(im)
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ring)
    inset = round(d * 0.045)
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
    """The user-approved ChatGPT design (cover/concepts/bible2-gpt-front-v1.png) rebuilt as live 300 DPI type:
    brown LARGE PRINT, huge burgundy serif BIBLE, brown condensed WORD SEARCH, FOR ADULTS between burgundy
    rules, burgundy serif subtitle, a burgundy/gold VOLUME 2 badge on the right, the author across the table."""
    x0, x1 = MARGIN, TW - MARGIN
    y = oy + MARGIN + 10
    y = place(im, text_layer("LARGE PRINT", sized_to("LARGE PRINT", mont, round(TW * 0.45), "ExtraBold"), BROWN),
              y, x0, x1, boxes, blur=10) + round(TH * 0.012)
    y = place(im, text_layer("BIBLE", sized_to("BIBLE", playfair, round(TW * 0.70)), BURGUNDY),
              y, x0, x1, boxes, blur=16) + round(TH * 0.012)
    y = place(im, text_layer("WORD SEARCH", sized_to("WORD SEARCH", anton, round(TW * 0.86)), BROWN),
              y, x0, x1, boxes, blur=16) + round(TH * 0.016)
    tag = text_layer("FOR ADULTS", sized_to("FOR ADULTS", mont, round(TW * 0.46), "ExtraBold"), BROWN)
    rule_pair(im, y + tag.height // 2 - 5, x0, x1, tag.width, BURGUNDY, thick=10, length=200)
    y = place(im, tag, y, x0, x1, boxes, blur=10) + round(TH * 0.016)
    fs = playfair_lf(104, "Bold")
    sx1 = x1 - round(TW * 0.05)                                          # sits a little left, clear of the badge
    for line in wrap(", ".join(SUBTITLE), fs, round(TW * 0.52)):         # the KDP subtitle, comma included; GPT line breaks
        y = place(im, text_layer(line, fs, BURGUNDY), y, x0, sx1, boxes, blur=10) + 8
    volume_badge(im, round(TW * 0.82), oy + round(TH * 0.565), round(TW * 0.23), boxes)
    author = text_layer(AUTHOR, sized_to(AUTHOR, mont, round(TW * 0.66), "ExtraBold"), BROWN)
    place(im, author, oy + TH - MARGIN - 10 - author.height, x0, x1, boxes, blur=18, strength=1.0)
    return y


TITLES = {"T1-classic": title_t1, "T2-bold": title_t2, "T3-elegant": title_t3, "G-gpt": title_gpt}
ACTIVE_TITLE = "G-gpt"              # user chose the ChatGPT design, rebuilt at 300 DPI (2026-12-14)


# ---------- panels ----------
def front(key: str, bleed_top=0, bleed_bottom=0, bleed_outer=0):
    W, H = TW + bleed_outer, TH + bleed_top + bleed_bottom
    im = cover_crop(Image.open(ART).convert("RGB"), W, H, focus_y=0.5)
    boxes: list = []
    bottom = TITLES[key](im, bleed_top, boxes)
    if bottom > bleed_top + TH * GLOW_LIMIT.get(key, GLOW_TOP) + 60:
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
    if fy1 - fy0 > 420:                                       # framed sharp inset of the Bible, left of the barcode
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
