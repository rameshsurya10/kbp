# qa/ — gate notes (NHA Phlebotomy Book 1; cloned from HESI A2 Book 1, 2026-10-08)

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
("table-lookup exempt items: ..."). As of Task 9 there are two:
(HESI history; none yet in this book.)

## cross_dupe.py covers what intra_overlap.py skips

`intra_overlap.py` compares whole teaching chapters and excludes the mixed
review and practice tests by design. `cross_dupe.py` compares individual
items across every manuscript file, including both exams (09, 10), so a copied item in
a practice test or the mixed review is caught. Calibration is in its
docstring.

## page_split_check.py is a POST-BUILD check (not in run_all.sh)

Every practice-exam item (09-, 10-) is kept on one page at build time:
`generate_book.py` wraps each `**Qn.**` stem, any lead-in paragraph and its
four options in a `::: {.test-item}` div, and `kdp_style.css` gives
`.test-item` `break-inside: avoid`. Shared passages and tables sit outside the
wrapper and may break between items, never inside one.

`qa/page_split_check.py` verifies this on the built PDF, so it needs the PDF
and cannot run in `run_all.sh`. Run it after every build:

    python3 generate_book.py --pdf
    python3 qa/page_split_check.py output/NHACPT-KDP.pdf     # gate: 0 findings

It reads each page with `pdftotext -layout`, scopes to pages whose running
header names a practice test and that contain a `Qn.` stem, and flags (1) a
page whose last stem has no `D.` option after it (the item continues
overleaf) and (2) a page that begins with an option line before its first
stem. Calibration (Task 10 fix round 2): on the pre-fix PDF it flagged p195
Q28 (split stem) and p196 (begins mid-item), 2 findings; after the build-level
wrapper it reports 0 over pp.190-218. Tests: `qa/tests/test_page_split_check.py`.
