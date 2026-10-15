#!/usr/bin/env python3
"""Clear run / repeated-window failures at a merged exam's seam by re-ordering options.

Two exam halves each pass the sequence gates alone, but merging them can create
repeated 4-letter key windows (or a run of 3) across the whole 100. The plan's
rule (Task 12 Step 3): fix by swapping option order inside an item, never by
changing content. This finds the fewest key-letter changes in the SECOND half
that make the whole sequence pass (max run <= 2, no repeated 4-window, every
letter 24-26), then, with --apply, swaps each changed item's keyed option with
the option at its new letter, updates the key line, and relabels and re-sorts
the "Why not the others:" clauses.

Usage: python3 tools/fix_exam_sequence.py manuscript/10-practice-exam-2.md [--apply]
"""
import re
import sys
from pathlib import Path

N, FIXED, LO, HI = 100, 50, 24, 26
KEY = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*', re.M)


def search(cur):
    best = [None, 10 ** 9]
    counts = dict.fromkeys('ABCD', 0)
    wins = set()

    def go(seq, changes):
        i = len(seq)
        if changes >= best[1]:
            return
        if i == N:
            if all(LO <= counts[c] <= HI for c in 'ABCD'):
                best[0], best[1] = seq[:], changes
            return
        opts = [cur[i]] + ([c for c in 'ABCD' if c != cur[i]] if i >= FIXED else [])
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
    path = Path(argv[0])
    text = path.read_text(encoding='utf-8')
    keys = {int(a): b for a, b in KEY.findall(text)}
    cur = [keys[i] for i in range(1, N + 1)]
    target = search(cur)
    if target is None:
        print('no sequence found within the letter-balance limits')
        return 1
    changes = {i + 1: (cur[i], target[i]) for i in range(N) if cur[i] != target[i]}
    print(f'{len(changes)} change(s):', ', '.join(f'Q{q} {o}->{n}' for q, (o, n) in changes.items()))
    if '--apply' in argv and changes:
        lines = text.split('\n')
        for q, (o, n) in changes.items():
            apply(lines, q, o, n)
        path.write_text('\n'.join(lines), encoding='utf-8')
        print('applied; re-run qa/measure.py on the file')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
