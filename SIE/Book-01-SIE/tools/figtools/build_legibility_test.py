#!/usr/bin/env python3
"""Regenerate figures/_legibility-test.html: every figure at its placed size
on an 8.5x11 page, with its credit line, so qa/fig_credit_check.py and a
300-dpi print render can check it.

SIE prints original code-drawn SVGs only, each placed at its design width
from figures/design-widths.json.

Usage: python3 tools/figtools/build_legibility_test.py   (from the book root)
"""
import json
import pathlib

BOOK = pathlib.Path(__file__).resolve().parents[2]
FIG = BOOK / 'figures'
# Design widths live in figures/design-widths.json (shared with qa/fig_width_check.py).
DESIGN = json.loads((FIG / 'design-widths.json').read_text())['widths_in']
SVG_WIDTH_IN = {k: v for k, v in DESIGN.items() if k.endswith('.svg')}


def main():
    parts = ['''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>SIE Book 1 -- figure legibility test (NOT part of manuscript)</title>
<style>
  @page { size: 8.5in 11in; margin: 0.75in; }
  body { font-family: "Times New Roman", "Tinos", "Liberation Serif", Times, serif; color: #1A1A1A; }
  h1 { font-size: 13pt; border-bottom: 1px solid #999; }
  .fig { page-break-inside: avoid; page-break-after: always; }
  .fig img { display: block; }
  .cap { font-size: 9pt; color: #555; margin-top: 2pt; }
</style>
</head>
<body>
<h1>Figure legibility test -- 7pt floor, placed at design width, greyscale only</h1>
''']
    for f, wi in SVG_WIDTH_IN.items():
        parts.append(f'''<div class="fig"><img src="src/{f}" style="width:{wi}in">
*Figure: original illustration by the author.*
<div class="cap">{f} -- {wi}in (vector)</div></div>
''')
    parts.append('</body>\n</html>\n')
    out = FIG / '_legibility-test.html'
    out.write_text(''.join(parts))
    print('wrote', out)


if __name__ == '__main__':
    main()
