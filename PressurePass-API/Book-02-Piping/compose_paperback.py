"""
Paperback wrap using the USER-SUPPLIED front cover image (already has baked-in
title/author text) on the FRONT panel, with the SPINE and BACK cover composited
by code in the matching steel-blue / gunmetal style.

Front  = output/ChatGPT Image Jun 25, 2026, 06_05_52 PM.png  (baked text — user's choice)
Spine  = code-drawn, sized to PAGE_COUNT
Back   = code-drawn (headline, What's Inside, AWS non-affiliation disclaimer; barcode corner clear)

Output: output/CWI-PartA-Cover-Wrap-final.pdf + .png   (full wrap, 300 DPI)
        output/CWI-PartA-Cover-eBook-final.jpg          (front image upscaled, 1600x2400)

NOTE: front image is 1024x1536 — it is UPSCALED to print size, so it will be a
little soft at 300 DPI. A higher-res text-free source + compose_cover.py would be
crisper. Spine width uses PAGE_COUNT; re-run if the interior page count changes.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"
FRONT_IMG = OUT / "ChatGPT Image Jun 25, 2026, 06_05_52 PM.png"

# ---- palette (steel-blue / gunmetal; matches the front image's dark industrial look) ----
CHAR = (20, 24, 30)
OFFWHITE = (242, 246, 250)
ACCENT = (120, 178, 224)
MUTED = (150, 162, 176)

# ---- KDP geometry (px @ 300 DPI), 6x9, white paper ----
DPI = 300
PAGE_COUNT = 278
SPINE_IN = PAGE_COUNT * 0.002252
PANEL_PX = round(6.125 * DPI)          # 1838
SPINE_PX = round(SPINE_IN * DPI)
H = round(9.25 * DPI)                  # 2775
SPINE_L = PANEL_PX
SPINE_R = PANEL_PX + SPINE_PX
W = PANEL_PX + SPINE_PX + PANEL_PX
M = 160
BACK_L, BACK_R = M + 20, SPINE_L - 70


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]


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
# Base canvas; paste the user's front image fit to the FRONT panel.
# =========================================================================
img = Image.new("RGBA", (W, H), CHAR + (255,))

src = Image.open(FRONT_IMG).convert("RGB")
scale = max(PANEL_PX / src.width, H / src.height)
rs = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
left = (rs.width - PANEL_PX) // 2
top = (rs.height - H) // 2
front_photo = rs.crop((left, top, left + PANEL_PX, top + H))
front_photo = front_photo.filter(ImageFilter.UnsharpMask(radius=2.0, percent=90, threshold=2))
img.paste(front_photo, (SPINE_R, 0))

# =========================================================================
# BACK panel background: a heavily darkened + blurred welding texture so the
# back feels part of the same cover as the front, then a charcoal scrim so the
# text stays crisp and a soft vignette for a premium framed feel.
# =========================================================================
bscale = max(PANEL_PX / src.width, H / src.height)
brs = src.resize((round(src.width * bscale), round(src.height * bscale)), Image.LANCZOS)
bl = (brs.width - PANEL_PX) // 2
bt = (brs.height - H) // 2
back_bg = brs.crop((bl, bt, bl + PANEL_PX, bt + H))
back_bg = back_bg.filter(ImageFilter.GaussianBlur(34))
back_bg = ImageEnhance.Brightness(back_bg).enhance(0.34)
back_bg = ImageEnhance.Color(back_bg).enhance(0.65)
img.paste(back_bg, (0, 0))

# charcoal scrim over the back panel only (texture shows through ~25%)
scrim = np.zeros((H, W, 4), dtype=np.uint8)
scrim[:, :, 0], scrim[:, :, 1], scrim[:, :, 2] = CHAR
scrim[:, :SPINE_L, 3] = 190
img = Image.alpha_composite(img, Image.fromarray(scrim, "RGBA"))

# soft vignette: darken the outer-left edge and the very top/bottom of the back
xx = np.arange(W)[None, :]
yy = np.arange(H)[:, None]
edge_x = np.clip((420 - xx) / 420, 0, 1) * 130          # left edge
edge_yt = np.clip((150 - yy) / 150, 0, 1) * 110          # top
edge_yb = np.clip((yy - (H - 150)) / 150, 0, 1) * 110     # bottom
va = np.maximum.reduce([np.broadcast_to(edge_x, (H, W)),
                        np.broadcast_to(edge_yt, (H, W)),
                        np.broadcast_to(edge_yb, (H, W))])
va[:, SPINE_L:] = 0                                       # back panel only
vig = np.zeros((H, W, 4), dtype=np.uint8)
vig[:, :, 3] = va.astype(np.uint8)
img = Image.alpha_composite(img, Image.fromarray(vig, "RGBA"))

draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(draw_layer)

# Back header: a small branded eyebrow + accent rule across the text column,
# echoing the front so the two panels read as one design.
f_eye = font("Oswald.ttf", 40)
x = M + 20
for ch in "WELDPASS":
    d.text((x, 150), ch, font=f_eye, fill=ACCENT)
    x += tw(d, ch, f_eye) + 12
d.line([M + 20, 224, SPINE_L - 70, 224], fill=(74, 88, 104), width=2)

# =========================================================================
# SPINE — single rotated line centered in the fold band
# =========================================================================
stxt = "WELDPASS  ·  CWI EXAM STUDY GUIDE 2026  ·  PART A FUNDAMENTALS  ·  MARCUS T. WEBB"
f_spine = font("Oswald.ttf", 38)
tmp = Image.new("RGBA", (2100, 80), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine)
tmp = tmp.crop(tb).rotate(90, expand=True)
SPINE_CLR = round(0.0625 * DPI)
if tmp.width <= SPINE_PX - 2 * SPINE_CLR and SPINE_PX >= 50:
    sx = SPINE_L + (SPINE_PX - tmp.width) // 2
    draw_layer.alpha_composite(tmp, (sx, (H - tmp.height) // 2))
else:
    print(f"  ! spine text {tmp.width}px doesn't fit {SPINE_PX}px band — skipped")

# =========================================================================
# BACK — solid charcoal typographic layout (barcode corner kept clear)
# =========================================================================
bx, maxw = BACK_L, BACK_R - BACK_L


def check(d, x, y, s=34):
    d.ellipse([x, y, x + s, y + s], outline=ACCENT, width=4)
    d.line([x + s * 0.27, y + s * 0.52, x + s * 0.45, y + s * 0.72], fill=ACCENT, width=5)
    d.line([x + s * 0.45, y + s * 0.72, x + s * 0.74, y + s * 0.30], fill=ACCENT, width=5)


ty = 336
for ln, col in [("PASS CWI PART A", ACCENT), ("WITH CONFIDENCE.", OFFWHITE)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 70), fill=col)
    ty += 86
ty += 26
d.line([bx, ty, bx + 250, ty], fill=ACCENT, width=6)
ty += 92

intro = ("Part A is the closed-book half of the CWI exam — pure recall, no code book "
         "to lean on, and the part most candidates underestimate. This guide breaks "
         "every tested fundamental into plain-English lessons, then drills you with "
         "original, exam-realistic questions and fully explained answers.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 40), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 40), fill=OFFWHITE)
    ty += 57
ty += 120

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=ACCENT)
ty += 96
inside = [
    ("495 Practice Questions", "Original questions across every Part A topic"),
    ("3 Full Practice Exams", "Sit them timed and closed-book, like the real day"),
    ("85 Rapid-Fire Flashcards", "Fast recall for the night before"),
    ("Every Tested Topic", "Processes, metallurgy, NDT, symbols, WPS/PQR, math"),
    ("Plain-English Explanations", "The why behind every single answer"),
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
quote = ("For welders, fabricators, and QC technicians preparing for the AWS "
         "Certified Welding Inspector exam — and anyone who learns better from "
         "clear explanations.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 37), maxw - 60)
qh = len(ql) * 52
d.rectangle([bx, ty + 4, bx + 7, ty + qh - 8], fill=ACCENT)
qy = ty
for ln in ql:
    d.text((bx + 44, qy), ln, font=font("Oswald.ttf", 37), fill=ACCENT)
    qy += 52

FOOT = 2238
d.line([bx, FOOT, BACK_R, FOOT], fill=(70, 80, 92), width=2)
d.text((bx, FOOT + 30), "THE WELDPASS CWI STUDY SERIES    ·    BOOK 1",
       font=font("Oswald.ttf", 31), fill=ACCENT)
disc = ("This book is an independent study aid and is not affiliated with, endorsed by, or "
        "sponsored by the American Welding Society (AWS) or any certifying body. It does not "
        "reproduce any code or standard, and does not guarantee any exam result. Always "
        "consult AWS for current exam requirements.")
dy = FOOT + 86
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=MUTED)
    dy += 31

# Barcode quiet zone: KDP overlays its own white-backed barcode bottom-right of
# the back panel — we draw no white box, just keep that corner clear of text.

# =========================================================================
# Composite + save
# =========================================================================
OUT.mkdir(exist_ok=True)
final = Image.alpha_composite(img, draw_layer).convert("RGB")
final.save(OUT / "CWI-PartA-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CWI-PartA-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"wrap: {final.size}  spine: {SPINE_PX}px ({SPINE_IN:.4f}in @ {PAGE_COUNT}pp)")

# eBook front = the user's image upscaled to 1600x2400 (2:3, no crop so baked text is safe)
t = (1600, 2400)
eb = src.resize(t, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.0, percent=90, threshold=2))
eb.save(OUT / "CWI-PartA-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook: 1600x2400 (from user front image)")
