"""Originality gate: compare the new manuscript against our live CWI books.

For each new chapter it reports
  * overlap %  — share of its word 8-grams that also appear anywhere in the reference books
  * longest shared run — the longest stretch of consecutive words found verbatim in a reference
and FAILS the chapter if either crosses the limits below.

Usage:  python3 tools/similarity.py [manuscript/ch04-symbols.md ...]
        (no arguments = every .md under manuscript/)
Exit code 1 if any chapter fails.
"""
import re
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
KBP = BOOK.parent.parent
REFERENCE_DIRS = [
    KBP / "WeldPass-CWI" / "Book-01-Fundamentals" / "manuscript",
    KBP / "WeldPass-CWI" / "Book-02-Practical" / "manuscript",
    KBP / "WeldPass-CWI" / "Book-03-CodeNav" / "manuscript",
    KBP / "CWI-Complete" / "manuscript",
    KBP / "BrotherBooks" / "CWI-Fundamentals-Illustrated" / "manuscript",  # series Book 1: no repeats
]
N = 8                    # shingle size (words)
MAX_OVERLAP = 2.0        # % of a chapter's 8-grams allowed to appear in the references
MAX_RUN = 14             # longest allowed verbatim run (words)


def words(text):
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)        # images
    text = re.sub(r"\[VERIFY:[^\]]*\]", " ", text)
    text = re.sub(r"[*_#>`|]", " ", text)
    return re.findall(r"[a-z0-9]+(?:['’][a-z]+)?", text.lower())


def shingles(ws):
    return {tuple(ws[i:i + N]) for i in range(len(ws) - N + 1)}


def load_reference():
    ref = set()
    files = [p for d in REFERENCE_DIRS if d.is_dir() for p in d.rglob("*.md")]
    for p in files:
        ref |= shingles(words(p.read_text(encoding="utf-8", errors="ignore")))
    return ref, len(files)


def runs(ws, ref):
    """Yield (start, length) of maximal runs whose every 8-gram is in the reference."""
    hit = [tuple(ws[i:i + N]) in ref for i in range(len(ws) - N + 1)]
    i = 0
    while i < len(hit):
        if hit[i]:
            j = i
            while j + 1 < len(hit) and hit[j + 1]:
                j += 1
            yield i, (j - i) + N
            i = j + 1
        else:
            i += 1


def check(path, ref):
    ws = words(path.read_text(encoding="utf-8"))
    sh = [tuple(ws[i:i + N]) for i in range(len(ws) - N + 1)]
    if not sh:
        return True, f"{path.name}: empty"
    pct = 100 * sum(s in ref for s in sh) / len(sh)
    rr = sorted(runs(ws, ref), key=lambda r: -r[1])
    longest = rr[0][1] if rr else 0
    ok = pct <= MAX_OVERLAP and longest <= MAX_RUN
    lines = [f"{'PASS' if ok else 'FAIL'}  {path.relative_to(BOOK) if path.is_relative_to(BOOK) else path.name}  words={len(ws)}  "
             f"overlap={pct:.2f}%  longest_run={longest}"]
    for s, n in rr[:5]:
        if n > 10:
            lines.append(f"      {n:>3} words: \"{' '.join(ws[s:s + n])}\"")
    return ok, "\n".join(lines)


def main():
    targets = [Path(a) for a in sys.argv[1:]] or sorted((BOOK / "manuscript").rglob("*.md"))
    ref, nfiles = load_reference()
    print(f"Reference: {nfiles} files, {len(ref):,} distinct {N}-grams. "
          f"Limits: overlap <= {MAX_OVERLAP}%, run <= {MAX_RUN} words.\n")
    results = [check(p.resolve(), ref) for p in targets]
    for _, line in results:
        print(line)
    bad = sum(not ok for ok, _ in results)
    print(f"\n{len(results) - bad} pass, {bad} fail")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
