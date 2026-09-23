"""
Compose the PressurePass Book 1 (API 570 — Piping Inspector Exam Study
Guide) paperback wrap + eBook front cover.

Method: a REAL, text-free, high-resolution stock photo (cover/front-art.png) as
the front hero, with ALL text composited live in code at 300 DPI. No AI-baked
lettering, no external design tool — this avoids the DPI / dead-zone / baked-text
problems that got prior book covers rejected by KDP.

Output: output/API570-Inspector-Cover-Wrap-final.png + .pdf  (full wrap, 300 DPI)
        output/API570-Inspector-Cover-eBook-final.jpg          (1600 x 2560 front)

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
PAGE_COUNT = 532                       # PUBLISH build (tags stripped), locked 2026-07-16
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
    words. Anton is a very condensed display face — drawing "API 570" as one
    string relies on the font's own space glyph, which is nearly invisible at
    large sizes and reads as "API570". Drawing the words separately with an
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

# ---- front hero photo (cover/front-art.png): cinematic full-bleed, trade-cover
# style — pipes recede to a vanishing point; off-white text sits directly on the
# image over soft top/bottom scrims (no bars). ---------------------------------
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
    ph = ImageEnhance.Color(ph).enhance(0.90)          # gently desaturate for cinematic mood
    ph = ImageEnhance.Contrast(ph).enhance(1.06)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))
    # soft cinematic scrims (no hard bars): a plateau of darkening behind the top
    # text (eyebrow/tagline/title/subtitle) easing to open image through the
    # vanishing-point middle, and a bottom ramp behind the selling line + author.
    ov = np.zeros((H, PANEL_PX, 4), dtype=np.uint8)
    ov[:, :, 0], ov[:, :, 1], ov[:, :, 2] = CHAR
    yy = np.arange(H).astype(np.float64)
    top_a = np.where(yy <= 900, 190.0, np.clip((1320 - yy) / (1320 - 900), 0, 1) * 190.0)
    bot_a = np.clip((yy - 1980) / (H - 1980), 0, 1) ** 1.1 * 205.0
    base = 34.0                                        # slight overall darken for a unified mood
    ov[:, :, 3] = np.clip(np.maximum.reduce([top_a, bot_a, np.full_like(yy, base)]),
                          0, 255).astype(np.uint8)[:, None]
    ph = Image.alpha_composite(ph.convert("RGBA"), Image.fromarray(ov, "RGBA"))
    img.paste(ph.convert("RGB"), (SPINE_R, 0))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

INNER = PANEL_PX - 2 * 150

# =========================================================================
# FRONT — cinematic trade-cover text (Montserrat), off-white directly on the
# image: small series mark + tagline up top, big tracked title, then subtitle;
# selling line + author anchored at the bottom.
# =========================================================================
# series mark (small)
centered(d, FRONT_CX, 152, "PRESSUREPASS", font("Montserrat-SemiBold.ttf", 33), ACCENT, ls=20)

# tagline (the hook, like the reference cover's top line)
centered(d, FRONT_CX, 250, "NAVIGATE THE CODE  ·  CALCULATE  ·  PASS",
         font("Montserrat-Medium.ttf", 42), OFFWHITE, ls=5)

# big title — API 570 / EXAM PREP, clean tracked Montserrat, two lines
f_big, _s = fit_font(d, "Montserrat-Bold.ttf", "EXAM PREP", INNER, start=300, floor=150)
y = 452
y = draw_top_aligned(d, FRONT_CX, y, "API 570", f_big, OFFWHITE, ls=8)
y += 26
y = draw_top_aligned(d, FRONT_CX, y, "EXAM PREP", f_big, OFFWHITE, ls=8)
y += 54

# thin safety-orange accent rule (brand touch)
d.rectangle([FRONT_CX - 130, y, FRONT_CX + 130, y + 7], fill=ACCENT)
y += 7 + 50

# subtitle + year
f_sub, _s = fit_font(d, "Montserrat-Medium.ttf",
                     "PIPING INSPECTOR CERTIFICATION  ·  2026–2027", INNER, start=48, floor=28)
y = draw_top_aligned(d, FRONT_CX, y, "PIPING INSPECTOR CERTIFICATION  ·  2026–2027",
                     f_sub, GOLD, ls=3)

# lower selling line (small, tasteful — not a bullet bar)
f_sell = font("Montserrat-Medium.ttf", 30)
sell = "685 PRACTICE QUESTIONS  ·  CALCULATION WORKSHOP  ·  2 SIMULATED EXAMS"
sy = 2288
for ln in wrap_lines(d, sell, f_sell, INNER):
    centered(d, FRONT_CX, sy, ln, f_sell, OFFWHITE, ls=2)
    sy += 44

# author
ay = 2474
centered(d, FRONT_CX, ay, "COLE BRANDT", font("Montserrat-SemiBold.ttf", 74), OFFWHITE, ls=16)
aw = sum(tw(d, ch, font("Montserrat-SemiBold.ttf", 74)) + 16 for ch in "COLE BRANDT") - 16
d.line([FRONT_CX - aw // 2 - 74, ay + 40, FRONT_CX - aw // 2 - 14, ay + 40], fill=ACCENT, width=4)
d.line([FRONT_CX + aw // 2 + 14, ay + 40, FRONT_CX + aw // 2 + 74, ay + 40], fill=ACCENT, width=4)

# =========================================================================
# SPINE — sized to fit with generous clearance from both folds (the #1 KDP
# rejection cause on prior books was spine text too close to the folds).
# =========================================================================
stxt = "API 570 PIPING INSPECTOR  ·  COLE BRANDT"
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

intro = ("The API 570 exam is structured as a timed, 7.5-hour test: 110 closed-book "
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
    ("685 Practice Questions + 60 Flashcards", "745 practice items — full coverage across every API 570 domain"),
    ("15 Damage Mechanisms", "Corrosion, cracking & metallurgy — deep-dive coverage"),
    ("9-Station Calculation Workshop", "t-min, MAWP, remaining life — worked step by step"),
    ("Navigation Maps — All 11 Reference Docs", "API 570, RP 571/574/576/577/578, ASME V/IX, B16.5, B31.3, PCC-2"),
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
         "API 570 Piping Inspector exam — anyone who'd rather "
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
        "official API 570 code and ASME B31.3 for exam requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# =========================================================================
# Composite + save
# =========================================================================
OUT.mkdir(exist_ok=True)
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "API570-Inspector-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "API570-Inspector-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "API570-Inspector-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
