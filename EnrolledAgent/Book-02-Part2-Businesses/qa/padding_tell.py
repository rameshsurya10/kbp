#!/usr/bin/env python3
"""padding_tell.py — flags any option whose leading numeric value carries an
artificial trailing zero after the decimal point (e.g. "24.0", "$0.250",
"0.8750"), EXCEPT a currency amount written to exactly two decimal places
(e.g. "$16.20" is natural -- money is conventionally shown to the cent, so a
trailing zero there is not padding, it is how prices are written).

Controller ruling (fix round 2, N-1): fixing the length-tell gate by padding
a distractor's decimal precision created a new, worse tell -- across the
chapter, 41 options carried a padded trailing zero and only 4 of those were
ever the key (all 4 in a same-format-everywhere money item, not a genuine
counter-example). A test-wise reader learns "the number with the odd extra
zero is always wrong." This gate makes that unrecoverable: every number in
the manuscript must be written the way it is naturally written, and no
option's precision may come from padding rather than from the value itself.

Usage: padding_tell.py <file.md> [...]
Gate: 0 findings.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from measure import parse

# Group 1: a leading "$" if present. Group 2: the decimal number itself
# (commas allowed in the integer part, at least one digit after the point).
LEAD = re.compile(r'(\$?)(-?[\d,]+\.\d+)')


def is_padded(dollar, num):
    """True if `num` (with optional leading `dollar` sign) carries a
    trailing decimal zero that is not natural two-decimal-place currency."""
    if not num.endswith('0'):
        return False
    decimals = num.split('.', 1)[1]
    if dollar == '$' and len(decimals) == 2:
        return False  # e.g. "$16.20" -- ordinary currency, not padding
    return True


def main(argv):
    bad = 0
    for p in argv:
        name = pathlib.Path(p).name
        qs, keys = parse(pathlib.Path(p).read_text())
        for n, q in sorted(qs.items()):
            for L in 'ABCD':
                text = q['opts'].get(L)
                if text is None:
                    continue
                m = LEAD.search(text)
                if not m:
                    continue
                dollar, num = m.groups()
                if is_padded(dollar, num):
                    print(f"{name}:Q{n}: option {L} {text!r} has a padded trailing zero")
                    bad += 1
    print(f"padding_tell: {bad} finding(s)")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
