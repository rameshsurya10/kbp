#!/usr/bin/env python3
"""fig_width_check.py: every figure placed in the manuscript must print at
its design width, so no label falls under the 7 pt floor.

Controller ruling 2026-10-08 (figure review I1): the legibility test checked
the design widths, but 02-core-knowledge.md placed F3, F4 and F11 narrower,
so their labels printed at 6.4-6.9 pt. This gate compares each image's
{width=...} in manuscript/*.md against figures/design-widths.json.

FAIL when an image:
  - has no {width=...} attribute (the PDF would size it unpredictably);
  - uses a unit other than in;
  - has no row in design-widths.json;
  - is placed at a width different from its design width (tolerance 0.005 in).
It also FAILs when an SVG's viewBox width / 72 disagrees with its JSON row,
because the SVG font sizes are points only at that width.

Usage: python3 qa/fig_width_check.py manuscript/*.md [--widths figures/design-widths.json]
"""
import json
import re
import sys
from pathlib import Path

IMG = re.compile(r'!\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)(\{[^}]*\})?')
WIDTH = re.compile(r'width\s*=\s*"?([\d.]+)\s*([a-z%]*)"?')
VIEWBOX = re.compile(r'viewBox="\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+[\d.]+\s*"')
TOL = 0.005


def check(files, widths_path):
    widths_path = Path(widths_path)
    design = json.loads(widths_path.read_text())['widths_in']
    fig_dir = widths_path.parent
    bad = []
    for name, w in design.items():
        if name.endswith('.svg'):
            svg = fig_dir / 'src' / name
            if svg.exists():
                m = VIEWBOX.search(svg.read_text(encoding='utf-8'))
                if m and abs(float(m.group(1)) / 72 - w) > 0.01:
                    bad.append(f'design-widths.json: {name} lists {w} in but its viewBox is '
                               f'{float(m.group(1)) / 72:.2f} in')
    for f in files:
        for n, line in enumerate(Path(f).read_text(encoding='utf-8').splitlines(), 1):
            for m in IMG.finditer(line):
                name = Path(m.group(1)).name
                where = f'{Path(f).name}:{n}: {name}'
                attrs = m.group(2) or ''
                wm = WIDTH.search(attrs)
                if not wm:
                    bad.append(f'{where} has no {{width=...}}')
                    continue
                val, unit = float(wm.group(1)), wm.group(2)
                if unit != 'in':
                    bad.append(f'{where} width unit "{unit}" (use in)')
                    continue
                if name not in design:
                    bad.append(f'{where} has no design width in {widths_path.name}')
                    continue
                if abs(val - design[name]) > TOL:
                    kind = 'too narrow' if val < design[name] else 'too wide'
                    bad.append(f'{where} placed at {val} in, design {design[name]} in ({kind}; '
                               f'a 7 pt label prints at {7.0 * val / design[name]:.2f} pt)')
    return bad


def main(argv):
    widths = 'figures/design-widths.json'
    if '--widths' in argv:
        i = argv.index('--widths')
        widths = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    bad = check(argv, widths)
    for b in bad:
        print(b)
    print(f'fig_width_check: {len(bad)} finding(s)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
