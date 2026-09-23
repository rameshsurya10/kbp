#!/usr/bin/env python3
"""
compose_cover.py — CWI Complete (Ray Mercer) full wrap + eBook front, 300 DPI.

Design language is deliberately DIFFERENT from the WeldPass titles:
  - full-bleed photo on the front (WeldPass: photo confined to a right-hand band)
  - LEFT-aligned title block low on the page (WeldPass: centred, upper third)
  - copper/amber accent (WeldPass: steel-blue + gold)
  - back panel is a rule-separated list (WeldPass: check-mark boxes)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior before upload.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

ROOT = Path(__file__).parent
OUT = ROOT / "output"; OUT.mkdir(exist_ok=True)
FONTS = ROOT / "cover" / "fonts"
ART = ROOT / "cover" / "front-art.jpg"

# ---- palette: charcoal + copper (distinct from WeldPass steel-blue) ----
INK      = (14, 15, 17)
CHAR     = (26, 28, 32)
OFFWHITE = (245, 243, 239)
COPPER   = (198, 124, 58)
AMBER    = (232, 178, 96)
MUTED    = (152, 150, 146)

DPI = 300
PAGE_COUNT = 571                        # final interior — RECOMPUTE BEFORE UPLOAD
SPINE_IN = PAGE_COUNT * 0.002252        # white paper: in/page
PANEL_PX = round(6.125 * DPI)           # 6in trim + 0.125in outer bleed
SPINE_PX = round(SPINE_IN * DPI)
H = round(9.25 * DPI)                   # 9in trim + 2x0.125in bleed
SPINE_L, SPINE_R = PANEL_PX, PANEL_PX + SPINE_PX
W = PANEL_PX + SPINE_PX + PANEL_PX
BLEED = round(0.125 * DPI)
SAFE = round(0.25 * DPI)                # keep live text this far inside trim

def font(n, s): return ImageFont.truetype(str(FONTS / n), s)
def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def build():
    canvas = Image.new("RGB", (W, H), CHAR)

    # ---------- FRONT: full-bleed photo ----------
    art = Image.open(ART).convert("RGB")
    scale = max(PANEL_PX / art.width, H / art.height)
    art = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    left = (art.width - PANEL_PX) // 2
    top = max(0, int(art.height * 0.06))
    top = min(top, art.height - H)
    canvas.paste(art.crop((left, top, left + PANEL_PX, top + H)), (SPINE_R, 0))

    # darken bottom 62% so the title block stays legible
    a = np.asarray(canvas).astype(np.float32)
    ys = np.linspace(0, 1, H)[:, None, None]
    ramp = np.clip((ys - 0.30) / 0.42, 0, 1) ** 1.25
    reg = a[:, SPINE_R:, :]
    a[:, SPINE_R:, :] = reg * (1 - 0.90 * ramp) + np.array(INK, np.float32) * (0.90 * ramp)
    a[:, SPINE_R:, :] = a[:, SPINE_R:, :] * 0.94          # overall settle
    canvas = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

    d = ImageDraw.Draw(canvas)
    FX = SPINE_R + SAFE + 40                               # left-aligned text column
    FW = PANEL_PX - SAFE - 80 - (SAFE + 40)

    # eyebrow
    f_eye = font("Oswald.ttf", 46)
    d.text((FX, round(H * 0.455)), "PARTS A, B & C — COMPLETE", font=f_eye, fill=AMBER)
    d.line([(FX, round(H * 0.455) + 74), (FX + 300, round(H * 0.455) + 74)], fill=COPPER, width=5)

    # title
    y = round(H * 0.505)
    f_t = font("Anton-Regular.ttf", 200)
    for line in ["CWI", "EXAM"]:
        d.text((FX, y), line, font=f_t, fill=OFFWHITE); y += 178
    f_t2 = font("Anton-Regular.ttf", 150)
    d.text((FX, y), "STUDY GUIDE", font=f_t2, fill=COPPER); y += 148

    f_yr = font("Oswald.ttf", 88)
    d.text((FX, y + 10), "2026–2027", font=f_yr, fill=OFFWHITE); y += 132

    # audience line
    f_sub = font("Oswald.ttf", 52)
    for ln in wrap(d, "for Structural & Pipe Welders", f_sub, FW):
        d.text((FX, y), ln, font=f_sub, fill=AMBER); y += 64

    # spec strip
    y += 26
    f_sp = font("Oswald.ttf", 40)
    d.line([(FX, y), (FX + FW, y)], fill=(90, 88, 84), width=3); y += 22
    d.text((FX, y), "AWS D1.1  ·  API 1104", font=f_sp, fill=OFFWHITE); y += 56
    d.text((FX, y), "890 PRACTICE ITEMS  ·  3 SIMULATED EXAMS", font=font("Oswald.ttf", 34), fill=MUTED)

    # author
    f_a = font("Oswald.ttf", 62)
    d.text((FX, H - SAFE - 120), "RAY MERCER", font=f_a, fill=OFFWHITE)

    # ---------- SPINE ----------
    d.rectangle([SPINE_L, 0, SPINE_R, H], fill=INK)
    d.rectangle([SPINE_L, 0, SPINE_L + 6, H], fill=COPPER)
    d.rectangle([SPINE_R - 6, 0, SPINE_R, H], fill=COPPER)
    sp = Image.new("RGB", (H, SPINE_PX), INK)
    sd = ImageDraw.Draw(sp)
    AUTH = "MERCER"
    f_s2 = font("Oswald.ttf", round(SPINE_PX * 0.22))
    aw = tw(sd, AUTH, f_s2)
    END_PAD, GAP = 130, 150
    avail = H - END_PAD - aw - GAP - END_PAD          # room left for the title
    txt = "CWI EXAM STUDY GUIDE 2026-2027"
    size = round(SPINE_PX * 0.40)
    f_s = font("Anton-Regular.ttf", size)
    while tw(sd, txt, f_s) > avail and size > 40:      # shrink until it fits
        size -= 4; f_s = font("Anton-Regular.ttf", size)
    tx = END_PAD + (avail - tw(sd, txt, f_s)) // 2
    sd.text((tx, (SPINE_PX - size * 1.34) / 2), txt, font=f_s, fill=OFFWHITE)
    sd.text((H - END_PAD - aw, (SPINE_PX - round(SPINE_PX * 0.22) * 1.34) / 2),
            AUTH, font=f_s2, fill=AMBER)
    assert tx + tw(sd, txt, f_s) + GAP <= H - END_PAD - aw, "SPINE TEXT COLLISION"
    canvas.paste(sp.rotate(90, expand=True), (SPINE_L, 0))

    # ---------- BACK ----------
    d.rectangle([0, 0, SPINE_L, H], fill=CHAR)
    BX = SAFE + 40
    BW = SPINE_L - SAFE - 90 - BX
    y = SAFE + 120
    f_h = font("Anton-Regular.ttf", 92)
    d.text((BX, y), "ONE BOOK.", font=f_h, fill=OFFWHITE); y += 96
    d.text((BX, y), "ALL THREE PARTS.", font=f_h, fill=COPPER); y += 150

    f_b = font("Oswald.ttf", 40)
    intro = ("The CWI exam is three sittings, and the parts are not independent. "
             "The fundamentals are what let you read a specimen; the specimens teach "
             "the vocabulary you look up under a clock. This guide covers all three.")
    for ln in wrap(d, intro, f_b, BW):
        d.text((BX, y), ln, font=f_b, fill=(214, 211, 206)); y += 54
    y += 46

    items = [
        ("Part A — Fundamentals", "Processes, metallurgy, symbols, discontinuities, NDT, qualification, math"),
        ("Part B — Practical", "Tools, replicas, dimensional measurement, report forms, specimen scenarios"),
        ("Part C — Code Navigation", "The find-the-clause method, with separate AWS D1.1 and API 1104 tracks"),
        ("890 practice items", "Every one with a worked answer key, not just a letter"),
        ("3 simulated exams", "70 items each — none of them reused from the teaching chapters"),
        ("Original reference set", "A sample specification and practice clause set to drill against"),
    ]
    f_it = font("Oswald.ttf", 48); f_id = font("Oswald.ttf", 34)
    for head, sub in items:
        d.line([(BX, y), (BX + BW, y)], fill=(74, 72, 68), width=2); y += 18
        d.text((BX, y), head, font=f_it, fill=AMBER); y += 60
        for ln in wrap(d, sub, f_id, BW):
            d.text((BX, y), ln, font=f_id, fill=MUTED); y += 44
        y += 44

    y += 20
    d.line([(BX, y), (BX + BW, y)], fill=(74, 72, 68), width=2); y += 40
    f_cl = font("Oswald.ttf", 38)
    for ln in wrap(d, "Confirm every code edition and exam requirement with AWS and API "
                      "before exam day.", f_cl, BW):
        d.text((BX, y), ln, font=f_cl, fill=(190, 187, 182)); y += 50

    # author block — fills the lower panel so the foot is not a void
    y += 46
    d.line([(BX, y), (BX + 190, y)], fill=COPPER, width=5); y += 40
    d.text((BX, y), "RAY MERCER", font=font("Oswald.ttf", 46), fill=OFFWHITE); y += 62
    for ln in wrap(d, "writes certification study material for the welding and inspection "
                      "trades. Candidates rarely fail the CWI exam because they cannot weld — "
                      "they fail because they cannot find a provision fast enough under a clock, "
                      "or have never applied an acceptance criterion to a specimen they are "
                      "seeing for the first time. Both are trainable. This book trains them.",
                   font("Oswald.ttf", 34), BW):
        d.text((BX, y), ln, font=font("Oswald.ttf", 34), fill=(186, 183, 178)); y += 46

    # disclaimer — kept clear of the barcode zone (bottom-right 2.0 x 1.2 in)
    f_d = font("Oswald.ttf", 26)
    dy = H - SAFE - 190
    for ln in wrap(d, "An independent study aid. Not affiliated with, endorsed by, or sponsored by "
                      "the American Welding Society (AWS) or the American Petroleum Institute (API). "
                      "No code text is reproduced.", f_d, BW - round(2.1 * DPI)):
        d.text((BX, dy), ln, font=f_d, fill=(126, 124, 120)); dy += 34

    canvas.save(OUT / "CWI-Complete-Mercer-Cover-Wrap-final.png")
    canvas.save(OUT / "CWI-Complete-Mercer-Cover-Wrap-final.pdf", "PDF", resolution=DPI)

    # ---------- eBook front ----------
    fr = canvas.crop((SPINE_R + BLEED, BLEED, W - BLEED, H - BLEED)).resize((1600, 2560), Image.LANCZOS)
    fr.save(OUT / "CWI-Complete-Mercer-Cover-eBook-final.jpg", quality=92)
    print(f"wrap: {canvas.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")
    print("eBook: 1600x2560")

if __name__ == "__main__":
    build()
