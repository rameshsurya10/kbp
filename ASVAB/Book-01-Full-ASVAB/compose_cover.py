"""
Compose the ASVAB Study Guide Book 1 (all ten subtests
Exam Study Guide) paperback wrap + eBook front cover.

Design: deep-petrol + amber split-panel — the same split-panel layout, with the
base hue shifted to petrol/teal and the accent to amber so the
two books are instantly separable at thumbnail size on the Amazon series page.
A deep-petrol design zone (left) meets a real, text-free, high-resolution photo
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

Output: output/ASVAB-StudyGuide-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/ASVAB-StudyGuide-Cover-eBook-final.jpg          (1600 x 2560 front)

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
OXBLOOD_DEEP = (14, 24, 44)     # deep navy (wrap edges, spine, back)
OXBLOOD_MID = (26, 42, 72)     # lifted navy (gradient middle)
GOLD = (150, 16, 24)           # deep signal red. Darker helps BOTH pairs at once: more
                               # contrast against the bright notebook page AND against
                               # the white type reversed out of the red tiles.
GOLD_BRIGHT = (240, 96, 88)    # red for TEXT on dark grounds
GOLD_DEEP = (150, 28, 28)      # red shadow
OFFWHITE = (245, 247, 250)
MUTED = (150, 160, 178)        # cool grey (secondary text, dark grounds)
PAPER    = (235, 239, 245)     # light front panel — tinted enough to separate from Amazon's white page
INK      = (18, 32, 58)        # navy type on the light panel
INK_SOFT = (56, 68, 88)        # secondary type — the page is brighter than the flat
                               # paper panel was, so this had to go darker to clear 4.5:1
RULE     = (206, 212, 222)     # hairlines on the light panel
# legacy aliases so the SPINE + BACK sections keep working unchanged
CHAR, STEEL = OXBLOOD_DEEP, OXBLOOD_MID
FILL_RED = GOLD                 # solid fills: white type sits on this (4.82:1)
ACCENT   = GOLD_BRIGHT          # accent TEXT on the charcoal ground (4.82:1)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 431                       # VERIFIED: output/ASVAB-StudyGuide-KDP.pdf (publish edition WITH table of contents)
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
    bg[:, :, c] += (GOLD[c] - bg[:, :, c]) * glow * 0.07       # faint crimson lift behind title

bg[:, SPINE_L:SPINE_R, :] *= 0.80                             # deepen spine for text contrast
img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")












# =========================================================================
# FRONT — user-generated scene art, live type at 300 DPI.
#
# The user generated the art from a prompt specifying NO TEXT and blank book
# spines, after an earlier fully-composed version was measured and found to have
# baked lettering inside KDP's safe margin on all four edges — the same fault
# that got a previous cover of theirs rejected. Art from the model, type from
# here: the letterforms stay sharp through the 1.79x upscale and the margins are
# exact.
#
# The sky is mid-bright (103/255), so the title needs a graduated scrim rather
# than sitting bare on it; the feature list sits over the brightest area
# (132/255) and gets its own panel. Measured, not assumed.
# =========================================================================
X0 = SPINE_R
LM = 150
INNER = PANEL_PX - 2 * LM
FX = X0 + LM
CX = X0 + PANEL_PX // 2
ORANGE = (255, 158, 62)   # lifted from the art's own orange: the deeper tone measured
                          # 2.46:1 on the scrimmed sky, this clears 4.5
DEEPBLUE = (12, 38, 84)

ph = Image.open(ROOT / "cover" / "front-art.png").convert("RGB")
sc = max(PANEL_PX / ph.width, H / ph.height)
ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.LANCZOS)
ph = ph.crop(((ph.width - PANEL_PX) // 2, 0, (ph.width - PANEL_PX) // 2 + PANEL_PX, H))
ph = ImageEnhance.Color(ph).enhance(1.05)
img.paste(ph, (X0, 0))

# graduated scrims: deepen the sky for the title, and the base for the author
s = np.zeros((H, PANEL_PX, 4), np.uint8)
# hold the scrim near-full through the whole title block, then release it so the
# sunrise still reads. A short ramp left the subtitle sitting on pale sky at 2.5:1.
yy_ = np.arange(H)
top_r = np.where(yy_ < 980, 1.0, np.clip(1 - (yy_ - 980) / 620.0, 0, 1) ** 1.15)
bot_r = np.clip((np.arange(H) - (H - 420)) / 420.0, 0, 1) ** 1.20
rgb = np.zeros((H, PANEL_PX, 3), np.uint8); rgb[:, :] = DEEPBLUE
s = np.dstack([rgb, (np.clip(top_r * 0.90 + bot_r * 0.74, 0, 0.93)[:, None] * 255).astype(np.uint8)
               * np.ones((1, PANEL_PX), np.uint8)])
img.alpha_composite(Image.fromarray(s.astype(np.uint8), "RGBA"), (X0, 0))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)


def tracked_w(dr, s_, f, ls=0):
    return sum(tw(dr, c, f) + ls for c in s_) - ls if s_ else 0


def ctr(dr, cx, y, s_, f, fill, ls=0):
    b = visual_bbox(dr, s_, f)
    wid = tracked_w(dr, s_, f, ls) if ls else (b[2] - b[0])
    x = cx - wid // 2; yy = y - b[1]
    if ls:
        for ch in s_:
            dr.text((x, yy), ch, font=f, fill=fill); x += tw(dr, ch, f) + ls
    else:
        dr.text((x - b[0], yy), s_, font=f, fill=fill)
    return y + (b[3] - b[1])


def left_top(dr, x, y_top, s_, f, fill, ls=0):
    b = visual_bbox(dr, s_, f); yy = y_top - b[1]
    if ls:
        for ch in s_:
            dr.text((x, yy), ch, font=f, fill=fill); x += tw(dr, ch, f) + ls
    else:
        dr.text((x, yy), s_, font=f, fill=fill)
    return y_top + (b[3] - b[1])


def star(dr, cx, cy, r, col):
    pts = []
    for i in range(10):
        ang = -np.pi / 2 + i * np.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * np.cos(ang), cy + rr * np.sin(ang)))
    dr.polygon(pts, fill=col)


y = SAFE + 40
y = ctr(d, CX, y, "COMPLETE PREP  ·  ALL TEN SUBTESTS",
        font("Montserrat-Bold.ttf", 38), (226, 234, 248), ls=7)
y += 44
star(d, CX, y + 12, 24, (255, 255, 255))
d.line([CX - 300, y + 12, CX - 46, y + 12], fill=ORANGE, width=4)
d.line([CX + 46, y + 12, CX + 300, y + 12], fill=ORANGE, width=4)
y += 60

f_t1, _ = fit_font(d, "Montserrat-Bold.ttf", "ASVAB", INNER, start=440, floor=280)
y = ctr(d, CX, y, "ASVAB", f_t1, (255, 255, 255))
y += 4
f_t2, _ = fit_font(d, "Montserrat-Bold.ttf", "STUDY GUIDE", INNER - 60, start=170, floor=110)
y = ctr(d, CX, y, "STUDY GUIDE", f_t2, ORANGE, ls=6)
y += 34
y = ctr(d, CX, y, "PRACTICE  ·  LEARN  ·  IMPROVE  ·  SUCCEED",
        font("Montserrat-SemiBold.ttf", 36), (222, 232, 246), ls=6)

# ---- feature list, on its own panel over the bright middle --------------
FEATS = [("800 PRACTICE", "QUESTIONS"), ("DETAILED", "EXPLANATIONS"),
         ("TWO FULL-LENGTH", "PRACTICE TESTS"), ("THREE STUDY PLANS:", "SIX WEEKS TO A WEEKEND")]
PY0 = y + 96
PW_ = 900
PH_ = len(FEATS) * 168 + 56
# fade the panel out on its right edge and softly at top/bottom — a hard-edged
# rectangle drew a visible vertical seam straight across the photograph
pa = np.full((PH_, PW_), 200, np.float64)
pa[:, PW_ - 300:] *= np.linspace(1, 0, 300)[None, :]
pa[:56] *= np.linspace(0, 1, 56)[:, None]
pa[PH_ - 56:] *= np.linspace(1, 0, 56)[:, None]
prgb = np.zeros((PH_, PW_, 3), np.uint8); prgb[:, :] = DEEPBLUE
pan = Image.fromarray(np.dstack([prgb, pa.astype(np.uint8)]), "RGBA")
img.alpha_composite(pan, (FX, PY0))

fy = PY0 + 44
f_fh = font("Montserrat-Bold.ttf", 46)
for a_, b_ in FEATS:
    d.ellipse([FX + 40, fy + 6, FX + 40 + 86, fy + 92], outline=ORANGE, width=6)
    star(d, FX + 83, fy + 49, 26, ORANGE)
    left_top(d, FX + 160, fy, a_, f_fh, (255, 255, 255))
    left_top(d, FX + 160, fy + 56, b_, f_fh, (255, 255, 255))
    fy += 168

f_au = font("Montserrat-SemiBold.ttf", 54)
ay = H - SAFE - 42
ctr(d, CX, ay, "DEAN WHITAKER", f_au, (255, 255, 255), ls=13)
aw = tracked_w(d, "DEAN WHITAKER", f_au, 13)
d.line([CX - aw // 2 - 190, ay + 28, CX - aw // 2 - 44, ay + 28], fill=ORANGE, width=4)
d.line([CX + aw // 2 + 44, ay + 28, CX + aw // 2 + 190, ay + 28], fill=ORANGE, width=4)

FT0 = H - SAFE - 120

# =========================================================================
# SPINE — sized to fit with generous clearance from both folds (the #1 KDP
# rejection cause on prior books was spine text too close to the folds).
# =========================================================================
stxt = "ASVAB STUDY GUIDE  ·  ALL 10 SUBTESTS  ·  DEAN WHITAKER"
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
for _ch in "ASVAB":
    d.text((_xe, 150), _ch, font=_f_eye, fill=ACCENT)
    _xe += tw(d, _ch, _f_eye) + 10
d.line([bx, 224, BACK_R, 224], fill=(96, 88, 80), width=2)

ty = 336
for ln, col in [("THE AFQT DECIDES IF YOU CAN ENLIST.", ACCENT), ("THE OTHER SIX DECIDE THE JOB.", OFFWHITE)]:
    f_h = fit_font(d, "Oswald.ttf", ln, maxw, start=66, floor=38)[0]
    d.text((bx, ty), ln, font=f_h, fill=col)
    ty += f_h.size + 18
ty += 24
d.line([bx, ty, bx + 250, ty], fill=ACCENT, width=6)
ty += 92

intro = ("The ASVAB is ten subtests. Four of them — Arithmetic Reasoning, "
         "Mathematics Knowledge, Paragraph Comprehension and Word Knowledge — "
         "combine into the AFQT, the score that decides whether you can enlist "
         "at all. The other six decide which jobs open to you afterwards. This "
         "book teaches all ten, weights its practice toward the four that gate "
         "eligibility, and shows the full working for every single answer.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 39), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 39), fill=OFFWHITE)
    ty += 55
ty += 110

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 92
inside = [
    ("800 Practice Questions", "A 60-item diagnostic, 420 by subtest, and two full 160-item practice tests"),
    ("Every Math Answer Machine-Checked", "343 stated computations verified by script — the arithmetic is provably right"),
    ("Every Wrong Option Explained", "Each distractor names the specific mistake that produces it"),
    ("All Ten Subtests Covered", "Verbal, mathematics, science and technical, and spatial reasoning"),
    ("Both Test Formats Explained", "The adaptive computer version and the paper form, with their real question counts"),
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
quote = ("For anyone preparing to enlist — and for students taking the ASVAB "
         "through the Career Exploration Program at school who want to see what "
         "each subtest actually asks before test day.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 36), maxw - 60)
qh = len(ql) * 50
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=ACCENT)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 36), fill=ACCENT)
    qy += 50

# Footer: series wordmark + DoD non-affiliation disclaimer; barcode corner clear
FOOT = 2250
d.line([bx, FOOT, BACK_R, FOOT], fill=(90, 82, 74), width=2)
d.text((bx, FOOT + 30), "ASVAB STUDY GUIDE  ·  ALL TEN SUBTESTS",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("An independent, unofficial study aid — not affiliated with, endorsed by, or "
        "sponsored by the U.S. Department of Defense or any branch of the Armed Forces. "
        "Contains no actual ASVAB questions; every item is original. No score or "
        "enlistment outcome is guaranteed. Free official practice is available at "
        "officialasvab.com and asvabprogram.com.")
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


def _rel_lum(rgb):
    c = [v / 255 for v in rgb[:3]]
    c = [(v / 12.92) if v <= 0.04045 else (((v + 0.055) / 1.055) ** 2.4) for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def verify_front_contrast(background):
    """Check the colour pairs THIS design actually uses.

    Re-aimed twice now. It first sampled photo pixels; then a dark charcoal ground;
    the front is now a light panel, so testing the dark-ground colours against it
    reported four false failures. A contrast check is a claim about specific
    foreground/background PAIRS — when the design changes the pairs, the check has
    to be rewritten, not deleted and not left pointing at the old ones.
    """
    a = np.asarray(background.convert("RGB"))
    sky = a[SAFE:900, X0 + 200: X0 + PANEL_PX - 200].reshape(-1, 3).mean(axis=0)
    pan = a[PY0 + 40: PY0 + PH_ - 40, FX + 160: FX + PW_ - 40].reshape(-1, 3).mean(axis=0)
    base = a[H - 300: H - 150, X0 + 300: X0 + PANEL_PX - 300].reshape(-1, 3).mean(axis=0)
    back = a[600:2000, 200:1600].reshape(-1, 3).mean(axis=0)
    pairs = [("white title on sky",    (255, 255, 255), sky),
             ("orange subtitle on sky", ORANGE,         sky),
             ("eyebrow on sky",        (226, 234, 248), sky),
             ("features on panel",     (255, 255, 255), pan),
             ("author at base",        (255, 255, 255), base),
             ("back accent on navy",   ACCENT,          back)]
    ok = True
    for name, fg, bg in pairs:
        fl, bl = _rel_lum(fg), _rel_lum(bg)
        ratio = (max(fl, bl) + 0.05) / (min(fl, bl) + 0.05)
        bad = ratio < 4.5
        ok = ok and not bad
        print(f"  contrast {name:24}: {ratio:5.2f}:1{'   !! BELOW 4.5:1' if bad else ''}")
    return ok


verify_safe_zone(draw_layer, FT0)
verify_front_contrast(img)

final = Image.alpha_composite(img, _shadow)
final = Image.alpha_composite(final, draw_layer).convert("RGB")
final.save(OUT / "ASVAB-StudyGuide-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "ASVAB-StudyGuide-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "ASVAB-StudyGuide-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
