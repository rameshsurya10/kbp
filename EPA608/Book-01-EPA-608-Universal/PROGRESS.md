# EPA608 Book 1 — build progress (tracked; no gitignored ledger)

## 2026-11-12 — Gate 0 + scaffold + sources

- **Gate 0: PASS** (EXAM-FACTS.md, written before this scaffold). Universal =
  25 Core + 25 Type I + 25 Type II + 25 Type III (Appendix D (d)); 70 percent
  closed-book, Type I mail-in 84 percent (not usable for Universal); no time
  limit stated; credentials do not expire. Revised 2027 question bank is
  SECONDARY ("reported by the certifying organizations").
- **Pipeline cloned from CRCST/Book-01-HSPA-CRCST** (not modified there) and
  re-keyed to EPA 608:
  - `generate_book.py`: TITLE "EPA 608 Universal Exam Study Guide 2027",
    SUBTITLE per PLAN §1, AUTHOR Cole Brandt (AUTHOR_FIRST/LAST), SLUG
    EPA608-2027, PAGE_COUNT 320 (placeholder, PAGE_COUNT_PLACEHOLDER), LIST_PRICE
    34.99 (proposal), PAGE_CEILING 400, teaching files 02-11, exam files 12/13/14,
    EXAM_SECTION_LABELS core/t1/t2/t3, PLANNED_FILES = PLAN §4 order.
  - `qa/domain_mix.py`: core/t1/t2/t3, EXAM_MIX 25 each, SECTION_RANGE
    (Q1-25 / 26-50 / 51-75 / 76-100, new range check), PART_MIX = one lane per
    section (`-core|-t1|-t2|-t3` drafts), chapter targets 40/40/40/30/25/25/80/70/70/80
    = 500, BOOK_TOTAL 800.
  - `qa/outline_coverage.py`: 24 codes C.1-C.7, I.1-I.4, II.1-II.6, III.1-III.7
    (OUTLINE_TOPICS); a test checks every code maps to an EPA Test Topics heading
    in its section in the cached page.
  - `qa/exam_sections.py`: 100 questions, heading WITHOUT minutes, four h3
    section dividers each directly before Q1/Q26/Q51/Q76 (a bug found by the new
    tests — "### Answer key" lines are h3 too — fixed by matching `### Section N` only).
  - `tools/merge_exam.py`: merges 4 lanes, writes h1/heading/dividers;
    `tools/fix_exam_sequence.py`: defaults n 100, fixed 25 (Core lane), letters
    24-26; NUMERIC_OPT extended to psia, microns, in Hg, mm Hg absolute.
  - `qa/listing_consistency.py`: EPA608-2027 paths, Cole Brandt, PAGE
    placeholder 320; BANNED/PDF_CLAIMS = EPA-approved study material, actual/real
    exam questions, test-bank questions, official guide; passing percentages
    banned in the LISTING only (the interior prints the sourced 70/84 percent).
  - `qa/source_overlap.py` / `listing_consistency.py`: the mandated disclaimer
    is read from CONVENTIONS.md §6 (EXAM-FACTS has no disclaimer bullet).
  - `qa/source_domain_check.py` (HVAC blogs, pass608, ACHR/SupplyHouse/ESCO
    domains, claim misuses), `qa/giveaway_check.py` (02-11 / 12-14, "Key Dates
    and Numbers" quick reference), `tools/build_sources.py` (CFR / EPA 608 /
    HFC / SNAP / ozone / OSHA / NIOSH / DOT / standards groups),
    `tools/domain_lookup.py` (12/13/14), `tools/banned_targets.py` (02-11;
    12-14), `strip_verify.py` EXPECTED_TOTALS 800/800/0, `tools/merge_sme.py`.
  - **No cross-book gates** (no same-field sibling; Cole Brandt is shared with
    WeldPass/PressurePass). `qa/tests/test_crossbook.py` keeps the `--also`
    machinery tested against the CRCST manuscript as a format fixture only.
  - `figures/build_svgs.py`: Fig helpers kept, CRCST figures removed, f01-f08
    PENDING stubs numbered in book order (PLAN §5 maps them to the brief's
    F1-F8); `figures/design-widths.json` rows at 6.5 in; `figures/SOURCES.md`
    table empty.
  - Docs: PLAN.md, CONVENTIONS.md, ITEM-FORMAT.md (new Type I worked example,
    gate-checked: measure / answer_check / calc_check / distractor_check /
    outline_coverage / domain_mix / source_overlap all PASS), WRITER-BRIEF.md,
    exam-briefs/EXAM-BRIEF.md + lanes.md (12 lanes, code quotas), sme/README.md
    + _TEMPLATE.md, SME-PUNCHLIST.md (generated, 0 rows).
- **Not copied** (by design): CRCST manuscript, manuscript-publish/, output/,
  drafts/, cover/, cover_*.py, KDP-LISTING.md, CRCST refcache.
- **manuscript/**: 16 stubs (heading + drafting-notes, 0 items) in PLAN §4
  order; back matter carries the DOMAIN-LOOKUP 12/13/14, SOURCES and
  FIGURE-CREDITS markers.
- **Sources:** `tools/fetch_refcache.py` rewritten for EPA 608 (honest UA, no
  retries around blocks, stable row ids). WebFetch was tried first and only
  returns summaries (it refused verbatim 82.157), so it cannot build a verbatim
  cache. Result: **119 rows, 110 cached, 9 gaps** (Federal Register x2 bot
  check; OSHA x2, NIOSH x3, PHMSA 403; HCFC-123 page too thin). GAPS.md and
  KEY-FACTS.md written.
- **Key finding:** leak-rate percentages are unchanged (20/30/10). The Oct 2024
  ER&R rule added 40 CFR 84.106: HFC / GWP > 53 appliances from 15 lb, effective
  Jan 1 2026 (excluding residential/light-commercial AC and ODS-only
  appliances); 82.157 still covers CFC/HCFC from 50 lb. May 2026: EPA PROPOSED
  exempting transport refrigeration units (not final).
- **Toolchain proof:** `python3 -m pytest -q qa/tests` → 286 passed, 3 skipped
  (figure-credit live tests; re-enable with figures + back matter).
  `bash qa/run_all.sh` → ALL GATES PASS (5 PENDING: scaffold, 0 items) plus the
  exam-stub and listing PENDINGs; no traceback. `generate_book.py --clean` runs
  on the stubs.
- **Next:** seed `sme/00-high-risk.md` from KEY-FACTS → Ch2-11 writers in
  parallel (WRITER-BRIEF.md) → figures f01-f08 → Ch1/front/back → anchor lanes
  + 12 exam lanes. Waiting on the user (PLAN §7): price, SME pass, subtitle
  "2027 Question Bank" wording, exam timing.

## 2026-11-12 — Final checks + INTERIOR BUILT

- **Overlap scan** (keyed-option content-word Jaccard + stem Jaccard, plus a
  "Correct:" rationale Jaccard pass; E1-E2, E1-E3, E2-E3, each exam vs Ch2-11,
  and within each exam). 7 items replaced in the lane drafts (same anchor, same
  outline code, same draft key letter), then all three exams re-merged
  (`tools/merge_exam.py --exam N`) and re-sequenced (`fix_exam_sequence.py
  --apply`: E1 12 swaps, E2 0, E3 10):
  - E1 Q96 (heat-before-nitrogen, same fact as E1 Q82) → why hot water raises shell pressure (saturation pressure), III.1.
  - E1 Q100 (R-123 refrigerant sensor, same as E1 Q81) → two-room sensor plan (O2 sensor both rooms, refrigerant sensor R-123 room), III.7.
  - E2 Q6 (85 percent by 2036 = Ch2 Q39) → caps hold at 15 percent of baseline from 2036 (phasedown, not phaseout), C.2.
  - E2 Q88 (wait for pressure rise = E2 Q87) → Table 2 (82.158): low-pressure recovery machines certified to 25 mm Hg absolute, III.3.
  - E2 Q96 (purge-unit purpose = Ch11 Q8) → where the purge unit samples (top of condenser) and why, III.6.
  - E3 Q66 (15-lb system-dependent limit, same angle as Ch3 Q20 / Ch11 Q49) → which of four appliances (boundary at exactly 15 lb, pump-out exception), II.4.
  - E3 Q95 (R-245fa nitrogen ban = E3 Q93 fact, E2-t3's key) → major-repair definition (condenser retubed in place, 4 sq in / 15 min), III.5.
  Kept on purpose (different computation or angle): E1 Q30/Q31 (90 percent arithmetic: remainder vs amount still owed), E1 Q60/Q89, E2 Q89/Q90 (whole vs partial evacuation), E2 Q75/E3 Q75, the Table 1 row items. Lane gates on every edited draft: measure, answer_check, distractor_check, calc_check, absolutes, outlier_tell, punct/padding, source_domain, source_overlap, domain_mix --part, giveaway 0, cross_dupe 0.
- **Back matter**: scoring-worksheet intro (fill-in steps, 18 of 25 target, per-section rule "ask your program", reread table) + `domain_lookup.py --write`; abbreviations +13 (A1, A2, HFO, HNBR, LFL, NBR, SCBA, SDS, UFL, UN, UVA/UVB/UVC); **glossary written: 82 terms**; abbreviations now 42 rows (chapter wording, no VERIFY tags); `build_sources.py` 73 entries; `build_figure_credits.py` 8 rows.
- `bash qa/run_all.sh` → ALL GATES PASS (listing_consistency PENDING: no KDP-LISTING/cover yet). `pytest qa/tests` → 289 passed.
- **Build**: strip_verify --build PASS (800/800/0, 1577 tags stripped, keys byte-identical) → `build_toc.py . --src manuscript-publish --include-back` (20/20 headings, 315/315 stable) → `MANUSCRIPT_DIR_OVERRIDE=$PWD/manuscript-publish generate_book.py --docx` → `fix_docx_toc.py` (139 TOC entries). **output/EPA608-2027-KDP.pdf 315 pp**; PAGE_COUNT = 315 in generate_book.py and test. page_split_check 0 findings (93 exam pages).
- PDF text grep: VERIFY tags 0 (only the English word "verify"), TODO 0, placeholder 0, British spellings 0, "EPA-approved" 0, "actual exam" 0, "real exam questions" 0. DOCX: 0 VERIFY / placeholder.
- NEXT: cover concepts → user pick → cover_wrap.py → KDP-LISTING.md → listing_consistency --final. Still waiting on the user (PLAN §7): price, SME pass, subtitle wording.

2026-11-12 (controller fix): the built PDF printed every exam key right under its question. Cause: tools/merge_exam.py stripped h1-h3 (CRCST stripped h1-h2), deleting "### Answer key", so generate_book couldn't move exam keys to the "Answers and Explanations" section; 11 exam-2 items rewritten in fixes also lacked the heading. Fixed merge_exam (keeps "### Answer key"), restored the 11 headings in drafts, re-merged + re-sequenced (same 12/0/10 swaps), added test_real_exams_keep_every_answer_key_heading. Rebuilt: **307 pp**, PAGE_COUNT 307; pytest 290, ALL GATES PASS.

## 2026-11-12 — Subtitle change, cover wrap (concept B), KDP listing

- **Subtitle** (user decision): "800 Practice Questions, 3 Full-Length Practice Exams and Plain-English Review of Core, Type I, Type II and Type III, Including A2L and A3 Refrigerants" (dropped the secondary-sourced "Updated for the 2027 Question Bank"). Updated generate_book.SUBTITLE, manuscript/00-front-matter.md, PLAN.md (§1 note + §7 item 3 resolved), test_book_constants, cover_concepts.assert_counts (now also asserts no "Question Bank").
- **Rebuild** (same sequence as above): strip_verify --build PASS → build_toc (20/20, 307/307 stable) → generate_book --docx → fix_docx_toc (142 entries; .bak deleted). **307 pp** (PAGE_COUNT unchanged). pdftotext: 0 "Qn: X" key lines in each exam body, 100 after each "Answers and Explanations", 800 key lines total; "Question Bank" 0.
- **cover_wrap.py** (modelled on CRCST): front = concept B (pixel diff vs cover_concepts.concept_b() = 0), dark spine "EPA 608 Universal Exam Study Guide 2027" / COLE BRANDT, dark back with safety-yellow accents, icon row, INSIDE THIS BOOK, WHO THIS BOOK IS FOR, CONVENTIONS §6 disclaimer, barcode zone plain (no white box). Spine 0.691 in (207 px); wrap 5383 x 3376 px = 17.943 x 11.253 in (expected 17.941 x 11.25). Spine ink measured from rendered alpha: 0.177/0.170 in from folds, 0.520/0.507 in from trimmed top/bottom. eBook 1600x2560: photo enlarged so it still ends on the print crop's source row (keeps the drink bottle out). cover-audit.json 0 violations. Outputs: output/EPA608-2027-Cover-Wrap.{pdf,png}, -Cover-Wrap-preview.png, -Cover-eBook.jpg, -Cover-eBook-150px.png.
- **KDP-LISTING.md** written (description 3,752 chars, evidence table, 7 autocomplete-based keywords, categories, $34.99/$39.99 pricing, AI questionnaire, checklist). qa/listing_consistency.py updated for the new subtitle wording, concept B's badge+foot-band front, cover-copy banned-claim + disclaimer checks, question-bank wording check. `--final` → **PASS**. New qa/tests/test_cover_wrap.py. pytest 293 passed; run_all ALL GATES PASS.
- Waiting on the user: paperback price ($34.99 vs $39.99), SME pass, exact category nodes in the KDP picker.

2026-11-12 (upload): user approved cover B + $39.99. Keywords replaced after deep research (7 new boxes, KDP-LISTING.md). Paperback 2YET0V2PXHC, ISBN 9798142025524, 8.5x11 glossy, KDP print $6.22, royalty $17.77, ED ON $9.78 — SUBMITTED, In review. Categories PB: HVAC (KDP shows it under Home Improvement path), Test Prep › Professional › Vocational Tests, Study Guides. Kindle A1L4DMWTG8KV8Y: DOCX processed, cover, DRM, AI, alt text All, Select, 70%, $12.99 ($8.97), categories Civil › Construction › HVAC / Careers › Vocational Tests / Study Guides — Publish fails with the same generic "fix the highlighted error(s)" bug as CRCST Kindle; stays Draft. Support email sent 2026-11-12 ~15:53 IST (Book status topic) covering both eBooks; reply in Message Center.

2026-11-13: paperback LIVE, ASIN B0HRFF4N2W. Kindle A1L4DMWTG8KV8Y retried with the paperback live → same generic publish error (so not caused by the paperback being in review). CRCST Kindle retried too, same. Support cases 52907600 + 52909579 still "New". User chose to wait for support; possible test later = publish without KDP Select.

2026-11-13: Kindle A1L4DMWTG8KV8Y SUBMITTED (In review) after the cover re-upload fix. Both formats done.
