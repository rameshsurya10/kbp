"""Three FRONT-cover concepts for CWI Part A Fundamentals, Illustrated (8.5 x 11 in @ 300 DPI).

Concept art only: the photos are the book's 1536-px interior photos, upscaled. The chosen concept
gets a full-resolution photo and a full wrap (spine + back) in a separate script.

    python3 cover/concepts.py   ->  cover/concepts/{A,B,C}.png + sheet.png (full + 150 px)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FONTS = HERE / "fonts"
OUT = HERE / "concepts"
PHOTOS = ROOT / "images" / "photos-raw"
DIAGRAMS = ROOT / "images" / "diagrams"

W, H = 2550, 3300                      # 8.5 x 11 in front panel at 300 DPI
AUTHOR = "Wade Kessler"  # concepts only; the real cover reads tools/book_meta.py
TITLE_TOP, TITLE_MAIN = "CWI", "PART A"
WORD = "FUNDAMENTALS"
TAG = "ILLUSTRATED"
SUB = "800 Practice Questions · 110+ Diagrams · Picture Questions · 2 Full-Length Exams"

ORANGE = (240, 110, 20)
BLACK = (18, 18, 20)
CREAM = (246, 241, 230)
TEAL = (12, 74, 82)
NAVY = (14, 36, 64)
YELLOW = (250, 196, 0)
WHITE = (255, 255, 255)


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if name in ("Oswald.ttf", "PlayfairDisplay.ttf"):          # variable fonts: pick a weight
        try:
            f.set_variation_by_name("Bold")
        except (OSError, ValueError):
            pass
    return f


def fit(draw, text, name, max_w, start):
    size = start
    while size > 20:
        f = font(name, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return font(name, size)


def center(draw, y, text, f, fill, spacing=0):
    y -= f.getbbox(text)[1]             # y is the visible top of the glyphs, not the font's ascent line
    if spacing:
        widths = [draw.textlength(c, font=f) for c in text]
        x = (W - (sum(widths) + spacing * (len(text) - 1))) / 2
        for c, w in zip(text, widths):
            draw.text((x, y), c, font=f, fill=fill)
            x += w + spacing
    else:
        draw.text(((W - draw.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def center_at(draw, cx, y, text, f, fill):
    """Draw text centered on x=cx with its visible top at y."""
    draw.text((cx - draw.textlength(text, font=f) / 2, y - f.getbbox(text)[1]), text, font=f, fill=fill)


def photo(name, size, black, white, mid=None):
    """Interior photo, cropped to `size`, tinted as a duotone."""
    img = Image.open(PHOTOS / name).convert("L")
    img = ImageOps.fit(img, size, Image.LANCZOS)
    img = ImageOps.autocontrast(img, cutoff=1)
    return ImageOps.colorize(img, black=black, white=white, mid=mid)


def line_art(name, color, scale_w, max_h=None):
    """Diagram as coloured line art on transparent ground (dark pixels -> opaque)."""
    g = Image.open(DIAGRAMS / name).convert("L")
    g = g.resize((scale_w, int(g.height * scale_w / g.width)), Image.LANCZOS)
    if max_h and g.height > max_h:
        g = g.resize((int(g.width * max_h / g.height), max_h), Image.LANCZOS)
    art = Image.new("RGBA", g.size, color + (0,))
    art.putalpha(ImageOps.invert(g))
    return art


def starburst(d, cx, cy, r_out, r_in, points, fill):
    import math
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


# ------------------------------------------------------------------ A: bestseller
def concept_a():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    ph = photo("ph01-inspector.png", (W, 1560), black=(10, 10, 12), white=(255, 246, 236), mid=(120, 112, 104))
    img.paste(ph, (0, 1400))
    center(d, 110, "CERTIFIED WELDING INSPECTOR EXAM PREP", font("Oswald.ttf", 70), BLACK, spacing=6)
    center(d, 230, TITLE_TOP, font("Anton-Regular.ttf", 520), BLACK)
    center(d, 735, TITLE_MAIN, fit(d, TITLE_MAIN, "Anton-Regular.ttf", W - 300, 470), ORANGE)
    d.rectangle((0, 1180, W, 1400), fill=ORANGE)
    center(d, 1235, f"{WORD} · {TAG}", fit(d, f"{WORD} · {TAG}", "Anton-Regular.ttf", W - 220, 150), WHITE)
    starburst(d, 2110, 2330, 330, 270, 24, YELLOW)
    for t, s, y in (("800", 190, 2130), ("PRACTICE", 66, 2310), ("QUESTIONS", 66, 2395)):
        center_at(d, 2110, y, t, font("Anton-Regular.ttf", s), BLACK)
    d.rectangle((0, 2950, W, H), fill=BLACK)
    center(d, 2985, SUB, fit(d, SUB, "Oswald.ttf", W - 200, 72), WHITE)
    center(d, 3115, AUTHOR, font("Oswald.ttf", 90), ORANGE, spacing=8)
    return img


# ------------------------------------------------------------------ B: editorial
def concept_b():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle((150, 170, 180, 1560), fill=ORANGE)
    d.text((260, 170), "CERTIFIED WELDING INSPECTOR", font=font("Oswald.ttf", 64), fill=TEAL)
    d.text((250, 290), "CWI", font=font("PlayfairDisplay.ttf", 560), fill=BLACK)
    d.text((260, 930), "Part A", font=font("PlayfairDisplay.ttf", 250), fill=TEAL)
    fi = ImageFont.truetype(str(FONTS / "PlayfairDisplay.ttf"), 170)
    d.text((260, 1210), "Fundamentals,", font=fi, fill=BLACK)
    d.text((260, 1400), "Illustrated", font=fi, fill=ORANGE)
    d.rectangle((0, 1720, W, H), fill=TEAL)
    a1 = line_art("ch03-fillet-anatomy.png", WHITE, 1050)
    a2 = line_art("ch03-groove-anatomy.png", WHITE, 1050)
    img.paste(a1, (170, 1830), a1)
    img.paste(a2, (1330, 1830), a2)
    d.line((170, 2700, W - 170, 2700), fill=(255, 255, 255), width=4)
    center(d, 2750, "800 PRACTICE QUESTIONS  ·  110+ DIAGRAMS  ·  2 FULL EXAMS",
           fit(d, "800 PRACTICE QUESTIONS  ·  110+ DIAGRAMS  ·  2 FULL EXAMS", "Oswald.ttf", W - 340, 80), WHITE)
    center(d, 3040, AUTHOR.upper(), font("PlayfairDisplay.ttf", 92), CREAM, spacing=10)
    return img


# ------------------------------------------------------------------ C: blueprint
def concept_c():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 75):
        d.line((x, 0, x, H), fill=(28, 58, 94), width=2 if x % 375 else 4)
    for y in range(0, H, 75):
        d.line((0, y, W, y), fill=(28, 58, 94), width=2 if y % 375 else 4)
    art = line_art("ch03-basic-joints.png", (110, 150, 196), W - 300, max_h=330)
    img.paste(art, ((W - art.width) // 2, 2370), art)
    center(d, 150, "CERTIFIED WELDING INSPECTOR · EXAM PREP", font("Oswald.ttf", 70), WHITE, spacing=5)
    center(d, 300, "CWI PART A", fit(d, "CWI PART A", "Anton-Regular.ttf", W - 220, 700), YELLOW)
    center(d, 860, WORD, fit(d, WORD, "Anton-Regular.ttf", W - 380, 330), WHITE)
    d.rectangle((700, 1185, W - 700, 1315), fill=YELLOW)
    center(d, 1215, TAG, font("Anton-Regular.ttf", 100), NAVY, spacing=14)
    ph = photo("ph10-tools.png", (1400, 930), black=(8, 20, 38), white=(235, 242, 250))
    frame = Image.new("RGB", (ph.width + 36, ph.height + 36), YELLOW)
    frame.paste(ph, (18, 18))
    img.paste(frame, (140, 1360))
    d.ellipse((1740, 1480, 2400, 2140), fill=YELLOW)
    for t, s, y in (("800", 230, 1610), ("PRACTICE", 76, 1860), ("QUESTIONS", 76, 1955)):
        center_at(d, 2070, y, t, font("Anton-Regular.ttf", s), NAVY)
    center(d, 2780, SUB, fit(d, SUB, "Oswald.ttf", W - 200, 74), WHITE)
    center(d, 3060, AUTHOR, font("Oswald.ttf", 96), YELLOW, spacing=8)
    return img


def main():
    OUT.mkdir(exist_ok=True)
    covers = {"A": concept_a(), "B": concept_b(), "C": concept_c()}
    for k, im in covers.items():
        im.save(OUT / f"{k}.png", dpi=(300, 300))
    big = [im.resize((700, 906), Image.LANCZOS) for im in covers.values()]
    small = [im.resize((150, 194), Image.LANCZOS).filter(ImageFilter.SHARPEN) for im in covers.values()]
    sheet = Image.new("RGB", (3 * 740 + 40, 906 + 330), (200, 200, 200))
    dr = ImageDraw.Draw(sheet)
    for i, k in enumerate(covers):
        sheet.paste(big[i], (40 + i * 740, 60))
        dr.text((40 + i * 740, 15), f"Concept {k}", font=font("Oswald.ttf", 36), fill=BLACK)
        sheet.paste(small[i], (40 + i * 740 + 275, 1000))
    sheet.save(OUT / "sheet.png")


if __name__ == "__main__":
    main()
