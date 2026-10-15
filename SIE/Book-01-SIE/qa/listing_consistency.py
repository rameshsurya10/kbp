#!/usr/bin/env python3
"""listing_consistency.py -- SIE plan Tasks 22/24/25 (cloned 2026-10-13 from
the Phlebotomy Book 1 gate; the cover checks are completed in Task 23/24 when
the chosen cover script and KDP-LISTING.md exist).

Proves that every place the book states its counts agrees with the built book:
the cover subtitle and back copy (compose_cover.py), the interior/KDP subtitle
(generate_book.py), the KDP-LISTING.md subtitle field and description, the
item stems in manuscript-publish/, and the stems printed in
output/SIE2027-KDP.pdf.

Also enforces the listing rules (plan "Claims and trademark"): description <=
4000 chars, no angle brackets, no banned claims ("official", "FINRA-approved",
"endorsed", "guarantee", "pass rate", "#1", "best", "Smart SIE", ...), and no
dollar figures in the title or subtitle.

Usage (from the book root):  python3 qa/listing_consistency.py
Exit 0 = PASS, 1 = FAIL. Reads files only; parses Python sources with ast
(never imports or runs the cover scripts).
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
import section_mix as sm  # noqa: E402  (the one allocation table)

PUB = ROOT / "manuscript-publish"
PDF = ROOT / "output" / "SIE2027-KDP.pdf"
LISTING = ROOT / "KDP-LISTING.md"

TOTAL = sm.BOOK_TOTAL                      # 750 = 600 chapter items + 2 x 75 exam items
CHAPTER_TOTAL = sm.CHAPTER_TOTAL           # 600
EXAMS, EXAM_ITEMS = len(sm.EXAM_TARGET), sum(sm.EXAM_MIX.values())   # 2, 75
PAGES = 400                                # PLACEHOLDER: the final pdfinfo count (Task 22)
AUTHOR = "Elliot Mayfield"
DESC_LIMIT = 4000
CHAPTER_FILES = sm.CHAPTER_TARGET          # {"02": 40, ..., "17": 54}
EXAM_FILES = tuple(sm.EXAM_TARGET)         # ("18", "19")
BANNED = [r"\bofficial\b", r"FINRA-approved", r"FINRA-aligned", r"\bendorsed\b",
          r"\b(?:real|actual) exam questions\b", r"\bguarantee", r"pass rate",
          r"pass on your first try", r"#1", r"\bbest\b", r"\bultimate\b", r"\bproven\b",
          r"smart\s*sie"]
SECTION_PHRASES = ("capital markets", "products and their risks",
                   "trading, customer accounts and prohibited activities", "regulatory framework")

STEM = re.compile(r"^\*\*Q\d+\.\*\*", re.M)
PDF_STEM = re.compile(r"^Q\d+\.\s", re.M)
PDF_KEY = re.compile(r"^Q\d+: [A-D]\b", re.M)

fails = []


def check(ok, label, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))
    if not ok:
        fails.append(label)


def consts(path, *names):
    """Module-level constant values from a Python file, without executing it."""
    tree = ast.parse(path.read_text())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id in names:
                    out[t.id] = ast.literal_eval(node.value)
    missing = set(names) - set(out)
    if missing:
        sys.exit(f"listing_consistency: {path.name} lacks {sorted(missing)}")
    return out


def says_counts(text):
    t = " ".join(text.split()).lower()
    return f"{TOTAL} practice questions" in t, f"{EXAMS} full-length practice exams" in t


print("== Name fields")
gb = consts(ROOT / "generate_book.py", "TITLE", "SUBTITLE", "AUTHOR", "PAGE_COUNT")
cc = consts(ROOT / "compose_cover.py", "SUBTITLE", "SUB1", "SUB2", "PAGE_COUNT", "BACK_INSIDE", "BADGE")
if not LISTING.is_file():
    sys.exit(f"listing_consistency: FAIL -- {LISTING.name} not written yet (Task 24)")
listing = LISTING.read_text()
m = re.search(r"^\| Subtitle \| `([^`]+)` \|", listing, re.M)
lst_sub = m.group(1) if m else ""
m = re.search(r"^\| Title \| `([^`]+)` \|", listing, re.M)
lst_title = m.group(1) if m else ""
check(cc["SUBTITLE"] == gb["SUBTITLE"], "cover SUBTITLE == generate_book.SUBTITLE")
check(lst_sub == gb["SUBTITLE"], "KDP-LISTING subtitle == generate_book.SUBTITLE")
check(lst_title == gb["TITLE"], "KDP-LISTING title == generate_book.TITLE", lst_title)
check("$" not in gb["TITLE"] + gb["SUBTITLE"], "no dollar figures in title/subtitle")
m = re.search(r"^\| Author \| `(\w+)` in the first-name box, `(\w+)` in the last-name box \|", listing, re.M)
lst_author = " ".join(m.groups()) if m else ""
check(lst_author == gb["AUTHOR"] == AUTHOR, "KDP-LISTING author == generate_book.AUTHOR", lst_author)
check(gb["PAGE_COUNT"] == cc["PAGE_COUNT"] == PAGES, f"PAGE_COUNT generate_book == compose_cover == {PAGES}")

print(f"== {TOTAL} and '{EXAMS} full-length' on every surface")
q, e = says_counts(gb["SUBTITLE"])
check(q and e, f"subtitle: '{TOTAL} Practice Questions' + '{EXAMS} Full-Length Practice Exams'")
check(cc["BADGE"][0] == str(TOTAL), "cover badge (compose_cover.BADGE)", " ".join(cc["BADGE"]))
back = " ".join(cc["BACK_INSIDE"]).lower()
check(f"{TOTAL} practice questions" in back
      and f"{EXAMS} full-length practice exams of {EXAM_ITEMS} questions" in back,
      f"back cover WHAT'S INSIDE: {TOTAL} + {EXAMS} full-length x {EXAM_ITEMS}")

print("== Description")
m = re.search(r"^## Description\n.*?^```\n(.*?)^```", listing, re.M | re.S)
desc = m.group(1).rstrip("\n") if m else ""
check(bool(desc), "description block found")
check(len(desc) <= DESC_LIMIT, f"description <= {DESC_LIMIT} chars", f"{len(desc)} chars")
m = re.search(r"\*\*([\d,]+) characters\*\*", listing)
stated = int(m.group(1).replace(",", "")) if m else -1
check(stated == len(desc), "stated character count == len(description)", f"stated {stated}")
check("<" not in desc and ">" not in desc, "description has 0 angle brackets",
      f"< {desc.count('<')}, > {desc.count('>')}")
hits = [p for p in BANNED if re.search(p, desc, re.I)]
check(not hits, "description has no banned terms", ", ".join(hits) or "none")
d = " ".join(desc.split())
check(f"{TOTAL} practice questions" in d, f"description: '{TOTAL} practice questions'")
check(f"{EXAMS} full-length practice exams of {EXAM_ITEMS} questions each" in d,
      f"description: '{EXAMS} full-length practice exams of {EXAM_ITEMS} questions each'")
m = re.search(r"(\d+) chapter questions: (\d+) on " + re.escape(SECTION_PHRASES[0]) + r", (\d+) on "
              + re.escape(SECTION_PHRASES[1]) + r", (\d+) on " + re.escape(SECTION_PHRASES[2])
              + r",? and (\d+) on " + re.escape(SECTION_PHRASES[3]), d, re.I)
parts = [int(x) for x in m.groups()] if m else []
want = [CHAPTER_TOTAL] + [sm.SECTION_TARGET[k] for k in sm.SECTIONS]
check(parts == want, "description chapter breakdown == allocation", str(parts))
check(bool(parts) and sum(parts[1:]) == parts[0] and parts[0] + EXAMS * EXAM_ITEMS == TOTAL,
      f"description breakdown sums: {CHAPTER_TOTAL} + {EXAMS} x {EXAM_ITEMS} = {TOTAL}")

print("== manuscript-publish stems")
total = 0
for pre, n in CHAPTER_FILES.items():
    f = next(PUB.glob(f"{pre}-*.md"))
    got = len(STEM.findall(f.read_text()))
    total += got
    check(got == n, f"{f.name}: {got} stems", f"want {n}")
for pre in EXAM_FILES:
    f = next(PUB.glob(f"{pre}-*.md"))
    txt = f.read_text()
    got = len(STEM.findall(txt))
    total += got
    check(got == EXAM_ITEMS, f"{f.name}: {got} stems", f"want {EXAM_ITEMS}")
    check(f"({EXAM_ITEMS} questions" in txt, f"{f.name}: heading says {EXAM_ITEMS} questions")
check(total == TOTAL, f"manuscript-publish total stems = {total}", f"want {TOTAL}")

print("== Built PDF")
info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, check=True).stdout
pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
check(pages == PAGES, f"pdfinfo pages = {pages}", f"want {PAGES}")
txt = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
stems, keys = len(PDF_STEM.findall(txt)), len(PDF_KEY.findall(txt))
check(stems == TOTAL, f"PDF printed stems = {stems}", f"want {TOTAL}")
check(keys == TOTAL, f"PDF printed answer keys = {keys}", f"want {TOTAL}")
heads = re.findall(r"Practice Exam \d \((\d+) questions", txt)
check(len(heads) == EXAMS and all(int(h) == EXAM_ITEMS for h in heads),
      f"PDF exam headings = {len(heads)} x {sorted(set(heads))}")
flat = " ".join(txt.split())
q, e = says_counts(flat[:600])
check(q and e, f"PDF title page: {TOTAL} + {EXAMS} Full-Length")
pdf_hits = [p for p in (r"smart\s*sie", r"FINRA-approved", r"\bofficial\b") if re.search(p, txt, re.I)]
check(not pdf_hits, "PDF has no Smart SIE / FINRA-approved / official", ", ".join(pdf_hits) or "none")

print(f"\nlisting_consistency: RESULT {'PASS' if not fails else 'FAIL'}"
      + (f" ({len(fails)} failed: {'; '.join(fails)})" if fails else ""))
sys.exit(1 if fails else 0)
