#!/usr/bin/env python3
"""page_split_check.py -- post-build check that no practice-test item is split
across a page break in the built PDF.

Why this exists (Task 10 fix round 2, re-review finding N-1): the rewritten
Practice Test 1 Q28 printed its stem across pp.195-196 ("...must reach" /
"the Community College by 8:40 a.m."). Page breaks move whenever content
changes, so a one-off fix does not last. generate_book.py now wraps every
item in the practice-test files (08-, 09-) in a break-inside:avoid div; this
script verifies the result on the actual PDF.

It needs the built PDF, so it is NOT part of qa/run_all.sh (which runs on the
Markdown only). Run it after every build:

    python3 generate_book.py --pdf
    python3 qa/page_split_check.py output/TEAS7-KDP.pdf

Method: `pdftotext -layout` is run page by page. A page is in scope when its
running header (first non-blank line) names a practice test ("Practice Test
<n>") and the page holds at least one question stem ("Qn." at line start) --
answer-key pages use "Qn:" and are therefore out of scope. Two faults are
flagged:

  1. SPLIT ITEM: the last stem on an in-scope page has no "D." option after
     it on that page, so the stem and/or its options continue on the next
     page (this also catches a stem whose options all sit overleaf).
  2. MID-ITEM START: an in-scope page begins (before its first stem) with an
     option line "A."-"D.", i.e. it starts in the middle of an item.

Text before the first stem that is not an option line (a passage, table or
heading continuing from the previous page) is allowed: long passages shared by
several items may break between items, never inside one.

Usage: page_split_check.py [path/to/book.pdf]   (default output/TEAS7-KDP.pdf)
Gate: 0 findings.
"""
import re, subprocess, sys, pathlib

STEM = re.compile(r'^Q(\d+)\.\s')
OPT = re.compile(r'^([A-D])\.\s')
HEADER = re.compile(r'Practice Test \d')


def content_lines(page_text):
    """Non-blank stripped lines, minus the running header and a trailing bare
    page number."""
    lines = [l.strip() for l in page_text.split('\n') if l.strip()]
    if lines and re.fullmatch(r'\d+', lines[-1]):
        lines = lines[:-1]
    return lines


def in_scope(lines):
    return bool(lines) and bool(HEADER.search(lines[0])) and any(STEM.match(l) for l in lines)


def check_pages(pages, first_page=1):
    """pages: list of page texts. Returns a list of finding strings."""
    findings = []
    for i, text in enumerate(pages):
        pno = first_page + i
        lines = content_lines(text)
        if not in_scope(lines):
            continue
        body = lines[1:]  # drop running header
        # 2. mid-item start
        for l in body:
            if STEM.match(l):
                break
            if OPT.match(l):
                findings.append(f"p{pno}: page begins mid-item (option line before first stem: {l[:50]!r})")
                break
        # 1. split item: last stem on the page must be followed by a D. option
        last = max(j for j, l in enumerate(body) if STEM.match(l))
        qn = STEM.match(body[last]).group(1)
        if not any(OPT.match(l) and l.startswith('D.') for l in body[last + 1:]):
            findings.append(f"p{pno}: Q{qn} is split -- its stem/options continue on p{pno + 1}")
    return findings


def pdf_pages(pdf):
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True).stdout
    n = int(re.search(r'Pages:\s+(\d+)', info).group(1))
    return [subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), str(pdf), '-'],
                           capture_output=True, text=True, check=True).stdout
            for p in range(1, n + 1)]


DEFAULT_PDF = pathlib.Path(__file__).resolve().parent.parent / 'output' / 'TEAS7-KDP.pdf'


def main(argv):
    """Usage: page_split_check.py [path/to/book.pdf]  (default: output/TEAS7-KDP.pdf
    in the book root, whatever the current directory)."""
    if len(argv) > 1 or (argv and argv[0] in ('-h', '--help')):
        print(main.__doc__)
        return 2
    pdf = pathlib.Path(argv[0]) if argv else DEFAULT_PDF
    if not pdf.is_file() or pdf.suffix.lower() != '.pdf':
        print(f"page_split_check: {pdf} is not a PDF file. Pass the built book PDF, "
              f"e.g. output/TEAS7-KDP.pdf.")
        return 2
    pages = pdf_pages(pdf)
    scoped = [i + 1 for i, t in enumerate(pages) if in_scope(content_lines(t))]
    findings = check_pages(pages)
    for f in findings:
        print("  SPLIT:", f)
    span = f"pp.{scoped[0]}-{scoped[-1]}" if scoped else "none"
    print(f"practice-test question pages checked: {len(scoped)} ({span})   gate >0")
    print(f"page_split_check: {len(findings)} finding(s)   gate 0")
    ok = bool(scoped) and not findings
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
