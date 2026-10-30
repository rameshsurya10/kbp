#!/usr/bin/env python3
"""
SIE plan Task 23 Step 1: four front-cover CONCEPTS for "SIE Exam Study Guide
2027" (Elliot Mayfield). The user picks one at Step 2; the final wrap is built
later (Step 4). Brought in from the Phlebotomy Book 1 cover_concepts.py and
rewritten for SIE.

    A  deep emerald + black, brass-gold band, desk photo: huge white "SIE" on
       emerald, full-width gold EXAM STUDY GUIDE 2027 band, a smiling
       professional at a laptop, emerald/gold starburst, black subtitle base.
                                             photo: cover/front-art-A-SOURCE.txt
    B  charcoal + electric blue, lime badge, skyline photo: a professional on
       the Lower Manhattan waterfront fills the top; an angled charcoal block
       holds a huge electric-blue "SIE", a blue band and a lime seal.
                                             photo: cover/front-art-B-SOURCE.txt
    C  white top, bold green band, navy base: navy "SIE" on a white field, a
       suited professional (mirrored) on the right blending into the white, a
       full-width green band and a navy base with the subtitle.
                                             photo: cover/front-art-C-SOURCE.txt
    D  the user's preferred editorial style (cover_redcurve.py): cream paper,
       sweeping navy field with an emerald accent curve, navy-duotone
       skyscraper photo, Playfair title, gold laurel seal.
                                             photo: cover/front-art-D-SOURCE.txt

Cover text is ONLY the title (== KDP title "SIE Exam Study Guide 2027"), the
subtitle (compose_cover.SUB1/SUB2 == KDP subtitle), true counts (750 practice
questions; 2 full-length 75-question practice exams) and the author. No
"official", no $ signs, no "#1/best", no FINRA logo, no rising-arrow art.

    python3 cover_concepts.py                # A-D: fronts, 150 px thumbs, audits, compare sheets
    python3 cover_concepts.py --concept b    # one (no compare sheet)
    python3 cover_concepts.py --final        # B wrap/eBook + audit -> output/old-B/ (rollback only;
                                             # the final cover is concept E: cover_editorial.py)
"""
import argparse
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw

import compose_cover as cc
import compose_cover_v2 as v2
from compose_cover import (BADGE, BLEED, COVER, DPI, EBOOK_PX, MARGIN_IN, ROOT, SIBLING_COLOURS, SUB1,
                           SUB2, TH, TITLE, TW, Layer, contrast_report, font, placeholder_hits)
from compose_cover_v2 import circle_pts, fit, poly_alpha, put, shadow, smooth, star_pts, vgrad

CONCEPTS = COVER / "concepts"
KBP = ROOT.parent.parent
SIBLINGS = [
    ("HESI A2", KBP / "HESI" / "Book-01-HESI-A2" / "output" / "HESIA2-Cover-eBook-P.jpg"),
    ("PSI Real Estate", KBP / "RealEstate-PSI" / "Book-01-National" / "output" / "RealEstate-National-Cover-eBook-final.jpg"),
    ("TEAS 7", KBP / "TEAS" / "Book-01-TEAS7" / "output" / "TEAS7-Cover-eBook-final.jpg"),
    ("Phlebotomy", KBP / "Phlebotomy" / "Book-01-NHA-CPT" / "output" / "NHACPT-Cover-eBook.jpg"),
]

# ---- cover copy (all true; derived from compose_cover so it cannot drift) ----
EXAM = "SIE"
BAND = "EXAM STUDY GUIDE"
YEAR = "2027"
assert f"{EXAM} {BAND} {YEAR}" == " ".join(TITLE)            # == KDP title (caps on cover)
SUB1_LINES = ["750 Practice Questions,", "2 Full-Length Practice Exams and"]
SUB2_LINES = ["Plain-English Review for the", "Securities Industry Essentials Exam"]
assert " ".join(SUB1_LINES) == SUB1 and " ".join(SUB2_LINES) == SUB2
EXAMS_CALLOUT = ("+ 2 FULL-LENGTH", "75-QUESTION", "PRACTICE EXAMS")   # 2 x 75 = 150 of the 750
FRONT_STRINGS = [" ".join(TITLE), SUB1, SUB2, " ".join(BADGE), " ".join(EXAMS_CALLOUT), cc.AUTHOR]
BANNED = ["$", "#1", "best", "official", "guarantee", "pass guaranteed", "finra-approved", "endorsed"]

TEXT_EDGE_IN = cc.TEXT_EDGE_CLEAR_IN            # 0.375 in from every trimmed edge
FOLD_IN = cc.FOLD_TEXT_CLEAR_IN                 # 0.25 in from the spine fold (paperback)
FOLD_BAND_PX = 20                               # spine color on the fold edge (KDP drift 0.0625 in = 19 px)
WHITE = (252, 252, 250)


def k_of(tw):
    return tw / TW


def photo_fill(path, w, h, fx, fy, zoom=1.0, mirror=False):
    """Crop the source to the w:h aspect around focus (fx, fy) (fractions of
    the source); zoom >= 1 tightens the crop; never upsamples."""
    src = v2.load_rgb(path)
    if mirror:
        src = src.transpose(Image.FLIP_LEFT_RIGHT)
    sw_, sh_ = src.size
    a = w / h
    cw_ = sw_ / zoom
    ch_ = cw_ / a
    if ch_ > sh_ / zoom:
        ch_ = sh_ / zoom
        cw_ = ch_ * a
    x0 = min(max(0, fx * sw_ - cw_ / 2), sw_ - cw_)
    y0 = min(max(0, fy * sh_ - ch_ / 2), sh_ - ch_)
    assert w / cw_ <= 1.0 + 1e-6, f"{path.name} would be upsampled ({w / cw_:.2f}x)"
    return src.crop((round(x0), round(y0), round(x0 + cw_), round(y0 + ch_))).resize((w, h), Image.LANCZOS)


def ring(bg, cx, cy, r_out, width, fill):
    o = poly_alpha(bg.size, [circle_pts(cx, cy, r_out)])
    i = poly_alpha(bg.size, [circle_pts(cx, cy, r_out - width)])
    put(bg, Image.fromarray(np.clip(np.asarray(o, np.int16) - np.asarray(i, np.int16), 0, 255).astype(np.uint8)), fill)


def badge_text(L, cx, cy, rd, ink, k, ink_num=None):
    """750 / PRACTICE / QUESTIONS centered in a disc of radius rd."""
    fb = fit(L, BADGE[0], lambda s: font("Montserrat-Black.ttf", s), rd * 1.10)
    fs = fit(L, BADGE[2], lambda s: font("Montserrat-Black.ttf", s), rd * 1.20, ls=int(4 * k))
    gap = int(0.07 * rd)
    hb, hs = L.height(BADGE[0], fb), L.height("Q", fs)
    y = cy - (hb + 2 * hs + 2 * gap) / 2
    _, y = L.ctext(cx, y, BADGE[0], fb, ink_num or ink, label="badge:number")
    for s in BADGE[1:]:
        _, y = L.ctext(cx, y + gap, s, fs, ink, ls=int(4 * k), label="badge:" + s.lower())
    for lab, (x0, y0, x1, y1), _ in L.items:
        if lab.startswith("badge:"):
            far = max(np.hypot(x - cx, yy - cy) for x in (x0, x1) for yy in (y0, y1))
            assert far < rd * 0.97, f"{lab} touches the badge edge ({far / rd:.2f})"


def starburst(bg, cx, cy, R, k, rim, body_hi, body_lo, ring_col, rays=28, shadow_col=(4, 10, 8)):
    outer = star_pts(cx, cy, R, R * 0.875, rays)
    shadow(bg, poly_alpha(bg.size, [outer]), 0.02 * R, 0.05 * R, 0.06 * R, 0.55, shadow_col)
    put(bg, poly_alpha(bg.size, [outer]), rim)
    body = star_pts(cx, cy, R * 0.93, R * 0.815, rays)
    put(bg, poly_alpha(bg.size, [body]), radial(bg.size, cx - 0.3 * R, cy - 0.35 * R, 1.5 * R, body_hi, body_lo))
    ring(bg, cx, cy, R * 0.77, max(2, 7 * k), ring_col)
    return np.asarray(poly_alpha(bg.size, [outer])) > 0


def sibling_guard_all(img, art=None):
    """Move the green channel of any design pixel within 13 of ANY sibling-cover
    accent color to 13 away from that accent (only anti-aliased blends and
    shading land there). The photo (art mask) is never touched. Returns the count."""
    n = 0
    for c in SIBLING_COLOURS.values():
        near = np.abs(img - np.array(c, np.float32)).max(2) < 13
        if art is not None:
            near &= ~art
        g = img[near, 1]
        up = np.where(g >= c[1], c[1] + 13, c[1] - 13)
        if not 0 <= c[1] - 13:
            up = np.full_like(g, c[1] + 13)
        img[near, 1] = np.clip(up, 0, 255)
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


def finish(bg, L, art, S, bleed):
    a_ = np.asarray(bg.convert("RGB"), np.float32)
    L.sibling_nudged = sibling_guard_all(a_, art)
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")
    L.artmask = art
    if bleed:
        v2.fold_band(bg, S, 0, FOLD_BAND_PX)
    return bg, L


def subtitle_lines(L, k, col1, col2, f1, f2, x, y, center=None, gap=22):
    lh1 = int(L.height("Ag", f1) + 20 * k)
    lh2 = int(L.height("Ag", f2) + 20 * k)
    y = lines_block(L, x, y, SUB1_LINES, f1, col1, lh1, "subtitle:1", center)
    return lines_block(L, x, y + int(gap * k), SUB2_LINES, f2, col2, lh2, "subtitle:2", center)


def subtitle_h(L, k, f1, f2, gap=22):
    return 2 * int(L.height("Ag", f1) + 20 * k) + int(gap * k) + 2 * int(L.height("Ag", f2) + 20 * k)


# =========================================================================
# A. Deep emerald + black, brass-gold band, desk photo
# Gold is a brass/champagne (B >= 70, R <= 232) so no blend sits near the
# HESI gold (239,189,23) or the PSI gold (241,190,85).
# =========================================================================
A_EM_TOP, A_EM_BOT = (0, 92, 64), (0, 50, 36)
A_BLACK_TOP, A_BLACK_BOT = (20, 24, 22), (6, 8, 8)
A_GOLD_HI, A_GOLD_LO = (232, 204, 128), (186, 146, 70)
A_INK = (10, 30, 22)
A_GOLD_TXT = (226, 196, 120)
PHOTO_A = COVER / "front-art-A.jpg"


def front_a(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = k_of(tw)
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), A_BLACK_TOP, A_BLACK_BOT)
    art = np.zeros((ch, cw), bool)
    d = ImageDraw.Draw(bg)

    # ---- emerald title block: huge white SIE
    y = y0 + round(0.50 * DPI * k)
    lsT = int(10 * k)
    f1 = fit(L, EXAM, lambda s: font("Anton-Regular.ttf", s), colw * 0.80, ls=lsT)
    f1 = font("Anton-Regular.ttf", min(f1.size, int(0.205 * th)))
    h1 = L.height(EXAM, f1)
    top_bot = y + h1 + int(0.10 * h1)
    put(bg, poly_alpha(bg.size, [[(0, 0), (cw, 0), (cw, top_bot), (0, top_bot)]]),
        radial((cw, ch), cw * 0.5, top_bot * 0.40, cw * 0.95, A_EM_TOP, A_EM_BOT))
    L.ctext(cx, y, EXAM, f1, WHITE, ls=lsT, label="title:1")

    # ---- gold band: EXAM STUDY GUIDE 2027 (one line), full bleed
    s_band = f"{BAND} {YEAR}"
    ls3 = int(10 * k)
    f3 = fit(L, s_band, lambda s: font("Montserrat-Black.ttf", s), colw * 0.96, ls=ls3)
    h3 = L.height(s_band, f3)
    pad = int(40 * k)
    b0, b1 = top_bot, top_bot + h3 + 2 * pad
    put(bg, poly_alpha(bg.size, [[(0, b0), (cw, b0), (cw, b1), (0, b1)]]),
        v2.lin_grad((cw, ch), (0, b0), (cw, b1), A_GOLD_HI, A_GOLD_LO))
    L.ctext(cx, b0 + pad, s_band, f3, A_INK, ls=ls3, label="title:2")

    # ---- black base (bottom-up): author, subtitle
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.ctext(cx, ay, cc.AUTHOR, fa, A_GOLD_TXT, ls=int(20 * k), label="author")
    d.rectangle([cx - int(80 * k), ay - int(52 * k), cx + int(80 * k), ay - int(44 * k)], fill=A_GOLD_LO)
    fs1 = font("Montserrat-Bold.ttf", 64 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 60 * k)
    sub_h = subtitle_h(L, k, fs1, fs2)
    sy = ay - int(110 * k) - sub_h
    subtitle_lines(L, k, WHITE, A_GOLD_TXT, fs1, fs2, 0, sy, center=cx)
    pbot = sy - int(80 * k)

    # ---- photo between the band and the base, thin gold rules
    ptop = b1
    pic = photo_fill(PHOTO_A, cw, pbot - ptop, 0.655, 0.56, zoom=1.30)
    # soften the window string-lights at the far left with a dark side vignette
    pa = np.asarray(pic, np.float32)
    u = np.linspace(0, 1, pa.shape[1])[None, :, None]
    pa *= 1 - 0.45 * (1 - smooth(u / 0.30))
    bg.paste(Image.fromarray(np.clip(pa + 0.5, 0, 255).astype(np.uint8)), (0, ptop))
    # a soft dark fade at the photo's foot so the seam reads as a clean edge
    fade = np.zeros((ch, cw), np.float32)
    ys = np.arange(ch)[:, None]
    fade[:] = (smooth((ys - (pbot - 0.10 * (pbot - ptop))) / (0.10 * (pbot - ptop))) * 0.55
               * ((ys >= ptop) & (ys < pbot)))
    put(bg, Image.fromarray((fade * 255).astype(np.uint8)), A_BLACK_TOP)
    art[ptop:pbot] = True
    hl = max(3, int(9 * k))
    d.rectangle([0, pbot, cw, pbot + hl], fill=A_GOLD_LO)
    art[pbot:pbot + hl] = False

    # ---- emerald/gold starburst over the photo's upper right (window, no subject)
    R = 0.170 * tw
    bcx, bcy = tw - m - R * 0.90, ptop + R * 1.02
    sb = starburst(bg, bcx, bcy, R, k, A_GOLD_HI, (0, 112, 78), (0, 64, 46), A_GOLD_HI)
    art &= ~sb
    badge_text(L, bcx, bcy, R * 0.72, WHITE, k)
    # exams callout under the starburst, on a black pill
    fe = font("Montserrat-Black.ttf", 34 * k)
    lh = int(L.height("E", fe) * 1.5)
    ew = max(L.width(s, fe, int(3 * k)) for s in EXAMS_CALLOUT) + int(60 * k)
    ey = bcy + R + int(30 * k)
    v2.rpill(bg, (bcx - ew / 2, ey, bcx + ew / 2, ey + 3 * lh + int(30 * k)), 22 * k, (10, 14, 12),
             outline=A_GOLD_LO, ow=max(2, int(4 * k)))
    art &= ~(np.asarray(poly_alpha(bg.size, [[(bcx - ew / 2 - 6, ey - 6), (bcx + ew / 2 + 6, ey - 6),
                                                (bcx + ew / 2 + 6, ey + 3 * lh + 40 * k),
                                                (bcx - ew / 2 - 6, ey + 3 * lh + 40 * k)]])) > 0)
    yy = ey + int(22 * k)
    for s in EXAMS_CALLOUT:
        L.ctext(bcx, yy, s, fe, A_GOLD_TXT if s.startswith("+") else WHITE, ls=int(3 * k), label="callout")
        yy += lh
    if ey + 3 * lh + 40 * k > pbot - 20 * k:
        raise SystemExit("A: exams callout runs off the photo")
    return finish(bg, L, art, S, bleed)


# =========================================================================
# B. Charcoal + electric blue, lime seal, skyline photo
# Electric blue keeps B = 255 and R >= 20 so it stays far from HESI royal.
# =========================================================================
B_CHAR_TOP, B_CHAR_BOT = (34, 37, 44), (16, 18, 22)
B_BLUE = (36, 150, 255)
B_BLUE_DK = (22, 128, 252)
B_LIME_HI, B_LIME_LO = (214, 255, 92), (166, 222, 22)
B_INK = (18, 22, 26)
B_SOFT = (214, 222, 232)
PHOTO_B = COVER / "front-art-B.jpg"


def front_b(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = k_of(tw)
    yb = bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), B_CHAR_TOP, B_CHAR_BOT)
    d = ImageDraw.Draw(bg)

    # ---- bottom-up: author, subtitle, blue band, SIE
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.text(m, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    d.rectangle([m, ay - int(54 * k), m + int(150 * k), ay - int(45 * k)], fill=B_LIME_LO)
    fs1 = font("Montserrat-Bold.ttf", 62 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 58 * k)
    sy = ay - int(110 * k) - subtitle_h(L, k, fs1, fs2)
    subtitle_lines(L, k, WHITE, B_SOFT, fs1, fs2, m, sy)
    # blue band: EXAM STUDY GUIDE 2027, full bleed on the spine side, angled right end
    s_band = f"{BAND} {YEAR}"
    ls3 = int(8 * k)
    f3 = fit(L, s_band, lambda s: font("Montserrat-Black.ttf", s), colw * 0.92, ls=ls3)
    h3 = L.height(s_band, f3)
    pad = int(38 * k)
    b1 = sy - int(80 * k)
    b0 = b1 - h3 - 2 * pad
    put(bg, poly_alpha(bg.size, [[(0, b0), (cw, b0), (cw, b1), (0, b1)]]),
        v2.lin_grad((cw, ch), (0, b0), (cw, b0), B_BLUE_DK, B_BLUE))
    L.text(m, b0 + pad, s_band, f3, B_INK, ls=ls3, label="title:2")
    # SIE huge, electric blue on charcoal
    lsT = int(12 * k)
    f1 = fit(L, EXAM, lambda s: font("Anton-Regular.ttf", s), colw * 0.62, ls=lsT)
    f1 = font("Anton-Regular.ttf", min(f1.size, int(0.20 * th)))
    h1 = L.height(EXAM, f1)
    t1y = b0 - int(60 * k) - h1
    sie_r, _ = L.text(m - int(8 * k), t1y, EXAM, f1, B_BLUE, ls=lsT, label="title:1")

    # ---- photo across the top, cut on an angle rising to the right
    seam_l = t1y - int(90 * k)
    lift = int(0.06 * th)
    seam_r = seam_l - lift
    pic = photo_fill(PHOTO_B, cw, seam_l + 4, 0.47, 0.42, zoom=1.0)
    a_seam = poly_alpha(bg.size, [[(0, 0), (cw, 0), (cw, seam_r), (0, seam_l)]])
    bg.paste(pic, (0, 0), a_seam.crop((0, 0, cw, seam_l + 4)))
    art = np.asarray(a_seam) > 0
    rule = max(6, int(16 * k))
    seam_poly = [(0, seam_l), (cw, seam_r), (cw, seam_r + rule), (0, seam_l + rule)]
    shadow(bg, poly_alpha(bg.size, [seam_poly]), 0, 10 * k, 14 * k, 0.45, (4, 6, 10))
    put(bg, poly_alpha(bg.size, [seam_poly]), B_BLUE)

    # ---- lime seal right of SIE, on the charcoal, lapping the seam
    R = 0.160 * tw
    bcx = tw - m - R * 0.95
    bcy = b0 - int(44 * k) - R                  # sits on the band, laps the photo seam
    if bcx - R < sie_r + int(40 * k):
        raise SystemExit("B: lime seal collides with SIE")
    t = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    rr = R * (0.955 + 0.045 * np.cos(32 * t))
    ros = list(zip(bcx + rr * np.cos(t), bcy + rr * np.sin(t)))
    shadow(bg, poly_alpha(bg.size, [ros]), 0.02 * R, 0.05 * R, 0.06 * R, 0.6, (2, 4, 6))
    put(bg, poly_alpha(bg.size, [ros]), radial(bg.size, bcx - 0.35 * R, bcy - 0.4 * R, 1.6 * R, B_LIME_HI, B_LIME_LO))
    ring(bg, bcx, bcy, R * 0.86, max(2, 7 * k), B_INK)
    ring(bg, bcx, bcy, R * 0.82, max(1.5, 2.5 * k), B_INK)
    art &= ~(np.asarray(poly_alpha(bg.size, [ros])) > 0)
    badge_text(L, bcx, bcy, R * 0.78, B_INK, k)
    if bcy + R > b0 - int(24 * k):
        raise SystemExit("B: lime seal runs into the blue band")
    return finish(bg, L, art, S, bleed)


# =========================================================================
# C. White top, bold green band, navy base; mirrored portrait on white
# =========================================================================
C_WHITE_C, C_WHITE_E = (250, 250, 249), (236, 237, 238)
C_NAVY_TOP, C_NAVY_BOT = (18, 30, 62), (10, 18, 40)
C_NAVY_INK = (16, 30, 66)
C_GREEN_HI, C_GREEN_LO = (0, 122, 64), (0, 92, 48)
C_MINT = (150, 232, 176)
PHOTO_C = COVER / "front-art-C.jpg"


def front_c(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = k_of(tw)
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), C_NAVY_TOP, C_NAVY_BOT)
    d = ImageDraw.Draw(bg)

    # ---- navy base (bottom-up): author, subtitle
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.ctext(cx, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    d.rectangle([cx - int(80 * k), ay - int(52 * k), cx + int(80 * k), ay - int(44 * k)], fill=C_GREEN_HI)
    fs1 = font("Montserrat-Bold.ttf", 64 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 60 * k)
    sy = ay - int(100 * k) - subtitle_h(L, k, fs1, fs2)
    subtitle_lines(L, k, WHITE, C_MINT, fs1, fs2, 0, sy, center=cx)
    # ---- green band: EXAM STUDY GUIDE 2027
    s_band = f"{BAND} {YEAR}"
    ls3 = int(10 * k)
    f3 = fit(L, s_band, lambda s: font("Montserrat-Black.ttf", s), colw * 0.96, ls=ls3)
    h3 = L.height(s_band, f3)
    pad = int(46 * k)
    b1 = sy - int(76 * k)
    b0 = b1 - h3 - 2 * pad

    # ---- white top with the portrait on the right (mirrored), feathered into the white
    top = b0
    white = radial((cw, ch), cw * 0.28, top * 0.35, cw * 0.95, C_WHITE_C, C_WHITE_E)
    bg.paste(white.crop((0, 0, cw, top)), (0, 0))
    narrow = tw / th < 0.70                     # the eBook (1600 x 2560) is narrower than 8.5 x 11
    # photo box anchored on the band; on the narrow eBook it is shorter, so the
    # portrait scales down and stays clear of the seal (the white wall fills above)
    ph_ = int((0.80 if narrow else 1.0) * top)
    pw = min(cw, int((0.82 if narrow else 0.66) * cw))
    py = top - ph_
    pic = photo_fill(PHOTO_C, pw, ph_, 0.60, 0.50, zoom=1.0, mirror=True)
    pa = np.asarray(pic, np.float32)
    # match the photo's grey wall to the white field: lift toward the field colour
    lum_ = pa.mean(2, keepdims=True)
    wall = smooth((lum_ - 170) / 60)
    tgt = np.asarray(white.crop((cw - pw, py, cw, top)).convert("RGB"), np.float32)
    pa = pa * (1 - wall) + tgt * wall
    xs = np.arange(pw)[None, :, None]
    yy_ = np.arange(ph_)[:, None, None]
    feather = smooth(xs / (0.22 * pw)) * (smooth(yy_ / (0.08 * ph_)) if py > 0 else 1)
    base = np.asarray(bg.crop((cw - pw, py, cw, top)).convert("RGB"), np.float32)
    out = base * (1 - feather) + pa * feather
    bg.paste(Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)), (cw - pw, py))
    art = np.zeros((ch, cw), bool)
    art[py:top, cw - pw:] = ((lum_ < 200) & (feather > 0.05))[..., 0]

    put(bg, poly_alpha(bg.size, [[(0, b0), (cw, b0), (cw, b1), (0, b1)]]),
        v2.lin_grad((cw, ch), (0, b0), (cw, b1), C_GREEN_HI, C_GREEN_LO))
    L.ctext(cx, b0 + pad, s_band, f3, WHITE, ls=ls3, label="title:2")

    # ---- SIE huge navy on the white, left
    y = y0 + round(0.55 * DPI * k)
    lsT = int(8 * k)
    f1 = fit(L, EXAM, lambda s: font("Anton-Regular.ttf", s), colw * 0.50, ls=lsT)
    f1 = font("Anton-Regular.ttf", min(f1.size, int(0.20 * th)))
    h1 = L.height(EXAM, f1)
    sie_r, sie_b = L.text(m - int(6 * k), y, EXAM, f1, C_NAVY_INK, ls=lsT, label="title:1")
    d.rectangle([m, sie_b + int(40 * k), m + int(170 * k), sie_b + int(52 * k)], fill=C_GREEN_HI)

    # ---- green seal under SIE, on the white
    R = (0.140 if narrow else 0.150) * tw
    bcx = m + R * 1.0
    bcy = sie_b + int(90 * k) + R
    if bcy + R > b0 - int(50 * k):
        bcy = b0 - int(50 * k) - R
    put(bg, poly_alpha(bg.size, [circle_pts(bcx, bcy, R * 1.04)]), (255, 255, 255))
    shadow(bg, poly_alpha(bg.size, [circle_pts(bcx, bcy, R)]), 0.02 * R, 0.05 * R, 0.07 * R, 0.45, (8, 20, 30))
    put(bg, poly_alpha(bg.size, [circle_pts(bcx, bcy, R)]),
        radial(bg.size, bcx - 0.3 * R, bcy - 0.35 * R, 1.4 * R, C_GREEN_HI, C_GREEN_LO))
    ring(bg, bcx, bcy, R * 0.86, max(2, 6 * k), WHITE)
    badge_text(L, bcx, bcy, R * 0.78, WHITE, k)
    seal = np.asarray(poly_alpha(bg.size, [circle_pts(bcx, bcy, R * 1.06)])) > 0
    if (art & seal).any():
        raise SystemExit("C: seal overlaps the portrait")
    if bcy - R < sie_b + int(60 * k):
        raise SystemExit("C: seal collides with SIE")
    return finish(bg, L, art, S, bleed)


# =========================================================================
# Styles (registered into compose_cover_v2 so Step 4 can build the wrap)
# =========================================================================
_COMMON = dict(credit=None, strings=FRONT_STRINGS, spine_title=WHITE, rule=(110, 110, 120))
STYLES = {
    "a": dict(_COMMON, key="A", front=front_a, sp_top=(0, 60, 42), sp_bot=(0, 40, 28),
              acc=A_GOLD_HI, body=(236, 240, 236), disc=(200, 214, 206), spine_author=A_GOLD_HI,
              name="A. Emerald + black, brass-gold band, desk photo, emerald/gold starburst"),
    "b": dict(_COMMON, key="B", front=front_b, sp_top=B_CHAR_TOP, sp_bot=B_CHAR_BOT,
              acc=B_LIME_HI, body=(228, 232, 238), disc=(196, 202, 212), spine_author=B_BLUE,
              name="B. Charcoal + electric blue, lime seal, professional on the Manhattan waterfront"),
    "c": dict(_COMMON, key="C", front=front_c, sp_top=C_NAVY_TOP, sp_bot=C_NAVY_BOT,
              acc=C_MINT, body=(230, 236, 246), disc=(196, 206, 222), spine_author=C_MINT,
              name="C. White top, bold green band, navy base, suited professional on white"),
}
v2.STYLES.update(STYLES)


# =========================================================================
# Front audit: contrast, safe zones, sibling colors, spelling, placeholder,
# banned claims, all text rendered, title == KDP title, 150 px read.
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
    r["safe_zone_violations"] = [lab for lab, (x0, y0_, x1, y1), _ in L.items
                                 if x0 < fc or x1 > tw - e or y0_ < y0 + e or y1 > yb - e]
    fin = np.asarray(final.convert("RGB")).astype(int)
    art = L.artmask
    near = {n: np.abs(fin - np.array(c)).max(2) < 12 for n, c in SIBLING_COLOURS.items()}
    r["sibling_palette_px_design"] = {n: int((v & ~art).sum()) for n, v in near.items()}
    r["sibling_palette_px_in_photo"] = {n: int((v & art).sum()) for n, v in near.items()}
    words = subprocess.run(["aspell", "list", "--lang=en_US"], input=" ".join(FRONT_STRINGS),
                           capture_output=True, text=True).stdout.split()
    r["spelling_unknown"] = sorted(set(words) - cc.SPELL_OK)
    r["placeholder_hits"] = placeholder_hits(FRONT_STRINGS + [S["name"]])
    low = " ".join(FRONT_STRINGS).lower()
    r["banned_claim_hits"] = [b for b in BANNED if b in low.split() or (not b.isalnum() and b in low)]
    rendered = {lab for lab, *_ in L.items}
    need = ("title:1", "title:2", "subtitle:1", "subtitle:2", "author",
            "badge:number", "badge:practice", "badge:questions")
    r["missing_text"] = [p for p in need if p not in rendered]
    sc = 150 / tw
    cap = {}
    for lab, (x0, y0_, x1, y1), _ in L.items:
        key = lab if lab.startswith(("title", "badge")) else lab.split(":")[0]
        cap[key] = max(cap.get(key, 0), round((y1 - y0_) * sc, 1))
    r["px_height_at_150w"] = cap
    r["thumb_read_ok"] = (cap.get("title:1", 0) >= 18 and cap.get("title:2", 0) >= 4
                          and cap.get("badge:number", 0) >= 6)
    fails = []
    if r["min_contrast"] < 4.5: fails.append("contrast")
    if r["safe_zone_violations"]: fails.append("safe zone")
    if any(r["sibling_palette_px_design"].values()): fails.append("sibling colors")
    if r["spelling_unknown"]: fails.append("spelling")
    if r["placeholder_hits"]: fails.append("placeholder")
    if r["banned_claim_hits"]: fails.append("banned claim")
    if r["missing_text"]: fails.append("missing text")
    if not r["thumb_read_ok"]: fails.append("150px read")
    r["sibling_guard_nudged_px"] = {"design": getattr(L, "sibling_nudged", None),
                                     "type_antialias": getattr(L, "text_aa_nudged", None)}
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
        # type anti-aliasing can blend through a sibling accent on a few pixels:
        # nudge those (never the photo) and record how many
        fa_ = np.asarray(final, np.float32)
        L.text_aa_nudged = sibling_guard_all(fa_, L.artmask)
        final = Image.fromarray(np.clip(fa_ + 0.5, 0, 255).astype(np.uint8))
        res = front_audit(S, bg, L, tw, th, bleed, final)
        out[tag] = res
        if tag == "paperback":
            final.save(CONCEPTS / f"{key}-front-300dpi.png", "PNG", dpi=(DPI, DPI))
            trim = final.crop((0, bleed, tw, bleed + th))
            trim.resize((150, round(150 * th / tw)), Image.LANCZOS).save(CONCEPTS / f"{key}-front-150px.png")
            out["front"] = trim
        else:
            final.save(CONCEPTS / f"{key}-front-ebook.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
            final.resize((150, 240), Image.LANCZOS).save(CONCEPTS / f"{key}-front-ebook-150px.png")
        print(f"  {key} {tag}: {res['AUDIT']}  (min contrast {res['min_contrast']} at {res['min_contrast_at']})")
    (CONCEPTS / f"{key}-front-audit.json").write_text(
        json.dumps({k_: v for k_, v in out.items() if k_ != "front"}, indent=1, default=str))
    return out


def compare(fronts):
    """Row 1: A-D (eBook renders) + the four sibling eBook covers at the same
    height. Row 2: the same at 150 px wide, as Amazon search shows them."""
    sib = [(f"{n} (live sibling)", Image.open(p).convert("RGB")) for n, p in SIBLINGS]
    items = list(fronts) + sib
    H, pad, cap = 620, 34, 54
    big = [im.resize((round(im.width * H / im.height), H), Image.LANCZOS) for _, im in items]
    small = [im.resize((150, round(im.height * 150 / im.width)), Image.LANCZOS) for _, im in items]
    W = pad + sum(b.width + pad for b in big)
    sh = max(s.height for s in small)
    sheet = Image.new("RGB", (W, pad + H + cap + pad + sh + cap), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 19)
    fs = font("Montserrat-Medium.ttf", 16)
    x = pad
    for i, ((lab, _), b, s) in enumerate(zip(items, big, small)):
        if i == len(fronts):                                # divider between concepts and siblings
            d.line([(x - pad / 2, pad), (x - pad / 2, sheet.height - pad)], fill=(150, 150, 150), width=3)
        sheet.paste(b, (x, pad))
        d.rectangle([x - 1, pad - 1, x + b.width, pad + H], outline=(205, 205, 205))
        d.text((x + (b.width - d.textlength(lab, font=f)) / 2, pad + H + 14), lab, font=f, fill=(30, 30, 34))
        sx, sy = x + (b.width - 150) // 2, pad + H + cap + pad
        sheet.paste(s, (sx, sy))
        d.rectangle([sx - 1, sy - 1, sx + 150, sy + s.height], outline=(205, 205, 205))
        d.text((sx, sy + s.height + 8), "150 px", font=fs, fill=(110, 110, 114))
        x += b.width + pad
    p = CONCEPTS / "compare.png"
    sheet.save(p)
    W2 = pad + len(small) * (150 + pad)
    strip = Image.new("RGB", (W2, sh + 2 * pad + 30), (255, 255, 255))
    d2 = ImageDraw.Draw(strip)
    for i, ((lab, _), s) in enumerate(zip(items, small)):
        sx = pad + i * (150 + pad)
        strip.paste(s, (sx, pad))
        d2.text((sx, pad + s.height + 8), lab.split(" (")[0].split(". ")[0], font=fs, fill=(60, 60, 64))
    p2 = CONCEPTS / "compare-150px.png"
    strip.save(p2)
    print("  ->", p, "\n  ->", p2)


# =========================================================================
# FINAL (Task 23 Step 4): the picked concept as the KDP wrap + eBook cover.
# User picked B on 2026-10-22. Front = the same front_b art and type as the
# concept; spine = compose_cover.spine; back = compose_cover_v2.back_v2 with
# the final compose_cover BACK_* copy, in B's palette.
# =========================================================================
FINAL_STYLE = "b"
# Concept B was superseded by concept E (cover_editorial.py) on 2026-10-22;
# its final files are kept in output/old-B/ for rollback.
FINAL_OUT = cc.OUT / "old-B"
BACK_BANNED = BANNED + ["pass rate", "endorse", "#", "qr"]


def badge_matches_book():
    """The badge count must equal strip_verify's expected totals AND the keys
    actually present in manuscript-publish/ (600 chapter + 2 x 75 exam)."""
    import re
    import strip_verify as sv
    pub = ROOT / "manuscript-publish"
    keys = sum(len(re.findall(r"^\*\*Q\d+: [A-D]\*\* \u2014", f.read_text(), re.M))
               for f in sorted(pub.glob("*.md")))
    exams = [len(re.findall(r"^\*\*Q\d+\.\*\*", (pub / n).read_text(), re.M))
             for n in ("18-practice-exam-1.md", "19-practice-exam-2.md")]
    n = int(BADGE[0])
    return dict(badge=n, strip_verify_expected=sv.EXPECTED_TOTALS["stems"], publish_keys=keys,
                exam_stems=exams, ok=n == sv.EXPECTED_TOTALS["stems"] == sv.EXPECTED_TOTALS["keys"] == keys
                and exams == [75, 75] and keys - sum(exams) == 600)


def build_final(pages):
    S = STYLES[FINAL_STYLE]
    g = cc.geometry(pages)
    W, H, sw, bpw = g["W"], g["H"], g["sw"], g["bpw"]
    if abs(g["w_in"] - cc.KDP_FULL_COVER_IN[0]) > 0.005 or abs(g["h_in"] - cc.KDP_FULL_COVER_IN[1]) > 0.005:
        raise SystemExit(f"geometry {g['w_in']:.4f}x{g['h_in']} != KDP {cc.KDP_FULL_COVER_IN}")
    fbg, fL = S["front"](S, TW, TH, BLEED)
    bbg, bL = v2.back_v2(S, bpw, H)
    bbg, bL = v2.back_v2(S, bpw, H, extra=max(0, (bL.slack - 120) // 7))
    v2.fold_band(bbg, S, bpw - round(v2.FOLD_BAND_IN * DPI), bpw)
    cc.T = dict(S, spine=S["sp_top"])           # cc.spine reads its colors from cc.T
    _, sL, snote = cc.spine(sw, H, pages)
    sbg = vgrad((sw, H), S["sp_top"], S["sp_bot"])
    img = Image.new("RGBA", (W, H))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.paste(bbg, (0, 0))
    txt.alpha_composite(bL.im, (0, 0))
    img.paste(sbg, (bpw, 0))
    txt.alpha_composite(sL.im, (bpw, 0))
    img.paste(fbg, (bpw + sw, 0))
    txt.alpha_composite(fL.im, (bpw + sw, 0))
    sl, sr = bpw, bpw + sw
    art = np.zeros((H, W), bool)
    art[:, sr:] = fL.artmask[:H, :W - sr]     # front canvas is 1 px taller (2 x round(37.5) bleed)
    bad, ends = cc.verify_wrap(txt.split()[3], W, H, sl, sr)
    fa_ = np.asarray(Image.alpha_composite(img, txt).convert("RGB"), np.float32)
    nudged = sibling_guard_all(fa_, art)       # type anti-aliasing only; never the photo
    final = Image.fromarray(np.clip(fa_ + 0.5, 0, 255).astype(np.uint8))
    stem = f"{cc.SLUG}-Cover-Wrap"
    FINAL_OUT.mkdir(parents=True, exist_ok=True)
    final.save(FINAL_OUT / f"{stem}.png", "PNG", dpi=(DPI, DPI))
    final.save(FINAL_OUT / f"{stem}.pdf", "PDF", resolution=float(DPI), quality=95)
    print(f"  wrap {W}x{H}px = {W / DPI:.4f} x {H / DPI:.4f} in -> {FINAL_OUT / (stem + '.pdf')}")
    print(f"  spine {sw}px = {g['spine_in']:.4f} in @ {pages}pp; {snote}")
    info = dict(g=g, fbg=fbg, fL=fL, bbg=bbg, bL=bL, sL=sL, img=img, final=final,
                bad=bad, ends=ends, sl=sl, sr=sr, art=art, aa_nudged=nudged)
    # eBook: same front at 1600 x 2560, no bleed
    ebg, eL = S["front"](S, EBOOK_PX[0], EBOOK_PX[1], 0)
    ea = np.asarray(Image.alpha_composite(ebg, eL.im).convert("RGB"), np.float32)
    eL.text_aa_nudged = sibling_guard_all(ea, eL.artmask)
    eim = Image.fromarray(np.clip(ea + 0.5, 0, 255).astype(np.uint8))
    ep = FINAL_OUT / f"{cc.SLUG}-Cover-eBook.jpg"
    eim.save(ep, "JPEG", quality=92, dpi=(DPI, DPI))
    print(f"  eBook {eim.size} -> {ep} ({ep.stat().st_size / 1e6:.2f} MB)")
    return S, info, (eim, ebg, eL)


def spine_ink_rows(final, sl, sr, thr=45):
    """Spine ink measured on RENDERED pixels (memory: rotated text pivots on its
    centre, so never trust the anchor): rows in the spine band (fold clearance
    excluded) that differ from the row's background by > thr."""
    a = np.asarray(final.convert("L")).astype(int)
    sc = round(cc.SPINE_FOLD_CLEAR_IN * DPI)
    band = a[:, sl + sc:sr - sc]
    ref = np.median(band, axis=1, keepdims=True)
    rows = np.where((np.abs(band - ref) > thr).any(axis=1))[0]
    H = a.shape[0]
    return (rows.min() - BLEED) / DPI, (H - 1 - rows.max() - BLEED) / DPI


def final_audit(pages):
    S, info, ebook = build_final(pages)
    r = v2.audit_v2(S, info, ebook)
    r["spine_ends_in_pixels"] = [round(v, 3) for v in spine_ink_rows(info["final"], info["sl"], info["sr"])]
    # the wrap front panel on its own full-bleed canvas (same pixels as the wrap's front)
    ff = np.asarray(Image.alpha_composite(info["fbg"], info["fL"].im).convert("RGB"), np.float32)
    sibling_guard_all(ff, info["fL"].artmask)
    ff = Image.fromarray(np.clip(ff + 0.5, 0, 255).astype(np.uint8))
    r["front_wrap"] = front_audit(S, info["fbg"], info["fL"], TW, TH, BLEED, ff)
    r["front_ebook"] = front_audit(S, ebook[1], ebook[2], EBOOK_PX[0], EBOOK_PX[1], 0, ebook[0])
    back_copy = ([cc.BACK_KICK] + cc.BACK_HEAD + [cc.BACK_BODY, cc.BACK_INSIDE_HEAD] + cc.BACK_INSIDE
                 + [cc.BACK_AUDIENCE, cc.BACK_AUTHOR])
    low = " ".join(back_copy).lower()
    r["back_banned_hits"] = [b for b in BACK_BANNED if (b in low.split() if b.isalnum() else b in low)]
    rendered = [lab for lab, *_ in info["bL"].items + info["fL"].items + info["sL"].items]
    r["placeholder_hits"] = (cc.placeholder_hits() + placeholder_hits(FRONT_STRINGS + [S["name"]])
                             + placeholder_hits(rendered))
    r["spelling_unknown"] = sorted(set(cc.spell_check()) - cc.SPELL_OK)
    r["outline_line_on_back"] = "Follows FINRA's published content outline (October 2025)." in back_copy
    r["badge"] = badge_matches_book()
    why = cc.pagecount_mismatch(pages)
    r["pagecount"] = why or f"OK ({pages}; pdfinfo agrees)"
    r["kdp_expected_in"] = cc.KDP_FULL_COVER_IN + (cc.KDP_SPINE_IN,)
    r["wrap_px"] = info["final"].size
    r["ebook_px"] = ebook[0].size
    f = []
    if not r["dims_ok"] or r["wrap_px"] != (info["g"]["W"], info["g"]["H"]): f.append("dimensions")
    if r["ebook_px"] != EBOOK_PX: f.append("eBook size")
    if r["zone_violations"]: f.append("zones")
    if min(r["spine_ends_in_pixels"]) < cc.SPINE_END_CLEAR_IN or min(r["spine_ends_in"]) < cc.SPINE_END_CLEAR_IN:
        f.append("spine ends")
    if max(r["fold_maxdev_from_spine_row"]) > 2: f.append("folds")
    if r["barcode_text_hits"] or r["barcode_area_range"] > 24: f.append("barcode")
    if r["min_contrast"] < 4.5: f.append("contrast")
    if any(r["sibling_palette_px"].values()): f.append("sibling colors")
    if not r["trademark_verbatim"]: f.append("trademark")
    if r["spelling_unknown"]: f.append("spelling")
    if r["placeholder_hits"]: f.append("placeholder copy")
    if r["back_banned_hits"]: f.append("banned claim (back)")
    if not r["outline_line_on_back"]: f.append("outline line")
    if not r["badge"]["ok"]: f.append("badge count")
    if why: f.append("page count")
    for tag in ("front_wrap", "front_ebook"):
        if r[tag]["AUDIT"] != "ALL PASS": f.append(f"{tag}: {r[tag]['AUDIT']}")
    r["AUDIT"] = "ALL PASS" if not f else "FAIL -> " + ", ".join(f)
    (FINAL_OUT / "cover-audit-final-B.json").write_text(json.dumps(r, indent=1, default=str))
    for k_, v in r.items():
        if k_ not in ("contrast", "front_wrap", "front_ebook"):
            print(f"  {k_}: {v}")
    for tag in ("front_wrap", "front_ebook"):
        print(f"  {tag}: {r[tag]['AUDIT']} (min contrast {r[tag]['min_contrast']}, 150px {r[tag]['px_height_at_150w']})")
    print("AUDIT:", r["AUDIT"])
    return r


LABELS = {"a": "A emerald/gold", "b": "B charcoal/blue", "c": "C white/green/navy", "d": "D cream/navy curve"}

if __name__ == "__main__":
    import cover_redcurve as rc                     # registers concept D (imports this module)
    STYLES["d"] = rc.STYLE
    ap = argparse.ArgumentParser()
    ap.add_argument("--concept", choices=sorted(STYLES) + ["all"], default="all")
    ap.add_argument("--final", action="store_true",
                    help="build + audit the final wrap and eBook cover (concept FINAL_STYLE)")
    a = ap.parse_args()
    if a.final:
        raise SystemExit(0 if final_audit(cc.PAGE_COUNT)["AUDIT"] == "ALL PASS" else 1)
    CONCEPTS.mkdir(parents=True, exist_ok=True)
    names = sorted(STYLES) if a.concept == "all" else [a.concept]
    fronts = []
    for n in names:
        print(f"== {STYLES[n]['name']}")
        render(n)
        # like-for-like: the siblings are their 1600 x 2560 eBook covers, so the
        # sheet shows each concept's eBook render (the 8.5 x 11 paperback front
        # and its own 150 px thumb are saved separately)
        fronts.append((LABELS[n], Image.open(CONCEPTS / f"{STYLES[n]['key']}-front-ebook.jpg").convert("RGB")))
    if a.concept == "all":
        compare(fronts)
