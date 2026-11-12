#!/usr/bin/env python3
"""
EPA 608 cover concepts (2026-11-12): three FRONT directions for the user to pick,
rendered at trim size (8.5 x 11 in, 300 DPI) plus a 150 px search thumbnail.
Helpers are copied from the sister book (CRCST/Book-01-HSPA-CRCST/cover_concepts.py,
same pen name); the chosen concept is then built as the full KDP wrap.

  A  series match      navy/gold header (CCMA/CRCST family), gold seam, rooftop
                       condensing-unit photo panel, round gold 800 badge, navy wave foot.
  B  bestseller photo  manifold-gauge photo full bleed, dark top gradient, huge
                       condensed EPA 608, safety-yellow title band, starburst badge.
  C  industrial        charcoal/steel, safety-orange hazard stripes and copper rules,
                       framed rooftop photo, hex-nut 800 badge.

Photos: cover/front-art-{GAUGE,ROOFTOP}.jpg, licences + checks in cover/front-art-*-SOURCE.txt.
All type is drawn live. Every printed count is asserted against the publish manuscript
(800 = 500 chapter items + 3 x 100-item exams, 25 Core / 25 Type I / 25 Type II / 25 Type III).
Nothing on the cover says "official"/"EPA-approved"; no EPA logo or seal-like device.

    python3 cover_concepts.py     # -> cover/concepts/{A,B,C}-front*.png + compare sheets
"""
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter

import generate_book as gb
import strip_verify as sv

ROOT = Path(__file__).parent
COVER = ROOT / "cover"
FONTS = COVER / "fonts"
OUT = COVER / "concepts"

DPI = 300
TW, TH = 2550, 3300                     # 8.5 x 11 in trim
EDGE = round(0.375 * DPI)               # KDP minimum text distance from trim
MARGIN = round(0.55 * DPI)              # comfortable text margin used for layout

TITLE_MAIN, TITLE_REST = "EPA 608", "Universal Exam Study Guide 2027"
assert f"{TITLE_MAIN} {TITLE_REST}" == gb.TITLE                 # == KDP title
TITLE_REST_UP = TITLE_REST.upper()
KICKER = "HVAC REFRIGERANT CERTIFICATION"
AUTHOR = gb.AUTHOR.upper()
N_ITEMS, N_EXAMS, EXAM_LEN, N_CHAPTER, SECTION_LEN = 800, 3, 100, 500, 25
SUB_LINES = [f"{N_EXAMS} Full-Length {EXAM_LEN}-Question Universal Practice Exams",
             "Core · Type I · Type II · Type III",
             "Covers A2L & A3 Refrigerants"]


def assert_counts():
    """Every number printed on the cover must be a true count of the publish manuscript."""
    pub = ROOT / "manuscript-publish"
    files = sorted(pub.glob("*.md"))
    stems = {f.name: len(sv.STEM_RE.findall(f.read_text())) for f in files}
    assert sum(stems.values()) == N_ITEMS == sv.EXPECTED_TOTALS["stems"], stems
    exams = [f for f in files if re.match(r"1[234]-practice-exam-\d\.md", f.name)]
    assert len(exams) == N_EXAMS and all(stems[f.name] == EXAM_LEN for f in exams), exams
    assert N_ITEMS - N_EXAMS * EXAM_LEN == N_CHAPTER
    for f in exams:
        heads = re.findall(r"^### Section \d: (.+?) \(Questions (\d+)-(\d+)\)", f.read_text(), re.M)
        assert [h[0] for h in heads] == ["Core", "Type I", "Type II", "Type III"], (f.name, heads)
        assert all(int(b) - int(a) + 1 == SECTION_LEN for _, a, b in heads), heads
    a2l = (pub / "04-refrigerants-oils-a2l.md").read_text()
    assert "A2L" in a2l and "A3" in a2l
    assert str(N_ITEMS) in gb.SUBTITLE and f"{N_EXAMS} Full-Length Practice Exams" in gb.SUBTITLE
    assert "A2L and A3" in gb.SUBTITLE and "Question Bank" not in gb.SUBTITLE


# ---- helpers (from CRCST cover_concepts.py) --------------------------------
def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONTS / name), max(8, int(size)))
    if weight:
        f.set_variation_by_name(weight)
    return f


def tracked_width(d, text, f, track):
    return sum(d.textlength(c, font=f) for c in text) + track * (len(text) - 1)


def draw_tracked(d, xy, text, f, fill, track=0, anchor="l"):
    """Letter-spaced text; anchor l/c/r on x, y is the top of the line."""
    x, y = xy
    w = tracked_width(d, text, f, track)
    x = x - w / 2 if anchor == "c" else x - w if anchor == "r" else x
    for c in text:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + track
    return w


def fit_size(d, text, name, max_w, start, weight=None, track_em=0.0):
    s = start
    while s > 10:
        f = font(name, s, weight)
        if tracked_width(d, text, f, s * track_em) <= max_w:
            return f
        s -= 4
    return font(name, 10, weight)


def cover_crop(img, w, h, fx=0.5, fy=0.5, zoom=1.0):
    """Scale to fill w x h (times zoom), then crop around the focus point (fx, fy)."""
    s = max(w / img.width, h / img.height) * zoom
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = min(max(0, round(im.width * fx - w / 2)), im.width - w)
    y = min(max(0, round(im.height * fy - h / 2)), im.height - h)
    return im.crop((x, y, x + w, y + h))


def vgrad(w, h, top, bot):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top) * (1 - t) + np.array(bot) * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8))


def starburst(d, cx, cy, R, r, n, fill):
    pts = []
    for i in range(2 * n):
        a = np.pi * i / n
        rad = R if i % 2 == 0 else r
        pts.append((cx + rad * np.cos(a), cy + rad * np.sin(a)))
    d.polygon(pts, fill=fill)


def badge_text(d, cx, cy, R, ink, num_ink=None):
    """800 / PRACTICE / QUESTIONS stacked inside a badge of radius R."""
    d.text((cx, cy - R * 0.17), str(N_ITEMS), font=font("Montserrat-Black.ttf", R * 0.60), fill=num_ink or ink, anchor="mm")
    draw_tracked(d, (cx, cy + R * 0.17), "PRACTICE", font("Montserrat-Black.ttf", R * 0.155), ink, 3, "c")
    draw_tracked(d, (cx, cy + R * 0.37), "QUESTIONS", font("Montserrat-Black.ttf", R * 0.155), ink, 3, "c")


def wave_masks(im, foot_y, amp, edge_px, phase=0.6, freq=1.4):
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    wave = foot_y + amp * np.sin(xx[0] / im.width * np.pi * freq + phase)
    edge = Image.fromarray(((yy >= (wave - edge_px)[None, :]) * 255).astype(np.uint8))
    body = Image.fromarray(((yy >= wave[None, :]) * 255).astype(np.uint8))
    return wave, edge, body


def refill(img, box, mask_fn, grow=7, r=18, grain=3):
    """Repaint the pixels inside `box` picked by mask_fn(rgb array) from their unmasked
    surroundings (normalised Gaussian fill), so local shading carries through."""
    x0, y0, x1, y1 = box
    a = np.asarray(img.crop(box), float)
    m = Image.fromarray((mask_fn(a) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(grow))
    keep = 1 - np.asarray(m, float) / 255
    w = gaussian_filter(keep, r) + 1e-6
    fill = np.stack([gaussian_filter(a[..., c] * keep, r) / w for c in range(3)], axis=2)
    fill += np.random.default_rng(1).normal(0, grain, a.shape)
    soft = np.asarray(m.filter(ImageFilter.GaussianBlur(2)), float)[..., None] / 255
    out = a * (1 - soft) + fill * soft
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (x0, y0))
    return img


def light_print(a):
    """Near-white garment print: min(R,G,B) above the grey shirt's range."""
    return a.min(axis=2) > 150


def hub_ink(cx, cy, rx, ry):
    """Mask factory for the maker mark on a pale dial hub. The mark's teal ink is much greener
    than red while the black needle is near-neutral; the needle (plus a margin) is kept; the
    ellipse (box-local centre/radii) keeps the teal scale ring outside the hub untouched."""
    def fn(a):
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        disc = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
        gr = a[..., 1] - a[..., 0]
        needle = (gr < 14) & (a.mean(axis=2) < 80)
        needle = np.asarray(Image.fromarray((needle * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)), bool)
        lum = a.mean(axis=2)
        paper = np.median(lum[disc & ~needle])
        return disc & ~needle & (((gr > 16) & (a[..., 0] < 115)) | (lum < paper - 10))
    return fn


def photo(name):
    im = Image.open(COVER / f"front-art-{name}.jpg").convert("RGB")
    if name == "GAUGE":       # tiny maker marks at both dial hubs (see SOURCE.txt)
        # (hub box, hub centre and radii relative to the box) for the high and low side dials
        for box, ell in (((2150, 2400, 2380, 2560), (108, 88, 72, 50)),
                         ((1680, 2800, 1900, 2960), (110, 88, 70, 50))):
            im = refill(im, box, hub_ink(*ell), grow=3, r=7, grain=2)
    elif name == "ROOFTOP":   # partial generic shirt print (see SOURCE.txt)
        im = refill(im, (600, 800, 960, 1120), light_print)
    return im


ROOF_SAFE = 0.70     # rating plate + warning label sit right of 72% of the ROOFTOP frame


def rooftop_crop(w, h, fy=0.5, zoom=1.5):
    """Left-anchored ROOFTOP crop that never reaches the unit's labelled side panel."""
    src = photo("ROOFTOP")
    s = max(w / src.width, h / src.height) * zoom
    assert w / (src.width * s) <= ROOF_SAFE, "ROOFTOP crop would show the rating plate"
    assert src.width * s / zoom >= w and s <= 1.0, "ROOFTOP crop below 300 DPI"
    out = np.asarray(cover_crop(src, w, h, fx=0.0, fy=fy, zoom=zoom), float) / 255
    out = out ** 0.78 * 1.06                       # lift the shaded side: it reads too dark at thumbnail size
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


class Txt:
    """Draw text and record its box, so every concept is checked against the 0.375 in trim margin."""

    def __init__(self, im):
        self.d, self.boxes = ImageDraw.Draw(im), []

    def text(self, xy, s, f, fill, anchor=None):
        self.d.text(xy, s, font=f, fill=fill, anchor=anchor)
        self.boxes.append((s, self.d.textbbox(xy, s, font=f, anchor=anchor)))

    def tracked(self, xy, s, f, fill, track, anchor="l"):
        w = draw_tracked(self.d, xy, s, f, fill, track, anchor)
        x = xy[0] - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        _, t, _, b = self.d.textbbox((0, xy[1]), s, font=f)
        self.boxes.append((s, (x, t, x + w, b)))

    def centred_big(self, cx, top, s, f, fill):
        """Glyph-tight horizontal centring with the ink top at `top`; returns the ink bottom."""
        x0, t, x1, b = self.d.textbbox((0, 0), s, font=f)
        self.text((cx - (x1 - x0) / 2 - x0, top - t), s, f, fill)
        return top + (b - t)

    def check(self, key):
        bad = [(s, tuple(round(v) for v in bx)) for s, bx in self.boxes
               if bx[0] < EDGE or bx[1] < EDGE or bx[2] > TW - EDGE or bx[3] > TH - EDGE]
        assert not bad, f"{key}: text within 0.375 in of trim: {bad}"


# ---- A: series match (navy/gold) ---------------------------------------------
A_TOP, A_BOT = (16, 36, 74), (9, 22, 50)
A_ARC = (34, 58, 104)
GOLD = (240, 182, 50)
A_SUB = (206, 218, 240)
A_KICK = (150, 186, 236)
NAVY, NAVY_D = (18, 40, 84), (8, 20, 46)


def concept_a():
    im = Image.new("RGB", (TW, TH), (238, 240, 244))
    head = 1330
    im.paste(vgrad(TW, head, A_TOP, A_BOT), (0, 0))
    d = ImageDraw.Draw(im)
    for k in range(6):                                  # faint arcs, upper right (series motif)
        r = 260 + k * 110
        cx, cy = TW - 120, -260
        d.arc((cx - r, cy - r, cx + r, cy + r), 90, 200, fill=A_ARC, width=6)
    T = Txt(im)
    cx = TW // 2
    T.tracked((cx, 170), KICKER, font("Montserrat-Bold.ttf", 80), A_KICK, 12, "c")
    f = fit_size(d, TITLE_MAIN, "Montserrat-Black.ttf", TW - 2 * MARGIN, 600)
    y = T.centred_big(cx, 320, TITLE_MAIN, f, (255, 255, 255)) + 70
    f2 = fit_size(d, TITLE_REST_UP, "Montserrat-Black.ttf", TW - 2 * MARGIN, 140, track_em=0.03)
    T.tracked((cx, y), TITLE_REST_UP, f2, GOLD, f2.size * 0.03, "c")
    y += int(f2.size * 1.45)
    fs = fit_size(d, SUB_LINES[0], "Montserrat-SemiBold.ttf", TW - 2 * MARGIN, 72)
    for ln in SUB_LINES:
        T.text((cx, y), ln, fs, A_SUB, "ma")
        y += int(fs.size * 1.32)
    assert y + 40 < head, (y, head)
    # foot: navy wave with a gold edge
    wave, edge, body = wave_masks(im, TH - 470, 60, 24)
    top, bot = head, int(wave.max())
    ph = rooftop_crop(TW, bot - top, fy=0.36)
    im.paste(ph, (0, top))
    im.paste(Image.new("RGB", im.size, GOLD), (0, 0), edge)
    im.paste(vgrad(TW, TH, NAVY, NAVY_D), (0, 0), body)
    d = ImageDraw.Draw(im)
    T.d = d
    # seam: gold rule with a centred diamond
    d.rectangle((0, head - 8, TW, head + 8), fill=GOLD)
    s = 46
    d.polygon([(cx, head - s), (cx + s, head), (cx, head + s), (cx - s, head)], fill=GOLD)
    d.polygon([(cx, head - 20), (cx + 20, head), (cx, head + 20), (cx - 20, head)], fill=A_BOT)
    # round badge: white rim, gold disc, navy ink (no seal motifs: no text ring, no emblem)
    bx, by, R = TW - 440, head + 380, 260
    d.ellipse((bx - R, by - R, bx + R, by + R), fill=(255, 255, 255))
    r = R * 0.90
    d.ellipse((bx - r, by - r, bx + r, by + r), fill=GOLD)
    badge_text(d, bx, by, R, NAVY_D)
    T.tracked((cx, TH - 285), AUTHOR, font("Montserrat-Bold.ttf", 76), (255, 255, 255), 20, "c")
    T.check("A")
    return im


# ---- B: bestseller photo (GAUGE full bleed) ----------------------------------
B_DARK = (10, 14, 22)
SAFETY = (255, 205, 0)
B_BAND = (14, 18, 28)


def concept_b():
    ph = cover_crop(photo("GAUGE"), TW, TH, fx=0.50, fy=0.40, zoom=1.3)
    arr = np.asarray(ph, float)
    # warm the teal cast slightly so the red gauges pop
    arr = np.clip(255 * (arr / 255) ** 0.88 * np.array([1.08, 1.02, 0.95]), 0, 255)
    t = np.clip(1 - np.linspace(0, 1, TH) / 0.52, 0, 1)
    a = (0.94 * (3 * t ** 2 - 2 * t ** 3))[:, None, None]          # smoothstep: no visible cut-off line
    arr = arr * (1 - a) + np.array(B_DARK) * a
    im = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(im)
    T = Txt(im)
    cx = TW // 2
    T.tracked((cx, 170), KICKER, font("Montserrat-Bold.ttf", 84), SAFETY, 16, "c")
    f = fit_size(d, TITLE_MAIN, "Anton-Regular.ttf", TW - 2 * MARGIN, 1100)
    yb = T.centred_big(cx, 330, TITLE_MAIN, f, (255, 255, 255))
    band_y0, band_h = yb + 70, 270
    d.rectangle((0, band_y0, TW, band_y0 + band_h), fill=SAFETY)
    fb = fit_size(d, TITLE_REST_UP, "Montserrat-Black.ttf", TW - 2 * MARGIN, 140, track_em=0.03)
    _, tt, _, bb = d.textbbox((0, 0), TITLE_REST_UP, font=fb)
    T.tracked((cx, band_y0 + (band_h - (bb - tt)) / 2 - tt), TITLE_REST_UP, fb, B_DARK, fb.size * 0.03, "c")
    # starburst badge, left over the plain wall/conduit (keeps the gauges clear)
    bx, by = 470, band_y0 + band_h + 400
    starburst(d, bx, by, 330, 282, 24, (255, 255, 255))
    starburst(d, bx, by, 312, 266, 24, SAFETY)
    badge_text(d, bx, by, 300, B_DARK)
    # bottom subtitle band
    by0 = TH - 720
    im.paste(Image.new("RGB", (TW, TH - by0), B_BAND), (0, by0))
    d.rectangle((0, by0, TW, by0 + 18), fill=SAFETY)
    fs = fit_size(d, SUB_LINES[0], "Montserrat-SemiBold.ttf", TW - 2 * MARGIN, 76)
    y = by0 + 80
    for ln in SUB_LINES:
        T.text((cx, y), ln, fs, (255, 255, 255), "ma")
        y += int(fs.size * 1.32)
    assert y + 30 < TH - 260, y
    T.tracked((cx, TH - 250), AUTHOR, font("Montserrat-Bold.ttf", 72), SAFETY, 20, "c")
    T.check("B")
    return im


# ---- C: industrial (charcoal + safety orange + copper) -----------------------
C_BG_T, C_BG_B = (40, 44, 50), (24, 27, 32)
ORANGE = (255, 122, 26)
COPPER = (196, 118, 74)
C_SOFT = (204, 210, 218)


def hazard_band(im, y0, y1, a, b, w=110):
    """Full-bleed diagonal hazard stripes between y0 and y1."""
    d = ImageDraw.Draw(im)
    d.rectangle((0, y0, TW, y1), fill=b)
    h = y1 - y0
    x = -h
    while x < TW + h:
        d.polygon([(x, y1), (x + w, y1), (x + w + h, y0), (x + h, y0)], fill=a)
        x += 2 * w


def hexagon(d, cx, cy, R, fill):
    d.polygon([(cx + R * np.cos(np.pi / 3 * k), cy + R * np.sin(np.pi / 3 * k)) for k in range(6)], fill=fill)


def concept_c():
    im = vgrad(TW, TH, C_BG_T, C_BG_B)
    # faint brushed-steel texture
    rng = np.random.default_rng(608)
    noise = rng.normal(0, 5, (TH, 1, 1)).repeat(TW, axis=1)
    im = Image.fromarray(np.clip(np.asarray(im, float) + noise, 0, 255).astype(np.uint8))
    hazard_band(im, 0, 70, ORANGE, (24, 24, 24))
    d = ImageDraw.Draw(im)
    T = Txt(im)
    x = MARGIN
    T.tracked((x, 190), KICKER, font("Montserrat-Bold.ttf", 78), ORANGE, 12)
    f = fit_size(d, TITLE_MAIN, "Anton-Regular.ttf", TW - 2 * MARGIN, 900)
    x0, t, _, b = d.textbbox((0, 0), TITLE_MAIN, font=f)
    T.text((x - x0, 330 - t), TITLE_MAIN, f, (255, 255, 255))
    y = 330 + (b - t) + 60
    d.rectangle((x, y, TW - MARGIN, y + 12), fill=COPPER)
    y += 50
    f2 = fit_size(d, TITLE_REST_UP, "Montserrat-Black.ttf", TW - 2 * MARGIN, 140, track_em=0.02)
    T.tracked((x, y), TITLE_REST_UP, f2, ORANGE, f2.size * 0.02)
    y += int(f2.size * 1.5)
    fs = fit_size(d, SUB_LINES[0], "Montserrat-SemiBold.ttf", TW - 2 * MARGIN - 70, 68)
    for ln in SUB_LINES:
        d.rectangle((x, y + fs.size * 0.30, x + 30, y + fs.size * 0.30 + 30), fill=ORANGE)
        T.text((x + 64, y), ln, fs, C_SOFT)
        y += int(fs.size * 1.38)
    # framed photo: orange frame, copper hairline
    py0, py1 = y + 70, TH - 420
    x0, x1 = MARGIN - 40, TW - MARGIN + 40
    d.rectangle((x0 - 18, py0 - 18, x1 + 18, py1 + 18), fill=ORANGE)
    d.rectangle((x0 - 4, py0 - 4, x1 + 4, py1 + 4), fill=(20, 20, 22))
    im.paste(rooftop_crop(x1 - x0, py1 - py0, fy=0.42), (x0, py0))
    d = ImageDraw.Draw(im)
    T.d = d
    # hex-nut badge overlapping the photo's top-right corner
    bx, by, R = x1 - 300, py0 + 30, 280
    hexagon(d, bx, by, R + 18, (20, 20, 22))
    hexagon(d, bx, by, R, ORANGE)
    d.ellipse((bx - R * 0.80, by - R * 0.80, bx + R * 0.80, by + R * 0.80), outline=(20, 20, 22), width=8)
    badge_text(d, bx, by, R * 0.86, (20, 20, 22))
    # foot: author then hazard stripes
    T.tracked((x, TH - 330), AUTHOR, font("Montserrat-Bold.ttf", 76), (255, 255, 255), 20)
    d.rectangle((TW - MARGIN - 420, TH - 300, TW - MARGIN, TH - 288), fill=COPPER)
    hazard_band(im, TH - 150, TH, ORANGE, (24, 24, 24))
    T.check("C")
    return im


CONCEPTS = {"A": ("Series navy/gold", concept_a),
            "B": ("Bestseller photo", concept_b),
            "C": ("Industrial", concept_c)}


def main():
    assert_counts()
    OUT.mkdir(parents=True, exist_ok=True)
    fulls, thumbs = [], []
    for key, (label, fn) in CONCEPTS.items():
        im = fn()
        assert im.size == (TW, TH)
        im.save(OUT / f"{key}-front.png", dpi=(DPI, DPI))
        t = im.resize((150, round(150 * TH / TW)), Image.LANCZOS)
        t.save(OUT / f"{key}-front-150px.png")
        fulls.append((key, label, im.resize((760, round(760 * TH / TW)), Image.LANCZOS)))
        thumbs.append(t)
        print(f"  {key}: {label}")
    h = fulls[0][2].height
    sheet = Image.new("RGB", (len(fulls) * 800 + 40, h + 140), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    for i, (key, label, im) in enumerate(fulls):
        x = 40 + i * 800
        sheet.paste(im, (x, 100))
        d.text((x, 30), f"{key}. {label}", font=font("Montserrat-Bold.ttf", 34), fill=(30, 30, 30))
    sheet.save(OUT / "compare.png")
    # search-results mock: thumbnails at true 150 px on white, as Amazon shows them
    ts = Image.new("RGB", (len(thumbs) * 180 + 30, 194 + 60), (255, 255, 255))
    for i, t in enumerate(thumbs):
        ts.paste(t, (30 + i * 180, 30))
    ts.save(OUT / "compare-150px.png")
    print("  ->", OUT)


if __name__ == "__main__":
    main()
