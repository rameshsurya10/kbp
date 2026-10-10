import os
import subprocess
from pathlib import Path
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
OUTPUT_DIR = PROJECT_ROOT / "output"
BASE_IMAGE = COVER_DIR / "cover-final-front.png"

def build_paperback_cover():
    """Generates the 12.5x9 wrap-around PDF for the paperback."""
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@400;600&display=swap" rel="stylesheet">
        <style>
            @page {{
                size: 12.6238in 9.25in;
                margin: 0;
            }}
            body {{
                margin: 0;
                padding: 0;
                width: 12.6238in;
                height: 9.25in;
                background-color: #F4EFE6;
                display: flex;
                flex-direction: row;
                font-family: 'Playfair Display', serif;
                color: #7A8B6F;
            }}
            /* Back Cover (6in trim + 0.125in left bleed) */
            .back {{
                width: 6.125in;
                height: 9.25in;
                position: relative;
                color: #2D2D2D;
                padding: 1in;
                box-sizing: border-box;
            }}
            .back-tagline {{
                font-weight: bold;
                font-size: 18pt;
                margin-bottom: 0.5in;
            }}
            .back-bullets {{
                font-size: 14pt;
                line-height: 1.6;
                margin-bottom: 1in;
            }}
            /* Sits ABOVE the barcode band. KDP overlays a ~2 x 1.2in barcode at the
               bottom-right of the back cover (0.25in from the trim edges), and the
               print previewer showed it printing straight over the category line and
               the author bio. Anchoring at 1.65in keeps this block clear of it. */
            .back-bottom {{
                position: absolute;
                bottom: 1.65in;
                left: 1in;
                right: 1in;
                font-size: 10pt;
            }}
            
            /* Spine (166 pages × 0.002252 = 0.3738in) */
            .spine {{
                width: 0.3738in;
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
                font-size: 14pt;
                letter-spacing: 2px;
            }}
            /* KDP rejected this cover on 2026-09-24: spine text must sit at least
               0.375in from the trimmed top and bottom edges. The element rotates
               about its own centre, so half the text length extends BELOW this
               anchor: at bottom 0.5in the glyphs reached ~0.07in from the trim
               line. 1.3in leaves roughly 0.77in of clearance. */
            .spine-author {{
                position: absolute;
                bottom: 1.3in;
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
                A modern guide to indoor rabbit care, written for the renter, the apartment owner, and the first-time bunny adopter.
            </div>
            <ul class="back-bullets">
                <li>Set up week 1 without overwhelm.</li>
                <li>Decode your rabbit's body language.</li>
                <li>Bond a second rabbit safely.</li>
                <li>Recognize emergencies before they become emergencies.</li>
            </ul>
            <div class="back-bottom">
                <p><strong>Crafts, Hobbies & Home / Pets & Pet Care / Rabbits</strong></p>
                <p>Bruce Nik is a long-time house rabbit owner who advocates for free-roam indoor living and modern enrichment-based care.</p>
                <!-- Barcode area intentionally left EMPTY: KDP overlays its own white-backed
                     barcode bottom-right of the back cover. Never draw a white block or a
                     placeholder label here - it prints. -->
            </div>
        </div>
        <div class="spine">
            <div class="spine-text">BURROW & BOND</div>
            <div class="spine-author">BRUCE NIK</div>
        </div>
        <div class="front">
            <div class="front-bg"></div>
        </div>
    </body>
    </html>
    """
    
    font_config = FontConfiguration()
    OUTPUT_DIR.mkdir(exist_ok=True)
    out_path = OUTPUT_DIR / "Burrow-and-Bond-Cover-Wrap.pdf"
    HTML(string=html_content).write_pdf(out_path, font_config=font_config)
    print(f"Generated Paperback Cover: {out_path}")

if __name__ == "__main__":
    if not BASE_IMAGE.exists():
        print(f"Error: Base image not found at {BASE_IMAGE}")
        print("Please generate the base cover image first.")
    else:
        build_paperback_cover()
        print("Done!")
