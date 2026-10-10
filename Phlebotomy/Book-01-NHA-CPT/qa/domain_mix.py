#!/usr/bin/env python3
"""domain_mix.py -- every item carries the right domain tag, and the two
practice exams hit the NHA CPT test-plan split exactly.

Spec section 6 / plan Task 2 (Phlebotomy Book 1). The real exam scores 100
items as D1 Safety and Compliance 26, D2 Patient Preparation 20, D3 Routine
Blood Collections 28, D4 Special Collections 12, D5 Processing 14
(EXAM-FACTS.md). Tags, one per item, on their own line after the answer key:
`<!-- TAG: core|d1|d2|d3|d4|d5 -->`.

Checks (BLOCKING unless noted):
  - Exams (09-*.md, 10-*.md): every item has exactly one tag, from d1..d5
    (a `core` tag fails: Core Knowledge is woven into domain items, as on the
    real exam); tag counts equal EXAM_MIX exactly.
  - Chapters (02-08): every item has exactly one tag, and it is that chapter's
    tag (CHAPTER_TAG). Counts are REPORTED against CHAPTER_TARGET; a count
    mismatch fails only with --strict (used from Task 15, when the book is
    complete). --strict also requires every chapter and exam file to exist and
    the totals (450 chapter + 200 exam = 650) to match.
  - Any other manuscript file (00-, 01-, 99- ...) holding items fails: those
    items would print but sit outside every count.
  - --part FILE...: check exam draft halves (drafts/examN-a.md, -b.md) against
    PART_MIX (13/10/14/6/7), with the same one-d1..d5-tag rule.

Slip rule (plan Task 13): if the user cuts Exam 2 to 50 items, set
EXAM_TARGET["10"] = PART_MIX and update strip_verify.EXPECTED_TOTALS.

Usage:
    python3 qa/domain_mix.py [manuscript_dir] [--strict]
    python3 qa/domain_mix.py --part drafts/exam1-a.md [drafts/exam1-b.md ...]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from collections import Counter
from pathlib import Path

DOMAINS = ("d1", "d2", "d3", "d4", "d5")
EXAM_MIX = {"d1": 26, "d2": 20, "d3": 28, "d4": 12, "d5": 14}       # 100 items
PART_MIX = {"d1": 13, "d2": 10, "d3": 14, "d4": 6, "d5": 7}         # one 50-item half
EXAM_TARGET = {"09": EXAM_MIX, "10": EXAM_MIX}
CHAPTER_TAG = {"02": "core", "03": "d1", "04": "d2", "05": "d3", "06": "d3", "07": "d4", "08": "d5"}
CHAPTER_TARGET = {"02": 30, "03": 109, "04": 84, "05": 58, "06": 60, "07": 50, "08": 59}
CHAPTER_TOTAL = sum(CHAPTER_TARGET.values())                         # 450
BOOK_TOTAL = CHAPTER_TOTAL + sum(sum(m.values()) for m in EXAM_TARGET.values())  # 650

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
TAG = re.compile(r"<!--\s*TAG:\s*([\w-]+)\s*-->")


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
        if tags[0] not in DOMAINS:
            print(f"   {name} Q{q}: tag {tags[0]!r} not allowed in an exam (d1-d5 only; no core)")
            ok = False
            continue
        counts[tags[0]] += 1
    mix_ok = dict(counts) == {k: v for k, v in target.items() if v}
    ok &= mix_ok
    print(f"{name:40} exam  items {len(tagged):3}/{sum(target.values())}  {fmt(counts, target)}  "
          f"{'ok' if ok else 'FAIL'}")
    return ok


def check_chapter(name: str, text: str, prefix: str, strict: bool) -> tuple[bool, int]:
    ok = True
    want = CHAPTER_TAG[prefix]
    tagged = item_tags(text)
    n_ok = 0
    for q, tags in tagged:
        if len(tags) != 1:
            print(f"   {name} Q{q}: {'missing tag' if not tags else 'more than one tag ' + str(tags)}")
            ok = False
        elif tags[0] != want:
            print(f"   {name} Q{q}: tag {tags[0]!r} in a {want} chapter")
            ok = False
        else:
            n_ok += 1
    target = CHAPTER_TARGET[prefix]
    count_ok = len(tagged) == target
    note = "" if count_ok else ("  count mismatch" + ("" if strict else " (reported; --strict gates it)"))
    if strict:
        ok &= count_ok
    print(f"{name:40} chap  {want} {len(tagged)}/{target}{note}  {'ok' if ok else 'FAIL'}")
    return ok, len(tagged)


def run_dir(mdir: Path, strict: bool) -> int:
    ok = True
    files = sorted(mdir.glob("*.md"))
    seen_ch, seen_ex = set(), set()
    n_ch = n_ex = 0
    d3 = 0
    for p in files:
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
            if CHAPTER_TAG[prefix] == "d3":
                d3 += n
        else:
            stray = item_tags(text)
            if stray:
                print(f"{p.name:40} {len(stray)} item(s) outside the chapter/exam files  FAIL")
                ok = False
    print(f"exam files: {len(seen_ex)}   chapter files: {len(seen_ch)}   "
          f"items: {n_ch} chapter ({CHAPTER_TOTAL} planned), {n_ex} exam, {n_ch + n_ex} total ({BOOK_TOTAL} planned); "
          f"D3 chapters 05+06 = {d3}/{CHAPTER_TARGET['05'] + CHAPTER_TARGET['06']}")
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
        ok &= check_exam(p.name, p.read_text(encoding="utf-8"), PART_MIX)
    print("domain_mix (--part): RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    strict = "--strict" in argv
    args = [a for a in argv if a not in ("--strict",)]
    if "--part" in args:
        return run_parts([a for a in args if a != "--part"])
    mdir = Path(args[0]) if args else Path(__file__).resolve().parent.parent / "manuscript"
    return run_dir(mdir, strict)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
