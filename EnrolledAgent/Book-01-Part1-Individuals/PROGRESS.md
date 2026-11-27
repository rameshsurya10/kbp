# EA1-2026 (Enrolled Agent Exam Part 1) — build progress (tracked; no gitignored ledger)

## 2026-11-17 — Gate 0 + scaffold + sources

- **Gate 0: PASS with conditions** (EXAM-FACTS.md, written before this
  scaffold; it is the authority). PSI Services LLC runs the SEE since March 1
  2026; Part 1 = 100 Q (85 scored + 15 unscored), 3.5 h; scaled 200-800, 500
  passes (the old Prometric 40-130 / 105 scale is never printed); $317 per
  part. **Publish gate:** the 2027-28 window, tax-year sentence and outline
  are not published; the book teaches **tax year 2026** law.
- **Pipeline cloned from EPA608/Book-01-EPA-608-Universal** (not modified
  there) and re-keyed to EA Part 1:
  - `generate_book.py`: TITLE "Enrolled Agent (EA) Exam Part 1 Study Guide:
    Individuals" (asserted to lead with "Enrolled Agent (EA) Exam"), SUBTITLE
    "800 Practice Questions, 3 Full-Length 100-Question Practice Exams and
    Plain-English Review of Tax Year 2026 Individual Tax Law" (title +
    subtitle = 182 chars, asserted <= 200), AUTHOR Claire Ashby
    (AUTHOR_FIRST/LAST), SLUG EA1-2026, PAGE_COUNT = placeholder 360, ceiling
    450, LIST_PRICE 39.99 (proposal), teaching files 02-13, exam files
    14/15/16, EXAM_SECTION_LABELS = the six domain names, PLANNED_FILES = PLAN §4.
  - `qa/domain_mix.py`: d1-d6, REAL_SCORED 14/17/17/15/11/11, EXAM_MIX
    16/20/20/18/13/13, SECTION_RANGE Q1-16 / 17-36 / 37-56 / 57-74 / 75-87 /
    88-100, EXAM_FILES 14/15/16, PART_MIX = one lane per domain
    (`-d1` ... `-d6`), chapter targets 44/38/36/38/26/40/16/44/44/44/65/65 =
    500 (82/100/100/88/65/65 by domain), BOOK_TOTAL 800.
  - `qa/outline_coverage.py`: 46 codes 1.1-6.4 (OUTLINE_TOPICS); new test maps
    every code to a PSI outline line in its domain in the cached bulletin
    (3.4 Schedule 1-A = the one book-added code).
  - `qa/exam_sections.py`: "Practice Exam N", 100 questions, no minutes in the
    heading, six h3 dividers built from domain_mix (single source).
  - `tools/merge_exam.py`: six lanes; **keeps every "### Answer key" heading**
    (the EPA608 2026-11-12 fix) — new unit test
    `test_exam_tools.py::test_merge_keeps_every_answer_key_heading`; the
    live-manuscript regression test `test_real_exams_keep_every_answer_key_heading`
    kept (skips zero-item stubs).
  - `tools/fix_exam_sequence.py`: defaults n 100, **fixed 16** (d1 lane),
    letters 24-26; dollar/percent/age options frozen (test extended).
  - `qa/source_domain_check.py`: tax blogs, paid tax services, EA prep
    vendors (HOCK, PassKey, Gleim, Fast Forward Academy, Surgent, Lambers,
    Becker, NATP), claims ("official", "IRS-/Treasury-approved",
    "authorized", "endorsed by the IRS", "actual/real/recalled exam
    questions", "guarantee", IRS seal/emblem/logo/eagle) and the obsolete
    scale (40-130, "passing score of 105"); "IRS", "Enrolled Agent", "SEE"
    allowed as identifiers (tested).
  - `qa/listing_consistency.py`: EA1-2026 paths, Claire Ashby, placeholder 360,
    title-lead and 200-char checks, EA BANNED/PDF_CLAIMS, allowed claim
    "follows the Part 1 content outline in the PSI Candidate Information
    Bulletin", "tax year 2026" required in the description.
  - `qa/giveaway_check.py` (02-13 / 14-16, "Key 2026 Numbers" quick
    reference), `tools/build_sources.py` (IRC / public law / regulations /
    Rev. Procs-notices / IRS pubs / forms-instructions / irs.gov / other
    agencies / PSI groups), `tools/domain_lookup.py` (14/15/16, domain names
    from domain_mix), `tools/banned_targets.py` (02-13; 14-16),
    `strip_verify.py` EXPECTED_TOTALS 800/800/0, `tools/merge_sme.py` (EA/CPA
    SME wording), `qa/page_split_check.py` (EA1-2026-KDP.pdf), run_all.sh.
  - `figures/build_svgs.py`: Fig helpers kept, EPA figures removed, six PLANNED
    stubs F1-F6 print PENDING; `figures/design-widths.json` rows at 6.5 in;
    `figures/SOURCES.md` table empty.
  - Tests: every EPA fixture re-keyed (domains, codes, file numbers, names);
    `test_figure_credits.py` live tests skipped again (no figures/back matter);
    `test_cover_wrap.py` importorskips until the cover scripts exist.
  - Docs: PLAN.md (12 teaching chapters, per-code item guide, figures, build
    sequence, open decisions), CONVENTIONS.md (TAX-YEAR rule §4a,
    calculations §4c, disclaimer copied verbatim from EXAM-FACTS §10 —
    extraction test: byte-identical), ITEM-FORMAT.md (three real formats,
    `$`-free arithmetic rule, worked **d3 / 3.6 CTC phase-out** example run
    through measure / answer_check / calc_check / distractor_check /
    outline_coverage / domain_mix / source_overlap / shared_runs: all PASS,
    0 shared runs), WRITER-BRIEF.md, exam-briefs/EXAM-BRIEF.md + lanes.md (18
    lanes, code and format quotas, name pools; anchor split PENDING),
    sme/README.md + _TEMPLATE.md, SME-PUNCHLIST.md (generated, 0 rows).
- **Not copied** (by design): EPA608 manuscript, manuscript-publish/, output/,
  drafts/, cover/, cover_*.py, KDP-LISTING.md, EPA refcache, research/.
- **manuscript/**: 18 stubs (heading + drafting-notes, 0 items) in PLAN §4
  order; back matter carries the DOMAIN-LOOKUP 14/15/16, SOURCES and
  FIGURE-CREDITS markers (blocks generated, empty).
- **Sources:** `tools/fetch_refcache.py` rewritten for EA (honest UA, no
  retries around blocks; 503 and redirect loops recorded as gaps). **119 rows:
  118 cached, 1 gap** (R095 SSA wage-base page, HTTP 403 — covered by Pub 505
  2026). uscode.house.gov returned 404 for section views ("temporary
  format"), so the 80 IRC sections come from Cornell LII (already amended by
  P.L. 119-21). Prior-year pubs and 2026 drafts are labeled in titles and
  GAPS.md. `KEY-FACTS-2026.md` written (10 sections, each value with file,
  paragraph, row id, FINAL / DRAFT-FORM / GAP).
- **Resolved EXAM-FACTS §12 items from statute text:** SALT 2026 phase-down
  threshold **$505,000** ($252,500 MFS), 30 %, floor $10,000 (§164(b)(7));
  personal exemption $0 permanent (§151(d)(5)(A)); $750,000 mortgage limit
  permanent (§163(h)(3)(F)); §68 "2/37" mechanics; care-credit 50 % schedule
  (§21; the 2026 Form 2441 table is still draft); HOH/MFS brackets; mileage
  72.5 / 20.5 / 14 cents (Notice 2026-10). New sections verified: tips §224,
  overtime §225, car-loan interest §163(h)(4), senior §151(d)(5)(C).
- **Toolchain proof:** `python3 -m pytest -q qa/tests` → **316 passed, 4
  skipped** (3 figure-credit live tests, 1 cover module). `bash qa/run_all.sh`
  → **ALL GATES PASS (5 PENDING: scaffold, 0 items)** plus the exam-stub and
  listing PENDINGs; no traceback. `generate_book.py --clean` runs on the stubs.
  ruff: no new pyflakes errors vs the EPA608 source (style findings carried
  over unchanged).
- **Next:** user decisions (PLAN §7: price, SME reviewer, disclaimer
  "[edition year]" wording, Schedule 1-A placement) → seed
  `sme/00-high-risk.md` from KEY-FACTS-2026 → Ch2-13 writers in parallel
  (WRITER-BRIEF.md) → figures F1-F6 → Ch1/front/back → anchor lanes + 18 exam
  lanes → Jan-Feb 2027 forms refresh → publish gate.

2026-11-17 (controller decisions, PLAN §7): disclaimer "[edition year]" → "(tax year 2026)" in EXAM-FACTS + CONVENTIONS; Schedule 1-A deductions stay under d3 code 3.4; practice exams print per-domain percentages only, no target/scaled score; subtitle says Tax Year 2026 only until the 2027-28 window is published. Price + EA/CPA reviewer decided at listing time.

## 2026-11-17 — Final checks + INTERIOR BUILT

- **Overlap scan** (keyed-option content-word Jaccard + stem Jaccard + "Correct:" rationale Jaccard; E1-E2, E1-E3, E2-E3, each exam vs Ch2-13, and within each exam; 29 candidate pairs above threshold, each read by hand). No exam-vs-exam duplicate. 7 exam items replaced in the lane drafts (same lane, anchor, outline code and format; "### Answer key" kept directly above every key line), then all three exams re-merged (`tools/merge_exam.py --exam N`) and re-sequenced (`fix_exam_sequence.py --apply`: E1 18 swaps, E2 15, E3 10; all three measure PASS, letters 24-26, max run 2, 0 repeated windows):
  - E1 Q67 (differential wage payments = Ch11 Q17) → military basic pay is employee wages, not self-employment income (4.5, ch11-military).
  - E1 Q68 (half-SE deduction leaves out Additional Medicare Tax = Ch11 Q8) → half-SE-tax deduction above the wage base, $240,000 profit (4.5, ch11-se-tax-basics).
  - E2 Q42 (60 percent cash limit, number swap of Ch7 Q33) → 30 percent limit on long-term capital gain property and its 5-year carryforward, §170(b)(1)(C) (3.3, ch07-charity).
  - E2 Q51 ($665 per failure = Ch9 Q23) → five returns, four covered by Form 8867 (EITC x2, AOTC, HOH) and one dependent-care-only return not covered, 4 x 665 (3.7, ch09-eitc-due-diligence).
  - E2 Q66 (wages + Schedule C SE tax, number swap of Ch11 Q7) → wages already above the $184,500 base, so only the 2.9 percent part applies (4.5, ch11-se-tax-wages).
  - E3 Q79 (surviving-spouse 2-year window = Ch6 Q21 / Ch12 Q12) → sale after the window closes, $250,000 limit (5.2, ch12-home-sale-planning).
  - E3 Q86 (installment due dates = Ch12 Q58) → cumulative required installments due by September 15, 3 x 4,500 (5.6, ch12-estimated-tax).
  Kept on purpose (other branch, boundary or extra computation step): E1 Q4 / Ch2 Q16 (NRA due date with vs without withheld wages), E2 Q2 / Ch2 Q3 (blindness on date of death vs year end; lane-mandated key), E2 Q40 / Ch7 Q19 (MFS SALT floor), E2 Q47 / Ch8 Q14 (SSTB vs non-SSTB), E3 Q23 / Ch4 Q25 (housing cap binds), E1 Q60 / Ch10 Q14, E1 Q63 / Ch10 Q26, E1 Q86 / Ch12 Q61, E2 Q73 / Ch11 Q33, E3 Q73 / Ch11 Q43, E2 Q65 / Ch10 Q44 (gift vs sale of IRD right), E3 Q5 / Ch13 Q26, E3 Q19 / Ch4 Q11. Lane gates on every edited draft: measure, answer_check, distractor_check, calc_check, absolutes, outlier_tell, punct/padding, source_domain, source_overlap, domain_mix --part; cross_dupe 0, giveaway 0.
- **Pre-2026 figures removed from approved chapters** (the 2026-11-17 WRITER-BRIEF rule; the PDF grep found them): Ch11 Q6, Q19, Q21 (2025 wage base $176,100 distractors) and Ch13 Q3, Q10, Q11, Q19, Q43, Q46 (2025 basic exclusion $13,990,000 distractors) rebuilt from 2026 figures, keys unchanged, options still ascending; Ch13 worked example re-ordered (charity before marital deduction) so it no longer prints the string 15,750; Ch5 "fee-basis government officials" reworded to "state and local government employees paid on a fee basis".
- **Back matter**: scoring-worksheet intro (fill-in steps, per-domain percentages only, no target or scaled score, reread table) + `domain_lookup.py --write` (14/15/16); `build_sources.py` 110 entries with DISPLAY titles (working labels FINAL / PRIOR-YEAR / DRAFT / fetch notes replaced by reader-facing titles; 2025 publications marked "cited for rules that are unchanged for 2026"); `build_figure_credits.py` 6 rows; **glossary written: 75 terms**; abbreviations +9 (BSA, DSUE, QDOT, QTIP, REIT, RRTA, SEP, SSI, UBIA) → 67 rows.
- `bash qa/run_all.sh` → ALL GATES PASS (listing_consistency PENDING: no KDP-LISTING/cover yet). `pytest qa/tests` → 319 passed, 1 skipped.
- **Build**: strip_verify --build PASS (800/800/0, 2604 tags stripped, keys byte-identical) → `build_toc.py . --src manuscript-publish --include-back` (22/22 headings, 359/359 stable) → `MANUSCRIPT_DIR_OVERRIDE=$PWD/manuscript-publish generate_book.py --docx` → `fix_docx_toc.py` (204 TOC entries; .bak deleted). **output/EA1-2026-KDP.pdf 359 pp**; PAGE_COUNT = 359 in generate_book.py and test_exam_keys_after_exam. page_split_check 0 findings (62 exam pages).
- **PDF text checks** (pdftotext -layout): each exam has 0 "Qn: X" key lines between its "(100 questions)" heading and its "Answers and Explanations" heading and 100 after it (unique 1-100); 800 key lines total. 0 hits: VERIFY, TODO, placeholder, licence/colour/behaviour/organisation/centre, official, IRS-approved, recalled, 40-130, 105 as a passing score, 15,750 / 31,500 / 23,625 / 23,500 / 13,990,000 / 168,600 / 176,100. "actual exam" = 2 hits, both the mandated disclaimer ("contains no actual examination questions", copyright page + front matter; byte-identical to EXAM-FACTS §10). DOCX: 0 VERIFY / placeholder.
- Open: the three exam files still print no intro paragraph (merge_exam writes only a drafting-notes comment; Ch1 "How to use this book's practice exams" carries the instructions). NEXT: cover concepts → user pick → cover_wrap.py → KDP-LISTING.md → listing_consistency --final; Jan-Feb 2027 forms refresh; user decisions (price, EA/CPA reviewer).

## 2026-11-17 — controller verification after exams/build workflow
- Independently re-verified: run_all ALL GATES PASS; pytest 319 passed / 1 skipped; source_domain_check 0 (manuscript + PDF); PDF 359 pp; 800 key lines; each exam 0 keys in body, 100 unique after its "Answers and Explanations" heading; 0 VERIFY.
- Replaced the PLACEHOLDER intro comment in exams 14-16 with a printed intro (3.5 h, one sitting, basic calculator, breaks after Q34/Q67, answers follow Q100, worksheet in back matter, points to Ch1). Rebuilt PDF+DOCX (still 359 pp; TOC 204 entries; .bak deleted).
- NEXT: cover concepts → user OK on final cover → KDP-LISTING.md. Open user decisions: price, EA/CPA reviewer. Publish gated on IRS/PSI 2027-28 window (target mid-Apr to early May 2027).

## 2026-11-18 — Cover DONE (user's own design, fitted to KDP)
- Cover = the user's approved image `output/Enrolled Agent Exam Part 1 Study Guide.png` (1536x1024), fitted to exact KDP geometry by `edit_cover_wrap.py` (no redesign: panels cut, scaled uniformly x3.296, navy widened at the fold side, spine cropped to 242 px = 359 pp).
- Outputs: `output/EA1-2026-Cover-Wrap-final.pdf/.png` (5418x3375 @300), `EA1-2026-Cover-eBook-final.jpg` (1978x2560), `EA1-2026-Cover-front-150-final.png`, `-final-preview.png`.
- Checked: spine text 0.26 in from folds, 0.45/1.03 in from trim ends; all front/back text >= 0.375 in; barcode corner clear; back + spine wording OCR-verified == copy; disclaimer verbatim. Effective source detail ~91 DPI (soft under a loupe; regenerate the image at >=4x to sharpen).
- Deleted: cover_wrap.py, cover_concepts.py, concept renders, superseded references. qa/listing_consistency.py + qa/tests/test_cover_wrap.py now read edit_cover_wrap.py (322 tests pass).
- NEXT: user OK on the final cover → KDP-LISTING.md → listing_consistency --final → save both formats as KDP DRAFTS (do not publish before the 2027-28 window).

## 2026-11-18 — PUBLISHED (both formats submitted, In review)
- User re-confirmed live publish now (current window tests 2025 law; listing carries an edition note).
- Paperback `WDTBKCWYXZ7`, ISBN 9798143786455, $39.99 (print $7.10, royalty $16.89, ED $8.89), previewer 0 issues.
- Kindle `A22JRMLMFVN94A`, $12.99, 70%, KDP Select, royalty $8.93; DOCX converted (stamp 09:55 GMT), 0 quality issues.
- Full KDP state + categories in KDP-LISTING.md "KDP state". listing_consistency --final PASS (64/64).
- Open: check live ~21 Nov; A+ content after ASIN; outline re-check when the 2027-28 PSI bulletin posts (update listing edition note); SME (EA/CPA) spot-check still recommended.

## 2026-11-26 — Internal-jargon fix (post-submission)
- The printed PDF contained the internal word "cached" (Part 1: 4 prose sentences; Part 2: 1 prose sentence + 17 Sources-list titles "edition year read from the cached text"). Reworded the prose ("beyond the scope of this chapter/book", "as it reads for this edition", "published regulation text", "separate IRS guidance not covered in this book"); tools/build_sources.py now strips fetch-time notes (ported from EA3-2026, pattern widened for "edition year").
- Ported qa/internal_jargon.py and wired it into run_all.sh. run_all ALL GATES PASS; pytest 322 pass.
- Rebuilt: strip_verify PASSED; PDF 0 "cached", 800 stems / 800 keys / 0 VERIFY; page count UNCHANGED, so the cover wrap still fits. DOCX TOC rebuilt.
- KDP: user approved re-upload (Part 1 now — it is live; Part 2 once it is live, to avoid restarting its review). Interior PDF + Kindle DOCX only; cover, metadata and price unchanged.

## 2026-11-26 — Interior re-upload done (KDP)
- Paperback PDF + Kindle DOCX replaced on KDP (covers, metadata, price, Select, AI answers unchanged); previewer same page count, no issues; both formats published. Bookshelf: both "Live — Updates in review". Details in KDP-LISTING.md "Interior re-upload 2026-11-26".
