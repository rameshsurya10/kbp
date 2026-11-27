#!/usr/bin/env python3
"""Intra-book duplication between chapters covering DISJOINT sub-topics.
Usage: intra_overlap.py <manuscriptDir | file.md ...>

Nine chapter authors working in parallel from one conventions file can converge on
near-identical scenario phrasing. Nothing else in the harness can see this.

Only TEACHING chapters are gated. Chapters *designed* to re-cover material (the
diagnostic, the two practice tests) legitimately overlap the chapters they sample
from; gating those measures the architecture, not duplication.

Calibration (measured, not guessed): unrelated books share 0.11% of 6-grams; a
well-built series 0.21%; a badly-built one 30.93%. Within a single book, the
worst CodePass domain pair sat under 4%, so 4% is the ceiling here too.

This gate reports how many chapters and pairs it actually compared, and FAILS on
zero. An earlier version accepted only CodePass's "NN-domain*" filenames and
silently gated nothing on this book while printing PASS -- a gate that measures
nothing is worse than no gate, because it is believed.
"""
import re, sys, pathlib, itertools

# Chapters that re-cover other chapters' material by design.
EXCLUDE = re.compile(r"front-matter|back-matter|flashcards|decoded|diagnostic|"
                     r"practice-test|practice-exam|sim-exam|mock-exam|mixed-review|navigation-maps|"
                     r"practice-building-file|calc-workshop|evaluation-mindset")
MAX_PCT = 4.0
MIN_GRAMS = 200
FENCE = re.compile("`" * 3 + ".*?" + "`" * 3, re.S)

def words(p):
    t = FENCE.sub(" ", p.read_text())
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).split()

def grams(w, n=6):
    return set(tuple(w[i:i + n]) for i in range(len(w) - n + 1))

def collect(args):
    ps = []
    for a in args:
        q = pathlib.Path(a)
        ps.extend(sorted(q.glob("*.md")) if q.is_dir() else [q])
    return [p for p in ps if p.suffix == ".md" and not EXCLUDE.search(p.name)]

def main(args):
    ps = collect(args)
    g = {p.name: grams(words(p)) for p in ps}
    skipped = sorted(k for k, v in g.items() if len(v) < MIN_GRAMS)
    g = {k: v for k, v in g.items() if len(v) >= MIN_GRAMS}
    pairs = list(itertools.combinations(sorted(g), 2))
    worst, worst_pair, fails = 0.0, "-", []
    for a, b in pairs:
        pct = len(g[a] & g[b]) / min(len(g[a]), len(g[b])) * 100
        if pct > worst:
            worst, worst_pair = pct, f"{a} <-> {b}"
        if pct > MAX_PCT:
            fails.append(f"{a} <-> {b}: {pct:.2f}%")
    print(f"teaching chapters gated : {len(g)}   gate >1")
    for k in sorted(g):
        print(f"    {k}")
    if skipped:
        print(f"  too short to compare  : {', '.join(skipped)}")
    print(f"pairs compared          : {len(pairs)}   gate >0")
    print(f"worst pair overlap      : {worst:.2f}%   gate <={MAX_PCT:.1f}%   ({worst_pair})")
    for f in fails:
        print("   VIOLATION:", f)
    passed = len(pairs) > 0 and not fails
    print("RESULT:", "PASS" if passed else "FAIL")
    return 0 if passed else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["manuscript"]))
