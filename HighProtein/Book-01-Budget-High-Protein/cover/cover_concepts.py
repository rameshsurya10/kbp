"""Front cover for The Budget High-Protein Cookbook (concept D layout on the ChatGPT cover art).

All art is the user's own generated watercolors in art/raw/; every word is drawn live.
Copy rules (account posture): no superlatives, no "tested", never claims an Amish author,
counts are the true book counts (120 mixes + 40 jar meals, always as two numbers).

    python3 cover/cover_concepts.py      # cover/concepts/concept-{A,B,C}.png + -150px.png + sheet
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BOOK = Path(__file__).resolve().parent.parent
ART = BOOK / "art" / "raw"
FONTS = BOOK.parent.parent / "fonts"
OUT = Path(__file__).resolve().parent / "concepts"

TW, TH = 2550, 3300                     # 8.5 x 11 in at 300 DPI (trim)
MARGIN = round(0.5 * 300)               # live text stays 0.5 in inside trim (KDP min 0.25)

RED = (152, 38, 34)                     # barn red
CREAM = (250, 243, 226)
BUTTER = (243, 196, 72)
INK = (52, 36, 28)
SAGE = (118, 140, 98)

TITLE_TOP, TITLE_MAIN, TITLE_END = "The Budget", "HIGH-PROTEIN", "Cookbook"
SUBTITLE = "100 Filling Recipes with 25+ Grams of Protein Per Serving from Everyday Grocery Staples"
AUTHOR = "RUTH ANN HARLOW"
BADGE = ("25g+", "PROTEIN", "IN EVERY RECIPE")   # true: lowest recipe is 27 g (USDA-computed)


def font(name: str, size: int, var: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if var:
        try:
            f.set_variation_by_name(var)
        except (OSError, ValueError):
            pass                                    # static font: keep its own weight
    return f


def serif(size, var="Black"):
    return font("PlayfairDisplay.ttf", size, var)


def serif_it(size):
    return font("PlayfairDisplay-Italic.ttf", size, "Bold Italic")


def sans(size, weight="Montserrat-Bold.ttf"):
    return font(weight, size)


def fit(text, maker, max_w, start):
    s = start
    while s > 20 and ImageDraw.Draw(Image.new("L", (1, 1))).textlength(text, font=maker(s)) > max_w:
        s -= 4
    return maker(s)


def cover_crop(path: Path, w: int, h: int, focus_y: float = 0.5) -> Image.Image:
    im = Image.open(path).convert("RGB")
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = round((im.height - h) * focus_y)
    return im.crop((x, y, x + w, y + h))


def centered(d: ImageDraw.ImageDraw, y: int, text: str, f, fill, x0=0, x1=TW, shadow=None):
    w = d.textlength(text, font=f)
    x = x0 + (x1 - x0 - w) / 2
    if shadow:
        d.text((x + 4, y + 5), text, font=f, fill=shadow)
    d.text((x, y), text, font=f, fill=fill)
    bbox = d.textbbox((x, y), text, font=f)
    return bbox[3]


def wrap(text: str, f, max_w: int) -> list[str]:
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def badge(im: Image.Image, cx: int, cy: int, r: int):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r + 10, cy - r + 14, cx + r + 10, cy + r + 14), fill=(0, 0, 0, 90) if im.mode == "RGBA" else (90, 60, 40))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=BUTTER, outline=RED, width=14)
    d.ellipse((cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34), outline=RED, width=5)
    num = fit(BADGE[0], serif, round(r * 1.45), round(r * 0.78))      # long badge text ("25g+") shrinks to fit
    y = centered(d, cy - round(r * 0.66), BADGE[0], num, RED, cx - r, cx + r)
    y = centered(d, y + 6, BADGE[1], sans(round(r * 0.2), "Montserrat-Black.ttf"), INK, cx - r, cx + r)
    centered(d, y + 14, BADGE[2], sans(round(r * 0.13)), RED, cx - r, cx + r)


def title_block(d, y, colour, main_colour, shadow=None):
    """The three-line title; returns the y below it."""
    w = TW - 2 * MARGIN - 40
    y = centered(d, y, TITLE_TOP, fit(TITLE_TOP, serif_it, w * 0.7, 190), colour, shadow=shadow) + 10
    y = centered(d, y, TITLE_MAIN, fit(TITLE_MAIN, serif, w, 330), main_colour, shadow=shadow) + 6
    return centered(d, y, TITLE_END, fit(TITLE_END, serif_it, w * 0.6, 210), colour, shadow=shadow)


def subtitle_band(im, y, h, fill=RED, text=CREAM):
    d = ImageDraw.Draw(im)
    d.rectangle((0, y, TW, y + h), fill=fill)
    d.rectangle((0, y + 16, TW, y + 22), fill=BUTTER)
    d.rectangle((0, y + h - 22, TW, y + h - 16), fill=BUTTER)
    f = sans(78, "Montserrat-Bold.ttf")
    lines = wrap(SUBTITLE.upper(), f, TW - 2 * MARGIN - 80)
    lh = 98
    ty = y + (h - lh * len(lines)) // 2
    for line in lines:
        centered(d, ty, line, f, text)
        ty += lh


def author_strip(im, y, h, fill=CREAM, text=RED):
    d = ImageDraw.Draw(im)
    d.rectangle((0, y, TW, TH), fill=fill)
    centered(d, y + (h - 110) // 2, AUTHOR, sans(110, "Montserrat-Bold.ttf"), text)


def fade(im: Image.Image, top: int, bottom: int, colour=CREAM):
    """Cream wash from the top edge down to `bottom`, solid until `top`."""
    mask = Image.new("L", (TW, TH), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle((0, 0, TW, top), fill=255)
    for y in range(top, bottom):
        md.line((0, y, TW, y), fill=round(255 * (1 - (y - top) / (bottom - top)) ** 1.6))
    im.paste(Image.new("RGB", (TW, TH), colour), (0, 0), mask)


def concept_a() -> Image.Image:
    """Jar-meal window art full bleed, cream title wash, red subtitle band, gold badge."""
    im = cover_crop(ART / "ch09-jar-meals.png", TW, TH, focus_y=0.75)
    fade(im, 1150, 1650)
    d = ImageDraw.Draw(im)
    title_block(d, MARGIN + 30, INK, RED)
    subtitle_band(im, TH - 820, 380)
    author_strip(im, TH - 440, 440)
    badge(im, TW - MARGIN - 300, 1950, 300)
    return im


def concept_b() -> Image.Image:
    """Pantry-shelf art; solid barn-red title block, cream type, gold rules."""
    im = cover_crop(ART / "ch01-plain-pantry.png", TW, TH, focus_y=0.55)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, TW, 1260), fill=RED)
    d.rectangle((0, 1260, TW, 1290), fill=BUTTER)
    title_block(d, MARGIN + 40, CREAM, BUTTER)
    subtitle_band(im, TH - 800, 360, fill=CREAM, text=RED)
    author_strip(im, TH - 440, 440, fill=RED, text=CREAM)
    badge(im, MARGIN + 300, 1700, 290)
    return im


def concept_c() -> Image.Image:
    """Food-collage cover: four finished dishes around a cream title panel."""
    im = Image.new("RGB", (TW, TH), CREAM)
    tiles = ["mx-pancake", "jm-chicken-corn-soup", "mx-biscuit", "jm-chicken-dumplings"]
    gap, tw = 24, (TW - 24) // 2
    th = 640                                       # leaves room for the subtitle band
    for i, k in enumerate(tiles):
        x = (i % 2) * (tw + gap)
        y = 1180 + (i // 2) * (th + gap)
        im.paste(cover_crop(ART / f"{k}.png", tw, th, 0.6), (x, y))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1150, TW, 1180), fill=BUTTER)
    title_block(d, MARGIN + 30, INK, RED)
    subtitle_band(im, 1180 + 2 * th + gap, TH - 440 - (1180 + 2 * th + gap))
    author_strip(im, TH - 440, 440)
    badge(im, TW // 2, 1180 + th + gap // 2, 270)
    return im


def bottom_band(im, h=560):
    """One red band: subtitle on top, gold rule, author below."""
    d = ImageDraw.Draw(im)
    y = TH - h
    d.rectangle((0, y, TW, TH), fill=RED)
    d.rectangle((0, y + 14, TW, y + 22), fill=BUTTER)
    f = sans(70, "Montserrat-Bold.ttf")
    ty = y + 70
    for line in wrap(SUBTITLE.upper(), f, TW - 2 * MARGIN - 60):
        centered(d, ty, line, f, CREAM)
        ty += 90
    d.rectangle((TW // 2 - 260, ty + 30, TW // 2 + 260, ty + 36), fill=BUTTER)
    centered(d, ty + 80, AUTHOR, sans(100, "Montserrat-Bold.ttf"), BUTTER)


def concept_d() -> Image.Image:
    """ChatGPT cover art (food spread): title in the calm top, one red band, protein badge."""
    im = cover_crop(Path(__file__).resolve().parent / "front-art.png", TW, TH, focus_y=0.6)
    d = ImageDraw.Draw(im)
    title_block(d, MARGIN + 20, INK, RED)
    bottom_band(im)
    badge(im, TW - MARGIN - 250, 1330, 250)
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    thumbs = []
    for name, fn in (("D", concept_d),):
        im = fn()
        im.save(OUT / f"concept-{name}.png")
        small = im.resize((150, round(150 * TH / TW)), Image.LANCZOS)
        small.save(OUT / f"concept-{name}-150px.png")
        thumbs.append((im.resize((600, round(600 * TH / TW)), Image.LANCZOS), small))
    sheet = Image.new("RGB", (620 + 170, 800), "white")
    for i, (mid, small) in enumerate(thumbs):
        sheet.paste(mid, (i * 620, 10))
        sheet.paste(small, (620 + i * 170, 10))
    sheet.save(OUT / "concepts-sheet.jpg", quality=88)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
