#!/usr/bin/env python3
"""listing_consistency.py -- EA3-2026 pre-upload gate (cloned 2026-11-25 from EA2-2026, itself from EA1-2026, cloned 2026-11-17 from
EPA608 Book 1's final version, itself from CRCST, CCMA, SIE and the Phlebotomy
gate). The cover checks run once the cover script (edit_cover_wrap.py) and
KDP-LISTING.md exist; before that every check that needs them is PENDING (see
"Prerequisites").

Proves that every place the book states its counts agrees with the built book:
the cover front and back copy (edit_cover_wrap.py), the interior/KDP subtitle
(generate_book.py), the KDP-LISTING.md subtitle field and description, the
item stems in manuscript-publish/, and the stems printed in
output/EA3-2026-KDP.pdf.

Also enforces the listing rules (EXAM-FACTS.md section 10, CONVENTIONS section
6; 31 U.S.C. 333): the title leads with "Enrolled Agent (EA) Exam" (never
"IRS"), title + subtitle <= 200 chars, description <= 4000 chars, no angle
brackets, no banned claims ("official", "IRS-approved", "authorized",
"actual/real/recalled exam questions", "endorsed" outside the mandated
disclaimer, "guarantee", "pass rate", "#1", "best", any passing percentage or
the obsolete 40-130/105 scale, seal/emblem language), no dollar figures in the
title, subtitle or description (account posture), the mandated disclaimer (read
verbatim from CONVENTIONS.md section 6) present, the description's counts equal
the allocation (800 = 500 + 3 x 100, split 31/29/24/16 by domain) AND
strip_verify.py's EXPECTED_TOTALS, and the KDP-LISTING keywords repeat no
title/subtitle word. "IRS" and "Special Enrollment Examination (SEE)" are
allowed in the subtitle/description descriptively. The INTERIOR may print the
sourced 200-800 scale with 500 to pass (PSI bulletin p.43); the PDF check bans
only claims about the book.

Prerequisites: the built PDF, KDP-LISTING.md and edit_cover_wrap.py do not exist
during drafting. While any is missing the gate prints which and exits 0 as
PENDING; with --final a missing prerequisite FAILS. The cover badge count is
read from edit_cover_wrap.py (N_ITEMS, EXAM_LEN).

The page count is read from pdfinfo (no hard-coded placeholder). Checks that
depend on build/cover outputs report PENDING, not FAIL, while their inputs are
still placeholders: PAGE_COUNT in generate_book/edit_cover_wrap (360 placeholder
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
PDF = ROOT / "output" / "EA3-2026-KDP.pdf"
LISTING = ROOT / "KDP-LISTING.md"

TOTAL = sm.BOOK_TOTAL                      # 800 = 500 chapter items + 3 x 100 exam items
CHAPTER_TOTAL = sm.CHAPTER_TOTAL           # 500
EXAMS, EXAM_ITEMS = len(sm.EXAM_TARGET), sum(sm.EXAM_MIX.values())   # 3, 100
FINAL = "--final" in sys.argv[1:]
COVER_SCRIPT = ROOT / "edit_cover_wrap.py"
COVER_FILES = (ROOT / "output" / "EA3-2026-Cover-Wrap-final.pdf", ROOT / "output" / "EA3-2026-Cover-eBook-final.jpg")
AUTHOR = "Claire Ashby"
TITLE_LEAD = "Enrolled Agent (EA) Exam"         # EXAM-FACTS section 10: never lead with "IRS"
TITLE_SUBTITLE_MAX = 200
PAGE_PLACEHOLDER = 360                     # generate_book.PAGE_COUNT_PLACEHOLDER
DESC_LIMIT = 4000
CHAPTER_FILES = sm.CHAPTER_TARGET          # {"02": 44, ..., "13": 65}
EXAM_FILES = tuple(sm.EXAM_TARGET)         # ("14", "15", "16")
# EXAM-FACTS section 10: claims and any passing percentage or score (LISTING only -- the
# interior prints the sourced 200-800 scale and 500 passing score). A percentage within 40
# characters of "pass..." in the same sentence.
PASS_PCT = [r"\b\d{1,3}\s*(?:%|percent)[^.]{0,40}\bpass", r"\bpass\w*\b[^.]{0,40}\b\d{1,3}\s*(?:%|percent)"]
BANNED = [r"\bofficial\b", r"(?:IRS|treasury)[- ]approved", r"\bauthorized\b", r"\bendorsed\b",
          r"\b(?:real|actual|recalled) (?:SEE |EA )?exam questions\b", r"\bguarantee", r"pass rate",
          r"pass on your first try", r"#1", r"\bbest\b", r"\bultimate\b", r"\bproven\b",
          r"\bapproved\b", r"\baligned\b", r"\bbestsell", r"\btop-rated\b",
          r"\bseal\b", r"\bemblem\b", r"\bprometric\b", r"\b40\s*(?:-|\u2013|to)\s*130\b", r"\b105\b",
          r"\bpassing score\b", r"\b500\s+to\s+pass\b"] + PASS_PCT
DISCLAIMER = disclaimer_text()
TITLE_WORDS_EXTRA = ("exams",)             # plural of a title word, also barred from keywords
# The four Part 3 domains (d1-d4, domain_mix.SECTION_NAMES).
TOP_DOMAINS = sm.DOMAINS
TOP_MIX = dict(sm.EXAM_MIX)                                                    # 31/29/24/16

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
missing_pre = [p.name for p in (PDF, LISTING, COVER_SCRIPT) if not p.is_file()]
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
# The cover is the user's approved image fitted to KDP geometry by edit_cover_wrap.py; its printed
# copy is transcribed there as literals (back + spine verified by OCR 2026-11-18).
cc = consts(COVER_SCRIPT, "PAGE_COUNT", "N_ITEMS", "EXAM_LEN", "FRONT_LINES", "SPINE_TEXT",
            "BACK_HEAD", "BACK_BODY", "INSIDE", "WHO", "DISCLAIMER")
if not LISTING.is_file():
    sys.exit(f"listing_consistency: FAIL -- {LISTING.name} not written yet")
listing = LISTING.read_text()
m = re.search(r"^\| Subtitle \| `([^`]+)` \|", listing, re.M)
lst_sub = m.group(1) if m else ""
m = re.search(r"^\| Title \| `([^`]+)` \|", listing, re.M)
lst_title = m.group(1) if m else ""
front = " ".join(cc["FRONT_LINES"]).lower()
check(cc["N_ITEMS"] == TOTAL and f"{TOTAL} practice questions" in front and f"{EXAMS} full-length practice exams" in front,
      "cover front (badge + feature lines) states the KDP subtitle's counts", front)
check(lst_sub == gb["SUBTITLE"], "KDP-LISTING subtitle == generate_book.SUBTITLE")
check(lst_title == gb["TITLE"], "KDP-LISTING title == generate_book.TITLE", lst_title)
check("$" not in gb["TITLE"] + gb["SUBTITLE"], "no dollar figures in title/subtitle")
check(gb["TITLE"].startswith(TITLE_LEAD), f"title leads with '{TITLE_LEAD}' (never 'IRS')", gb["TITLE"])
check(len(gb["TITLE"]) + len(gb["SUBTITLE"]) <= TITLE_SUBTITLE_MAX, f"title + subtitle <= {TITLE_SUBTITLE_MAX} chars",
      str(len(gb["TITLE"]) + len(gb["SUBTITLE"])))
m = re.search(r"^\| Author \| `(\w+)` in the first-name box, `(\w+)` in the last-name box \|", listing, re.M)
lst_author = " ".join(m.groups()) if m else ""
check(lst_author == gb["AUTHOR"] == AUTHOR, "KDP-LISTING author == generate_book.AUTHOR", lst_author)
placeholder_pc = PAGE_PLACEHOLDER in (gb["PAGE_COUNT"], cc["PAGE_COUNT"])
check_or_pending(placeholder_pc, gb["PAGE_COUNT"] == cc["PAGE_COUNT"] == PAGES,
                 f"PAGE_COUNT generate_book == edit_cover_wrap == pdfinfo {PAGES}",
                 f"generate_book {gb['PAGE_COUNT']}, edit_cover_wrap {cc['PAGE_COUNT']}")

print(f"== {TOTAL} and '{EXAMS} full-length' on every surface")
q, e = says_counts(gb["SUBTITLE"])
check(q and e, f"subtitle: '{TOTAL} Practice Questions' + '{EXAMS} Full-Length Practice Exams'")
check(cc["N_ITEMS"] == TOTAL and cc["EXAM_LEN"] == EXAM_ITEMS, "cover badge count (edit_cover_wrap.N_ITEMS)",
      f"{cc['N_ITEMS']}/{cc['EXAM_LEN']}")
inside = " ".join(cc["INSIDE"]).lower()
check(f"{TOTAL} practice questions" in inside and f"{CHAPTER_TOTAL} chapter questions" in inside
      and f"{EXAMS} full-length {EXAM_ITEMS}-question practice exams" in inside,
      f"back cover: {TOTAL} + {CHAPTER_TOTAL} chapter + {EXAMS} full-length x {EXAM_ITEMS}")
cover_text = " ".join(cc["FRONT_LINES"] + cc["BACK_HEAD"] + cc["INSIDE"] + [cc["BACK_BODY"], cc["WHO"], cc["SPINE_TEXT"]])
cover_hits = [p for p in BANNED + [r"question bank", r"\bseal\b"] if re.search(p, cover_text, re.I)]
check(not cover_hits, "cover copy has no banned claims / question-bank claim", ", ".join(cover_hits) or "none")
check(cc["DISCLAIMER"].replace("\u201c", '"').replace("\u201d", '"') == DISCLAIMER, "back-cover disclaimer == CONVENTIONS section 6, verbatim")
check(not any(re.search(p, gb["SUBTITLE"], re.I) for p in BANNED), "subtitle has no banned claims")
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
check("follows the Part 3 content outline in the PSI Candidate Information Bulletin" in d,
      "description: allowed outline claim present")
check(DISCLAIMER in d, "description: CONVENTIONS section 6 disclaimer present verbatim")
check("tax year 2026" in d.lower(), "description: names the tax year (TY2026 edition)")
check(f"{TOTAL} practice questions" in d and TOTAL == sv["stems"],
      f"description: '{TOTAL} practice questions' == strip_verify stems {sv['stems']}")
split = ", ".join(f"{TOP_MIX[k]} {sm.SECTION_NAMES[k]}" for k in TOP_DOMAINS[:-1]) + \
    f" and {TOP_MIX[TOP_DOMAINS[-1]]} {sm.SECTION_NAMES[TOP_DOMAINS[-1]]}"
check(f"{split} questions" in d, f"description: exam split '{split} questions' == EXAM_MIX")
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
heads = re.findall(r"Practice Exam \d \((\d+) questions", txt)
check(len(heads) == EXAMS and all(int(h) == EXAM_ITEMS for h in heads),
      f"PDF exam headings = {len(heads)} x {sorted(set(heads))}")
flat = " ".join(txt.split()).replace("\u201c", '"').replace("\u201d", '"')   # typeset curly quotes == straight
q, e = says_counts(flat[:600])
check(q and e, f"PDF title page: {TOTAL} + {EXAMS} Full-Length")
check(DISCLAIMER in flat, "PDF prints the CONVENTIONS section 6 disclaimer verbatim")
# The interior prints the sourced 200-800 scale and the IRS's own names ("IRS-approved CE
# providers" is a real Circular 230 term), so the PDF check flags only claims about the BOOK.
PDF_CLAIMS = (r"\b(?:IRS|treasury)[- ]approved\s+(?:study|guide|book|prep|practice|questions?|materials?|course|review)\b",
              r"\b(?:real|actual|recalled) (?:SEE |EA )?exam questions\b",
              r"\bofficial\s+(?:IRS\s+|SEE\s+|EA\s+)?(?:study|guide|practice|book|prep|answers?|questions?)\b",
              # "guaranteed payment(s)" is the IRC 707(c) term taught in Ch3/Ch10 (same carve-out as
              # source_domain_check); any other "guarantee" in the PDF still fails.
              r"\bguarantee(?!d\s+payments?\b)", r"pass rate", r"\b40\s*(?:-|\u2013|to)\s*130\b", r"\bpassing score (?:of|is) 105\b")
flat_wo_disclaimer = flat.replace(DISCLAIMER, " ")
pdf_hits = [p for p in PDF_CLAIMS if re.search(p, flat_wo_disclaimer, re.I)]
check(not pdf_hits, "PDF has no IRS-approved study material / official guide / actual exam questions / old-scale claims",
      ", ".join(pdf_hits) or "none")

print(f"\nlisting_consistency: RESULT {'PASS' if not fails else 'FAIL'}"
      + (f" ({len(fails)} failed: {'; '.join(fails)})" if fails else "")
      + (f"; {len(pending)} PENDING (build/cover inputs): {'; '.join(pending)}" if pending else ""))
sys.exit(1 if fails else 0)
