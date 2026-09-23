"""
Compose the WeldPass CWI Book 1 paperback wrap + eBook front as LIVE, code-drawn
text over the TEXT-FREE welding photo (cover/front-art.png) — exact pixel control
over every KDP safe zone. Same proven approach as the CDL books (text-free AI photo
+ code-composited type), so no AI-baked lettering can trip the KDP bot-scan.

Layout: TOP title block (over the busy factory ceiling, behind a strong scrim) +
BOTTOM author strip; the welder + arc stay the hero in the middle. Steel-blue /
gunmetal palette.

Output: output/CWI-PartA-Cover-Wrap-final.png + .pdf   (full wrap, 300 DPI)
        output/CWI-PartA-Cover-eBook-final.jpg          (1600 x 2560 front)

NOTE: spine width uses PAGE_COUNT. Recompute from the final interior (post
[VERIFY]-strip / any added pages), then re-run, before uploading.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"
BG = ROOT / "cover" / "front-art.png"

# ---- palette (steel-blue / gunmetal) ----
CHAR = (20, 24, 30)          # deep gunmetal-charcoal: back panel / spine / bands
OFFWHITE = (242, 246, 250)
ACCENT = (120, 178, 224)     # cool steel-blue (echoes the welding arc)
MUTED = (150, 162, 176)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 310                       # final interior (Book 2 Part B, 2026-07-01)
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
# Base: charcoal canvas; fit the welding photo to the FRONT panel only.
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
# Charcoal legibility bands over the FRONT photo. The factory ceiling at the
# top is busy, so the top scrim is strong: near-solid behind the whole title
# block, fading out before the welder + arc (the hero). Re-grade up at the
# bottom for the author strip. Back + spine stay solid charcoal.
# =========================================================================
struct = np.zeros((H, W, 4), dtype=np.uint8)
struct[:, :, 0], struct[:, :, 1], struct[:, :, 2] = CHAR
yy = np.arange(H)
# top: soft gradient only — NO solid navy band. Darkens just enough for the
# title to stay legible while the welding photo shows through behind it.
top_a = np.clip((1180 - yy) / 1180, 0, 1) * 200
# bottom: fade from 0 at y=2250 up to 225 at the canvas bottom (author strip).
bot_a = np.clip((yy - 2250) / (H - 2250), 0, 1) * 225
front_a = np.maximum(top_a, bot_a).astype(np.uint8)
struct[:, SPINE_R:, 3] = front_a[:, None]
img = Image.alpha_composite(img, Image.fromarray(struct, "RGBA"))

# Back panel: darkened + blurred welding texture (cohesion with the front),
# a charcoal scrim so text stays crisp, and a soft vignette for a framed feel.
bscale = max(PANEL_PX / src.width, H / src.height)
brs = src.resize((round(src.width * bscale), round(src.height * bscale)), Image.LANCZOS)
_bl = (brs.width - PANEL_PX) // 2
_bt = (brs.height - H) // 2
back_bg = brs.crop((_bl, _bt, _bl + PANEL_PX, _bt + H)).filter(ImageFilter.GaussianBlur(34))
back_bg = ImageEnhance.Brightness(back_bg).enhance(0.34)
back_bg = ImageEnhance.Color(back_bg).enhance(0.65)
img.paste(back_bg, (0, 0))
_bs = np.zeros((H, W, 4), dtype=np.uint8)
_bs[:, :, 0], _bs[:, :, 1], _bs[:, :, 2] = CHAR
_bs[:, :SPINE_L, 3] = 190
img = Image.alpha_composite(img, Image.fromarray(_bs, "RGBA"))
_xx = np.arange(W)[None, :]
_yy = np.arange(H)[:, None]
_va = np.maximum.reduce([
    np.broadcast_to(np.clip((420 - _xx) / 420, 0, 1) * 130, (H, W)),
    np.broadcast_to(np.clip((150 - _yy) / 150, 0, 1) * 110, (H, W)),
    np.broadcast_to(np.clip((_yy - (H - 150)) / 150, 0, 1) * 110, (H, W)),
])
_va[:, SPINE_L:] = 0
_vig = np.zeros((H, W, 4), dtype=np.uint8)
_vig[:, :, 3] = _va.astype(np.uint8)
img = Image.alpha_composite(img, Image.fromarray(_vig, "RGBA"))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

# =========================================================================
# FRONT — top title block
# =========================================================================
INNER = PANEL_PX - 2 * 165            # text width budget inside the front panel
# Eyebrow
f_ban = font("Oswald.ttf", 56)
bw = tw(d, "WELDPASS", f_ban)
centered(d, FRONT_CX, 196, "WELDPASS", f_ban, ACCENT, ls=18)
d.line([FRONT_CX - bw // 2 - 170, 226, FRONT_CX - bw // 2 - 70, 226], fill=ACCENT, width=4)
d.line([FRONT_CX + bw // 2 + 70, 226, FRONT_CX + bw // 2 + 170, 226], fill=ACCENT, width=4)

# Title (auto-fit each line; "STUDY GUIDE 2026" is the longest)
f_t1, s1 = fit_font(d, "Anton-Regular.ttf", "CWI EXAM", INNER, start=300)
f_t2, s2 = fit_font(d, "Anton-Regular.ttf", "STUDY GUIDE 2026", INNER, start=300)
ts = min(s1, s2)
f_title = font("Anton-Regular.ttf", ts)
y1 = 300
centered(d, FRONT_CX, y1, "CWI EXAM", f_title, OFFWHITE)
y2 = y1 + int(ts * 1.02)
centered(d, FRONT_CX, y2, "STUDY GUIDE 2026", f_title, OFFWHITE)

# Subtitle rule + lines
ry = y2 + int(ts * 1.05) + 24
d.line([FRONT_CX - 560, ry, FRONT_CX + 560, ry], fill=ACCENT, width=5)
centered(d, FRONT_CX, ry + 26, "CERTIFIED WELDING INSPECTOR", font("Oswald.ttf", 50), OFFWHITE, ls=5)
centered(d, FRONT_CX, ry + 108, "PART B  ·  PRACTICAL", font("Oswald.ttf", 56), ACCENT, ls=6)

# =========================================================================
# FRONT — bottom strip: value prop + author
# =========================================================================
centered(d, FRONT_CX, 2356, "498 PRACTICE QUESTIONS   ·   3 SIMULATED EXAMS",
         font("Oswald.ttf", 41), ACCENT, ls=2)
ay = 2470
centered(d, FRONT_CX, ay, "COLE BRANDT", font("Oswald.ttf", 82), OFFWHITE, ls=14)
aw = tw(d, "COLE BRANDT", font("Oswald.ttf", 82)) + 14 * len("COLE BRANDT")
d.line([FRONT_CX - aw // 2 - 70, ay + 42, FRONT_CX - aw // 2 - 10, ay + 42], fill=ACCENT, width=4)
d.line([FRONT_CX + aw // 2 + 10, ay + 42, FRONT_CX + aw // 2 + 70, ay + 42], fill=ACCENT, width=4)

# =========================================================================
# SPINE — single rotated line centered in the fold band
# =========================================================================
stxt = "WELDPASS  ·  CWI EXAM STUDY GUIDE 2026  ·  PART B PRACTICAL INSPECTION  ·  COLE BRANDT"
f_spine = font("Oswald.ttf", 38)
tmp = Image.new("RGBA", (2100, 80), (0, 0, 0, 0))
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

# Back header: branded eyebrow + accent rule, echoing the front.
_f_eye = font("Oswald.ttf", 40)
_xe = bx
for _ch in "WELDPASS":
    d.text((_xe, 150), _ch, font=_f_eye, fill=ACCENT)
    _xe += tw(d, _ch, _f_eye) + 12
d.line([bx, 224, BACK_R, 224], fill=(74, 88, 104), width=2)


def check(d, x, y, s=34):
    d.ellipse([x, y, x + s, y + s], outline=ACCENT, width=4)
    d.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=ACCENT, width=5)
    d.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=ACCENT, width=5)


ty = 336
for ln, col in [("PASS CWI PART B", ACCENT), ("WITH CONFIDENCE.", OFFWHITE)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 70), fill=col)
    ty += 86
ty += 26
d.line([bx, ty, bx + 250, ty], fill=ACCENT, width=6)
ty += 92

intro = ("Part B is the hands-on half of the CWI exam — a gauge in your hand, a weld "
         "replica on the desk, and a specification to judge it against. This guide builds "
         "the measure-and-judge habits Part B rewards, with original specimens, a full "
         "sample spec, and worked accept-or-reject reasoning on every problem.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 40), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 40), fill=OFFWHITE)
    ty += 57
ty += 120

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 96
inside = [
    ("498 Practice Items", "Measure-and-judge problems across every Part B skill"),
    ("3 Simulated Part B Exams", "Timed, spec-in-hand dress rehearsals"),
    ("80 Specimen Scenarios", "Read the gauge, then call accept or reject"),
    ("A Full Sample Spec Book", "Practice the lookup method on our own spec"),
    ("60 Rapid-Fire Flashcards", "Fast recall for the night before"),
]
f_it = font("Oswald.ttf", 42)
f_id = font("Oswald.ttf", 33)
for title, desc in inside:
    check(d, bx, ty + 4)
    d.text((bx + 62, ty), title, font=f_it, fill=OFFWHITE)
    ty += 52
    d.text((bx + 62, ty), desc, font=f_id, fill=MUTED)
    ty += 126

ty += 78
quote = ("For welders, fabricators, and QC technicians sitting the AWS Certified "
         "Welding Inspector Part B practical — and anyone who wants the gauge-and-"
         "spec skills to feel automatic.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 37), maxw - 60)
qh = len(ql) * 52
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=ACCENT)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 37), fill=ACCENT)
    qy += 52

# Footer: series wordmark + AWS non-affiliation disclaimer; barcode corner clear
FOOT = 2238
d.line([bx, FOOT, BACK_R, FOOT], fill=(70, 80, 92), width=2)
d.text((bx, FOOT + 30), "THE WELDPASS CWI STUDY SERIES    ·    BOOK 2",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("This book is an independent study aid and is not affiliated with, endorsed by, or "
        "sponsored by the American Welding Society (AWS) or any certifying body. It does not "
        "reproduce any code or standard, and does not guarantee any exam result. Always "
        "consult AWS for current exam requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# Barcode quiet zone: KDP overlays its OWN white-backed barcode in the
# bottom-right of the back, so we draw NO white box — just keep that corner
# clear of text (the disclaimer is wrapped narrow on the left to leave it open).

# =========================================================================
# Composite + save
# =========================================================================
OUT.mkdir(exist_ok=True)
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "CWI-PartB-Practical-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CWI-PartB-Practical-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

# eBook front (crop front panel -> 1600 x 2560)
front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CWI-PartB-Practical-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2560")
