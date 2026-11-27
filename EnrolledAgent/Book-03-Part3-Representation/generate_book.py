"""
Build script for *Enrolled Agent (EA) Exam Part 3 Study Guide: Representation,
Practices and Procedures* (EA3-2026, Book 3). Cloned 2026-11-25 from EA2-2026 (Part 2),
itself from EA1-2026 (Part 1) and EPA608 Book 1 (B&W layout,
MANUSCRIPT_DIR_OVERRIDE), itself ported from CRCST, CCMA, SIE and Phlebotomy.

Compiles the manuscript Markdown into HTML and a KDP-ready black-and-white
paperback PDF (8.5 x 11 in interior), plus a Kindle-facing DOCX. This book
ships no EPUB by default (see do_epub below); the EPUB code path is kept for
optional use and, if ever run, writes under the "-eBook" name, not "-Kindle".

Manuscript .md files keep their drafting scaffolding (drafting-notes blocks,
HTML comments, [VERIFY] tags). This script strips drafting-notes/comments at
build time; [VERIFY] tags are intentionally LEFT IN until the SME review pass
clears them, so a build before review visibly shows unverified facts.

Usage:
    python3 generate_book.py            # HTML + PDF + DOCX (no EPUB by default)
    python3 generate_book.py --pdf      # KDP paperback PDF only
    python3 generate_book.py --epub     # Kindle-style EPUB only (opt-in; not shipped)
    python3 generate_book.py --smoke    # front matter + Ch 1 only (pipeline check)
    python3 generate_book.py --clean    # write cleaned combined .md only

Reusable across kbp exam-prep books: copy this file + kdp_style.css into the
next book folder and edit TITLE, AUTHOR, SLUG, and CHAPTER_ORDER.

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
MANUSCRIPT_DIR = Path(os.environ["MANUSCRIPT_DIR_OVERRIDE"]) if os.environ.get("MANUSCRIPT_DIR_OVERRIDE") else PROJECT_ROOT / "manuscript"
OUTPUT_DIR = PROJECT_ROOT / "output"
CSS_PATH = PROJECT_ROOT / "kdp_style.css"
KINDLE_CSS_PATH = PROJECT_ROOT / "kindle_style.css"  # optional; falls back if absent

TITLE = "Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures"
# Must match the cover scripts' SUBTITLE and the KDP subtitle field exactly.
# DRAFT (scaffold 2026-11-25, PLAN.md section 1): 800 items = 500 chapter items + 3 x 100-item
# practice exams (qa/domain_mix.BOOK_TOTAL). Title + subtitle <= 200 characters (KDP).
# The title must lead with "Enrolled Agent (EA) Exam", never "IRS" (31 U.S.C. 333,
# EXAM-FACTS section 10). Re-confirm at the final gate (qa/listing_consistency.py).
# Part 3's title is 85 characters (Part 2's was 55), so the Part 2 subtitle pattern
# ("... and Plain-English Review of Tax Year 2026 <topic>") ran over 200; this keeps
# the series' "800 / 3 Full-Length 100-Question / Tax Year 2026" elements: 85 + 106 = 191.
SUBTITLE = ("800 Practice Questions, 3 Full-Length 100-Question Practice Exams and "
            "Tax Year 2026 Rules in Plain English")
AUTHOR = "Claire Ashby"
AUTHOR_FIRST, AUTHOR_LAST = "Claire", "Ashby"
SLUG = "EA3-2026"
TITLE_SUBTITLE_MAX = 200
assert TITLE.startswith("Enrolled Agent (EA) Exam")
assert len(TITLE) + len(SUBTITLE) <= TITLE_SUBTITLE_MAX

# Interior page count of the 8.5 x 11 publish build. 360 is the PLACEHOLDER
# qa/listing_consistency.py reports as PENDING until the final build sets the
# pdfinfo value (PLAN.md budget ~360, hard ceiling 450).
PAGE_COUNT_PLACEHOLDER = 360
PAGE_COUNT = 333                     # pdfinfo output/EA3-2026-KDP.pdf, final build 2026-11-26
PAGE_CEILING = 450

# KDP paperback economics (plan "Format and price"). Black-and-white interior,
# 8.5 x 11, white paper: print cost = fixed + per-page x pages; royalty =
# list price x 60% - print cost.
LIST_PRICE = 39.99   # user decision 2026-11-25 (PLAN.md section 1)
ROYALTY_RATE = 0.60
PRINT_COST_FIXED = 1.00
PRINT_COST_PER_PAGE = 0.017


def print_cost(pages: int) -> float:
    """KDP B&W print cost in USD for an interior of `pages` pages."""
    return PRINT_COST_FIXED + PRINT_COST_PER_PAGE * pages


def royalty(pages: int, price: float = LIST_PRICE) -> float:
    """Paperback royalty in USD per copy (60% rate, before any tax)."""
    return price * ROYALTY_RATE - print_cost(pages)


# Reading order = every .md in MANUSCRIPT_DIR, sorted by filename (PLANNED_FILES below). The manuscript
# uses zero-padded, order-encoding names (00-front-matter, 01-exam-decoded,
# ...), so a lexical sort yields the correct book order. Auto-discovery means
# every new chapter is compiled the moment it lands — no hand-maintained list
# to fall out of sync (the scaffold bug where domain chapters were silently
# omitted from the build).
# This book has no reserve pool / build_exams.py step — every manuscript/*.md
# file is real book content, so BUILD_EXCLUDE is empty. Kept (rather than
# removed) as the one obvious place to add an exclusion if a future task ever
# needs one; do not reintroduce a "reserve-pool"-style entry without also
# reintroducing the build_exams.py mechanism it would require.
BUILD_EXCLUDE: set[str] = set()

CHAPTER_ORDER = sorted(
    p.name for p in MANUSCRIPT_DIR.glob("*.md") if p.name not in BUILD_EXCLUDE
)

# The PLAN.md section 3 file set. CHAPTER_ORDER is still auto-discovered (so a
# missing file is simply absent); this list documents the intended order and
# lets tests check that the discovered order matches the plan.
PLANNED_FILES = [
    "00-front-matter.md",
    "01-exam-decoded.md",
    "02-practice-before-the-irs.md",
    "03-practitioner-duties.md",
    "04-advertising-fees-standards.md",
    "05-sanctions-preparer-penalties.md",
    "06-powers-of-attorney-disclosure.md",
    "07-building-the-case.md",
    "08-statutes-deadlines-taxpayer-rights.md",
    "09-collection.md",
    "10-tfrp-refunds-abatement.md",
    "11-audits-appeals.md",
    "12-accuracy-records-security.md",
    "13-irs-e-file.md",
    "14-practice-exam-1.md",
    "15-practice-exam-2.md",
    "16-practice-exam-3.md",
    "99-back-matter.md",
]

SMOKE_ORDER = [
    "00-front-matter.md",
    "01-exam-decoded.md",
]

PAGEBREAK_DIV = '<div class="pagebreak"></div>'

# ---------------------------------------------------------------------------
# Build-time layout switches. None of these edits the manuscript: the QA
# parsers and build_exams.py depend on the per-item source format, so every
# transformation below happens on the in-memory text only.
# ---------------------------------------------------------------------------

# ANSWERS_AT_CHAPTER_END: in this book's teaching chapters 02 through 13 every
# item is followed in the source by a "### Answer key" heading and its
# "**Qn: X** —" line. With this on, those keys are lifted out of the item flow
# and printed, in order, under one "## Answers and explanations" section at the
# end of the chapter (on a fresh page), so readers do not see the answer under
# the question. Set False to restore the per-item layout.
#
# Deliberately excluded from TEACHING_CHAPTER_FILE:
#   00/01/99  front matter, the "exam decoded" overview, back matter: no items.
#   14/15/16  the three 100-item practice exams (EXAM_KEYED_FILE), handled below.
#
# EXAM KEYS AFTER EACH EXAM (SIE ruling 2026-10-13, kept): each
# exam's answer keys are lifted out of 14-/15-/16- at build time and printed right
# after that exam under an h1 "Answers and Explanations: <exam h1 title>"
# (e.g. "...: Practice Exam 1"). The h1 always starts a new page, so the exam
# can be taken cold. Keys sit inside ::: {.answers} (9.5 pt) and carry the
# item's exam domain. The source keys stay in 14-/15-/16- so measure.py and every
# other gate keep working on the source file.
ANSWERS_AT_CHAPTER_END = True
TEACHING_CHAPTER_FILE = re.compile(r"^(0[2-9]|1[0-3])-.*\.md$")
EXAM_KEYED_FILE = re.compile(r"^(14|15|16)-.*\.md$")
EXAM_KEYS_HEADING_PREFIX = "Answers and Explanations: "
# Exam keys carry their Part 3 domain (EXAM-FACTS.md section 6; qa/domain_mix.py
# SECTION_NAMES). The label comes from the first field of the item's
# <!-- TAG: <domain> | OUTLINE: code --> comment and prints right after "**Qn: X**".
EXAM_SECTION_LABELS = {
    "d1": "Practices and Procedures",
    "d2": "Representation before the IRS",
    "d3": "Specific Areas of Representation",
    "d4": "Filing Process",
}
# Matches "<!-- TAG: d3 -->" and the extended "<!-- TAG: d3 | OUTLINE: 3.6 |
# TEACH: ch09-child-tax-credit -->"; group 1 is the domain.
ITEM_TAG = re.compile(r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->")
ANSWER_KEY_HEADING = re.compile(r"^#{2,4}\s+Answer key\s*$")

# KEEP_TEST_ITEMS_TOGETHER: in the three practice exams (14-, 15-, 16-), every
# item -- its **Qn.** stem, any short lead-in paragraph between the stem and
# the options, and all four options -- is wrapped in a ::: {.test-item} div,
# which kdp_style.css marks break-inside: avoid. A shared passage or table
# before a set of items is outside the wrapper, so it may still break between
# items, but a page break can never fall inside an item. Applied at build time
# so it holds however the page breaks move when content changes (Task 10 fix
# round 2, N-1). Verified on the built PDF by qa/page_split_check.py.
KEEP_TEST_ITEMS_TOGETHER = True
PRACTICE_TEST_FILE = re.compile(r"^(14|15|16)-.*\.md$")
ANSWERS_SECTION_HEADING = "## Answers and explanations"

# HANGING_OPTIONS: render each A-D option as its own hanging-indent paragraph
# (class .options in kdp_style.css) so wrapped option text aligns with the
# option text, not with the letter. Applies to teaching chapters and mock
# exams alike. Set False for the old one-paragraph-with-line-breaks layout.
HANGING_OPTIONS = True

# FRONT_MATTER_FILES are wrapped in a "frontmatter" div, which kdp_style.css
# puts on a named page with no page number and no running header.
FRONT_MATTER_FILES = {"00-front-matter.md", "00b-contents.md"}

# URL_IN_TABLE: bare URLs in table cells get <wbr> after each "/" so they can
# wrap at a slash instead of mid-word.
URL_IN_TABLE = re.compile(r"\b[\w.-]+\.(?:com|org|net|gov|edu)(?:/[\w.%-]+)+")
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
        # The one vendored copy on this machine (checked 2026-10-13).
        PROJECT_ROOT.parent.parent / "CDL-Haul-Pass" / "Book-05-Tanker" / "pandoc-temp" / "pandoc-3.1.13" / "bin" / "pandoc",
        shutil.which("pandoc"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise RuntimeError("pandoc not found. Install or vendor under pandoc-temp/.")


def split_answer_keys(text: str, group_prefix: str = "### ") -> tuple[str, list[tuple[str, str]]]:
    """Remove every per-item answer key from `text`.

    Source shape (per ITEM-FORMAT.md): a "### Answer key" heading line followed
    immediately by a one-paragraph "**Qn: X** — rationale" entry. The heading and
    that paragraph are removed where they sit. Returns (body, entries) where
    entries is a list of ("group", title) | ("key", paragraph); a group entry is
    recorded whenever the key falls under a new `group_prefix` heading.
    """
    lines = text.split("\n")
    body: list[str] = []
    entries: list[tuple[str, str]] = []
    group: str | None = None
    last_group: str | None = None
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if ANSWER_KEY_HEADING.match(stripped):
            j = i + 1
            para: list[str] = []
            while j < len(lines) and lines[j].strip() != "":
                para.append(lines[j].rstrip())
                j += 1
            if not para or not QUIZ_KEY_LINE.match(para[0].strip()):
                raise ValueError(f"Answer key heading not followed by a key entry near: {para[:1]}")
            if group and group != last_group:
                entries.append(("group", group))
                last_group = group
            entries.append(("key", "\n".join(para)))
            i = j
            continue
        if stripped.startswith(group_prefix):
            group = stripped[len(group_prefix):].strip()
        body.append(lines[i])
        i += 1
    return "\n".join(body), entries


def answers_block(heading: str, entries: list[tuple[str, str]], newpage: bool = True) -> list[str]:
    """Markdown lines for one answers section: heading, then the keys (with
    group titles as h4 dividers) inside a ::: {.answers} div (9.5 pt)."""
    out = (["", r"\newpage", ""] if newpage else [""]) + [heading, "", "::: {.answers}", ""]
    for kind, value in entries:
        out += [f"#### {value}", ""] if kind == "group" else [value, ""]
    return out + [":::", ""]


def relocate_answer_keys(text: str, group_prefix: str = "### ") -> tuple[str, int]:
    """Lift every per-item answer key out of a teaching chapter and append the
    keys, in order, under one end-of-chapter answers section (on a new page).
    Practice-set subheadings ("### Order types (Q14-Q27)") are echoed as h4
    dividers so readers can find a key by set. Returns (text, keys_moved)."""
    body, entries = split_answer_keys(text, group_prefix)
    keys = sum(1 for kind, _ in entries if kind == "key")
    if not keys:
        return text, 0
    tail = answers_block(ANSWERS_SECTION_HEADING, entries)
    return body.rstrip() + "\n" + "\n".join(tail), keys


def exam_title(text: str, filename: str) -> str:
    """The exam's h1 text (e.g. "Practice Exam 1"), or the filename stem."""
    m = re.search(r"^#\s+(.+?)\s*$", text, re.MULTILINE)
    return m.group(1) if m else Path(filename).stem


def extract_exam_keys(text: str, filename: str, tags: dict[int, str] | None = None) -> tuple[str, str, int]:
    """For a 14-/15-/16- exam file: remove its keys and return (body, block, keys)
    where block is the Markdown for an h1 "Answers and Explanations: <exam
    title>" section, printed right after the exam."""
    body, entries = split_answer_keys(text, group_prefix="## ")
    keys = sum(1 for kind, _ in entries if kind == "key")
    if not keys:
        return text, "", 0
    # One "## ... (100 questions)" heading per exam: drop that lone divider, the
    # h1 already names the exam (the h3 section dividers are not key groups).
    if sum(1 for kind, _ in entries if kind == "group") == 1:
        entries = [e for e in entries if e[0] != "group"]
    tags = tags if tags is not None else exam_item_tags(text)
    entries = [(kind, label_exam_key(value, tags) if kind == "key" else value) for kind, value in entries]
    heading = f"# {EXAM_KEYS_HEADING_PREFIX}{exam_title(text, filename)}"
    return body, "\n".join(answers_block(heading, entries, newpage=False)), keys


def exam_item_tags(text: str) -> dict[int, str]:
    """Question number -> its TAG value (an item's block runs from its stem to
    the next stem, as in qa/domain_mix.py; the tag follows the answer key)."""
    lines = text.split("\n")
    starts = [i for i, l in enumerate(lines) if QUIZ_STEM_LINE.match(l.strip())]
    out = {}
    for n, i in enumerate(starts):
        block = "\n".join(lines[i:starts[n + 1] if n + 1 < len(starts) else len(lines)])
        q = int(re.match(r"\*\*Q(\d+)\.", lines[i].strip()).group(1))
        found = ITEM_TAG.findall(block)
        if len(found) == 1:
            out[q] = found[0]
    return out


def label_exam_key(entry: str, tags: dict[int, str]) -> str:
    """'**Q57: B** — ...' -> '**Q57: B** *(Type II)* — ...' when Q57 is tagged t2."""
    m = re.match(r"(\*\*Q(\d+):\s*[A-D]\*\*)", entry)
    label = EXAM_SECTION_LABELS.get(tags.get(int(m.group(2)), "")) if m else None
    return f"{m.group(1)} *({label})*{entry[m.end():]}" if label else entry


def wrap_test_items(text: str) -> tuple[str, int]:
    """Wrap each practice-test item (stem line through the end of its D option
    block) in a ::: {.test-item} fenced div. Returns (text, items_wrapped)."""
    lines = text.split("\n")
    out: list[str] = []
    i, wrapped = 0, 0
    while i < len(lines):
        if QUIZ_STEM_LINE.match(lines[i].strip()):
            j = i
            seen_d = False
            while j < len(lines):
                s = lines[j].strip()
                if j > i and QUIZ_STEM_LINE.match(s):
                    break  # malformed item with no D option: stop at next stem
                if re.match(r"^D\.\s", s):
                    seen_d = True
                elif seen_d and s == "":
                    break
                j += 1
            out += ["::: {.test-item}", ""] + lines[i:j] + ["", ":::"]
            wrapped += 1
            i = j
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out), wrapped

def hang_options(text: str) -> str:
    """Turn each A-D option block into a fenced div of one paragraph per option,
    the letter in its own span, for the hanging-indent CSS. A block is a run of
    non-blank lines that starts (after a blank line) with "A. " and contains a
    "B. " option; lines not starting with a letter are wrap continuations."""
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    in_code = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_code = not in_code
        prev_blank = i == 0 or lines[i - 1].strip() == ""
        if not in_code and prev_blank and re.match(r"^A\.\s", line.strip()):
            j = i
            block: list[str] = []
            while j < len(lines) and lines[j].strip() != "":
                block.append(lines[j].strip())
                j += 1
            if any(re.match(r"^B\.\s", b) for b in block):
                opts: list[list[str]] = []
                for b in block:
                    m = OPTION_LINE.match(b)
                    if m:
                        opts.append([f"[{b[0]}.]{{.opt-letter}} {b[2:].lstrip()}"])
                    else:
                        opts[-1].append(b)
                out.append("::: {.options}")
                for k, opt in enumerate(opts):
                    if k:
                        out.append("")
                    out.extend(opt)
                out.append(":::")
                i = j
                continue
        out.append(line)
        i += 1
    return "\n".join(out)


def wrap_table_urls(text: str) -> str:
    """Allow bare URLs inside pipe-table rows to break only at a slash."""
    return "\n".join(
        URL_IN_TABLE.sub(lambda m: m.group(0).replace("/", "/<wbr>"), ln)
        if ln.lstrip().startswith("|") else ln
        for ln in text.split("\n")
    )


def clean_chapter(text: str, filename: str = "") -> str:
    """Strip drafting scaffolding and normalize a chapter into book content."""
    # Section tags live in HTML comments, so read them before comments go.
    item_tags = exam_item_tags(text)
    # Cut HTML drafting-notes blocks and any other HTML comments.
    text = re.sub(r"<!--\s*drafting-notes.*?-->", "", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    if ANSWERS_AT_CHAPTER_END and TEACHING_CHAPTER_FILE.match(filename):
        text, moved = relocate_answer_keys(text)
        print(f"    moved {moved} answer keys to chapter end")
    exam_key_block = ""
    if ANSWERS_AT_CHAPTER_END and EXAM_KEYED_FILE.match(filename):
        text, exam_key_block, moved = extract_exam_keys(text, filename, item_tags)
        print(f"    moved {moved} exam answer keys to a new page after the exam")
    if KEEP_TEST_ITEMS_TOGETHER and PRACTICE_TEST_FILE.match(filename):
        text, n_items = wrap_test_items(text)
        print(f"    kept {n_items} test items together")
    if exam_key_block:
        # Appended after the item wrapping so the key entries are never taken
        # for test items. Its h1 starts a new page (kdp_style.css).
        text = text.rstrip() + "\n\n" + exam_key_block
    if HANGING_OPTIONS:
        text = hang_options(text)
    text = wrap_table_urls(text)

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
        cleaned = clean_chapter(path.read_text(), filename)
        if filename in FRONT_MATTER_FILES:
            # Drop the file's leading \newpage: the named front page already
            # starts a fresh page, and a break inside it leaves a blank page.
            cleaned = re.sub(rf"^\s*(?:{re.escape(PAGEBREAK_DIV)}\s*)+", "", cleaned)
            cleaned = f'<div class="frontmatter">\n\n{cleaned}\n\n</div>'
        pieces.append(cleaned)
    return collapse_page_breaks("\n\n".join(pieces))


def write_html(combined_md: str, pandoc: str, html_out: Path) -> None:
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(combined_md)
    print(f"  pandoc → {html_out.name}")
    subprocess.run(
        [
            pandoc,
            "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
            "--to", "html5", "--standalone",
            # A huge --columns stops pandoc emitting equal relative <col> widths
            # for pipe tables, so the CSS auto layout sizes columns by content.
            "--columns=100000",
            # No title/author metadata here: pandoc would print its own
            # title-block page ahead of the manuscript's real title page.
            "--metadata", f"pagetitle={TITLE}",
            "-o", str(html_out), str(md_temp),
        ],
        check=True,
    )
    # Pandoc's html5 template always embeds its screen stylesheet (p margins of
    # 1em, a 36em max-width body, heading margins). WeasyPrint treats that
    # embedded <style> as an AUTHOR sheet, which outranks kdp_style.css passed
    # via --stylesheet, so kdp_style.css could not override it. Remove it; the
    # PDF is then styled by kdp_style.css alone.
    html = html_out.read_text()
    html = re.sub(r"<style>.*?</style>\s*", "", html, count=1, flags=re.DOTALL)
    html_out.write_text(html)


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
        "--resource-path", str(OUTPUT_DIR),   # figure paths are relative to output/
        "-o", str(epub_out), str(md_temp),
    ]
    if KINDLE_CSS_PATH.exists():
        cmd.extend(["--css", str(KINDLE_CSS_PATH)])
    if cover_jpg and cover_jpg.exists():
        cmd.extend(["--epub-cover-image", str(cover_jpg)])
    subprocess.run(cmd, check=True)


DOCX_FIG_DIR = OUTPUT_DIR / "docx-figures"
DOCX_FIG_DPI = 300
SVG_REF_RE = re.compile(r"\]\((\.\./figures/[^)\s]+\.svg)")
SVG_VIEWBOX_RE = re.compile(r'viewBox="\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)\s*"')


def rasterize_svgs_for_docx(combined_md: str) -> str:
    """Point every SVG figure at a 300-dpi PNG copy, for the DOCX only.

    Pandoc can give an SVG a PNG fallback only through rsvg-convert, which is
    not installed, so it would embed bare SVGs that KDP's Kindle converter
    does not accept. Each SVG is rendered with WeasyPrint at its own viewBox
    size, then rasterized with pdftoppm. The print PDF keeps the vector SVGs.
    """
    DOCX_FIG_DIR.mkdir(exist_ok=True)

    def to_png(rel: str) -> str:
        svg = (OUTPUT_DIR / rel).resolve()
        m = SVG_VIEWBOX_RE.search(svg.read_text(encoding="utf-8"))
        if not m:
            raise SystemExit(f"SVG without a viewBox, cannot size it: {svg}")
        w, h = m.group(1), m.group(2)
        page = DOCX_FIG_DIR / f"{svg.stem}.html"
        pdf = DOCX_FIG_DIR / f"{svg.stem}.pdf"
        page.write_text(
            f"<style>@page{{size:{w}px {h}px;margin:0}}body{{margin:0}}"
            f"img{{display:block;width:{w}px;height:{h}px}}</style>"
            f'<img src="{svg.as_uri()}">'
        )
        subprocess.run(["weasyprint", str(page), str(pdf)], check=True)
        subprocess.run(["pdftoppm", "-r", str(DOCX_FIG_DPI), "-png", "-singlefile",
                        str(pdf), str(DOCX_FIG_DIR / svg.stem)], check=True)
        page.unlink()
        pdf.unlink()
        return f"](docx-figures/{svg.stem}.png"

    return SVG_REF_RE.sub(lambda m: to_png(m.group(1)), combined_md)


# The print contents page (00b-contents.md, built by /build_toc.py) lists PDF
# page numbers. A reflowable Kindle book has no pages, and the DOCX gets its own
# hyperlinked TOC from pandoc's --toc (populated by /fix_docx_toc.py), so the
# print contents block is dropped from the DOCX.
PRINT_CONTENTS_RE = re.compile(
    r'<div class="frontmatter">\s*# Contents\s*\n.*?</div>\s*', re.DOTALL)


def write_docx(combined_md: str, pandoc: str, docx_out: Path) -> None:
    md_temp = OUTPUT_DIR / "_combined.md"
    md_temp.write_text(rasterize_svgs_for_docx(PRINT_CONTENTS_RE.sub("", combined_md, count=1)))
    print(f"  pandoc → {docx_out.name}")
    subprocess.run(
        [
            pandoc,
            "--from", "markdown+raw_html+pipe_tables+yaml_metadata_block",
            "--to", "docx", "--standalone",
            "--metadata", f"title={TITLE}",
            "--metadata", f"subtitle={SUBTITLE}",
            "--metadata", f"author={AUTHOR}",
            "--metadata", "lang=en-US",
            "--toc", "--toc-depth=2",
            # Figure paths in the combined markdown are relative to output/
            # (../figures/...). Without this, pandoc resolves them against the
            # cwd, cannot find them, and silently ships a DOCX with no figures.
            "--resource-path", str(OUTPUT_DIR),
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
    # This book ships no EPUB (see the module docstring): unlike the sibling
    # DOCX/PDF names below, the EPUB path is named "-eBook", not "-Kindle", and
    # do_epub below never turns it on by default — only an explicit --epub does.
    epub_out = OUTPUT_DIR / f"{SLUG}-eBook{suffix}.epub"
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
    do_epub = args.epub  # opt-in only: this book ships no EPUB by default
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
