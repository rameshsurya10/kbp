#!/usr/bin/env python3
"""
build_toc.py — add a real table of contents (with true page numbers) to any book
in this repo that has a generate_book.py with a CHAPTER_ORDER list.

    python3 build_toc.py <book-dir> [--src manuscript-publish]

Two passes: write a placeholder TOC of a FIXED line count and build, read where each
chapter actually starts, then rewrite the TOC with those numbers at the SAME length so
the page numbers stay valid. Fails loudly if the page count shifts between passes.
"""
import argparse, re, subprocess, sys
from pathlib import Path

TOC_FILE = "00b-contents.md"


def norm(t):
    for a, b in [("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u2014", "-"), ("\u2013", "-"), ("\u00b7", "."), ("\u00a0", " ")]:
        t = t.replace(a, b)
    t = " ".join(t.split()).lower()
    return re.sub(r"[^a-z0-9]", "", t)   # ignore hyphen-wraps and punctuation


def chapter_order(book, src):
    """Literal CHAPTER_ORDER list, or [] when the builder auto-discovers by glob."""
    s = (book / "generate_book.py").read_text(encoding="utf-8")
    if re.search(r"CHAPTER_ORDER = sorted\(", s):
        return []                     # auto-discovery: filename sort, nothing to edit
    m = re.search(r"CHAPTER_ORDER = \[(.*?)\n\]", s, re.S)
    return re.findall(r'"([^"]+\.md)"', m.group(1)) if m else []


def build_exclude(book):
    """Filenames the builder deliberately never renders (a literal
    `BUILD_EXCLUDE = {...}` set in generate_book.py, e.g. a mock-exam source
    pool). Auto-discovery must skip them too, or their headings land in the TOC."""
    s = (book / "generate_book.py").read_text(encoding="utf-8")
    m = re.search(r"BUILD_EXCLUDE = \{(.*?)\}", s, re.S)
    return set(re.findall(r'"([^"]+\.md)"', m.group(1))) if m else set()


def set_order(book, files):
    p = book / "generate_book.py"
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"CHAPTER_ORDER = \[.*?\n\]",
               "CHAPTER_ORDER = [\n" + "".join(f'    "{f}",\n' for f in files) + "]",
               s, count=1, flags=re.S)
    p.write_text(s, encoding="utf-8")


def headings(book, src, order):
    """Top-level '# ...' headings, skipping front/back matter and the TOC itself."""
    out = []
    for fn in order:
        if fn.startswith(("00-", "00b-", "99-")):
            continue
        f = book / src / fn
        if not f.exists():
            continue
        body = re.sub(r"<!--.*?-->", "", f.read_text(encoding="utf-8", errors="replace"), flags=re.S)
        for m in re.finditer(r"^#\s+(.+?)\s*$", body, re.M):
            out.append(m.group(1).strip())
    return out


def write_toc(book, src, titles, pages=None):
    rows = []
    for i, t in enumerate(titles):
        p = pages[i] if pages else "\u2014"
        rows.append(f"| {t} | {p} |")
    body = "\\newpage\n\n# Contents\n\n| | |\n|---|---:|\n" + "\n".join(rows) + "\n"
    (book / src / TOC_FILE).write_text(body, encoding="utf-8")


def build(book, src):
    """Build from the SAME dir the TOC was written into -- otherwise a
    manuscript-publish book silently rebuilds from the tagged manuscript/."""
    import os
    env = dict(os.environ)
    if src != "manuscript":
        env["MANUSCRIPT_DIR_OVERRIDE"] = src
    subprocess.run([sys.executable, "generate_book.py", "--pdf"], cwd=book,
                   check=True, capture_output=True, env=env)


def pdf_path(book):
    c = [p for p in sorted(book.glob("output/*-KDP.pdf")) if "smoke" not in p.name]
    return c[0] if c else None


def n_pages(pdf):
    return int(subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True)
               .stdout.split("Pages:")[1].split()[0])


def find_pages(pdf, titles):
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"],
                         capture_output=True, text=True).stdout
    pages = txt.split("\f")
    toc_pages = {i for i, pg in enumerate(pages) if re.search(r"^\s*Contents\s*$", pg, re.M)}
    start = (max(toc_pages) + 1) if toc_pages else 0
    found = []
    for t in titles:
        key = norm(t)[:26]   # alphanumeric-only, wrap-proof
        hit = 0
        for i, pg in enumerate(pages):
            if i < start or i in toc_pages:
                continue
            head = [l for l in pg.split("\n") if l.strip()][:3]
            if head and key and key in norm(" ".join(head)):
                hit = i + 1
                break
        found.append(hit)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--src", default=None)
    a = ap.parse_args()
    book = Path(a.book).resolve()
    src = a.src or ("manuscript-publish" if (book / "manuscript-publish").is_dir()
                    and list((book / "manuscript-publish").glob("*.md")) else "manuscript")
    order = chapter_order(book, src)
    auto = not order
    if auto:
        skip = build_exclude(book)
        order = sorted(f.name for f in (book / src).glob("*.md") if f.name not in skip)
    titles = headings(book, src, order)
    print(f"  {book.name}: src={src}  {len(titles)} headings")
    if not titles:
        sys.exit("  no headings found")
    write_toc(book, src, titles)
    if not auto:
        if TOC_FILE not in order:
            i = 1 if order and order[0].startswith("00-") else 0
            order = order[:i] + [TOC_FILE] + order[i:]
        set_order(book, order)
    # auto-discovery builders pick 00b-contents.md up by filename sort -- no edit needed
    build(book, src)
    pdf = pdf_path(book)
    n1 = n_pages(pdf)
    pg = find_pages(pdf, titles)
    write_toc(book, src, titles, pg)
    build(book, src)
    n2 = n_pages(pdf)
    missing = [t for t, p in zip(titles, pg) if not p]
    ok = (n1 == n2) and not missing
    print(f"  pass1={n1}pp pass2={n2}pp {'stable' if n1==n2 else 'SHIFTED'}; "
          f"located {len(titles)-len(missing)}/{len(titles)}")
    if missing:
        print("  not located:", missing[:5])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
