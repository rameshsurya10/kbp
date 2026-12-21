#!/usr/bin/env python3
"""Build KDP A+ Content images for the Plain Pantry Kitchen books.

Every image comes from material already in the book: its own illustrations,
renders of real interior pages, and the eBook cover. Images carry no prose
(A+ text goes in the editor's text fields); tiles carry only a number + label.

Usage:  python3 aplus_images.py [amish|highprotein|prepper ...]
Output: <book>/aplus/*.jpg  plus  <book>/aplus/_contact.jpg for review.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FONTS = ROOT / "fonts"
SCALE = 2            # export at 2x KDP's minimum size for sharpness
PAGE_DPI = 200       # render resolution for interior pages
JPEG_QUALITY = 90

# KDP A+ minimum image sizes (width, height) per module type.
SIZES = {
    "header": (970, 600),      # Standard Image Header With Text
    "overlay": (970, 300),     # Standard Image & Light/Dark Text Overlay
    "square": (300, 300),      # Three Images & Text / Single Image & Highlights
    "four": (220, 220),        # Standard Four Image & Text
    "chart": (150, 300),       # Standard Comparison Chart
}

PALETTE = {"red": "#9c3d2b", "cream": "#faf6ee", "ink": "#2b2119", "walnut": "#6b4a33"}

AMISH = ROOT / "AmishPantry/Book-01-Dry-Mix-Pantry"
HIGHP = ROOT / "HighProtein/Book-01-Budget-High-Protein"
PREP = ROOT / "PrepperPantry/Book-01-Prepper-Pantry-Handbook"


def size(kind: str) -> tuple[int, int]:
    w, h = SIZES[kind]
    return w * SCALE, h * SCALE


def cover_fit(img: Image.Image, target: tuple[int, int], focus_y: float = 0.5) -> Image.Image:
    """Scale to fill target, then crop; focus_y picks the vertical crop centre."""
    tw, th = target
    s = max(tw / img.width, th / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    left = (im.width - tw) // 2
    top = int(max(0, min(im.height - th, focus_y * im.height - th / 2)))
    return im.crop((left, top, left + tw, top + th))


def trim(img: Image.Image, pad: int = 12) -> Image.Image:
    """Crop away the plain white margin around a diagram."""
    from PIL import ImageChops
    rgb = img.convert("RGB")
    box = ImageChops.difference(rgb, Image.new("RGB", rgb.size, "white")).getbbox()
    if not box:
        return img
    left, top, right, bottom = box
    return img.crop((max(0, left - pad), max(0, top - pad),
                     min(img.width, right + pad), min(img.height, bottom + pad)))


def contain(img: Image.Image, target: tuple[int, int], bg: str = "white", pad: float = 0.06) -> Image.Image:
    """Fit the whole image inside target on a plain background."""
    tw, th = target
    iw, ih = int(tw * (1 - 2 * pad)), int(th * (1 - 2 * pad))
    s = min(iw / img.width, ih / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    canvas = Image.new("RGB", target, bg)
    canvas.paste(im, ((tw - im.width) // 2, (th - im.height) // 2), im if im.mode == "RGBA" else None)
    return canvas


def render_page(pdf: Path, page: int) -> Image.Image:
    with tempfile.TemporaryDirectory() as tmp:
        stem = Path(tmp) / "p"
        subprocess.run(["pdftoppm", "-r", str(PAGE_DPI), "-f", str(page), "-l", str(page),
                        "-png", "-singlefile", str(pdf), str(stem)], check=True)
        return Image.open(f"{stem}.png").convert("RGB")


def page_square(pdf: Path, page: int, target: tuple[int, int], top: float = 0.025) -> Image.Image:
    """Top-of-page square crop (title, photo, first lines), trimmed to the text block."""
    im = render_page(pdf, page)
    margin = int(im.width * 0.055)
    side = im.width - 2 * margin
    y0 = int(im.height * top)
    framed = im.crop((margin, y0, margin + side, y0 + side))
    out = framed.resize(target, Image.LANCZOS)
    ImageDraw.Draw(out).rectangle([0, 0, target[0] - 1, target[1] - 1], outline="#d8cfc0", width=2)
    return out


def font(name: str, px: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), px)


def stat_tile(big: str, label: str, target: tuple[int, int]) -> Image.Image:
    """A number + short label tile (no sentences: prose belongs in text fields)."""
    w, h = target
    im = Image.new("RGB", target, PALETTE["cream"])
    d = ImageDraw.Draw(im)
    d.rectangle([14, 14, w - 15, h - 15], outline=PALETTE["red"], width=6)
    f_big = font("PlayfairDisplay.ttf", int(h * 0.30))
    f_lab = font("Montserrat-Bold.ttf", int(h * 0.075))
    d.text((w / 2, h * 0.44), big, font=f_big, fill=PALETTE["red"], anchor="mm")
    d.line([(w * 0.3, h * 0.62), (w * 0.7, h * 0.62)], fill=PALETTE["walnut"], width=3)
    d.text((w / 2, h * 0.73), label, font=f_lab, fill=PALETTE["ink"], anchor="mm")
    return im


def collage(paths: list[Path], target: tuple[int, int], gap: int = 8) -> Image.Image:
    """Side-by-side panels of the book's own recipe illustrations."""
    w, h = target
    n = len(paths)
    pw = (w - gap * (n - 1)) // n
    out = Image.new("RGB", target, "white")
    for i, p in enumerate(paths):
        out.paste(cover_fit(Image.open(p).convert("RGB"), (pw, h)), (i * (pw + gap), 0))
    return out


def chart_thumbs() -> dict[str, Image.Image]:
    covers = {"amish": AMISH / "output/AmishPantry-Book1-Cover-eBook.jpg",
              "highprotein": HIGHP / "output/HighProtein-Book1-Cover-eBook.jpg",
              "prepper": PREP / "output/PrepperPantry-Book1-Cover-eBook.jpg"}
    return {k: contain(Image.open(v).convert("RGB"), size("chart"), pad=0.02) for k, v in covers.items()}


def build_amish() -> dict[str, Image.Image]:
    raw = AMISH / "art/raw"
    pdf = AMISH / "output/AmishPantry-Book1-interior.pdf"
    return {
        "m1-header": cover_fit(Image.open(raw / "aplus-baking-spread.png").convert("RGB"), size("header")),
        "m2-overlay-jarmeals": cover_fit(Image.open(raw / "aplus-jar-meals-row.png").convert("RGB"), size("overlay"), 0.6),
        "m3-overlay-shelf": cover_fit(Image.open(raw / "aplus-pantry-shelf.png").convert("RGB"), size("overlay"), 0.45),
        "m4-page-jarmeal": page_square(pdf, 152, size("square")),
    }


def build_highprotein() -> dict[str, Image.Image]:
    raw = HIGHP / "art/raw"
    pdf = HIGHP / "output/HighProtein-Book1-interior.pdf"
    hero = [raw / "r-honey-garlic-chicken-broccoli-rice-bowls.png",
            raw / "r-lean-beef-kidney-bean-chili.png",
            raw / "r-chickpea-red-lentil-curry-yogurt.png"]
    return {
        "m1-header": collage(hero, size("header")),
        "m2-tile-100": stat_tile("100", "RECIPES", size("square")),
        "m2-tile-25g": stat_tile("25 g+", "PROTEIN PER SERVING", size("square")),
        "m2-tile-0": stat_tile("0", "PROTEIN POWDER", size("square")),
        "m3-page-breakfast": page_square(pdf, 20, size("four")),
        "m3-page-chicken": page_square(pdf, 37, size("four")),
        "m3-page-beef": page_square(pdf, 70, size("four")),
        "m3-page-meatless": page_square(pdf, 101, size("four")),
        "m4-page-glance": page_square(pdf, 133, size("square")),
    }


def build_prepper() -> dict[str, Image.Image]:
    pdf = PREP / "output/PrepperPantry-Book1-interior.pdf"
    dia = PREP / "art/diagrams"
    return {
        "m1-header": cover_fit(Image.open(PREP / "cover/front-art.png").convert("RGB"), size("header")),
        "m2-tile-plan": contain(trim(Image.open(dia / "ladder.png").convert("RGB")), size("square"), pad=0.03),
        "m2-tile-store": contain(trim(Image.open(dia / "bucket.png").convert("RGB")), size("square"), pad=0.03),
        "m2-tile-rotate": contain(trim(Image.open(dia / "shelf.png").convert("RGB")), size("square"), pad=0.03),
        "m3-page-shelflife": page_square(pdf, 25, size("square")),
        "m4-page-nocook": page_square(pdf, 96, size("four")),
        "m4-page-lowwater": page_square(pdf, 65, size("four")),
        "m4-page-beans": page_square(pdf, 99, size("four")),
        "m4-page-bread": page_square(pdf, 135, size("four")),
    }


# --- Marketing banners: ChatGPT text-free scene + real cover + true keyword headline ---
# Scenes live in <book>/aplus/gpt/<key>.png (prompts: docs/APLUS-GPT-PROMPTS-2026-12-08.md).
# Every headline is a keyword phrase that the book's content backs up (docs/APLUS-COPY-2026-12-08.md).
BANNERS = {
    "amish": {"accent": "#9c3d2b", "panel": "#faf6ee",
              "header": ("Homemade Dry Mixes & Meals in a Jar", "120 MIXES  ·  40 JAR MEALS"),
              "banner": ("Old-Fashioned Scratch Cooking", "FROM EVERYDAY PANTRY STAPLES")},
    "highprotein": {"accent": "#9c3d2b", "panel": "#fbf7f0",
                    "header": ("High-Protein Meals on a Budget", "100 RECIPES  ·  25 g+ PROTEIN EACH"),
                    "banner": ("Easy Meal Prep for Beginners", "WEEKNIGHT, SHEET-PAN & FREEZER-FRIENDLY")},
    "prepper": {"accent": "#2f4f4a", "panel": "#f4f1ea",
                "header": ("Long-Term Food Storage, Step by Step", "A FEW DAYS  ·  2 WEEKS  ·  3 MONTHS  ·  UP TO A YEAR"),
                "banner": ("Emergency Pantry Meals", "NO-COOK & LOW-WATER RECIPES FROM SHELF-STABLE STAPLES")},
}
COVERS = {"amish": AMISH / "output/AmishPantry-Book1-Cover-eBook.jpg",
          "highprotein": HIGHP / "output/HighProtein-Book1-Cover-eBook.jpg",
          "prepper": PREP / "output/PrepperPantry-Book1-Cover-eBook.jpg"}


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def fit_text(draw, text, font_name, width, max_lines, start_px):
    """Largest font size (from start_px down) that wraps text into max_lines."""
    px = start_px
    while px > 20:
        fnt = font(font_name, px)
        lines = wrap(draw, text, fnt, width)
        if len(lines) <= max_lines and all(draw.textlength(ln, font=fnt) <= width for ln in lines):
            return fnt, lines
        px -= 4
    return font(font_name, px), wrap(draw, text, font(font_name, px), width)


def fade_panel(scene: Image.Image, color: str, frac: float) -> Image.Image:
    """Left-to-right fade from a solid panel colour into the scene."""
    w, h = scene.size
    panel = Image.new("RGB", scene.size, color)
    mask = Image.new("L", scene.size, 0)
    md = ImageDraw.Draw(mask)
    solid, ramp = int(w * frac * 0.78), int(w * frac * 0.42)
    md.rectangle([0, 0, solid, h], fill=242)
    for x in range(ramp):
        md.line([(solid + x, 0), (solid + x, h)], fill=int(242 * (1 - x / ramp) ** 1.6))
    return Image.composite(panel, scene, mask)


def book_mockup(cover: Path, height: int) -> Image.Image:
    """Flat front cover with a page-edge strip and soft drop shadow (RGBA)."""
    from PIL import ImageFilter
    c = Image.open(cover).convert("RGB")
    c = c.resize((round(c.width * height / c.height), height), Image.LANCZOS)
    edge = max(6, height // 90)
    pad = height // 12
    out = Image.new("RGBA", (c.width + edge + 2 * pad, height + 2 * pad), (0, 0, 0, 0))
    shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([pad + 10, pad + 16, pad + c.width + edge + 10, pad + height + 16], fill=(0, 0, 0, 120))
    out = Image.alpha_composite(out, shadow.filter(ImageFilter.GaussianBlur(pad // 3)))
    ImageDraw.Draw(out).rectangle([pad + c.width, pad + 4, pad + c.width + edge, pad + height - 4], fill=(236, 230, 218, 255))
    out.paste(c, (pad, pad))
    return out


def marketing_image(book: str, kind: str, target: tuple[int, int]) -> Image.Image:
    cfg = BANNERS[book]
    headline, sub = cfg[kind]
    scene = BOOKS[book][0] / "aplus/gpt" / f"{kind}.png"
    if not scene.exists():
        raise FileNotFoundError(f"missing ChatGPT scene: {scene}")
    w, h = target
    frac = 0.50 if kind == "header" else 0.52
    im = fade_panel(cover_fit(Image.open(scene).convert("RGB"), target), cfg["panel"], frac)
    d = ImageDraw.Draw(im)
    x0, text_w = int(w * 0.045), int(w * frac * 0.80)
    if kind == "header":
        fnt, lines = fit_text(d, headline, "PlayfairDisplay.ttf", text_w, 2, int(h * 0.085))
        if fnt.size < h * 0.062:  # too small on two lines: allow a third
            fnt, lines = fit_text(d, headline, "PlayfairDisplay.ttf", text_w, 3, int(h * 0.085))
        y = int(h * 0.07)
    else:
        fnt, lines = fit_text(d, headline, "PlayfairDisplay.ttf", text_w, 2, int(h * 0.17))
        y = int(h * 0.16)
    for ln in lines:
        d.text((x0, y), ln, font=fnt, fill=cfg["accent"])
        y += int(fnt.size * 1.15)
    y += int(fnt.size * 0.22) + int(h * 0.02)  # clear Playfair descenders
    d.rectangle([x0, y, x0 + int(w * 0.08), y + max(4, h // 160)], fill=cfg["accent"])
    y += int(h * 0.035)
    sfnt, slines = fit_text(d, sub, "Montserrat-Bold.ttf", text_w, 2, int(h * (0.032 if kind == "header" else 0.06)))
    for ln in slines:
        d.text((x0, y), ln, font=sfnt, fill=PALETTE["ink"])
        y += int(sfnt.size * 1.4)
    if kind == "header":
        mock = book_mockup(COVERS[book], int(h - y - h * 0.04))
        im.paste(mock, (x0 - mock.height // 14, y - mock.height // 30), mock)
    return im


def build_marketing(name: str) -> dict[str, Image.Image]:
    return {"m0-header-gpt": marketing_image(name, "header", size("header")),
            "m0-banner-gpt": marketing_image(name, "banner", size("overlay"))}


BOOKS = {"amish": (AMISH, build_amish), "highprotein": (HIGHP, build_highprotein), "prepper": (PREP, build_prepper)}


def contact_sheet(images: dict[str, Image.Image], height: int = 300) -> Image.Image:
    thumbs = [im.resize((round(im.width * height / im.height), height)) for im in images.values()]
    sheet = Image.new("RGB", (sum(t.width for t in thumbs) + 10 * len(thumbs), height), "#888888")
    x = 0
    for t in thumbs:
        sheet.paste(t, (x, 0))
        x += t.width + 10
    return sheet


def main(names: list[str]) -> None:
    thumbs = chart_thumbs()
    for name in names or list(BOOKS):
        book_dir, builder = BOOKS[name]
        out = book_dir / "aplus"
        out.mkdir(exist_ok=True)
        images = builder()
        if (book_dir / "aplus/gpt").is_dir():
            images.update(build_marketing(name))
        images.update({f"m5-chart-{k}": v for k, v in thumbs.items()})
        for key, im in images.items():
            im.convert("RGB").save(out / f"{key}.jpg", quality=JPEG_QUALITY)
        contact_sheet(images).save(out / "_contact.jpg", quality=80)
        print(f"{name}: {len(images)} images -> {out}")


if __name__ == "__main__":
    unknown = set(sys.argv[1:]) - BOOKS.keys()
    if unknown:
        sys.exit(f"unknown book(s): {', '.join(sorted(unknown))}; choose from {', '.join(BOOKS)}")
    main(sys.argv[1:])
