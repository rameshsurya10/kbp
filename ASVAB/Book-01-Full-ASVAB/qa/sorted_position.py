#!/usr/bin/env python3
"""Sorted-position bias on numeric items. Usage: sorted_position.py <file.md ...>

Ordering numeric options ascending removes one tell (an unsorted set makes the odd value
obvious) but creates another: if the correct answer disproportionately sits at the same
RANK in the sorted order, "always take the second-smallest" beats chance without reading
the question. measure.py cannot see this -- it only counts A/B/C/D letters, and on a sorted
set the letter IS the rank, so a book can show perfect 25/25/25/25 letter balance and still
be gameable this way.

Found in Practice Test 2 drafting: its Arithmetic Reasoning section had 17 of 30 keys at
sorted position 2 (57%). Letters were balanced; the rank was not.

Gate: a rank is flagged only when its over-representation is statistically real --
one-tailed binomial P(X >= k | n, p=0.25) < 0.01. A raw percentage ceiling does not work
here: sections hold as few as 8 numeric items, where 3 of 8 (37.5%) is entirely ordinary
noise (p=0.32). Applying a flat 35% ceiling to this book produced 7 false alarms and 1
real finding, so the percentage is reported for the reader and the p-value decides.
"""
import re, sys, pathlib
from math import comb
from collections import Counter

ALPHA = 0.01

def tail(k, n, p=0.25):
    """P(X >= k) for Binomial(n, p) -- exact, no dependency."""
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))

STEM = re.compile(r'^\*\*Q(\d+)\.\*\*')
OPT  = re.compile(r'^([A-D])\.\s+(.*)$')
KEY  = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*', re.M)
SEC  = re.compile(r'^##+\s+(.*)$')
# A numeric option is one whose text is essentially a single number, optionally with a unit
# or currency mark. "3/4" and "(0, -6)" are not single numbers and are excluded.
NUMOPT = re.compile(r'^[\$]?\s*(-?[\d,]+(?:\.\d+)?)\s*[a-zA-Z%°/]*\.?$')
MIN_N = 8

def parse(text):
    lines = text.split('\n')
    starts = [(i, m.group(1)) for i, l in enumerate(lines) for m in [STEM.match(l)] if m]
    sec_at, cur = {}, "(top)"
    for i, l in enumerate(lines):
        m = SEC.match(l)
        if m: cur = m.group(1).strip()
        sec_at[i] = cur
    out = {}
    for idx, (i, q) in enumerate(starts):
        end = starts[idx+1][0] if idx+1 < len(starts) else len(lines)
        opts = {}
        for l in lines[i:end]:
            o = OPT.match(l)
            if o and o.group(1) not in opts:
                opts[o.group(1)] = o.group(2).strip()
        out[q] = (opts, sec_at[i])
    return out, dict(KEY.findall(text))

def main(paths):
    fails, any_numeric = [], 0
    for p in paths:
        name = pathlib.Path(p).name
        qs, keys = parse(pathlib.Path(p).read_text())
        per_sec = {}
        for q, letter in keys.items():
            opts, sec = qs.get(q, ({}, "?"))
            if len(opts) != 4 or letter not in opts:
                continue
            vals = {}
            for L, t in opts.items():
                m = NUMOPT.match(t)
                if not m: break
                vals[L] = float(m.group(1).replace(',', ''))
            if len(vals) != 4 or len(set(vals.values())) != 4:
                continue          # not a clean numeric set
            rank = sorted(vals, key=lambda L: vals[L]).index(letter) + 1
            per_sec.setdefault(sec, Counter())[rank] += 1
            per_sec.setdefault("__file__", Counter())[rank] += 1
        for sec, c in sorted(per_sec.items()):
            n = sum(c.values())
            any_numeric += n if sec == "__file__" else 0
            if n < MIN_N:
                continue          # too few for the test to say anything
            worst_rank, worst_n = c.most_common(1)[0]
            pct, pv = worst_n / n * 100, tail(worst_n, n)
            label = name if sec == "__file__" else f"{name} :: {sec}"
            flag = "  <-- REAL" if pv < ALPHA else ""
            print(f"  {pct:5.1f}%  rank {worst_rank} of 4   n={n:3}  p={pv:.4f}   {label}{flag}")
            if pv < ALPHA:
                fails.append(f"{label}: rank {worst_rank} holds {worst_n}/{n} = {pct:.1f}% (p={pv:.4f})")
    print(f"numeric item sets examined : {any_numeric}   gate >0")
    print(f"flagged when               : P(X >= k | n, 0.25) < {ALPHA}")
    for f in fails:
        print("   VIOLATION:", f)
    passed = any_numeric > 0 and not fails
    print("RESULT:", "PASS" if passed else "FAIL")
    return 0 if passed else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
