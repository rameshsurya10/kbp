"""Copyright gate: flag manuscript wording that tracks a reference text.

Phlebotomy Book 1 (cloned from the HESI A2 gate, Task 2): the free fact-check
sources the book is written against (OSHA, CDC, HHS, FDA, MedlinePlus,
StatPearls, WHO 2010, the VCU / Michigan MLabs / Rush lab tube guides, Howie
2011, and the NHA CPT test plan as a REFERENCE corpus only) are cached as plain
text in tools/refcache/ (DEFAULT_CORPUS; one .txt per source, URL + fetch date
on line 1). Several are fact-check only (copyrighted or NC/ND licensed), and
the test plan's task statements are (c) NHA/ATI, so none of their wording may
appear in this paid book. The cache is never built into the book.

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
stripped first. This book passes the three sibling manuscripts (TEAS, HESI,
PTCB) so no 12+-word run of their wording is reused here. Same shingle /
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
# Mandated figure-credit lines (CONVENTIONS §9) are license text every sibling book must print verbatim.
CREDIT_RE = re.compile(r"^\*Figure:.*\*\s*$", re.MULTILINE)
# The back-matter attribution sentence that CONVENTIONS 9a requires verbatim
# (Servier's own citation wording). Only this exact line is exempt; any other
# wording on the credits page is still compared.
SERVIER_ATTRIBUTION = (
    "Image(s) provided by Servier Medical Art (https://smart.servier.com), "
    "licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)."
)


# Bibliography lines (Task 14): tools/build_sources.py prints each cited
# source as "- <title>. <URL>" between these markers. A citation necessarily
# repeats the source's own title and address, which the refcache stores on
# line 1, so ONLY lines of exactly that shape inside the markers are exempt;
# any other line in the block (prose, a list item without a URL) is checked.
SOURCES_BEGIN = "<!-- SOURCES:BEGIN -->"
SOURCES_END = "<!-- SOURCES:END -->"
CITATION_RE = re.compile(r"^- [^<>]+\. <https?://[^\s<>]+>\s*$")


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
        text = CREDIT_RE.sub(" ", text).replace(SERVIER_ATTRIBUTION, " ")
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
    for p in paths:
        in_sources = False
        for n, line in enumerate(Path(p).read_text(encoding="utf-8").splitlines(), 1):
            if line.strip() == SOURCES_BEGIN:
                in_sources = True
            elif line.strip() == SOURCES_END:
                in_sources = False
            if CREDIT_RE.match(line) or line.strip() == SERVIER_ATTRIBUTION:
                continue
            if in_sources and CITATION_RE.match(line):
                continue
            words = normalize(VERIFY_RE.sub(" ", line))
            if len(words) < SHINGLE:
                continue
            for label, shingles in corpora:
                for s, e in shared_runs(words, shingles):
                    length = e - s
                    run = " ".join(words[s:e])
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
