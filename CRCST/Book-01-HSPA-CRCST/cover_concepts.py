#!/usr/bin/env python3
"""
CRCST cover concepts (2026-11-03): three FRONT directions for the user to pick,
rendered at trim size (8.5 x 11 in, 300 DPI) plus a 150 px search thumbnail.
Helpers are copied from the sister book (CCMA/Book-01-NHA-CCMA/cover_concepts.py,
same pen name); the chosen concept is then built as the full KDP wrap.

  A  series match     the CCMA E2 layout (header, seam line, photo, round 900
                      badge, wave foot) recoloured deep teal/steel with amber,
                      instrument photo front-art-NH.
  B  bestseller photo front-art-TRAY full bleed, dark top gradient, huge
                      condensed CRCST, amber title band, gold starburst.
  C  clean light      light paper, big navy CRCST, framed wide NH photo, one
                      small accent colour.

Photos: cover/front-art-{TRAY,NH}.jpg, licences in cover/front-art-*-SOURCE.txt.
All type is drawn live; every printed count is a true count of the book
(900 = 600 chapter + 2 x 150 exam items). No (R), no "official", no HSPA logo.

    python3 cover_concepts.py     # -> cover/concepts/{A,B,C}-front*.png + compare sheets
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import generate_book as gb

ROOT = Path(__file__).parent
COVER = ROOT / "cover"
FONTS = COVER / "fonts"
OUT = COVER / "concepts"

DPI = 300
TW, TH = 2550, 3300                     # 8.5 x 11 in trim
EDGE = round(0.375 * DPI)               # KDP minimum text distance from trim
MARGIN = round(0.55 * DPI)              # comfortable text margin used for layout

TITLE_MAIN, TITLE_REST = "CRCST", "Exam Study Guide 2027"
assert f"{TITLE_MAIN} {TITLE_REST}" == gb.TITLE                 # == KDP title
KICKER = "STERILE PROCESSING"
AUTHOR = gb.AUTHOR.upper()
N_ITEMS, N_EXAMS, EXAM_LEN = 900, 2, 150
assert str(N_ITEMS) in gb.SUBTITLE and "2 Full-Length" in gb.SUBTITLE
SUB_LINES = [f"{N_ITEMS} Practice Questions + {N_EXAMS} Full-Length",
             f"{EXAM_LEN}-Question Practice Exams", "+ Plain-English Review"]
FOOT = "Certified Registered Central Service Technician Exam"


# ---- helpers (from CCMA cover_concepts.py) ---------------------------------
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


def cover_crop(img, w, h, fx=0.5, fy=0.5):
    """Scale to fill w x h, then crop around the focus point (fx, fy)."""
    s = max(w / img.width, h / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = min(max(0, round(im.width * fx - w / 2)), im.width - w)
    y = min(max(0, round(im.height * fy - h / 2)), im.height - h)
    return im.crop((x, y, x + w, y + h))


def vgrad(w, h, top, bot):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top) * (1 - t) + np.array(bot) * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8))


def feather(w, h, edge, sides="tblr"):
    m = np.ones((h, w))
    ramp = np.linspace(0, 1, edge)
    if "t" in sides:
        m[:edge] *= ramp[:, None]
    if "b" in sides:
        m[-edge:] *= ramp[::-1][:, None]
    if "l" in sides:
        m[:, :edge] *= ramp[None, :]
    if "r" in sides:
        m[:, -edge:] *= ramp[::-1][None, :]
    return Image.fromarray((m * 255).astype(np.uint8))


def badge(d, cx, cy, R, fill, ring, ink, num_ink=None):
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=ring)
    r = R * 0.88
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    rr = R * 0.80
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=ring, width=max(3, int(R * 0.025)))
    d.text((cx, cy - R * 0.16), str(N_ITEMS), font=font("Montserrat-Black.ttf", R * 0.62), fill=num_ink or ink, anchor="mm")
    draw_tracked(d, (cx, cy + R * 0.20), "PRACTICE", font("Montserrat-Bold.ttf", R * 0.15), ink, 3, "c")
    draw_tracked(d, (cx, cy + R * 0.38), "QUESTIONS", font("Montserrat-Bold.ttf", R * 0.15), ink, 3, "c")


def starburst(d, cx, cy, R, r, n, fill):
    pts = []
    for i in range(2 * n):
        a = np.pi * i / n
        rad = R if i % 2 == 0 else r
        pts.append((cx + rad * np.cos(a), cy + rad * np.sin(a)))
    d.polygon(pts, fill=fill)


def card(im, photo, box, radius=50, shadow=36, pad=22, fx=0.5, fy=0.5):
    """Photo in a rounded white card with a soft drop shadow."""
    x0, y0, x1, y1 = box
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 14, y0 + 26, x1 + 14, y1 + 26), radius, fill=90)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow))
    im.paste(Image.new("RGB", im.size, (40, 50, 70)), (0, 0), sh)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius, fill=255)
    im.paste(Image.new("RGB", im.size, (255, 255, 255)), (0, 0), m)
    inner = cover_crop(photo, x1 - x0 - 2 * pad, y1 - y0 - 2 * pad, fx=fx, fy=fy)
    m2 = Image.new("L", inner.size, 0)
    ImageDraw.Draw(m2).rounded_rectangle((0, 0, inner.width - 1, inner.height - 1), radius - pad, fill=255)
    im.paste(inner, (x0 + pad, y0 + pad), m2)


def photo(name):
    return Image.open(COVER / f"front-art-{name}.jpg").convert("RGB")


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
        l, t, r, b = self.d.textbbox((0, 0), s, font=f)
        self.text((cx - (r - l) / 2 - l, top - t), s, f, fill)
        return top + (b - t)

    def check(self, key):
        bad = [(s, tuple(round(v) for v in bx)) for s, bx in self.boxes
               if bx[0] < EDGE or bx[1] < EDGE or bx[2] > TW - EDGE or bx[3] > TH - EDGE]
        assert not bad, f"{key}: text within 0.375 in of trim: {bad}"


def wave_masks(im, foot_y, amp, edge_px, phase=0.6, freq=1.4):
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    wave = foot_y + amp * np.sin(xx[0] / im.width * np.pi * freq + phase)
    edge = Image.fromarray(((yy >= (wave - edge_px)[None, :]) * 255).astype(np.uint8))
    body = Image.fromarray(((yy >= wave[None, :]) * 255).astype(np.uint8))
    return wave, edge, body


# ---- A: series match (CCMA E2 layout, teal/steel + amber) ---------------------
A_TOP, A_BOT = (14, 70, 88), (9, 46, 62)
A_ARC = (34, 98, 116)
AMBER = (242, 172, 52)
A_SUB = (190, 222, 230)
A_KICK = (130, 206, 214)
A_LIGHT = (240, 243, 244)
STEEL, STEEL_D = (36, 74, 108), (22, 50, 78)


def concept_a():
    im = Image.new("RGB", (TW, TH), A_LIGHT)
    head = 1490
    im.paste(vgrad(TW, head, A_TOP, A_BOT), (0, 0))
    d = ImageDraw.Draw(im)
    for k in range(6):                                  # faint arcs, upper right (series motif)
        r = 260 + k * 110
        cx, cy = TW - 120, -260
        d.arc((cx - r, cy - r, cx + r, cy + r), 90, 200, fill=A_ARC, width=6)
    T = Txt(im)
    cx = TW // 2
    T.tracked((cx, 165), KICKER, font("Montserrat-Bold.ttf", 92), A_KICK, 14, "c")
    f = fit_size(d, TITLE_MAIN, "Montserrat-Black.ttf", TW - 2 * MARGIN - 160, 560)
    y = T.centred_big(cx, 330, TITLE_MAIN, f, (255, 255, 255)) + 60
    f2 = fit_size(d, TITLE_REST, "Montserrat-Bold.ttf", TW - 2 * MARGIN, 190)
    tw2, w1 = d.textlength(TITLE_REST, font=f2), d.textlength("Exam Study Guide ", font=f2)
    T.text((cx - tw2 / 2, y), "Exam Study Guide ", f2, (255, 255, 255))
    T.text((cx - tw2 / 2 + w1, y), "2027", f2, AMBER)
    y += int(f2.size * 1.25)
    fs = font("Montserrat-SemiBold.ttf", 74)
    for ln in SUB_LINES:
        T.text((cx, y), ln, fs, A_SUB, "ma")
        y += 96
    assert y + 40 < head, (y, head)
    # foot: steel-blue wave with an amber edge
    wave, edge, body = wave_masks(im, TH - 560, 70, 26)
    im.paste(Image.new("RGB", im.size, AMBER), (0, 0), edge)
    im.paste(vgrad(TW, TH, STEEL, STEEL_D), (0, 0), body)
    # photo: instruments on drape, full width between header and wave, feathered top/bottom
    top, bot = head, int(wave.max())
    ph = cover_crop(photo("NH"), TW, bot - top, fx=0.52, fy=0.42)
    im.paste(ph, (0, top), feather(TW, bot - top, 140, "b"))
    # re-lay the wave over the photo's feathered foot
    im.paste(Image.new("RGB", im.size, AMBER), (0, 0), edge)
    im.paste(vgrad(TW, TH, STEEL, STEEL_D), (0, 0), body)
    d = ImageDraw.Draw(im)
    T.d = d
    # seam: a clean amber rule with a centred diamond (replaces the CCMA heartbeat)
    d.rectangle((0, head - 7, TW, head + 7), fill=AMBER)
    s = 46
    d.polygon([(cx, head - s), (cx + s, head), (cx, head + s), (cx - s, head)], fill=AMBER)
    d.polygon([(cx, head - 20), (cx + 20, head), (cx, head + 20), (cx - 20, head)], fill=A_BOT)
    badge(d, TW - 430, head + 360, 250, AMBER, (255, 255, 255), A_BOT)
    ff = fit_size(d, FOOT, "Montserrat-Bold.ttf", TW - 2 * MARGIN, 104)
    T.text((cx, TH - 380), FOOT, ff, (255, 255, 255), "ma")
    T.tracked((cx, TH - 230), AUTHOR, font("Montserrat-SemiBold.ttf", 62), (214, 230, 240), 16, "c")
    T.check("A")
    return im


# ---- B: bestseller photo (TRAY full bleed) -----------------------------------
B_DARK = (6, 22, 40)
GOLD = (250, 196, 48)
B_BAND = (8, 34, 62)


def concept_b():
    ph = cover_crop(photo("TRAY"), TW, TH, fx=0.5, fy=0.62)
    arr = np.asarray(ph, float)
    # dark gradient over the top 58% for the title, plus a light vignette at the very bottom
    t = np.clip(1 - np.linspace(0, 1, TH) / 0.62, 0, 1)
    a = (0.92 * (3 * t ** 2 - 2 * t ** 3))[:, None, None]          # smoothstep: no visible cut-off line
    arr = arr * (1 - a) + np.array(B_DARK) * a
    im = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(im)
    T = Txt(im)
    cx = TW // 2
    T.tracked((cx, 170), KICKER, font("Montserrat-Bold.ttf", 96), GOLD, 22, "c")
    f = fit_size(d, TITLE_MAIN, "Anton-Regular.ttf", TW - 2 * MARGIN, 1100)
    yb = T.centred_big(cx, 330, TITLE_MAIN, f, (255, 255, 255))
    # contrasting band: EXAM STUDY GUIDE 2027
    band_y0, band_h = yb + 70, 250
    d.rectangle((0, band_y0, TW, band_y0 + band_h), fill=GOLD)
    fb = fit_size(d, TITLE_REST.upper(), "Montserrat-Black.ttf", TW - 2 * MARGIN, 150, track_em=0.04)
    l, tt, r, bb = d.textbbox((0, 0), TITLE_REST.upper(), font=fb)
    T.tracked((cx, band_y0 + (band_h - (bb - tt)) / 2 - tt), TITLE_REST.upper(), fb, B_DARK, fb.size * 0.04, "c")
    # starburst badge over the instruments
    bx, by = TW - 470, band_y0 + band_h + 470
    starburst(d, bx, by, 330, 280, 24, (255, 255, 255))
    starburst(d, bx, by, 312, 264, 24, GOLD)
    d.text((bx, by - 60), str(N_ITEMS), font=font("Montserrat-Black.ttf", 190), fill=B_DARK, anchor="mm")
    for i, w in enumerate(("PRACTICE", "QUESTIONS")):
        draw_tracked(d, (bx, by + 60 + i * 64), w, font("Montserrat-Black.ttf", 52), B_DARK, 3, "c")
    # bottom subtitle band
    by0 = TH - 700
    band = Image.new("RGB", (TW, TH - by0), B_BAND)
    im.paste(band, (0, by0))
    d.rectangle((0, by0, TW, by0 + 16), fill=GOLD)
    fs = font("Montserrat-SemiBold.ttf", 78)
    y = by0 + 75
    for ln in SUB_LINES:
        T.text((cx, y), ln, fs, (255, 255, 255), "ma")
        y += 100
    assert y + 30 < TH - 250, y
    T.tracked((cx, TH - 240), AUTHOR, font("Montserrat-Bold.ttf", 70), GOLD, 18, "c")
    T.check("B")
    return im


# ---- C: clean light -----------------------------------------------------------
C_BG = (247, 248, 250)
C_NAVY = (18, 40, 78)
C_ACCENT = (0, 138, 160)
C_SOFT = (78, 92, 114)


def concept_c():
    im = Image.new("RGB", (TW, TH), C_BG)
    d = ImageDraw.Draw(im)
    T = Txt(im)
    x = MARGIN
    d.rectangle((0, 0, TW, 36), fill=C_ACCENT)                      # thin accent strip at the head
    T.tracked((x + 8, 200), KICKER, font("Montserrat-Bold.ttf", 84), C_ACCENT, 16)
    f = fit_size(d, TITLE_MAIN, "Montserrat-Black.ttf", TW - 2 * MARGIN, 640)
    l, t, r, b = d.textbbox((0, 0), TITLE_MAIN, font=f)
    T.text((x - l, 340 - t), TITLE_MAIN, f, C_NAVY)
    y = 340 + (b - t) + 60
    f2 = fit_size(d, TITLE_REST, "Montserrat-Bold.ttf", TW - 2 * MARGIN, 200)
    w1 = d.textlength("Exam Study Guide ", font=f2)
    T.text((x, y), "Exam Study Guide ", f2, C_NAVY)
    T.text((x + w1, y), "2027", f2, C_ACCENT)
    y += int(f2.size * 1.3) + 20
    d.rectangle((x + 6, y, x + 246, y + 16), fill=C_ACCENT)
    y += 70
    fs = font("Montserrat-Medium.ttf", 76)
    for ln in SUB_LINES:
        T.text((x, y), ln, fs, C_SOFT)
        y += 100
    # framed wide photo
    py0 = y + 70
    py1 = TH - 470
    card(im, photo("NH"), (MARGIN - 40, py0, TW - MARGIN + 40, py1), fx=0.55, fy=0.40)
    d = ImageDraw.Draw(im)
    T.d = d
    # foot: rule + author
    d.line((MARGIN, TH - 340, TW - MARGIN, TH - 340), fill=(206, 212, 220), width=4)
    T.tracked((x, TH - 270), AUTHOR, font("Montserrat-SemiBold.ttf", 70), C_NAVY, 16)
    T.tracked((TW - MARGIN, TH - 262), "900 PRACTICE QUESTIONS", font("Montserrat-Bold.ttf", 54), C_ACCENT, 6, "r")
    T.check("C")
    return im


CONCEPTS = {"A": ("Series match", concept_a),
            "B": ("Bestseller photo", concept_b),
            "C": ("Clean light", concept_c)}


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
