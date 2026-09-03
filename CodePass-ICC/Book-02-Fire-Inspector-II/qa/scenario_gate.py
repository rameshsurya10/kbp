#!/usr/bin/env python3
"""Every practice item must present a scenario with a defect. Usage: scenario_gate.py <file.md> [...]"""
import re, sys, pathlib
STEM = re.compile(r'^\*\*Q(\d+)\.\*\*\s*(.*)$')
# a scenario names a place/actor and a situation; lookup items just ask "where/which section"
LOOKUP = re.compile(r'^(which section|where (in|does)|what chapter|which chapter|which table)', re.I)
# Calibrated from Book 1's stem distribution (n=685: min 15, p10 24, median 32, p90 40).
# Book 1 is a lookup book; Book 2's scenario items must beat its median.
MIN_WORDS = 30
def stems_of(text):
    """Yield (num, full_stem). Joins wrapped continuation lines - an earlier version read
    only the first physical line, so a wrapped stem was measured truncated and reported as
    'too thin' when it was not."""
    lines, out = text.split('\n'), []
    for i, l in enumerate(lines):
        m = STEM.match(l)
        if not m:
            continue
        parts = [m.group(2).strip()]
        for nxt in lines[i + 1:]:
            s = nxt.strip()
            if not s or s.startswith(('**', '#', '|', '>')) or re.match(r'^[A-D]\.\s', s):
                break
            parts.append(s)
        out.append((m.group(1), ' '.join(parts)))
    return out

fails = []
for p in sys.argv[1:]:
    for n, stem in stems_of(pathlib.Path(p).read_text()):
        words = len(stem.split())
        if LOOKUP.match(stem.strip()) or words < MIN_WORDS:
            fails.append(f"{pathlib.Path(p).name}:Q{n} ({words}w) {stem[:70]}")
print(f"lookup-only / too-thin stems: {len(fails)}   gate 0")
for f in fails[:15]: print("   VIOLATION:", f)
print("RESULT:", "FAIL" if fails else "PASS")
sys.exit(1 if fails else 0)
