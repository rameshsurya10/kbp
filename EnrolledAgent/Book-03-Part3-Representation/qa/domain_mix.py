#!/usr/bin/env python3
"""domain_mix.py -- every item carries the right Part 3 domain tag, and the
three practice exams hit the book's domain split exactly.

EA3-2026 (Enrolled Agent Exam Part 3: Representation, Practices and Procedures,
scaffold 2026-11-25). Cloned from EA2-2026 (Part 2), itself from EA1-2026 and
EPA608 Book 1. The real SEE Part 3 is 100 items = 85 scored + 15 unscored, the
85 scored weighted d1 26 / d2 25 / d3 20 / d4 14 (PSI bulletin p.17 and
pp.38-42; EXAM-FACTS section 6). The book's three 100-item practice exams
scale that to
    d1 31, d2 29, d3 24, d4 16   (PLAN.md section 2; 30.59 / 29.41 / 23.53 /
                                  16.47, largest-remainder rounding: the two
                                  biggest remainders, d1 and d3, round up)
and print each exam in domain order (Q1-31 d1, Q32-60 d2, Q61-84 d3,
Q85-100 d4) so readers can score each domain separately.
Tags, one per item, on their own line after the answer key:

    <!-- TAG: d2 | OUTLINE: 2.2 | TEACH: ch06-form-2848 -->

(exam items carry `TAG: <domain> | OUTLINE: code` with no TEACH). Only the
domain (first field) is read here; OUTLINE/TEACH are gated by outline_coverage.py.

Checks (BLOCKING unless noted):
  - Exams (14-*.md, 15-*.md, 16-*.md): every item has exactly one tag, from
    DOMAINS; tag counts equal EXAM_MIX exactly (100 per exam), and every item
    sits in its domain's question range (SECTION_RANGE). An exam file with
    ZERO items (a scaffold stub) is reported PENDING and passes unless --strict.
  - Chapters (02-13): every item has exactly one tag, and it is that chapter's
    domain (CHAPTER_TAG). Counts are REPORTED against CHAPTER_TARGET; a count
    mismatch fails only with --strict (used once the book is complete).
    --strict also requires every chapter and exam file to exist and the totals
    (500 chapter + 300 exam = 800) to match.
  - Any other manuscript file (00-, 01-, 99- ...) holding items fails: those
    items would print but sit outside every count.
  - --part FILE...: check exam draft lanes (drafts/examN-d1.md ... -d4.md). The
    lane is read from the filename suffix and must hold exactly its items of
    that domain (PART_MIX). A file with no lane suffix fails.

Usage:
    python3 qa/domain_mix.py [manuscript_dir] [--strict]
    python3 qa/domain_mix.py --part drafts/exam1-d1.md [drafts/exam1-d2.md ...]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from collections import Counter
from pathlib import Path

DOMAINS = ("d1", "d2", "d3", "d4")
SECTIONS = DOMAINS  # name kept so code shared with the SIE section_mix reads the same
SECTION_NAMES = {
    "d1": "Practices and Procedures",
    "d2": "Representation before the IRS",
    "d3": "Specific Areas of Representation",
    "d4": "Filing Process",
}
# Scored questions per domain on the real exam (PSI bulletin p.17; EXAM-FACTS section 6): 85 scored.
REAL_SCORED = {"d1": 26, "d2": 25, "d3": 20, "d4": 14}
# The book's 100-item practice exams: the 85 scored weights scaled to 100 (PLAN.md section 2).
EXAM_MIX = {"d1": 31, "d2": 29, "d3": 24, "d4": 16}                                             # 100 items
# Exam question ranges per domain (printed in this order so each domain can be scored separately).
SECTION_RANGE = {"d1": (1, 31), "d2": (32, 60), "d3": (61, 84), "d4": (85, 100)}
# Drafting lanes: one lane per domain, numbered in its final exam range.
PART_MIX = {d: {k: (EXAM_MIX[k] if k == d else 0) for k in DOMAINS} for d in DOMAINS}
EXAM_FILES = ("14", "15", "16")
EXAM_TARGET = {p: EXAM_MIX for p in EXAM_FILES}
# Chapter prefix -> (domain, planned item count). PLAN.md sections 2 and 4.
CHAPTERS = {
    "02": ("d1", 36), "03": ("d1", 38), "04": ("d1", 36), "05": ("d1", 43),
    "06": ("d2", 50), "07": ("d2", 50), "08": ("d2", 47),
    "09": ("d3", 46), "10": ("d3", 36), "11": ("d3", 36),
    "12": ("d4", 30), "13": ("d4", 52),
}
CHAPTER_TAG = {p: tag for p, (tag, _) in CHAPTERS.items()}
CHAPTER_TARGET = {p: n for p, (_, n) in CHAPTERS.items()}
SECTION_TARGET = {s: sum(n for tag, n in CHAPTERS.values() if tag == s) for s in SECTIONS}
CHAPTER_TOTAL = sum(CHAPTER_TARGET.values())                                                 # 500
BOOK_TOTAL = CHAPTER_TOTAL + sum(sum(m.values()) for m in EXAM_TARGET.values())             # 800
# Chapter items per domain, PLAN.md section 2.
SECTION_PLAN = {"d1": 153, "d2": 147, "d3": 118, "d4": 82}

assert sum(REAL_SCORED.values()) == 85
assert sum(EXAM_MIX.values()) == 100
assert all(sum(PART_MIX[p].values()) == EXAM_MIX[p] for p in PART_MIX)
assert all(sum(PART_MIX[p][d] for p in PART_MIX) == EXAM_MIX[d] for d in DOMAINS)
assert all(hi - lo + 1 == EXAM_MIX[d] for d, (lo, hi) in SECTION_RANGE.items())
assert [SECTION_RANGE[d][0] for d in DOMAINS] == [1] + [SECTION_RANGE[d][1] + 1 for d in DOMAINS[:-1]]
assert SECTION_RANGE[DOMAINS[-1]][1] == 100
assert SECTION_TARGET == SECTION_PLAN
assert CHAPTER_TOTAL == 500 and BOOK_TOTAL == 800

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
# "<!-- TAG: s2 -->" or "<!-- TAG: s2 | OUTLINE: ... | TEACH: ... -->"; group 1 = section
TAG = re.compile(r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->")
HALF = re.compile(r"-(d[1-4])\.md$")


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


def check_exam(name: str, text: str, target: dict, strict: bool = False, check_range: bool = True) -> bool:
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
        lo, hi = SECTION_RANGE[tags[0]]
        if check_range and not lo <= q <= hi:
            print(f"   {name} Q{q}: {tags[0]} item outside its exam range Q{lo}-Q{hi}")
            ok = False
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
            print(f"{p.name:40} no lane suffix: name exam drafts examN-d1.md ... examN-d4.md  FAIL")
            ok = False
            continue
        ok &= check_exam(p.name, p.read_text(encoding="utf-8"), PART_MIX[m.group(1)], strict=True, check_range=True)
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
