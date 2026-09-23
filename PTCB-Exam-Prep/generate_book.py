"""
Build script for *PTCB Exam Prep 2026-2027* (Marina Kalb).

Compiles the manuscript Markdown into HTML and a KDP-ready paperback PDF
(8.5 x 11 in interior).

Manuscript .md files keep their drafting scaffolding (drafting-notes blocks,
HTML comments). This script strips them at build time so the source stays
editor-friendly and the output is clean.

Usage:
    python3 generate_book.py            # build all formats (HTML + PDF + EPUB + DOCX)
    python3 generate_book.py --html     # HTML only
    python3 generate_book.py --pdf      # KDP paperback PDF only
    python3 generate_book.py --epub     # Kindle EPUB only (primary Kindle upload format)
    python3 generate_book.py --docx     # Kindle DOCX only (KDP backup format)
    python3 generate_book.py --smoke    # render Part 1 only to verify pipeline
    python3 generate_book.py --clean    # write cleaned combined .md only

Outputs (to ./output/):
    PTCB-Exam-Prep-KDP.pdf         Paperback interior (KDP paperback upload)
    PTCB-Exam-Prep-Kindle.epub     Kindle ebook (KDP primary Kindle upload)
    PTCB-Exam-Prep-Kindle.docx     Kindle backup (KDP also accepts DOCX)
    PTCB-Exam-Prep.html            Preview HTML (not for upload)

Requires:
    pandoc       3.x (vendored under any sibling kbp book's pandoc-temp/)
    weasyprint   pip install weasyprint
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
KINDLE_CSS_PATH = PROJECT_ROOT / "kindle_style.css"

TITLE = "PTCB® Exam Prep 2026-2027"
AUTHOR = "Marina Kalb"

# Reading order — front matter through back matter. The build script splits
# 12-tier3-pages.md into its target positions (Distractor Decoder before
# Part 7; Day-0 Protocol + Post-pass + Post-fail + Retake Playbook + Score
# Tracker in back matter) at typeset; for the v1 MVP smoke test the file
# is included in numerical order.
CHAPTER_ORDER = [
    "00-front-matter.md",
    "00b-contents.md",
    "part-01-overview.md",
    "part-02-medications.md",
    "part-02-9-drug-cards.md",
    "part-03-patient-safety.md",
    "part-04-order-entry.md",
    "part-05-federal-2026.md",
    "part-06-math.md",
    "part-07-practice-tests.md",
    "part-07-tests-expansion.md",
    "12-tier3-pages.md",
    "99-back-matter.md",
]

# Smoke-test order: front matter + Part 1 only (small, fast).
SMOKE_ORDER = [
    "00-front-matter.md",
    "part-01-overview.md",
]

PAGEBREAK_DIV = '<div class="pagebreak"></div>'

# Drafting-only metadata lines.
META_LINE = re.compile(r"^\*\*(Target pages|Drafting status|Word count target)", re.IGNORECASE)


def find_pandoc() -> str:
    """Locate the pandoc binary across vendored kbp locations."""
    candidates = [
        PROJECT_ROOT / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent / "Burrow-and-Bond" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent / "Mindful-Drinking-Workbook" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent / "Calm-the-Chaos" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        shutil.which("pandoc"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise RuntimeError("pandoc not found. Install or vendor under pandoc-temp/.")


def convert_drug_cards(text: str) -> str:
    """Convert 9-column drug-card markdown tables into HTML card-box format.

    The drug-cards section (Part 2.9) has 100 cards organized as 9-column
    tables (#, Brand, Generic, Class, Indication, Strengths, Storage,
    Counsel, Freq). At 8.5×11 trim with 0.75 in margins, 9 columns means
    ~0.78 in per column — too narrow, causes ugly mid-word breaks
    ('Synthroi/d', 'Glucoph/age').

    This converts each table to a two-column grid of card boxes. Each card
    is a self-contained block with structured fields. Looks like a proper
    drug reference, not a cramped spreadsheet.

    Only targets tables whose header matches the exact drug-card schema —
    other tables (NCPDP reject codes, NIOSH hazardous drug list, etc.)
    are left alone.
    """
    DRUG_CARD_HEADER = "| # | Brand | Generic | Class | Indication | Strengths | Storage | Counsel | Freq |"
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        if lines[i].strip() == DRUG_CARD_HEADER:
            # Skip header + separator
            i += 2
            cards = ['<div class="drug-cards-container">']
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().split("|")[1:-1]]
                if len(cells) >= 9:
                    num, brand, generic, klass, indic, strengths, storage, counsel, freq = cells[:9]
                    cards.append(
                        '<div class="drug-card">'
                        f'<div class="drug-card-head">'
                        f'<span class="card-num">#{num}</span> '
                        f'<span class="card-brand">{brand}</span> '
                        f'<span class="card-generic">({generic})</span>'
                        f'<span class="card-freq freq-{freq.lower()}">{freq}</span>'
                        '</div>'
                        '<div class="drug-card-body">'
                        f'<div class="dc-field"><span class="dc-label">Class</span> {klass}</div>'
                        f'<div class="dc-field"><span class="dc-label">Indication</span> {indic}</div>'
                        f'<div class="dc-field"><span class="dc-label">Strengths</span> {strengths}</div>'
                        f'<div class="dc-field"><span class="dc-label">Storage</span> {storage}</div>'
                        f'<div class="dc-field"><span class="dc-label">Counsel</span> {counsel}</div>'
                        '</div>'
                        '</div>'
                    )
                i += 1
            cards.append("</div>")
            out.append("\n".join(cards))
            out.append("")
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def clean_chapter(text: str) -> str:
    """Strip drafting scaffolding and normalize a chapter into book content."""
    # Cut HTML drafting-notes blocks (multi-line).
    text = re.sub(r"<!--\s*drafting-notes.*?-->", "", text, flags=re.DOTALL | re.IGNORECASE)
    # Drop any other HTML comments.
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)

    # Drug-card tables → HTML card boxes (only affects Part 2.9 chapter).
    text = convert_drug_cards(text)

    out: list[str] = []
    in_code = False

    for line in text.split("\n"):
        stripped = line.strip()

        if stripped.startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue

        # Drop drafting metadata lines.
        if META_LINE.match(stripped):
            continue

        # \newpage → explicit page-break div.
        if stripped == r"\newpage":
            out.append(PAGEBREAK_DIV)
            continue

        out.append(line)

    return "\n".join(out)


def combine_manuscript(order: list[str]) -> str:
    """Read the chapters in order, clean each, and concatenate."""
    pieces = []
    for filename in order:
        path = MANUSCRIPT_DIR / filename
        if not path.exists():
            print(f"  ! missing: {filename} (skipping)", file=sys.stderr)
            continue
        print(f"  reading {filename}")
        pieces.append(clean_chapter(path.read_text()))
    return "\n\n" + PAGEBREAK_DIV + "\n\n".join(pieces)


def write_html(combined_md: str, pandoc: str, html_out: Path) -> None:
    """Run pandoc Markdown → HTML5 with the title and author embedded."""
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {html_out.name}")
    subprocess.run(
        [
            pandoc,
            "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
            "--to", "html5",
            "--standalone",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
            "--metadata", "pagetitle=PTCB Exam Prep 2026-2027",
            "-o", str(html_out),
            str(md_temp),
        ],
        check=True,
    )


def write_pdf(html_path: Path, pdf_out: Path) -> None:
    """Render HTML → PDF via WeasyPrint using the KDP stylesheet."""
    print(f"  weasyprint → {pdf_out.name}")
    subprocess.run(
        ["weasyprint", str(html_path), str(pdf_out), "--stylesheet", str(CSS_PATH)],
        check=True,
    )


def write_docx(combined_md: str, pandoc: str, docx_out: Path) -> None:
    """Render Markdown → DOCX via pandoc as a KDP Kindle backup format.

    KDP accepts DOCX but internally converts it to EPUB first, then to KFX.
    DOCX is provided here as a fallback if the primary EPUB upload errors;
    EPUB is preferred for table-heavy reflow content like this book.
    """
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {docx_out.name}")
    subprocess.run(
        [
            pandoc,
            "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
            "--to", "docx",
            "--standalone",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
            "--metadata", "lang=en-US",
            "--toc", "--toc-depth=2",
            "-o", str(docx_out),
            str(md_temp),
        ],
        check=True,
    )


def write_epub(combined_md: str, pandoc: str, epub_out: Path,
               cover_jpg: Path | None = None) -> None:
    """Render Markdown → EPUB3 via pandoc for KDP Kindle upload.

    Kindle reflow is best with single-column body and simplified tables.
    The EPUB build uses the same source manuscript as the print PDF but
    skips the print-only stylesheet (KDP converts EPUB → Kindle Format
    internally).
    """
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {epub_out.name}")
    cmd = [
        pandoc,
        "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
        "--to", "epub3",
        "--standalone",
        "--metadata", f"title={TITLE}",
        "--metadata", f"author={AUTHOR}",
        "--metadata", "lang=en-US",
        "--metadata", "publisher=Marina Kalb",
        "--toc", "--toc-depth=2",
        "--epub-chapter-level=1",
        "-o", str(epub_out),
        str(md_temp),
    ]
    if KINDLE_CSS_PATH.exists():
        cmd.extend(["--css", str(KINDLE_CSS_PATH)])
    if cover_jpg and cover_jpg.exists():
        cmd.extend(["--epub-cover-image", str(cover_jpg)])
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    parser.add_argument("--epub", action="store_true")
    parser.add_argument("--docx", action="store_true")
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--smoke", action="store_true", help="Render Part 1 only")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    order = SMOKE_ORDER if args.smoke else CHAPTER_ORDER

    print(f"Combining {len(order)} chapters...")
    combined = combine_manuscript(order)

    suffix = "-smoke" if args.smoke else ""
    md_out = OUTPUT_DIR / f"PTCB-Exam-Prep{suffix}.md"
    html_out = OUTPUT_DIR / f"PTCB-Exam-Prep{suffix}.html"
    pdf_out = OUTPUT_DIR / f"PTCB-Exam-Prep-KDP{suffix}.pdf"
    epub_out = OUTPUT_DIR / f"PTCB-Exam-Prep-Kindle{suffix}.epub"
    docx_out = OUTPUT_DIR / f"PTCB-Exam-Prep-Kindle{suffix}.docx"
    cover_jpg = PROJECT_ROOT / "output" / "PTCB-Exam-Prep-Cover-Kindle.jpg"

    if args.clean:
        md_out.write_text(combined)
        print(f"✓ wrote cleaned manuscript: {md_out}")
        return 0

    pandoc = find_pandoc()
    print(f"  pandoc: {pandoc}")

    # If user passed an explicit format flag, only build that one.
    explicit = args.html or args.pdf or args.epub or args.docx
    do_pdf = args.pdf or (not explicit)
    do_html = args.html or do_pdf or (not explicit)  # PDF renders from HTML, so PDF implies HTML
    do_epub = args.epub or (not explicit and not args.smoke)  # skip EPUB on smoke
    do_docx = args.docx or (not explicit and not args.smoke)  # skip DOCX on smoke

    if do_html:
        write_html(combined, pandoc, html_out)
        print(f"✓ HTML:  {html_out}")
    if do_pdf:
        if not CSS_PATH.exists():
            print(f"  ! missing {CSS_PATH.name} — PDF will use defaults", file=sys.stderr)
        write_pdf(html_out, pdf_out)
        print(f"✓ PDF:   {pdf_out}")
    if do_epub:
        write_epub(combined, pandoc, epub_out, cover_jpg)
        print(f"✓ EPUB:  {epub_out}")
    if do_docx:
        write_docx(combined, pandoc, docx_out)
        print(f"✓ DOCX:  {docx_out}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
