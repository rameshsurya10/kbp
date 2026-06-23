"""
FORMAT-ONLY: take the user's finished School Bus cover image and fit it to
KDP's exact print spec. Does NOT change the design — only resizes to the
required pixel dimensions (derived from the interior page count, not
hardcoded) and exports the print PDF + a derived Kindle front.

Input : output/ChatGPT Image Jun 20, 2026, 11_45_26 AM.png  (user's wrap art)
Output: output/CDL-SchoolBus-Cover-Wrap-final.{png,pdf}  (full wrap @ 300 DPI)
        output/CDL-SchoolBus-Cover-eBook-final.jpg          (1600 x 2560 front)
"""
from pathlib import Path
from PIL import Image, ImageFilter

OUT = Path(__file__).parent / "output"
SRC = OUT / "ChatGPT Image Jun 20, 2026, 11_45_26 AM.png"

# --- KDP geometry (mirrors generate_cover.py so the spine matches the book) ---
DPI = 300
PAGE_COUNT = 118                       # interior page count (= CDL-SchoolBus-KDP.pdf)
SPINE_IN = round(PAGE_COUNT * 0.002252, 4)   # white paper: 0.002252 in/page
BLEED, TRIM_W, TRIM_H = 0.125, 6.0, 9.0
PANEL_W = TRIM_W + BLEED               # 6.125in (one outer bleed edge)
PAGE_H = TRIM_H + 2 * BLEED            # 9.25in
WRAP_W = PANEL_W * 2 + SPINE_IN        # back + spine + front
W, H = round(WRAP_W * DPI), round(PAGE_H * DPI)

im = Image.open(SRC).convert("RGB")
# Resize to the exact canvas (preserves ALL content; no crop, slight fit).
wrap = im.resize((W, H), Image.LANCZOS)
wrap = wrap.filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2))
wrap.save(OUT / "CDL-SchoolBus-Cover-Wrap-final.png", "PNG", dpi=(DPI, DPI))
wrap.save(OUT / "CDL-SchoolBus-Cover-Wrap-final.pdf", "PDF", resolution=float(DPI))
print(f"spine {SPINE_IN}in ({PAGE_COUNT}pp)  ->  wrap {wrap.size}  "
      f"({WRAP_W:.3f} x {PAGE_H:.3f} in @{DPI}dpi)")

# Kindle front: crop the front (right) panel of the wrap, fit to 1600x2560.
front_x0 = round((PANEL_W + SPINE_IN) / WRAP_W * W)   # spine_right boundary
front = wrap.crop((front_x0, 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(
    OUT / "CDL-SchoolBus-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(DPI, DPI))
print("eBook -> (1600, 2560)")
