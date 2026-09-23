"""
Passenger paperback wrap — built around the book's OWN portrait cover art.

The user asked for exactly this pattern:
    output/ChatGPT Image Jun 19, 2026, 05_42_37 PM.png
so the FRONT panel IS that artwork, scaled to the panel and used as-is. Its own
type was measured and clears KDP's 0.375in dead-zone once scaled (PASSENGER sits
114/89px in from a 1024-wide source = 0.56/0.44in at print), so nothing has to be
redrawn. Only the SPINE and BACK are composed here, in the same white-panel /
green-band language, so the wrap reads as one piece.

This replaces the flat LANDSCAPE ChatGPT wrap KDP REJECTED 2026-09-16 ("text too
close to the edges"). That art was unfixable by resizing: its baked title sat 5px
from the source's own right edge, so the "R" of PASSENGER was clipped at the wrap
edge (0.000in clear) and the author line sat 0.227in from the bottom. Insetting it
only smeared the clipped letter back into the dead-zone — there is no photo data
behind it. See format_cover.py, now superseded.

Geometry is derived from the interior page count (NOT hardcoded).

Output: output/CDL-Passenger-Cover-Wrap-final.png + .pdf   (full wrap, 300 DPI)
        output/CDL-Passenger-Cover-eBook-final.jpg          (1600 x 2560 front)
        output/CDL-Passenger-Cover-Kindle.jpg               (== eBook front)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"
FRONT_ART = OUT / "ChatGPT Image Jun 19, 2026, 05_42_37 PM.png"

# ---- palette sampled from that artwork so back/spine match it exactly --------
PANEL = (249, 249, 246)        # the art's off-white panel
DARKGREEN = (10, 45, 28)       # "PASSENGER" / body copy
GREEN = (56, 127, 55)          # "ENDORSEMENT" / rules / icons
BANDGREEN = (16, 70, 38)       # footer band + spine
ONBAND = (252, 253, 251)       # text on a green band
MUTED = (92, 112, 97)          # secondary copy

# ---- KDP geometry (px @ 300 DPI), 6x9 trim, derived from page count ----------
DPI = 300
PAGE_COUNT = 112
SPINE_IN = round(PAGE_COUNT * 0.002252, 4)
BLEED_IN, TRIM_W, TRIM_H = 0.125, 6.0, 9.0
PANEL_W_IN = TRIM_W + BLEED_IN
PAGE_H_IN = TRIM_H + 2 * BLEED_IN
WRAP_W_IN = PANEL_W_IN * 2 + SPINE_IN

W, H = round(WRAP_W_IN * DPI), round(PAGE_H_IN * DPI)
SAFE = round(0.375 * DPI)                        # 112 — KDP text dead-zone
SPINE_CLR = round(0.0625 * DPI)                  # 19
SPINE_L = round(PANEL_W_IN * DPI)
SPINE_R = round((PANEL_W_IN + SPINE_IN) * DPI)
M = 180                                          # back-cover text inset (0.6in)
BACK_L, BACK_R = M, SPINE_L - 140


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
# Canvas: white panel + green spine, then the artwork dropped onto the front.
# =========================================================================
img = Image.new("RGB", (W, H), PANEL)
ImageDraw.Draw(img).rectangle([SPINE_L, 0, SPINE_R, H], fill=BANDGREEN)

fw = W - SPINE_R
art = Image.open(FRONT_ART).convert("RGB")
s = H / art.height                                # scale by height, crop width
rs = art.resize((round(art.width * s), H), Image.LANCZOS).filter(
    ImageFilter.UnsharpMask(radius=1.6, percent=105, threshold=2))
cx = (rs.width - fw) // 2
img.paste(rs.crop((cx, 0, cx + fw, H)), (SPINE_R, 0))

layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)


def check(d, x, y0, s=34):
    d.ellipse([x, y0, x + s, y0 + s], outline=GREEN, width=4)
    d.line([x + s * 0.27, y0 + s * 0.52, x + s * 0.45, y0 + s * 0.72], fill=GREEN, width=5)
    d.line([x + s * 0.45, y0 + s * 0.72, x + s * 0.74, y0 + s * 0.30], fill=GREEN, width=5)


# =========================================================================
# SPINE — white text on the green band.
# =========================================================================
stxt = "HAUL PASS  ·  PASSENGER ENDORSEMENT  ·  CDL STUDY GUIDE 2026  ·  WADE CALLOWAY"
f_spine = font("Oswald.ttf", 31)
tmp = Image.new("RGBA", (1900, 70), (0, 0, 0, 0))
td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=ONBAND)
tmp = tmp.crop(td.textbbox((0, 0), stxt, font=f_spine)).rotate(90, expand=True)
layer.alpha_composite(tmp, (SPINE_L + (SPINE_R - SPINE_L - tmp.width) // 2,
                            (H - tmp.height) // 2))

# =========================================================================
# BACK — same white-panel / green-band pattern as the front.
# =========================================================================
BACK_BAND_TOP = 2360
# background, not `layer` — keeps the text mask free of full-bleed graphics
ImageDraw.Draw(img).rectangle([0, BACK_BAND_TOP, SPINE_L - 1, H], fill=BANDGREEN)

bx, maxw = BACK_L, BACK_R - BACK_L
ty = 300
for ln, col in [("PASS YOUR PASSENGER", GREEN), ("ENDORSEMENT TEST.", DARKGREEN)]:
    d.text((bx, ty), ln, font=font("Oswald.ttf", 70), fill=col)
    ty += 88
ty += 22
d.line([bx, ty, bx + 250, ty], fill=GREEN, width=6)
ty += 92

intro = ("Earning your Passenger (P) endorsement opens the door to transit, motorcoach, "
         "and shuttle work. This guide breaks every tested topic into plain-English "
         "lessons — then drills you with original, exam-realistic questions, each answer "
         "explained so you learn why, not just which letter to circle.")
for ln in wrap_lines(d, intro, font("Oswald.ttf", 41), maxw):
    d.text((bx, ty), ln, font=font("Oswald.ttf", 41), fill=DARKGREEN)
    ty += 58
ty += 118

d.text((bx, ty), "WHAT'S INSIDE", font=font("Oswald.ttf", 50), fill=GREEN)
ty += 98
inside = [
    ("250+ Practice Questions", "Original questions, every answer explained"),
    ("3 Full-Length Practice Tests", "Modeled on the format of the real exam"),
    ("Plain-English Lessons", "Loading, baggage, hazards & emergency exits"),
    ("Passenger-Safety Focus", "Mirrors, standees, and special situations"),
    ("Memory Hooks & Traps", "The procedures people most often get wrong"),
]
f_it, f_id = font("Oswald.ttf", 43), font("Oswald.ttf", 34)
for title, desc in inside:
    check(d, bx, ty + 4)
    d.text((bx + 62, ty), title, font=f_it, fill=DARKGREEN)
    ty += 54
    d.text((bx + 62, ty), desc, font=f_id, fill=MUTED)
    ty += 106

ty += 10
quote = ("For first-time applicants, drivers adding P to an existing CDL, and anyone who "
         "learns better from clear explanations than a wall of questions.")
ql = wrap_lines(d, quote, font("Oswald.ttf", 38), maxw - 60)
d.rectangle([bx, ty + 4, bx + 7, ty + len(ql) * 54 - 8], fill=GREEN)
for i, ln in enumerate(ql):
    d.text((bx + 44, ty + i * 54), ln, font=font("Oswald.ttf", 38), fill=DARKGREEN)

# ---- green footer band: series line + disclaimer; barcode corner kept clear --
d.text((bx, BACK_BAND_TOP + 66), "THE HAUL PASS CDL STUDY SERIES    ·    BOOK 4",
       font=font("Oswald.ttf", 31), fill=(150, 205, 150))
disc = ("This book is an independent study aid and is not affiliated with, endorsed by, or "
        "sponsored by any DMV, the FMCSA, AAMVA, or any government agency. It does not "
        "guarantee any exam result. Always consult your state's official CDL manual for "
        "current requirements.")
dy = BACK_BAND_TOP + 122
for ln in wrap_lines(d, disc, font("Oswald.ttf", 23), maxw - 700):
    d.text((bx, dy), ln, font=font("Oswald.ttf", 23), fill=(178, 206, 184))
    dy += 31

# =========================================================================
# Composite + save
# =========================================================================
final = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
final.save(OUT / "CDL-Passenger-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
final.save(OUT / "CDL-Passenger-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))

front = final.crop((SPINE_R, 0, W, H))
t = (1600, 2560)
sc = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * sc), round(front.height * sc)), Image.LANCZOS)
eb = fr.crop(((fr.width - t[0]) // 2, (fr.height - t[1]) // 2,
              (fr.width - t[0]) // 2 + t[0], (fr.height - t[1]) // 2 + t[1]))
eb.save(OUT / "CDL-Passenger-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
eb.save(OUT / "CDL-Passenger-Cover-Kindle.jpg", "JPEG", quality=92, dpi=(DPI, DPI))

# =========================================================================
# Self-verify. The BACK is code-drawn, so `layer`'s alpha is an exact text mask.
# The FRONT is artwork, so its type is measured from pixels: dark copy on the
# white panel (the photo zone and green band are excluded, being graphics).
# =========================================================================
print(f"wrap={final.size}  spine={SPINE_IN}in ({SPINE_R - SPINE_L}px)  @{PAGE_COUNT}pp")

back_ink = np.asarray(layer)[:, :SPINE_L, 3] > 24
ys, xs = np.nonzero(back_ink)
print("BACK (code-drawn text):")
for n, v in [("top", int(ys.min())), ("bottom", int(H - 1 - ys.max())),
             ("left", int(xs.min())), ("right", int(SPINE_L - 1 - xs.max()))]:
    print(f"   {n:7}: {v:4d}px = {v / DPI:.3f} in  {'OK' if v >= SAFE else '** VIOLATION **'}")

flum = np.asarray(final)[:, SPINE_R:].astype(float).mean(axis=2)
PHOTO_BOT = int(H * 0.42)                         # below the artwork's photo + swoosh
band_rows = np.where(flum.mean(axis=1) < 95)[0]
BAND_TOP = int(band_rows[band_rows > H * 0.80].min()) if (band_rows > H * 0.80).any() else H
dark = flum < 110
dark[:PHOTO_BOT] = False
dark[min(BAND_TOP, int(H * 0.775)):] = False      # stop above the bottom swoosh
tys, txs = np.nonzero(dark)
print(f"FRONT (artwork type, panel rows {PHOTO_BOT}-{BAND_TOP}):")
for n, v in [("top", int(tys.min())), ("bottom", int(H - 1 - tys.max())),
             ("left", int(txs.min())), ("right", int(fw - 1 - txs.max()))]:
    print(f"   {n:7}: {v:4d}px = {v / DPI:.3f} in  {'OK' if v >= SAFE else '** CHECK **'}")

sp = np.asarray(layer)[:, SPINE_L:SPINE_R, 3] > 24
cols = np.where(sp.any(axis=0))[0]
if len(cols):
    cl, cr = int(cols.min()), int(SPINE_R - SPINE_L - 1 - cols.max())
    print(f"spine-text clearance L={cl}px R={cr}px (need >= {SPINE_CLR})  "
          f"{'OK' if min(cl, cr) >= SPINE_CLR else '** VIOLATION **'}")
print("eBook: 1600x2560")
