"""Item-to-domain lookup for the score-by-section worksheet in the back matter.

Reads the `<!-- TAG: sN | OUTLINE: code -->` comment in every item of a
practice exam (manuscript/15-practice-exam-1.md, manuscript/16-practice-exam-2.md),
using the same item/tag parser as qa/domain_mix.py, and builds the worksheet
table: one row per CRCST content section (S1) with its item count and the exam item
numbers that belong to it, plus blank "Number correct" and "Percent" cells for
the reader. (The file keeps its clone-source name, domain_lookup.py.)

The worksheet in manuscript/99-back-matter.md holds one block per exam between
    <!-- DOMAIN-LOOKUP:15:BEGIN --> ... <!-- DOMAIN-LOOKUP:15:END -->
    <!-- DOMAIN-LOOKUP:16:BEGIN --> ... <!-- DOMAIN-LOOKUP:16:END -->
An exam file that does not exist yet, or is still a zero-item scaffold stub,
keeps a clearly marked placeholder block.

Usage:
    python3 tools/domain_lookup.py 15        # print the table for Practice Exam 1
    python3 tools/domain_lookup.py 16        # print the table for Practice Exam 2
    python3 tools/domain_lookup.py --write   # rewrite every block whose exam file exists
    python3 tools/domain_lookup.py --check   # exit 1 if a block is stale or still a placeholder
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
BACK = MANUSCRIPT / "99-back-matter.md"
EXAMS = {"15": "15-practice-exam-1.md", "16": "16-practice-exam-2.md"}
SECTION_NAMES = {
    "s1": "Departmental Considerations",
    "s2": "Cleaning, Decontamination and Disinfection",
    "s3": "Preparation and Packaging",
    "s4": "Sterilization Process",
    "s5": "Sterile Storage, Transport and Inventory Management",
    "s6": "Patient Care Equipment and Distribution",
    "s7": "Professional Development and Human Relation Skills",
}
PLACEHOLDER = "PLACEHOLDER: item numbers not generated yet"

_spec = importlib.util.spec_from_file_location("domain_mix", ROOT / "qa" / "domain_mix.py")
domain_mix = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(domain_mix)


def markers(exam: str) -> tuple[str, str]:
    return f"<!-- DOMAIN-LOOKUP:{exam}:BEGIN -->", f"<!-- DOMAIN-LOOKUP:{exam}:END -->"


def lookup(exam: str) -> dict[str, list[int]]:
    """Section tag -> sorted item numbers. Raises SystemExit on a bad tag set."""
    text = (MANUSCRIPT / EXAMS[exam]).read_text(encoding="utf-8")
    out: dict[str, list[int]] = {d: [] for d in SECTION_NAMES}
    for qnum, tags in domain_mix.item_tags(text):
        if len(tags) != 1 or tags[0] not in SECTION_NAMES:
            raise SystemExit(f"{EXAMS[exam]} Q{qnum}: expected one section tag, found {tags}")
        out[tags[0]].append(qnum)
    for d, want in domain_mix.EXAM_MIX.items():
        if len(out[d]) != want:
            raise SystemExit(f"{EXAMS[exam]}: {d} has {len(out[d])} items, expected {want}")
    return {d: sorted(v) for d, v in out.items()}


def table(exam: str | None = None) -> str:
    """The worksheet table; exam=None gives the placeholder version."""
    rows = ["| Section | Items | Item numbers | Number correct | Percent |",
            "|---|---|---|---|---|"]
    found = lookup(exam) if exam else None
    for d, name in SECTION_NAMES.items():
        nums = ", ".join(str(n) for n in found[d]) if found else PLACEHOLDER
        rows.append(f"| {name} | {domain_mix.EXAM_MIX[d]} | {nums} | | |")
    rows.append(f"| **Total** | **{sum(domain_mix.EXAM_MIX.values())}** | | | |")
    return "\n".join(rows)


def drafted(exam: str) -> bool:
    """True once the exam file exists AND holds at least one item (a zero-item
    scaffold stub keeps the placeholder)."""
    path = MANUSCRIPT / EXAMS[exam]
    return path.is_file() and bool(domain_mix.item_tags(path.read_text(encoding="utf-8")))


def rebuild(text: str) -> str:
    for exam in EXAMS:
        begin, end = markers(exam)
        if begin not in text or end not in text:
            raise SystemExit(f"{BACK.name}: missing {begin} / {end}")
        body = table(exam) if drafted(exam) else table(None)
        start, stop = text.index(begin), text.index(end) + len(end)
        text = text[:start] + f"{begin}\n\n{body}\n\n{end}" + text[stop:]
    return text


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] in ("--write", "--check"):
        text = BACK.read_text(encoding="utf-8")
        new = rebuild(text)
        if argv[0] == "--write":
            BACK.write_text(new, encoding="utf-8")
            print("section lookup: wrote", ", ".join(
                e for e in EXAMS if drafted(e)) or "nothing (no exams drafted)")
            return 0
        problems = []
        if new != text:
            problems.append("stale (run --write)")
        if PLACEHOLDER in new:
            problems.append("placeholder still present (an exam file is missing)")
        print("section lookup: " + ("; ".join(problems) if problems else "up to date"))
        return 1 if problems else 0
    exam = argv[0]
    if exam not in EXAMS:
        raise SystemExit(f"unknown exam {exam!r}; use one of {', '.join(EXAMS)}")
    if not drafted(exam):
        raise SystemExit(f"{EXAMS[exam]} has no items yet")
    print(table(exam))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
