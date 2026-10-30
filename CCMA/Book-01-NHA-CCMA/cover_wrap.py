#!/usr/bin/env python3
"""
CCMA final cover (2026-10-29): the user's chosen direction, concept E2 as laid
out in their full-wrap mock-up (images/4.png, ChatGPT): navy header with a coral
heartbeat seam, stethoscope + clipboard photo, coral 900 seal, teal wave foot;
back with icon row, "Inside this book" and "Who this book is for" panels.

Rebuilt here in code at 300 DPI because the mock-up itself cannot be uploaded:
it is low resolution, its spine is not KDP's width, it carries a FAKE ISBN and
barcode, an invented author bio, AI-drawn props and no trademark notice. Here:
  * the only raster art is the licensed Pexels photo cover/front-art-CLIP.jpg
    (SOURCE.txt); the clipboard checklist is drawn live on its blank page;
  * every claim is a true count of the built book (900 = 600 chapter + 2x150);
  * no barcode is drawn: KDP prints its own in the clear bottom-right zone;
  * the verbatim trademark notice from the copyright page is on the back.

KDP geometry (paperback, black ink, white paper, 8.5 x 11): spine =
PAGE_COUNT x 0.002252 in. Re-confirm on kdp.amazon.com/cover-calculator.

    python3 cover_wrap.py        # output/CCMA2027-Cover-Wrap.{pdf,png}, -eBook.jpg, cover-audit.json
"""
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw

import cover_concepts as cc
from cover_concepts import (CORAL_E, E_NAVY, TEAL, TEAL_D, badge, draw_tracked, ecg, feather,
                            fit_size, font, photo_clip, tracked_width, vgrad, wrap)
import generate_book as gb

ROOT = cc.ROOT
OUT = ROOT / "output"
SLUG = "CCMA2027"
DPI = 300
TRIM_W_IN, TRIM_H_IN, BLEED_IN = 8.5, 11.0, 0.125
IN_PER_PAGE = 0.002252
PAGE_COUNT = 398                       # pdfinfo output/CCMA2027-KDP.pdf (2026-10-29); checked at run time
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

NAVY_T, NAVY_B = (24, 50, 92), (14, 34, 66)
LIGHT = (243, 243, 241)
TEAL_LIGHT = (120, 200, 210)
SUB_ON_NAVY = (196, 214, 236)
CARD = (250, 250, 248)
CARD_TEAL = (230, 242, 243)
INK = (28, 40, 60)
INK_SOFT = (70, 82, 100)

TRADEMARK = ("National Healthcareer Association® is a registered trademark of Assessment Technologies "
             "Institute, L.L.C. The names NHA and Certified Clinical Medical Assistant (CCMA) are used only "
             "to identify the certification exam this book helps you prepare for. This book is independent "
             "and is not affiliated with, sponsored by, or endorsed by the National Healthcareer Association "
             "or Assessment Technologies Institute, L.L.C.")
assert TRADEMARK in (ROOT / "manuscript" / "00-front-matter.md").read_text(encoding="utf-8")

SUB_LINES = ["900 Practice Questions + 2 Full-Length", "150-Question Practice Exams", "+ Plain-English Review"]
FOOT = "Certified Clinical Medical Assistant Exam"
CHECKLIST = ["900 Practice Questions", "2 Full-Length Exams", "Answer Explanations",
             "Plain-English Review", "Test-Day Plan"]

BACK_HEAD = [("Your Complete Study Guide for", None), ("the ", "NHA CCMA Exam")]
BACK_BODY = ("Built on the seven domains of NHA's current CCMA test plan, this guide teaches every topic "
             "in plain English and then tests it. Each of its 900 practice questions comes with an "
             "explanation of why the right answer is right and why the other choices are wrong.")
ICONS = [("book", ["900", "Practice", "Questions"]), ("doc", ["2", "Full-Length", "Practice Exams"]),
         ("bulb", ["Explanations", "for Every", "Question"]), ("bars", ["Covers All", "7 Exam", "Domains"]),
         ("target", ["Scoring", "Worksheets", "by Domain"])]
ICON_COLS = [(0, 140, 150), (232, 92, 74), (40, 110, 200), (24, 160, 110), (130, 90, 200)]
INSIDE_L = ["600 chapter questions in 15 chapters",
            "2 full-length 150-question exams",
            "An explanation for every answer",
            "Scoring worksheets by domain"]
INSIDE_R = ["Plain-English review of all 7 domains",
            "250-term glossary + 135 abbreviations",
            "A Numbers to Know quick-reference",
            "6-week, 3-week and 10-day study plans"]
WHO = ["Medical assisting students preparing for the NHA CCMA exam",
       "Working medical assistants earning the CCMA credential",
       "Learners who want every question in print: no logins"]


class Rec:
    """Draw text and record its box (canvas coords) so the audit checks what was placed."""

    def __init__(self, im, panel, ox=0, oy=0):
        self.d, self.panel, self.ox, self.oy, self.items = ImageDraw.Draw(im), panel, ox, oy, []

    def text(self, xy, s, f, fill, anchor=None):
        x, y = xy
        self.d.text((x, y), s, font=f, fill=fill, anchor=anchor)
        l, t, r, b = self.d.textbbox((x, y), s, font=f, anchor=anchor)
        self.items.append((self.panel, s, (l + self.ox, t + self.oy, r + self.ox, b + self.oy)))

    def tracked(self, xy, s, f, fill, track, anchor="l"):
        w = draw_tracked(self.d, xy, s, f, fill, track, anchor)
        x = xy[0] - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        _, t, _, b = self.d.textbbox((0, xy[1]), s, font=f)
        self.items.append((self.panel, s, (x + self.ox, t + self.oy, x + w + self.ox, b + self.oy)))


# ---- front -------------------------------------------------------------------
def clip_scene_checklist():
    """The photo's blank clipboard page gets a live checklist (paper box measured on
    the full-size photo; coordinates are in the cropped scene)."""
    src = photo_clip()
    src = src.crop((0, int(src.height * 0.12), src.width, int(src.height * 0.95)))
    d = ImageDraw.Draw(src)
    x0, y0, x1 = 230, 1240, 1840                       # inside the paper, below the clip
    f = font("Montserrat-Medium.ttf", 112)
    for i, item in enumerate(CHECKLIST):
        y = y0 + i * 380
        d.rectangle((x0, y, x0 + 120, y + 120), outline=(60, 66, 76), width=10)
        d.line([(x0 + 22, y + 62), (x0 + 55, y + 98), (x0 + 112, y + 14)], fill=E_NAVY, width=18, joint="curve")
        d.text((x0 + 175, y + 60), item, font=f, fill=(52, 58, 70), anchor="lm")
        assert d.textbbox((x0 + 175, y + 60), item, font=f, anchor="lm")[2] < x1, item
    return src.crop((40, 150, 3560, 3560))          # trim the empty studio margin around the props


def front(w, h, rec_ox=0, rec_oy=0, bleed=0):
    """Front panel of trim w x h, drawn on a canvas with `bleed` px all round."""
    im = Image.new("RGB", (w + 2 * bleed, h + 2 * bleed), LIGHT)
    head = bleed + 1490
    im.paste(vgrad(im.width, head, NAVY_T, NAVY_B), (0, 0))
    d = ImageDraw.Draw(im)
    for k in range(6):                                  # faint arcs, upper right
        r = 260 + k * 110
        cx, cy = im.width - 120, -260
        d.arc((cx - r, cy - r, cx + r, cy + r), 90, 200, fill=(44, 74, 118), width=6)
    R = Rec(im, "front", rec_ox, rec_oy)
    cx = bleed + w // 2
    R.text((cx, bleed + 150), "NHA", font("Montserrat-Bold.ttf", 120), TEAL_LIGHT, "ma")
    f = fit_size(d, cc.TITLE_MAIN, "Montserrat-Black.ttf", w - 2 * EDGE - 200, 560)
    l, t, r, b = d.textbbox((0, 0), cc.TITLE_MAIN, font=f)
    y0 = bleed + 330
    R.text((cx - (r - l) / 2 - l, y0 - t), cc.TITLE_MAIN, f, (255, 255, 255))
    y = y0 + (b - t) + 60
    f2 = fit_size(d, "Exam Study Guide 2027", "Montserrat-Bold.ttf", w - 2 * EDGE, 190)
    tw2, w1 = d.textlength("Exam Study Guide 2027", font=f2), d.textlength("Exam Study Guide ", font=f2)
    R.text((cx - tw2 / 2, y), "Exam Study Guide ", f2, (255, 255, 255))
    R.text((cx - tw2 / 2 + w1, y), "2027", f2, CORAL_E)
    y += int(f2.size * 1.25)
    fs = font("Montserrat-SemiBold.ttf", 74)
    for ln in SUB_LINES:
        R.text((cx, y), ln, fs, SUB_ON_NAVY, "ma")
        y += 96
    assert y + 40 < head, (y, head)
    # foot: teal wave with a coral edge
    foot_y = bleed + h - 560
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    wave = foot_y + 70 * np.sin(xx[0] / im.width * np.pi * 1.4 + 0.6)
    coral = (yy >= (wave - 26)[None, :])
    teal = (yy >= wave[None, :])
    im.paste(Image.new("RGB", im.size, CORAL_E), (0, 0), Image.fromarray((coral * 255).astype(np.uint8)))
    im.paste(vgrad(im.width, im.height, TEAL, TEAL_D), (0, 0), Image.fromarray((teal * 255).astype(np.uint8)))
    # photo between header and wave
    sc = clip_scene_checklist()
    top, bot = head + 30, int(wave.min()) - 20
    ph_h = bot - top
    pw = round(sc.width * ph_h / sc.height)
    im.paste(sc.resize((pw, ph_h), Image.LANCZOS), (cx - pw // 2 - 170, top), feather(pw, ph_h, 90))
    d = ImageDraw.Draw(im)
    R.d = d
    ecg(d, head, 0, im.width, CORAL_E, 12, 120)
    badge(d, bleed + w - 430, head + 330, 250, CORAL_E, (255, 255, 255), (255, 255, 255))
    R.items.append(("front", "900 badge", (bleed + w - 430 - 250 + rec_ox, head + 80 + rec_oy,
                                           bleed + w - 430 + 250 + rec_ox, head + 580 + rec_oy)))
    ff = fit_size(d, FOOT, "Montserrat-Bold.ttf", w - 2 * EDGE, 104)
    R.text((cx, bleed + h - 380), FOOT, ff, (255, 255, 255), "ma")
    R.tracked((cx, bleed + h - 230), cc.AUTHOR, font("Montserrat-SemiBold.ttf", 62), (214, 240, 242), 16, "c")
    return im, R.items


# ---- back --------------------------------------------------------------------
def icon(d, kind, cx, cy, r, col):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=(255, 255, 255), width=5)
    s, wl = r * 0.42, 9
    white = (255, 255, 255)
    if kind == "book":
        d.polygon([(cx, cy - s * 0.55), (cx - s, cy - s * 0.75), (cx - s, cy + s * 0.65), (cx, cy + s * 0.85)], outline=white, width=wl)
        d.polygon([(cx, cy - s * 0.55), (cx + s, cy - s * 0.75), (cx + s, cy + s * 0.65), (cx, cy + s * 0.85)], outline=white, width=wl)
    elif kind == "doc":
        d.rounded_rectangle((cx - s * 0.75, cy - s, cx + s * 0.75, cy + s), 10, outline=white, width=wl)
        for k in range(3):
            yy = cy - s * 0.45 + k * s * 0.45
            d.line((cx - s * 0.4, yy, cx + s * 0.4, yy), fill=white, width=wl)
    elif kind == "bulb":
        d.ellipse((cx - s * 0.6, cy - s, cx + s * 0.6, cy + s * 0.2), outline=white, width=wl)
        d.rectangle((cx - s * 0.3, cy + s * 0.3, cx + s * 0.3, cy + s * 0.75), outline=white, width=wl)
        for a in (-50, -90, -130):
            u = np.radians(a)
            d.line((cx + s * 0.85 * np.cos(u), cy - s * 0.4 + s * 0.85 * np.sin(u),
                    cx + s * 1.15 * np.cos(u), cy - s * 0.4 + s * 1.15 * np.sin(u)), fill=white, width=wl)
    elif kind == "bars":
        for k, hh in enumerate((0.6, 1.0, 1.5)):
            x = cx - s * 0.75 + k * s * 0.6
            d.rectangle((x, cy + s * 0.75 - s * hh, x + s * 0.38, cy + s * 0.75), fill=white)
        d.line((cx - s, cy + s * 0.85, cx + s, cy + s * 0.85), fill=white, width=wl)
    elif kind == "target":
        for k in (1.0, 0.62, 0.25):
            d.ellipse((cx - s * k, cy - s * k, cx + s * k, cy + s * k), outline=white, width=wl)


def check(d, x, y, sz, col):
    d.ellipse((x, y, x + sz, y + sz), fill=col)
    d.line([(x + sz * 0.25, y + sz * 0.52), (x + sz * 0.43, y + sz * 0.70), (x + sz * 0.76, y + sz * 0.32)],
           fill=(255, 255, 255), width=max(4, int(sz * 0.14)), joint="curve")


def back():
    """Back panel on a canvas with bleed on top, bottom and left (the spine side is trim)."""
    im = Image.new("RGB", (TW + B, H), LIGHT)
    head = B + 1500
    im.paste(vgrad(im.width, head + 200, NAVY_T, NAVY_B), (0, 0))
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    curve_y = head + 90 * np.sin(xx[0] / im.width * np.pi * 1.2 + 2.2)          # soft wave out of the navy
    light = yy >= curve_y[None, :]
    im.paste(Image.new("RGB", im.size, LIGHT), (0, 0), Image.fromarray((light * 255).astype(np.uint8)))
    foot_y = B + TH - 190
    wave = foot_y + 60 * np.sin(xx[0] / im.width * np.pi * 1.3 + 1.0)
    for off, col in ((24, CORAL_E), (0, None)):
        m = yy >= (wave - off)[None, :]
        src = Image.new("RGB", im.size, col) if col else vgrad(im.width, im.height, TEAL, TEAL_D)
        im.paste(src, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    R = Rec(im, "back")
    L, Rt = B + EDGE + 30, B + TW - FOLD               # text column, canvas x (glyph overhang margin)
    y = B + 150
    fh = font("Montserrat-Bold.ttf", 132)
    for plain, hot in BACK_HEAD:
        R.text((L, y), plain, fh, (255, 255, 255))
        if hot:
            R.text((L + d.textlength(plain, font=fh), y), hot, fh, CORAL_E)
        y += 160
    y += 30
    fb = font("Montserrat-Medium.ttf", 54)
    for ln in wrap(d, BACK_BODY, fb, Rt - L):
        R.text((L, y), ln, fb, (226, 234, 246))
        y += 74
    # icon row
    y += 60
    n, r = len(ICONS), 118
    step = (Rt - L) / n
    fl = font("Montserrat-Bold.ttf", 44)
    for i, ((kind, label), col) in enumerate(zip(ICONS, ICON_COLS)):
        cx = L + step * (i + 0.5)
        icon(d, kind, cx, y + r, r, col)
        for k, ln in enumerate(label):
            R.text((cx, y + 2 * r + 30 + k * 54), ln, fl, (255, 255, 255), "ma")
    y += 2 * r + 30 + 3 * 54
    assert y + 30 < head - 90, ("icon labels run into the wave", y, head)
    y = head + 115
    # INSIDE THIS BOOK card
    cy0 = y
    card_h = 580
    d.rounded_rectangle((L - 40, cy0, Rt + 20, cy0 + card_h), 36, fill=CARD, outline=(222, 224, 226), width=3)
    ft = font("Montserrat-Black.ttf", 56)
    tab_w = tracked_width(d, "INSIDE THIS BOOK", ft, 4) + 90
    d.rounded_rectangle((L - 40, cy0 - 40, L - 40 + tab_w, cy0 + 70), 22, fill=CORAL_E)
    R.tracked((L + 5, cy0 - 26), "INSIDE THIS BOOK", ft, (255, 255, 255), 4)
    fi = font("Montserrat-Medium.ttf", 46)
    colw = (Rt - L) / 2
    for c, items in enumerate((INSIDE_L, INSIDE_R)):
        x = L + c * colw
        yy_ = cy0 + 130
        for it in items:
            check(d, x, yy_ + 4, 50, TEAL)
            for k, ln in enumerate(wrap(d, it, fi, colw - 120)):
                R.text((x + 75, yy_ + k * 58), ln, fi, INK)
            yy_ += 58 * len(wrap(d, it, fi, colw - 120)) + 40
        assert yy_ < cy0 + card_h, ("inside card overflow", yy_)
    d.line((L + colw - 30, cy0 + 130, L + colw - 30, cy0 + card_h - 60), fill=(236, 170, 160), width=4)
    y = cy0 + card_h + 60
    # WHO THIS BOOK IS FOR card
    who_h = 470
    d.rounded_rectangle((L - 40, y, Rt + 20, y + who_h), 36, fill=CARD_TEAL)
    R.tracked((L + 10, y + 50), "WHO THIS BOOK IS FOR", font("Montserrat-Black.ttf", 60), E_NAVY, 4)
    fw = font("Montserrat-Medium.ttf", 46)
    wy = y + 160
    for it in WHO:
        d.ellipse((L + 14, wy + 20, L + 32, wy + 38), fill=E_NAVY)
        for k, ln in enumerate(wrap(d, it, fw, Rt - L - 520)):
            R.text((L + 60, wy + k * 56), ln, fw, INK)
        wy += 56 * len(wrap(d, it, fw, Rt - L - 520)) + 26
    assert wy < y + who_h, ("who card overflow", wy)
    hx, hy = Rt - 230, y + who_h // 2 + 30                # heart + ECG motif
    d.ellipse((hx - 150, hy - 150, hx + 10, hy + 10), outline=TEAL_D, width=14)
    d.ellipse((hx - 10, hy - 150, hx + 150, hy + 10), outline=TEAL_D, width=14)
    d.rectangle((hx - 130, hy - 60, hx + 130, hy + 10), fill=CARD_TEAL)
    d.polygon([(hx - 152, hy - 70), (hx, hy + 140), (hx + 152, hy - 70)], outline=TEAL_D, width=14)
    d.rectangle((hx - 145, hy - 66, hx + 145, hy - 40), fill=CARD_TEAL)
    ecg(d, hy - 50, hx - 150, hx + 150, CORAL_E, 10, 60)
    y += who_h + 55
    # trademark notice, left of the barcode zone
    bz_x0 = B + TW - BARCODE_INSET - BARCODE[0]
    fd = font("Montserrat-Regular.ttf", 34)
    for ln in wrap(d, TRADEMARK, fd, bz_x0 - 60 - L):
        R.text((L, y), ln, fd, INK_SOFT)
        y += 46
    assert y < foot_y - 90, ("trademark notice runs into the foot wave", y, foot_y)
    return im, R.items


# ---- spine -------------------------------------------------------------------
def spine():
    im = vgrad(SW, H, NAVY_T, NAVY_B)
    strip = Image.new("RGBA", (H, SW), (0, 0, 0, 0))      # drawn horizontally, then rotated
    d = ImageDraw.Draw(strip)
    avail = SW - 2 * SPINE_FOLD
    fb = font("Montserrat-Black.ttf", avail * 0.56)
    fm = font("Montserrat-Bold.ttf", avail * 0.42)
    parts = [("NHA ", fm, TEAL_LIGHT), ("CCMA ", fb, (255, 255, 255)),
             ("Exam Study Guide ", fm, (255, 255, 255)), ("2027", fm, CORAL_E)]
    x = B + SPINE_END + 40
    mid = SW / 2
    items = []
    for s, f, col in parts:
        d.text((x, mid), s, font=f, fill=col, anchor="lm")
        items.append(d.textbbox((x, mid), s, font=f, anchor="lm"))
        x += d.textlength(s, font=f)
    ecg(d, mid, x + 70, x + 270, CORAL_E, 8, avail * 0.30)
    fa = font("Montserrat-SemiBold.ttf", avail * 0.30)
    aw = tracked_width(d, cc.AUTHOR, fa, 10)
    ax = H - B - SPINE_END - 40 - aw
    draw_tracked(d, (ax, mid - fa.size * 0.62), cc.AUTHOR, fa, (214, 240, 242), 10)
    items.append((ax, mid - fa.size * 0.5, ax + aw, mid + fa.size * 0.5))
    assert x + 270 < ax - 60, "spine title runs into the author"
    rot = strip.rotate(-90, expand=True)                  # reads top to bottom (US convention)
    im.paste(rot, (0, 0), rot)
    # strip coords (x along height, y across width) -> spine coords after -90 rotation
    boxes = [(SW - b, l, SW - t, r) for l, t, r, b in items]
    return im, boxes


# ---- assemble + audit ----------------------------------------------------------
def audit(items, spine_boxes, wrap_im):
    bad = []
    tx0, tx1, ty0, ty1 = B, W - B, B, H - B
    for panel, s, (l, t, r, b) in items:
        if panel == "back":
            lim = (tx0 + EDGE, ty0 + EDGE, SPINE_X - FOLD, ty1 - EDGE)
        else:
            lim = (FRONT_X + FOLD, ty0 + EDGE, tx1 - EDGE, ty1 - EDGE)
        if l < lim[0] or t < lim[1] or r > lim[2] or b > lim[3]:
            bad.append(f"{panel} text outside safe area: {s[:40]!r} {(round(l), round(t), round(r), round(b))} vs {lim}")
        bx0, by0 = SPINE_X - BARCODE_INSET - BARCODE[0], ty1 - BARCODE_INSET - BARCODE[1]
        if panel == "back" and r > bx0 and b > by0:
            bad.append(f"text in barcode zone: {s[:40]!r}")
    for l, t, r, b in spine_boxes:
        if l < SPINE_FOLD - 2 or r > SW - SPINE_FOLD + 2:
            bad.append(f"spine text within {SPINE_FOLD}px of a fold: {(l, r)}")
        if t < B + SPINE_END or b > H - B - SPINE_END:
            bad.append(f"spine text within 0.375in of trim: {(t, b)}")
    return bad


def main():
    pdf_pages = int(subprocess.run(["pdfinfo", str(OUT / f"{SLUG}-KDP.pdf")], capture_output=True, text=True)
                    .stdout.split("Pages:")[1].split()[0])
    assert pdf_pages == PAGE_COUNT, f"interior is {pdf_pages} pages; update PAGE_COUNT"
    wrap_im = Image.new("RGB", (W, H), LIGHT)
    b_im, b_items = back()
    wrap_im.paste(b_im, (0, 0))
    f_im, f_items = front(TW, TH, rec_ox=FRONT_X - B, rec_oy=0, bleed=B)
    wrap_im.paste(f_im.crop((B, 0, f_im.width, f_im.height)), (FRONT_X, 0))
    s_im, s_boxes = spine()
    wrap_im.paste(s_im, (SPINE_X, 0))
    bad = audit(b_items + f_items, s_boxes, wrap_im)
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
