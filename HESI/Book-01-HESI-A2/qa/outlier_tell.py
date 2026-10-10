#!/usr/bin/env python3
"""outlier_tell.py — flags any item where one option's leading numeric value
is >= 5x or <= 1/5x the median of the OTHER three options, and that option is
NOT the keyed answer. A wildly out-of-scale option that is never correct
teaches a test-wise reader "the extreme one is always wrong" -- the same
class of positional/magnitude giveaway as the length-tell gate in
measure.py and the asymmetric-punctuation gate in punct_tell.py.

Per item, this parses the leading numeric value of each option (the first
number token in the option's text, so "$1,620" -> 1620, "1/3 (0.33)" -> 1,
"228%" -> 228). For each non-keyed option, it computes the median of the
OTHER three options' values and flags that option if its own value is at
least 5x the median or at most 1/5x the median. A flagged option that IS
the key is never reported -- a large or small correct answer is not a tell,
only a large or small WRONG one that a test-taker could learn to eliminate
on sight is.

It also reports, among the flagged items only, how often the key sits at
each letter (A/B/C/D) -- a secondary diagnostic that surfaces a fix that
"solved" the magnitude tell by concentrating it at one position (e.g. every
outlier landing at D) rather than removing it. This distribution is
informational; the pass/fail gate is 0 findings.

Per-item exemption (controller ruling, progress.md, Task 5 carry-forward):
an item whose block -- from its **Qn.** stem line up to the next stem --
contains the exact marker <!-- OUTLIER-OK: table-lookup --> is skipped. Use it
ONLY on a TABLE-LOOKUP item whose four options are all values shown in the
displayed table, where the spread is the table's own and not a tell. Put the
marker after the item's stem (e.g. beside its TAG line), never before it, or
it lands in the previous item's block. Exempted items are counted and listed
in the output so a reviewer can check each one.

Usage: outlier_tell.py <file.md> [...]
Gate: 0 findings.
"""
import re, sys, pathlib, statistics, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from measure import parse

LEAD_NUM = re.compile(r'-?[\d,]+(?:\.\d+)?')
STEM_LINE = re.compile(r'^\*\*Q(\d+)\.\*\*', re.M)
EXEMPT_MARKER = '<!-- OUTLIER-OK: table-lookup -->'


def exempt_items(text):
    """Q-numbers whose item block (stem line to the next stem) carries the
    table-lookup exemption marker."""
    starts = [(m.start(), int(m.group(1))) for m in STEM_LINE.finditer(text)]
    out = set()
    for i, (pos, n) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
        if EXEMPT_MARKER in text[pos:end]:
            out.add(n)
    return out


def leading_value(text):
    """The first number token in an option's text, as a float, or None if
    the option has no leading numeric value at all (a purely textual
    option, e.g. a category name) -- such an option is out of scope for a
    magnitude comparison and the whole item is skipped."""
    m = LEAD_NUM.search(text)
    if not m:
        return None
    try:
        return float(m.group(0).replace(',', ''))
    except ValueError:
        return None


def main(argv):
    bad = 0
    key_letter_counts = collections.Counter()
    exempted = []
    for p in argv:
        name = pathlib.Path(p).name
        text = pathlib.Path(p).read_text()
        qs, keys = parse(text)
        skip = exempt_items(text)
        for n, q in sorted(qs.items()):
            if n in skip:
                exempted.append(f"{name}:Q{n}")
                continue
            key = keys.get(n)
            opts = q['opts']
            if key not in opts or set(opts) != set('ABCD'):
                continue  # measure.py's own structural gate reports these separately
            values = {L: leading_value(t) for L, t in opts.items()}
            if any(v is None for v in values.values()):
                continue  # not a numeric-option item (e.g. a lowest-terms ratio question)
            flagged_this_item = False
            for L in 'ABCD':
                if L == key:
                    continue
                others = [v for M, v in values.items() if M != L]
                med = statistics.median(others)
                if med == 0:
                    continue
                ratio = values[L] / med
                if ratio >= 5 or ratio <= 0.2:
                    print(f"{name}:Q{n}: option {L} {opts[L]!r} is {ratio:.2f}x "
                          f"the median of the other three options ({med:g}) "
                          f"and is not the key")
                    bad += 1
                    flagged_this_item = True
            if flagged_this_item:
                key_letter_counts[key] += 1
    print(f"outlier_tell: {bad} finding(s)")
    print(f"  table-lookup exempt items: {len(exempted)} {exempted}")
    if key_letter_counts:
        total = sum(key_letter_counts.values())
        dist = "  ".join(f"{L}={key_letter_counts.get(L, 0)}" for L in 'ABCD')
        print(f"  key letter among {total} flagged item(s): {dist}")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
