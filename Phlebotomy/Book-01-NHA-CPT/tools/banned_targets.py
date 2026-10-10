#!/usr/bin/env python3
"""Compile the practice-exam banned-target list (plan Task 12 Step 1).

For every chapter item (02-08, plus any exam files passed with --exams) print the
stem and the KEYED option text, so exam drafters can avoid reusing a chapter
scenario or testing a fact whose answer a chapter item already keys.

Usage: python3 tools/banned_targets.py [--exams] > <out.md>
Key letters are never printed, only the keyed option's text.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'qa'))
from measure import parse  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent / 'manuscript'
CHAPTERS = ['02', '03', '04', '05', '06', '07', '08']
EXAMS = ['09', '10']


def main(argv):
    prefixes = CHAPTERS + (EXAMS if '--exams' in argv else [])
    print('# Banned targets for the practice exams\n')
    print('Do not reuse these scenarios, and do not key any exam item on the same fact.\n')
    for f in sorted(ROOT.glob('*.md')):
        if f.name[:2] not in prefixes:
            continue
        qs, keys = parse(f.read_text(encoding='utf-8'))
        print(f'\n## {f.name} ({len(qs)} items)\n')
        for n in sorted(qs):
            q = qs[n]
            keyed = q['opts'].get(keys.get(n, ''), '?')
            print(f'- **{f.name[:2]} Q{n}** {q["stem"]} → *{keyed}*')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
