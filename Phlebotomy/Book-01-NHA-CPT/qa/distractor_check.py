#!/usr/bin/env python3
"""Every math item's key must name the error each distractor represents.
Usage: distractor_check.py <file.md> [...]   (label: LABEL below)

The "Wrong paths" pattern produced the strongest pages in the CodePass books - the
answer key that explains WHY each wrong option is wrong teaches more than the correct
answer does. This gate makes it structural rather than optional.
"""
import re, sys, pathlib

# Phlebotomy Book 1 (Task 2): the house rationale label is "Why not the others:"
# (ITEM-FORMAT.md), NOT the TEAS/HESI "Wrong paths:" -- the sibling label gave a
# 7-word shared run on every rationale ("wrong paths a b and d are").
LABEL = "Why not the others"

KEY  = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$', re.M)
CALC = re.compile(r'[\d,]+(?:\.\d+)?\s*[-+*/x×÷^]\s*[\d,]+')

def main(paths):
    missing, checked = [], 0
    for p in paths:
        name = pathlib.Path(p).name
        txt = pathlib.Path(p).read_text()
        lines = txt.split('\n')
        for i, l in enumerate(lines):
            m = KEY.match(l)
            if not m or not CALC.search(m.group(3)):
                continue          # not a math item
            checked += 1
            window = ' '.join(lines[i:i+3])
            if LABEL not in window:
                missing.append(f"{name}:Q{m.group(1)}")
    print(f"math items checked        : {checked}   gate >0")
    print(f"missing a '{LABEL}' line: {len(missing)}   gate 0")
    for x in missing[:12]: print("   VIOLATION:", x)
    ok = checked > 0 and not missing
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
