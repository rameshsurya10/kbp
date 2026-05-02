"""
Generate KDP-ready cover files for The ADHD Advantage.

Outputs:
  ADHD-Advantage-Cover-eBook.jpg   — 1600x2560 @ sRGB, JPEG, for Kindle eBook upload
  ADHD-Advantage-Cover-Wrap.pdf    — 4074x2775 PDF @ 300 DPI, for paperback upload

Design: Typography-only, cream background, black + amber accent.
No AI-generated illustrations required. Pure fonts + color + layout.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import inch

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"

# ===== COLORS =====
# Accent shifted to warm terracotta/orange — ADHD awareness color in editorial form
CREAM = (248, 244, 236)        # #F8F4EC background
BLACK = (26, 26, 26)           # #1A1A1A primary text
AMBER = (194, 75, 29)          # #C24B1D blended burnt-orange (B+C midpoint) — rich, saturated, ADHD-aware
AMBER_SOFT = (194, 75, 29, 180)
MUTED = (130, 110, 100)        # #827064 warm muted grey
HAIRLINE = (194, 75, 29, 140)  # thin divider

# ===== EBOOK COVER — 1600x2560 =====
W, H = 1600, 2560

# Load fonts at required sizes
def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size)
    return f

def draw_centered(draw, text, y, font_obj, fill, letter_spacing=0):
    """Draw text centered horizontally at y with optional letter spacing."""
    if letter_spacing == 0:
        bbox = draw.textbbox((0, 0), text, font=font_obj)
        text_w = bbox[2] - bbox[0]
        x = (W - text_w) // 2
        draw.text((x, y), text, font=font_obj, fill=fill)
        return text_w

    # Letter-spaced text — draw char by char
    total_w = 0
    widths = []
    for ch in text:
        bbox = draw.textbbox((0, 0), ch, font=font_obj)
        cw = bbox[2] - bbox[0]
        widths.append(cw)
        total_w += cw
    total_w += letter_spacing * (len(text) - 1)

    x = (W - total_w) // 2
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font_obj, fill=fill)
        x += cw + letter_spacing
    return total_w


def generate_ebook_cover():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img, "RGBA")

    # Subtle texture — very light vignette via radial darkening at edges
    # Keeps it from feeling digital-flat
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    for r in range(0, 400, 4):
        alpha = int(12 * (r / 400))  # build up to ~12 alpha
        overlay_draw.rectangle([r, r, W - r, H - r],
                               outline=(200, 138, 46, max(0, 6 - r // 50)),
                               width=1)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img, "RGBA")

    # KDP-required outer border — 3px medium gray at the very edge of the cover.
    # KDP guideline: "If your cover has a white or light background, add a 3-4 pixel
    # medium gray border so the cover doesn't blend into Amazon's white search-results
    # backgrounds." Required for cream backgrounds. DO NOT REMOVE.
    KDP_EDGE_GRAY = (160, 160, 160)
    for offset in range(3):
        draw.rectangle([offset, offset, W - 1 - offset, H - 1 - offset],
                       outline=KDP_EDGE_GRAY, width=1)

    # Thin decorative frame — 2px amber line inset 60px from edges (design accent, separate from KDP border)
    frame_inset = 60
    draw.rectangle(
        [frame_inset, frame_inset, W - frame_inset, H - frame_inset],
        outline=AMBER + (80,), width=2
    )

    # === TYPOGRAPHY STACK ===

    pf_bold = FONTS / "PlayfairDisplay.ttf"
    pf_italic = FONTS / "PlayfairDisplay-Italic.ttf"
    mont = FONTS / "Montserrat.ttf"

    # "THE" — italic serif, small, top
    y = 280
    the_font = font(pf_italic, 120)
    draw_centered(draw, "The", y, the_font, BLACK)

    # "ADHD" — HUGE serif bold, black
    y = 460
    adhd_font = font(pf_bold, 420)
    draw_centered(draw, "ADHD", y, adhd_font, BLACK, letter_spacing=8)

    # "ADVANTAGE" — serif bold italic, amber (the payoff word)
    y = 960
    adv_font = font(pf_italic, 240)
    draw_centered(draw, "Advantage", y, adv_font, AMBER)

    # Thin amber divider — decorative
    divider_y = 1340
    divider_w = 300
    divider_x = (W - divider_w) // 2
    draw.rectangle(
        [divider_x, divider_y, divider_x + divider_w, divider_y + 3],
        fill=AMBER + (220,)
    )

    # "90-DAY PLAN" label — small caps amber, like Psychology of Money subtitle treatment
    y = 1400
    tag_font = font(mont, 42)
    draw_centered(draw, "· 90-DAY PLAN ·", y, tag_font, AMBER, letter_spacing=12)

    # Subtitle — Montserrat, small caps, centered, 3 lines
    y = 1560
    sub_font = font(mont, 52)
    subtitle_lines = [
        "AN ADULT'S 90-DAY PLAN TO",
        "REWIRE FOCUS, BEAT OVERWHELM,",
        "AND THRIVE WITH ADHD",
    ]
    line_height = 88
    for line in subtitle_lines:
        draw_centered(draw, line, y, sub_font, BLACK, letter_spacing=4)
        y += line_height

    # "BY" label — Montserrat, small, spaced caps
    y = 2240
    by_font = font(mont, 36)
    draw_centered(draw, "B Y", y, by_font, MUTED, letter_spacing=20)

    # Author name — Montserrat, large, bold caps, letter-spaced
    y = 2320
    author_font = font(mont, 92)
    draw_centered(draw, "RAYAN", y, author_font, BLACK, letter_spacing=24)

    # Tiny publisher mark — "R" inside amber circle, bottom-right
    mark_cx, mark_cy, r = W - 130, H - 130, 32
    draw.ellipse(
        [mark_cx - r, mark_cy - r, mark_cx + r, mark_cy + r],
        outline=AMBER + (255,), width=3
    )
    mark_font = font(pf_bold, 36)
    mbox = draw.textbbox((0, 0), "R", font=mark_font)
    mw = mbox[2] - mbox[0]
    mh = mbox[3] - mbox[1]
    draw.text((mark_cx - mw // 2, mark_cy - mh // 2 - 4), "R", font=mark_font, fill=AMBER)

    out = HERE / "ADHD-Advantage-Cover-eBook.jpg"
    img.save(out, "JPEG", quality=95, optimize=True, dpi=(300, 300))
    print(f"eBook cover saved → {out}")
    print(f"   Size: {W}x{H}, {out.stat().st_size/1024:.1f} KB")
    return out


# ===== PAPERBACK WRAP — 4074x2775 (13.58" × 9.25" @ 300 DPI) =====
# Layout:
#   Left bleed:   0–37 px
#   Back cover:   37–1837 px (6" wide)
#   Spine:        1837–2236 px (1.33" wide for 531 pages cream)
#   Front cover:  2236–4036 px (6" wide)
#   Right bleed:  4036–4074 px
#   Top bleed:    0–37 px
#   Bottom bleed: 2737–2775 px

W_WRAP = 4074
H_WRAP = 2775
BLEED = 37           # 0.125" at 300 DPI
BACK_X0 = 37
BACK_X1 = 1837       # end of back cover / start of spine
SPINE_X0 = 1837
SPINE_X1 = 2236      # end of spine / start of front
FRONT_X0 = 2236
FRONT_X1 = 4036
LIVE_Y0 = BLEED + 80  # inner safety margin inside trim
LIVE_Y1 = H_WRAP - BLEED - 80

def generate_paperback_wrap():
    img = Image.new("RGB", (W_WRAP, H_WRAP), CREAM)
    draw = ImageDraw.Draw(img, "RGBA")

    pf_bold = FONTS / "PlayfairDisplay.ttf"
    pf_italic = FONTS / "PlayfairDisplay-Italic.ttf"
    mont = FONTS / "Montserrat.ttf"

    # Subtle background tint for spine area only — helps spine visually distinct
    # but keep it very subtle (cream-to-slightly-warmer cream)
    spine_tint = (248, 242, 228)  # slightly warmer cream
    draw.rectangle([SPINE_X0, 0, SPINE_X1, H_WRAP], fill=spine_tint)

    # Thin amber hairlines at spine boundaries — guide print alignment
    draw.rectangle([SPINE_X0, 0, SPINE_X0 + 1, H_WRAP], fill=AMBER + (120,))
    draw.rectangle([SPINE_X1 - 1, 0, SPINE_X1, H_WRAP], fill=AMBER + (120,))

    # === FRONT COVER (same typographic layout as eBook, scaled up slightly) ===
    def draw_centered_region(text, y, font_obj, fill, x0, x1, letter_spacing=0):
        region_w = x1 - x0
        if letter_spacing == 0:
            bbox = draw.textbbox((0, 0), text, font=font_obj)
            tw = bbox[2] - bbox[0]
            draw.text((x0 + (region_w - tw) // 2, y), text, font=font_obj, fill=fill)
            return
        total_w = 0
        widths = []
        for ch in text:
            bbox = draw.textbbox((0, 0), ch, font=font_obj)
            cw = bbox[2] - bbox[0]
            widths.append(cw); total_w += cw
        total_w += letter_spacing * (len(text) - 1)
        x = x0 + (region_w - total_w) // 2
        for ch, cw in zip(text, widths):
            draw.text((x, y), ch, font=font_obj, fill=fill)
            x += cw + letter_spacing

    # KDP-required outer gray border on the FRONT panel only (light-background rule).
    # The trim-line falls 0.125" from the panel edges; gray border lives just inside trim.
    KDP_EDGE_GRAY = (160, 160, 160)
    bleed_px = int(0.125 * 300)  # 37px at 300 DPI
    for offset in range(3):
        draw.rectangle(
            [FRONT_X0 + bleed_px + offset, bleed_px + offset,
             FRONT_X1 - bleed_px - offset, H_WRAP - bleed_px - offset],
            outline=KDP_EDGE_GRAY, width=1
        )

    # Decorative frame on front cover
    frame_inset = 100
    draw.rectangle(
        [FRONT_X0 + frame_inset, LIVE_Y0 + 20,
         FRONT_X1 - frame_inset, H_WRAP - LIVE_Y0 - 20],
        outline=AMBER + (80,), width=2
    )

    # Front: "The"
    draw_centered_region("The", 320, font(pf_italic, 130), BLACK, FRONT_X0, FRONT_X1)
    # Front: "ADHD"
    draw_centered_region("ADHD", 500, font(pf_bold, 460), BLACK, FRONT_X0, FRONT_X1, letter_spacing=10)
    # Front: "Advantage"
    draw_centered_region("Advantage", 1040, font(pf_italic, 265), AMBER, FRONT_X0, FRONT_X1)
    # Divider
    div_y = 1440
    div_w = 320
    div_x = FRONT_X0 + ((FRONT_X1 - FRONT_X0) - div_w) // 2
    draw.rectangle([div_x, div_y, div_x + div_w, div_y + 4], fill=AMBER + (220,))
    # 90-Day label
    draw_centered_region("· 90-DAY PLAN ·", 1500, font(mont, 46), AMBER, FRONT_X0, FRONT_X1, letter_spacing=14)
    # Subtitle
    subtitle_lines = [
        "AN ADULT'S 90-DAY PLAN TO",
        "REWIRE FOCUS, BEAT OVERWHELM,",
        "AND THRIVE WITH ADHD",
    ]
    sy = 1680
    for line in subtitle_lines:
        draw_centered_region(line, sy, font(mont, 58), BLACK, FRONT_X0, FRONT_X1, letter_spacing=5)
        sy += 96
    # BY
    draw_centered_region("B Y", 2360, font(mont, 40), MUTED, FRONT_X0, FRONT_X1, letter_spacing=22)
    # Author
    draw_centered_region("RAYAN", 2440, font(mont, 100), BLACK, FRONT_X0, FRONT_X1, letter_spacing=26)

    # Publisher mark front bottom-right
    mark_cx = FRONT_X1 - 90
    mark_cy = H_WRAP - 130
    r = 36
    draw.ellipse([mark_cx - r, mark_cy - r, mark_cx + r, mark_cy + r], outline=AMBER, width=4)
    mf = font(pf_bold, 42)
    mbox = draw.textbbox((0, 0), "R", font=mf)
    draw.text((mark_cx - (mbox[2] - mbox[0]) // 2,
               mark_cy - (mbox[3] - mbox[1]) // 2 - 4), "R", font=mf, fill=AMBER)

    # === SPINE (vertical text, reads top-to-bottom when book spine-up) ===
    # Method: render spine text onto a separate image then rotate
    spine_width_px = SPINE_X1 - SPINE_X0    # 399 px
    spine_height_px = H_WRAP                # 2775 px

    # Create a canvas sized as (height, width) so rotated text fits
    spine_img = Image.new("RGBA", (spine_height_px, spine_width_px), (0, 0, 0, 0))
    sd = ImageDraw.Draw(spine_img)

    # US spine convention: title reads bottom-to-top when viewed spine-out,
    # title is positioned at the TOP of the spine (closer to book's head),
    # author is positioned at the BOTTOM (closer to book's foot).
    # After CCW rotation: what's at RIGHT of source -> TOP of spine.
    # So draw TITLE on the RIGHT side of the source canvas, AUTHOR on the LEFT.

    # Spine author: "RAYAN" — goes on LEFT of source (becomes BOTTOM of spine)
    sa_font = font(mont, 90)
    abox = sd.textbbox((0, 0), "RAYAN", font=sa_font)
    aw = abox[2] - abox[0]
    ah = abox[3] - abox[1]
    sd.text((250, (spine_width_px - ah) // 2 - 30),
            "RAYAN", font=sa_font, fill=AMBER)

    # Spine title: "THE ADHD ADVANTAGE" — goes on RIGHT of source (becomes TOP of spine)
    st_font = font(pf_bold, 110)
    sbox = sd.textbbox((0, 0), "THE ADHD ADVANTAGE", font=st_font)
    sw = sbox[2] - sbox[0]
    sh = sbox[3] - sbox[1]
    sd.text((spine_height_px - sw - 250,
             (spine_width_px - sh) // 2 - 30),
            "THE ADHD ADVANTAGE", font=st_font, fill=BLACK)

    # Rotate 90° counter-clockwise so text reads bottom-to-top (standard US/UK spine)
    spine_rotated = spine_img.rotate(90, expand=True)
    # Paste onto main image at spine position
    img.paste(spine_rotated, (SPINE_X0, 0), spine_rotated)

    # === BACK COVER ===
    # Layout: small amber tag at top, italic serif hook, main description paragraph,
    # short bullet list of promises, author blurb, barcode placeholder, publisher mark.

    back_left = BACK_X0 + 140
    back_right = BACK_X1 - 140

    # Amber tag at top
    tag_font = font(mont, 38)
    tag_text = "ADULT ADHD · SELF-HELP"
    tbox = draw.textbbox((0, 0), tag_text, font=tag_font)
    # letter-spaced manually
    y = 180
    draw_centered_region(tag_text, y, tag_font, AMBER, back_left - 140, back_right + 140, letter_spacing=8)

    # Hook — italic serif pull-quote
    hook_font = font(pf_italic, 88)
    hook_y = 280
    hook_lines = [
        "Your brain is not broken.",
        "It was just never given",
        "the right manual.",
    ]
    for line in hook_lines:
        draw_centered_region(line, hook_y, hook_font, BLACK, back_left - 140, back_right + 140)
        hook_y += 110

    # Horizontal amber rule under hook
    rule_y = hook_y + 30
    draw.rectangle([back_left + 200, rule_y, back_right - 200, rule_y + 3], fill=AMBER + (200,))

    # Body paragraph (wrapped)
    body_font = font(mont, 40)
    body_text = (
        "The ADHD Advantage is a practical, compassionate, "
        "step-by-step system for adults who are newly diagnosed, "
        "self-identified, or simply exhausted by systems never "
        "built for how they think. Inside this book is a complete "
        "90-day plan to rebuild focus, beat overwhelm, and work "
        "with the brain you actually have — not the one the "
        "world keeps asking you to pretend to have."
    )
    # Simple word wrap
    from textwrap import wrap
    body_lines = wrap(body_text, width=48)
    by = rule_y + 80
    for line in body_lines:
        draw_centered_region(line, by, body_font, BLACK, back_left - 140, back_right + 140)
        by += 60

    # Promises list
    by += 50
    promise_font = font(mont, 38)
    promises = [
        "— A dedicated chapter for women readers.",
        "— Strategies for Rejection Sensitive Dysphoria.",
        "— US healthcare navigation for adults.",
        "— A concrete 90-day action plan.",
    ]
    for p in promises:
        draw_centered_region(p, by, promise_font, BLACK, back_left - 140, back_right + 140)
        by += 62

    # Author line at bottom
    by += 80
    author_back_font = font(pf_italic, 42)
    draw_centered_region("Written by Rayan — lived experience, no gatekeeping.",
                         by, author_back_font, MUTED, back_left - 140, back_right + 140)

    # Barcode placeholder — small box bottom-right of back cover (Amazon adds actual barcode)
    bc_w, bc_h = 400, 200
    bc_x = BACK_X1 - bc_w - 120
    bc_y = H_WRAP - bc_h - 140
    draw.rectangle([bc_x, bc_y, bc_x + bc_w, bc_y + bc_h], outline=MUTED, width=2)
    bc_label_font = font(mont, 28)
    draw.text((bc_x + 30, bc_y + bc_h // 2 - 20),
              "ISBN / BARCODE AREA\n(KDP auto-fills this)",
              font=bc_label_font, fill=MUTED)

    # Publisher mark back bottom-left
    mark_cx = BACK_X0 + 140
    mark_cy = H_WRAP - 140
    r = 32
    draw.ellipse([mark_cx - r, mark_cy - r, mark_cx + r, mark_cy + r], outline=AMBER, width=3)
    draw.text((mark_cx - 14, mark_cy - 22), "R", font=font(pf_bold, 38), fill=AMBER)

    # Save as JPEG preview
    preview_path = HERE / "ADHD-Advantage-Cover-Wrap.jpg"
    img.save(preview_path, "JPEG", quality=95, optimize=True, dpi=(300, 300))
    print(f"Wrap preview saved → {preview_path}")
    print(f"   Size: {W_WRAP}x{H_WRAP}, {preview_path.stat().st_size/1024:.1f} KB")

    # Convert to PDF @ 300 DPI — KDP requires PDF for paperback cover
    pdf_path = HERE / "ADHD-Advantage-Cover-Wrap.pdf"
    # 1 pt = 1/72 inch, and 300 DPI means we need the PDF page size in points
    pdf_w_pt = W_WRAP / 300 * 72   # 13.58" × 72 = 977.76 pt
    pdf_h_pt = H_WRAP / 300 * 72   # 9.25"  × 72 = 666 pt
    c = canvas.Canvas(str(pdf_path), pagesize=(pdf_w_pt, pdf_h_pt))
    c.drawImage(str(preview_path), 0, 0, width=pdf_w_pt, height=pdf_h_pt, preserveAspectRatio=False)
    c.save()
    print(f"Wrap PDF saved → {pdf_path}")
    print(f"   Page: {pdf_w_pt/72:.2f}\" × {pdf_h_pt/72:.2f}\" @ 300 DPI")
    print(f"   Spine width: 1.33\" (for 531 pages cream B&W)")
    return preview_path, pdf_path


if __name__ == "__main__":
    print("=" * 60)
    print("  Generating KDP-ready covers for The ADHD Advantage")
    print("=" * 60)
    print()
    ebook_file = generate_ebook_cover()
    print()
    wrap_jpg, wrap_pdf = generate_paperback_wrap()
    print()
    print("=" * 60)
    print("  Done. Both covers KDP-ready.")
    print("=" * 60)
    print(f"  eBook:    {ebook_file.name}    (upload to Kindle eBook)")
    print(f"  Wrap:     {wrap_pdf.name}    (upload to Paperback)")
    print(f"  Preview:  {wrap_jpg.name}    (visual preview only)")
