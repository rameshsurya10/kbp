#!/usr/bin/env python3
"""table_guard.py — block Markdown tables shaped like NEC tables (copyright)."""
import re, sys, pathlib

# Explicit size markers: AWG, kcmil, wire size, conductor size, trade size
SIZE = re.compile(r'\b(?:AWG|kcmil|wire\s+size|conductor\s+size|trade\s+size)\b', re.I)
# Temperature ratings: 60°C, 75°C, etc., or Fahrenheit
TEMP = re.compile(r'\d{2}\s*°\s*[CF]')
# NEC-specific keywords that indicate copyright-protected tables
WORDS = re.compile(r'ampacit|volume allowance|free space|conductor properties|full-load current|demand factor', re.I)
# Conduit/tubing fill tables: contain "fill" and/or area in square inches
FILL_AREA = re.compile(r'\b(?:fill|in²|in\.²|mm²)\b', re.I)

def main(files):
    bad = 0
    for f in files:
        name = pathlib.Path(f).name
        for i, line in enumerate(pathlib.Path(f).read_text().splitlines(), 1):
            s = line.strip()
            if not (s.startswith('|') and s.endswith('|')) or set(s) <= set('|-: '):
                continue
            # Flag tables that match NEC patterns:
            # 1. Size marker (AWG, kcmil, wire size, trade size) + temperature (°C or °F)
            if SIZE.search(s) and TEMP.search(s):
                print(f"{name}:{i}: NEC-shaped table header"); bad += 1
            # 2. Size marker + fill/area (conduit fill tables like Chapter 9 Table 1)
            elif SIZE.search(s) and FILL_AREA.search(s):
                print(f"{name}:{i}: NEC-shaped table header"); bad += 1
            # 3. Specific NEC keywords (ampacity, volume allowance, etc.)
            elif WORDS.search(s):
                print(f"{name}:{i}: NEC-shaped table header"); bad += 1
    print(f"table_guard: {bad} finding(s)")
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
