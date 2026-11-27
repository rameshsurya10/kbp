# CRCST Book 1 — build progress (tracked; no gitignored ledger)

## 2026-11-03 — Gate 0 + scaffold

- **Gate 0: PASS** (EXAM-FACTS.md). HSPA CRCST: 150 items = 125 scored + 25
  pretest, 3 hours, Prometric; criterion-referenced (Angoff + Beuk), **no
  published passing percentage**; S1 content outline revised November 2023
  (2023 job task analysis), sections s1 15% · s2 21% · s3 21% · s4 21% · s5 9% ·
  s6 5% · s7 8%. Fee $140 (Jan 2026). No version change announced.
- **Trademark:** USPTO status of CRCST/HSPA unconfirmed → no ® on CRCST, HSPA
  or IAHCSMM anywhere; nominative use only; disclaimer verbatim from
  EXAM-FACTS §9.
- **Pipeline cloned from CCMA/Book-01-NHA-CCMA** (not modified there) and
  re-keyed to CRCST:
  - `generate_book.py`: TITLE "CRCST Exam Study Guide 2027", SUBTITLE per PLAN §1,
    AUTHOR Leah Brennan, SLUG CRCST2027, PAGE_COUNT 400 (placeholder), LIST_PRICE
    39.99 (proposal), teaching files 02-14, exam files 15/16, EXAM_SECTION_LABELS
    s1-s7, PLANNED_FILES = PLAN §3 order.
  - `qa/domain_mix.py`: s1-s7, EXAM_MIX 22/32/32/32/13/7/12, PART_MIX a/b per
    PLAN §2, chapter targets 45/45/42/54/30/54/72/54/30/42/54/30/48 = 600,
    BOOK_TOTAL 900. Zero-item exam stubs report PENDING (fail with --strict).
  - `qa/outline_coverage.py`: 143 S1 codes `section.roman.letter` (OUTLINE_TREE;
    a test re-derives them from the cached S1 text).
  - `qa/exam_sections.py`, `tools/merge_exam.py`: 150 questions / 180 minutes.
  - `tools/fix_exam_sequence.py`: defaults n 150, fixed 75, letters 36-39;
    numeric freeze extended to SP units (psi, ppm, ACH, % RH, lb, in, °F/°C).
  - `qa/listing_consistency.py`: points at cover_wrap.py; PENDING while the
    PDF/KDP-LISTING.md/cover_wrap.py are missing; BANNED + PDF_CLAIMS cover
    official, HSPA-approved, real exam questions, CRCST®/HSPA®/IAHCSMM®, any
    passing percentage; disclaimer read verbatim from EXAM-FACTS §9.
  - `qa/source_domain_check.py`, `qa/source_overlap.py` (disclaimer exemption),
    `tools/build_sources.py` (HSPA/eCFR/OSHA/CDC-HICPAC/CMS/FDA/EPA groups),
    `tools/domain_lookup.py` (15/16), `tools/banned_targets.py` (02-14; 15/16).
  - Cross-book gates against the CCMA and CPT manuscripts (same pen name).
  - `figures/build_svgs.py`: Fig helpers kept, CCMA figures removed, F1-F11
    stubs (PENDING); `figures/design-widths.json` rows for F1-F11 at 6.5 in.
  - Docs: CONVENTIONS.md, ITEM-FORMAT.md (new SP worked example, gate-checked),
    WRITER-BRIEF.md, exam-briefs/EXAM-BRIEF.md, sme/_TEMPLATE.md + README.md,
    SME-PUNCHLIST.md (generated, 0 rows).
- **Not copied** (by design): manuscript content, manuscript-publish/, output/,
  drafts/, cover/, cover_*.py, KDP-LISTING.md, CCMA refcache text.
  `tools/fetch_refcache.py` and `tools/refcache/*.txt|index.json` belong to the
  sources task.
- **manuscript/**: 18 stubs (heading + drafting-notes, 0 items) in PLAN §3 order.
- **Toolchain proof:** `python3 -m pytest -q qa/tests` → 283 passed, 3 skipped
  (figure-credit live tests; re-enable with the back matter).
  `bash qa/run_all.sh` → ALL GATES PASS with 6 PENDING (scaffold, 0 items) plus
  the exam-stub and listing PENDINGs; no traceback.
- **Next:** cache EXAM-FACTS §8 sources (sources task) → seed
  `sme/00-high-risk.md` → Ch2-14 writers in parallel (WRITER-BRIEF.md) →
  figures F1-F11 → Ch1/front/back → exams. Waiting on the user (PLAN §6):
  price, optional SME pass, subtitle wording.
- 2026-11-03: scaffold ported (283 pass/3 skip; run_all ALL PASS 6 PENDING) + refcache 124 files (GAPS.md: F7/F11 no free source → PLAN §4 rule). Launched 13 parallel chapter writers (Ch2–14) via workflow wf_036d7021-daf.
- 2026-11-03: Ch2–14 drafted by 13 writers: 600/600 items at exact section counts; run_all ALL PASS; cross_dupe 0 vs CCMA+CPT; 42 pending refcache rows merged (index 166); SME punchlist regenerated, 0 open. Launched blind solves (5 batches, wf_18aaa93b-853) + figures F1–F11 agent.
- 2026-11-03: blind solves 600/600 agree (13 notes reviewed). Fixed: Ch8 Q60 (keyed on unsourced 'plastic side' → replaced with CDC 18.f torn-pouch item, retagged 3.V.E), Ch11 Q13 key wording (hold + confirm validated cycle with manufacturer), Ch11 Q35 option A wording. Q36 nails OK (current CDC text 'not past fingertip'). VA-keyed items reviewed: stems attribute VA where VA-specific; kept. Gates green.
- 2026-11-03: figures F1–F11 drawn + placed (gates pass; F11 inch values from cdc_ds_sterilizing_practices l.124; F7 no ISO types). Test build 271 pp (chapters only). lanes.md generated (32 anchors per half), banned-targets generated. Launched 4 exam halves + Ch1/front matter (wf_875af721-bbf).
- 2026-11-03: exams merged (150+150, exact section split); Ch1+front done. Fixes: E1 Q139 (dup of Ch13 Q12) → active-RFID item; E2 Q80/Q82/Q114 replaced (E1/E2 overlap scan: SDS §4, EO indicator params, packaging compatibility); Ch13 CMS cite (c)(2)→(d)(2); IAHCSMM cite → HSPA handbook. SUBTITLE changed (shared 16-word run with CCMA) → '900 Practice Questions, 2 Full-Length Practice Exams and Plain-English Sterile Processing Review for the HSPA Certified Registered Central Service Technician Exam' (generate_book, front matter, PLAN, test). fix_exam_sequence: E1 16 swaps, E2 18 swaps. run_all ALL PASS, pytest 283/3. Exam blind solves running (wf_29ad725e-d2b).
- 2026-11-03: exam blind solves 150/150 + 150/150 agree. Flags reviewed: E2 Q21 ACH (table B.2 sterile storage 4; no conflicting source) OK; E1 Q27/Q136, E2 Q85 OK vs cache; fixed rationale grammar E2 Q85/Q94.
- 2026-11-03: INTERIOR BUILT. Back matter (scoring worksheets, 117 Numbers rows, 86 abbreviations, 259 glossary terms, 113 sources, 11 figure credits); credit sentence in tools/build_figure_credits.py reworded (was identical to CCMA); figure-credit tests re-enabled (286 pass). strip_verify --build PASS (900/900/0); TOC 22/22 stable 352 pp; DOCX 179 TOC links (fix_docx_toc). PDF: 0 VERIFY/tag leaks, 0 ®, no pass %, no banned claims, page_split PASS. NEXT: cover concepts → user pick → cover_wrap → KDP-LISTING → listing_consistency --final → upload with OK.
- 2026-11-03: cover concepts A (series match teal/amber), B (bestseller TRAY photo, gold band, starburst), C (clean light) → cover/concepts/compare*.png. Photos: Pexels 7585315 (TRAY), 7108116 (NH), licences in cover/*-SOURCE.txt. Awaiting user pick.
- 2026-11-03: user picked cover B; cover_wrap.py built (0 audit violations, spine 0.793 in, 18.047x11.253 in). KDP-LISTING.md written (desc 3,542 chars, 7 keywords from autocomplete). PAGE_COUNT 352. listing_consistency --final PASS; pytest 286; run_all PASS. Awaiting user final cover OK + price.

2026-11-03 (upload): user OK'd cover B + $39.99. Paperback draft 8VDX2KNQ67Y created: details (title/subtitle/Leah Brennan/description/7 kw), categories = Medical Books › Allied Health Professions › General Allied Health Services; Test Preparation › Professional › Medical; Test Preparation › Study Guides & Workbooks › Study Guides. Free ISBN 9798167528260. 8.5x11 B&W white, no bleed, glossy. Interior + cover uploaded; AI answers verified after reload; previewer 0 issues (only link-markup note pp.348-352), cover checked. Pricing page: worldwide, $39.99, KDP print $6.98, royalty $17.01, ED ON $9.01 — Publish click BLOCKED by the auto-mode permission classifier; NOT yet published. Kindle not started.

2026-11-12: Paperback LIVE, ASIN B0HQ72KW7S (submitted 2026-11-03, $39.99). Kindle A32ATB5P1BNTB1 still Draft: Publish returns a generic "Please fix the highlighted error(s)" with an empty error list (retried 2026-11-03, all tabs re-saved). KDP chat bot offered only email for "Book status"; support email sent 2026-11-12 ~10:52 IST via Contact Us (topic Book status), reply expected within 24 h, check Message Center. Kindle: $12.99, 70%, Select, worldwide, DOCX + JPG uploaded, DRM on, AI answers set, alt text = All.

2026-11-13: Kindle A32ATB5P1BNTB1 SUBMITTED (In review) after re-uploading the eBook cover and ticking both "confirm answers" boxes — see memory feedback_kdp_kindle_publish_generic_error. Support cases 52907600/52909579 now moot.
