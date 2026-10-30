#!/usr/bin/env python3
"""
SIE plan Task 23, concept E (FINAL, 2026-10-22): the editorial split cover the
user asked for with cover/reference/user-style-ref-editorial-split.png
("this"). It replaces concept B as the final direction; B's final files are
kept in output/old-B/ for rollback (cover_concepts.py --final).

Everything is drawn in code: no photo, no stock or template art, no pixels
from the reference (it is only shown beside the result in the comparison
sheet).

  front  white upper 45.5% / deep navy lower; a thin dark-maroon bar near the
         left edge crossing the split; the title in widely spaced Playfair
         capitals (SIE / EXAM STUDY / GUIDE 2027) on the white; a dot grid at
         the upper right; the subtitle in small spaced serif capitals and the
         author on the navy; a fine dotted wave at the lower right; a centred
         "750 / PRACTICE QUESTIONS" mark at the foot (where the reference
         has its publisher mark).
  spine  navy, spaced serif title, maroon dash, spaced author.
  back   the same split; compose_cover's final back copy (headline, bullets,
         outline line, author, verbatim disclaimer); barcode corner clear,
         no white box.

    python3 cover_editorial.py          # wrap PDF/PNG + eBook JPG + full audit + vs-reference sheet
"""
import json

import numpy as np
from PIL import Image, ImageDraw

import compose_cover as cc
import compose_cover_v2 as v2
import cover_concepts as ccp
from compose_cover import BLEED, DPI, EBOOK_PX, MARGIN_IN, TH, TW, Layer, font

REFERENCE = cc.COVER / "reference" / "user-style-ref-editorial-split.png"
REF_FRONT_BOX = (160, 72, 580, 666)          # the flat front of the reference mock-up

# ---- palette (sampled from the reference, then checked against siblings) --
WHITE_F = (252, 252, 250)                    # upper field
NAVY = (34, 40, 51)                          # lower field, spine (reference ~#222833)
MAROON = (122, 42, 42)                       # bar (reference ~#7a2a2a). A dark maroon,
                                             # far from Phlebotomy's crimson (162,40,51)
INK = (28, 32, 42)                           # title ink on white
INK_SOFT = (60, 66, 78)                      # body copy on white
ON_NAVY = (248, 248, 246)                    # main type on navy
ON_NAVY_SOFT = (206, 212, 222)               # second-level type on navy
DISC = (190, 196, 206)
DOT_DARK = (46, 48, 56)                      # upper-right dot grid
WAVE = (118, 126, 140)                       # lower-right wave (decor only)

SPLIT = 0.455                                # white/navy split, fraction of trim height
BAR_X, BAR_W = 0.062, 0.034                  # fraction of trim width
BAR_Y = (0.115, 0.815)                       # fraction of trim height
COL_X = 0.176                                # text column (right of the bar)

TITLE_LINES = ["SIE", "EXAM STUDY", "GUIDE 2027"]
assert " ".join(TITLE_LINES) == " ".join(cc.TITLE)            # == KDP title (caps on cover)
SUB_LINES = ["750 PRACTICE QUESTIONS,", "2 FULL-LENGTH PRACTICE EXAMS AND",
             "PLAIN-ENGLISH REVIEW FOR THE", "SECURITIES INDUSTRY ESSENTIALS EXAM"]
assert " ".join(SUB_LINES) == cc.SUBTITLE.upper()             # == KDP subtitle (caps on cover)
STRINGS = TITLE_LINES + SUB_LINES + [" ".join(cc.BADGE), cc.AUTHOR]
FOLD_BAND_PX = ccp.FOLD_BAND_PX


LF_FONT = "PlayfairDisplay-LF.ttf"


def lining_font():
    """Playfair's default digits are old-style (the 7 and 9 drop below the
    line). PIL here has no libraqm, so the 'lnum' feature cannot be switched
    on; instead write a local copy whose cmap maps 0-9 to the font's own
    lining glyphs (zero.lf ... nine.lf). Generated once, from the OFL font in
    cover/fonts, used only to rasterise the cover."""
    out = cc.FONTS / LF_FONT
    if not out.is_file():
        from fontTools.ttLib import TTFont
        f = TTFont(str(cc.FONTS / "PlayfairDisplay.ttf"))
        names = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        order = set(f.getGlyphOrder())
        for t in f["cmap"].tables:
            if t.isUnicode():
                for i, n in enumerate(names):
                    if ord("0") + i in t.cmap and f"{n}.lf" in order:
                        t.cmap[ord("0") + i] = f"{n}.lf"
        f.save(str(out))
    return LF_FONT


def pf(size, weight="Regular"):
    return v2.vfont(lining_font(), size, weight)


def fit_spaced(L, s, weight, maxw, em_ls, hi=1600):
    """Largest Playfair size whose width (letter spacing em_ls x size) <= maxw."""
    lo = 8
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if L.width(s, pf(mid, weight), int(em_ls * mid)) <= maxw:
            lo = mid
        else:
            hi = mid
    return pf(lo, weight), int(em_ls * lo)


def split_field(cw, ch, split_y):
    bg = Image.new("RGBA", (cw, ch), NAVY + (255,))
    ImageDraw.Draw(bg).rectangle([0, 0, cw, split_y - 1], fill=WHITE_F + (255,))
    return bg


def dot_grid(d, x0, y0, dx, dy, cols, rows, r, col):
    for i in range(cols):
        for j in range(rows):
            cx, cy = x0 + i * dx, y0 + j * dy
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)


def wave(bg, tw, th, y0, k):
    """Fine curved lines sweeping in from the right edge plus a fading halftone
    dot cloud, light grey on navy, in the lower right. Returns its mask."""
    cw, ch = bg.size
    lay = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ys = np.linspace(y0 + 0.64 * th, ch, 400)
    lw = max(1, round(2.2 * k))
    for i in range(30):
        t = (ys - (y0 + 0.64 * th)) / (ch - (y0 + 0.64 * th))
        s = t * t * (3 - 2 * t)
        x = tw * (1.05 - 0.22 * s - 0.005 * i) + 0.016 * tw * np.sin(5.0 * t + 0.25 * i)
        a = int(200 - 4 * i)
        d.line(list(zip(x, ys)), fill=WAVE + (a,), width=lw)
    # halftone cloud: a diagonal band of dots that grows toward the wave
    step = 0.022 * tw
    for gx in np.arange(0.60 * tw, 1.0 * tw, step):
        for gy in np.arange(y0 + 0.645 * th, y0 + 0.87 * th, step):
            u = (gx / tw - 0.60) / 0.40
            v = ((gy - y0) / th - 0.645) / 0.225
            w = np.clip(1.3 * u - 0.55 * abs(v - 0.45) - 0.15, 0, 1)
            if w < 0.08:
                continue
            r = (1.6 + 3.6 * w) * k * 1.6
            d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=WAVE + (int(90 + 150 * w),))
    bg.alpha_composite(lay)
    return np.asarray(lay.split()[3]) > 0


def assert_clear(L, mask, pad, where):
    h, w = mask.shape
    for lab, (x0, y0, x1, y1), _ in L.items:
        if mask[max(0, y0 - pad):min(h, y1 + pad), max(0, x0 - pad):min(w, x1 + pad)].any():
            raise SystemExit(f"E {where}: decoration under/near text '{lab}'")


# =========================================================================
# FRONT
# =========================================================================
def front_e(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0 = bleed

    def X(f):
        return f * tw

    def Y(f):
        return y0 + f * th

    split = round(Y(SPLIT))
    bg = split_field(cw, ch, split)
    d = ImageDraw.Draw(bg)
    L = Layer((cw, ch))
    m = round(MARGIN_IN * DPI * k)
    xl, xr = round(X(COL_X)), tw - m

    # ---- maroon bar crossing the split
    d.rectangle([round(X(BAR_X)), round(Y(BAR_Y[0])), round(X(BAR_X + BAR_W)), round(Y(BAR_Y[1]))], fill=MAROON)

    # ---- title, bottom-aligned to the split: GUIDE 2027 / EXAM STUDY / SIE
    em = 0.12
    f2, ls2 = min((fit_spaced(L, s, "Regular", (xr - xl) * 0.985, em) for s in TITLE_LINES[1:]),
                  key=lambda t: t[0].size)
    cap2 = L.height("E", f2)
    y3 = split - round(0.050 * th) - cap2
    y2 = y3 - round(0.62 * cap2) - cap2
    room = y2 - round(0.55 * cap2) - Y(0.105)          # SIE cap height may use up to this
    f1, ls1 = fit_spaced(L, "SIE", "Regular", (xr - xl), 0.16, hi=round(min(2.6 * cap2, room) / 0.72))
    cap1 = L.height("E", f1)
    y1 = y2 - round(0.55 * cap2) - cap1
    if y1 < Y(0.085):
        raise SystemExit(f"E: title block runs too high (y1={y1})")
    sie_r, _ = L.text(xl - round(0.02 * cap1), y1, "SIE", f1, INK, ls=ls1, label="title:1")
    L.text(xl, y2, TITLE_LINES[1], f2, INK, ls=ls2, label="title:2")
    L.text(xl, y3, TITLE_LINES[2], f2, INK, ls=ls2, label="title:2")

    # ---- dot grid, upper right (4 x 6), clear of SIE
    gdx = 0.053 * tw
    gx0 = X(0.757)
    dot_grid(d, gx0, Y(0.040), gdx, 0.0385 * TH * k, 4, 5, max(3, 6.5 * k), DOT_DARK)
    grid_bot = Y(0.040) + 4 * 0.0385 * TH * k
    if sie_r + 0.04 * tw > gx0:
        raise SystemExit("E: SIE runs into the dot grid")
    if grid_bot + 0.02 * th > y2:
        raise SystemExit("E: dot grid runs into EXAM STUDY")

    # ---- navy: subtitle (spaced serif caps), author
    fs, lss = fit_spaced(L, max(SUB_LINES, key=len), "Medium", (xr - xl) * 0.90, 0.10, hi=round(64 * k))
    lh = round(L.height("E", fs) * 2.05)
    y = split + round(0.040 * th)
    for i, s in enumerate(SUB_LINES):
        L.text(xl, y, s, fs, ON_NAVY if i < 2 else ON_NAVY_SOFT, ls=lss,
               label="subtitle:1" if i < 2 else "subtitle:2")
        y += lh + (round(0.6 * lh) if i == 1 else 0)
    sub_bot = y
    fa = pf(round(64 * k), "SemiBold")
    ay = max(sub_bot + round(0.040 * th), round(Y(0.640)))
    L.text(xl, ay, cc.AUTHOR, fa, ON_NAVY, ls=round(0.22 * fa.size), label="author")

    # ---- foot mark: 750 / PRACTICE QUESTIONS, centred (true count)
    cx = tw / 2
    fb = pf(round(150 * k), "SemiBold")
    fq = pf(round(48 * k), "Medium")
    lsb, lsq = round(0.10 * fb.size), round(0.24 * fq.size)
    capq = L.height("E", fq)
    qy = Y(1.0) - m - capq
    by = qy - round(0.55 * capq) - L.height("750", fb)
    L.ctext(cx, by, cc.BADGE[0], fb, ON_NAVY, ls=lsb, label="badge:number")
    wp, wq, gap = L.width("PRACTICE", fq, lsq), L.width("QUESTIONS", fq, lsq), round(0.55 * fq.size)
    qx = cx - (wp + gap + wq) / 2
    L.text(qx, qy, "PRACTICE", fq, ON_NAVY_SOFT, ls=lsq, label="badge:practice")
    L.text(qx + wp + gap, qy, "QUESTIONS", fq, ON_NAVY_SOFT, ls=lsq, label="badge:questions")

    # ---- wave, lower right; never under or near type
    wmask = wave(bg, tw, th, y0, k)
    assert_clear(L, wmask, round(30 * k), "front")
    if bleed:
        v2.fold_band(bg, S, 0, FOLD_BAND_PX)
    a_ = np.asarray(bg.convert("RGB"), np.float32)
    L.sibling_nudged = ccp.sibling_guard_all(a_)
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")
    L.artmask = np.zeros((ch, cw), bool)
    return bg, L


# =========================================================================
# BACK (outer bleed on the LEFT, spine fold on the right)
# =========================================================================
def back_e(S, pw, ph, extra=0, top_shift=None):
    th = TH
    tx0 = pw - TW                                   # trimmed left edge of the back

    def Y(f):
        return BLEED + f * th

    split = round(Y(SPLIT))
    bg = split_field(pw, ph, split)
    d = ImageDraw.Draw(bg)
    L = Layer((pw, ph))
    m = round(MARGIN_IN * DPI)
    xl, xr = tx0 + round(COL_X * TW), pw - m
    colw = xr - xl
    d.rectangle([tx0 + round(BAR_X * TW), round(Y(BAR_Y[0])), tx0 + round((BAR_X + BAR_W) * TW),
                 round(Y(BAR_Y[1]))], fill=MAROON)

    # ---- white: kicker, headline, rule, body (block centred in the white area)
    y = Y(0.085) + (top_shift or 0)
    y_top = y
    fk = font("Montserrat-Bold.ttf", 40)
    _, y = L.text(xl, y, cc.BACK_KICK, fk, MAROON, ls=6, label="kicker")
    y += 80
    fh, lsh = min((fit_spaced(L, s, "Regular", colw, 0.08, hi=124) for s in cc.BACK_HEAD), key=lambda t: t[0].size)
    _, y = L.text(xl, y, cc.BACK_HEAD[0], fh, INK, ls=lsh, label="head")
    y += round(0.55 * L.height("E", fh))
    _, y = L.text(xl, y, cc.BACK_HEAD[1], fh, MAROON, ls=lsh, label="head")
    y += 70
    d.rectangle([xl, y, xl + 200, y + 7], fill=MAROON)
    y += 70
    fb = font("Montserrat-Medium.ttf", 50)
    for ln in L.wrap(cc.BACK_BODY, fb, colw):
        L.text(xl, y, ln, fb, INK_SOFT, label="body")
        y += 76
    if y > split - 70:
        raise SystemExit(f"E back: white-area copy overflows the split (y={y}, split={split})")
    if top_shift is None:                       # first pass: measure, then re-render centred
        return back_e(S, pw, ph, extra, top_shift=max(0, ((split - y) - (y_top - BLEED)) // 2))

    # ---- navy: what's inside, bullets, outline line, author
    y = split + 110 + extra
    fi = pf(54, "SemiBold")
    _, y = L.text(xl, y, cc.BACK_INSIDE_HEAD, fi, ON_NAVY, ls=12, label="inside")
    y += 60 + extra
    fbl = font("Montserrat-Medium.ttf", 44)
    for item in cc.BACK_INSIDE:
        d.rectangle([xl, y + 18, xl + 26, y + 22], fill=ON_NAVY_SOFT)
        for ln in v2.balanced_wrap(L, item, fbl, colw - 60):
            L.text(xl + 60, y, ln, fbl, ON_NAVY_SOFT, label="bullet")
            y += 60
        y += 22 + extra // 2
    y += 40 + extra
    fo = pf(48, "Medium")
    oh = L.height("Ag", fo)
    d.rectangle([xl, y - 6, xl + 7, y + oh + 6], fill=ON_NAVY_SOFT)
    _, y = L.text(xl + 40, y, cc.BACK_AUDIENCE, fo, ON_NAVY, label="outline")
    y += 70 + extra
    fa = pf(46, "SemiBold")
    _, y = L.text(xl, y, cc.BACK_AUTHOR, fa, ON_NAVY, ls=12, label="author")

    # ---- disclaimer, bottom-left of the column, clear of the barcode corner
    bz_w = round(cc.BARCODE_ZONE_IN[0] * DPI) + round(cc.BARCODE_INSET_IN * DPI)
    f_d = font("Montserrat-Medium.ttf", 33)
    dis_w = (pw - bz_w - 60) - xl
    dl = L.wrap(cc.BACK_DISCLAIMER, f_d, dis_w)
    dy = BLEED + TH - m - len(dl) * 48 + 12
    bz_top = ph - BLEED - round(cc.BARCODE_INSET_IN * DPI) - round(cc.BARCODE_ZONE_IN[1] * DPI)
    limit = min(dy - 40, bz_top) - 40
    if y > limit:
        raise SystemExit(f"E back: copy overflows (y={y}, limit={limit})")
    L.slack = limit - y
    d.line([(xl, dy - 40), (xl + dis_w, dy - 40)], fill=(78, 86, 100), width=2)
    for ln in dl:
        L.text(xl, dy, ln, f_d, DISC, label="disclaimer")
        dy += 48
    return bg, L


# =========================================================================
# SPINE: navy, spaced serif title, maroon dash, spaced author
# =========================================================================
def spine_e(sw, ph, pages):
    bg = Image.new("RGBA", (sw, ph), NAVY + (255,))
    L = Layer((sw, ph))
    if pages < cc.MIN_PAGES_SPINE_TEXT:
        return bg, L, "no spine text"
    avail = sw - 2 * round(cc.SPINE_FOLD_CLEAR_IN * DPI)
    max_len = ph - 2 * BLEED - 2 * round(0.75 * DPI)
    title, author = cc.SPINE_TITLE, cc.AUTHOR
    size = round(avail * 0.62 / 0.70)                      # cap height ~62% of the usable width
    while True:
        ft, fa = pf(size, "SemiBold"), pf(round(size * 0.66), "Medium")
        lt, la = round(0.16 * size), round(0.24 * fa.size)
        tl, al = L.width(title, ft, lt), L.width(author, fa, la)
        gap = round(0.45 * DPI)
        dash = round(0.40 * DPI)
        total = tl + gap + dash + gap + al
        if total <= max_len and L.height("E", ft) <= avail * 0.66:
            break
        size -= 2
    cap = L.height("E", ft)
    strip = Layer((int(total) + 20, cap + 40))
    strip.text(10, 20, title, ft, ON_NAVY, ls=lt)
    x = 10 + tl + gap
    strip.d.rectangle([x, 20 + cap // 2 - 4, x + dash, 20 + cap // 2 + 4], fill=MAROON)
    x += dash + gap
    strip.text(x, 20 + (cap - L.height("E", fa)) / 2, author, fa, ON_NAVY_SOFT, ls=la)
    rot = strip.im.rotate(-90, expand=True)
    L.im.alpha_composite(rot, ((sw - rot.width) // 2, (ph - rot.height) // 2))
    L.spine_cols = (ON_NAVY, ON_NAVY_SOFT)
    return bg, L, f"spine title Playfair {ft.size}px (cap {cap}px) in {sw}px spine"


STYLE = dict(key="E", name="E. Editorial split: white over deep navy, maroon bar, spaced serif title (user reference)",
             front=front_e, sp_top=NAVY, sp_bot=NAVY, credit=None, strings=STRINGS,
             spine_title=ON_NAVY, spine_author=ON_NAVY_SOFT)


# =========================================================================
# Build + audit
# =========================================================================
def build(pages):
    S = STYLE
    g = cc.geometry(pages)
    W, H, sw, bpw = g["W"], g["H"], g["sw"], g["bpw"]
    if abs(g["w_in"] - cc.KDP_FULL_COVER_IN[0]) > 0.005 or abs(g["h_in"] - cc.KDP_FULL_COVER_IN[1]) > 0.005:
        raise SystemExit(f"geometry {g['w_in']:.4f}x{g['h_in']} != KDP {cc.KDP_FULL_COVER_IN}")
    fbg, fL = front_e(S, TW, TH, BLEED)
    bbg, bL = back_e(S, bpw, H)
    bbg, bL = back_e(S, bpw, H, extra=max(0, (bL.slack - 100) // 7))
    v2.fold_band(bbg, S, bpw - FOLD_BAND_PX, bpw)          # same 20 px fold band as the front
    sbg, sL, snote = spine_e(sw, H, pages)
    img = Image.new("RGBA", (W, H))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for (b, l_, x) in ((bbg, bL, 0), (sbg, sL, bpw), (fbg, fL, bpw + sw)):
        img.paste(b, (x, 0))
        txt.alpha_composite(l_.im.crop((0, 0, min(l_.im.width, W - x), H)), (x, 0))
    sl, sr = bpw, bpw + sw
    bad, ends = cc.verify_wrap(txt.split()[3], W, H, sl, sr)
    fa_ = np.asarray(Image.alpha_composite(img, txt).convert("RGB"), np.float32)
    nudged = ccp.sibling_guard_all(fa_)
    final = Image.fromarray(np.clip(fa_ + 0.5, 0, 255).astype(np.uint8))
    stem = f"{cc.SLUG}-Cover-Wrap"
    final.save(cc.OUT / f"{stem}.png", "PNG", dpi=(DPI, DPI))
    final.save(cc.OUT / f"{stem}.pdf", "PDF", resolution=float(DPI), quality=95)
    print(f"  wrap {W}x{H}px = {W / DPI:.4f} x {H / DPI:.4f} in -> {cc.OUT / (stem + '.pdf')}")
    print(f"  spine {sw}px = {g['spine_in']:.4f} in @ {pages}pp; {snote}")
    info = dict(g=g, fbg=fbg, fL=fL, bbg=bbg, bL=bL, sL=sL, img=img, final=final, bad=bad, ends=ends,
                sl=sl, sr=sr, art=np.zeros((H, W), bool), aa_nudged=nudged)
    ebg, eL = front_e(S, EBOOK_PX[0], EBOOK_PX[1], 0)
    ea = np.asarray(Image.alpha_composite(ebg, eL.im).convert("RGB"), np.float32)
    eL.text_aa_nudged = ccp.sibling_guard_all(ea)
    eim = Image.fromarray(np.clip(ea + 0.5, 0, 255).astype(np.uint8))
    ep = cc.OUT / f"{cc.SLUG}-Cover-eBook.jpg"
    eim.save(ep, "JPEG", quality=94, dpi=(DPI, DPI))
    print(f"  eBook {eim.size} -> {ep} ({ep.stat().st_size / 1e6:.2f} MB)")
    return S, info, (eim, ebg, eL)


def audit(pages):
    S, info, ebook = build(pages)
    r = v2.audit_v2(S, info, ebook)
    r["spine_ends_in_pixels"] = [round(v, 3) for v in ccp.spine_ink_rows(info["final"], info["sl"], info["sr"])]
    ff = np.asarray(Image.alpha_composite(info["fbg"], info["fL"].im).convert("RGB"), np.float32)
    ccp.sibling_guard_all(ff)
    ff = Image.fromarray(np.clip(ff + 0.5, 0, 255).astype(np.uint8))
    saved = ccp.FRONT_STRINGS[:]
    ccp.FRONT_STRINGS[:] = STRINGS                  # front_audit's spelling/banned/placeholder list
    try:
        r["front_wrap"] = ccp.front_audit(S, info["fbg"], info["fL"], TW, TH, BLEED, ff)
        r["front_ebook"] = ccp.front_audit(S, ebook[1], ebook[2], EBOOK_PX[0], EBOOK_PX[1], 0, ebook[0])
    finally:
        ccp.FRONT_STRINGS[:] = saved
    back_copy = ([cc.BACK_KICK] + cc.BACK_HEAD + [cc.BACK_BODY, cc.BACK_INSIDE_HEAD] + cc.BACK_INSIDE
                 + [cc.BACK_AUDIENCE, cc.BACK_AUTHOR])
    low = " ".join(back_copy + STRINGS).lower()
    r["banned_hits"] = [b for b in ccp.BACK_BANNED if (b in low.split() if b.isalnum() else b in low)]
    rendered = [lab for lab, *_ in info["bL"].items + info["fL"].items]
    r["placeholder_hits"] = cc.placeholder_hits() + cc.placeholder_hits(STRINGS + [S["name"]] + rendered)
    r["spelling_unknown"] = sorted(set(cc.spell_check()) - cc.SPELL_OK)
    r["outline_line_on_back"] = "Follows FINRA's published content outline (October 2025)." in back_copy
    r["badge"] = ccp.badge_matches_book()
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
    if r["banned_hits"]: f.append("banned claim")
    if not r["outline_line_on_back"]: f.append("outline line")
    if not r["badge"]["ok"]: f.append("badge count")
    if why: f.append("page count")
    for tag in ("front_wrap", "front_ebook"):
        if r[tag]["AUDIT"] != "ALL PASS": f.append(f"{tag}: {r[tag]['AUDIT']}")
    r["AUDIT"] = "ALL PASS" if not f else "FAIL -> " + ", ".join(f)
    (cc.OUT / "cover-audit-final.json").write_text(json.dumps(r, indent=1, default=str))
    for k_, v in r.items():
        if k_ not in ("contrast", "front_wrap", "front_ebook"):
            print(f"  {k_}: {v}")
    for tag in ("front_wrap", "front_ebook"):
        print(f"  {tag}: {r[tag]['AUDIT']} (min contrast {r[tag]['min_contrast']} at "
              f"{r[tag]['min_contrast_at']}; 150px {r[tag]['px_height_at_150w']})")
    print("AUDIT:", r["AUDIT"])
    return r


def compare_reference():
    """The reference front beside the new paperback front and eBook at the
    same height, plus all three at 150 px wide. Display only."""
    H, pad = 900, 30
    ref = Image.open(REFERENCE).convert("RGB").crop(REF_FRONT_BOX)
    wrap = Image.open(cc.OUT / f"{cc.SLUG}-Cover-Wrap.png").convert("RGB")
    front = wrap.crop((wrap.width - TW - BLEED, BLEED, wrap.width - BLEED, BLEED + TH))
    eb = Image.open(cc.OUT / f"{cc.SLUG}-Cover-eBook.jpg").convert("RGB")
    sc = lambda im, h: im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    items = [("User reference (display only)", sc(ref, H)), ("E paperback front", sc(front, H)),
             ("E eBook", sc(eb, H))]
    thumbs = [(f"{n}, 150 px", im.resize((150, round(150 * im.height / im.width)), Image.LANCZOS))
              for n, im in (("reference", ref), ("paperback", front), ("eBook", eb))]
    W = pad + sum(i.width + pad for _, i in items) + len(thumbs) * (190 + pad)
    sheet = Image.new("RGB", (W, H + 2 * pad + 50), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 18)
    x = pad
    for lab, im in items + thumbs:
        sheet.paste(im, (x, pad))
        d.rectangle([x - 1, pad - 1, x + im.width, pad + im.height], outline=(205, 205, 205))
        d.text((x, pad + im.height + 12), lab, font=f, fill=(40, 40, 44))
        x += max(im.width, 190) + pad
    p = cc.OUT / "cover-E-vs-reference.png"
    sheet.save(p)
    print("  ->", p)


if __name__ == "__main__":
    res = audit(cc.PAGE_COUNT)
    compare_reference()
    raise SystemExit(0 if res["AUDIT"] == "ALL PASS" else 1)
