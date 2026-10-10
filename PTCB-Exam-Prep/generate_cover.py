"""
Cover-wrap build script for *PTCB Exam Prep 2026-2027* (Marina Kalb).

Renders the HTML wrap (cover/cover-wrap.html + cover-style.css) to a
KDP-ready PDF at the calculated spine width.

Spine math: white paper, B&W interior, 0.00225 in/page. Set PAGE_COUNT
to the final interior page count before final cover export.

Also exports a Kindle thumbnail JPG (1600 × 2560) from a front-only
HTML render.

Usage:
    python3 generate_cover.py            # build wrap PDF + Kindle JPG
    python3 generate_cover.py --wrap     # wrap PDF only
    python3 generate_cover.py --kindle   # Kindle JPG only

Requires:
    weasyprint   pip install weasyprint
"""

import argparse
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
COVER_DIR = PROJECT_ROOT / "cover"
OUTPUT_DIR = PROJECT_ROOT / "output"

# Update PAGE_COUNT to the final interior page count before final export.
# Locked 2026-06-09 (v4): 302 pages after drug-cards section was redesigned
# from 9-column tables to 2-column card-box grid (clean typography, no more
# ugly mid-word breaks like 'Synthroi/d').
PAGE_COUNT = 317
SPINE_IN = round(PAGE_COUNT * 0.00225, 4)
BLEED_IN = 0.125
TRIM_W_IN = 8.5
TRIM_H_IN = 11.0
WRAP_W_IN = round((2 * BLEED_IN) + (2 * TRIM_W_IN) + SPINE_IN, 4)
WRAP_H_IN = round((2 * BLEED_IN) + TRIM_H_IN, 4)


def build_wrap() -> None:
    """Render cover-wrap.html → KDP wrap PDF via WeasyPrint."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    pdf_out = OUTPUT_DIR / "PTCB-Exam-Prep-Cover-Wrap.pdf"
    html_in = COVER_DIR / "cover-wrap.html"
    print(f"  spine: {SPINE_IN} in ({PAGE_COUNT} pp × 0.00225)")
    print(f"  wrap:  {WRAP_W_IN} × {WRAP_H_IN} in")
    print(f"  weasyprint → {pdf_out.name}")
    # CSS width check: the wrap size lives in cover/cover-style.css (@page size),
    # NOT in this script -- PAGE_COUNT alone does not change the output.
    css = (COVER_DIR / "cover-style.css").read_text()
    want = f"{WRAP_W_IN}in"
    if want not in css:
        raise SystemExit(
            f"cover-style.css does not contain {want}. Update its @page size and .wrap "
            f"widths to match PAGE_COUNT={PAGE_COUNT}, or the PDF will keep the old spine.")
    subprocess.run(["weasyprint", str(html_in), str(pdf_out)], check=True)
    print(f"✓ Wrap PDF: {pdf_out}")


def build_kindle() -> None:
    """Render front-cover-only HTML → PDF → 1600 × 2560 JPG for Kindle."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    html_in = COVER_DIR / "cover-kindle.html"
    pdf_tmp = OUTPUT_DIR / "_kindle.pdf"
    jpg_out = OUTPUT_DIR / "PTCB-Exam-Prep-Cover-Kindle.jpg"

    print(f"  weasyprint → {pdf_tmp.name}")
    subprocess.run(["weasyprint", str(html_in), str(pdf_tmp)], check=True)

    # 267 DPI yields ~1600 x 2560 px from a 6 x 9.6 in front-cover page.
    print(f"  pdftoppm → {jpg_out.name}")
    subprocess.run(
        [
            "pdftoppm",
            "-jpeg",
            "-r", "267",
            "-jpegopt", "quality=92",
            str(pdf_tmp),
            str(jpg_out.with_suffix("")),
        ],
        check=True,
    )
    # pdftoppm appends "-1" for the first page; rename to canonical filename.
    written = jpg_out.with_name(f"{jpg_out.stem}-1.jpg")
    if written.exists():
        written.rename(jpg_out)
    pdf_tmp.unlink(missing_ok=True)
    print(f"OK Kindle JPG: {jpg_out}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wrap", action="store_true")
    parser.add_argument("--kindle", action="store_true")
    args = parser.parse_args()

    do_wrap = args.wrap or not (args.wrap or args.kindle)
    do_kindle = args.kindle or not (args.wrap or args.kindle)

    if do_wrap:
        build_wrap()
    if do_kindle:
        build_kindle()
    return 0


if __name__ == "__main__":
    sys.exit(main())
