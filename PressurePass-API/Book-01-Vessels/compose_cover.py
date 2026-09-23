"""
Compose the PressurePass Book 1 (API 510 — Pressure Vessel Inspector Exam Study
Guide) paperback wrap + eBook front cover.

Method: a REAL, text-free, high-resolution stock photo (cover/front-art.png) as
the front hero, with ALL text composited live in code at 300 DPI. No AI-baked
lettering, no external design tool — this avoids the DPI / dead-zone / baked-text
problems that got prior book covers rejected by KDP.

Output: output/API510-Inspector-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/API510-Inspector-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior before upload.
"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"

# ---- palette (safety-orange + charcoal/steel — PressurePass series identity,
#      deliberately distinct from the WeldPass blue/steel palette) ----
CHAR = (23, 21, 19)            # deep warm charcoal (near-black)
STEEL = (52, 48, 44)           # warm steel-gray (mid gradient)
OFFWHITE = (248, 245, 241)
ACCENT = (255, 87, 24)         # safety orange (primary)
GOLD = (255, 176, 59)          # amber (secondary warm highlight)
MUTED = (176, 168, 160)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 483                       # PUBLISH build (tags stripped), locked 2026-07-14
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


def fit_two_word(d, name, w1, w2, maxw, gap_frac=0.55, start=360, floor=140):
    """Fit 'w1 <gap> w2' inside maxw with a deliberate word-gap between the two
    words. Anton is a very condensed display face — drawing "API 510" as one
    string relies on the font's own space glyph, which is nearly invisible at
    large sizes and reads as "API510". Drawing the words separately with an
    explicit gap (a fraction of the point size, so it scales with the type)
    guarantees a visible gap at any size."""
    s = start
    while s > floor:
        f = font(name, s)
        gap = int(s * gap_frac)
        if tw(d, w1, f) + gap + tw(d, w2, f) <= maxw:
            return f, s, gap
        s -= 4
    f = font(name, floor)
    return f, floor, int(floor * gap_frac)


def visual_bbox(d, s, f):
    """Actual rendered glyph bbox (l, t, r, b) relative to a text() call at
    (0, 0). Display fonts like Anton carry a lot of built-in internal leading
    above/below the glyphs, so nominal font.size overstates the visible line
    height — using the real bbox for line-spacing is what keeps stacked lines
    from either overlapping or floating apart."""
    return d.textbbox((0, 0), s, font=f)


def draw_top_aligned(d, cx, y_top, s, f, fill, ls=0):
    """Draw text centered at cx with its VISUAL top at y_top, return the
    visual bottom y so the next line's leading is computed off real pixels."""
    b = visual_bbox(d, s, f)
    centered(d, cx, y_top - b[1], s, f, fill, ls=ls)
    return y_top + (b[3] - b[1])


def seg_top_aligned(d, cx, y_top, segs, f, ls=0):
    plain = "".join(s for s, _ in segs)
    b = visual_bbox(d, plain, f)
    seg_centered(d, cx, y_top - b[1], segs, f, ls=ls)
    return y_top + (b[3] - b[1])


def warm_charcoal_grade(im):
    """Neutralize the blue-hour cast on the hero photo and push it toward the
    series' safety-orange + charcoal/steel identity, without going full
    duotone (keeps it reading as a real photo, not a poster treatment).

    1. Desaturate specifically the blue-hued pixels (the twilight sky is what
       drives the "blue book" read) so they relax toward neutral charcoal
       instead of staying saturated navy.
    2. Apply a warm white-balance shift (R up, B down) across the whole
       frame, which turns the desaturated sky and the cool metal grays into
       warm charcoal/steel rather than blue-gray.
    3. Blend a touch of luminance back in for overall tonal cohesion.

    This is why the swap is a grade, not a hero-photo swap: it keeps the
    literal domed pressure vessel (the on-theme subject) while killing the
    color collision with the sibling WeldPass series' blue/steel covers.
    """
    hsv = np.asarray(im.convert("HSV")).astype(np.float64)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    # PIL hue is 0-255; blue/twilight sky sits around h=165-175
    blue_mask = np.clip(1 - np.abs(h - 168) / 45, 0, 1)
    s_new = np.clip(s * (1 - blue_mask * 0.82), 0, 255)
    hsv2 = np.stack([h, s_new, v], axis=-1).astype(np.uint8)
    warm = np.asarray(Image.fromarray(hsv2, "HSV").convert("RGB")).astype(np.float64)

    warm[..., 0] = np.clip(warm[..., 0] * 1.16 + 10, 0, 255)   # red up
    warm[..., 1] = np.clip(warm[..., 1] * 1.03 + 2, 0, 255)    # green flat-ish
    warm[..., 2] = np.clip(warm[..., 2] * 0.66 - 6, 0, 255)    # blue well down

    gray = warm.mean(axis=2, keepdims=True)
    warm = warm * 0.88 + gray * 0.12                            # settle to charcoal-steel

    return Image.fromarray(np.clip(warm, 0, 255).astype(np.uint8), "RGB")


def check(dr, x, y, s=34):
    dr.ellipse([x, y, x + s, y + s], outline=ACCENT, width=4)
    dr.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=ACCENT, width=5)
    dr.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=ACCENT, width=5)


# =========================================================================
# Generated background: vertical charcoal->steel->charcoal gradient across the
# whole wrap, a soft warm safety-orange glow behind the FRONT title, used only
# where the front-art photo doesn't fully cover (spine + back always show it).
# =========================================================================
yy = np.linspace(0, 1, H)[:, None]
gw = 1 - np.abs(yy - 0.32) / 0.68
gw = np.clip(gw, 0, 1) ** 1.3
base = np.zeros((H, W, 3), dtype=np.float64)
for c in range(3):
    base[:, :, c] = CHAR[c] + (STEEL[c] - CHAR[c]) * gw
bg = base.copy()

Xg, Yg = np.meshgrid(np.arange(W), np.arange(H))
cx_glow, cy_glow = FRONT_CX, 760
r = np.sqrt(((Xg - cx_glow) / 1.15) ** 2 + (Yg - cy_glow) ** 2)
glow = np.clip(1 - r / 1150, 0, 1) ** 2.2
for c in range(3):
    bg[:, :, c] += (ACCENT[c] - bg[:, :, c]) * glow * 0.18

# darken spine + a soft scrim on the back so text stays crisp
bg[:, SPINE_L:SPINE_R, :] *= 0.72
bg[:, :SPINE_L, :] = bg[:, :SPINE_L, :] * 0.86 + np.array(CHAR) * 0.14

# top & bottom vignette bands (title / author legibility on the front)
vtop = np.clip((520 - Yg) / 520, 0, 1) * 0.35
vbot = np.clip((Yg - (H - 520)) / 520, 0, 1) * 0.35
for c in range(3):
    bg[:, :, c] *= (1 - np.maximum(vtop, vbot))

img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

# ---- front hero photo (cover/front-art.png) — real, text-free stock photo ----
FRONT_ART = ROOT / "cover" / "front-art.png"
HAS_PHOTO = FRONT_ART.exists()
if HAS_PHOTO:
    ph = Image.open(FRONT_ART).convert("RGB")
    sc = max(PANEL_PX / ph.width, H / ph.height)
    ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.LANCZOS)
    lft = (ph.width - PANEL_PX) // 2
    tp = (ph.height - H) // 2
    ph = ph.crop((lft, tp, lft + PANEL_PX, tp + H))
    ph = warm_charcoal_grade(ph)
    ph = ImageEnhance.Color(ph).enhance(1.05)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=95, threshold=2))
    # legibility scrims: top block (eyebrow / title / subtitle) and bottom block
    # (value bullets / author). Middle stays clear so the vessel photo reads.
    ov = np.zeros((H, PANEL_PX, 4), dtype=np.uint8)
    ov[:, :, 0], ov[:, :, 1], ov[:, :, 2] = CHAR
    y2 = np.arange(H).astype(np.float64)
    # plateau (full opacity) behind the whole text block, short fade back to the
    # clear photo in between — the earlier single-ramp version faded out exactly
    # where the subtitle / value-bullets sat, killing contrast against the vessel.
    top_v = np.clip((1150 - y2) / 200, 0, 1) * 175
    bot_a = np.clip((y2 - 1950) / 200, 0, 1) * 235
    ov[:, :, 3] = np.clip(np.maximum(top_v, bot_a), 0, 255).astype(np.uint8)[:, None]
    ph = Image.alpha_composite(ph.convert("RGBA"), Image.fromarray(ov, "RGBA"))
    img.paste(ph.convert("RGB"), (SPINE_R, 0))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

INNER = PANEL_PX - 2 * 150

# =========================================================================
# FRONT — eyebrow banner
# =========================================================================
f_eye = font("Oswald.ttf", 50)
ew = sum(tw(d, ch, f_eye) + 14 for ch in "PRESSUREPASS") - 14
centered(d, FRONT_CX, 170, "PRESSUREPASS", f_eye, ACCENT, ls=14)
d.line([FRONT_CX - ew // 2 - 150, 196, FRONT_CX - ew // 2 - 60, 196], fill=ACCENT, width=4)
d.line([FRONT_CX + ew // 2 + 60, 196, FRONT_CX + ew // 2 + 150, 196], fill=ACCENT, width=4)

# =========================================================================
# FRONT — title: API 510 (white) / EXAM STUDY GUIDE 2026-2027 (white + orange)
#         then subtitle: Pressure Vessel Inspector Certification
#
# "API" and "510" are drawn as two separate words with an explicit gap (not
# as one "API 510" string) so the word-space is never lost to Anton's tight
# built-in spacing at large display sizes. Line-to-line leading is computed
# from each line's real rendered bbox (draw_top_aligned/seg_top_aligned)
# rather than nominal font.size, and the title is backed off from its
# max-fit size so it sits with visible air, not edge-to-edge.
# =========================================================================
f_t1, s_t1, gap1 = fit_two_word(d, "Anton-Regular.ttf", "API", "510", INNER,
                                 gap_frac=0.55, start=360, floor=140)
s_t1 = int(s_t1 * 0.90)                # back off from max-fit for breathing room
f_t1 = font("Anton-Regular.ttf", s_t1)
gap1 = int(s_t1 * 0.55)                # explicit word-gap, scales with the type

f_t2, s_t2 = fit_font(d, "Anton-Regular.ttf", "EXAM PREP 2026-2027", INNER, start=190, floor=70)
f_sub, s_sub = fit_font(d, "Oswald.ttf", "PRESSURE VESSEL INSPECTOR CERTIFICATION", INNER, start=64, floor=32)

y = 300
w_api, w_510 = tw(d, "API", f_t1), tw(d, "510", f_t1)
total_w = w_api + gap1 + w_510
b_title = visual_bbox(d, "API 510", f_t1)
x0 = FRONT_CX - total_w // 2
y_draw = y - b_title[1]
d.text((x0, y_draw), "API", font=f_t1, fill=OFFWHITE)
d.text((x0 + w_api + gap1, y_draw), "510", font=f_t1, fill=OFFWHITE)
y = y + (b_title[3] - b_title[1]) + 66     # generous leading before the study-guide line

y = seg_top_aligned(d, FRONT_CX, y, [("EXAM PREP ", OFFWHITE), ("2026-2027", ACCENT)], f_t2)
y += 46
y = draw_top_aligned(d, FRONT_CX, y, "PRESSURE VESSEL INSPECTOR CERTIFICATION", f_sub, GOLD, ls=2)

# =========================================================================
# FRONT — bottom block: value bullets + author
# =========================================================================
bullets = "685 PRACTICE QUESTIONS + 60 FLASHCARDS  ·  FULL CALCULATION WORKSHOP  ·  CLOSED-BOOK + OPEN-BOOK PRACTICE EXAMS"
f_bul = font("Oswald.ttf", 36)
bul_lines = wrap_lines(d, bullets, f_bul, INNER)
by = 2200
for ln in bul_lines:
    centered(d, FRONT_CX, by, ln, f_bul, ACCENT, ls=1)
    by += 50

ay = by + 60
centered(d, FRONT_CX, ay, "COLE BRANDT", font("Oswald.ttf", 82), OFFWHITE, ls=14)
aw = sum(tw(d, ch, font("Oswald.ttf", 82)) + 14 for ch in "COLE BRANDT") - 14
d.line([FRONT_CX - aw // 2 - 70, ay + 44, FRONT_CX - aw // 2 - 10, ay + 44], fill=GOLD, width=4)
d.line([FRONT_CX + aw // 2 + 10, ay + 44, FRONT_CX + aw // 2 + 70, ay + 44], fill=GOLD, width=4)

# =========================================================================
# SPINE — sized to fit with generous clearance from both folds (the #1 KDP
# rejection cause on prior books was spine text too close to the folds).
# =========================================================================
stxt = "API 510 PRESSURE VESSEL INSPECTOR  ·  COLE BRANDT"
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

intro = ("The API 510 exam is structured as a timed, 7.5-hour test: 110 closed-book "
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
    ("685 Practice Questions + 60 Flashcards", "745 practice items — full coverage across every API 510 domain"),
    ("15 Damage Mechanisms", "Corrosion, cracking & metallurgy — deep-dive coverage"),
    ("9-Station Calculation Workshop", "t-min, MAWP, remaining life — worked step by step"),
    ("Navigation Maps — All 10 Reference Docs", "API 510, RP 571/572/576/577/578, ASME V/VIII/IX, PCC-2"),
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
         "API 510 Certified Pressure Vessel Inspector exam — anyone who'd rather "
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
d.text((bx, FOOT + 30), "PRESSUREPASS  ·  BOOK 1 OF 3",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("An independent study aid — not affiliated with, endorsed by, or sponsored by "
        "the American Petroleum Institute (API) or ASME. Reproduces no code or standard "
        "text; teaches by section and clause location only. Always consult the current "
        "official API 510 code and ASME Section VIII for exam requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# =========================================================================
# Composite + save
# =========================================================================
OUT.mkdir(exist_ok=True)
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "API510-Inspector-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "API510-Inspector-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "API510-Inspector-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
