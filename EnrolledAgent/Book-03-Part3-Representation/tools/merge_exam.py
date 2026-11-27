"""Merge the four reviewed domain lanes of one practice exam into its manuscript file.

Usage:
    python3 tools/merge_exam.py --exam 1   # drafts/exam1-d1.md ... -d4.md -> manuscript/14-practice-exam-1.md
    python3 tools/merge_exam.py --exam 2   # ... -> manuscript/15-practice-exam-2.md
    python3 tools/merge_exam.py --exam 3   # ... -> manuscript/16-practice-exam-3.md
    options: --drafts DIR (default drafts/), --out PATH (default as above)

EA3-2026 (cloned 2026-11-25 from EA2-2026, itself from EA1-2026 and EPA608 Book 1). Each lane is drafted already
numbered in its final range (d1 Q1-31, d2 Q32-60, d3 Q61-84, d4 Q85-100; domain_mix.SECTION_RANGE; PLAN section 2). The merge
renumbers NOTHING: it strips drafting-notes comments and any h1/h2/h3 headings
the drafts carry EXCEPT "### Answer key" (generate_book needs that heading to
move each key out of the exam into the answers section after it -- the
2026-11-12 EPA608 fix; qa/tests/test_exam_tools.py guards it), writes the one
h1, the one exam heading and the four section dividers
(exam_sections.SECTION_DIVIDERS), and fails (exit 1) unless the result has
exactly ITEMS stems numbered 1..ITEMS. After merging, run on the merged file:
measure.py (WITH sequence gates; the lane seams must not make a run of 3 or a
repeated window -- fix with tools/fix_exam_sequence.py, which swaps option
order inside an item and never changes content), exam_sections.py and
domain_mix.py.

The intro paragraph below is a scaffold placeholder: the exam task finalizes it
(the real exam allows 3.5 hours for 100 questions; answer on a separate sheet;
score each domain on its own; the book's scores are practice estimates only and
never map to PSI's 200-800 scaled score; the key follows the exam on a new
page) and it goes through shared_runs / source_overlap like any other prose.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
from domain_mix import DOMAINS as SECTIONS  # noqa: E402  (single source of the section codes)
from exam_sections import SECTION_DIVIDERS  # noqa: E402

ITEMS = 100
OUT_NAME = {1: "14-practice-exam-1.md", 2: "15-practice-exam-2.md", 3: "16-practice-exam-3.md"}
HEAD = """# Practice Exam {n}

<!-- drafting-notes: PLACEHOLDER intro, finalized in the exam task (3.5 hours for 100 questions as on the real exam, separate answer sheet, score each domain separately, practice score is not a PSI scaled score, key on a new page after the exam). -->

## Practice Exam {n} ({items} questions)
"""


def clean_part(text: str) -> str:
    text = re.sub(r"<!--\s*drafting-notes.*?-->\s*", "", text, flags=re.S | re.I)
    # draft h1/h2/h3 headings, but never "### Answer key": generate_book needs it
    # to move each key out of the exam and into the answers section after it
    text = re.sub(r"^#{1,3} (?!Answer key\s*$).*\n?", "", text, flags=re.M)
    return text.strip() + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Merge exam section lanes into one exam file.")
    ap.add_argument("--exam", type=int, choices=sorted(OUT_NAME), required=True)
    ap.add_argument("--drafts", type=Path, default=ROOT / "drafts")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    out = a.out or ROOT / "manuscript" / OUT_NAME[a.exam]
    parts = [HEAD.format(n=a.exam, items=ITEMS)]
    for lane, (divider, _) in zip(SECTIONS, SECTION_DIVIDERS):
        parts.append(f"### {divider}\n")
        parts.append(clean_part((a.drafts / f"exam{a.exam}-{lane}.md").read_text(encoding="utf-8")))
    text = "\n".join(parts)
    stems = [int(q) for q in re.findall(r"^\*\*Q(\d+)\.\*\*", text, re.M)]
    tags = {k: len(re.findall(rf"<!--\s*TAG:\s*{k}\s*(?:\|[^>]*?)?-->", text)) for k in SECTIONS}
    ok = stems == list(range(1, ITEMS + 1))
    if not ok:
        print(f"merge_exam: expected Q1..Q{ITEMS} in order, got {len(stems)} stems "
              f"(first {stems[:3]}, last {stems[-3:]}); nothing written")
        return 1
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}: {len(stems)} stems, tags {tags}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
