"""
Cover-concept toolkit for the SIE Exam Study Guide 2027 (SIE Book 1).
CLONED 2026-10-13 from the Phlebotomy Book 1 compose_cover_v2.py (SIE plan
Task 1), kept for Task 23. The style functions below are inherited concept
layouts (A photo, B illustration, C typographic, W wave, P premium, S1-S3
sales) and serve only as technique references: Task 23 builds this book's own
concepts A-D. The title words come from compose_cover.TITLE, and the badge,
exam callout and every sales/kicker string are PLACEHOLDERS, so every style's
audit FAILS ("placeholder copy") until Task 23. No photo or illustration file
is present: a photo or illustration style raises FileNotFoundError until
Task 23 supplies licensed art.

DEPENDENCY: the wave/premium/sales styles draw on cover_waves.py, which SIE
plan Task 1 said not to copy. Until Task 23 brings it in, importing this
module stops with a clear message (see the import below).

    python3 compose_cover_v2.py --style photo   # A: photo band cover (navy + amber)
    python3 compose_cover_v2.py --style illus   # B: licensed illustration on charcoal (serif title)
    python3 compose_cover_v2.py --style type    # C: cobalt full bleed, giant title, section tiles
    python3 compose_cover_v2.py --style all     # all three + output/cover-concepts-compare.png
    python3 compose_cover_v2.py --style wave    # W: code-drawn blue satin waves + gold (cover_waves.py)
    python3 compose_cover_v2.py --style premium # P: light field / royal blue, gold S-curve
    python3 compose_cover_v2.py --style sales   # S1/S2/S3 bestseller-style concepts + output/cover-sales-compare.png
    python3 compose_cover_v2.py --style s1      # one of them (s1 photo hero, s2 color block, s3 hybrid)

Everything KDP-related (geometry, copy constants, the text Layer, spine
layout, zone/edge/spine-end checks, contrast measurement, spelling,
placeholder and page-count checks) is imported from compose_cover.py, so the
concepts are held to the same audit. Two checks are generalised because these
backs are dark, not white:
  * folds: the strip +/-0.0625 in either side of each fold must match the
    spine background row by row (the spine is a vertical gradient here);
  * barcode: the KDP barcode rectangle must hold no text and only plain,
    flat background (KDP prints its own white-backed barcode; no box drawn).
No photo or illustration ever sits under text; type is set on flat color.
"""
import argparse
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

import compose_cover as cc
try:
    import cover_waves as cw_mod
except ImportError as exc:  # not copied at SIE Task 1 (plan); Task 23 brings it in
    raise SystemExit("compose_cover_v2.py needs cover_waves.py, which SIE Task 1 did not copy. "
                     "Copy and retitle it in Task 23 before running the concept styles.") from exc
from compose_cover import (BACK_AUDIENCE, BACK_BODY, BACK_DISCLAIMER, BACK_HEAD, BACK_INSIDE,
                           BACK_INSIDE_HEAD, BACK_KICK, BARCODE_INSET_IN, BARCODE_ZONE_IN, BLEED,
                           COVER, DPI, EBOOK_PX, KDP_BARCODE_IN, KDP_FULL_COVER_IN, KDP_SPINE_IN,
                           MARGIN_IN, OUT, PAGE_COUNT, SLUG, SPINE_END_CLEAR_IN, SUBTITLE, SIBLING_COLOURS,
                           TH, TITLE, TRADEMARK, TW, Layer, contrast_pair, contrast_report, font,
                           geometry, lin_grad, lum, pagecount_mismatch, placeholder_hits, poly_mask,
                           spell_check, verify_wrap)

WHITE = (250, 250, 247)
FOLD_BAND_IN = 0.15          # spine background carried onto front/back at each fold
KICKER = "PLACEHOLDER KICKER (Task 23)"
SUB1, SUB2 = cc.SUB1, cc.SUB2
assert f"{SUB1} {SUB2}" == SUBTITLE
# Balanced two-line break of SUB2 used by the wave and premium layouts.
SUB2_LINES = ["Plain-English Review for the", "Securities Industry Essentials Exam"]
assert " ".join(SUB2_LINES) == SUB2
# Big title words: compose_cover.TITLE[0] split in two (first word, accent word).
TITLE_W1, TITLE_W2 = TITLE[0].split()
CREDIT_B = "PLACEHOLDER cover-art credit (Task 23)"
# Section tiles for the typographic layout (outline section names are facts;
# Task 23 decides use).
SECTIONS = ["CAPITAL MARKETS", "PRODUCTS AND RISKS", "TRADING AND ACCOUNTS", "REGULATORY FRAMEWORK"]
# PLACEHOLDER badge and exam callout until Task 23; the final values must be
# true counts of the built book (750 items; 2 x 75-question exams).
BADGE_NUM = "PLACEHOLDER"
EXAM_CALLOUT = ("PLACEHOLDER", "EXAM CALLOUT", "(Task 23)")


def vfont(name, size, weight=None):
    f = ImageFont.truetype(str(cc.FONTS / name), max(8, int(size)))
    if weight:
        f.set_variation_by_name(weight)
    return f


def fit(L, s, make, maxw, hi=1400, ls=0):
    """Largest size (via make(size)) whose width <= maxw."""
    lo = 8
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if L.width(s, make(mid), ls) <= maxw:
            lo = mid
        else:
            hi = mid
    return make(lo)


def vgrad(size, top, bot):
    return lin_grad(size, (0, 0), (0, size[1]), top, bot)


def fold_band(bg, S, x0, x1):
    """Paint the spine's own vertical gradient on columns x0..x1 (fold drift zone)."""
    w, h = bg.size
    bg.paste(vgrad((x1 - x0, h), S["sp_top"], S["sp_bot"]), (x0, 0))


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


# =========================================================================
# A. PHOTO: navy title band / real photo / navy subtitle band
# =========================================================================
PHOTO_A = COVER / "front-art-A.jpg"
PHOTO_A_TOP = 2250            # source y where the crop starts (well below the chin)
_photo_cache = {}


def photo_crop(w, h):
    """Crop front-art-A.jpg to aspect w:h from PHOTO_A_TOP, grade it a little
    bluer and resize down to w x h."""
    if "src" not in _photo_cache:
        a = np.asarray(Image.open(PHOTO_A).convert("RGB")).astype(np.float32)
        a[..., 1] *= 0.90                       # pull green: steel-teal wall -> navy
        a[..., 0] *= 0.94
        a = np.clip((a - 128) * 1.06 + 128 - 4, 0, 255)
        _photo_cache["src"] = Image.fromarray(a.astype(np.uint8))
    src = _photo_cache["src"]
    sw_, sh_ = src.size
    cw_ = sw_
    ch_ = round(cw_ * h / w)
    if PHOTO_A_TOP + ch_ > sh_:                 # too tall: narrow the crop instead
        ch_ = sh_ - PHOTO_A_TOP
        cw_ = round(ch_ * w / h)
    x0 = max(0, min(sw_ - cw_, round(sw_ * 0.40 - cw_ / 2)))
    crop = src.crop((x0, PHOTO_A_TOP, x0 + cw_, PHOTO_A_TOP + ch_))
    assert crop.width >= w, "photo would be upsampled"
    return crop.resize((w, h), Image.LANCZOS)


def front_photo(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), S["band_top"], S["band_bot"])

    # ---- top band: kicker, title line 1, title line 2 (centered)
    y = y0 + round(0.62 * DPI * k)
    fk = font("Montserrat-Bold.ttf", 46 * k)
    _, y = L.ctext(cx, y, KICKER, fk, S["acc"], ls=int(12 * k), label="kicker")
    y += int(70 * k)
    f1 = fit(L, TITLE[0], lambda s: font("Montserrat-Black.ttf", s), colw * 0.86, ls=-int(4 * k))
    _, y = L.ctext(cx, y, TITLE[0], f1, WHITE, ls=-int(4 * k), label="title:1")
    y += int(60 * k)
    f2 = fit(L, TITLE[1], lambda s: font("Montserrat-Black.ttf", s), colw * 0.86, ls=int(14 * k))
    _, y = L.ctext(cx, y, TITLE[1], f2, S["acc"], ls=int(14 * k), label="title:2")
    title_bot = y

    # ---- bottom band: rule, subtitle, author
    fa = font("Montserrat-Bold.ttf", 54 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    fs1 = font("Montserrat-Black.ttf", 80 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 62 * k)
    s2 = L.wrap(SUB2, fs2, colw * 0.92)
    lh2 = int(L.height("Ag", fs2) + 22 * k)
    sub_h = L.height(SUB1, fs1) + int(30 * k) + len(s2) * lh2
    sub_top = ay - int(110 * k) - sub_h
    band_top = sub_top - int(120 * k)          # photo ends here

    # ---- photo between the bands, feathered into the top band
    ptop = title_bot + int(110 * k)
    ph_ = band_top - ptop
    photo = photo_crop(cw, ph_).convert("RGBA")
    feather = int(0.09 * th)
    al = np.full((ph_, cw), 255, np.float32)
    al[:feather] *= smooth(np.linspace(0, 1, feather))[:, None]
    photo.putalpha(Image.fromarray(al.astype(np.uint8)))
    bg.alpha_composite(photo, (0, ptop))
    d = ImageDraw.Draw(bg)
    d.rectangle([0, band_top, cw, band_top + max(3, int(10 * k))], fill=S["acc"])
    d.rectangle([0, band_top + max(3, int(10 * k)) + 1, cw, ch], fill=S["band_bot"])

    y = sub_top
    _, y = L.ctext(cx, y, SUB1, fs1, WHITE, label="subtitle:1")
    y += int(30 * k)
    for ln in s2:
        L.ctext(cx, y, ln, fs2, S["body"], label="subtitle:2")
        y += lh2
    L.d.rectangle([cx - int(60 * k), ay - int(56 * k), cx + int(60 * k), ay - int(46 * k)], fill=S["acc"])
    L.ctext(cx, ay, cc.AUTHOR, fa, WHITE, ls=int(18 * k), label="author")
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


# =========================================================================
# B. ILLUSTRATION: licensed illustration on charcoal, serif title
# =========================================================================
HEART_B = COVER / "front-art-B-heart.png"


def cutout_white(path):
    """White background -> transparent (only white connected to the border),
    with color-to-alpha on a 3 px fringe so no white halo shows on dark."""
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    white = a.min(2) > 247
    lab, _ = ndimage.label(white)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bgm = np.isin(lab, edge[edge > 0])
    fringe = ndimage.binary_dilation(bgm, iterations=3) & ~bgm
    alpha = np.where(bgm, 0.0, 1.0).astype(np.float32)
    est = np.clip((255 - a.min(2)) / 160.0, 0, 1)
    alpha[fringe] = est[fringe]
    al = alpha[..., None]
    col = np.where(al > 0.02, (a - 255 * (1 - al)) / np.maximum(al, 0.02), 0)
    out = np.dstack([np.clip(col, 0, 255), alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


_heart = {}


def heart_rgba():
    if "im" not in _heart:
        im = cutout_white(HEART_B)
        _heart["im"] = im.crop(im.getbbox())
    return _heart["im"]


def front_illus(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), S["sp_top"], S["sp_bot"])

    # ---- title: serif title line 1, letterspaced line 2, thin rule
    y = y0 + round(0.66 * DPI * k)
    w1, w2 = TITLE[0].split()                 # two title words, set with a wider word gap
    mk = lambda s: vfont("PlayfairDisplay.ttf", s, "Black")
    wgap = lambda f: L.width("n", f) * 0.6
    lo, hi = 8, 1400
    while hi - lo > 1:
        mid = (lo + hi) // 2
        f_ = mk(mid)
        lo, hi = (mid, hi) if L.width(w1, f_) + wgap(f_) + L.width(w2, f_) <= colw * 0.88 else (lo, mid)
    f1 = mk(lo)
    tot = L.width(w1, f1) + wgap(f1) + L.width(w2, f1)
    x1 = cx - tot / 2
    L.text(x1, y, w1, f1, WHITE, label="title:1a")
    _, y = L.text(x1 + L.width(w1, f1) + wgap(f1), y, w2, f1, WHITE, label="title:1b")
    y += int(78 * k)
    ls2 = int(30 * k)
    f2 = fit(L, TITLE[1], lambda s: font("Montserrat-Bold.ttf", s), colw * 0.80, ls=ls2)
    _, y = L.ctext(cx, y, TITLE[1], f2, S["acc"], ls=ls2, label="title:2")
    title_bot = y

    # ---- bottom: subtitle + author
    fa = font("Montserrat-SemiBold.ttf", 52 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    fs1 = font("Montserrat-Bold.ttf", 78 * k)
    fs2 = font("Montserrat-Medium.ttf", 60 * k)
    s2 = L.wrap(SUB2, fs2, colw * 0.90)
    lh2 = int(L.height("Ag", fs2) + 22 * k)
    sub_h = L.height(SUB1, fs1) + int(28 * k) + len(s2) * lh2
    sub_top = ay - int(150 * k) - sub_h

    # ---- heart, centered in the gap, with a warm glow behind it
    gap_top, gap_bot = title_bot + int(120 * k), sub_top - int(150 * k)
    hr = heart_rgba()
    hh = gap_bot - gap_top
    hw = round(hr.width * hh / hr.height)
    if hw > colw * 0.80:
        hw = int(colw * 0.80)
        hh = round(hr.height * hw / hr.width)
    assert hr.height >= hh, "illustration would be upsampled"
    heart = hr.convert("RGBa").resize((hw, hh), Image.LANCZOS).convert("RGBA")
    hx, hy = round(cx - hw / 2), round((gap_top + gap_bot) / 2 - hh / 2)
    gcx, gcy = cx, hy + hh * 0.55
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    r = np.hypot(xx - gcx, (yy - gcy) * 0.92) / (0.62 * tw)
    g = (np.clip(1 - r, 0, 1) ** 2.2)[..., None]
    base = np.asarray(bg).astype(np.float32)
    base[..., :3] = base[..., :3] * (1 - g * 0.85) + np.array(S["glow"], np.float32) * g * 0.85
    bg = Image.fromarray(base.astype(np.uint8), "RGBA")
    shadow = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    sh_a = heart.split()[3].point(lambda v: v * 0.55)
    shadow.paste(Image.new("RGBA", heart.size, (0, 0, 0, 255)), (hx + int(18 * k), hy + int(30 * k)), sh_a)
    bg.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(28 * k)))
    bg.alpha_composite(heart, (hx, hy))
    L.art = (heart.split()[3], (hx, hy))

    y = sub_top
    L.d.rectangle([cx - int(70 * k), y - int(70 * k), cx + int(70 * k), y - int(62 * k)], fill=S["acc"])
    _, y = L.ctext(cx, y, SUB1, fs1, WHITE, label="subtitle:1")
    y += int(28 * k)
    for ln in s2:
        L.ctext(cx, y, ln, fs2, S["body"], label="subtitle:2")
        y += lh2
    L.ctext(cx, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


# =========================================================================
# C. TYPOGRAPHIC: cobalt full bleed, giant title, domain tiles
# =========================================================================
def icon(d, key, cx, cy, s, c1, c2):
    """Simple code-drawn section icons inside a box of side s centered at (cx, cy)."""
    h = s / 2
    w = max(3, int(s * 0.075))
    if key == "MATH":                       # plus, minus, times, divide in a 2x2
        q = s * 0.22
        for (ox, oy), kind in zip(((-1, -1), (1, -1), (-1, 1), (1, 1)), "+-x/"):
            x, y = cx + ox * s * 0.25, cy + oy * s * 0.25
            if kind in "+-":
                d.rectangle([x - q, y - w / 2, x + q, y + w / 2], fill=c1 if kind == "+" else c2)
            if kind == "+":
                d.rectangle([x - w / 2, y - q, x + w / 2, y + q], fill=c1)
            if kind == "x":
                d.line([(x - q * .8, y - q * .8), (x + q * .8, y + q * .8)], fill=c2, width=w)
                d.line([(x - q * .8, y + q * .8), (x + q * .8, y - q * .8)], fill=c2, width=w)
            if kind == "/":
                d.rectangle([x - q, y - w / 2, x + q, y + w / 2], fill=c1)
                for oy2 in (-q * .62, q * .62):
                    d.ellipse([x - w * .7, y + oy2 - w * .7, x + w * .7, y + oy2 + w * .7], fill=c1)
    elif key == "READING":                  # open book
        d.polygon([(cx, cy - h * .45), (cx - h * .95, cy - h * .62), (cx - h * .95, cy + h * .5), (cx, cy + h * .68)], fill=c1)
        d.polygon([(cx, cy - h * .45), (cx + h * .95, cy - h * .62), (cx + h * .95, cy + h * .5), (cx, cy + h * .68)], fill=c2)
        for i in range(3):
            yy = cy - h * .2 + i * h * .24
            d.line([(cx - h * .78, yy - h * .1), (cx - h * .16, yy + h * .02)], fill=(255, 255, 255), width=max(2, w // 2))
            d.line([(cx + h * .16, yy + h * .02), (cx + h * .78, yy - h * .1)], fill=(255, 255, 255), width=max(2, w // 2))
    elif key == "VOCABULARY":               # speech bubble with lines
        d.rounded_rectangle([cx - h * .9, cy - h * .7, cx + h * .9, cy + h * .4], radius=h * .3, fill=c1)
        d.polygon([(cx - h * .45, cy + h * .35), (cx - h * .1, cy + h * .35), (cx - h * .55, cy + h * .8)], fill=c1)
        for i, ln in enumerate((1.0, .7)):
            yy = cy - h * .32 + i * h * .36
            d.rounded_rectangle([cx - h * .55, yy - w / 2, cx - h * .55 + h * 1.1 * ln, yy + w / 2], radius=w / 2, fill=(255, 255, 255))
        d.ellipse([cx + h * .45, cy - h * .95, cx + h * .95, cy - h * .45], fill=c2)
    elif key == "GRAMMAR":                  # pencil
        L_, t = h * 2.1, h * .46
        pts = [(-L_ / 2, -t / 2), (L_ / 2 - t, -t / 2), (L_ / 2, 0), (L_ / 2 - t, t / 2), (-L_ / 2, t / 2)]
        ang = np.radians(-45)
        rot = [(cx + x * np.cos(ang) - y * np.sin(ang), cy + x * np.sin(ang) + y * np.cos(ang)) for x, y in pts]
        d.polygon(rot, fill=c1)
        tip = [(L_ / 2 - t * .45, -t * .22), (L_ / 2, 0), (L_ / 2 - t * .45, t * .22)]
        d.polygon([(cx + x * np.cos(ang) - y * np.sin(ang), cy + x * np.sin(ang) + y * np.cos(ang)) for x, y in tip], fill=c2)
        er = [(-L_ / 2, -t / 2), (-L_ / 2 + t * .7, -t / 2), (-L_ / 2 + t * .7, t / 2), (-L_ / 2, t / 2)]
        d.polygon([(cx + x * np.cos(ang) - y * np.sin(ang), cy + x * np.sin(ang) + y * np.cos(ang)) for x, y in er], fill=c2)
    elif key == "BIOLOGY":                  # cell: membrane, nucleus, organelles
        d.ellipse([cx - h * .95, cy - h * .78, cx + h * .95, cy + h * .78], fill=(200, 212, 250), outline=c1, width=w)
        d.ellipse([cx - h * .38, cy - h * .34, cx + h * .30, cy + h * .34], fill=c1)
        d.ellipse([cx - h * .14, cy - h * .12, cx + h * .06, cy + h * .08], fill=c2)
        for ox, oy, r_ in ((-.62, .22, .10), (.55, -.32, .09), (.58, .30, .12), (-.5, -.4, .08), (.1, .55, .08)):
            d.ellipse([cx + h * ox - h * r_, cy + h * oy - h * r_, cx + h * ox + h * r_, cy + h * oy + h * r_], fill=c2)
    elif key == "CHEMISTRY":                # flask with liquid
        neck = h * .2
        d.polygon([(cx - neck, cy - h * .85), (cx + neck, cy - h * .85), (cx + neck, cy - h * .25),
                   (cx + h * .78, cy + h * .78), (cx - h * .78, cy + h * .78), (cx - neck, cy - h * .25)], fill=c1)
        d.polygon([(cx - h * .43, cy + h * .22), (cx + h * .43, cy + h * .22), (cx + h * .66, cy + h * .62),
                   (cx - h * .66, cy + h * .62)], fill=c2)
        d.rectangle([cx - neck * 1.5, cy - h * .95, cx + neck * 1.5, cy - h * .82], fill=c1)
    elif key == "A&P":                      # heart with a pulse line
        r_ = h * .42
        d.ellipse([cx - 2 * r_ * .98, cy - h * .65, cx, cy - h * .65 + 2 * r_], fill=c2)
        d.ellipse([cx, cy - h * .65, cx + 2 * r_ * .98, cy - h * .65 + 2 * r_], fill=c2)
        d.polygon([(cx - 2 * r_ * .93, cy - h * .65 + r_ * 1.25), (cx + 2 * r_ * .93, cy - h * .65 + r_ * 1.25), (cx, cy + h * .85)], fill=c2)
        pl = [(cx - h * .95, cy), (cx - h * .4, cy), (cx - h * .22, cy - h * .35), (cx, cy + h * .3),
              (cx + h * .18, cy - h * .12), (cx + h * .32, cy), (cx + h * .95, cy)]
        d.line(pl, fill=(255, 255, 255), width=max(3, int(w * 1.1)), joint="curve")


def front_type(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    xl = m
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), S["sp_top"], S["sp_bot"])
    # faint dot grid across the upper field (art only; type sits on flat color)
    dots = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    dd = ImageDraw.Draw(dots)
    step, rr = int(64 * k), max(2, int(5 * k))
    for yy in range(int(y0 + 0.1 * th), int(y0 + 0.97 * th), step):
        for xx in range(int(0.30 * DPI * k) + bleed * 0 + int(FOLD_BAND_IN * DPI) + step, cw, step):
            dd.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], fill=S["dot"])
    bg.alpha_composite(dots)
    # a big quarter-circle arc bleeding off the top-right corner
    arc = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ad = ImageDraw.Draw(arc)
    R = int(0.62 * tw)
    ad.ellipse([cw - R, -R, cw + R, R], fill=S["arc"])
    bg.alpha_composite(arc)

    # ---- title: word 1 + word 2 (word 2 in lime), giant Anton; line 2 beneath
    y = y0 + round(0.60 * DPI * k)
    fk = font("Montserrat-Bold.ttf", 44 * k)
    _, y = L.text(xl, y, KICKER, fk, S["acc"], ls=int(12 * k), label="kicker")
    y += int(64 * k)
    fT = fit(L, TITLE[0], lambda s: font("Anton-Regular.ttf", s), colw, ls=int(10 * k))
    wh = L.width(TITLE_W1 + " ", fT, int(10 * k)) + int(10 * k)
    ty = y
    L.text(xl, ty, TITLE_W1, fT, WHITE, ls=int(10 * k), label="title:1")
    _, y = L.text(xl + wh, ty, TITLE_W2, fT, S["acc"], ls=int(10 * k), label="title:2")
    y += int(56 * k)
    f2 = fit(L, TITLE[1], lambda s: font("Montserrat-Black.ttf", s), colw, ls=int(22 * k))
    _, y = L.text(xl, y, TITLE[1], f2, WHITE, ls=int(22 * k), label="title:2")
    title_bot = y

    # ---- bottom: author, subtitle
    fa = font("Montserrat-Bold.ttf", 54 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    fs1 = font("Montserrat-Black.ttf", 80 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 60 * k)
    s2 = L.wrap(SUB2, fs2, colw)
    lh2 = int(L.height("Ag", fs2) + 22 * k)
    sub_h = L.height(SUB1, fs1) + int(28 * k) + len(s2) * lh2
    sub_top = ay - int(140 * k) - sub_h

    # ---- 7 tiles: 4 + 3, centered in the gap
    gap = int(44 * k)
    tw_ = (colw - 3 * gap) / 4
    lab_f = fit(L, "VOCABULARY", lambda s: font("Montserrat-Bold.ttf", s), tw_ * 0.84, hi=int(60 * k))
    lab_h = L.height("VOCABULARY", lab_f)
    th_ = min(tw_ * 1.22, ((sub_top - int(150 * k)) - (title_bot + int(150 * k)) - gap) / 2)
    grid_h = 2 * th_ + gap
    gy = (title_bot + int(150 * k) + sub_top - int(150 * k)) / 2 - grid_h / 2
    td = ImageDraw.Draw(bg)
    for i, name in enumerate(SECTIONS):
        row, col = divmod(i, 4)
        n_row = 4 if row == 0 else 3
        x = xl + (colw - (n_row * tw_ + (n_row - 1) * gap)) / 2 + col * (tw_ + gap)
        y_ = gy + row * (th_ + gap)
        td.rounded_rectangle([x, y_, x + tw_, y_ + th_], radius=int(26 * k), fill=S["tile"])
        isz = min(tw_, th_) * 0.50
        icx, icy = x + tw_ / 2, y_ + (th_ - lab_h - int(34 * k)) * 0.48
        icon(td, name, icx, icy, isz, S["icon1"], S["icon2"])
        L.ctext(x + tw_ / 2, y_ + th_ - int(34 * k) - lab_h, name, lab_f, S["tile_ink"], label=f"tile:{name}")

    y = sub_top
    _, y = L.text(xl, y, SUB1, fs1, S["acc"], label="subtitle:1")
    y += int(28 * k)
    for ln in s2:
        L.text(xl, y, ln, fs2, WHITE, label="subtitle:2")
        y += lh2
    L.d.rectangle([xl, ay - int(52 * k), xl + int(110 * k), ay - int(42 * k)], fill=S["acc"])
    L.text(xl, ay, cc.AUTHOR, fa, WHITE, ls=int(18 * k), label="author")
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


# =========================================================================
# W. WAVE: original code-drawn satin waves (royal blue + gold) around a
# white center and a thin gold frame; serif title. See cover_waves.py.
# =========================================================================
WAVE_FRAME = (0.135, 0.185, 0.865, 0.840)     # trim-relative u0, v0, u1, v1
PHOTO_W = COVER / "front-art-W.jpg"           # Unsplash YgY1ITp8PMM, see cover/front-art-W-SOURCE.txt
PHOTO_W_U = (0.175, 0.825)                     # photo sits inside the gold frame (0.04 inset)
PHOTO_W_FOCUS = (0.60, 0.40)                   # hand + stethoscope, as a fraction of the source
TEXT_ART_PAD = 24                              # px of clear field required around every text box


def assert_text_clear(L, cover, where):
    """No wave, shadow, gold line, frame or photo may touch any text box (+ pad)."""
    for lab, (x0, y0, x1, y1), _ in L.items:
        p = TEXT_ART_PAD
        reg = cover[max(0, y0 - p):y1 + p, max(0, x0 - p):x1 + p]
        if reg.size and reg.max() > 0.02:
            raise SystemExit(f"W {where}: artwork under text '{lab}' (coverage {reg.max():.2f})")


_photo_w = {}


def photo_w_crop(w, h):
    """Largest crop of the source at aspect w:h, centered as near the focus as
    the edges allow, downsampled (never upsampled) to w x h."""
    if "src" not in _photo_w:
        _photo_w["src"] = Image.open(PHOTO_W).convert("RGB")
    src = _photo_w["src"]
    sw_, sh_ = src.size
    cw_, ch_ = sw_, round(sw_ * h / w)
    if ch_ > sh_:
        ch_, cw_ = sh_, round(sh_ * w / h)
    fx, fy = PHOTO_W_FOCUS
    x0 = int(min(max(fx * sw_ - cw_ / 2, 0), sw_ - cw_))
    y0 = int(min(max(fy * sh_ - ch_ / 2, 0), sh_ - ch_))
    assert cw_ >= w and ch_ >= h, "photo would be upsampled"
    return src.crop((x0, y0, x0 + cw_, y0 + ch_)).resize((w, h), Image.LANCZOS)


def front_wave(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0 = bleed
    cx = tw / 2
    L = Layer((cw, ch))
    fu0, fv0, fu1, fv1 = WAVE_FRAME
    inner = (fu1 - fu0) * tw
    d = ImageDraw.Draw(L.im)
    gold = S["acc_gold"]

    # ---- top of the frame: title, ornament, line 2
    mk = lambda s: vfont("PlayfairDisplay.ttf", s, "Black")
    w1, w2 = TITLE[0].split()
    wgap = lambda f: L.width("n", f) * 0.55
    lo, hi = 8, 1400
    while hi - lo > 1:
        mid = (lo + hi) // 2
        f_ = mk(mid)
        lo, hi = (mid, hi) if L.width(w1, f_) + wgap(f_) + L.width(w2, f_) <= inner * 0.70 else (lo, mid)
    f1 = mk(lo)
    y = y0 + (fv0 + 0.050) * th
    tot = L.width(w1, f1) + wgap(f1) + L.width(w2, f1)
    x1 = cx - tot / 2
    L.text(x1, y, w1, f1, S["ink"], label="title:1a")
    _, y = L.text(x1 + L.width(w1, f1) + wgap(f1), y, w2, f1, S["ink"], label="title:1b")
    orn_h = int(130 * k)
    oy = y + orn_h / 2
    half, gapd, r = int(300 * k), int(40 * k), int(15 * k)
    for sgn in (-1, 1):
        xa, xb = cx + sgn * gapd, cx + sgn * (gapd + half)
        d.polygon([(xa, oy - max(2, 3 * k)), (xb, oy), (xa, oy + max(2, 3 * k))], fill=gold)
    d.polygon([(cx, oy - r), (cx + r, oy), (cx, oy + r), (cx - r, oy)], fill=gold)
    y += orn_h
    ls2 = int(26 * k)
    f2 = fit(L, TITLE[1], lambda s: font("Montserrat-SemiBold.ttf", s), inner * 0.58, ls=ls2)
    _, y = L.ctext(cx, y, TITLE[1], f2, S["acc"], ls=ls2, label="title:2")
    photo_top = y + int(120 * k)

    # ---- bottom of the frame (built upward): author, gold rule, subtitle
    fa = font("Montserrat-SemiBold.ttf", 48 * k)
    ah = L.height("E", fa)
    ay = y0 + (fv1 - 0.040) * th - ah
    d.rectangle([cx - int(60 * k), ay - int(62 * k), cx + int(60 * k), ay - int(56 * k)], fill=gold)
    L.ctext(cx, ay, cc.AUTHOR, fa, S["ink"], ls=int(22 * k), label="author")
    fs1 = vfont("PlayfairDisplay.ttf", 70 * k, "Bold")
    fs2 = font("Montserrat-Medium.ttf", 52 * k)
    s2 = SUB2_LINES
    lh2 = int(L.height("Ag", fs2) + 22 * k)
    sub_h = L.height(SUB1, fs1) + int(30 * k) + len(s2) * lh2
    y = ay - int(130 * k) - sub_h
    photo_bot = y - int(100 * k)
    _, y = L.ctext(cx, y, SUB1, fs1, S["ink"], label="subtitle:1")
    y += int(30 * k)
    for ln in s2:
        L.ctext(cx, y, ln, fs2, S["body"], label="subtitle:2")
        y += lh2

    # ---- art: field, frame, photo, then the waves over the photo's corners
    C = cw_mod.Canvas(cw, ch, tw, th, 0, y0)
    C.background()
    C.gold_frame(*WAVE_FRAME, width=6)
    pu0, pu1 = PHOTO_W_U
    pv0, pv1 = (photo_top - y0) / th, (photo_bot - y0) / th
    px0, px1 = round(pu0 * tw), round(pu1 * tw)
    py0, py1 = round(y0 + pv0 * th), round(y0 + pv1 * th)
    pv0, pv1 = (py0 - y0) / th, (py1 - y0) / th
    photo_a = C.photo(photo_w_crop(px1 - px0, py1 - py0), pu0, pv0, pu1, pv1, shadow=0.24, sigma=14)
    cw_mod.front_waves(C)
    assert_text_clear(L, C.cover, "front")
    L.art = (Image.fromarray((photo_a > 0.5).astype(np.uint8) * 255, "L"), (0, 0))
    L.photo_box = (px0, py0, px1, py1)
    bg = C.rgba()
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


def back_bg_wave(S, pw, ph):
    """Mirrored, quieter waves (drawn in front orientation, then flipped so the
    spine-side group sits at the fold) on a near-flat pale field."""
    C = cw_mod.Canvas(pw, ph, TW, TH, 0, BLEED)
    C.background(edge=S["back_field"], flat=True)
    cw_mod.back_waves(C)
    bg = C.rgba().transpose(Image.FLIP_LEFT_RIGHT)
    cover = C.cover[:, ::-1]
    return bg, cover


# =========================================================================
# S1/S2/S3: "sales" concepts in the test-prep bestseller idiom (2026-10-06,
# after the user rejected W as amateur). Huge condensed exam name across the
# top, saturated navy/royal blocks, a gold starburst badge carrying the key
# number, solid bands under every line of type, Montserrat/Anton only.
#   S1  photo hero: navy title block, gold STUDY GUIDE band, large studio
#       photo (Pexels 39556768), badge, navy subtitle band
#   S2  color block: no photo; navy-to-royal field, checklist, badge, one
#       tapered gold swoosh above the subtitle block
#   S3  hybrid: navy type half, gold swoosh divider, keyed photo half
#       (Pexels 5430213, wall re-backed in royal blue), badge at the seam
# Photos: see cover/front-art-S1-SOURCE.txt and front-art-S3-SOURCE.txt.
# =========================================================================
NAVY_S = (11, 28, 78)
NAVY_DEEP = (6, 16, 48)
ROYAL_S = (26, 74, 186)
ROYAL_LIGHT = (52, 108, 214)
GOLD_S = (250, 196, 32)
GOLD_HI = (255, 224, 40)            # blue channel kept low: no gradient step comes
GOLD_LO = (230, 160, 0)             # within 24 of a sibling cover's gold (246,186,56). Gold
                                    # only ever touches navy/royal (a gold-white or gold-light
                                    # edge blends through that gold), hence the navy rim.
KICKER_S = "PLACEHOLDER SALES KICKER (Task 23)"
BADGE_S = (BADGE_NUM, "PRACTICE", "QUESTIONS")       # true count at Task 23 (600 chapter + 2 x 75)
CHECKS_S = ["PLACEHOLDER checklist line (Task 23; true claims only)"]
SALES_STRINGS = [KICKER_S, " ".join(BADGE_S)] + CHECKS_S
PHOTO_PAD = 30                      # px of clear, photo-free field around every text box


def poly_alpha(size, polys, ss=4):
    """Anti-aliased L mask of the filled polygons (supersampled in their bbox only)."""
    xs = [p[0] for poly in polys for p in poly]
    ys = [p[1] for poly in polys for p in poly]
    x0, y0 = max(0, int(min(xs)) - 2), max(0, int(min(ys)) - 2)
    x1, y1 = min(size[0], int(max(xs)) + 3), min(size[1], int(max(ys)) + 3)
    full = Image.new("L", size, 0)
    if x1 <= x0 or y1 <= y0:
        return full
    m = Image.new("L", ((x1 - x0) * ss, (y1 - y0) * ss), 0)
    d = ImageDraw.Draw(m)
    for poly in polys:
        d.polygon([((x - x0) * ss, (y - y0) * ss) for x, y in poly], fill=255)
    full.paste(m.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    return full


def circle_pts(cx, cy, r, n=360):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return list(zip(cx + r * np.cos(t), cy + r * np.sin(t)))


def star_pts(cx, cy, r_out, r_in, n):
    t = np.linspace(-np.pi / 2, 1.5 * np.pi, 2 * n, endpoint=False)
    r = np.where(np.arange(2 * n) % 2 == 0, r_out, r_in)
    return list(zip(cx + r * np.cos(t), cy + r * np.sin(t)))


def put(bg, mask, fill):
    """Composite a color (tuple) or an RGBA image through an L mask."""
    src = Image.new("RGBA", bg.size, tuple(fill) + (255,)) if isinstance(fill, tuple) else fill
    bg.paste(src, (0, 0), mask)


def gold_fill(size, box):
    """Diagonal metallic gold across box (light top-left, deep bottom-right)."""
    x0, y0, x1, y1 = box
    return lin_grad(size, (x0, y0), (x1, y1), GOLD_HI, GOLD_LO)


def shadow(bg, mask, dx, dy, blur, opacity, col=(2, 8, 26)):
    sh = Image.new("L", bg.size, 0)
    sh.paste(mask, (int(dx), int(dy)))
    sh = sh.filter(ImageFilter.GaussianBlur(float(blur))).point(lambda v: int(v * opacity))
    put(bg, sh, col)


def badge(bg, L, cx, cy, R, k, lines=BADGE_S):
    """Gold starburst: white rim, gold body, navy hairline ring, 3 navy lines."""
    rays = 26
    outer = star_pts(cx, cy, R, R * 0.885, rays)
    shadow(bg, poly_alpha(bg.size, [outer]), 0.03 * R, 0.05 * R, 0.05 * R, 0.55)
    put(bg, poly_alpha(bg.size, [outer]), WHITE)
    put(bg, poly_alpha(bg.size, [star_pts(cx, cy, R * 0.962, R * 0.850, rays)]), NAVY_S)
    body = star_pts(cx, cy, R * 0.935, R * 0.826, rays)
    put(bg, poly_alpha(bg.size, [body]), gold_fill(bg.size, (cx - R, cy - R, cx + R, cy + R)))
    ring = poly_alpha(bg.size, [circle_pts(cx, cy, R * 0.775)])
    hole = poly_alpha(bg.size, [circle_pts(cx, cy, R * 0.775 - max(2, 6 * k))])
    put(bg, Image.fromarray(np.clip(np.asarray(ring, np.int16) - np.asarray(hole, np.int16), 0, 255)
                            .astype(np.uint8)), NAVY_S)
    big, l2, l3 = lines
    fb = fit(L, big, lambda s: font("Montserrat-Black.ttf", s), R * 1.00)
    fs = fit(L, l3, lambda s: font("Montserrat-Black.ttf", s), R * 1.08)
    gap = int(0.05 * R)
    hb, hs = L.height(big, fb), L.height(l3, fs)
    y = cy - (hb + 2 * hs + 2 * gap) / 2
    _, y = L.ctext(cx, y, big, fb, NAVY_S, label="badge:number")
    for s in (l2, l3):
        _, y = L.ctext(cx, y + gap, s, fs, NAVY_S, label="badge:" + s.lower())
    # every badge glyph box must sit inside the navy ring
    for lab, (x0, y0, x1, y1), _ in L.items:
        if lab.startswith("badge:"):
            far = max(np.hypot(x - cx, yy - cy) for x in (x0, x1) for yy in (y0, y1))
            assert far < R * 0.76, f"{lab} touches the badge ring ({far / R:.2f} R)"


def check_item(bg, L, x, y, s, f, k, col=WHITE, maxw=None):
    """Gold disc with a navy tick, then the item (wrapped). Returns the next y."""
    cap = L.height("E", f)
    r = cap * 0.78
    ccx, ccy = x + r, y + cap / 2
    put(bg, poly_alpha(bg.size, [circle_pts(ccx, ccy, r)]), gold_fill(bg.size, (ccx - r, ccy - r, ccx + r, ccy + r)))
    w = r * 0.30
    tick = [(ccx - r * 0.50, ccy + r * 0.02), (ccx - r * 0.14, ccy + r * 0.40), (ccx + r * 0.52, ccy - r * 0.38)]
    d = ImageDraw.Draw(bg)
    d.line(tick, fill=NAVY_S, width=max(2, int(w)), joint="curve")
    tx = x + 2 * r + int(34 * k)
    lines = balanced_wrap(L, s, f, maxw - (tx - x)) if maxw else [s]
    lh = int(cap * 1.85)
    for i, ln in enumerate(lines):
        L.text(tx, y + i * lh, ln, f, col, label="check:" + s[:18])
    return y + len(lines) * lh


def rpill(bg, box, r, fill, outline=None, ow=0):
    """Anti-aliased rounded rectangle (optional outline ring of width ow)."""
    x0, y0, x1, y1 = box
    def rr(x0, y0, x1, y1, r):
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        pts = []
        for (cx_, cy_, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            t = np.radians(np.linspace(a0, a0 + 90, 24))
            pts += list(zip(cx_ + r * np.cos(t), cy_ + r * np.sin(t)))
        return pts
    if outline:
        put(bg, poly_alpha(bg.size, [rr(x0 - ow, y0 - ow, x1 + ow, y1 + ow, r + ow)]), outline)
    put(bg, poly_alpha(bg.size, [rr(x0, y0, x1, y1, r)]), fill)


def label_pill(bg, L, cx, y, lines, f, k, fill, ink, outline=None, padx=40, pady=30, ls=0, lab="pill"):
    """Pill sized to its centered lines; returns (box)."""
    w = max(L.width(s, f, ls) for s in lines)
    lh = int(L.height("E", f) * 1.45)
    h = L.height("E", f) + (len(lines) - 1) * lh
    box = (cx - w / 2 - padx * k, y, cx + w / 2 + padx * k, y + h + 2 * pady * k)
    rpill(bg, box, (h + 2 * pady * k) / 2 if len(lines) == 1 else 26 * k, fill, outline, max(2, int(5 * k)))
    for i, s in enumerate(lines):
        L.ctext(cx, y + pady * k + i * lh, s, f, ink, ls=ls, label=f"{lab}:{s}")
    return box


def balanced_wrap(L, s, f, maxw):
    """Greedy wrap, then for two lines move the break to even out the widths
    (no orphaned last word)."""
    lines = L.wrap(s, f, maxw)
    if len(lines) != 2:
        return lines
    w = s.split()
    best = min((max(L.width(" ".join(w[:i]), f), L.width(" ".join(w[i:]), f)), i) for i in range(1, len(w))
               if L.width(" ".join(w[:i]), f) <= maxw)
    return [" ".join(w[:best[1]]), " ".join(w[best[1]:])]


def check_list_h(L, items, f, k, maxw, gap):
    """Height check_item() will use for items (same wrap and line pitch)."""
    cap = L.height("E", f)
    tx = 2 * cap * 0.78 + int(34 * k)
    lines = sum(len(balanced_wrap(L, s, f, maxw - tx)) for s in items)
    return lines * int(cap * 1.85) + gap * (len(items) - 1)


def title_block(bg, L, S, y, k, cw, xl, colw, band_col, band_ink, band_h_extra=0):
    """Kicker, giant title (Anton, word 2 in gold), full-width title-line-2 band.
    Returns the y just below the band."""
    fk = font("Montserrat-Bold.ttf", 46 * k)
    cx = xl + colw / 2
    _, y = L.ctext(cx, y, KICKER_S, fk, GOLD_S, ls=int(9 * k), label="kicker")
    y += int(54 * k)
    ls = int(6 * k)
    fT = fit(L, TITLE[0], lambda s: font("Anton-Regular.ttf", s), colw * 0.985, ls=ls)
    w_h = L.width(TITLE_W1 + " ", fT, ls) + ls
    tot = L.width(TITLE[0], fT, ls)
    x = cx - tot / 2
    L.text(x, y, TITLE_W1, fT, WHITE, ls=ls, label="title:1")
    _, y = L.text(x + w_h, y, TITLE_W2, fT, GOLD_S, ls=ls, label="title:2")
    y += int(64 * k)
    ls2 = int(30 * k)
    f2 = fit(L, TITLE[1], lambda s: font("Montserrat-Black.ttf", s), colw * 0.74, ls=ls2)
    h2 = L.height(TITLE[1], f2)
    pad = int((42 + band_h_extra) * k)
    band = [(0, y), (cw, y), (cw, y + h2 + 2 * pad), (0, y + h2 + 2 * pad)]
    fill = gold_fill(bg.size, (0, y, cw, y + h2 + 2 * pad)) if band_col == "gold" else band_col
    put(bg, poly_alpha(bg.size, [band]), fill)
    L.ctext(cx, y + pad, TITLE[1], f2, band_ink, ls=ls2, label="title:STUDY GUIDE")
    return y + h2 + 2 * pad


def subtitle_block(L, k, cx, yb, m, colw):
    """Bottom-up: author, gold rule, subtitle (2 lines). Returns the top of the type."""
    fa = font("Montserrat-Bold.ttf", 52 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    L.ctext(cx, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    L.d.rectangle([cx - int(70 * k), ay - int(58 * k), cx + int(70 * k), ay - int(48 * k)], fill=GOLD_S)
    fs1 = font("Montserrat-Black.ttf", 100 * k)
    fs2 = font("Montserrat-SemiBold.ttf", 68 * k)
    s2 = L.wrap(SUB2, fs2, colw)
    lh2 = int(L.height("Ag", fs2) + 24 * k)
    h = L.height(SUB1, fs1) + int(30 * k) + len(s2) * lh2
    top = ay - int(120 * k) - h
    y = top
    _, y = L.ctext(cx, y, SUB1, fs1, GOLD_S, label="subtitle:1")
    y += int(30 * k)
    for ln in s2:
        L.ctext(cx, y, ln, fs2, WHITE, label="subtitle:2")
        y += lh2
    return top


def assert_text_off(L, mask, where, pad):
    """No text box (+pad) may overlap photo/artwork pixels in mask (bool array)."""
    for lab, (x0, y0, x1, y1), _ in L.items:
        reg = mask[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
        if reg.size and reg.any():
            raise SystemExit(f"{where}: photo/art under text '{lab}' ({int(reg.sum())} px)")


# ---- S1 photo: Pexels 39556768 (studio, plain light backdrop) -------------
PHOTO_S1 = COVER / "front-art-S1.jpg"
S1_PERSON_X = (1030, 4070)          # source columns spanned by the shoulders
S1_HAIR_TOP, S1_KEEP_BOTTOM = 550, 2950   # hair top; below the hands + chest piece
_src = {}


def load_rgb(path):
    if path not in _src:
        _src[path] = Image.open(path).convert("RGB")
    return _src[path]


def s1_panel(w, h, frac=(0.00, 0.64)):
    """Photo panel w x h: the model scaled so her shoulders span frac of the
    width, hair near the top, hands in view; the plain studio backdrop is
    continued to the right edge from the photo's own edge colors."""
    src = load_rgb(PHOTO_S1)
    sw_, sh_ = src.size
    s = min((frac[1] - frac[0]) * w / (S1_PERSON_X[1] - S1_PERSON_X[0]),
            h / ((S1_KEEP_BOTTOM - S1_HAIR_TOP) * 1.10))
    assert s <= 1.0, "photo would be upsampled"
    top = S1_HAIR_TOP - 0.07 * h / s
    rows = h / s
    top = max(0, min(top, sh_ - rows))
    crop = src.crop((0, round(top), sw_, round(top + rows))).resize((round(sw_ * s), h), Image.LANCZOS)
    ox = round(frac[0] * w - S1_PERSON_X[0] * s)
    a = np.asarray(crop, np.float32)
    edge = np.median(a[:, -max(8, int(40 * s)):], axis=1)                  # per-row backdrop color
    from scipy.ndimage import gaussian_filter1d
    edge = gaussian_filter1d(edge, max(2, h / 60), axis=0)
    panel = np.repeat(edge[:, None, :], w, axis=1)
    x0, x1 = max(0, ox), min(w, ox + crop.width)
    seg = a[:, x0 - ox:x1 - ox]
    fe = int(0.08 * w)
    al = np.ones(seg.shape[1], np.float32)
    if x1 < w:
        al[-fe:] = smooth(np.linspace(1, 0, fe))
    panel[:, x0:x1] = seg * al[None, :, None] + panel[:, x0:x1] * (1 - al[None, :, None])
    return Image.fromarray(np.clip(panel + 0.5, 0, 255).astype(np.uint8)).convert("RGBA")


def front_s1(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), NAVY_S, NAVY_DEEP)
    band_bot = title_block(bg, L, S, y0 + round(0.50 * DPI * k), k, cw, m, colw, "gold", NAVY_S)
    sub_top = subtitle_block(L, k, cx, yb, m, colw)
    ptop, pbot = band_bot, sub_top - int(150 * k)
    ph_ = pbot - ptop
    panel = s1_panel(cw, ph_)
    bg.alpha_composite(panel, (0, ptop))
    art = np.zeros((ch, cw), bool)
    art[ptop:pbot] = True
    # navy subtitle band with a gold top rule, cut on a gentle diagonal
    lift = int(0.035 * th)
    rule = max(4, int(12 * k))
    put(bg, poly_alpha(bg.size, [[(0, pbot), (cw, pbot - lift), (cw, ch), (0, ch)]]),
        gold_fill(bg.size, (0, pbot - lift, cw, pbot)))
    navy = [(0, pbot + rule), (cw, pbot - lift + rule), (cw, ch), (0, ch)]
    nm = poly_alpha(bg.size, [navy])
    put(bg, nm, vgrad((cw, ch), NAVY_S, NAVY_DEEP))
    art &= ~(np.asarray(poly_alpha(bg.size, [[(0, pbot), (cw, pbot - lift), (cw, ch), (0, ch)]])) == 255)
    # badge over the plain backdrop, right of the model
    R = 0.170 * tw
    bcx, bcy = tw - m - R * 0.80, ptop + R * 1.06
    badge(bg, L, bcx, bcy, R, k)
    art &= ~(np.asarray(poly_alpha(bg.size, [star_pts(bcx, bcy, R, R * 0.885, 26)])) == 255)
    # second callout: navy pill under the badge, on the plain backdrop
    fp = font("Montserrat-Black.ttf", 64 * k)
    pl = list(EXAM_CALLOUT)
    box = label_pill(bg, L, bcx, bcy + R * 1.10, pl, fp, k, NAVY_S, WHITE, outline=WHITE, padx=46, pady=36,
                     lab="callout")
    pm = np.zeros((ch, cw), bool)
    pm[int(box[1]) + 2:int(box[3]) - 2, int(box[0]) + 2:int(box[2]) - 2] = True
    art &= ~pm
    if box[3] > pbot - lift - int(40 * k):
        raise SystemExit("S1: callout runs into the subtitle band")
    assert_text_off(L, art, "S1 front", int(PHOTO_PAD * k))
    L.art = (Image.fromarray(art.astype(np.uint8) * 255, "L"), (0, 0))
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


# ---- horizontal swoosh geometry (y = G(x)), shared by S2 and S3 ------------
def hcurve_sd(C, pts):
    """Signed distance (px) to the curve y = G(x) through pts=[(u, v), ...]
    (trim units); positive BELOW the curve."""
    from scipy.interpolate import CubicSpline
    u_, v_ = np.array(pts, np.float64).T
    cs = CubicSpline(u_, v_, bc_type="natural")
    uu = np.clip((C.xs[0] - C.x0) / C.tw, u_[0], u_[-1])
    G = (C.y0 + cs(uu) * C.th).astype(np.float32)[None, :]
    dG = (cs(uu, 1) * C.th / C.tw).astype(np.float32)[None, :]
    return (C.ys - G) / np.sqrt(1 + dG * dG)


def gold_ribbon(C, upper, lower, track=True):
    """Tapered metallic ribbon between two curves (they cross off-canvas)."""
    s1, s2 = hcurve_sd(C, upper), hcurve_sd(C, lower)
    a = np.clip(s1 + 0.5, 0, 1) * np.clip(0.5 - s2, 0, 1)
    t = 0.5 + 0.5 * np.sin(C.xs / (520 * C.k) + 0.6)
    t = np.broadcast_to(t, a.shape)[..., None]
    col = np.array(GOLD_LO, np.float32) * (1 - t) + np.array(GOLD_HI, np.float32) * t
    cov = C.cover.copy()
    C.mix(a, col)
    if not track:
        C.cover = cov
    return s1, s2


def s2_middle(bg, L, k, z, tw, th, m, colw, cx, band_bot, swoosh_top):
    """Badge, checklist and section pills at scale z (raises ValueError if they
    do not fit between the band and the swoosh)."""
    # badge: top-right, its top rays over the band's lower edge
    R = 0.200 * tw * z
    bcx = tw - m - R * 0.74
    bcy = band_bot + int(40 * k * z) + R
    badge(bg, L, bcx, bcy, R, k)
    fc = font("Montserrat-Bold.ttf", 80 * k * z)
    maxw = bcx - R * 0.98 - m
    y = band_bot + int(0.050 * th)
    for item in CHECKS_S:
        y = check_item(bg, L, m, y, item, fc, k, maxw=maxw) + int(58 * k * z)
    # the SECTIONS names as navy pills with gold keylines, two rows
    fp = font("Montserrat-Bold.ttf", 68 * k * z)
    rows_ = [["MATH", "READING", "VOCABULARY", "GRAMMAR"], ["BIOLOGY", "CHEMISTRY", "ANATOMY & PHYSIOLOGY"]]
    ph = L.height("E", fp) + 2 * int(26 * k * z)
    gap = int(34 * k * z)
    top_p = max(y + int(40 * k * z), bcy + R + int(50 * k * z))
    bot_p = swoosh_top - int(70 * k * z)
    yp = top_p + max(0, (bot_p - top_p - (2 * ph + gap)) / 2)
    for row in rows_:
        ws = [L.width(t_, fp, int(4 * k * z)) + 2 * int(36 * k * z) for t_ in row]
        tot = sum(ws) + gap * (len(row) - 1)
        if tot > colw:
            raise ValueError("S2: section pills too wide")
        x = cx - tot / 2
        for t_, w_ in zip(row, ws):
            label_pill(bg, L, x + w_ / 2, yp, [t_], fp, k * z, NAVY_DEEP, WHITE, outline=GOLD_S, padx=36, pady=26,
                       ls=int(4 * k * z), lab="section")
            x += w_ + gap
        yp += ph + gap
    if yp - gap > bot_p:
        raise ValueError(f"S2: section pills run into the swoosh ({yp - gap:.0f} > {bot_p:.0f})")


# ---- S2: color block ------------------------------------------------------
def front_s2(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    # navy (top-left) to royal (lower-right) field + a soft light behind the badge
    bg = lin_grad((cw, ch), (0, 0), (cw * 0.7, ch * 0.75), NAVY_DEEP, ROYAL_S)
    band_bot = title_block(bg, L, S, y0 + round(0.50 * DPI * k), k, cw, m, colw, "gold", NAVY_S)
    sub_top = subtitle_block(L, k, cx, yb, m, colw)
    # swoosh just above the subtitle block; below it a deep-navy block
    C = cw_mod.Canvas(cw, ch, tw, th, 0, y0)
    C.img[:] = np.asarray(bg.convert("RGB"), np.float32)
    v_s = (sub_top - int(150 * k) - y0) / th
    s_up = hcurve_sd(C, [(-0.05, v_s + 0.004), (0.35, v_s - 0.020), (0.70, v_s - 0.055), (1.05, v_s - 0.100)])
    below = np.clip(s_up + 0.5, 0, 1) * np.ones_like(C.xs)
    deep = np.asarray(vgrad((cw, ch), NAVY_S, NAVY_DEEP).convert("RGB"), np.float32)
    C.img += (deep - C.img) * below[..., None]                       # flat block: not art
    gold_ribbon(C, [(-0.05, v_s - 0.012), (0.35, v_s - 0.038), (0.70, v_s - 0.074), (1.05, v_s - 0.120)],
                [(-0.05, v_s + 0.006), (0.35, v_s - 0.018), (0.70, v_s - 0.053), (1.05, v_s - 0.098)])
    gold_ribbon(C, [(-0.05, v_s - 0.034), (0.40, v_s - 0.062), (0.75, v_s - 0.100), (1.05, v_s - 0.142)],
                [(-0.05, v_s - 0.028), (0.40, v_s - 0.056), (0.75, v_s - 0.094), (1.05, v_s - 0.135)])
    bg = C.rgba()
    swoosh_top = y0 + (v_s - 0.142) * th           # highest point (right edge)
    base_bg, base_items, base_im = bg, list(L.items), L.im.copy()
    for z in [float(v) for v in np.arange(1.0, 0.64, -0.03)]:   # shrink the middle until it fits
        bg = base_bg.copy()
        L.im = base_im.copy()
        L.d = ImageDraw.Draw(L.im)
        L.items = list(base_items)
        try:
            s2_middle(bg, L, k, z, tw, th, m, colw, cx, band_bot, swoosh_top)
            break
        except ValueError as e:
            why = e
    else:
        raise SystemExit(f"S2: middle does not fit ({why})")
    assert_text_clear(L, C.cover, "S2 front")
    L.art = None
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


# ---- S3 photo: Pexels 5430213 (teal studio wall, keyed and re-backed) -------
PHOTO_S3 = COVER / "front-art-S3.jpg"
S3_CROP_X0 = 1200                   # left of this: door frame + white wall (not keyable)
S3_HAIR_TOP, S3_KEEP_BOTTOM = 470, 2800    # hair top; neckline, stethoscope and her hand
S3_PERSON_W = 3670 - S3_CROP_X0     # columns from the crop edge to her far shoulder
S3_MARK_BOX = (2785, 3335, 2948, 3530)   # printed lettering on the scrub top: retouched out
_s3 = {}


def retouch_mark(a, box, thr=18, size=71, dil=5, iters=1500):
    """Remove dark printed lettering from plain fabric: black-top-hat mask,
    harmonic (Laplace) fill from the surrounding cloth, then the cloth's own
    fine grain re-added. Returns the patched array and the mask fraction."""
    x0, y0, x1, y1 = box
    reg = a[y0:y1, x0:x1].astype(np.float32)
    lum_ = reg.mean(2)
    mask = (ndimage.grey_closing(lum_, size=(size, size)) - lum_) > thr
    mask = ndimage.binary_dilation(ndimage.binary_opening(mask, iterations=2), iterations=dil)
    mask[:3] = mask[-3:] = False
    mask[:, :3] = mask[:, -3:] = False
    out = reg.copy()
    idx = ndimage.distance_transform_edt(mask, return_distances=False, return_indices=True)
    out[mask] = out[idx[0][mask], idx[1][mask]]
    kern = np.array([[0, .25, 0], [.25, 0, .25], [0, .25, 0]], np.float32)
    for _ in range(iters):
        for c in range(3):
            sm = ndimage.convolve(out[..., c], kern, mode="nearest")
            out[..., c][mask] = sm[mask]
    hp = reg - ndimage.gaussian_filter(reg, (3, 3, 0))
    rng = np.random.default_rng(3)
    src = hp[~mask]
    tex = ndimage.gaussian_filter(src[rng.integers(0, len(src), mask.size)].reshape(reg.shape), (0.7, 0.7, 0)) * 1.8
    soft = np.clip(ndimage.gaussian_filter(mask.astype(np.float32), 1.5) * 1.5, 0, 1)[..., None]
    a = a.copy()
    a[y0:y1, x0:x1] = np.clip(reg * (1 - soft) + (out + tex) * soft, 0, 255)
    return a, float(mask.mean())


def s3_source():
    if "src" not in _s3:
        a = np.asarray(load_rgb(PHOTO_S3), np.float32)
        a, frac = retouch_mark(a, S3_MARK_BOX)
        _s3["src"] = Image.fromarray(a[:, S3_CROP_X0:].astype(np.uint8))
        _s3["mark_frac"] = frac
    return _s3["src"]


def teal_weight(a):
    """0..1 'teal-ness' per pixel: hue ~180 deg (166-194 full, fading by 204)
    and saturated. Returns (weight, hue)."""
    r, g, b = a[..., 0] / 255, a[..., 1] / 255, a[..., 2] / 255
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    d = np.maximum(mx - mn, 1e-6)
    hue = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    hw = np.clip(1 - (np.abs(hue - 180) - 14) / 10, 0, 1)
    sw = np.clip((sat - 0.22) / 0.22, 0, 1)
    return hw * sw, hue


def teal_key(a):
    """Soft matte of the teal wall (hue ~180 deg, saturated). Returns alpha of
    the PERSON (1 = person) and the estimated local wall color."""
    wall, _ = teal_weight(a)
    hard = wall < 0.5
    lab, n = ndimage.label(hard)
    if n:
        sizes = ndimage.sum(hard, lab, range(1, n + 1))
        hard = lab == (1 + int(np.argmax(sizes)))
    solid = ndimage.binary_erosion(ndimage.binary_fill_holes(hard), iterations=6)
    alpha = np.maximum(1 - wall, solid.astype(np.float32))
    alpha[~ndimage.binary_dilation(hard, iterations=8)] = 0                # specks in the wall
    # wall color estimate (normalised blur of pure-wall pixels) for unmixing
    pure = (wall > 0.95).astype(np.float32)
    num = ndimage.gaussian_filter(a * pure[..., None], (25, 25, 0))
    den = ndimage.gaussian_filter(pure, 25)[..., None]
    wallc = num / np.maximum(den, 1e-3)
    return alpha, wallc


def s3_panel(w, h, head_y, frac_w=0.56, x_shift=0.0):
    """Keyed model over a royal-blue studio field, w x h, her hair top at
    panel row head_y. Returns the RGBA panel and her coverage mask (bool)."""
    src = s3_source()
    sw_, sh_ = src.size
    s = min(frac_w * w / S3_PERSON_W, (h - head_y) / (S3_KEEP_BOTTOM - S3_HAIR_TOP))
    assert s <= 1.0, "photo would be upsampled"
    r0 = max(0, int(S3_HAIR_TOP - head_y / s))
    r1 = min(sh_, int(r0 + (h + 2) / s))
    crop = src.crop((0, r0, sw_, r1))
    crop = crop.resize((round(sw_ * s), round((r1 - r0) * s)), Image.LANCZOS)
    oy = round(head_y - (S3_HAIR_TOP - r0) * s)
    ox = round(x_shift * w)
    a = np.asarray(crop, np.float32)
    alpha, wallc = teal_key(a)
    alpha = np.clip(ndimage.gaussian_filter(alpha, 0.9), 0, 1)       # soften stair-stepped hair edges
    al = alpha[..., None]
    fg = np.clip((a - (1 - al) * wallc) / np.maximum(al, 0.05), 0, 255)
    # residual teal (wall seen through hair, spill on the hair tie) -> royal
    spill, _ = teal_weight(fg)
    lum_fg = fg.mean(2, keepdims=True)
    royal = np.array(ROYAL_LIGHT, np.float32) * (lum_fg / np.mean(ROYAL_LIGHT))
    fg = fg * (1 - spill[..., None]) + np.clip(royal, 0, 255) * spill[..., None]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r_ = np.hypot((xx - ox - 0.22 * w) / (0.80 * w), (yy - 0.30 * h) / (1.0 * h))
    t = smooth(r_)[..., None]
    out = np.array(ROYAL_LIGHT, np.float32) * (1 - t) + np.array(NAVY_S, np.float32) * t
    person = np.zeros((h, w), bool)
    ys0, ys1 = max(0, oy), min(h, oy + a.shape[0])
    xs0, xs1 = max(0, ox), min(w, ox + a.shape[1])
    A = alpha[ys0 - oy:ys1 - oy, xs0 - ox:xs1 - ox, None]
    F = fg[ys0 - oy:ys1 - oy, xs0 - ox:xs1 - ox]
    out[ys0:ys1, xs0:xs1] = F * A + out[ys0:ys1, xs0:xs1] * (1 - A)
    person[ys0:ys1, xs0:xs1] = A[..., 0] > 0.02
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).convert("RGBA"), person


def front_s3(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    colw = tw - 2 * m
    cx = tw / 2
    L = Layer((cw, ch))
    bg = vgrad((cw, ch), NAVY_DEEP, NAVY_S)
    band_bot = title_block(bg, L, S, y0 + round(0.50 * DPI * k), k, cw, m, colw, "gold", NAVY_S)
    checks_bot = band_bot
    sub_top = subtitle_block(L, k, cx, yb, m, colw)
    navy_top = sub_top - int(130 * k)                 # solid navy subtitle band starts here
    # divider: tapered gold swoosh rising to the right
    C = cw_mod.Canvas(cw, ch, tw, th, 0, y0)
    C.img[:] = np.asarray(bg.convert("RGB"), np.float32)
    v_d = (checks_bot + int(70 * k) - y0) / th           # swoosh top at the left edge
    up = [(-0.05, v_d + 0.000), (0.35, v_d + 0.004), (0.70, v_d - 0.004), (1.05, v_d - 0.024)]
    lo = [(-0.05, v_d + 0.020), (0.35, v_d + 0.040), (0.70, v_d + 0.040), (1.05, v_d + 0.024)]
    s_lo = hcurve_sd(C, lo)
    ptop = int(y0 + (v_d - 0.03) * th)
    head_y = int(y0 + (v_d + 0.050) * th) + int(40 * k) - ptop    # clear of the swoosh
    panel, person = s3_panel(cw, navy_top - ptop, head_y)
    full = np.asarray(bg.convert("RGB"), np.float32).copy()
    full[ptop:navy_top] = np.asarray(panel.convert("RGB"), np.float32)
    below = np.clip(s_lo + 0.5 - 6 * k, 0, 1) * np.ones_like(C.xs)
    below[navy_top:] = 0
    C.mix(below, full)                                # photo region: tracked as art
    gold_ribbon(C, up, lo)
    gold_ribbon(C, [(-0.05, v_d + 0.028), (0.35, v_d + 0.049), (0.70, v_d + 0.050), (1.05, v_d + 0.034)],
                [(-0.05, v_d + 0.033), (0.35, v_d + 0.055), (0.70, v_d + 0.056), (1.05, v_d + 0.040)])
    bg = C.rgba()
    # navy subtitle band (solid), with a thin gold top rule
    rule = max(4, int(12 * k))
    put(bg, poly_alpha(bg.size, [[(0, navy_top), (cw, navy_top), (cw, navy_top + rule), (0, navy_top + rule)]]),
        gold_fill(bg.size, (0, navy_top, cw, navy_top + rule)))
    bg.paste(vgrad((cw, ch - navy_top - rule), NAVY_S, NAVY_DEEP), (0, navy_top + rule))
    # badge on the seam, right side, over the royal field (never over her)
    R = 0.165 * tw
    bcx = tw - m - R * 0.78
    bcy = y0 + (v_d + 0.02) * th + R * 0.55
    badge(bg, L, bcx, bcy, R, k)
    pm = np.zeros((ch, cw), bool)
    pm[ptop:navy_top] = person
    bm = np.asarray(poly_alpha(bg.size, [star_pts(bcx, bcy, R, R * 0.885, 26)])) > 0
    if (bm & pm).any():
        raise SystemExit("S3: badge overlaps the model")
    # checklist card: solid navy, gold keyline, right of the model under the badge
    cols = np.where(pm.any(0))[0]
    xa = max(cols.max() + int(50 * k) if cols.size else 0, int(0.46 * tw))
    xb = tw - m + int(30 * k)
    ya, yb_ = bcy + R + int(50 * k), navy_top - int(80 * k)
    fc = font("Montserrat-Bold.ttf", 52 * k)
    pad, gap = int(44 * k), int(30 * k)
    items = CHECKS_S[1:]
    ih = check_list_h(L, items, fc, k, xb - xa - 2 * pad, gap)
    cap_ = L.height("E", fc)
    hh = ih - int(cap_ * 0.85) + 2 * pad                     # last line: cap height, not pitch
    if hh > yb_ - ya:
        raise SystemExit("S3: checklist does not fit its card")
    ya = ya + ((yb_ - ya) - hh) / 2
    yb_ = ya + hh
    rpill(bg, (xa, ya, xb, yb_), 30 * k, NAVY_DEEP, GOLD_S, max(2, int(5 * k)))
    yy_ = ya + pad
    for item in items:
        yy_ = check_item(bg, L, xa + pad, yy_, item, fc, k, maxw=xb - xa - 2 * pad) + gap
    card = np.zeros((ch, cw), bool)
    card[int(ya):int(yb_), int(xa):int(xb)] = True
    if (card & pm).any():
        raise SystemExit("S3: checklist card overlaps the model")
    cover = C.cover.copy()
    cover[bm] = 0
    cover[card] = 0
    cover[navy_top:] = 0
    assert_text_clear(L, cover, "S3 front")
    photo = np.zeros((ch, cw), bool)
    photo[ptop:navy_top] = below[ptop:navy_top] > 0
    photo &= ~bm & ~card
    L.art = (Image.fromarray(photo.astype(np.uint8) * 255, "L"), (0, 0))
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


# =========================================================================
# P. PREMIUM S-CURVE (user direction 2026-10-06, replacing S1): a light
# field on the left and a royal-blue field on the right, divided by one gold
# S-curve ribbon. The ribbon has a metallic cross-section and two soft glows,
# and the light side carries a soft inner shadow along the curve. All of it
# is original code-drawn vector art at 300 DPI (the user's reference image is
# not read). The light field is filled with typography that follows the
# curve, and the blue field carries a gold medallion. No photo.
# =========================================================================
P_BLUE_TOP = (12, 92, 172)          # front blue field (about #0C5CAC), graded slightly
P_BLUE_BOT = (8, 72, 146)
P_SPINE_TOP = (10, 76, 152)         # spine + back: a touch deeper, so gold type clears 4.5:1
P_SPINE_BOT = (7, 58, 122)
P_NAVY = (10, 30, 82)               # main ink on the light field
P_ROYAL = (14, 78, 168)             # title word 2, subtitle lead line
P_INK2 = (52, 62, 88)               # secondary ink
P_ANTIQUE = (140, 94, 8)            # small gold-family type/rules on white (5.0:1 on white)
P_FIELD_C, P_FIELD_E = (255, 255, 255), (238, 241, 246)
# Ribbon cross-section, outside -> core. Every neighbouring pair keeps blue <= 40
# or green > 210, so no blend between them can land near the sibling gold.
P_BRONZE = (132, 84, 6)
P_GOLD = (226, 168, 26)
P_GOLD_LT = (255, 222, 40)
P_GOLD_HL = (255, 247, 196)
# Curve: x = F(y) through (v, u) trim units, u measured from the spine fold.
# It runs from upper center-right, swells right, then sweeps to lower left.
P_CURVE = [(-0.05, 0.585), (0.06, 0.640), (0.20, 0.728), (0.34, 0.770), (0.46, 0.745),
           (0.58, 0.65), (0.70, 0.495), (0.80, 0.330), (0.89, 0.170), (0.97, 0.030), (1.05, -0.080)]
P_GLOWS = [(0.150, 1.00), (0.700, 0.85)]     # (v on the curve, strength)
P_RIBBON_W = 40                              # px at 300 DPI (wrap scale), swells mid-run
P_BACK_CURVE = [(-0.05, 0.56), (0.00, 0.46), (0.025, 0.33), (0.045, 0.19), (0.062, 0.06), (0.080, -0.08), (0.120, -0.40), (0.200, -1.00)]
SIBLING_GOLD = np.array((246, 186, 56), np.float32)   # a sibling cover's gold


def p_curve(C, pts=P_CURVE):
    """Spline F and its derivative, as functions of canvas row y -> canvas x."""
    from scipy.interpolate import CubicSpline
    v_, u_ = np.array(pts, np.float64).T
    cs = CubicSpline(v_, u_, bc_type="natural")
    fx = lambda y: C.x0 + cs(np.clip((np.asarray(y, np.float64) - C.y0) / C.th, v_[0], v_[-1])) * C.tw
    return cs, fx


def sibling_guard(img, art=None):
    """Nudge any design pixel within 13 of the sibling gold (only anti-aliased
    blends can land there) 16 levels greener, away from it. Returns count."""
    near = np.abs(img - SIBLING_GOLD).max(2) < 13
    if art is not None:
        near &= art
    img[near, 1] = np.minimum(255, img[near, 1] + 16)
    return int(near.sum())


def p_ribbon(C, pts, width, shadow_light=True, glows=P_GLOWS, sign=+1):
    """Gold S-curve ribbon centered on the edge x = F(y). sign=+1: light field
    on the left (s > 0). Width swells to the middle of its run. Returns the
    signed distance s and the ribbon alpha."""
    k = C.k
    s = C.edge_sd(pts, sign)                      # + on the light side
    vv = np.clip(C.v, 0, 1)
    w = (width * k) * (0.62 + 0.55 * np.sin(np.pi * vv))     # half-width varies along the run
    half = w / 2
    if shadow_light:                              # soft inner shadow on the light side
        sh = 0.30 * np.exp(-np.maximum(s - half, 0) / (46 * k)) * (s > 0)
        C.mix(sh * 0.55 + 0 * C.xs, (150, 160, 180))
    # cast shadow onto the blue side, just past the ribbon
    cs_ = 0.35 * np.exp(-np.maximum(-s - half, 0) / (16 * k)) * (s < 0)
    C.mix(cs_ + 0 * C.xs, (4, 30, 70))
    a = np.clip(half - np.abs(s) + 0.5, 0, 1)
    t = np.clip(np.abs(s) / np.maximum(half, 1), 0, 1)       # 0 core .. 1 edge
    band = 0.5 + 0.5 * np.sin(C.v * 11.0 + 0.8)               # light/dark banding along the run
    band = np.broadcast_to(band, s.shape)
    bb = smooth((band[..., None] - 0.30) / 0.45)
    core = np.array(P_GOLD, np.float32) * (1 - bb) + np.array(P_GOLD_LT, np.float32) * bb
    edge_ = np.array(P_BRONZE, np.float32)
    tt = smooth(t)[..., None]
    col = core * (1 - tt) + edge_ * tt
    # a bright hairline just off-center, toward the light
    hl = np.exp(-((s - 0.18 * half) / np.maximum(0.16 * half, 0.8)) ** 2)[..., None] * (band[..., None] > 0.35) * 0.55
    col = col + (np.array(P_GOLD_HL, np.float32) - col) * hl * bb
    C.mix(a, col)
    # glows: warm light where the ribbon catches it (core + soft halo)
    from scipy.interpolate import CubicSpline
    v_, u_ = np.array(pts, np.float64).T
    cs = CubicSpline(v_, u_, bc_type="natural")
    for gv, st in glows:
        gx, gy = C.x0 + cs(gv) * C.tw, C.y0 + gv * C.th
        r2 = (C.xs - gx) ** 2 + (C.ys - gy) ** 2
        halo = st * 0.55 * np.exp(-r2 / (2 * (70 * k) ** 2))
        hot = st * 0.90 * np.exp(-r2 / (2 * (12 * k) ** 2))
        # a short lens streak along the curve's tangent
        dfy = float(cs(gv, 1)) * C.tw / C.th
        n_ = np.hypot(1, dfy)                      # tangent of x = F(y) is (dF/dy, 1)
        along = ((C.xs - gx) * dfy + (C.ys - gy)) / n_
        across = ((C.xs - gx) - (C.ys - gy) * dfy) / n_
        streak = st * 0.80 * np.exp(-(along / (170 * k)) ** 2 - (across / (6 * k)) ** 2)
        g = np.clip(halo + hot + streak, 0, 1)
        C.mix(g, (255, 249, 222))
    return s, a


def p_bounds(fx, y0_, y1_, clear):
    """Right limit for a text line occupying rows y0_..y1_ on the light side."""
    ys = np.linspace(y0_, y1_, 24)
    return float(np.min(fx(ys))) - clear


def p_medallion(bg, L, cx, cy, R, k):
    """Gold medallion: soft shadow, thin outer gold ring, blue gap, gold disc
    with a diagonal sheen, navy double hairline ring, navy type."""
    shadow(bg, poly_alpha(bg.size, [circle_pts(cx, cy, R)]), 0.02 * R, 0.05 * R, 0.07 * R, 0.55, (3, 22, 56))
    ring_o = poly_alpha(bg.size, [circle_pts(cx, cy, R)])
    ring_i = poly_alpha(bg.size, [circle_pts(cx, cy, R - max(3, 9 * k))])
    gold_im = gold_fill(bg.size, (cx - R, cy - R, cx + R, cy + R))
    put(bg, Image.fromarray(np.clip(np.asarray(ring_o, np.int16) - np.asarray(ring_i, np.int16), 0, 255)
                            .astype(np.uint8)), gold_im)
    rd = R * 0.90
    put(bg, poly_alpha(bg.size, [circle_pts(cx, cy, rd)]), gold_im)
    for rr, wdt in ((rd * 0.90, 5), (rd * 0.865, 2.5)):
        o = poly_alpha(bg.size, [circle_pts(cx, cy, rr)])
        i = poly_alpha(bg.size, [circle_pts(cx, cy, rr - max(1.5, wdt * k))])
        put(bg, Image.fromarray(np.clip(np.asarray(o, np.int16) - np.asarray(i, np.int16), 0, 255)
                                .astype(np.uint8)), P_NAVY)
    big = BADGE_NUM
    fb = fit(L, big, lambda s: font("Montserrat-Black.ttf", s), rd * 1.02)
    fs = fit(L, "QUESTIONS", lambda s: font("Montserrat-Bold.ttf", s), rd * 0.98, ls=int(8 * k))
    gap = int(0.06 * rd)
    hb, hs = L.height(big, fb), L.height("Q", fs)
    y = cy - (hb + 2 * hs + 2 * gap) / 2
    _, y = L.ctext(cx, y, big, fb, P_NAVY, label="badge:number")
    for s in ("PRACTICE", "QUESTIONS"):
        _, y = L.ctext(cx, y + gap, s, fs, P_NAVY, ls=int(8 * k), label="badge:" + s.lower())
    for lab, (x0, y0, x1, y1), _ in L.items:
        if lab.startswith("badge:"):
            far = max(np.hypot(x - cx, yy - cy) for x in (x0, x1) for yy in (y0, y1))
            assert far < rd * 0.84, f"{lab} touches the medallion ring ({far / rd:.2f})"


def front_premium(S, tw, th, bleed):
    cw, ch = tw + bleed, th + 2 * bleed
    k = tw / TW
    y0, yb = bleed, bleed + th
    m = round(MARGIN_IN * DPI * k)
    L = Layer((cw, ch))
    C = cw_mod.Canvas(cw, ch, tw, th, 0, y0)
    # fields: light (left, faint radial falloff) and blue (right, slight grade)
    u = (C.xs - C.x0) / tw
    r = np.hypot((u - 0.25) / 0.85, (C.v - 0.40) / 0.85)
    t = smooth(r)[..., None]
    light = np.array(P_FIELD_C, np.float32) * (1 - t) + np.array(P_FIELD_E, np.float32) * t
    blue = (np.array(P_BLUE_TOP, np.float32) * (1 - C.v[..., None].clip(0, 1))
            + np.array(P_BLUE_BOT, np.float32) * C.v[..., None].clip(0, 1)) + 0 * C.xs[..., None]
    s = C.edge_sd(P_CURVE, +1)
    side = np.clip(s + 0.5, 0, 1)[..., None]
    C.img[:] = light * side + blue * (1 - side)
    s, rib = p_ribbon(C, P_CURVE, P_RIBBON_W)
    cs, fx = p_curve(C)
    clear = P_RIBBON_W * k * 1.17 / 2 + 90 * k    # max ribbon half-width + shadow + air
    xl = m

    # ---- light side: type set to the curve
    def lim(y0_, y1_):
        return p_bounds(fx, y0_, y1_, clear) - xl

    y = y0 + round(0.50 * DPI * k)
    fk = font("Montserrat-Bold.ttf", 42 * k)
    _, yk = L.text(xl, y, KICKER_S, fk, P_ANTIQUE, ls=int(8 * k), label="kicker")
    if L.width(KICKER_S, fk, int(8 * k)) > lim(y, yk):
        raise SystemExit("P: kicker crosses the curve")
    y = yk + int(70 * k)
    # title word 1 / word 2 stacked, same size, as large as the curve allows
    mk = lambda s_: font("Anton-Regular.ttf", s_)
    lo, hi = 20, 1400
    while hi - lo > 1:
        mid = (lo + hi) // 2
        f_ = mk(mid)
        h1 = L.height(TITLE_W1, f_)
        g_ = int(0.08 * h1)
        ok = (L.width(TITLE_W1, f_, int(4 * k)) <= lim(y, y + h1)
              and L.width(TITLE_W2, f_, int(4 * k)) <= lim(y + h1 + g_, y + 2 * h1 + g_)
              and 2 * h1 + g_ <= 0.40 * th)
        lo, hi = (mid, hi) if ok else (lo, mid)
    fT = mk(lo)
    _, y = L.text(xl - int(4 * k), y, TITLE_W1, fT, P_NAVY, ls=int(4 * k), label="title:1")
    y += int(0.08 * L.height(TITLE_W1, fT))
    a2_top = y
    a2_r, y = L.text(xl - int(4 * k), y, TITLE_W2, fT, P_ROYAL, ls=int(4 * k), label="title:2")
    # STUDY / GUIDE locked up beside A2, between thin antique-gold rules,
    # bottom-aligned to A2 and as wide as the curve allows
    gx0 = a2_r + int(60 * k)
    avail = lim(a2_top, y) + xl - gx0
    a2_h = y - a2_top
    ls2 = int(12 * k)
    rule = max(2, int(6 * k))
    lo_, hi_ = 10, 900
    while hi_ - lo_ > 1:
        mid = (lo_ + hi_) // 2
        f_ = font("Montserrat-Black.ttf", mid)
        hh = 2 * L.height("STUDY", f_) + int(0.30 * L.height("S", f_)) + 2 * (rule + int(0.22 * L.height("S", f_)))
        ok = max(L.width("STUDY", f_, ls2), L.width("GUIDE", f_, ls2)) <= avail and hh <= a2_h
        lo_, hi_ = (mid, hi_) if ok else (lo_, mid)
    f2 = font("Montserrat-Black.ttf", lo_)
    hS = L.height("S", f2)
    pad_r = int(0.22 * hS)
    block = 2 * hS + int(0.30 * hS) + 2 * (rule + pad_r)
    gw = max(L.width("STUDY", f2, ls2), L.width("GUIDE", f2, ls2))
    gy = y - block
    L.d.rectangle([gx0, gy, gx0 + gw, gy + rule], fill=P_ANTIQUE)
    gy += rule + pad_r
    _, gy = L.text(gx0, gy, "STUDY", f2, P_NAVY, ls=ls2, label="title:STUDY")
    gy += int(0.30 * hS)
    _, gy = L.text(gx0, gy, "GUIDE", f2, P_NAVY, ls=ls2, label="title:GUIDE")
    gy += pad_r
    L.d.rectangle([gx0, gy, gx0 + gw, gy + rule], fill=P_ANTIQUE)
    if L.width("GUIDE", f2, ls2) < 0.18 * tw:
        raise SystemExit("P: STUDY GUIDE lock-up too small to read")
    # subtitle + checklist, spread down the light field as far as the curve allows
    def lower(y, e):
        # subtitle
        y += int(0.040 * th + 0.50 * e)
        fs1 = font("Montserrat-Black.ttf", 86 * k)
        fs2 = font("Montserrat-SemiBold.ttf", 62 * k)
        s2 = SUB2_LINES
        _, y1_ = L.text(xl, y, SUB1, fs1, P_ROYAL, label="subtitle:1")
        if L.width(SUB1, fs1) > lim(y, y1_):
            raise ValueError("P: subtitle 1 crosses the curve")
        y = y1_ + int(26 * k)
        lh2 = int(L.height("Ag", fs2) + 18 * k)
        for ln in s2:
            if L.width(ln, fs2) > lim(y, y + lh2):
                raise ValueError(f"P: subtitle line crosses the curve: {ln}")
            L.text(xl, y, ln, fs2, P_INK2, label="subtitle:2")
            y += lh2
        # checklist: lines shorten as the curve cuts in
        gq = int(0.032 * th + 0.50 * e)
        rr_ = max(1, int(3 * k))
        L.d.rectangle([xl, y + gq // 2 - rr_, xl + int(150 * k), y + gq // 2 + rr_], fill=P_ANTIQUE)
        y += gq
        fc = font("Montserrat-SemiBold.ttf", 54 * k)
        cap = L.height("E", fc)
        for item in CHECKS_S:
            r_ = cap * 0.62
            tx = xl + 2 * r_ + int(28 * k)
            maxw = lim(y, y + 3 * cap * 1.8) - (tx - xl)
            lines = balanced_wrap(L, item, fc, maxw)
            if len(lines) > 2 or any(L.width(ln, fc) > maxw for ln in lines):
                raise ValueError(f"P: checklist item crosses the curve: {item}")
            # thin antique-gold tick (no disc): premium and sibling-safe on white
            ccx, ccy = xl + r_, y + cap / 2
            L_tick = [(ccx - r_ * 0.85, ccy + r_ * 0.05), (ccx - r_ * 0.25, ccy + r_ * 0.62), (ccx + r_ * 0.95, ccy - r_ * 0.70)]
            ImageDraw.Draw(L.im).line(L_tick, fill=P_ANTIQUE + (255,), width=max(2, int(8 * k)), joint="curve")
            lh = int(cap * 1.80)
            for i, ln in enumerate(lines):
                L.text(tx, y + i * lh, ln, fc, P_NAVY, label="check:" + item[:18])
            y += len(lines) * lh + int(22 * k)
        if y > y0 + 0.84 * th:
            raise ValueError("light-side type runs too low")
        return y

    base_items, base_im, y_top = list(L.items), L.im.copy(), y
    for e in [th * f for f in np.arange(0.06, -0.001, -0.005)]:
        L.items, L.im = list(base_items), base_im.copy()
        L.d = ImageDraw.Draw(L.im)
        try:
            y = lower(y_top, float(e))
            break
        except ValueError as err:
            why = err
    else:
        raise SystemExit(f"P: light-side type does not fit ({why})")

    # ---- blue side: medallion, exam line, author
    R = 0.148 * tw
    for v_m in np.arange(0.56, 0.80, 0.005):          # highest spot where it clears the curve
        bcy = y0 + v_m * th
        ys_ = np.linspace(bcy - R, bcy + R, 48)
        left_edge = float(np.max(fx(ys_))) + P_RIBBON_W * k * 1.17 / 2 + 90 * k   # right-most curve point
        bcx = max(left_edge + R, tw - m - R * 1.02)
        if bcx + R <= tw - int(0.20 * DPI * k):
            break
    else:
        raise SystemExit("P: no room for the medallion")
    bg = C.rgba()
    p_medallion(bg, L, bcx, bcy, R, k)
    fe = font("Montserrat-Bold.ttf", 44 * k)
    ye = bcy + R + int(70 * k)
    ex_lines = EXAM_CALLOUT
    ew = max(L.width(ln, fe, int(6 * k)) for ln in ex_lines)
    ecx = min(bcx, tw - m - ew / 2)
    for ln in ex_lines:
        L.ctext(ecx, ye, ln, fe, WHITE if ln[0] != "+" else GOLD_S, ls=int(6 * k), label="exam:" + ln)
        ye += int(L.height("E", fe) * 1.75)
    fa = font("Montserrat-Bold.ttf", 50 * k)
    ah = L.height("E", fa)
    ay = yb - m - ah
    aw = L.width(cc.AUTHOR, fa, int(20 * k))
    ax = tw - m - aw
    L.text(ax, ay, cc.AUTHOR, fa, WHITE, ls=int(20 * k), label="author")
    L.d.rectangle([tw - m - int(120 * k), ay - int(52 * k), tw - m, ay - int(44 * k)], fill=GOLD_S)
    # author must sit on blue: its whole box right of the curve (+ clearance)
    if ax < p_bounds(fx, ay - int(60 * k), ay + ah, 0) + clear:
        raise SystemExit("P: author is not clear of the curve")

    # ---- guards: nothing touches ribbon/glow/shadow; sibling-safe colors
    cov = C.cover.copy()
    disc = np.asarray(poly_alpha(bg.size, [circle_pts(bcx, bcy, R * 1.02)])) > 0
    if (disc & (rib > 0.01)).any():
        raise SystemExit("P: medallion touches the gold ribbon")
    cov[np.asarray(poly_alpha(bg.size, [circle_pts(bcx, bcy, R * 0.90)])) == 255] = 0   # opaque medallion
    assert_text_off(L, cov > 0.04, "P front", int(TEXT_ART_PAD * k))
    a_ = np.asarray(bg.convert("RGB"), np.float32)
    nudged = sibling_guard(a_)
    bg = Image.fromarray(np.dstack([a_, np.full(a_.shape[:2], 255, np.float32)]).astype(np.uint8), "RGBA")
    L.sibling_nudged = nudged
    L.art = None
    if bleed:
        fold_band(bg, S, 0, round(FOLD_BAND_IN * DPI))
    return bg, L


def back_bg_premium(S, pw, ph):
    """Blue back; the outer top corner turns into the front's light field behind
    a short gold S-curve ribbon with one glow (the copy starts below it)."""
    C = cw_mod.Canvas(pw, ph, TW, TH, pw - TW, BLEED)
    vv = C.v.clip(0, 1)[..., None]
    blue = (np.array(S["sp_top"], np.float32) * (1 - vv) + np.array(S["sp_bot"], np.float32) * vv) + 0 * C.xs[..., None]
    s = C.edge_sd(P_BACK_CURVE, +1)
    side = np.clip(s + 0.5, 0, 1)[..., None]
    u = (C.xs - C.x0) / C.tw
    r = np.hypot(u / 0.6, C.v / 0.2)
    t = smooth(r)[..., None]
    light = np.array(P_FIELD_C, np.float32) * (1 - t) + np.array(P_FIELD_E, np.float32) * t
    C.img[:] = light * side + blue * (1 - side)
    p_ribbon(C, P_BACK_CURVE, 40, glows=[(0.022, 0.8)])
    sibling_guard(C.img)
    return C.rgba(), C.cover


# =========================================================================
# Styles. sp_top/sp_bot = spine gradient (also the back and fold bands).
# =========================================================================
AMBER = (255, 188, 112)
STYLES = {
    "photo": dict(key="A", name="A. Photo: navy title band, real clinical photo, amber accent",
                  front=front_photo, sp_top=(13, 24, 46), sp_bot=(8, 15, 32),
                  band_top=(13, 24, 46), band_bot=(9, 17, 35),
                  acc=AMBER, body=(208, 220, 238), disc=(170, 184, 206), rule=(60, 78, 110),
                  spine_title=WHITE, spine_author=AMBER, credit=None),
    "illus": dict(key="B", name="B. Illustration: licensed illustration on charcoal, serif title, coral accent",
                  front=front_illus, sp_top=(30, 28, 33), sp_bot=(14, 13, 16), glow=(84, 46, 50),
                  acc=(255, 132, 116), body=(214, 208, 210), disc=(176, 170, 172), rule=(80, 72, 76),
                  spine_title=WHITE, spine_author=(255, 132, 116), credit=CREDIT_B),
    "type": dict(key="C", name="C. Typographic: cobalt full bleed, giant title, domain tiles",
                 front=front_type, sp_top=(34, 70, 206), sp_bot=(20, 42, 150),
                 acc=(206, 248, 100), body=(226, 234, 255), disc=(206, 216, 246), rule=(90, 120, 220),
                 dot=(255, 255, 255, 22), arc=(255, 255, 255, 10), tile=(246, 248, 255),
                 tile_ink=(16, 30, 92), icon1=(30, 62, 190), icon2=(236, 84, 72),
                 spine_title=WHITE, spine_author=(206, 248, 100), credit=None),
    "wave": dict(key="W", name="W. Wave: code-drawn royal-blue satin waves, gold ribbons and frame, white center",
                 front=front_wave, back_bg=back_bg_wave, sp_top=cw_mod.NAVY, sp_bot=cw_mod.NAVY,
                 ink=(14, 30, 86), acc=(30, 74, 176), acc_gold=(184, 136, 46), body=(44, 56, 90),
                 back_ink=(14, 30, 86), back_field=(241, 245, 252), back_top_in=1.30,
                 disc=(70, 80, 108), rule=(184, 136, 46),
                 spine_title=WHITE, spine_author=cw_mod.GOLD_LIGHT, credit=None),
}
_SALES = dict(sp_top=NAVY_S, sp_bot=NAVY_DEEP, acc=GOLD_S, body=(222, 230, 246), disc=(176, 188, 214),
              rule=(70, 88, 136), spine_title=WHITE, spine_author=GOLD_S, credit=None, strings=SALES_STRINGS)
STYLES["premium"] = dict(key="P", front=front_premium, back_bg=back_bg_premium,
                         name="P. Premium S-curve: light field + royal blue, gold ribbon, typography, medallion",
                         sp_top=P_SPINE_TOP, sp_bot=P_SPINE_BOT, acc=GOLD_S, body=(226, 234, 248),
                         disc=(186, 200, 226), rule=(70, 110, 170), back_top_in=1.50,
                         spine_title=WHITE, spine_author=GOLD_S, credit=None, strings=SALES_STRINGS
                         + [" ".join(EXAM_CALLOUT)])
STYLES.update({
    "s1": dict(_SALES, key="S1", front=front_s1,
               name="S1. Photo hero: navy title block, gold STUDY GUIDE band, studio photo, gold badge"),
    "s2": dict(_SALES, key="S2", front=front_s2,
               name="S2. Colour block: navy-to-royal, checklist, gold badge, tapered gold swoosh"),
    "s3": dict(_SALES, key="S3", front=front_s3,
               name="S3. Hybrid: navy type half, gold swoosh divider, keyed photo on royal, badge"),
})


# =========================================================================
# Back (dark): same copy as compose_cover.back(), recolored
# =========================================================================
def back_v2(S, pw, ph, extra=0):
    cover = None
    if "back_bg" in S:
        bg, cover = S["back_bg"](S, pw, ph)
    else:
        bg = vgrad((pw, ph), S["sp_top"], S["sp_bot"])
    if S["key"] == "C":                         # echo the front arc on the outer edge
        arc = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        R = int(0.40 * TW)
        ImageDraw.Draw(arc).ellipse([-R, -R, R, R], fill=S["arc"])
        bg.alpha_composite(arc)
    L = Layer((pw, ph))
    txt, acc, body = S.get("back_ink", WHITE), S["acc"], S["body"]
    m = round(MARGIN_IN * DPI)
    xl, xr = pw - TW + m, pw - m
    colw = xr - xl
    y = BLEED + int(S.get("back_top_in", 0.60) * DPI)
    _, y = L.text(xl, y, BACK_KICK, font("Montserrat-Bold.ttf", 48), acc, ls=5)
    y += 90
    f_h = L.fit(BACK_HEAD[0], "Montserrat-Black.ttf", colw, hi=150)
    _, y = L.text(xl, y, BACK_HEAD[0], f_h, txt)
    y += 30
    _, y = L.text(xl, y, BACK_HEAD[1], f_h, acc)
    y += 60 + extra
    L.d.rectangle([xl, y, xl + 220, y + 10], fill=acc)
    y += 90 + extra
    f_b = font("Montserrat-Medium.ttf", 56)
    for ln in L.wrap(BACK_BODY, f_b, colw):
        L.text(xl, y, ln, f_b, body)
        y += 84
    y += 90 + extra
    _, y = L.text(xl, y, BACK_INSIDE_HEAD, font("Montserrat-Bold.ttf", 60), acc, ls=7)
    y += 70
    f_i = font("Montserrat-SemiBold.ttf", 48)
    for item in BACK_INSIDE:
        L.d.rectangle([xl, y + 10, xl + 30, y + 40], fill=acc)
        for ln in L.wrap(item, f_i, colw - 80):
            L.text(xl + 80, y, ln, f_i, body)
            y += 66
        y += 26 + extra // 2
    y += 60 + extra
    f_a = font("Montserrat-SemiBold.ttf", 50)
    al = L.wrap(BACK_AUDIENCE, f_a, colw - 60)
    L.d.rectangle([xl, y, xl + 9, y + len(al) * 76 - 24], fill=acc)
    for ln in al:
        L.text(xl + 50, y, ln, f_a, txt)
        y += 76
    y += 50 + extra
    _, y = L.text(xl, y, cc.BACK_AUTHOR, font("Montserrat-Bold.ttf", 46), txt, ls=16, label="author")
    # disclaimer (+ credit) bottom-left, clear of the barcode corner
    bz_w = round(BARCODE_ZONE_IN[0] * DPI) + round(BARCODE_INSET_IN * DPI)
    f_d = font("Montserrat-Medium.ttf", 34)
    dis_w = (pw - bz_w - 60) - xl
    dl = L.wrap(BACK_DISCLAIMER, f_d, dis_w)
    cl = L.wrap(S["credit"], f_d, dis_w) if S["credit"] else []
    block = len(dl) * 50 + (len(cl) * 50 + 24 if cl else 0)
    dy = BLEED + TH - m - block + 12
    bz_top = ph - BLEED - round(BARCODE_INSET_IN * DPI) - round(BARCODE_ZONE_IN[1] * DPI)
    limit = min(dy - 40, bz_top) - 40
    if y > limit:
        raise SystemExit(f"back copy overflows (y={y}, limit={limit})")
    L.slack = limit - y
    L.d.line([(xl, dy - 40), (xl + dis_w, dy - 40)], fill=S["rule"], width=2)
    for ln in dl:
        L.text(xl, dy, ln, f_d, S["disc"], label="disclaimer")
        dy += 50
    dy += 24
    for ln in cl:
        L.text(xl, dy, ln, f_d, S["disc"], label="credit")
        dy += 50
    if cover is not None:
        assert_text_clear(L, cover, "back")
    return bg, L


# =========================================================================
# Build + audit
# =========================================================================
def build_wrap(S, pages, stem):
    g = geometry(pages)
    W, H, sw, bpw = g["W"], g["H"], g["sw"], g["bpw"]
    if pages == PAGE_COUNT and (abs(g["w_in"] - KDP_FULL_COVER_IN[0]) > 0.005
                                or abs(g["h_in"] - KDP_FULL_COVER_IN[1]) > 0.005):
        raise SystemExit(f"geometry {g['w_in']:.4f}x{g['h_in']} != KDP calculator {KDP_FULL_COVER_IN}")
    fbg, fL = S["front"](S, TW, TH, BLEED)
    bbg, bL = back_v2(S, bpw, H)
    bbg, bL = back_v2(S, bpw, H, extra=max(0, (bL.slack - 120) // 6))
    fold_band(bbg, S, bpw - round(FOLD_BAND_IN * DPI), bpw)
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
    art = Image.new("L", (W, H), 0)
    if getattr(fL, "art", None):
        a_, (ax, ay) = fL.art
        art.paste(a_, (bpw + sw + ax, ay))
    bad, ends = verify_wrap(txt.split()[3], W, H, sl, sr)
    final = Image.alpha_composite(img, txt).convert("RGB")
    final.save(OUT / f"{stem}.png", "PNG", dpi=(DPI, DPI))
    final.save(OUT / f"{stem}.pdf", "PDF", resolution=float(DPI), quality=95)
    print(f"  wrap {W}x{H}px = {W / DPI:.4f} x {H / DPI:.4f} in -> {OUT / (stem + '.pdf')}")
    print(f"  spine {sw}px = {g['spine_in']:.4f} in @ {pages}pp; {snote}")
    return dict(g=g, fbg=fbg, fL=fL, bbg=bbg, bL=bL, sL=sL, img=img, final=final,
                bad=bad, ends=ends, sl=sl, sr=sr, art=np.asarray(art) > 0)


def build_ebook(S, stem):
    bg, L = S["front"](S, EBOOK_PX[0], EBOOK_PX[1], 0)
    im = Image.alpha_composite(bg, L.im).convert("RGB")
    p = OUT / f"{stem}.jpg"
    im.save(p, "JPEG", quality=92, dpi=(DPI, DPI))
    print(f"  eBook {im.size} -> {p} ({p.stat().st_size / 1e6:.2f} MB)")
    return im, bg, L


def audit_v2(S, info, ebook):
    g, W, H = info["g"], info["g"]["W"], info["g"]["H"]
    sl, sr = info["sl"], info["sr"]
    bgimg = np.asarray(info["img"].convert("RGB")).astype(int)
    fin = np.asarray(info["final"]).astype(int)
    r = {"style": S["name"]}
    r["dims_in"] = (round(W / DPI, 4), round(H / DPI, 4), round(g["spine_in"], 4))
    r["dims_ok"] = (abs(W / DPI - KDP_FULL_COVER_IN[0]) <= 0.005 and abs(H / DPI - KDP_FULL_COVER_IN[1]) <= 0.005
                    and abs(g["spine_in"] - KDP_SPINE_IN) <= 0.005)
    r["zone_violations"] = info["bad"]
    r["spine_ends_in"] = [round(v, 3) for v in info["ends"]] if info["ends"] else None
    d = round(0.0625 * DPI)
    ref = bgimg[:, (sl + sr) // 2][:, None, :]
    r["fold_maxdev_from_spine_row"] = [int(np.abs(bgimg[:, x0:x1] - ref).max())
                                       for x0, x1 in ((sl - d, sl + d), (sr - d, sr + d))]
    ins = round(BARCODE_INSET_IN * DPI)
    bw, bh = round(KDP_BARCODE_IN[0] * DPI), round(KDP_BARCODE_IN[1] * DPI)
    bx1, by1 = sl - ins, H - BLEED - ins
    bx0, by0 = bx1 - bw, by1 - bh
    r["barcode_text_hits"] = [lab for lab, (x0, y0, x1, y1), _ in info["bL"].items
                              if x1 > bx0 - 38 and x0 < bx1 + 38 and y1 > by0 - 38 and y0 < by1 + 38]
    reg = fin[by0:by1, bx0:bx1]
    r["barcode_area_range"] = int((reg.max((0, 1)) - reg.min((0, 1))).max())   # flat field only
    fr = contrast_report(info["fbg"], info["fL"].items, labels=("",))
    bk = contrast_report(info["bbg"], info["bL"].items, labels=("",))
    er = contrast_report(ebook[1], ebook[2].items, labels=("",))
    t_col, a_col = info["sL"].spine_cols
    sp = [(f"spine {n} vs {e}", contrast_pair(c, S[e])) for n, c in (("title", t_col), ("author", a_col))
          for e in ("sp_top", "sp_bot")]
    r["contrast"] = [("front " + l, round(float(c), 2)) for l, c in fr] + \
        [("eBook " + l, round(float(c), 2)) for l, c in er] + \
        [("back " + l[:34], round(float(c), 2)) for l, c in bk] + [(l, round(c, 2)) for l, c in sp]
    r["min_contrast"] = min(c for _, c in r["contrast"])
    r["min_contrast_at"] = min(r["contrast"], key=lambda t: t[1])[0]
    r["trademark_verbatim"] = TRADEMARK in BACK_DISCLAIMER
    # palette separation: no DESIGN pixel near a sibling cover color. Pixels
    # inside a licensed illustration (concept B: its own colors) are counted
    # separately and reported, not failed.
    near = {n: np.abs(fin - np.array(c)).max(2) < 12 for n, c in SIBLING_COLOURS.items()}
    r["sibling_palette_px"] = {n: int((v & ~info["art"]).sum()) for n, v in near.items()}
    r["sibling_px_inside_licensed_art"] = {n: int((v & info["art"]).sum()) for n, v in near.items()}
    return r


def extra_strings(S):
    return [KICKER, SUB1, SUB2] + SECTIONS + ([S["credit"]] if S["credit"] else []) + S.get("strings", [])


def thumbs(S, ebook_img):
    for h, name in ((300, f"cover-thumbs-{S['key']}.png"), (150, f"cover-thumbs-150px-{S['key']}.png")):
        w = round(ebook_img.width * h / ebook_img.height)
        sheet = Image.new("RGB", (w + 24, h + 24), (255, 255, 255))
        sheet.paste(ebook_img.resize((w, h), Image.LANCZOS), (12, 12))
        sheet.save(OUT / name)


def run(style, pages):
    S = STYLES[style]
    print(f"== {S['name']} ({pages}pp)")
    info = build_wrap(S, pages, f"{SLUG}-Cover-Wrap-{S['key']}")
    ebook = build_ebook(S, f"{SLUG}-Cover-eBook-{S['key']}")
    thumbs(S, ebook[0])
    res = audit_v2(S, info, ebook)
    res["sibling_guard_nudged_px"] = getattr(ebook[2], "sibling_nudged", None), getattr(info["fL"], "sibling_nudged", None)
    res["spelling_unknown"] = spell_check()
    extra = subprocess.run(["aspell", "list", "--lang=en_US"], input=" ".join(extra_strings(S)),
                           capture_output=True, text=True).stdout.split()
    res["spelling_unknown_extra"] = sorted(set(extra))
    res["placeholder_hits"] = placeholder_hits() + placeholder_hits(extra_strings(S))
    why = pagecount_mismatch(PAGE_COUNT)
    res["pagecount"] = why or f"OK ({PAGE_COUNT})"
    fails = []
    if not res["dims_ok"]: fails.append("dimensions")
    if res["zone_violations"]: fails.append("zones")
    if not res["spine_ends_in"] or min(res["spine_ends_in"]) < SPINE_END_CLEAR_IN: fails.append("spine ends")
    if max(res["fold_maxdev_from_spine_row"]) > 2: fails.append("folds")
    if res["barcode_text_hits"] or res["barcode_area_range"] > 24: fails.append("barcode")
    if res["min_contrast"] < 4.5: fails.append("contrast")
    if any(res["sibling_palette_px"].values()): fails.append("sibling colors")
    if not res["trademark_verbatim"]: fails.append("trademark")
    ok_words = cc.SPELL_OK
    if set(res["spelling_unknown"]) - ok_words or set(res["spelling_unknown_extra"]) - ok_words - {"A&P"}:
        fails.append("spelling")
    if res["placeholder_hits"]: fails.append("placeholder copy")
    if why: fails.append("page count")
    res["AUDIT"] = "ALL PASS" if not fails else "FAIL -> " + ", ".join(fails)
    (OUT / f"cover-audit-{S['key']}.json").write_text(json.dumps(res, indent=1, default=str))
    for k_, v in res.items():
        if k_ != "contrast":
            print(f"  {k_}: {v}")
    return res, ebook[0]


def compare(fronts):
    """A/B/C fronts at 400 px wide + the PSI RE front (same pen name) for reference."""
    psi = Image.open(cc.ROOT.parent.parent / "RealEstate-PSI" / "Book-01-National" / "output"
                     / "RealEstate-National-Cover-eBook-final.jpg")
    items = [(f"{k}", im) for k, im in fronts] + [("PSI RE (reference)", psi.convert("RGB"))]
    w, pad, cap = 400, 30, 70
    h = round(w * 2560 / 1600)
    sheet = Image.new("RGB", (pad + len(items) * (w + pad), pad + h + cap), (238, 238, 236))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 30)
    for i, (lab, im) in enumerate(items):
        x = pad + i * (w + pad)
        sheet.paste(im.resize((w, h), Image.LANCZOS), (x, pad))
        tw_ = d.textlength(lab, font=f)
        d.text((x + (w - tw_) / 2, pad + h + 18), lab, font=f, fill=(30, 30, 34))
    p = OUT / "cover-concepts-compare.png"
    sheet.save(p)
    print("  ->", p)


def compare_sales(fronts):
    """Row 1: the three fronts at 450 px tall. Row 2: the same at 150 px wide,
    as they show in Amazon search results."""
    pad, cap = 30, 56
    big = [im.resize((round(im.width * 450 / im.height), 450), Image.LANCZOS) for _, im in fronts]
    small = [im.resize((150, round(im.height * 150 / im.width)), Image.LANCZOS) for _, im in fronts]
    W = pad + sum(b.width + pad for b in big)
    H = pad + 450 + cap + pad + small[0].height + cap
    sheet = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 26)
    x = pad
    for (lab, _), b, sm in zip(fronts, big, small):
        sheet.paste(b, (x, pad))
        d.text((x + (b.width - d.textlength(lab, font=f)) / 2, pad + 450 + 14), lab, font=f, fill=(30, 30, 34))
        sx = x + (b.width - 150) // 2
        sy = pad + 450 + cap + pad
        sheet.paste(sm, (sx, sy))
        d.rectangle([sx - 1, sy - 1, sx + 150, sy + sm.height], outline=(214, 214, 214))
        d.text((sx, sy + sm.height + 10), "150 px", font=font("Montserrat-Medium.ttf", 18), fill=(110, 110, 114))
        x += b.width + pad
    p = OUT / "cover-sales-compare.png"
    sheet.save(p)
    print("  ->", p)


def compare_reference(ref_path, key="P"):
    """Front next to the user's reference at 500 px tall, plus 150 px thumbnails.
    The reference is only displayed here; no cover art is derived from it."""
    H, pad = 500, 30
    sc = lambda im, h: im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    ref = Image.open(ref_path).convert("RGB")
    eb = Image.open(OUT / f"{SLUG}-Cover-eBook-{key}.jpg").convert("RGB")
    w = Image.open(OUT / f"{SLUG}-Cover-Wrap-{key}.png")
    fr = w.crop((w.width - (TW + BLEED), 0, w.width, w.height)).convert("RGB")
    items = [("Reference", sc(ref, H)), (f"{key} eBook front", sc(eb, H)), (f"{key} paperback front", sc(fr, H)),
             ("eBook, 150 px", eb.resize((150, 240), Image.LANCZOS)),
             ("paperback, 150 px", fr.resize((150, round(150 * fr.height / fr.width)), Image.LANCZOS))]
    W = pad + sum(max(i.width, 170) + pad for _, i in items)
    sheet = Image.new("RGB", (W, H + 2 * pad + 40), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    f = font("Montserrat-Bold.ttf", 18)
    x = pad
    for lab, im in items:
        sheet.paste(im, (x, pad))
        d.rectangle([x - 1, pad - 1, x + im.width, pad + im.height], outline=(210, 210, 210))
        d.text((x, pad + im.height + 12), lab, font=f, fill=(40, 40, 44))
        x += max(im.width, 170) + pad
    p = OUT / f"cover-{key}-vs-reference.png"
    sheet.save(p)
    print("  ->", p)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--style", choices=sorted(STYLES) + ["all", "sales"], default="premium")  # user chose P (premium S-curve) 2026-10-06, replacing S1
    ap.add_argument("--pages", type=int, default=PAGE_COUNT)
    ap.add_argument("--reference", help="image to show beside the front in cover-<KEY>-vs-reference.png")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    styles = (sorted(STYLES, key=lambda s: STYLES[s]["key"]) if a.style == "all"
              else ["s1", "s2", "s3"] if a.style == "sales" else [a.style])
    results, fronts = {}, []
    for st in styles:
        res, im = run(st, a.pages)
        results[STYLES[st]["key"]] = res["AUDIT"]
        fronts.append((STYLES[st]["key"], im))
    if a.style == "all":
        compare(fronts)
    if a.style == "sales":
        compare_sales(fronts)
    if a.reference:
        compare_reference(a.reference, STYLES[styles[0]]["key"])
    print("SUMMARY:", results)
    if any(v != "ALL PASS" for v in results.values()):
        raise SystemExit(1)
