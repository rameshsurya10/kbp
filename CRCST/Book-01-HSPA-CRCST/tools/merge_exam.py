"""Merge the two reviewed halves of one practice exam into its manuscript file.

Usage:
    python3 tools/merge_exam.py --exam 1      # drafts/exam1-a.md + exam1-b.md -> manuscript/15-practice-exam-1.md
    python3 tools/merge_exam.py --exam 2      # drafts/exam2-a.md + exam2-b.md -> manuscript/16-practice-exam-2.md
    options: --drafts DIR (default drafts/), --out PATH (default as above)

CRCST Book 1 (ported 2026-11-03 from CCMA). Part a is drafted as Q1-75 and part
b as Q76-150 at the domain_mix.PART_MIX quotas, together the 150-item CRCST
content-outline split (EXAM-FACTS section 4, PLAN section 2). The merge
renumbers NOTHING: it strips drafting-notes comments and any h1/h2 headings the
drafts carry, writes the one h1 and the one timed-section heading below, and
fails (exit 1) unless the result has exactly ITEMS stems numbered 1..ITEMS.
After merging, run on the merged file: measure.py (WITH sequence gates; the
Q74-Q77 seam must not make a run of 3 or a repeated window -- fix with
tools/fix_exam_sequence.py, which swaps option order inside an item and never
changes content), exam_sections.py and domain_mix.py.

The intro paragraph below is a scaffold placeholder: the exam task finalizes it
(time the exam at 180 minutes = the real 3-hour sitting, answer on a separate sheet, the key follows the
exam on a new page) and it goes through shared_runs / source_overlap like any
other prose.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
from domain_mix import DOMAINS as SECTIONS  # noqa: E402  (single source of the section codes)

ITEMS = 150
MINUTES = 180
OUT_NAME = {1: "15-practice-exam-1.md", 2: "16-practice-exam-2.md"}
HEAD = """# Practice Exam {n}

<!-- drafting-notes: PLACEHOLDER intro, finalized in the exam task (180-minute timing, separate answer sheet, key on a new page after the exam). -->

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
