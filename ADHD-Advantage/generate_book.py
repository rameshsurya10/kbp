"""
Generate KDP-ready PDF and eBook DOCX for "The ADHD Advantage"
- PDF:  6x9in trim, KDP margins (0.75in top/bottom, 0.875in gutter, 0.625in outside)
- DOCX: Kindle Create ready, Georgia serif, proper heading styles

Run:
    python3 generate_book.py
"""

import re
import os
from weasyprint import HTML
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER

BASE       = "/home/development1/Desktop/kbp/ADHD-Advantage"
# Manuscript is assembled from the 5 expanded-* source files, in reading order.
# These are the post-editorial-pass files and supersede the legacy
# THE-ADHD-ADVANTAGE-Complete-Manuscript.md source.
MANUSCRIPT_PARTS = [
    f"{BASE}/expanded-part1.md",
    f"{BASE}/expanded-part2.md",
    f"{BASE}/expanded-part3.md",
    f"{BASE}/expanded-part4.md",
    f"{BASE}/expanded-backmatter.md",
]
OUTPUT_HTML= f"{BASE}/ADHD-Advantage-Book.html"
OUTPUT_PDF = f"{BASE}/ADHD-Advantage-KDP.pdf"
OUTPUT_DOCX= f"{BASE}/ADHD-Advantage-eBook.docx"

# ─────────────────────────────────────────────────────────────
#  Book metadata
# ─────────────────────────────────────────────────────────────
TITLE    = "THE ADHD ADVANTAGE"
SUBTITLE = "An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm,\nand Thrive with ADHD"
AUTHOR   = "Rayan"


# ─────────────────────────────────────────────────────────────
#  Markdown → HTML helpers
# ─────────────────────────────────────────────────────────────

def clean_md(text):
    """Convert inline markdown to HTML."""
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.*?)\*',     r'<em>\1</em>',         text)
    text = re.sub(r'`(.*?)`',       r'<code>\1</code>',     text)
    # Em-dash normalisation
    text = text.replace(' — ', '\u2014')
    return text.strip()


def parse_table(lines):
    """Parse a markdown table into an HTML table."""
    rows = []
    for line in lines:
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if cells and not all(set(c) <= {'-', ':', ' '} for c in cells):
            rows.append(cells)
    if not rows:
        return ''
    html = '<table class="content-table">\n<thead><tr>'
    for cell in rows[0]:
        html += f'<th>{clean_md(cell)}</th>'
    html += '</tr></thead>\n<tbody>\n'
    for row in rows[1:]:
        html += '<tr>'
        for i, cell in enumerate(row):
            if i < len(rows[0]):
                html += f'<td>{clean_md(cell)}</td>'
        html += '</tr>\n'
    html += '</tbody></table>\n'
    return html


# ─────────────────────────────────────────────────────────────
#  Parse manuscript into structured sections
# ─────────────────────────────────────────────────────────────

def parse_manuscript(md_text):
    """
    Returns list of (title, part_label, content_blocks).
    part_label is set for the first section of a new Part (e.g. "PART ONE: …").
    """
    lines = md_text.split('\n')
    sections  = []
    cur_title   = None
    cur_part    = None      # current part label (shown on chapter openers)
    next_part   = None      # part heading that precedes the next section
    cur_content = []
    in_code = False
    code_lines  = []
    code_label  = ''
    in_table = False
    table_lines = []
    started = False

    # Heading markers we use to split sections
    SECTION_PREFIXES = ('## CHAPTER ', '## INTRODUCTION', '## CONCLUSION',
                        '## RESOURCES', '## GLOSSARY', '## ABOUT')

    def is_section_heading(line):
        return any(line.upper().startswith(p) for p in SECTION_PREFIXES)

    def flush():
        if cur_title is not None:
            sections.append((cur_title, cur_part, list(cur_content)))

    i = 0
    while i < len(lines):
        line = lines[i]

        # ── Code blocks ──
        if line.strip().startswith('```'):
            if in_code:
                content = '\n'.join(code_lines)
                cur_content.append(
                    f'<div class="code-block">'
                    f'<span class="code-label">{code_label}</span>'
                    f'<pre>{content}</pre></div>'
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

        # ── Tables ──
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
                cur_content.append(parse_table(table_lines))
                continue

        # ── Part headings (# PART …) — capture for the next chapter opener ──
        if line.startswith('# PART ') or line.startswith('# Part '):
            next_part = line[2:].strip()
            i += 1
            continue

        # ── Skip the top-level title heading and other # lines that are not Parts ──
        if line.startswith('# ') and not line.startswith('# PART ') and not line.startswith('# Part '):
            i += 1
            continue

        # ── Section headings (## CHAPTER / ## INTRODUCTION / etc.) ──
        if line.startswith('## ') and is_section_heading(line):
            flush()
            cur_title   = line[3:].strip()
            cur_part    = next_part   # attach the pending Part label
            next_part   = None
            cur_content = []
            started     = True
            i += 1
            continue

        if not started:
            i += 1
            continue

        # ── H2 sub-headings (inside a section) ──
        if line.startswith('## '):
            text = line[3:].strip()
            cur_content.append(f'<h2>{clean_md(text)}</h2>')
            i += 1
            continue

        # ── H3 sub-sub-headings ──
        if line.startswith('### '):
            text = line[4:].strip()
            cur_content.append(f'<h3>{clean_md(text)}</h3>')
            i += 1
            continue

        # ── Horizontal rules → decorative bullet divider ──
        if line.strip() == '---':
            cur_content.append('<div class="divider">&#8226; &nbsp; &#8226; &nbsp; &#8226;</div>')
            i += 1
            continue

        # ── Bullet lists ──
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            bullets = []
            while i < len(lines) and (
                lines[i].strip().startswith('- ') or lines[i].strip().startswith('* ')
            ):
                text = lines[i].strip()[2:]
                bullets.append(f'<li>{clean_md(text)}</li>')
                i += 1
            cur_content.append(f'<ul>{"".join(bullets)}</ul>')
            continue

        # ── Numbered lists ──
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
            cur_content.append(f'<ol>{"".join(items)}</ol>')
            continue

        # ── Blank lines ──
        if not line.strip():
            i += 1
            continue

        # ── Regular paragraph ──
        if line.strip():
            cur_content.append(f'<p>{clean_md(line.strip())}</p>')

        i += 1

    flush()
    return sections


# ─────────────────────────────────────────────────────────────
#  Build Table of Contents HTML
# ─────────────────────────────────────────────────────────────

def section_id(title):
    return 'sec-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')


def build_toc(sections):
    html = ''
    ch_num = 0
    cur_part = None

    for title, part_label, _ in sections:
        is_chapter  = title.upper().startswith('CHAPTER ')
        is_intro    = title.upper().startswith('INTRODUCTION')
        is_backmatter = not is_chapter and not is_intro

        # Detect sub-chapter labels like "CHAPTER 3B: …" that should not
        # increment the main chapter counter and should display verbatim.
        sub_match = re.match(r'^CHAPTER\s+(\d+[A-Za-z]+):\s*(.*)', title, flags=re.IGNORECASE)

        # Part heading separator
        if part_label and part_label != cur_part:
            cur_part = part_label
            html += f'<div class="toc-part-label">{clean_md(part_label)}</div>\n'

        if is_chapter and sub_match:
            sub_label = sub_match.group(1).upper()   # e.g. "3B"
            display   = sub_match.group(2).strip()
            anchor    = f'chapter-{sub_label.lower()}'
            html += f'''<div class="toc-entry">
  <span class="toc-num">{sub_label}</span>
  <span class="toc-title">{clean_md(display)}</span>
  <span class="toc-dots"></span>
  <a class="toc-pg" href="#{anchor}"></a>
</div>\n'''
        elif is_chapter:
            ch_num += 1
            num_str = f'{ch_num:02d}'
            anchor  = f'chapter-{ch_num}'
            display = re.sub(r'^CHAPTER\s+\d+:\s*', '', title, flags=re.IGNORECASE)
            html += f'''<div class="toc-entry">
  <span class="toc-num">{num_str}</span>
  <span class="toc-title">{clean_md(display)}</span>
  <span class="toc-dots"></span>
  <a class="toc-pg" href="#{anchor}"></a>
</div>\n'''
        elif is_intro:
            sid     = section_id(title)
            display = re.sub(r'^INTRODUCTION:\s*', '', title, flags=re.IGNORECASE)
            html += f'''<div class="toc-entry toc-frontmatter">
  <span class="toc-num">&mdash;</span>
  <span class="toc-title">{clean_md(display)}</span>
  <span class="toc-dots"></span>
  <a class="toc-pg" href="#{sid}"></a>
</div>\n'''
        else:
            sid = section_id(title)
            html += f'''<div class="toc-entry toc-backmatter">
  <span class="toc-num">&mdash;</span>
  <span class="toc-title">{clean_md(title)}</span>
  <span class="toc-dots"></span>
  <a class="toc-pg" href="#{sid}"></a>
</div>\n'''

    return html


# ─────────────────────────────────────────────────────────────
#  Build chapter / section HTML
# ─────────────────────────────────────────────────────────────

def build_sections_html(sections):
    html  = ''
    ch_num = 0

    for title, part_label, content_blocks in sections:
        is_chapter = title.upper().startswith('CHAPTER ')
        is_intro   = title.upper().startswith('INTRODUCTION')

        # Sub-chapter opener (e.g. "CHAPTER 3B: …") keeps the previous
        # counter and displays the alphanumeric label verbatim.
        sub_match = re.match(r'^CHAPTER\s+(\d+[A-Za-z]+):\s*(.*)', title, flags=re.IGNORECASE)

        if is_chapter and sub_match:
            sub_label = sub_match.group(1).upper()
            display   = sub_match.group(2).strip()
            anchor    = f'chapter-{sub_label.lower()}'

            teaser = ''
            for block in content_blocks:
                if block.startswith('<p>'):
                    teaser = re.sub(r'<[^>]+>', '', block)[:220].strip() + '…'
                    break

            part_html = ''
            if part_label:
                part_html = f'<div class="chapter-part-label">{clean_md(part_label)}</div>'

            html += f'''
<div id="{anchor}" class="chapter-opener">
  {part_html}
  <div class="chapter-number">
    <span class="ch-word">CHAPTER</span>
    <span class="ch-num">{sub_label}</span>
  </div>
  <div class="chapter-rule"></div>
  <h1 class="chapter-title">{clean_md(display)}</h1>
  <p class="chapter-teaser">{teaser}</p>
</div>
'''
        elif is_chapter:
            ch_num += 1
            num_str  = f'{ch_num:02d}'
            anchor   = f'chapter-{ch_num}'
            display  = re.sub(r'^CHAPTER\s+\d+:\s*', '', title, flags=re.IGNORECASE)

            # Extract first paragraph as chapter-opener teaser
            teaser = ''
            for block in content_blocks:
                if block.startswith('<p>'):
                    teaser = re.sub(r'<[^>]+>', '', block)[:220].strip() + '…'
                    break

            part_html = ''
            if part_label:
                part_html = f'<div class="chapter-part-label">{clean_md(part_label)}</div>'

            html += f'''
<div id="{anchor}" class="chapter-opener">
  {part_html}
  <div class="chapter-number">
    <span class="ch-word">CHAPTER</span>
    <span class="ch-num">{num_str}</span>
  </div>
  <div class="chapter-rule"></div>
  <h1 class="chapter-title">{clean_md(display)}</h1>
  <p class="chapter-teaser">{teaser}</p>
</div>
'''
        elif is_intro:
            sid     = section_id(title)
            display = re.sub(r'^INTRODUCTION:\s*', '', title, flags=re.IGNORECASE)
            html += f'''
<div id="{sid}" class="chapter-opener intro-opener">
  <div class="chapter-rule"></div>
  <h1 class="chapter-title">Introduction</h1>
  <p class="chapter-subtitle">{clean_md(display)}</p>
</div>
'''
        else:
            sid = section_id(title)
            html += f'''
<div id="{sid}" class="chapter-opener backmatter-opener">
  <div class="chapter-rule"></div>
  <h1 class="chapter-title">{clean_md(title)}</h1>
</div>
'''

        # Content body — WeasyPrint paginates naturally
        html += f'''<div class="chapter-content">
{"".join(content_blocks)}
</div>
'''

    return html


# ─────────────────────────────────────────────────────────────
#  CSS + HTML template
# ─────────────────────────────────────────────────────────────

CSS = """
/* ── KDP 6x9" Print Setup ──────────────────────────────── */
@page {
  size: 6in 9in;
  @bottom-center {
    content: counter(page);
    font-size: 8pt;
    font-family: Georgia, 'Times New Roman', serif;
    color: #888888;
  }
}

/* Mirrored margins for KDP paperback: gutter (binding edge) needs >=0.75" for 533-page books.
   Recto (odd) has gutter on LEFT; verso (even) has gutter on RIGHT. */
@page :right { margin: 0.75in 0.625in 0.75in 0.875in; }
@page :left  { margin: 0.75in 0.875in 0.75in 0.625in; }

/* No page numbers on cover / copyright / TOC front matter */
@page cover-page    { margin: 0.75in 0.875in 0.75in 0.875in; @bottom-center { content: none; } }
@page copyright-pg  { margin: 0.75in 0.875in 0.75in 0.875in; @bottom-center { content: none; } }
@page toc-pg        { margin: 0.75in 0.875in 0.75in 0.875in; @bottom-center { content: none; } }

/* ── Reset ──────────────────────────────────────────────── */
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }

/* ── Typography ─────────────────────────────────────────── */
:root {
  --black:      #000000;
  --dark:       #1a1a1a;
  --body-color: #2d2d2d;
  --mid:        #555555;
  --light:      #888888;
  --rule:       #cccccc;
  --bg-tint:    #f7f7f7;
  --white:      #ffffff;
}

body {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 10.5pt;
  line-height: 1.55;
  color: var(--body-color);
  background: var(--white);
  hyphens: auto;
}

/* ── Cover Page ─────────────────────────────────────────── */
.cover-page {
  page: cover-page;
  page-break-before: always;
  page-break-after: always;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 7.5in;
  text-align: center;
}

.cover-book-title {
  font-family: Georgia, serif;
  font-size: 32pt;
  font-weight: bold;
  color: var(--black);
  letter-spacing: 0.03em;
  line-height: 1.15;
  margin-bottom: 0.25in;
  text-transform: uppercase;
  /* CRITICAL: never hyphenate the book title — Amazon reviewers see this */
  hyphens: none !important;
  -webkit-hyphens: none !important;
  word-break: keep-all;
  overflow-wrap: normal;
  max-width: 5in;
}

.cover-rule {
  width: 2in;
  height: 2px;
  background: var(--black);
  margin: 0.2in auto;
}

.cover-subtitle {
  font-family: Georgia, serif;
  font-size: 11pt;
  font-style: italic;
  color: var(--mid);
  line-height: 1.6;
  max-width: 4.5in;
  margin: 0 auto 0.35in;
  /* CRITICAL: never hyphenate the subtitle either */
  hyphens: none !important;
  -webkit-hyphens: none !important;
  word-break: keep-all;
  overflow-wrap: normal;
}

.cover-author {
  font-family: Georgia, serif;
  font-size: 13pt;
  color: var(--dark);
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

/* ── Copyright Page ─────────────────────────────────────── */
.copyright-page {
  page: copyright-pg;
  page-break-before: always;
  page-break-after: always;
  /* Allow content to flow to second page if needed (legal disclaimer can be long) */
  display: block;
  padding-top: 0.1in;
  padding-bottom: 0.2in;
}

.copyright-page p {
  font-family: Georgia, serif;
  font-size: 8pt;
  color: var(--mid);
  line-height: 1.55;
  margin-bottom: 0.08in;
  text-align: justify;
}

.copyright-page .copyright-title {
  font-size: 11pt;
  font-weight: bold;
  color: var(--dark);
  margin-bottom: 0.05in;
  text-align: left;
}

.copyright-page .disclaimer-heading {
  font-family: Georgia, serif;
  font-size: 8.5pt;
  font-weight: bold;
  color: var(--dark);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  margin-top: 0.18in;
  margin-bottom: 0.08in;
  padding-top: 0.1in;
  border-top: 0.5px solid var(--rule);
  text-align: left;
}

.copyright-page .crisis-callout {
  margin-top: 0.12in;
  margin-bottom: 0.06in;
  font-weight: 600;
  color: var(--dark);
}

.copyright-page .crisis-list {
  font-family: Georgia, serif;
  font-size: 8pt;
  color: var(--mid);
  line-height: 1.55;
  margin: 0.05in 0 0.1in 0.2in;
  padding-left: 0.15in;
}

.copyright-page .crisis-list li {
  margin-bottom: 0.05in;
}

.copyright-page .isbn-block {
  margin-top: 0.15in;
  padding-top: 0.1in;
  border-top: 0.5px solid var(--rule);
  font-size: 7.5pt;
}

/* ── TOC Page ───────────────────────────────────────────── */
.toc-page {
  page: toc-pg;
  page-break-before: always;
  page-break-after: always;
  padding-top: 0.1in;
}

.toc-heading {
  font-family: Georgia, serif;
  font-size: 22pt;
  font-weight: bold;
  color: var(--black);
  margin-bottom: 0.35in;
  letter-spacing: 0.02em;
  text-transform: uppercase;
}

.toc-part-label {
  font-family: Georgia, serif;
  font-size: 7.5pt;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 0.18em;
  color: var(--light);
  margin-top: 0.22in;
  margin-bottom: 0.1in;
}

.toc-entry {
  display: flex;
  align-items: flex-start;
  padding: 0.07in 0 0.05in;
  border-bottom: 0.5px solid #efefef;
  /* Long titles wrap to a second line; page number stays right-aligned at first baseline */
  flex-wrap: nowrap;
}

.toc-entry .toc-num {
  font-family: Georgia, serif;
  font-size: 8pt;
  font-weight: bold;
  color: var(--black);
  width: 0.38in;
  flex-shrink: 0;
}

.toc-entry .toc-title {
  font-family: Georgia, serif;
  font-size: 9.5pt;
  color: var(--dark);
  /* Long titles flow to second line at word boundaries */
  flex: 1 1 auto;
  min-width: 0;
  overflow-wrap: break-word;
  word-wrap: break-word;
  white-space: normal;
  hyphens: none;
  -webkit-hyphens: none;
  line-height: 1.35;
  padding-right: 0.06in;
}

.toc-entry .toc-dots {
  /* Hide dots when title is long — they introduce layout fragility.
     Page numbers right-align via toc-pg's flex anchor. */
  display: none;
}

.toc-entry .toc-pg {
  font-family: Georgia, serif;
  font-size: 8.5pt;
  color: var(--mid);
  text-decoration: none;
  /* CRITICAL: page number always visible, never shrinks */
  flex: 0 0 auto;
  min-width: 0.25in;
  text-align: right;
  white-space: nowrap;
}
.toc-entry .toc-pg::after {
  content: target-counter(attr(href url), page);
}

.toc-frontmatter .toc-num,
.toc-backmatter  .toc-num {
  color: var(--light);
  font-style: italic;
}

/* ── Chapter Opener ─────────────────────────────────────── */
.chapter-opener {
  page-break-before: always;
  page-break-after: always;
  padding-top: 0.6in;
  min-height: 7.5in;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}

.chapter-part-label {
  font-family: Georgia, serif;
  font-size: 7pt;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: var(--light);
  margin-bottom: 0.35in;
}

.chapter-number {
  margin-bottom: 0.18in;
}

.chapter-number .ch-word {
  font-family: Georgia, serif;
  font-size: 7.5pt;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 0.22em;
  color: var(--light);
  display: block;
}

.chapter-number .ch-num {
  font-family: Georgia, serif;
  font-size: 52pt;
  font-weight: bold;
  color: var(--black);
  line-height: 1;
  display: block;
}

.chapter-rule {
  width: 1in;
  height: 2px;
  background: var(--black);
  margin-bottom: 0.25in;
}

h1.chapter-title {
  font-family: Georgia, serif;
  font-size: 22pt;
  font-weight: bold;
  color: var(--black);
  line-height: 1.15;
  margin-bottom: 0.25in;
  max-width: 4.2in;
  text-transform: uppercase;
  letter-spacing: 0.01em;
}

.chapter-subtitle,
.chapter-teaser {
  font-family: Georgia, serif;
  font-size: 9.5pt;
  font-style: italic;
  color: var(--mid);
  line-height: 1.65;
  max-width: 3.8in;
}

.intro-opener h1,
.backmatter-opener h1 {
  max-width: 100%;
}

/* ── Content Body ───────────────────────────────────────── */
.chapter-content {
  margin-top: 0.15in;
}

.chapter-content p {
  text-indent: 1.5em;
  margin-bottom: 0;
  margin-top: 0;
  orphans: 3;
  widows: 3;
}

/* No indent on paragraphs that directly follow a heading */
.chapter-content h2 + p,
.chapter-content h3 + p,
.chapter-content .divider + p,
.chapter-content ul + p,
.chapter-content ol + p,
.chapter-content table + p {
  text-indent: 0;
}

/* Drop the indent on the first paragraph of each chapter body */
.chapter-content > p:first-child {
  text-indent: 0;
}

.chapter-content h2 {
  font-family: Georgia, serif;
  font-size: 14pt;
  font-weight: bold;
  color: var(--black);
  margin-top: 0.3in;
  margin-bottom: 0.1in;
  line-height: 1.25;
  page-break-after: avoid;
}

.chapter-content h3 {
  font-family: Georgia, serif;
  font-size: 11pt;
  font-weight: bold;
  font-style: italic;
  color: var(--dark);
  margin-top: 0.2in;
  margin-bottom: 0.08in;
  page-break-after: avoid;
}

.chapter-content strong {
  font-weight: bold;
  color: var(--dark);
}

.chapter-content em {
  font-style: italic;
}

.divider {
  text-align: center;
  color: var(--light);
  margin: 0.25in 0;
  font-size: 10pt;
  letter-spacing: 0.3em;
}

/* ── Lists ──────────────────────────────────────────────── */
.chapter-content ul,
.chapter-content ol {
  margin: 0.12in 0 0.12in 1.3em;
  padding: 0;
}

.chapter-content li {
  margin-bottom: 0.06in;
  line-height: 1.5;
  font-size: 10.5pt;
}

.chapter-content ul li {
  list-style-type: disc;
}

/* ── Tables ─────────────────────────────────────────────── */
.content-table {
  width: 100%;
  border-collapse: collapse;
  margin: 0.2in 0;
  font-size: 9pt;
  font-family: Georgia, serif;
}

.content-table th {
  background: var(--dark);
  color: var(--white);
  font-weight: bold;
  text-align: left;
  padding: 0.07in 0.1in;
  font-size: 8.5pt;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.content-table td {
  padding: 0.06in 0.1in;
  border-bottom: 0.5px solid var(--rule);
  vertical-align: top;
  color: var(--body-color);
}

.content-table tr:nth-child(even) td {
  background: var(--bg-tint);
}

/* ── Code blocks ────────────────────────────────────────── */
.code-block {
  background: var(--bg-tint);
  border-left: 3px solid var(--dark);
  margin: 0.18in 0;
  padding: 0.1in 0.15in;
  font-size: 8pt;
  page-break-inside: avoid;
}

.code-block .code-label {
  font-family: Georgia, serif;
  font-size: 7pt;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--light);
  display: block;
  margin-bottom: 0.06in;
}

.code-block pre {
  font-family: 'Courier New', Courier, monospace;
  font-size: 8pt;
  color: var(--dark);
  white-space: pre-wrap;
  word-break: break-word;
}
"""


def build_full_html(toc_html, sections_html):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{TITLE}</title>
<style>
{CSS}
</style>
</head>
<body>

<!-- ════════════════════════════════════════
     COVER PAGE
     ════════════════════════════════════════ -->
<div class="cover-page">
  <div class="cover-book-title">{TITLE}</div>
  <div class="cover-rule"></div>
  <div class="cover-subtitle">{SUBTITLE.replace(chr(10), '<br>')}</div>
  <div class="cover-rule"></div>
  <div class="cover-author">By {AUTHOR}</div>
</div>

<!-- ════════════════════════════════════════
     COPYRIGHT PAGE — comprehensive disclaimer mirrors expanded-part1.md:14-37
     CRITICAL: do NOT shorten this. KDP "Look Inside" preview shows this page.
     Account-flagged authors lose legal protection if disclaimers don't appear here.
     ════════════════════════════════════════ -->
<div class="copyright-page">
  <p class="copyright-title">{TITLE}</p>
  <p>{SUBTITLE.replace(chr(10), ' ')}</p>
  <p>&nbsp;</p>
  <p><em>First Edition</em></p>
  <p>Copyright &copy; 2026 by {AUTHOR}. All rights reserved.</p>
  <p>No part of this publication may be reproduced, distributed, or transmitted in any form
  or by any means, including photocopying, recording, or other electronic or mechanical methods,
  without the prior written permission of the publisher, except in the case of brief quotations
  embodied in critical reviews and certain other noncommercial uses permitted by copyright law.</p>

  <p class="disclaimer-heading">IMPORTANT NOTE TO THE READER</p>

  <p>This book is for general educational and informational purposes only. It is not medical advice,
  clinical advice, legal advice, or a substitute for consultation with a qualified healthcare
  professional. <strong>The author is not a licensed physician, psychiatrist, psychologist, or other
  licensed clinician.</strong> This book reflects the author's personal experience living with ADHD
  and the author's synthesis of publicly available research; it does not reflect clinical practice
  and no clinical relationship is created by your reading it.</p>

  <p>ADHD is a medical condition. Decisions about diagnosis, evaluation, medication, therapy,
  supplements, or any other clinical intervention should be made in consultation with a qualified
  healthcare professional who knows your full medical history. The information in this book is not
  a substitute for professional evaluation, diagnosis, or treatment. Never disregard professional
  medical advice or delay seeking it because of something you read here.</p>

  <p>References to specific medications, supplements, therapies, platforms, products, services, or
  practitioners in this book are for informational context only and do not constitute endorsement,
  recommendation, or medical advice. Healthcare products, services, regulations, and platforms
  change over time; any specific information may be out of date by the time you read this. Always
  verify current information with your healthcare provider, the relevant regulatory agency, or the
  provider's current official website.</p>

  <p><strong>Individual results vary.</strong> Strategies that work for one person may not work for
  another. No outcome is guaranteed. To the fullest extent permitted by law, the author and
  publisher disclaim any liability for loss, injury, or damage of any kind arising from the use of
  or reliance on any information contained in this book.</p>

  <p class="crisis-callout"><strong>If you are in crisis or considering harming yourself, please
  stop reading and contact emergency services or a crisis line immediately:</strong></p>
  <ul class="crisis-list">
    <li><strong>988 Suicide &amp; Crisis Lifeline</strong> (US) &mdash; call or text 988</li>
    <li><strong>Crisis Text Line</strong> &mdash; text HOME to 741741 (US), 686868 (Canada), 85258 (UK)</li>
    <li><strong>Emergency services</strong> &mdash; 911 (US/Canada), 999 (UK), 112 (EU), or your local emergency number</li>
  </ul>

  <p>All names used in case studies and examples throughout this book are fictional or composite.
  Any resemblance to actual persons, living or dead, is coincidental.</p>

  <p>&nbsp;</p>
  <p>Printed in the United States of America</p>
  <div class="isbn-block">
    <p><em>ISBN provided by Amazon KDP at publication.</em></p>
    <p>First Edition: 2026</p>
  </div>
</div>

<!-- ════════════════════════════════════════
     DEDICATION
     ════════════════════════════════════════ -->
<div class="chapter-opener backmatter-opener" style="justify-content:center; text-align:center; min-height:7.5in;">
  <div class="chapter-rule" style="margin:0 auto 0.3in;"></div>
  <p style="font-style:italic; font-size:11pt; color:#555; max-width:3.5in; margin:0 auto; line-height:1.8;">
    For everyone who spent years wondering why their brain worked differently &mdash;
    and finally found out it had a name.<br><br>
    You were never lazy. You were never broken.<br>
    You were just running different software.
  </p>
  <div class="chapter-rule" style="margin:0.3in auto 0;"></div>
</div>

<!-- ════════════════════════════════════════
     TABLE OF CONTENTS
     ════════════════════════════════════════ -->
<div class="toc-page">
  <div class="toc-heading">Contents</div>
  {toc_html}
</div>

<!-- ════════════════════════════════════════
     CHAPTERS & BACK MATTER
     ════════════════════════════════════════ -->
{sections_html}

</body>
</html>"""


# ─────────────────────────────────────────────────────────────
#  DOCX eBook generation
# ─────────────────────────────────────────────────────────────

def add_formatted_run(para, text):
    """Add text preserving bold/italic from converted HTML."""
    parts = re.split(r'(<strong>.*?</strong>|<em>.*?</em>)', text)
    for part in parts:
        if part.startswith('<strong>') and part.endswith('</strong>'):
            r = para.add_run(part[8:-9])
            r.bold = True
            r.font.name = 'Georgia'
            r.font.size = Pt(11)
        elif part.startswith('<em>') and part.endswith('</em>'):
            r = para.add_run(part[4:-5])
            r.italic = True
            r.font.name = 'Georgia'
            r.font.size = Pt(11)
        else:
            clean = re.sub(r'<[^>]+>', '', part)
            if clean:
                r = para.add_run(clean)
                r.font.name = 'Georgia'
                r.font.size = Pt(11)


def generate_docx(sections):
    print("Generating DOCX eBook...")
    doc = Document()

    # ── Page layout ──
    sec = doc.sections[0]
    sec.page_width  = Inches(6)
    sec.page_height = Inches(9)
    sec.top_margin    = Inches(0.75)
    sec.bottom_margin = Inches(0.75)
    sec.left_margin   = Inches(0.875)   # gutter / inside
    sec.right_margin  = Inches(0.625)   # outside

    # ── Styles ──
    normal = doc.styles['Normal']
    normal.font.name = 'Georgia'
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor(0x2D, 0x2D, 0x2D)
    normal.paragraph_format.space_after        = Pt(0)
    normal.paragraph_format.first_line_indent  = Inches(0.25)
    normal.paragraph_format.line_spacing       = 1.4

    def _setup_heading(style_name, size, bold=True, space_before=18, space_after=8):
        s = doc.styles[style_name]
        s.font.name  = 'Georgia'
        s.font.size  = Pt(size)
        s.font.bold  = bold
        s.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        s.paragraph_format.space_before       = Pt(space_before)
        s.paragraph_format.space_after        = Pt(space_after)
        s.paragraph_format.first_line_indent  = Inches(0)
        s.paragraph_format.keep_with_next     = True
        return s

    h1 = _setup_heading('Heading 1', 20, space_before=0,  space_after=12)
    h1.paragraph_format.page_break_before = True

    _setup_heading('Heading 2', 14, space_before=20, space_after=8)
    _setup_heading('Heading 3', 11, space_before=14, space_after=6)

    # ── Title page ──
    for _ in range(5):
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.space_after = Pt(0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    r = p.add_run(TITLE)
    r.bold = True
    r.font.name = 'Georgia'
    r.font.size = Pt(28)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    r = p.add_run(SUBTITLE.replace('\n', ' '))
    r.italic = True
    r.font.name = 'Georgia'
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    for _ in range(3):
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.space_after = Pt(0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Inches(0)
    r = p.add_run(f'By {AUTHOR}')
    r.font.name = 'Georgia'
    r.font.size = Pt(14)

    doc.add_page_break()

    # ── Copyright page ──
    for line in [
        f'Copyright \u00a9 2026 by {AUTHOR}. All rights reserved.',
        '',
        'The information in this book is for educational purposes only and does not '
        'constitute medical advice. ADHD is a medical condition that should be diagnosed '
        'and treated by qualified healthcare professionals.',
        '',
        'All names used in case studies are fictional.',
        '',
        'ISBN: 978-X-XXXXXXX-XX-X (Paperback)',
        'ISBN: 978-X-XXXXXXX-XX-X (eBook)',
        'First Edition: 2026',
    ]:
        p = doc.add_paragraph(line)
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.space_after = Pt(4)
        for r in p.runs:
            r.font.name = 'Georgia'
            r.font.size = Pt(9)
            r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_page_break()

    # ── Table of Contents ──
    # Visible Contents page. The logical (NCX) TOC for Kindle "Go To" navigation
    # is auto-generated by KDP from the Heading 1 styles applied to chapter titles.
    toc_title = doc.add_paragraph()
    toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    toc_title.paragraph_format.first_line_indent = Inches(0)
    toc_title.paragraph_format.space_before = Pt(36)
    toc_title.paragraph_format.space_after = Pt(24)
    toc_run = toc_title.add_run('Contents')
    toc_run.bold = True
    toc_run.font.name = 'Georgia'
    toc_run.font.size = Pt(20)
    toc_run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    toc_ch_num = 0
    toc_current_part = None
    for toc_section_title, toc_part, _toc_content in sections:
        is_chapter = toc_section_title.upper().startswith('CHAPTER ')
        sub_match  = re.match(r'^CHAPTER\s+(\d+[A-Za-z]+):\s*(.*)', toc_section_title, flags=re.IGNORECASE)

        # Insert part-section divider when part changes
        if toc_part and toc_part != toc_current_part:
            toc_current_part = toc_part
            part_p = doc.add_paragraph()
            part_p.paragraph_format.first_line_indent = Inches(0)
            part_p.paragraph_format.space_before = Pt(14)
            part_p.paragraph_format.space_after = Pt(6)
            part_r = part_p.add_run(toc_part.upper())
            part_r.bold = True
            part_r.font.name = 'Georgia'
            part_r.font.size = Pt(10)
            part_r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

        if is_chapter and sub_match:
            toc_entry = f'Chapter {sub_match.group(1).upper()}: {sub_match.group(2).strip()}'
        elif is_chapter:
            toc_ch_num += 1
            toc_display = re.sub(r'^CHAPTER\s+\d+:\s*', '', toc_section_title, flags=re.IGNORECASE)
            toc_entry = f'Chapter {toc_ch_num}: {toc_display}'
        else:
            toc_entry = toc_section_title

        toc_p = doc.add_paragraph()
        toc_p.paragraph_format.first_line_indent = Inches(0)
        toc_p.paragraph_format.left_indent = Inches(0.15)
        toc_p.paragraph_format.space_after = Pt(4)

        # Right tab with dotted leader for standard book-TOC look
        toc_p.paragraph_format.tab_stops.add_tab_stop(
            Inches(4.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS
        )

        toc_entry_run = toc_p.add_run(toc_entry)
        toc_entry_run.font.name = 'Georgia'
        toc_entry_run.font.size = Pt(11)

        # Right side: chapter shorthand (Kindle has no fixed pages — show stable identifier)
        if is_chapter and sub_match:
            toc_right = f'Ch. {sub_match.group(1).upper()}'
        elif is_chapter:
            toc_right = f'Ch. {toc_ch_num}'
        else:
            toc_right = '—'
        toc_p.add_run('\t')
        right_run = toc_p.add_run(toc_right)
        right_run.font.name = 'Georgia'
        right_run.font.size = Pt(10)
        right_run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_page_break()

    # ── Chapters ──
    ch_num = 0
    for title, _part, content_blocks in sections:
        is_chapter = title.upper().startswith('CHAPTER ')
        sub_match  = re.match(r'^CHAPTER\s+(\d+[A-Za-z]+):\s*(.*)', title, flags=re.IGNORECASE)

        if is_chapter and sub_match:
            sub_label = sub_match.group(1).upper()
            display   = sub_match.group(2).strip()
            full_title = f'Chapter {sub_label}: {display}'
        elif is_chapter:
            ch_num += 1
            display = re.sub(r'^CHAPTER\s+\d+:\s*', '', title, flags=re.IGNORECASE)
            full_title = f'Chapter {ch_num}: {display}'
        else:
            full_title = title

        doc.add_paragraph(full_title, style='Heading 1')

        after_heading = True
        for block in content_blocks:
            raw_text = re.sub(r'<[^>]+>', '', block).strip()
            if not raw_text:
                continue

            if block.startswith('<h2>'):
                doc.add_paragraph(raw_text, style='Heading 2')
                after_heading = True

            elif block.startswith('<h3>'):
                doc.add_paragraph(raw_text, style='Heading 3')
                after_heading = True

            elif block.startswith('<ul>') or block.startswith('<ol>'):
                items = re.findall(r'<li>(.*?)</li>', block, re.DOTALL)
                is_ol = block.startswith('<ol>')
                for idx, item in enumerate(items):
                    item_clean = re.sub(r'<[^>]+>', '', item).strip()
                    p = doc.add_paragraph()
                    p.paragraph_format.first_line_indent = Inches(0)
                    p.paragraph_format.left_indent       = Inches(0.3)
                    p.paragraph_format.space_after       = Pt(3)
                    prefix = f'{idx+1}. ' if is_ol else '\u2022 '
                    add_formatted_run(p, prefix + item_clean)
                after_heading = False

            elif block.startswith('<div class="code-block">'):
                p = doc.add_paragraph()
                p.paragraph_format.first_line_indent = Inches(0)
                p.paragraph_format.left_indent       = Inches(0.3)
                p.paragraph_format.space_after       = Pt(6)
                r = p.add_run(raw_text)
                r.font.name = 'Courier New'
                r.font.size = Pt(9)
                after_heading = False

            elif block.startswith('<table'):
                rows_match = re.findall(r'<tr>(.*?)</tr>', block, re.DOTALL)
                if rows_match:
                    cells_per_row = [re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r) for r in rows_match]
                    if cells_per_row:
                        ncols = max(len(r) for r in cells_per_row)
                        tbl   = doc.add_table(rows=len(cells_per_row), cols=ncols)
                        tbl.style = 'Light Grid Accent 1'
                        for ri, row_cells in enumerate(cells_per_row):
                            for ci, cell_text in enumerate(row_cells):
                                if ci < ncols:
                                    tbl.cell(ri, ci).text = re.sub(r'<[^>]+>', '', cell_text).strip()
                        p = doc.add_paragraph()
                        p.paragraph_format.first_line_indent = Inches(0)
                after_heading = False

            elif block.startswith('<div class="divider">'):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.first_line_indent = Inches(0)
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after  = Pt(8)
                r = p.add_run('\u2022  \u2022  \u2022')
                r.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
                r.font.size = Pt(10)
                after_heading = False

            else:
                # Regular paragraph
                p = doc.add_paragraph()
                if after_heading:
                    p.paragraph_format.first_line_indent = Inches(0)
                    after_heading = False
                else:
                    p.paragraph_format.first_line_indent = Inches(0.25)
                p.paragraph_format.space_after = Pt(0)
                add_formatted_run(p, raw_text)

    doc.save(OUTPUT_DOCX)
    size = os.path.getsize(OUTPUT_DOCX) / 1024
    print(f"  DOCX saved: {OUTPUT_DOCX} ({size:.0f} KB)")


# ─────────────────────────────────────────────────────────────
#  Main
# ─────────────────────────────────────────────────────────────

def main():
    print("Reading manuscript...")
    parts = []
    for path in MANUSCRIPT_PARTS:
        with open(path, 'r', encoding='utf-8') as f:
            parts.append(f.read().strip('\n'))
        print(f"  Loaded: {os.path.basename(path)}")
    # Single newline between files so chapters flow without double-blank seams.
    md = '\n'.join(parts)

    print("Parsing sections...")
    sections = parse_manuscript(md)
    print(f"  Found {len(sections)} sections")
    for title, part, _ in sections:
        tag = f' [{part}]' if part else ''
        print(f"    - {title}{tag}")

    print("\nBuilding HTML...")
    toc_html      = build_toc(sections)
    sections_html = build_sections_html(sections)
    full_html     = build_full_html(toc_html, sections_html)

    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(full_html)
    html_kb = os.path.getsize(OUTPUT_HTML) / 1024
    print(f"  HTML saved: {OUTPUT_HTML} ({html_kb:.0f} KB)")

    print("\nGenerating PDF via WeasyPrint (this may take 30–90 seconds)...")
    html_doc = HTML(filename=OUTPUT_HTML)
    doc_pdf  = html_doc.render()
    n_pages  = len(doc_pdf.pages)
    doc_pdf.write_pdf(OUTPUT_PDF)
    pdf_kb   = os.path.getsize(OUTPUT_PDF) / 1024
    print(f"  PDF saved: {OUTPUT_PDF} ({pdf_kb:.0f} KB)")
    print(f"  Page count: {n_pages}")

    print()
    generate_docx(sections)

    print("\n" + "="*60)
    print("Files generated:")
    print(f"  HTML preview : {OUTPUT_HTML}")
    print(f"  PDF (KDP)    : {OUTPUT_PDF}  [{n_pages} pages]")
    print(f"  DOCX (eBook) : {OUTPUT_DOCX}")
    print("="*60)
    return n_pages


if __name__ == '__main__':
    main()
