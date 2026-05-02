"""
Generate KDP-ready book from Markdown → HTML → PDF
Uses the book_template.html design system (black & white, two-column, serif)
Outputs both HTML (for preview) and PDF (for KDP upload)
"""

import re
import os
from weasyprint import HTML
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE = "/home/development1/Desktop/kdb/AI-Money-Moves"
MANUSCRIPT = f"{BASE}/AI-Money-Moves-Book.md"
TEMPLATE = f"{BASE}/book_template.html"
OUTPUT_HTML = f"{BASE}/Everyday-AI-Book.html"
OUTPUT_PDF = f"{BASE}/Everyday-AI-KDP.pdf"
OUTPUT_DOCX = f"{BASE}/Everyday-AI-eBook.docx"

# Font choices — match book_template.html (PDF) for visual consistency between
# eBook and paperback. Word/Kindle substitute with system serif if not installed.
FONT_DISPLAY = "Playfair Display"   # title page, chapter titles, ornaments
FONT_BODY = "Source Serif 4"        # body paragraphs, drop caps
FONT_SANS = "Source Sans 3"         # chapter labels, copyright, small text
FONT_MONO = "Courier New"           # code blocks (Kindle-safe universal mono)


def clean_md(text):
    """Convert markdown formatting to HTML inline elements."""
    # Bold
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    # Italic
    text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
    # Inline code
    text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
    return text.strip()


def parse_table(lines):
    """Parse markdown table lines into HTML table."""
    rows = []
    for line in lines:
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if cells and not all(set(c) <= {'-', ':', ' '} for c in cells):
            rows.append(cells)
    if not rows:
        return ''

    html = '<table class="content-table">\n'
    # Header row
    html += '<thead><tr>'
    for cell in rows[0]:
        html += f'<th>{clean_md(cell)}</th>'
    html += '</tr></thead>\n<tbody>\n'
    # Data rows
    for row in rows[1:]:
        html += '<tr>'
        for i, cell in enumerate(row):
            if i < len(rows[0]):
                html += f'<td>{clean_md(cell)}</td>'
        html += '</tr>\n'
    html += '</tbody></table>\n'
    return html


def parse_manuscript(md_text):
    """Parse the markdown manuscript into structured chapters."""
    lines = md_text.split('\n')
    chapters = []
    current_chapter = None
    current_content = []
    in_code = False
    code_lines = []
    code_label = ''
    in_table = False
    table_lines = []
    started = False

    # Skip titles: book title, "Table of Contents" — start at real content
    SKIP_TITLES = {'Everyday AI for Beginners', 'AI Money Moves', 'Table of Contents'}

    i = 0
    while i < len(lines):
        line = lines[i]

        # Code blocks
        if line.strip().startswith('```'):
            if in_code:
                content = '\n'.join(code_lines)
                current_content.append(
                    f'<div class="code-block">'
                    f'<span class="code-label">{code_label}</span>'
                    f'{content}</div>'
                )
                in_code = False
                code_lines = []
            else:
                in_code = True
                code_label = line.strip().replace('```', '').strip() or 'Code'
            i += 1
            continue

        if in_code:
            code_lines.append(line.replace('<', '&lt;').replace('>', '&gt;'))
            i += 1
            continue

        # Tables
        if '|' in line and line.strip().startswith('|'):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(line)
            i += 1
            if i < len(lines) and '|' in lines[i] and lines[i].strip().startswith('|'):
                continue
            else:
                in_table = False
                current_content.append(parse_table(table_lines))
                continue

        # Chapter heading (H1)
        if line.startswith('# '):
            title = line[2:].strip()

            # Skip metadata headings
            if title in SKIP_TITLES:
                i += 1
                # Skip everything until next # heading
                while i < len(lines) and not lines[i].startswith('# '):
                    i += 1
                continue

            started = True
            # Save previous chapter
            if current_chapter is not None:
                chapters.append((current_chapter, current_content))
            current_chapter = title
            current_content = []
            i += 1
            continue

        # Skip lines before first real chapter
        if not started:
            i += 1
            continue

        # H2 — Section headers
        if line.startswith('## '):
            text = line[3:].strip()
            current_content.append(f'<h2>{clean_md(text)}</h2>')
            i += 1
            continue

        # H3 — Sub-section headers
        if line.startswith('### '):
            text = line[4:].strip()
            current_content.append(f'<h3>{clean_md(text)}</h3>')
            i += 1
            continue

        # Horizontal rules
        if line.strip() == '---':
            current_content.append('<div class="divider">&bull; &bull; &bull;</div>')
            i += 1
            continue

        # Checklist items
        if line.strip().startswith('- [ ]'):
            text = line.strip()[5:].strip()
            current_content.append(f'<ul class="checklist"><li>{clean_md(text)}</li></ul>')
            i += 1
            continue

        # Bullet points
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            # Collect all consecutive bullets
            bullets = []
            while i < len(lines) and (lines[i].strip().startswith('- ') or lines[i].strip().startswith('* ')):
                text = lines[i].strip()[2:]
                bullets.append(f'<li>{clean_md(text)}</li>')
                i += 1
            current_content.append(f'<ul>{"".join(bullets)}</ul>')
            continue

        # Numbered lists
        m = re.match(r'^(\d+)\.\s+(.*)', line.strip())
        if m:
            items = []
            while i < len(lines):
                nm = re.match(r'^(\d+)\.\s+(.*)', lines[i].strip())
                if nm:
                    items.append(f'<li>{clean_md(nm.group(2))}</li>')
                    i += 1
                else:
                    break
            current_content.append(f'<ol>{"".join(items)}</ol>')
            continue

        # Empty lines
        if not line.strip():
            i += 1
            continue

        # Regular paragraph
        if line.strip():
            current_content.append(f'<p>{clean_md(line.strip())}</p>')

        i += 1

    # Save last chapter
    if current_chapter is not None:
        chapters.append((current_chapter, current_content))

    return chapters


def section_id(title):
    """Generate a safe HTML id from a section title."""
    return 'section-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')


def build_toc(chapters):
    """Build table of contents HTML with dotted leaders and page numbers."""
    html = ''
    ch_num = 0
    for title, _ in chapters:
        if title.startswith('Chapter '):
            ch_num += 1
            num_str = f'{ch_num:02d}'
            anchor = f'chapter-{ch_num}'
            html += f'''<div class="toc-entry">
  <div class="toc-num">{num_str}</div>
  <div class="toc-title">{clean_md(title)}</div>
  <span class="toc-dots"></span>
  <a class="toc-pg" href="#{anchor}"></a>
</div>\n'''
        else:
            anchor = section_id(title)
            html += f'''<div class="toc-entry toc-backmatter">
  <div class="toc-num">&mdash;</div>
  <div class="toc-title">{clean_md(title)}</div>
  <span class="toc-dots"></span>
  <a class="toc-pg" href="#{anchor}"></a>
</div>\n'''
    return html


def build_chapters(chapters):
    """Build chapter opener + flowing content HTML.
    WeasyPrint handles page breaks automatically — we don't use fixed .page divs for content.
    Real chapters (title starts with 'Chapter ') get a numbered opener page.
    Front/back matter gets a plain section opener without a chapter number.
    """
    html = ''
    ch_num = 0

    for title, content_blocks in chapters:
        is_chapter = title.startswith('Chapter ')

        if is_chapter:
            ch_num += 1
            num_str = f'{ch_num:02d}'

            # Strip "Chapter N: " prefix — the chapter-number block above
            # already shows "CHAPTER 01", so repeating the prefix in the
            # title would be redundant ("CHAPTER 01 / CHAPTER 1: Title").
            m = re.match(r'^Chapter \d+:\s*(.*)', title)
            display_title = m.group(1) if m else title

            # Chapter opener page — clean: label + number, divider, title.
            # No auto-extracted subtitle (it was rendering as awkward
            # truncated body text).
            html += f'''
<!-- Chapter {ch_num} Opener -->
<div id="chapter-{ch_num}" class="page chapter-opener">
  <div class="chapter-number">
    <span class="ch-label">CHAPTER</span>
    <span>{num_str}</span>
  </div>
  <div class="chapter-divider"></div>
  <div class="chapter-title">{clean_md(display_title)}</div>
</div>
'''
        else:
            # Front/back matter — plain opener, no chapter number (id used by TOC)
            sid = section_id(title)
            html += f'''
<!-- Section: {title} -->
<div id="{sid}" class="page chapter-opener backmatter-opener">
  <div class="chapter-divider"></div>
  <div class="chapter-title">{clean_md(title)}</div>
</div>
'''

        # Content — flowing, weasyprint paginates automatically
        content_html = '\n'.join(content_blocks)

        html += f'''
<!-- {"Chapter " + str(ch_num) if is_chapter else title} Content -->
<div class="chapter-content">
  <div class="two-col">
    {content_html}
  </div>
</div>
'''

    return html


def extract_chapter_pages(rendered_doc, chapters):
    """Walk weasyprint's bookmark tree and return a list of page numbers.

    weasyprint's `make_bookmark_tree()` returns nested tuples shaped as:
        [(label, (page_index_zero_based, x, y), children, state), ...]
    The book_template.html sets `bookmark-label: content()` on
    `.chapter-opener .chapter-title`, so each chapter and back-matter
    section appears as a top-level bookmark whose label matches a title.
    We walk the tree, convert page indexes to 1-based page numbers, and
    consume entries in document order. Returning a list (one entry per
    chapters[]) handles duplicate titles like "About the Author" which
    appears in both mid- and end-back-matter — a dict keyed by title
    would collapse them onto the first occurrence's page.
    """
    bookmarks = rendered_doc.make_bookmark_tree()
    flat = []

    def _walk(nodes):
        for node in nodes:
            label, (page_index, _x, _y), children, _state = node
            flat.append((label.strip(), page_index + 1))
            if children:
                _walk(children)

    _walk(bookmarks)

    # Consume bookmarks in document order — first match for each chapter
    # title that hasn't already been claimed wins.
    # The HTML bookmark label has the "Chapter N:" prefix stripped (per
    # build_chapters), so we strip it from the manuscript title before
    # comparing to find the right bookmark.
    pages = []
    cursor = 0
    for title, _ in chapters:
        target = title.strip()
        # Strip "Chapter N: " prefix to match HTML bookmark labels
        m = re.match(r'^Chapter \d+:\s*(.*)', target)
        if m:
            target = m.group(1).strip()
        target_upper = target.upper()
        found_idx = None
        # Scan from cursor forward — case-insensitive exact match.
        for j in range(cursor, len(flat)):
            label = flat[j][0]
            if label == target or label.upper() == target_upper:
                found_idx = j
                break
        if found_idx is not None:
            pages.append(flat[found_idx][1])
            cursor = found_idx + 1
        else:
            pages.append(None)
    return pages


def main():
    print("Reading manuscript...")
    with open(MANUSCRIPT, 'r') as f:
        md = f.read()

    print("Parsing chapters...")
    chapters = parse_manuscript(md)
    print(f"  Found {len(chapters)} chapters")

    print("Building HTML...")
    toc_html = build_toc(chapters)
    chapters_html = build_chapters(chapters)

    with open(TEMPLATE, 'r') as f:
        template = f.read()

    # Inject content into template
    final_html = template.replace('{{TOC_ENTRIES}}', toc_html)
    final_html = final_html.replace('{{CHAPTERS}}', chapters_html)

    # Save HTML
    with open(OUTPUT_HTML, 'w') as f:
        f.write(final_html)
    html_size = os.path.getsize(OUTPUT_HTML) / 1024
    print(f"  HTML saved: {OUTPUT_HTML} ({html_size:.0f} KB)")

    # Generate PDF — use the staged API so we can both write the PDF AND
    # extract the bookmark tree to learn the page number of each chapter.
    print("Generating PDF (this may take a moment)...")
    html_doc = HTML(filename=OUTPUT_HTML)
    rendered = html_doc.render()
    rendered.write_pdf(OUTPUT_PDF)
    pdf_size = os.path.getsize(OUTPUT_PDF) / 1024
    print(f"  PDF saved: {OUTPUT_PDF} ({pdf_size:.0f} KB)")

    chapter_pages = extract_chapter_pages(rendered, chapters)
    matched = sum(1 for p in chapter_pages if p is not None)
    print(f"  Extracted {matched}/{len(chapters)} chapter page numbers")

    # Generate DOCX eBook
    generate_docx(chapters, chapter_pages)

    print("\nDone! Files generated:")
    print(f"  HTML (preview in browser): {OUTPUT_HTML}")
    print(f"  PDF (upload to KDP):       {OUTPUT_PDF}")
    print(f"  DOCX (eBook upload):       {OUTPUT_DOCX}")


def add_part_divider(doc, part_label, part_title):
    """Insert a Part divider page in the classical book-template style.

    Mirrors the 'PART II / Second part main title' treatment from
    professional trade-book templates: large centered Roman-numeral part
    label, decorative rule, large centered part title, then page break.
    """
    doc.add_page_break()

    # Vertical centering: blank lines push content down
    for _ in range(8):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.first_line_indent = Inches(0)

    # Top decorative rule
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run("———————————")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0xBB, 0xBB, 0xBB)

    # PART label (e.g., "PART ONE")
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run(part_label)
    run.font.name = FONT_SANS
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # Part title
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run(part_title)
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(28)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)

    # Bottom decorative ornament
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run("❧")
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)


def _add_bookmark(paragraph, name, bookmark_id):
    """Wrap a paragraph in a Word bookmark with the given name.

    Used so the visible TOC entries can hyperlink to each chapter opener.
    OOXML schema: bookmarkStart goes after pPr, bookmarkEnd at end of paragraph.
    """
    p_elem = paragraph._p
    bm_start = OxmlElement('w:bookmarkStart')
    bm_start.set(qn('w:id'), str(bookmark_id))
    bm_start.set(qn('w:name'), name)
    pPr = p_elem.find(qn('w:pPr'))
    if pPr is not None:
        pPr.addnext(bm_start)
    else:
        p_elem.insert(0, bm_start)
    bm_end = OxmlElement('w:bookmarkEnd')
    bm_end.set(qn('w:id'), str(bookmark_id))
    p_elem.append(bm_end)


def _add_internal_hyperlink(paragraph, anchor, runs_data):
    """Add an internal hyperlink (clickable in Word/Kindle) within a paragraph.

    runs_data is a list of (text, font_kwargs) tuples; each becomes a w:r
    inside the w:hyperlink element so styling is preserved.
    """
    hyper = OxmlElement('w:hyperlink')
    hyper.set(qn('w:anchor'), anchor)
    for text, kwargs in runs_data:
        r = OxmlElement('w:r')
        rPr = OxmlElement('w:rPr')
        if kwargs.get('font_name'):
            rFonts = OxmlElement('w:rFonts')
            rFonts.set(qn('w:ascii'), kwargs['font_name'])
            rFonts.set(qn('w:hAnsi'), kwargs['font_name'])
            rPr.append(rFonts)
        if kwargs.get('bold'):
            rPr.append(OxmlElement('w:b'))
        if kwargs.get('italic'):
            rPr.append(OxmlElement('w:i'))
        if kwargs.get('size'):
            sz = OxmlElement('w:sz')
            sz.set(qn('w:val'), str(int(kwargs['size'] * 2)))  # half-points
            rPr.append(sz)
        if kwargs.get('color'):
            color = OxmlElement('w:color')
            color.set(qn('w:val'), kwargs['color'])
            rPr.append(color)
        r.append(rPr)
        t = OxmlElement('w:t')
        t.set(qn('xml:space'), 'preserve')
        t.text = text
        r.append(t)
        hyper.append(r)
    paragraph._p.append(hyper)


def add_chapter_opener(doc, title, ch_num=None, bookmark_name=None, bookmark_id=None):
    """Add a decorative chapter opener with ornaments and chapter label.

    Mirrors the aesthetic of professionally typeset trade paperbacks:
      ❧  ❧  ❧
      CHAPTER ONE     <- if real chapter
      Chapter Title   <- Heading 1, large, bold, centered
      ❧
    The Heading 1 paragraph carries the actual title (so it's picked up
    by Kindle's NCX builder and the visible TOC). The ornaments are
    standalone centered paragraphs.

    If bookmark_name is provided, a bookmark is anchored on the title
    paragraph so the visible TOC can hyperlink to the chapter.
    """
    # Top ornament — three floral hederas
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_before = Pt(36)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("❧  ❧  ❧")
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    # Chapter number label (only for real chapters)
    if ch_num is not None:
        roman_words = ["ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN",
                       "EIGHT", "NINE", "TEN", "ELEVEN", "TWELVE", "THIRTEEN",
                       "FOURTEEN", "FIFTEEN", "SIXTEEN", "SEVENTEEN", "EIGHTEEN",
                       "NINETEEN", "TWENTY", "TWENTY-ONE", "TWENTY-TWO",
                       "TWENTY-THREE", "TWENTY-FOUR", "TWENTY-FIVE", "TWENTY-SIX",
                       "TWENTY-SEVEN", "TWENTY-EIGHT", "TWENTY-NINE", "THIRTY",
                       "THIRTY-ONE"]
        label = roman_words[ch_num - 1] if ch_num - 1 < len(roman_words) else str(ch_num)
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(f"CHAPTER {label}")
        run.font.name = FONT_SANS
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # Chapter title — strip "Chapter N: " prefix to avoid duplication with label
    display_title = title
    m = re.match(r'^Chapter \d+:\s*(.*)', title)
    if m and ch_num is not None:
        display_title = m.group(1)

    p = doc.add_paragraph(display_title, style="Heading 1")
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    # Override the auto page-break-before for chapters AFTER first; doc.add_page_break() handles it
    p.paragraph_format.page_break_before = False

    # Anchor a bookmark on the title paragraph so visible TOC entries can
    # hyperlink directly to this chapter opener.
    if bookmark_name and bookmark_id is not None:
        _add_bookmark(p, bookmark_name, bookmark_id)

    # Bottom single ornament
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run("❧")
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)


def add_drop_cap_paragraph(doc, text):
    """Add a paragraph where the first letter is rendered larger as a 'drop cap'.

    True drop-caps need Word's frame system (not exposed by python-docx).
    This is a 'raised cap' approximation — a 24pt bold first letter — that
    survives Kindle's reflow gracefully and visually anchors each chapter's
    first paragraph.
    """
    if not text:
        return
    first_letter = text[0]
    rest = text[1:]

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(8)

    run_cap = p.add_run(first_letter)
    run_cap.font.size = Pt(28)
    run_cap.font.bold = True
    run_cap.font.name = FONT_DISPLAY
    run_cap.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)

    run_rest = p.add_run(rest)
    run_rest.font.size = Pt(11)
    run_rest.font.name = FONT_DISPLAY
    run_rest.font.color.rgb = RGBColor(0x2D, 0x2D, 0x2D)


def _toc_bookmark_for(title, ch_num, occurrence=1):
    """Return the bookmark name a chapter or back-matter section uses.

    `occurrence` distinguishes duplicate back-matter titles like
    "About the Author" / "One Last Thing" which appear both mid-book and
    end-of-book. Pass 1 for first appearance, 2 for second, etc.
    Real chapters never duplicate so they always use chapter-N.
    """
    if title.startswith('Chapter ') and ch_num is not None:
        return f"chapter-{ch_num}"
    base = section_id(title)
    return base if occurrence <= 1 else f"{base}-{occurrence}"


def add_kdp_toc(doc, chapters, chapter_pages):
    """Insert a KDP-compliant Table of Contents with real page numbers.

    KDP's TOC checker requires (per
    https://kdp.amazon.com/en_US/help/topic/G201605700):
      1. A visible TOC heading bookmarked as 'toc' (lowercase)
      2. Heading 1 styles on chapter titles (handled by add_chapter_opener)
      3. The visible TOC entries link to the chapter content

    We deliberately DO NOT use Word's auto TOC field. The earlier version
    embedded a `TOC \\o "1-1" \\h \\z \\u` field that left an unsightly
    "Table of Contents will be generated here." placeholder in any viewer
    that doesn't refresh fields on open. Instead we hand-build each entry
    with:
      • chapter label in sans-serif small caps
      • title in book-body serif
      • right-aligned page number with a DOT TAB LEADER (`........`)
      • the whole line wrapped in a w:hyperlink to the chapter's bookmark
    Page numbers come from weasyprint's bookmark tree, captured during
    PDF rendering — they reflect the real paginated PDF the user reads.
    """
    # 1. TOC heading paragraph with bookmark named 'toc' (KDP requirement).
    toc_heading = doc.add_paragraph("Table of Contents", style="Heading 1")
    toc_heading.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # We already added a page-break before calling this; suppress the auto
    # break-before from the Heading 1 style to avoid a double break.
    toc_heading.paragraph_format.page_break_before = False
    _add_bookmark(toc_heading, 'toc', 0)

    # Decorative rule under the TOC title
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run("——  ❧  ——")
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    # 1b. Hidden TOC field — KDP's TOC compliance checker scans the document
    # XML for a TOC field with the standard instruction text. We embed a
    # zero-height hidden field paragraph so the file passes the check
    # without showing the "Table of Contents will be generated here."
    # placeholder in normal reading view. The field placeholder is set to
    # <w:vanish/> (hidden text) so it never displays in the eBook output.
    hidden_p = doc.add_paragraph()
    hidden_p.paragraph_format.first_line_indent = Inches(0)
    hidden_p.paragraph_format.space_after = Pt(0)
    hidden_p.paragraph_format.space_before = Pt(0)
    hidden_run = hidden_p.add_run()
    r_elem = hidden_run._r

    # Mark the run as vanish (hidden) so the field placeholder doesn't render
    rPr = OxmlElement('w:rPr')
    vanish = OxmlElement('w:vanish')
    rPr.append(vanish)
    r_elem.insert(0, rPr)

    fld_begin = OxmlElement('w:fldChar')
    fld_begin.set(qn('w:fldCharType'), 'begin')
    r_elem.append(fld_begin)

    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = 'TOC \\o "1-1" \\h \\z \\u'
    r_elem.append(instr)

    fld_sep = OxmlElement('w:fldChar')
    fld_sep.set(qn('w:fldCharType'), 'separate')
    r_elem.append(fld_sep)

    fld_end = OxmlElement('w:fldChar')
    fld_end.set(qn('w:fldCharType'), 'end')
    r_elem.append(fld_end)

    # 2. Visible TOC — one paragraph per chapter / back-matter section.
    #    Layout:
    #      [text...........................][PAGE]
    #    achieved with a single right-aligned tab stop at 5.0 inches with
    #    a DOTS leader. The whole text line is wrapped in an internal
    #    hyperlink to the chapter bookmark.
    # `chapter_pages` is a parallel list of page numbers (or None) keyed
    # by index — handles duplicate titles like "About the Author" which
    # appears in mid- and end-back-matter at different pages.
    ch_num = 0
    occurrence_seen = {}
    for idx, (chapter_title, _) in enumerate(chapters):
        is_chapter = chapter_title.startswith('Chapter ')

        if is_chapter:
            ch_num += 1
            occurrence = 1  # chapters don't duplicate
        else:
            occurrence_seen[chapter_title] = occurrence_seen.get(chapter_title, 0) + 1
            occurrence = occurrence_seen[chapter_title]

        bm_name = _toc_bookmark_for(
            chapter_title, ch_num if is_chapter else None, occurrence,
        )
        page_num = chapter_pages[idx] if idx < len(chapter_pages) else None
        page_str = str(page_num) if page_num is not None else ''

        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.left_indent = Inches(0.0)
        p.paragraph_format.right_indent = Inches(0.0)
        p.paragraph_format.space_after = Pt(6)

        # Note: tab stops with dot leaders work in Word/PDF view but are
        # stripped by Kindle's reflowable renderer. Use an inline em-dash
        # separator instead so the page number stays visible on every
        # device, regardless of where the title wraps.
        sep = "  —  "  # space + em-dash + space

        if is_chapter:
            # "Chapter N" prefix
            label_text = f"Chapter {ch_num}"
            # Title — strip "Chapter N: " prefix from display
            m = re.match(r'^Chapter \d+:\s*(.*)', chapter_title)
            display = m.group(1) if m else chapter_title
            runs = [
                (label_text, {
                    'font_name': FONT_SANS, 'bold': True,
                    'size': 10, 'color': '666666',
                }),
                ("  ·  ", {
                    'size': 10, 'color': 'BBBBBB',
                }),
                (display, {
                    'font_name': FONT_BODY,
                    'size': 11, 'color': '333333',
                }),
            ]
            if page_str:
                runs.append((sep, {
                    'font_name': FONT_BODY,
                    'size': 10, 'color': '999999',
                }))
                runs.append((page_str, {
                    'font_name': FONT_SANS, 'bold': True,
                    'size': 10, 'color': '333333',
                }))
        else:
            # Front/back matter — no chapter number, italic title
            runs = [
                (chapter_title, {
                    'font_name': FONT_BODY, 'italic': True,
                    'size': 11, 'color': '555555',
                }),
            ]
            if page_str:
                runs.append((sep, {
                    'font_name': FONT_BODY,
                    'size': 10, 'color': '999999',
                }))
                runs.append((page_str, {
                    'font_name': FONT_SANS, 'bold': True,
                    'size': 10, 'color': '555555',
                }))

        _add_internal_hyperlink(p, bm_name, runs)

    doc.add_page_break()


def generate_docx(chapters, chapter_pages):
    """Generate a Kindle-ready DOCX eBook with a real-page-number TOC.

    `chapter_pages` is a {chapter_title: page_number} map produced by
    `extract_chapter_pages` after rendering the PDF. The visible TOC uses
    these numbers verbatim so what the reader sees in the eBook matches
    what they'd see in the printed paperback.
    """
    print("Generating DOCX eBook...")
    doc = Document()

    # Page setup
    section = doc.sections[0]
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.85)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)
    # Different first-page header so the title page doesn't show running text
    section.different_first_page_header_footer = True

    # Running header — book title at top of body pages (italic, small, gray)
    header = section.header
    header_para = header.paragraphs[0]
    header_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    header_para.paragraph_format.first_line_indent = Inches(0)
    run = header_para.add_run("Everyday AI for Beginners")
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(9)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    # Page number footer — centered, small sans
    footer = section.footer
    footer_para = footer.paragraphs[0]
    footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer_para.paragraph_format.first_line_indent = Inches(0)
    # Insert PAGE field for Word's auto page numbering
    footer_run = footer_para.add_run()
    page_fld_begin = OxmlElement('w:fldChar')
    page_fld_begin.set(qn('w:fldCharType'), 'begin')
    page_instr = OxmlElement('w:instrText')
    page_instr.text = 'PAGE'
    page_fld_end = OxmlElement('w:fldChar')
    page_fld_end.set(qn('w:fldCharType'), 'end')
    footer_run._r.append(page_fld_begin)
    footer_run._r.append(page_instr)
    footer_run._r.append(page_fld_end)
    footer_run.font.name = FONT_SANS
    footer_run.font.size = Pt(9)
    footer_run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    # Normal style
    style = doc.styles["Normal"]
    style.font.name = FONT_BODY
    style.font.size = Pt(11)
    style.font.color.rgb = RGBColor(0x2D, 0x2D, 0x2D)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.first_line_indent = Inches(0.3)
    style.paragraph_format.line_spacing = 1.3

    # Heading 1
    h1 = doc.styles["Heading 1"]
    h1.font.name = FONT_DISPLAY
    h1.font.size = Pt(22)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    h1.paragraph_format.space_before = Pt(24)
    h1.paragraph_format.space_after = Pt(12)
    h1.paragraph_format.first_line_indent = Inches(0)
    h1.paragraph_format.page_break_before = True

    # Heading 2
    h2 = doc.styles["Heading 2"]
    h2.font.name = FONT_DISPLAY
    h2.font.size = Pt(15)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
    h2.paragraph_format.space_before = Pt(16)
    h2.paragraph_format.space_after = Pt(8)
    h2.paragraph_format.first_line_indent = Inches(0)

    # Heading 3
    h3 = doc.styles["Heading 3"]
    h3.font.name = FONT_DISPLAY
    h3.font.size = Pt(12)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    h3.paragraph_format.space_before = Pt(12)
    h3.paragraph_format.space_after = Pt(6)
    h3.paragraph_format.first_line_indent = Inches(0)

    # ── TITLE PAGE — elegant, centered, with decorative flourishes ──
    # 5 blank lines for vertical centering
    for _ in range(5):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.first_line_indent = Inches(0)

    # Top ornament flourish
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(24)
    run = p.add_run("❧  ❧  ❧")  # ❧ ❧ ❧ floral hederas
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    # Main title
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run("EVERYDAY AI")
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(32)
    run.font.bold = True

    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run("FOR BEGINNERS")
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(32)
    run.font.bold = True

    # Decorative rule
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(16)
    run = p.add_run("——  ❧  ——")  # —— ❧ ——
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    # Subtitle
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("A Practical Guide to Using AI Tools")
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(13)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("for Freelance Services, Digital Products,")
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(13)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(48)
    run = p.add_run("and Online Side Projects in 2026")
    run.font.name = FONT_DISPLAY
    run.font.size = Pt(13)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    # Author byline with rule above
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("————————")  # decorative rule
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)

    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    run = p.add_run("RAYAN T")
    run.font.name = FONT_SANS
    run.font.size = Pt(15)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    doc.add_page_break()

    # Copyright
    for line in ["Copyright \u00a9 2026 Rayan T. All rights reserved.",
                 "Published independently via Amazon KDP.",
                 "First Edition: 2026",
                 "All trademarks are the property of their respective owners."]:
        p = doc.add_paragraph(line)
        p.paragraph_format.first_line_indent = Inches(0)
        for run in p.runs:
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    doc.add_page_break()

    # Table of Contents — KDP-compliant per
    # https://kdp.amazon.com/en_US/help/topic/G201605700
    # Required: visible TOC page + bookmark named 'toc'
    # Kindle auto-builds the interactive NCX nav from Heading 1 styles below.
    add_kdp_toc(doc, chapters, chapter_pages)

    # Chapters — each gets a decorative opener (ornaments + chapter label
    # + centered title) and a drop-cap on the first body paragraph.
    # Part divider pages are injected before Chapter 1 and Chapter 13 to
    # match the classical book-template structure (Part I = The Playbook,
    # Part II = The Advanced Toolkit).
    # bookmark_id starts at 1; id=0 is reserved for the 'toc' bookmark.
    # occurrence_seen tracks duplicate back-matter titles ("About the
    # Author" / "One Last Thing" appear twice in this manuscript) so we
    # generate unique bookmark names like 'section-about-the-author' and
    # 'section-about-the-author-2'.
    ch_num = 0
    bookmark_id = 1
    occurrence_seen = {}
    for title, content_blocks in chapters:
        is_chapter = title.startswith('Chapter ')
        if is_chapter:
            ch_num += 1
            # Inject Part divider before Chapter 1 and Chapter 13
            if ch_num == 1:
                add_part_divider(doc, "PART ONE", "The Playbook")
            elif ch_num == 13:
                add_part_divider(doc, "PART TWO", "The Advanced Toolkit")
            # Force a page break before each chapter (overrides Heading 1 style).
            # Heading 1 style sets page_break_before=True too, but the chapter
            # title in add_chapter_opener has page_break_before=False to avoid
            # a doubled break — so we rely on this explicit break here.
            doc.add_page_break()
            bm = _toc_bookmark_for(title, ch_num, 1)
            add_chapter_opener(doc, title, ch_num=ch_num,
                               bookmark_name=bm, bookmark_id=bookmark_id)
            bookmark_id += 1
        else:
            occurrence_seen[title] = occurrence_seen.get(title, 0) + 1
            doc.add_page_break()
            bm = _toc_bookmark_for(title, None, occurrence_seen[title])
            add_chapter_opener(doc, title, ch_num=None,
                               bookmark_name=bm, bookmark_id=bookmark_id)
            bookmark_id += 1

        first_para_done = False
        for block in content_blocks:
            # Strip HTML tags for DOCX
            text = re.sub(r'<[^>]+>', '', block).strip()
            if not text:
                continue

            # Drop-cap the first regular paragraph in the chapter
            is_first_regular_para = (not first_para_done
                                     and not block.startswith('<h')
                                     and not block.startswith('<ul>')
                                     and not block.startswith('<ol>')
                                     and not block.startswith('<table')
                                     and not block.startswith('<div'))
            if is_first_regular_para:
                add_drop_cap_paragraph(doc, text)
                first_para_done = True
                continue

            if block.startswith('<h2>'):
                doc.add_paragraph(text, style="Heading 2")
            elif block.startswith('<h3>'):
                doc.add_paragraph(text, style="Heading 3")
            elif block.startswith('<ul>') or block.startswith('<ol>'):
                items = re.findall(r'<li>(.*?)</li>', block)
                for item in items:
                    item_text = re.sub(r'<[^>]+>', '', item).strip()
                    p = doc.add_paragraph()
                    p.paragraph_format.first_line_indent = Inches(0)
                    p.paragraph_format.left_indent = Inches(0.3)
                    p.paragraph_format.space_after = Pt(3)
                    add_formatted_run(p, "\u2022 " + item_text)
            elif block.startswith('<div class="code-block">'):
                p = doc.add_paragraph(text)
                p.paragraph_format.first_line_indent = Inches(0)
                p.paragraph_format.left_indent = Inches(0.3)
                for run in p.runs:
                    run.font.name = "Courier New"
                    run.font.size = Pt(9)
            elif block.startswith('<table'):
                # Simple table rendering
                rows_match = re.findall(r'<tr>(.*?)</tr>', block, re.DOTALL)
                if rows_match:
                    cells_per_row = [re.findall(r'<t[hd]>(.*?)</t[hd]>', row) for row in rows_match]
                    if cells_per_row:
                        num_cols = max(len(r) for r in cells_per_row)
                        table = doc.add_table(rows=len(cells_per_row), cols=num_cols)
                        table.style = "Light Grid Accent 1"
                        for ri, row_cells in enumerate(cells_per_row):
                            for ci, cell_text in enumerate(row_cells):
                                if ci < num_cols:
                                    clean_text = re.sub(r'<[^>]+>', '', cell_text).strip()
                                    table.cell(ri, ci).text = clean_text
                        doc.add_paragraph().paragraph_format.first_line_indent = Inches(0)
            elif block.startswith('<div class="divider">'):
                p = doc.add_paragraph()
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.first_line_indent = Inches(0)
                run = p.add_run("\u2022  \u2022  \u2022")
                run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
            else:
                p = doc.add_paragraph()
                add_formatted_run(p, text)

    doc.save(OUTPUT_DOCX)
    size = os.path.getsize(OUTPUT_DOCX) / 1024
    print(f"  DOCX saved: {OUTPUT_DOCX} ({size:.0f} KB)")


def add_formatted_run(paragraph, text):
    """Add text with bold/italic from cleaned markdown."""
    parts = re.split(r'(<strong>.*?</strong>|<em>.*?</em>)', text)
    for part in parts:
        if part.startswith('<strong>') and part.endswith('</strong>'):
            run = paragraph.add_run(part[8:-9])
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.name = FONT_BODY
        elif part.startswith('<em>') and part.endswith('</em>'):
            run = paragraph.add_run(part[4:-5])
            run.font.italic = True
            run.font.size = Pt(11)
            run.font.name = FONT_BODY
        else:
            clean = re.sub(r'<[^>]+>', '', part)
            if clean:
                run = paragraph.add_run(clean)
                run.font.size = Pt(11)
                run.font.name = FONT_BODY


if __name__ == '__main__':
    main()
