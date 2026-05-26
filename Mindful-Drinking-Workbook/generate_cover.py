import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from weasyprint import HTML
from weasyprint.text.fonts import FontConfiguration

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
OUTPUT_DIR = PROJECT_ROOT / "output"

# Front-cover illustration: eucalyptus line art on a transparent background,
# extracted from the original AI render. The title/subtitle/author are NOT
# baked into any image — they are rendered as live text below, so their
# distance from the trim edge is controlled by the layout, not by an AI tool.
EUCALYPTUS = COVER_DIR / "eucalyptus.png"

TITLE_LINES = ["The Mindful", "Drinking", "Workbook"]
SPINE_TITLE = "MINDFUL DRINKING WORKBOOK"
SUBTITLE_LINES = ["A 90-Day Plan to Reset Your", "Relationship With Alcohol"]
AUTHOR = "Hannah Beckett"

PAGE_COUNT = 163
SPINE_WIDTH_INCHES = 0.4075  # 0.0025 in/page, B&W cream paper: 163 * 0.0025

# --- KDP geometry -----------------------------------------------------------
# Trim is 6 x 9 in. Bleed is 0.125 in beyond trim on every outer edge, so the
# wrap page is (6.125 * 2 + spine) wide x 9.25 in tall. KDP requires all live
# text/art to sit >= 0.375 in inside the *trim* edge. Trim sits 0.125 in inside
# the page edge, so any text must be >= 0.5 in from a page edge. The front
# content box below is inset well past that minimum.
BLEED = 0.125
TRIM_W, TRIM_H = 6.0, 9.0
PANEL_W = TRIM_W + BLEED        # 6.125 in (one outer bleed edge per side panel)
PAGE_H = TRIM_H + 2 * BLEED     # 9.25 in
WRAP_W = PANEL_W * 2 + SPINE_WIDTH_INCHES

# --- Palette ----------------------------------------------------------------
CREAM = "#F4EFE6"
SAGE = "#7A8B6F"
DEEP_SAGE = "#5A6850"
INK = "#2D2D2D"

FONT_LINK = (
    '<link href="https://fonts.googleapis.com/css2?'
    "family=Playfair+Display:ital,wght@0,400;0,700;1,400&"
    'family=Inter:wght@400;600&display=swap" rel="stylesheet">'
)


def front_cover_css(prefix, pad_top, pad_right, pad_bottom, pad_left, title_pt):
    """CSS for the front-cover content block.

    All elements scale off `title_pt` so the print panel and the eBook render
    stay visually identical. The content box is absolutely positioned with the
    given paddings, which is where the KDP safe zone is enforced.
    """
    return f"""
        .{prefix}-inner {{
            position: absolute;
            top: {pad_top}in; right: {pad_right}in;
            bottom: {pad_bottom}in; left: {pad_left}in;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
        }}
        .{prefix}-title {{
            font-family: 'Playfair Display', serif;
            font-weight: 700;
            font-size: {title_pt}pt;
            line-height: 1.08;
            color: {INK};
        }}
        .{prefix}-euc {{
            height: {title_pt * 0.0489}in;
            margin-top: {title_pt * 0.0102}in;
        }}
        .{prefix}-subtitle {{
            font-family: 'Playfair Display', serif;
            font-style: italic;
            font-weight: 400;
            font-size: {title_pt * 0.32}pt;
            line-height: 1.5;
            color: {DEEP_SAGE};
            margin-top: {title_pt * 0.0114}in;
        }}
        .{prefix}-author {{
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            font-size: {title_pt * 0.29}pt;
            letter-spacing: 3px;
            text-transform: uppercase;
            color: {INK};
            margin-top: {title_pt * 0.0136}in;
        }}
    """


def front_cover_html(prefix):
    """The front-cover content block markup."""
    title = "<br>".join(TITLE_LINES)
    subtitle = "<br>".join(SUBTITLE_LINES)
    return f"""
        <div class="{prefix}-inner">
            <div class="{prefix}-title">{title}</div>
            <img class="{prefix}-euc" src="file://{EUCALYPTUS.absolute()}">
            <div class="{prefix}-subtitle">{subtitle}</div>
            <div class="{prefix}-author">{AUTHOR}</div>
        </div>
    """


def build_paperback_cover():
    """Generates the wrap-around print cover PDF (back + spine + front)."""
    # Front panel: bleed on top/right/bottom; the left edge is the spine fold.
    # Paddings give >= 0.7 in clearance from every trim edge (min is 0.375 in)
    # and keep the content visually centred in the 6 x 9 trimmed area.
    front_css = front_cover_css(
        "fc",
        pad_top=0.85,
        pad_right=0.95,
        pad_bottom=0.85,
        pad_left=0.825,
        title_pt=44,
    )

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        {FONT_LINK}
        <style>
            @page {{ size: {WRAP_W}in {PAGE_H}in; margin: 0; }}
            body {{
                margin: 0;
                padding: 0;
                width: {WRAP_W}in;
                height: {PAGE_H}in;
                background-color: {CREAM};
                display: flex;
                flex-direction: row;
                font-family: 'Playfair Display', serif;
                color: {INK};
            }}

            /* Back cover (6in trim + 0.125in left bleed) */
            .back {{
                width: {PANEL_W}in;
                height: {PAGE_H}in;
                position: relative;
                padding: 1in;
                box-sizing: border-box;
                background-color: {SAGE};
                color: {CREAM};
            }}
            .back-tagline {{
                font-weight: bold;
                font-size: 16pt;
                margin-bottom: 0.5in;
                font-style: italic;
            }}
            .back-bullets {{
                font-size: 13pt;
                line-height: 1.6;
                margin-bottom: 1in;
            }}
            /* Right-side column. The bottom-left ~2x1.2in of the back panel
               is left clear for the barcode KDP places automatically (it
               prints bottom-right in the reader's view). */
            .back-bottom {{
                position: absolute;
                bottom: 0.7in;
                left: 2.6in;
                right: 0.8in;
                font-size: 10pt;
            }}

            /* Spine */
            .spine {{
                width: {SPINE_WIDTH_INCHES}in;
                height: {PAGE_H}in;
                background-color: {CREAM};
                position: relative;
            }}
            .spine-text {{
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%) rotate(-90deg);
                white-space: nowrap;
                font-weight: bold;
                font-size: 12pt;
                letter-spacing: 2px;
                color: {SAGE};
            }}
            .spine-author {{
                position: absolute;
                bottom: 1.3in;
                left: 50%;
                transform: translateX(-50%) rotate(-90deg);
                transform-origin: center center;
                white-space: nowrap;
                font-family: 'Inter', sans-serif;
                font-size: 10pt;
                color: {INK};
            }}

            /* Front cover (6in trim + 0.125in right bleed) */
            .front {{
                width: {PANEL_W}in;
                height: {PAGE_H}in;
                position: relative;
                background-color: {CREAM};
            }}
            {front_css}
        </style>
    </head>
    <body>
        <div class="back">
            <div class="back-tagline">
                A 90-Day Plan to Reset Your Relationship With Alcohol
            </div>
            <ul class="back-bullets">
                <li>Notice your patterns without judgment</li>
                <li>Experiment with alcohol-free days</li>
                <li>Integrate a future default that works for you</li>
            </ul>
            <div class="back-bottom">
                <p><strong>Self-Help / Substance Abuse / Alcoholism</strong></p>
                <p>Hannah Beckett writes about the small, unglamorous
                   decisions that change a life.</p>
            </div>
        </div>
        <div class="spine">
            <div class="spine-text">{SPINE_TITLE}</div>
            <div class="spine-author">{AUTHOR.upper()}</div>
        </div>
        <div class="front">
            {front_cover_html("fc")}
        </div>
    </body>
    </html>
    """

    font_config = FontConfiguration()
    OUTPUT_DIR.mkdir(exist_ok=True)
    out_path = OUTPUT_DIR / "Mindful-Drinking-Workbook-Cover-Wrap.pdf"
    HTML(string=html_content).write_pdf(out_path, font_config=font_config)
    print(f"Generated Paperback Cover: {out_path}")


def build_ebook_cover():
    """Generates the Kindle eBook cover (1600 x 2560 JPEG, RGB).

    The eBook has no trim/bleed, so the same front-cover design renders on a
    plain 1.6:1 canvas with uniform margins. Rendered via PDF -> high-DPI
    raster -> resize so the output is sharp at the exact Kindle spec.
    """
    EBOOK_W, EBOOK_H = 6.0, 9.6  # inches, 0.625 aspect == 1600 x 2560 px
    front_css = front_cover_css(
        "eb",
        pad_top=0.75,
        pad_right=0.75,
        pad_bottom=0.75,
        pad_left=0.75,
        title_pt=44 * (EBOOK_H / PAGE_H),  # scale to keep proportions identical
    )

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        {FONT_LINK}
        <style>
            @page {{ size: {EBOOK_W}in {EBOOK_H}in; margin: 0; }}
            body {{
                margin: 0;
                width: {EBOOK_W}in;
                height: {EBOOK_H}in;
                background-color: {CREAM};
                position: relative;
            }}
            {front_css}
        </style>
    </head>
    <body>
        {front_cover_html("eb")}
    </body>
    </html>
    """

    font_config = FontConfiguration()
    OUTPUT_DIR.mkdir(exist_ok=True)
    ebook_out = OUTPUT_DIR / "Mindful-Drinking-Workbook-Cover-eBook.jpg"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_pdf = Path(tmp) / "ebook.pdf"
        HTML(string=html_content).write_pdf(tmp_pdf, font_config=font_config)
        # 300 DPI raster -> 1800 x 2880, then resize to the exact Kindle spec.
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-singlefile",
             str(tmp_pdf), str(Path(tmp) / "ebook")],
            check=True,
        )
        raster = Image.open(Path(tmp) / "ebook.png").convert("RGB")
        raster = raster.resize((1600, 2560), Image.LANCZOS)
        raster.save(ebook_out, "JPEG", quality=92, optimize=True)

    print(f"Generated eBook Cover: {ebook_out}")


if __name__ == "__main__":
    if not EUCALYPTUS.exists():
        print(f"Error: eucalyptus illustration not found at {EUCALYPTUS}")
        print("Run the extraction step to create cover/eucalyptus.png first.")
    else:
        build_paperback_cover()
        build_ebook_cover()
        print("Done!")
