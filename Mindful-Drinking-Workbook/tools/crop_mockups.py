"""
Crop flat artwork out of AI-generated product-mockup renders, and
composite a proper KDP cover.

Problem the AI tool created:
  - The cover + phase openers came back as "product mockups" — artwork shown
    as a physical card on a colored surface with a drop shadow.
  - On the cover, the AI placed the author name on the mockup BACKGROUND
    and added a sage footer band, so a plain crop is incomplete + dirty.

Solution:
  - Cover: crop the cream title-art, trim any trailing sage band, then
    composite onto a clean 1600x2560 cream canvas and re-draw the byline
    in Playfair Display (the mockup's title family).
  - Phase openers: detect the near-black line art via per-row/column dark
    pixel COUNTS (ignores stray specks and shadow edges), crop tight, and
    paste onto a fresh cream canvas with a generous margin.

Usage:
    python3 tools/crop_mockups.py
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = Path(__file__).parent.parent
FONT_PATH = Path("/home/development1/Desktop/kbp/fonts/PlayfairDisplay.ttf")

COVER_W, COVER_H = 1600, 2560
AUTHOR_NAME = "Hannah Beckett"
INK = (45, 45, 45)


def luminance(px) -> float:
    return 0.299 * px[0] + 0.587 * px[1] + 0.114 * px[2]


def sample_background_luma(img: Image.Image) -> float:
    w, h = img.size
    p = 30
    boxes = [(0, 0, p, p), (w - p, 0, w, p), (0, h - p, p, h), (w - p, h - p, w, h)]
    total = count = 0
    for box in boxes:
        for px in img.crop(box).getdata():
            total += luminance(px)
            count += 1
    return total / count


def find_bright_bbox(img: Image.Image, luma_margin: float, inset: int) -> tuple:
    """Bounding box of pixels brighter than background + margin."""
    w, h = img.size
    threshold = sample_background_luma(img) + luma_margin
    px = img.load()
    min_x, min_y, max_x, max_y = w, h, 0, 0
    found = False
    for y in range(h):
        for x in range(w):
            if luminance(px[x, y]) > threshold:
                found = True
                min_x, max_x = min(min_x, x), max(max_x, x)
                min_y, max_y = min(min_y, y), max(max_y, y)
    if not found:
        raise RuntimeError("No bright artwork detected.")
    min_x = min(min_x + inset, max_x)
    min_y = min(min_y + inset, max_y)
    max_x = max(max_x - inset, min_x)
    max_y = max(max_y - inset, min_y)
    return (min_x, min_y, max_x + 1, max_y + 1)


def find_dark_bbox(img: Image.Image, dark_luma: float = 95, min_count: int = 6) -> tuple:
    """Bounding box of the line art, using per-row/column dark-pixel counts.

    dark_luma=95 is critical: a luminance histogram of the mockups shows the
    ink line art sits at luma 0-99 while the card's drop shadow sits at
    100-219. Thresholding at 95 captures the ink and excludes the shadow,
    so the crop never picks up the gray mockup background."""
    w, h = img.size
    px = img.load()
    col_dark = [0] * w
    row_dark = [0] * h
    for y in range(h):
        for x in range(w):
            if luminance(px[x, y]) < dark_luma:
                col_dark[x] += 1
                row_dark[y] += 1
    xs = [x for x in range(w) if col_dark[x] >= min_count]
    ys = [y for y in range(h) if row_dark[y] >= min_count]
    if not xs or not ys:
        raise RuntimeError("No line art detected — adjust dark_luma/min_count.")
    return (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)


def trim_trailing_sage(art: Image.Image, luma_cutoff: float = 200) -> Image.Image:
    """Remove trailing rows whose mean luma is below cutoff (the sage footer
    band). Stops at the first cream row above it."""
    w, h = art.size
    px = art.load()
    last = h
    for y in range(h - 1, -1, -1):
        row_luma = sum(luminance(px[x, y]) for x in range(0, w, 4)) / (w // 4)
        if row_luma < luma_cutoff:
            last = y
        else:
            break
    return art.crop((0, 0, w, last))


def crop_cover() -> None:
    src = PROJECT_ROOT / "cover" / "cover-final-mockup.png"
    dst = PROJECT_ROOT / "cover" / "cover-final.png"
    img = Image.open(src).convert("RGB")

    bbox = find_bright_bbox(img, luma_margin=40, inset=22)
    art = img.crop(bbox)
    art = trim_trailing_sage(art)
    print(f"  cover: title-art {bbox} -> trimmed to {art.size}")

    cream = art.getpixel((8, 8))
    canvas = Image.new("RGB", (COVER_W, COVER_H), cream)

    author_zone_h = 260
    top_margin = 80
    art_zone_h = COVER_H - author_zone_h - top_margin
    aw, ah = art.size
    scale = art_zone_h / ah
    if int(aw * scale) > COVER_W - 160:
        scale = (COVER_W - 160) / aw
    new_w, new_h = int(aw * scale), int(ah * scale)
    art_resized = art.resize((new_w, new_h), Image.LANCZOS)
    canvas.paste(art_resized, ((COVER_W - new_w) // 2, top_margin))

    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(str(FONT_PATH), 66)
    tb = draw.textbbox((0, 0), AUTHOR_NAME, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    author_y = top_margin + new_h + (author_zone_h - th) // 2 - tb[1]
    draw.text(((COVER_W - tw) // 2 - tb[0], author_y), AUTHOR_NAME, fill=INK, font=font)

    canvas.save(dst, "PNG")
    print(f"  cover: wrote {dst} ({canvas.size})")


def crop_opener(n: int) -> None:
    src = PROJECT_ROOT / "illustrations" / f"phase-{n}-opener-mockup.png"
    dst = PROJECT_ROOT / "illustrations" / f"phase-{n}-opener.png"
    img = Image.open(src).convert("RGB")

    dbox = find_dark_bbox(img)
    drawing = img.crop(dbox)
    dw, dh = drawing.size

    sample_x = max(dbox[0] - 25, 0)
    sample_y = max(dbox[1] - 25, 0)
    cream = img.getpixel((sample_x, sample_y))

    margin = int(max(dw, dh) * 0.16)
    canvas = Image.new("RGB", (dw + 2 * margin, dh + 2 * margin), cream)
    canvas.paste(drawing, (margin, margin))
    canvas.save(dst, "PNG")
    print(f"  phase-{n}-opener: line art {dbox} -> {canvas.size}, wrote {dst}")


def main() -> int:
    if not FONT_PATH.exists():
        print(f"Error: font not found at {FONT_PATH}")
        return 1
    print("Compositing cover...")
    crop_cover()
    print("Cropping phase openers...")
    for n in (1, 2, 3):
        crop_opener(n)
    print("Done. Inspect outputs before building.")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
