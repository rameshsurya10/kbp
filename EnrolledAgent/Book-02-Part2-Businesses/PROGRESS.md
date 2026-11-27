# PROGRESS — EA2-2026 (Enrolled Agent Exam Part 2 Study Guide: Businesses)

## 2026-11-24 — Scaffold + sources + plan (no drafting)

User decisions (2026-11-24): Claire Ashby; 800 items (500 chapter + 3 x 100 exams); paperback $39.99 /
Kindle $12.99; tax year 2026 law; no SME (primary sources + script-checked math); cover = user-generated
image fitted by `edit_cover_wrap.py`; US spelling.

**Pipeline cloned from Book-01-Part1-Individuals and re-keyed** (Book 1 files untouched):
- `generate_book.py`: title "Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses"; subtitle "800 Practice
  Questions, 3 Full-Length 100-Question Practice Exams and Plain-English Review of Tax Year 2026 Business Tax
  Law" (55 + 124 = 179 chars, asserted <= 200); slug EA2-2026; PAGE_COUNT = placeholder 360; 18 planned files;
  exam key labels for the 3 Part 2 domains.
- `qa/domain_mix.py`: 3 domains, real scored 30/37/18, exams 35/44/21 (Q1-35, Q36-79, Q80-100), chapters
  Ch2-5 d1 176, Ch6-11 d2 218, Ch12-13 d3 106 (= 500; 800 total).
- `qa/outline_coverage.py`: 29 Part 2 outline codes (1.1-1.11, 2.1-2.12, 3.1-3.6) from the PSI bulletin pp.34-38.
- Exam tools (`merge_exam`, `fix_exam_sequence` default --fixed 35, `domain_lookup`, `exam_sections`), page-split
  and listing gates repointed to EA2-2026; `listing_consistency.py` stays PENDING until the PDF + KDP-LISTING.md exist.
- `edit_cover_wrap.py`: points at the not-yet-generated `output/Enrolled Agent Exam Part 2 Study Guide.png`
  (exits with a clear message until it exists); PAGE_COUNT placeholder; Part 2 draft copy constants marked
  TODO-COVER; output names EA2-2026-*.
- **Cross-book gates (new):** `qa/run_all.sh` compares every item with Part 1's published items
  (`cross_dupe --also ../Book-01-Part1-Individuals/manuscript-publish`) and chapters/exams with Part 1's printed
  text (`source_overlap --ref`, files 02-16; front/back matter and Ch1 legitimately share the verbatim disclaimer).
- Docs adapted: CONVENTIONS.md (allocation table, NO SIBLING REUSE rule), ITEM-FORMAT.md (d1-d3, 29 codes, new
  Part 2 worked example: partner outside basis, reserved name "Odalys Brennecke"), WRITER-BRIEF.md, sme/_TEMPLATE.md
  (no-SME rule).
- 18 manuscript stubs (heading + drafting-notes comment); back matter stub carries the DOMAIN-LOOKUP, SOURCES and
  FIGURE-CREDITS marker blocks. figures/: empty `design-widths.json` and `SOURCES.md` registries (F1-F6 planned).

**Sources:** `tools/fetch_refcache.py` re-written for business tax; `tools/refcache/` = 152 rows: 150 cached
(IRC business sections via LII incl. §§6041, 6041A, 6050W; P.L. 119-21; 26 CFR 301.7701-3; Rev. Proc. 2025-32;
Notices 2026-10 and 2025-67; IRS OBBB business page; 19 publications; 10 instruction sets), 2 GAP rows recorded,
not worked around: `ssa_cbb` HTTP 403, `i1099gi` HTTP 404. Six one-paragraph Code sections (§§671, 701, 722, 723,
741, 754) first failed the "(a)" content check; the check was corrected to their subject words (not a block).
`tools/refcache/KEY-FACTS-2026-BUSINESS.md`: every value read in the cached text (section 179 $2,560,000 /
$4,090,000 / SUV $32,000; QBI thresholds; §448(c) $32,000,000; §461(l) $256,000/$512,000; mileage 72.5 cents;
wage base $184,500 from Pub 15 (2026); 1099 $2,000; 1099-K $20,000 and 200; plan limits; trust brackets;
penalties) with a GAP section.

**EXAM-FACTS.md** for Part 2: shared sections 2-5, 10, 11 carried over; new Gate 0 (Part 2), section 6 Part 2
outline with bulletin pages, sections 7-9 and 12.
**PLAN.md**: sections 1-8 incl. the chapter plan, figures, build sequence and the cover brief (section 8).

**Gate results (scaffold, 0 items):**
- `python3 -m pytest qa/tests`: **319 passed, 3 skipped** (the figure-credit tests skip until a figure is placed;
  31 copied tests that hard-coded Part 1 values were re-keyed to Part 2).
- `bash qa/run_all.sh`: **ALL GATES PASS (6 PENDING: scaffold, 0 items)**: intra_overlap, both cross_dupe runs,
  answer_check, distractor_check, calc_check are PENDING until the first item; exams PENDING; listing PENDING.
- `strip_verify.py`: FAILS as expected at the scaffold (expects 800/800/0, has 0); the stub copies it wrote to
  manuscript-publish/ were removed.
- `tools/domain_lookup.py --check`: placeholder blocks (expected until the exams exist). `tools/build_sources.py
  --check`: up to date (0 entries).
- Worked example (ITEM-FORMAT §3): measure, answer_check, distractor_check, outline_coverage, domain_mix PASS;
  calc_check reports 0 calculations (it parses only x and /; the example has only + steps).

**Next (needs user approval of this scaffold):** seed `sme/00-high-risk.md`; Ch2-Ch13 writers (WRITER-BRIEF.md).

## 2026-11-24 — User approvals; chapter drafting started
- User approved: PLAN allocation (exams 35/44/21; 12 chapters as in PLAN §2), publish as soon as built (same edition note as Part 1), add a one-sentence Part 1/2/3 series note in front matter + description, start the chapter writers now (no SME; primary sources + script-checked math).
- Drafting lanes (parallel): A = Ch2-5 (d1), B = Ch6-8 (d2), C = Ch9-11 (d2), D = Ch12-13 (d3). Ch1, front/back matter, series note and the 3 exams follow after the chapters pass their gates.

## 2026-11-24 — Cover image received and fitted
- User's image `cover/Enrolled Agent Exam Part 2 Study Guide.png` (1536x1024, teal/navy, business photo). Its text sat too close to the edges, so `edit_cover_wrap.py` now scales every panel to 0.88 of full height (scale 2.90), fills the gap by edge replication, centres the front artwork on the front trim and frames the photo rows with feathered navy (no streaks, no mirrored text).
- Checked: no white text in any 0.375 in no-text band (back, front, top, bottom); spine text 0.30 in from each fold, 0.97/1.81 in from trimmed ends; barcode corner clear; back + spine OCR == copy constants (TODO-COVER markers removed).
- PAGE_COUNT is still the 360 placeholder: rerun `python3 edit_cover_wrap.py` after the final build sets the real page count.

## 2026-11-24 — Lanes A (Ch2-5) and D (Ch12-13) done
- Ch2-5: 176 items, d1 complete; Ch12-13: 106 items, d3 complete. All per-file gates pass (controller re-ran domain_mix, answer_check, calc_check).
- Controller ruling: qa/source_domain_check.py now allows the IRC 707(c) term "guaranteed payment(s)" (regex negative lookahead); any other "guarantee" still fails (tested). Ch3 now 0 findings.
- Controller ruling: the CONVENTIONS 4a law-name phrase may be printed in reworded variants (the verbatim phrase trips source_overlap --ref vs Part 1).
- To do at merge: merge tools/refcache/_pending/*.json into index.json; run tools/merge_sme.py; reword the Ch12 Form 1041 due-date item whose options match a Part 1 item; draw figures F1-F3, F5, F6.

## 2026-11-24 — Lane C (Ch9-11) done
- Ch9 30, Ch10 34, Ch11 28 items; all per-file + whole-book gates pass (lane report). Ch11 penalty items rewritten after cross_dupe hit vs Ch3 Q42.
- Rulings: the reordered P.L. 119-21 first-use name in Ch11 is accepted; Ch10 may restore "guaranteed payment" now that the gate allows the 707(c) term (optional polish).
- Tool bug to fix before the exam lanes: qa/answer_check.py raises ValueError when a keyed option contains a comma not attached to a number (e.g. "Yes, ...") and its rationale has arithmetic.
- Re-check Ch11 deposit items (2.11) against Ch7 (2.4) with cross_dupe after Ch7 is final.

## 2026-11-24 — All 500 chapter items done; exams + finishing started
- Lane B (Ch6-8) done: 38/46/42 items, all gates pass; F4 (cost-recovery order) to draw. domain_mix: d1 176/176, d2 218/218, d3 106/106.
- Controller fix: qa/answer_check.py number patterns now require a leading digit (a bare comma in "Yes, ..." crashed val()); tested; 500 chapter items 0 mismatches; pytest 319 pass.
- Started in parallel: (1) exam agent: exam-briefs, 9 lanes, merge, sequence, blind solves for exams 1-3; (2) finishing agent: refcache _pending merge, merge_sme, Ch12 1041 item reword, Ch10 "guaranteed payment", Ch1, front matter (with series note) + back matter, figures F1-F6, run_all.

## 2026-11-24 — Finishing agent done (Ch1, front/back matter, figures, merges)
- refcache: 33 pending rows merged as R153-R185 (the three 263 regs kept distinct); controller re-read the 33 new source titles (IRC/CFR headings) — correct. merge_sme run; sme/00-high-risk.md seeded (65 rows, all Y); SME-PUNCHLIST 1,693 rows, 0 open.
- Ch12 Q22 (1041 due date) re-angled to a Sep 30 fiscal year; Ch10 restored "guaranteed payment(s)"; qa/listing_consistency PDF_CLAIMS got the same 707(c) carve-out; qa/giveaway_check now matches "Key 2026 (Business) Numbers".
- Ch1, 00-front-matter (with series note: Part 1 available, Part 3 planned, no date), 99-back-matter (worksheets, Key 2026 Business Numbers, 41 abbreviations, 48 glossary terms, 176 sources, credits). Figures F1-F6 drawn (figures/build_svgs.py) and placed.
- run_all: ALL GATES PASS (exams PENDING); pytest 322 passed.
- Controller rulings: STATUTORY rows stay on the Key Numbers page (Part 1 precedent); copyright year 2027 as Part 1; Ch12 Q30 bare year options left as is (not gated). De minimis amounts stay GAP until someone re-reads cfr26_1_263_a_1.
- After exams: tools/domain_lookup.py --write, giveaway_check, then build.

## 2026-11-24 — Exams done; BOOK BUILT (338 pp)
- Exam agent: 3 x 100 (35/44/21), all gates pass; blind solves 100/99/99 → fixed (E2 Q80, E3 Q100 re-keyed with new scenarios, E1 Q46, E2 Q62/Q28 tightened); second blind solve 5/5. drafts/ are now stale (manuscript/ authoritative; do NOT re-run merge_exam.py).
- Controller ruling + fix: Ch13 not-for-profit rental text and Q53 aligned with Ch2 (expenses = miscellaneous itemized deductions, not deductible in 2026; P.L. 119-21 §70110 re-read in cache); sme/13 ledger updated + renumbered (137 rows = 137 tags).
- Controller tool fixes: qa/source_overlap.py ignores letter-free runs (worksheet item-number lists matched a numbered list in the refcache); Ch5 termination paragraphs "**1. ...**" → markdown list (strip_verify counted them as flashcards).
- tools/domain_lookup.py --write; run_all ALL GATES PASS; pytest 322 pass; strip_verify PASSED; TOC 22 headings; output/EA2-2026-KDP.pdf **338 pp**, EA2-2026-Kindle.docx (173 TOC entries via fix_docx_toc). PDF check: 800 stems, 800 keys, 0 VERIFY/FACT-CHECK/drafting text, 0 UK spellings, disclaimer present, each exam's 100 keys print after the exam (0 in the exam body).
- PAGE_COUNT = 338 in generate_book.py + edit_cover_wrap.py; cover refit: spine 0.7612 in (228 px), wrap 18.0112 x 11.25 in; no text in any no-text band; spine text 0.27 in from folds, 0.97/1.81 in from ends.
- NEXT: KDP-LISTING.md + listing_consistency --final, then user OK → KDP upload (both formats).

## 2026-11-24 — Listing written; READY TO UPLOAD (awaiting user OK)
- KDP-LISTING.md: description 3,847 chars (series note included), 7 keywords, categories, pricing ($39.99 → royalty ≈ $17.25 at print $6.75; Kindle $12.99 Select), content settings, AI questionnaire.
- "guarantee" cleanup: description says "payments to partners"; Exam 3 Q13 stem reworded ("made no loans ... bears no risk of loss"), gates pass.
- Rebuilt: strip_verify PASSED, 338 pp, DOCX 173 TOC entries. listing_consistency --final PASS (65 ok); run_all ALL GATES PASS; pytest 322 pass.

## 2026-11-24 — PUBLISHED to KDP, both formats In review
- Paperback `8R8JJ32D46K`, ISBN 9798145564365, $39.99 (print $6.75, royalty $17.25, ED ON $9.25), glossy 8.5x11 B&W; previewer no errors (markup-removed advisory pp. 331-337 only).
- Kindle `A1FZOX0QFVNSXE` linked from the Part 2 row; DOCX converted OK (stamp 12:11 PM GMT); $12.99 70% KDP Select, delivery $0.23, royalty $8.93.
- Categories, AI answers and IDs recorded in KDP-LISTING.md "KDP state". Next: confirm Live (~72 h), then A+ content and series linking with Part 1.

## 2026-11-26 — Internal-jargon fix (post-submission)
- The printed PDF contained the internal word "cached" (Part 1: 4 prose sentences; Part 2: 1 prose sentence + 17 Sources-list titles "edition year read from the cached text"). Reworded the prose ("beyond the scope of this chapter/book", "as it reads for this edition", "published regulation text", "separate IRS guidance not covered in this book"); tools/build_sources.py now strips fetch-time notes (ported from EA3-2026, pattern widened for "edition year").
- Ported qa/internal_jargon.py and wired it into run_all.sh. run_all ALL GATES PASS; pytest 322 pass.
- Rebuilt: strip_verify PASSED; PDF 0 "cached", 800 stems / 800 keys / 0 VERIFY; page count UNCHANGED, so the cover wrap still fits. DOCX TOC rebuilt.
- KDP: user approved re-upload (Part 1 now — it is live; Part 2 once it is live, to avoid restarting its review). Interior PDF + Kindle DOCX only; cover, metadata and price unchanged.

## 2026-11-26 — Interior re-upload done (KDP)
- Paperback PDF + Kindle DOCX replaced on KDP (covers, metadata, price, Select, AI answers unchanged); previewer same page count, no issues; both formats published. Bookshelf: both "Live — Updates in review". Details in KDP-LISTING.md "Interior re-upload 2026-11-26".
