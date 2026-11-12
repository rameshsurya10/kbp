#!/usr/bin/env python3
"""outline_coverage.py -- every chapter item points at the heading that teaches it.

Accuracy gate (answers the shelf's top review complaint, carried over from SIE:
questions on material the book never taught). Tag grammar, one per item:

    <!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

and every teaching section heading carries its outline code(s) and an anchor:

    ## Leak-rate thresholds by appliance type (II.2) {#ch09-leak-rate-thresholds}
    ## Liquid first, then vapor (II.3, II.4) {#ch10-liquid-first}

EPA608 Book 1 (ported 2026-11-12 from CRCST Book 1, itself from CCMA/SIE).
Outline codes are the book's numbering of EPA's Section 608 Test Topics page
(tools/refcache/epa608_test_topics.txt; EXAM-FACTS.md section 4; PLAN.md
section 3): a section prefix (C = Core, I = Type I, II = Type II, III = Type
III) and a topic-group number. "II.2" = Type II, topic group 2 (leak-repair
requirements). 24 codes in all (OUTLINE_TOPICS). Codes appear in headings only
as codes; EPA's topic wording is never printed verbatim.

Checks (all BLOCKING):
  - Chapter files (02-11): every item has a tag with OUTLINE and TEACH; the
    TEACH anchor is defined on a heading IN THE SAME FILE; that heading lists
    the item's OUTLINE code. An anchor found only in another file is reported
    with that file's name.
  - Exam files (12-, 13-, 14-): every item carries OUTLINE (TEACH is exempt:
    exam items mix chapters).
  - Every OUTLINE code (on items and headings) is a real code (OUTLINE_CODES),
    and an item's code sits in its own section (core -> C.n, t1 -> I.n,
    t2 -> II.n, t3 -> III.n).
  - No anchor is defined twice in the book (pandoc ids must be unique).
Other files (00-, 01-, 99-) are not read.

Usage: python3 qa/outline_coverage.py [manuscript_dir]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from pathlib import Path

# The book's outline (PLAN.md section 3), grouped from EPA's Test Topics page.
OUTLINE_TOPICS = {
    "C.1": "Ozone depletion and the environment (CFC/HCFC/HFC, chlorine, ODP, GWP)",
    "C.2": "Clean Air Act, Montreal Protocol, phaseout dates, venting prohibition, penalties",
    "C.3": "Section 608 regulations (definitions, recovery equipment, reclaim standard, sales restriction, disposal, records)",
    "C.4": "Substitute refrigerants, oils, blends and fractionation (incl. A2L/A3)",
    "C.5": "Refrigeration cycle, pressure-temperature, gauges and leak detection",
    "C.6": "Recovery, recycling, reclamation, dehydration and evacuation",
    "C.7": "Safety, PPE, cylinders (80 percent fill), nitrogen use and shipping",
    "I.1": "Small-appliance definition and Type I scope",
    "I.2": "Type I recovery requirements (evacuation by compressor status and equipment date)",
    "I.3": "Type I recovery techniques (P-T to identify refrigerant and noncondensables, passive recovery, access valves, solderless fittings, HFC-134a for CFC-12)",
    "I.4": "Type I safety (decomposition products of refrigerants at high temperature)",
    "II.1": "Type II leak detection (signs, leak test before charging, nitrogen with trace gas)",
    "II.2": "Type II leak repair requirements (rates, timelines, verification, records, extensions)",
    "II.3": "Type II recovery techniques (liquid first, speeding recovery, cross-contamination)",
    "II.4": "Type II evacuation and recovery requirements (major/non-major repair, 200 lb, 15 lb limit)",
    "II.5": "Type II refrigeration and P-T, refrigerant identification, no hydrocarbon retrofits",
    "II.6": "Type II safety (hermetic compressors under vacuum, equipment rooms, PPE)",
    "III.1": "Type III leak detection (pressurizing methods, signs of leakage, maximum test pressure)",
    "III.2": "Type III leak repair requirements (rates, inspections, chronic leakers)",
    "III.3": "Type III recovery techniques (liquid then vapor, heating, water circulation)",
    "III.4": "Type III recharging techniques (vapor first, freezing risk)",
    "III.5": "Type III recovery requirements (evacuation levels, major/non-major, pressurizing for non-major repair)",
    "III.6": "Type III refrigeration (purge units, P-T of low-pressure refrigerants)",
    "III.7": "Type III safety (equipment rooms, refrigerant sensors, rupture discs)",
}
OUTLINE_CODES = tuple(OUTLINE_TOPICS)
assert len(OUTLINE_CODES) == 24
SECTION_OF_PREFIX = {"C": "core", "I": "t1", "II": "t2", "III": "t3"}


def code_domain(code: str) -> str:
    """'II.2' -> 't2'; 'C.4' -> 'core'."""
    return SECTION_OF_PREFIX[code.split(".", 1)[0]]


CHAPTER_FILE = re.compile(r"^(0[2-9]|1[01])-.*\.md$")
EXAM_FILE = re.compile(r"^(12|13|14)-.*\.md$")

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
TAG = re.compile(r"<!--\s*TAG:\s*([^>]*?)\s*-->")
# a heading line that defines an anchor; the codes, if any, sit in the last (...) before it
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*\{#([\w:.-]+)[^}]*\}\s*$")
CODE = r"(?:III|II|I|C)\.[1-9]"
CODES_IN_HEADING = re.compile(rf"\(\s*({CODE}(?:\s*[,;]\s*{CODE})*)\s*\)\s*$")
COMMENT = re.compile(r"<!--.*?-->", re.S)


def parse_tag(body: str) -> dict:
    """'t2 | OUTLINE: II.2 | TEACH: x' -> {'section': 't2', 'OUTLINE': 'II.2', 'TEACH': 'x'}."""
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
        return f"OUTLINE {code} is not a code in the EPA 608 outline (PLAN.md section 3)"
    if section in SECTION_OF_PREFIX.values() and code_domain(code) != section:
        return f"OUTLINE {code} is outside section {section} (domain mismatch)"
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
                    fail(f"{name} heading {{#{a}}}: ({c}) is not a code in the EPA 608 outline")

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
