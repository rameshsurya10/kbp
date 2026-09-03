#!/usr/bin/env python3
"""Cross-book duplicate-content gate. Usage: overlap.py <newManuscriptDir> <priorManuscriptDir>

Compares BODY CHAPTERS ONLY. Front and back matter legitimately repeat across a
series (copyright notice, disclaimers, glossary framing); including them buries
the signal. Excluding them separates legitimate reuse from duplication by ~150x.

Calibrated on real book pairs (2026-08-25), body-only:
    genuinely different books (CodePass B1 vs PressurePass B3) :  0.11%  6-gram,     44 shared 8-grams
    well-built same series    (WeldPass B1 vs B3)              :  0.21%  6-gram,     67 shared 8-grams
    badly-built same series   (PressurePass B1 vs B2)          : 30.93%  6-gram, 28,171 shared 8-grams

Gates are set ~5x above the worst legitimate observation and ~30x below the
failure case, so they are achievable without being permissive.
"""
import re, sys, pathlib

SKIP = ("00-front-matter.md", "99-back-matter.md")
MAX_6GRAM_PCT = 1.00
MAX_SHARED_8GRAMS = 150
FENCE = re.compile("`" * 3 + ".*?" + "`" * 3, re.S)

def norm(d):
    q = pathlib.Path(d)
    # Accept a single .md file OR a directory. Parallel chapter authors gate their
    # own file; the whole-manuscript comparison runs once in the final QA sweep.
    ps = [q] if q.is_file() else [p for p in sorted(q.glob("*.md")) if p.name not in SKIP]
    if not ps:
        sys.exit(f"no body chapters found in {d}")
    t = " ".join(p.read_text() for p in ps)
    t = FENCE.sub(" ", t)
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).split()

def grams(w, n):
    return set(tuple(w[i:i + n]) for i in range(len(w) - n + 1))

def main(new, prior):
    a, b = norm(new), norm(prior)
    ga = grams(a, 6)
    if not ga:
        print("new manuscript has no body text yet - gate vacuous"); return 0
    pct6 = len(ga & grams(b, 6)) / len(ga) * 100
    shared8 = sorted(" ".join(s) for s in (grams(a, 8) & grams(b, 8)))
    ok6 = pct6 <= MAX_6GRAM_PCT
    ok8 = len(shared8) <= MAX_SHARED_8GRAMS
    print(f"6-gram overlap (body) : {pct6:6.2f}%   gate <={MAX_6GRAM_PCT:.2f}%   {'PASS' if ok6 else 'FAIL'}")
    print(f"shared 8-grams (body) : {len(shared8):6}    gate <={MAX_SHARED_8GRAMS}      {'PASS' if ok8 else 'FAIL'}")
    for s in shared8[:10]:
        print("   sample:", s)
    print("RESULT:", "PASS" if (ok6 and ok8) else "FAIL")
    return 0 if (ok6 and ok8) else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
