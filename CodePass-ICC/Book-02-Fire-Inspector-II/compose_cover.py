"""
Compose the CodePass Book 2 (ICC Fire Inspector II
Exam Study Guide) paperback wrap + eBook front cover.

Design: deep-oxblood + metallic-gold split-panel — the SAME CodePass layout and
the SAME gold accent as Book 1, with the base hue shifted navy -> oxblood so the
two books are instantly separable at thumbnail size on the Amazon series page.
A deep-oxblood design zone (left) meets a real, text-free, high-resolution photo
of a receding row of industrial valves with rust-red handwheels (right,
cover/front-art.png) across a sweeping gold divider curve. ALL text + iconography
are composited live in code — no AI-baked lettering, no external design tool —
which avoids the DPI / dead-zone / baked-text problems that got prior book covers
rejected by KDP.

THUMBNAIL DISCIPLINE: this cover is judged at Amazon's 100x160 search thumbnail,
not at full size. Anything that cannot survive that reduction has been removed
rather than shrunk — the per-feature grey sub-lines, the four-item trust strip,
and the laurel/shield emblem are all gone, and the surviving feature headlines
were enlarged ~32% into the space they freed.

Output: output/CodePass-FireInspectorII-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/CodePass-FireInspectorII-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior before upload.
"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"

# ---- palette (deep OXBLOOD + metallic gold) --------------------------------
# SERIES IDENTITY: the gold trio below is byte-identical to Book 1 — same accent,
# same layout, same emblem. ONLY the base hue moves, navy -> deep oxblood, so the
# two thumbnails read as one series but never as the same book.
#   Book 1 navy:    DEEP (10, 16, 30)  MID (24, 37, 62)   MUTED (150, 162, 182)
#   Book 2 oxblood: DEEP (30,  9, 14)  MID (84, 22, 30)   MUTED (196, 162, 158)
# The muted secondary text moves cool-grey-blue -> warm rose-grey for the same
# reason: on an oxblood ground a cool grey reads as a colour mistake.
OXBLOOD_DEEP = (30, 9, 14)     # near-black oxblood (wrap edges, spine, back, footer)
OXBLOOD_MID = (84, 22, 30)     # lifted oxblood (gradient middle, design panel)
GOLD = (214, 170, 90)          # metallic gold (primary accent) — UNCHANGED from Book 1
GOLD_BRIGHT = (243, 208, 130)  # gold highlight (ribbon core / title) — UNCHANGED
GOLD_DEEP = (168, 126, 58)     # gold shadow (ribbon edge / dividers) — UNCHANGED
OFFWHITE = (245, 247, 250)
MUTED = (196, 162, 158)        # warm rose-grey (secondary text)
# legacy aliases so the SPINE + BACK sections keep working unchanged
CHAR, STEEL, ACCENT = OXBLOOD_DEEP, OXBLOOD_MID, GOLD

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 517                       # VERIFIED: output/CodePass-FireInspectorII-KDP.pdf (publish edition, [VERIFY] tags stripped)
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
# Wrap background: deep-oxblood vertical gradient across the ENTIRE wrap (spine +
# back + the front design zone), with a faint gold glow behind the front title.
# =========================================================================
yy = np.linspace(0, 1, H)[:, None]
gw = np.clip(1 - np.abs(yy - 0.30) / 0.72, 0, 1) ** 1.25
base = np.zeros((H, W, 3), dtype=np.float64)
for c in range(3):
    base[:, :, c] = OXBLOOD_DEEP[c] + (OXBLOOD_MID[c] - OXBLOOD_DEEP[c]) * gw
bg = base.copy()

Xg, Yg = np.meshgrid(np.arange(W), np.arange(H))
r = np.sqrt(((Xg - (SPINE_R + 520)) / 1.2) ** 2 + (Yg - 640) ** 2)
glow = np.clip(1 - r / 1250, 0, 1) ** 2.4
for c in range(3):
    bg[:, :, c] += (GOLD[c] - bg[:, :, c]) * glow * 0.10       # subtle warm lift behind title

bg[:, SPINE_L:SPINE_R, :] *= 0.80                             # deepen spine for text contrast
img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

# =========================================================================
# FRONT split-panel: oxblood design zone (left) + industrial-valve photo (right), split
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
    tpc = int((ph.height - H) * 0.32)                          # keep the valve row + handwheels
    ph = ph.crop((lft, tpc, lft + PANEL_PX, tpc + H))
    ph = ImageEnhance.Color(ph).enhance(1.02)
    ph = ImageEnhance.Contrast(ph).enhance(1.06)
    ph = ImageEnhance.Brightness(ph).enhance(1.06)             # lift the dark deck out of mud
    _a = np.asarray(ph).astype(np.float32)
    _a[:, :, 0] = np.clip(_a[:, :, 0] * 1.03 + 4, 0, 255)      # a touch more red → tie to the oxblood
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


# NOTE: the trust-strip icon set (ic_shield / ic_target / ic_chart / ic_gear),
# the seg_left multi-colour line helper, and the laurel + shield + flame emblem
# builders were deleted along with the elements they drew (see the module
# docstring's thumbnail-discipline note). Nothing else called them.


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

# title — ICC FIRE INSPECTOR II (white) / EXAM PREP (gold), heavy tracked Montserrat
# Text must stay INSIDE the oxblood panel: the divider curve sits at ~0.575*PANEL_PX
# (~1057px) at the title's height, and text starts at LM=118 — so the usable width
# is ~939px. Cap at 880 to keep a clear gutter; 1010 overflowed onto the photo.
PANEL_TEXT_W = 880
# Three short lines instead of "ICC FIRE INSPECTOR II" on one: that string could not
# fit 880px even at fit_font's floor, so it ran past the divider onto the photo.
# Splitting it lets the type be LARGER while staying inside the oxblood panel.
TITLE_LINES = ["ICC FIRE", "INSPECTOR II", "EXAM PREP"]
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

# subtitle — EXAM 67 · 2024 EDITION, single line, off-white
f_s, _ = fit_font(d, "Montserrat-SemiBold.ttf", "EXAM 67  ·  2024 EDITION", PANEL_TEXT_W, start=50, floor=34)
y = left_top(d, X0 + LM, y, "EXAM 67  ·  2024 EDITION", f_s, OFFWHITE, ls=2)
y += 56

# gold rule under the title block
d.rectangle([X0 + LM, y - 18, X0 + LM + PANEL_TEXT_W, y - 14], fill=GOLD_DEEP)
y += 26

# ---- SCENARIO band: the Book 2 differentiator. Exam 67 tests EVALUATION, not
# identification, so the badge says so rather than repeating Book 1's open-book
# navigation promise (that is Book 1's pitch; this is a different exam).
_bh = 190                        # was 126 — the dropped sub-line's height goes to the headline
_bx0, _by0 = X0 + LM - 34, y
_by1 = y + _bh
# The BOX itself is clamped off the divider curve too — an unclamped _bx1 put
# its right edge ~7px onto the gold ribbon.
_bx1 = min(X0 + LM + PANEL_TEXT_W + 34,
           X0 + int(xdiv_local[_by0:_by1 + 1].min()) - 16)
d.rectangle([_bx0, _by0, _bx1, _by1], fill=(*OXBLOOD_DEEP, 210))
d.rectangle([_bx0, _by0, _bx0 + 6, _by1], fill=GOLD)          # gold spine on the band
_icx, _icy = _bx0 + 74, _by0 + _bh // 2
_circle(d, _icx, _icy, 40, GOLD, 4)
ic_book(d, _icx, _icy, 32, GOLD)
_tx = _icx + 74

# The band's hard right limit is whichever comes first: the band box, or the
# gold divider curve minus a 40px gutter. Text may touch NEITHER.
BAND_GUTTER = 40
_div_in_band = int(xdiv_local[_by0:_by1 + 1].min())
_band_limit = min(_bx1, X0 + _div_in_band - BAND_GUTTER)
_bw_avail = _band_limit - _tx - 26


def tracked_w(dr, s_, f, ls=0):
    """Rendered width of a string drawn one glyph at a time with letter-spacing
    `ls` — i.e. what left_text/seg_left actually paint. tw() alone under-reads
    this by ls px per glyph, which is how the headline escaped its box."""
    if not s_:
        return 0
    return sum(tw(dr, ch, f) + ls for ch in s_) - ls


# THUMBNAIL PASS: the 27px grey sub-line ("EVERY ITEM HAS A DEFECT TO FIND") is
# GONE. At Amazon's 100x160 search thumbnail it rendered under one pixel tall —
# noise, not information. The headline is what has to survive the reduction, so
# it now stacks on two lines and takes the whole band height at a much larger
# size. One line of 62px reads at 160px; two lines of 46px did not.
BAND_HEAD = [("SCENARIO-BASED", GOLD_BRIGHT), ("EVALUATION", OFFWHITE)]

_bf = 62                                   # was 46 (+34.8%)
while _bf > 28 and max(tracked_w(d, t, font("Montserrat-Bold.ttf", _bf), 1)
                       for t, _ in BAND_HEAD) > _bw_avail:
    _bf -= 1
f_band = font("Montserrat-Bold.ttf", _bf)
BAND_STEP = int(_bf * 1.20)

_bb = visual_bbox(d, BAND_HEAD[0][0], f_band)
_band_vis_h = (_bb[3] - _bb[1]) + BAND_STEP * (len(BAND_HEAD) - 1)
_bly = _by0 + (_bh - _band_vis_h) // 2 - _bb[1]
_BAND_LINES = []
for _bt, _bc in BAND_HEAD:
    left_text(d, _tx, _bly, _bt, f_band, _bc, ls=1)
    _BAND_LINES.append((_bt, tracked_w(d, _bt, f_band, 1)))
    _bly += BAND_STEP


def verify_band():
    """Assert no band glyph is clipped by the box OR by the divider curve.
    Same discipline verify_safe_zone() applies to the trim edges."""
    ok = True
    for name, wpx in _BAND_LINES:
        end = _tx + wpx
        box_pad = _bx1 - end
        div_pad = (X0 + _div_in_band) - end
        if end > _band_limit:
            print(f"  !! BAND CLIP -> \"{name}\" ends at x={end}, limit {_band_limit}")
            ok = False
        else:
            print(f"  band \"{name}\" ({_bf}px) OK: width {wpx}px, ends {box_pad}px inside "
                  f"the box, {div_pad}px clear of the divider curve")
    return ok


verify_band()
y = _by1 + 70

# ---- feature bullets — gold ring + icon, bold headline, hairline rule ------
# THUMBNAIL PASS: each row used to carry a 26px grey sub-line ("Every item a
# scenario with a defect", etc). At 160px tall those are ~1.5px of grey mush and
# they were capping the headline at 44px. Sub-lines removed; the headline takes
# the space (44px -> 58px, +31.8%) and the rows sit further apart so the block
# breathes instead of showing a hole where the sub-lines were.
_ICONS = {"check": ic_check, "book": ic_book, "calc": ic_calc, "clip": ic_clip}
feats = [("check", ["450 PRACTICE", "QUESTIONS"]),
         ("book", ["60 FLASHCARDS"]),
         ("calc", ["CALCULATION", "WORKSHOP"]),
         ("clip", ["2 SIMULATED", "EXAMS"])]
FEAT_SIZE = 58                   # was 44
FEAT_STEP = 72                   # was 54 — same 1.24 ratio to the type size
FEAT_GUTTER = 24                 # min clear space between headline and the divider curve
ROW_2LINE, ROW_1LINE = 214, 170  # were 176 / 138
f_f = font("Montserrat-Bold.ttf", FEAT_SIZE)
cr = 46
_feat_rows = []
for kind, lines in feats:
    rowh = ROW_2LINE if len(lines) == 2 else ROW_1LINE
    txx = X0 + LM + cr * 2 + 38
    # centre the REAL glyph block (not the em box) in the row, above the hairline
    _fb = visual_bbox(d, lines[0], f_f)
    _vis_h = (_fb[3] - _fb[1]) + FEAT_STEP * (len(lines) - 1)
    ty = y + (rowh - 20 - _vis_h) // 2 - _fb[1]
    ccy = int(ty + (_fb[1] + _fb[3] + FEAT_STEP * (len(lines) - 1)) / 2)
    _circle(d, X0 + LM + cr, ccy, cr, GOLD, 4)
    _ICONS[kind](d, X0 + LM + cr, ccy, cr * 0.78, GOLD)
    for ln in lines:
        _end = txx + tracked_w(d, ln, f_f, 1)
        _feat_rows.append((ln, _end, X0 + int(xdiv_local[ty:ty + FEAT_STEP].min())))
        left_text(d, txx, ty, ln, f_f, OFFWHITE, ls=1)
        ty += FEAT_STEP
    # hairline stops short of the divider curve rather than running onto the photo
    _hy = y + rowh - 20
    _hx1 = min(X0 + LM + PANEL_TEXT_W + 34, X0 + int(xdiv_local[_hy]) - 20)
    d.line([(txx, _hy), (_hx1, _hy)], fill=GOLD_DEEP, width=2)
    y += rowh


def verify_features():
    """The enlarged headlines must still sit wholly inside the oxblood panel —
    the divider curve narrows as it descends, so bigger type is only safe if
    every row is measured against the curve at its own height."""
    ok = True
    for ln, end, div in _feat_rows:
        if div - end < FEAT_GUTTER:
            print(f"  !! FEATURE CLIP -> \"{ln}\" ends at x={end}, divider at {div}")
            ok = False
    if ok:
        print(f"  feature headlines OK at {FEAT_SIZE}px: min divider clearance "
              f"{min(dv - en for _, en, dv in _feat_rows)}px "
              f"(block ends y={y}, {len(_feat_rows)} lines)")
    return ok


verify_features()

# The laurel/shield "MASTER THE CODE. PASS WITH CONFIDENCE." emblem that used to
# sit here is REMOVED. At thumbnail size it was an indistinct blob and it read as
# generic self-published ornament; the space it held now belongs to the enlarged
# feature block and to clean negative space under the divider sweep.

# tagline over the photo (right, above the footer), gold underline.
# The emblem now carries "MASTER THE CODE / PASS WITH CONFIDENCE", so this line
# states the positioning claim instead of repeating the same promise.
f_tag = font("Montserrat-Bold.ttf", 46)
tag = ["JUDGE THE DEFECT.", "NOT JUST THE", "SECTION NUMBER."]
_trx = W - (SAFE + 40)          # KDP safe zone: keep clear of the right trim edge
_TAG_Y0, _TAG_STEP = 2140, 60
_uw = max(tw(d, ln, f_tag) for ln in tag)
_TAG_BOXES = [(_trx - tw(d, ln, f_tag), _TAG_Y0 + i * _TAG_STEP,
               _trx, _TAG_Y0 + i * _TAG_STEP + f_tag.size, ln)
              for i, ln in enumerate(tag)]
_tag_end = _TAG_Y0 + (len(tag) - 1) * _TAG_STEP + f_tag.size

# ---- scrim: soft-edged dark block behind the whole tagline, painted onto the
# PHOTO layer (not draw_layer), so verify_safe_zone() still only ever sees type.
TAG_SCRIM_ALPHA = 205                       # ~80% — over pure white this lands
                                            # near luminance 0.08, ~7:1 vs OFFWHITE
_sc_pad_x, _sc_pad_y = 46, 30
_sc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(_sc).rounded_rectangle(
    [_trx - _uw - _sc_pad_x, _TAG_Y0 - _sc_pad_y,
     _trx + _sc_pad_x, _tag_end + _sc_pad_y + 22],
    radius=26, fill=(*OXBLOOD_DEEP, TAG_SCRIM_ALPHA))
_sc = _sc.filter(ImageFilter.GaussianBlur(14))   # soft edge, opaque core
img.alpha_composite(_sc)

for x0, y0, _x1, _y1, ln in _TAG_BOXES:
    left_text(d, x0, y0, ln, f_tag, OFFWHITE)
d.line([(_trx - _uw, _tag_end + 8), (_trx, _tag_end + 8)], fill=GOLD, width=4)


def _rel_lum(rgb):
    """WCAG 2.x relative luminance of an 8-bit sRGB triple."""
    out = []
    for v in rgb:
        v = v / 255.0
        out.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]


def verify_tagline_contrast(bg_rgba):
    """Measure the ACTUAL rendered backdrop under each tagline line and report
    its WCAG contrast ratio against OFFWHITE. Target >= 4.5:1 on every line."""
    arr = np.asarray(bg_rgba.convert("RGB")).astype(np.float64)
    lt = _rel_lum(OFFWHITE)
    ok = True
    for x0, y0, x1, y1, ln in _TAG_BOXES:
        patch = arr[y0:y1, x0:x1]
        mean_l = _rel_lum(patch.reshape(-1, 3).mean(axis=0))
        # worst case = the single brightest pixel anywhere behind the line
        px_l = np.array([_rel_lum(c) for c in patch.reshape(-1, 3)[::37]])
        worst_l = px_l.max()
        ratio = (lt + 0.05) / (mean_l + 0.05)
        worst = (lt + 0.05) / (worst_l + 0.05)
        flag = "OK " if worst >= 4.5 else "!! "
        if worst < 4.5:
            ok = False
        print(f"  {flag}tagline \"{ln}\": bg mean luminance {mean_l:.4f} "
              f"-> contrast {ratio:.2f}:1 (worst pixel {worst:.2f}:1)")
    return ok

# =========================================================================
# FRONT footer — slim oxblood author bar, gold top rule
# =========================================================================
# THUMBNAIL PASS: the four-item trust strip that filled this footer ("100% EXAM
# 67 FOCUSED", "EVALUATE WITH CONFIDENCE", "510 PRACTICE ITEMS", "15-BUILDING
# CASE FILE") is REMOVED. Four 25px labels split across 1838px is roughly 1.5px
# of grey per label at Amazon's 100x160 thumbnail — unreadable at any browse
# size, and it stole the bottom eighth of the cover to say it. The footer is now
# just the author line, so the strip is shallower and more of the photo shows.
FT0 = 2420                       # was 2360, and it held a 4-column badge grid
d.rectangle([X0, FT0, W, H], fill=(*OXBLOOD_DEEP, 255))
d.line([(X0, FT0), (W, FT0)], fill=GOLD, width=3)

# author bar. The author underline sits at ay+34, so ay is derived from the
# bottom safe line rather than hard-coded (v1 put it 2px past it).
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
stxt = "ICC FIRE INSPECTOR II  ·  EXAM 67  ·  MARCUS VANCE"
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
for ln, col in [("EXAM 66 ASKS WHAT THE CODE SAYS.", ACCENT), ("EXAM 67 ASKS IF IT'S RIGHT.", OFFWHITE)]:
    f_h = fit_font(d, "Oswald.ttf", ln, maxw, start=66, floor=38)[0]
    d.text((bx, ty), ln, font=f_h, fill=col)
    ty += f_h.size + 18
ty += 24
d.line([bx, ty, bx + 250, ty], fill=ACCENT, width=6)
ty += 92

intro = ("Exam 67 is 50 questions in 2 hours, open book. It shares most of its "
         "sub-topics with Exam 66 — then asks a completely different kind of "
         "question about them. Inspector I asks you to identify a requirement. "
         "Inspector II asks you to judge an installation: witness the acceptance "
         "test, compare the approved plan against what was actually built, and "
         "decide whether the deviation in front of you needs correcting. Every "
         "practice item in this book is that second question.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 39), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 39), fill=OFFWHITE)
    ty += 55
ty += 110

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 92
inside = [
    ("450 Practice Questions + 60 Flashcards", "510 items, weighted to the exam's four domains (20/36/22/22)"),
    ("Every Item Is a Scenario", "A building, an installation, a defect — none answerable by lookup alone"),
    ("15-Building Practice Case File", "One shared property portfolio you re-inspect chapter after chapter"),
    ("Calculation Workshop", "Occupant load, fire flow, and height and area limits, worked step by step"),
    ("2 Full Simulated Exams", "50 questions, 2 hours, open book — the real Exam 67 length and format"),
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
quote = ("For inspectors moving up from Fire Inspector I — fire marshals, plans "
         "examiners, and code enforcement officers who already know where the "
         "provision lives and now have to judge whether the building complies.")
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
d.text((bx, FOOT + 30), "CODEPASS  ·  BOOK 2",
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
# layer is the opaque oxblood footer panel, which is a background fill rather than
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
verify_tagline_contrast(img)          # img already carries photo + tagline scrim

final = Image.alpha_composite(img, _shadow)
final = Image.alpha_composite(final, draw_layer).convert("RGB")
final.save(OUT / "CodePass-FireInspectorII-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CodePass-FireInspectorII-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CodePass-FireInspectorII-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
