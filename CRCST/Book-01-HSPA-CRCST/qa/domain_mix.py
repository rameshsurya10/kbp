#!/usr/bin/env python3
"""domain_mix.py -- every item carries the right CRCST section tag, and the two
practice exams hit the CRCST content-outline split exactly.

CRCST Book 1 (scaffold 2026-11-03). Ported from CCMA Book 1's domain_mix.py
(itself from SIE section_mix / Phlebotomy domain_mix). The real exam is 150
items, 125 scored (EXAM-FACTS.md section 3); the book's 150-item practice exams
use the S1 weights (EXAM-FACTS.md section 4, PLAN.md section 2):
    s1 Departmental Considerations 22, s2 Cleaning, Decontamination and
    Disinfection 32, s3 Preparation and Packaging 32, s4 Sterilization
    Process 32, s5 Sterile Storage, Transport and Inventory Management 13,
    s6 Patient Care Equipment and Distribution 7, s7 Professional Development
    and Human Relation Skills 12.
Tags, one per item, on their own line after the answer key:

    <!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-bowie-dick -->

(exam items carry `TAG: sN | OUTLINE: code` with no TEACH). Only the section
(first field) is read here; OUTLINE/TEACH are gated by outline_coverage.py.

Checks (BLOCKING unless noted):
  - Exams (15-*.md, 16-*.md): every item has exactly one tag, from DOMAINS;
    tag counts equal EXAM_MIX exactly (150 per exam). An exam file with ZERO
    items (a scaffold stub) is reported PENDING and passes unless --strict.
  - Chapters (02-14): every item has exactly one tag, and it is that chapter's
    section (CHAPTER_TAG). Counts are REPORTED against CHAPTER_TARGET; a count
    mismatch fails only with --strict (used once the book is complete).
    --strict also requires every chapter and exam file to exist and the totals
    (600 chapter + 300 exam = 900) to match.
  - Any other manuscript file (00-, 01-, 99- ...) holding items fails: those
    items would print but sit outside every count.
  - --part FILE...: check exam draft halves (drafts/examN-a.md, -b.md). The
    half is read from the "-a"/"-b" filename suffix: a = Q1-75, b = Q76-150
    (PART_MIX). A file with no half suffix fails.

Usage:
    python3 qa/domain_mix.py [manuscript_dir] [--strict]
    python3 qa/domain_mix.py --part drafts/exam1-a.md [drafts/exam1-b.md ...]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from collections import Counter
from pathlib import Path

DOMAINS = ("s1", "s2", "s3", "s4", "s5", "s6", "s7")
SECTIONS = DOMAINS  # name kept so code shared with the SIE section_mix reads the same
EXAM_MIX = {"s1": 22, "s2": 32, "s3": 32, "s4": 32, "s5": 13, "s6": 7, "s7": 12}       # 150 items
PART_MIX = {
    "a": {"s1": 11, "s2": 16, "s3": 16, "s4": 16, "s5": 6, "s6": 4, "s7": 6},           # Q1-75
    "b": {"s1": 11, "s2": 16, "s3": 16, "s4": 16, "s5": 7, "s6": 3, "s7": 6},           # Q76-150
}
EXAM_TARGET = {"15": EXAM_MIX, "16": EXAM_MIX}
# Chapter prefix -> (section, planned item count). PLAN.md sections 2-3.
CHAPTERS = {
    "02": ("s1", 45), "03": ("s1", 45),
    "04": ("s2", 42), "05": ("s2", 54), "06": ("s2", 30),
    "07": ("s3", 54), "08": ("s3", 72),
    "09": ("s4", 54), "10": ("s4", 30), "11": ("s4", 42),
    "12": ("s5", 54), "13": ("s6", 30), "14": ("s7", 48),
}
CHAPTER_TAG = {p: tag for p, (tag, _) in CHAPTERS.items()}
CHAPTER_TARGET = {p: n for p, (_, n) in CHAPTERS.items()}
SECTION_TARGET = {s: sum(n for tag, n in CHAPTERS.values() if tag == s) for s in SECTIONS}
CHAPTER_TOTAL = sum(CHAPTER_TARGET.values())                                                 # 600
BOOK_TOTAL = CHAPTER_TOTAL + sum(sum(m.values()) for m in EXAM_TARGET.values())             # 900
# Chapter items per section, EXAM-FACTS.md section 4 (S1 weight x 600, rounded).
SECTION_PLAN = {"s1": 90, "s2": 126, "s3": 126, "s4": 126, "s5": 54, "s6": 30, "s7": 48}

assert sum(EXAM_MIX.values()) == 150
assert all(sum(m.values()) == 75 for m in PART_MIX.values())
assert all(PART_MIX["a"][d] + PART_MIX["b"][d] == EXAM_MIX[d] for d in DOMAINS)
assert SECTION_TARGET == SECTION_PLAN                       # chapters follow the S1 weights
assert CHAPTER_TOTAL == 600 and BOOK_TOTAL == 900

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
# "<!-- TAG: s2 -->" or "<!-- TAG: s2 | OUTLINE: ... | TEACH: ... -->"; group 1 = section
TAG = re.compile(r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->")
HALF = re.compile(r"-([ab])\.md$")


def item_tags(text: str) -> list[tuple[int, list[str]]]:
    """(question number, [tags in its block]) for every stem, in file order.
    An item's block runs from its stem line to the next stem line."""
    lines = text.splitlines()
    starts = [i for i, ln in enumerate(lines) if STEM.match(ln)]
    out = []
    for n, i in enumerate(starts):
        block = "\n".join(lines[i:starts[n + 1] if n + 1 < len(starts) else len(lines)])
        out.append((int(STEM.match(lines[i]).group(1)), TAG.findall(block)))
    return out


def fmt(counts: Counter, target: dict) -> str:
    return "  ".join(f"{k} {counts.get(k, 0)}/{v}" for k, v in target.items())


def check_exam(name: str, text: str, target: dict, strict: bool = False) -> bool:
    ok = True
    counts: Counter = Counter()
    tagged = item_tags(text)
    if not tagged and not strict:
        print(f"{name:40} exam  items   0/{sum(target.values())}  PENDING (no items drafted yet)")
        return True
    for q, tags in tagged:
        if len(tags) != 1:
            print(f"   {name} Q{q}: {'missing tag' if not tags else 'more than one tag ' + str(tags)}")
            ok = False
            continue
        if tags[0] not in SECTIONS:
            print(f"   {name} Q{q}: tag {tags[0]!r} not allowed in an exam (section codes only)")
            ok = False
            continue
        counts[tags[0]] += 1
    ok &= dict(counts) == {k: v for k, v in target.items() if v}
    print(f"{name:40} exam  items {len(tagged):3}/{sum(target.values())}  {fmt(counts, target)}  "
          f"{'ok' if ok else 'FAIL'}")
    return ok


def check_chapter(name: str, text: str, prefix: str, strict: bool) -> tuple[bool, int]:
    ok = True
    want = CHAPTER_TAG[prefix]
    tagged = item_tags(text)
    for q, tags in tagged:
        if len(tags) != 1:
            print(f"   {name} Q{q}: {'missing tag' if not tags else 'more than one tag ' + str(tags)}")
            ok = False
        elif tags[0] != want:
            print(f"   {name} Q{q}: tag {tags[0]!r} in a {want} chapter")
            ok = False
    target = CHAPTER_TARGET[prefix]
    count_ok = len(tagged) == target
    note = "" if count_ok else ("  count mismatch" + ("" if strict else " (reported; --strict gates it)"))
    if strict:
        ok &= count_ok
    print(f"{name:40} chap  {want} {len(tagged)}/{target}{note}  {'ok' if ok else 'FAIL'}")
    return ok, len(tagged)


def run_dir(mdir: Path, strict: bool) -> int:
    ok = True
    seen_ch, seen_ex = set(), set()
    n_ch = n_ex = 0
    per_section: Counter = Counter()
    for p in sorted(mdir.glob("*.md")):
        prefix = p.name[:2]
        text = p.read_text(encoding="utf-8")
        if prefix in EXAM_TARGET:
            seen_ex.add(prefix)
            ok &= check_exam(p.name, text, EXAM_TARGET[prefix], strict)
            n_ex += len(item_tags(text))
        elif prefix in CHAPTER_TAG:
            seen_ch.add(prefix)
            c_ok, n = check_chapter(p.name, text, prefix, strict)
            ok &= c_ok
            n_ch += n
            per_section[CHAPTER_TAG[prefix]] += n
        else:
            stray = item_tags(text)
            if stray:
                print(f"{p.name:40} {len(stray)} item(s) outside the chapter/exam files  FAIL")
                ok = False
    print(f"exam files: {len(seen_ex)}   chapter files: {len(seen_ch)}   "
          f"items: {n_ch} chapter ({CHAPTER_TOTAL} planned), {n_ex} exam, "
          f"{n_ch + n_ex} total ({BOOK_TOTAL} planned)")
    print(f"chapter items by section: {fmt(per_section, SECTION_TARGET)}")
    if strict:
        missing = sorted(set(CHAPTER_TAG) - seen_ch) + sorted(set(EXAM_TARGET) - seen_ex)
        if missing:
            print(f"--strict: missing file(s) for prefix {missing}")
            ok = False
        if n_ch + n_ex != BOOK_TOTAL:
            print(f"--strict: total {n_ch + n_ex} != {BOOK_TOTAL}")
            ok = False
    print("domain_mix: RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def run_parts(paths: list[str]) -> int:
    ok = True
    for f in paths:
        p = Path(f)
        m = HALF.search(p.name)
        if not m:
            print(f"{p.name:40} no half suffix: name exam drafts examN-a.md / examN-b.md  FAIL")
            ok = False
            continue
        ok &= check_exam(p.name, p.read_text(encoding="utf-8"), PART_MIX[m.group(1)], strict=True)
    print("domain_mix (--part): RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    strict = "--strict" in argv
    args = [a for a in argv if a != "--strict"]
    if "--part" in args:
        return run_parts([a for a in args if a != "--part"])
    mdir = Path(args[0]) if args else Path(__file__).resolve().parent.parent / "manuscript"
    return run_dir(mdir, strict)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
