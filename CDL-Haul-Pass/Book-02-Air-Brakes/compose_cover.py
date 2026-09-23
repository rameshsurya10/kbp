"""
Compose the Air Brakes paperback wrap as LIVE, code-drawn text on the
text-free truck photo — giving exact pixel control over every KDP safe zone.
This replaces the flat AI-image cover KDP rejected (spine baked into pixels,
754px-wide art spine vs KDP's 97px fold band, text in the dead-zones).

Design faithfully matches the chosen truck look (★ HAUL PASS ★ / AIR BRAKES /
CDL STUDY GUIDE 2026 / four feature badges / shield CTA) but with COMPLIANT,
factually-correct copy (Air Brakes is a RESTRICTION removal, not an
"endorsement"; legal disclaimer included; no banned superlatives).

Output: output/CDL-AirBrakes-Cover-Wrap-final.png + .pdf  (3772 x 2775, 300 DPI)
        output/CDL-AirBrakes-Cover-eBook-final.jpg          (1600 x 2560 front)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"
BG = ROOT / "cover" / "ChatGPT Image Jun 18, 2026, 05_42_26 PM.png"

# ---- palette ----
NAVY = (12, 22, 40)
OFFWHITE = (240, 244, 250)
ICE = (150, 196, 238)
AMBER = (242, 197, 84)
MUTED = (176, 190, 208)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
# Derived from PAGE_COUNT so the spine tracks the interior. The formula reproduces
# the previous hardcoded 144pp values exactly (W=3772, SPINE_L=1837, SPINE_R=1934).
DPI = 300
PAGE_COUNT = 149                # final interior -- RECOMPUTE BEFORE UPLOAD
SPINE_PX = round(PAGE_COUNT * 0.002252 * DPI)
W = round((12.25 + PAGE_COUNT * 0.002252) * DPI)
H = round(9.25 * DPI)
BLEED = 38                      # 0.125 in
SAFE = 112                      # 0.375 in text dead-zone past trim
SPINE_CLR = 19                  # 0.0625 in min spine-text gap each fold side
SPINE_L = (W - SPINE_PX) // 2
SPINE_R = SPINE_L + SPINE_PX
# Hard text-safe box (give ourselves margin past the 0.375in minimum):
M = 160                         # 0.407 in from canvas edge (> required 150)
SAFE_L, SAFE_T, SAFE_R, SAFE_B = M, M, W - M, H - M
FRONT_CX = (SPINE_R + (W - M)) // 2
BACK_L, BACK_R = M + 20, SPINE_L - 70   # keep back text clear of the spine fold

def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)

def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]

def centered(d, cx, y, s, f, fill, ls=0):
    if ls:
        widths = [tw(d, ch, f) + ls for ch in s]
        total = sum(widths) - ls
        x = cx - total // 2
        for ch, w in zip(s, widths):
            d.text((x, y), ch, font=f, fill=fill)
            x += w
    else:
        d.text((cx - tw(d, s, f) // 2, y), s, font=f, fill=fill)

def wrap_lines(d, s, f, maxw):
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if tw(d, t, f) <= maxw:
            line = t
        else:
            if line:
                out.append(line)
            line = word
    if line:
        out.append(line)
    return out

# =========================================================================
# Background: cover-fit the truck photo to the full wrap, then sharpen.
# =========================================================================
src = Image.open(BG).convert("RGB")
scale = max(W / src.width, H / src.height)
rs = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
left = (rs.width - W) // 2
top = (rs.height - H) // 2
bg = rs.crop((left, top, left + W, top + H))
bg = bg.filter(ImageFilter.UnsharpMask(radius=2.4, percent=120, threshold=2))
img = bg.convert("RGBA")

# =========================================================================
# Navy structure: opaque back panel + spine; graded navy over the front
# top (title legibility) and front bottom (author + badges legibility).
# =========================================================================
struct = np.zeros((H, W, 4), dtype=np.uint8)
struct[:, :, 0], struct[:, :, 1], struct[:, :, 2] = NAVY
y = np.arange(H)

# Back face: clean solid navy for maximum readability.
struct[:, :SPINE_L, 3] = 255
# Spine: fully navy.
struct[:, SPINE_L:SPINE_R, 3] = 255
# Front top: an ADAPTIVE photographic grad, not a solid black band. For each
# pixel row we apply only as much navy as that row's brightest type-column
# pixels actually demand to keep the white/amber type legible (background
# driven down to ~TARGET_LUM), then box-blur the curve so it reads as natural
# sky grading instead of a rectangle with a hard edge. The grad tapers to
# nothing below the title block, so the truck and sky stay fully exposed.
TITLE_BOT, GRAD_END = 1250, 1700     # title block ends / grad fully gone by
TARGET_LUM = 100.0                   # max background luminance under type
NAVY_LUM = 0.2126 * NAVY[0] + 0.7152 * NAVY[1] + 0.0722 * NAVY[2]

_fa = np.asarray(bg, dtype=np.float32)[:, SPINE_R:]          # front panel only
_flum = 0.2126 * _fa[:, :, 0] + 0.7152 * _fa[:, :, 1] + 0.0722 * _fa[:, :, 2]
_tcol = slice(int(_flum.shape[1] * 0.08), int(_flum.shape[1] * 0.92))
_row_hi = np.percentile(_flum[:, _tcol], 92, axis=1)         # per-row hotspots
_need = np.clip((_row_hi - TARGET_LUM) / np.maximum(_row_hi - NAVY_LUM, 1.0), 0, 0.80)
_need *= np.clip((GRAD_END - y) / (GRAD_END - TITLE_BOT), 0, 1)
_k = 161                                                     # ~0.5in box blur
_need = np.convolve(np.pad(_need, _k // 2, mode="edge"), np.ones(_k) / _k, mode="valid")

top_a = _need * 255
bot_a = np.clip((y - 2080) / (H - 2080), 0, 1) * 238
front_a = np.maximum(top_a, bot_a).astype(np.uint8)
struct[:, SPINE_R:, 3] = front_a[:, None]

overlay = Image.fromarray(struct, "RGBA")
img = Image.alpha_composite(img, overlay)

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

# =========================================================================
# Simple gold feature icons (drawn, not raster) for the four front badges.
# =========================================================================
def icon_gauge(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=AMBER, width=7)
    d.line([cx, cy, cx + int(r * 0.55), cy - int(r * 0.55)], fill=AMBER, width=7)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=AMBER)

def icon_book(d, cx, cy, r):
    # two open pages as quadrilateral outlines around a center spine
    d.line([cx, cy - r, cx, cy + r - 4], fill=AMBER, width=6)
    d.polygon([(cx, cy - r + 6), (cx - r, cy - r + 18), (cx - r, cy + r), (cx, cy + r - 8)],
              outline=AMBER, width=6)
    d.polygon([(cx, cy - r + 6), (cx + r, cy - r + 18), (cx + r, cy + r), (cx, cy + r - 8)],
              outline=AMBER, width=6)

def icon_clipboard(d, cx, cy, r):
    d.rounded_rectangle([cx - r + 6, cy - r, cx + r - 6, cy + r], 10, outline=AMBER, width=6)
    d.rounded_rectangle([cx - 16, cy - r - 8, cx + 16, cy - r + 12], 6, fill=AMBER)
    d.line([cx - r * 0.4, cy + 2, cx - 4, cy + r * 0.5], fill=AMBER, width=7)
    d.line([cx - 4, cy + r * 0.5, cx + r * 0.55, cy - r * 0.4], fill=AMBER, width=7)

def icon_shield(d, cx, cy, r):
    d.polygon([(cx, cy - r), (cx + r, cy - r + 10), (cx + r, cy + 4),
               (cx, cy + r), (cx - r, cy + 4), (cx - r, cy - r + 10)],
              outline=AMBER, width=6)
    d.line([cx - r * 0.42, cy, cx - 4, cy + r * 0.42], fill=AMBER, width=7)
    d.line([cx - 4, cy + r * 0.42, cx + r * 0.5, cy - r * 0.4], fill=AMBER, width=7)

# =========================================================================
# FRONT (right panel)
# =========================================================================
f_ban = font("Oswald.ttf", 70)
bw = tw(d, "HAUL PASS", f_ban)
centered(d, FRONT_CX, 250, "HAUL PASS", f_ban, AMBER, ls=16)
# star clusters flanking the banner
for sx in (FRONT_CX - bw // 2 - 230, FRONT_CX + bw // 2 + 110):
    for i in range(3):
        x = sx + i * 44
        d.regular_polygon((x, 285, 13), 5, rotation=-18, fill=AMBER)

f_title = font("Anton-Regular.ttf", 268)
centered(d, FRONT_CX, 360, "AIR", f_title, OFFWHITE)
centered(d, FRONT_CX, 628, "BRAKES", f_title, OFFWHITE)
d.line([FRONT_CX - 560, 952, FRONT_CX + 560, 952], fill=AMBER, width=6)
centered(d, FRONT_CX, 980, "CDL STUDY GUIDE 2026", font("Oswald.ttf", 70), OFFWHITE, ls=8)
centered(d, FRONT_CX, 1086, "300+ PRACTICE QUESTIONS   ·   3 FULL-LENGTH TESTS",
         font("Oswald.ttf", 42), ICE, ls=2)

# Author
centered(d, FRONT_CX, 2300, "WADE CALLOWAY", font("Oswald.ttf", 92), OFFWHITE, ls=14)
d.line([FRONT_CX - 470, 2272, FRONT_CX - 360, 2272], fill=AMBER, width=4)
d.line([FRONT_CX + 360, 2272, FRONT_CX + 470, 2272], fill=AMBER, width=4)

# Four feature badges (icon + two-line caption). All kept above SAFE_B.
badges = [
    (icon_gauge,     ["AIR BRAKE SYSTEM", "EXPLANATIONS"]),
    (icon_book,      ["EASY-TO-UNDERSTAND", "CONTENT"]),
    (icon_clipboard, ["REAL EXAM", "FOCUSED PRACTICE"]),
    (icon_shield,    ["PASS WITH", "CONFIDENCE"]),
]
bx_centers = [FRONT_CX - 615, FRONT_CX - 205, FRONT_CX + 205, FRONT_CX + 615]
icon_cy = 2470
f_cap = font("Oswald.ttf", 27)
for (icon, caption), bcx in zip(badges, bx_centers):
    icon(d, bcx, icon_cy, 40)
    cy = icon_cy + 64
    for ln in caption:
        centered(d, bcx, cy, ln, f_cap, MUTED, ls=1)
        cy += 32

# =========================================================================
# SPINE text — single rotated line, centered in the 97px fold band.
# Rendered then measured for clearance; uniform size keeps width tiny.
# =========================================================================
stxt = "HAUL PASS  ·  AIR BRAKES  ·  CDL STUDY GUIDE 2026  ·  WADE CALLOWAY"
f_spine = font("Oswald.ttf", 40)
tmp = Image.new("RGBA", (1700, 80), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine)
tmp = tmp.crop(tb).rotate(90, expand=True)
sx = SPINE_L + (SPINE_R - SPINE_L - tmp.width) // 2
sy = (H - tmp.height) // 2
draw_layer.alpha_composite(tmp, (sx, sy))

# =========================================================================
# BACK (left panel) — clean, solid-navy typographic layout. KDP overlays its
# own white-backed barcode in the bottom-right corner, so that corner is kept
# clear of text rather than drawn as a white box.
# =========================================================================
bx, maxw = BACK_L, BACK_R - BACK_L

def check(d, x, y, s=34):
    d.ellipse([x, y, x + s, y + s], outline=AMBER, width=4)
    d.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=AMBER, width=5)
    d.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=AMBER, width=5)

ty = 296
# Headline + gold accent rule
for ln, col in [("PASS YOUR CDL AIR BRAKES", AMBER), ("TEST WITH CONFIDENCE.", OFFWHITE)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 70), fill=col)
    ty += 88
ty += 20
d.line([bx, ty, bx + 250, ty], fill=AMBER, width=6)
ty += 90

# Hook paragraph
intro = ("Almost every CDL driver must pass the air brakes test — clear it and you "
         "remove the “L” restriction from your license. This guide breaks the whole "
         "air-brake system into plain-English lessons, then drills you with original, "
         "exam-realistic questions and explained answers.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 41), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 41), fill=OFFWHITE)
    ty += 58
ty += 130

# What's inside
d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=AMBER)
ty += 98
inside = [
    ("300+ Practice Questions", "Realistic questions modeled on the latest CDL exam"),
    ("3 Full-Length Practice Tests", "Timed tests that simulate the real exam"),
    ("Easy-to-Understand Explanations", "Learn the “why” behind every answer"),
    ("Air-Brake System Topics", "Parts, pressures, the seven-step check & ABS"),
    ("Exam-Focused Preparation", "Study smarter and build real test confidence"),
]
f_it = font("Oswald.ttf", 43)
f_id = font("Oswald.ttf", 34)
for title, desc in inside:
    check(d, bx, ty + 4)
    d.text((bx + 62, ty), title, font=f_it, fill=OFFWHITE)
    ty += 54
    d.text((bx + 62, ty), desc, font=f_id, fill=MUTED)
    ty += 110

# Audience / approach line — gold left bar pull-quote
ty += 6
quote = ("Built for first-time applicants, drivers retesting, and anyone who learns "
         "better from clear explanations than from a wall of questions.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 38), maxw - 60)
qh = len(ql) * 54
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=AMBER)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 38), fill=ICE)
    qy += 54

# ---- Footer (pinned): series wordmark + disclaimer; barcode corner kept clear
FOOT = 2238
d.line([bx, FOOT, BACK_R, FOOT], fill=(74, 96, 128), width=2)
d.text((bx, FOOT + 30), "THE HAUL PASS CDL STUDY SERIES    ·    BOOK 2",
       font=font("Oswald.ttf", 31), fill=AMBER, )
disc = ("This book is an independent study aid and is not affiliated with, endorsed by, or "
        "sponsored by any DMV, the FMCSA, AAMVA, or any government agency. It does not "
        "guarantee any exam result. Always consult your state's official CDL manual for "
        "current requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# Barcode quiet zone: KDP overlays its OWN white-backed barcode in the
# bottom-right of the back, so we draw NO white box — we just keep that corner
# clear of text (the disclaimer is wrapped narrow on the left to leave it open).

# =========================================================================
# Composite + save
# =========================================================================
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "CDL-AirBrakes-Cover-Wrap-final.png", "PNG", dpi=(300, 300))
final.save(OUT / "CDL-AirBrakes-Cover-Wrap-final.pdf", "PDF", resolution=300.0)
print("wrap:", final.size)

# eBook front (crop front panel -> 1600x2560)
front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CDL-AirBrakes-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(300, 300))
print("eBook: 1600x2560")
