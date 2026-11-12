# qa/ — gate notes (EPA608 Book 1; ported 2026-11-12 from CRCST Book 1, itself from CCMA, SIE and Phlebotomy)

What changed from CRCST: `domain_mix.py` keyed to the 4 EPA 608 test sections
(core, t1, t2, t3; three 100-item exams at 25/25/25/25 printed in section order
Q1-25 / Q26-50 / Q51-75 / Q76-100, chapters 200/80/140/80 = 500, book 800;
drafting lanes `drafts/examN-core|t1|t2|t3.md`); `outline_coverage.py` keyed to
the 24 book outline codes grouped from EPA's Test Topics page (C.1-C.7, I.1-I.4,
II.1-II.6, III.1-III.7; PLAN.md section 3); `exam_sections.py` 100 questions,
NO minutes in the heading (no official time limit) and four h3 section dividers;
exam files are 12-, 13-, 14- (chapters 02-11); zero-item exam stubs are PENDING
in exam_sections/domain_mix (fail with --strict); `source_domain_check.py` flags
"EPA-approved" study material, "actual/real exam questions", "official" guides,
HVAC trade blogs and the generic prep vendors; `source_overlap.py` exempts
exactly the mandated disclaimer (read from the CONVENTIONS.md section 6
"- Disclaimer" bullet; EXAM-FACTS has none); `listing_consistency.py` is PENDING
(exit 0) until the PDF, KDP-LISTING.md and cover_wrap.py exist, and bans any
passing percentage in the LISTING only (the interior prints the sourced 70 / 84
percent). **No cross-book gates**: EPA608 has no same-field sibling (the pen name
Cole Brandt is shared with welding/pressure-vessel books), so run_all.sh passes
no `--also` / `--ref`.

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

Every practice-exam item (12-, 13-, 14-) is kept on one page at build time:
`generate_book.py` wraps each `**Qn.**` stem, any lead-in paragraph and its
four options in a `::: {.test-item}` div, and `kdp_style.css` gives
`.test-item` `break-inside: avoid`. Shared passages and tables sit outside the
wrapper and may break between items, never inside one.

`qa/page_split_check.py` verifies this on the built PDF, so it needs the PDF
and cannot run in `run_all.sh`. Run it after every build that contains an exam:

    MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py --pdf
    python3 qa/page_split_check.py output/EPA608-2027-KDP.pdf    # gate: 0 findings

It reads each page with `pdftotext -layout`, scopes to pages whose running
header names a practice exam and that contain a `Qn.` stem, and flags (1) a
page whose last stem has no `D.` option after it (the item continues
overleaf) and (2) a page that begins with an option line before its first
stem. The answer-key pages after each exam carry `Qn:` lines, never `Qn.`
stems, so they stay out of scope. Tests: `qa/tests/test_page_split_check.py`.

## Skipped tests at the scaffold

`qa/tests/test_figure_credits.py` has three live-manuscript tests marked
skip until the back matter and figures exist. Delete the `@LIVE` skip marker
when the back matter is written; a missing back matter must then FAIL, not skip.

## Scaffold state (2026-11-12)

`manuscript/` holds 16 stubs (heading + drafting-notes comment, 0 items).
`run_all.sh` reports the gates that refuse to pass on nothing (intra_overlap,
cross_dupe, answer_check, distractor_check, calc_check) as PENDING only while
the whole manuscript has 0 item stems; they gate normally once items land.
Note: `answer_check.py` and `calc_check.py` require at least one math item in
the files they are given; EPA 608 has some calculations (leak-rate percent,
psig + 14.7 = psia, recovery percentages), so at final QA run them on the files
that hold math items. Scaffold results: pytest 286 passed / 3 skipped; run_all
ALL GATES PASS (5 PENDING).
