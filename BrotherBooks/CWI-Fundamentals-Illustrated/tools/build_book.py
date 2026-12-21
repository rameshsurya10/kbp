"""Build *CWI Part A Fundamentals, Illustrated* — KDP paperback PDF + Kindle DOCX.

Pipeline (no pandoc needed):
    manuscript/*.md  --gates-->  build/combined.md  --python-markdown-->  build/book.html
    build/book.html  --WeasyPrint-->  output/<SLUG>-Paperback.pdf   (8.5 x 11 in, B&W)
    build/book.html  --python-docx-->  output/<SLUG>-Kindle.docx

Release gates (the build stops if any fails):
    * zero [VERIFY] tags in manuscript, answers and image answer keys
    * no British spellings from BRITISH_WORDS
    * every referenced image exists
    * each chapter/exam has as many answers as questions

Image rules:
    * a checked ChatGPT redraw in images/diagrams-gpt/ replaces the same-named code diagram
    * ch04 drill images lose their "Symbol N" header (it would give the answer away in order)

Usage:
    python3 tools/build_book.py            # gates + PDF + DOCX
    python3 tools/build_book.py --pdf      # gates + PDF only
    python3 tools/build_book.py --docx     # gates + DOCX only
    python3 tools/build_book.py --gates    # gates only
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from book_meta import AUTHOR, SLUG, SUBTITLE, TITLE, YEAR  # noqa: E402

# ---------------------------------------------------------------- configuration
ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
ANSWERS = MANUSCRIPT / "answers"
DIAGRAMS = ROOT / "images" / "diagrams"
DIAGRAMS_GPT = ROOT / "images" / "diagrams-gpt"
BUILD = ROOT / "build"
OUTPUT = ROOT / "output"
CSS = ROOT / "tools" / "book.css"


BODY_ORDER = [  # chapters then exams; answer keys follow in the same order
    "ch00-start.md", "ch01-inspector.md", "ch02-processes.md", "ch03-joints.md",
    "ch04-symbols.md", "ch05-metallurgy.md", "ch06-discontinuities.md",
    "ch07-destructive.md", "ch08-ndt.md", "ch09-procedures.md", "ch10-tools.md",
    "ch11-math.md", "ch12-safety.md", "ch13-exam1.md", "ch14-exam2.md",
]
NO_QUESTIONS = {"ch00-start.md"}

BRITISH_WORDS = ["grey", "colour", "centre", "licence", "metre", "litre", "aluminium",
                 "behaviour", "labour", "favour", "bevelled", "travelling", "modelled",
                 "analyse", "organise", "recognise", "practise", "labelled", "fibre", "sulphur",
                 "tyre", "whilst", "catalogue"]

DRILL_RE = re.compile(r"ch04-drill-\d+\.png$")
KINDLE_MAX_PX = 1400          # long side of images inside the Kindle DOCX
KINDLE_IMG_WIDTH_IN = 6.0
INK_THRESHOLD = 128           # pixel value counted as "ink" when finding the drill header
HEADER_GAP_ROWS = 15          # white margin (x4) kept above the symbol after the label is erased
HEADER_MAX_X_FRAC = 0.30      # the "Symbol N" label lives in the left 30% of the width
HEADER_PAD = 8                # px of white added around the erased label box

IMG_LINK = re.compile(r"!\[([^\]]*)\]\(\.\./images/([^)]+)\)")
Q_RE = re.compile(r"^\*\*(\d+)-(\d+)\.\*\*", re.M)
A_RE = re.compile(r"^\*\*(\d+)-(\d+)\. [A-D]\*\*", re.M)


# ---------------------------------------------------------------- gates
def answer_file(chapter: str) -> Path:
    num = chapter[2:4]
    return ANSWERS / f"ch{num}-answers.md"


def run_gates() -> list[str]:
    errors: list[str] = []
    texts = {p: p.read_text() for p in list(MANUSCRIPT.glob("ch*.md")) + list(ANSWERS.glob("*.md"))}
    texts.update({p: p.read_text() for p in DIAGRAMS.glob("*answers.json")})
    for path, text in texts.items():
        if "VERIFY" in text:
            errors.append(f"[VERIFY] tag left in {path.name}")
        for word in BRITISH_WORDS:
            if re.search(rf"\b{word}\w*", text, re.I):     # also catches metres, centreline, ...
                errors.append(f"British spelling '{word}' in {path.name}")
    for chapter in BODY_ORDER:
        text = (MANUSCRIPT / chapter).read_text()
        for link in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
            if not link.startswith("../images/"):
                errors.append(f"image link not under ../images/ in {chapter}: {link}")
        for _, rel in IMG_LINK.findall(text):
            if not (ROOT / "images" / rel).exists():
                errors.append(f"missing image {rel} in {chapter}")
        if chapter in NO_QUESTIONS:
            continue
        q = Q_RE.findall(text)
        a = A_RE.findall(answer_file(chapter).read_text())
        if len(q) != len(a) or set(q) != set(a):
            errors.append(f"{chapter}: {len(q)} questions vs {len(a)} answers")
    return errors


# ---------------------------------------------------------------- images
def crop_drill_header(img: Image.Image) -> Image.Image:
    """Erase the 'Symbol N' label (first ink band, top-left) and trim the white space above the symbol.

    The label is erased as a box rather than cut off by rows, because on some drills a dimension
    (e.g. a groove angle) sits only a few pixels below the label.
    """
    from PIL import ImageDraw
    gray = img.convert("L")
    w, h = gray.size
    px = gray.load()
    left = int(w * HEADER_MAX_X_FRAC)

    def ink_row(y: int, x_end: int) -> bool:
        return any(px[x, y] < INK_THRESHOLD for x in range(0, x_end, 2))

    y0 = next((y for y in range(h) if ink_row(y, w)), None)
    if y0 is None or not ink_row(y0, left):
        raise ValueError("drill header not found in the top-left — check the image layout")
    y1 = y0
    while y1 + 1 < h and ink_row(y1 + 1, left):
        y1 += 1
    xs = [x for x in range(left) for y in range(y0, y1 + 1, 2) if px[x, y] < INK_THRESHOLD]
    ImageDraw.Draw(gray).rectangle((0, y0 - HEADER_PAD, max(xs) + HEADER_PAD, y1 + HEADER_PAD), fill=255)
    top = next(y for y in range(h) if ink_row(y, w))          # first remaining ink = the symbol
    return gray.crop((0, max(0, top - HEADER_GAP_ROWS * 4), w, h))


def prepare_image(rel: str) -> str:
    """Pick the GPT redraw if one exists, crop drill headers, save to build/img. Returns build-relative path."""
    src = ROOT / "images" / rel
    name = src.name
    if rel.startswith("diagrams/") and (DIAGRAMS_GPT / name).exists():
        src = DIAGRAMS_GPT / name
    out = BUILD / "img" / name
    if not out.exists():
        img = Image.open(src)
        img = crop_drill_header(img) if DRILL_RE.search(name) else img.convert("L")
        img.save(out, dpi=(300, 300))
    return f"img/{name}"


# ---------------------------------------------------------------- assembly
def hard_break_options(md: str) -> str:
    """Option lines 'A. ...' must stay on separate lines (markdown would join them)."""
    return re.sub(r"^([A-D]\. .*)$", r"\1  ", md, flags=re.M)


def localize_images(md: str) -> str:
    return IMG_LINK.sub(lambda m: f"![{m.group(1)}]({prepare_image(m.group(2))})", md)


def front_matter() -> str:
    return f"""<section class="title-page">
<p class="book-title">{TITLE}</p>
<p class="book-subtitle">{SUBTITLE}</p>
<p class="book-author">{AUTHOR}</p>
</section>

<section class="copyright-page" markdown="1">

Copyright © {YEAR} {AUTHOR}. All rights reserved. No part of this book may be reproduced in any form without written permission from the author, except for brief quotations in reviews.

This is an independent study guide. It is not affiliated with, sponsored by or endorsed by the American Welding Society (AWS). "AWS," "CWI" and "Certified Welding Inspector" are used only to identify the examination this book prepares for. All trademarks belong to their owners.

No code or standard is reproduced in this book. Requirements on the job always come from the governing code, contract documents and the current editions of the AWS documents. Exam details such as length, timing and passing score are set by AWS and can change; check the current AWS documents before you register.

The information in this book is for exam study. It is not engineering, legal or safety advice for any specific job. The author and publisher accept no liability for loss or injury arising from its use.

The technical diagrams were drawn for this book. The photographs are AI-generated illustrations used for atmosphere only; no exam question depends on a photograph.

</section>

<nav class="toc">
<h1 class="toc-title">Contents</h1>
<!--TOC-->
</nav>
"""


def combine() -> str:
    import shutil
    shutil.rmtree(BUILD / "img", ignore_errors=True)     # no stale images: rebuilt every run (~110 files)
    BUILD.mkdir(exist_ok=True)
    (BUILD / "img").mkdir()
    parts = [front_matter()]
    for chapter in BODY_ORDER:
        parts.append(localize_images(hard_break_options((MANUSCRIPT / chapter).read_text())))
    parts.append('# Answer Keys\n\nEach answer names the correct option and explains why it is right. '
                 'Read the explanation even when you got the question right.')
    for chapter in BODY_ORDER:
        if chapter in NO_QUESTIONS:
            continue
        text = answer_file(chapter).read_text()
        parts.append(re.sub(r"^# ", "## ", text, count=1, flags=re.M))  # sit under "Answer Keys"
    combined = "\n\n".join(parts)
    (BUILD / "combined.md").write_text(combined)
    return combined


def to_html(md: str) -> str:
    body = markdown.markdown(md, extensions=["tables", "attr_list", "sane_lists", "md_in_html"])
    soup = BeautifulSoup(body, "html.parser")
    toc_items = []
    for i, h in enumerate(soup.find_all(["h1", "h2"])):
        if "toc-title" in (h.get("class") or []):
            continue
        in_answers = any(prev.get_text() == "Answer Keys" for prev in h.find_all_previous("h1"))
        if h.name == "h2" and not in_answers:
            continue
        h["id"] = h.get("id") or f"sec-{i}"
        toc_items.append(f'<li class="toc-{h.name}"><a href="#{h["id"]}">{h.get_text()}</a></li>')
        if h.name == "h1":
            h["class"] = (h.get("class") or []) + ["chapter"]
    for p in soup.find_all("p"):
        first = p.find("strong")
        if first and p.contents and p.contents[0] is first and re.match(r"\d+-\d+\.", first.get_text()):
            p["class"] = ["answer" if re.match(r"\d+-\d+\. [A-D]$", first.get_text()) else "question"]
        elif p.get_text().startswith(("A. ",)) and "B. " in p.get_text():
            p["class"] = ["options"]
        if p.find("img") and len(p.get_text(strip=True)) == 0:
            p["class"] = ["figure"]
        only_em = p.find("em") and p.get_text(strip=True) == p.find("em").get_text(strip=True)
        if only_em and p.get_text().strip().startswith("Figure"):
            p["class"] = ["caption"]
    for cap in soup.find_all("p", class_="caption"):
        prev = cap.find_previous_sibling("p")
        if cap.get_text().strip().startswith("Figure for Question") and prev and "figure" in prev.get("class", []):
            prev["class"] = ["figure", "qfigure"]       # smaller: keeps picture questions compact
    html = str(soup).replace("<!--TOC-->", "<ol>" + "".join(toc_items) + "</ol>")
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title></head><body>{html}</body></html>'
    (BUILD / "book.html").write_text(doc)
    return doc


# ---------------------------------------------------------------- outputs
def write_pdf() -> Path:
    from weasyprint import CSS as WCSS, HTML
    out = OUTPUT / f"{SLUG}-Paperback.pdf"
    doc = HTML(filename=str(BUILD / "book.html"), base_url=str(BUILD)).render(stylesheets=[WCSS(filename=str(CSS))])
    doc.write_pdf(str(out))
    print(f"  PDF  {out.name}: {len(doc.pages)} pages")
    return out


def kindle_image(path: Path) -> Path:
    out = BUILD / "kindle-img" / path.name
    out.parent.mkdir(exist_ok=True)
    if not out.exists() or out.stat().st_mtime < path.stat().st_mtime:
        img = Image.open(path).convert("L")
        img.thumbnail((KINDLE_MAX_PX, KINDLE_MAX_PX))
        img.save(out, optimize=True)
    return out


def add_runs(par, node) -> None:
    """Copy inline text/bold/italic/line breaks from an HTML node into a docx paragraph."""
    for child in node.children:
        if isinstance(child, NavigableString):
            text = str(child).replace("\n", " ")       # source newlines are not line breaks
            if child.previous_sibling is not None and getattr(child.previous_sibling, "name", None) == "br":
                text = text.lstrip()
            if text:
                par.add_run(text)
        elif child.name == "br":
            par.add_run().add_break()
        elif child.name in ("strong", "b"):
            par.add_run(child.get_text()).bold = True
        elif child.name in ("em", "i"):
            par.add_run(child.get_text()).italic = True
        elif child.name == "img":
            continue
        else:
            add_runs(par, child)


def bookmark_name(html_id: str) -> str:
    return "_" + re.sub(r"[^A-Za-z0-9_]", "_", html_id) if html_id[0].isdigit() else re.sub(r"[^A-Za-z0-9_]", "_", html_id)


_bookmark_ids = iter(range(1, 100000))


def add_bookmark(par, name: str) -> None:
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    bid = str(next(_bookmark_ids))
    start, end = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
    start.set(qn("w:id"), bid)
    start.set(qn("w:name"), name)
    end.set(qn("w:id"), bid)
    par._p.insert(1, start)          # after the paragraph properties
    par._p.append(end)


def add_internal_link(par, text: str, anchor: str) -> None:
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    link = OxmlElement("w:hyperlink")
    link.set(qn("w:anchor"), anchor)
    run = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    run.append(t)
    link.append(run)
    par._p.append(link)


def write_docx() -> Path:
    from docx import Document
    from docx.enum.text import WD_BREAK
    from docx.shared import Inches

    soup = BeautifulSoup((BUILD / "book.html").read_text(), "html.parser")
    doc = Document()
    doc.core_properties.title = TITLE
    doc.core_properties.author = AUTHOR
    first_h1 = True

    def walk(node: Tag) -> None:
        nonlocal first_h1
        for el in node.children:
            if not isinstance(el, Tag):
                continue
            cls = el.get("class") or []
            if el.name in ("section", "div"):
                walk(el)
            elif el.name == "nav":           # real, clickable contents (KDP flags an empty TOC)
                doc.add_heading("Contents", level=1)
                for a in el.find_all("a"):
                    par = doc.add_paragraph()
                    if "toc-h2" in (a.parent.get("class") or []):
                        par.paragraph_format.left_indent = Inches(0.3)
                    add_internal_link(par, a.get_text(), bookmark_name(a["href"][1:]))
            elif el.name in ("h1", "h2", "h3", "h4"):
                if el.name == "h1" and not first_h1:
                    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
                first_h1 = first_h1 and el.name != "h1"
                heading = doc.add_heading(el.get_text(), level=int(el.name[1]))
                if el.get("id"):
                    add_bookmark(heading, bookmark_name(el["id"]))
            elif el.name == "p" and el.find("img"):
                img = el.find("img")
                doc.add_picture(str(kindle_image(BUILD / img["src"])), width=Inches(KINDLE_IMG_WIDTH_IN))
            elif el.name == "p":
                style = "Title" if "book-title" in cls else None
                add_runs(doc.add_paragraph(style=style), el)
            elif el.name in ("ul", "ol"):
                # numbered lists are written as literal numbers: Word's shared "List Number"
                # style would keep counting across every list in the book
                start = int(el.get("start", 1))
                for n, li in enumerate(el.find_all("li", recursive=False), start):
                    par = doc.add_paragraph(style="List Bullet" if el.name == "ul" else None)
                    if el.name == "ol":
                        par.paragraph_format.left_indent = Inches(0.3)
                        par.add_run(f"{n}. ")
                    add_runs(par, li)
            elif el.name == "blockquote":
                for p in el.find_all("p"):
                    add_runs(doc.add_paragraph(style="Intense Quote"), p)
            elif el.name == "table":
                rows = el.find_all("tr")
                cols = max(len(r.find_all(["td", "th"])) for r in rows)
                table = doc.add_table(rows=len(rows), cols=cols)
                table.style = "Table Grid"
                for r, tr in enumerate(rows):
                    for c, cell in enumerate(tr.find_all(["td", "th"])):
                        par = table.cell(r, c).paragraphs[0]
                        add_runs(par, cell)
                        if cell.name == "th":
                            for run in par.runs:
                                run.bold = True
            elif el.name == "hr":
                continue
            else:
                walk(el)

    walk(soup.body)
    out = OUTPUT / f"{SLUG}-Kindle.docx"
    doc.save(str(out))
    print(f"  DOCX {out.name}: {out.stat().st_size / 1e6:.1f} MB")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pdf", action="store_true")
    parser.add_argument("--docx", action="store_true")
    parser.add_argument("--gates", action="store_true")
    args = parser.parse_args()

    errors = run_gates()
    if errors:
        print("GATES FAILED:")
        for e in errors:
            print("  -", e)
        return 1
    print("gates: PASS")
    if "[" in AUTHOR:
        print(f"WARNING: AUTHOR is still the placeholder {AUTHOR!r} — set the pen name before upload")
    if args.gates:
        return 0

    OUTPUT.mkdir(exist_ok=True)
    to_html(combine())     # always rebuild HTML so the PDF never renders a stale file
    both = not (args.pdf or args.docx)
    if args.pdf or both:
        write_pdf()
    if args.docx or both:
        write_docx()
    return 0


if __name__ == "__main__":
    sys.exit(main())
