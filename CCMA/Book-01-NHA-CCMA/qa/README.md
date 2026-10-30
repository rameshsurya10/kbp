# qa/ — gate notes (CCMA Book 1; ported 2026-10-28 from SIE Book 1, itself cloned from Phlebotomy Book 1)

What changed from SIE: `section_mix.py` -> `domain_mix.py` (12 CCMA domain codes,
150-item exams, 600 chapter items = 4 x the test-plan split); `outline_coverage.py`
keyed to the 127 CCMA test-plan task codes (1A-1E, 2A-7G); `exam_sections.py`
150 questions / 150 minutes; `source_domain_check.py` lists CCMA competitors,
consumer-health sites and the CCMA(R)/NHA(R)/"Certified Medical Assistant" misuses;
`source_overlap.py` exempts exactly the mandated disclaimer (read from
EXAM-FACTS.md); `listing_consistency.py` is PENDING (exit 0) until the PDF,
KDP-LISTING.md and cover exist. Dropped: `sie_calc.py` (finance formulas).
Cross-book reference: the CPT book (`../../Phlebotomy/Book-01-NHA-CPT/manuscript`).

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
manuscript file, including both exams (17, 18), so a copied item in a practice
exam is caught. Calibration is in its docstring. With `--also` it compares
this book against the CPT (Phlebotomy) manuscript (650 items parsed on
2026-10-28; a reference dir that parses 0 items FAILS).

## page_split_check.py is a POST-BUILD check (not in run_all.sh)

Every practice-exam item (17-, 18-) is kept on one page at build time:
`generate_book.py` wraps each `**Qn.**` stem, any lead-in paragraph and its
four options in a `::: {.test-item}` div, and `kdp_style.css` gives
`.test-item` `break-inside: avoid`. Shared passages and tables sit outside the
wrapper and may break between items, never inside one.

`qa/page_split_check.py` verifies this on the built PDF, so it needs the PDF
and cannot run in `run_all.sh`. Run it after every build that contains an exam:

    MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py --pdf
    python3 qa/page_split_check.py output/CCMA2027-KDP.pdf    # gate: 0 findings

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
