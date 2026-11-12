# qa/ — gate notes (CRCST Book 1; ported 2026-11-03 from CCMA Book 1, itself from SIE Book 1 and Phlebotomy Book 1)

What changed from CCMA: `domain_mix.py` keyed to the 7 CRCST content sections
(s1-s7; exams 22/32/32/32/13/7/12 = 150, chapters 90/126/126/126/54/30/48 = 600);
`outline_coverage.py` keyed to the 143 S1 content-outline codes
(section.roman.letter, e.g. 4.III.A); `exam_sections.py` 150 questions / 180
minutes (the real 3-hour sitting); exam files are 15- and 16- (chapters 02-14);
zero-item exam stubs are PENDING in exam_sections/domain_mix (fail with
--strict); `source_domain_check.py` flags CRCST(R)/HSPA(R)/IAHCSMM(R),
"HSPA-approved", "official CRCST/HSPA" and "real exam questions" plus the
generic prep vendors; `source_overlap.py` exempts exactly the mandated
disclaimer (read from the EXAM-FACTS.md section 9 "- Disclaimer" bullet);
`listing_consistency.py` is PENDING (exit 0) until the PDF, KDP-LISTING.md and
cover_wrap.py exist, and bans any passing percentage. Cross-book references:
the CCMA and CPT manuscripts (same pen name).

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
manuscript file, including both exams (15, 16), so a copied item in a practice
exam is caught. Calibration is in its docstring. With `--also` it compares
this book against the CCMA (900 items) and CPT (650 items) manuscripts (counts
parsed 2026-11-03; a reference dir that parses 0 items FAILS).

## page_split_check.py is a POST-BUILD check (not in run_all.sh)

Every practice-exam item (15-, 16-) is kept on one page at build time:
`generate_book.py` wraps each `**Qn.**` stem, any lead-in paragraph and its
four options in a `::: {.test-item}` div, and `kdp_style.css` gives
`.test-item` `break-inside: avoid`. Shared passages and tables sit outside the
wrapper and may break between items, never inside one.

`qa/page_split_check.py` verifies this on the built PDF, so it needs the PDF
and cannot run in `run_all.sh`. Run it after every build that contains an exam:

    MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py --pdf
    python3 qa/page_split_check.py output/CRCST2027-KDP.pdf    # gate: 0 findings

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

## Scaffold state (2026-11-03)

`manuscript/` holds 18 stubs (heading + drafting-notes comment, 0 items).
`run_all.sh` reports the gates that refuse to pass on nothing (intra_overlap,
cross_dupe, answer_check, distractor_check, calc_check) as PENDING only while
the whole manuscript has 0 item stems; they gate normally once items land.
Note: `answer_check.py` and `calc_check.py` require at least one math item in
the files they are given; CRCST has few calculations (dilution, unit
conversion), so at final QA run them on the files that hold math items.
