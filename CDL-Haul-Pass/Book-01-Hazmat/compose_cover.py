"""
Compose the Doubles & Triples paperback wrap + eBook front as LIVE, code-drawn
text on the text-free doubles-truck photo — exact pixel control over every KDP
safe zone. Same proven approach as the rebuilt Book 2 (text-free AI photo +
code-composited type), so no AI-baked lettering can trip the KDP bot-scan.

Layout (per series pick): TOP title block + BOTTOM author strip, truck clear in
the middle. Violet/plum palette (distinct from Books 1-5). The photo is fit to
the FRONT panel so the whole rig shows (not cover-fit across the wrap).

Output: output/CDL-Hazmat-Cover-Wrap-final.png + .pdf   (full wrap, 300 DPI)
        output/CDL-Hazmat-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior (post
[VERIFY]-strip), then re-run, before uploading.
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
BG = ROOT / "cover" / "front-art.png"

# ---- palette (violet / plum; SILVER var keeps the template name = lilac accent) ----
CHAR = (24, 26, 30)         # deep charcoal: back panel / spine / title+author bands
OFFWHITE = (245, 243, 240)
SILVER = (240, 154, 52)     # hazmat amber accent (eyebrow, rules) - echoes the placard striping
MUTED = (170, 168, 163)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 206                       # from built interior CDL-Hazmat-KDP.pdf
SPINE_IN = PAGE_COUNT * 0.002252       # white paper: in/page
PANEL_PX = round(6.125 * DPI)          # trim 6in + one 0.125in outer bleed = 1838
SPINE_PX = round(SPINE_IN * DPI)
H = round(9.25 * DPI)                  # 9in trim + 2*0.125 bleed = 2775
SPINE_L = PANEL_PX
SPINE_R = PANEL_PX + SPINE_PX
W = PANEL_PX + SPINE_PX + PANEL_PX
M = 160                                # 0.533in text-safe margin from canvas edge
SAFE_B = H - M
FRONT_CX = SPINE_R + PANEL_PX // 2
BACK_L, BACK_R = M + 20, SPINE_L - 70  # keep back text clear of the spine fold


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


def fit_font(d, name, text, maxw, start=240, floor=70):
    """Largest size (<= start) at which `text` fits within maxw."""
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
# Base: charcoal canvas; fit the truck photo to the FRONT panel only.
# =========================================================================
img = Image.new("RGBA", (W, H), CHAR + (255,))

src = Image.open(BG).convert("RGB")
scale = max(PANEL_PX / src.width, H / src.height)
rs = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
left = (rs.width - PANEL_PX) // 2
top = (rs.height - H) // 2
front_photo = rs.crop((left, top, left + PANEL_PX, top + H))
front_photo = front_photo.filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2))
img.paste(front_photo, (SPINE_R, 0))

# =========================================================================
# Charcoal legibility bands over the FRONT photo: solid at top (title block)
# fading out by mid; re-grading up at the bottom (author strip). Back + spine
# stay solid charcoal (painted by the base canvas; photo only on front).
# =========================================================================
struct = np.zeros((H, W, 4), dtype=np.uint8)
struct[:, :, 0], struct[:, :, 1], struct[:, :, 2] = CHAR
yy = np.arange(H)
# top: solid only behind the title block (to y=760), then a soft fade to 0 by
# y=1080 — kept short so the truck stays the hero below it.
# This photo is brighter through the title zone than the Doubles art, so the
# top scrim holds full opacity further down before fading.
# Adaptive grad instead of a solid black band: darken each row only as much
# as the photo under the type actually demands, blurred so there is no seam.
# target_lum 78 because the amber eyebrow (SILVER) is mid-luminance and needs a
# darker ground than the offwhite title to clear WCAG 3:1 for large text.
top_a = adaptive_top_alpha(np.asarray(front_photo), H, CHAR,
                           title_bot=1250, grad_end=1700, target_lum=78.0) * 255
# bottom: gentle fade from 0 at y=2360 up to 210 at the canvas bottom (author).
# bottom: starts higher and goes darker than the Doubles art so the trailer
# manufacturer's name in this photo is suppressed behind the author strip.
bot_a = np.clip((yy - 2150) / (2600 - 2150), 0, 1) * 238
front_a = np.maximum(top_a, bot_a).astype(np.uint8)
struct[:, SPINE_R:, 3] = front_a[:, None]
img = Image.alpha_composite(img, Image.fromarray(struct, "RGBA"))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

# =========================================================================
# FRONT — top title block
# =========================================================================
INNER = PANEL_PX - 2 * 175           # text width budget inside the front panel
# Eyebrow
f_ban = font("Oswald.ttf", 64)
bw = tw(d, "HAUL PASS", f_ban)
centered(d, FRONT_CX, 212, "HAUL PASS", f_ban, SILVER, ls=16)
d.line([FRONT_CX - bw // 2 - 150, 246, FRONT_CX - bw // 2 - 60, 246], fill=SILVER, width=4)
d.line([FRONT_CX + bw // 2 + 60, 246, FRONT_CX + bw // 2 + 150, 246], fill=SILVER, width=4)

# Title (auto-fit each line to the panel width; "DOUBLES & TRIPLES" is the longest)
f_t1, s1 = fit_font(d, "Anton-Regular.ttf", "HAZMAT", INNER, start=210)
f_t2, s2 = fit_font(d, "Anton-Regular.ttf", "ENDORSEMENT", INNER, start=210)
ts = min(s1, s2)                     # uniform title size for both lines
f_title = font("Anton-Regular.ttf", ts)
y1 = 338
centered(d, FRONT_CX, y1, "HAZMAT", f_title, OFFWHITE)
y2 = y1 + int(ts * 1.02)
centered(d, FRONT_CX, y2, "ENDORSEMENT", f_title, OFFWHITE)

# Subtitle rule + lines
ry = y2 + int(ts * 1.05) + 26
d.line([FRONT_CX - 540, ry, FRONT_CX + 540, ry], fill=SILVER, width=5)
centered(d, FRONT_CX, ry + 28, "CDL STUDY GUIDE 2026", font("Oswald.ttf", 60), OFFWHITE, ls=8)
centered(d, FRONT_CX, ry + 122, "350+ PRACTICE QUESTIONS   ·   3 FULL-LENGTH TESTS",
         font("Oswald.ttf", 39), SILVER, ls=2)

# =========================================================================
# FRONT — bottom author strip
# =========================================================================
ay = 2486
centered(d, FRONT_CX, ay, "WADE CALLOWAY", font("Oswald.ttf", 86), OFFWHITE, ls=14)
aw = tw(d, "WADE CALLOWAY", font("Oswald.ttf", 86)) + 14 * len("WADE CALLOWAY")
d.line([FRONT_CX - aw // 2 - 70, ay + 44, FRONT_CX - aw // 2 - 10, ay + 44], fill=SILVER, width=4)
d.line([FRONT_CX + aw // 2 + 10, ay + 44, FRONT_CX + aw // 2 + 70, ay + 44], fill=SILVER, width=4)

# =========================================================================
# SPINE — single rotated line centered in the fold band
# =========================================================================
stxt = "HAUL PASS  ·  HAZMAT ENDORSEMENT  ·  CDL STUDY GUIDE 2026  ·  WADE CALLOWAY"
f_spine = font("Oswald.ttf", 38)
tmp = Image.new("RGBA", (1900, 80), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine)
tmp = tmp.crop(tb).rotate(90, expand=True)
# Only draw spine text if it clears KDP's 0.0625in (19px) gap each fold side.
SPINE_CLR = round(0.0625 * DPI)
if tmp.width <= SPINE_PX - 2 * SPINE_CLR and SPINE_PX >= 50:
    sx = SPINE_L + (SPINE_PX - tmp.width) // 2
    draw_layer.alpha_composite(tmp, (sx, (H - tmp.height) // 2))

# =========================================================================
# BACK — solid charcoal typographic layout (barcode corner kept clear)
# =========================================================================
bx, maxw = BACK_L, BACK_R - BACK_L


def check(d, x, y, s=34):
    d.ellipse([x, y, x + s, y + s], outline=SILVER, width=4)
    d.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=SILVER, width=5)
    d.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=SILVER, width=5)


ty = 300
for ln, col in [("PASS THE HAZMAT", SILVER), ("ENDORSEMENT WITH", OFFWHITE),
                ("CONFIDENCE.", OFFWHITE)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 70), fill=col)
    ty += 86
ty += 26
d.line([bx, ty, bx + 250, ty], fill=SILVER, width=6)
ty += 92

intro = ("The Hazmat endorsement is the one the written test punishes hardest — "
         "placards, shipping papers, segregation tables, and the rules for what "
         "may ride beside what. This guide breaks every tested topic into "
         "plain-English lessons, then drills you with original, exam-realistic "
         "questions and explained answers.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 40), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 40), fill=OFFWHITE)
    ty += 57
ty += 120

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=SILVER)
ty += 96
inside = [
    ("350+ Practice Questions", "Original questions modeled on the real CDL exam"),
    ("3 Full-Length Practice Tests", "Sit the whole thing under real conditions"),
    ("Plain-English Explanations", "Learn the “why” behind every answer"),
    ("Every Tested Topic", "Placards, the Hazmat Table, shipping papers & loading"),
    ("Memory Hooks & Traps", "The facts people miss, made easy to recall"),
]
f_it = font("Oswald.ttf", 42)
f_id = font("Oswald.ttf", 33)
for title, desc in inside:
    check(d, bx, ty + 4)
    d.text((bx + 62, ty), title, font=f_it, fill=OFFWHITE)
    ty += 52
    d.text((bx + 62, ty), desc, font=f_id, fill=MUTED)
    ty += 106

ty += 6
quote = ("For first-time applicants, drivers retesting, and anyone who learns "
         "better from clear explanations than from a wall of questions.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 37), maxw - 60)
qh = len(ql) * 52
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=SILVER)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 37), fill=SILVER)
    qy += 52

# Footer: series wordmark + disclaimer; barcode corner kept clear of text
FOOT = 2238
d.line([bx, FOOT, BACK_R, FOOT], fill=(70, 80, 92), width=2)
d.text((bx, FOOT + 30), "THE HAUL PASS CDL STUDY SERIES    ·    BOOK 1",
       font=font("Oswald.ttf", 31), fill=SILVER)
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
OUT.mkdir(exist_ok=True)
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "CDL-Hazmat-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CDL-Hazmat-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

# eBook front (crop front panel -> 1600 x 2560)
front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CDL-Hazmat-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
