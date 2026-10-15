#!/usr/bin/env python3
"""section_mix.py -- every item carries the right SIE section tag, and the two
practice exams hit the SIE content-outline split exactly.

Renamed from the clone source's domain_mix.py (SIE plan Task 1, 2026-10-13).
The real exam scores 75 items as S1 Capital Markets 12, S2 Products and Their
Risks 33, S3 Trading, Customer Accounts and Prohibited Activities 23, S4
Regulatory Framework 7 (EXAM-FACTS.md). Tags, one per item, on their own line
after the answer key, in the extended form

    <!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

(exam items carry `TAG: sN | OUTLINE: x.y` with no TEACH). Only the section
(first field) is read here; OUTLINE/TEACH are gated by outline_coverage.py.

Checks (BLOCKING unless noted):
  - Exams (18-*.md, 19-*.md): every item has exactly one tag, from s1..s4;
    tag counts equal EXAM_MIX exactly.
  - Chapters (02-17): every item has exactly one tag, and it is that chapter's
    section (CHAPTER_TAG). Counts are REPORTED against CHAPTER_TARGET; a count
    mismatch fails only with --strict (used once the book is complete).
    --strict also requires every chapter and exam file to exist and the totals
    (600 chapter + 150 exam = 750) to match.
  - Any other manuscript file (00-, 01-, 99- ...) holding items fails: those
    items would print but sit outside every count.
  - --part FILE...: check exam draft halves (drafts/examN-a.md, -b.md). The
    half is read from the "-a"/"-b" filename suffix: a = Q1-38 at 6/17/12/3,
    b = Q39-75 at 6/16/11/4. A file with no half suffix fails.

Usage:
    python3 qa/section_mix.py [manuscript_dir] [--strict]
    python3 qa/section_mix.py --part drafts/exam1-a.md [drafts/exam1-b.md ...]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from collections import Counter
from pathlib import Path

SECTIONS = ("s1", "s2", "s3", "s4")
EXAM_MIX = {"s1": 12, "s2": 33, "s3": 23, "s4": 7}                    # 75 items
PART_MIX = {
    "a": {"s1": 6, "s2": 17, "s3": 12, "s4": 3},                       # Q1-38
    "b": {"s1": 6, "s2": 16, "s3": 11, "s4": 4},                       # Q39-75
}
EXAM_TARGET = {"18": EXAM_MIX, "19": EXAM_MIX}
# Chapter prefix -> (section, planned item count). Plan "Item allocation".
CHAPTERS = {
    "02": ("s1", 40), "03": ("s1", 32), "04": ("s1", 24),
    "05": ("s2", 40), "06": ("s2", 45), "07": ("s2", 30), "08": ("s2", 45),
    "09": ("s2", 45), "10": ("s2", 34), "11": ("s2", 25),
    "12": ("s3", 50), "13": ("s3", 40), "14": ("s3", 32), "15": ("s3", 24), "16": ("s3", 40),
    "17": ("s4", 54),
}
CHAPTER_TAG = {p: tag for p, (tag, _) in CHAPTERS.items()}
CHAPTER_TARGET = {p: n for p, (_, n) in CHAPTERS.items()}
SECTION_TARGET = {s: sum(n for tag, n in CHAPTERS.values() if tag == s) for s in SECTIONS}  # 96/264/186/54
CHAPTER_TOTAL = sum(CHAPTER_TARGET.values())                                                 # 600
BOOK_TOTAL = CHAPTER_TOTAL + sum(sum(m.values()) for m in EXAM_TARGET.values())             # 750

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
            print(f"   {name} Q{q}: tag {tags[0]!r} not allowed in an exam (s1-s4 only)")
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
    print(f"chapter items by section: {fmt(per_section, SECTION_TARGET)}")
    if strict:
        missing = sorted(set(CHAPTER_TAG) - seen_ch) + sorted(set(EXAM_TARGET) - seen_ex)
        if missing:
            print(f"--strict: missing file(s) for prefix {missing}")
            ok = False
        if n_ch + n_ex != BOOK_TOTAL:
            print(f"--strict: total {n_ch + n_ex} != {BOOK_TOTAL}")
            ok = False
    print("section_mix: RESULT", "PASS" if ok else "FAIL")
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
    print("section_mix (--part): RESULT", "PASS" if ok else "FAIL")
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
