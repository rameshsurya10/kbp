"""
Generate KDP-ready book covers for "Everyday AI for Beginners"
Modern minimalist design with geometric low-poly triangles in grayscale.

KDP Print Specs (6x9 trim, ~424 pages, white paper):
  - Spine width = 424 x 0.002252" = 0.9548" ~ 0.955"
  - Bleed = 0.125" on all outer edges
  - Full wrap = (0.125 + 6 + 0.955 + 6 + 0.125) x (0.125 + 9 + 0.125) = 13.205" x 9.25"
  - At 300 DPI: ~3962 x 2775 pixels

Outputs:
  - Everyday-AI-Cover-eBook.jpg   (1600x2560 for Kindle eBook)
  - Everyday-AI-Cover-Print.png   (1800x2700 for 6x9 print front only)
  - Everyday-AI-Cover-Wrap.png    (full wrap: back + spine + front)
"""

import os
import random
import math
from PIL import Image, ImageDraw, ImageFont

BASE = "/home/development1/Desktop/kdb/AI-Money-Moves"
FONTS = "/home/development1/Desktop/kdb/fonts"

# -- Grayscale Palette --------------------------------------------------------
WHITE       = (255, 255, 255)
OFF_WHITE   = (247, 247, 247)
LIGHT_GRAY  = (220, 220, 220)
MID_GRAY    = (160, 160, 160)
DARK_GRAY   = (80, 80, 80)
CHARCOAL    = (45, 45, 45)
NEAR_BLACK  = (25, 25, 25)
BLACK       = (0, 0, 0)

# -- Font Paths ---------------------------------------------------------------
# Match book_template.html (PDF interior) and Everyday-AI-eBook.docx for
# typographic consistency — same Playfair Display family across cover/eBook/PDF.
# PlayfairDisplay.ttf is a VARIABLE FONT (Weight axis 400-900) — load via
# load_pf() to render Bold (700) and Black (900) from a single file.
FONT_PF          = f"{FONTS}/PlayfairDisplay.ttf"          # variable, 400-900
FONT_PF_ITALIC   = f"{FONTS}/PlayfairDisplay-Italic.ttf"   # for subtitle
# Sans fallbacks for small UI elements where Playfair would be too ornate
FONT_SANS_MEDIUM = f"{FONTS}/Montserrat-Medium.ttf"
FONT_SANS_REG    = f"{FONTS}/Montserrat.ttf"

# Backward-compatible aliases (some functions may still reference these)
FONT_TITLE_BLACK = FONT_PF
FONT_TITLE_BOLD  = FONT_PF
FONT_MEDIUM      = FONT_SANS_MEDIUM
FONT_REGULAR     = FONT_SANS_REG
FONT_SUBTITLE    = FONT_PF_ITALIC

# -- KDP Specs ----------------------------------------------------------------
PAGE_COUNT   = 424
SPINE_INCHES = PAGE_COUNT * 0.002252
TRIM_W       = 6.0
TRIM_H       = 9.0
BLEED        = 0.125
DPI          = 300


# -- Font Loader --------------------------------------------------------------

def load_font(path, size, fallback_path=None):
    """Load a TrueType font with fallback."""
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        if fallback_path:
            try:
                return ImageFont.truetype(fallback_path, size)
            except Exception:
                pass
        return ImageFont.load_default()


def load_pf(size, weight=400):
    """Load Playfair Display variable font at a specific weight (400-900).

    PlayfairDisplay.ttf is a single variable font containing all weights
    along the 'wght' axis. We load it then set the variation by axis to
    render at Regular (400), Bold (700), or Black (900) — exactly matching
    the weights book_template.html requests via Google Fonts.
    """
    font = ImageFont.truetype(FONT_PF, size)
    try:
        font.set_variation_by_axes([weight])
    except Exception:
        pass  # Older Pillow without variation support — uses default weight
    return font


# -- Text Helpers -------------------------------------------------------------

def left_text(draw, x, text, font, y, fill):
    """Draw text at given position, return text height."""
    draw.text((x, y), text, font=font, fill=fill)
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[3] - bbox[1]


def text_height(draw, text, font):
    """Get the pixel height of a text string."""
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[3] - bbox[1]


# -- Polygon Cluster Generation -----------------------------------------------

def generate_polygon_cluster(img, cx, cy, radius, num_triangles, shade_range,
                             alpha_range=(20, 220), size_range=(0.08, 0.65),
                             seed=42):
    """Generate a layered cluster of overlapping semi-transparent triangles.

    Produces three depth layers (background, mid, foreground) for a
    professional low-poly look matching corporate design references.

    Args:
        img: PIL Image (RGB)
        cx, cy: center of the cluster
        radius: spread radius for triangle placement
        num_triangles: how many triangles to draw
        shade_range: tuple (min_gray, max_gray) for fill shading
        alpha_range: tuple (min_alpha, max_alpha) for transparency
        size_range: tuple (min_ratio, max_ratio) of radius for triangle size
        seed: random seed for reproducibility

    Returns:
        New RGB Image with the triangles composited on.
    """
    rng = random.Random(seed)

    triangles = []

    # Layer 1 — background: large, very light, low alpha
    bg_count = num_triangles // 3
    for _ in range(bg_count):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(radius * 0.0, radius * 0.9)
        tcx = cx + dist * math.cos(angle)
        tcy = cy + dist * math.sin(angle)
        size = rng.uniform(radius * 0.4, radius * 0.75)

        verts = []
        base_angle = rng.uniform(0, 2 * math.pi)
        for i in range(3):
            a = base_angle + i * (2 * math.pi / 3) + rng.uniform(-0.4, 0.4)
            r = size * rng.uniform(0.6, 1.0)
            verts.append((int(tcx + r * math.cos(a)), int(tcy + r * math.sin(a))))

        shade = rng.randint(max(shade_range[0], 190), min(shade_range[1], 245))
        alpha = rng.randint(alpha_range[0], min(alpha_range[0] + 50, 70))
        triangles.append((verts, shade, alpha, 0))  # layer 0

    # Layer 2 — mid: medium size, medium shade, medium alpha
    mid_count = num_triangles // 3
    for _ in range(mid_count):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(radius * 0.05, radius * 0.85)
        tcx = cx + dist * math.cos(angle)
        tcy = cy + dist * math.sin(angle)
        size = rng.uniform(radius * size_range[0], radius * 0.5)

        verts = []
        base_angle = rng.uniform(0, 2 * math.pi)
        for i in range(3):
            a = base_angle + i * (2 * math.pi / 3) + rng.uniform(-0.5, 0.5)
            r = size * rng.uniform(0.5, 1.0)
            verts.append((int(tcx + r * math.cos(a)), int(tcy + r * math.sin(a))))

        shade = rng.randint(shade_range[0], shade_range[1])
        mid_alpha = (alpha_range[0] + alpha_range[1]) // 2
        mid_lo = max(mid_alpha - 40, alpha_range[0])
        mid_hi = min(mid_alpha + 40, alpha_range[1])
        alpha = rng.randint(mid_lo, mid_hi)
        triangles.append((verts, shade, alpha, 1))  # layer 1

    # Layer 3 — foreground: smaller, darker, higher alpha (crisp)
    fg_count = num_triangles - bg_count - mid_count
    for _ in range(fg_count):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(radius * 0.1, radius * 0.7)
        tcx = cx + dist * math.cos(angle)
        tcy = cy + dist * math.sin(angle)
        size = rng.uniform(radius * size_range[0], radius * 0.4)

        verts = []
        base_angle = rng.uniform(0, 2 * math.pi)
        for i in range(3):
            a = base_angle + i * (2 * math.pi / 3) + rng.uniform(-0.6, 0.6)
            r = size * rng.uniform(0.4, 1.0)
            verts.append((int(tcx + r * math.cos(a)), int(tcy + r * math.sin(a))))

        shade = rng.randint(shade_range[0], min(shade_range[0] + 80, shade_range[1]))
        fg_lo = min(max(alpha_range[1] - 70, 120), alpha_range[1])
        alpha = rng.randint(fg_lo, alpha_range[1])
        triangles.append((verts, shade, alpha, 2))  # layer 2

    # Sort by layer then alpha (back to front)
    triangles.sort(key=lambda t: (t[3], t[2]))

    # Draw on an RGBA overlay
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    for verts, shade, alpha, _ in triangles:
        overlay_draw.polygon(verts, fill=(shade, shade, shade, alpha))

    img_rgba = img.convert('RGBA')
    result = Image.alpha_composite(img_rgba, overlay)
    return result.convert('RGB')


# -- FRONT COVER --------------------------------------------------------------

def make_front_cover(W, H):
    """Generate the minimalist front cover with geometric triangles."""
    img = Image.new('RGB', (W, H), WHITE)

    # 1. Background scatter — very faint, large triangles across the page
    img = generate_polygon_cluster(
        img,
        cx=int(W * 0.5), cy=int(H * 0.5),
        radius=int(W * 0.8),
        num_triangles=8,
        shade_range=(210, 245),
        alpha_range=(15, 45),
        size_range=(0.2, 0.5),
        seed=10,
    )

    # 2. Polygon cluster — top-left (extends off edge)
    img = generate_polygon_cluster(
        img,
        cx=int(W * 0.05), cy=int(H * 0.06),
        radius=int(W * 0.42),
        num_triangles=30,
        shade_range=(130, 235),
        alpha_range=(25, 200),
        size_range=(0.06, 0.55),
        seed=42,
    )

    # 3. Polygon cluster — bottom-right (denser, darker, extends off edge)
    img = generate_polygon_cluster(
        img,
        cx=int(W * 0.92), cy=int(H * 0.88),
        radius=int(W * 0.45),
        num_triangles=35,
        shade_range=(40, 195),
        alpha_range=(30, 230),
        size_range=(0.05, 0.55),
        seed=99,
    )

    draw = ImageDraw.Draw(img)

    # Load fonts — Playfair Display Black (900) for elegant serif title,
    # Playfair Display Italic for subtitle, Bold (700) for author byline.
    # Matches the book interior (Heading 1 = Playfair Display) for unified feel.
    f_title = load_pf(int(W * 0.105), weight=900)
    f_subtitle = load_font(FONT_PF_ITALIC, int(W * 0.030))
    f_author = load_pf(int(W * 0.026), weight=700)

    # 4. Title "EVERYDAY AI" and "FOR BEGINNERS"
    title_x = int(W * 0.10)
    title_y1 = int(H * 0.36)
    title_h = text_height(draw, "EVERYDAY AI", f_title)

    draw.text((title_x, title_y1), "EVERYDAY AI", font=f_title, fill=NEAR_BLACK)
    title_y2 = title_y1 + int(title_h * 1.10)
    draw.text((title_x, title_y2), "FOR BEGINNERS", font=f_title, fill=NEAR_BLACK)

    # 4b. Subtitle — small italic line under the title
    subtitle_y = title_y2 + int(title_h * 1.5)
    draw.text(
        (title_x, subtitle_y),
        "A Practical Guide to AI Tools for Freelance",
        font=f_subtitle, fill=DARK_GRAY,
    )
    draw.text(
        (title_x, subtitle_y + int(text_height(draw, "A", f_subtitle) * 1.6)),
        "Services, Digital Products & Side Projects",
        font=f_subtitle, fill=DARK_GRAY,
    )

    # 5. Author name — bottom-left
    draw.text(
        (int(W * 0.10), int(H * 0.92)),
        "RAYAN T", font=f_author, fill=MID_GRAY,
    )

    return img


# -- BACK COVER ---------------------------------------------------------------

def make_back_cover(W, H):
    """Generate the minimalist back cover."""
    img = Image.new('RGB', (W, H), WHITE)

    # 1. Background scatter — very faint depth
    img = generate_polygon_cluster(
        img,
        cx=int(W * 0.5), cy=int(H * 0.5),
        radius=int(W * 0.7),
        num_triangles=6,
        shade_range=(215, 245),
        alpha_range=(12, 40),
        size_range=(0.2, 0.45),
        seed=15,
    )

    # 2. Polygon cluster — top-right (extends off edge, lighter)
    img = generate_polygon_cluster(
        img,
        cx=int(W * 0.92), cy=int(H * 0.04),
        radius=int(W * 0.35),
        num_triangles=24,
        shade_range=(145, 235),
        alpha_range=(20, 170),
        size_range=(0.06, 0.50),
        seed=55,
    )

    # 3. Polygon cluster — bottom-left (medium contrast)
    img = generate_polygon_cluster(
        img,
        cx=int(W * 0.08), cy=int(H * 0.92),
        radius=int(W * 0.35),
        num_triangles=26,
        shade_range=(65, 200),
        alpha_range=(25, 200),
        size_range=(0.05, 0.50),
        seed=77,
    )

    draw = ImageDraw.Draw(img)

    # Load fonts — Playfair Display family for back cover too
    f_hook_italic = load_font(FONT_PF_ITALIC, int(W * 0.030))
    f_hook_big = load_pf(int(W * 0.058), weight=900)
    f_bullet = load_pf(int(W * 0.026), weight=400)
    f_callout = load_pf(int(W * 0.040), weight=700)
    f_isbn = load_font(FONT_SANS_MEDIUM, int(W * 0.020))

    margin = int(W * 0.10)

    # 3. Hook section \u2014 educational, no income claims
    draw.text((margin, int(H * 0.08)), "A practical introduction to using",
              font=f_hook_italic, fill=CHARCOAL)
    draw.text((margin, int(H * 0.115)), "modern AI tools",
              font=f_hook_big, fill=BLACK)
    draw.text((margin, int(H * 0.165)), "for real freelance and online work.",
              font=f_hook_italic, fill=CHARCOAL)

    # 4. Thin horizontal line
    draw.line(
        [(int(W * 0.10), int(H * 0.20)), (int(W * 0.35), int(H * 0.20))],
        fill=LIGHT_GRAY, width=2,
    )

    # 5. Bullet points \u2014 describe what reader will LEARN, not what they will earn
    bullets = [
        "Seven beginner-friendly AI side projects, explained step by step",
        "How AI assists with freelance writing and content creation",
        "Using AI for social media management and digital products",
        "AI consulting basics for working with small businesses",
        "AI-assisted book publishing and faceless YouTube workflows",
        "Prompt engineering \u2014 the core AI workflow skill",
        "A 30-day plan and a full directory of recommended tools",
    ]

    bullet_font_size = int(W * 0.025)
    bullet_spacing = int(bullet_font_size * 2.2)
    bullet_y = int(H * 0.235)
    bullet_dot_x = int(W * 0.10)
    bullet_text_x = int(W * 0.14)

    f_bullet_dot = load_font(FONT_REGULAR, bullet_font_size)

    for i, bullet in enumerate(bullets):
        y = bullet_y + i * bullet_spacing
        draw.text((bullet_dot_x, y), "\u2022", font=f_bullet_dot, fill=BLACK)
        draw.text((bullet_text_x, y), bullet, font=f_bullet, fill=BLACK)

    # 6. Callout text — educational framing, no outcome promises
    callout_x = int(W * 0.10)
    callout_y1 = int(H * 0.58)
    callout_h = text_height(draw, "Plain English.", f_callout)
    draw.text((callout_x, callout_y1), "Plain English.",
              font=f_callout, fill=BLACK)
    draw.text((callout_x, callout_y1 + int(callout_h * 1.4)), "No technical jargon.",
              font=f_callout, fill=BLACK)

    # 7. ISBN barcode placeholder
    isbn_x1 = int(W * 0.55)
    isbn_x2 = int(W * 0.85)
    isbn_y1 = int(H * 0.87)
    isbn_y2 = int(H * 0.94)

    # White rectangle with light gray border
    draw.rectangle([isbn_x1, isbn_y1, isbn_x2, isbn_y2], fill=WHITE,
                   outline=LIGHT_GRAY, width=1)

    isbn_text = "ISBN BARCODE"
    isbn_bbox = draw.textbbox((0, 0), isbn_text, font=f_isbn)
    isbn_tw = isbn_bbox[2] - isbn_bbox[0]
    isbn_th = isbn_bbox[3] - isbn_bbox[1]
    isbn_cx = (isbn_x1 + isbn_x2) // 2
    isbn_cy = (isbn_y1 + isbn_y2) // 2
    draw.text((isbn_cx - isbn_tw // 2, isbn_cy - isbn_th // 2),
              isbn_text, font=f_isbn, fill=LIGHT_GRAY)

    return img


# -- SPINE --------------------------------------------------------------------

def make_spine(spine_w, height):
    """Generate the clean charcoal spine."""
    img = Image.new('RGB', (spine_w, height), CHARCOAL)

    # Fonts — Playfair Display Bold for spine title, Bold for author
    s_title = int(height * 0.026)
    s_author = int(height * 0.015)
    f_title = load_pf(s_title, weight=700)
    f_author = load_pf(s_author, weight=600)

    # Create horizontal strip, draw text, then rotate 90 degrees
    strip_w = height
    strip_h = spine_w
    strip = Image.new('RGB', (strip_w, strip_h), CHARCOAL)
    sd = ImageDraw.Draw(strip)

    # Title centered on strip
    title_text = "EVERYDAY AI FOR BEGINNERS"
    bbox = sd.textbbox((0, 0), title_text, font=f_title)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (strip_w - tw) // 2 - int(strip_w * 0.05)
    ty = (strip_h - th) // 2
    sd.text((tx, ty), title_text, font=f_title, fill=WHITE)

    # Author right side
    author_text = "RAYAN T"
    bbox_a = sd.textbbox((0, 0), author_text, font=f_author)
    aw = bbox_a[2] - bbox_a[0]
    ah = bbox_a[3] - bbox_a[1]
    sd.text((strip_w - aw - int(strip_w * 0.03), (strip_h - ah) // 2),
            author_text, font=f_author, fill=LIGHT_GRAY)

    # Rotate 90 degrees clockwise
    rotated = strip.rotate(-90, expand=True)
    img.paste(rotated)

    return img


# -- FULL WRAP ASSEMBLY -------------------------------------------------------

def make_full_wrap():
    """Assemble back + spine + front into one KDP-ready wrap image."""
    spine_w_px = int(round(SPINE_INCHES * DPI))
    cover_w_px = int(round(TRIM_W * DPI))
    cover_h_px = int(round(TRIM_H * DPI))
    bleed_px   = int(round(BLEED * DPI))

    total_w = bleed_px + cover_w_px + spine_w_px + cover_w_px + bleed_px
    total_h = bleed_px + cover_h_px + bleed_px

    print(f"  Wrap dimensions: {total_w}x{total_h} px")
    print(f"  Spine width: {spine_w_px} px ({SPINE_INCHES:.3f} inches)")

    # Generate each panel
    print("  Generating back cover...")
    back = make_back_cover(cover_w_px, cover_h_px)
    print("  Generating spine...")
    spine = make_spine(spine_w_px, cover_h_px)
    print("  Generating front cover...")
    front = make_front_cover(cover_w_px, cover_h_px)

    # Assemble onto wrap canvas
    wrap = Image.new('RGB', (total_w, total_h), WHITE)

    x_back  = bleed_px
    x_spine = bleed_px + cover_w_px
    x_front = bleed_px + cover_w_px + spine_w_px
    y_top   = bleed_px

    wrap.paste(back,  (x_back,  y_top))
    wrap.paste(spine, (x_spine, y_top))
    wrap.paste(front, (x_front, y_top))

    # Fast bleed extension using crop-and-paste
    # Left bleed
    left_col = wrap.crop((bleed_px, 0, bleed_px + 1, total_h))
    for x in range(bleed_px):
        wrap.paste(left_col, (x, 0))

    # Right bleed
    right_edge = x_front + cover_w_px - 1
    right_col = wrap.crop((right_edge, 0, right_edge + 1, total_h))
    for x in range(right_edge + 1, total_w):
        wrap.paste(right_col, (x, 0))

    # Top bleed
    top_row = wrap.crop((0, bleed_px, total_w, bleed_px + 1))
    for y in range(bleed_px):
        wrap.paste(top_row, (0, y))

    # Bottom bleed
    bottom_edge = bleed_px + cover_h_px - 1
    bottom_row = wrap.crop((0, bottom_edge, total_w, bottom_edge + 1))
    for y in range(bottom_edge + 1, total_h):
        wrap.paste(bottom_row, (0, y))

    return wrap


# -- MAIN ---------------------------------------------------------------------

if __name__ == "__main__":
    # eBook cover (Kindle)
    print("Generating eBook cover (1600x2560)...")
    ebook = make_front_cover(1600, 2560)
    ebook_path = f"{BASE}/Everyday-AI-Cover-eBook.jpg"
    ebook.save(ebook_path, format="JPEG", quality=95, dpi=(300, 300))
    print(f"  Saved: {ebook_path} ({os.path.getsize(ebook_path) // 1024} KB)")

    # Print front cover only
    print("\nGenerating print cover (1800x2700)...")
    front = make_front_cover(1800, 2700)
    print_path = f"{BASE}/Everyday-AI-Cover-Print.png"
    front.save(print_path, format="PNG", dpi=(300, 300))
    print(f"  Saved: {print_path} ({os.path.getsize(print_path) // 1024} KB)")

    # Full wrap (back + spine + front) — saved as PNG for preview AND PDF for KDP upload
    print("\nGenerating full wrap for KDP print...")
    wrap = make_full_wrap()
    wrap_path = f"{BASE}/Everyday-AI-Cover-Wrap.png"
    wrap.save(wrap_path, format="PNG", dpi=(300, 300))
    print(f"  Saved: {wrap_path} ({os.path.getsize(wrap_path) // 1024} KB)")

    # KDP paperback cover MUST be PDF — convert wrap to print-ready PDF
    wrap_pdf_path = f"{BASE}/Everyday-AI-Cover-Wrap.pdf"
    wrap_rgb = wrap.convert("RGB") if wrap.mode != "RGB" else wrap
    wrap_rgb.save(wrap_pdf_path, format="PDF", resolution=300.0)
    print(f"  Saved: {wrap_pdf_path} ({os.path.getsize(wrap_pdf_path) // 1024} KB)")

    print("\n=== Done! ===")
    print(f"  eBook   : {ebook_path}      -> Upload to KDP Kindle eBook")
    print(f"  Print   : {print_path}      -> Front cover reference")
    print(f"  Wrap PNG: {wrap_path}       -> Visual preview")
    print(f"  Wrap PDF: {wrap_pdf_path}   -> Upload to KDP Paperback cover")
    print(f"\n  Spine width: {SPINE_INCHES:.3f}\" ({PAGE_COUNT} pages)")
    print(f"  Wrap size:  {wrap.width}x{wrap.height} px at {DPI} DPI")
