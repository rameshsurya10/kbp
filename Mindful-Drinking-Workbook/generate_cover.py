import os
import subprocess
from pathlib import Path
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
OUTPUT_DIR = PROJECT_ROOT / "output"
BASE_IMAGE = COVER_DIR / "cover-final.png"

TITLE = "The Mindful Drinking Workbook"
SUBTITLE = "A 90-Day Plan to Reset Your Relationship With Alcohol"
AUTHOR = "Hannah Beckett"
# Final interior build is 163 pages (photos now inline in chapters, not a
# separate 16-page color gallery).
# Spine width = 0.0025 in/page for B&W cream paper: 163 * 0.0025 = 0.4075 in.
# CONFIRM the exact spine at upload time with KDP's cover template generator.
PAGE_COUNT = 163
SPINE_WIDTH_INCHES = 0.4075

def build_paperback_cover():
    """Generates the wrap-around PDF for the paperback."""
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@400;600&display=swap" rel="stylesheet">
        <style>
            @page {{
                size: {6.125 * 2 + SPINE_WIDTH_INCHES}in 9.25in;
                margin: 0;
            }}
            body {{
                margin: 0;
                padding: 0;
                width: {6.125 * 2 + SPINE_WIDTH_INCHES}in;
                height: 9.25in;
                background-color: #F4EFE6;
                display: flex;
                flex-direction: row;
                font-family: 'Playfair Display', serif;
                color: #2D2D2D;
            }}
            /* Back Cover (6in trim + 0.125in left bleed) */
            .back {{
                width: 6.125in;
                height: 9.25in;
                position: relative;
                color: #2D2D2D;
                padding: 1in;
                box-sizing: border-box;
                background-color: #7A8B6F;
                color: #F4EFE6;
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
            .back-bottom {{
                position: absolute;
                bottom: 0.5in;
                left: 1in;
                right: 1in;
                font-size: 10pt;
            }}
            
            /* Spine */
            .spine {{
                width: {SPINE_WIDTH_INCHES}in;
                height: 9.25in;
                background-color: #F4EFE6;
                position: relative;
                border-left: 1px dashed #ddd;
                border-right: 1px dashed #ddd;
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
                color: #7A8B6F;
            }}
            .spine-author {{
                position: absolute;
                bottom: 0.5in;
                left: 50%;
                transform: translateX(-50%) rotate(-90deg);
                white-space: nowrap;
                font-family: 'Inter', sans-serif;
                font-size: 10pt;
                color: #2D2D2D;
            }}

            /* Front Cover (6in trim + 0.125in right bleed) */
            .front {{
                width: 6.125in;
                height: 9.25in;
                position: relative;
            }}
            .front-bg {{
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background-image: url('file://{BASE_IMAGE.absolute()}');
                background-size: cover;
                background-position: center;
            }}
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
                <p>Hannah Beckett writes about the small, unglamorous decisions that change a life.</p>
                <div style="width: 2in; height: 1.2in; background: white; border: 1px solid #ccc; margin-top: 10px; display: flex; align-items: center; justify-content: center; color: #999;">ISBN Barcode</div>
            </div>
        </div>
        <div class="spine">
            <div class="spine-text">{TITLE.upper()}</div>
            <div class="spine-author">{AUTHOR.upper()}</div>
        </div>
        <div class="front">
            <div class="front-bg"></div>
        </div>
    </body>
    </html>
    """
    
    font_config = FontConfiguration()
    OUTPUT_DIR.mkdir(exist_ok=True)
    out_path = OUTPUT_DIR / "Mindful-Drinking-Workbook-Cover-Wrap.pdf"
    HTML(string=html_content).write_pdf(out_path, font_config=font_config)
    print(f"Generated Paperback Cover: {out_path}")
    
    # Generate the eBook cover as a TRUE JPEG. KDP validates the file header,
    # not the extension — copying a .png to a .jpg name would be rejected.
    from PIL import Image
    ebook_out = OUTPUT_DIR / "Mindful-Drinking-Workbook-Cover-eBook.jpg"
    Image.open(BASE_IMAGE).convert("RGB").save(ebook_out, "JPEG", quality=92, optimize=True)
    print(f"Generated eBook Cover: {ebook_out}")

if __name__ == "__main__":
    if not BASE_IMAGE.exists():
        print(f"Error: Base image not found at {BASE_IMAGE}")
        print("Please generate the base cover image first.")
    else:
        build_paperback_cover()
        print("Done!")
