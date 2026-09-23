"""
Build script for *CDL Tank Vehicles Endorsement Study Guide 2026* (Haul Pass, Book 5).

Compiles the manuscript Markdown into HTML and a KDP-ready paperback PDF
(6 x 9 in interior), plus Kindle EPUB/DOCX.

Manuscript .md files keep their drafting scaffolding (drafting-notes blocks,
HTML comments, [VERIFY] tags). This script strips drafting-notes/comments at
build time; [VERIFY] tags are intentionally LEFT IN until the SME review pass
clears them, so a build before review visibly shows unverified facts.

Usage:
    python3 generate_book.py            # HTML + PDF + EPUB + DOCX
    python3 generate_book.py --pdf      # KDP paperback PDF only
    python3 generate_book.py --epub     # Kindle EPUB only
    python3 generate_book.py --smoke    # front matter + Ch 1-2 only (pipeline check)
    python3 generate_book.py --clean    # write cleaned combined .md only

Reusable across Haul Pass books: copy this file + kdp_style.css into the next
book folder and edit TITLE, AUTHOR, SLUG, and CHAPTER_ORDER.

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
# (the [VERIFY]-stripped copy produced by strip_verify.py) instead of the
# SME-facing manuscript/. Without it, a publish build ships the tags.
MANUSCRIPT_DIR = (Path(os.environ["MANUSCRIPT_DIR_OVERRIDE"])
                  if os.environ.get("MANUSCRIPT_DIR_OVERRIDE")
                  else PROJECT_ROOT / "manuscript")
OUTPUT_DIR = PROJECT_ROOT / "output"
CSS_PATH = PROJECT_ROOT / "kdp_style.css"
KINDLE_CSS_PATH = PROJECT_ROOT / "kindle_style.css"  # optional; falls back if absent

TITLE = "CWI Exam Study Guide 2026-2027 for Structural & Pipe Welders"
AUTHOR = "Ray Mercer"
SLUG = "CWI-Complete-Mercer"

# Reading order: front matter → teaching chapters → mixed reviews →
# specimen scenarios → sample spec book → 3 sim exams → rapid-fire drill → back matter.
# Missing files are skipped with a warning, so partial builds work as the
# manuscript fills in batch by batch.
CHAPTER_ORDER = [
    "00-front-matter.md",
    "00b-contents.md",
    "01-02-inspectors-job.md",
    "02-03-welding-processes.md",
    "03-04-metallurgy-heat.md",
    "04-05-joints-symbols.md",
    "05-06-discontinuities-defects.md",
    "06-07-destructive-testing.md",
    "07-08-nondestructive-testing.md",
    "08-09-wps-pqr-qualification.md",
    "09-10-documents-records.md",
    "10-11-fabrication-math.md",
    "11-12-safety.md",
    "12-02-inspection-tools.md",
    "13-03-reading-replicas.md",
    "14-04-dimensional-measurement.md",
    "15-05-working-the-spec.md",
    "16-06-report-forms.md",
    "17-07-specimen-scenarios.md",
    "18-08-traps-and-timing.md",
    "19-02-code-anatomy.md",
    "20-03-tab-and-index.md",
    "21-04-tables-and-figures.md",
    "22-05-find-the-clause-method.md",
    "23-06-which-code-decision.md",
    "24-10-d11-structure-map.md",
    "25-11-d11-lookups-traps.md",
    "26-12-d11-nav-drills.md",
    "27-13-api1104-structure-map.md",
    "28-14-api1104-lookups-traps.md",
    "29-15-api1104-nav-drills.md",
    "30-20-sample-spec-book.md",
    "31-20-practice-clause-set.md",
    "32-sim-exam-1.md",
    "33-sim-exam-2.md",
    "34-sim-exam-3.md",
    "99-back-matter.md",
]

SMOKE_ORDER = [
    "01-02-inspectors-job.md",
    "02-03-welding-processes.md",
]

PAGEBREAK_DIV = '<div class="pagebreak"></div>'
META_LINE = re.compile(r"^\*\*(Target pages|Drafting status|Word count target)", re.IGNORECASE)

# Quiz lines that must each render on their OWN line. In Markdown, consecutive
# lines with no blank line between collapse into one paragraph, so the MCQ
# options and answer-key entries would run inline. A trailing "  " (two spaces)
# is a Markdown hard line break, putting each option/key entry on its own line.
OPTION_LINE = re.compile(r"^[A-D]\.\s")              # A. / B. / C. / D. options
QUIZ_LINE = re.compile(r"^\*\*Q\d+[.:]")             # **Q1.** stems and **Q1: B** keys
FLASH_LINE = re.compile(r"^\*\*\d+\.\s")             # **1. Question?** rapid-fire flashcards


def find_pandoc() -> str:
    """Locate the pandoc binary across vendored kbp locations."""
    candidates = [
        PROJECT_ROOT / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        # WeldPass-CWI sits beside CDL-Haul-Pass; reach into its vendored pandoc.
        PROJECT_ROOT.parent.parent / "CDL-Haul-Pass" / "Book-06-Doubles-Triples" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent.parent / "CDL-Haul-Pass" / "Book-05-Tanker" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent / "Book-05-Tanker" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent.parent / "PTCB-Exam-Prep" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent.parent / "Calm-the-Chaos" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        PROJECT_ROOT.parent.parent / "Mindful-Drinking-Workbook" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        shutil.which("pandoc"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise RuntimeError("pandoc not found. Install or vendor under pandoc-temp/.")


def clean_chapter(text: str) -> str:
    """Strip drafting scaffolding and normalize a chapter into book content."""
    # Cut HTML drafting-notes blocks and any other HTML comments.
    text = re.sub(r"<!--\s*drafting-notes.*?-->", "", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)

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
        if META_LINE.match(stripped):
            continue
        if stripped == r"\newpage":
            out.append(PAGEBREAK_DIV)
            continue
        # MCQ options + question stems + answer-key entries: each on its own line.
        if OPTION_LINE.match(stripped) or QUIZ_LINE.match(stripped) or FLASH_LINE.match(stripped):
            out.append(line.rstrip() + "  ")
            continue
        out.append(line)
    return "\n".join(out)


def collapse_page_breaks(md: str) -> str:
    """Remove the blank pages created when a section's trailing \\newpage meets
    the next chapter's `h1` (which already breaks via `page-break-before`)."""
    pb = re.escape(PAGEBREAK_DIV)
    # 2+ consecutive page breaks (whitespace between) -> a single one
    md = re.sub(rf"(?:{pb}\s*){{2,}}", PAGEBREAK_DIV + "\n\n", md)
    # a page break immediately before an h1 -> drop it (h1 breaks on its own);
    # keep a blank line so Markdown still parses the heading
    md = re.sub(rf"{pb}\s*\n+(#\s)", r"\n\n\1", md)
    # no leading page break at the very top of the book
    md = re.sub(rf"^\s*{pb}\s*\n+", "", md)
    return md


def combine_manuscript(order: list[str]) -> str:
    pieces = []
    for filename in order:
        path = MANUSCRIPT_DIR / filename
        if not path.exists():
            print(f"  ! missing: {filename} (skipping)", file=sys.stderr)
            continue
        print(f"  reading {filename}")
        pieces.append(clean_chapter(path.read_text()))
    return collapse_page_breaks("\n\n" + PAGEBREAK_DIV + "\n\n".join(pieces))


def write_html(combined_md: str, pandoc: str, html_out: Path) -> None:
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {html_out.name}")
    subprocess.run(
        [
            pandoc,
            "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
            "--to", "html5", "--standalone",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
            "--metadata", f"pagetitle={TITLE}",
            "-o", str(html_out), str(md_temp),
        ],
        check=True,
    )


def write_pdf(html_path: Path, pdf_out: Path) -> None:
    print(f"  weasyprint → {pdf_out.name}")
    subprocess.run(
        ["weasyprint", str(html_path), str(pdf_out), "--stylesheet", str(CSS_PATH)],
        check=True,
    )


def write_epub(combined_md: str, pandoc: str, epub_out: Path, cover_jpg: Path | None = None) -> None:
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {epub_out.name}")
    cmd = [
        pandoc,
        "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
        "--to", "epub3", "--standalone",
        "--metadata", f"title={TITLE}",
        "--metadata", f"author={AUTHOR}",
        "--metadata", "lang=en-US",
        "--metadata", f"publisher={AUTHOR}",
        "--toc", "--toc-depth=2", "--epub-chapter-level=1",
        "-o", str(epub_out), str(md_temp),
    ]
    if KINDLE_CSS_PATH.exists():
        cmd.extend(["--css", str(KINDLE_CSS_PATH)])
    if cover_jpg and cover_jpg.exists():
        cmd.extend(["--epub-cover-image", str(cover_jpg)])
    subprocess.run(cmd, check=True)


def write_docx(combined_md: str, pandoc: str, docx_out: Path) -> None:
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {docx_out.name}")
    subprocess.run(
        [
            pandoc,
            "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
            "--to", "docx", "--standalone",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
            "--metadata", "lang=en-US",
            "--toc", "--toc-depth=2",
            "-o", str(docx_out), str(md_temp),
        ],
        check=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    parser.add_argument("--epub", action="store_true")
    parser.add_argument("--docx", action="store_true")
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--smoke", action="store_true", help="front matter + Ch 1-2 only")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    order = SMOKE_ORDER if args.smoke else CHAPTER_ORDER

    print(f"Combining {len(order)} chapters...")
    combined = combine_manuscript(order)

    suffix = "-smoke" if args.smoke else ""
    html_out = OUTPUT_DIR / f"{SLUG}{suffix}.html"
    pdf_out = OUTPUT_DIR / f"{SLUG}-KDP{suffix}.pdf"
    epub_out = OUTPUT_DIR / f"{SLUG}-Kindle{suffix}.epub"
    docx_out = OUTPUT_DIR / f"{SLUG}-Kindle{suffix}.docx"
    md_out = OUTPUT_DIR / f"{SLUG}{suffix}.md"
    cover_jpg = OUTPUT_DIR / f"{SLUG}-Cover-eBook-final.jpg"

    if args.clean:
        md_out.write_text(combined)
        print(f"✓ wrote cleaned manuscript: {md_out}")
        return 0

    pandoc = find_pandoc()
    print(f"  pandoc: {pandoc}")

    explicit = args.html or args.pdf or args.epub or args.docx
    do_pdf = args.pdf or (not explicit)
    do_html = args.html or do_pdf or (not explicit)  # PDF is rendered from the HTML, so PDF implies HTML
    do_epub = args.epub or (not explicit and not args.smoke)
    do_docx = args.docx or (not explicit and not args.smoke)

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
