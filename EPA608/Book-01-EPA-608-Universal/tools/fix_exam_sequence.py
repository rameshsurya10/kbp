#!/usr/bin/env python3
"""Clear run / repeated-window failures at a merged exam's seam by re-ordering options.

Two exam halves each pass the sequence gates alone, but merging them can create
repeated 4-letter key windows (or a run of 3) across the whole exam. The rule:
fix by swapping option order inside an item, never by changing content. This
finds the fewest key-letter changes AFTER the first --fixed items (the second
half) that make the whole sequence pass (max run <= 2, no repeated 4-window,
every letter between --lo and --hi), then, with --apply, swaps each changed
item's keyed option with the option at its new letter, updates the key line,
and relabels and re-sorts the "Why not the others:" clauses.

The defaults are the EPA608 values (100 items, the Core lane Q1-25 fixed, each
letter 24-26 times; ported 2026-11-12 from CRCST Book 1). Option swaps never move
an item between sections, so the section ranges (Q1-25 Core ...) are unaffected.
Items whose four options are all numbers (pressures, vacuum levels, leak-rate
percents, pounds of charge, temperatures, days, years...) are frozen
automatically: their options stay in
ascending order (ITEM-FORMAT 1b), so their key letter never changes.

Usage: python3 tools/fix_exam_sequence.py manuscript/13-practice-exam-2.md \
           [--n 100 --fixed 25 --lo 24 --hi 26] [--freeze 3,17] [--apply]
"""
import argparse
import re
import sys
from pathlib import Path

KEY = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*', re.M)


def parse_args(argv):
    ap = argparse.ArgumentParser(description="Clear seam run/window failures by option swaps.")
    ap.add_argument("path", type=Path)
    ap.add_argument("--n", type=int, default=100, help="items in the exam (default 100)")
    ap.add_argument("--fixed", type=int, default=25, help="leading items never changed (default 25 = the Core lane)")
    ap.add_argument("--lo", type=int, default=24, help="minimum count per key letter (default 24)")
    ap.add_argument("--hi", type=int, default=26, help="maximum count per key letter (default 26)")
    ap.add_argument("--apply", action="store_true", help="write the option swaps to the file")
    ap.add_argument("--freeze", type=lambda v: {int(x) for x in v.split(",") if x}, default=set(),
                    help="comma list of item numbers never changed (all-numeric items are frozen automatically)")
    return ap.parse_args(argv)


def search(cur, N, FIXED, LO, HI, frozen=frozenset(), budget=2_000_000):
    # Branch-and-bound for the fewest swaps; when many windows collide the tree explodes,
    # so stop after `budget` nodes and keep the best answer found so far.
    best = [None, 10 ** 9]
    counts = dict.fromkeys('ABCD', 0)
    wins = set()
    nodes = [0]

    def go(seq, changes):
        i = len(seq)
        nodes[0] += 1
        if changes >= best[1] or (nodes[0] > budget and best[0] is not None):
            return
        if i == N:
            if all(LO <= counts[c] <= HI for c in 'ABCD'):
                best[0], best[1] = seq[:], changes
            return
        opts = [cur[i]] + ([c for c in 'ABCD' if c != cur[i]] if i >= FIXED and (i + 1) not in frozen else [])
        for c in opts:
            seq.append(c)
            w = tuple(seq[-4:]) if len(seq) >= 4 else None
            run3 = len(seq) >= 3 and seq[-1] == seq[-2] == seq[-3]
            if not run3 and (w is None or w not in wins):
                if w:
                    wins.add(w)
                counts[c] += 1
                go(seq, changes + (c != cur[i]))
                counts[c] -= 1
                if w:
                    wins.discard(w)
            seq.pop()

    go([], 0)
    return best[0]


# A number with an optional unit: "500 microns", "10 inches of Hg", "25 lb", "30%", "130 \u00b0F",
# "30 days", "3 years"; the earlier books' clinical units are kept (harmless) for shared fixtures.
UNITS = (r"%|percent|% RH|psig?|psia|microns?|inches of (?:Hg|mercury)|in\.? ?Hg|mm Hg absolute|ppm|ACH|air changes(?: per hour)?|Pa|feet|ft|pounds?|ounces?|"
         r"mg|mcg|g|kg|lbs?|oz|mL|ml|L|cc|units?|IU|mEq|gtts?|drops?|tablets?|tabs?|capsules?|caps?|tsp|tbsp|"
         r"in(?:ches)?|cm|mm|°F|°C|F|C|mm ?Hg|bpm|beats/min(?:ute)?|breaths/min(?:ute)?|gauge|G|degrees?|°|"
         r"seconds?|minutes?|min|hours?|hrs?|days?|business days|weeks?|months?|years?|times|inversions?|refills?")
NUMERIC_OPT = re.compile(rf"^\$?-?[\d,]*\.?\d+(?:/\d+)?\s*(?:{UNITS})?(?:\s*(?:per|/)\s*(?:{UNITS}))?$", re.I)


def numeric_items(text):
    """Item numbers whose four options are all numbers (these must stay in ascending order)."""
    out, q, opts = set(), None, []
    for line in text.split('\n'):
        m = re.match(r'^\*\*Q(\d+)\.\*\*', line)
        if m:
            q, opts = int(m.group(1)), []
            continue
        m = re.match(r'^([A-D])\.\s+(.*)$', line)
        if m and q is not None and len(opts) < 4:
            opts.append(m.group(2).strip())
            if len(opts) == 4 and all(NUMERIC_OPT.match(o) for o in opts):
                out.add(q)
    return out


def apply(lines, q, old, new):
    s = next(i for i, l in enumerate(lines) if l.startswith(f'**Q{q}.**'))
    k = next(i for i in range(s, len(lines)) if lines[i].startswith(f'**Q{q}:'))
    pos = {lines[i][0]: i for i in range(s, k) if re.match(r'^[A-D]\. ', lines[i])}
    a, b = pos[old], pos[new]
    ta, tb = lines[a][3:], lines[b][3:]
    lines[a], lines[b] = f'{old}. {tb}', f'{new}. {ta}'
    line = lines[k].replace(f'**Q{q}: {old}**', f'**Q{q}: {new}**', 1)
    head, tail = line.split('Why not the others: ', 1)
    clauses = [c.rstrip('.') for c in tail.split('; ')]
    letters = [c[0] for c in clauses]
    if len(clauses) != 3 or new not in letters or old in letters or not all(re.match(r'^[A-D] ', c) for c in clauses):
        raise SystemExit(f'Q{q}: rationale clauses not in the expected "A …; B …; C …" form: {letters}')
    clauses = sorted((old + c[1:]) if c[0] == new else c for c in clauses)
    lines[k] = head + 'Why not the others: ' + '; '.join(clauses) + '.'


def main(argv):
    a = parse_args(argv)
    path, N = a.path, a.n
    text = path.read_text(encoding='utf-8')
    keys = {int(q): k for q, k in KEY.findall(text)}
    if sorted(keys) != list(range(1, N + 1)):
        print(f'expected keys for Q1..Q{N}, found {len(keys)}')
        return 1
    cur = [keys[i] for i in range(1, N + 1)]
    # Numeric options stay ascending (ITEM-FORMAT 1b), so an all-numeric item is never re-lettered.
    frozen = set(a.freeze) | numeric_items(text)
    target = search(cur, N, a.fixed, a.lo, a.hi, frozen)
    if target is None:
        print('no sequence found within the letter-balance limits')
        return 1
    changes = {i + 1: (cur[i], target[i]) for i in range(N) if cur[i] != target[i]}
    print(f'{len(changes)} change(s):', ', '.join(f'Q{q} {o}->{n}' for q, (o, n) in changes.items()))
    if a.apply and changes:
        lines = text.split('\n')
        for q, (o, n) in changes.items():
            apply(lines, q, o, n)
        path.write_text('\n'.join(lines), encoding='utf-8')
        print('applied; re-run qa/measure.py on the file')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
