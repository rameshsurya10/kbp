"""Remap 'Chapter N' cross-references from source-book numbering to the Complete's."""
import re
# source book -> {source chapter number: new chapter number}
MAP = {
 "A": {2:1, 3:2, 4:3, 5:4, 6:5, 7:6, 8:7, 9:8, 10:9, 11:10, 12:11},
 "B": {2:12, 3:13, 4:14, 5:15, 6:16, 7:17, 8:18, 20:30, 21:32, 22:33, 23:34},
 "C": {2:19, 3:20, 4:21, 5:22, 6:23, 10:24, 11:25, 12:26, 13:27, 14:28, 15:29, 20:31},
}
CH_RE = re.compile(r"\bChapters?\s+(\d+)(?:\s*(?:–|—|-|and|,|&)\s*(\d+))?")

def remap(text: str, book: str, dangling: list | None = None) -> str:
    """Heading lines ('# Chapter N · Title') are OUR numbering already -- never remap them."""
    m = MAP.get(book, {})
    def sub(x):
        a = int(x.group(1)); b = x.group(2)
        na = m.get(a)
        if na is None:
            if dangling is not None: dangling.append((book, a, x.group(0)))
            return x.group(0)
        if b:
            nb = m.get(int(b))
            if nb is None:
                if dangling is not None: dangling.append((book, int(b), x.group(0)))
                return f"Chapter {na}"
            return f"Chapters {na}–{nb}"
        return f"Chapter {na}"
    out = []
    for line in text.split("\n"):
        out.append(line if line.lstrip().startswith("# Chapter") else CH_RE.sub(sub, line))
    return "\n".join(out)


# Prose repairs for references to source chapters that were DROPPED entirely.
# Applied after remap(); each is (source_book, old_text, new_text).
POST_FIX = [
 ("C", "Part C is a clock test, not a memory test (Chapter 1).",
       "Part C is a clock test, not a memory test."),
 ("C", "treat Chapters 1 through 5 (the universal method) as fully applicable",
       "treat Chapters 19 through 22 (the universal method) as fully applicable"),
 ("C", "To replace the universal navigation method taught in Chapters 1 through 5",
       "To replace the universal navigation method taught in Chapters 19 through 22"),
]

def post_fix(text: str, book: str) -> str:
    import re as _re
    for b, old, new in POST_FIX:
        if b != book:
            continue
        rx = _re.compile(r"\s+".join(_re.escape(t) for t in old.split()))
        text = rx.sub(lambda m: new, text)
    return text


# Brand de-identification: the source books are Cole Brandt / "WeldPass".
# This edition is a different author, so every branded artifact is renamed.
BRAND = [
 ("WeldPass Original Inspection Report (WOIR)", "Practice Inspection Report (PIR)"),
 ("WeldPass Original Inspection Report", "Practice Inspection Report"),
 ("WeldPass Sample Specification", "Sample Specification"),
 ("WeldPass Practice Clause Set",   "Practice Clause Set"),
 ("WeldPass Lookup Routine",        "Five-Step Lookup Routine"),
 ("WeldPass weld-map convention",   "weld-map convention"),
 ("WeldPass reporting method",      "reporting method taught in this book"),
 ("invented for WeldPass",          "invented for this book"),
 ("WOIR",                           "PIR"),
 ("WeldPass",                       ""),        # any straggler
]

def debrand(text: str) -> str:
    import re as _re
    for old, new in BRAND:
        rx = _re.compile(r"\s+".join(_re.escape(t) for t in old.split()))
        text = rx.sub(lambda m: new, text)
    return _re.sub(r"  +", " ", text)


def renumber_sections(text: str, old_ch: int, new_ch: int) -> str:
    """Chapters were renumbered, so '## 5.3' inside old Chapter 5 must become '## 22.3'.

    ONLY touches numbers whose major part equals this chapter's OWN old number.
    That deliberately spares every code reference ('Subsection 4.5', 'Section 9.3'
    -> API 1104 / the Practice Clause Set), which never uses the chapter's own number.
    """
    import re as _re
    if old_ch == new_ch:
        return text
    # section headings: "## 5.3 Title" / "### 5.3 Title"
    text = _re.sub(rf"^(#{{2,4}}\s+){old_ch}\.(\d+)",
                   lambda m: f"{m.group(1)}{new_ch}.{m.group(2)}", text, flags=_re.M)
    # in-text "Section 5.3" / "section 5.3" (capital or not) -- same major-number guard
    text = _re.sub(rf"\b([Ss]ection\s+){old_ch}\.(\d+)\b",
                   lambda m: f"Section {new_ch}.{m.group(2)}", text)
    return text


# Cross-chapter section refs that point at a DIFFERENT chapter's old numbering,
# so the major-number guard above cannot catch them. Verified individually.
CROSS_SECTION_FIX = [
 ("B", "(Chapter 14, Section 4.2)", "(Chapter 14, Section 14.2)"),
 # curation changed this chapter's drill length
 ("B", "It closes with a 20-item drill built entirely around these", "It closes with a 12-item drill built entirely around these"),
]

def cross_section_fix(text: str, book: str) -> str:
    import re as _re
    for b, old, new in CROSS_SECTION_FIX:
        if b != book:
            continue
        rx = _re.compile(r"\s+".join(_re.escape(t) for t in old.split()))
        text = rx.sub(lambda m: new, text)
    return text
