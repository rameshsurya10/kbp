"""
Compose the ATI TEAS 7 Study Guide (Book 1) full-colour paperback wrap and
Kindle front cover. FINAL DIRECTION: G2, geometric "progress" design.

There is NO photograph and no stock or template artwork. Every shape (white
streaked field, dark teal panel with an angled corner, an orange-to-gold chevron
ribbon pointing up, a thin stripe and stepped lines) is drawn here in code. All
text is set live at 300 DPI.

Usage
    python3 compose_cover.py            # final wrap + eBook + audit + thumbnails

KDP geometry (paperback, standard colour, white paper, 8.5 x 11 trim), confirmed
on kdp.amazon.com/cover-calculator for 289 pages on 2026-09-30:
    full cover 17.901 x 11.25 in, spine 0.651 in (= 289 x 0.002252)
The back is white, so KDP's own white-backed barcode sits on white. No box is
drawn, and no text or art is placed under it (verified below).
"""
import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "output"
COVER = ROOT / "cover"
FONTS = COVER / "fonts"
SLUG = "TEAS7"

# ---- book facts (verified against manuscript-publish/, 2026-09-30) ----------
# 800 items (105+110+85+85+95+20+150+150), each with a keyed explanation that
# covers the wrong choices; 2 practice tests x 150 in 4 timed sections; three
# study plans; formula sheet; glossary of medical word parts; 34 figures; no QR.
TITLE = ["ATI TEAS 7", "STUDY GUIDE"]                 # == KDP title field (caps on cover)
SUBTITLE = "Full-Color Review, 800 Practice Questions & 2 Full-Length Practice Tests"
AUTHOR = "LEAH BRENNAN"
SPINE_TITLE = "ATI TEAS 7 STUDY GUIDE"

# ---- KDP constants ------------------------------------------------------
DPI = 300
TRIM_W_IN, TRIM_H_IN = 8.5, 11.0
BLEED_IN = 0.125
IN_PER_PAGE_WHITE = 0.002252         # KDP: standard colour, white paper
PAGE_COUNT = 289                     # pdfinfo output/TEAS7-KDP.pdf (Task 13; unchanged after the subtitle fix)
KDP_FULL_COVER_IN = (17.901, 11.25)  # kdp.amazon.com/cover-calculator, 289pp
KDP_SPINE_IN = 0.651
MIN_PAGES_SPINE_TEXT = 80
SPINE_FOLD_CLEAR_IN = 0.10           # KDP minimum is 0.0625 in each side
SPINE_END_CLEAR_IN = 0.375           # spine text from trimmed top/bottom (rendered px)
TEXT_EDGE_CLEAR_IN = 0.375           # clearance from every OUTER wrap edge
FOLD_TEXT_CLEAR_IN = 0.25            # front/back text kept this far from each fold
BARCODE_ZONE_IN = (2.4, 1.6)         # KDP barcode 2.0 x 1.2 in, plus margin
BARCODE_INSET_IN = 0.25              # KDP barcode margin (calculator)
KDP_BARCODE_IN = (2.0, 1.2)
EBOOK_PX = (1600, 2560)

TW, TH = round(TRIM_W_IN * DPI), round(TRIM_H_IN * DPI)   # 2550 x 3300
BLEED = round(BLEED_IN * DPI)                             # 38
MARGIN_IN = 0.55                     # front/back outer text margin from TRIM

WHITE = (250, 250, 247)
TRADEMARK = ("TEAS® and ATI TEAS® are registered trademarks of Assessment Technologies "
             "Institute, LLC, which does not sponsor or endorse this product.")

# ---- the palette ----------------------------------------------------------
T = dict(name="G2 geometric: teal panel + orange chevron",
         back=(251, 251, 250), spine=(12, 68, 78), ink=(12, 68, 78),
         teal_top=(16, 82, 94), teal_bot=(11, 58, 67),
         orange=(214, 104, 38), gold=(246, 186, 56), orange_dark=(184, 82, 24),
         text_orange=(170, 72, 18), grey=(66, 72, 76), line=(118, 150, 156),
         back_text=(12, 68, 78), back_accent=(170, 72, 18),
         spine_title=WHITE, spine_author=(246, 186, 56))
THEMES = {"G2": T}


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
            for ch in s:
                self.d.text((cx, y - bb0[1]), ch, font=f, fill=fill)
                cx += self.d.textlength(ch, font=f) + ls
            right, bottom = cx - ls, y + (bb0[3] - bb0[1])
        else:
            bb = self.d.textbbox((0, 0), s, font=f)
            self.d.text((x - bb[0], y - bb[1]), s, font=f, fill=fill)
            right, bottom = x + bb[2] - bb[0], y + bb[3] - bb[1]
        self.items.append((label or s, (int(x), int(y), int(right), int(bottom)), fill))
        return right, bottom

    def ctext(self, cx, y, s, f, fill, ls=0, label=None):
        return self.text(cx - self.width(s, f, ls) / 2, y, s, f, fill, ls, label)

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
# DIRECTION G2: geometric "progress" cover, drawn entirely in code (no photo,
# no template elements). White streaked field, dark teal panel with an angled
# corner, an orange-to-gold chevron ribbon pointing UP, a thin orange stripe
# and stepped teal-grey lines.
# =========================================================================
FOLD_BAND_IN = 0.15        # G2: solid spine teal carried this far onto front and back
                           # (KDP fold drift is up to 0.0625in, so drift stays on teal)


def streak_field(w, h, seed=5, base=251):
    """Very subtle light-grey vertical streaks on white (per-column variation,
    smoothed, plus a faint top-to-bottom falloff)."""
    rng = np.random.default_rng(seed)
    cols = np.zeros(w, np.float32)
    for period, amp in ((max(2, w // 9), 4.0), (max(2, w // 40), 2.0), (max(2, w // 160), 1.0)):
        pts = rng.standard_normal(w // period + 3).astype(np.float32)
        cols += amp * np.interp(np.arange(w) / period, np.arange(len(pts)), pts)
    cols = np.clip(cols, -8, 4)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    v = base + cols[None, :] * (0.55 + 0.45 * yy) - 3.0 * yy
    v = np.clip(v, 236, 253).astype(np.int16)
    arr = np.empty((h, w, 4), np.uint8)
    arr[..., 0] = v
    arr[..., 1] = np.clip(v + 1, 0, 255)
    arr[..., 2] = np.clip(v + 1, 0, 255)
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")


def poly_mask(size, poly):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon([(float(x), float(y)) for x, y in poly], fill=255)
    return m


def lin_grad(size, p0, p1, c0, c1):
    """RGBA linear gradient from colour c0 at point p0 to c1 at point p1."""
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t = np.clip(((xx - p0[0]) * dx + (yy - p0[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    arr = np.empty((h, w, 4), np.uint8)
    for c in range(3):
        arr[..., c] = (c0[c] + (c1[c] - c0[c]) * t).astype(np.uint8)
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")


def paint(bg, poly, grad_img):
    bg.paste(grad_img, (0, 0), poly_mask(bg.size, poly))


def front_geo(direction, tw, th, bleed):
    T = THEMES[direction]
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    xl = m
    L = Layer((cw, ch))
    bg = streak_field(cw, ch)

    def X(f):
        return f * tw                        # trim-relative (x = 0 is the spine fold)

    def Y(f):
        return y0 + f * th

    # ---- type block first; the geometry is keyed to it
    y = y0 + round(0.62 * DPI * k)
    tls = -int(3 * k)
    f1 = L.fit(TITLE[0], "Montserrat-Black.ttf", colw * 0.94, ls=tls)
    f2 = L.fit(TITLE[1], "Montserrat-Black.ttf", colw * 0.94, ls=tls)
    fs_t = font("Montserrat-Black.ttf", min(f1.size, f2.size))
    _, y = L.text(xl, y, TITLE[0], fs_t, T["ink"], ls=tls, label="title:1")
    y += int(40 * k)
    _, y = L.text(xl, y, TITLE[1], fs_t, T["ink"], ls=tls, label="title:2")
    title_bot = y
    y += int(100 * k)
    L.d.rectangle([xl, y, xl + int(160 * k), y + max(3, int(12 * k))], fill=T["orange"])
    y += int(62 * k)
    # the exact subtitle, split after its comma into two styled lines
    sub1 = "Full-Color Review,"
    sub2 = "800 Practice Questions & 2 Full-Length Practice Tests"
    assert f"{sub1} {sub2}" == SUBTITLE
    sub_w = X(0.64) - xl                     # clear of the stripe and the panel
    fo = L.fit(sub1, "Montserrat-Black.ttf", sub_w * 0.78, hi=int(118 * k))
    _, y = L.text(xl, y, sub1, fo, T["text_orange"], label="subtitle:1")
    y += int(36 * k)
    fg = font("Montserrat-SemiBold.ttf", int(66 * k))
    for ln in L.wrap(sub2, fg, sub_w):
        _, y = L.text(xl, y, ln, fg, T["grey"], label="subtitle:2")
        y += int(24 * k)
    sub_bot = y
    fa = font("Montserrat-Bold.ttf", int(66 * k))
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.text(xl, ay, AUTHOR, fa, T["ink"], ls=int(16 * k), label="author")
    L.d.rectangle([xl, ay - int(48 * k), xl + int(110 * k), ay - int(37 * k)], fill=T["orange"])

    # ---- geometry
    panel_x0 = X(0.735)
    panel_top = title_bot + int(130 * k)
    cut = X(0.11)
    stripe_x0 = X(0.688)
    stripe_x1 = stripe_x0 + max(4, round(22 * k))
    # thin vertical gold-to-orange stripe, from under the title to the bottom bleed
    paint(bg, [(stripe_x0, panel_top - int(70 * k)), (stripe_x1, panel_top - int(70 * k)),
               (stripe_x1, ch), (stripe_x0, ch)],
          lin_grad(bg.size, (0, panel_top), (0, ch), T["gold"], T["orange"]))
    # dark teal panel with an angled top-left corner (bleeds off right and bottom)
    panel = [(panel_x0, panel_top + cut), (panel_x0 + cut, panel_top), (cw, panel_top),
             (cw, ch), (panel_x0, ch)]
    paint(bg, panel, lin_grad(bg.size, (0, panel_top), (0, ch), T["teal_top"], T["teal_bot"]))
    # chevron ribbon pointing UP: the left arm rises from the white field across
    # the panel edge to the apex; the right arm falls away (shallower) to the bleed
    band = 0.080 * th
    ax, ay_ = X(0.860), Y(0.560)             # apex, bottom edge
    lx, ly = X(0.590), Y(0.820)              # left end, bottom edge
    slope_l = (ly - ay_) / (ax - lx)
    slope_r = slope_l * 0.60
    rx, ry = cw, ay_ + (cw - ax) * slope_r
    B, Tp = (ax, ay_), (ax, ay_ - band)
    left_arm = [(lx, ly), B, Tp, (lx, ly - band)]
    right_arm = [B, (rx, ry), (rx, ry - band), Tp]
    paint(bg, right_arm, lin_grad(bg.size, B, (rx, ry), T["orange_dark"], T["orange"]))
    paint(bg, left_arm, lin_grad(bg.size, (lx, ly), Tp, T["orange"], T["gold"]))
    # paper-fold depth: a soft shadow wedge on the right arm just past the apex,
    # and a thin light crease along the fold line
    wx = X(0.045)
    crease = [B, (ax + wx, ay_ + wx * slope_r), (ax + wx, ay_ + wx * slope_r - band), Tp]
    sh = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon(crease, fill=(80, 26, 4, 80))
    sh = sh.filter(ImageFilter.GaussianBlur(8 * k))
    sh.putalpha(Image.fromarray(np.minimum(np.asarray(sh.split()[3]),
                                           np.asarray(poly_mask(bg.size, right_arm))), "L"))
    bg.alpha_composite(sh)
    dr = ImageDraw.Draw(bg)
    dr.line([Tp, B], fill=(255, 228, 160), width=max(2, int(5 * k)))
    # stepped thin teal-grey lines beside the ribbon: each drops vertically,
    # then turns 45 degrees down-right into the ribbon's square-cut left end
    gap = int(34 * k)
    for n in range(4):
        x = lx - gap * (n + 1)
        yc = ly - band * (0.82 - 0.22 * n)      # outer lines meet lower, so they nest
        yk = yc - (lx - x)                      # 45-degree bend point
        ys = sub_bot + int((170 + 90 * n) * k)  # staircase: outer lines start lower
        dr.line([(x, ys), (x, yk), (lx - 2, yc)], fill=T["line"], width=max(2, int(5 * k)),
                joint="curve")
    # print-only fold band: solid spine teal from the fold (x = 0) inward
    if bleed:
        dr.rectangle([0, 0, round(FOLD_BAND_IN * DPI) - 1, ch], fill=T["spine"])
    # ---- no artwork may sit under or near any text
    lum_a = np.asarray(bg.convert("L")).astype(int)
    for lab, (x0_, y0_, x1_, y1_), _ in L.items:
        reg = lum_a[max(0, y0_ - 12):y1_ + 12, max(0, x0_ - 12):x1_ + 12]
        if reg.size and reg.min() < 225:
            raise SystemExit(f"G2: artwork under text '{lab}' (min luminance {reg.min()})")
    L.photo_scale = 0.0
    return bg, L


def back_geo_bg(direction, pw, ph):
    """White streak field; an outer-edge teal strip plus a thin gold-to-orange
    stripe echo the front; solid spine teal fold band at the spine edge."""
    T = THEMES[direction]
    bg = streak_field(pw, ph, seed=9)
    strip = BLEED + round(0.20 * DPI)
    paint(bg, [(0, 0), (strip, 0), (strip, ph), (0, ph)],
          lin_grad(bg.size, (0, 0), (0, ph), T["teal_top"], T["teal_bot"]))
    sx = strip + round(0.05 * DPI)
    sw_ = max(4, round(0.05 * DPI))
    paint(bg, [(sx, 0), (sx + sw_, 0), (sx + sw_, ph), (sx, ph)],
          lin_grad(bg.size, (0, 0), (0, ph), T["gold"], T["orange"]))
    ImageDraw.Draw(bg).rectangle([pw - round(FOLD_BAND_IN * DPI), 0, pw, ph], fill=T["spine"])
    return bg


# BACK copy (US English). Every claim is checked against manuscript-publish/.
# No real-exam claim, no pass guarantee, no ATI endorsement, no edition year.
# =========================================================================
BACK_KICK = "ATI TEAS 7  ·  FULL-COLOR STUDY GUIDE"
BACK_HEAD = ["LEARN IT. PRACTICE IT.", "WALK IN READY."]
BACK_BODY = ("This full-color guide covers all four sections of the ATI TEAS, "
             "Version 7: Reading, Mathematics, Science, and English and Language "
             "Usage. Each chapter teaches the skills first, then gives you "
             "exam-style practice questions to apply them.")
BACK_INSIDE_HEAD = "WHAT'S INSIDE"
BACK_INSIDE = [
    "800 practice questions, all printed in this book",
    "An explanation for every answer, including why each wrong choice is wrong",
    "2 full-length practice tests of 150 questions, set to the exam's section time limits",
    "Full-color anatomy and science figures",
    "Six-week, two-week, and weekend study plans",
    "A formula sheet and a glossary of medical word parts",
]
BACK_AUDIENCE = ("No QR codes, no website, no app: everything you need is on the "
                 "printed page.")
BACK_DISCLAIMER = ("Independent study aid. TEAS® and ATI TEAS® are registered trademarks "
                   "of Assessment Technologies Institute, LLC, which does not sponsor or "
                   "endorse this product. The practice questions are original and are not "
                   "actual exam questions.")


def back_word_count():
    txt = " ".join(BACK_HEAD + [BACK_BODY, BACK_INSIDE_HEAD] + BACK_INSIDE + [BACK_AUDIENCE])
    return len(txt.split()), len(BACK_DISCLAIMER.split())


def back(pw, ph, extra=0):
    """Back panel: outer bleed on the LEFT, spine fold on the right. `extra` px
    is added to each section gap; build_wrap() renders once to measure the
    slack above the disclaimer, then again to spread it."""
    bg = back_geo_bg("G2", pw, ph)
    L = Layer((pw, ph))
    txt, acc, grey = T["back_text"], T["back_accent"], T["grey"]
    m = round(MARGIN_IN * DPI)
    xl = pw - TW + m
    xr = pw - m
    colw = xr - xl
    y = BLEED + int(0.60 * DPI)

    f_e = font("Montserrat-Bold.ttf", 48)
    _, y = L.text(xl, y, BACK_KICK, f_e, acc, ls=5)
    y += 90
    f_h = L.fit(BACK_HEAD[0], "Montserrat-Black.ttf", colw, hi=150)
    _, y = L.text(xl, y, BACK_HEAD[0], f_h, txt)
    y += 30
    _, y = L.text(xl, y, BACK_HEAD[1], f_h, acc)
    y += 60 + extra
    L.d.rectangle([xl, y, xl + 220, y + 10], fill=T["orange"])
    y += 90 + extra

    f_b = font("Montserrat-Medium.ttf", 56)
    for ln in L.wrap(BACK_BODY, f_b, colw):
        L.text(xl, y, ln, f_b, grey)
        y += 84
    y += 90 + extra

    f_ih = font("Montserrat-Bold.ttf", 60)
    _, y = L.text(xl, y, BACK_INSIDE_HEAD, f_ih, txt, ls=7)
    y += 70
    f_i = font("Montserrat-SemiBold.ttf", 48)
    for item in BACK_INSIDE:
        s = 30
        L.d.rectangle([xl, y + 10, xl + s, y + 10 + s], fill=T["orange"])
        for ln in L.wrap(item, f_i, colw - 80):
            L.text(xl + 80, y, ln, f_i, grey)
            y += 66
        y += 26 + extra // 2
    y += 60 + extra

    f_a = font("Montserrat-SemiBold.ttf", 50)
    al = L.wrap(BACK_AUDIENCE, f_a, colw - 60)
    L.d.rectangle([xl, y, xl + 9, y + len(al) * 76 - 24], fill=T["ink"])
    for ln in al:
        L.text(xl + 50, y, ln, f_a, txt)
        y += 76

    # disclaimer bottom-left, wrapped so it stays OUT of the barcode corner
    bz_w = round(BARCODE_ZONE_IN[0] * DPI) + round(BARCODE_INSET_IN * DPI)
    f_d = font("Montserrat-Medium.ttf", 34)
    dis_w = (pw - bz_w - 60) - xl
    dl = L.wrap(BACK_DISCLAIMER, f_d, dis_w)
    dy = BLEED + TH - m - len(dl) * 50 + 12
    bz_top = ph - BLEED - round(BARCODE_INSET_IN * DPI) - round(BARCODE_ZONE_IN[1] * DPI)
    limit = min(dy - 40, bz_top) - 40
    if y > limit:
        raise SystemExit(f"back copy overflows (y={y}, limit={limit})")
    L.slack = limit - y
    L.d.line([(xl, dy - 40), (xl + dis_w, dy - 40)], fill=(190, 196, 198), width=2)
    for ln in dl:
        L.text(xl, dy, ln, f_d, (84, 90, 94), label="disclaimer")
        dy += 50
    return bg, L


# =========================================================================
# SPINE: solid spine teal, white title, gold author
# =========================================================================
def spine(sw, ph, pages):
    bg = Image.new("RGBA", (sw, ph), T["spine"] + (255,))
    L = Layer((sw, ph))
    if pages < MIN_PAGES_SPINE_TEXT:
        return bg, L, "no spine text (under 80 pages)"
    clear = round(SPINE_FOLD_CLEAR_IN * DPI)
    avail = sw - 2 * clear
    max_len = ph - 2 * BLEED - 2 * round(0.75 * DPI)     # >= 0.75in from each trimmed end
    t_col, a_col = T["spine_title"], T["spine_author"]
    ft = L.fit(SPINE_TITLE, "Montserrat-Black.ttf", max_len * 0.62)
    while L.height(SPINE_TITLE, ft) > avail * 0.62:
        ft = font("Montserrat-Black.ttf", ft.size - 2)
    fa = font("Montserrat-SemiBold.ttf", int(ft.size * 0.72))
    tl, th1 = L.width(SPINE_TITLE, ft), L.height(SPINE_TITLE, ft)
    al = L.width(AUTHOR, fa, 8)
    gap = int(1.0 * DPI)
    total = tl + gap + al
    if total > max_len:
        raise SystemExit("spine text too long")
    strip = Layer((int(total) + 20, max(th1, L.height(AUTHOR, fa)) + 20))
    strip.text(10, 10, SPINE_TITLE, ft, t_col)
    strip.text(10 + tl + gap, 10 + (th1 - L.height(AUTHOR, fa)) / 2, AUTHOR, fa, a_col, ls=8)
    rot = strip.im.rotate(-90, expand=True)
    rx, ry = (sw - rot.width) // 2, (ph - rot.height) // 2
    L.im.alpha_composite(rot, (rx, ry))
    L.spine_cols = (t_col, a_col)
    return bg, L, f"spine title {ft.size}px (cap block {th1}px) in {sw}px spine"


# =========================================================================
# Checks
# =========================================================================
def lum(rgb):
    a = np.asarray(rgb, np.float32) / 255
    a = np.where(a <= 0.03928, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    return a[..., 0] * 0.2126 + a[..., 1] * 0.7152 + a[..., 2] * 0.0722


def contrast_report(bg_rgb, items, labels=("title", "subtitle", "author", "kicker")):
    """Worst-case WCAG contrast of each text element against the BACKGROUND
    under its bbox (measured before type is composited)."""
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
        worst_bg = np.percentile(L_bg, 98) if L_fg > 0.18 else np.percentile(L_bg, 2)
        hi, lo = max(L_fg, worst_bg), min(L_fg, worst_bg)
        out.append((lab, (hi + 0.05) / (lo + 0.05)))
    return out


def verify_wrap(text_alpha, W, H, sl, sr):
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
    # spine text vs TRIMMED top/bottom, measured on rendered pixels
    rows = np.where(a[:, sl + sc:sr - sc].any(1))[0]
    spine_ends = None
    if rows.size:
        top_in = (rows[0] - BLEED) / DPI
        bot_in = (H - BLEED - 1 - rows[-1]) / DPI
        spine_ends = (top_in, bot_in)
        if min(top_in, bot_in) < SPINE_END_CLEAR_IN:
            bad.append(f"spine text {min(top_in, bot_in):.3f}in from trim (< {SPINE_END_CLEAR_IN})")
    return bad, spine_ends


def geometry(pages):
    spine_in = pages * IN_PER_PAGE_WHITE
    w_in = 2 * TRIM_W_IN + spine_in + 2 * BLEED_IN
    h_in = TRIM_H_IN + 2 * BLEED_IN
    W, H = round(w_in * DPI), round(h_in * DPI)
    sw = round(spine_in * DPI)
    fpw = TW + BLEED
    bpw = W - sw - fpw
    return dict(spine_in=spine_in, w_in=w_in, h_in=h_in, W=W, H=H, sw=sw, fpw=fpw, bpw=bpw)


def build_wrap(pages, stem):
    g = geometry(pages)
    W, H, sw, bpw = g["W"], g["H"], g["sw"], g["bpw"]
    if pages == PAGE_COUNT and (abs(g["w_in"] - KDP_FULL_COVER_IN[0]) > 0.005
                                or abs(g["h_in"] - KDP_FULL_COVER_IN[1]) > 0.005):
        raise SystemExit(f"geometry {g['w_in']:.4f}x{g['h_in']} != KDP calculator {KDP_FULL_COVER_IN}")
    fbg, fL = front_geo("G2", TW, TH, BLEED)
    bbg, bL = back(bpw, H)
    bbg, bL = back(bpw, H, extra=max(0, (bL.slack - 120) // 6))
    sbg, sL, snote = spine(sw, H, pages)
    img = Image.new("RGBA", (W, H))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.paste(bbg, (0, 0))
    txt.alpha_composite(bL.im, (0, 0))
    img.paste(sbg, (bpw, 0))
    txt.alpha_composite(sL.im, (bpw, 0))
    img.paste(fbg, (bpw + sw, 0))
    txt.alpha_composite(fL.im, (bpw + sw, 0))
    sl, sr = bpw, bpw + sw
    bad, ends = verify_wrap(txt.split()[3], W, H, sl, sr)
    final = Image.alpha_composite(img, txt).convert("RGB")
    OUT.mkdir(exist_ok=True)
    final.save(OUT / f"{stem}.png", "PNG", dpi=(DPI, DPI))
    final.save(OUT / f"{stem}.pdf", "PDF", resolution=float(DPI), quality=95)
    print(f"  wrap {W}x{H}px = {W / DPI:.4f} x {H / DPI:.4f} in -> {OUT / (stem + '.pdf')}")
    print(f"  spine {sw}px = {g['spine_in']:.4f} in @ {pages}pp; {snote}")
    return dict(g=g, fbg=fbg, fL=fL, bbg=bbg, bL=bL, sL=sL, img=img, final=final,
                bad=bad, ends=ends, sl=sl, sr=sr)


def build_ebook(stem):
    ew, eh = EBOOK_PX
    bg, L = front_geo("G2", ew, eh, 0)
    im = Image.alpha_composite(bg, L.im).convert("RGB")
    p = OUT / f"{stem}.jpg"
    im.save(p, "JPEG", quality=92, dpi=(DPI, DPI))
    print(f"  eBook {im.size} -> {p} ({p.stat().st_size / 1e6:.2f} MB)")
    return im, bg, L


def contrast_pair(fg, bg):
    a, b = float(lum(np.array(fg))), float(lum(np.array(bg)))
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def audit(info, ebook):
    g, W, H = info["g"], info["g"]["W"], info["g"]["H"]
    sl, sr = info["sl"], info["sr"]
    a = np.asarray(info["final"]).astype(int)
    r = {}
    r["dims_in"] = (round(W / DPI, 4), round(H / DPI, 4), round(g["spine_in"], 4))
    r["dims_ok"] = (abs(W / DPI - KDP_FULL_COVER_IN[0]) <= 0.005 and abs(H / DPI - KDP_FULL_COVER_IN[1]) <= 0.005
                    and abs(g["spine_in"] - KDP_SPINE_IN) <= 0.005)
    r["zone_violations"] = info["bad"]
    r["spine_ends_in"] = [round(v, 3) for v in info["ends"]] if info["ends"] else None
    d = round(0.0625 * DPI)
    folds = ((sl - d, sl + d), (sr - d, sr + d))
    r["fold_nearwhite_px"] = [int((a[:, x0:x1].min(2) > 200).sum()) for x0, x1 in folds]
    r["fold_maxdev_from_spine"] = [int(np.abs(a[:, x0:x1] - np.array(T["spine"])).max()) for x0, x1 in folds]
    # KDP barcode rectangle: no text box may touch it (with 1/8 in margin), and
    # nothing but the white field may be drawn there
    ins = round(BARCODE_INSET_IN * DPI)
    bw, bh = round(KDP_BARCODE_IN[0] * DPI), round(KDP_BARCODE_IN[1] * DPI)
    bx1, by1 = sl - ins, H - BLEED - ins
    bx0, by0 = bx1 - bw, by1 - bh
    r["barcode_text_hits"] = [lab for lab, (x0, y0, x1, y1), _ in info["bL"].items
                              if x1 > bx0 - 38 and x0 < bx1 + 38 and y1 > by0 - 38 and y0 < by1 + 38]
    reg = np.asarray(info["img"].convert("RGB"))[by0:by1, bx0:bx1].astype(int)
    r["barcode_area_min_lum"] = int(reg.mean(2).min())          # white field only (no box, no art)
    fr = contrast_report(info["fbg"], info["fL"].items)
    bk = contrast_report(info["bbg"], info["bL"].items, labels=("",))
    er = contrast_report(ebook[1], ebook[2].items)
    t_col, a_col = info["sL"].spine_cols
    sp = [("spine title", contrast_pair(t_col, T["spine"])), ("spine author", contrast_pair(a_col, T["spine"]))]
    r["contrast"] = [("front " + l, round(float(c), 2)) for l, c in fr] + \
        [("eBook " + l, round(float(c), 2)) for l, c in er] + \
        [("back " + l[:34], round(float(c), 2)) for l, c in bk] + [(l, round(c, 2)) for l, c in sp]
    r["min_contrast"] = min(c for _, c in r["contrast"])
    r["trademark_verbatim"] = TRADEMARK in BACK_DISCLAIMER
    # no photo / old-palette remnants: count pixels near the retired palettes
    retired = {"terracotta": (168, 66, 46), "peach": (255, 210, 160), "royal_blue": (26, 58, 138),
               "navy": (14, 36, 66), "scrub_blue": (104, 116, 196)}
    r["retired_palette_px"] = {n: int((np.abs(a - np.array(c)).max(2) < 12).sum()) for n, c in retired.items()}
    return r


def spell_check():
    words = " ".join(TITLE + [SUBTITLE, AUTHOR, SPINE_TITLE, BACK_KICK] + BACK_HEAD
                     + [BACK_BODY, BACK_INSIDE_HEAD] + BACK_INSIDE + [BACK_AUDIENCE, BACK_DISCLAIMER])
    out = subprocess.run(["aspell", "list", "--lang=en_US"], input=words, capture_output=True, text=True).stdout
    return sorted(set(out.split()))


def thumbs(ebook_img):
    for th, name in ((300, "cover-geo-thumbs.png"), (150, "cover-geo-thumbs-150px.png")):
        w = round(ebook_img.width * th / ebook_img.height)
        sheet = Image.new("RGB", (w + 24, th + 24), (255, 255, 255))
        sheet.paste(ebook_img.resize((w, th), Image.LANCZOS), (12, 12))
        sheet.save(OUT / name)
        print(f"  -> {OUT / name}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=PAGE_COUNT)
    a = ap.parse_args()
    n_main, n_disc = back_word_count()
    print(f"G2, {a.pages}pp; back copy {n_main} words (+{n_disc}-word disclaimer)")
    info = build_wrap(a.pages, f"{SLUG}-Cover-Wrap-final")
    ebook = build_ebook(f"{SLUG}-Cover-eBook-final")
    thumbs(ebook[0])
    res = audit(info, ebook)
    res["spelling_unknown"] = spell_check()
    (OUT / "cover-audit.json").write_text(json.dumps(res, indent=1, default=str))
    for k, v in res.items():
        if k != "contrast":
            print(f"  {k}: {v}")
    fails = []
    if not res["dims_ok"]: fails.append("dimensions")
    if res["zone_violations"]: fails.append("zones")
    if not res["spine_ends_in"] or min(res["spine_ends_in"]) < SPINE_END_CLEAR_IN: fails.append("spine ends")
    if any(res["fold_nearwhite_px"]) or any(res["fold_maxdev_from_spine"]): fails.append("folds")
    if res["barcode_text_hits"] or res["barcode_area_min_lum"] < 225: fails.append("barcode")
    if res["min_contrast"] < 4.5: fails.append("contrast")
    if not res["trademark_verbatim"]: fails.append("trademark")
    if set(res["spelling_unknown"]) - {"ATI", "LLC"}: fails.append("spelling")
    print("AUDIT:", "ALL PASS" if not fails else "FAIL -> " + ", ".join(fails))
    if fails:
        raise SystemExit(1)
