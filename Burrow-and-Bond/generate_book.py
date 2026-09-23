"""
Build script for Burrow & Bond.

Compiles manuscript markdown files into HTML, PDF (KDP paperback interior), and DOCX (Kindle source).

Usage:
    python generate_book.py            # build all formats
    python generate_book.py --html     # build HTML only
    python generate_book.py --pdf      # build KDP-ready PDF only
    python generate_book.py --docx     # build Kindle DOCX only

Requires:
    pandoc (system package)
    weasyprint OR wkhtmltopdf (for PDF — pandoc will pick what's installed)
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

# Local pandoc install (not on system PATH)
PANDOC = str(PROJECT_ROOT / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc")

# Chapter order for the compiled book.
# Add 50-color-insert.md between 08-enrichment.md and 09-bonding-second-rabbit.md
# once the color photo insert (Task 25c) has been produced.
CHAPTER_ORDER = [
    "00-front-matter.md",
    "01-is-rabbit-right.md",
    "02-adoption.md",
    "03-week-one-setup.md",
    "04-litter-training.md",
    "05-diet-hierarchy.md",
    "06-body-language.md",
    "07-building-trust.md",
    "08-enrichment.md",
    "50-color-insert.md",
    "09-bonding-second-rabbit.md",
    "10-health-basics.md",
    "11-spay-neuter.md",
    "12-children-other-pets.md",
    "13-travel-rabbit-sitters.md",
    "14-senior-rabbit.md",
    "15-saying-goodbye.md",
    "99-back-matter.md",
]


def concatenate_manuscript() -> Path:
    """Combine all chapters into a single markdown file with page-break markers.

    Cover image is NOT included here — KDP uploads the cover separately
    (wraparound PDF for paperback, JPG for Kindle). Embedding the cover
    inside the manuscript would push the auto-generated TOC into the
    wrong position and duplicate the cover artwork in print.
    """
    OUTPUT_DIR.mkdir(exist_ok=True)
    combined = OUTPUT_DIR / "burrow-and-bond-combined.md"
    with combined.open("w") as out:
        for chapter in CHAPTER_ORDER:
            chapter_path = MANUSCRIPT_DIR / chapter
            if not chapter_path.exists():
                # Skip optional files (e.g., color insert before it's produced)
                if chapter.startswith("50-"):
                    print(f"  [skip] optional file not yet present: {chapter}")
                    continue
                raise FileNotFoundError(f"Missing chapter: {chapter_path}")
            out.write(chapter_path.read_text())
            out.write("\n\n\\newpage\n\n")
    return combined


def build_html(combined: Path) -> None:
    output = OUTPUT_DIR / "Burrow-and-Bond-Book.html"
    subprocess.run(
        [
            PANDOC,
            str(combined),
            "-o",
            str(output),
            "--standalone",
            "--toc",
            "--toc-depth=2",
            "--metadata",
            "title=Burrow & Bond: The House Rabbit Book",
            "--metadata",
            "author=Bruce Nik",
        ],
        check=True,
    )
    print(f"  HTML built: {output}")


def build_pdf(combined: Path) -> None:
    """Build KDP-ready paperback interior PDF (6x9, embedded fonts)."""
    output = OUTPUT_DIR / "Burrow-and-Bond-KDP.pdf"
    subprocess.run(
        [
            PANDOC,
            str(combined),
            "-o",
            str(output),
            "--pdf-engine=weasyprint",
            "--variable=geometry:paperwidth=6in,paperheight=9in,margin=0.75in",
            "--variable=fontsize:11pt",
            "--variable=mainfont:Liberation Serif",
            "--css=kdp_style.css",
            "--toc",
            "--resource-path",
            f".:{PROJECT_ROOT}",
            "--metadata",
            "title=Burrow & Bond: The House Rabbit Book",
            "--metadata",
            "author=Bruce Nik",
        ],
        check=True,
    )
    print(f"  PDF built: {output}")


def build_docx(combined: Path) -> None:
    """Build Kindle-source DOCX.

    No --toc flag: Pandoc's auto-TOC inserts an empty Word field placeholder
    that Kindle's converter does not populate. Instead, we use a manual
    Contents section in 00-front-matter.md which renders as actual text.
    """
    output = OUTPUT_DIR / "Burrow-and-Bond-eBook.docx"
    subprocess.run(
        [
            PANDOC,
            str(combined),
            "-o",
            str(output),
            "--reference-doc=custom-reference.docx",
            "--metadata",
            "title=Burrow & Bond: The House Rabbit Book",
            "--metadata",
            "author=Bruce Nik",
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
