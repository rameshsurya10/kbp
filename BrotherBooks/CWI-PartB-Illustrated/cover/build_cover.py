"""Full KDP cover for CWI Part B Practical, Illustrated — Book 2, same layout as Book 1 with a blue accent.

Outputs (output/):
    CWI-PartA-Illustrated-Cover-Wrap.pdf   paperback wrap, 300 DPI, bleed included, spine sized to PAGES
    CWI-PartA-Illustrated-Cover-Wrap.png   same, for viewing
    CWI-PartA-Illustrated-Cover-eBook.jpg  Kindle cover, 1600 x 2560

All text is live type drawn here (nothing baked into the photo). The photo is FRONT_PHOTO;
swap the file and re-run to change it. Layout coordinates are in "trim units" of the
8.5 x 11 in front at 300 DPI (2550 x 3300) and are scaled for the eBook.

    python3 cover/build_cover.py
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from book_meta import AUTHOR, QUESTIONS, SERIES_NUMBER, SLUG  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "output"
FONTS = HERE / "fonts"
SYS_FONTS = Path("/usr/share/fonts/truetype/dejavu")
FRONT_PHOTO = ROOT / "images" / "photos-raw" / "cover-tools.png"   # AI photo from Book 1 (ph10-tools)
BACK_SAMPLES = [  # (image, caption) — figures from the book, shown on the back
    (ROOT / "images" / "diagrams" / "ch05-fg-01.png", "Read the gauge"),        
    (ROOT / "images" / "diagrams" / "ch06-cx-01.png", "Measure the replica"),
    (ROOT / "images" / "diagrams" / "ch07-gr-01.png", "Accept or reject"),
]

# ---- book facts (must match the interior) ----
PAGES = 324                            # from the final interior build (2026-12-21)
PAPER_IN_PER_PAGE = 0.002252          # KDP white paper

# ---- geometry ----
DPI = 300
TRIM_W, TRIM_H = 8.5, 11.0
BLEED = 0.125
SPINE_SAFE_END_IN = 0.375             # KDP: spine text >= 0.375 in from trimmed top/bottom
SPINE_SIDE_PAD_IN = 0.08
BARCODE_W_IN, BARCODE_H_IN, BARCODE_MARGIN_IN = 2.0, 1.2, 0.25
EBOOK_W, EBOOK_H = 1600, 2560
U_W, U_H = 2550, 3300                 # layout units = front trim at 300 DPI

# ---- palette ----
ACCENT = (22, 104, 196)               # Book 2 blue (Book 1 used orange)
BLACK = (18, 18, 20)
YELLOW = (250, 196, 0)
WHITE = (255, 255, 255)
GRAY = (105, 105, 110)

# ---- front layout (trim units) ----
TOP_BAND_Y, PHOTO_Y, BOTTOM_BAND_Y = 1180, 1400, 2950
BADGE_FROM_PHOTO_BOTTOM = 620         # badge centre sits this far above the photo's bottom edge
BADGE_X = 2110


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    path = FONTS / name if (FONTS / name).exists() else SYS_FONTS / name
    f = ImageFont.truetype(str(path), max(8, int(size)))
    if name == "Oswald.ttf":
        try:
            f.set_variation_by_name("Bold")
        except (OSError, ValueError):
            pass
    return f


def fit(draw, text, name, max_w, start):
    size = start
    while size > 10 and draw.textlength(text, font=font(name, size)) > max_w:
        size -= 2
    return font(name, size)


def text_at(draw, cx, top, text, f, fill, spacing=0):
    """Draw text centred on cx with the visible glyph top at `top`."""
    top -= f.getbbox(text)[1]
    if not spacing:
        draw.text((cx - draw.textlength(text, font=f) / 2, top), text, font=f, fill=fill)
        return
    widths = [draw.textlength(c, font=f) for c in text]
    x = cx - (sum(widths) + spacing * (len(text) - 1)) / 2
    for c, w in zip(text, widths):
        draw.text((x, top), c, font=f, fill=fill)
        x += w + spacing


def duotone(path, size):
    img = ImageOps.fit(Image.open(path).convert("L"), size, Image.LANCZOS)
    img = ImageOps.autocontrast(img, cutoff=1).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    return ImageOps.colorize(img, black=(10, 10, 12), white=(255, 246, 236), mid=(120, 112, 104))


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    import math
    pts = [(cx + (r_out if i % 2 == 0 else r_in) * math.cos(math.pi * i / points - math.pi / 2),
            cy + (r_out if i % 2 == 0 else r_in) * math.sin(math.pi * i / points - math.pi / 2))
           for i in range(points * 2)]
    draw.polygon(pts, fill=fill)


# ------------------------------------------------------------------ front
def draw_front(canvas: Image.Image, box: tuple[int, int, int, int]) -> None:
    """Draw the front onto `canvas`. box = trim rectangle (x0, y0, x1, y1) in canvas px.
    Background areas run to the canvas edge (bleed); text stays inside the trim box."""
    x0, y0, x1, y1 = box
    s = (x1 - x0) / U_W
    cx = (x0 + x1) / 2
    d = ImageDraw.Draw(canvas)
    left, right = (0 if x0 == 0 else x0), canvas.width      # front runs to the right canvas edge
    bottom_band = y1 - (U_H - BOTTOM_BAND_Y) * s           # anchored to the bottom
    photo_top = y0 + PHOTO_Y * s
    d.rectangle((left, 0, right, photo_top), fill=WHITE)
    ph = duotone(FRONT_PHOTO, (int(right - left), int(bottom_band - photo_top) + 2))
    canvas.paste(ph, (int(left), int(photo_top)))
    d.rectangle((left, bottom_band, right, canvas.height), fill=BLACK)
    d.rectangle((left, y0 + TOP_BAND_Y * s, right, photo_top), fill=ACCENT)

    text_at(d, cx, y0 + 110 * s, "CERTIFIED WELDING INSPECTOR EXAM PREP", font("Oswald.ttf", 70 * s), BLACK, spacing=6 * s)
    text_at(d, cx, y0 + 230 * s, "CWI", font("Anton-Regular.ttf", 520 * s), BLACK)
    text_at(d, cx, y0 + 735 * s, "PART B", fit(d, "PART B", "Anton-Regular.ttf", (U_W - 300) * s, 470 * s), ACCENT)
    band = "PRACTICAL · ILLUSTRATED"
    text_at(d, cx, y0 + 1235 * s, band, fit(d, band, "Anton-Regular.ttf", (U_W - 220) * s, 150 * s), WHITE)

    by = bottom_band - BADGE_FROM_PHOTO_BOTTOM * s
    bx = x0 + BADGE_X * s
    starburst(d, bx, by, 330 * s, 270 * s, 24, YELLOW)
    for t, size, dy in ((str(QUESTIONS), 190, -200), ("PRACTICE", 66, -20), ("QUESTIONS", 66, 65)):
        text_at(d, bx, by + dy * s, t, font("Anton-Regular.ttf", size * s), BLACK)

    sub = f"{QUESTIONS} Practice Questions · Gauge-Reading Drills · To-Scale Replicas · 2 Practical Exams"
    text_at(d, cx, bottom_band + 35 * s, sub, fit(d, sub, "Oswald.ttf", (U_W - 200) * s, 72 * s), WHITE)
    text_at(d, cx, bottom_band + 165 * s, AUTHOR, font("Oswald.ttf", 90 * s), ACCENT, spacing=8 * s)

    # series tab on the photo's top-left corner
    tab = f"BOOK {SERIES_NUMBER}"
    tf = font("Anton-Regular.ttf", 110 * s)
    tx0, ty0 = x0 + 110 * s, photo_top + 90 * s
    tw = d.textlength(tab, font=tf)
    d.rectangle((tx0, ty0, tx0 + tw + 90 * s, ty0 + 175 * s), fill=BLACK)
    text_at(d, tx0 + (tw + 90 * s) / 2, ty0 + 32 * s, tab, tf, WHITE)


# ------------------------------------------------------------------ back
BACK_HEAD = ("MEASURE IT.", "CHECK IT.", "DECIDE IT.")
BACK_BODY = ("Part B of the Certified Welding Inspector exam is hands-on: you measure weld replicas "
             "with real gauges, then accept or reject them against a specification. This book lets you "
             "practice that without a replica kit. Every gauge and replica is drawn to exact "
             "dimensions, and every question walks you through the same steps: measure, find the "
             "clause, compare, decide.")
BACK_BULLETS = (
    f"{QUESTIONS} practice questions, every answer explained",
    "Gauge-reading drills: fillet, bridge cam, Hi-Lo, calipers",
    "To-scale fillet, groove, pipe and bend-test replicas",
    "A full practice specification and WPS/PQR exhibits",
    "Two full-length 46-question practical exams",
    "A 3-week study plan and open-book tactics",
)
BACK_DISCLAIMER = ("Independent study guide. Not affiliated with or endorsed by the American Welding Society. "
                   "CWI is used only to identify the exam.")


def wrap_lines(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def trim_to_content(im: Image.Image, pad: int = 24) -> Image.Image:
    """Crop away the white margin around a figure so it fills its frame on the back cover."""
    ink = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 20 else 0)
    box = ink.getbbox()
    if not box:
        return im
    x0, y0, x1, y1 = box
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def draw_back(canvas: Image.Image, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box                      # back trim box; background runs to x=0 (left bleed)
    d = ImageDraw.Draw(canvas)
    margin = 190
    tx, tw = x0 + margin, (x1 - x0) - 2 * margin
    band_top = y1 - (U_H - BOTTOM_BAND_Y)
    d.rectangle((0, 0, x1, band_top), fill=WHITE)
    d.rectangle((0, band_top, x1, canvas.height), fill=BLACK)

    y = y0 + 190
    hf = font("Anton-Regular.ttf", 200)
    for i, line in enumerate(BACK_HEAD):
        f = fit(d, line, "Anton-Regular.ttf", tw, 200) if d.textlength(line, font=hf) > tw else hf
        d.text((tx, y - f.getbbox(line)[1]), line, font=f, fill=ACCENT if i == 2 else BLACK)
        y += 230
    y += 40
    bf = font("DejaVuSerif.ttf", 50)
    for line in wrap_lines(d, BACK_BODY, bf, tw):
        d.text((tx, y), line, font=bf, fill=BLACK)
        y += 74
    y += 50
    lf = font("DejaVuSans-Bold.ttf", 50)
    for b in BACK_BULLETS:
        d.rectangle((tx, y + 14, tx + 30, y + 44), fill=ACCENT)
        for k, line in enumerate(wrap_lines(d, b, lf, tw - 70)):
            d.text((tx + 70, y + k * 66), line, font=lf, fill=BLACK)
        y += 66 * len(wrap_lines(d, b, lf, tw - 70)) + 22

    # three sample figures from the book
    y += 50
    gap = 50
    cell_w = (tw - 2 * gap) // 3
    cell_h = 560
    cf = font("Oswald.ttf", 46)
    for i, (path, cap) in enumerate(BACK_SAMPLES):
        cx0 = tx + i * (cell_w + gap)
        d.rectangle((cx0, y, cx0 + cell_w, y + cell_h), outline=BLACK, width=6, fill=WHITE)
        im = trim_to_content(Image.open(path).convert("RGB"))
        scale = min((cell_w - 60) / im.width, (cell_h - 60) / im.height)   # enlarge or shrink to fill the box
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        canvas.paste(im, (int(cx0 + (cell_w - im.width) / 2), int(y + (cell_h - im.height) / 2)))
        text_at(d, cx0 + cell_w / 2, y + cell_h + 30, cap.upper(), cf, BLACK, spacing=2)
    y += cell_h + 120
    df = font("DejaVuSans.ttf", 34)
    for line in wrap_lines(d, BACK_DISCLAIMER, df, tw):
        d.text((tx, y), line, font=df, fill=GRAY)
        y += 46
    if y > band_top - 20:
        raise ValueError(f"back copy overflows into the bottom band (y={y}, band={band_top}); shorten it")

    # bottom band: author left; barcode area (bottom-right) left empty — KDP overlays its own
    af = font("Oswald.ttf", 80)
    d.text((tx, band_top + (y1 - band_top) / 2 - 50), AUTHOR, font=af, fill=ACCENT)
    barcode_x0 = x1 - (BARCODE_MARGIN_IN + BARCODE_W_IN) * DPI
    author_right = tx + d.textlength(AUTHOR, font=af)
    if author_right > barcode_x0 - 40:
        raise ValueError("author name runs into the barcode area")


# ------------------------------------------------------------------ spine
def draw_spine(canvas: Image.Image, x0: float, x1: float, top: float, bottom: float) -> None:
    d = ImageDraw.Draw(canvas)
    d.rectangle((x0, 0, x1, canvas.height), fill=BLACK)
    width = x1 - x0
    pad = SPINE_SIDE_PAD_IN * DPI
    safe = SPINE_SAFE_END_IN * DPI
    usable_len = (bottom - top) - 2 * safe
    title = "CWI PART B  ·  PRACTICAL, ILLUSTRATED"
    cap = width - 2 * pad
    # build the strip horizontally, then rotate: title (white) ... author (orange)
    tf = font("Anton-Regular.ttf", cap * 0.78)
    af = font("Oswald.ttf", cap * 0.55)
    strip_w = int(usable_len)
    strip = Image.new("RGBA", (strip_w, int(width)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(strip)
    aw = sd.textlength(AUTHOR, font=af)
    while sd.textlength(title, font=tf) + aw + 120 > strip_w:
        tf = font("Anton-Regular.ttf", tf.size - 2)
    cy = width / 2
    tb = tf.getbbox(title)
    sd.text((0, cy - (tb[1] + tb[3]) / 2), title, font=tf, fill=WHITE)
    ab = af.getbbox(AUTHOR)
    sd.text((strip_w - aw, cy - (ab[1] + ab[3]) / 2), AUTHOR, font=af, fill=ACCENT)
    rotated = strip.rotate(-90, expand=True)           # reads top-to-bottom (US convention)
    canvas.paste(rotated, (int(x0), int(top + safe)), rotated)


# ------------------------------------------------------------------ outputs
def ink_extent(img: Image.Image, x0: int, x1: int, bg=BLACK) -> tuple[int, int]:
    """Rows (first, last) inside the spine columns that differ from the spine colour."""
    region = img.crop((x0 + 2, 0, x1 - 2, img.height)).convert("RGB")
    px = region.load()
    rows = [y for y in range(region.height)
            if any(sum(abs(a - b) for a, b in zip(px[x, y], bg)) > 90 for x in range(0, region.width, 3))]
    return rows[0], rows[-1]


def build_wrap() -> Path:
    spine_in = PAGES * PAPER_IN_PER_PAGE
    w_px = round((2 * TRIM_W + spine_in + 2 * BLEED) * DPI)
    h_px = round((TRIM_H + 2 * BLEED) * DPI)
    b = BLEED * DPI
    back_box = (b, b, b + TRIM_W * DPI, b + TRIM_H * DPI)
    spine_x0 = b + TRIM_W * DPI
    spine_x1 = spine_x0 + spine_in * DPI

    canvas = Image.new("RGB", (w_px, h_px), WHITE)
    draw_back(canvas, tuple(int(v) for v in back_box))
    front = Image.new("RGB", (int(w_px - spine_x1), h_px), WHITE)
    draw_front(front, (0, int(b), int(TRIM_W * DPI), int(b + TRIM_H * DPI)))
    canvas.paste(front, (int(spine_x1), 0))
    draw_spine(canvas, spine_x0, spine_x1, b, b + TRIM_H * DPI)

    # verify spine clearance on the rendered pixels (not the intended anchors)
    first, last = ink_extent(canvas, int(spine_x0), int(spine_x1))
    top_clear = (first - b) / DPI
    bot_clear = (b + TRIM_H * DPI - last) / DPI
    print(f"  wrap {w_px}x{h_px}px  spine {spine_in:.3f} in ({spine_x1 - spine_x0:.0f}px)  "
          f"spine text clearance top {top_clear:.3f} in / bottom {bot_clear:.3f} in")
    if min(top_clear, bot_clear) < SPINE_SAFE_END_IN - 0.01:
        raise ValueError("spine text closer than 0.375 in to the trim")

    OUT.mkdir(exist_ok=True)
    png = OUT / f"{SLUG}-Cover-Wrap.png"
    pdf = OUT / f"{SLUG}-Cover-Wrap.pdf"
    canvas.save(png, dpi=(DPI, DPI))
    canvas.save(pdf, resolution=DPI)
    return png


def build_ebook() -> Path:
    img = Image.new("RGB", (EBOOK_W, EBOOK_H), WHITE)
    draw_front(img, (0, 0, EBOOK_W, EBOOK_H))
    out = OUT / f"{SLUG}-Cover-eBook.jpg"
    img.save(out, quality=92)
    return out


if __name__ == "__main__":
    print(build_wrap())
    print(build_ebook())
