"""
Compose the School Bus paperback wrap as LIVE, code-drawn text on a text-free
school-bus photo — exact pixel control over every KDP safe zone. Mirrors the
Air Brakes Book-2 build so the series reads as one system (navy + gold, photo
front, clean typographic back, light barcode block).

Replaces the flat AI-image cover KDP rejected (text in dead-zones, too-wide
spine, no light barcode area, subtitle said "300+" vs the book's "250+").

Background: place a TEXT-FREE bus photo at cover/school-bus.png. If it is
missing, a solid-navy placeholder is used so layout/compliance can be verified
before the photo arrives (the photo only fills the front; it does not affect
any safe-zone math).

Geometry is derived from the interior page count (NOT hardcoded), so the spine
always matches the book.

Output: output/CDL-SchoolBus-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/CDL-SchoolBus-Cover-eBook-final.jpg          (1600 x 2560 front)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))
from cover_grad import adaptive_top_alpha

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"
BG = ROOT / "cover" / "school-bus.png"   # text-free bus photo (user-supplied)

# ---- palette (series-consistent navy + gold; the yellow bus brings the rest)
NAVY = (12, 22, 40)
OFFWHITE = (240, 244, 250)
GOLD = (242, 197, 84)         # primary accent
LITE = (245, 215, 130)        # warm light accent (banner + sub-line)
MUTED = (176, 190, 208)

# ---- KDP geometry (px @ 300 DPI), 6x9 trim, derived from page count ----------
DPI = 300
PAGE_COUNT = 117
SPINE_IN = round(PAGE_COUNT * 0.002252, 4)     # white paper: 0.002252 in/page
BLEED_IN, TRIM_W, TRIM_H = 0.125, 6.0, 9.0
PANEL_W_IN = TRIM_W + BLEED_IN                  # 6.125 in (one outer bleed edge)
PAGE_H_IN = TRIM_H + 2 * BLEED_IN               # 9.25 in
WRAP_W_IN = PANEL_W_IN * 2 + SPINE_IN

W, H = round(WRAP_W_IN * DPI), round(PAGE_H_IN * DPI)
BLEED = round(BLEED_IN * DPI)                    # 38
SAFE = round(0.375 * DPI)                        # 112  (text dead-zone past trim)
SPINE_CLR = round(0.0625 * DPI)                  # 19   (min spine-text side gap)
SPINE_L = round(PANEL_W_IN * DPI)                # back/spine fold
SPINE_R = round((PANEL_W_IN + SPINE_IN) * DPI)   # spine/front fold
M = 160                                          # hard text-safe inset (0.407 in)
SAFE_L, SAFE_T, SAFE_R, SAFE_B = M, M, W - M, H - M
FRONT_CX = (SPINE_R + (W - M)) // 2
BACK_L, BACK_R = M + 20, SPINE_L - 70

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
# Background: navy field everywhere; the text-free bus photo (cropped from the
# original art) is placed as a feathered band across the FRONT middle. The bus
# is wide/short, so it bands rather than fills — and never touches a safe zone.
# =========================================================================
img = Image.new("RGBA", (W, H), NAVY + (255,))
HAS_PHOTO = BG.exists()
if HAS_PHOTO:
    bus = Image.open(BG).convert("RGB")
    fw, fh = W - SPINE_R, H                          # full front panel (incl. bleed)
    s = max(fw / bus.width, fh / bus.height)         # cover-fit the whole front
    rb = bus.resize((round(bus.width * s), round(bus.height * s)), Image.LANCZOS).filter(
        ImageFilter.UnsharpMask(radius=2.2, percent=120, threshold=2))
    cx, cy = (rb.width - fw) // 2, (rb.height - fh) // 2
    img.paste(rb.crop((cx, cy, cx + fw, cy + fh)), (SPINE_R, 0))

# Navy beds: solid back + spine; graded navy over the front title + author zones.
struct = np.zeros((H, W, 4), dtype=np.uint8)
struct[:, :, 0], struct[:, :, 1], struct[:, :, 2] = NAVY
y = np.arange(H)
struct[:, :SPINE_R, 3] = 255                                   # back + spine: solid navy
# Adaptive grad instead of a solid navy band (see cover_grad.py). Falls back to
# the old flat bed when there is no photo to measure. GOLD is mid-luminance, so
# the ground goes darker than a pure-white-type cover would need.
if HAS_PHOTO:
    _front = np.asarray(img.convert("RGB"))[:, SPINE_R:]
    top_a = adaptive_top_alpha(_front, H, NAVY,
                               title_bot=1150, grad_end=1600, target_lum=78.0) * 255
else:
    top_a = np.clip((1450 - y) / (1450 - 1010), 0, 1) * 255
bot_a = np.clip((y - 2080) / (H - 2080), 0, 1) * 245           # front author/badge bed
front_a = np.maximum(top_a, bot_a).astype(np.uint8)
struct[:, SPINE_R:, 3] = front_a[:, None]
img = Image.alpha_composite(img, Image.fromarray(struct, "RGBA"))

layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)

# ---- shared icon helpers (gold) ----
def icon_gauge(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=7)
    d.line([cx, cy, cx + int(r * 0.55), cy - int(r * 0.55)], fill=GOLD, width=7)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=GOLD)

def icon_book(d, cx, cy, r):
    d.line([cx, cy - r, cx, cy + r - 4], fill=GOLD, width=6)
    d.polygon([(cx, cy - r + 6), (cx - r, cy - r + 18), (cx - r, cy + r), (cx, cy + r - 8)],
              outline=GOLD, width=6)
    d.polygon([(cx, cy - r + 6), (cx + r, cy - r + 18), (cx + r, cy + r), (cx, cy + r - 8)],
              outline=GOLD, width=6)

def icon_clipboard(d, cx, cy, r):
    d.rounded_rectangle([cx - r + 6, cy - r, cx + r - 6, cy + r], 10, outline=GOLD, width=6)
    d.rounded_rectangle([cx - 16, cy - r - 8, cx + 16, cy - r + 12], 6, fill=GOLD)
    d.line([cx - r * 0.4, cy + 2, cx - 4, cy + r * 0.5], fill=GOLD, width=7)
    d.line([cx - 4, cy + r * 0.5, cx + r * 0.55, cy - r * 0.4], fill=GOLD, width=7)

def icon_shield(d, cx, cy, r):
    d.polygon([(cx, cy - r), (cx + r, cy - r + 10), (cx + r, cy + 4),
               (cx, cy + r), (cx - r, cy + 4), (cx - r, cy - r + 10)],
              outline=GOLD, width=6)
    d.line([cx - r * 0.42, cy, cx - 4, cy + r * 0.42], fill=GOLD, width=7)
    d.line([cx - 4, cy + r * 0.42, cx + r * 0.5, cy - r * 0.4], fill=GOLD, width=7)

def check(d, x, y0, s=34):
    d.ellipse([x, y0, x + s, y0 + s], outline=GOLD, width=4)
    d.line([x + s * 0.27, y0 + s * 0.52, x + s * 0.45, y0 + s * 0.72], fill=GOLD, width=5)
    d.line([x + s * 0.45, y0 + s * 0.72, x + s * 0.74, y0 + s * 0.30], fill=GOLD, width=5)

# =========================================================================
# FRONT (right panel)
# =========================================================================
f_ban = font("Oswald.ttf", 66)
bw = tw(d, "HAUL PASS", f_ban)
centered(d, FRONT_CX, 232, "HAUL PASS", f_ban, LITE, ls=16)
for sxx in (FRONT_CX - bw // 2 - 220, FRONT_CX + bw // 2 + 104):
    for i in range(3):
        d.regular_polygon((sxx + i * 42, 265, 12), 5, rotation=-18, fill=GOLD)

f_title = font("Anton-Regular.ttf", 212)
centered(d, FRONT_CX, 322, "SCHOOL", f_title, OFFWHITE)
centered(d, FRONT_CX, 530, "BUS", f_title, OFFWHITE)
centered(d, FRONT_CX, 752, "ENDORSEMENT", font("Oswald.ttf", 72), GOLD, ls=10)
d.line([FRONT_CX - 540, 858, FRONT_CX + 540, 858], fill=GOLD, width=6)
centered(d, FRONT_CX, 886, "CDL STUDY GUIDE 2026", font("Oswald.ttf", 60), OFFWHITE, ls=7)
centered(d, FRONT_CX, 980, "250+ PRACTICE QUESTIONS   ·   3 FULL-LENGTH TESTS",
         font("Oswald.ttf", 41), LITE, ls=2)

centered(d, FRONT_CX, 2300, "WADE CALLOWAY", font("Oswald.ttf", 88), OFFWHITE, ls=14)
d.line([FRONT_CX - 450, 2274, FRONT_CX - 344, 2274], fill=GOLD, width=4)
d.line([FRONT_CX + 344, 2274, FRONT_CX + 450, 2274], fill=GOLD, width=4)

badges = [
    (icon_gauge,     ["MASTER THE", "SKILLS YOU NEED"]),
    (icon_book,      ["EASY-TO-UNDERSTAND", "EXPLANATIONS"]),
    (icon_clipboard, ["REAL EXAM", "FOCUSED PRACTICE"]),
    (icon_shield,    ["UP-TO-DATE", "FOR 2026"]),
]
bx_centers = [FRONT_CX - 615, FRONT_CX - 205, FRONT_CX + 205, FRONT_CX + 615]
f_cap = font("Oswald.ttf", 27)
for (icon, caption), bcx in zip(badges, bx_centers):
    icon(d, bcx, 2470, 40)
    cy = 2534
    for ln in caption:
        centered(d, bcx, cy, ln, f_cap, MUTED, ls=1)
        cy += 32

# =========================================================================
# SPINE text — single rotated line centered in the narrow fold band.
# =========================================================================
stxt = "HAUL PASS  ·  SCHOOL BUS ENDORSEMENT  ·  CDL STUDY GUIDE 2026  ·  WADE CALLOWAY"
f_spine = font("Oswald.ttf", 33)
tmp = Image.new("RGBA", (1900, 70), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine)
tmp = tmp.crop(tb).rotate(90, expand=True)
layer.alpha_composite(tmp, (SPINE_L + (SPINE_R - SPINE_L - tmp.width) // 2, (H - tmp.height) // 2))

# =========================================================================
# BACK (left panel) — clean solid-navy typographic layout.
# =========================================================================
bx, maxw = BACK_L, BACK_R - BACK_L
ty = 296
for ln, col in [("PASS THE SCHOOL BUS", GOLD), ("ENDORSEMENT TEST.", OFFWHITE)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 70), fill=col)
    ty += 88
ty += 20
d.line([bx, ty, bx + 250, ty], fill=GOLD, width=6)
ty += 90

intro = ("The School Bus (S) test is about one thing: keeping children safe. This "
         "guide breaks every tested topic into plain-English lessons — then drills "
         "you with original, exam-realistic questions, each answer explained so you "
         "learn why, not just which letter to circle.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 41), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 41), fill=OFFWHITE)
    ty += 58
ty += 130

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=GOLD)
ty += 98
inside = [
    ("250+ Practice Questions", "Original questions, every answer explained"),
    ("3 Full-Length Practice Tests", "Modeled on the format of the real exam"),
    ("Plain-English Lessons", "Danger zones, loading, crossings & evacuation"),
    ("Student-Safety Focus", "Mirrors, the 8-light system, and special situations"),
    ("Memory Hooks & Traps", "The procedures people most often get wrong"),
]
f_it = font("Oswald.ttf", 43)
f_id = font("Oswald.ttf", 34)
for title, desc in inside:
    check(d, bx, ty + 4)
    d.text((bx + 62, ty), title, font=f_it, fill=OFFWHITE)
    ty += 54
    d.text((bx + 62, ty), desc, font=f_id, fill=MUTED)
    ty += 110

ty += 6
quote = ("For district-hired drivers, career changers, and first-time applicants — "
         "and anyone who learns better from clear explanations than a wall of questions.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 38), maxw - 60)
qh = len(ql) * 54
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=GOLD)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 38), fill=LITE)
    qy += 54

# ---- Footer: series wordmark + disclaimer; light barcode block in corner ----
FOOT = 2238
d.line([bx, FOOT, BACK_R, FOOT], fill=(74, 96, 128), width=2)
d.text((bx, FOOT + 30), "THE HAUL PASS CDL STUDY SERIES    ·    BOOK 3",
       font=font("Oswald.ttf", 31), fill=GOLD)
disc = ("This book is an independent study aid and is not affiliated with, endorsed by, or "
        "sponsored by any DMV, the FMCSA, AAMVA, any school district, or any government "
        "agency. It does not guarantee any exam result. Always consult your state's "
        "official CDL manual for current requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# Barcode: NO white box drawn. KDP auto-overlays its own white-backed barcode in
# the back's bottom-right (confirmed in the print previewer). We only keep that
# corner clear of text/design (the disclaimer/wordmark are left-aligned), so the
# navy stays clean and no redundant white block appears.

# =========================================================================
# Composite + save
# =========================================================================
final = Image.alpha_composite(img, layer).convert("RGB")
final.save(OUT / "CDL-SchoolBus-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CDL-SchoolBus-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CDL-SchoolBus-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))

# =========================================================================
# Self-verify: spine clearance + light-text intrusion into the safe dead-zones.
# =========================================================================
lum = np.asarray(final.convert("RGB")).mean(axis=2)
def light(b):  # any text-bright pixels inside a forbidden border strip
    x0, y0, x1, y1 = b
    return int((lum[y0:y1, x0:x1] > 170).sum())
borders = {
    "TOP": (BLEED, BLEED, W - BLEED, BLEED + SAFE),
    "BOTTOM": (BLEED, H - BLEED - SAFE, W - BLEED, H - BLEED),
    "LEFT": (BLEED, BLEED, BLEED + SAFE, H - BLEED),       # back face only matters
    "RIGHT": (W - BLEED - SAFE, BLEED, W - BLEED, H - BLEED),
}
band = lum[:, SPINE_L:SPINE_R]
cols = np.where((band > 170).any(axis=0))[0]
print(f"PHOTO={'yes' if HAS_PHOTO else 'NO (navy placeholder)'}  wrap={final.size}  "
      f"spine={SPINE_IN}in ({SPINE_R - SPINE_L}px)")
if len(cols):
    cl, cr = cols.min(), (SPINE_R - SPINE_L - 1) - cols.max()
    print(f"spine-text clearance L={cl}px R={cr}px (need >= {SPINE_CLR})  "
          f"{'OK' if min(cl, cr) >= SPINE_CLR else '** VIOLATION **'}")
for n, b in borders.items():
    c = light(b)
    note = "clean" if c == 0 else f"{c}px light"
    if n == "RIGHT" and c:
        note += " (front photo bleed — expected)"
    print(f"  {n:7}: {note}")
print("eBook: 1600x2560")
