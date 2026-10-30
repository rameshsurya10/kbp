"""
Compose the SIE Exam Study Guide 2027 (SIE Book 1) paperback wrap and Kindle
front cover.

CLONED 2026-10-13 from the Phlebotomy Book 1 compose_cover.py (SIE plan
Task 1). This module is the KDP geometry/audit/constants module that
compose_cover_v2.py and cover_redcurve.py import. Its own G2 drawing (below)
is the inherited layout and is NOT this book's cover: the direction is chosen
in Task 23 (concepts A-D, user pick, user OK on the final rendered wrap).
The back-cover copy, badge and palette are FINAL (concept E, Task 23 Step 4,
2026-10-22); the final wrap and eBook cover are built by
`python3 cover_editorial.py` (concept B's superseded build:
`python3 cover_concepts.py --final` -> output/old-B/).

There is NO photograph and no stock or template artwork in this module. Every
shape is drawn here in code. All text is set live at 300 DPI. The colors come
from PALETTES.

Usage
    python3 compose_cover.py --skip-pagecount-check   # scaffolding only

KDP geometry (paperback, black-and-white interior, white paper, 8.5 x 11
trim): spine = PAGE_COUNT x 0.002252 in (KDP's white-paper rate; re-confirm
on kdp.amazon.com/cover-calculator at the final page count, Task 23).
KDP's own white-backed barcode sits bottom-right of the back; no box is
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
SLUG = "SIE2027"

# ---- book facts (plan 2026-10-13; RE-CHECK against the built book at Task 23)
# 750 items: 600 chapter items in 02-17 + two 75-item practice exams
# (12/33/23/7 each). Every count printed on the cover must equal the built book
# (strip_verify totals 750/750/0).
TITLE = ["SIE EXAM", "STUDY GUIDE 2027"]             # == KDP title field (caps on cover)
# Must equal generate_book.SUBTITLE and the KDP subtitle field exactly
# (Open Decision 3).
SUBTITLE = ("750 Practice Questions, 2 Full-Length Practice Exams and Plain-English "
            "Review for the Securities Industry Essentials Exam")
SUB1 = "750 Practice Questions, 2 Full-Length Practice Exams and"
SUB2 = "Plain-English Review for the Securities Industry Essentials Exam"
assert f"{SUB1} {SUB2}" == SUBTITLE
AUTHOR = "ELLIOT MAYFIELD"
SPINE_TITLE = "SIE EXAM STUDY GUIDE 2027"
# Front badge (count seal), set at Task 23 Step 1 (2026-10-22): a true count of
# the planned book (600 chapter items + 2 x 75-question exams = 750). Re-check
# against strip_verify totals of the built book before the final wrap.
BADGE = ("750", "PRACTICE", "QUESTIONS")

# ---- KDP constants ------------------------------------------------------
DPI = 300
TRIM_W_IN, TRIM_H_IN = 8.5, 11.0
BLEED_IN = 0.125
IN_PER_PAGE_WHITE = 0.002252         # KDP: black-and-white interior, white paper
PAGE_COUNT = 328                     # pdfinfo of output/SIE2027-KDP.pdf (final publish build, 2026-10-22)
# Derived from PAGE_COUNT by KDP's formula. Re-confirm on the cover calculator
# at the final page count.
KDP_SPINE_IN = round(PAGE_COUNT * IN_PER_PAGE_WHITE, 3)
KDP_FULL_COVER_IN = (round(2 * TRIM_W_IN + KDP_SPINE_IN + 2 * BLEED_IN, 3), 11.25)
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
# EXAM-FACTS.md section 8: the verbatim disclaimer (copyright page, Chapter 1
# and back cover). SIE, Securities Industry Essentials and FINRA carry (R) on
# first use. Never "Smart SIE" (another company's mark).
TRADEMARK = ("SIE®, Securities Industry Essentials® and FINRA® are registered trademarks of "
             "the Financial Industry Regulatory Authority, Inc. (FINRA), which is not "
             "affiliated with, and does not sponsor or endorse, this book. This book is an "
             "independent study aid for exam preparation only and does not provide "
             "investment, legal or tax advice.")

# ---- palettes -------------------------------------------------------------
# Keys: panel_top/panel_bot = the dark panel gradient (also the spine and the
# back strip); ink = title/author text; ribbon/ribbon_light/ribbon_dark = the
# chevron, stripes and rules; accent_text = subtitle line 1 and back accents
# (>= 4.5:1 on the white field); crease/shadow = the ribbon fold highlight.
# The audit still fails if the active palette's name says PLACEHOLDER.
PALETTES = {
        # Concept E (FINAL, user reference 2026-10-22): white over deep navy, dark
    # maroon bar, spaced Playfair title. Drawn by cover_editorial.py.
    "e": dict(name="E editorial split: white over navy, maroon bar (final, user reference 2026-10-22)",
              spine=(34, 40, 51), ink=(28, 32, 42),
              panel_top=(34, 40, 51), panel_bot=(34, 40, 51),
              ribbon=(122, 42, 42), ribbon_light=(206, 212, 222), ribbon_dark=(122, 42, 42),
              accent_text=(122, 42, 42), grey=(60, 66, 78), line=(118, 126, 140),
              crease=(230, 236, 246), shadow=(0, 0, 0, 80),
              spine_title=(248, 248, 246), spine_author=(206, 212, 222)),
    # Concept B (superseded 2026-10-22; rollback files in output/old-B/).
    "b": dict(name="B charcoal + electric blue + lime (superseded by E; output/old-B)",
              spine=(34, 37, 44), ink=(18, 22, 26),
              panel_top=(34, 37, 44), panel_bot=(16, 18, 22),
              ribbon=(36, 150, 255), ribbon_light=(120, 190, 255), ribbon_dark=(22, 128, 252),
              accent_text=(0, 96, 190), grey=(70, 74, 80), line=(150, 156, 166),
              crease=(230, 236, 246), shadow=(0, 0, 0, 80),
              spine_title=WHITE, spine_author=(36, 150, 255)),
}
# Colors of related books' covers that this cover must not sit near (sibling
# separation). Accent colors measured 2026-10-22 (median of the saturated
# pixels) on the live eBook covers: HESI A2, PSI RE (same pen name), TEAS 7 and
# Phlebotomy. Greys, whites and near-blacks are shared by every cover and are
# not listed.
SIBLING_COLOURS: dict[str, tuple[int, int, int]] = {
    "hesi_royal": (10, 78, 156), "hesi_gold": (239, 189, 23),
    "psi_gold": (241, 190, 85),
    "teas_teal": (12, 68, 78), "teas_orange": (214, 104, 38),
    "phleb_crimson": (162, 40, 51), "phleb_crimson_dk": (128, 10, 28),
}
DEFAULT_PALETTE = "e"
# Proper nouns the aspell audit may not know (cover copy only).
SPELL_OK = {"SIE", "FINRA", "FINRA's", "Mayfield", "MAYFIELD", "Inc"}
T = PALETTES[DEFAULT_PALETTE]


def use_palette(name):
    """Select the active palette (module-level T, read by every drawing step)."""
    global T
    T = PALETTES[name]
    return T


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
# no template elements). White streaked field, dark panel with an angled
# corner, a two-tone chevron ribbon pointing UP, a thin ribbon-color stripe
# and stepped muted lines. Colours: the active PALETTES entry (T).
# =========================================================================
FOLD_BAND_IN = 0.15        # G2: solid spine color carried this far onto front and back
                           # (KDP fold drift is up to 0.0625in, so drift stays on the spine color)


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
    """RGBA linear gradient from color c0 at point p0 to c1 at point p1."""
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


def front_geo(tw, th, bleed):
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
    L.d.rectangle([xl, y, xl + int(160 * k), y + max(3, int(12 * k))], fill=T["ribbon"])
    y += int(62 * k)
    # the exact subtitle, split after its comma into two styled lines
    sub1, sub2 = SUB1, SUB2
    sub_w = X(0.64) - xl                     # clear of the stripe and the panel
    fo = L.fit(sub1, "Montserrat-Black.ttf", sub_w * 0.78, hi=int(118 * k))
    _, y = L.text(xl, y, sub1, fo, T["accent_text"], label="subtitle:1")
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
    L.d.rectangle([xl, ay - int(48 * k), xl + int(110 * k), ay - int(37 * k)], fill=T["ribbon"])

    # ---- geometry
    panel_x0 = X(0.735)
    panel_top = title_bot + int(130 * k)
    cut = X(0.11)
    stripe_x0 = X(0.688)
    stripe_x1 = stripe_x0 + max(4, round(22 * k))
    # thin vertical light-to-ribbon stripe, from under the title to the bottom bleed
    paint(bg, [(stripe_x0, panel_top - int(70 * k)), (stripe_x1, panel_top - int(70 * k)),
               (stripe_x1, ch), (stripe_x0, ch)],
          lin_grad(bg.size, (0, panel_top), (0, ch), T["ribbon_light"], T["ribbon"]))
    # dark panel with an angled top-left corner (bleeds off right and bottom)
    panel = [(panel_x0, panel_top + cut), (panel_x0 + cut, panel_top), (cw, panel_top),
             (cw, ch), (panel_x0, ch)]
    paint(bg, panel, lin_grad(bg.size, (0, panel_top), (0, ch), T["panel_top"], T["panel_bot"]))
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
    paint(bg, right_arm, lin_grad(bg.size, B, (rx, ry), T["ribbon_dark"], T["ribbon"]))
    paint(bg, left_arm, lin_grad(bg.size, (lx, ly), Tp, T["ribbon"], T["ribbon_light"]))
    # paper-fold depth: a soft shadow wedge on the right arm just past the apex,
    # and a thin light crease along the fold line
    wx = X(0.045)
    crease = [B, (ax + wx, ay_ + wx * slope_r), (ax + wx, ay_ + wx * slope_r - band), Tp]
    sh = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon(crease, fill=T["shadow"])
    sh = sh.filter(ImageFilter.GaussianBlur(8 * k))
    sh.putalpha(Image.fromarray(np.minimum(np.asarray(sh.split()[3]),
                                           np.asarray(poly_mask(bg.size, right_arm))), "L"))
    bg.alpha_composite(sh)
    dr = ImageDraw.Draw(bg)
    dr.line([Tp, B], fill=T["crease"], width=max(2, int(5 * k)))
    # stepped thin muted lines beside the ribbon: each drops vertically,
    # then turns 45 degrees down-right into the ribbon's square-cut left end
    gap = int(34 * k)
    for n in range(4):
        x = lx - gap * (n + 1)
        yc = ly - band * (0.82 - 0.22 * n)      # outer lines meet lower, so they nest
        yk = yc - (lx - x)                      # 45-degree bend point
        ys = sub_bot + int((170 + 90 * n) * k)  # staircase: outer lines start lower
        dr.line([(x, ys), (x, yk), (lx - 2, yc)], fill=T["line"], width=max(2, int(5 * k)),
                joint="curve")
    # print-only fold band: solid spine color from the fold (x = 0) inward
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


def back_geo_bg(pw, ph):
    """White streak field; an outer-edge panel strip plus a thin ribbon stripe
    echo the front; solid spine-color fold band at the spine edge."""
    bg = streak_field(pw, ph, seed=9)
    strip = BLEED + round(0.20 * DPI)
    paint(bg, [(0, 0), (strip, 0), (strip, ph), (0, ph)],
          lin_grad(bg.size, (0, 0), (0, ph), T["panel_top"], T["panel_bot"]))
    sx = strip + round(0.05 * DPI)
    sw_ = max(4, round(0.05 * DPI))
    paint(bg, [(sx, 0), (sx + sw_, 0), (sx + sw_, ph), (sx, ph)],
          lin_grad(bg.size, (0, 0), (0, ph), T["ribbon_light"], T["ribbon"]))
    ImageDraw.Draw(bg).rectangle([pw - round(FOLD_BAND_IN * DPI), 0, pw, ph], fill=T["spine"])
    return bg


# BACK copy (US English), written 2026-10-22 for the final wrap (concept B).
# New copy (not PSI RE). Every count checked against manuscript-publish/
# (strip_verify 750 stems / 750 keys; every key has a "Why not the others"
# rationale; 10 figures in figures/src; 180 glossary entries). No
# real-exam/official claim, no pass guarantee or pass rate, no endorsement,
# no investment advice, no dollar figures and no QR.
# =========================================================================
BACK_KICK = "SECURITIES INDUSTRY ESSENTIALS EXAM PREP"
BACK_HEAD = ["LEARN EACH RULE.", "THEN PRACTICE IT."]
BACK_BODY = ("The SIE covers markets, products, accounts, trading and the rules that govern "
             "the securities industry. This guide teaches each topic in plain English, then "
             "puts it to work in practice questions, so you can find your weak spots before "
             "test day.")
BACK_INSIDE_HEAD = "WHAT'S INSIDE"
BACK_INSIDE = [
    "750 practice questions: 600 in the chapters plus 2 full-length 75-question practice exams",
    "An explanation for every answer, including why each wrong choice is wrong",
    "16 teaching chapters, plus a Chapter 1 guide to how the exam works",
    "10 original diagrams, drawn for the black-and-white page",
    "Scoring worksheets, numbers to know, a formula sheet, a 180-term glossary and a rule-number index",
]
BACK_AUDIENCE = "Follows FINRA's published content outline (October 2025)."
BACK_AUTHOR = AUTHOR
BACK_DISCLAIMER = TRADEMARK


def back_word_count():
    txt = " ".join(BACK_HEAD + [BACK_BODY, BACK_INSIDE_HEAD] + BACK_INSIDE + [BACK_AUDIENCE, BACK_AUTHOR])
    return len(txt.split()), len(BACK_DISCLAIMER.split())


def back(pw, ph, extra=0):
    """Back panel: outer bleed on the LEFT, spine fold on the right. `extra` px
    is added to each section gap; build_wrap() renders once to measure the
    slack above the disclaimer, then again to spread it."""
    bg = back_geo_bg(pw, ph)
    L = Layer((pw, ph))
    txt, acc, grey = T["ink"], T["accent_text"], T["grey"]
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
    L.d.rectangle([xl, y, xl + 220, y + 10], fill=T["ribbon"])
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
        L.d.rectangle([xl, y + 10, xl + s, y + 10 + s], fill=T["ribbon"])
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
# SPINE: solid spine color, white title, light-ribbon author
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
    gap = int(1.0 * DPI)
    # A wide spine (400+ pp) lets the cap-height fit pick a size whose title +
    # author run past the spine length; step the size down until both fit.
    while True:
        fa = font("Montserrat-SemiBold.ttf", int(ft.size * 0.72))
        tl, th1 = L.width(SPINE_TITLE, ft), L.height(SPINE_TITLE, ft)
        al = L.width(AUTHOR, fa, 8)
        total = tl + gap + al
        if total <= max_len:
            break
        if ft.size <= 20:
            raise SystemExit("spine text too long")
        ft = font("Montserrat-Black.ttf", ft.size - 2)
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
    fbg, fL = front_geo(TW, TH, BLEED)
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
    bg, L = front_geo(ew, eh, 0)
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
    # sibling separation: no pixel may sit near a related book's cover colors
    r["sibling_palette_px"] = {n: int((np.abs(a - np.array(c)).max(2) < 12).sum())
                               for n, c in SIBLING_COLOURS.items()}
    # greyscale value separation of the big decorative shapes (WCAG luminance
    # ratio == greyscale value contrast); report only, these carry no text
    field = (250, 250, 249)
    r["value_contrast"] = {
        "panel vs field": round(contrast_pair(T["panel_bot"], field), 2),
        "ribbon vs field": round(contrast_pair(T["ribbon"], field), 2),
        "ribbon vs panel": round(contrast_pair(T["ribbon"], T["panel_top"]), 2),
        "ribbon_light vs panel": round(contrast_pair(T["ribbon_light"], T["panel_top"]), 2),
    }
    return r


def spell_check():
    words = " ".join(TITLE + [SUBTITLE, AUTHOR, SPINE_TITLE, BACK_KICK] + BACK_HEAD
                     + [BACK_BODY, BACK_INSIDE_HEAD] + BACK_INSIDE + [BACK_AUDIENCE, BACK_AUTHOR, BACK_DISCLAIMER])
    out = subprocess.run(["aspell", "list", "--lang=en_US"], input=words, capture_output=True, text=True).stdout
    return sorted(set(out.split()))


def copy_strings():
    """Every cover copy string (source constants, which are what get rendered),
    plus the badge and the active palette's name, so a placeholder badge or
    palette fails the audit too."""
    return (list(TITLE) + [SUBTITLE, AUTHOR, SPINE_TITLE, TRADEMARK, BACK_KICK]
            + list(BACK_HEAD) + [BACK_BODY, BACK_INSIDE_HEAD] + list(BACK_INSIDE)
            + [BACK_AUDIENCE, BACK_AUTHOR, BACK_DISCLAIMER] + list(BADGE) + [T["name"]])


def placeholder_hits(strings=None):
    """Copy strings still containing PLACEHOLDER (case-insensitive)."""
    return [s for s in (copy_strings() if strings is None else strings)
            if "placeholder" in s.lower()]


def interior_pages(pdf=None):
    """Page count of the built interior PDF per pdfinfo, or None if absent."""
    import re
    pdf = pdf or OUT / f"{SLUG}-KDP.pdf"
    if not Path(pdf).is_file():
        return None
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", out).group(1))


def pagecount_mismatch(page_count, pdf=None):
    """None if PAGE_COUNT matches the interior PDF; else a reason string."""
    actual = interior_pages(pdf)
    if actual is None:
        return f"interior PDF not found; cannot confirm PAGE_COUNT={page_count}"
    if actual != page_count:
        return f"PAGE_COUNT={page_count} but pdfinfo reports {actual} pages"
    return None


def thumbs(ebook_img, palette):
    for th, name in ((300, f"cover-geo-thumbs-{palette}.png"), (150, f"cover-geo-thumbs-150px-{palette}.png")):
        w = round(ebook_img.width * th / ebook_img.height)
        sheet = Image.new("RGB", (w + 24, th + 24), (255, 255, 255))
        sheet.paste(ebook_img.resize((w, th), Image.LANCZOS), (12, 12))
        sheet.save(OUT / name)
        print(f"  -> {OUT / name}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=PAGE_COUNT)
    ap.add_argument("--palette", choices=sorted(PALETTES), default=DEFAULT_PALETTE)
    ap.add_argument("--skip-pagecount-check", action="store_true",
                    help="SCAFFOLDING BUILDS ONLY: skip the PAGE_COUNT vs interior-PDF check. "
                         "The final build (Task 23) must NOT use this.")
    a = ap.parse_args()
    if a.skip_pagecount_check:
        print("!" * 70)
        print("!! WARNING: --skip-pagecount-check is ON. PAGE_COUNT is NOT verified")
        print("!! against the interior PDF. Scaffolding builds only; never ship this.")
        print("!" * 70)
    n_main, n_disc = back_word_count()
    use_palette(a.palette)
    print(f"{T['name']} ({a.palette}), {a.pages}pp; back copy {n_main} words (+{n_disc}-word disclaimer)")
    info = build_wrap(a.pages, f"{SLUG}-Cover-Wrap-{a.palette}")
    ebook = build_ebook(f"{SLUG}-Cover-eBook-{a.palette}")
    thumbs(ebook[0], a.palette)
    res = audit(info, ebook)
    res["spelling_unknown"] = spell_check()
    (OUT / f"cover-audit-{a.palette}.json").write_text(json.dumps(res, indent=1, default=str))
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
    if any(res["sibling_palette_px"].values()): fails.append("sibling colors")
    if not res["trademark_verbatim"]: fails.append("trademark")
    if set(res["spelling_unknown"]) - SPELL_OK: fails.append("spelling")
    hits = placeholder_hits()
    if hits:
        print(f"  PLACEHOLDER copy still present ({len(hits)} string(s)): {hits[0][:60]!r}...")
        fails.append("placeholder copy")
    if not a.skip_pagecount_check:
        why = pagecount_mismatch(PAGE_COUNT)
        if why:
            print("  pagecount:", why)
            fails.append("page count")
    print("AUDIT:", "ALL PASS" if not fails else "FAIL -> " + ", ".join(fails))
    if fails:
        raise SystemExit(1)
