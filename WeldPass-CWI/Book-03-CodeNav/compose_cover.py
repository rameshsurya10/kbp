"""
Compose the WeldPass CWI Book 3 (Part C — Code Navigation) paperback wrap + eBook
front as a fully CODE-DRAWN, photo-free typographic cover. No AI-baked lettering,
no external photo — a generated steel-blue / gunmetal gradient with a soft arc-glow
and a faint blueprint grid, then live text over exact KDP safe zones.

Why photo-free: ChatGPT full-wrap mockups can't hit 300 DPI or a spine folded to the
exact page-count width, which is what gets KDP covers rejected. This builds the wrap
at true 300 DPI with the spine sized precisely to PAGE_COUNT, so it is upload-safe.

Output: output/CWI-PartC-CodeNav-Cover-Wrap-final.png + .pdf   (full wrap, 300 DPI)
        output/CWI-PartC-CodeNav-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior before upload.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"

# ---- palette (steel-blue / gunmetal) ----
CHAR = (18, 22, 28)            # deep gunmetal-charcoal
STEEL = (30, 44, 64)           # bluish steel (mid gradient)
OFFWHITE = (243, 247, 251)
ACCENT = (122, 180, 226)       # cool steel-blue (welding-arc echo)
GOLD = (226, 170, 60)          # warm accent (spark) for small highlights
MUTED = (150, 162, 176)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 354                       # final interior (Book 3 Part C)
SPINE_IN = PAGE_COUNT * 0.002252       # white paper: in/page
PANEL_PX = round(6.125 * DPI)          # trim 6in + one 0.125in outer bleed = 1838
SPINE_PX = round(SPINE_IN * DPI)
H = round(9.25 * DPI)                  # 9in trim + 2*0.125 bleed = 2775
SPINE_L = PANEL_PX
SPINE_R = PANEL_PX + SPINE_PX
W = PANEL_PX + SPINE_PX + PANEL_PX
M = 160
FRONT_CX = SPINE_R + PANEL_PX // 2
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


def fit_font(d, name, text, maxw, start=300, floor=70):
    s = start
    while s > floor:
        if tw(d, text, font(name, s)) <= maxw:
            return font(name, s), s
        s -= 4
    return font(name, floor), floor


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
# Generated background: vertical gunmetal->steel->gunmetal gradient across the
# whole wrap, a soft cool-blue arc-glow behind the FRONT title, and a faint
# blueprint grid for a technical "code navigation" feel.
# =========================================================================
yy = np.linspace(0, 1, H)[:, None]
# gradient weight peaks near the upper-middle of the panel (behind the title)
gw = 1 - np.abs(yy - 0.32) / 0.68
gw = np.clip(gw, 0, 1) ** 1.3
base = np.zeros((H, W, 3), dtype=np.float64)
for c in range(3):
    base[:, :, c] = CHAR[c] + (STEEL[c] - CHAR[c]) * gw
bg = base.copy()

# arc-glow: radial cool-blue bloom centered behind the front title
Xg, Yg = np.meshgrid(np.arange(W), np.arange(H))
cx_glow, cy_glow = FRONT_CX, 760
r = np.sqrt(((Xg - cx_glow) / 1.15) ** 2 + (Yg - cy_glow) ** 2)
glow = np.clip(1 - r / 1150, 0, 1) ** 2.2
for c in range(3):
    bg[:, :, c] += (ACCENT[c] - bg[:, :, c]) * glow * 0.42

# faint blueprint grid (very low contrast), only on the front + back fields
grid = np.zeros((H, W), dtype=np.float64)
step = 118
grid[(Yg % step) < 2] = 1
grid[(Xg % step) < 2] = 1
gridmask = grid * 0.05
for c in range(3):
    bg[:, :, c] += (OFFWHITE[c] - bg[:, :, c]) * gridmask

# darken spine + a soft scrim on the back so text stays crisp
bg[:, SPINE_L:SPINE_R, :] *= 0.72
bg[:, :SPINE_L, :] = bg[:, :SPINE_L, :] * 0.86 + np.array(CHAR) * 0.14

# top & bottom vignette bands (title / author legibility on the front)
vtop = np.clip((520 - Yg) / 520, 0, 1) * 0.35
vbot = np.clip((Yg - (H - 520)) / 520, 0, 1) * 0.35
for c in range(3):
    bg[:, :, c] *= (1 - np.maximum(vtop, vbot))

img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

# ---- optional welder photo as the FRONT hero (cover/front-art.png) ----
FRONT_ART = ROOT / "cover" / "front-art.png"
HAS_PHOTO = FRONT_ART.exists()
if HAS_PHOTO:
    from PIL import ImageEnhance
    ph = Image.open(FRONT_ART).convert("RGB")
    sc = max(PANEL_PX / ph.width, H / ph.height)
    ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.LANCZOS)
    lft = (ph.width - PANEL_PX) // 2
    tp = (ph.height - H) // 2
    ph = ph.crop((lft, tp, lft + PANEL_PX, tp + H))
    ph = ImageEnhance.Color(ph).enhance(1.06)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=95, threshold=2))
    # legibility scrims: strong at top (title) + bottom (author), clear middle (hero)
    ov = np.zeros((H, PANEL_PX, 4), dtype=np.uint8)
    ov[:, :, 0], ov[:, :, 1], ov[:, :, 2] = CHAR
    y2 = np.arange(H).astype(np.float64)
    # NO heavy dark header band — let the welder photo read at the top. Just a
    # light top vignette, plus a soft localized band behind the lower title /
    # code line / chip (which sit over the bright arc) so that text stays legible.
    top_v = np.clip((560 - y2) / 560, 0, 1) * 90
    band = np.exp(-((y2 - 1010) / 235) ** 2) * 172
    bot_a = np.clip((y2 - 2120) / (H - 2120), 0, 1) * 236
    ov[:, :, 3] = np.clip(np.maximum.reduce([top_v, band, bot_a]), 0, 255).astype(np.uint8)[:, None]
    ph = Image.alpha_composite(ph.convert("RGBA"), Image.fromarray(ov, "RGBA"))
    img.paste(ph.convert("RGB"), (SPINE_R, 0))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

INNER = PANEL_PX - 2 * 150
import math


# =========================================================================
# Icon + motif helpers (all line-drawn, no external art)
# =========================================================================
def compass_rose(dr, cx, cy, R, main, dark, ring):
    dr.ellipse([cx - R, cy - R, cx + R, cy + R], outline=ring, width=7)
    dr.ellipse([cx - int(R * 1.12), cy - int(R * 1.12), cx + int(R * 1.12), cy + int(R * 1.12)],
               outline=ring, width=3)
    for i, ang in enumerate(range(0, 360, 45)):
        a = math.radians(ang - 90)
        L = R * 0.94 if i % 2 == 0 else R * 0.58
        tip = (cx + L * math.cos(a), cy + L * math.sin(a))
        b = math.radians(ang - 90 + 7)
        c = math.radians(ang - 90 - 7)
        base = R * 0.17
        p1 = (cx + base * math.cos(b), cy + base * math.sin(b))
        p2 = (cx + base * math.cos(c), cy + base * math.sin(c))
        dr.polygon([tip, p1, p2], fill=(main if i % 2 == 0 else dark))
    dr.ellipse([cx - int(R * 0.13), cy - int(R * 0.13), cx + int(R * 0.13), cy + int(R * 0.13)],
               fill=ring)


def seg_centered(dr, cx, y, segs, f, ls=0):
    """Draw a centered line made of (text, color) segments."""
    widths = []
    for s, _ in segs:
        w = sum(tw(dr, ch, f) + ls for ch in s) - (ls if s else 0)
        widths.append(w)
    x = cx - sum(widths) // 2
    for (s, col), w in zip(segs, widths):
        for ch in s:
            dr.text((x, y), ch, font=f, fill=col)
            x += tw(dr, ch, f) + ls
    return


def ic_star(dr, cx, cy, r, col):
    compass_rose(dr, cx, cy, r, col, col, col)


def ic_doc(dr, x, y, s, col):
    dr.rounded_rectangle([x, y, x + int(s * 0.8), y + s], radius=6, outline=col, width=5)
    for i in range(3):
        yy = y + int(s * (0.32 + i * 0.2))
        dr.line([x + int(s * 0.16), yy, x + int(s * 0.64), yy], fill=col, width=4)


def ic_shield(dr, x, y, s, col):
    cx = x + s // 2
    dr.line([x, y + int(s * 0.12), cx, y], fill=col, width=5)
    dr.line([cx, y, x + s, y + int(s * 0.12)], fill=col, width=5)
    dr.line([x, y + int(s * 0.12), x + int(s * 0.08), y + int(s * 0.62)], fill=col, width=5)
    dr.line([x + s, y + int(s * 0.12), x + s - int(s * 0.08), y + int(s * 0.62)], fill=col, width=5)
    dr.line([x + int(s * 0.08), y + int(s * 0.62), cx, y + s], fill=col, width=5)
    dr.line([x + s - int(s * 0.08), y + int(s * 0.62), cx, y + s], fill=col, width=5)
    dr.line([cx - int(s * 0.14), y + int(s * 0.42), cx - int(s * 0.02), y + int(s * 0.56)], fill=col, width=5)
    dr.line([cx - int(s * 0.02), y + int(s * 0.56), cx + int(s * 0.2), y + int(s * 0.28)], fill=col, width=5)


# =========================================================================
# FRONT — top tagline + eyebrow
# =========================================================================
seg_centered(d, FRONT_CX, 150,
             [("MASTER CODE NAVIGATION.  ", GOLD), ("INSPECT WITH CONFIDENCE.", OFFWHITE)],
             font("Oswald.ttf", 34), ls=1)
f_ban = font("Oswald.ttf", 50)
bw = sum(tw(d, ch, f_ban) + 16 for ch in "WELDPASS") - 16
centered(d, FRONT_CX, 224, "WELDPASS", f_ban, ACCENT, ls=16)
d.line([FRONT_CX - bw // 2 - 150, 250, FRONT_CX - bw // 2 - 60, 250], fill=ACCENT, width=4)
d.line([FRONT_CX + bw // 2 + 60, 250, FRONT_CX + bw // 2 + 150, 250], fill=ACCENT, width=4)

# =========================================================================
# FRONT — title: CWI (white) / PART C EXAM (gold) / STUDY GUIDE 2026 (white+blue)
# =========================================================================
f_cwi = fit_font(d, "Anton-Regular.ttf", "CWI", INNER, start=430)[0]
f_pce, s_pce = fit_font(d, "Anton-Regular.ttf", "PART C EXAM", INNER, start=250)
f_sg, s_sg = fit_font(d, "Anton-Regular.ttf", "STUDY GUIDE 2026", INNER, start=230)

y = 300
d.text((FRONT_CX - tw(d, "CWI", f_cwi) // 2, y), "CWI", font=f_cwi, fill=OFFWHITE)
# compass rose to the upper-right of CWI
compass_rose(d, FRONT_CX + tw(d, "CWI", f_cwi) // 2 + 250, y + 170, 168, OFFWHITE, ACCENT, ACCENT)
y += int(f_cwi.size * 1.0) + 6
centered(d, FRONT_CX, y, "PART C EXAM", f_pce, GOLD)
y += int(s_pce * 1.05) + 4
seg_centered(d, FRONT_CX, y, [("STUDY GUIDE ", OFFWHITE), ("2026", ACCENT)], f_sg)

# code line + chip
ry = y + int(s_sg * 1.05) + 24
centered(d, FRONT_CX, ry, "AWS D1.1  +  API 1104", font("Oswald.ttf", 60), GOLD, ls=5)
chip_f = font("Oswald.ttf", 46)
ctxt = "CODE NAVIGATION"
cwid = sum(tw(d, ch, chip_f) + 22 for ch in ctxt) - 22
cy = ry + 96
pad = 34
d.rounded_rectangle([FRONT_CX - cwid // 2 - pad, cy - 10, FRONT_CX + cwid // 2 + pad, cy + 70],
                    radius=10, outline=ACCENT, width=4)
centered(d, FRONT_CX, cy + 8, ctxt, chip_f, OFFWHITE, ls=22)

# =========================================================================
# FRONT — three feature marks (find / apply / inspect)
# Only when there is NO photo hero — over a photo they'd clutter the arc.
# =========================================================================
if not HAS_PHOTO:
    fy = cy + 300
    feats = [("FIND IT FAST", "Navigate the code", ic_star),
             ("APPLY IT RIGHT", "Clause + table lookups", ic_doc),
             ("PASS WITH CONFIDENCE", "Both D1.1 & API 1104", ic_shield)]
    colw = INNER // 3
    fx0 = FRONT_CX - INNER // 2
    for i, (t, sub, icon) in enumerate(feats):
        ccx = fx0 + colw * i + colw // 2
        if icon is ic_star:
            icon(d, ccx, fy + 40, 52, ACCENT)
        else:
            icon(d, ccx - 33, fy, 70, ACCENT)
        centered(d, ccx, fy + 110, t, font("Oswald.ttf", 33), OFFWHITE, ls=1)
        centered(d, ccx, fy + 152, sub, font("Oswald.ttf", 27), MUTED)

# =========================================================================
# FRONT — bottom strip: value prop + author
# =========================================================================
centered(d, FRONT_CX, 2318, "600 PRACTICE ITEMS   ·   2 SIMULATED EXAMS   ·   BOTH CODES",
         font("Oswald.ttf", 39), ACCENT, ls=1)
ay = 2436
centered(d, FRONT_CX, ay, "COLE BRANDT", font("Oswald.ttf", 82), OFFWHITE, ls=14)
aw = sum(tw(d, ch, font("Oswald.ttf", 82)) + 14 for ch in "COLE BRANDT") - 14
d.line([FRONT_CX - aw // 2 - 70, ay + 44, FRONT_CX - aw // 2 - 10, ay + 44], fill=GOLD, width=4)
d.line([FRONT_CX + aw // 2 + 10, ay + 44, FRONT_CX + aw // 2 + 70, ay + 44], fill=GOLD, width=4)

# =========================================================================
# SPINE
# =========================================================================
stxt = "WELDPASS  ·  CWI PART C EXAM STUDY GUIDE 2026  ·  CODE NAVIGATION  ·  COLE BRANDT"
f_spine = font("Oswald.ttf", 38)
tmp = Image.new("RGBA", (2200, 80), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine)
tmp = tmp.crop(tb).rotate(90, expand=True)
SPINE_CLR = round(0.0625 * DPI)
if tmp.width <= SPINE_PX - 2 * SPINE_CLR and SPINE_PX >= 50:
    sx = SPINE_L + (SPINE_PX - tmp.width) // 2
    draw_layer.alpha_composite(tmp, (sx, (H - tmp.height) // 2))

# =========================================================================
# BACK — typographic layout (barcode corner kept clear)
# =========================================================================
bx, maxw = BACK_L, BACK_R - BACK_L
_f_eye = font("Oswald.ttf", 40)
_xe = bx
for _ch in "WELDPASS":
    d.text((_xe, 150), _ch, font=_f_eye, fill=ACCENT)
    _xe += tw(d, _ch, _f_eye) + 12
d.line([bx, 224, BACK_R, 224], fill=(74, 88, 104), width=2)


def check(dr, x, y, s=34):
    dr.ellipse([x, y, x + s, y + s], outline=ACCENT, width=4)
    dr.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=ACCENT, width=5)
    dr.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=ACCENT, width=5)


ty = 336
for ln, col in [("PASS CWI PART C", ACCENT), ("WITHOUT MEMORIZING.", OFFWHITE)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 66), fill=col)
    ty += 84
ty += 24
d.line([bx, ty, bx + 250, ty], fill=ACCENT, width=6)
ty += 92

intro = ("Part C is open-book — you're handed a welding code and a clock, and scored on "
         "how fast you find the right clause and apply it. This guide teaches the "
         "find-the-clause method, answers the one question no other guide does — D1.1 "
         "or API 1104? — then gives you a complete, self-contained track for either.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 39), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 39), fill=OFFWHITE)
    ty += 55
ty += 110

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 92
inside = [
    ("600 Practice Items", "Find-the-clause drills with worked answer paths"),
    ("The \"Which Code?\" Decision", "An honest D1.1-vs-API-1104 guide — pick right"),
    ("Two Self-Contained Tracks", "AWS D1.1 (structural) and API 1104 (pipeline)"),
    ("2 Simulated Part C Exams", "One per code, timed, fully worked"),
    ("WeldPass Practice Clause Set", "Rehearse the lookup before you own the code"),
    ("65 Rapid-Fire Flashcards", "Fast where-does-X-live recall for exam night"),
]
f_it = font("Oswald.ttf", 41)
f_id = font("Oswald.ttf", 32)
for title, desc in inside:
    check(d, bx, ty + 4)
    d.text((bx + 62, ty), title, font=f_it, fill=OFFWHITE)
    ty += 50
    d.text((bx + 62, ty), desc, font=f_id, fill=MUTED)
    ty += 118

ty += 60
quote = ("For welders, fabricators, and QC techs sitting the AWS Certified Welding "
         "Inspector Part C — and anyone who'd rather navigate the code fast than "
         "memorize it.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 36), maxw - 60)
qh = len(ql) * 50
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=ACCENT)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 36), fill=ACCENT)
    qy += 50

# Footer: series wordmark + AWS/API non-affiliation disclaimer; barcode corner clear
FOOT = 2250
d.line([bx, FOOT, BACK_R, FOOT], fill=(70, 80, 92), width=2)
d.text((bx, FOOT + 30), "THE WELDPASS CWI STUDY SERIES    ·    BOOK 3",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("An independent study aid — not affiliated with, endorsed by, or sponsored by the "
        "American Welding Society (AWS) or the American Petroleum Institute (API). Reproduces "
        "no code or standard text; teaches by clause and table location only. Always consult "
        "the current official code and AWS for exam requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# =========================================================================
# Composite + save
# =========================================================================
OUT.mkdir(exist_ok=True)
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "CWI-PartC-CodeNav-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CWI-PartC-CodeNav-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CWI-PartC-CodeNav-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
