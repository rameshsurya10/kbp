#!/usr/bin/env python3
"""
assemble.py — build the Ray Mercer "CWI Complete" manuscript from the three
WeldPass source books.

Sources are read READ-ONLY. Nothing is ever written back to them.

A source chapter is: optional <!-- drafting-notes --> comment, \newpage,
"# Chapter N · Title", teaching prose in ## sections, then a
"## Chapter N Drill" section of **Qn.** items, then "### Answer key" of
"**Qn: X** — explanation" lines.

parse_chapter() returns those parts; emit_chapter() writes a chapter back out
with a chosen subset of items, renumbered from 1 with keys kept in lockstep.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, field
from pathlib import Path

COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
DRILL_RE   = re.compile(r"^##\s+.*Drill\s*$", re.M)
KEY_HDR_RE = re.compile(r"^###\s+Answer key\s*$", re.M)
Q_RE       = re.compile(r"^\*\*Q(\d+)\.", re.M)          # allows "**Q36. (Practice Clause Set)**"
ANY_RE     = re.compile(r"^\*\*Q\d+[.:]", re.M)      # stem OR key
BOUND_RE   = re.compile(r"^(?:\*\*Q\d+[.:]|#{1,6}\s|\\newpage)", re.M)  # any of these ends an item
KEY_RE     = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*\s*(.*)$", re.M)


@dataclass
class Item:
    num: int
    stem: str          # full "**Qn.** ..." block incl. A-D options
    letter: str = ""
    key: str = ""      # full "**Qn: X** — ..." line
    book: str = ""     # "A" | "B" | "C" -- which source book, for chapter remapping


@dataclass
class Chapter:
    path: Path
    comment: str = ""
    heading: str = ""
    prose: str = ""
    drill_hdr: str = ""
    items: list[Item] = field(default_factory=list)
    tail: str = ""     # anything after the answer key

    @property
    def n_items(self) -> int:
        return len(self.items)


def parse_chapter(path: Path, book: str = "") -> Chapter:
    """Format-driven parse. Chapters may hold SEVERAL question blocks, each
    followed by its own answer key, so a stem is bounded by the next **Qn. stem
    OR the next **Qn: key line -- whichever comes first."""
    raw = path.read_text(encoding="utf-8")
    ch = Chapter(path=path)

    m = COMMENT_RE.search(raw)
    if m and m.start() < 50:
        ch.comment = m.group(0)
        raw = raw[m.end():]

    stems = list(Q_RE.finditer(raw))
    if not stems:
        ch.prose = raw
        return ch

    pre = raw[:stems[0].start()]
    hm = list(re.finditer(r"^#{2,4}\s+.*$", pre, re.M))
    if hm and re.search(r"(Drill|Questions|Exam|Block)", hm[-1].group(0)):
        ch.drill_hdr = hm[-1].group(0).strip()
        pre = pre[:hm[-1].start()] + pre[hm[-1].end():]
    ch.prose = pre
    bounds = [b.start() for b in BOUND_RE.finditer(raw)]

    keys = {}
    for k in KEY_RE.finditer(raw):
        nxt = next((b for b in bounds if b > k.start()), len(raw))
        keys[int(k.group(1))] = (k.group(2), raw[k.start():nxt].rstrip())

    for sm in stems:
        num = int(sm.group(1))
        nxt = next((b for b in bounds if b > sm.start()), len(raw))
        it = Item(num=num, stem=raw[sm.start():nxt].rstrip(), book=book)
        if num in keys:
            it.letter, it.key = keys[num]
        ch.items.append(it)
    return ch


def emit_chapter(ch: Chapter, keep: list[Item], heading: str | None = None) -> str:
    """Re-emit a chapter containing only `keep`, renumbered from 1."""
    out = []
    prose = ch.prose
    if heading:
        prose = re.sub(r"^#\s+.*$", heading, prose, count=1, flags=re.M)
    out.append(prose.rstrip())
    if not keep:
        return "\n".join(out) + "\n"
    out += ["", ch.drill_hdr or "## Drill", ""]
    for i, it in enumerate(keep, 1):
        out.append(re.sub(r"^\*\*Q\d+\.\*\*", f"**Q{i}.**", it.stem, count=1))
        out.append("")
    out += ["### Answer key", ""]
    for i, it in enumerate(keep, 1):
        out.append(re.sub(r"^\*\*Q\d+:", f"**Q{i}:", it.key, count=1))
    return "\n".join(out) + "\n"
