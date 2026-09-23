"""
Build script for *Calm the Chaos* (ADHD Cleaning Workbook).

Compiles the manuscript markdown into HTML, a KDP-ready paperback PDF
(7 x 10 in interior), and a Kindle-source DOCX.

The manuscript .md files keep their drafting scaffolding — page targets,
"## Page N — ..." section markers, "## Drafting Notes" sections — so they
stay useful for revision. This script strips all of that at build time,
so the source stays editor-friendly while the output is clean.

Usage:
    python3 generate_book.py            # build all formats
    python3 generate_book.py --html     # HTML only
    python3 generate_book.py --pdf      # KDP PDF only
    python3 generate_book.py --docx     # Kindle DOCX only
    python3 generate_book.py --clean    # write cleaned combined .md only

Requires:
    pandoc       (vendored under any sibling kbp book's pandoc-temp/)
    weasyprint   (pip)
"""

import argparse
import os
import re
import shutil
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
CSS_PATH = PROJECT_ROOT / "kdp_style.css"

TITLE = "Calm the Chaos: The ADHD Cleaning Workbook for Women"
AUTHOR = "Maren Quinn"

# Reading order. Front matter, 12 chapters, worksheet library, back matter.
CHAPTER_ORDER = [
    "00-front-matter.md",
    "chapter-01-why-your-brain-isnt-broken.md",
    "chapter-02-the-20-minute-reset.md",
    "chapter-03-doom-piles-and-the-triage-protocol.md",
    "chapter-04-object-permanence.md",
    "chapter-05-body-doubling-playbook.md",
    "chapter-06-dopamine-friendly-system.md",
    "chapter-07-sensory-friendly-cleaning.md",
    "chapter-08-the-after-clean-crash.md",
    "chapter-09-post-burnout-re-entry.md",
    "chapter-10-household-standards.md",
    "chapter-11-30-day-modular-plan.md",
    "chapter-12-stall-troubleshooter.md",
    "12b-worksheet-library.md",
    "13-back-matter.md",
]

PAGEBREAK_DIV = '<div class="pagebreak"></div>'

# A "## Page 23 — Section Title" or "## Pages 23–25 — Section Title" header.
SECTION_HEADER = re.compile(
    r"^(#{2,})\s+Pages?\s+[\divxlc]+(?:[–—-][\divxlc]+)?"
    r"\s*[–—-]\s*(.+?)\s*$",
    re.IGNORECASE,
)
# Drafting-only metadata lines at the top of each chapter file.
META_LINE = re.compile(
    r"^\*\*(Target pages|Drafting status|Word count target|⚠)", re.IGNORECASE
)


def find_pandoc() -> str:
    """Locate the pandoc binary across candidate locations."""
    candidates = [
        PROJECT_ROOT / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent / "Mindful-Drinking-Workbook" / "pandoc-temp"
        / "pandoc-3.1.13" / "bin" / "pandoc",
        shutil.which("pandoc"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise RuntimeError(
        "pandoc not found. Install it, or vendor it under pandoc-temp/."
    )


def clean_chapter(text: str) -> str:
    """Strip drafting scaffolding and normalize a chapter into book content.

    - Cuts everything from the "## Drafting Notes" section to end of file.
    - Drops drafting metadata lines and HTML comments.
    - Removes "## Page N — Opening Hook" headers and re-wraps the 3-line
      hook that follows as a blockquote (an italic, set-apart cold open).
    - Rewrites "## Pages 23–25 — Section" headers to plain "## Section".
    - Converts \\newpage markers to an explicit page-break div.
    - Removes scaffolding horizontal rules.
    """
    # Cut the drafting-notes section (and anything after it).
    text = re.split(r"\n#{2,}\s*Drafting Notes", text, maxsplit=1)[0]

    out: list[str] = []
    in_code = False
    in_hook = False

    for line in text.split("\n"):
        stripped = line.strip()

        # Code fences pass through verbatim (worksheet ASCII forms).
        if stripped.startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue

        # Drop HTML comments and drafting metadata lines.
        if stripped.startswith("<!--"):
            continue
        if META_LINE.match(stripped):
            continue

        # Explicit page break.
        if stripped == r"\newpage":
            out.append(PAGEBREAK_DIV)
            continue

        # "## Page N — Opening Hook" → drop header, blockquote the hook.
        if re.match(
            r"^#{2,}\s+Pages?\s+[\divxlc]+\s*[–—-]\s*Opening Hook",
            stripped,
            re.IGNORECASE,
        ):
            in_hook = True
            continue

        # "## Pages 23–25 — Section Title" → "## Section Title".
        section = SECTION_HEADER.match(stripped)
        if section:
            in_hook = False
            hashes, sec_title = section.groups()
            sec_title = re.sub(r"\s*\([^)]*\)\s*$", "", sec_title).strip()
            out.append(f"{hashes} {sec_title}")
            continue

        # Scaffolding horizontal rules.
        if stripped == "---":
            in_hook = False
            continue

        # Inside the opening hook: prefix every line for the blockquote.
        if in_hook:
            if stripped == "":
                out.append(">")
            elif stripped.startswith("#"):
                in_hook = False
                out.append(line)
            else:
                out.append(f"> {stripped}")
            continue

        out.append(line)

    # Collapse 3+ blank lines down to 2.
    cleaned = "\n".join(out)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip() + "\n"


def concatenate_manuscript() -> Path:
    """Clean every manuscript file and combine into one markdown file."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    combined = OUTPUT_DIR / "calm-the-chaos-combined.md"
    parts: list[str] = []
    for name in CHAPTER_ORDER:
        path = MANUSCRIPT_DIR / name
        if not path.exists():
            raise FileNotFoundError(f"Missing manuscript file: {path}")
        parts.append(clean_chapter(path.read_text()))
    combined.write_text("\n\n".join(parts))
    print(f"  Combined manuscript: {combined}")
    return combined


def build_html(pandoc: str, combined: Path) -> None:
    # `pagetitle` sets the <title> tag without generating a visible title
    # block — the manuscript's own title page is the first content page.
    output = OUTPUT_DIR / "Calm-the-Chaos-Book.html"
    subprocess.run(
        [
            pandoc, str(combined), "-o", str(output),
            "--standalone",
            "--css", str(CSS_PATH),
            "--metadata", f"pagetitle={TITLE}",
        ],
        check=True,
    )
    print(f"  HTML built: {output}")


def build_pdf(pandoc: str, combined: Path) -> None:
    """KDP-ready 7x10 paperback interior PDF (geometry comes from the CSS).

    `pagetitle` (not `title`) is used so pandoc does not emit its own title
    block — the manuscript's title page is the first printed page.
    """
    output = OUTPUT_DIR / "Calm-the-Chaos-KDP.pdf"
    subprocess.run(
        [
            pandoc, str(combined), "-o", str(output),
            "--pdf-engine=weasyprint",
            "--standalone",
            "--css", str(CSS_PATH),
            "--resource-path", f".:{PROJECT_ROOT}:{MANUSCRIPT_DIR}",
            "--metadata", f"pagetitle={TITLE}",
        ],
        check=True,
    )
    print(f"  KDP PDF built: {output}")


def build_docx(pandoc: str, combined: Path) -> None:
    """Kindle-source DOCX. Front matter carries a manual Contents section,
    so no pandoc --toc (its Word TOC field renders empty on Kindle)."""
    output = OUTPUT_DIR / "Calm-the-Chaos-eBook.docx"
    cmd = [
        pandoc, str(combined), "-o", str(output),
        "--metadata", f"title={TITLE}",
        "--metadata", f"author={AUTHOR}",
    ]
    reference = PROJECT_ROOT / "custom-reference.docx"
    if reference.exists():
        cmd += ["--reference-doc", str(reference)]
    subprocess.run(cmd, check=True)
    print(f"  Kindle DOCX built: {output}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true", help="Build HTML only")
    parser.add_argument("--pdf", action="store_true", help="Build PDF only")
    parser.add_argument("--docx", action="store_true", help="Build DOCX only")
    parser.add_argument("--clean", action="store_true",
                        help="Write the cleaned combined .md only")
    args = parser.parse_args()

    build_all = not (args.html or args.pdf or args.docx or args.clean)

    print("Cleaning and concatenating manuscript...")
    combined = concatenate_manuscript()
    if args.clean:
        return 0

    pandoc = find_pandoc()
    print(f"  Using pandoc: {pandoc}")

    if args.html or build_all:
        print("Building HTML...")
        build_html(pandoc, combined)
    if args.pdf or build_all:
        print("Building KDP-ready PDF...")
        build_pdf(pandoc, combined)
    if args.docx or build_all:
        print("Building Kindle DOCX...")
        build_docx(pandoc, combined)

    print("\nDone. Output in:", OUTPUT_DIR)
    return 0


if __name__ == "__main__":
    sys.exit(main())
