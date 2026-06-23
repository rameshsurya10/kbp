"""
Cover generator — Haul Pass Book 1: CDL Hazmat Endorsement.

Builds the cover entirely from live text + CSS/SVG (gradient, empty-diamond
motif, dark title band). NOTHING is baked into an AI raster, so:
  * the title can never drift into the trim edge (safe zones are enforced here),
  * no badge cluster or stray marketing claim can sneak back in,
  * output is vector -> effectively infinite DPI for print.

Design is locked to the marketing verdict: TYPE-LED, empty-diamond motif,
NO truck photo, NO icon badges. Back-cover copy is the vetted, compliant text
from COVER-BRIEF.md (non-affiliation disclaimer included; no DMV/FMCSA/TSA
claims of affiliation).

Outputs:
    output/CDL-Hazmat-Cover-Wrap.pdf   full paperback wrap (back+spine+front)
    output/CDL-Hazmat-Cover-eBook.jpg  Kindle front (1600 x 2560)

Requires: weasyprint, Pillow, poppler-utils (pdftoppm). Fonts are bundled in
cover/fonts/ (Anton, Oswald) so the build is reproducible offline.
"""

import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from weasyprint import HTML
from weasyprint.text.fonts import FontConfiguration

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
FONT_DIR = COVER_DIR / "fonts"
OUTPUT_DIR = PROJECT_ROOT / "output"

# --- Content ----------------------------------------------------------------
SERIES = "HAUL PASS"
TITLE_TOP = "HAZMAT"
TITLE_BOT = "ENDORSEMENT"
SUBTITLE = "CDL STUDY GUIDE 2026 &nbsp;&middot;&nbsp; 350+ PRACTICE QUESTIONS &nbsp;&middot;&nbsp; 3 FULL-LENGTH TESTS"
AUTHOR = "WADE CALLOWAY"
SPINE_TITLE = "HAUL PASS &nbsp;&middot;&nbsp; HAZMAT ENDORSEMENT"

# --- KDP geometry -----------------------------------------------------------
PAGE_COUNT = 206  # post QR-removal + KDP rejection fixes (2026-06-13)
SPINE_WIDTH_INCHES = round(PAGE_COUNT * 0.002252, 4)  # white paper: 0.002252 in/page
BLEED = 0.125
TRIM_W, TRIM_H = 6.0, 9.0
PANEL_W = TRIM_W + BLEED          # one outer bleed edge per side panel
PAGE_H = TRIM_H + 2 * BLEED       # 9.25 in
WRAP_W = PANEL_W * 2 + SPINE_WIDTH_INCHES

# --- Palette ----------------------------------------------------------------
ORANGE_HI = "#F2701E"
ORANGE_MID = "#D8451A"
OXBLOOD = "#7A1C0D"
OXBLOOD_DK = "#4F1206"
CHAR = "#17120F"           # dark title band / spine / back panel
OFFWHITE = "#F5EDDF"
AMBER = "#F0A24E"
MUTED = "#B9A99A"

GRADIENT = (
    f"radial-gradient(ellipse 125% 95% at 50% 36%, "
    f"{ORANGE_HI} 0%, {ORANGE_MID} 38%, {OXBLOOD} 72%, {OXBLOOD_DK} 100%)"
)

FONT_FACE = f"""
    @font-face {{ font-family: 'Anton'; src: url('file://{(FONT_DIR/'Anton-Regular.ttf').absolute()}'); }}
    @font-face {{ font-family: 'Oswald'; src: url('file://{(FONT_DIR/'Oswald.ttf').absolute()}'); font-weight: 200 700; }}
"""


def front_styles(prefix, scale=1.0):
    """Front-cover art + text. `scale` keeps the eBook visually identical to
    the print panel. All text sits well inside the KDP safe zone."""
    title_pt = 50 * scale
    return f"""
        .{prefix} {{
            position: relative;
            overflow: hidden;
            background: {GRADIENT};
        }}
        .{prefix} .diamond, .{prefix} .diamond2 {{
            position: absolute; left: 50%; top: 50%;
            transform: translate(-50%, -50%) rotate(45deg);
            box-sizing: border-box;
        }}
        .{prefix} .diamond {{
            width: {4.7*scale}in; height: {4.7*scale}in;
            border: {2.4*scale}px solid rgba(242,160,80,0.55);
        }}
        .{prefix} .diamond2 {{
            width: {3.35*scale}in; height: {3.35*scale}in;
            border: {1.6*scale}px solid rgba(242,160,80,0.30);
        }}
        .{prefix} .banner {{
            position: absolute; top: {0.55*scale}in; left: 0; right: 0;
            text-align: center;
        }}
        .{prefix} .banner .pill {{
            display: inline-block; background: {CHAR};
            padding: {0.07*scale}in {0.22*scale}in;
            font-family: 'Oswald'; font-weight: 600;
            font-size: {title_pt*0.30}pt; letter-spacing: {0.05*scale}in;
            color: {OFFWHITE}; text-indent: {0.05*scale}in;
            border: {1*scale}px solid rgba(242,160,80,0.55);
        }}
        .{prefix} .band {{
            position: absolute; left: 0; right: 0; top: 50%;
            transform: translateY(-50%);
            background: {CHAR};
            padding: {0.34*scale}in {0.5*scale}in {0.30*scale}in;
            text-align: center;
        }}
        .{prefix} .title {{
            font-family: 'Anton'; color: {OFFWHITE};
            font-size: {title_pt}pt; line-height: 0.98;
            letter-spacing: {0.5*scale}px;
        }}
        .{prefix} .rule-amber {{
            width: 78%; height: {2*scale}px; background: {AMBER};
            margin: {0.14*scale}in auto {0.12*scale}in;
        }}
        .{prefix} .subtitle {{
            font-family: 'Oswald'; font-weight: 500;
            font-size: {title_pt*0.182}pt; letter-spacing: {0.7*scale}px;
            color: {OFFWHITE};
        }}
        .{prefix} .author {{
            position: absolute; bottom: {0.62*scale}in; left: 0; right: 0;
            text-align: center;
            font-family: 'Oswald'; font-weight: 600;
            font-size: {title_pt*0.34}pt; letter-spacing: {0.10*scale}in;
            color: {OFFWHITE}; text-indent: {0.10*scale}in;
        }}
    """


def front_markup(prefix):
    return f"""
        <div class="{prefix}">
            <div class="diamond"></div>
            <div class="diamond2"></div>
            <div class="banner"><span class="pill">{SERIES}</span></div>
            <div class="band">
                <div class="title">{TITLE_TOP}</div>
                <div class="title">{TITLE_BOT}</div>
                <div class="rule-amber"></div>
                <div class="subtitle">{SUBTITLE}</div>
            </div>
            <div class="author">{AUTHOR}</div>
        </div>
    """


def build_wrap():
    """Full paperback wrap PDF: back (left) + spine + front (right)."""
    html = f"""<!DOCTYPE html><html><head><style>
        {FONT_FACE}
        @page {{ size: {WRAP_W}in {PAGE_H}in; margin: 0; }}
        body {{ margin: 0; width: {WRAP_W}in; height: {PAGE_H}in; display: flex; }}

        /* BACK (6in trim + 0.125in outer bleed on its left) */
        .back {{
            width: {PANEL_W}in; height: {PAGE_H}in; position: relative;
            background: {CHAR}; color: {OFFWHITE};
            padding: 0.85in 0.7in 0.7in 0.8in; box-sizing: border-box;
        }}
        .back h2 {{ font-family: 'Oswald'; font-weight: 700; font-size: 16pt;
            line-height: 1.18; margin: 0 0 0.12in; text-transform: uppercase; }}
        .back h2 .hl {{ color: {AMBER}; }}
        .back .lede {{ font-family: 'Oswald'; font-weight: 500; font-size: 11.5pt;
            color: {AMBER}; margin: 0 0 0.26in; }}
        .back .inside {{ font-family: 'Oswald'; font-weight: 600; font-size: 11pt;
            letter-spacing: 2px; color: {OFFWHITE}; margin: 0 0 0.10in; }}
        .back ul {{ font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt;
            line-height: 1.4; color: {OFFWHITE}; margin: 0 0 0.24in; padding-left: 0.22in; }}
        .back li {{ margin-bottom: 0.10in; }}
        .back .who {{ font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt;
            line-height: 1.45; color: {OFFWHITE}; margin: 0 0 0.18in; }}
        .back .series {{ font-family: 'Oswald'; font-weight: 600; font-size: 11pt;
            color: {AMBER}; margin: 0; }}
        .back .disclaimer {{ position: absolute; left: 0.8in; bottom: 0.55in;
            width: 2.35in; font-family: 'Oswald'; font-weight: 300; font-size: 7.5pt;
            line-height: 1.35; color: {MUTED}; }}
        /* No manual barcode box — KDP overlays its own barcode (with its own
           white background) bottom-right. We only keep that corner clear of
           text (the disclaimer is narrowed to ~2.35in so it never reaches it). */

        /* SPINE */
        .spine {{ width: {SPINE_WIDTH_INCHES}in; height: {PAGE_H}in;
            background: {CHAR}; position: relative; }}
        .spine .t {{ position: absolute; top: 50%; left: 50%;
            transform: translate(-50%,-50%) rotate(-90deg); white-space: nowrap;
            font-family: 'Oswald'; font-weight: 600; font-size: 8.5pt;
            letter-spacing: 1.5px; color: {OFFWHITE}; }}
        .spine .a {{ position: absolute; bottom: 1.15in; left: 50%;
            transform: translateX(-50%) rotate(-90deg); white-space: nowrap;
            font-family: 'Oswald'; font-weight: 600; font-size: 8pt;
            letter-spacing: 1px; color: {AMBER}; }}

        /* FRONT (6in trim + 0.125in outer bleed on its right) */
        .front {{ width: {PANEL_W}in; height: {PAGE_H}in; }}
        {front_styles("front", scale=1.0)}
    </style></head><body>
        <div class="back">
            <h2>Pass the Hazmat endorsement &mdash; <span class="hl">with a guide that actually teaches it.</span></h2>
            <p class="lede">You need 24 of 30 right. This guide gets you there.</p>
            <p class="inside">WHAT'S INSIDE</p>
            <ul>
                <li>Every tested topic in plain English &mdash; hazard classes, the Hazmat Table, shipping papers, placards, loading, driving rules, emergencies, and security.</li>
                <li>350+ original practice questions, every answer explained so you learn <em>why</em>.</li>
                <li>3 full-length tests built to match the real 30-question exam &mdash; plus memory hooks and a &ldquo;most-missed traps&rdquo; section for the questions people fail.</li>
            </ul>
            <p class="who">For first-time applicants, drivers retesting, and anyone who learns better from clear explanations than from a wall of questions.</p>
            <p class="series">Book 1 in the Haul Pass CDL series.</p>
            <div class="disclaimer">This book is an independent study aid and is not affiliated with, endorsed by, or sponsored by any DMV, the FMCSA, the TSA, AAMVA, or any government agency. It does not guarantee any exam result. Always consult your state&rsquo;s official CDL manual for current requirements.</div>
        </div>
        <div class="spine">
            <div class="t">{SPINE_TITLE}</div>
            <div class="a">{AUTHOR}</div>
        </div>
        <div class="front">{front_markup("front")}</div>
    </body></html>"""

    OUTPUT_DIR.mkdir(exist_ok=True)
    out = OUTPUT_DIR / "CDL-Hazmat-Cover-Wrap.pdf"
    HTML(string=html).write_pdf(out, font_config=FontConfiguration())
    print(f"  spine width: {SPINE_WIDTH_INCHES}in  |  wrap: {WRAP_W:.4f} x {PAGE_H}in")
    print(f"✓ Wrap PDF:  {out}")


def build_ebook():
    """Kindle front cover, 1600 x 2560 JPEG (RGB)."""
    EB_W, EB_H = 6.0, 9.6  # 0.625 aspect == 1600 x 2560
    scale = EB_H / PAGE_H
    html = f"""<!DOCTYPE html><html><head><style>
        {FONT_FACE}
        @page {{ size: {EB_W}in {EB_H}in; margin: 0; }}
        body {{ margin: 0; width: {EB_W}in; height: {EB_H}in; }}
        .front {{ width: {EB_W}in; height: {EB_H}in; }}
        {front_styles("front", scale=scale)}
    </style></head><body>
        <div class="front">{front_markup("front")}</div>
    </body></html>"""

    OUTPUT_DIR.mkdir(exist_ok=True)
    out = OUTPUT_DIR / "CDL-Hazmat-Cover-eBook.jpg"
    with tempfile.TemporaryDirectory() as tmp:
        tmp_pdf = Path(tmp) / "eb.pdf"
        HTML(string=html).write_pdf(tmp_pdf, font_config=FontConfiguration())
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                        str(tmp_pdf), str(Path(tmp) / "eb")], check=True)
        img = Image.open(Path(tmp) / "eb.png").convert("RGB").resize((1600, 2560), Image.LANCZOS)
        img.save(out, "JPEG", quality=92, optimize=True)
    print(f"✓ eBook JPG: {out}  (1600 x 2560)")


if __name__ == "__main__":
    missing = [f for f in (FONT_DIR / "Anton-Regular.ttf", FONT_DIR / "Oswald.ttf") if not f.exists()]
    if missing:
        raise SystemExit(f"Missing bundled fonts: {missing}. See cover/fonts/.")
    build_wrap()
    build_ebook()
    print("Done.")
