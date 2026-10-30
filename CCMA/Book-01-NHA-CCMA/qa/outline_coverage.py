#!/usr/bin/env python3
"""outline_coverage.py -- every chapter item points at the heading that teaches it.

Accuracy gate (answers the shelf's top review complaint, carried over from SIE:
questions on material the book never taught). Tag grammar, one per item:

    <!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

and every teaching section heading carries its outline code(s) and an anchor:

    ## Blood pressure (3A4, 3A5) {#ch05-blood-pressure}
    ## Drug schedules and controlled substances (1C) {#ch03-schedules}

CCMA Book 1 (ported 2026-10-28 from SIE Book 1). Outline codes are the NHA
CCMA test plan's task codes (2A-2B, 3A1-3F7, 4A-4J, 5A-5V, 6A-6M, 7A-7G) plus
1A-1E for Domain 1, whose knowledge areas are lettered and carry no task
statements (EXAM-FACTS.md section 6).

Checks (all BLOCKING):
  - Chapter files (02-16): every item has a tag with OUTLINE and TEACH; the
    TEACH anchor is defined on a heading IN THE SAME FILE; that heading lists
    the item's OUTLINE code. An anchor found only in another file is reported
    with that file's name.
  - Exam files (17-, 18-): every item carries OUTLINE (TEACH is exempt: exam
    items mix chapters).
  - Every OUTLINE code (on items and headings) is a real code from the NHA
    CCMA test plan (OUTLINE_CODES), and an item's code sits in its own domain
    (d3a -> 3A1..3A7, d5 -> 5A..5V).
  - No anchor is defined twice in the book (pandoc ids must be unique).
Other files (00-, 01-, 99-) are not read.

Usage: python3 qa/outline_coverage.py [manuscript_dir]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from pathlib import Path

# Every task code in CCMA_Test_Plan_2026-10-28.txt (tested against the file), plus 1A-1E.
def _letters(prefix, last):
    return tuple(f"{prefix}{chr(c)}" for c in range(ord("A"), ord(last) + 1))


def _numbered(prefix, n):
    return tuple(f"{prefix}{i}" for i in range(1, n + 1))


OUTLINE_CODES = (
    _letters("1", "E") + _letters("2", "B")
    + _numbered("3A", 7) + _numbered("3B", 21) + _numbered("3C", 9)
    + _numbered("3D", 9) + _numbered("3E", 15) + _numbered("3F", 7)
    + _letters("4", "J") + _letters("5", "V") + _letters("6", "M") + _letters("7", "G")
)
assert len(OUTLINE_CODES) == 127


def code_domain(code: str) -> str:
    """'3A4' -> 'd3a'; '5K' -> 'd5'; '1C' -> 'd1'."""
    return "d3" + code[1].lower() if code[0] == "3" else "d" + code[0]


CHAPTER_FILE = re.compile(r"^(0[2-9]|1[0-6])-.*\.md$")
EXAM_FILE = re.compile(r"^(17|18)-.*\.md$")

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
TAG = re.compile(r"<!--\s*TAG:\s*([^>]*?)\s*-->")
# a heading line that defines an anchor; the codes, if any, sit in the last (...) before it
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*\{#([\w:.-]+)[^}]*\}\s*$")
CODE = r"[1-7][A-Z]\d{0,2}"
CODES_IN_HEADING = re.compile(rf"\(\s*({CODE}(?:\s*[,;]\s*{CODE})*)\s*\)\s*$")
COMMENT = re.compile(r"<!--.*?-->", re.S)


def parse_tag(body: str) -> dict:
    """'d3a | OUTLINE: 3A4 | TEACH: x' -> {'section': 'd3a', 'OUTLINE': '3A4', 'TEACH': 'x'}."""
    fields = [f.strip() for f in body.split("|")]
    out = {"section": fields[0]}
    for f in fields[1:]:
        if ":" in f:
            k, v = f.split(":", 1)
            out[k.strip().upper()] = v.strip()
    return out


def anchors(text: str) -> dict:
    """anchor -> list of outline codes on its heading ([] if the heading has none)."""
    out = {}
    for line in COMMENT.sub("", text).splitlines():
        m = HEADING.match(line)
        if m:
            c = CODES_IN_HEADING.search(m.group(1))
            out[m.group(2)] = [x.strip() for x in re.split(r"[,;]", c.group(1))] if c else []
    return out


def items(text: str):
    """(q, [tag dicts]) per item; an item's block runs to the next stem."""
    lines = text.splitlines()
    starts = [i for i, ln in enumerate(lines) if STEM.match(ln)]
    for n, i in enumerate(starts):
        block = "\n".join(lines[i:starts[n + 1] if n + 1 < len(starts) else len(lines)])
        yield int(STEM.match(lines[i]).group(1)), [parse_tag(t) for t in TAG.findall(block)]


def code_problem(code: str, section: str) -> str | None:
    if code not in OUTLINE_CODES:
        return f"OUTLINE {code} is not a code in the CCMA test plan"
    if re.fullmatch(r"d[1-7]|d3[a-f]", section or "") and code_domain(code) != section:
        return f"OUTLINE {code} is outside domain {section}"
    return None


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    mdir = Path(argv[0]) if argv else Path(__file__).resolve().parent.parent / "manuscript"
    files = sorted(p for p in mdir.glob("*.md") if CHAPTER_FILE.match(p.name) or EXAM_FILE.match(p.name))
    texts = {p.name: p.read_text(encoding="utf-8") for p in files}
    book_anchors = {name: anchors(t) for name, t in texts.items() if CHAPTER_FILE.match(name)}
    fails = n_ch = n_ex = 0

    def fail(msg):
        nonlocal fails
        fails += 1
        print(msg)

    seen: dict = {}
    for name, anc in book_anchors.items():
        for a, codes in anc.items():
            if a in seen:
                fail(f"duplicate anchor {{#{a}}} in {seen[a]} and {name}")
            seen.setdefault(a, name)
            for c in codes:
                if c not in OUTLINE_CODES:
                    fail(f"{name} heading {{#{a}}}: ({c}) is not a code in the CCMA test plan")

    for name, text in texts.items():
        exam = bool(EXAM_FILE.match(name))
        for q, tags in items(text):
            n_ex += exam
            n_ch += not exam
            where = f"{name} Q{q}"
            if len(tags) != 1:
                fail(f"{where}: {'no TAG comment' if not tags else 'more than one TAG comment'}")
                continue
            t = tags[0]
            code = t.get("OUTLINE")
            if not code:
                fail(f"{where}: TAG has no OUTLINE code")
            else:
                why = code_problem(code, t["section"])
                if why:
                    fail(f"{where}: {why}")
            if exam:
                continue
            teach = t.get("TEACH")
            if not teach:
                fail(f"{where}: chapter item has no TEACH anchor")
                continue
            own = book_anchors.get(name, {})
            if teach not in own:
                elsewhere = [f for f, anc in book_anchors.items() if teach in anc and f != name]
                fail(f"{where}: TEACH {{#{teach}}} is not a heading in this chapter"
                     + (f" (it is in {', '.join(elsewhere)})" if elsewhere else ""))
            elif code and code not in own[teach]:
                fail(f"{where}: TEACH {{#{teach}}} heading carries "
                     f"({', '.join(own[teach]) or 'no outline code'}), not OUTLINE {code}")

    print(f"outline_coverage: {n_ch} chapter item(s), {n_ex} exam item(s), "
          f"{sum(len(a) for a in book_anchors.values())} anchored heading(s); {fails} finding(s)   gate 0")
    print("RESULT: PASS" if fails == 0 else "RESULT: FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
