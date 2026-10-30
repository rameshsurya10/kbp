#!/usr/bin/env python3
"""
CCMA cover concepts (2026-10-29): three FRONT directions for the user to pick,
rendered at trim size (8.5 x 11 in, 300 DPI) plus a 150 px search thumbnail.
The chosen one is then built as the full KDP wrap (spine for the final page
count, back copy, barcode corner clear) and shown finished before any upload.

  A  series curve   the Phlebotomy (same pen name, NHA series) look in emerald:
                    ivory paper, curved emerald field holding a duotone
                    blood-pressure photo, white serif title, laurel seal.
  B  editorial      the SIE-style split the user asked for there, recoloured:
                    white over deep forest green, ochre bar, spaced serif caps.
  C  bestseller     huge condensed CCMA, coral title band, gold starburst,
                    bright photo of a clinician in scrubs, navy subtitle band.

Photos: cover/front-art-*.jpg, licences in cover/front-art-*-SOURCE.txt. All
type is drawn live here; every printed count is a true count of the book.

    python3 cover_concepts.py            # -> cover/concepts/{A,B,C}-front*.png + compare sheets
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.interpolate import CubicSpline

import generate_book as gb

ROOT = Path(__file__).parent
COVER = ROOT / "cover"
FONTS = COVER / "fonts"
OUT = COVER / "concepts"

DPI = 300
TW, TH = 2550, 3300                     # 8.5 x 11 in trim
MARGIN = round(0.55 * DPI)              # outer text margin from trim

TITLE_TOP, TITLE_MAIN, TITLE_REST = "NHA", "CCMA", "EXAM STUDY GUIDE 2027"
assert f"{TITLE_TOP} {TITLE_MAIN} {TITLE_REST}" == gb.TITLE.upper()   # == KDP title (caps on cover)
SUBTITLE = gb.SUBTITLE                                               # == KDP subtitle
AUTHOR = gb.AUTHOR.upper()
N_ITEMS = 900                           # 600 chapter + 2 x 150 exam items
N_EXAMS = 2
EXAM_LEN = 150
assert str(N_ITEMS) in SUBTITLE and str(EXAM_LEN) in SUBTITLE


# ---- type helpers ---------------------------------------------------------
def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONTS / name), max(8, int(size)))
    if weight:
        f.set_variation_by_name(weight)
    return f


def pf(size, weight="Regular"):
    return font("PlayfairDisplay-LF.ttf", size, weight)   # lining digits (see SIE cover_editorial)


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


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def cover_crop(img, w, h, fx=0.5, fy=0.5):
    """Scale to fill w x h, then crop around the focus point (fx, fy)."""
    s = max(w / img.width, h / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = min(max(0, round(im.width * fx - w / 2)), im.width - w)
    y = min(max(0, round(im.height * fy - h / 2)), im.height - h)
    return im.crop((x, y, x + w, y + h))


def duotone(img, ramp):
    g = np.asarray(img.convert("L"), dtype=float) / 255
    xs = [p for p, _ in ramp]
    out = np.stack([np.interp(g, xs, [c[i] for _, c in ramp]) for i in range(3)], -1)
    return Image.fromarray(out.astype(np.uint8))


def curve(pts, n):
    """Smooth curve through (t, value) control points, sampled at n steps of t in [0, 1]."""
    t, v = zip(*pts)
    return CubicSpline(t, v)(np.linspace(0, 1, n))


def photo_bp():
    # Top 42% only: the gauge in the lower half carries a maker brand (SOURCE.txt).
    im = Image.open(COVER / "front-art-BP.jpg").convert("RGB")
    return im.crop((0, 0, im.width, int(im.height * 0.42)))


# ---- A: series curve (emerald) ---------------------------------------------
PAPER = (249, 245, 236)
EM_T, EM_B = (12, 104, 78), (6, 64, 50)
EM_DUO = [(0.0, (2, 22, 16)), (0.42, (8, 70, 52)), (0.75, (20, 120, 90)), (1.0, (120, 196, 166))]
EM_INK, EM_RED = (24, 40, 34), (10, 96, 70)
CREAM = (250, 246, 236)


def laurel(d, cx, cy, R, col):
    """Two leafy branches curving up either side of the seal (open at the top)."""
    for side in (-1, 1):
        for k in range(10):
            a = np.radians(-70 + k * 15)                      # from bottom up the side
            px, py = cx + side * R * np.cos(a), cy - R * np.sin(a)
            tang = np.array([-side * np.sin(a), -np.cos(a)])  # direction along the branch, upward
            out = np.array([side * np.cos(a), -np.sin(a)])    # outward from the centre
            for lean in (-1, 1):                              # a leaf pair at each node
                u = tang * 0.75 + out * 0.65 * lean
                u /= np.linalg.norm(u)
                v = np.array([-u[1], u[0]])
                L, W = R * 0.17, R * 0.065
                c0 = np.array([px, py]) + u * L
                pts = [tuple(c0 + u * L * np.cos(t) + v * W * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 24)]
                d.polygon(pts, fill=col)
        arc = [(cx + side * R * np.cos(np.radians(t)), cy - R * np.sin(np.radians(t))) for t in range(-70, 81, 5)]
        d.line(arc, fill=col, width=6)


def concept_a():
    im = Image.new("RGB", (TW, TH), PAPER)
    yy, xx = np.mgrid[0:TH, 0:TW]
    # Field = below the top-left curve, left of the right sliver, above the lower wave.
    top_left = np.interp(yy[:, 0], np.linspace(-0.06, 0.42, 200) * TH,
                         curve([(0, 0.66), (0.25, 0.47), (0.5, 0.24), (0.75, 0.05), (1, -0.18)], 200) * TW)
    right = np.interp(yy[:, 0], np.linspace(-0.06, 0.45, 200) * TH,
                      curve([(0, 0.875), (0.4, 0.93), (1, 1.07)], 200) * TW, right=TW * 2)
    wave = np.interp(xx[0], np.linspace(-0.06, 1.06, 200) * TW,
                     curve([(0, 0.70), (0.3, 0.725), (0.6, 0.80), (0.85, 0.89), (1, 0.98)], 200) * TH)
    field = (xx >= top_left[:, None]) & (xx <= right[:, None]) & (yy <= wave[None, :])
    photo = duotone(cover_crop(photo_bp(), TW, TH, fx=0.42, fy=0.5), EM_DUO)
    layer = Image.new("RGB", (TW, TH), EM_B)
    layer.paste(photo, (0, 0))
    grad = np.linspace(0, 1, TH)[:, None, None]
    tint = (np.array(EM_T) * (1 - grad) + np.array(EM_B) * grad)
    lay = np.asarray(layer, dtype=float) * 0.78 + tint * 0.22
    mask = Image.fromarray((field * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    im.paste(Image.fromarray(lay.astype(np.uint8)), (0, 0), mask)
    # soft shadow along the paper edges for depth
    sh = Image.fromarray(((~field) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))
    sh_a = (np.asarray(sh, float) / 255) * field * 0.30
    arr = np.asarray(im, float) * (1 - sh_a[..., None])
    im = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(im)
    # laurel seal in the paper corner
    cx, cy, R = 380, 400, 250
    laurel(d, cx, cy, R, EM_RED)
    d.text((cx, cy - 30), str(N_ITEMS), font=pf(150, "Bold"), fill=EM_RED, anchor="mm")
    for i, w in enumerate(("PRACTICE", "QUESTIONS")):
        draw_tracked(d, (cx, cy + 50 + i * 52), w, font("Montserrat-Bold.ttf", 40), EM_INK, 3, "c")
    # title over the photo
    x = MARGIN - 40
    f1 = fit_size(d, f"{TITLE_TOP} {TITLE_MAIN}", "PlayfairDisplay-LF.ttf", TW - 2 * MARGIN, 470, "Bold")
    d.text((x, 1180), f"{TITLE_TOP} {TITLE_MAIN}", font=f1, fill=CREAM)
    f2 = fit_size(d, TITLE_REST, "PlayfairDisplay-LF.ttf", TW - 2 * MARGIN, 170, "Regular", 0.12)
    draw_tracked(d, (x + 8, 1200 + int(f1.size * 1.12)), TITLE_REST, f2, CREAM, f2.size * 0.12)
    # subtitle + author on the lower paper wave
    fs = pf(62, "Regular")
    y = 2700
    for ln in wrap(d, SUBTITLE, fs, 1500):
        d.text((MARGIN, y), ln, font=fs, fill=EM_INK)
        y += 80
    d.line((MARGIN, y + 30, MARGIN + 120, y + 30), fill=EM_RED, width=6)
    draw_tracked(d, (MARGIN, y + 70), AUTHOR, pf(64, "Medium"), EM_INK, 14)
    return im


# ---- B: editorial split (forest + ochre) ------------------------------------
WHITE = (252, 252, 249)
FOREST = (22, 54, 46)
OCHRE = (176, 128, 46)
INK = (26, 34, 32)
ON_DARK, ON_DARK_SOFT = (248, 248, 244), (204, 218, 210)


def concept_b():
    im = Image.new("RGB", (TW, TH), WHITE)
    d = ImageDraw.Draw(im)
    split = int(TH * 0.455)
    d.rectangle((0, split, TW, TH), fill=FOREST)
    d.rectangle((int(TW * 0.062), int(TH * 0.115), int(TW * 0.096), int(TH * 0.815)), fill=OCHRE)
    for r in range(4):                                       # dot grid, upper right
        for c in range(4):
            d.ellipse((1940 + c * 120 - 9, 140 + r * 120 - 9, 1940 + c * 120 + 9, 140 + r * 120 + 9), fill=(46, 52, 50))
    rng = np.random.default_rng(7)                           # dotted wave, lower right
    for k in range(26):
        for t in np.linspace(0, 1, 60):
            x = 1650 + k * 34 + 120 * np.sin(t * 3.2 + k * 0.12)
            y = 2050 + t * 1250
            if x < TW and rng.random() < 0.9:
                r = 3 + 3 * t
                d.ellipse((x - r, y - r, x + r, y + r), fill=(96, 128, 116))
    col = int(TW * 0.176)
    lines = [(TITLE_TOP + " " + TITLE_MAIN, 330), ("EXAM STUDY", 170), ("GUIDE 2027", 170)]
    y = 640
    for text, size in lines:
        f = fit_size(d, text, "PlayfairDisplay-LF.ttf", TW - col - 120, size, "Regular", 0.14)
        draw_tracked(d, (col, y), text, f, INK, f.size * 0.14)
        y += int(f.size * 1.22)
    fs = pf(56, "Regular")
    y = split + 150
    for ln in wrap(d, SUBTITLE.upper(), fs, 1650):
        draw_tracked(d, (col, y), ln, fs, ON_DARK_SOFT, 4)
        y += 82
    draw_tracked(d, (col, y + 90), AUTHOR, pf(64, "Bold"), ON_DARK, 20)
    d.text((TW // 2, TH - 380), str(N_ITEMS), font=pf(170, "Bold"), fill=ON_DARK, anchor="mm")
    draw_tracked(d, (TW // 2, TH - 290), "PRACTICE QUESTIONS", pf(48), ON_DARK_SOFT, 12, "c")
    return im


# ---- C: bestseller (navy / coral / gold) ------------------------------------
NAVY = (18, 38, 78)
CORAL = (214, 64, 58)
GOLD, GOLD_D = (250, 196, 54), (214, 150, 20)


def starburst(d, cx, cy, R, r, n, fill):
    pts = []
    for i in range(2 * n):
        a = np.pi * i / n
        rad = R if i % 2 == 0 else r
        pts.append((cx + rad * np.cos(a), cy + rad * np.sin(a)))
    d.polygon(pts, fill=fill)


def concept_c():
    im = Image.new("RGB", (TW, TH), (255, 255, 255))
    ph_top, ph_bot = int(TH * 0.42), int(TH * 0.845)
    src = Image.open(COVER / "front-art-MA.jpg").convert("RGB")
    photo = cover_crop(src, TW, ph_bot - ph_top, fx=0.58, fy=0.42)
    im.paste(photo, (0, ph_top))
    d = ImageDraw.Draw(im)
    # white top fades into the photo's own white studio background
    fade = np.linspace(1, 0, 260)[:, None, None]            # white melts into the photo's grey studio wall
    strip = np.asarray(im.crop((0, ph_top, TW, ph_top + 260)), float)
    im.paste(Image.fromarray((strip * (1 - fade) + 255 * fade).astype(np.uint8)), (0, ph_top))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, TW, ph_top), fill=(255, 255, 255))
    draw_tracked(d, (MARGIN, 140), "NHA", font("Montserrat-Black.ttf", 150), CORAL, 10)
    f = fit_size(d, TITLE_MAIN, "Anton-Regular.ttf", TW - 2 * MARGIN + 40, 820)
    l, t, r, b = d.textbbox((0, 0), TITLE_MAIN, font=f)
    ty = 330 - t
    d.text((MARGIN - 20, ty), TITLE_MAIN, font=f, fill=NAVY)
    # title band, just under the glyphs
    band_top = ty + b + 50
    fb = fit_size(d, TITLE_REST, "Anton-Regular.ttf", TW - 2 * MARGIN, 190, track_em=0.04)
    bl, bt, br, bb = d.textbbox((0, 0), TITLE_REST, font=fb)
    band_bot = band_top + (bb - bt) + 90
    d.rectangle((0, band_top, TW, band_bot), fill=CORAL)
    draw_tracked(d, (TW // 2, band_top + 45 - bt), TITLE_REST, fb, (255, 255, 255), fb.size * 0.04, "c")
    assert band_bot <= ph_top + 60, (band_bot, ph_top)
    # badge
    cx, cy = 480, ph_top + 420
    starburst(d, cx, cy, 330, 280, 24, GOLD_D)
    d.ellipse((cx - 262, cy - 262, cx + 262, cy + 262), fill=GOLD)
    d.text((cx, cy - 50), str(N_ITEMS), font=font("Anton-Regular.ttf", 230), fill=NAVY, anchor="mm")
    for i, w in enumerate(("PRACTICE", "QUESTIONS")):
        draw_tracked(d, (cx, cy + 80 + i * 66), w, font("Montserrat-Black.ttf", 54), NAVY, 2, "c")
    # subtitle band
    d.rectangle((0, ph_bot, TW, TH), fill=NAVY)
    fs = font("Montserrat-SemiBold.ttf", 56)
    y = ph_bot + 70
    for ln in wrap(d, SUBTITLE, fs, TW - 2 * MARGIN):
        d.text((TW // 2, y), ln, font=fs, fill=(255, 255, 255), anchor="ma")
        y += 74
    draw_tracked(d, (TW // 2, y + 40), AUTHOR, font("Montserrat-Bold.ttf", 60), GOLD, 16, "c")
    return im


# ---- D: A + B combined (editorial type and bar over a toned photo field) -----
FOREST_DUO = [(0.0, (6, 20, 16)), (0.45, (18, 50, 42)), (0.8, (40, 86, 72)), (1.0, (110, 150, 132))]


def photo_field(w, h, ramp, fx=0.42, dark=0.35):
    """Duotone photo darkened toward the bottom so light type stays readable."""
    ph = np.asarray(duotone(cover_crop(photo_bp(), w, h, fx=fx, fy=0.5), ramp), float)
    shade = 1 - dark * np.linspace(0, 1, h)[:, None, None]
    return ph * shade


def editorial_title(d, col, y, ink):
    for text, size in [(TITLE_TOP + " " + TITLE_MAIN, 330), ("EXAM STUDY", 170), ("GUIDE 2027", 170)]:
        f = fit_size(d, text, "PlayfairDisplay-LF.ttf", TW - col - 140, size, "Regular", 0.14)
        draw_tracked(d, (col, y), text, f, ink, f.size * 0.14)
        y += int(f.size * 1.22)
    return y


def seal(d, cx, cy, R, ring, ink):
    laurel(d, cx, cy, R, ring)
    d.text((cx, cy - 30), str(N_ITEMS), font=pf(int(R * 0.6), "Bold"), fill=ink, anchor="mm")
    for i, w in enumerate(("PRACTICE", "QUESTIONS")):
        draw_tracked(d, (cx, cy + R * 0.2 + i * R * 0.21), w, font("Montserrat-Bold.ttf", R * 0.16), ink, 3, "c")


def lower_copy(d, col, y, soft, main):
    fs = pf(56, "Regular")
    for ln in wrap(d, SUBTITLE.upper(), fs, 1650):
        draw_tracked(d, (col, y), ln, fs, soft, 4)
        y += 82
    draw_tracked(d, (col, y + 90), AUTHOR, pf(64, "Bold"), main, 20)


def concept_d1():
    """Curved split: paper top sweeps into an emerald photo field (A), editorial type + ochre bar (B)."""
    im = Image.new("RGB", (TW, TH), PAPER)
    yy, xx = np.mgrid[0:TH, 0:TW]
    edge = np.interp(xx[0], np.linspace(-0.05, 1.05, 200) * TW,
                     curve([(0, 0.585), (0.35, 0.57), (0.7, 0.535), (1, 0.48)], 200) * TH)
    field = yy >= edge[None, :]
    ph = photo_field(TW, TH, EM_DUO, dark=0.45)
    mask = Image.fromarray((field * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    im.paste(Image.fromarray(ph.astype(np.uint8)), (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.rectangle((int(TW * 0.062), int(TH * 0.115), int(TW * 0.096), int(TH * 0.815)), fill=OCHRE)
    seal(d, 2080, 330, 210, EM_RED, EM_RED)
    col = int(TW * 0.176)
    editorial_title(d, col, 660, INK)
    lower_copy(d, col, int(TH * 0.655), (226, 238, 230), CREAM)
    return im


def concept_d2():
    """Straight split (B) with the toned photo filling the lower half (A) and the laurel seal at the foot."""
    im = Image.new("RGB", (TW, TH), WHITE)
    split = int(TH * 0.455)
    ph = photo_field(TW, TH - split, FOREST_DUO, dark=0.40)
    im.paste(Image.fromarray(ph.astype(np.uint8)), (0, split))
    d = ImageDraw.Draw(im)
    d.rectangle((int(TW * 0.062), int(TH * 0.115), int(TW * 0.096), int(TH * 0.815)), fill=OCHRE)
    for r in range(4):
        for c in range(4):
            d.ellipse((1940 + c * 120 - 9, 140 + r * 120 - 9, 1940 + c * 120 + 9, 140 + r * 120 + 9), fill=(46, 52, 50))
    col = int(TW * 0.176)
    editorial_title(d, col, 640, INK)
    lower_copy(d, col, split + 150, ON_DARK_SOFT, ON_DARK)
    seal(d, TW // 2, TH - 400, 210, (214, 176, 96), ON_DARK)
    return im


# ---- E: the user's reference style (2026-10-29): light studio grey, big navy sans,
# stethoscope + clipboard photo, exam name along the foot. Style only: our own
# photo (front-art-CLIP.jpg), our own wording and true counts.
E_BG = (238, 237, 235)
E_NAVY = (28, 58, 98)
E_NAVY_SOFT = (52, 84, 124)


def photo_clip():
    im = Image.open(COVER / "front-art-CLIP.jpg").convert("RGB")
    im = im.crop((int(im.width * 0.345), 0, im.width, im.height))      # pills/bottle cropped out (SOURCE.txt)
    a = np.asarray(im, float) * (238 / 217)                           # lift the studio grey to the cover grey
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def feather(w, h, edge):
    m = np.ones((h, w))
    ramp = np.linspace(0, 1, edge)
    m[:edge] *= ramp[:, None]; m[-edge:] *= ramp[::-1][:, None]
    m[:, :edge] *= ramp[None, :]; m[:, -edge:] *= ramp[::-1][None, :]
    return Image.fromarray((m * 255).astype(np.uint8))


def concept_e():
    im = Image.new("RGB", (TW, TH), E_BG)
    src = photo_clip()
    src = src.crop((0, int(src.height * 0.12), src.width, int(src.height * 0.95)))   # whole clipboard + stethoscope
    py, ph_h = int(TH * 0.425), int(TH * 0.445)
    pw = round(src.width * ph_h / src.height)
    ph = src.resize((pw, ph_h), Image.LANCZOS)
    im.paste(ph, ((TW - pw) // 2, py), feather(pw, ph_h, 160))
    d = ImageDraw.Draw(im)
    cx = TW // 2
    d.text((cx, 200), "NHA", font=font("Montserrat-Bold.ttf", 120), fill=E_NAVY_SOFT, anchor="ma")
    f = fit_size(d, TITLE_MAIN, "Montserrat-Black.ttf", TW - 2 * MARGIN, 560)
    l, t, r, b = d.textbbox((0, 0), TITLE_MAIN, font=f)
    d.text((cx - (r - l) / 2 - l, 380 - t), TITLE_MAIN, font=f, fill=E_NAVY)
    y = 380 + (b - t) + 60
    f2 = fit_size(d, "Exam Study Guide 2027", "Montserrat-Bold.ttf", TW - 2 * MARGIN, 190)
    d.text((cx, y), "Exam Study Guide 2027", font=f2, fill=E_NAVY, anchor="ma")
    y += int(f2.size * 1.25)
    fs = font("Montserrat-SemiBold.ttf", 76)
    for ln in ["900 Practice Questions + 2 Full-Length", "150-Question Practice Exams",
               "+ Plain-English Review"]:
        d.text((cx, y), ln, font=fs, fill=E_NAVY_SOFT, anchor="ma")
        y += 98
    assert y < py + 80, y
    y = int(TH * 0.885)
    d.text((cx, y), "Certified Clinical Medical Assistant Exam", font=fit_size(
        d, "Certified Clinical Medical Assistant Exam", "Montserrat-Bold.ttf", TW - 2 * MARGIN, 92),
        fill=E_NAVY, anchor="ma")
    draw_tracked(d, (cx, y + 140), AUTHOR, font("Montserrat-SemiBold.ttf", 58), E_NAVY_SOFT, 14, "c")
    return im


# ---- E variants: the reference layout dressed with colour and motifs --------
TEAL, TEAL_D = (0, 140, 150), (0, 104, 114)
CORAL_E = (232, 92, 74)
GOLD_E = (240, 186, 60)
PALE_BLUE = (226, 238, 247)


def vgrad(w, h, top, bot):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top) * (1 - t) + np.array(bot) * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8))


def ecg(d, y, x0, x1, col, width, amp=110):
    """A heartbeat trace: flat, small P bump, sharp QRS spike, T bump, flat."""
    w = x1 - x0
    u = [0, .30, .34, .37, .40, .43, .455, .48, .51, .56, .60, .64, .68, 1]
    v = [0, 0, -.12, 0, 0, .25, -1.0, .55, 0, 0, -.22, 0, 0, 0]
    d.line([(x0 + a * w, y + b * amp) for a, b in zip(u, v)], fill=col, width=width, joint="curve")


def badge(d, cx, cy, R, fill, ring, ink, num_ink=None):
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=ring)
    r = R * 0.88
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    rr = R * 0.80
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=ring, width=max(3, int(R * 0.025)))
    d.text((cx, cy - R * 0.16), str(N_ITEMS), font=font("Montserrat-Black.ttf", R * 0.62), fill=num_ink or ink, anchor="mm")
    draw_tracked(d, (cx, cy + R * 0.20), "PRACTICE", font("Montserrat-Bold.ttf", R * 0.15), ink, 3, "c")
    draw_tracked(d, (cx, cy + R * 0.38), "QUESTIONS", font("Montserrat-Bold.ttf", R * 0.15), ink, 3, "c")


def card(im, photo, box, radius=60, shadow=40):
    """Photo in a rounded white card with a soft drop shadow."""
    x0, y0, x1, y1 = box
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 18, y0 + 30, x1 + 18, y1 + 30), radius, fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow))
    im.paste(Image.new("RGB", im.size, (40, 50, 70)), (0, 0), sh)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius, fill=255)
    im.paste(Image.new("RGB", im.size, (255, 255, 255)), (0, 0), m)
    pad = 26
    inner = cover_crop(photo, x1 - x0 - 2 * pad, y1 - y0 - 2 * pad, fx=0.5, fy=0.5)
    m2 = Image.new("L", inner.size, 0)
    ImageDraw.Draw(m2).rounded_rectangle((0, 0, inner.width - 1, inner.height - 1), radius - pad, fill=255)
    im.paste(inner, (x0 + pad, y0 + pad), m2)


def clip_scene():
    src = photo_clip()
    return src.crop((0, int(src.height * 0.12), src.width, int(src.height * 0.95)))


def e_title(d, top_y, navy, accent, nha_col, sub_col, light=False):
    cx = TW // 2
    d.text((cx, top_y), "NHA", font=font("Montserrat-Bold.ttf", 120), fill=nha_col, anchor="ma")
    f = fit_size(d, TITLE_MAIN, "Montserrat-Black.ttf", TW - 2 * MARGIN, 560)
    l, t, r, b = d.textbbox((0, 0), TITLE_MAIN, font=f)
    y0 = top_y + 180
    d.text((cx - (r - l) / 2 - l, y0 - t), TITLE_MAIN, font=f, fill=navy)
    y = y0 + (b - t) + 60
    f2 = fit_size(d, "Exam Study Guide 2027", "Montserrat-Bold.ttf", TW - 2 * MARGIN, 190)
    w1 = d.textlength("Exam Study Guide ", font=f2)
    w = d.textlength("Exam Study Guide 2027", font=f2)
    d.text((cx - w / 2, y), "Exam Study Guide ", font=f2, fill=navy)
    d.text((cx - w / 2 + w1, y), "2027", font=f2, fill=accent)
    y += int(f2.size * 1.25)
    fs = font("Montserrat-SemiBold.ttf", 74)
    for ln in ["900 Practice Questions + 2 Full-Length", "150-Question Practice Exams",
               "+ Plain-English Review"]:
        d.text((cx, y), ln, font=fs, fill=sub_col, anchor="ma")
        y += 96
    return y


def e_foot(d, y, col, author_col):
    cx = TW // 2
    t = "Certified Clinical Medical Assistant Exam"
    d.text((cx, y), t, font=fit_size(d, t, "Montserrat-Bold.ttf", TW - 2 * MARGIN, 92), fill=col, anchor="ma")
    draw_tracked(d, (cx, y + 140), AUTHOR, font("Montserrat-SemiBold.ttf", 58), author_col, 14, "c")


def concept_e1():
    """Navy + teal: corner triangles, teal heartbeat line, gold badge on the photo."""
    im = vgrad(TW, TH, (246, 247, 247), (232, 233, 231))
    d = ImageDraw.Draw(im)
    d.polygon([(TW, 0), (TW - 620, 0), (TW, 520)], fill=TEAL)
    d.polygon([(TW, 0), (TW - 360, 0), (TW, 300)], fill=E_NAVY)
    d.polygon([(0, TH), (0, TH - 340), (420, TH)], fill=TEAL)
    d.polygon([(0, TH), (0, TH - 190), (235, TH)], fill=E_NAVY)
    y = e_title(d, 190, E_NAVY, TEAL, TEAL_D, E_NAVY_SOFT)
    sc = clip_scene()
    py, ph_h = y + 60, int(TH * 0.40)
    pw = round(sc.width * ph_h / sc.height)
    im.paste(sc.resize((pw, ph_h), Image.LANCZOS), ((TW - pw) // 2, py), feather(pw, ph_h, 160))
    d = ImageDraw.Draw(im)
    ecg(d, py + ph_h + 40, MARGIN, TW - MARGIN, TEAL, 10, 90)
    badge(d, TW - 560, py + 300, 230, E_NAVY, GOLD_E, (255, 255, 255), GOLD_E)
    e_foot(d, int(TH * 0.885), E_NAVY, TEAL_D)
    return im


def concept_e2():
    """Navy header block with white title, light photo area, coral badge on the seam, teal foot band."""
    im = Image.new("RGB", (TW, TH), (240, 240, 238))
    d = ImageDraw.Draw(im)
    head = 1490                                              # below the subtitle's last line
    im.paste(vgrad(TW, head, (24, 50, 92), (14, 34, 66)), (0, 0))
    d = ImageDraw.Draw(im)
    for k in range(6):                                       # faint concentric arcs, upper right
        r = 260 + k * 110
        d.arc((TW - 120 - r, -260 - r, TW - 120 + r, -260 + r), 90, 200, fill=(44, 74, 118), width=6)
    y = e_title(d, 150, (255, 255, 255), CORAL_E, (120, 200, 210), (196, 214, 236))
    assert y + 60 < head, y
    foot = int(TH * 0.865)
    sc = clip_scene()
    py, ph_h = head + 60, foot - head - 100
    pw = round(sc.width * ph_h / sc.height)
    im.paste(sc.resize((pw, ph_h), Image.LANCZOS), ((TW - pw) // 2, py), feather(pw, ph_h, 150))
    d = ImageDraw.Draw(im)
    ecg(d, head, 0, TW, CORAL_E, 12, 120)
    badge(d, TW - 470, head + 300, 230, CORAL_E, (255, 255, 255), (255, 255, 255))
    d.rectangle((0, foot, TW, TH), fill=TEAL_D)
    e_foot(d, foot + 85, (255, 255, 255), (200, 236, 238))
    return im


def concept_e3():
    """Soft blue: pale blue gradient, dot pattern, photo in a white rounded card, coral accents."""
    im = vgrad(TW, TH, (236, 244, 250), (208, 226, 242))
    d = ImageDraw.Draw(im)
    for r in range(7):
        for c in range(7):
            x, y = 120 + c * 70, 1500 + r * 70
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(160, 190, 220))
    d.ellipse((TW - 700, -500, TW + 500, 700), fill=(214, 230, 244))
    d.ellipse((TW - 520, -340, TW + 340, 520), fill=(196, 218, 238))
    y = e_title(d, 190, E_NAVY, CORAL_E, CORAL_E, E_NAVY_SOFT)
    box = (int(TW * 0.17), y + 80, int(TW * 0.83), int(TH * 0.845))
    card(im, clip_scene(), box)
    d = ImageDraw.Draw(im)
    badge(d, box[2] - 40, box[1] + 120, 220, CORAL_E, (255, 255, 255), (255, 255, 255))
    d.rounded_rectangle((TW // 2 - 160, int(TH * 0.868), TW // 2 + 160, int(TH * 0.868) + 12), 6, fill=CORAL_E)
    e_foot(d, int(TH * 0.885), E_NAVY, E_NAVY_SOFT)
    return im


def concept_e4():
    """White + coral swoosh behind the photo, navy badge with gold numerals, coral rules."""
    im = Image.new("RGB", (TW, TH), (250, 250, 248))
    d = ImageDraw.Draw(im)
    yy, xx = np.mgrid[0:TH, 0:TW]
    top = np.interp(xx[0], [0, TW * 0.5, TW], [TH * 0.62, TH * 0.55, TH * 0.47])
    bot = np.interp(xx[0], [0, TW * 0.5, TW], [TH * 0.80, TH * 0.86, TH * 0.83])
    band = (yy >= top[None, :]) & (yy <= bot[None, :])
    col = vgrad(TW, TH, (240, 120, 100), (214, 70, 60))
    im.paste(col, (0, 0), Image.fromarray((band * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(im)
    y = e_title(d, 190, E_NAVY, CORAL_E, CORAL_E, E_NAVY_SOFT)
    box = (int(TW * 0.20), y + 90, int(TW * 0.80), int(TH * 0.835))
    card(im, clip_scene(), box, radius=30)
    d = ImageDraw.Draw(im)
    badge(d, box[0] + 30, box[3] - 130, 220, E_NAVY, GOLD_E, (255, 255, 255), GOLD_E)
    e_foot(d, int(TH * 0.885), E_NAVY, CORAL_E)
    return im


CONCEPTS = {"A": ("Series curve (Phlebotomy match)", concept_a),
            "B": ("Editorial split", concept_b),
            "C": ("Bestseller photo", concept_c),
            "D1": ("A+B: curved split", concept_d1),
            "D2": ("A+B: straight split", concept_d2),
            "E": ("Your reference style", concept_e),
            "E1": ("Navy + teal corners", concept_e1),
            "E2": ("Navy header", concept_e2),
            "E3": ("Soft blue card", concept_e3),
            "E4": ("Coral swoosh", concept_e4)}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fulls, thumbs = [], []
    for key, (label, fn) in CONCEPTS.items():
        im = fn()
        im.save(OUT / f"{key}-front-300dpi.png", dpi=(DPI, DPI))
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
