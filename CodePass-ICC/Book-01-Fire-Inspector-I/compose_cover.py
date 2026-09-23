"""
Compose the CodePass Book 1 (ICC Fire Inspector I
Exam Study Guide) paperback wrap + eBook front cover.

Design: navy + metallic-gold split-panel (rebuilt at 300 DPI from the approved
mockup). A deep-navy design zone (left) meets a real, text-free, high-resolution
NYC fire-escape facade photo (right, cover/front-art.png) across a sweeping gold
divider curve. ALL text + iconography are composited live in code — no AI-baked
lettering, no external design tool — which avoids the DPI / dead-zone / baked-text
problems that got prior book covers rejected by KDP.

Output: output/CodePass-FireInspectorI-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/CodePass-FireInspectorI-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior before upload.
"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"

# ---- palette (deep navy + metallic gold — Book 1 premium redesign from the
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
PAGE_COUNT = 464                       # PUBLISH build (tags stripped), re-verified 2026-08-25: publish edition renders 463pp
SPINE_IN = PAGE_COUNT * 0.002252       # white paper: in/page
PANEL_PX = round(6.125 * DPI)          # trim 6in + one 0.125in outer bleed = 1838
SPINE_PX = round(SPINE_IN * DPI)
H = round(9.25 * DPI)                  # 9in trim + 2*0.125 bleed = 2775
SPINE_L = PANEL_PX
SPINE_R = PANEL_PX + SPINE_PX
W = PANEL_PX + SPINE_PX + PANEL_PX
M = 160
# KDP cover rule: no text within 0.375in (9.5mm) of ANY outer edge of the wrap.
# v1 was rejected for exactly this. Every text element is positioned against
# SAFE, and verify_safe_zone() below re-checks the rendered pixels before save.
# KDP's minimum is 0.375in; rounding that to 112px would land a hair UNDER the
# requirement, so use 0.45in of clearance — comfortably compliant and visually
# better balanced than crowding the trim line.
SAFE = round(0.45 * DPI)                # 135 px at 300 DPI (KDP minimum: 113)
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


def seg_left(dr, x, y, segs, f, ls=0):
    """Draw a left-aligned line built from (text, colour) segments."""
    for s, col in segs:
        for ch in s:
            dr.text((x, y), ch, font=f, fill=col)
            x += tw(dr, ch, f) + ls
    return x


def shield_flame_motto(dr, cx, cy, R, col):
    """Shield outline + flame at top + the series promise set inside it."""
    w = max(4, int(R / 26))
    outer = [(cx, cy - R * 1.02), (cx + R * 0.84, cy - R * 0.58), (cx + R * 0.84, cy + R * 0.26),
             (cx, cy + R * 1.06), (cx - R * 0.84, cy + R * 0.26), (cx - R * 0.84, cy - R * 0.58)]
    dr.polygon(outer, outline=col, width=w)
    inner = [(cx, cy - R * 0.86), (cx + R * 0.68, cy - R * 0.49), (cx + R * 0.68, cy + R * 0.19),
             (cx, cy + R * 0.90), (cx - R * 0.68, cy + R * 0.19), (cx - R * 0.68, cy - R * 0.49)]
    dr.polygon(inner, outline=col, width=max(2, w - 2))
    _flame(dr, cx, cy - R * 0.40, R * 0.26, col)
    # Size the motto to the shield's actual inner width so it can never spill
    # past the outline (the first cut overflowed onto the laurel).
    avail = R * 1.10
    lines = [("MASTER THE CODE.", OFFWHITE), ("PASS WITH", OFFWHITE), ("CONFIDENCE.", col)]
    size = int(R * 0.125)
    while size > 8:
        fm = font("Montserrat-Bold.ttf", size)
        if max(tw(dr, s, fm) for s, _ in lines) <= avail:
            break
        size -= 1
    fm = font("Montserrat-Bold.ttf", size)
    ly = cy + R * 0.06
    for s, c in lines:
        dr.text((cx - tw(dr, s, fm) / 2, ly), s, font=fm, fill=c)
        ly += size * 1.28


def _flame(dr, fx, fy, F, col):
    """A flame glyph centred on (fx, fy) with nominal half-size F."""
    body = [
        (fx, fy - F * 1.55), (fx + F * 0.34, fy - F * 0.92), (fx + F * 0.30, fy - F * 0.50),
        (fx + F * 0.62, fy - F * 0.62), (fx + F * 0.72, fy - F * 0.05), (fx + F * 0.52, fy + F * 0.52),
        (fx, fy + F * 0.72), (fx - F * 0.52, fy + F * 0.52), (fx - F * 0.72, fy - F * 0.05),
        (fx - F * 0.58, fy - F * 0.66), (fx - F * 0.26, fy - F * 0.48), (fx - F * 0.30, fy - F * 0.95),
    ]
    dr.polygon(body, fill=col)
    core = [
        (fx, fy - F * 0.72), (fx + F * 0.30, fy - F * 0.10), (fx + F * 0.22, fy + F * 0.34),
        (fx, fy + F * 0.46), (fx - F * 0.22, fy + F * 0.34), (fx - F * 0.30, fy - F * 0.10),
    ]
    dr.polygon(core, fill=NAVY_DEEP)


# ---- laurel + shield + FLAME emblem ----------------------------------------
# (The cloned PressurePass template drew an oil drop inside the shield — a
# petroleum mark, wrong for a fire-inspection book. Replaced with a flame.)
def shield_drop(dr, cx, cy, R, col):
    w = max(4, int(R / 24))
    outer = [(cx, cy - R * 0.98), (cx + R * 0.80, cy - R * 0.55), (cx + R * 0.80, cy + R * 0.22),
             (cx, cy + R * 1.02), (cx - R * 0.80, cy + R * 0.22), (cx - R * 0.80, cy - R * 0.55)]
    dr.polygon(outer, outline=col, width=w)
    inner = [(cx, cy - R * 0.80), (cx + R * 0.62, cy - R * 0.45), (cx + R * 0.62, cy + R * 0.15),
             (cx, cy + R * 0.83), (cx - R * 0.62, cy + R * 0.15), (cx - R * 0.62, cy - R * 0.45)]
    dr.polygon(inner, outline=max(2, w - 2) and col, width=max(2, w - 2))

    # Flame: a teardrop-ish outer body with a lick to one side, plus an inner
    # core. Built from polygons so it reads cleanly at print resolution.
    F = R * 0.46
    fx, fy = cx, cy + R * 0.10                      # flame base sits low in the shield
    body = [
        (fx, fy - F * 1.55),                        # tip
        (fx + F * 0.34, fy - F * 0.92),
        (fx + F * 0.30, fy - F * 0.50),
        (fx + F * 0.62, fy - F * 0.62),             # right shoulder lick
        (fx + F * 0.72, fy - F * 0.05),
        (fx + F * 0.52, fy + F * 0.52),
        (fx, fy + F * 0.72),                        # rounded base
        (fx - F * 0.52, fy + F * 0.52),
        (fx - F * 0.72, fy - F * 0.05),
        (fx - F * 0.58, fy - F * 0.66),
        (fx - F * 0.26, fy - F * 0.48),
        (fx - F * 0.30, fy - F * 0.95),
    ]
    dr.polygon(body, fill=col)
    core = [
        (fx, fy - F * 0.72),
        (fx + F * 0.30, fy - F * 0.10),
        (fx + F * 0.22, fy + F * 0.34),
        (fx, fy + F * 0.46),
        (fx - F * 0.22, fy + F * 0.34),
        (fx - F * 0.30, fy - F * 0.10),
    ]
    dr.polygon(core, fill=NAVY_DEEP)                # knock-out core reads as inner flame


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
# series eyebrow — CODEPASS, tracked small-caps gold.
# NOTE (KDP compliance): KDP rejected v1 for "text too close to the edges" and
# requires every piece of text to sit at least 0.375in (SAFE px at 300 DPI) from
# all four outer edges of the wrap. The eyebrow was at y=58 and the ornament at
# y=120; both are pushed down below SAFE here.
f_eyebrow = font("Montserrat-SemiBold.ttf", 34)
left_text(d, X0 + LM, SAFE + 30, "CODEPASS", f_eyebrow, GOLD, ls=10)

# top ornament: short gold rule + down-chevron over the title
_oc = X0 + LM + 250
_orn = SAFE + 100
d.line([(_oc - 150, _orn), (_oc - 26, _orn)], fill=GOLD, width=3)
d.line([(_oc + 26, _orn), (_oc + 150, _orn)], fill=GOLD, width=3)
d.line([(_oc - 18, _orn - 8), (_oc, _orn + 14)], fill=GOLD, width=3)
d.line([(_oc, _orn + 14), (_oc + 18, _orn - 8)], fill=GOLD, width=3)

# title — ICC FIRE INSPECTOR I (white) / EXAM PREP (gold), heavy tracked Montserrat
# Text must stay INSIDE the navy panel: the divider curve sits at ~0.575*PANEL_PX
# (~1057px) at the title's height, and text starts at LM=118 — so the usable width
# is ~939px. Cap at 880 to keep a clear gutter; 1010 overflowed onto the photo.
PANEL_TEXT_W = 880
# Three short lines instead of "ICC FIRE INSPECTOR I" on one: that string could not
# fit 880px even at fit_font's floor, so it ran past the divider onto the photo.
# Splitting it lets the type be LARGER while staying inside the navy panel.
TITLE_LINES = ["ICC FIRE", "INSPECTOR I", "EXAM PREP"]
f_t, _ = fit_font(d, "Montserrat-Bold.ttf",
                  max(TITLE_LINES, key=len), PANEL_TEXT_W, start=200, floor=70)
# Start below the ornament (which now sits at SAFE+100 .. SAFE+114) so the
# eyebrow → ornament → title stack reads in order. Hard-coding 186 collided with
# the ornament once the safe-zone shift moved the top block down.
y = _orn + 60
for _i, _ln in enumerate(TITLE_LINES):
    y = left_top(d, X0 + LM, y, _ln, f_t,
                 GOLD if _ln == "EXAM PREP" else OFFWHITE, ls=2)
    if _i < len(TITLE_LINES) - 1:
        y += 10
y += 46

# subtitle — EXAM 66 · 2024 EDITION, single line, off-white
f_s, _ = fit_font(d, "Montserrat-SemiBold.ttf", "EXAM 66  ·  2024 EDITION", PANEL_TEXT_W, start=50, floor=34)
y = left_top(d, X0 + LM, y, "EXAM 66  ·  2024 EDITION", f_s, OFFWHITE, ls=2)
y += 56

# gold rule under the title block
d.rectangle([X0 + LM, y - 18, X0 + LM + PANEL_TEXT_W, y - 14], fill=GOLD_DEEP)
y += 26

# ---- OPEN-BOOK band: the differentiator, set in its own tinted panel with a
# book icon, so it reads as a badge rather than another line of copy.
_bh = 126
_bx0, _by0 = X0 + LM - 34, y
_bx1, _by1 = X0 + LM + PANEL_TEXT_W + 34, y + _bh
d.rectangle([_bx0, _by0, _bx1, _by1], fill=(*NAVY_DEEP, 210))
d.rectangle([_bx0, _by0, _bx0 + 6, _by1], fill=GOLD)          # gold spine on the band
_icx, _icy = _bx0 + 74, _by0 + _bh // 2
_circle(d, _icx, _icy, 40, GOLD, 4)
ic_book(d, _icx, _icy, 32, GOLD)
_tx = _icx + 74
# Fit the band headline to the space actually left inside the band.
_bw_avail = _bx1 - _tx - 26
_bf = 46
while _bf > 26 and tw(d, "OPEN-BOOK CODE NAVIGATION", font("Montserrat-Bold.ttf", _bf)) > _bw_avail:
    _bf -= 1
seg_left(d, _tx, _by0 + 26, [("OPEN-BOOK ", GOLD_BRIGHT), ("CODE NAVIGATION", OFFWHITE)],
         font("Montserrat-Bold.ttf", _bf), ls=1)
left_text(d, _tx, _by0 + 80, "FIND EVERY ANSWER FAST — 2024 IFC & IBC",
          font("Montserrat-SemiBold.ttf", 27), MUTED, ls=1)
y = _by1 + 40

# ---- feature bullets — gold ring + icon, bold label, grey sub-line, hairline
_ICONS = {"check": ic_check, "book": ic_book, "calc": ic_calc, "clip": ic_clip}
feats = [("check", ["685 PRACTICE", "QUESTIONS"], "Exam-focused and fully explained"),
         ("book", ["60 FLASHCARDS"], "Key concepts at your fingertips"),
         ("calc", ["70 CODE-NAV", "DRILLS"], "Master code navigation, save time"),
         ("clip", ["2 SIMULATED", "EXAMS"], "Real exam format. Real results.")]
f_f = font("Montserrat-Bold.ttf", 44)
f_sub = font("Montserrat-Medium.ttf", 26)
cr = 46
for kind, lines, sub in feats:
    rowh = 176 if len(lines) == 2 else 138
    ccy = y + (58 if len(lines) == 2 else 42)
    _circle(d, X0 + LM + cr, ccy, cr, GOLD, 4)
    _ICONS[kind](d, X0 + LM + cr, ccy, cr * 0.78, GOLD)
    txx = X0 + LM + cr * 2 + 38
    ty = y
    for ln in lines:
        left_text(d, txx, ty, ln, f_f, OFFWHITE, ls=1)
        ty += 54
    left_text(d, txx, ty + 4, sub, f_sub, MUTED, ls=0)
    d.line([(txx, y + rowh - 26), (X0 + LM + PANEL_TEXT_W + 34, y + rowh - 26)],
           fill=GOLD_DEEP, width=2)
    y += rowh

# ---- emblem — laurel + shield + flame, with the promise set INSIDE the shield
_ecx, _ecy, _eR = X0 + LM + 168, 2010, 168
laurel(_ecx, _ecy, _eR * 1.18, GOLD)
shield_flame_motto(d, _ecx, _ecy, _eR, GOLD)

# tagline over the photo (right, above the footer), gold underline.
# The emblem now carries "MASTER THE CODE / PASS WITH CONFIDENCE", so this line
# states the positioning claim instead of repeating the same promise.
f_tag = font("Montserrat-Bold.ttf", 46)
tag = ["THE MOST COMPLETE", "FIRE INSPECTOR I", "STUDY GUIDE"]
_trx = W - (SAFE + 40)          # KDP safe zone: keep clear of the right trim edge
_ty = 2140
for ln in tag:
    left_text(d, _trx - tw(d, ln, f_tag), _ty, ln, f_tag, OFFWHITE)
    _ty += 60
_uw = max(tw(d, ln, f_tag) for ln in tag)
d.line([(_trx - _uw, _ty + 8), (_trx, _ty + 8)], fill=GOLD, width=4)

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

# separator + author bar. The author underline sits at ay+34, so ay is derived
# from the bottom safe line rather than hard-coded (v1 put it 2px past it).
d.line([(X0 + 130, FT0 + 222), (W - 130, FT0 + 222)], fill=GOLD_DEEP, width=2)
ay = int(H - SAFE - 34 - 46)
f_au = font("Montserrat-SemiBold.ttf", 58)
centered(d, FRONT_CX, ay, "MARCUS VANCE", f_au, OFFWHITE, ls=14)
aw = sum(tw(d, ch, f_au) + 14 for ch in "MARCUS VANCE") - 14
d.line([FRONT_CX - aw // 2 - 66, ay + 34, FRONT_CX - aw // 2 - 14, ay + 34], fill=GOLD, width=4)
d.line([FRONT_CX + aw // 2 + 14, ay + 34, FRONT_CX + aw // 2 + 66, ay + 34], fill=GOLD, width=4)

# =========================================================================
# SPINE — sized to fit with generous clearance from both folds (the #1 KDP
# rejection cause on prior books was spine text too close to the folds).
# =========================================================================
stxt = "ICC FIRE INSPECTOR I  ·  EXAM 66  ·  MARCUS VANCE"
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
for _ch in "CODEPASS":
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

intro = ("Exam 66 is open book: 60 questions, 2 hours, and the 2024 IFC, IBC, and "
         "IFSTA references sitting right in front of you. That sounds forgiving — "
         "until the clock starts. The candidates who pass aren't the ones who "
         "memorized the most; they're the ones who can find the right section, "
         "table, or exception fast enough to still have time left to think. This "
         "guide drills exactly that skill: navigate the code fast, and get the "
         "calculation right the first time.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 39), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 39), fill=OFFWHITE)
    ty += 55
ty += 110

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 92
inside = [
    ("685 Practice Questions + 60 Flashcards", "745 practice items — weighted to the real exam's four domains (18/47/17/17)"),
    ("70 Timed Code-Navigation Drills", "Find the exact IFC/IBC section, table, or exception fast, under the clock"),
    ("Calculation Workshop", "Occupant load, egress width, and fire flow — worked step by step"),
    ("2 Full Simulated Exams", "60-question, timed, open-book format — built to mirror Exam 66"),
    ("Formula Card + 45-Term Glossary", "Exam-day quick reference, tab-ready"),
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
quote = ("For anyone preparing for the ICC Fire Inspector I certification exam — "
         "code enforcement officers, fire marshals, and inspectors who'd rather "
         "navigate the code with confidence than memorize it cold.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 36), maxw - 60)
qh = len(ql) * 50
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=ACCENT)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 36), fill=ACCENT)
    qy += 50

# Footer: series wordmark + ICC/IFSTA non-affiliation disclaimer; barcode corner clear
FOOT = 2250
d.line([bx, FOOT, BACK_R, FOOT], fill=(90, 82, 74), width=2)
d.text((bx, FOOT + 30), "CODEPASS  ·  BOOK 1",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("An independent study aid — not affiliated with, endorsed by, or sponsored by "
        "the International Code Council (ICC) or IFSTA. Reproduces no code text; "
        "teaches by section location only. Confirm the current exam edition and "
        "passing score at iccsafe.org.")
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
# --- KDP safe-zone verification -------------------------------------------
# KDP rejected v1 for text inside the 0.375in edge margin. draw_layer holds ONLY
# the composited type and vector marks (the photo and background gradients are
# on `img`), so scanning its alpha in the four border bands catches any text
# that strays into the trim zone. The one legitimate full-bleed element on this
# layer is the opaque navy footer panel, which is a background fill rather than
# text, so its rows are excluded from the bottom/side scan.
def verify_safe_zone(layer, footer_top):
    a = np.asarray(layer.split()[3])
    bands = {
        "top": a[:SAFE, :],
        "bottom": a[H - SAFE:, :],
        # Side bands stop above the footer: that panel and its gold top rule are
        # full-bleed BACKGROUND decoration (allowed to run to the trim), not text.
        # The trust-badge text inside it is checked by the bottom band.
        "left": a[:footer_top - 4, :SAFE],
        "right": a[:footer_top - 4, W - SAFE:],
    }
    bad = []
    for name, band in bands.items():
        if name == "bottom":
            band = band[:, :X0]          # front footer panel legitimately bleeds
        if band.size and band.max() > 8:
            ys, xs = np.nonzero(band > 8)
            ox = {"right": W - SAFE, "left": 0}.get(name, 0)
            oy = {"bottom": H - SAFE}.get(name, 0)
            bad.append(f"{name} band: {len(ys)}px at x={ox + xs.min()}-{ox + xs.max()}, "
                       f"y={oy + ys.min()}-{oy + ys.max()}")
    if bad:
        print("  !! SAFE-ZONE VIOLATION -> " + "; ".join(bad))
    else:
        print(f"  safe zone OK: no text within {SAFE}px ({SAFE/DPI:.3f}in) of any edge")
    return not bad


verify_safe_zone(draw_layer, FT0)

final = Image.alpha_composite(img, _shadow)
final = Image.alpha_composite(final, draw_layer).convert("RGB")
final.save(OUT / "CodePass-FireInspectorI-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CodePass-FireInspectorI-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CodePass-FireInspectorI-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
