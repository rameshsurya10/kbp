#!/usr/bin/env python3
"""
EPA 608 final cover (2026-11-12): the user's chosen FRONT is concept B in
cover_concepts.py (GAUGE photo full bleed, dark top gradient, huge condensed
EPA 608, safety-yellow title band, yellow 800 starburst, dark foot band with the
author in yellow). This script lays that front out again at trim + bleed, adds a
dark spine and a dark/safety-yellow back, and audits every text box against
KDP's margins. Modelled on CRCST/Book-01-HSPA-CRCST/cover_wrap.py.

  * the only raster art is the licensed Pexels photo cover/front-art-GAUGE.jpg
    (cover/front-art-GAUGE-SOURCE.txt); all type is drawn live;
  * every count printed is a true count of the built book (800 = 500 chapter
    + 3 x 100; 25/25/25/25 by section; 10 review chapters = Ch2-11; 8 figures
    F1-F8; 42 abbreviations; 82 glossary terms; Plans A/B/C = four weeks, two
    weeks, seven days);
  * nothing says official / EPA-approved / actual exam questions; no EPA logo or
    seal-like device; no passing percentage; no "2027 question bank" claim;
  * no barcode, ISBN or white box: KDP prints its own barcode in the clear
    bottom-right zone of the back;
  * the CONVENTIONS.md section 6 disclaimer is on the back, verbatim.

KDP geometry (paperback, black ink, white paper, 8.5 x 11): spine =
PAGE_COUNT x 0.002252 in. Re-confirm on kdp.amazon.com/cover-calculator.

    python3 cover_wrap.py   # output/EPA608-2027-Cover-Wrap.{pdf,png}, -Cover-Wrap-preview.png,
                            # -Cover-eBook.jpg, -Cover-eBook-150px.png, cover-audit.json
"""
import json
import subprocess
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

import cover_concepts as cc
from cover_concepts import (B_BAND, B_DARK, SAFETY, draw_tracked, fit_size, font, photo, starburst,
                            tracked_width, vgrad)

ROOT = cc.ROOT
OUT = ROOT / "output"
SLUG = "EPA608-2027"
DPI = 300
TRIM_W_IN, TRIM_H_IN, BLEED_IN = 8.5, 11.0, 0.125
IN_PER_PAGE = 0.002252
PAGE_COUNT = 307                       # pdfinfo output/EPA608-2027-KDP.pdf (2026-11-12); checked at run time
SPINE_IN = round(PAGE_COUNT * IN_PER_PAGE, 3)
TW, TH, B = cc.TW, cc.TH, round(BLEED_IN * DPI)
SW = round(SPINE_IN * DPI)
W, H = 2 * TW + SW + 2 * B, TH + 2 * B
BACK_X, SPINE_X, FRONT_X = B, B + TW, B + TW + SW       # trim-left of each panel
EDGE = round(0.375 * DPI)              # text from every trim edge
FOLD = round(0.25 * DPI)               # front/back text from the spine folds
SPINE_FOLD = round(0.10 * DPI)         # spine text from each fold (KDP min 0.0625)
SPINE_END = round(0.375 * DPI)         # spine text from trimmed top/bottom
BARCODE = (round(2.4 * DPI), round(1.6 * DPI))          # 2.0 x 1.2 barcode + margin
BARCODE_INSET = round(0.25 * DPI)
EBOOK = (1600, 2560)
MARGIN = cc.MARGIN

N_ITEMS = 800                          # badge count (read by qa/listing_consistency.py)
EXAM_LEN = 100
assert (N_ITEMS, EXAM_LEN) == (cc.N_ITEMS, cc.EXAM_LEN)

WHITE = (255, 255, 255)
SUB_ON_DARK = (214, 220, 230)
CARD = (250, 250, 247)
CARD_Y = (255, 243, 196)               # pale safety yellow
INK = (16, 22, 34)
RULE = (222, 210, 170)

DISCLAIMER = ("This book is an independent study guide. It is not affiliated with, sponsored by or endorsed by "
              "the U.S. Environmental Protection Agency or by any certifying program, and it contains no questions "
              "from the EPA test bank. Regulations change, so check the current rule in 40 CFR Part 82 and confirm "
              "exam details with your certifying program.")
assert DISCLAIMER in (ROOT / "CONVENTIONS.md").read_text(encoding="utf-8")
assert DISCLAIMER in (ROOT / "manuscript" / "00-front-matter.md").read_text(encoding="utf-8")

SUB_LINES = ["3 Full-Length 100-Question Universal Practice Exams", "Core · Type I · Type II · Type III",
             "Covers A2L & A3 Refrigerants"]                 # concept B's foot band (read by the listing gate)
assert SUB_LINES == cc.SUB_LINES
# The book's headline features (reference list the gate checks; each is also printed on the back).
CHECKLIST = ["800 Practice Questions", "3 Full-Length Exams", "Answer Explanations",
             "Plain-English Review", "Study Plans"]

BACK_HEAD = [("Your Complete Study Guide for the", None), ("", "EPA Section 608 Universal Exam")]
BACK_BODY = ("Organized around the topic list EPA publishes for each part of the Section 608 technician exam, "
             "this guide teaches Core, Type I, Type II and Type III in plain English and then tests it: 500 "
             "chapter questions across 10 review chapters, plus three full-length 100-question Universal practice "
             "exams with 25 questions from each section. Every explanation shows why the right answer is right "
             "and where each of the other choices goes wrong.")
ICONS = [("book", ["800", "Practice", "Questions"]), ("doc", ["3 Full-Length", "100-Question", "Exams"]),
         ("bulb", ["Explanations", "for Every", "Answer Choice"]), ("bars", ["Core", "Type I · II", "Type III"]),
         ("flame", ["A2L & A3", "Refrigerants", "Covered"])]
INSIDE_L = ["500 chapter questions in 10 review chapters",
            "3 full-length 100-question exams",
            "An explanation for every answer choice",
            "Scoring worksheets by section",
            "Every question in print: no downloads"]
INSIDE_R = ["Plain-English review of Core, Type I, II and III",
            "Both leak-repair programs, side by side",
            "8 original figures",
            "82-term glossary + 42 abbreviations",
            "4-week, 2-week and 7-day study plans"]
WHO = ["HVAC/R students preparing for the Section 608 exam",
       "Technicians getting certified for Type I, II, III or Universal",
       "Anyone retaking the exam who wants a fresh, structured plan"]


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


class Rec:
    """Draw text and record its box (canvas coords) so the audit checks what was placed."""

    def __init__(self, im, panel, ox=0, oy=0):
        self.d, self.panel, self.ox, self.oy, self.items = ImageDraw.Draw(im), panel, ox, oy, []

    def add(self, s, box):
        l, t, r, b = box
        self.items.append((self.panel, s, (l + self.ox, t + self.oy, r + self.ox, b + self.oy)))

    def text(self, xy, s, f, fill, anchor=None):
        self.d.text(xy, s, font=f, fill=fill, anchor=anchor)
        self.add(s, self.d.textbbox(xy, s, font=f, anchor=anchor))

    def tracked(self, xy, s, f, fill, track, anchor="l"):
        w = draw_tracked(self.d, xy, s, f, fill, track, anchor)
        x = xy[0] - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        _, t, _, b = self.d.textbbox((0, xy[1]), s, font=f)
        self.add(s, (x, t, x + w, b))


# ---- front (concept B, at any trim height, with optional bleed) ---------------
FOOT_H = 720                           # concept B's dark foot band height


@lru_cache(maxsize=None)
def gauge_scaled(scale):
    src = photo("GAUGE")
    return src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)


def front_photo(w, h, bleed):
    """Concept B's GAUGE framing (cover_crop fx 0.50, fy 0.40, zoom 1.3 at 8.5 x 11) extended by
    `bleed`. For a taller canvas (eBook) the photo is enlarged just enough that the frame still
    ends, at the foot band, on the same source row as the print cover, so nothing below the
    print crop (the drink bottle under the gauges) comes into view; the extra height goes on top."""
    src = photo("GAUGE")
    s0 = max(TW / src.width, TH / src.height) * 1.3
    w0, h0 = round(src.width * s0), round(src.height * s0)
    x0 = min(max(0, round(w0 * 0.50 - TW / 2)), w0 - TW)
    y0 = min(max(0, round(h0 * 0.40 - TH / 2)), h0 - TH)
    if h == TH:
        im, x, y = gauge_scaled(s0), x0, y0
    else:
        src_bottom = (y0 + TH - FOOT_H) / s0                     # source row at the foot band's top
        s = max(s0, (h - FOOT_H) / src_bottom)
        im = gauge_scaled(s)
        x = round((x0 + TW / 2) / s0 * s - w / 2)                # same horizontal centre
        y = round(src_bottom * s) - (h - FOOT_H)
    assert x - bleed >= 0 and y - bleed >= 0 and x + w + bleed <= im.width and y + h + bleed <= im.height
    return im.crop((x - bleed, y - bleed, x + w + bleed, y + h + bleed))


def front(w, h, rec_ox=0, rec_oy=0, bleed=0):
    """Concept B on a canvas of trim w x h plus `bleed` px all round. At w x h = TW x TH and
    bleed 0 it reproduces cover_concepts.concept_b() (checked in main())."""
    cw, ch = w + 2 * bleed, h + 2 * bleed
    arr = np.asarray(front_photo(w, h, bleed), float)
    arr = np.clip(255 * (arr / 255) ** 0.88 * np.array([1.08, 1.02, 0.95]), 0, 255)
    grad_end = 0.52 * (TH - 1) + 0.30 * (h - TH)
    t = np.clip(1 - (np.arange(ch) - bleed) / grad_end, 0, 1)
    a = (0.94 * (3 * t ** 2 - 2 * t ** 3))[:, None, None]
    arr = arr * (1 - a) + np.array(B_DARK) * a
    im = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(im)
    R = Rec(im, "front", rec_ox, rec_oy)
    cx = bleed + w // 2
    R.tracked((cx, bleed + 170), cc.KICKER, font("Montserrat-Bold.ttf", 84), SAFETY, 16, "c")
    f = fit_size(d, cc.TITLE_MAIN, "Anton-Regular.ttf", w - 2 * MARGIN, 1100)
    x0, t0, x1, b0 = d.textbbox((0, 0), cc.TITLE_MAIN, font=f)
    top = bleed + 330
    R.text((cx - (x1 - x0) / 2 - x0, top - t0), cc.TITLE_MAIN, f, WHITE)
    yb = top + (b0 - t0)
    band_y0, band_h = yb + 70, 270
    d.rectangle((0, band_y0, cw, band_y0 + band_h), fill=SAFETY)
    fb = fit_size(d, cc.TITLE_REST_UP, "Montserrat-Black.ttf", w - 2 * MARGIN, 140, track_em=0.03)
    _, tt, _, bb = d.textbbox((0, 0), cc.TITLE_REST_UP, font=fb)
    R.tracked((cx, band_y0 + (band_h - (bb - tt)) / 2 - tt), cc.TITLE_REST_UP, fb, B_DARK, fb.size * 0.03, "c")
    # starburst badge, left over the plain wall/conduit (keeps the gauges clear)
    bx, by = bleed + 470, band_y0 + band_h + 400
    starburst(d, bx, by, 330, 282, 24, WHITE)
    starburst(d, bx, by, 312, 266, 24, SAFETY)
    Rb = 300                                                    # cover_concepts.badge_text, recorded
    R.text((bx, by - Rb * 0.17), str(N_ITEMS), font("Montserrat-Black.ttf", Rb * 0.60), B_DARK, "mm")
    R.tracked((bx, by + Rb * 0.17), "PRACTICE", font("Montserrat-Black.ttf", Rb * 0.155), B_DARK, 3, "c")
    R.tracked((bx, by + Rb * 0.37), "QUESTIONS", font("Montserrat-Black.ttf", Rb * 0.155), B_DARK, 3, "c")
    # bottom subtitle band
    by0 = bleed + h - FOOT_H
    im.paste(Image.new("RGB", (cw, ch - by0), B_BAND), (0, by0))
    d.rectangle((0, by0, cw, by0 + 18), fill=SAFETY)
    fs = fit_size(d, SUB_LINES[0], "Montserrat-SemiBold.ttf", w - 2 * MARGIN, 76)
    y = by0 + 80
    for ln in SUB_LINES:
        R.text((cx, y), ln, fs, WHITE, "ma")
        y += int(fs.size * 1.32)
    assert y + 30 < bleed + h - 260, y
    assert by + 330 < by0 - 40, ("starburst runs into the subtitle band", by, by0)
    R.tracked((cx, bleed + h - 250), cc.AUTHOR, font("Montserrat-Bold.ttf", 72), SAFETY, 20, "c")
    return im, R.items


# ---- back --------------------------------------------------------------------
def icon(d, kind, cx, cy, r, col, ink):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=ink, width=5)
    s, wl = r * 0.42, 9
    if kind == "book":
        d.polygon([(cx, cy - s * 0.55), (cx - s, cy - s * 0.75), (cx - s, cy + s * 0.65), (cx, cy + s * 0.85)], outline=ink, width=wl)
        d.polygon([(cx, cy - s * 0.55), (cx + s, cy - s * 0.75), (cx + s, cy + s * 0.65), (cx, cy + s * 0.85)], outline=ink, width=wl)
    elif kind == "doc":
        d.rounded_rectangle((cx - s * 0.75, cy - s, cx + s * 0.75, cy + s), 10, outline=ink, width=wl)
        for k in range(3):
            yy = cy - s * 0.45 + k * s * 0.45
            d.line((cx - s * 0.4, yy, cx + s * 0.4, yy), fill=ink, width=wl)
    elif kind == "bulb":
        d.ellipse((cx - s * 0.6, cy - s, cx + s * 0.6, cy + s * 0.2), outline=ink, width=wl)
        d.rectangle((cx - s * 0.3, cy + s * 0.3, cx + s * 0.3, cy + s * 0.75), outline=ink, width=wl)
        for a in (-50, -90, -130):
            u = np.radians(a)
            d.line((cx + s * 0.85 * np.cos(u), cy - s * 0.4 + s * 0.85 * np.sin(u),
                    cx + s * 1.15 * np.cos(u), cy - s * 0.4 + s * 1.15 * np.sin(u)), fill=ink, width=wl)
    elif kind == "bars":
        for k, hh in enumerate((0.6, 1.0, 1.5)):
            x = cx - s * 0.75 + k * s * 0.6
            d.rectangle((x, cy + s * 0.75 - s * hh, x + s * 0.38, cy + s * 0.75), fill=ink)
        d.line((cx - s, cy + s * 0.85, cx + s, cy + s * 0.85), fill=ink, width=wl)
    elif kind == "flame":                                # teardrop flame, point up
        def drop(k, dy):
            return [(cx + k * s * 0.80 * np.sin(v) * np.sin(v / 2), cy + dy - k * s * 1.05 * np.cos(v))
                    for v in np.linspace(0, 2 * np.pi, 90)]
        d.polygon(drop(1.0, s * 0.05), outline=ink, width=wl)
        d.polygon(drop(0.45, s * 0.55), fill=ink)

def check(d, x, y, sz, col, tick=WHITE):
    d.ellipse((x, y, x + sz, y + sz), fill=col)
    d.line([(x + sz * 0.25, y + sz * 0.52), (x + sz * 0.43, y + sz * 0.70), (x + sz * 0.76, y + sz * 0.32)],
           fill=tick, width=max(4, int(sz * 0.14)), joint="curve")


def gauge_icon(d, cx, cy, r, col, wl=12):
    """Line drawing of a manifold gauge dial: bezel, scale ticks, needle and hub (no numbers)."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=wl)
    d.ellipse((cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86), outline=col, width=wl // 2)
    for k in range(11):
        a = np.radians(135 + k * 27)
        r0 = r * (0.62 if k % 5 == 0 else 0.70)
        d.line((cx + r0 * np.cos(a), cy + r0 * np.sin(a), cx + r * 0.80 * np.cos(a), cy + r * 0.80 * np.sin(a)),
               fill=col, width=wl // 2 + 2)
    a = np.radians(300)
    d.line((cx, cy, cx + r * 0.66 * np.cos(a), cy + r * 0.66 * np.sin(a)), fill=col, width=wl)
    d.ellipse((cx - r * 0.1, cy - r * 0.1, cx + r * 0.1, cy + r * 0.1), fill=col)
    d.rectangle((cx - r * 0.16, cy + r, cx + r * 0.16, cy + r * 1.25), fill=col)        # stem


def back():
    """Back panel on a canvas with bleed on top, bottom and left (the spine side is trim)."""
    bw = TW + B
    src = photo("GAUGE")
    s = bw / (src.width * 0.62)
    ph = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    x = round(ph.width * 0.62 - bw / 2)
    y = round(ph.height * 0.50 - 850)
    ph = ph.crop((x, y, x + bw, y + 1700))
    im = vgrad(bw, H, B_BAND, B_DARK)
    strip = Image.blend(ph, Image.new("RGB", ph.size, B_DARK), 0.86)
    fade = np.clip((1700 - np.arange(1700)) / 500, 0, 1)                 # fade the photo out into the dark
    im.paste(strip, (0, 0), Image.fromarray(np.repeat((fade * 255)[:, None], bw, 1).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    R = Rec(im, "back")
    L, Rt = B + EDGE + 30, B + TW - FOLD - 10           # text column, canvas x
    y = B + 160
    widest = max((p + (h or "") for p, h in BACK_HEAD), key=lambda s: d.textlength(s, font=font("Montserrat-Bold.ttf", 100)))
    fh = fit_size(d, widest, "Montserrat-Bold.ttf", Rt - L, 132)
    for plain, hot in BACK_HEAD:
        R.text((L, y), plain, fh, WHITE)
        if hot:
            R.text((L + d.textlength(plain, font=fh), y), hot, fh, SAFETY)
        y += round(fh.size * 1.22)
    y += 20
    d.rectangle((L, y, L + 240, y + 14), fill=SAFETY)
    y += 64
    fb = font("Montserrat-SemiBold.ttf", 52)
    for ln in wrap(d, BACK_BODY, fb, Rt - L):
        R.text((L, y), ln, fb, SUB_ON_DARK)
        y += 72
    # icon row
    y += 70
    n, r = len(ICONS), 112
    step = (Rt - L) / n
    fl = font("Montserrat-Bold.ttf", 42)
    for i, (kind, label) in enumerate(ICONS):
        cx = L + step * (i + 0.5)
        icon(d, kind, cx, y + r, r, SAFETY, B_DARK)
        for k, ln in enumerate(label):
            R.text((cx, y + 2 * r + 28 + k * 52), ln, fl, WHITE, "ma")
    y += 2 * r + 28 + 3 * 52 + 90
    # INSIDE THIS BOOK card
    fi = font("Montserrat-SemiBold.ttf", 44)
    colw = (Rt - L + 20) / 2
    rows = [[wrap(d, it, fi, colw - 130) for it in col] for col in (INSIDE_L, INSIDE_R)]
    col_h = [sum(58 * len(ls) + 34 for ls in col) for col in rows]
    cy0, card_h = y, 135 + max(col_h) + 30
    d.rounded_rectangle((L - 40, cy0, Rt + 20, cy0 + card_h), 36, fill=CARD)
    ft = font("Montserrat-Black.ttf", 54)
    tab_w = tracked_width(d, "INSIDE THIS BOOK", ft, 4) + 90
    d.rounded_rectangle((L - 40, cy0 - 40, L - 40 + tab_w, cy0 + 66), 22, fill=SAFETY)
    R.tracked((L + 5, cy0 - 24), "INSIDE THIS BOOK", ft, B_DARK, 4)
    for c, col in enumerate(rows):
        x = L + c * colw
        yy_ = cy0 + 135
        for lines in col:
            check(d, x, yy_ + 4, 50, B_BAND, SAFETY)
            for k, ln in enumerate(lines):
                R.text((x + 74, yy_ + k * 58), ln, fi, INK)
            yy_ += 58 * len(lines) + 34
        assert yy_ <= cy0 + card_h, ("inside card overflow", yy_)
    d.line((L + colw - 34, cy0 + 135, L + colw - 34, cy0 + card_h - 50), fill=RULE, width=4)
    y = cy0 + card_h + 75
    # WHO THIS BOOK IS FOR card
    fw = fi
    who_w = Rt - L - 400
    who_lines = [wrap(d, it, fw, who_w) for it in WHO]
    who_h = 150 + sum(58 * len(ls) + 26 for ls in who_lines) + 30
    d.rounded_rectangle((L - 40, y, Rt + 20, y + who_h), 36, fill=CARD_Y)
    R.tracked((L + 10, y + 46), "WHO THIS BOOK IS FOR", font("Montserrat-Black.ttf", 56), B_BAND, 4)
    wy = y + 150
    for lines in who_lines:
        d.ellipse((L + 14, wy + 18, L + 36, wy + 40), fill=B_BAND)
        for k, ln in enumerate(lines):
            R.text((L + 62, wy + k * 58), ln, fw, INK)
        wy += 58 * len(lines) + 26
    assert wy <= y + who_h, ("who card overflow", wy)
    gr = min(150, (who_h - 110) / 2.5)
    gauge_icon(d, Rt - 175, y + who_h / 2 - gr * 0.15, gr, B_BAND)
    who_bot = y + who_h
    # disclaimer, bottom-left, clear of the barcode zone
    bz_x0 = B + TW - BARCODE_INSET - BARCODE[0]
    fd = font("Montserrat-SemiBold.ttf", 36)
    lines = wrap(d, DISCLAIMER, fd, bz_x0 - 80 - L)
    y = B + TH - EDGE - 40 - 52 * len(lines)
    assert y > who_bot + 70, ("disclaimer runs into the who card", y, who_bot)
    for ln in lines:
        R.text((L, y), ln, fd, SUB_ON_DARK)
        y += 52
    return im, R.items


# ---- spine -------------------------------------------------------------------
SPINE_TITLE = [("EPA 608", "Anton-Regular.ttf", 0.80, WHITE),
               ("   Universal Exam Study Guide ", "Montserrat-Bold.ttf", 0.36, WHITE),
               ("2027", "Montserrat-Bold.ttf", 0.36, SAFETY)]


def spine():
    """Text is drawn on a transparent strip lying on its side, rotated, and measured from the
    rendered alpha (not from the anchor), so the fold/trim audit sees the actual ink."""
    im = vgrad(SW, H, B_BAND, B_DARK)
    strip = Image.new("RGBA", (H, SW), (0, 0, 0, 0))      # drawn horizontally, then rotated
    d = ImageDraw.Draw(strip)
    avail = SW - 2 * SPINE_FOLD
    mid = SW / 2
    x = B + SPINE_END + 40
    for s, name, k, col in SPINE_TITLE:
        f = font(name, avail * k)
        d.text((x, mid), s, font=f, fill=col, anchor="lm")
        x += d.textlength(s, font=f)
    fa = font("Montserrat-Bold.ttf", avail * 0.32)
    aw = tracked_width(d, cc.AUTHOR, fa, 10)
    ax = H - B - SPINE_END - 40 - aw
    _, at, _, ab = d.textbbox((0, 0), cc.AUTHOR, font=fa)
    draw_tracked(d, (ax, mid - (at + ab) / 2), cc.AUTHOR, fa, SAFETY, 10)
    gx = (x + ax) / 2                                    # small yellow diamond between title and author
    d.polygon([(gx, mid - 20), (gx + 20, mid), (gx, mid + 20), (gx - 20, mid)], fill=SAFETY)
    assert x + 120 < ax, "spine title runs into the author"
    rot = strip.rotate(-90, expand=True)                  # reads top to bottom (US convention)
    assert rot.size == (SW, H)
    im.paste(rot, (0, 0), rot)
    alpha = np.asarray(rot.getchannel("A")) > 8
    cols, rows = np.where(alpha.any(axis=0))[0], np.where(alpha.any(axis=1))[0]
    ink = (int(cols.min()), int(rows.min()), int(cols.max()) + 1, int(rows.max()) + 1)
    return im, [ink]


# ---- assemble + audit ----------------------------------------------------------
def audit(items, spine_boxes):
    bad = []
    tx0, tx1, ty0, ty1 = B, W - B, B, H - B
    bx0, by0 = SPINE_X - BARCODE_INSET - BARCODE[0], ty1 - BARCODE_INSET - BARCODE[1]
    for panel, s, (l, t, r, b) in items:
        if panel == "back":
            lim = (tx0 + EDGE, ty0 + EDGE, SPINE_X - FOLD, ty1 - EDGE)
        else:
            lim = (FRONT_X + FOLD, ty0 + EDGE, tx1 - EDGE, ty1 - EDGE)
        if l < lim[0] or t < lim[1] or r > lim[2] or b > lim[3]:
            bad.append(f"{panel} text outside safe area: {s[:40]!r} {(round(l), round(t), round(r), round(b))} vs {lim}")
        if panel == "back" and r > bx0 and b > by0:
            bad.append(f"text in barcode zone: {s[:40]!r}")
    for l, t, r, b in spine_boxes:
        if l < SPINE_FOLD or r > SW - SPINE_FOLD:
            bad.append(f"spine ink within {SPINE_FOLD}px of a fold: {(l, r)} of {SW}")
        if t < B + SPINE_END or b > H - B - SPINE_END:
            bad.append(f"spine ink within 0.375in of trim: {(t, b)}")
    return bad


def barcode_zone_clear(wrap_im):
    """The barcode zone must be plain background: no text, no white box (KDP prints its own)."""
    x1 = SPINE_X - BARCODE_INSET
    y1 = H - B - BARCODE_INSET
    z = np.asarray(wrap_im.crop((x1 - BARCODE[0], y1 - BARCODE[1], x1, y1)), float)
    return float(z.max()), float(z.std())


def preview(wrap_im):
    sc = 1800 / W
    p = wrap_im.resize((1800, round(H * sc)), Image.LANCZOS)
    d = ImageDraw.Draw(p)
    S = lambda v: round(v * sc)                                            # noqa: E731
    d.rectangle((S(B), S(B), S(W - B), S(H - B)), outline=(0, 200, 255), width=1)        # trim
    for xx in (SPINE_X, FRONT_X):
        d.line((S(xx), 0, S(xx), p.height), fill=(255, 60, 200), width=1)                 # folds
    x1, y1 = SPINE_X - BARCODE_INSET, H - B - BARCODE_INSET
    d.rectangle((S(x1 - BARCODE[0]), S(y1 - BARCODE[1]), S(x1), S(y1)), outline=(255, 60, 60), width=2)
    return p


def main():
    cc.assert_counts()
    pdf_pages = int(subprocess.run(["pdfinfo", str(OUT / f"{SLUG}-KDP.pdf")], capture_output=True, text=True)
                    .stdout.split("Pages:")[1].split()[0])
    assert pdf_pages == PAGE_COUNT, f"interior is {pdf_pages} pages; update PAGE_COUNT"
    # the front is concept B: same pixels at trim size without bleed
    ref = np.asarray(cc.concept_b(), int)
    got = np.asarray(front(TW, TH)[0], int)
    front_diff = int(np.abs(ref - got).max())
    wrap_im = Image.new("RGB", (W, H), B_DARK)
    b_im, b_items = back()
    wrap_im.paste(b_im, (0, 0))
    f_im, f_items = front(TW, TH, rec_ox=FRONT_X - B, rec_oy=0, bleed=B)
    wrap_im.paste(f_im.crop((B, 0, f_im.width, f_im.height)), (FRONT_X, 0))
    s_im, s_boxes = spine()
    wrap_im.paste(s_im, (SPINE_X, 0))
    bad = audit(b_items + f_items, s_boxes)
    if front_diff > 2:
        bad.append(f"front differs from concept B by up to {front_diff} levels")
    zmax, zstd = barcode_zone_clear(wrap_im)
    if zmax > 120 or zstd > 12:
        bad.append(f"barcode zone not plain background (max {zmax:.0f}, std {zstd:.1f})")
    geo = dict(pages=PAGE_COUNT, spine_in=SPINE_IN, spine_px=SW, w_px=W, h_px=H, w_in=round(W / DPI, 3),
               h_in=round(H / DPI, 3), expected_w_in=round(2 * TRIM_W_IN + SPINE_IN + 2 * BLEED_IN, 3),
               expected_h_in=TRIM_H_IN + 2 * BLEED_IN)
    if abs(geo["w_in"] - geo["expected_w_in"]) > 0.005 or abs(geo["h_in"] - geo["expected_h_in"]) > 0.005:
        bad.append(f"wrap size {geo['w_in']} x {geo['h_in']} in != {geo['expected_w_in']} x {geo['expected_h_in']}")
    l, t, r, b = s_boxes[0]
    spine_clear = dict(ink_box_px=s_boxes[0], left_fold_in=round(l / DPI, 3), right_fold_in=round((SW - r) / DPI, 3),
                       top_trim_in=round((t - B) / DPI, 3), bottom_trim_in=round((H - B - b) / DPI, 3))
    # eBook: same front design re-laid at 1:1.6 (KDP's ideal), then scaled
    eb_h = round(TW * EBOOK[1] / EBOOK[0])
    e_im, e_items = front(TW, eb_h)
    for _, s, (l, t, r, b) in e_items:
        if l < EDGE or t < EDGE or r > TW - EDGE or b > eb_h - EDGE:
            bad.append(f"eBook text near the edge: {s[:40]!r}")
    OUT.mkdir(exist_ok=True)
    wrap_im.save(OUT / f"{SLUG}-Cover-Wrap.png", dpi=(DPI, DPI))
    wrap_im.save(OUT / f"{SLUG}-Cover-Wrap.pdf", resolution=DPI)
    preview(wrap_im).save(OUT / f"{SLUG}-Cover-Wrap-preview.png")
    eb = e_im.resize(EBOOK, Image.LANCZOS)
    eb.save(OUT / f"{SLUG}-Cover-eBook.jpg", quality=92)
    eb.resize((150, 240), Image.LANCZOS).save(OUT / f"{SLUG}-Cover-eBook-150px.png")
    report = dict(geometry=geo, spine_clearance=spine_clear, front_vs_concept_b_max_diff=front_diff,
                  barcode_zone=dict(max=zmax, std=round(zstd, 2)), violations=bad,
                  n_text=len(b_items) + len(f_items) + len(s_boxes))
    (OUT / "cover-audit.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(geo), "\n ", json.dumps(spine_clear), f"\n  front vs concept B max diff {front_diff}",
          f"\n  violations: {len(bad)}")
    for v in bad:
        print("   ", v)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
