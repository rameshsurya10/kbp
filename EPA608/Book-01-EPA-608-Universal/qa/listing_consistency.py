#!/usr/bin/env python3
"""listing_consistency.py -- EPA608 Book 1 pre-upload gate (ported 2026-11-12
from CRCST Book 1's final version, itself from CCMA, SIE and the Phlebotomy
gate). The cover checks run once the chosen cover script (cover_wrap.py) and
KDP-LISTING.md exist; before that every check that needs them is PENDING (see
"Prerequisites").

Proves that every place the book states its counts agrees with the built book:
the cover subtitle and back copy (cover_wrap.py), the interior/KDP subtitle
(generate_book.py), the KDP-LISTING.md subtitle field and description, the
item stems in manuscript-publish/, and the stems printed in
output/EPA608-2027-KDP.pdf.

Also enforces the listing rules (EXAM-FACTS.md section 6, CONVENTIONS section
6): description <= 4000 chars, no angle brackets, no banned claims
("official", "EPA-approved", "actual/real exam questions", "endorsed" outside
the mandated disclaimer, "guarantee", "pass rate", "#1", "best", any passing
percentage in the LISTING), no dollar figures in the title, subtitle or
description (account posture), the mandated disclaimer (read verbatim from
CONVENTIONS.md section 6) present, the description's counts equal the
allocation (800 = 500 + 3 x 100, split 25/25/25/25 by section) AND
strip_verify.py's EXPECTED_TOTALS, and the KDP-LISTING keywords repeat no
title/subtitle word. The INTERIOR may print the sourced 70 percent passing
score (40 CFR Part 82 Subpart F, Appendix D (e)); the PDF check bans only
claims about the book (EPA-approved study material, actual exam questions,
official guide).

Prerequisites: the built PDF, KDP-LISTING.md and cover_wrap.py do not exist
during drafting. While any is missing the gate prints which and exits 0 as
PENDING; with --final a missing prerequisite FAILS. The cover badge count is
read from cover_wrap.py (N_ITEMS, EXAM_LEN) or, if the cover keeps them in a
concepts script as CCMA did, from cover_concepts.py.

The page count is read from pdfinfo (no hard-coded placeholder). Checks that
depend on build/cover outputs report PENDING, not FAIL, while their inputs are
still placeholders: PAGE_COUNT in generate_book/cover_wrap (320 placeholder
until the final build) and the final cover files. Run with --final before
upload to turn every PENDING into a FAIL.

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
from source_overlap import disclaimer_text  # noqa: E402  (CONVENTIONS section 6, verbatim)

PUB = ROOT / "manuscript-publish"
PDF = ROOT / "output" / "EPA608-2027-KDP.pdf"
LISTING = ROOT / "KDP-LISTING.md"

TOTAL = sm.BOOK_TOTAL                      # 800 = 500 chapter items + 3 x 100 exam items
CHAPTER_TOTAL = sm.CHAPTER_TOTAL           # 500
EXAMS, EXAM_ITEMS = len(sm.EXAM_TARGET), sum(sm.EXAM_MIX.values())   # 3, 100
FINAL = "--final" in sys.argv[1:]
COVER_FILES = (ROOT / "output" / "EPA608-2027-Cover-Wrap.pdf", ROOT / "output" / "EPA608-2027-Cover-eBook.jpg")
AUTHOR = "Cole Brandt"
PAGE_PLACEHOLDER = 320                     # generate_book.PAGE_COUNT_PLACEHOLDER
DESC_LIMIT = 4000
CHAPTER_FILES = sm.CHAPTER_TARGET          # {"02": 40, ..., "11": 80}
EXAM_FILES = tuple(sm.EXAM_TARGET)         # ("12", "13", "14")
# EXAM-FACTS section 6: claims and any passing percentage (LISTING only -- the interior
# prints the sourced 70 percent / 84 percent passing scores). A percentage within 40
# characters of "pass..." in the same sentence.
PASS_PCT = [r"\b\d{1,3}\s*(?:%|percent)[^.]{0,40}\bpass", r"\bpass\w*\b[^.]{0,40}\b\d{1,3}\s*(?:%|percent)"]
BANNED = [r"\bofficial\b", r"EPA[- ]approved", r"EPA[- ]certified (?:study|guide|book)", r"\bendorsed\b",
          r"\b(?:real|actual) exam questions\b", r"\bguarantee", r"pass rate",
          r"pass on your first try", r"#1", r"\bbest\b", r"\bultimate\b", r"\bproven\b",
          r"\bapproved\b", r"\baligned\b", r"\bbestsell", r"\btop-rated\b",
          r"test bank questions", r"\b70\s*(?:%|percent)", r"\b84\s*(?:%|percent)"] + PASS_PCT
DISCLAIMER = disclaimer_text()
TITLE_WORDS_EXTRA = ("exams",)             # plural of a title word, also barred from keywords
# The four EPA 608 test sections (Core, Type I, Type II, Type III).
TOP_DOMAINS = sm.DOMAINS
TOP_MIX = dict(sm.EXAM_MIX)                                                    # 25/25/25/25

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
                                                or f"{EXAMS} full-length universal practice exams" in t
                                                or f"{EXAMS} full-length {EXAM_ITEMS}-question universal practice exams" in t)


print("== Prerequisites")
missing_pre = [p.name for p in (PDF, LISTING, ROOT / "cover_wrap.py") if not p.is_file()]
if not DISCLAIMER:
    missing_pre.append("CONVENTIONS.md section 6 disclaimer line")
if missing_pre:
    print(f"  [{'FAIL' if FINAL else 'PENDING'}] not built yet: {', '.join(missing_pre)}")
    print(f"\nlisting_consistency: RESULT {'FAIL' if FINAL else 'PENDING'} (prerequisites missing)")
    sys.exit(1 if FINAL else 0)
info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, check=True).stdout
PAGES = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))   # the built interior is the truth
sv = consts(ROOT / "strip_verify.py", "EXPECTED_TOTALS")["EXPECTED_TOTALS"]

print("== Name fields")
gb = consts(ROOT / "generate_book.py", "TITLE", "SUBTITLE", "AUTHOR", "PAGE_COUNT")
# The cover is cover_wrap.py (as on CCMA); the badge count (N_ITEMS, EXAM_LEN) is read from
# cover_wrap.py when it defines it, else from cover_concepts.py. The front shows a shortened
# subtitle (SUB_LINES), so it is checked for the same counts rather than for the full KDP string.
cc = consts(ROOT / "cover_wrap.py", "PAGE_COUNT", "INSIDE_L", "INSIDE_R", "ICONS", "CHECKLIST",
            "BACK_HEAD", "BACK_BODY", "WHO", "DISCLAIMER", "SUB_LINES")
_badge_src = ROOT / "cover_wrap.py"
if "N_ITEMS" not in _badge_src.read_text():
    _badge_src = ROOT / "cover_concepts.py"
cc["N_ITEMS"] = consts(_badge_src, "N_ITEMS", "EXAM_LEN")
if not LISTING.is_file():
    sys.exit(f"listing_consistency: FAIL -- {LISTING.name} not written yet")
listing = LISTING.read_text()
m = re.search(r"^\| Subtitle \| `([^`]+)` \|", listing, re.M)
lst_sub = m.group(1) if m else ""
m = re.search(r"^\| Title \| `([^`]+)` \|", listing, re.M)
lst_title = m.group(1) if m else ""
front_sub = " ".join(" ".join(cc["SUB_LINES"]).replace("+ ", "").split()).lower()
# Concept B prints the 800 on the starburst badge (N_ITEMS) and the exam count in the foot band.
check(cc["N_ITEMS"]["N_ITEMS"] == TOTAL and f"{EXAMS} full-length {EXAM_ITEMS}-question" in front_sub,
      "cover front (badge + foot band) states the KDP subtitle's counts", f"badge {cc['N_ITEMS']['N_ITEMS']}; {front_sub}")
check(lst_sub == gb["SUBTITLE"], "KDP-LISTING subtitle == generate_book.SUBTITLE")
check(lst_title == gb["TITLE"], "KDP-LISTING title == generate_book.TITLE", lst_title)
check("$" not in gb["TITLE"] + gb["SUBTITLE"], "no dollar figures in title/subtitle")
m = re.search(r"^\| Author \| `(\w+)` in the first-name box, `(\w+)` in the last-name box \|", listing, re.M)
lst_author = " ".join(m.groups()) if m else ""
check(lst_author == gb["AUTHOR"] == AUTHOR, "KDP-LISTING author == generate_book.AUTHOR", lst_author)
placeholder_pc = PAGE_PLACEHOLDER in (gb["PAGE_COUNT"], cc["PAGE_COUNT"])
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
check(f"{TOTAL} practice questions" in icons and f"{EXAMS} full-length" in icons
      and f"{CHAPTER_TOTAL} chapter questions" in inside and f"{EXAMS} full-length {EXAM_ITEMS}-question exams" in inside,
      f"back cover: {TOTAL} + {CHAPTER_TOTAL} chapter + {EXAMS} full-length x {EXAM_ITEMS}")
check(f"{TOTAL} Practice Questions" in cc["CHECKLIST"], "cover feature checklist count", cc["CHECKLIST"][0])
cover_text = " ".join(cc["SUB_LINES"] + cc["INSIDE_L"] + cc["INSIDE_R"] + cc["WHO"] + cc["CHECKLIST"]
                      + [cc["BACK_BODY"]] + [p + (h or "") for p, h in cc["BACK_HEAD"]]
                      + [" ".join(lbl) for _, lbl in cc["ICONS"]])
cover_hits = [p for p in BANNED + [r"question bank", r"\bseal\b"] if re.search(p, cover_text, re.I)]
check(not cover_hits, "cover copy has no banned claims / question-bank claim", ", ".join(cover_hits) or "none")
check(cc["DISCLAIMER"] == DISCLAIMER, "back-cover disclaimer == CONVENTIONS section 6, verbatim")
check(f"{EXAMS} full-length practice exams" in gb["SUBTITLE"].lower() and "question bank" not in gb["SUBTITLE"].lower(),
      "subtitle makes no question-bank claim")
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
d = " ".join(desc.split())
desc_wo_disclaimer = d.replace(DISCLAIMER, " ")      # the mandated disclaimer itself says "endorsed by"
hits = [p for p in BANNED if re.search(p, desc_wo_disclaimer, re.I)]
check(not hits, "description has no banned terms (outside the mandated disclaimer)", ", ".join(hits) or "none")
check("$" not in desc, "description has no dollar sign (account posture)")
check("follows EPA's published Section 608 Test Topics" in d,
      "description: allowed test-topics claim present")
check(DISCLAIMER in d, "description: CONVENTIONS section 6 disclaimer present verbatim")
check("question bank" not in d.lower() or "reported by the certifying organizations" in d,
      "description: revised question bank only as reported by the certifying organizations")
check(f"{TOTAL} practice questions" in d and TOTAL == sv["stems"],
      f"description: '{TOTAL} practice questions' == strip_verify stems {sv['stems']}")
split = ", ".join(f"{TOP_MIX[k]} {sm.SECTION_NAMES[k]}" for k in TOP_DOMAINS[:-1]) + \
    f" and {TOP_MIX[TOP_DOMAINS[-1]]} {sm.SECTION_NAMES[TOP_DOMAINS[-1]]}"
check(f"{split} questions" in d, f"description: exam split '{split} questions' == EXAM_MIX")
check(f"{EXAMS} full-length Universal practice exams of {EXAM_ITEMS} questions each" in d,
      f"description: '{EXAMS} full-length Universal practice exams of {EXAM_ITEMS} questions each'")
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
# KDP matches on the union of title, subtitle and the 7 boxes, so a content word repeated
# across boxes adds no new match; it only spends characters.
FUNCTION_WORDS = {"and", "for", "the", "of", "to", "in", "a"}
seen_kw = {}
for k, _ in kw:
    for w in set(re.findall(r"[a-z0-9]+", k.lower())) - FUNCTION_WORDS:
        seen_kw.setdefault(w, []).append(k)
dupes = sorted(w for w, ks in seen_kw.items() if len(ks) > 1)
check(not dupes, "no content word repeated across keyword boxes", ", ".join(dupes) or "none")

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
heads = re.findall(r"Universal Practice Exam \d \((\d+) questions", txt)
check(len(heads) == EXAMS and all(int(h) == EXAM_ITEMS for h in heads),
      f"PDF exam headings = {len(heads)} x {sorted(set(heads))}")
flat = " ".join(txt.split())
q, e = says_counts(flat[:600])
check(q and e, f"PDF title page: {TOTAL} + {EXAMS} Full-Length")
check(DISCLAIMER in flat, "PDF prints the CONVENTIONS section 6 disclaimer verbatim")
# The interior names EPA-approved CERTIFYING PROGRAMS (40 CFR 82.161) and prints the
# sourced passing scores, so the PDF check flags only claims about the BOOK.
PDF_CLAIMS = (r"\bEPA[- ]approved\s+(?:study|guide|book|prep|practice|questions?|materials?|course|review)\b",
              r"\b(?:real|actual) (?:EPA )?exam questions\b", r"\bquestions from the EPA (?:test )?bank\b(?! are)",
              r"\bofficial\s+(?:epa\s+)?(?:study|guide|practice|book|prep|answers?|questions?)\b",
              r"\bguarantee", r"pass rate")
flat_wo_disclaimer = flat.replace(DISCLAIMER, " ")
pdf_hits = [p for p in PDF_CLAIMS if re.search(p, flat_wo_disclaimer, re.I)]
check(not pdf_hits, "PDF has no EPA-approved study material / official guide / actual exam questions claims",
      ", ".join(pdf_hits) or "none")

print(f"\nlisting_consistency: RESULT {'PASS' if not fails else 'FAIL'}"
      + (f" ({len(fails)} failed: {'; '.join(fails)})" if fails else "")
      + (f"; {len(pending)} PENDING (build/cover inputs): {'; '.join(pending)}" if pending else ""))
sys.exit(1 if fails else 0)
