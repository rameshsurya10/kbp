"""
Build script for The Mindful Drinking Workbook.

Compiles manuscript markdown files into HTML, PDF (KDP paperback interior),
and DOCX (Kindle source).

Usage:
    python generate_book.py            # build all formats
    python generate_book.py --html     # build HTML only
    python generate_book.py --pdf      # build KDP-ready PDF only
    python generate_book.py --docx     # build Kindle DOCX only

Requires:
    pandoc (vendored at pandoc-temp/)
    weasyprint (system pip install)
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
# MANUSCRIPT_DIR_OVERRIDE lets a publish build read from manuscript-publish/
# (the [VERIFY]-stripped copy from strip_verify.py) instead of the SME-facing
# manuscript/. Without it, a publish build ships the tags.
MANUSCRIPT_DIR = (Path(os.environ["MANUSCRIPT_DIR_OVERRIDE"])
                  if os.environ.get("MANUSCRIPT_DIR_OVERRIDE")
                  else PROJECT_ROOT / "manuscript")
OUTPUT_DIR = PROJECT_ROOT / "output"

PANDOC = str(PROJECT_ROOT / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc")

TITLE = "The Mindful Drinking Workbook: A 90-Day Plan to Reset Your Relationship With Alcohol"
AUTHOR = "Hannah Beckett"

CHAPTER_ORDER = [
    "00-front-matter.md",
    "10-phase-1-opener.md",
    "11-ch1-why-you-opened.md",
    "12-ch2-mapping-your-drink.md",
    "13-ch3-science-without-lecture.md",
    "20-phase-2-opener.md",
    "21-ch4-first-seven-days.md",
    "50-color-insert.md",
    "22-ch5-mocktail-as-craft.md",
    "23-ch6-riding-the-urge.md",
    "30-phase-3-opener.md",
    "31-ch7-navigating-social.md",
    "32-ch8-moderate-or-abstain.md",
    "33-ch9-future-default.md",
    "99-back-matter.md",
]


def concatenate_manuscript() -> Path:
    """Combine all chapters into a single markdown file with page-break markers.

    Cover image is NOT included here — KDP uploads the cover separately
    (wraparound PDF for paperback, JPG for Kindle).

    Files prefixed 50- (e.g., the color photo insert) are optional and
    skipped silently if not yet present.
    """
    OUTPUT_DIR.mkdir(exist_ok=True)
    combined = OUTPUT_DIR / "mindful-drinking-workbook-combined.md"
    with combined.open("w") as out:
        for chapter in CHAPTER_ORDER:
            chapter_path = MANUSCRIPT_DIR / chapter
            if not chapter_path.exists():
                if chapter.startswith("50-"):
                    print(f"  [skip] optional file not yet present: {chapter}")
                    continue
                raise FileNotFoundError(f"Missing chapter: {chapter_path}")
            out.write(chapter_path.read_text())
            out.write("\n\n\\newpage\n\n")
    return combined


def build_html(combined: Path) -> None:
    output = OUTPUT_DIR / "Mindful-Drinking-Workbook-Book.html"
    subprocess.run(
        [
            PANDOC,
            str(combined),
            "-o", str(output),
            "--standalone",
            "--toc",
            "--toc-depth=2",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
        ],
        check=True,
    )
    print(f"  HTML built: {output}")


def build_pdf(combined: Path) -> None:
    """Build KDP-ready paperback interior PDF (6x9, embedded fonts)."""
    output = OUTPUT_DIR / "Mindful-Drinking-Workbook-KDP.pdf"
    subprocess.run(
        [
            PANDOC,
            str(combined),
            "-o", str(output),
            "--pdf-engine=weasyprint",
            "--variable=geometry:paperwidth=6in,paperheight=9in,margin=0.75in",
            "--variable=fontsize:11pt",
            "--variable=mainfont:Liberation Serif",
            "--css=kdp_style.css",
            "--toc",
            "--resource-path", f".:{PROJECT_ROOT}",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
        ],
        check=True,
    )
    print(f"  PDF built: {output}")


def build_docx(combined: Path) -> None:
    """Build Kindle-source DOCX.

    No --toc flag: Pandoc's auto-TOC inserts an empty Word field placeholder
    that Kindle's converter does not populate. The 00-front-matter.md should
    include a manual Contents section as actual text.
    """
    output = OUTPUT_DIR / "Mindful-Drinking-Workbook-eBook.docx"
    subprocess.run(
        [
            PANDOC,
            str(combined),
            "-o", str(output),
            "--reference-doc=custom-reference.docx",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
        ],
        check=True,
    )
    print(f"  DOCX built: {output}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true", help="Build HTML only")
    parser.add_argument("--pdf", action="store_true", help="Build PDF only")
    parser.add_argument("--docx", action="store_true", help="Build DOCX only")
    args = parser.parse_args()

    build_all = not (args.html or args.pdf or args.docx)

    print("Concatenating manuscript chapters...")
    combined = concatenate_manuscript()

    if args.html or build_all:
        print("Building HTML...")
        build_html(combined)
    if args.pdf or build_all:
        print("Building KDP-ready PDF...")
        build_pdf(combined)
    if args.docx or build_all:
        print("Building Kindle DOCX...")
        build_docx(combined)

    print("\nDone. Output files in:", OUTPUT_DIR)
    return 0


if __name__ == "__main__":
    sys.exit(main())
