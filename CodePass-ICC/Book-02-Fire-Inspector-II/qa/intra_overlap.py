#!/usr/bin/env python3
"""Intra-book duplication between chapters covering DISJOINT sub-topics.
Usage: intra_overlap.py <manuscriptDir>

Nine chapter authors working in parallel from one conventions file can converge on
near-identical scenario phrasing. overlap.py cannot see this - it only compares
Book 2 against Book 1.

Only DOMAIN chapters are gated. Chapters that are *designed* to re-cover material
(mixed reviews, the two simulated exams, the calc workshop drawing on the building
file) legitimately overlap; gating them measures the architecture, not duplication.
Book 1 calibration: every domain-vs-domain pair sits under 4%, while its
mixed-review pairs reach 28.6% - which is why those are excluded, not why the gate
should be loosened.
"""
import re, sys, pathlib, itertools

# chapters covering disjoint sub-topics - these must NOT resemble each other
DOMAIN = re.compile(r"^(0[3-9]|1[0-9])-domain|^0[3-9]-")
EXCLUDE = re.compile(r"mixed-review|sim-exam|front-matter|back-matter|flashcards|"
                     r"practice-building-file|calc-workshop|navigation-maps|"
                     r"exam-decoded|evaluation-mindset")
MAX_PCT = 4.0
FENCE = re.compile("`" * 3 + ".*?" + "`" * 3, re.S)

def words(p):
    t = FENCE.sub(" ", p.read_text())
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).split()

def grams(w, n=6):
    return set(tuple(w[i:i + n]) for i in range(len(w) - n + 1))

def main(d):
    ps = [p for p in sorted(pathlib.Path(d).glob("*.md"))
          if DOMAIN.match(p.name) and not EXCLUDE.search(p.name)]
    g = {p.name: grams(words(p)) for p in ps}
    g = {k: v for k, v in g.items() if len(v) >= 200}
    pairs = list(itertools.combinations(sorted(g), 2))
    worst, fails = 0.0, []
    for a, b in pairs:
        pct = len(g[a] & g[b]) / min(len(g[a]), len(g[b])) * 100
        worst = max(worst, pct)
        if pct > MAX_PCT:
            fails.append(f"{a} <-> {b}: {pct:.2f}%")
    print(f"domain chapters gated : {len(g)}  ({', '.join(sorted(g))})")
    print(f"pairs compared        : {len(pairs)}")
    print(f"worst pair overlap    : {worst:.2f}%   gate <={MAX_PCT:.1f}%")
    for f in fails:
        print("   VIOLATION:", f)
    print("RESULT:", "FAIL" if fails else "PASS")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
