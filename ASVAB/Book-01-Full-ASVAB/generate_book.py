"""
Build script for *ASVAB Study Guide* (ASVAB series, Book 1).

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

Reusable across book series: copy this file + kdp_style.css into the next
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
# (the [VERIFY]-tag-stripped copy strip_verify.py produces) instead of the
# SME-facing manuscript/ directory, without needing a second copy of this
# script. Unset by default, so normal (pre-SME, tags-visible) builds are
# unaffected.
# Publish-safe default: read the STRIPPED edition unless explicitly told otherwise.
# The CodePass books defaulted to manuscript/ and silently shipped [VERIFY] tags into
# the PDF; one rebuild produced 881 leaked tags in a file already called ready to upload.
# Set MANUSCRIPT_DIR_OVERRIDE=.../manuscript to build the SME edition on purpose.
MANUSCRIPT_DIR = (Path(os.environ["MANUSCRIPT_DIR_OVERRIDE"])
                  if os.environ.get("MANUSCRIPT_DIR_OVERRIDE")
                  else PROJECT_ROOT / "manuscript-publish")
OUTPUT_DIR = PROJECT_ROOT / "output"
CSS_PATH = PROJECT_ROOT / "kdp_style.css"
KINDLE_CSS_PATH = PROJECT_ROOT / "kindle_style.css"  # optional; falls back if absent

TITLE = "ASVAB Study Guide"
SUBTITLE = (
    "All 10 Subtests, AFQT-Focused — 800 Practice Questions with Fully Worked Answers"
)
AUTHOR = "Dean Whitaker"
SLUG = "ASVAB-StudyGuide"

# Placeholder page count — Task 17 (cover work) sets the real value once the
# interior is finalized and the actual page count is known.
PAGE_COUNT = 431   # measured from the built PDF (includes TOC); drives cover spine width

# Reading order = every .md in MANUSCRIPT_DIR, sorted by filename. The manuscript
# uses zero-padded, order-encoding names (00-front-matter, 01-asvab-decoded,
# 02-diagnostic, 03..06-afqt-*, 07..11-tech-*, 12-spatial-*, 21/22-practice-test,
# 99-back-matter), so a lexical sort yields the correct book order. Auto-discovery
# means every new chapter is compiled the moment it lands — no hand-maintained
# list to fall out of sync (the scaffold bug where domain chapters were silently
# omitted from the build).
CHAPTER_ORDER = sorted(p.name for p in MANUSCRIPT_DIR.glob("*.md"))

SMOKE_ORDER = [
    "00-front-matter.md",
    "01-asvab-decoded.md",
]

PAGEBREAK_DIV = '<div class="pagebreak"></div>'
META_LINE = re.compile(r"^\*\*(Target pages|Drafting status|Word count target)", re.IGNORECASE)

# Quiz lines that must each render on their OWN line. In Markdown, consecutive
# lines with no blank line between collapse into one paragraph, so the MCQ
# options and answer-key entries would run inline. A trailing "  " (two spaces)
# is a Markdown hard line break, putting each option/key entry on its own line.
#
# Two different fix strategies are needed depending on whether an entry can
# legally wrap across more than one *source* line:
#
#  - OPTION_LINE (A./B./C./D.) and QUIZ_KEY_LINE (**Qn: X** answer-key entries)
#    routinely wrap onto a second (or third) source line with no blank line
#    separating consecutive entries. The break must land on the LAST physical
#    line of the entry, not the first — otherwise the next entry's text flows
#    onto the same rendered line as the previous entry's tail. See
#    clean_chapter()'s deferred-close handling below.
#  - QUIZ_STEM_LINE (**Qn.** question stems) and FLASH_LINE (**N.** flashcard
#    prompts) are always followed by a blank line before the next block (the
#    options, or the flashcard's own answer line), so a run-together bug can't
#    occur there. These keep the simple "break on the matching line itself"
#    behavior — for flashcards this is exactly what separates the prompt from
#    its answer line, and must NOT be deferred to the entry's end.
OPTION_LINE = re.compile(r"^[A-D]\.\s")              # A. / B. / C. / D. options
QUIZ_STEM_LINE = re.compile(r"^\*\*Q\d+\.")          # **Q1.** question stems
QUIZ_KEY_LINE = re.compile(r"^\*\*Q\d+:")            # **Q1: B** answer-key entries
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
    # Index into `out` of the last physical line of the OPTION/KEY entry that is
    # still "open" (i.e. hasn't had its closing hard break written yet), or None
    # if no such entry is open. An entry stays open across any number of plain
    # continuation lines (its source-line wraps) and is only closed — hard break
    # appended to whichever line currently occupies this index — when a true
    # entry/paragraph boundary is reached: a blank line, the next OPTION/KEY
    # line, a stem/flashcard line, a heading, or a page break.
    pending_idx: int | None = None

    def close_pending() -> None:
        nonlocal pending_idx
        if pending_idx is not None:
            out[pending_idx] = out[pending_idx].rstrip() + "  "
            pending_idx = None

    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            close_pending()
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        if META_LINE.match(stripped):
            continue
        if stripped == r"\newpage":
            close_pending()
            out.append(PAGEBREAK_DIV)
            continue
        if stripped == "":
            close_pending()
            out.append(line)
            continue
        if stripped.startswith("#") or stripped.startswith("|"):
            close_pending()
            out.append(line)
            continue
        if OPTION_LINE.match(stripped) or QUIZ_KEY_LINE.match(stripped):
            # Start of a new option / answer-key entry: close whatever entry
            # was previously open (giving IT its line break), then open this
            # one without a break yet — the break is deferred until we know
            # where this entry actually ends, which may be several source
            # lines down if it wraps.
            close_pending()
            out.append(line)
            pending_idx = len(out) - 1
            continue
        if QUIZ_STEM_LINE.match(stripped) or FLASH_LINE.match(stripped):
            # Question stems and flashcard prompts are never followed by
            # another same-type entry without an intervening blank line, so
            # the simple immediate break (on this line only) is correct and
            # must stay put — for flashcards this is what separates the
            # prompt from its answer line.
            close_pending()
            out.append(line.rstrip() + "  ")
            continue
        # Plain line: either ordinary prose, or a wrap-continuation of a
        # currently open OPTION/KEY entry. In the latter case, extend the
        # open entry to include this line so the eventual closing break
        # lands here instead of on the entry's first line.
        out.append(line)
        if pending_idx is not None:
            pending_idx = len(out) - 1
        continue

    close_pending()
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
            # The print interior needs a table of contents too. EPUB and DOCX have always
            # passed --toc; the HTML->WeasyPrint path that produces the PAPERBACK did not,
            # so the 427-page print edition shipped with no way to find a subtest.
            "--toc", "--toc-depth=2",
            "--metadata", f"title={TITLE}",
            "--metadata", f"author={AUTHOR}",
            "--metadata", f"pagetitle={TITLE}",
            "-o", str(html_out), str(md_temp),
        ],
        check=True,
    )
    _move_toc_after_front_matter(html_out)


def _move_toc_after_front_matter(html_out: Path) -> None:
    """Relocate pandoc's <nav id="TOC"> to sit AFTER the front matter.

    pandoc emits the TOC immediately after its own title-block header, which puts it
    ahead of the manuscript's title page and copyright notice — the first build placed
    Contents on page 1 and pushed the title page to page 6. Books put Contents after
    the copyright page, so move the node to just before the first body chapter.
    """
    html = html_out.read_text()
    start = html.find('<nav id="TOC"')
    if start == -1:
        raise SystemExit("TOC missing from HTML — --toc did not run")
    end = html.find("</nav>", start)
    if end == -1:
        raise SystemExit("TOC node not closed")
    end += len("</nav>")
    nav = html[start:end]
    # pandoc lists the front matter's own <h1>ASVAB Study Guide</h1> as the first TOC
    # entry, pointing at the title page. Drop that one row; it tells the reader nothing.
    first_li = nav.find("<li>")
    if first_li != -1:
        close = nav.find("</li>", first_li)
        if close != -1 and "asvab-study-guide" in nav[first_li:close]:
            nav = nav[:first_li] + nav[close + len("</li>"):]
    rest = html[:start] + html[end:]
    anchor = rest.find('<h1 id="part-1-')
    if anchor == -1:
        raise SystemExit("chapter-1 anchor '<h1 id=\"part-1-' not found; TOC placement "
                         "would be wrong, so failing rather than shipping a misplaced TOC")
    html_out.write_text(rest[:anchor] + nav + "\n" + rest[anchor:])
    print("  toc → moved after front matter")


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
