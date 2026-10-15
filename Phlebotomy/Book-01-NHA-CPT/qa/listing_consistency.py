#!/usr/bin/env python3
"""listing_consistency.py -- plan Task 17 Step 2 (Phlebotomy Book 1).

Proves that every place the book states its counts agrees with the built book:
the cover badge (cover_concepts.py, compose_cover_v2.py), the cover subtitle and
back copy (compose_cover.py), the interior/KDP subtitle (generate_book.py), the
KDP-LISTING.md subtitle field and description, the item stems in
manuscript-publish/, and the stems printed in output/NHACPT-KDP.pdf.

Also enforces the listing rules: description <= 4000 chars, no angle brackets,
no "CPT(R)"/"NHA(R)"/"CPT code", no superlatives or "official/actual" claims.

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
PUB = ROOT / "manuscript-publish"
PDF = ROOT / "output" / "NHACPT-KDP.pdf"
LISTING = ROOT / "KDP-LISTING.md"

TOTAL = 650                       # 450 chapter items + 2 x 100 exam items
CHAPTER_TOTAL = 450
EXAMS, EXAM_ITEMS = 2, 100
PAGES = 242
DESC_LIMIT = 4000
CHAPTER_FILES = {"02": 30, "03": 109, "04": 84, "05": 58, "06": 60, "07": 50, "08": 59}
EXAM_FILES = ("09", "10")
BANNED = [r"CPT®", r"NHA®", r"CPT codes?", r"\bbest\b", r"#1", r"\bultimate\b", r"\bproven\b",
          r"\bguarantee", r"\bofficial\b", r"\bactual\b", r"\breal exam\b"]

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


def says_650_and_2fl(text):
    t = " ".join(text.split()).lower()
    return "650 practice questions" in t, "2 full-length practice exams" in t


print("== Name fields")
gb = consts(ROOT / "generate_book.py", "TITLE", "SUBTITLE", "AUTHOR", "PAGE_COUNT")
cc = consts(ROOT / "compose_cover.py", "SUBTITLE", "SUB1", "SUB2", "PAGE_COUNT", "BACK_INSIDE")
cv = consts(ROOT / "cover_concepts.py", "BADGE", "SUB2_LINES")
c2 = consts(ROOT / "compose_cover_v2.py", "BADGE_NUM", "EXAM_CALLOUT", "SUB2_LINES")
listing = LISTING.read_text()
m = re.search(r"^\| Subtitle \| `([^`]+)` \|", listing, re.M)
lst_sub = m.group(1) if m else ""
m = re.search(r"^\| Title \| `([^`]+)` \|", listing, re.M)
lst_title = m.group(1) if m else ""
check(cc["SUBTITLE"] == gb["SUBTITLE"], "cover SUBTITLE == generate_book.SUBTITLE")
check(lst_sub == gb["SUBTITLE"], "KDP-LISTING subtitle == generate_book.SUBTITLE")
check(lst_title == gb["TITLE"], "KDP-LISTING title == generate_book.TITLE", lst_title)
m = re.search(r"^\| Author \| `(\w+)` in the first-name box, `(\w+)` in the last-name box \|", listing, re.M)
lst_author = " ".join(m.groups()) if m else ""
check(lst_author == gb["AUTHOR"] == "Leah Brennan", "KDP-LISTING author == generate_book.AUTHOR", lst_author)
check(gb["PAGE_COUNT"] == cc["PAGE_COUNT"] == PAGES, "PAGE_COUNT generate_book == compose_cover == 242")

print("== 650 and '2 full-length' on every surface")
for label, text in [("subtitle (generate_book/KDP field)", gb["SUBTITLE"]),
                    ("cover_concepts SUB2_LINES", " ".join(cv["SUB2_LINES"])),
                    ("compose_cover_v2 SUB2_LINES", " ".join(c2["SUB2_LINES"]))]:
    q, e = says_650_and_2fl(text)
    check(q and e, f"{label}: '650 Practice Questions' + '2 Full-Length Practice Exams'")
check(cv["BADGE"][0] == str(TOTAL), "cover badge C1 (cover_concepts.BADGE)", " ".join(cv["BADGE"]))
check(c2["BADGE_NUM"] == str(TOTAL), "cover badge v2 (compose_cover_v2.BADGE_NUM)", c2["BADGE_NUM"])
check(" ".join(c2["EXAM_CALLOUT"]).startswith(f"+ {EXAMS} FULL-LENGTH 100-QUESTION"),
      "cover exam callout v2", " ".join(c2["EXAM_CALLOUT"]))
back = " ".join(cc["BACK_INSIDE"]).lower()
check("650 practice questions" in back and "2 full-length practice exams of 100 questions" in back,
      "back cover WHAT'S INSIDE: 650 + 2 full-length x 100")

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
check(f"{TOTAL} practice questions" in d, "description: '650 practice questions'")
check(f"{EXAMS} full-length practice exams of {EXAM_ITEMS} questions each" in d,
      "description: '2 full-length practice exams of 100 questions each'")
m = re.search(r"(\d+) chapter questions: (\d+) on core knowledge, (\d+) on safety and compliance, "
              r"(\d+) on patient preparation, (\d+) on routine blood collections, (\d+) on special "
              r"collections and point-of-care testing, and (\d+) on specimen processing", d)
parts = [int(x) for x in m.groups()] if m else []
want = [CHAPTER_TOTAL, CHAPTER_FILES["02"], CHAPTER_FILES["03"], CHAPTER_FILES["04"],
        CHAPTER_FILES["05"] + CHAPTER_FILES["06"], CHAPTER_FILES["07"], CHAPTER_FILES["08"]]
check(parts == want, "description chapter breakdown == manuscript", str(parts))
check(bool(parts) and sum(parts[1:]) == parts[0] and parts[0] + EXAMS * EXAM_ITEMS == TOTAL,
      "description breakdown sums: 450 + 2 x 100 = 650")
check("Fourteen color figures" in d, "description: Fourteen figures")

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
q, e = says_650_and_2fl(flat[:600])
check(q and e, "PDF title page: 650 + 2 Full-Length")
pdf_hits = [p for p in (r"CPT®", r"NHA®", r"CPT codes?") if re.search(p, txt)]
check(not pdf_hits, "PDF has no CPT®/NHA®/CPT code", ", ".join(pdf_hits) or "none")

print(f"\nlisting_consistency: RESULT {'PASS' if not fails else 'FAIL'}"
      + (f" ({len(fails)} failed: {'; '.join(fails)})" if fails else ""))
sys.exit(1 if fails else 0)
