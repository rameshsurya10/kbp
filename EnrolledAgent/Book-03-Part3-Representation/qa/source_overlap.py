"""Copyright gate: flag manuscript wording that tracks a reference text.

EA3-2026 (cloned 2026-11-25 from EA2-2026, itself from EA1-2026; EA1 cloned 2026-11-17 from EPA608 Book 1, itself from CRCST/CCMA/SIE and
the Phlebotomy gate): the primary sources the book is written against (Internal
Revenue Code sections and 31 CFR Part 10 (Circular 230) via Cornell LII, the
Internal Revenue Manual, Rev. Procs and Notices, IRS
publications, forms and instructions, irs.gov pages, the PSI Candidate
Information Bulletin, cached by tools/fetch_refcache.py) are cached as plain
text in tools/refcache/ (DEFAULT_CORPUS, scanned recursively; one .txt per
source, URL + fetch date on line 1). No statute or publication sentence and no
PSI outline wording may be transcribed into this paid book (US government works
are public domain, but the book's value is its own explanation, and the PSI
bulletin is not a government work). The cache is never built into the book.

Method:
  - normalize both texts: lowercase, strip punctuation, collapse whitespace;
    [VERIFY ...] tags are removed from manuscript lines first;
  - build 8-word shingles of the reference corpus;
  - for each manuscript line, mark every 8-word window found in the corpus and
    chain overlapping windows into maximal shared runs;
  - FAIL on any shared run of THRESHOLD (12) or more words, printing
    file:line and the run. Runs of NEAR (10-11) words are listed as warnings
    with --near, for a human paraphrase check.

An empty or missing corpus directory is an ERROR (exit 1), never a pass.

--ref DIR (repeatable; NO-SIBLING-REUSE rule): also treat every .md file
under DIR as a reference corpus, with HTML comments and [VERIFY ...] tags
stripped first. EA3-2026: run_all.sh runs it twice, --ref ../Book-01-Part1-Individuals/
manuscript-publish and --ref ../Book-02-Part2-Businesses/manuscript-publish, for the
chapter and exam files (02-16); front matter, Ch1 and back
matter legitimately repeat series boilerplate such as the verbatim disclaimer. Same shingle /
gap-merge / threshold rules; each finding names the corpus it matched.

Usage:
    python3 qa/source_overlap.py manuscript/*.md [--corpus DIR] [--ref DIR ...] [--near]
Exit status 1 if any run >= THRESHOLD.
"""
import argparse
import re
import sys
from pathlib import Path

SHINGLE = 8
THRESHOLD = 12
# Two verbatim 8-word matches separated by a few swapped words ("responds
# primarily" -> "responds mainly") are still one tracked sentence, so matched
# stretches whose gap is <= MERGE_GAP words are chained into one run.
MERGE_GAP = 8
NEAR = 10
DEFAULT_CORPUS = Path(__file__).resolve().parent.parent / "tools" / "refcache"
VERIFY_RE = re.compile(r"\[VERIFY[^\]]*\]")
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
# Mandated figure-credit lines (CONVENTIONS figure rules) print verbatim under every figure.
CREDIT_RE = re.compile(r"^\*Figure:.*\*\s*$", re.MULTILINE)
# Bibliography lines (Task 14): tools/build_sources.py prints each cited
# source as "- <title>. <URL>" between these markers. A citation necessarily
# repeats the source's own title and address, which the refcache stores on
# line 1, so ONLY lines of exactly that shape inside the markers are exempt;
# any other line in the block (prose, a list item without a URL) is checked.
SOURCES_BEGIN = "<!-- SOURCES:BEGIN -->"
SOURCES_END = "<!-- SOURCES:END -->"
CITATION_RE = re.compile(r"^- [^<>]+\. <https?://[^\s<>]+>\s*$")
# The book disclaimer is MANDATED verbatim (CONVENTIONS.md section 6; EXAM-FACTS.md
# has no disclaimer bullet), so it may share a long run with other books' disclaimers.
# Exactly that text (read from CONVENTIONS.md, never retyped here) is exempt; any
# other wording on the same line is still checked.
EXAM_FACTS = Path(__file__).resolve().parent.parent / "CONVENTIONS.md"   # name kept for shared code/tests


DISCLAIMER_LINE = re.compile(r'^-\s*Disclaimer\b[^:]*:\s*"(.+)"\s*$', re.M)


def disclaimer_text() -> str:
    """The mandated disclaimer, verbatim, from the CONVENTIONS.md section 6 bullet
    '- Disclaimer (...): "<text>"'. Empty string if CONVENTIONS.md lacks it."""
    if not EXAM_FACTS.is_file():
        return ""
    m = DISCLAIMER_LINE.search(EXAM_FACTS.read_text(encoding="utf-8"))
    return m.group(1) if m else ""


def mandated_texts() -> list[str]:
    """Normalized verbatim-mandated passages (the CONVENTIONS section 6 disclaimer)."""
    d = disclaimer_text()
    return [" ".join(normalize(d))] if d else []


def normalize(text: str) -> list[str]:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return text.split()


def _add_shingles(shingles: set[int], text: str) -> None:
    words = normalize(text)
    for i in range(len(words) - SHINGLE + 1):
        shingles.add(hash(tuple(words[i:i + SHINGLE])))


def corpus_shingles(corpus: Path) -> set[int]:
    shingles: set[int] = set()
    files = sorted(corpus.rglob("*.txt"))
    if not files:
        raise SystemExit(f"source_overlap: no .txt reference files under {corpus}")
    for f in files:
        _add_shingles(shingles, f.read_text(encoding="utf-8", errors="ignore"))
    return shingles


def ref_shingles(ref: Path) -> set[int]:
    """Shingles of another manuscript (.md), comments and VERIFY tags stripped."""
    shingles: set[int] = set()
    files = sorted(ref.rglob("*.md")) if ref.is_dir() else [ref]
    if not files or not all(f.is_file() for f in files):
        raise SystemExit(f"source_overlap: no .md reference files at {ref}")
    for f in files:
        text = COMMENT_RE.sub(" ", f.read_text(encoding="utf-8", errors="ignore"))
        text = CREDIT_RE.sub(" ", text)
        _add_shingles(shingles, VERIFY_RE.sub(" ", text))
    return shingles


def shared_runs(words: list[str], shingles: set[int]) -> list[tuple[int, int]]:
    """Return (start, end_exclusive) word spans of maximal chained matches."""
    hits = [hash(tuple(words[i:i + SHINGLE])) in shingles
            for i in range(len(words) - SHINGLE + 1)]
    runs, start = [], None
    for i, h in enumerate(hits + [False]):
        if h and start is None:
            start = i
        elif not h and start is not None:
            runs.append((start, i - 1 + SHINGLE))
            start = None
    merged: list[tuple[int, int]] = []
    for s, e in runs:
        if merged and s - merged[-1][1] <= MERGE_GAP:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


def scan(paths: list[str], corpora: list[tuple[str, set[int]]], near: bool) -> int:
    fails = warns = 0
    mandated = mandated_texts()
    for p in paths:
        in_sources = False
        for n, line in enumerate(Path(p).read_text(encoding="utf-8").splitlines(), 1):
            if line.strip() == SOURCES_BEGIN:
                in_sources = True
            elif line.strip() == SOURCES_END:
                in_sources = False
            if CREDIT_RE.match(line):
                continue
            if in_sources and CITATION_RE.match(line):
                continue
            joined = " ".join(normalize(VERIFY_RE.sub(" ", line)))
            for m in mandated:
                if m:
                    joined = joined.replace(m, " | ")
            for segment in joined.split("|"):      # each piece around a mandated passage on its own
                words = segment.split()
                if len(words) < SHINGLE:
                    continue
                for label, shingles in corpora:
                    for s, e in shared_runs(words, shingles):
                        length = e - s
                        run = " ".join(words[s:e])
                        # A run with no letters at all (the scoring worksheets' "1 2 3 ... 35" item
                        # lists) cannot be copied prose; it matched a numbered list in the refcache.
                        if not any(c.isalpha() for c in run):
                            continue
                        if length >= THRESHOLD:
                            fails += 1
                            print(f"FAIL {p}:{n}: {length}-word run shared with {label}: \"{run}\"")
                        elif near and length >= NEAR:
                            warns += 1
                            print(f"NEAR {p}:{n}: {length}-word run ({label}): \"{run}\"")
    print(f"source_overlap: {fails} run(s) of >= {THRESHOLD} words   gate 0"
          + (f"   ({warns} near-miss run(s) of {NEAR}-{THRESHOLD - 1} words)" if near else ""))
    print("RESULT: PASS" if fails == 0 else "RESULT: FAIL")
    return fails


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS)
    ap.add_argument("--ref", type=Path, action="append", default=[],
                    help="extra reference manuscript dir of .md files (repeatable)")
    ap.add_argument("--near", action="store_true", help="also list 10-11-word runs")
    a = ap.parse_args()
    corpora = [(f"refcache {a.corpus}", corpus_shingles(a.corpus))]
    corpora += [(f"ref {r}", ref_shingles(r)) for r in a.ref]
    return 1 if scan(a.files, corpora, a.near) else 0


if __name__ == "__main__":
    sys.exit(main())
