#!/usr/bin/env python3
"""
make_aplus_images.py — build Amazon A+ Content images for a book.

A+ Content is free on KDP and none of our 23 titles has it. The modules need
images at exact pixel sizes; Amazon rejects anything smaller. Everything here is
drawn from the book's own cover and content — no stock art, nothing bought.

    python3 make_aplus_images.py <book-dir> --cover cover/cover-final.png \
        --title "The Mindful Drinking Workbook" --out <dir>

Produces:
    hero-970x600.png        Standard Image & Dark Text Overlay / Image Header
    tile-300x300-*.png      Standard Three Images & Text
A+ image rules applied: no price, no review quotes, no contact details, no
claims about results — Amazon rejects all of those.
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def hero(cover_path, title, subtitle, bullets, bg, ink, accent, out):
    W, H = 970, 600
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)

    # cover on the left, proportional, with a soft shadow
    cov = Image.open(cover_path).convert("RGB")
    ch = 470
    cw = int(cov.width * ch / cov.height)
    cov = cov.resize((cw, ch), Image.LANCZOS)
    cx, cy = 70, (H - ch) // 2
    # Blur the shadow, or its hard edge reads as a grey frame around the cover.
    pad = 26
    shadow = Image.new("L", (cw + pad * 2, ch + pad * 2), 0)
    ImageDraw.Draw(shadow).rectangle(
        [pad + 4, pad + 8, pad + cw + 4, pad + ch + 8], fill=110)
    shadow = shadow.filter(ImageFilter.GaussianBlur(11))
    dark = Image.new("RGB", shadow.size, (60, 70, 62))
    img.paste(dark, (cx - pad, cy - pad), shadow)
    img.paste(cov, (cx, cy))

    x = cx + cw + 56
    tw = W - x - 60
    y = cy + 6
    f_t = font(SERIF_B, 38)
    for line in wrap(d, title, f_t, tw):
        d.text((x, y), line, font=f_t, fill=ink)
        y += 46
    y += 6
    f_s = font(SERIF, 20)
    for line in wrap(d, subtitle, f_s, tw):
        d.text((x, y), line, font=f_s, fill=ink)
        y += 28
    y += 18
    d.line([(x, y), (x + 90, y)], fill=accent, width=3)
    y += 26
    f_b = font(SANS, 18)
    for b in bullets:
        d.ellipse([x + 2, y + 7, x + 9, y + 14], fill=accent)
        for i, line in enumerate(wrap(d, b, f_b, tw - 26)):
            d.text((x + 24, y), line, font=f_b, fill=ink)
            y += 25
        y += 10
    img.save(out, "PNG")
    return out


def tile(heading, body, bg, ink, accent, out, number=None):
    """A 300x300 tile. Prose belongs in the module's own body-text field, not
    baked into the image -- text inside a JPEG is invisible to screen readers
    and to Amazon's indexer, and unreadable on a phone. So when no body is
    passed the tile is a number-and-label graphic, centred vertically."""
    S = 300
    img = Image.new("RGB", (S, S), bg)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, S, 6], fill=accent)

    f_n, f_h, f_b = font(SERIF_B, 92 if not body else 54), font(SANS_B, 21), font(SANS, 16)
    head_lines = wrap(d, heading, f_h, S - 56)
    body_lines = wrap(d, body, f_b, S - 56) if body else []

    block = (104 if number and not body else 66 if number else 0) \
        + 27 * len(head_lines) + (10 + 23 * len(body_lines) if body_lines else 0)
    y = max(34, (S - block) // 2) if not body else 40

    if number:
        w = d.textlength(number, font=f_n)
        d.text(((S - w) / 2 if not body else 28, y), number, font=f_n, fill=accent)
        y += 104 if not body else 66
    for line in head_lines:
        w = d.textlength(line, font=f_h)
        d.text(((S - w) / 2 if not body else 28, y), line, font=f_h, fill=ink)
        y += 27
    if body_lines:
        y += 10
        for line in body_lines:
            d.text((28, y), line, font=f_b, fill=ink)
            y += 23
    img.save(out, "PNG")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--cover", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--bg", default="#F1EDE2")
    ap.add_argument("--ink", default="#2E3B34")
    ap.add_argument("--accent", default="#6E8B74")
    ap.add_argument("--bullet", action="append", default=[])
    ap.add_argument("--tile", action="append", default=[],
                    help='"NUMBER|HEADING|BODY" (number may be empty)')
    a = ap.parse_args()

    book = Path(a.book)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    hexrgb = lambda s: tuple(int(s.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    bg, ink, accent = hexrgb(a.bg), hexrgb(a.ink), hexrgb(a.accent)

    h = hero(book / a.cover, a.title, a.subtitle, a.bullet,
             bg, ink, accent, out / "hero-970x600.png")
    print("  ", h)
    for i, spec in enumerate(a.tile, 1):
        num, heading, body = (spec.split("|", 2) + ["", ""])[:3]
        p = tile(heading, body, bg, ink, accent,
                 out / f"tile-300x300-{i}.png", num or None)
        print("  ", p)


if __name__ == "__main__":
    main()
