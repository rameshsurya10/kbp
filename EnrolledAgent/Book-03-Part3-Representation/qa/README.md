# qa/ — gate notes (EA3-2026; cloned 2026-11-25 from EA2-2026, itself from EA1-2026 and EPA608 Book 1)

**EA3-2026 (Part 3: Representation, Practices and Procedures) changes, 2026-11-25:**
`domain_mix.py` keyed to the 4 Part 3 domains (d1-d4; REAL_SCORED 26/25/20/14;
three 100-item exams at 31/29/24/16 printed in domain order Q1-31 / Q32-60 /
Q61-84 / Q85-100, largest-remainder rounding, proved in
`tests/test_domain_mix.py`; chapters 153/147/118/82 = 500, book 800; drafting
lanes `drafts/examN-d1..d4.md`); `outline_coverage.py` keyed to the 33 Part 3
codes (1.1-1.9, 2.1-2.9, 3.1-3.9, 4.1-4.6; every code maps to a line of the
cached PSI bulletin pp.38-42 in its own domain, `tests/test_outline_coverage.py`);
`exam_sections.py` four h3 dividers (from domain_mix); `fix_exam_sequence.py`
fixes the d1 lane Q1-31 by default; `giveaway_check.py` also probes a back-matter
"Key 2026 Procedure Numbers" section; `build_sources.py` groups `irm_*` rows under
"Internal Revenue Manual"; `listing_consistency.py` checks the "Part 3 content
outline" claim and the 31/29/24/16 split.

**Cross-book gates (both siblings):** Part 1 (EA1-2026) and Part 2 (EA2-2026)
are published under the same pen name. `run_all.sh` runs `cross_dupe.py --also`
and `source_overlap.py --ref` once against EACH sibling's `manuscript-publish/`
(chapters and exams 02-16; front matter, Ch1 and back matter share the mandated
series boilerplate) and fails if either folder is missing.
`tests/test_crossbook_siblings.py` proves the wiring and that an item or a
sentence copied from either real sibling is flagged.

The notes below are inherited from EA1-2026 / EA2-2026 and still apply.

# qa/ — gate notes (EA1-2026; cloned 2026-11-17 from EPA608 Book 1, itself from CRCST, CCMA, SIE and Phlebotomy)

What changed from EPA608: `domain_mix.py` keyed to the 6 Part 1 domains
(d1-d6; REAL_SCORED 14/17/17/15/11/11; three 100-item exams at
16/20/20/18/13/13 printed in domain order Q1-16 / Q17-36 / Q37-56 / Q57-74 /
Q75-87 / Q88-100; chapters 82/100/100/88/65/65 = 500, book 800; drafting lanes
`drafts/examN-d1..d6.md`); `outline_coverage.py` keyed to the 46 book outline
codes grouped from the PSI Part 1 content outline (1.1-1.9, 2.1-2.11,
3.1-3.9, 4.1-4.7, 5.1-5.6, 6.1-6.4; PLAN.md section 3; the test maps every
code to a PSI line in the cached bulletin, with 3.4 Schedule 1-A the one
book-added code); `exam_sections.py` 100 questions, NO minutes in the heading,
six h3 domain dividers built from domain_mix (single source); exam files are
14-, 15-, 16- (chapters 02-13); zero-item exam stubs are PENDING in
exam_sections/domain_mix (fail with --strict); `source_domain_check.py` flags
tax blogs, paid tax services, EA prep vendors, "official"/"IRS-approved"/
"authorized" claims, "actual/real/recalled exam questions", "guarantee", IRS
seal language and the obsolete Prometric scale (40-130 / 105);
`internal_jargon.py` (EA3-2026, 2026-11-26) fails on pipeline vocabulary in PRINTED text
(outside comments and [VERIFY: ...] tags): "cached"/refcache, KEY-FACTS, GAP, TODO, VERIFY,
FACT-CHECK, ESCALATE, controller, writing lanes, SME ledgers, drafting notes; ordinary
English (a client's general ledger, drafting a protest) passes; `build_sources.py` strips
the refcache "read from the cached text" title notes;
`source_overlap.py` exempts exactly the mandated disclaimer (read from the
CONVENTIONS.md section 6 "- Disclaimer" bullet, which copies EXAM-FACTS section
10 verbatim); `listing_consistency.py` is PENDING (exit 0) until the PDF,
KDP-LISTING.md and edit_cover_wrap.py exist, and also checks the title leads with
"Enrolled Agent (EA) Exam" and title + subtitle <= 200 chars;
`fix_exam_sequence.py` fixes the d1 lane (Q1-16) and freezes all-dollar items.
**No cross-book gates yet** (Parts 2 and 3 are planned); run_all.sh passes no
`--also` / `--ref`.

**Calculations** are this book's main risk: `answer_check.py` and
`calc_check.py` parse `A x B = C`, `A / B = C`, `A - B = C`, `A + B = C` with
plain numbers (no `$` inside the arithmetic) and `-> rounds up to N` round-ups
(ITEM-FORMAT section 1d). Run both on every chapter and lane.

Run every gate with `bash qa/run_all.sh` (prints ALL GATES PASS or GATES FAILED)
and the gate tests with `python3 -m pytest qa/tests -q`.

## OUTLIER-OK exemptions need a hand check at final review

`outlier_tell.py` skips any item whose block (its `**Qn.**` stem line up to
the next stem) contains the exact marker `<!-- OUTLIER-OK: table-lookup -->`.
The script cannot check WHY an item is marked, so a real magnitude tell could
hide behind a misplaced marker. At final review:

1. `grep -rn "OUTLIER-OK" manuscript`
2. For each hit, open the item and confirm that all four options are values
   shown in the table displayed with it (not computed values, not values from
   another table).
3. Confirm the marker sits AFTER that item's stem (next to its TAG line). A
   marker placed before a stem exempts the previous item instead.

The exempt items are also listed in every `outlier_tell.py` run
("table-lookup exempt items: ..."). None yet in this book.

## cross_dupe.py covers what intra_overlap.py skips

`intra_overlap.py` compares whole teaching chapters and excludes the practice
exams by design. `cross_dupe.py` compares individual items across every
manuscript file, including all three exams (12, 13, 14), so a copied item in a
practice exam -- or the same item in two exams -- is caught. Calibration is in
its docstring. Its `--also` cross-book mode is kept (tested against the CRCST
manuscript as a format fixture) but not used by run_all.sh.

## page_split_check.py is a POST-BUILD check (not in run_all.sh)

Every practice-exam item (14-, 15-, 16-) is kept on one page at build time:
`generate_book.py` wraps each `**Qn.**` stem, any lead-in paragraph and its
four options in a `::: {.test-item}` div, and `kdp_style.css` gives
`.test-item` `break-inside: avoid`. Shared passages and tables sit outside the
wrapper and may break between items, never inside one.

`qa/page_split_check.py` verifies this on the built PDF, so it needs the PDF
and cannot run in `run_all.sh`. Run it after every build that contains an exam:

    MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py --pdf
    python3 qa/page_split_check.py output/EA1-2026-KDP.pdf    # gate: 0 findings

It reads each page with `pdftotext -layout`, scopes to pages whose running
header names a practice exam and that contain a `Qn.` stem, and flags (1) a
page whose last stem has no `D.` option after it (the item continues
overleaf) and (2) a page that begins with an option line before its first
stem. The answer-key pages after each exam carry `Qn:` lines, never `Qn.`
stems, so they stay out of scope. Tests: `qa/tests/test_page_split_check.py`.

## Skipped tests at the scaffold

- `qa/tests/test_figure_credits.py`: three live-manuscript tests are marked
  skip (`LIVE`) until figures are placed and the back matter is written.
  Delete the skip marker then; a missing back matter must FAIL, not skip.
- `qa/tests/test_cover_wrap.py`: checks `edit_cover_wrap.py` geometry and counts
  against the built book.

## Scaffold state (2026-11-17)

`manuscript/` holds 18 stubs (heading + drafting-notes comment, 0 items; the
back matter carries the DOMAIN-LOOKUP 14/15/16, SOURCES and FIGURE-CREDITS
markers). `run_all.sh` reports the gates that refuse to pass on nothing
(intra_overlap, cross_dupe, answer_check, distractor_check, calc_check) as
PENDING only while the whole manuscript has 0 item stems; they gate normally
once items land. The ITEM-FORMAT worked example (d3, 3.6) was run through
measure, answer_check, calc_check, distractor_check, outline_coverage,
domain_mix, source_overlap and shared_runs at the scaffold: all PASS.
