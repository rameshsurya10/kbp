"""
Measure the REJECTED Air Brakes wrap against KDP's exact safe zones.

KDP rejected for (1) cover text inside the 0.375in trim safe-zone and
(2) spine text too close to the spine folds (<0.0625in clearance).

This script does NOT change the design. It:
  * draws KDP's trim / 0.375in safe-zone / spine-fold / spine-text guides,
  * auto-detects where the art's actual dark spine band sits (vs where KDP
    will physically fold at px 1837-1934 for a 144pp 6x9 book),
  * measures light-text intrusion into each forbidden border,
  * exports an annotated proof + zoomed crops of every flagged edge.

Output: output/_measure/  (proof.png, crops, and printed numbers)
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
# Default to the rejected wrap; pass a path arg to measure any other wrap PNG.
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "output" / "CDL-AirBrakes-Cover-Wrap-final.png"
TAG = sys.argv[2] if len(sys.argv) > 2 else "rejected"
OUT = ROOT / "output" / "_measure"
OUT.mkdir(parents=True, exist_ok=True)

DPI = 300
W, H = 3772, 2775

# --- KDP geometry (px) ------------------------------------------------------
BLEED = round(0.125 * DPI)          # 37.5 -> 38
SAFE = round(0.375 * DPI)           # 112.5 -> 112  (text dead-zone past trim)
SPINE_CLR = round(0.0625 * DPI)     # 18.75 -> 19   (min text gap each spine side)

# Trim box (final cut), inset BLEED from canvas on all sides:
TRIM_L, TRIM_T, TRIM_R, TRIM_B = BLEED, BLEED, W - BLEED, H - BLEED
# Safe box (no text may cross), inset SAFE further from trim:
SAFE_L, SAFE_T = TRIM_L + SAFE, TRIM_T + SAFE
SAFE_R, SAFE_B = TRIM_R - SAFE, TRIM_B - SAFE
# KDP physical spine folds for 144pp white 6x9:
KDP_SPINE_L, KDP_SPINE_R = 1837, 1934

img = Image.open(SRC).convert("RGB")
if img.size != (W, H):  # tolerate pdftoppm's ±1px rounding by resizing to spec
    img = img.resize((W, H), Image.LANCZOS)
arr = np.asarray(img)
lum = arr.mean(axis=2)  # 0..255


def light_mask(region_lum, thr=170):
    return region_lum > thr


# --- 1) Detect the art's actual dark spine band -----------------------------
# Look in the central third for a tall, consistently-dark vertical strip.
cx0, cx1 = int(W * 0.40), int(W * 0.60)
col_dark = (lum[:, cx0:cx1] < 70).mean(axis=0)  # fraction of each column that is dark
dark_cols = np.where(col_dark > 0.55)[0]
if len(dark_cols):
    art_spine_l = cx0 + dark_cols.min()
    art_spine_r = cx0 + dark_cols.max()
else:
    art_spine_l = art_spine_r = None

# --- 2) Spine text clearance (within KDP fold band) -------------------------
spine_band = lum[:, KDP_SPINE_L:KDP_SPINE_R]
sp_light = light_mask(spine_band)
cols_with_text = np.where(sp_light.any(axis=0))[0]
if len(cols_with_text):
    txt_l = KDP_SPINE_L + cols_with_text.min()
    txt_r = KDP_SPINE_L + cols_with_text.max()
    clr_left = txt_l - KDP_SPINE_L
    clr_right = KDP_SPINE_R - txt_r
else:
    txt_l = txt_r = clr_left = clr_right = None

# --- 3) Light-text intrusion into each safe border --------------------------
def border_intrusion(name, box):
    """box = (x0,y0,x1,y1) of a forbidden border strip; report light-pixel extent."""
    x0, y0, x1, y1 = box
    sub = lum[y0:y1, x0:x1]
    m = light_mask(sub)
    count = int(m.sum())
    if count == 0:
        return name, 0, None
    ys, xs = np.where(m)
    # how DEEP into the dead-zone the text reaches (toward trim edge)
    return name, count, (x0 + xs.min(), y0 + ys.min(), x0 + xs.max(), y0 + ys.max())

# Forbidden border strips = between trim edge and safe line (text dead-zone),
# excluding the spine band so the spine is measured separately.
borders = {
    "TOP    ": (TRIM_L, TRIM_T, TRIM_R, SAFE_T),
    "BOTTOM ": (TRIM_L, SAFE_B, TRIM_R, TRIM_B),
    "LEFT   ": (TRIM_L, TRIM_T, SAFE_L, TRIM_B),
    "RIGHT  ": (SAFE_R, TRIM_T, TRIM_R, TRIM_B),
}
results = [border_intrusion(n, b) for n, b in borders.items()]

# --- 4) Annotated proof -----------------------------------------------------
proof = img.copy()
d = ImageDraw.Draw(proof)
def rect(box, color, w=4): d.rectangle(box, outline=color, width=w)
rect((TRIM_L, TRIM_T, TRIM_R, TRIM_B), (255, 60, 60), 5)        # trim = red
rect((SAFE_L, SAFE_T, SAFE_R, SAFE_B), (60, 230, 60), 5)        # safe = green
# KDP fold lines (cyan) + spine-text clearance lines (magenta)
for x in (KDP_SPINE_L, KDP_SPINE_R):
    d.line((x, 0, x, H), fill=(0, 220, 255), width=4)
for x in (KDP_SPINE_L + SPINE_CLR, KDP_SPINE_R - SPINE_CLR):
    d.line((x, 0, x, H), fill=(255, 0, 220), width=3)
# detected art spine band (yellow dashed-ish)
if art_spine_l is not None:
    for x in (art_spine_l, art_spine_r):
        d.line((x, 0, x, H), fill=(255, 230, 0), width=3)
# highlight detected intrusions
for name, count, bbox in results:
    if bbox:
        d.rectangle(bbox, outline=(255, 140, 0), width=6)
proof.save(OUT / f"proof_{TAG}.png")

# downscaled proof for quick viewing
proof.resize((W // 3, H // 3), Image.LANCZOS).save(OUT / f"proof_{TAG}_small.png")

# --- 5) Zoom crops of each edge band ---------------------------------------
pad = 40
crops = {
    "front_bottom": (KDP_SPINE_R, SAFE_B - 120, W, TRIM_B + pad),
    "back_bottom":  (TRIM_L - 0, SAFE_B - 120, KDP_SPINE_L, TRIM_B + pad),
    "back_left":    (max(0, TRIM_L - pad), TRIM_T, SAFE_L + 120, TRIM_B),
    "front_right":  (SAFE_R - 120, TRIM_T, W, TRIM_B),
    "spine_full":   (KDP_SPINE_L - 80, 0, KDP_SPINE_R + 80, H),
}
for nm, box in crops.items():
    proof.crop(box).save(OUT / f"crop_{TAG}_{nm}.png")

# --- 6) Report --------------------------------------------------------------
def inches(px): return px / DPI
print("=" * 64)
print("KDP SAFE-ZONE MEASUREMENT  —  rejected Air Brakes wrap")
print("=" * 64)
print(f"Canvas {W}x{H}px  |  trim inset {BLEED}px  |  safe-zone {SAFE}px (0.375in)")
print(f"KDP spine folds: x={KDP_SPINE_L}..{KDP_SPINE_R}  "
      f"(width {KDP_SPINE_R-KDP_SPINE_L}px = {inches(KDP_SPINE_R-KDP_SPINE_L):.3f}in)")
print("-" * 64)
print("ART SPINE BAND vs KDP FOLD LINES:")
if art_spine_l is not None:
    print(f"  art dark band : x={art_spine_l}..{art_spine_r} "
          f"(width {art_spine_r-art_spine_l}px)")
    print(f"  offset L      : {art_spine_l-KDP_SPINE_L:+d}px ({inches(art_spine_l-KDP_SPINE_L):+.3f}in)")
    print(f"  offset R      : {art_spine_r-KDP_SPINE_R:+d}px ({inches(art_spine_r-KDP_SPINE_R):+.3f}in)")
else:
    print("  (no dark spine band detected)")
print("-" * 64)
print("SPINE TEXT CLEARANCE (need >= %dpx / 0.0625in each side):" % SPINE_CLR)
if txt_l is not None:
    print(f"  text spans x={txt_l}..{txt_r}")
    flag_l = "  ** VIOLATION **" if clr_left < SPINE_CLR else "  ok"
    flag_r = "  ** VIOLATION **" if clr_right < SPINE_CLR else "  ok"
    print(f"  left  clearance: {clr_left}px ({inches(clr_left):.3f}in){flag_l}")
    print(f"  right clearance: {clr_right}px ({inches(clr_right):.3f}in){flag_r}")
else:
    print("  (no spine text detected)")
print("-" * 64)
print("LIGHT-TEXT INTRUSION INTO 0.375in DEAD-ZONE (any = VIOLATION):")
for name, count, bbox in results:
    if count == 0:
        print(f"  {name}: clean")
    else:
        bx0, by0, bx1, by1 = bbox
        # depth = how far past the safe line the text reaches
        print(f"  {name}: {count} light px  ** VIOLATION **  bbox=({bx0},{by0})-({bx1},{by1})")
print("=" * 64)
print(f"Proof + crops -> {OUT}")
