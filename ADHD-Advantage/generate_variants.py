"""
Generate 4 color variants of the cover + a comparison grid.
Zero-budget, typography-only. Pick your favorite.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"

CREAM = (248, 244, 236)
BLACK = (26, 26, 26)
MUTED = (130, 110, 100)

# Four distinct accent color options
VARIANTS = {
    "A-terracotta": {
        "color": (194, 95, 48),       # #C25F30 — current deeper terracotta
        "label": "A · TERRACOTTA",
        "hex": "#C25F30",
        "vibe": "ADHD-awareness warm, editorial",
    },
    "B-burnt-sienna": {
        "color": (156, 61, 28),       # #9C3D1C — deeper, more mature
        "label": "B · BURNT SIENNA",
        "hex": "#9C3D1C",
        "vibe": "Penguin Classics territory, mature",
    },
    "C-awareness-orange": {
        "color": (232, 90, 30),       # #E85A1E — vivid ADHD awareness ribbon
        "label": "C · ADHD AWARENESS",
        "hex": "#E85A1E",
        "vibe": "Vibrant, community-aware",
    },
    "D-deep-teal": {
        "color": (58, 123, 126),      # #3A7B7E — Psychology of Money sage/teal territory
        "label": "D · DEEP TEAL",
        "hex": "#3A7B7E",
        "vibe": "Calm, Psychology-of-Money-like",
    },
}

W, H = 1600, 2560

def font(path: Path, size: int):
    return ImageFont.truetype(str(path), size)

def draw_centered(draw, text, y, font_obj, fill, width=W, letter_spacing=0):
    if letter_spacing == 0:
        bbox = draw.textbbox((0, 0), text, font=font_obj)
        text_w = bbox[2] - bbox[0]
        draw.text(((width - text_w) // 2, y), text, font=font_obj, fill=fill)
        return
    total = 0
    widths = []
    for ch in text:
        bbox = draw.textbbox((0, 0), ch, font=font_obj)
        cw = bbox[2] - bbox[0]
        widths.append(cw); total += cw
    total += letter_spacing * (len(text) - 1)
    x = (width - total) // 2
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font_obj, fill=fill)
        x += cw + letter_spacing


def build_cover(accent_rgb):
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img, "RGBA")

    pf_bold = FONTS / "PlayfairDisplay.ttf"
    pf_italic = FONTS / "PlayfairDisplay-Italic.ttf"
    mont = FONTS / "Montserrat.ttf"

    # Frame
    draw.rectangle([60, 60, W - 60, H - 60],
                   outline=accent_rgb + (80,), width=2)

    # Typography
    draw_centered(draw, "The", 280, font(pf_italic, 120), BLACK)
    draw_centered(draw, "ADHD", 460, font(pf_bold, 420), BLACK, letter_spacing=8)
    draw_centered(draw, "Advantage", 960, font(pf_italic, 240), accent_rgb)

    # Divider + tag
    dx = (W - 300) // 2
    draw.rectangle([dx, 1340, dx + 300, 1343], fill=accent_rgb + (220,))
    draw_centered(draw, "· 90-DAY PLAN ·", 1400, font(mont, 42), accent_rgb, letter_spacing=12)

    # Subtitle
    y = 1560
    for line in ["AN ADULT'S GUIDE TO REWIRE FOCUS,",
                 "BEAT OVERWHELM,",
                 "AND THRIVE WITH ADHD"]:
        draw_centered(draw, line, y, font(mont, 52), BLACK, letter_spacing=4)
        y += 88

    # Author
    draw_centered(draw, "B Y", 2240, font(mont, 36), MUTED, letter_spacing=20)
    draw_centered(draw, "RAYAN", 2320, font(mont, 92), BLACK, letter_spacing=24)

    # Publisher mark
    cx, cy, r = W - 130, H - 130, 32
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent_rgb + (255,), width=3)
    mf = font(pf_bold, 36)
    mbox = draw.textbbox((0, 0), "R", font=mf)
    draw.text((cx - (mbox[2] - mbox[0]) // 2,
               cy - (mbox[3] - mbox[1]) // 2 - 4), "R", font=mf, fill=accent_rgb)

    return img


def build_comparison_grid():
    """Build a single side-by-side grid showing all 4 variants with labels."""
    thumb_w, thumb_h = 500, 800  # each variant thumbnail
    padding = 40
    label_h = 140
    grid_cols = 4
    grid_w = grid_cols * thumb_w + (grid_cols + 1) * padding
    grid_h = thumb_h + label_h + 2 * padding

    grid = Image.new("RGB", (grid_w, grid_h), (30, 30, 30))
    gd = ImageDraw.Draw(grid)

    title_font = font(FONTS / "Montserrat.ttf", 28)
    gd.text((padding, 15), "Pick your accent color — A / B / C / D",
            font=title_font, fill=(255, 180, 100))

    variant_font = font(FONTS / "Montserrat.ttf", 24)
    hex_font = font(FONTS / "Montserrat.ttf", 20)
    vibe_font = font(FONTS / "Montserrat.ttf", 16)

    for i, (key, meta) in enumerate(VARIANTS.items()):
        cover = build_cover(meta["color"])
        cover_thumb = cover.resize((thumb_w, thumb_h), Image.LANCZOS)
        x = padding + i * (thumb_w + padding)
        y = padding + 30
        grid.paste(cover_thumb, (x, y))

        # Label below
        gd.text((x, y + thumb_h + 20), meta["label"],
                font=variant_font, fill=meta["color"] + (255,))
        gd.text((x, y + thumb_h + 55), meta["hex"],
                font=hex_font, fill=(160, 160, 160))
        gd.text((x, y + thumb_h + 85), meta["vibe"],
                font=vibe_font, fill=(200, 200, 200))

    grid.save(HERE / "COVER-COLOR-OPTIONS.jpg", "JPEG", quality=92)
    print(f"Grid saved → COVER-COLOR-OPTIONS.jpg ({grid_w}x{grid_h})")


def build_all_full_size():
    """Save each variant as its own full-size JPG."""
    for key, meta in VARIANTS.items():
        img = build_cover(meta["color"])
        out = HERE / f"Cover-Variant-{key}.jpg"
        img.save(out, "JPEG", quality=95, optimize=True, dpi=(300, 300))
        print(f"  {meta['label']:25s} → {out.name} ({meta['hex']})")


if __name__ == "__main__":
    print("Building 4 color variants + comparison grid...")
    print()
    build_all_full_size()
    print()
    build_comparison_grid()
    print()
    print("Open COVER-COLOR-OPTIONS.jpg to see all 4 side-by-side")
