"""
Compose the PressurePass Book 3 (API 653 — Aboveground Storage Tank Inspector
Exam Study Guide) paperback wrap + eBook front cover.

Design: navy + metallic-gold split-panel (rebuilt at 300 DPI from the approved
mockup). A deep-navy design zone (left) meets a real, text-free, high-resolution
dusk tank-farm photo (right, cover/front-art.png) across a sweeping gold divider
curve. ALL text + iconography are composited live in code — no AI-baked lettering,
no external design tool — which avoids the DPI / dead-zone / baked-text problems
that got prior book covers rejected by KDP.

Output: output/API653-Inspector-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/API653-Inspector-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior before upload.
"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"

# ---- palette (deep navy + metallic gold — Book 3 premium redesign from the
#      approved mockup; the spine + back reuse these via the legacy names) ----
NAVY_DEEP = (10, 16, 30)       # near-black navy (wrap edges, spine, back, footer)
NAVY_MID = (24, 37, 62)        # lifted navy (gradient middle, design panel)
GOLD = (214, 170, 90)          # metallic gold (primary accent)
GOLD_BRIGHT = (243, 208, 130)  # gold highlight (ribbon core / title)
GOLD_DEEP = (168, 126, 58)     # gold shadow (ribbon edge / dividers)
OFFWHITE = (245, 247, 250)
MUTED = (150, 162, 182)        # cool grey-blue (secondary text)
# legacy aliases so the SPINE + BACK sections keep working unchanged
CHAR, STEEL, ACCENT = NAVY_DEEP, NAVY_MID, GOLD

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 512                       # PUBLISH build (tags stripped), locked 2026-07-16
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


def visual_bbox(d, s, f):
    """Actual rendered glyph bbox (l, t, r, b) relative to a text() call at
    (0, 0). Display fonts like Anton carry a lot of built-in internal leading
    above/below the glyphs, so nominal font.size overstates the visible line
    height — using the real bbox for line-spacing is what keeps stacked lines
    from either overlapping or floating apart."""
    return d.textbbox((0, 0), s, font=f)


def check(dr, x, y, s=34):
    dr.ellipse([x, y, x + s, y + s], outline=ACCENT, width=4)
    dr.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=ACCENT, width=5)
    dr.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=ACCENT, width=5)


# =========================================================================
# Wrap background: deep-navy vertical gradient across the ENTIRE wrap (spine +
# back + the front design zone), with a faint gold glow behind the front title.
# =========================================================================
yy = np.linspace(0, 1, H)[:, None]
gw = np.clip(1 - np.abs(yy - 0.30) / 0.72, 0, 1) ** 1.25
base = np.zeros((H, W, 3), dtype=np.float64)
for c in range(3):
    base[:, :, c] = NAVY_DEEP[c] + (NAVY_MID[c] - NAVY_DEEP[c]) * gw
bg = base.copy()

Xg, Yg = np.meshgrid(np.arange(W), np.arange(H))
r = np.sqrt(((Xg - (SPINE_R + 520)) / 1.2) ** 2 + (Yg - 640) ** 2)
glow = np.clip(1 - r / 1250, 0, 1) ** 2.4
for c in range(3):
    bg[:, :, c] += (GOLD[c] - bg[:, :, c]) * glow * 0.10       # subtle warm lift behind title

bg[:, SPINE_L:SPINE_R, :] *= 0.80                             # deepen spine for text contrast
img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

# =========================================================================
# FRONT split-panel: navy design zone (left) + dusk tank photo (right), split
# by a sweeping gold divider curve. xdiv_local[y] is the panel-local x of the
# seam per row; it drives BOTH the photo reveal-mask and the gold ribbon.
# =========================================================================
FRONT_ART = ROOT / "cover" / "front-art.png"
HAS_PHOTO = FRONT_ART.exists()
X0 = SPINE_R                      # front-panel left edge (absolute)
LM = 118                         # front-panel local left margin

knots_t = np.array([0.00, 0.20, 0.44, 0.66, 0.86, 1.00])
knots_x = np.array([0.575, 0.610, 0.500, 0.360, 0.300, 0.300])
trow = np.arange(H) / H
xf = np.interp(trow, knots_t, knots_x)
_kw = 240                                                      # box-blur window → round the knot kinks
xf = np.convolve(np.pad(xf, (_kw, _kw), mode="edge"), np.ones(_kw) / _kw, mode="same")[_kw:-_kw]
xdiv_local = xf * PANEL_PX                                     # per-row seam x (panel-local px)

if HAS_PHOTO:
    ph = Image.open(FRONT_ART).convert("RGB")
    sc = max(PANEL_PX / ph.width, H / ph.height)
    ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.LANCZOS)
    lft = (ph.width - PANEL_PX) // 2
    tpc = int((ph.height - H) * 0.32)                          # keep tanks + dusk sky
    ph = ph.crop((lft, tpc, lft + PANEL_PX, tpc + H))
    ph = ImageEnhance.Color(ph).enhance(1.02)
    ph = ImageEnhance.Contrast(ph).enhance(1.06)
    ph = ImageEnhance.Brightness(ph).enhance(1.03)             # lift the shadowed tanks out of mud
    _a = np.asarray(ph).astype(np.float32)
    _a[:, :, 2] = np.clip(_a[:, :, 2] * 1.02 + 3, 0, 255)      # a touch more blue → tie to the navy
    ph = Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8), "RGB")
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=85, threshold=2))
    _XX = np.arange(PANEL_PX)[None, :]
    photo_m = (_XX >= xdiv_local[:, None]).astype(np.uint8) * 255
    maskL = Image.fromarray(photo_m.astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(1.2))
    img.paste(ph, (X0, 0), maskL)

# ---- gold divider ribbon along the seam (metallic sheen across its width) ----
_XXf = np.arange(PANEL_PX)[None, :].astype(np.float32)
_dif = _XXf - xdiv_local[:, None]
_absd = np.abs(_dif)
HALF, CORE = 15.0, 4.0
band_a = np.where(_absd <= CORE, 1.0, np.clip(1 - (_absd - CORE) / (HALF - CORE), 0, 1))
sheen = np.clip((_dif + HALF) / (2 * HALF), 0, 1)             # 0 (left edge) → 1 (right edge)
gold_rgb = np.zeros((H, PANEL_PX, 3), np.float32)
for c in range(3):
    gold_rgb[:, :, c] = GOLD_DEEP[c] * (1 - sheen) + GOLD_BRIGHT[c] * sheen
gold_rgba = np.dstack([gold_rgb, band_a * 255]).astype(np.uint8)
img.alpha_composite(Image.fromarray(gold_rgba, "RGBA"), (X0, 0))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)


# ---- local-origin text helpers (the front design zone is left-aligned) ------
def left_text(dr, x, y, s, f, fill, ls=0):
    if ls:
        for ch in s:
            dr.text((x, y), ch, font=f, fill=fill)
            x += tw(dr, ch, f) + ls
    else:
        dr.text((x, y), s, font=f, fill=fill)


def left_top(dr, x, y_top, s, f, fill, ls=0):
    b = visual_bbox(dr, s, f)
    left_text(dr, x, y_top - b[1], s, f, fill, ls=ls)
    return y_top + (b[3] - b[1])


def _circle(dr, cx, cy, r, col, w=4):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)


# ---- feature-bullet line icons (drawn inside a gold ring) -------------------
def ic_check(dr, cx, cy, r, col):
    w = max(4, int(r / 8))
    dr.line([(cx - r * 0.42, cy + r * 0.04), (cx - r * 0.06, cy + r * 0.40)], fill=col, width=w)
    dr.line([(cx - r * 0.06, cy + r * 0.40), (cx + r * 0.50, cy - r * 0.38)], fill=col, width=w)


def ic_book(dr, cx, cy, r, col):
    w = max(3, int(r / 11))
    dr.line([(cx, cy - r * 0.50), (cx, cy + r * 0.46)], fill=col, width=w)
    for sg in (-1, 1):
        dr.line([(cx, cy - r * 0.50), (cx + sg * r * 0.60, cy - r * 0.32)], fill=col, width=w)
        dr.line([(cx + sg * r * 0.60, cy - r * 0.32), (cx + sg * r * 0.60, cy + r * 0.50)], fill=col, width=w)
        dr.line([(cx + sg * r * 0.60, cy + r * 0.50), (cx, cy + r * 0.46)], fill=col, width=w)


def ic_calc(dr, cx, cy, r, col):
    w = max(3, int(r / 12))
    dr.rounded_rectangle([cx - r * 0.5, cy - r * 0.62, cx + r * 0.5, cy + r * 0.62],
                         radius=r * 0.14, outline=col, width=w)
    dr.rectangle([cx - r * 0.32, cy - r * 0.46, cx + r * 0.32, cy - r * 0.22], outline=col, width=max(2, w - 1))
    for gy in (0.06, 0.30, 0.52):
        for gx in (-0.30, 0.0, 0.30):
            dr.ellipse([cx + gx * r - 3, cy + gy * r - 3, cx + gx * r + 3, cy + gy * r + 3], fill=col)


def ic_clip(dr, cx, cy, r, col):
    w = max(3, int(r / 12))
    dr.rounded_rectangle([cx - r * 0.45, cy - r * 0.48, cx + r * 0.45, cy + r * 0.62],
                         radius=r * 0.12, outline=col, width=w)
    dr.rounded_rectangle([cx - r * 0.20, cy - r * 0.64, cx + r * 0.20, cy - r * 0.42],
                         radius=r * 0.06, outline=col, width=w)
    dr.line([(cx - r * 0.22, cy + r * 0.02), (cx - r * 0.02, cy + r * 0.22)], fill=col, width=w)
    dr.line([(cx - r * 0.02, cy + r * 0.22), (cx + r * 0.30, cy - r * 0.22)], fill=col, width=w)


# ---- small trust-strip icons -----------------------------------------------
def ic_shield(dr, cx, cy, r, col):
    w = max(2, int(r / 10))
    pts = [(cx, cy - r * 0.72), (cx + r * 0.6, cy - r * 0.4), (cx + r * 0.6, cy + r * 0.2),
           (cx, cy + r * 0.78), (cx - r * 0.6, cy + r * 0.2), (cx - r * 0.6, cy - r * 0.4)]
    dr.polygon(pts, outline=col, width=w)
    dr.line([(cx - r * 0.28, cy + r * 0.02), (cx - r * 0.06, cy + r * 0.24)], fill=col, width=w)
    dr.line([(cx - r * 0.06, cy + r * 0.24), (cx + r * 0.34, cy - r * 0.24)], fill=col, width=w)


def ic_target(dr, cx, cy, r, col):
    w = max(2, int(r / 12))
    _circle(dr, cx, cy, r * 0.72, col, w)
    _circle(dr, cx, cy, r * 0.38, col, w)
    dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=col)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        dr.line([(cx + dx * r * 0.9, cy + dy * r * 0.9), (cx + dx * r * 0.6, cy + dy * r * 0.6)], fill=col, width=w)


def ic_chart(dr, cx, cy, r, col):
    w = max(3, int(r / 8))
    base = cy + r * 0.6
    for i, h in enumerate((0.5, 0.85, 1.2)):
        x = cx - r * 0.55 + i * r * 0.55
        dr.line([(x, base), (x, base - r * h)], fill=col, width=w)
    aw = max(2, w - 1)
    dr.line([(cx - r * 0.5, cy + r * 0.12), (cx + r * 0.6, cy - r * 0.5)], fill=col, width=aw)
    dr.line([(cx + r * 0.6, cy - r * 0.5), (cx + r * 0.28, cy - r * 0.5)], fill=col, width=aw)
    dr.line([(cx + r * 0.6, cy - r * 0.5), (cx + r * 0.6, cy - r * 0.18)], fill=col, width=aw)


def ic_gear(dr, cx, cy, r, col):
    w = max(2, int(r / 12))
    _circle(dr, cx, cy, r * 0.42, col, w)
    for k in range(8):
        a = math.radians(k * 45)
        dr.line([(cx + math.cos(a) * r * 0.5, cy + math.sin(a) * r * 0.5),
                 (cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82)], fill=col, width=max(3, w + 1))
    dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=col)


# ---- laurel + shield + oil-drop emblem -------------------------------------
def shield_drop(dr, cx, cy, R, col):
    w = max(4, int(R / 24))
    outer = [(cx, cy - R * 0.98), (cx + R * 0.80, cy - R * 0.55), (cx + R * 0.80, cy + R * 0.22),
             (cx, cy + R * 1.02), (cx - R * 0.80, cy + R * 0.22), (cx - R * 0.80, cy - R * 0.55)]
    dr.polygon(outer, outline=col, width=w)
    inner = [(cx, cy - R * 0.80), (cx + R * 0.62, cy - R * 0.45), (cx + R * 0.62, cy + R * 0.15),
             (cx, cy + R * 0.83), (cx - R * 0.62, cy + R * 0.15), (cx - R * 0.62, cy - R * 0.45)]
    dr.polygon(inner, outline=col, width=max(2, w - 2))
    dr_ = R * 0.42
    dcx, dcy = cx, cy - R * 0.04
    dr.ellipse([dcx - dr_ * 0.62, dcy - dr_ * 0.08, dcx + dr_ * 0.62, dcy + dr_ * 0.92], fill=col)
    dr.polygon([(dcx, dcy - dr_ * 0.98), (dcx - dr_ * 0.62, dcy + dr_ * 0.24),
                (dcx + dr_ * 0.62, dcy + dr_ * 0.24)], fill=col)


def laurel(cx, cy, R, col):
    Ll, Wl = int(R * 0.26), int(R * 0.095)                     # slimmer, more leaf-like
    leaf = Image.new("RGBA", (Ll * 2, Ll * 2), (0, 0, 0, 0))
    ImageDraw.Draw(leaf).ellipse([Ll - Wl, Ll - Ll, Ll + Wl, Ll + int(Ll * 0.18)], fill=col)
    for sg in (-1, 1):
        for a in np.linspace(30, 152, 8):
            th = math.radians(a)
            px = cx - sg * R * math.sin(th) * 1.00
            py = cy + R * 0.60 - R * math.cos(th) * 0.96
            rot = leaf.rotate(sg * (a - 6), expand=True, resample=Image.BICUBIC)
            draw_layer.alpha_composite(rot, (int(px - rot.width / 2), int(py - rot.height / 2)))


# =========================================================================
# FRONT — navy design zone content (all left-aligned in the panel)
# =========================================================================
# top ornament: short gold rule + down-chevron over the title
_oc = X0 + LM + 250
d.line([(_oc - 150, 78), (_oc - 26, 78)], fill=GOLD, width=3)
d.line([(_oc + 26, 78), (_oc + 150, 78)], fill=GOLD, width=3)
d.line([(_oc - 18, 70), (_oc, 92)], fill=GOLD, width=3)
d.line([(_oc, 92), (_oc + 18, 70)], fill=GOLD, width=3)

# title — API 653 (white) / EXAM PREP (gold), heavy tracked Montserrat
f_t, _ = fit_font(d, "Montserrat-Bold.ttf", "EXAM PREP", 900, start=250, floor=150)
y = 138
y = left_top(d, X0 + LM, y, "API 653", f_t, OFFWHITE, ls=2)
y += 12
y = left_top(d, X0 + LM, y, "EXAM PREP", f_t, GOLD, ls=2)
y += 52

# subtitle (two lines, off-white)
f_s = font("Montserrat-SemiBold.ttf", 50)
y = left_top(d, X0 + LM, y, "STORAGE TANK INSPECTOR", f_s, OFFWHITE, ls=2)
y += 12
y = left_top(d, X0 + LM, y, "CERTIFICATION", f_s, OFFWHITE, ls=2)
y += 46

# edition badge (gold rounded outline)
etxt = "2026 – 2027 EDITION"
f_e = font("Montserrat-SemiBold.ttf", 34)
ew = sum(tw(d, ch, f_e) + 6 for ch in etxt) - 6
padx, pady = 28, 20
bx0, by0 = X0 + LM, y
bx1, by1 = bx0 + ew + padx * 2, by0 + 34 + pady * 2
d.rounded_rectangle([bx0, by0, bx1, by1], radius=10, outline=GOLD, width=3)
left_text(d, bx0 + padx, by0 + pady, etxt, f_e, GOLD, ls=6)
y = by1 + 66

# feature bullets — gold ring + icon, two-line label, hairline divider
_ICONS = {"check": ic_check, "book": ic_book, "calc": ic_calc, "clip": ic_clip}
feats = [("check", ["685 PRACTICE", "QUESTIONS"]),
         ("book", ["60 FLASHCARDS"]),
         ("calc", ["CALCULATION", "WORKSHOP"]),
         ("clip", ["2 SIMULATED", "EXAMS"])]
f_f = font("Montserrat-Bold.ttf", 44)
rowh, cr = 168, 48
for kind, lines in feats:
    ccy = y + cr
    _circle(d, X0 + LM + cr, ccy, cr, GOLD, 4)
    _ICONS[kind](d, X0 + LM + cr, ccy, cr * 0.78, GOLD)
    txx = X0 + LM + cr * 2 + 40
    if len(lines) == 2:
        left_text(d, txx, y + 4, lines[0], f_f, OFFWHITE, ls=1)
        left_text(d, txx, y + 4 + 56, lines[1], f_f, OFFWHITE, ls=1)
    else:
        left_text(d, txx, y + cr - 30, lines[0], f_f, OFFWHITE, ls=1)
    d.line([(txx, y + rowh - 32), (X0 + 1000, y + rowh - 32)], fill=GOLD_DEEP, width=2)
    y += rowh

# emblem — laurel wreath + shield + oil drop, lower-left navy zone
_ecx, _ecy, _eR = X0 + LM + 150, 1910, 150
laurel(_ecx, _ecy, _eR * 1.18, GOLD)
shield_drop(d, _ecx, _ecy, _eR, GOLD)

# tagline over the photo (right, above the footer), gold underline
f_tag = font("Montserrat-Bold.ttf", 46)
tag = ["MASTER THE API 653", "STANDARD WITH CONFIDENCE"]
_trx = W - 72
for i, ln in enumerate(tag):
    left_text(d, _trx - tw(d, ln, f_tag), 2052 + i * 62, ln, f_tag, OFFWHITE)
_uw = tw(d, tag[1], f_tag)
d.line([(_trx - _uw, 2052 + 2 * 62 + 6), (_trx, 2052 + 2 * 62 + 6)], fill=GOLD, width=4)

# =========================================================================
# FRONT footer — navy strip: 4 trust badges + author, gold hairlines
# =========================================================================
FT0 = 2360
d.rectangle([X0, FT0, W, H], fill=(*NAVY_DEEP, 255))
d.line([(X0, FT0), (W, FT0)], fill=GOLD, width=3)

_TIC = {"shield": ic_shield, "target": ic_target, "chart": ic_chart, "gear": ic_gear}
trust = [("shield", ["100% EXAM", "FOCUSED"]),
         ("target", ["INSPECT SMART", "INSPECT SAFE"]),
         ("chart", ["PRACTICE MORE", "SCORE HIGHER"]),
         ("gear", ["REAL-WORLD", "APPLICATIONS"])]
colw = PANEL_PX / 4
f_tb = font("Montserrat-SemiBold.ttf", 25)
_tcy = FT0 + 96
for i, (kind, lines) in enumerate(trust):
    cxi = X0 + colw * i + colw / 2
    _TIC[kind](d, cxi - 96, _tcy, 30, GOLD)
    left_text(d, cxi - 52, _tcy - 30, lines[0], f_tb, OFFWHITE)
    left_text(d, cxi - 52, _tcy + 4, lines[1], f_tb, MUTED)
for i in range(1, 4):
    xdv = X0 + colw * i
    d.line([(xdv, FT0 + 40), (xdv, _tcy + 44)], fill=GOLD_DEEP, width=2)

# separator + author bar
d.line([(X0 + 130, FT0 + 232), (W - 130, FT0 + 232)], fill=GOLD_DEEP, width=2)
ay = FT0 + 270
f_au = font("Montserrat-SemiBold.ttf", 58)
centered(d, FRONT_CX, ay, "COLE BRANDT", f_au, OFFWHITE, ls=14)
aw = sum(tw(d, ch, f_au) + 14 for ch in "COLE BRANDT") - 14
d.line([FRONT_CX - aw // 2 - 66, ay + 34, FRONT_CX - aw // 2 - 14, ay + 34], fill=GOLD, width=4)
d.line([FRONT_CX + aw // 2 + 14, ay + 34, FRONT_CX + aw // 2 + 66, ay + 34], fill=GOLD, width=4)

# =========================================================================
# SPINE — sized to fit with generous clearance from both folds (the #1 KDP
# rejection cause on prior books was spine text too close to the folds).
# =========================================================================
stxt = "API 653 STORAGE TANK INSPECTOR  ·  COLE BRANDT"
f_spine = font("Oswald.ttf", 50)
tmp = Image.new("RGBA", (2600, 100), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine)
tmp = tmp.crop(tb).rotate(90, expand=True)
SPINE_CLR = round(0.10 * DPI)          # generous fold clearance (0.10in each side)
if tmp.width <= SPINE_PX - 2 * SPINE_CLR and SPINE_PX >= 50:
    sx = SPINE_L + (SPINE_PX - tmp.width) // 2
    draw_layer.alpha_composite(tmp, (sx, (H - tmp.height) // 2))
else:
    # fallback: shrink until it clears both folds, so a short-page-count run
    # never ships with spine text crowding the folds.
    fsize = 50
    while fsize > 20:
        fsize -= 2
        f_spine = font("Oswald.ttf", fsize)
        tmp = Image.new("RGBA", (2600, 100), (0, 0, 0, 0))
        td = ImageDraw.Draw(tmp)
        td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
        tb = td.textbbox((0, 0), stxt, font=f_spine)
        tmp2 = tmp.crop(tb).rotate(90, expand=True)
        if tmp2.width <= SPINE_PX - 2 * SPINE_CLR:
            sx = SPINE_L + (SPINE_PX - tmp2.width) // 2
            draw_layer.alpha_composite(tmp2, (sx, (H - tmp2.height) // 2))
            break

# =========================================================================
# BACK — typographic layout (barcode corner kept clear)
# =========================================================================
bx, maxw = BACK_L, BACK_R - BACK_L
_f_eye = font("Oswald.ttf", 40)
_xe = bx
for _ch in "PRESSUREPASS":
    d.text((_xe, 150), _ch, font=_f_eye, fill=ACCENT)
    _xe += tw(d, _ch, _f_eye) + 10
d.line([bx, 224, BACK_R, 224], fill=(96, 88, 80), width=2)

ty = 336
for ln, col in [("MOST CANDIDATES DON'T FAIL ON THEORY.", ACCENT), ("THEY FAIL ON THE CLOCK.", OFFWHITE)]:
    f_h = fit_font(d, "Oswald.ttf", ln, maxw, start=66, floor=38)[0]
    d.text((bx, ty), ln, font=f_h, fill=col)
    ty += f_h.size + 18
ty += 24
d.line([bx, ty, bx + 250, ty], fill=ACCENT, width=6)
ty += 92

intro = ("The API 653 exam is structured as a timed, 7.5-hour test: 110 closed-book "
         "questions, then 60 open-book questions against reference standards handed "
         "to you on-screen — no tabbed hard copies. The open-book half is a lookup "
         "race against the clock, and every calculation has to land right the first "
         "time. This guide drills exactly those two skills: navigate the reference "
         "stack fast, and calculate correctly under pressure.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 39), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 39), fill=OFFWHITE)
    ty += 55
ty += 110

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 92
inside = [
    ("685 Practice Questions + 60 Flashcards", "745 practice items — full coverage across every API 653 domain"),
    ("10 Damage Mechanisms", "Tank corrosion, cracking & brittle fracture — deep-dive coverage"),
    ("9-Station Calculation Workshop", "t-min, max fill height, settlement — worked step by step"),
    ("Navigation Maps — All 10 Reference Docs", "API 653, 650, RP 571/575/576/577/651/652, ASME V/IX"),
    ("2 Simulated Exams", "110-Q closed-book + 60-Q open-book, fully worked"),
    ("Formula Card + Glossary", "Exam-day quick reference, tab-ready"),
]
f_it = font("Oswald.ttf", 39)
f_id = font("Oswald.ttf", 31)
for title, desc in inside:
    check(d, bx, ty + 4)
    for ln in wrap_lines(d, title, f_it, maxw - 62):
        d.text((bx + 62, ty), ln, font=f_it, fill=OFFWHITE)
        ty += 48
    for ln in wrap_lines(d, desc, f_id, maxw - 62):
        d.text((bx + 62, ty), ln, font=f_id, fill=MUTED)
        ty += 40
    ty += 30

ty += 40
quote = ("For plant inspectors, NDE technicians, and engineers preparing for the "
         "API 653 Aboveground Storage Tank Inspector exam — anyone who'd rather "
         "navigate the reference set with confidence than memorize it cold.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 36), maxw - 60)
qh = len(ql) * 50
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=ACCENT)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 36), fill=ACCENT)
    qy += 50

# Footer: series wordmark + API/ASME non-affiliation disclaimer; barcode corner clear
FOOT = 2250
d.line([bx, FOOT, BACK_R, FOOT], fill=(90, 82, 74), width=2)
d.text((bx, FOOT + 30), "PRESSUREPASS  ·  BOOK 3 OF 3",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("An independent study aid — not affiliated with, endorsed by, or sponsored by "
        "the American Petroleum Institute (API) or ASME. Reproduces no code or standard "
        "text; teaches by section and clause location only. Always consult the current "
        "official API 653 code and API 650 for exam requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# =========================================================================
# Composite + save
# =========================================================================
OUT.mkdir(exist_ok=True)
# soft drop-shadow behind ALL text so it reads on the bare image without any dark band
_alpha = draw_layer.split()[3]
_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
_shadow.paste(Image.new("RGBA", (W, H), (6, 5, 4, 255)), (0, 5), _alpha)
_shadow = _shadow.filter(ImageFilter.GaussianBlur(8))
_shadow.putalpha(_shadow.split()[3].point(lambda a: int(a * 0.85)))
final = Image.alpha_composite(img, _shadow)
final = Image.alpha_composite(final, draw_layer).convert("RGB")
final.save(OUT / "API653-Inspector-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "API653-Inspector-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "API653-Inspector-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
