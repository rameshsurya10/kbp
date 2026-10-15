#!/usr/bin/env python3
"""
Task 16 Step 1: three front-cover CONCEPTS for the NHA Phlebotomy Exam Study
Guide (the user picks one; the final wrap is built later, Step 4).

    C1  crimson/burgundy + teal, photo hero (spec P1): huge two-line title on
        crimson, teal EXAM STUDY GUIDE band, white/teal starburst, photo of
        gloved hands with a tube and a rack of colored caps, charcoal
        subtitle band.                       photo: cover/front-art-C1-SOURCE.txt
    C2  plum/mint, photo hero: tourniquet-and-draw photo across the top, an
        angled plum block below with the title, mint band and mint rosette.
                                             photo: cover/front-art-C2-SOURCE.txt
    C3  deep jade-teal/coral premium, code-drawn (cover_waves technique):
        ivory field, title set left, satin wave layers rising to the right with
        a metallic coral ribbon, ivory/coral seal. No photo.

Cover text is ONLY: the title (compose_cover.TITLE == KDP title), the subtitle
(compose_cover.SUB1/SUB2 == KDP subtitle), the true-count badge
"650 PRACTICE QUESTIONS" and the author. No "NHA(R)", no "CPT(R)".

Each front function has the compose_cover_v2 signature front(S, tw, th, bleed)
-> (bg RGBA, Layer), so the chosen concept plugs straight into
compose_cover_v2.build_wrap in Step 4 (STYLES are registered below).

    python3 cover_concepts.py                 # all 3: fronts, 150 px thumbs, audits, compare sheets
    python3 cover_concepts.py --concept c2    # one
    python3 cover_concepts.py --wrap-audit    # also run compose_cover_v2's full wrap audit
                                              # (back copy is still PLACEHOLDER -> FAILs by design)
"""
import argparse
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw

import compose_cover as cc
import compose_cover_v2 as v2
import cover_waves as cw_mod
from compose_cover import (BLEED, COVER, DPI, EBOOK_PX, MARGIN_IN, ROOT, SUB1, SUB2, TEAS_COLOURS,
                           TH, TITLE, TW, Layer, contrast_report, font, placeholder_hits)
from compose_cover_v2 import (WHITE, circle_pts, fit, fold_band, poly_alpha, put, shadow, smooth,
                              star_pts, vgrad)

CONCEPTS = COVER / "concepts"
SIB_HESI = ROOT.parent.parent / "HESI" / "Book-01-HESI-A2" / "output" / "HESIA2-Cover-eBook-P.jpg"
SIB_TEAS = ROOT.parent.parent / "TEAS" / "Book-01-TEAS7" / "output" / "TEAS7-Cover-eBook-final.jpg"

TITLE_W1, TITLE_W2 = TITLE[0].split()          # "NHA", "PHLEBOTOMY"
BAND = TITLE[1]                                 # "EXAM STUDY GUIDE"
BADGE = ("650", "PRACTICE", "QUESTIONS")        # true count: 450 chapter items + 2 x 100-item exams
SUB1_LINES = ["Full-Color Review for the Certified", "Phlebotomy Technician (CPT) Exam,"]
SUB2_LINES = ["with 650 Practice Questions and", "2 Full-Length Practice Exams"]
assert " ".join(SUB1_LINES) == SUB1 and " ".join(SUB2_LINES) == SUB2
FRONT_STRINGS = [TITLE[0], BAND, " ".join(BADGE), SUB1, SUB2, cc.AUTHOR]

TEXT_EDGE_IN = cc.TEXT_EDGE_CLEAR_IN            # 0.375 in from every trimmed edge
FOLD_IN = cc.FOLD_TEXT_CLEAR_IN                 # 0.25 in from the spine fold (paperback)
ART_PAD = 24
# Print-only spine-color strip on the front's fold edge. KDP fold drift is up to
# 0.0625 in (19 px); the wrap audit checks exactly that window, so 20 px is
# enough and stays nearly invisible (v2's 0.15 in strip cut through the photos).
FOLD_BAND_PX = 20                                    # px (wrap scale) of clear field around text


def k_of(tw):
    return tw / TW


def photo_fill(path, w, h, fx, fy, zoom=1.0):
    """Crop the source to the w:h aspect around focus (fx, fy) (fractions of
    the source), zoom >= 1 tightens the crop; never upsamples."""
    src = v2.load_rgb(path)
    sw_, sh_ = src.size
    a = w / h
    cw_ = sw_ / zoom
    ch_ = cw_ / a
    if ch_ > sh_:
        ch_, cw_ = sh_, sh_ * a
    x0 = min(max(0, fx * sw_ - cw_ / 2), sw_ - cw_)
    y0 = min(max(0, fy * sh_ - ch_ / 2), sh_ - ch_)
    assert w / cw_ <= 1.0 + 1e-6, f"{path.name} would be upsampled ({w / cw_:.2f}x)"
    return src.crop((round(x0), round(y0), round(x0 + cw_), round(y0 + ch_))).resize((w, h), Image.LANCZOS)


def ring(bg, cx, cy, r_out, width, fill):
    o = poly_alpha(bg.size, [circle_pts(cx, cy, r_out)])
    i = poly_alpha(bg.size, [circle_pts(cx, cy, r_out - width)])
    put(bg, Image.fromarray(np.clip(np.asarray(o, np.int16) - np.asarray(i, np.int16), 0, 255).astype(np.uint8)), fill)


def badge_text(L, cx, cy, rd, ink, ls_k):
    """650 / PRACTICE / QUESTIONS centered in a disc of radius rd."""
    fb = fit(L, BADGE[0], lambda s: font("Montserrat-Black.ttf", s), rd * 1.05)
    fs = fit(L, BADGE[2], lambda s: font("Montserrat-Black.ttf", s), rd * 1.12, ls=int(4 * ls_k))
    gap = int(0.06 * rd)
    hb, hs = L.height(BADGE[0], fb), L.height("Q", fs)
    y = cy - (hb + 2 * hs + 2 * gap) / 2
    _, y = L.ctext(cx, y, BADGE[0], fb, ink, label="badge:number")
    for s in BADGE[1:]:
        _, y = L.ctext(cx, y + gap, s, fs, ink, ls=int(4 * ls_k), label="badge:" + s.lower())
    for lab, (x0, y0, x1, y1), _ in L.items:
        if lab.startswith("badge:"):
            far = max(np.hypot(x - cx, yy - cy) for x in (x0, x1) for yy in (y0, y1))
            assert far < rd * 0.93, f"{lab} touches the badge edge ({far / rd:.2f})"


def teas_guard_all(img, art=None):
    """Nudge any design pixel within 13 of ANY TEAS color 16 levels greener
    (only anti-aliased blends and shading land there). Returns the count."""
    n = 0
    for c in TEAS_COLOURS.values():
        near = np.abs(img - np.array(c, np.float32)).max(2) < 13
        if art is not None:
            near &= ~art
        img[near, 1] = np.minimum(255, img[near, 1] + 16)
        n += int(near.sum())
    return n


def radial(size, cx, cy, r, c0, c1):
    w, h = size
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    t = smooth(np.hypot(xs - cx, ys - cy) / r)[..., None]
    a = np.array(c0, np.float32) * (1 - t) + np.array(c1, np.float32) * t
    return Image.fromarray(np.dstack([a, np.full((h, w), 255, np.float32)]).astype(np.uint8), "RGBA")


def lines_block(L, x, y, lines, f, col, lh, label, center=None):
    for ln in lines:
        if center is None:
            L.text(x, y, ln, f, col, label=label)
        else:
            L.ctext(center, y, ln, f, col, label=label)
        y += lh
    return y


# =========================================================================
# C1. Crimson/burgundy + teal photo hero (spec P1)
# =========================================================================
C1_CRIMSON_TOP, C1_CRIMSON_BOT = (172, 20, 50), (118, 10, 36)
C1_TEAL_TOP, C1_TEAL_BOT = (0, 124, 128), (0, 100, 106)
C1_TEAL_LT = (128, 226, 214)                    # accent type on crimson / charcoal
C1_CHAR_TOP, C1_CHAR_BOT = (38, 40, 46), (22, 23, 28)
PHOTO_C1 = COVER / "front-art-C1.jpg"


def front_c1(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = k_of(tw)
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), C1_CHAR_TOP, C1_CHAR_BOT)
    art = np.zeros((ch, cw), bool)

    # ---- title block (measure first, paint crimson behind it)
    y = y0 + round(0.62 * DPI * k)
    lsT = int(6 * k)
    f2 = fit(L, TITLE_W2, lambda s: font("Anton-Regular.ttf", s), colw * 0.99, ls=lsT)
    f1 = font("Anton-Regular.ttf", int(f2.size * 0.80))
    h1, h2 = L.height(TITLE_W1, f1), L.height(TITLE_W2, f2)
    g = int(0.11 * h2)
    top_bot = y + h1 + g + h2 + int(0.17 * h2)
    put(bg, poly_alpha(bg.size, [[(0, 0), (cw, 0), (cw, top_bot), (0, top_bot)]]),
        radial((cw, ch), cw * 0.30, top_bot * 0.35, cw * 1.05, C1_CRIMSON_TOP, C1_CRIMSON_BOT))
    lsN = int(40 * k)
    _, y = L.ctext(cx, y, TITLE_W1, f1, C1_TEAL_LT, ls=lsN, label="title:1")
    y += g
    L.ctext(cx, y, TITLE_W2, f2, WHITE, ls=lsT, label="title:2")

    # ---- teal EXAM STUDY GUIDE band, full bleed, white hairlines
    ls3 = int(22 * k)
    f3 = fit(L, BAND, lambda s: font("Montserrat-Black.ttf", s), colw * 0.86, ls=ls3)
    h3 = L.height(BAND, f3)
    pad = int(48 * k)
    b0, b1 = top_bot, top_bot + h3 + 2 * pad
    put(bg, poly_alpha(bg.size, [[(0, b0), (cw, b0), (cw, b1), (0, b1)]]), vgrad((cw, ch), C1_TEAL_TOP, C1_TEAL_BOT))
    hl = max(2, int(6 * k))
    bg_d = ImageDraw.Draw(bg)
    bg_d.rectangle([0, b0, cw, b0 + hl], fill=(236, 230, 232))
    L.ctext(cx, b0 + pad, BAND, f3, WHITE, ls=ls3, label="title:band")

    # ---- charcoal subtitle band (bottom-up), cut on a gentle diagonal
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.ctext(cx, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    bg_d.rectangle([cx - int(80 * k), ay - int(56 * k), cx + int(80 * k), ay - int(46 * k)], fill=(214, 40, 70))
    fs1 = font("Montserrat-SemiBold.ttf", 62 * k)
    fs2 = font("Montserrat-ExtraBold.ttf" if (cc.FONTS / "Montserrat-ExtraBold.ttf").exists()
               else "Montserrat-Bold.ttf", 66 * k)
    lh1 = int(L.height("Ag", fs1) + 22 * k)
    lh2 = int(L.height("Ag", fs2) + 22 * k)
    sub_h = 2 * lh1 + int(26 * k) + 2 * lh2
    sy = ay - int(120 * k) - sub_h
    y_ = lines_block(L, 0, sy, SUB1_LINES, fs1, (238, 238, 240), lh1, "subtitle:1", center=cx)
    lines_block(L, 0, y_ + int(26 * k), SUB2_LINES, fs2, C1_TEAL_LT, lh2, "subtitle:2", center=cx)
    lift = int(0.030 * th)
    pbot = sy - int(80 * k)                     # left end of the cut (lowest)

    # ---- photo between the band and the cut
    ptop = b1
    ph_ = pbot - ptop
    pic = photo_fill(PHOTO_C1, cw, ph_, 0.52, 0.405, zoom=1.06)
    bg.paste(pic, (0, ptop))
    art[ptop:pbot] = True
    cut = [(0, pbot), (cw, pbot - lift), (cw, ch), (0, ch)]
    put(bg, poly_alpha(bg.size, [cut]), C1_TEAL_LT)                # light-teal edge rule (a mid teal
                                                                  # blends through TEAS teal on charcoal)
    rule = max(4, int(12 * k))
    char = [(0, pbot + rule), (cw, pbot - lift + rule), (cw, ch), (0, ch)]
    put(bg, poly_alpha(bg.size, [char]), vgrad((cw, ch), C1_CHAR_TOP, C1_CHAR_BOT))
    art &= ~(np.asarray(poly_alpha(bg.size, [cut])) > 0)
    bg_d.rectangle([0, b1 - hl, cw, b1], fill=(236, 230, 232))
    art[b1 - hl:b1] = False

    # ---- white/teal starburst over the photo's left (scrubs/arm, no subject)
    R = 0.168 * tw
    bcx, bcy = m + R * 0.92, ptop + R * 0.98
    rays = 28
    outer = star_pts(bcx, bcy, R, R * 0.875, rays)
    shadow(bg, poly_alpha(bg.size, [outer]), 0.02 * R, 0.05 * R, 0.06 * R, 0.55, (10, 6, 10))
    put(bg, poly_alpha(bg.size, [outer]), WHITE)
    body = star_pts(bcx, bcy, R * 0.93, R * 0.815, rays)
    put(bg, poly_alpha(bg.size, [body]), radial((cw, ch), bcx - 0.3 * R, bcy - 0.35 * R, 1.5 * R,
                                                (0, 112, 116), (0, 84, 90)))
    ring(bg, bcx, bcy, R * 0.77, max(2, 7 * k), WHITE)
    art &= ~(np.asarray(poly_alpha(bg.size, [outer])) > 0)
    badge_text(L, bcx, bcy, R * 0.72, WHITE, k)
    a_ = np.asarray(bg.convert("RGB"), np.float32)
    L.teas_nudged = teas_guard_all(a_, art)     # badge-ring AA blends only; the photo is never touched
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")

    L.art = (Image.fromarray(art.astype(np.uint8) * 255, "L"), (0, 0))
    L.artmask = art
    if bleed:
        fold_band(bg, S, 0, FOLD_BAND_PX)
    return bg, L


# =========================================================================
# C2. Plum/mint photo hero: photo across the top, angled plum title block
# =========================================================================
C2_PLUM_TOP, C2_PLUM_BOT = (92, 28, 96), (56, 14, 62)
C2_MINT = (150, 236, 200)
C2_MINT_DK = (96, 210, 168)
C2_INK = (60, 16, 66)
PHOTO_C2 = COVER / "front-art-C2.jpg"


def front_c2(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = k_of(tw)
    yb = bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), C2_PLUM_TOP, C2_PLUM_BOT)
    art = np.zeros((ch, cw), bool)
    d = ImageDraw.Draw(bg)

    # ---- bottom-up: author, subtitle, mint band, title
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.text(m, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    d.rectangle([m, ay - int(56 * k), m + int(150 * k), ay - int(46 * k)], fill=C2_MINT)
    fs1 = font("Montserrat-SemiBold.ttf", 60 * k)
    fs2 = font("Montserrat-Bold.ttf", 62 * k)
    lh1 = int(L.height("Ag", fs1) + 20 * k)
    lh2 = int(L.height("Ag", fs2) + 20 * k)
    sub_h = 2 * lh1 + int(24 * k) + 2 * lh2
    sy = ay - int(130 * k) - sub_h
    y_ = lines_block(L, m, sy, SUB1_LINES, fs1, (240, 232, 242), lh1, "subtitle:1")
    lines_block(L, m, y_ + int(24 * k), SUB2_LINES, fs2, C2_MINT, lh2, "subtitle:2")
    ls3 = int(20 * k)
    f3 = fit(L, BAND, lambda s: font("Montserrat-Black.ttf", s), colw * 0.80, ls=ls3)
    h3 = L.height(BAND, f3)
    pad = int(44 * k)
    b1 = sy - int(80 * k)
    b0 = b1 - h3 - 2 * pad
    # mint band: full bleed on the spine side, ends in an arrow point on the right
    tip = int(0.07 * tw)
    bx1 = m + L.width(BAND, f3, ls3) + int(70 * k)
    band = [(0, b0), (bx1, b0), (bx1 + tip * 0.6, (b0 + b1) / 2), (bx1, b1), (0, b1)]
    put(bg, poly_alpha(bg.size, [band]), vgrad((cw, ch), C2_MINT, C2_MINT_DK))
    L.text(m, b0 + pad, BAND, f3, C2_INK, ls=ls3, label="title:band")
    lsT = int(6 * k)
    f2 = fit(L, TITLE_W2, lambda s: font("Anton-Regular.ttf", s), colw * 0.99, ls=lsT)
    h2 = L.height(TITLE_W2, f2)
    t2y = b0 - int(70 * k) - h2
    L.text(m - int(6 * k), t2y, TITLE_W2, f2, WHITE, ls=lsT, label="title:2")
    f1 = font("Anton-Regular.ttf", int(f2.size * 0.86))
    h1 = L.height(TITLE_W1, f1)
    t1y = t2y - int(0.12 * h2) - h1
    n_r, _ = L.text(m - int(4 * k), t1y, TITLE_W1, f1, C2_MINT, ls=int(14 * k), label="title:1")

    # ---- photo across the top, cut on an angle rising to the right
    seam_l = t1y - int(110 * k)                 # seam at the left edge
    lift = int(0.055 * th)
    seam_r = seam_l - lift
    pic = photo_fill(PHOTO_C2, cw, seam_l + 4, 0.50, 0.565, zoom=1.0)
    a_seam = poly_alpha(bg.size, [[(0, 0), (cw, 0), (cw, seam_r), (0, seam_l)]])
    bg.paste(pic, (0, 0), a_seam.crop((0, 0, cw, seam_l + 4)))
    art = np.asarray(a_seam) > 0
    # mint seam rule with a soft shadow onto the plum
    rule = max(5, int(14 * k))
    seam_poly = [(0, seam_l), (cw, seam_r), (cw, seam_r + rule), (0, seam_l + rule)]
    shadow(bg, poly_alpha(bg.size, [seam_poly]), 0, 10 * k, 14 * k, 0.45, (20, 4, 24))
    put(bg, poly_alpha(bg.size, [seam_poly]), C2_MINT)

    # ---- mint rosette on the seam, right side
    R = 0.160 * tw
    bcx = tw - m - R * 0.90
    bcy = t2y - int(40 * k) - R                 # sits on the plum beside NHA, laps the seam a little
    if bcx - R < n_r + int(60 * k):
        raise SystemExit("C2: rosette collides with NHA")
    t = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    rr = R * (0.955 + 0.045 * np.cos(30 * t))
    ros = list(zip(bcx + rr * np.cos(t), bcy + rr * np.sin(t)))
    shadow(bg, poly_alpha(bg.size, [ros]), 0.02 * R, 0.05 * R, 0.06 * R, 0.55, (24, 6, 28))
    put(bg, poly_alpha(bg.size, [ros]), radial((cw, ch), bcx - 0.35 * R, bcy - 0.4 * R, 1.6 * R,
                                               (196, 250, 226), C2_MINT_DK))
    ring(bg, bcx, bcy, R * 0.86, max(2, 7 * k), C2_INK)
    ring(bg, bcx, bcy, R * 0.82, max(1.5, 2.5 * k), C2_INK)
    art &= ~(np.asarray(poly_alpha(bg.size, [ros])) > 0)
    badge_text(L, bcx, bcy, R * 0.78, C2_INK, k)
    L.art = (Image.fromarray(art.astype(np.uint8) * 255, "L"), (0, 0))
    L.artmask = art
    if bleed:
        fold_band(bg, S, 0, FOLD_BAND_PX)
    return bg, L


# =========================================================================
# C3. Deep jade-teal / coral premium, code-drawn satin waves (no photo)
# Palette rule: every teal keeps G - B >= 12 (TEAS teal has B > G) and every
# coral keeps B >= 52 (TEAS orange has B = 38), so no blend lands near TEAS.
# =========================================================================
C3_IVORY_C, C3_IVORY_E = (255, 253, 249), (243, 238, 231)
C3_TEAL_LT, C3_TEAL, C3_TEAL_DK = (0, 134, 104), (0, 102, 76), (2, 54, 40)
C3_INK = (0, 70, 52)                            # title ink on ivory (its AA blend into ivory clears TEAS teal)
C3_CORAL = (196, 50, 56)                        # type-grade coral on ivory (>= 4.5:1)
C3_CORAL_LT, C3_CORAL_HL, C3_CORAL_DK = (255, 140, 118), (255, 214, 196), (168, 40, 52)
C3_GREY = (52, 60, 62)
# wave edges y = G(x): (u, v) trim units; the light field stays deep on the
# left (subtitle room) and the waves rise to the right (seal + author room)
C3_W1 = [(-0.10, 0.765), (0.20, 0.752), (0.45, 0.715), (0.70, 0.625), (0.90, 0.535), (1.10, 0.465)]
C3_W2 = [(-0.10, 0.840), (0.25, 0.826), (0.50, 0.780), (0.75, 0.690), (1.10, 0.580)]
C3_W3 = [(-0.10, 0.920), (0.30, 0.900), (0.60, 0.850), (1.10, 0.750)]


def c3_layer(C, pts, edge, deep, phase, depth=0.20):
    s = v2.hcurve_sd(C, pts)                   # + below the curve
    k = C.k
    sh = 0.32 * np.exp(np.minimum(s + 8 * k, 0) / (20 * k))     # cast shadow above the edge
    C.mix(sh * (s < 1), (2, 32, 22))
    t = smooth(s / (depth * C.th))[..., None]
    col = np.array(edge, np.float32) * (1 - t) + np.array(deep, np.float32) * t
    wob = 1 + 0.07 * np.sin(C.xs / (300 * k) * 0.9 + s / (240 * k) + phase)[..., None]
    col = np.clip(col * wob, 0, 255)
    rim = 0.30 * np.exp(-((s - 10 * k) / (8 * k)) ** 2)[..., None]
    col = col + (np.array((150, 230, 208), np.float32) - col) * rim
    C.mix(np.clip(s + 0.5, 0, 1), col)
    return s


def c3_ribbon(C, s, offset, width):
    """Metallic coral ribbon centered `offset` px below the edge (signed distance s)."""
    k = C.k
    w = width * k * (0.75 + 0.45 * np.sin(np.pi * np.clip((C.xs - C.x0) / C.tw, 0, 1)))
    d = np.abs(s - offset * k)
    a = np.clip(w / 2 - d + 0.5, 0, 1)
    band = 0.5 + 0.5 * np.sin(C.xs / (380 * k) + 0.4)
    band = np.broadcast_to(band, s.shape)[..., None]
    tt = smooth(d / np.maximum(w / 2, 1))[..., None]
    core = np.array(C3_CORAL, np.float32) * (1 - band) + np.array(C3_CORAL_LT, np.float32) * band
    col = core * (1 - tt) + np.array(C3_CORAL_DK, np.float32) * tt
    hl = np.exp(-((s - offset * k + 0.2 * w) / np.maximum(0.15 * w, 0.8)) ** 2)[..., None] * band * 0.6
    col = col + (np.array(C3_CORAL_HL, np.float32) - col) * hl
    C.mix(a, col)
    return a


def front_c3(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = k_of(tw)
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    L = Layer((cw, ch))
    C = cw_mod.Canvas(cw, ch, tw, th, 0, y0)
    C.background(C3_IVORY_C, C3_IVORY_E, cx=0.30, cy=0.30)
    C.cover[:] = 0
    s3 = c3_layer(C, C3_W1, C3_TEAL_LT, C3_TEAL, 0.0)
    c3_ribbon(C, s3, -26, 30)
    s2 = c3_layer(C, C3_W2, C3_TEAL, C3_TEAL_DK, 1.7, depth=0.16)
    c3_ribbon(C, s2, -14, 12)
    c3_layer(C, C3_W3, (0, 90, 64), (1, 42, 32), 3.1, depth=0.12)
    # a soft warm glow where the ribbon catches the light
    from scipy.interpolate import CubicSpline
    u_, v_ = np.array(C3_W1).T
    cs = CubicSpline(u_, v_, bc_type="natural")
    for gu, st in ((0.62, 0.9), (0.18, 0.55)):
        gx, gy = C.x0 + gu * tw, C.y0 + float(cs(gu)) * th - 26 * k
        r2 = (C.xs - gx) ** 2 + (C.ys - gy) ** 2
        C.mix(np.clip(st * (0.45 * np.exp(-r2 / (2 * (80 * k) ** 2)) + 0.85 * np.exp(-r2 / (2 * (11 * k) ** 2))), 0, 1),
              (255, 236, 226))
    edge_y = lambda u: C.y0 + float(cs(np.clip(u, -0.1, 1.1))) * th           # top wave edge, canvas y

    # ---- title on the ivory field, left aligned
    y = y0 + round(0.62 * DPI * k)
    lsT = int(6 * k)
    f2 = fit(L, TITLE_W2, lambda s: font("Anton-Regular.ttf", s), colw * 0.99, ls=lsT)
    h2 = L.height(TITLE_W2, f2)
    f1 = font("Anton-Regular.ttf", int(f2.size * 0.92))
    _, y = L.text(m - int(6 * k), y, TITLE_W1, f1, C3_CORAL, ls=int(16 * k), label="title:1")
    y += int(0.10 * h2)
    _, y = L.text(m - int(6 * k), y, TITLE_W2, f2, C3_INK, ls=lsT, label="title:2")
    y += int(70 * k)
    # coral pill band: EXAM STUDY GUIDE
    ls3 = int(20 * k)
    f3 = fit(L, BAND, lambda s: font("Montserrat-Black.ttf", s), colw * 0.78, ls=ls3)
    h3 = L.height(BAND, f3)
    px, py = int(46 * k), int(34 * k)
    bw = L.width(BAND, f3, ls3)
    box = (m, y, m + bw + 2 * px, y + h3 + 2 * py)
    bg0 = C.rgba()
    v2.rpill(bg0, box, (h3 + 2 * py) / 2, (194, 50, 58))
    L.text(m + px, y + py, BAND, f3, WHITE, ls=ls3, label="title:band")
    y = box[3] + int(0.042 * th)
    # thin coral rule, subtitle
    d0 = ImageDraw.Draw(bg0)
    d0.rectangle([m, y, m + int(150 * k), y + max(2, int(8 * k))], fill=C3_CORAL)
    y += int(60 * k)
    fs1 = font("Montserrat-Bold.ttf", 74 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 68 * k)
    lh1 = int(L.height("Ag", fs1) + 20 * k)
    lh2 = int(L.height("Ag", fs2) + 20 * k)
    y = lines_block(L, m, y, SUB1_LINES, fs1, C3_INK, lh1, "subtitle:1")
    lines_block(L, m, y + int(22 * k), SUB2_LINES, fs2, C3_GREY, lh2, "subtitle:2")

    # ---- seal on the waves (right), author bottom right
    R = 0.160 * tw
    bcx = tw - m - R * 1.0
    bcy = max(edge_y((bcx - R) / tw), edge_y((bcx + R) / tw)) + R * 0.80
    shadow(bg0, poly_alpha(bg0.size, [circle_pts(bcx, bcy, R)]), 0.02 * R, 0.05 * R, 0.07 * R, 0.6, (0, 20, 18))
    put(bg0, poly_alpha(bg0.size, [circle_pts(bcx, bcy, R)]),
        v2.lin_grad(bg0.size, (bcx - R, bcy - R), (bcx + R, bcy + R), C3_CORAL_LT, C3_CORAL_DK))
    put(bg0, poly_alpha(bg0.size, [circle_pts(bcx, bcy, R * 0.90)]),
        radial(bg0.size, bcx - 0.3 * R, bcy - 0.35 * R, 1.4 * R, (255, 254, 250), (240, 234, 226)))
    ring(bg0, bcx, bcy, R * 0.85, max(2, 6 * k), C3_TEAL)
    ring(bg0, bcx, bcy, R * 0.815, max(1.5, 2.5 * k), C3_TEAL)
    badge_text(L, bcx, bcy, R * 0.76, C3_INK, k)
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    aw = L.width(cc.AUTHOR, fa, int(20 * k))
    L.text(tw - m - aw, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    d0.rectangle([tw - m - int(130 * k), ay - int(56 * k), tw - m, ay - int(46 * k)], fill=C3_CORAL_LT)
    if bcy + R > ay - int(80 * k):
        raise SystemExit("C3: seal runs into the author line")

    # ---- guards: no text over wave/ribbon art (except the opaque seal and author on dark wave)
    cov = C.cover > 0.04
    seal = np.asarray(poly_alpha(bg0.size, [circle_pts(bcx, bcy, R * 1.02)])) > 0
    for lab, (x0, y0_, x1, y1), _ in L.items:
        if lab.startswith(("badge:", "author")):
            continue
        p = int(ART_PAD * k)
        reg = cov[max(0, y0_ - p):y1 + p, max(0, x0 - p):x1 + p]
        if reg.any():
            raise SystemExit(f"C3: wave art under text '{lab}'")
    au = [it for it in L.items if it[0] == "author"][0][1]
    if not np.asarray(C.img[au[1]:au[3], au[0]:au[2]].mean(2) < 90).all():
        raise SystemExit("C3: author is not fully on the dark wave")
    a_ = np.asarray(bg0.convert("RGB"), np.float32)
    L.teas_nudged = teas_guard_all(a_)
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")
    L.art = None
    L.artmask = np.zeros((ch, cw), bool)
    L.seal = seal
    if bleed:
        fold_band(bg, S, 0, FOLD_BAND_PX)
    return bg, L


# =========================================================================
# Styles (registered into compose_cover_v2 so Step 4 can build the wrap)
# =========================================================================
_COMMON = dict(credit=None, strings=FRONT_STRINGS, spine_title=WHITE, rule=(110, 110, 120))
STYLES = {
    "c1": dict(_COMMON, key="C1", front=front_c1, sp_top=(128, 12, 38), sp_bot=(92, 8, 28),
               acc=C1_TEAL_LT, body=(240, 226, 230), disc=(222, 196, 204), spine_author=C1_TEAL_LT,
               name="C1. Crimson/teal photo hero: two-line title, teal band, starburst, gloved hands + tube rack"),
    "c2": dict(_COMMON, key="C2", front=front_c2, sp_top=C2_PLUM_TOP, sp_bot=C2_PLUM_BOT,
               acc=C2_MINT, body=(238, 228, 240), disc=(214, 196, 218), spine_author=C2_MINT,
               name="C2. Plum/mint photo hero: draw-scene photo on top, angled plum title block, mint rosette"),
    "c3": dict(_COMMON, key="C3", front=front_c3, sp_top=(2, 60, 52), sp_bot=(1, 40, 35),
               acc=C3_CORAL_LT, body=(222, 240, 234), disc=(186, 214, 206), spine_author=C3_CORAL_LT,
               name="C3. Jade-teal/coral premium: ivory field, satin waves, coral ribbon and seal (code-drawn)"),
}
v2.STYLES.update(STYLES)


# =========================================================================
# Front audit (the wrap-level checks of compose_cover_v2.audit_v2 that apply
# to a front alone, plus the 150 px read)
# =========================================================================
def front_audit(S, bg, L, tw, th, bleed, final):
    k = k_of(tw)
    r = {"concept": S["name"], "canvas_px": final.size, "trim_px": (tw, th), "bleed_px": bleed}
    con = [(lab, round(float(c), 2)) for lab, c in contrast_report(bg, L.items, labels=("",))]
    r["min_contrast"] = min(c for _, c in con)
    r["min_contrast_at"] = min(con, key=lambda t: t[1])[0]
    e = round(TEXT_EDGE_IN * DPI * k)
    fc = round(FOLD_IN * DPI * k) if bleed else e
    y0, yb = bleed, bleed + th
    bad = []
    for lab, (x0, y0_, x1, y1), _ in L.items:
        if x0 < fc or x1 > tw - e or y0_ < y0 + e or y1 > yb - e:
            bad.append(lab)
    r["safe_zone_violations"] = bad
    fin = np.asarray(final.convert("RGB")).astype(int)
    art = L.artmask
    near = {n: np.abs(fin - np.array(c)).max(2) < 12 for n, c in TEAS_COLOURS.items()}
    r["teas_palette_px_design"] = {n: int((v & ~art).sum()) for n, v in near.items()}
    r["teas_palette_px_in_photo"] = {n: int((v & art).sum()) for n, v in near.items()}
    words = subprocess.run(["aspell", "list", "--lang=en_US"], input=" ".join(FRONT_STRINGS),
                           capture_output=True, text=True).stdout.split()
    r["spelling_unknown"] = sorted(set(words) - cc.SPELL_OK)
    r["placeholder_hits"] = placeholder_hits(FRONT_STRINGS)
    rendered = {lab for lab, *_ in L.items}
    r["all_cover_text_rendered"] = all(p in rendered for p in
                                       ("title:1", "title:2", "title:band", "subtitle:1", "subtitle:2",
                                        "author", "badge:number", "badge:practice", "badge:questions"))
    banned = [s for s in FRONT_STRINGS if "®" in s or "CPT codes" in s]
    r["trademark_rule_hits"] = banned
    # 150 px read: cap height of each text element when the trimmed front is 150 px wide
    sc = 150 / tw
    cap = {}
    for lab, (x0, y0_, x1, y1), _ in L.items:
        key = lab.split(":")[0] + (":" + lab.split(":")[1] if lab.startswith(("title", "badge")) else "")
        cap[key] = max(cap.get(key, 0), round((y1 - y0_) * sc, 1))
    r["px_height_at_150w"] = cap
    r["thumb_title_ok"] = cap.get("title:2", 0) >= 12 and cap.get("badge:number", 0) >= 7
    fails = []
    if r["min_contrast"] < 4.5: fails.append("contrast")
    if bad: fails.append("safe zone")
    if any(r["teas_palette_px_design"].values()): fails.append("TEAS colors")
    if r["spelling_unknown"]: fails.append("spelling")
    if r["placeholder_hits"]: fails.append("placeholder")
    if not r["all_cover_text_rendered"]: fails.append("missing text")
    if banned: fails.append("trademark")
    if not r["thumb_title_ok"]: fails.append("150px read")
    r["contrast"] = con
    r["AUDIT"] = "ALL PASS" if not fails else "FAIL -> " + ", ".join(fails)
    return r


def render(name):
    S = STYLES[name]
    key = S["key"]
    out = {}
    for tag, (tw, th, bleed) in (("paperback", (TW, TH, BLEED)), ("ebook", (EBOOK_PX[0], EBOOK_PX[1], 0))):
        bg, L = S["front"](S, tw, th, bleed)
        final = Image.alpha_composite(bg, L.im).convert("RGB")
        res = front_audit(S, bg, L, tw, th, bleed, final)
        out[tag] = res
        if tag == "paperback":
            p = CONCEPTS / f"{key}-front-300dpi.png"
            final.save(p, "PNG", dpi=(DPI, DPI))
            trim = final.crop((0, bleed, tw, bleed + th))
            trim.resize((150, round(150 * th / tw)), Image.LANCZOS).save(CONCEPTS / f"{key}-front-150px.png")
            out["front"] = trim
        else:
            final.save(CONCEPTS / f"{key}-front-ebook.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
        print(f"  {key} {tag}: {res['AUDIT']}  (min contrast {res['min_contrast']} at {res['min_contrast_at']})")
    (CONCEPTS / f"{key}-front-audit.json").write_text(
        json.dumps({k_: v for k_, v in out.items() if k_ != "front"}, indent=1, default=str))
    return out


def compare(fronts):
    """Row 1: the 3 concepts + HESI P + TEAS G2 fronts at 560 px tall.
    Row 2: the same at 150 px wide, as Amazon search shows them."""
    sib = [("HESI A2 (P, live sibling)", Image.open(SIB_HESI).convert("RGB")),
           ("TEAS 7 (G2, live sibling)", Image.open(SIB_TEAS).convert("RGB"))]
    items = list(fronts) + sib
    H, pad, cap = 560, 34, 54
    big = [im.resize((round(im.width * H / im.height), H), Image.LANCZOS) for _, im in items]
    small = [im.resize((150, round(im.height * 150 / im.width)), Image.LANCZOS) for _, im in items]
    W = pad + sum(b.width + pad for b in big)
    sh = max(s.height for s in small)
    sheet = Image.new("RGB", (W, pad + H + cap + pad + sh + cap), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 20)
    fs = font("Montserrat-Medium.ttf", 16)
    x = pad
    for (lab, _), b, s in zip(items, big, small):
        sheet.paste(b, (x, pad))
        d.rectangle([x - 1, pad - 1, x + b.width, pad + H], outline=(205, 205, 205))
        d.text((x + (b.width - d.textlength(lab, font=f)) / 2, pad + H + 14), lab, font=f, fill=(30, 30, 34))
        sx, sy = x + (b.width - 150) // 2, pad + H + cap + pad
        sheet.paste(s, (sx, sy))
        d.rectangle([sx - 1, sy - 1, sx + 150, sy + s.height], outline=(205, 205, 205))
        d.text((sx, sy + s.height + 8), "150 px", font=fs, fill=(110, 110, 114))
        x += b.width + pad
    p = CONCEPTS / "concepts-compare.png"
    sheet.save(p)
    # 150 px only, tight, as a search-results strip
    W2 = pad + len(small) * (150 + pad)
    strip = Image.new("RGB", (W2, sh + 2 * pad + 30), (255, 255, 255))
    d2 = ImageDraw.Draw(strip)
    for i, ((lab, _), s) in enumerate(zip(items, small)):
        sx = pad + i * (150 + pad)
        strip.paste(s, (sx, pad))
        d2.text((sx, pad + s.height + 8), lab.split(" (")[0], font=fs, fill=(60, 60, 64))
    p2 = CONCEPTS / "concepts-compare-150px.png"
    strip.save(p2)
    print("  ->", p, "\n  ->", p2)


FINAL_NAMES = {"Wrap-{k}.pdf": "Wrap.pdf", "Wrap-{k}.png": "Wrap.png", "eBook-{k}.jpg": "eBook.jpg"}


def build_final(name):
    """Final wrap (PAGE_COUNT from compose_cover) + eBook via compose_cover_v2.run,
    so the full wrap audit (KDP dims, zones, rendered spine-end clearance, folds,
    barcode corner, contrast, TEAS colors, spelling, placeholders, page count)
    runs unchanged; then files get their upload names in output/."""
    v2.OUT = cc.OUT
    v2.KICKER = TITLE[0]            # v2's own kicker is not drawn by these concepts
    res, _ = v2.run(name, cc.PAGE_COUNT)
    key = STYLES[name]["key"]
    for src, dst in FINAL_NAMES.items():
        (cc.OUT / f"{cc.SLUG}-Cover-{src.format(k=key)}").replace(cc.OUT / f"{cc.SLUG}-Cover-{dst}")
    (cc.OUT / f"cover-audit-{key}.json").replace(cc.OUT / "cover-audit.json")
    for f in (f"cover-thumbs-150px-{key}.png", f"cover-thumbs-{key}.png"):   # v2 thumbs are 150 px TALL
        (cc.OUT / f).unlink(missing_ok=True)
    eb = Image.open(cc.OUT / f"{cc.SLUG}-Cover-eBook.jpg")
    eb.resize((150, 240), Image.LANCZOS).save(cc.OUT / f"{cc.SLUG}-Cover-eBook-150px.png")
    wrap = Image.open(cc.OUT / f"{cc.SLUG}-Cover-Wrap.png")
    front = wrap.crop((wrap.width - TW - BLEED, BLEED, wrap.width - BLEED, BLEED + TH))      # trimmed front
    front.resize((150, round(150 * TH / TW)), Image.LANCZOS).save(cc.OUT / f"{cc.SLUG}-Cover-Front-150px.png")
    print("  FINAL:", res["AUDIT"])
    if res["AUDIT"] != "ALL PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--concept", choices=sorted(STYLES) + ["all"], default="all")
    ap.add_argument("--wrap-audit", action="store_true",
                    help="also build + audit the full wrap via compose_cover_v2.run (scratch output dir)")
    ap.add_argument("--wrap-out", default=None, help="output dir for --wrap-audit files")
    ap.add_argument("--final", choices=sorted(STYLES),
                    help="Step 4: build the chosen concept's final wrap + eBook into output/ and audit it")
    a = ap.parse_args()
    if a.final:
        build_final(a.final)
        raise SystemExit(0)
    CONCEPTS.mkdir(parents=True, exist_ok=True)
    names = sorted(STYLES) if a.concept == "all" else [a.concept]
    fronts = []
    for n in names:
        print(f"== {STYLES[n]['name']}")
        fronts.append((STYLES[n]["key"] + " " + {"c1": "crimson/teal", "c2": "plum/mint",
                                                 "c3": "jade-teal/coral"}[n], render(n)["front"]))
    if a.concept == "all":
        compare(fronts)
    if a.wrap_audit:
        from pathlib import Path
        v2.OUT = Path(a.wrap_out) if a.wrap_out else CONCEPTS / "_wrap-audit"
        v2.OUT.mkdir(parents=True, exist_ok=True)
        for n in names:
            v2.run(n, cc.PAGE_COUNT)
