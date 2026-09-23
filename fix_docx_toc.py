#!/usr/bin/env python3
"""Replace pandoc's unpopulated Word TOC field with a real, hyperlinked TOC.

Pandoc's docx writer emits a TOC *field code* (`TOC \\o "1-2" \\h \\z \\u`) and
leaves it empty — Word populates it when a human opens the file and refreshes.
KDP's converter never runs Word, so it sees a "Table of Contents" heading
followed by an empty paragraph and flags "Missing Table of Contents". The eBook
then ships with no navigable contents at all.

This rewrites that field into literal `w:hyperlink w:anchor=` entries pointing at
the bookmarks pandoc already emits before every heading, so the TOC is real for
any reader (Word, KDP, Kindle) without needing Word to compute anything.

    python3 fix_docx_toc.py <file.docx> [...]        # rewrite in place
    python3 fix_docx_toc.py --check <file.docx> [...] # report only, exit 1 if broken

Idempotent: a file whose TOC is already populated is left untouched.
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

# Levels to include, mirroring pandoc's default `\o "1-2"`.
LEVELS = (1, 2)
INDENT_TWIPS = {1: 0, 2: 340}

DOC = "word/document.xml"

# <w:bookmarkStart w:id=".." w:name=".."/> immediately followed by the heading
# paragraph it labels. Pandoc always emits them in this order.
HEADING_RE = re.compile(
    r'<w:bookmarkStart[^>]*w:name="(?P<name>[^"]+)"\s*/>\s*'
    r'<w:p>\s*<w:pPr>\s*<w:pStyle w:val="Heading(?P<level>[1-9])"\s*/>'
    r'(?P<rest>.*?)</w:p>',
    re.S,
)
TEXT_RE = re.compile(r"<w:t[^>]*>(.*?)</w:t>", re.S)

# The whole <w:sdt> block pandoc wraps its TOC field in.
SDT_RE = re.compile(
    r'<w:sdt>\s*<w:sdtPr>.*?Table of Contents.*?</w:sdtPr>\s*'
    r"<w:sdtContent>(?P<body>.*?)</w:sdtContent>\s*</w:sdt>",
    re.S,
)
FIELD_RE = re.compile(r'<w:instrText[^>]*>\s*TOC\s*\\', re.S)


def xml_escape(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def unescape(s):
    return (s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
             .replace("&quot;", '"').replace("&#39;", "'"))


def headings(xml):
    """Every (bookmark, level, text) triple eligible for the TOC, in order."""
    out = []
    for m in HEADING_RE.finditer(xml):
        level = int(m.group("level"))
        if level not in LEVELS:
            continue
        text = unescape("".join(TEXT_RE.findall(m.group("rest")))).strip()
        if text:
            out.append((m.group("name"), level, text))
    return out


def toc_xml(entries):
    parts = []
    for name, level, text in entries:
        parts.append(
            "<w:p><w:pPr>"
            f'<w:ind w:left="{INDENT_TWIPS[level]}" />'
            "<w:spacing w:before=\"0\" w:after=\"40\" />"
            "</w:pPr>"
            f'<w:hyperlink w:anchor="{xml_escape(name)}">'
            '<w:r><w:rPr><w:rStyle w:val="Hyperlink" /></w:rPr>'
            f'<w:t xml:space="preserve">{xml_escape(text)}</w:t>'
            "</w:r></w:hyperlink></w:p>"
        )
    return "".join(parts)


def rewrite(xml):
    """Return (new_xml, n_entries) or (None, reason) if nothing to do."""
    sdt = SDT_RE.search(xml)
    if not sdt:
        return None, "no TOC block found"
    body = sdt.group("body")
    if not FIELD_RE.search(body):
        return None, "TOC already populated"
    entries = headings(xml)
    if not entries:
        return None, "no bookmarked headings to link"

    # Keep the "Table of Contents" heading paragraph, drop the field paragraph.
    head = body.split("<w:p>", 1)[0] + body[body.index("<w:p>"):].split("</w:p>", 1)[0] + "</w:p>"

    # Amazon's Kindle Publishing Guidelines key the logical TOC (the NCX behind
    # the Kindle "Go To > Table of Contents" menu) off a bookmark named exactly
    # "toc". Without it KDP reports "Missing Table of Contents" even when the
    # TOC is present and fully hyperlinked, so wrap the heading in one.
    # Bookmark ids must not collide with pandoc's, which start at 0 and count up.
    toc_id = max([int(i) for i in re.findall(r'w:bookmarkStart w:id="(\d+)"', xml)] or [0]) + 1
    head = (f'<w:bookmarkStart w:id="{toc_id}" w:name="toc" />'
            + head + f'<w:bookmarkEnd w:id="{toc_id}" />')

    new_body = head + toc_xml(entries)
    return xml[:sdt.start("body")] + new_body + xml[sdt.end("body"):], len(entries)


def process(path, check_only):
    path = Path(path)
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        blobs = {n: z.read(n) for n in names}
    xml = blobs[DOC].decode("utf8")

    result, info = rewrite(xml)
    if result is None:
        ok = info == "TOC already populated"
        print(f"{'ok  ' if ok else 'SKIP'} {path.name}: {info}")
        return ok
    if check_only:
        print(f"BROKEN {path.name}: empty TOC field, {info} headings available")
        return False

    shutil.copy2(path, path.with_suffix(path.suffix + ".bak"))
    blobs[DOC] = result.encode("utf8")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:                      # preserve original entry order
            z.writestr(n, blobs[n])
    print(f"fixed {path.name}: wrote {info} TOC entries (backup: {path.name}.bak)")
    return True


def main(argv):
    check = "--check" in argv
    files = [a for a in argv if not a.startswith("-")]
    if not files:
        print(__doc__)
        return 2
    return 0 if all([process(f, check) for f in files]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
