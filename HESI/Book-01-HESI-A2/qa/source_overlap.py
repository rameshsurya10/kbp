"""Copyright gate: flag manuscript wording that tracks the OpenStax reference text.

OpenStax Anatomy and Physiology 2e, Biology 2e and Chemistry 2e are CC BY-NC-SA
(NonCommercial), so none of their wording may appear in this paid book. They are
used only as a fact-check reference. This gate compares every manuscript line
with the cached OpenStax text in tools/refcache/ (a reference corpus that is
never built into the book).

Method:
  - normalize both texts: lowercase, strip punctuation, collapse whitespace;
    [VERIFY ...] tags are removed from manuscript lines first;
  - build 8-word shingles of the reference corpus;
  - for each manuscript line, mark every 8-word window found in the corpus and
    chain overlapping windows into maximal shared runs;
  - FAIL on any shared run of THRESHOLD (12) or more words, printing
    file:line and the run. Runs of NEAR (10-11) words are listed as warnings
    with --near, for a human paraphrase check.

--ref DIR (repeatable; NO-TEAS-REUSE rule): also treat every .md file under
DIR as a reference corpus, with HTML comments and [VERIFY ...] tags stripped
first, e.g. --ref ../../TEAS/Book-01-TEAS7/manuscript so no 12+-word run of
the sibling TEAS book's wording is reused here. Same shingle / gap-merge /
threshold rules; each finding names the corpus it matched.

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
# Mandated figure-credit lines (CONVENTIONS §9) are licence text both books must print verbatim.
CREDIT_RE = re.compile(r"^\*Figure:.*\*\s*$", re.MULTILINE)
# The back-matter attribution sentence that CONVENTIONS 9a requires verbatim
# (Servier's own citation wording). Only this exact line is exempt; any other
# wording on the credits page is still compared.
SERVIER_ATTRIBUTION = (
    "Image(s) provided by Servier Medical Art (https://smart.servier.com), "
    "licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)."
)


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
        for n, line in enumerate(Path(p).read_text(encoding="utf-8").splitlines(), 1):
            if CREDIT_RE.match(line) or line.strip() == SERVIER_ATTRIBUTION:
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
    corpora = [("OpenStax", corpus_shingles(a.corpus))]
    corpora += [(f"ref {r}", ref_shingles(r)) for r in a.ref]
    return 1 if scan(a.files, corpora, a.near) else 0


if __name__ == "__main__":
    sys.exit(main())
