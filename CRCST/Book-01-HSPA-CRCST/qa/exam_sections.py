"""Structure + sequence gates for one 150-item practice exam (15-, 16-).

CRCST Book 1 (ported 2026-11-03 from CCMA Book 1, itself from SIE Book 1 and
the Phlebotomy gate). The real CRCST is 150 items (125 scored + 25 unscored
pretest) in 3 hours (EXAM-FACTS.md section 3), so each 150-item practice exam
is timed at the real sitting length, 180 minutes. Each exam file is ONE timed
section, so it must contain

    # Practice Exam N                                   (h1; page_split_check
                                                         scopes on "Practice Exam")
    ## Practice Exam N (150 questions, 180 minutes)     (exactly one "## ... questions" heading)

with N matching the file (15- = 1, 16- = 2), the heading at exactly
ITEMS_PER_EXAM questions and MINUTES_PER_EXAM minutes, and exactly
ITEMS_PER_EXAM stems. Because the single section IS the whole exam, the
sequence gates apply to the whole key sequence: max same-letter run <= 2 and 0
repeated 4-letter windows. 147 windows < 256 patterns, so no pigeonhole
exemption arises (and measure.py is run on 15-/16- WITH its sequence gates
too). The answer key h1 that prints after the exam is added at build time, not
in the source file.

A scaffold stub (an exam file with ZERO stems and no section heading) is
reported PENDING and passes; pass --strict to fail it (final QA).

Usage: python3 qa/exam_sections.py [--strict] manuscript/15-practice-exam-1.md [...]
"""
import collections
import re
import sys
from pathlib import Path

ITEMS_PER_EXAM = 150
MINUTES_PER_EXAM = 180
ITEMS_PER_EXAM_BY_FILE = {"15": ITEMS_PER_EXAM, "16": ITEMS_PER_EXAM}
EXAM_NUMBER_BY_FILE = {"15": 1, "16": 2}

SEC = re.compile(r"^## (.+?) \((\d+) questions, (\d+) minutes\)\s*$", re.M)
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
    if len(h1s) != 1 or not re.fullmatch(rf"Practice Exam {want_n}" if want_n else r"Practice Exam \d+", h1s[0]):
        print(f"{p.name}: needs exactly one h1 'Practice Exam {want_n or 'N'}' (found {h1s})")
        ok = False
    if len(ANY_SEC.findall(text)) != 1:
        print(f"{p.name}: needs exactly one section heading f'## Practice Exam N ({ITEMS_PER_EXAM} questions, {MINUTES_PER_EXAM} minutes)' "
              f"(found {len(ANY_SEC.findall(text))})")
        print("RESULT: FAIL")
        return False
    h = SEC.search(text)
    if not h:
        print(f"{p.name}: section heading not in the form '## Practice Exam N (Q questions, M minutes)'")
        print("RESULT: FAIL")
        return False
    title, n_head, minutes = h.group(1), int(h.group(2)), int(h.group(3))
    if minutes != MINUTES_PER_EXAM:
        print(f"{p.name}: heading says {minutes} minutes, the exam is timed at {MINUTES_PER_EXAM}")
        ok = False
    if want_n and title != f"Practice Exam {want_n}":
        print(f"{p.name}: section heading names {title!r}, expected 'Practice Exam {want_n}'")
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
