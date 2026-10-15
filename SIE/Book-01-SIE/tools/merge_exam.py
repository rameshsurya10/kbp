"""Merge the two reviewed halves of one practice exam into its manuscript file.

Usage:
    python3 tools/merge_exam.py --exam 1      # drafts/exam1-a.md + exam1-b.md -> manuscript/18-practice-exam-1.md
    python3 tools/merge_exam.py --exam 2      # drafts/exam2-a.md + exam2-b.md -> manuscript/19-practice-exam-2.md
    options: --drafts DIR (default drafts/), --out PATH (default as above)

SIE Book 1 (cloned 2026-10-13). Part a is drafted as Q1-38 at 6/17/12/3 and
part b as Q39-75 at 6/16/11/4 (s1..s4), together 12/33/23/7. The merge
renumbers NOTHING: it strips drafting-notes comments and any h1/h2 headings the
drafts carry, writes the one h1 and the one timed-section heading below, and
fails (exit 1) unless the result has exactly ITEMS stems numbered 1..ITEMS.
After merging, run on the merged file: measure.py (WITH sequence gates; the
Q37-Q40 seam must not make a run of 3 or a repeated window -- fix with
tools/fix_exam_sequence.py, which swaps option order inside an item and never
changes content), exam_sections.py and section_mix.py.

The intro paragraph below is a scaffold placeholder: Task 18 finalizes it
(time the exam at 105 minutes, answer on a separate sheet, the key follows the
exam on a new page) and it goes through shared_runs / source_overlap like any
other prose.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEMS = 75
MINUTES = 105
OUT_NAME = {1: "18-practice-exam-1.md", 2: "19-practice-exam-2.md"}
SECTIONS = ("s1", "s2", "s3", "s4")
HEAD = """# Practice Exam {n}

<!-- drafting-notes: PLACEHOLDER intro, finalized in Task 18 (105-minute timing, separate answer sheet, key on a new page after the exam). -->

## Practice Exam {n} ({items} questions, {minutes} minutes)
"""


def clean_part(text: str) -> str:
    text = re.sub(r"<!--\s*drafting-notes.*?-->\s*", "", text, flags=re.S | re.I)
    text = re.sub(r"^#{1,2} .*\n?", "", text, flags=re.M)      # draft h1/h2 headings
    return text.strip() + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Merge exam draft halves into one exam file.")
    ap.add_argument("--exam", type=int, choices=sorted(OUT_NAME), required=True)
    ap.add_argument("--drafts", type=Path, default=ROOT / "drafts")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    out = a.out or ROOT / "manuscript" / OUT_NAME[a.exam]
    parts = [HEAD.format(n=a.exam, items=ITEMS, minutes=MINUTES)]
    for half in ("a", "b"):
        parts.append(clean_part((a.drafts / f"exam{a.exam}-{half}.md").read_text(encoding="utf-8")))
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
