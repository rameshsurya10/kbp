"""
Cover build for *Calm the Chaos*.

PRINT WRAP (the file KDP rejected before): the title, subtitle, author, badges
and all selling copy are NOT baked into any image. The AI art is used as a
*text-free* background only (cover/wrap-background.png); every piece of type is
rendered as live HTML/CSS text whose distance from the trim edge is fixed by
the layout, not by an image generator. Same margin-safe method that cleared the
Mindful Drinking Workbook cover rejection.

  KDP rule: live text/art must sit >= 0.375 in inside the *trim* edge. Trim is
  0.125 in inside the page edge, so text must be >= 0.5 in from any page edge.
  Every text block below is inset past that minimum; the spine carries no text
  (138 pp / 0.31 in spine is too narrow to risk); and the bottom-left ~2.2x1.4
  in of the back panel is left clear for KDP's auto-placed barcode.

EBOOK: the Kindle cover has no trim/bleed, so the margin rule does not apply;
it is rebuilt unchanged from cover/ebook-source.png.

Outputs:
  - output/Calm-the-Chaos-Cover-Wrap.pdf   (12.5608 x 9.25 in)
  - output/Calm-the-Chaos-Cover-eBook.jpg  (1600 x 2560 px RGB)
"""

import tempfile
from pathlib import Path

from PIL import Image
from weasyprint import HTML
from weasyprint.text.fonts import FontConfiguration

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
OUTPUT_DIR = PROJECT_ROOT / "output"

WRAP_BG = COVER_DIR / "wrap-background.png"   # text-free AI art (back|spine|front)
EBOOK_SRC = COVER_DIR / "ebook-source.png"    # Kindle front (baked text OK on eBook)

# --- KDP geometry (matches interior output/Calm-the-Chaos-KDP.pdf) ----------
TRIM_W, TRIM_H = 6.0, 9.0
BLEED = 0.125
PAGE_COUNT = 138
PAPER_THICKNESS = 0.002252            # white paper, B&W
SPINE_W = PAGE_COUNT * PAPER_THICKNESS  # 0.3108 in

PANEL_W = TRIM_W + BLEED              # 6.125 in (one outer bleed edge per panel)
WRAP_W = PANEL_W * 2 + SPINE_W       # 12.5608 in
WRAP_H = TRIM_H + 2 * BLEED          # 9.25 in
DPI = 300

# --- Palette (COVER-BRIEF.md) -----------------------------------------------
CREAM = "#F5EFE6"
NAVY = "#26344B"        # strong title / matches painted spine band
SAGE = "#7E9070"
TERRACOTTA = "#C97B5B"  # warm accent
CHARCOAL = "#2E2E2E"    # body / subtitle
HEART = f'<span style="color:{TERRACOTTA}">&#10084;</span>'

# --- Front copy -------------------------------------------------------------
TITLE_SCRIPT = "Calm the"
TITLE_MAIN = "CHAOS"
SUBTITLE = "THE ADHD CLEANING WORKBOOK"
FOR_WOMEN = "&#10022;&nbsp;&nbsp;FOR WOMEN&nbsp;&nbsp;&#10022;"
BADGE_LINES = ["Simple", "Systems.", "Real Calm.", "You&rsquo;ve", "Got This."]
AUTHOR = "MAREN QUINN"
TAGLINE = f"&#10070;&nbsp; Create Calm. Build Habits. Live Lighter. &nbsp;&#10070;"
FRONT_FEATURES = [
    ("&#9998;", "WORKBOOK"),
    ("&#9776;", "30-DAY PLAN"),
    ("&#10070;", "JOURNAL PROMPTS"),
    ("&#10003;", "15 CHECKLISTS"),
]

# --- Back copy --------------------------------------------------------------
BACK_HEADLINE = (
    f"You don&rsquo;t need more willpower. You need a system that works with "
    f"your brain. {HEART}"
)
BACK_INTRO_1 = (
    "If cleaning feels overwhelming, if clutter drains your energy, and if "
    "motivation never seems to stick &mdash; this workbook was made for you."
)
BACK_INTRO_2 = (
    f"<strong>Calm the Chaos</strong> gives you simple tools, gentle routines, "
    f"and ADHD-friendly strategies to help you create a home (and life) that "
    f"feels lighter, calmer, and more <em>you</em>."
)
INSIDE_TITLE = "INSIDE YOU&rsquo;LL FIND:"
INSIDE_ITEMS = [
    ("&#9998;", "Practical Workbook Pages",
     "Step-by-step exercises to help you plan, declutter, and reset without overwhelm."),
    ("&#9776;", "A 30-Day Plan",
     "Daily actions to build habits, momentum, and a calmer home."),
    ("&#10070;", "Journal Prompts",
     "Reflect, reset, and reconnect with yourself."),
    ("&#10003;", "15 Checklists",
     "ADHD-friendly checklists for every area of your home and life."),
]
BACK_CLOSE_1 = "You deserve a home that supports you. You deserve calm."
BACK_CLOSE_2 = f'Let&rsquo;s do this <span style="color:{TERRACOTTA}">&mdash; together.</span>'
BACK_CATEGORY = "Self-Help / ADHD &middot; Home Organization"

FONT_LINK = (
    '<link href="https://fonts.googleapis.com/css2?'
    "family=Playfair+Display:ital,wght@0,500;0,700;1,500&"
    'family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'
)


def cropped_background() -> Path:
    """Center-crop the AI art to the exact wrap aspect and save a temp PNG.

    Cropping (not stretching) keeps the painted spine band centered on the true
    fold and the focal subject undistorted."""
    img = Image.open(WRAP_BG).convert("RGB")
    w, h = img.size
    target = WRAP_W / WRAP_H
    src = w / h
    if src > target:
        new_w = round(h * target)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    elif src < target:
        new_h = round(w / target)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))
    tmp = Path(tempfile.mkstemp(suffix=".png")[1])
    img.save(tmp, "PNG")
    return tmp


def front_features_html() -> str:
    cells = "".join(
        f'<div class="feat"><div class="feat-ico">{ico}</div>'
        f'<div class="feat-lbl">{lbl}</div></div>'
        for ico, lbl in FRONT_FEATURES
    )
    return f'<div class="feat-row">{cells}</div>'


def inside_box_html() -> str:
    rows = "".join(
        f'<div class="ins-row"><div class="ins-ico">{ico}</div>'
        f'<div><div class="ins-h">{title}</div>'
        f'<div class="ins-d">{desc}</div></div></div>'
        for ico, title, desc in INSIDE_ITEMS
    )
    return (
        f'<div class="inside"><div class="ins-title">{INSIDE_TITLE}</div>{rows}</div>'
    )


def build_paperback_cover() -> None:
    bg = cropped_background()
    badge = "<br>".join(BADGE_LINES)
    html = f"""
    <!DOCTYPE html><html><head>{FONT_LINK}<style>
        @page {{ size: {WRAP_W}in {WRAP_H}in; margin: 0; }}
        body {{
            margin: 0; width: {WRAP_W}in; height: {WRAP_H}in;
            background-image: url('file://{bg}');
            background-size: {WRAP_W}in {WRAP_H}in;
            background-repeat: no-repeat;
            display: flex; flex-direction: row;
            font-family: 'Inter', sans-serif;
        }}
        .panel {{ position: relative; height: {WRAP_H}in; }}
        .back  {{ width: {PANEL_W}in; }}
        .spine {{ width: {SPINE_W}in; }}   /* intentionally blank */
        .front {{ width: {PANEL_W}in; }}

        /* ===== BACK COVER (dark text on cream art) ===== */
        .back-copy {{
            position: absolute; top: 0.78in; left: 0.82in; right: 0.7in;
            color: {CHARCOAL};
        }}
        .back-headline {{
            font-family: 'Playfair Display', serif; font-weight: 700;
            font-size: 16.5pt; line-height: 1.22; color: {NAVY};
            margin-bottom: 0.16in;
        }}
        .back-intro {{ font-size: 9.7pt; line-height: 1.5; margin-bottom: 0.12in; }}
        .inside {{
            border: 1.2px solid {SAGE}; border-radius: 9px;
            background: rgba(245,239,230,0.55);
            padding: 0.16in 0.2in 0.13in 0.2in; margin: 0.1in 0 0.16in 0;
        }}
        .ins-title {{
            font-weight: 700; font-size: 9.5pt; letter-spacing: 2px;
            color: {TERRACOTTA}; text-align: center; margin-bottom: 0.11in;
        }}
        .ins-row {{ display: flex; margin-bottom: 0.1in; }}
        .ins-ico {{
            width: 0.3in; font-size: 12pt; color: {SAGE}; flex: none;
            text-align: center;
        }}
        .ins-h {{ font-weight: 700; font-size: 9.5pt; color: {NAVY}; }}
        .ins-d {{ font-size: 8.6pt; line-height: 1.35; color: {CHARCOAL}; }}
        .back-close {{
            font-family: 'Playfair Display', serif; font-size: 11.5pt;
            line-height: 1.4; color: {NAVY};
        }}
        .back-category {{
            position: absolute; top: 0.55in; right: 0.7in;
            font-size: 7.8pt; letter-spacing: 1px; text-transform: uppercase;
            color: {TERRACOTTA};
        }}

        /* ===== FRONT TOP: title over bright sky (dark text) ===== */
        .front-top {{
            position: absolute; top: 0.7in; left: 0.55in; right: 0.6in;
            text-align: center;
        }}
        .t-script {{
            font-family: 'Playfair Display', serif; font-style: italic;
            font-weight: 500; font-size: 33pt; color: {TERRACOTTA};
            line-height: 1; margin-bottom: -0.04in;
        }}
        .t-main {{
            font-family: 'Playfair Display', serif; font-weight: 700;
            font-size: 60pt; letter-spacing: 2px; color: {NAVY}; line-height: 1;
        }}
        .t-rule {{ width: 1.5in; height: 1.5px; background: {TERRACOTTA};
                   margin: 0.12in auto 0.1in auto; }}
        .t-sub {{
            font-weight: 600; font-size: 12pt; letter-spacing: 2.5px;
            color: {CHARCOAL};
        }}
        .t-fw {{
            font-weight: 600; font-size: 9.5pt; letter-spacing: 3px;
            color: {TERRACOTTA}; margin-top: 0.07in;
        }}

        /* round badge over the water, right side */
        .badge {{
            position: absolute; top: 4.05in; right: 0.62in;
            width: 1.5in; height: 1.5in; border-radius: 50%;
            border: 1.5px solid {CREAM}; background: rgba(38,52,75,0.5);
            display: flex; align-items: center; justify-content: center;
            text-align: center;
            font-family: 'Playfair Display', serif; font-style: italic;
            font-weight: 500; font-size: 12.5pt; line-height: 1.15;
            color: {CREAM};
        }}

        /* ===== FRONT BOTTOM: features + author over dark rock (light text) === */
        .front-bottom {{
            position: absolute; bottom: 0.62in; left: 0.5in; right: 0.6in;
            text-align: center; color: {CREAM};
            text-shadow: 0 1px 6px rgba(20,28,40,0.6);
        }}
        .feat-row {{ display: flex; justify-content: center; gap: 0.28in;
                     margin-bottom: 0.16in; }}
        .feat {{ width: 0.95in; }}
        .feat-ico {{
            width: 0.34in; height: 0.34in; line-height: 0.34in; margin: 0 auto 0.04in auto;
            border-radius: 50%; border: 1.2px solid {CREAM}; font-size: 11pt;
        }}
        .feat-lbl {{ font-size: 6.8pt; font-weight: 600; letter-spacing: 0.5px; }}
        .a-name {{ font-weight: 600; font-size: 19pt; letter-spacing: 5px; }}
        .a-tag {{
            font-family: 'Playfair Display', serif; font-style: italic;
            font-weight: 500; font-size: 12pt; margin-top: 0.06in;
        }}
    </style></head><body>
        <div class="panel back">
            <div class="back-category">{BACK_CATEGORY}</div>
            <div class="back-copy">
                <div class="back-headline">{BACK_HEADLINE}</div>
                <div class="back-intro">{BACK_INTRO_1}</div>
                <div class="back-intro">{BACK_INTRO_2}</div>
                {inside_box_html()}
                <div class="back-close">{BACK_CLOSE_1}<br>{BACK_CLOSE_2}</div>
            </div>
        </div>
        <div class="panel spine"></div>
        <div class="panel front">
            <div class="front-top">
                <div class="t-script">{TITLE_SCRIPT}</div>
                <div class="t-main">{TITLE_MAIN}</div>
                <div class="t-rule"></div>
                <div class="t-sub">{SUBTITLE}</div>
                <div class="t-fw">{FOR_WOMEN}</div>
            </div>
            <div class="badge">{badge}</div>
            <div class="front-bottom">
                {front_features_html()}
                <div class="a-name">{AUTHOR}</div>
                <div class="a-tag">{TAGLINE}</div>
            </div>
        </div>
    </body></html>
    """
    OUTPUT_DIR.mkdir(exist_ok=True)
    out = OUTPUT_DIR / "Calm-the-Chaos-Cover-Wrap.pdf"
    HTML(string=html).write_pdf(out, font_config=FontConfiguration())
    bg.unlink(missing_ok=True)
    print(f"  Paperback wrap: {out}")
    print(f"    {WRAP_W:.4f} x {WRAP_H} in  |  spine {SPINE_W:.4f} in (no spine text)")


def build_ebook_cover() -> None:
    """Kindle cover, rebuilt unchanged from the baked-text source (no margin
    rule applies to eBooks)."""
    EBOOK_W, EBOOK_H = 1600, 2560
    img = Image.open(EBOOK_SRC).convert("RGB")
    w, h = img.size
    target = EBOOK_W / EBOOK_H
    src = w / h
    if src > target:
        new_w = round(h * target)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    elif src < target:
        new_h = round(w / target)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))
    img = img.resize((EBOOK_W, EBOOK_H), Image.LANCZOS)
    out = OUTPUT_DIR / "Calm-the-Chaos-Cover-eBook.jpg"
    img.save(out, "JPEG", quality=92, optimize=True)
    print(f"  eBook cover: {out}  ({EBOOK_W} x {EBOOK_H} px)")


if __name__ == "__main__":
    for src in (WRAP_BG, EBOOK_SRC):
        if not src.exists():
            raise SystemExit(f"Missing source: {src}")
    OUTPUT_DIR.mkdir(exist_ok=True)
    print("Building covers...")
    build_paperback_cover()
    build_ebook_cover()
    print("Done.")
