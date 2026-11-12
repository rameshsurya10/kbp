#!/usr/bin/env python3
"""
CRCST final cover (2026-11-03): the user's chosen FRONT is concept B in
cover_concepts.py (TRAY photo full bleed, dark top gradient, huge white CRCST,
gold EXAM STUDY GUIDE 2027 band, gold 900 starburst, navy subtitle band with
the author). This script lays that front out again at trim + bleed, adds a
navy spine and a navy/gold back, and audits every text box against KDP's
margins. Adapted from the sister book's CCMA/Book-01-NHA-CCMA/cover_wrap.py.

  * the only raster art is the licensed Pexels photo cover/front-art-TRAY.jpg
    (cover/front-art-TRAY-SOURCE.txt); all type is drawn live;
  * every count printed is a true count of the built book (900 = 600 chapter
    + 2 x 150; 13 review chapters = Ch2-14; 11 figures F1-F11; 86 abbreviations;
    259 glossary terms; Plans A/B/C = six weeks, three weeks, ten days);
  * no barcode, ISBN, author bio, (R) or passing percentage: KDP prints its own
    barcode in the clear bottom-right zone;
  * the EXAM-FACTS.md section 9 disclaimer is on the back, verbatim.

KDP geometry (paperback, black ink, white paper, 8.5 x 11): spine =
PAGE_COUNT x 0.002252 in. Re-confirm on kdp.amazon.com/cover-calculator.

    python3 cover_wrap.py        # output/CRCST2027-Cover-Wrap.{pdf,png}, -eBook.jpg, cover-audit.json
"""
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw

import cover_concepts as cc
from cover_concepts import (B_BAND, B_DARK, GOLD, cover_crop, draw_tracked, fit_size, font, photo, starburst,
                            tracked_width, vgrad)

ROOT = cc.ROOT
OUT = ROOT / "output"
SLUG = "CRCST2027"
DPI = 300
TRIM_W_IN, TRIM_H_IN, BLEED_IN = 8.5, 11.0, 0.125
IN_PER_PAGE = 0.002252
PAGE_COUNT = 352                       # pdfinfo output/CRCST2027-KDP.pdf (2026-11-03); checked at run time
SPINE_IN = round(PAGE_COUNT * IN_PER_PAGE, 3)
TW, TH, B = 2550, 3300, round(BLEED_IN * DPI)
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

N_ITEMS = 900                          # badge count (read by qa/listing_consistency.py)
EXAM_LEN = 150
assert (N_ITEMS, EXAM_LEN) == (cc.N_ITEMS, cc.EXAM_LEN)

WHITE = (255, 255, 255)
SUB_ON_NAVY = (204, 218, 236)
SKY = (120, 180, 232)                  # the drape blue of the photo, lifted for navy
CARD = (250, 250, 247)
CARD_BLUE = (226, 238, 249)
INK = (16, 32, 56)
RULE = (226, 214, 180)

DISCLAIMER = ("CRCST and HSPA are used only to identify the certification exam this book helps you prepare for. "
              "This book is independent and is not affiliated with, sponsored by, or endorsed by the Healthcare "
              "Sterile Processing Association (HSPA).")
assert DISCLAIMER in (ROOT / "EXAM-FACTS.md").read_text(encoding="utf-8")
assert DISCLAIMER in (ROOT / "manuscript" / "00-front-matter.md").read_text(encoding="utf-8")

SUB_LINES = ["900 Practice Questions + 2 Full-Length", "150-Question Practice Exams", "+ Plain-English Review"]
assert SUB_LINES == cc.SUB_LINES
# The book's headline features (the CCMA front drew these on a clipboard; concept B has none,
# so here they are the reference list the gate checks; each is also printed on the back).
CHECKLIST = ["900 Practice Questions", "2 Full-Length Exams", "Answer Explanations",
             "Plain-English Review", "Study Plans"]

BACK_HEAD = [("Your Complete Study Guide for", None), ("the ", "HSPA CRCST Exam")]
BACK_BODY = ("Built on the seven sections of HSPA's current CRCST Exam Content Outline, this guide teaches "
             "every topic in plain English and then tests it: 600 chapter questions across 13 review chapters, "
             "plus two full-length 150-question practice exams. Every explanation shows why the right answer "
             "is right and why each of the other choices is wrong.")
ICONS = [("book", ["900", "Practice", "Questions"]), ("doc", ["2", "Full-Length", "Practice Exams"]),
         ("bulb", ["Explanations", "for Every", "Answer Choice"]), ("bars", ["Covers All", "7 Outline", "Sections"]),
         ("target", ["Scoring", "Worksheets", "by Section"])]
ICON_COLS = [(214, 150, 20), (40, 112, 190), (24, 140, 170), (52, 90, 170), (200, 120, 30)]
INSIDE_L = ["600 chapter questions in 13 review chapters",
            "2 full-length 150-question exams",
            "An explanation for every answer choice",
            "Scoring worksheets by section",
            "Every question in print: no downloads"]
INSIDE_R = ["Plain-English review of all 7 sections",
            "11 original figures",
            "259-term glossary + 86 abbreviations",
            "A Numbers to Know quick-reference",
            "6-week, 3-week and 10-day study plans"]
WHO = ["Sterile processing students preparing for the HSPA CRCST exam",
       "Working technicians earning the CRCST credential",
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


def dark_top(ph, grad_end, alpha=0.92):
    """Concept B's smoothstep darkening toward B_DARK over the top `grad_end` px."""
    arr = np.asarray(ph, float)
    t = np.clip(1 - np.arange(ph.height) / grad_end, 0, 1)
    a = (alpha * (3 * t ** 2 - 2 * t ** 3))[:, None, None]
    return Image.fromarray((arr * (1 - a) + np.array(B_DARK) * a).astype(np.uint8))


# ---- front (concept B, at any trim height, with optional bleed) ---------------
def front(w, h, rec_ox=0, rec_oy=0, bleed=0):
    """Concept B on a canvas of trim w x h plus `bleed` px all round. At w x h = TW x TH and
    bleed 0 it is pixel-for-pixel the approved concept; the eBook re-lay (taller) only shows
    more of the instruments between the title band and the subtitle band."""
    cw, ch = w + 2 * bleed, h + 2 * bleed
    ph = cover_crop(photo("TRAY"), cw, ch, fx=0.5, fy=0.62)          # the concept's framing
    grad_end = 0.62 * TH + 0.30 * (h - TH)
    im = dark_top(ph, bleed + grad_end)
    d = ImageDraw.Draw(im)
    R = Rec(im, "front", rec_ox, rec_oy)
    cx = bleed + w // 2
    R.tracked((cx, bleed + 170), cc.KICKER, font("Montserrat-Bold.ttf", 96), GOLD, 22, "c")
    f = fit_size(d, cc.TITLE_MAIN, "Anton-Regular.ttf", w - 2 * MARGIN, 1100)
    l, t, r, b = d.textbbox((0, 0), cc.TITLE_MAIN, font=f)
    top = bleed + 330
    R.text((cx - (r - l) / 2 - l, top - t), cc.TITLE_MAIN, f, WHITE)
    yb = top + (b - t)
    band_y0, band_h = yb + 70, 250
    d.rectangle((0, band_y0, cw, band_y0 + band_h), fill=GOLD)
    title = cc.TITLE_REST.upper()
    fb = fit_size(d, title, "Montserrat-Black.ttf", w - 2 * MARGIN, 150, track_em=0.04)
    l, tt, r, bb = d.textbbox((0, 0), title, font=fb)
    R.tracked((cx, band_y0 + (band_h - (bb - tt)) / 2 - tt), title, fb, B_DARK, fb.size * 0.04, "c")
    # starburst badge over the instruments
    bx, by = bleed + w - 470, band_y0 + band_h + 470
    starburst(d, bx, by, 330, 280, 24, WHITE)
    starburst(d, bx, by, 312, 264, 24, GOLD)
    R.text((bx, by - 60), str(N_ITEMS), font("Montserrat-Black.ttf", 190), B_DARK, "mm")
    for i, word in enumerate(("PRACTICE", "QUESTIONS")):
        R.tracked((bx, by + 60 + i * 64), word, font("Montserrat-Black.ttf", 52), B_DARK, 3, "c")
    R.add("900 starburst", (bx - 330, by - 330, bx + 330, by + 330))
    # bottom subtitle band
    by0 = bleed + h - 700
    im.paste(Image.new("RGB", (cw, ch - by0), B_BAND), (0, by0))
    d.rectangle((0, by0, cw, by0 + 16), fill=GOLD)
    fs = font("Montserrat-SemiBold.ttf", 78)
    y = by0 + 75
    for ln in SUB_LINES:
        R.text((cx, y), ln, fs, WHITE, "ma")
        y += 100
    assert y + 30 < bleed + h - 250, y
    assert by + 330 < by0 - 40, ("starburst runs into the subtitle band", by, by0)
    R.tracked((cx, bleed + h - 240), cc.AUTHOR, font("Montserrat-Bold.ttf", 70), GOLD, 18, "c")
    return im, R.items


# ---- back --------------------------------------------------------------------
def icon(d, kind, cx, cy, r, col):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=WHITE, width=5)
    s, wl = r * 0.42, 9
    if kind == "book":
        d.polygon([(cx, cy - s * 0.55), (cx - s, cy - s * 0.75), (cx - s, cy + s * 0.65), (cx, cy + s * 0.85)], outline=WHITE, width=wl)
        d.polygon([(cx, cy - s * 0.55), (cx + s, cy - s * 0.75), (cx + s, cy + s * 0.65), (cx, cy + s * 0.85)], outline=WHITE, width=wl)
    elif kind == "doc":
        d.rounded_rectangle((cx - s * 0.75, cy - s, cx + s * 0.75, cy + s), 10, outline=WHITE, width=wl)
        for k in range(3):
            yy = cy - s * 0.45 + k * s * 0.45
            d.line((cx - s * 0.4, yy, cx + s * 0.4, yy), fill=WHITE, width=wl)
    elif kind == "bulb":
        d.ellipse((cx - s * 0.6, cy - s, cx + s * 0.6, cy + s * 0.2), outline=WHITE, width=wl)
        d.rectangle((cx - s * 0.3, cy + s * 0.3, cx + s * 0.3, cy + s * 0.75), outline=WHITE, width=wl)
        for a in (-50, -90, -130):
            u = np.radians(a)
            d.line((cx + s * 0.85 * np.cos(u), cy - s * 0.4 + s * 0.85 * np.sin(u),
                    cx + s * 1.15 * np.cos(u), cy - s * 0.4 + s * 1.15 * np.sin(u)), fill=WHITE, width=wl)
    elif kind == "bars":
        for k, hh in enumerate((0.6, 1.0, 1.5)):
            x = cx - s * 0.75 + k * s * 0.6
            d.rectangle((x, cy + s * 0.75 - s * hh, x + s * 0.38, cy + s * 0.75), fill=WHITE)
        d.line((cx - s, cy + s * 0.85, cx + s, cy + s * 0.85), fill=WHITE, width=wl)
    elif kind == "target":
        for k in (1.0, 0.62, 0.25):
            d.ellipse((cx - s * k, cy - s * k, cx + s * k, cy + s * k), outline=WHITE, width=wl)


def check(d, x, y, sz, col):
    d.ellipse((x, y, x + sz, y + sz), fill=col)
    d.line([(x + sz * 0.25, y + sz * 0.52), (x + sz * 0.43, y + sz * 0.70), (x + sz * 0.76, y + sz * 0.32)],
           fill=WHITE, width=max(4, int(sz * 0.14)), joint="curve")


def hemostat(d, cx, cy, sc, col, wl=12):
    """Line drawing of a ring-handled instrument (finger rings, shanks, box lock, jaws)."""
    for sx in (-1, 1):
        rx = cx + sx * 0.32 * sc
        d.ellipse((rx - 0.2 * sc, cy + 0.42 * sc, rx + 0.2 * sc, cy + 0.82 * sc), outline=col, width=wl)
        d.line((rx - sx * 0.05 * sc, cy + 0.44 * sc, cx - sx * 0.04 * sc, cy - 0.1 * sc), fill=col, width=wl)
        d.line((cx - sx * 0.04 * sc, cy - 0.1 * sc, cx + sx * 0.03 * sc, cy - 0.8 * sc), fill=col, width=wl)
    d.ellipse((cx - 0.07 * sc, cy - 0.17 * sc, cx + 0.07 * sc, cy - 0.03 * sc), fill=col)
    for k in range(4):                                   # ratchet teeth
        yy = cy + 0.20 * sc + k * 0.05 * sc
        d.line((cx - 0.06 * sc, yy, cx + 0.06 * sc, yy), fill=col, width=wl // 2)


def back():
    """Back panel on a canvas with bleed on top, bottom and left (the spine side is trim)."""
    bw = TW + B
    ph = cover_crop(photo("TRAY"), bw, 1700, fx=0.35, fy=0.70)
    im = vgrad(bw, H, B_BAND, B_DARK)
    strip = Image.blend(ph, Image.new("RGB", ph.size, B_DARK), 0.86)
    fade = np.clip((1700 - np.arange(1700)) / 500, 0, 1)                 # fade the photo out into the navy
    im.paste(strip, (0, 0), Image.fromarray(np.repeat((fade * 255)[:, None], bw, 1).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    R = Rec(im, "back")
    L, Rt = B + EDGE + 30, B + TW - FOLD - 10           # text column, canvas x
    y = B + 160
    fh = fit_size(d, BACK_HEAD[0][0], "Montserrat-Bold.ttf", Rt - L, 132)
    for plain, hot in BACK_HEAD:
        R.text((L, y), plain, fh, WHITE)
        if hot:
            R.text((L + d.textlength(plain, font=fh), y), hot, fh, GOLD)
        y += round(fh.size * 1.22)
    y += 20
    d.rectangle((L, y, L + 240, y + 14), fill=GOLD)
    y += 64
    fb = font("Montserrat-Medium.ttf", 54)
    for ln in wrap(d, BACK_BODY, fb, Rt - L):
        R.text((L, y), ln, fb, SUB_ON_NAVY)
        y += 74
    # icon row
    y += 70
    n, r = len(ICONS), 112
    step = (Rt - L) / n
    fl = font("Montserrat-Bold.ttf", 42)
    for i, ((kind, label), col) in enumerate(zip(ICONS, ICON_COLS)):
        cx = L + step * (i + 0.5)
        icon(d, kind, cx, y + r, r, col)
        for k, ln in enumerate(label):
            R.text((cx, y + 2 * r + 28 + k * 52), ln, fl, WHITE, "ma")
    y += 2 * r + 28 + 3 * 52 + 90
    # INSIDE THIS BOOK card
    fi = font("Montserrat-Medium.ttf", 48)
    colw = (Rt - L + 20) / 2
    rows = [[wrap(d, it, fi, colw - 130) for it in col] for col in (INSIDE_L, INSIDE_R)]
    col_h = [sum(60 * len(ls) + 40 for ls in col) for col in rows]
    cy0, card_h = y, 135 + max(col_h) + 30
    d.rounded_rectangle((L - 40, cy0, Rt + 20, cy0 + card_h), 36, fill=CARD)
    ft = font("Montserrat-Black.ttf", 54)
    tab_w = tracked_width(d, "INSIDE THIS BOOK", ft, 4) + 90
    d.rounded_rectangle((L - 40, cy0 - 40, L - 40 + tab_w, cy0 + 66), 22, fill=GOLD)
    R.tracked((L + 5, cy0 - 24), "INSIDE THIS BOOK", ft, B_DARK, 4)
    for c, col in enumerate(rows):
        x = L + c * colw
        yy_ = cy0 + 135
        for lines in col:
            check(d, x, yy_ + 4, 52, (40, 112, 190))
            for k, ln in enumerate(lines):
                R.text((x + 76, yy_ + k * 60), ln, fi, INK)
            yy_ += 60 * len(lines) + 40
        assert yy_ <= cy0 + card_h, ("inside card overflow", yy_)
    d.line((L + colw - 34, cy0 + 135, L + colw - 34, cy0 + card_h - 50), fill=RULE, width=4)
    y = cy0 + card_h + 75
    # WHO THIS BOOK IS FOR card
    fw = font("Montserrat-Medium.ttf", 48)
    who_w = Rt - L - 430
    who_lines = [wrap(d, it, fw, who_w) for it in WHO]
    who_h = 160 + sum(60 * len(ls) + 28 for ls in who_lines) + 30
    d.rounded_rectangle((L - 40, y, Rt + 20, y + who_h), 36, fill=CARD_BLUE)
    R.tracked((L + 10, y + 48), "WHO THIS BOOK IS FOR", font("Montserrat-Black.ttf", 56), B_BAND, 4)
    wy = y + 160
    for lines in who_lines:
        d.ellipse((L + 14, wy + 20, L + 36, wy + 42), fill=GOLD)
        for k, ln in enumerate(lines):
            R.text((L + 62, wy + k * 60), ln, fw, INK)
        wy += 60 * len(lines) + 28
    assert wy <= y + who_h, ("who card overflow", wy)
    sc = (who_h - 90) / 1.62                             # instrument motif spans 1.62 sc tall
    hemostat(d, Rt - 190, y + 45 + 0.8 * sc, sc, (40, 112, 190))
    who_bot = y + who_h
    # disclaimer, bottom-left, clear of the barcode zone
    bz_x0 = B + TW - BARCODE_INSET - BARCODE[0]
    fd = font("Montserrat-Regular.ttf", 38)
    lines = wrap(d, DISCLAIMER, fd, bz_x0 - 80 - L)
    y = B + TH - EDGE - 60 - 54 * len(lines)
    assert y > who_bot + 80, ("disclaimer runs into the who card", y, who_bot)
    for ln in lines:
        R.text((L, y), ln, fd, SUB_ON_NAVY)
        y += 54
    return im, R.items


# ---- spine -------------------------------------------------------------------
def spine():
    im = vgrad(SW, H, B_BAND, B_DARK)
    strip = Image.new("RGBA", (H, SW), (0, 0, 0, 0))      # drawn horizontally, then rotated
    d = ImageDraw.Draw(strip)
    avail = SW - 2 * SPINE_FOLD
    mid = SW / 2
    fb = font("Anton-Regular.ttf", avail * 0.80)
    fm = font("Montserrat-Bold.ttf", avail * 0.36)
    items = []
    x = B + SPINE_END + 40
    for s, f, col in [("CRCST", fb, WHITE), ("   Exam Study Guide ", fm, WHITE), ("2027", fm, GOLD)]:
        d.text((x, mid), s, font=f, fill=col, anchor="lm")
        items.append(d.textbbox((x, mid), s, font=f, anchor="lm"))
        x += d.textlength(s, font=f)
    fa = font("Montserrat-Bold.ttf", avail * 0.30)
    aw = tracked_width(d, cc.AUTHOR, fa, 10)
    ax = H - B - SPINE_END - 40 - aw
    _, at, _, ab = d.textbbox((0, 0), cc.AUTHOR, font=fa)
    ay = mid - (at + ab) / 2
    draw_tracked(d, (ax, ay), cc.AUTHOR, fa, GOLD, 10)
    items.append((ax, ay + at, ax + aw, ay + ab))
    gx = (x + ax) / 2                                    # small gold diamond between title and author
    d.polygon([(gx, mid - 22), (gx + 22, mid), (gx, mid + 22), (gx - 22, mid)], fill=GOLD)
    assert x + 120 < ax, "spine title runs into the author"
    rot = strip.rotate(-90, expand=True)                  # reads top to bottom (US convention)
    im.paste(rot, (0, 0), rot)
    # strip coords (x along height, y across width) -> spine coords after -90 rotation
    boxes = [(SW - b, l, SW - t, r) for l, t, r, b in items]
    return im, boxes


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
        if l < SPINE_FOLD - 2 or r > SW - SPINE_FOLD + 2:
            bad.append(f"spine text within {SPINE_FOLD}px of a fold: {(round(l), round(r))}")
        if t < B + SPINE_END or b > H - B - SPINE_END:
            bad.append(f"spine text within 0.375in of trim: {(round(t), round(b))}")
    return bad


def main():
    pdf_pages = int(subprocess.run(["pdfinfo", str(OUT / f"{SLUG}-KDP.pdf")], capture_output=True, text=True)
                    .stdout.split("Pages:")[1].split()[0])
    assert pdf_pages == PAGE_COUNT, f"interior is {pdf_pages} pages; update PAGE_COUNT"
    wrap_im = Image.new("RGB", (W, H), B_DARK)
    b_im, b_items = back()
    wrap_im.paste(b_im, (0, 0))
    f_im, f_items = front(TW, TH, rec_ox=FRONT_X - B, rec_oy=0, bleed=B)
    wrap_im.paste(f_im.crop((B, 0, f_im.width, f_im.height)), (FRONT_X, 0))
    s_im, s_boxes = spine()
    wrap_im.paste(s_im, (SPINE_X, 0))
    bad = audit(b_items + f_items, s_boxes)
    geo = dict(pages=PAGE_COUNT, spine_in=SPINE_IN, w_px=W, h_px=H, w_in=round(W / DPI, 3), h_in=round(H / DPI, 3),
               expected_w_in=round(2 * TRIM_W_IN + SPINE_IN + 2 * BLEED_IN, 3), expected_h_in=TRIM_H_IN + 2 * BLEED_IN)
    if abs(geo["w_in"] - geo["expected_w_in"]) > 0.005 or abs(geo["h_in"] - geo["expected_h_in"]) > 0.005:
        bad.append(f"wrap size {geo['w_in']} x {geo['h_in']} in != {geo['expected_w_in']} x {geo['expected_h_in']}")
    OUT.mkdir(exist_ok=True)
    wrap_im.save(OUT / f"{SLUG}-Cover-Wrap.png", dpi=(DPI, DPI))
    wrap_im.save(OUT / f"{SLUG}-Cover-Wrap.pdf", resolution=DPI)
    # eBook: same front design re-laid at 1:1.6 (KDP's ideal), then scaled
    eb_h = round(TW * EBOOK[1] / EBOOK[0])
    e_im, _ = front(TW, eb_h)
    e_im.resize(EBOOK, Image.LANCZOS).save(OUT / f"{SLUG}-Cover-eBook.jpg", quality=92)
    report = dict(geometry=geo, violations=bad, n_text=len(b_items) + len(f_items) + len(s_boxes))
    (OUT / "cover-audit.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(geo), f"\n  violations: {len(bad)}")
    for v in bad:
        print("   ", v)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
