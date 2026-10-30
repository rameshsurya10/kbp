#!/usr/bin/env python3
"""
"Red curve" cover style for the SIE Exam Study Guide 2027 (SIE Book 1).
CLONED 2026-10-13 from the Phlebotomy Book 1 cover_redcurve.py (SIE plan
Task 1), kept as the starting point for Task 23 concept D: the red-curve style
in a navy/emerald finance palette. Every shape, texture and line of type is
drawn here in code; the only raster art is one licensed photo (PHOTO).

Task 23 Step 1 (2026-10-22) set concept D: cream paper, a deep NAVY field
with an EMERALD accent ribbon along its lower edge and a gold hairline on its
upper edge, a navy-duotone skyscraper photo (cover/front-art-D-SOURCE.txt),
a Playfair title, and a muted-gold laurel seal reading 750 PRACTICE QUESTIONS
(a true count). No crimson anywhere (Phlebotomy is cream + crimson). The back
copy is still the compose_cover PLACEHOLDER copy (final wrap = Step 4).

  FRONT  paper field; a colored field whose top-left corner curves away into
         the paper, with a thin paper sliver down the upper right and a paper
         wave across the lower third; the photo sits inside the colored field
         as a duotone; large light serif title over it; a laurel seal (a true
         count of the built book) in the paper corner; subtitle and author in
         dark serif on the lower wave.
  BACK   paper top half (kicker, two-line serif title, by-line, description);
         colored curved lower half (headline, bullets, printed-book line,
         verbatim disclaimer). Bottom-right corner left flat for KDP's barcode
         (no box drawn).
  SPINE  dark field, serif title + author.

DEPENDENCIES: cover_concepts.py (photo_fill, sibling_guard_all, FRONT_STRINGS)
and cover_waves.py (Canvas), brought in at Task 23.

    python3 cover_concepts.py --concept d   # front concept + audit (Step 1)
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom as nd_zoom

import compose_cover as cc
import compose_cover_v2 as v2
import cover_concepts as ccp
import cover_waves as cw_mod
from compose_cover import (BACK_AUDIENCE, BACK_BODY, BACK_DISCLAIMER, BACK_HEAD, BACK_INSIDE,
                           BACK_INSIDE_HEAD, BACK_KICK, BARCODE_INSET_IN, BARCODE_ZONE_IN, BLEED,
                           COVER, DPI, MARGIN_IN, SPINE_FOLD_CLEAR_IN, SUB1, SUB2, TH, TITLE, TW,
                           Layer, font)
from compose_cover_v2 import circle_pts, fit, poly_alpha, put, smooth

# The style reference the user sent for Phlebotomy (displayed beside, never drawn from)
REFERENCE = COVER.parent.parent.parent / "Phlebotomy" / "Book-01-NHA-CPT" / "cover" / "reference" / "user-style-ref-envato-redcurve.png"
PHOTO = COVER / "front-art-D.jpg"     # Pexels 30640729, see front-art-D-SOURCE.txt

# ---- palette: navy field + emerald accent + muted gold (finance), no crimson.
# Every value keeps clear of the sibling accents in compose_cover.SIBLING_COLOURS.
PALETTE_NAME = "D. Navy/emerald/gold finance palette on cream paper"
PAPER_C, PAPER_E = (249, 245, 236), (237, 231, 217)
FIELD_T, FIELD_B = (24, 46, 88), (10, 24, 52)
DUO = [(0.00, (4, 10, 24)), (0.42, (16, 36, 74)), (0.75, (44, 82, 130)), (1.00, (146, 172, 204))]   # photo tone ramp
INK = (20, 30, 48)                    # dark navy serif on paper
ACCENT_INK = (0, 100, 72)             # emerald serif on paper (>= 4.5:1)
EMERALD, EMERALD_LT = (0, 128, 92), (96, 206, 160)
GOLD = (176, 140, 66)                 # muted gold laurel / hairlines (not near HESI/PSI gold)
CREAM = (250, 244, 232)               # light type on navy
CREAM_SOFT = (214, 222, 234)
SPINE_T, SPINE_B = (16, 32, 64), (8, 18, 40)
FOLD_PX = 20                          # spine color carried onto front/back (KDP drift 0.0625in = 19px)

# ---- shapes: (v, u) for x = F(y) edges, (u, v) for y = G(x) edges ----------
F_TOPLEFT = [(-0.06, 0.62), (0.04, 0.55), (0.12, 0.45), (0.20, 0.32), (0.27, 0.17), (0.33, 0.02), (0.40, -0.14)]
F_RIGHT = [(-0.06, 0.875), (0.08, 0.905), (0.20, 0.945), (0.32, 0.995), (0.42, 1.060)]
G_WAVE = [(-0.06, 0.700), (0.15, 0.712), (0.35, 0.745), (0.55, 0.805), (0.72, 0.880), (0.86, 0.965), (0.97, 1.060)]
G_BACK = [(-0.06, 0.425), (0.25, 0.445), (0.55, 0.420), (0.80, 0.380), (1.06, 0.350)]


def pf(size, weight="Regular"):
    return v2.vfont("PlayfairDisplay.ttf", size, weight)


def paper(C, seed):
    """Ivory with a soft radial falloff, low-frequency mottling and fine grain."""
    C.background(PAPER_C, PAPER_E, cx=0.35, cy=0.30)
    h, w = C.img.shape[:2]
    rng = np.random.default_rng(seed)
    small = gaussian_filter(rng.standard_normal((h // 24 + 2, w // 24 + 2)), 3.0)
    small /= small.std() + 1e-6
    blot = nd_zoom(small, (h / small.shape[0], w / small.shape[1]), order=1)[:h, :w]
    grain = gaussian_filter(rng.standard_normal((h, w)), 0.9)
    grain /= grain.std() + 1e-6
    C.img += (blot * 1.8 + grain * 1.8)[..., None] * np.array([1.0, 0.97, 0.92])
    C.cover[:] = 0


def field(C, seed):
    """Crimson field color (vertical grade, faint grain) as a float image."""
    vv = np.clip(C.v, 0, 1)[..., None]
    col = np.array(FIELD_T, np.float32) * (1 - vv) + np.array(FIELD_B, np.float32) * vv
    col = col + 0 * C.xs[..., None]
    g = gaussian_filter(np.random.default_rng(seed).standard_normal(C.img.shape[:2]), 0.9)
    return col + (g / (g.std() + 1e-6) * 1.6)[..., None]


def duotone(img, ramp=DUO):
    a = np.asarray(img.convert("L"), np.float32) / 255
    a = np.clip((a - 0.10) / 0.82, 0, 1) ** 1.15
    out = np.zeros(a.shape + (3,), np.float32)
    for (t0, c0), (t1, c1) in zip(ramp[:-1], ramp[1:]):
        m = (a >= t0) & (a <= t1)
        t = ((a - t0) / (t1 - t0))[..., None]
        out = np.where(m[..., None], np.array(c0, np.float32) * (1 - t) + np.array(c1, np.float32) * t, out)
    return out


def edge_shadow(C, s, inside_col, strength=0.22, width=26):
    """Soft shadow the navy field casts onto the paper just outside an edge
    (s > 0 on the paper side)."""
    k = C.k
    a = strength * np.exp(-np.maximum(s, 0) / (width * k)) * (s > 0)
    C.img += (np.array(inside_col, np.float32) - C.img) * a[..., None] * 0.35


def laurel(bg, cx, cy, R, k, col):
    """Two code-drawn laurel branches on a circle of radius R, joined at the
    bottom and open at the top (y grows downward: phi = 90 deg is the bottom)."""
    d = ImageDraw.Draw(bg)
    for phis in (np.radians(np.linspace(102, 222, 14)), np.radians(np.linspace(78, -42, 14))):
        stem = [(cx + R * np.cos(p_), cy + R * np.sin(p_)) for p_ in phis]
        d.line(stem, fill=col, width=max(2, int(5 * k)), joint="curve")
        n = len(stem)
        for i in range(1, n):
            p0, p1 = np.array(stem[i - 1]), np.array(stem[i])
            tang = (p1 - p0) / (np.linalg.norm(p1 - p0) + 1e-6)
            nrm = np.array([-tang[1], tang[0]])
            ln_, wd_ = R * 0.20 * (1 - 0.40 * i / n), R * 0.075 * (1 - 0.35 * i / n)
            for sgn in (-1, 1):
                axis = tang * 0.75 + nrm * sgn * 0.66
                axis /= np.linalg.norm(axis)
                perp = np.array([-axis[1], axis[0]])
                c0 = p1 + axis * ln_ * 0.52
                q = np.linspace(0, 2 * np.pi, 36)
                leaf = [tuple(c0 + axis * np.cos(t) * ln_ / 2 + perp * np.sin(t) * wd_ / 2 * (1 - 0.35 * np.cos(t)))
                        for t in q]
                put(bg, poly_alpha(bg.size, [leaf]), col)
        tip = np.array(stem[-1])
        tang = tip - np.array(stem[-2])
        tang /= np.linalg.norm(tang)
        perp = np.array([-tang[1], tang[0]])
        c0 = tip + tang * R * 0.09
        put(bg, poly_alpha(bg.size, [[tuple(c0 + tang * np.cos(t) * R * 0.10 + perp * np.sin(t) * R * 0.04)
                                       for t in np.linspace(0, 2 * np.pi, 36)]]), col)


def text_zone_guard(L, paper_a, where, pad):
    """Every text box (+pad) must sit wholly on paper or wholly on the navy field."""
    for lab, (x0, y0, x1, y1), _ in L.items:
        reg = paper_a[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
        if reg.size and reg.max() > 0.02 and reg.min() < 0.98:
            raise SystemExit(f"{where}: text '{lab}' straddles the paper/navy edge")


# =========================================================================
# FRONT
# =========================================================================
def front_redcurve(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    C = cw_mod.Canvas(cw, ch, tw, th, 0, y0)
    paper(C, 11)
    s_tl = C.edge_sd(F_TOPLEFT, +1)                 # + on the paper (left of edge)
    s_r = C.edge_sd(F_RIGHT, -1)                    # + on the paper (right of edge)
    s_w = v2.hcurve_sd(C, G_WAVE)                   # + on the paper (below)
    s_paper = np.maximum(np.maximum(s_tl, s_r), s_w)
    for s_ in (s_tl, s_r, s_w):
        edge_shadow(C, s_, (20, 30, 50))
    red_a = np.clip(0.5 - s_paper, 0, 1)            # navy-field alpha
    base = field(C, 12)
    pic = ccp.photo_fill(PHOTO, cw, ch, 0.50, 0.45, zoom=1.0)
    duo = duotone(pic)
    fld = base * 0.10 + duo * 0.90
    # darken toward the lower left, where the title sits
    u = (C.xs - C.x0) / tw
    dark = 1 - 0.55 * smooth((C.v - 0.24) / 0.20) * (1 - 0.40 * smooth((u - 0.65) / 0.35))
    fld *= dark[..., None]
    C.img = C.img * (1 - red_a[..., None]) + fld * red_a[..., None]
    # emerald accent ribbon just inside the lower wave edge, gold hairline on the top-left edge
    rib = np.clip(np.minimum(-s_w - 14 * k, 40 * k + s_w) + 0.5, 0, 1) * (s_tl < -1) * (s_r < -1)
    shade = 0.5 + 0.5 * np.sin((C.xs - C.x0) / (420 * k) + 0.6)
    rcol = (np.array(EMERALD, np.float32) * (1 - shade[..., None] * 0.6)
            + np.array(EMERALD_LT, np.float32) * shade[..., None] * 0.6)
    C.img += (rcol - C.img) * rib[..., None]
    hair = np.clip(3.5 * k - np.abs(s_tl + 12 * k) + 0.5, 0, 1) * (s_w < -1)
    C.img += (np.array(GOLD, np.float32) - C.img) * hair[..., None]
    paper_a = 1 - red_a
    bg = C.rgba()
    L = Layer((cw, ch))

    # ---- title on navy, left aligned: SIE / EXAM STUDY GUIDE / 2027
    f1 = fit(L, TITLE_W1, lambda s: pf(s, "SemiBold"), colw * 0.66, ls=int(12 * k))
    f1 = pf(min(f1.size, int(0.25 * th)), "SemiBold")
    f2 = fit(L, BAND_D, lambda s: pf(s, "Regular"), colw * 0.93, ls=int(14 * k))
    f3 = pf(int(f2.size * 1.25), "SemiBold")
    h1 = L.height(TITLE_W1, f1)
    yt = y0 + round(0.335 * th)
    xt = m - int(10 * k)
    _, y = L.text(xt, yt, TITLE_W1, f1, WHITE_T, ls=int(12 * k), label="title:1")
    y += int(0.16 * h1)
    _, y = L.text(m, y, BAND_D, f2, CREAM, ls=int(14 * k), label="title:2")
    y += int(0.22 * L.height(BAND_D, f2))
    L.text(m, y, YEAR, f3, EMERALD_LT, ls=int(10 * k), label="title:3")

    # ---- laurel seal in the paper corner
    R = 0.112 * tw
    bcx, bcy = m + R * 1.10, y0 + round(0.42 * DPI * k) + R * 1.10
    laurel(bg, bcx, bcy, R, k, GOLD)
    fb = fit(L, BADGE_NUM, lambda s: pf(s, "Bold"), R * 0.98)
    fs = fit(L, "QUESTIONS", lambda s: font("Montserrat-Bold.ttf", s), R * 0.92, ls=int(5 * k))
    gap = int(0.07 * R)
    hb, hs = L.height(BADGE_NUM, fb), L.height("Q", fs)
    yy = bcy - (hb + 2 * hs + 2 * gap) / 2 - int(0.04 * R)
    _, yy = L.ctext(bcx, yy, BADGE_NUM, fb, INK, label="badge:number")
    for s_ in ("PRACTICE", "QUESTIONS"):
        _, yy = L.ctext(bcx, yy + gap, s_, fs, ACCENT_INK, ls=int(5 * k), label="badge:" + s_.lower())

    # ---- lower paper wave: subtitle (dark serif) and author, bottom-up
    fa = pf(60 * k, "SemiBold")
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.text(m, ay, AUTHOR_SC, fa, INK, ls=int(14 * k), label="author")
    rule_y = ay - int(46 * k)
    ImageDraw.Draw(bg).rectangle([m, rule_y, m + int(150 * k), rule_y + max(2, int(5 * k))], fill=GOLD)
    fsub1 = pf(60 * k, "Bold")
    fsub2 = pf(58 * k, "Medium")
    lh = int(L.height("Ag", fsub1) + 18 * k)
    lines = [(ln, fsub1, ACCENT_INK, "1") for ln in SUB1_W] + [(ln, fsub2, INK, "2") for ln in SUB2_W]
    sy = rule_y - int(56 * k) - len(lines) * lh
    for ln, f_, c_, n_ in lines:
        L.text(m, sy, ln, f_, c_, label="subtitle:" + n_)
        sy += lh

    text_zone_guard(L, paper_a, "front", int(20 * k))
    disc = np.asarray(poly_alpha(bg.size, [circle_pts(bcx, bcy, R * 1.24)])) > 0
    if (red_a[disc] > 0.02).any():
        raise SystemExit("front: laurel seal touches the navy field")
    a_ = np.asarray(bg.convert("RGB"), np.float32)
    L.sibling_nudged = ccp.sibling_guard_all(a_, red_a > 0.5)
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")
    L.art = (Image.fromarray(((red_a > 0.5) * 255).astype(np.uint8), "L"), (0, 0))
    L.artmask = red_a > 0.5
    if bleed:
        v2.fold_band(bg, S, 0, FOLD_PX)
    return bg, L


TITLE_W1 = ccp.EXAM                           # "SIE"
BAND_D = ccp.BAND                             # "EXAM STUDY GUIDE"
YEAR = ccp.YEAR                               # "2027"
WHITE_T = (252, 249, 242)
BADGE_NUM = cc.BADGE[0]                       # "750": a true count (600 chapter + 2 x 75)
AUTHOR_SC = cc.AUTHOR                         # "ELLIOT MAYFIELD"
SUB1_W = ["750 Practice Questions,", "2 Full-Length Practice Exams and"]
SUB2_W = ["Plain-English Review for the", "Securities Industry Essentials Exam"]
assert " ".join(SUB1_W) == SUB1 and " ".join(SUB2_W) == SUB2
BACK_TITLE = ("SIE ", "EXAM", "STUDY GUIDE 2027")
BYLINE = "by Elliot Mayfield"


# =========================================================================
# BACK (signature of compose_cover_v2.back_v2)
# =========================================================================
def back_redcurve(S, pw, ph, extra=0):
    C = cw_mod.Canvas(pw, ph, TW, TH, pw - TW, BLEED)
    paper(C, 21)
    s = -v2.hcurve_sd(C, G_BACK)                     # + on the paper (above the curve)
    edge_shadow(C, s, (20, 30, 50))
    red_a = np.clip(0.5 - s, 0, 1)
    C.img = C.img * (1 - red_a[..., None]) + field(C, 22) * red_a[..., None]
    bg = C.rgba()
    L = Layer((pw, ph))
    m = round(MARGIN_IN * DPI)
    xl, xr = pw - TW + m, pw - m
    colw = xr - xl
    cx = (xl + xr) / 2
    e2 = extra // 2
    # ---- paper half
    y = BLEED + int(0.62 * DPI)
    _, y = L.ctext(cx, y, BACK_KICK, font("Montserrat-SemiBold.ttf", 36), ACCENT_INK, ls=6, label="kicker")
    y += 70 + e2
    ft = fit(L, "SIE EXAM", lambda s_: pf(s_, "SemiBold"), colw * 0.86, hi=240)
    w1, w2 = L.width(BACK_TITLE[0], ft), L.width(BACK_TITLE[1], ft)
    x0 = cx - (w1 + w2) / 2
    L.text(x0, y, BACK_TITLE[0].strip(), ft, INK, label="title:1")
    _, y = L.text(x0 + w1, y, BACK_TITLE[1], ft, ACCENT_INK, label="title:2")
    y += 40
    f3 = fit(L, BACK_TITLE[2], lambda s_: pf(s_, "Regular"), colw * 0.62, ls=16, hi=200)
    _, y = L.ctext(cx, y, BACK_TITLE[2], f3, INK, ls=16, label="title:3")
    y += 56
    _, y = L.ctext(cx, y, BYLINE, pf(58, "Regular"), INK, label="byline")
    y += 60 + e2
    d = ImageDraw.Draw(bg)
    d.rectangle([cx - 90, y, cx + 90, y + 5], fill=ACCENT_INK)
    put(bg, poly_alpha(bg.size, [[(cx, y - 14), (cx + 16, y + 2), (cx, y + 18), (cx - 16, y + 2)]]), ACCENT_INK)
    y += 70 + e2
    fb = pf(52, "Regular")
    for ln in v2.balanced_wrap(L, BACK_BODY, fb, colw) if len(L.wrap(BACK_BODY, fb, colw)) == 2 else L.wrap(BACK_BODY, fb, colw):
        L.text(xl, y, ln, fb, INK, label="body")
        y += 80
    paper_bottom = y
    # ---- navy half (starts below the curve's lowest point over the column)
    ys_curve = [BLEED + float(np.interp((x - (pw - TW)) / TW, *np.array(G_BACK).T)) * TH
                for x in np.linspace(xl, xr, 30)]
    y = int(max(ys_curve)) + 120 + e2
    if paper_bottom > min(ys_curve) - 60:
        raise SystemExit(f"back: description runs into the navy curve ({paper_bottom} > {min(ys_curve) - 60:.0f})")
    fh = fit(L, BACK_HEAD[1], lambda s_: pf(s_, "Bold"), colw * 0.62, hi=150)
    _, y = L.text(xl, y, BACK_HEAD[0], fh, CREAM, label="head:1")
    y += 22
    _, y = L.text(xl, y, BACK_HEAD[1], fh, CREAM, label="head:2")
    y += 70 + e2
    _, y = L.text(xl, y, BACK_INSIDE_HEAD, font("Montserrat-Bold.ttf", 46), CREAM_SOFT, ls=8, label="inside")
    y += 54
    fi = pf(46, "Medium")
    for item in BACK_INSIDE:
        put(bg, poly_alpha(bg.size, [[(xl + 12, y + 14), (xl + 26, y + 28), (xl + 12, y + 42), (xl - 2, y + 28)]]), CREAM)
        for ln in v2.balanced_wrap(L, item, fi, colw - 70):
            L.text(xl + 64, y, ln, fi, CREAM, label="bullet")
            y += 66
        y += 18 + e2 // 2
    y += 30 + e2
    fa = pf(46, "SemiBold")
    for ln in L.wrap(BACK_AUDIENCE, fa, colw):
        L.text(xl, y, ln, fa, CREAM, label="audience")
        y += 68
    # disclaimer bottom-left, clear of the barcode corner
    bz_w = round(BARCODE_ZONE_IN[0] * DPI) + round(BARCODE_INSET_IN * DPI)
    f_d = font("Montserrat-Medium.ttf", 32)
    dis_w = (pw - bz_w - 60) - xl
    dl = L.wrap(BACK_DISCLAIMER, f_d, dis_w)
    dy = BLEED + TH - m - len(dl) * 48 + 12
    bz_top = ph - BLEED - round(BARCODE_INSET_IN * DPI) - round(BARCODE_ZONE_IN[1] * DPI)
    limit = min(dy - 50, bz_top) - 40
    if y > limit:
        raise SystemExit(f"back copy overflows (y={y}, limit={limit})")
    L.slack = limit - y
    d.line([(xl, dy - 40), (xl + dis_w, dy - 40)], fill=(120, 150, 190), width=2)
    for ln in dl:
        L.text(xl, dy, ln, f_d, CREAM_SOFT, label="disclaimer")
        dy += 48
    text_zone_guard(L, 1 - red_a, "back", 20)
    a_ = np.asarray(bg.convert("RGB"), np.float32)
    ccp.sibling_guard_all(a_)
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")
    return bg, L


def spine_serif(sw, ph, pages):
    """cc.spine with Playfair: title (SemiBold, cream) + author (spaced, rose).
    Spine-end clearance is verified on rendered pixels by verify_wrap."""
    bg = Image.new("RGBA", (sw, ph), SPINE_T + (255,))
    L = Layer((sw, ph))
    clear = round(SPINE_FOLD_CLEAR_IN * DPI)
    avail = sw - 2 * clear
    max_len = ph - 2 * BLEED - 2 * round(0.75 * DPI)
    t_col, a_col = cc.T["spine_title"], cc.T["spine_author"]
    title = cc.SPINE_TITLE
    ft = L.fit(title, "PlayfairDisplay.ttf", max_len * 0.64)
    ft = pf(ft.size, "SemiBold")
    while L.height("SIEXPY", ft) > avail * 0.66 or L.width(title, ft) > max_len * 0.64:
        ft = pf(ft.size - 2, "SemiBold")
    fa = pf(int(ft.size * 0.78), "Medium")
    tl, th1 = L.width(title, ft), L.height("SIEXPY", ft)
    al = L.width(cc.AUTHOR, fa, 10)
    gap = int(0.9 * DPI)
    total = tl + gap + al
    if total > max_len:
        raise SystemExit("spine text too long")
    hh = th1 + 24
    strip = Layer((int(total) + 20, hh))
    bb = strip.d.textbbox((0, 0), "SIEXPY", font=ft)
    strip.d.text((10, 12 - bb[1]), title, font=ft, fill=t_col)
    ba = strip.d.textbbox((0, 0), "ELLIOT", font=fa)
    ya = 12 + (th1 - (ba[3] - ba[1])) / 2 - ba[1]
    x = 10 + tl + gap
    for ch_ in cc.AUTHOR:
        strip.d.text((x, ya), ch_, font=fa, fill=a_col)
        x += strip.d.textlength(ch_, font=fa) + 10
    rot = strip.im.rotate(-90, expand=True)
    rx, ry = (sw - rot.width) // 2, (ph - rot.height) // 2
    L.im.alpha_composite(rot, (rx, ry))
    L.spine_cols = (t_col, a_col)
    return bg, L, f"spine title {ft.size}px Playfair in {sw}px spine"


# =========================================================================
# Style registration + build
# =========================================================================
STYLE = dict(key="D", name="D. Cream paper, sweeping navy field with emerald ribbon, navy-duotone skyline, serif title, gold laurel seal",
             front=front_redcurve, back_fn=back_redcurve, sp_top=SPINE_T, sp_bot=SPINE_B,
             acc=CREAM, body=CREAM, disc=CREAM_SOFT, rule=(120, 150, 190),
             spine_title=(246, 240, 228), spine_author=EMERALD_LT, credit=None,
             strings=ccp.FRONT_STRINGS + [BYLINE, " ".join(BACK_TITLE), BADGE_NUM, PALETTE_NAME])
_orig_back, _orig_spine = v2.back_v2, cc.spine


def _back_dispatch(S, pw, ph, extra=0):
    return S["back_fn"](S, pw, ph, extra) if "back_fn" in S else _orig_back(S, pw, ph, extra)


def _spine_dispatch(sw, ph, pages):
    return spine_serif(sw, ph, pages) if cc.T.get("key") == "D" else _orig_spine(sw, ph, pages)


v2.back_v2 = _back_dispatch
cc.spine = _spine_dispatch
v2.STYLES["redcurve"] = STYLE
ccp.STYLES["redcurve"] = STYLE


def compare_reference():
    """New front beside the reference's flat front, same height, + 150 px thumbs.
    The reference is only displayed here (the user's comparison), never drawn from."""
    H, pad = 900, 30
    ref = Image.open(REFERENCE).convert("RGB")
    ref_front = ref.crop((24, 1758, 568, 2577))              # the flat front panel of the preview
    wrap = Image.open(cc.OUT / f"{cc.SLUG}-Cover-Wrap.png").convert("RGB")
    front = wrap.crop((wrap.width - TW - BLEED, BLEED, wrap.width - BLEED, BLEED + TH))
    eb = Image.open(cc.OUT / f"{cc.SLUG}-Cover-eBook.jpg").convert("RGB")
    sc = lambda im, h: im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    items = [("Style reference (Envato preview, not used on the cover)", sc(ref_front, H)),
             ("New paperback front", sc(front, H)), ("New eBook cover", sc(eb, H))]
    thumbs = [("paperback 150 px", front.resize((150, round(150 * TH / TW)), Image.LANCZOS)),
              ("eBook 150 px", eb.resize((150, 240), Image.LANCZOS))]
    W = pad + sum(i.width + pad for _, i in items) + sum(170 + pad for _ in thumbs)
    sheet = Image.new("RGB", (W, H + 2 * pad + 50), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 18)
    x = pad
    for lab, im in items + thumbs:
        sheet.paste(im, (x, pad))
        d.rectangle([x - 1, pad - 1, x + im.width, pad + im.height], outline=(205, 205, 205))
        d.text((x, pad + im.height + 12), lab, font=f, fill=(40, 40, 44))
        x += max(im.width, 170) + pad
    p = COVER / "concepts" / "redcurve-vs-reference.png"
    sheet.save(p)
    print("  ->", p)


if __name__ == "__main__":
    # Step 1 renders concept D through cover_concepts.py (front, audit, compare
    # sheets). The final wrap (Step 4) is built only after the user's pick.
    raise SystemExit("Run: python3 cover_concepts.py --concept d")
