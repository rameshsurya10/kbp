#!/usr/bin/env python3
"""fig_credit_check.py — every image must (1) have a credit line as the next
non-blank line, starting '*Figure:' and naming 'original illustration', and
(2) be listed by filename in figures/SOURCES.md.

EA3-2026 (inherited from EA2-2026 and EA1-2026) ruling (CONVENTIONS section 7, carried from EPA608, CRCST, CCMA and SIE): every figure is original code-drawn SVG line art.
No stock, CC-licensed, manufacturer or AI images (and no copied ASHRAE/AHRI tables), so
any credit line that is not 'original illustration' is rejected as not
original. Cloned from the Phlebotomy gate, which also accepted one CC BY
library."""
import re, sys, pathlib
# Markdown ![alt](src) syntax, OR a raw HTML <img src="..."> tag -- generate_book.py
# invokes pandoc with the raw_html extension enabled (markdown+raw_html+...), so an
# <img> tag renders through to the built PDF/HTML exactly like a markdown image and
# must be caught here too. Group 1 is the markdown src, group 2 the HTML src.
IMG = re.compile(r'!\[[^\]]*\]\(([^)]+)\)|<img\s+[^>]*src=["\']([^"\']+)["\']', re.I)
# Fix round 1, finding 1 (reviewer, task-2-review.md): a markdown image may
# carry an optional title after the path -- ![alt](path "title") -- which the
# IMG regex above captures as part of group(1). Strip a trailing quoted title
# before taking the basename, so a validly-titled figure still resolves to its
# real filename.
TITLE = re.compile(r'\s+["\'][^"\']*["\']\s*$')
FIGURE_LINE = re.compile(r'^\*Figure:', re.I)
ORIGINAL_OK = re.compile(r'original illustration', re.I)

def main(argv):
    src = pathlib.Path('figures/SOURCES.md')
    if '--sources' in argv:
        i = argv.index('--sources'); src = pathlib.Path(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    listed = src.read_text() if src.exists() else ''
    bad = 0
    for f in argv:
        lines = pathlib.Path(f).read_text().splitlines()
        for n, line in enumerate(lines):
            m = IMG.search(line)
            if not m:
                continue
            raw = TITLE.sub('', m.group(1) or m.group(2))
            name = pathlib.Path(raw).name
            nxt = next((l.strip() for l in lines[n + 1:] if l.strip()), '')
            if not FIGURE_LINE.match(nxt):
                print(f"{pathlib.Path(f).name}:{n+1}: {name} missing credit line"); bad += 1
            elif not ORIGINAL_OK.search(nxt):
                print(f"{pathlib.Path(f).name}:{n+1}: {name} credit is not original "
                      "(this book prints original illustrations only)"); bad += 1
            if name not in listed:
                print(f"{pathlib.Path(f).name}:{n+1}: {name} not listed in SOURCES.md"); bad += 1
    print(f"fig_credit_check: {bad} finding(s)")
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
