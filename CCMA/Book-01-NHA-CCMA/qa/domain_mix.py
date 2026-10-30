#!/usr/bin/env python3
"""domain_mix.py -- every item carries the right CCMA domain tag, and the two
practice exams hit the NHA CCMA test-plan split exactly.

CCMA Book 1 (scaffold 2026-10-28). Ported from SIE Book 1's section_mix.py,
which was itself renamed from the Phlebotomy Book 1 domain_mix.py. The real
exam scores 150 items (EXAM-FACTS.md section 5):
    d1 Foundational Knowledge and Basic Science 15, d2 Anatomy and Physiology 8,
    d3a Patient Intake and Vitals 14, d3b General Patient Care 28,
    d3c Infection Control and Safety 15, d3d Point of Care Testing and
    Laboratory Procedures 9, d3e Phlebotomy 12, d3f EKG and Cardiovascular
    Testing 6, d4 Patient Care Coordination and Education 12,
    d5 Administrative Assisting 12, d6 Communication and Customer Service 12,
    d7 Medical Law and Ethics 7.
Tags, one per item, on their own line after the answer key:

    <!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

(exam items carry `TAG: dX | OUTLINE: code` with no TEACH). Only the domain
(first field) is read here; OUTLINE/TEACH are gated by outline_coverage.py.

Checks (BLOCKING unless noted):
  - Exams (17-*.md, 18-*.md): every item has exactly one tag, from DOMAINS;
    tag counts equal EXAM_MIX exactly (150 per exam).
  - Chapters (02-16): every item has exactly one tag, and it is that chapter's
    domain (CHAPTER_TAG). Counts are REPORTED against CHAPTER_TARGET; a count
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

DOMAINS = ("d1", "d2", "d3a", "d3b", "d3c", "d3d", "d3e", "d3f", "d4", "d5", "d6", "d7")
SECTIONS = DOMAINS  # name kept so code shared with the SIE section_mix reads the same
EXAM_MIX = {"d1": 15, "d2": 8, "d3a": 14, "d3b": 28, "d3c": 15, "d3d": 9, "d3e": 12, "d3f": 6,
            "d4": 12, "d5": 12, "d6": 12, "d7": 7}                                         # 150 items
PART_MIX = {
    "a": {"d1": 8, "d2": 4, "d3a": 7, "d3b": 14, "d3c": 7, "d3d": 4, "d3e": 6, "d3f": 3,
          "d4": 6, "d5": 6, "d6": 6, "d7": 4},                                             # Q1-75
    "b": {"d1": 7, "d2": 4, "d3a": 7, "d3b": 14, "d3c": 8, "d3d": 5, "d3e": 6, "d3f": 3,
          "d4": 6, "d5": 6, "d6": 6, "d7": 3},                                             # Q76-150
}
EXAM_TARGET = {"17": EXAM_MIX, "18": EXAM_MIX}
# Chapter prefix -> (domain, planned item count). PLAN.md "Chapter plan"; 600 = 4 x the 150 split.
CHAPTERS = {
    "02": ("d1", 30), "03": ("d1", 30), "04": ("d2", 32), "05": ("d3a", 56),
    "06": ("d3b", 40), "07": ("d3b", 44), "08": ("d3b", 28), "09": ("d3c", 60),
    "10": ("d3d", 36), "11": ("d3e", 48), "12": ("d3f", 24), "13": ("d4", 48),
    "14": ("d5", 48), "15": ("d6", 48), "16": ("d7", 28),
}
CHAPTER_TAG = {p: tag for p, (tag, _) in CHAPTERS.items()}
CHAPTER_TARGET = {p: n for p, (_, n) in CHAPTERS.items()}
SECTION_TARGET = {s: sum(n for tag, n in CHAPTERS.values() if tag == s) for s in SECTIONS}
CHAPTER_TOTAL = sum(CHAPTER_TARGET.values())                                                 # 600
BOOK_TOTAL = CHAPTER_TOTAL + sum(sum(m.values()) for m in EXAM_TARGET.values())             # 900

assert sum(EXAM_MIX.values()) == 150
assert all(sum(m.values()) == 75 for m in PART_MIX.values())
assert all(PART_MIX["a"][d] + PART_MIX["b"][d] == EXAM_MIX[d] for d in DOMAINS)
assert all(SECTION_TARGET[d] == 4 * EXAM_MIX[d] for d in DOMAINS)   # chapters proportional to the test plan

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


def check_exam(name: str, text: str, target: dict) -> bool:
    ok = True
    counts: Counter = Counter()
    tagged = item_tags(text)
    for q, tags in tagged:
        if len(tags) != 1:
            print(f"   {name} Q{q}: {'missing tag' if not tags else 'more than one tag ' + str(tags)}")
            ok = False
            continue
        if tags[0] not in SECTIONS:
            print(f"   {name} Q{q}: tag {tags[0]!r} not allowed in an exam (domain codes only)")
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
            ok &= check_exam(p.name, text, EXAM_TARGET[prefix])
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
    print(f"chapter items by domain: {fmt(per_section, SECTION_TARGET)}")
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
        ok &= check_exam(p.name, p.read_text(encoding="utf-8"), PART_MIX[m.group(1)])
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
