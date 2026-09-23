#!/usr/bin/env python3
"""
build_toc.py — two-pass table of contents with REAL page numbers.

Pass 1 writes a placeholder TOC of a fixed page length and builds the PDF.
Pass 2 reads where each chapter actually starts and rewrites the TOC with those
numbers, keeping the page length identical so the numbers stay valid.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent
MAN = ROOT / "manuscript"
STATIC = ROOT / "static"
PDF = ROOT / "output" / "CWI-Complete-Mercer-KDP.pdf"
TOC = STATIC / "00b-contents.md"


def chapter_titles():
    out = []
    for f in sorted(MAN.glob("*.md")):
        if f.name.startswith(("00-", "00b-", "99-")):
            continue
        s = f.read_text(encoding="utf-8")
        m = re.search(r"^# Chapter (\d+) · (.+)$", s, re.M)
        if m:
            out.append((f"Chapter {m.group(1)}", m.group(2).strip()))
            continue
        e = re.search(r"^# (Simulated Exam \d+)\s*$", s, re.M)
        if e:
            out.append((e.group(1), ""))
    return out


def write_toc(entries, pages=None):
    L = ["\\newpage", "", "# Contents", ""]
    for i, (num, title) in enumerate(entries):
        p = f"{pages[i]}" if pages else "—"
        label = f"**{num}**" + (f" · {title}" if title else "")
        L.append(f"| {label} | {p} |")
    body = "\n".join(L[:4]) + "\n\n| | |\n|---|---:|\n" + "\n".join(L[4:]) + "\n"
    TOC.write_text(body, encoding="utf-8")


def build():
    subprocess.run([sys.executable, "generate_book.py", "--pdf"], cwd=ROOT,
                   check=True, capture_output=True)


def sync_order():
    """Keep CHAPTER_ORDER in step with whatever is in manuscript/."""
    p = ROOT / "generate_book.py"
    s = p.read_text(encoding="utf-8")
    files = sorted(x.name for x in MAN.glob("*.md"))
    s = re.sub(r"CHAPTER_ORDER = \[.*?\n\]",
               "CHAPTER_ORDER = [\n" + "".join(f'    "{f}",\n' for f in files) + "]",
               s, count=1, flags=re.S)
    p.write_text(s, encoding="utf-8")
    return files


def _norm(t: str) -> str:
    """PDF text uses curly quotes/dashes; the manuscript uses straight ones."""
    for a, b in [("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u2014", "-"), ("\u2013", "-"), ("\u00b7", "."), ("\u00a0", " ")]:
        t = t.replace(a, b)
    return " ".join(t.split()).lower()


def find_pages(entries):
    txt = subprocess.run(["pdftotext", "-layout", str(PDF), "-"],
                         capture_output=True, text=True).stdout
    pages = txt.split("\f")
    # skip the TOC itself, and only accept a hit in the first few lines of a page
    # (every chapter starts on a fresh page via \newpage)
    toc_pages = {i for i, pg in enumerate(pages) if re.search(r"^\s*Contents\s*$", pg, re.M)}
    skip_until = (max(toc_pages) + 1) if toc_pages else 0
    found = []
    for num, title in entries:
        pat = re.compile(rf"^\s*{re.escape(num)}(?:\s*[·.]|\s*$)")
        hit = 0
        for i, pg in enumerate(pages):
            if i < skip_until or i in toc_pages:
                continue
            head = [l for l in pg.split("\n") if l.strip()][:2]
            if not head:
                continue
            first = head[0].strip()
            if not pat.match(first):
                continue
            # a real chapter opening also carries the title; a wrapped cross-reference
            # in body text does not
            if title:
                key = _norm(re.split(r"[-.]", _norm(title))[0])[:16]
                if key and key not in _norm(" ".join(head)):
                    continue
            hit = i + 1
            break
        found.append(hit)
    return found


def main():
    entries = chapter_titles()
    print(f"  {len(entries)} chapters")
    write_toc(entries)                      # pass 1: placeholder, same line count
    import shutil; shutil.copy2(TOC, MAN / TOC.name)
    sync_order(); build()
    n1 = int(subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True)
             .stdout.split("Pages:")[1].split()[0])
    pages = find_pages(entries)
    missing = [e for e, p in zip(entries, pages) if not p]
    write_toc(entries, pages)               # pass 2: real numbers, identical length
    shutil.copy2(TOC, MAN / TOC.name)
    sync_order(); build()
    n2 = int(subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True)
             .stdout.split("Pages:")[1].split()[0])
    print(f"  pass1 pages={n1}  pass2 pages={n2}  {'✓ stable' if n1 == n2 else '✗ SHIFTED — numbers invalid'}")
    if missing:
        print(f"  ✗ could not locate: {missing}")
    else:
        print(f"  ✓ all {len(entries)} chapters located; first={pages[0]} last={pages[-1]}")
    return 0 if n1 == n2 and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
