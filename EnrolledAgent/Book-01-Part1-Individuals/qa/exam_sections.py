"""Structure + sequence gates for one 100-item practice exam (14-, 15-, 16-).

EA1-2026 (Enrolled Agent Exam Part 1; cloned 2026-11-17 from EPA608 Book 1,
itself from CRCST/CCMA/SIE). The real SEE Part 1 is 100 items (85 scored + 15
unscored) over six domains (PSI bulletin p.17; EXAM-FACTS.md section 6). The
book prints each practice exam in domain order (domain_mix.SECTION_RANGE) so
readers can score each domain separately. The heading carries NO minutes: the
book prints the 3.5-hour exam time in Chapter 1 and the exam intro, not in
the structural heading. Each exam file must contain

    # Practice Exam N                                      (h1; page_split_check
                                                            scopes on "Practice Exam")
    ## Practice Exam N (100 questions)                     (exactly one "## ... questions" heading)
    ### Section 1: Preliminary Work with Taxpayer Data (Questions 1-16)
    ### Section 2: Income and Assets (Questions 17-36)     (six h3 section dividers,
    ### Section 3: Deductions and Credits (Questions 37-56)  in this order, each
    ### Section 4: Taxation (Questions 57-74)                directly before the first
    ### Section 5: Advising the Individual Taxpayer (Questions 75-87)  stem of its range)
    ### Section 6: Specialized Returns for Individuals (Questions 88-100)

with N matching the file (14- = 1, 15- = 2, 16- = 3) and exactly
ITEMS_PER_EXAM stems numbered 1..100. The sequence gates apply to the whole key
sequence: max same-letter run <= 2 and 0 repeated 4-letter windows (97 windows
< 256 patterns, so no pigeonhole exemption). The answer-key h1 that prints
after the exam is added at build time, not in the source file.

A scaffold stub (an exam file with ZERO stems and no section heading) is
reported PENDING and passes; pass --strict to fail it (final QA).

Usage: python3 qa/exam_sections.py [--strict] manuscript/14-practice-exam-1.md [...]
"""
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from domain_mix import DOMAINS, EXAM_FILES, SECTION_NAMES, SECTION_RANGE  # noqa: E402  (single source)

ITEMS_PER_EXAM = 100
EXAM_TITLE = "Practice Exam {n}"
ITEMS_PER_EXAM_BY_FILE = {p: ITEMS_PER_EXAM for p in EXAM_FILES}
EXAM_NUMBER_BY_FILE = {p: i + 1 for i, p in enumerate(EXAM_FILES)}
# (h3 divider text, first question) in print order; built from domain_mix.SECTION_RANGE.
SECTION_DIVIDERS = [(f"Section {i + 1}: {SECTION_NAMES[d]} (Questions {SECTION_RANGE[d][0]}-{SECTION_RANGE[d][1]})",
                     SECTION_RANGE[d][0]) for i, d in enumerate(DOMAINS)]

SEC = re.compile(r"^## (.+?) \((\d+) questions\)\s*$", re.M)
H3 = re.compile(r"^### (Section \d.*?)\s*$", re.M)   # section dividers only ("### Answer key" lines are h3 too)
ANY_SEC = re.compile(r"^## .*\(\d+ questions", re.M)
H1 = re.compile(r"^# (.+?)\s*$", re.M)
STEM = re.compile(r"^\*\*Q(\d+)\.\*\*", re.M)
KEY = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*", re.M)


def check(path: str, strict: bool = False) -> bool:
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    if not strict and not STEM.search(text) and not ANY_SEC.search(text):
        print(f"{p.name}: PENDING (scaffold stub, no items drafted yet)")
        return True
    prefix = p.name[:2]
    want_n = EXAM_NUMBER_BY_FILE.get(prefix)
    want_items = ITEMS_PER_EXAM_BY_FILE.get(prefix, ITEMS_PER_EXAM)
    ok = True
    h1s = H1.findall(text)
    want_title = EXAM_TITLE.format(n=want_n) if want_n else None
    if len(h1s) != 1 or not re.fullmatch(re.escape(want_title) if want_title else r"Practice Exam \d+", h1s[0]):
        print(f"{p.name}: needs exactly one h1 '{want_title or 'Practice Exam N'}' (found {h1s})")
        ok = False
    if len(ANY_SEC.findall(text)) != 1:
        print(f"{p.name}: needs exactly one section heading '## {want_title or 'Practice Exam N'} ({ITEMS_PER_EXAM} questions)' "
              f"(found {len(ANY_SEC.findall(text))})")
        print("RESULT: FAIL")
        return False
    h = SEC.search(text)
    if not h:
        print(f"{p.name}: section heading not in the form '## Practice Exam N (Q questions)' (no minutes in the heading)")
        print("RESULT: FAIL")
        return False
    title, n_head = h.group(1), int(h.group(2))
    if want_title and title != want_title:
        print(f"{p.name}: section heading names {title!r}, expected {want_title!r}")
        ok = False
    # Six section dividers, in order, each directly followed (before any other stem) by its first question.
    body_after = text[h.end():]
    h3s = [(m.group(1), m.end()) for m in H3.finditer(body_after)]
    names = [t for t, _ in h3s]
    if names != [t for t, _ in SECTION_DIVIDERS]:
        print(f"{p.name}: section dividers must be exactly {[t for t, _ in SECTION_DIVIDERS]} in order (found {names})")
        ok = False
    else:
        for (t, first), (_, pos) in zip(SECTION_DIVIDERS, h3s):
            nxt = STEM.search(body_after, pos)
            if not nxt or int(nxt.group(1)) != first:
                print(f"{p.name}: divider {t!r} must be followed by Q{first} (found {'Q' + nxt.group(1) if nxt else 'nothing'})")
                ok = False
    if n_head != want_items:
        print(f"{p.name}: heading says {n_head} questions, this exam must have {want_items}")
        ok = False
    keys = {int(q): k for q, k in KEY.findall(text)}
    body = text[h.end():]
    qs = [int(q) for q in STEM.findall(body)]
    stray = len(STEM.findall(text[:h.start()]))
    if stray:
        print(f"{p.name}: {stray} stem(s) before the section heading")
        ok = False
    seq = [keys.get(q, "?") for q in qs]
    run = best = 0
    prev = None
    for c in seq:
        run = run + 1 if c == prev else 1
        prev = c
        best = max(best, run)
    wins = collections.Counter(tuple(seq[j:j + 4]) for j in range(len(seq) - 3))
    rep = sum(1 for c in wins.values() if c > 1)
    numbering_ok = qs == list(range(1, len(qs) + 1))
    sec_ok = (best <= 2 and rep == 0 and len(qs) == want_items == n_head
              and "?" not in seq and numbering_ok)
    ok &= sec_ok
    print(f"{p.name}: {title[:30]:30} items {len(qs):3}/{n_head:<3} max run {best}  rep4 {rep}  "
          f"numbering {'1..n' if numbering_ok else 'BROKEN'}  "
          f"letters {dict(sorted(collections.Counter(seq).items()))}  {'ok' if sec_ok else 'FAIL'}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return ok


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    strict = "--strict" in argv
    paths = [a for a in argv if a != "--strict"]
    return 0 if all([check(a, strict) for a in paths]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
