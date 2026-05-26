"""
Cover build for *Calm the Chaos* — direct GPT image conversion.

Source art (text baked in by ChatGPT):
  - cover/wrap-source.png   (full paperback wrap: back + spine + front)
  - cover/ebook-source.png  (Kindle front)

Output:
  - output/Calm-the-Chaos-Cover-Wrap.pdf   (12.561 x 9.25 in @ 300 DPI)
  - output/Calm-the-Chaos-Cover-eBook.jpg  (1600 x 2560 px RGB)

KDP geometry is derived from the actual interior PDF (output/Calm-the-Chaos-KDP.pdf):
6 x 9 trim, 138 pages, B&W on white paper.

The source images are letterbox-wider than KDP's required wrap/eBook aspect.
Each is centered-cropped horizontally to the exact target aspect, then resized
with LANCZOS so the baked-in spine and focal subject stay centered.
"""

from pathlib import Path

from PIL import Image, ImageDraw

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
OUTPUT_DIR = PROJECT_ROOT / "output"

WRAP_SRC = COVER_DIR / "wrap-source.png"
EBOOK_SRC = COVER_DIR / "ebook-source.png"

# KDP paperback geometry (from interior PDF specs).
TRIM_W, TRIM_H = 6.0, 9.0
BLEED = 0.125
PAGE_COUNT = 138
PAPER_THICKNESS = 0.002252           # white paper, B&W
SPINE_W = PAGE_COUNT * PAPER_THICKNESS

PANEL_W = TRIM_W + BLEED             # 6.125 in (outer bleed on one side)
WRAP_W_IN = PANEL_W * 2 + SPINE_W    # 12.5608 in
WRAP_H_IN = TRIM_H + 2 * BLEED       # 9.25 in

DPI = 300
WRAP_W_PX = round(WRAP_W_IN * DPI)   # 3768
WRAP_H_PX = round(WRAP_H_IN * DPI)   # 2775

EBOOK_W, EBOOK_H = 1600, 2560        # Kindle spec, aspect 0.625

# The GPT wrap source has a fake ISBN + barcode baked into the lower-right of
# the back panel. KDP rejects fake-barcode placeholders and auto-places its own
# barcode in a 2 x 1.2 inch zone at 0.25" from the spine + 0.25" from the
# bottom trim. The bbox below covers that zone in source-image coordinates
# (1536 x 1024) and is painted pure white so KDP's auto-barcode prints cleanly
# on the same area the fake one occupied.
BARCODE_MASK_BBOX = (502, 850, 724, 982)   # (x0, y0, x1, y1) in source px


def fit_to_aspect(img: Image.Image, target_aspect: float) -> Image.Image:
    """Center-crop `img` so its aspect equals `target_aspect`. Crops the long
    axis; the short axis is untouched. Used so the baked-in spine stays
    horizontally centered and the focal subject is not shifted."""
    src_w, src_h = img.size
    src_aspect = src_w / src_h
    if abs(src_aspect - target_aspect) < 1e-4:
        return img
    if src_aspect > target_aspect:
        new_w = round(src_h * target_aspect)
        left = (src_w - new_w) // 2
        return img.crop((left, 0, left + new_w, src_h))
    new_h = round(src_w / target_aspect)
    top = (src_h - new_h) // 2
    return img.crop((0, top, src_w, top + new_h))


def build_paperback_cover() -> None:
    img = Image.open(WRAP_SRC).convert("RGB")
    ImageDraw.Draw(img).rectangle(BARCODE_MASK_BBOX, fill="white")
    img = fit_to_aspect(img, WRAP_W_IN / WRAP_H_IN)
    img = img.resize((WRAP_W_PX, WRAP_H_PX), Image.LANCZOS)
    out = OUTPUT_DIR / "Calm-the-Chaos-Cover-Wrap.pdf"
    img.save(out, "PDF", resolution=float(DPI))
    print(f"  Paperback cover: {out}")
    print(f"    wrap {WRAP_W_IN:.4f} x {WRAP_H_IN} in  |  spine {SPINE_W:.4f} in"
          f"  |  {WRAP_W_PX} x {WRAP_H_PX} px @ {DPI} DPI")


def build_ebook_cover() -> None:
    img = Image.open(EBOOK_SRC).convert("RGB")
    img = fit_to_aspect(img, EBOOK_W / EBOOK_H)
    img = img.resize((EBOOK_W, EBOOK_H), Image.LANCZOS)
    out = OUTPUT_DIR / "Calm-the-Chaos-Cover-eBook.jpg"
    img.save(out, "JPEG", quality=92, optimize=True)
    print(f"  eBook cover: {out}  ({EBOOK_W} x {EBOOK_H} px)")


if __name__ == "__main__":
    for src in (WRAP_SRC, EBOOK_SRC):
        if not src.exists():
            raise SystemExit(f"Missing source: {src}")
    OUTPUT_DIR.mkdir(exist_ok=True)
    print("Building covers...")
    build_paperback_cover()
    build_ebook_cover()
    print("Done.")
