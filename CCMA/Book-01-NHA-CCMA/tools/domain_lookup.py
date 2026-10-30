"""Item-to-domain lookup for the score-by-section worksheet in the back matter.

Reads the `<!-- TAG: dX | OUTLINE: code -->` comment in every item of a
practice exam (manuscript/17-practice-exam-1.md, manuscript/18-practice-exam-2.md),
using the same item/tag parser as qa/domain_mix.py, and builds the worksheet
table: one row per CCMA domain/subdomain with its scored-item count and the exam item
numbers that belong to it, plus blank "Number correct" and "Percent" cells for
the reader. (The file keeps its clone-source name, domain_lookup.py.)

The worksheet in manuscript/99-back-matter.md holds one block per exam between
    <!-- DOMAIN-LOOKUP:17:BEGIN --> ... <!-- DOMAIN-LOOKUP:17:END -->
    <!-- DOMAIN-LOOKUP:18:BEGIN --> ... <!-- DOMAIN-LOOKUP:18:END -->
An exam file that does not exist yet keeps a clearly marked placeholder block.

Usage:
    python3 tools/domain_lookup.py 17        # print the table for Practice Exam 1
    python3 tools/domain_lookup.py 18        # print the table for Practice Exam 2
    python3 tools/domain_lookup.py --write   # rewrite every block whose exam file exists
    python3 tools/domain_lookup.py --check   # exit 1 if a block is stale or still a placeholder
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
BACK = MANUSCRIPT / "99-back-matter.md"
EXAMS = {"17": "17-practice-exam-1.md", "18": "18-practice-exam-2.md"}
SECTION_NAMES = {
    "d1": "Foundational Knowledge and Basic Science",
    "d2": "Anatomy and Physiology",
    "d3a": "Clinical Patient Care: Patient Intake and Vitals",
    "d3b": "Clinical Patient Care: General Patient Care",
    "d3c": "Clinical Patient Care: Infection Control and Safety",
    "d3d": "Clinical Patient Care: Point of Care Testing and Laboratory Procedures",
    "d3e": "Clinical Patient Care: Phlebotomy",
    "d3f": "Clinical Patient Care: EKG and Cardiovascular Testing",
    "d4": "Patient Care Coordination and Education",
    "d5": "Administrative Assisting",
    "d6": "Communication and Customer Service",
    "d7": "Medical Law and Ethics",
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
            raise SystemExit(f"{EXAMS[exam]} Q{qnum}: expected one domain tag, found {tags}")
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


def rebuild(text: str) -> str:
    for exam, fname in EXAMS.items():
        begin, end = markers(exam)
        if begin not in text or end not in text:
            raise SystemExit(f"{BACK.name}: missing {begin} / {end}")
        body = table(exam) if (MANUSCRIPT / fname).is_file() else table(None)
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
                e for e, f in EXAMS.items() if (MANUSCRIPT / f).is_file()) or "nothing (no exams)")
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
    if not (MANUSCRIPT / EXAMS[exam]).is_file():
        raise SystemExit(f"{EXAMS[exam]} does not exist yet")
    print(table(exam))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
