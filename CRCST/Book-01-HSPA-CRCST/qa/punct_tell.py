#!/usr/bin/env python3
"""punct_tell.py — flags any item where the keyed option is the ONLY option
ending in a period, or the ONLY option NOT ending in one. Either asymmetry
gives the correct answer away before a test-taker reads a word of it (the
same class of tell as the length/absolute-word gates in measure.py and
absolutes.py). A 2-2 split (two options end in a period, two don't) is not
flagged — no option is uniquely different there. Gate: 0 findings."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from measure import parse


def main(argv):
    bad = 0
    for p in argv:
        qs, keys = parse(pathlib.Path(p).read_text())
        for n, q in sorted(qs.items()):
            key = keys.get(n)
            opts = q['opts']
            if key not in opts or set(opts) != set('ABCD'):
                continue  # measure.py's own structural gate reports these separately
            ends = {L: txt.rstrip().endswith('.') for L, txt in opts.items()}
            count = sum(ends.values())
            if count == 1 and ends[key]:
                print(f"{pathlib.Path(p).name}:Q{n}: keyed {key} is the ONLY option ending in '.'")
                bad += 1
            elif count == 3 and not ends[key]:
                print(f"{pathlib.Path(p).name}:Q{n}: keyed {key} is the ONLY option NOT ending in '.'")
                bad += 1
    print(f"punct_tell: {bad} finding(s)")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
