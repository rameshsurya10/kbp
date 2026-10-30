#!/usr/bin/env python3
"""listing_consistency.py -- CCMA Book 1 pre-upload gate (ported 2026-10-28
from SIE Book 1, cloned from the Phlebotomy Book 1 gate). The cover checks run
once the chosen cover script (cover_wrap.py) and KDP-LISTING.md exist;
before that every check that needs them is PENDING (see "Prerequisites").

Proves that every place the book states its counts agrees with the built book:
the cover subtitle and back copy (compose_cover.py), the interior/KDP subtitle
(generate_book.py), the KDP-LISTING.md subtitle field and description, the
item stems in manuscript-publish/, and the stems printed in
output/CCMA2027-KDP.pdf.

Also enforces the listing rules (plan "Claims and trademark"): description <=
4000 chars, no angle brackets, no banned claims ("official", "NHA-approved",
"endorsed", "guarantee", "pass rate", "#1", "best", "CCMA®", "NHA®", the AAMA's
"Certified Medical Assistant"/"CMA" mark, ...), no dollar figures in the title,
subtitle or description (account posture), the description's counts equal the
allocation (900 = 600 + 2 x 150, split 15/8/84/12/12/12/7 by domain) AND
strip_verify.py's EXPECTED_TOTALS, and the KDP-LISTING keywords repeat no
title/subtitle word.

Prerequisites (CCMA change): the built PDF, KDP-LISTING.md and compose_cover.py
do not exist during drafting. While any is missing the gate prints which and
exits 0 as PENDING; with --final a missing prerequisite FAILS.

The page count is read from pdfinfo (no hard-coded placeholder). Checks that
depend on build/cover outputs report PENDING, not FAIL, while their inputs are
still placeholders: PAGE_COUNT in generate_book/compose_cover (400 placeholder
until the final build), the back-cover WHAT'S INSIDE copy (PLACEHOLDER) and the
final cover files. Run with --final before upload to turn every PENDING into a
FAIL.

Usage (from the book root):  python3 qa/listing_consistency.py [--final]
Exit 0 = PASS (PENDING allowed unless --final), 1 = FAIL. Reads files only; parses Python sources with ast
(never imports or runs the cover scripts).
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
import domain_mix as sm  # noqa: E402  (the one allocation table)

PUB = ROOT / "manuscript-publish"
PDF = ROOT / "output" / "CCMA2027-KDP.pdf"
LISTING = ROOT / "KDP-LISTING.md"

TOTAL = sm.BOOK_TOTAL                      # 900 = 600 chapter items + 2 x 150 exam items
CHAPTER_TOTAL = sm.CHAPTER_TOTAL           # 600
EXAMS, EXAM_ITEMS = len(sm.EXAM_TARGET), sum(sm.EXAM_MIX.values())   # 2, 150
FINAL = "--final" in sys.argv[1:]
COVER_FILES = (ROOT / "output" / "CCMA2027-Cover-Wrap.pdf", ROOT / "output" / "CCMA2027-Cover-eBook.jpg")
AUTHOR = "Leah Brennan"
DESC_LIMIT = 4000
CHAPTER_FILES = sm.CHAPTER_TARGET          # {"02": 30, ..., "16": 28}
EXAM_FILES = tuple(sm.EXAM_TARGET)         # ("17", "18")
BANNED = [r"\bofficial\b", r"NHA-approved", r"NHA-aligned", r"\bendorsed\b",
          r"\b(?:real|actual) exam questions\b", r"\bguarantee", r"pass rate",
          r"pass on your first try", r"#1", r"\bbest\b", r"\bultimate\b", r"\bproven\b",
          r"\bapproved\b", r"\baligned\b", r"\bbestsell", r"\btop-rated\b",
          r"CCMA\s*®", r"NHA\s*®", r"\bcertified medical assistant\b", r"\bCMA\b"]   # EXAM-FACTS section 9
TITLE_WORDS_EXTRA = ("exams",)             # plural of a title word, also barred from keywords
# The seven test-plan domains (Domain 3 = the six d3* subdomains summed).
TOP_DOMAINS = ("d1", "d2", "d3", "d4", "d5", "d6", "d7")
TOP_MIX = {t: sum(n for d, n in sm.EXAM_MIX.items() if d.startswith(t)) for t in TOP_DOMAINS}   # 15/8/84/12/12/12/7

STEM = re.compile(r"^\*\*Q\d+\.\*\*", re.M)
PDF_STEM = re.compile(r"^Q\d+\.\s", re.M)
PDF_KEY = re.compile(r"^Q\d+: [A-D]\b", re.M)

fails, pending = [], []


def check(ok, label, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))
    if not ok:
        fails.append(label)


def check_or_pending(waiting, ok, label, detail=""):
    """PENDING while a build/cover input is still a placeholder (FAIL under --final)."""
    if waiting and not FINAL:
        print(f"  [PENDING] {label}" + (f"  ({detail})" if detail else ""))
        pending.append(label)
    else:
        check(ok, label, detail)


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
    return f"{TOTAL} practice questions" in t, (f"{EXAMS} full-length practice exams" in t
                                                or f"{EXAMS} full-length {EXAM_ITEMS}-question practice exams" in t)


print("== Prerequisites")
missing_pre = [p.name for p in (PDF, LISTING, ROOT / "cover_wrap.py") if not p.is_file()]
if missing_pre:
    print(f"  [{'FAIL' if FINAL else 'PENDING'}] not built yet: {', '.join(missing_pre)}")
    print(f"\nlisting_consistency: RESULT {'FAIL' if FINAL else 'PENDING'} (prerequisites missing)")
    sys.exit(1 if FINAL else 0)
info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, check=True).stdout
PAGES = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))   # the built interior is the truth
sv = consts(ROOT / "strip_verify.py", "EXPECTED_TOTALS")["EXPECTED_TOTALS"]

print("== Name fields")
gb = consts(ROOT / "generate_book.py", "TITLE", "SUBTITLE", "AUTHOR", "PAGE_COUNT")
# The chosen cover (2026-10-29) is cover_wrap.py (concept E2); the badge count lives in
# cover_concepts.N_ITEMS. The front shows a shortened subtitle (SUB_LINES), so it is checked
# for the same counts rather than for the full KDP string.
cc = consts(ROOT / "cover_wrap.py", "SUB_LINES", "PAGE_COUNT", "INSIDE_L", "INSIDE_R", "ICONS", "CHECKLIST")
cc["N_ITEMS"] = consts(ROOT / "cover_concepts.py", "N_ITEMS", "EXAM_LEN")
if not LISTING.is_file():
    sys.exit(f"listing_consistency: FAIL -- {LISTING.name} not written yet")
listing = LISTING.read_text()
m = re.search(r"^\| Subtitle \| `([^`]+)` \|", listing, re.M)
lst_sub = m.group(1) if m else ""
m = re.search(r"^\| Title \| `([^`]+)` \|", listing, re.M)
lst_title = m.group(1) if m else ""
front_sub = " ".join(" ".join(cc["SUB_LINES"]).replace("+ ", "").split()).lower()
check(f"{TOTAL} practice questions" in front_sub and f"{EXAMS} full-length {EXAM_ITEMS}-question practice exams" in front_sub,
      "cover front subtitle states the KDP subtitle's counts", front_sub)
check(lst_sub == gb["SUBTITLE"], "KDP-LISTING subtitle == generate_book.SUBTITLE")
check(lst_title == gb["TITLE"], "KDP-LISTING title == generate_book.TITLE", lst_title)
check("$" not in gb["TITLE"] + gb["SUBTITLE"], "no dollar figures in title/subtitle")
m = re.search(r"^\| Author \| `(\w+)` in the first-name box, `(\w+)` in the last-name box \|", listing, re.M)
lst_author = " ".join(m.groups()) if m else ""
check(lst_author == gb["AUTHOR"] == AUTHOR, "KDP-LISTING author == generate_book.AUTHOR", lst_author)
placeholder_pc = 400 in (gb["PAGE_COUNT"], cc["PAGE_COUNT"])
check_or_pending(placeholder_pc, gb["PAGE_COUNT"] == cc["PAGE_COUNT"] == PAGES,
                 f"PAGE_COUNT generate_book == cover_wrap == pdfinfo {PAGES}",
                 f"generate_book {gb['PAGE_COUNT']}, cover_wrap {cc['PAGE_COUNT']}")

print(f"== {TOTAL} and '{EXAMS} full-length' on every surface")
q, e = says_counts(gb["SUBTITLE"])
check(q and e, f"subtitle: '{TOTAL} Practice Questions' + '{EXAMS} Full-Length Practice Exams'")
check(cc["N_ITEMS"]["N_ITEMS"] == TOTAL and cc["N_ITEMS"]["EXAM_LEN"] == EXAM_ITEMS,
      "cover badge/seal count (cover_concepts.N_ITEMS)", str(cc["N_ITEMS"]))
icons = " ".join(" ".join(lbl) for _, lbl in cc["ICONS"]).lower()
inside = " ".join(cc["INSIDE_L"] + cc["INSIDE_R"]).lower()
check(f"{TOTAL} practice questions" in icons and f"{EXAMS} full-length practice exams" in icons
      and f"{CHAPTER_TOTAL} chapter questions" in inside and f"{EXAMS} full-length {EXAM_ITEMS}-question exams" in inside,
      f"back cover: {TOTAL} + {CHAPTER_TOTAL} chapter + {EXAMS} full-length x {EXAM_ITEMS}")
check(f"{TOTAL} Practice Questions" in cc["CHECKLIST"], "front clipboard checklist count", cc["CHECKLIST"][0])
missing = [f.name for f in COVER_FILES if not f.is_file()]
check_or_pending(bool(missing), not missing, "final cover files built", ", ".join(missing) or "both present")
check(sv["stems"] == sv["keys"] == TOTAL and sv["flash"] == 0,
      f"strip_verify EXPECTED_TOTALS == {TOTAL}/{TOTAL}/0", str(sv))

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
check("$" not in desc, "description has no dollar sign (account posture)")
check("follows NHA's published CCMA test plan" in " ".join(desc.split()),
      "description: allowed test-plan claim present")
check("not affiliated with, and does not sponsor or endorse, this book" in " ".join(desc.split()),
      "description: disclaimer line present")
d = " ".join(desc.split())
check(f"{TOTAL} practice questions" in d and TOTAL == sv["stems"],
      f"description: '{TOTAL} practice questions' == strip_verify stems {sv['stems']}")
split = ", ".join(str(TOP_MIX[k]) for k in TOP_DOMAINS[:-1]) + f" and {TOP_MIX[TOP_DOMAINS[-1]]}"
check(f"split {split} across the seven domains" in d, f"description: exam split '{split}' == EXAM_MIX")
check(f"{EXAMS} full-length practice exams of {EXAM_ITEMS} questions each" in d,
      f"description: '{EXAMS} full-length practice exams of {EXAM_ITEMS} questions each'")
check(f"{CHAPTER_TOTAL} chapter questions" in d, f"description: '{CHAPTER_TOTAL} chapter questions'")
check(CHAPTER_TOTAL + EXAMS * EXAM_ITEMS == TOTAL, f"allocation sums: {CHAPTER_TOTAL} + {EXAMS} x {EXAM_ITEMS} = {TOTAL}")

print("== Keywords")
kw = re.findall(r"^\| \d \| `([^`]+)` \| (\d+) \|", listing, re.M)
check(len(kw) == 7, "7 keywords in the keyword table", str(len(kw)))
barred = set(re.findall(r"[a-z0-9]+", (gb["TITLE"] + " " + gb["SUBTITLE"]).lower())) | set(TITLE_WORDS_EXTRA)
barred -= {"and", "for", "the", "2"}                       # function words and the bare digit
for k, n in kw:
    rep_words = sorted(set(re.findall(r"[a-z0-9]+", k.lower())) & barred)
    check(not rep_words and len(k) == int(n) <= 50 and "$" not in k
          and not any(re.search(p, k, re.I) for p in BANNED),
          f"keyword '{k}': no title/subtitle word, <= 50 chars, stated length right",
          ", ".join(rep_words) or f"{len(k)} chars")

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
check(total == TOTAL == sv["stems"], f"manuscript-publish total stems = {total}",
      f"want {TOTAL} = strip_verify {sv['stems']}")

print("== Built PDF")
m = re.search(r"\*\*(\d+) pages\*\*", listing)
check(bool(m) and int(m.group(1)) == PAGES, f"KDP-LISTING states pdfinfo pages = {PAGES}",
      m.group(1) if m else "no '**N pages**' line")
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
# The interior may name TJC's "Official 'Do Not Use' List", so the PDF check flags only
# "official" used as a claim about the book or exam, plus the trademark misuses.
PDF_CLAIMS = (r"NHA-approved", r"\bofficially\b", r"CCMA\s*®", r"NHA\s*®",
              r"\bofficial\s+(?:ccma|nha|exam|practice|study|guide|content|test|questions?|book|prep|answers?)\b")
pdf_hits = [p for p in PDF_CLAIMS if re.search(p, txt, re.I)]
check(not pdf_hits, "PDF has no NHA-approved / official / CCMA® / NHA®", ", ".join(pdf_hits) or "none")

print(f"\nlisting_consistency: RESULT {'PASS' if not fails else 'FAIL'}"
      + (f" ({len(fails)} failed: {'; '.join(fails)})" if fails else "")
      + (f"; {len(pending)} PENDING (build/cover inputs): {'; '.join(pending)}" if pending else ""))
sys.exit(1 if fails else 0)
