"""
Compose the Journeyman Electrician Exam Prep — 2026 NEC Edition (Book 1) paperback
wrap and Kindle front cover.

Every piece of text is set LIVE at 300 DPI over a real, text-free stock photo
(cover/front-art.png; provenance in cover/front-art-SOURCE.txt). Nothing is
baked into the art. This avoids the DPI, spine-fold and baked-text failures that
got earlier covers on this account rejected.

Usage
    python3 compose_cover.py --pages 540 --provisional   # provisional wrap
    python3 compose_cover.py --pages 548                 # final wrap
    python3 compose_cover.py --compare                   # 3 directions, thumbnail sheet

Page count is the ONLY input the spine depends on. Take it from a verified-clean
publish build (MANUSCRIPT_DIR_OVERRIDE=manuscript-publish, 0 VERIFY tags).

KDP geometry (paperback, white paper, 8.5 x 11 trim):
    spine  = pages x 0.002252 in
    width  = 2 x 8.5 + spine + 2 x 0.125 bleed
    height = 11 + 2 x 0.125 bleed
No barcode box is drawn. KDP overlays its own white-backed barcode in the back's
bottom-right corner, so that corner is only kept clear (verified below).
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "output"
COVER = ROOT / "cover"
FONTS = COVER / "fonts"
FRONT_ART = COVER / "front-art.png"
SLUG = "Journeyman-NEC2026"

# PLACEHOLDER final interior page count (see generate_book.py's PAGE_COUNT for the
# same placeholder). This script does not currently read this constant (page count
# is instead passed via --pages at the CLI; see --pages' default below) — it exists
# so Task 15 has one obvious, clearly-named place to update once the manuscript is
# built and pdfinfo gives the real count. Do not run this script until then.
PAGE_COUNT = 480

# ---- book facts ---------------------------------------------------------
# PLACEHOLDER content below (TITLE_LINES/EYEBROW/AUTHOR/SPINE_TITLE/SLUG are real;
# STATS and all BACK_* copy further down are placeholders — no manuscript exists
# yet at this scaffolding stage, so no item count, mock-exam count, or exam-rule
# claim can be verified). Replace the placeholders at Task 15 with verified facts.
TITLE_LINES = ["JOURNEYMAN", "ELECTRICIAN", "EXAM PREP"]   # == KDP title field
EYEBROW = "JOURNEYMAN ELECTRICIAN  ·  2026 NEC EDITION"
AUTHOR = "DANE OSTRANDER"
SPINE_TITLE = "JOURNEYMAN ELECTRICIAN EXAM PREP — 2026 NEC EDITION"
STATS = [("TBD", ["PRACTICE", "QUESTIONS"]), ("TBD", ["PRACTICE", "EXAMS"]),
         ("2026", ["NEC", "EDITION"])]

# ---- KDP constants ------------------------------------------------------
DPI = 300
TRIM_W_IN, TRIM_H_IN = 8.5, 11.0
BLEED_IN = 0.125
IN_PER_PAGE_WHITE = 0.002252
MIN_PAGES_SPINE_TEXT = 80            # KDP: spine text only above 79 pages
SPINE_FOLD_CLEAR_IN = 0.10           # KDP minimum is 0.0625 in each side
TEXT_EDGE_CLEAR_IN = 0.375           # verified clearance from every OUTER wrap edge
FOLD_TEXT_CLEAR_IN = 0.25            # front/back text kept this far from each fold
BARCODE_ZONE_IN = (2.4, 1.6)         # KDP barcode 2.0 x 1.2 in, plus margin
BARCODE_INSET_IN = 0.25              # KDP places it ~0.25 in inside trim
EBOOK_PX = (1600, 2560)              # KDP recommended 1:1.6 (height 2560)

TW, TH = round(TRIM_W_IN * DPI), round(TRIM_H_IN * DPI)   # 2550 x 3300
BLEED = round(BLEED_IN * DPI)                             # 38 (37.5)
MARGIN_IN = 0.55                     # front/back outer text margin from TRIM


# ---- palettes per direction --------------------------------------------
NAVY = (14, 32, 58)
NAVY_DEEP = (8, 20, 38)
WHITE = (250, 250, 247)
CREAM = (246, 242, 233)
RED = (178, 34, 38)
RED_DEEP = (140, 20, 28)       # darker red for type on the light sky (A)
GOLD = (240, 190, 84)
MUTED_ON_NAVY = (176, 190, 210)

THEMES = {
    "A": dict(name="Sky title", back=NAVY, accent=RED, accent_on_dark=GOLD),
    "B": dict(name="Navy block", back=NAVY, accent=GOLD, accent_on_dark=GOLD),
    "C": dict(name="House window", back=NAVY, accent=RED, accent_on_dark=GOLD),
    "D1": dict(name="Navy panels, curved photo band", back=NAVY, accent=GOLD, accent_on_dark=GOLD),
    "D2": dict(name="Navy panels, angled photo band", back=NAVY, accent=GOLD, accent_on_dark=GOLD),
    "E": dict(name="Charcoal split, torn-paper edge", back=(30, 30, 32), accent=GOLD, accent_on_dark=GOLD),
    "E2": dict(name="Charcoal, diagonal torn edge", back=(30, 30, 32), accent=GOLD, accent_on_dark=GOLD),
    "E3": dict(name="Photo-dominant, minimal charcoal", back=(30, 30, 32), accent=GOLD, accent_on_dark=GOLD),
}
DIRECTIONS = list(THEMES)
CHOSEN = "E3"                  # fallbacks: --direction E2, E, D1 or B


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), max(8, int(size)))


class Layer:
    """Transparent text layer that records every text element it draws, so the
    safe-zone and contrast checks run on exactly what was placed."""

    def __init__(self, size):
        self.im = Image.new("RGBA", size, (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.items = []          # (label, bbox, rgb)

    def text(self, x, y, s, f, fill, ls=0, label=None):
        """Draw s with its VISUAL top-left at (x, y). Returns (right, bottom)."""
        if ls:
            cx = x
            bb0 = self.d.textbbox((0, 0), s, font=f)
            top = bb0[1]
            for ch in s:
                self.d.text((cx, y - top), ch, font=f, fill=fill)
                cx += self.d.textlength(ch, font=f) + ls
            right, bottom = cx - ls, y + (bb0[3] - bb0[1])
        else:
            bb = self.d.textbbox((0, 0), s, font=f)
            self.d.text((x - bb[0], y - bb[1]), s, font=f, fill=fill)
            right, bottom = x + bb[2] - bb[0], y + bb[3] - bb[1]
        self.items.append((label or s, (int(x), int(y), int(right), int(bottom)), fill))
        return right, bottom

    def width(self, s, f, ls=0):
        if ls:
            return sum(self.d.textlength(ch, font=f) + ls for ch in s) - ls
        bb = self.d.textbbox((0, 0), s, font=f)
        return bb[2] - bb[0]

    def height(self, s, f):
        bb = self.d.textbbox((0, 0), s, font=f)
        return bb[3] - bb[1]

    def fit(self, s, fname, maxw, hi=900, lo=10, ls=0):
        """Largest font size whose rendered width is <= maxw (binary search)."""
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if self.width(s, font(fname, mid), ls) <= maxw:
                lo = mid
            else:
                hi = mid
        return font(fname, lo)

    def wrap(self, s, f, maxw):
        out, line = [], ""
        for w in s.split():
            t = (line + " " + w).strip()
            if self.width(t, f) <= maxw:
                line = t
            else:
                out.append(line)
                line = w
        if line:
            out.append(line)
        return out


# =========================================================================
# Photo
# =========================================================================
_PHOTO = None
HOUSE_TOP = 0.46                         # roof ridge, as a fraction of photo height


def photo():
    global _PHOTO
    if _PHOTO is None:
        ph = Image.open(FRONT_ART).convert("RGB")
        ph = ImageEnhance.Contrast(ph).enhance(1.10)
        ph = ImageEnhance.Color(ph).enhance(1.12)
        _PHOTO = ph
    return _PHOTO


def photo_fill(w, h, house_top_y=None, min_scale=None):
    """Photo scaled to cover (w, h). If house_top_y is given, shift it vertically
    so the roof ridge lands there (clamped to keep the frame covered)."""
    ph = photo()
    s = max(w / ph.width, h / ph.height, min_scale or 0)
    pw, phh = round(ph.width * s), round(ph.height * s)
    im = ph.resize((pw, phh), Image.LANCZOS)
    left = (pw - w) // 2
    if house_top_y is None:
        top = (phh - h) // 2
    else:
        top = int(HOUSE_TOP * phh - house_top_y)
        top = max(0, min(top, phh - h))
    im = im.crop((left, top, left + w, top + h))
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))


def vgrad(w, h, y0, y1, rgb, a0, a1):
    """RGBA vertical ramp of rgb from alpha a0 at y0 to a1 at y1 (smoothstep)."""
    y = np.arange(h, dtype=np.float32)
    t = np.clip((y - y0) / max(1, (y1 - y0)), 0, 1)
    t = t * t * (3 - 2 * t)
    a = (a0 + (a1 - a0) * t) * 255
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., :3] = rgb
    arr[..., 3] = a[:, None].astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


# =========================================================================
# FRONT (three directions). Canvas = trim + bleed on top, bottom and the outer
# (right) edge. The left edge is the spine fold on print, so no bleed there.
# Everything is laid out in units of k = trim_width / 2550 so the same code
# renders the 300-DPI print front and the 1600 x 2560 Kindle front.
# =========================================================================
def front(direction, tw=TW, th=TH, bleed=BLEED):
    if direction.startswith("D"):
        return front_d(direction, tw, th, bleed)
    if direction == "E":
        return front_e(tw, th, bleed)
    if direction == "E3":
        return front_e3(tw, th, bleed)
    if direction.startswith("E2"):
        # "E2", or "E2:<art>" / "E2:<art>:red" for the comparison sheets
        parts = direction.split(":")
        art = parts[1] if len(parts) > 1 else E2_ART
        accent = E2_RED if len(parts) > 2 and parts[2] == "red" else GOLD
        return front_e2(tw, th, bleed, art, accent)
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0 = bleed                                  # trim top
    yb = bleed + th                             # trim bottom
    m = round(MARGIN_IN * DPI * k)              # text margin from trim
    xl, xr = m, tw - m                          # text column (x0 of trim is 0)
    colw = xr - xl
    L = Layer((cw, ch))

    if direction == "A":
        # ---- full-bleed photo, navy title set straight into the overcast sky
        bg = photo_fill(cw, ch, house_top_y=y0 + int(1540 * k)).convert("RGBA")
        bg.alpha_composite(vgrad(cw, ch, y0, y0 + int(1500 * k), (236, 238, 232), 0.35, 0.0))
        bg.alpha_composite(vgrad(cw, ch, yb - int(1080 * k), yb - int(560 * k), NAVY_DEEP, 0.0, 0.93))
        y = y0 + int(210 * k)
        f_e = L.fit(EYEBROW, "Montserrat-Bold.ttf", colw, hi=int(64 * k), ls=int(6 * k))
        _, y = L.text(xl, y, EYEBROW, f_e, RED, ls=int(6 * k))
        y += int(70 * k)
        cols = [NAVY, RED_DEEP, NAVY]
        for i, ln in enumerate(TITLE_LINES):
            f_t = L.fit(ln, "Anton-Regular.ttf", colw)
            _, y = L.text(xl, y, ln, f_t, cols[i], label=f"title:{ln}")
            y += int(46 * k)
        _feature_list(L, xl, yb - int(820 * k), colw, k, WHITE, GOLD)
        _author(L, tw, yb - m - int(70 * k), k, WHITE, GOLD)

    elif direction == "B":
        # ---- solid navy title block on top, the house photo rising out of it
        blk = y0 + int(1500 * k)
        bg = Image.new("RGBA", (cw, ch), NAVY + (255,))
        ph = photo_fill(cw, ch - blk, house_top_y=int(40 * k))
        bg.paste(ph, (0, blk))
        bg.alpha_composite(vgrad(cw, ch, blk, blk + int(260 * k), NAVY, 1.0, 0.0))
        bg.alpha_composite(vgrad(cw, ch, yb - int(900 * k), yb - int(460 * k), NAVY_DEEP, 0.0, 0.94))
        y = y0 + int(200 * k)
        f_e = L.fit(EYEBROW, "Montserrat-Bold.ttf", colw, hi=int(60 * k), ls=int(6 * k))
        _, y = L.text(xl, y, EYEBROW, f_e, GOLD, ls=int(6 * k))
        y += int(66 * k)
        cols = [WHITE, GOLD, WHITE]
        for i, ln in enumerate(TITLE_LINES):
            f_t = L.fit(ln, "Anton-Regular.ttf", colw)
            _, y = L.text(xl, y, ln, f_t, cols[i], label=f"title:{ln}")
            y += int(46 * k)
        _stat_row(L, xl, yb - int(760 * k), colw, k)
        _author(L, tw, yb - m - int(70 * k), k, WHITE, GOLD)

    else:
        # ---- cream page, navy title, the photo inside a house silhouette
        bg = Image.new("RGBA", (cw, ch), CREAM + (255,))
        y = y0 + int(200 * k)
        f_e = L.fit(EYEBROW, "Montserrat-Bold.ttf", colw, hi=int(60 * k), ls=int(6 * k))
        _, y = L.text(xl, y, EYEBROW, f_e, RED, ls=int(6 * k))
        y += int(60 * k)
        cols = [NAVY, RED, NAVY]
        for i, ln in enumerate(TITLE_LINES):
            f_t = L.fit(ln, "Montserrat-Black.ttf", colw)
            _, y = L.text(xl, y, ln, f_t, cols[i], label=f"title:{ln}")
            y += int(40 * k)
        band = yb - int(560 * k)                         # navy footer band top
        top = y + int(70 * k)
        bot = band - int(330 * k)
        hw = int(min(colw * 0.92, (bot - top) * 1.05))
        cx = tw // 2
        roof = int(hw * 0.30)
        poly = [(cx - hw // 2, top + roof), (cx, top), (cx + hw // 2, top + roof),
                (cx + hw // 2, bot), (cx - hw // 2, bot)]
        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        win_h = bot - top
        ph = photo_fill(hw, win_h, house_top_y=int(win_h * 0.30))
        full = Image.new("RGB", (cw, ch))
        full.paste(ph, (cx - hw // 2, top))
        bg.paste(full, (0, 0), mask)
        ImageDraw.Draw(bg).line(poly + [poly[0]], fill=NAVY, width=max(3, int(12 * k)), joint="curve")
        line1 = "TBD PRACTICE QUESTIONS  ·  TBD MOCK EXAMS"
        f_f = L.fit(line1, "Montserrat-Bold.ttf", colw, hi=int(64 * k))
        fy = bot + int(80 * k)
        L.text(cx - L.width(line1, f_f) // 2, fy, line1, f_f, NAVY)
        line2 = "2026 NEC EDITION"
        f_f2 = L.fit(line2, "Montserrat-Black.ttf", colw * 0.8, hi=int(80 * k))
        L.text(cx - L.width(line2, f_f2) // 2, fy + int(100 * k), line2, f_f2, RED)
        ImageDraw.Draw(bg).rectangle([0, band, cw, ch], fill=NAVY)
        _author(L, tw, band + (yb - band) // 2 - int(30 * k), k, WHITE, GOLD)

    return bg, L


def _feature_list(L, x, y, colw, k, col, bullet):
    lines = ["TBD PRACTICE QUESTIONS", "TBD MOCK EXAMS", "2026 NEC EDITION"]
    f = L.fit(max(lines, key=len), "Montserrat-Bold.ttf", colw - int(80 * k), hi=int(66 * k))
    for ln in lines:
        s = int(26 * k)
        hgt = L.height("E", f)
        L.d.rectangle([x, y + hgt // 2 - s // 2, x + s, y + hgt // 2 + s // 2], fill=bullet)
        L.text(x + int(62 * k), y, ln, f, col)
        y += int(hgt + 58 * k)


def _stat_row(L, x, y, colw, k, accent=GOLD, big_px=150, rule=(120, 140, 170)):
    """Three-column stat row; returns the bottom y of the row."""
    bottom = y
    cw = colw / 3
    f_big = font("Anton-Regular.ttf", int(big_px * k))
    labels = STATS
    f_sm = L.fit("CALCULATOR-FREE", "Montserrat-Bold.ttf", cw - int(60 * k), hi=int(46 * k))
    for i, (big, sub) in enumerate(labels):
        cx = x + cw * i + cw / 2
        fb = f_big
        while L.width(big, fb) > cw - int(50 * k):
            fb = font("Anton-Regular.ttf", fb.size - 4)
        L.text(cx - L.width(big, fb) / 2, y, big, fb, accent, label=f"stat:{big}")
        sy = y + L.height("0", fb) + int(34 * k)   # common baseline (commas descend)
        for s in sub:
            _, sy = L.text(cx - L.width(s, f_sm) / 2, sy, s, f_sm, WHITE)
            sy += int(16 * k)
        bottom = max(bottom, sy)
        if i:
            xx = x + cw * i
            L.d.line([(xx, y + int(10 * k)), (xx, sy)], fill=rule, width=max(2, int(3 * k)))
    return bottom


def _author(L, tw, y, k, col, rule):
    f = font("Montserrat-SemiBold.ttf", int(72 * k))
    ls = int(16 * k)
    w = L.width(AUTHOR, f, ls)
    x = (tw - w) / 2
    L.text(x, y, AUTHOR, f, col, ls=ls, label="author")
    h = L.height("E", f)
    g, rl = int(40 * k), int(110 * k)
    L.d.line([(x - g - rl, y + h // 2), (x - g, y + h // 2)], fill=rule, width=max(2, int(5 * k)))
    L.d.line([(x + w + g, y + h // 2), (x + w + g + rl, y + h // 2)], fill=rule, width=max(2, int(5 * k)))


# =========================================================================
# DIRECTION D: deep-navy geometric panels with curved (D1) or angled (D2) cut
# edges, thin bronze hairlines, a faint dot-halftone texture, and a bright photo
# band framed between the panels. The visual language follows a style reference
# the user supplied; the composition, curves and artwork here are original.
# The title always sits on navy, never on the bright photo.
# =========================================================================
FRONT_ART_D = COVER / "front-art-D.png"
BRONZE = (201, 160, 99)
BRONZE_HI = (236, 200, 140)
NAVY_PANEL = (13, 29, 54)
NAVY_PANEL_HI = (25, 47, 82)
DOT = (44, 70, 110)
# Photo framing: this point of the photo (fraction of w, h: the key ring over the
# model house) is placed at the centre of the band.
D_FOCUS = (0.50, 0.655)
D_ZOOM = 1.0                       # photo width = panel width x D_ZOOM

_PHOTO_D = None


def photo_d():
    global _PHOTO_D
    if _PHOTO_D is None:
        ph = Image.open(FRONT_ART_D).convert("RGB")
        ph = ImageEnhance.Brightness(ph).enhance(1.04)
        ph = ImageEnhance.Contrast(ph).enhance(1.05)
        _PHOTO_D = ph
    return _PHOTO_D


def bezier(p0, p1, p2, p3, n=400):
    t = np.linspace(0, 1, n)[:, None]
    pts = ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * p1 + 3 * (1 - t) * t * t * p2 + (t ** 3) * p3
    return [tuple(map(float, q)) for q in pts]


def _panel_fill(cw, ch, poly, k, dots_at=None):
    """Navy panel with a soft diagonal lift, clipped to poly."""
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    t = np.clip((xx / cw) * 0.55 + (1 - yy / ch) * 0.45, 0, 1) ** 1.6
    arr = np.zeros((ch, cw, 4), np.uint8)
    for c in range(3):
        arr[..., c] = (NAVY_PANEL[c] + (NAVY_PANEL_HI[c] - NAVY_PANEL[c]) * t).astype(np.uint8)
    arr[..., 3] = 255
    panel = Image.fromarray(arr, "RGBA")
    if dots_at:
        halftone(panel, *dots_at, k=k)
    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    return panel, mask


def halftone(img, cx, cy, radius, k=1.0, col=DOT):
    """Faint dot screen whose dots shrink with distance from (cx, cy)."""
    d = ImageDraw.Draw(img)
    step = max(10, int(34 * k))
    rmax = 7 * k
    for gy in range(int(cy - radius), int(cy + radius), step):
        for gx in range(int(cx - radius), int(cx + radius), step):
            f = 1 - ((gx - cx) ** 2 + (gy - cy) ** 2) ** 0.5 / radius
            if f <= 0.05:
                continue
            r = rmax * f
            d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=col)


def hairline(d, pts, k, w=5):
    """Bronze hairline with a lighter core so it reads as metallic, not flat."""
    d.line(pts, fill=BRONZE, width=max(2, int(w * k)), joint="curve")
    d.line(pts, fill=BRONZE_HI, width=max(1, int(w * 0.4 * k)), joint="curve")


def front_d(direction, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    xl, xr = m, tw - m
    colw = xr - xl
    tm = round(0.45 * DPI * k)                  # slightly wider title measure
    L = Layer((cw, ch))

    # ---- text first on the top block, so the panel edge is placed under it
    y = y0 + int(215 * k)
    f_e = L.fit(EYEBROW, "Montserrat-Bold.ttf", colw * 0.92, hi=int(58 * k), ls=int(6 * k))
    _, y = L.text(round(0.45 * DPI * k), y, EYEBROW, f_e, BRONZE_HI, ls=int(6 * k))
    y += int(70 * k)
    cols = [WHITE, GOLD, WHITE]
    tls = -int(4 * k)                            # tight tracking: bigger type, same measure
    for i, ln in enumerate(TITLE_LINES):
        f_t = L.fit(ln, "Montserrat-Black.ttf", tw - 2 * tm, ls=tls)
        _, y = L.text(tm, y, ln, f_t, cols[i], ls=tls, label=f"title:{ln}")
        y += int(44 * k)
    title_bot = y

    # ---- panel edges
    if direction == "D1":
        yl = title_bot + int(300 * k)            # top panel: low on the left...
        yr = title_bot + int(20 * k)             # ...sweeping up to the right
        top_edge = bezier(np.array([0, yl]), np.array([cw * 0.45, yl + 60 * k]),
                          np.array([cw * 0.55, yr]), np.array([cw, yr - 30 * k]))
        lb = yb - int(1130 * k)                  # lower panel: a wave rising left-to-right
        low_edge = bezier(np.array([0, lb + 170 * k]), np.array([cw * 0.34, lb + 190 * k]),
                          np.array([cw * 0.52, lb - 90 * k]), np.array([cw, lb - 90 * k]))
    else:
        yl = title_bot + int(420 * k)
        yr = title_bot + int(20 * k)
        top_edge = [(0.0, float(yl)), (float(cw), float(yr))]
        lb = yb - int(1120 * k)
        low_edge = [(0.0, float(lb + 130 * k)), (float(cw), float(lb - 250 * k))]

    band_top = min(p[1] for p in top_edge)
    band_bot = max(p[1] for p in low_edge)

    # ---- bright photo across the band (extends under both panels)
    ph = photo_d()
    s = cw * D_ZOOM / ph.width
    s = max(s, (band_bot - band_top + 200 * k) / ph.height)
    pw_, phh = round(ph.width * s), round(ph.height * s)
    im = ph.resize((pw_, phh), Image.LANCZOS)
    fx, fy = D_FOCUS[0] * pw_, D_FOCUS[1] * phh
    left = int(np.clip(fx - cw / 2, 0, pw_ - cw))
    top = int(fy - (band_top + band_bot) / 2)
    bg = Image.new("RGBA", (cw, ch), NAVY_PANEL + (255,))
    bg.paste(im.crop((left, top, left + cw, top + ch)), (0, 0))

    # ---- navy panels
    top_poly = [(0, 0), (cw, 0), (cw, top_edge[-1][1])] + top_edge[::-1]
    panel, mask = _panel_fill(cw, ch, top_poly, k, dots_at=(cw * 0.86, y0 + 90 * k, 520 * k))
    bg.paste(panel, (0, 0), mask)
    low_poly = low_edge + [(cw, ch), (0, ch)]
    panel, mask = _panel_fill(cw, ch, low_poly, k, dots_at=(cw * 0.22, yb - 120 * k, 380 * k))
    bg.paste(panel, (0, 0), mask)
    # soft shadow of each panel onto the photo so the cut reads as a layer
    sh = Image.new("L", (cw, ch), 0)
    sd = ImageDraw.Draw(sh)
    sd.line(top_edge, fill=150, width=int(40 * k))
    sd.line(low_edge, fill=150, width=int(40 * k))
    sh = sh.filter(ImageFilter.GaussianBlur(26 * k))
    shade = Image.new("RGBA", (cw, ch), NAVY_DEEP + (0,))
    shade.putalpha(sh)
    photo_only = Image.new("L", (cw, ch), 255)
    ImageDraw.Draw(photo_only).polygon(top_poly, fill=0)
    ImageDraw.Draw(photo_only).polygon(low_poly, fill=0)
    shade.putalpha(Image.fromarray(np.minimum(np.asarray(sh), np.asarray(photo_only)), "L"))
    bg.alpha_composite(shade)

    dd = ImageDraw.Draw(bg)
    # panel hairlines stop short of the spine fold (x=0 on print) so no gold wraps
    fold_gap = round(0.15 * DPI * k) if bleed else 0
    hairline(dd, [p for p in top_edge if p[0] >= fold_gap], k)
    hairline(dd, [p for p in low_edge if p[0] >= fold_gap], k)
    # parallel diagonal hairlines in the top-right (outer) corner, clear of the type
    for i in range(5):
        c = (150 + i * 34) * k
        hairline(dd, [(cw - c, 0), (cw, c)], k, w=3)
    # vertical hairlines rising from the bottom-right (outer) edge
    vx0 = cw - int(95 * k)
    for i in range(7):
        x = vx0 - i * int(26 * k)
        hairline(dd, [(x, ch), (x, ch - (300 + 60 * (i % 3)) * k)], k, w=3)

    # ---- lower panel: three icon rows + author
    # rows start below the lower panel edge wherever the rows actually sit
    rows_right = xl + colw * 0.85
    rows_top = max(p[1] for p in low_edge if p[0] <= rows_right) + int(50 * k)
    _icon_rows(L, xl, rows_top, colw, k, yb - m - int(190 * k))
    _author(L, tw, yb - m - int(70 * k), k, WHITE, BRONZE)
    return bg, L


def _icon_rows(L, x, y_top, colw, k, y_max):
    """STATS as icon + text rows (big figure in gold, label in white)."""
    n = len(STATS)
    rowh = (y_max - y_top) / n
    r = int(min(rowh * 0.36, 70 * k))
    f_big = font("Anton-Regular.ttf", int(min(rowh * 0.66, 150 * k)))
    f_lab = font("Montserrat-Bold.ttf", int(min(rowh * 0.30, 66 * k)))
    icons = [_ic_question, _ic_stopwatch, _ic_bulb]
    for i, (big, sub) in enumerate(STATS):
        cy = y_top + rowh * i + rowh / 2
        cx = x + r
        L.d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BRONZE, width=max(2, int(5 * k)))
        icons[i](L.d, cx, cy, r * 0.62, WHITE, k)
        tx = x + 2 * r + int(40 * k)
        bh = L.height(big, f_big)
        _, _ = L.text(tx, cy - bh / 2, big, f_big, GOLD, label=f"stat:{big}")
        lx = tx + L.width(big, f_big) + int(30 * k)
        lab = " ".join(sub)
        lh = L.height(lab, f_lab)
        L.text(lx, cy - lh / 2, lab, f_lab, WHITE)


def _ic_question(d, cx, cy, r, col, k):
    """Speech bubble with a question mark (explained questions)."""
    w = max(2, int(5 * k))
    d.rounded_rectangle([cx - r, cy - r * 0.8, cx + r, cy + r * 0.5], radius=r * 0.3, outline=col, width=w)
    d.polygon([(cx - r * 0.35, cy + r * 0.45), (cx - r * 0.55, cy + r * 0.95), (cx, cy + r * 0.45)], fill=col)
    f = font("Montserrat-Black.ttf", int(r * 1.05))
    bb = d.textbbox((0, 0), "?", font=f)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - r * 0.15 - (bb[3] - bb[1]) / 2 - bb[1]), "?", font=f, fill=col)


def _ic_stopwatch(d, cx, cy, r, col, k):
    w = max(2, int(5 * k))
    d.ellipse([cx - r * 0.85, cy - r * 0.7, cx + r * 0.85, cy + r], outline=col, width=w)
    d.rectangle([cx - r * 0.18, cy - r * 1.02, cx + r * 0.18, cy - r * 0.84], fill=col)
    d.line([(cx, cy + r * 0.15), (cx, cy - r * 0.4)], fill=col, width=w)
    d.line([(cx, cy + r * 0.15), (cx + r * 0.38, cy + r * 0.35)], fill=col, width=w)


def _ic_bulb(d, cx, cy, r, col, k):
    """Light bulb (mental math) -- deliberately NOT a calculator."""
    w = max(2, int(5 * k))
    d.ellipse([cx - r * 0.7, cy - r, cx + r * 0.7, cy + r * 0.4], outline=col, width=w)
    d.rectangle([cx - r * 0.32, cy + r * 0.42, cx + r * 0.32, cy + r * 0.62], outline=col, width=w)
    d.line([(cx - r * 0.25, cy + r * 0.82), (cx + r * 0.25, cy + r * 0.82)], fill=col, width=w)
    d.line([(cx - r * 0.2, cy - r * 0.2), (cx, cy + r * 0.05), (cx + r * 0.2, cy - r * 0.2)], fill=col, width=w)


def _decorate_back_d(bg, pw, ph):
    """Carry the D texture onto the back: dot screen top-right, bronze diagonals in
    the outer (left) top corner. The barcode corner (bottom-right) stays plain."""
    halftone(bg, pw * 0.76, 150, 440, k=1.0)
    d = ImageDraw.Draw(bg)
    for i in range(5):
        c = 150 + i * 34
        hairline(d, [(0, c), (c, 0)], 1.0, w=3)


# =========================================================================
# DIRECTION E: split front. A charcoal panel with a procedural crinkled-paper
# texture on the left (~56%), the photo on the right, and a ripped off-white
# paper strip between them. The title is stacked on the charcoal in gold and
# white. The layout idea follows a style reference the user supplied; the
# texture, tear and composition are generated here. There is no badge, no
# sales claim, no price and no barcode.
# =========================================================================
CHARCOAL = (30, 30, 32)
PAPER = (241, 237, 228)
E_SPLIT = 0.56                     # charcoal share of the trim width
E_FOCUS_X = 0.47                   # photo column centred on the key ring
E_FOCUS_Y = 0.60                   # ...and weighted down toward keys + house
E_ZOOM = 1.16                      # photo height = canvas height x E_ZOOM
TEX_OFF = {"back": 0, "spine": 0, "front": 0}
_TEX = {}


def _noise(h, w, cell, rng):
    g = rng.standard_normal((max(2, h // cell + 2), max(2, w // cell + 2))).astype(np.float32)
    im = Image.fromarray(g, "F").resize((w + 2 * cell, h + 2 * cell), Image.BICUBIC)
    return np.asarray(im)[cell:cell + h, cell:cell + w]


def _texture_field(w=6000, h=3400, seed=11):
    """Crinkled-paper height field, generated once at half resolution, then
    lit like an emboss. Returns per-pixel luminance offsets (float32)."""
    key = (w, h, seed)
    if key in _TEX:
        return _TEX[key]
    rng = np.random.default_rng(seed)
    hw, hh = w // 2, h // 2
    ht = np.zeros((hh, hw), np.float32)
    for cell, amp in ((220, 1.0), (90, 0.8), (36, 0.55), (14, 0.25)):
        n = _noise(hh, hw, cell, rng)
        ht += amp * (1.0 - np.abs(n))            # ridged -> crease lines
    gy, gx = np.gradient(ht)
    light = (gx * 0.7 - gy * 0.7)                # light from the upper left
    light = light / (np.percentile(np.abs(light), 99) + 1e-6)
    field = np.clip(light, -1.5, 1.5) * 7.0 + (ht - ht.mean()) * 1.6
    big = Image.fromarray(field.astype(np.float32), "F").resize((w, h), Image.BICUBIC)
    grain = rng.normal(0, 1.6, (h, w)).astype(np.float32)
    _TEX[key] = np.asarray(big) + grain
    return _TEX[key]


def charcoal(w, h, x_off=0):
    f = _texture_field()
    x_off = int(min(x_off, f.shape[1] - w))
    patch = f[:h, x_off:x_off + w]
    if patch.shape != (h, w):                   # eBook or other sizes: tile-safe resize
        patch = np.asarray(Image.fromarray(f[:min(h, f.shape[0]), :min(w, f.shape[1])], "F").resize((w, h)))
    arr = np.empty((h, w, 4), np.uint8)
    for c in range(3):
        arr[..., c] = np.clip(CHARCOAL[c] + patch, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")


def _fractal1d(n, rng, octaves):
    out = np.zeros(n, np.float32)
    for period, amp in octaves:
        pts = rng.standard_normal(n // period + 3).astype(np.float32)
        out += amp * np.interp(np.arange(n) / period, np.arange(len(pts)), pts)
    return out


def front_e(tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    L = Layer((cw, ch))
    rng = np.random.default_rng(23)

    # ---- torn edge geometry (per row)
    xe = tw * E_SPLIT
    left = xe + _fractal1d(ch, rng, ((int(420 * k) or 1, 16 * k), (int(90 * k) or 1, 7 * k), (max(1, int(14 * k)), 2.5 * k)))
    left += rng.normal(0, 0.9 * k, ch)
    width = 22 * k + _fractal1d(ch, rng, ((int(300 * k) or 1, 5 * k), (max(1, int(40 * k)), 2.5 * k)))
    width = np.clip(width, 15 * k, 30 * k)
    right = left + width + rng.normal(0, 1.1 * k, ch) + _fractal1d(ch, rng, ((max(1, int(22 * k)), 2.0 * k),))

    X = np.arange(cw, dtype=np.float32)[None, :]
    a_left = np.clip(X - left[:, None] + 0.5, 0, 1)          # 1 right of the tear start
    a_photo = np.clip(X - right[:, None] + 0.5, 0, 1)        # 1 inside the photo

    # ---- layers: charcoal | paper strip | photo
    bg = charcoal(cw, ch, TEX_OFF["front"])
    ph = photo_d()
    col_w = int(cw - xe + 60 * k)
    s = ch / ph.height * E_ZOOM
    pw_, phh = round(ph.width * s), round(ph.height * s)
    im = ph.resize((pw_, phh), Image.LANCZOS)
    px0 = int(np.clip(E_FOCUS_X * pw_ - col_w / 2, 0, pw_ - col_w))
    py0 = int(np.clip(E_FOCUS_Y * phh - ch / 2, 0, phh - ch))
    photo = Image.new("RGBA", (cw, ch))
    photo.paste(im.crop((px0, py0, px0 + col_w, py0 + ch)), (cw - col_w, 0))

    paper = np.empty((ch, cw, 4), np.uint8)
    tex = _texture_field()[:ch, :cw] * 0.35 if cw <= 6000 else 0
    for c in range(3):
        paper[..., c] = np.clip(PAPER[c] + tex, 0, 255).astype(np.uint8)
    paper[..., 3] = (a_left * 255).astype(np.uint8)
    # soft shadow of the paper onto the charcoal (dark side)
    sh = Image.fromarray((a_left * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(9 * k))
    sh = np.asarray(sh).astype(np.float32) / 255
    sh = np.roll(sh, -int(7 * k), axis=1) * (1 - a_left) * 0.75
    shadow = np.zeros((ch, cw, 4), np.uint8)
    shadow[..., 3] = (sh * 255).astype(np.uint8)
    bg.alpha_composite(Image.fromarray(shadow, "RGBA"))
    bg.alpha_composite(Image.fromarray(paper, "RGBA"))
    photo.putalpha(Image.fromarray((a_photo * 255).astype(np.uint8), "L"))
    bg.alpha_composite(photo)
    # a faint inner shadow where the photo meets the torn strip
    ps = Image.fromarray(((1 - a_photo) * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(6 * k))
    ps = np.asarray(ps).astype(np.float32) / 255 * a_photo * 0.45
    pshadow = np.zeros((ch, cw, 4), np.uint8)
    pshadow[..., 3] = (ps * 255).astype(np.uint8)
    bg.alpha_composite(Image.fromarray(pshadow, "RGBA"))

    # ---- type on the charcoal
    xl = round(0.45 * DPI * k)
    colw = int(left.min() - xl - 80 * k)
    y = y0 + int(210 * k)
    f_e = L.fit("JOURNEYMAN ELECTRICIAN", "Montserrat-Bold.ttf", colw, hi=int(56 * k), ls=int(6 * k))
    _, y = L.text(xl, y, "JOURNEYMAN ELECTRICIAN", f_e, BRONZE_HI, ls=int(6 * k))
    y += int(26 * k)
    _, y = L.text(xl, y, "2026 NEC EDITION", f_e, BRONZE_HI, ls=int(6 * k))
    y += int(34 * k)
    L.d.rectangle([xl, y, xl + int(200 * k), y + max(2, int(8 * k))], fill=GOLD)
    y += int(70 * k)
    gap = int(34 * k)
    f1 = L.fit("JOURNEYMAN", "Anton-Regular.ttf", colw)
    f2 = L.fit("ELECTRICIAN", "Anton-Regular.ttf", colw)
    f3 = L.fit("EXAM PREP", "Anton-Regular.ttf", colw)
    for ln, f, c in (("JOURNEYMAN", f1, WHITE), ("ELECTRICIAN", f2, GOLD),
                     ("EXAM PREP", f3, WHITE)):
        _, y = L.text(xl, y, ln, f, c, label=f"title:{ln}")
        y += gap
    rows_top = y + int(90 * k)
    author_y = yb - m - int(40 * k)
    _icon_rows_e(L, xl, rows_top, colw, k, author_y - int(170 * k))
    fa = font("Montserrat-SemiBold.ttf", int(54 * k))
    L.d.rectangle([xl, author_y - int(46 * k), xl + int(120 * k), author_y - int(40 * k)], fill=GOLD)
    L.text(xl, author_y, AUTHOR, fa, WHITE, ls=int(10 * k), label="author")
    return bg, L


def _icon_rows_e(L, x, y_top, colw, k, y_max):
    """STATS as icon + figure + two-line label rows, sized for a narrow column."""
    n = len(STATS)
    rowh = min((y_max - y_top) / n, 250 * k)   # tall eBook: keep rows together
    y_top += ((y_max - y_top) - n * rowh) * 0.4  # centre the block (a touch high)
    r = int(min(rowh * 0.32, 60 * k))
    f_big = font("Anton-Regular.ttf", int(min(rowh * 0.62, 140 * k)))
    f_lab = font("Montserrat-Bold.ttf", int(min(rowh * 0.22, 44 * k)))
    icons = [_ic_question, _ic_stopwatch, _ic_bulb]
    for i, (big, sub) in enumerate(STATS):
        cy = y_top + rowh * i + rowh / 2
        cx = x + r
        L.d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BRONZE, width=max(2, int(5 * k)))
        icons[i](L.d, cx, cy, r * 0.62, WHITE, k)
        tx = x + 2 * r + int(36 * k)
        bh = L.height(big, f_big)
        L.text(tx, cy - bh / 2, big, f_big, GOLD, label=f"stat:{big}")
        lx = tx + L.width(big, f_big) + int(26 * k)
        lh = L.height("E", f_lab)
        gap = int(14 * k)
        ly = cy - (2 * lh + gap) / 2
        for sline in sub:
            L.text(lx, ly, sline, f_lab, WHITE)
            ly += lh + gap
        if lx + max(L.width(t, f_lab) for t in sub) > x + colw + 60 * k:
            raise SystemExit(f"E stat row '{big}' overruns the charcoal column")


def back_e(pw, ph, extra=0):
    """Charcoal back: gold kicker at the top, centred headline and body, the
    WHAT'S INSIDE list as a centred block, disclaimer bottom-left, and the
    barcode corner (bottom-right) left clear."""
    bg = charcoal(pw, ph, TEX_OFF["back"])
    L = Layer((pw, ph))
    m = round(MARGIN_IN * DPI)
    xl = pw - TW + m
    xr = pw - m
    colw = xr - xl
    cx = (xl + xr) / 2

    def ctext(y, s, f, c, ls=0):
        return L.text(cx - L.width(s, f, ls) / 2, y, s, f, c, ls=ls)[1]

    y = BLEED + int(0.55 * DPI)
    f_e = font("Montserrat-Bold.ttf", 50)
    y = ctext(y, "2026 NEC EDITION  ·  JOURNEYMAN ELECTRICIAN", f_e, GOLD, ls=5)
    y += 40
    L.d.rectangle([cx - 110, y, cx + 110, y + 6], fill=GOLD)
    y += 80 + extra
    f_h = L.fit(BACK_HEAD[1], "Anton-Regular.ttf", colw, hi=190)
    y = ctext(y, BACK_HEAD[0], f_h, WHITE)
    y += 30
    y = ctext(y, BACK_HEAD[1], f_h, GOLD)
    y += 110 + extra

    f_b = font("Montserrat-Medium.ttf", 62)
    for ln in L.wrap(BACK_BODY, f_b, colw - 60):
        ctext(y, ln, f_b, WHITE)
        y += 96
    y += 100 + extra

    f_ih = font("Montserrat-Bold.ttf", 62)
    y = ctext(y, BACK_INSIDE_HEAD, f_ih, GOLD, ls=7)
    y += 70
    f_i = font("Montserrat-SemiBold.ttf", 54)
    block_w = max(L.width(t, f_i) for t in BACK_INSIDE) + 90
    bx = int(cx - min(block_w, colw) / 2)
    for item in BACK_INSIDE:
        L.d.rectangle([bx, y + 8, bx + 34, y + 42], fill=GOLD)
        for ln in L.wrap(item, f_i, colw - 90):
            L.text(bx + 90, y, ln, f_i, WHITE)
            y += 78
        y += 34 + extra // 2
    y += 70 + extra

    f_a = font("Montserrat-Medium.ttf", 50)
    for ln in L.wrap(BACK_AUDIENCE, f_a, colw - 120):
        ctext(y, ln, f_a, (214, 212, 206))
        y += 78

    bz_w = round(BARCODE_ZONE_IN[0] * DPI) + round(BARCODE_INSET_IN * DPI)
    f_d = font("Montserrat-Medium.ttf", 34)
    dis_w = (pw - bz_w - 60) - xl
    dl = L.wrap(BACK_DISCLAIMER, f_d, dis_w)
    dy = BLEED + TH - m - len(dl) * 50 + 12
    if dy < y + 60:
        raise SystemExit(f"E back copy overflows into the disclaimer (y={y}, disclaimer={dy})")
    L.slack = dy - 40 - y
    L.d.line([(xl, dy - 40), (xl + dis_w, dy - 40)], fill=(110, 104, 92), width=2)
    for ln in dl:
        L.text(xl, dy, ln, f_d, (176, 172, 164))
        dy += 50
    return bg, L


# =========================================================================
# DIRECTION E2: the front is split DIAGONALLY by a ripped-paper edge running
# from the top-right corner down to the left edge. The photo fills the
# upper-left triangle; flat charcoal fills the lower-right and carries the
# right-aligned title block, stat row and author. The layout idea follows a
# style reference the user supplied ("The Split Within"); the tear, texture
# and composition are generated here.
# =========================================================================
E2_RED = (212, 50, 46)             # comparison-only accent (finals stay gold)
E2_TEXT_CLEAR_IN = 0.15            # min gap between any front text and the tear
E2_JAG_PX = 26                     # peak jag amplitude of the tear (300 DPI)
E2_STRIP_PX = (16, 34)             # white torn-paper strip width range
# candidate photos: key -> (file, focus_x, focus_y, scale). focus = the point of
# the photo placed at the upper-left triangle's centroid; scale is capped at 1.0
# (never upscale). Sources: cover/front-art-SOURCE-E2.txt.
E2_ARTS = {
    "porch": (COVER / "front-art-E2-porch.png", 0.50, 0.40, 0.80),
    "brick": (COVER / "front-art-E2-brick.png", 0.55, 0.47, 0.72),
    "palm": (COVER / "front-art-E2-palm.png", 0.62, 0.58, 0.80),
}
E2_ART = "porch"
# E3: door bounds in the porch photo (fractions of w, h), and the margin kept
# between the door and the tear
E3_DOOR = (0.40, 0.186, 0.633, 0.546)
E3_DOOR_MARGIN_PX = 70


_ART = {}


def load_art(path):
    if path not in _ART:
        _ART[path] = Image.open(path).convert("RGB")
    return _ART[path]


def _e2_title_block(L, xr, y_bottom, colw, k, accent, tight=False):
    """Lay the right-aligned title stack, stat row and author from the bottom
    up. Returns the list of text boxes (for the tear placement)."""
    m_b = y_bottom
    # author, bottom right, with a short rule to its left
    fa = font("Montserrat-SemiBold.ttf", int(56 * k))
    ls = int(10 * k)
    aw = L.width(AUTHOR, fa, ls)
    ah = L.height("E", fa)
    ay = m_b - ah
    L.text(xr - aw, ay, AUTHOR, fa, WHITE, ls=ls, label="author")
    L.d.rectangle([xr - aw - int(150 * k), ay + ah // 2 - int(3 * k),
                   xr - aw - int(40 * k), ay + ah // 2 + int(3 * k)], fill=accent)
    # stat row: measure on a scratch layer, then draw above the author
    tmp = Layer(L.im.size)
    sh = _stat_row(tmp, xr - colw, 0, colw, k, accent=accent, big_px=132, rule=(88, 88, 92))
    sy = ay - int((70 if tight else 110) * k) - sh
    _stat_row(L, xr - colw, sy, colw, k, accent=accent, big_px=132, rule=(88, 88, 92))
    # title lines, bottom up
    gap = int((22 if tight else 34) * k)
    f_big = L.fit("ELECTRICIAN", "Anton-Regular.ttf", colw)
    f_mid = L.fit("EXAM PREP", "Anton-Regular.ttf", colw * 0.86)
    y = sy - int((80 if tight else 120) * k)
    for ln, f, col in (("EXAM PREP", f_mid, WHITE), ("ELECTRICIAN", f_big, accent),
                       ("JOURNEYMAN", f_mid, WHITE)):
        h = L.height(ln, f)
        y -= h
        L.text(xr - L.width(ln, f), y, ln, f, col, label=f"title:{ln}")
        y -= gap
    kick = EYEBROW
    fk = L.fit(kick, "Montserrat-Bold.ttf", colw * 0.62, hi=int(52 * k), ls=int(5 * k))
    kh = L.height(kick, fk)
    y -= int((14 if tight else 20) * k) + kh
    L.text(xr - L.width(kick, fk, int(5 * k)), y, kick, fk, accent, ls=int(5 * k))


def front_e2(tw, th, bleed, art, accent, mode="E2"):
    """E2 (and the tighter-gap title block used by E3's layout pass)."""
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    yb = bleed + th
    m = round(MARGIN_IN * DPI * k)
    xr = tw - round(0.45 * DPI * k)             # right text edge (trim-relative)
    colw = xr - round(0.45 * DPI * k)
    clear = round(E2_TEXT_CLEAR_IN * DPI * k)
    L = Layer((cw, ch))
    _e2_title_block(L, xr, yb - m, colw, k, accent, tight=(mode == "E3"))

    # ---- tear line from the top-right corner (cw, 0) to the left edge at yB,
    # placed as LOW as the text allows so the photo triangle is as big as it
    # can be. For a box with top-left (x0, y0) the line must pass left of
    # x0 - clearance - jag - strip.  x_line(y) = cw * (1 - y / yB).
    pad = clear + (E2_JAG_PX + E2_STRIP_PX[1]) * k
    yy = np.arange(ch, dtype=np.float32)
    yA = 0.0
    yB = min(b[1] / max(1e-6, 1 - (b[0] - pad) / cw) for _, b, _ in L.items)
    base = cw * (1 - yy / yB)
    rng = np.random.default_rng(31)
    jag = _fractal1d(ch, rng, ((max(1, int(260 * k)), 10 * k), (max(1, int(60 * k)), 7 * k),
                               (max(1, int(12 * k)), 4 * k), (max(1, int(3 * k)), 1.6 * k)))
    jag = np.clip(jag, -E2_JAG_PX * k, E2_JAG_PX * k)
    e_photo = base + jag                          # photo ends here
    strip = np.interp(_fractal1d(ch, rng, ((max(1, int(180 * k)), 1.0), (max(1, int(25 * k)), 0.5))),
                      [-2, 2], [E2_STRIP_PX[0] * k, E2_STRIP_PX[1] * k])
    fib = np.abs(rng.normal(0, 1, ch)) * 2.2 * k * (rng.random(ch) < 0.35)   # torn fibres
    e_dark = e_photo + strip + fib                # charcoal starts here

    X = np.arange(cw, dtype=np.float32)[None, :]
    a_photo = np.clip(e_photo[:, None] - X + 0.5, 0, 1)
    a_paper = np.clip(e_dark[:, None] - X + 0.5, 0, 1)

    # ---- photo into the upper-left area
    ph = load_art(E2_ARTS[art][0])
    fx, fy, scale = E2_ARTS[art][1:]
    region_h = int(min(ch, yB + 2 * pad))
    s = min(1.0, max(scale, cw / ph.width, region_h / ph.height))
    pw_, phh = round(ph.width * s), round(ph.height * s)
    im = ph.resize((pw_, phh), Image.LANCZOS)
    cx_t, cy_t = cw / 3, yB / 3                   # triangle centroid
    px0 = int(np.clip(fx * pw_ - cx_t, 0, pw_ - cw))
    py0 = int(np.clip(fy * phh - cy_t, 0, phh - region_h))
    L.photo_scale = s
    photo = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    photo.paste(im.crop((px0, py0, px0 + cw, py0 + region_h)), (0, 0))

    bg = charcoal(cw, ch, TEX_OFF["front"])
    # soft shadow of the paper strip onto the charcoal side
    shp = Image.fromarray((a_paper * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(10 * k))
    shp = np.asarray(shp).astype(np.float32) / 255
    shp = np.roll(np.roll(shp, int(6 * k), axis=1), int(6 * k), axis=0) * (1 - a_paper) * 0.8
    shadow = np.zeros((ch, cw, 4), np.uint8)
    shadow[..., 3] = (shp * 255).astype(np.uint8)
    bg.alpha_composite(Image.fromarray(shadow, "RGBA"))
    paper = np.empty((ch, cw, 4), np.uint8)
    tex = _texture_field()[:ch, :cw] * 0.35
    for c in range(3):
        paper[..., c] = np.clip(PAPER[c] + tex, 0, 255).astype(np.uint8)
    paper[..., 3] = (a_paper * 255).astype(np.uint8)
    bg.alpha_composite(Image.fromarray(paper, "RGBA"))
    photo.putalpha(Image.fromarray((a_photo * np.asarray(photo.split()[3]) ).astype(np.uint8), "L"))
    bg.alpha_composite(photo)

    # ---- verify: every text box clears the charcoal-side tear by >= clear
    worst = 1e9
    for lab, (x0, y0, x1, y1), _ in L.items:
        rows = slice(max(0, y0), max(y0 + 1, y1))
        worst = min(worst, float((x0 - e_dark[rows]).min()))
    if worst < clear:
        raise SystemExit(f"E2 text within {worst:.0f}px of the tear (need {clear}px)")
    L.edge_clear = worst
    L.tear_yB = yB
    L.tear_yA = yA
    L.photo_frac = float(a_photo.mean())
    return bg, L



def front_e3(tw, th, bleed):
    """E3: photo-dominant. The charcoal is the smallest area that holds the
    title block: the tear hugs the upper-left envelope of the text (a flat run
    above the kicker, then a diagonal down to the left edge above ELECTRICIAN),
    with the same jagged torn-paper strip, fibres and soft shadow as E2."""
    from scipy.ndimage import distance_transform_edt
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    yb = bleed + th
    m = round(MARGIN_IN * DPI * k)
    xr = tw - round(0.45 * DPI * k)
    colw = xr - round(0.45 * DPI * k)
    clear = round(E2_TEXT_CLEAR_IN * DPI * k)
    L = Layer((cw, ch))
    _e2_title_block(L, xr, yb - m, colw, k, GOLD, tight=True)

    # ---- envelope: staircase of (left x, top y) over the text boxes, then the
    # polyline through its inner corners (always on or above the staircase)
    # the jag + strip are subtracted from T below, so only clearance + 4 px here
    pad = clear + 12 * k
    corners = sorted({(max(0.0, b[0] - pad), b[1] - pad) for _, b, _ in L.items})
    x_min = corners[0][0]                      # columns left of every box follow the leftmost
    xs = np.arange(cw, dtype=np.float32)
    stair = np.array([min(cy for cx, cy in corners if cx <= max(x, x_min)) for x in xs[::8]])
    stair = np.repeat(stair, 8)[:cw]
    # polyline through the inner corner of each step: it stays on or above the
    # staircase (between two corners the stair is still at the left corner's
    # height), so the tear runs flat above the kicker, then diagonally down-left
    pts, cur = [(0.0, float(stair[0]))], stair[0]
    for x in range(8, cw, 8):
        if stair[x] < cur:
            pts.append((float(x), float(stair[x])))
            cur = stair[x]
    pts.append((float(cw), float(cur)))
    T = np.interp(xs, [p[0] for p in pts], [p[1] for p in pts])
    T = np.minimum(T, stair)                          # never below the staircase
    w = int(90 * k) | 1                               # round the kinks
    T = np.minimum(np.convolve(np.pad(T, w // 2, mode="edge"), np.ones(w) / w, mode="valid"), stair)

    rng = np.random.default_rng(31)
    jag = _fractal1d(cw, rng, ((max(1, int(260 * k)), 10 * k), (max(1, int(60 * k)), 7 * k),
                               (max(1, int(12 * k)), 4 * k), (max(1, int(3 * k)), 1.6 * k)))
    jag = np.clip(jag, -E2_JAG_PX * k, E2_JAG_PX * k)
    e_photo = T - E2_JAG_PX * k - E2_STRIP_PX[1] * k + jag       # photo ends (y, per column)
    strip = np.interp(_fractal1d(cw, rng, ((max(1, int(180 * k)), 1.0), (max(1, int(25 * k)), 0.5))),
                      [-2, 2], [E2_STRIP_PX[0] * k, E2_STRIP_PX[1] * k])
    fib = np.abs(rng.normal(0, 1, cw)) * 2.2 * k * (rng.random(cw) < 0.35)
    e_dark = e_photo + strip + fib

    Y = np.arange(ch, dtype=np.float32)[:, None]
    a_photo = np.clip(e_photo[None, :] - Y + 0.5, 0, 1)
    a_paper = np.clip(e_dark[None, :] - Y + 0.5, 0, 1)

    # ---- photo: smallest scale that covers the area (never upscaled), slid so
    # the whole door clears the tear
    ph = load_art(E2_ARTS["porch"][0])
    region_h = int(min(ch, e_photo.max() + 40 * k))
    s = max(cw / ph.width, region_h / ph.height)
    if s > 1.0:
        raise SystemExit(f"photo would be UPSCALED ({s:.2f}x) to fill the E3 area")
    pw_, phh = round(ph.width * s), round(ph.height * s)
    im = ph.resize((pw_, phh), Image.LANCZOS)
    px0 = (pw_ - cw) // 2
    dl, dt, dr, db = (v * d for v, d in zip(E3_DOOR, (pw_, phh, pw_, phh)))
    cols = slice(int(max(0, dl - px0)), int(min(cw, dr - px0)))
    room = float(e_photo[cols].min()) - E3_DOOR_MARGIN_PX * k
    py0 = int(np.clip(db - room, 0, min(phh - region_h, dt - E3_DOOR_MARGIN_PX * k)))
    photo = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    photo.paste(im.crop((px0, py0, px0 + cw, py0 + region_h)), (0, 0))
    L.door_box = (dl - px0, dt - py0, dr - px0, db - py0)
    L.door_room = room - (db - py0)

    bg = charcoal(cw, ch, TEX_OFF["front"])
    shp = Image.fromarray((a_paper * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(10 * k))
    shp = np.asarray(shp).astype(np.float32) / 255
    shp = np.roll(np.roll(shp, int(4 * k), axis=1), int(8 * k), axis=0) * (1 - a_paper) * 0.8
    shadow = np.zeros((ch, cw, 4), np.uint8)
    shadow[..., 3] = (shp * 255).astype(np.uint8)
    bg.alpha_composite(Image.fromarray(shadow, "RGBA"))
    paper = np.empty((ch, cw, 4), np.uint8)
    tex = _texture_field()[:ch, :cw] * 0.35
    for c in range(3):
        paper[..., c] = np.clip(PAPER[c] + tex, 0, 255).astype(np.uint8)
    paper[..., 3] = (a_paper * 255).astype(np.uint8)
    bg.alpha_composite(Image.fromarray(paper, "RGBA"))
    photo.putalpha(Image.fromarray((a_photo * np.asarray(photo.split()[3])).astype(np.uint8), "L"))
    bg.alpha_composite(photo)

    # ---- verify: true (Euclidean) distance from every text box to the paper strip
    dist = distance_transform_edt(a_paper < 0.5)       # px to the nearest paper/photo pixel
    worst = min(float(dist[max(0, b[1]):b[3] + 1, max(0, b[0]):b[2] + 1].min()) for _, b, _ in L.items)
    if worst < clear:
        raise SystemExit(f"E3 text within {worst:.0f}px of the tear (need {clear}px)")
    L.edge_clear = worst
    L.photo_scale = s
    L.photo_frac = float(a_photo.mean())
    return bg, L

# =========================================================================
# BACK copy (US English). Compliance: no real-exam claim, no pass guarantee,
# no NFPA endorsement, no all-jurisdictions claim.
#
# PLACEHOLDER: every string below (except BACK_DISCLAIMER, which states a known,
# required trademark/affiliation fact) is a placeholder — no manuscript exists at
# this scaffolding stage, so no item count, mock-exam count, chapter count, or
# exam-rule claim (e.g. whether calculators are permitted) can be verified yet.
# Replace with verified copy at cover build time (Task 15).
# =========================================================================
BACK_HEAD = ["PLACEHOLDER HEADLINE.", "REPLACE AT COVER BUILD (TASK 15)."]
BACK_BODY = ("Placeholder back-cover copy. Replace with verified 2026 NEC edition "
             "content once the manuscript and its exam-rule facts (e.g. whether "
             "calculators are permitted) are confirmed — no exam claim, pass "
             "guarantee, or NFPA endorsement until then.")
BACK_INSIDE_HEAD = "WHAT'S INSIDE"
BACK_INSIDE = [
    "PLACEHOLDER — practice question count pending manuscript build",
    "PLACEHOLDER — mock exam count and structure pending",
    "PLACEHOLDER — chapter / NEC article-group list pending",
    "PLACEHOLDER — study-method highlight pending",
]
BACK_AUDIENCE = ("PLACEHOLDER — audience and jurisdiction note pending verified 2026 "
                 "NEC adoption and licensing-board details.")
BACK_DISCLAIMER = ("Independent study aid. Not affiliated with, sponsored by, or endorsed by "
                   "NFPA. NEC® and NFPA 70® are registered trademarks of the "
                   "National Fire Protection Association. Readers should consult their own "
                   "copy of the NEC. The practice questions are original and are not actual "
                   "exam questions. No book can guarantee a passing score.")


def back_word_count():
    txt = " ".join(BACK_HEAD + [BACK_BODY, BACK_INSIDE_HEAD] + BACK_INSIDE + [BACK_AUDIENCE])
    return len(txt.split()), len(BACK_DISCLAIMER.split())


def back(direction, pw, ph, extra=0):
    """Back panel canvas: outer bleed on the LEFT, spine fold on the right.
    `extra` px is added to each of the five section gaps; build_wrap() renders
    once to measure the slack above the disclaimer, then again to spread it."""
    if direction in ("E", "E2", "E3"):
        return back_e(pw, ph, extra)
    th_ = THEMES[direction]
    bg = Image.new("RGBA", (pw, ph), th_["back"] + (255,))
    bg.alpha_composite(vgrad(pw, ph, 0, ph, NAVY_DEEP, 0.0, 0.55))
    if direction.startswith("D"):
        _decorate_back_d(bg, pw, ph)
    L = Layer((pw, ph))
    acc = th_["accent_on_dark"]
    m = round(MARGIN_IN * DPI)
    xl = pw - TW + m                    # trim left = pw - TW
    xr = pw - m
    colw = xr - xl
    y = BLEED + int(0.55 * DPI)

    f_e = font("Montserrat-Bold.ttf", 50)
    _, y = L.text(xl, y, "2026 NEC EDITION  ·  JOURNEYMAN ELECTRICIAN", f_e, acc, ls=5)
    y += 90
    f_h = L.fit(BACK_HEAD[1], "Anton-Regular.ttf", colw, hi=190)
    _, y = L.text(xl, y, BACK_HEAD[0], f_h, WHITE)
    y += 30
    _, y = L.text(xl, y, BACK_HEAD[1], f_h, acc)
    y += 50 + extra
    L.d.rectangle([xl, y, xl + 260, y + 10], fill=RED)
    y += 90 + extra

    f_b = font("Montserrat-Medium.ttf", 64)
    for ln in L.wrap(BACK_BODY, f_b, colw):
        L.text(xl, y, ln, f_b, WHITE)
        y += 98
    y += 100 + extra

    f_ih = font("Montserrat-Bold.ttf", 64)
    _, y = L.text(xl, y, BACK_INSIDE_HEAD, f_ih, acc, ls=7)
    y += 70
    f_i = font("Montserrat-SemiBold.ttf", 56)
    for item in BACK_INSIDE:
        s = 36
        L.d.rectangle([xl, y + 8, xl + s, y + 8 + s], fill=acc)
        for ln in L.wrap(item, f_i, colw - 90):
            L.text(xl + 90, y, ln, f_i, WHITE)
            y += 80
        y += 36 + extra // 2
    y += 70 + extra

    f_a = font("Montserrat-Medium.ttf", 50)
    al = L.wrap(BACK_AUDIENCE, f_a, colw - 60)
    L.d.rectangle([xl, y, xl + 9, y + len(al) * 80 - 26], fill=acc)
    for ln in al:
        L.text(xl + 60, y, ln, f_a, (214, 222, 234))
        y += 80

    # disclaimer bottom-left, wrapped so it stays OUT of the barcode corner
    bz_w = round(BARCODE_ZONE_IN[0] * DPI) + round(BARCODE_INSET_IN * DPI)
    f_d = font("Montserrat-Medium.ttf", 34)
    dis_w = (pw - bz_w - 60) - xl
    dl = L.wrap(BACK_DISCLAIMER, f_d, dis_w)
    dy = BLEED + TH - m - len(dl) * 50 + 12
    if dy < y + 60:
        raise SystemExit(f"back copy overflows into the disclaimer (y={y}, disclaimer={dy})")
    L.slack = dy - 40 - y
    L.d.line([(xl, dy - 40), (xl + dis_w, dy - 40)], fill=(90, 110, 140), width=2)
    for ln in dl:
        L.text(xl, dy, ln, f_d, MUTED_ON_NAVY)
        dy += 50
    return bg, L


# =========================================================================
# SPINE
# =========================================================================
def spine(direction, sw, ph, pages):
    if direction in ("E", "E2", "E3"):
        bg = charcoal(sw, ph, TEX_OFF["spine"])
    else:
        bg = Image.new("RGBA", (sw, ph), NAVY_DEEP + (255,))
    L = Layer((sw, ph))
    if pages < MIN_PAGES_SPINE_TEXT:
        return bg, L, "no spine text (under 80 pages)"
    clear = round(SPINE_FOLD_CLEAR_IN * DPI)
    avail = sw - 2 * clear                  # usable height across the spine
    max_len = ph - 2 * round(1.0 * DPI)     # keep 1in clear at head and foot
    acc = THEMES[direction]["accent_on_dark"]
    gap_r = 0.16                            # row gap as a fraction of avail
    ft = L.fit(SPINE_TITLE, "Anton-Regular.ttf", max_len)
    while L.height(SPINE_TITLE, ft) > avail * 0.52:
        ft = font("Anton-Regular.ttf", ft.size - 2)
    th1 = L.height(SPINE_TITLE, ft)
    fa = font("Montserrat-SemiBold.ttf", int(ft.size * 0.36))
    th2 = L.height(AUTHOR, fa)
    size = ft.size
    if th1 + th2 + avail * gap_r > avail:   # narrow spine: drop to one row
        fa = None
    tl = L.width(SPINE_TITLE, ft)
    hgt = th1 + (int(avail * gap_r) + th2 if fa else 0)
    strip = Layer((int(tl) + 20, hgt + 20))
    t_col, a_col = (GOLD, WHITE) if direction in ("E", "E2", "E3") else (WHITE, acc)
    strip.text(10, 10, SPINE_TITLE, ft, t_col)
    if fa:
        aw = strip.width(AUTHOR, fa, 10)
        strip.text(10 + (tl - aw) / 2, 10 + th1 + int(avail * gap_r), AUTHOR, fa, a_col, ls=10)
    rot = strip.im.rotate(-90, expand=True)
    rx, ry = (sw - rot.width) // 2, (ph - rot.height) // 2
    L.im.alpha_composite(rot, (rx, ry))
    L.items.append(("spine", (rx, ry, rx + rot.width, ry + rot.height), WHITE))
    return bg, L, f"spine text {size}px, cap block {hgt}px in {sw}px spine"


# =========================================================================
# Checks
# =========================================================================
def lum(rgb):
    a = np.asarray(rgb, np.float32) / 255
    a = np.where(a <= 0.03928, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    return a[..., 0] * 0.2126 + a[..., 1] * 0.7152 + a[..., 2] * 0.0722


def contrast_report(bg_rgb, items, labels=("title", "author", "stat")):
    """Worst-case WCAG contrast of each text element against the BACKGROUND
    under its bbox (background measured before type is composited, so the
    glyphs cannot inflate it)."""
    arr = np.asarray(bg_rgb.convert("RGB"))
    out = []
    for lab, (x0, y0, x1, y1), col in items:
        if not lab.startswith(labels):
            continue
        reg = arr[max(0, y0):y1, max(0, x0):x1]
        if reg.size == 0:
            continue
        L_bg = lum(reg.reshape(-1, 3))
        L_fg = float(lum(np.array(col)))
        # light text -> brightest background is worst; dark text -> darkest is worst
        worst_bg = np.percentile(L_bg, 98) if L_fg > 0.18 else np.percentile(L_bg, 2)
        hi, lo = max(L_fg, worst_bg), min(L_fg, worst_bg)
        out.append((lab, (hi + 0.05) / (lo + 0.05)))
    return out


def verify_wrap(text_alpha, W, H, sl, sr, pages):
    a = np.asarray(text_alpha) > 8
    e = round(TEXT_EDGE_CLEAR_IN * DPI)
    fc = round(FOLD_TEXT_CLEAR_IN * DPI)
    sc = round(SPINE_FOLD_CLEAR_IN * DPI)
    bzw, bzh = round(BARCODE_ZONE_IN[0] * DPI), round(BARCODE_ZONE_IN[1] * DPI)
    ins = round(BARCODE_INSET_IN * DPI)
    zones = {
        "top edge": a[:e, :], "bottom edge": a[H - e:, :],
        "left edge": a[:, :e], "right edge": a[:, W - e:],
        "back side of spine fold": a[:, sl - fc:sl], "front side of spine fold": a[:, sr:sr + fc],
        "inside spine, fold clearance L": a[:, sl:sl + sc], "inside spine, fold clearance R": a[:, sr - sc:sr],
        "barcode corner": a[H - BLEED - ins - bzh:H, sl - ins - bzw:sl],
    }
    bad = [f"{n}: {int(z.sum())}px" for n, z in zones.items() if z.any()]
    return bad


# =========================================================================
# Build
# =========================================================================
def geometry(pages):
    spine_in = pages * IN_PER_PAGE_WHITE
    w_in = 2 * TRIM_W_IN + spine_in + 2 * BLEED_IN
    h_in = TRIM_H_IN + 2 * BLEED_IN
    W, H = round(w_in * DPI), round(h_in * DPI)
    sw = round(spine_in * DPI)
    fpw = TW + BLEED
    bpw = W - sw - fpw
    return dict(spine_in=spine_in, w_in=w_in, h_in=h_in, W=W, H=H, sw=sw, fpw=fpw, bpw=bpw)


def build_wrap(direction, pages, provisional):
    g = geometry(pages)
    W, H, sw, bpw = g["W"], g["H"], g["sw"], g["bpw"]
    TEX_OFF.update(back=0, spine=bpw, front=bpw + sw)
    fbg, fL = front(direction)
    bbg, bL = back(direction, bpw, H)
    bbg, bL = back(direction, bpw, H, extra=max(0, (bL.slack - 260) // 6))
    sbg, sL, snote = spine(direction, sw, H, pages)
    img = Image.new("RGBA", (W, H))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.paste(bbg, (0, 0))
    txt.alpha_composite(bL.im, (0, 0))
    img.paste(sbg, (bpw, 0))
    txt.alpha_composite(sL.im, (bpw, 0))
    img.paste(fbg, (bpw + sw, 0))
    txt.alpha_composite(fL.im, (bpw + sw, 0))
    sl, sr = bpw, bpw + sw

    bad = verify_wrap(txt.split()[3], W, H, sl, sr, pages)
    print("  zone check:", "OK (edges 0.375in, folds 0.25in, spine 0.10in, barcode corner clear)"
          if not bad else "VIOLATIONS -> " + "; ".join(bad))
    for lab, cr in contrast_report(fbg, fL.items):
        print(f"  front contrast {lab:28s} {cr:5.2f}:1")

    final = Image.alpha_composite(img, txt).convert("RGB")
    OUT.mkdir(exist_ok=True)
    stem = f"{SLUG}-Cover-Wrap-PROVISIONAL-{pages}pp" if provisional else f"{SLUG}-Cover-Wrap-final"
    final.save(OUT / f"{stem}.png", "PNG", dpi=(DPI, DPI))
    final.save(OUT / f"{stem}.pdf", "PDF", resolution=float(DPI), quality=95)
    print(f"  wrap {W}x{H}px = {W / DPI:.4f} x {H / DPI:.4f} in (formula {g['w_in']:.4f} x {g['h_in']:.3f})")
    print(f"  spine {sw}px = {g['spine_in']:.4f} in @ {pages}pp; {snote}")
    print(f"  -> {OUT / (stem + '.pdf')}")
    return final, bad


def build_ebook(direction):
    TEX_OFF.update(front=0)
    ew, eh = EBOOK_PX
    bg, L = front(direction, tw=ew, th=eh, bleed=0)
    im = Image.alpha_composite(bg, L.im).convert("RGB")
    p = OUT / f"{SLUG}-Cover-eBook-final.jpg"
    im.save(p, "JPEG", quality=92, dpi=(DPI, DPI))
    print(f"  eBook {im.size} -> {p} ({p.stat().st_size / 1e6:.2f} MB)")
    return im


def compare(dirs=("A", "B", "C"), sheet="thumbs"):
    """Render fronts (trim only) and a thumbnail sheet at ~160px tall, the size
    they appear at in Amazon search results."""
    fronts = []
    for dname in dirs:
        bg, L = front(dname)
        im = Image.alpha_composite(bg, L.im).convert("RGB").crop((0, BLEED, TW, BLEED + TH))
        im.save(COVER / f"direction-{dname.replace(':', '-')}-front.jpg", "JPEG", quality=88)
        fronts.append(im)
        crs = ", ".join(f"{lab.split(':')[-1]} {cr:.1f}" for lab, cr in contrast_report(bg, L.items))
        print(f"  {dname} ({THEMES[dname.split(':')[0]]['name']}): contrast {crs}")
    for th, name in ((160, f"{sheet}-160px.png"), (480, f"{sheet}-480px.png")):
        tws = [round(f.width * th / f.height) for f in fronts]
        pad = 24
        sh = Image.new("RGB", (sum(tws) + pad * (len(tws) + 1), th + pad * 2), (255, 255, 255))
        x = pad
        for f, w in zip(fronts, tws):
            sh.paste(f.resize((w, th), Image.LANCZOS), (x, pad))
            x += w + pad
        sh.save(COVER / name)
    print(f"  -> {COVER / (sheet + '-160px.png')}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=PAGE_COUNT)
    ap.add_argument("--direction", choices=DIRECTIONS, default=CHOSEN)
    ap.add_argument("--provisional", action="store_true")
    ap.add_argument("--compare", action="store_true")
    ap.add_argument("--compare-d", action="store_true", help="B vs D1 vs D2 thumbnail sheet")
    ap.add_argument("--compare-e", action="store_true", help="B vs D1 vs E thumbnail sheet")
    ap.add_argument("--compare-e2", action="store_true", help="E | E2 gold | E2 red | E2 photo candidates")
    ap.add_argument("--compare-e3", action="store_true", help="E2 | E3 thumbnail sheet")
    a = ap.parse_args()
    n_main, n_disc = back_word_count()
    print(f"back copy: {n_main} words (+{n_disc}-word disclaimer)")
    if a.compare:
        compare()
    elif a.compare_d:
        compare(["B", "D1", "D2"], "thumbs-D")
    elif a.compare_e3:
        compare(["E2", "E3"], "thumbs-E3")
    elif a.compare_e2:
        compare(["E", "E2", f"E2:{E2_ART}:red"] + [f"E2:{key}" for key in E2_ARTS if key != E2_ART],
                "thumbs-E2")
    elif a.compare_e:
        compare(["B", "D1", "E"], "thumbs-E")
    else:
        print(f"direction {a.direction} ({THEMES[a.direction]['name']}), {a.pages}pp")
        build_wrap(a.direction, a.pages, a.provisional)
        build_ebook(a.direction)
