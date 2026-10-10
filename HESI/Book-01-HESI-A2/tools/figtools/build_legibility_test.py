#!/usr/bin/env python3
"""Regenerate figures/_legibility-test.html: every figure at its placed size
on an 8.5x11 page, with its credit line, so qa/fig_credit_check.py and a
300-dpi print render can check it.

Placed width for a raster = min(6.9in text width, 9.0in page height * w/h,
w/200) -- the last term guarantees >= 200 true ppi (never upsampled).
Credit lines come from the `modified` column of figures/SOURCES.md, so the
page can never disagree with the provenance table.

Usage: python3 tools/figtools/build_legibility_test.py   (from the book root)
"""
import pathlib
import re
from PIL import Image

BOOK = pathlib.Path(__file__).resolve().parents[2]
FIG = BOOK / 'figures'
MAX_W_IN, MAX_H_IN, MIN_PPI = 6.9, 9.0, 200
SVG_WIDTH_IN = {  # placed widths for the vector figures
    'sci-bar-enzyme-activity.svg': 6.5, 'sci-line-fever-temperature.svg': 6.5,
    'sci-scatter-plant-sunlight.svg': 6.5, 'sci-ph-scale.svg': 6.5,
    'sci-periodic-table-excerpt.svg': 6.78, 'sci-equation-balance-methane.svg': 6.5,
    'sci-atom-electron-shells.svg': 5.28, 'sci-punnett-square.svg': 4.72,
    'sci-dna-replication.svg': 4.72, 'sci-unit-conversion-ladder.svg': 4.17,
    'temp-line-chart.svg': 6.5,
}


def sources_modified():
    rows = {}
    for line in (FIG / 'SOURCES.md').read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 6 and re.search(r'\.(png|svg)$', cells[0]):
            rows[cells[0]] = cells[5].lower().startswith('yes')
    return rows


def placed(path):
    w, h = Image.open(path).size
    width_in = min(MAX_W_IN, MAX_H_IN * w / h, w / MIN_PPI)
    return round(width_in, 2), round(width_in * h / w, 2), round(w / width_in), w, h


def main():
    modified = sources_modified()
    parts = ['''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>HESI A2 Book 1 -- Chapter 4/5 figure legibility test (NOT part of manuscript)</title>
<style>
  @page { size: 8.5in 11in; margin: 0.75in; }
  body { font-family: "Times New Roman", "Tinos", "Liberation Serif", Times, serif; color: #1A1A1A; }
  h1 { font-size: 13pt; border-bottom: 1px solid #999; }
  .fig { page-break-inside: avoid; page-break-after: always; }
  .fig img { display: block; }
  .cap { font-size: 9pt; color: #900; margin-top: 2pt; }
</style>
</head>
<body>
<h1>Figure legibility test -- Chapters 4/5 (Science) -- 7pt floor, &gt;=200 true ppi, placed width = min(6.9in, 9in x w/h, w/200)</h1>
''']
    for f in sorted(p.name for p in (FIG / 'servier').glob('*.png')):
        wi, hi, ppi, w, h = placed(FIG / 'servier' / f)
        mod = ', modified' if modified.get(f, True) else ''
        parts.append(f'''<div class="fig"><img src="servier/{f}" style="width:{wi}in">
*Figure: Servier Medical Art (smart.servier.com), CC BY 4.0{mod}*
<div class="cap">{f} -- {wi}in wide ({hi}in tall) -- true {ppi} ppi (native {w}x{h}px)</div></div>
''')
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
