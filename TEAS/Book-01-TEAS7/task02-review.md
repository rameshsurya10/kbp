# Task 2 review — Figure-credit gate (TDD), Gate 0, conventions

**Spec verdict: BLOCKED (figures sub-check of Gate 0)**
**Everything else in this task's scope: done and independently verified.**

## What was done

1. **`qa/fig_credit_check.py` gate, built TDD.** Wrote `qa/tests/test_fig_credit.py`
   verbatim from the brief, ran it (`python3 -m pytest qa/tests/test_fig_credit.py -v`)
   and confirmed all 4 tests FAILED (script did not exist — exit code 2, not a
   test-logic failure). Wrote `qa/fig_credit_check.py` verbatim from the brief's
   Step 3, re-ran the tests: **all 4 passed on the first try, no fix needed.**
   Wired it into `qa/run_all.sh` under the whole-book gates exactly as the
   brief specifies:
   `python3 qa/fig_credit_check.py manuscript/*.md || rc=1`.

2. **Probed the gate for false negatives** (brief's required step) and found
   one real gap: `generate_book.py` runs pandoc with the `raw_html` markdown
   extension enabled, so a drafter can size a figure with a raw HTML
   `<img src="..." width="...">` tag instead of `![]()` (plain Markdown has no
   width attribute). The verbatim gate's `IMG` regex only matched `![]()` —
   an `<img>`-tagged figure was **completely invisible to the gate**: no
   credit-line check, no SOURCES.md check, 0 findings printed, exactly the
   silent licence-breach risk this gate exists to catch. Extended the `IMG`
   regex to also match `<img ... src="...">`, added two permanent regression
   tests (`test_html_img_tag_missing_credit_flagged`,
   `test_html_img_tag_credited_listed_figure_passes`), re-ran the full suite:
   6/6 pass. The other two probes the brief suggested (a credit line more
   than one blank line below the figure; a figure referenced twice) were
   **not** false negatives — the verbatim code already handles both
   correctly (it scans forward past any number of blank lines for the next
   non-blank line, and it re-checks every occurrence of a figure
   independently, so a second, uncredited reuse of the same image is
   correctly flagged). Full detail and transcripts in `task-2-report.md`.

3. **Gate 0 — exam facts: CONFIRMED, no STOP needed.** Re-confirmed the
   section/sub-domain counts against two independent primary sources
   (ATI's own content-specifications image, embedded on
   `help.atitesting.com`, and ATI's own official outline PDF hosted at
   McFatter Technical College). Both match the plan's Global Constraints
   table exactly, digit for digit: 39/34/44/33 scored items,
   55/57/60/37 minutes, and every sub-domain count. Written up in
   `EXAM-FACTS.md` §1.

4. **Gate 0 — OpenStax licence: BLOCKED.** The plan assumes *Anatomy and
   Physiology 2e*, *Biology 2e*, and *Chemistry 2e* are CC BY 4.0. **This is
   false.** All three books' own Preface pages (fetched directly,
   `openstax.org/books/<slug>/pages/preface`) state they are licensed
   **CC BY-NC-SA 4.0** — NonCommercial — and explicitly say "Commercial
   entities should contact OpenStax to discuss reuse rights and permissions."
   Cross-checked against a fourth, historically-CC-BY OpenStax title
   (University Physics Vol. 1), which shows the same CC BY-NC-SA language,
   confirming this is OpenStax's current catalogue-wide default, not a fluke
   of these three titles. Corroborated by OpenStax's own help article,
   "Commercial use under the Creative Commons License." This book is a
   commercial $39.99/$12.99 KDP product on an account already at "elevated
   scrutiny posture, one more strike = account termination" (project
   memory). Full evidence and a recommended-paths list (contact OpenStax,
   verify a specific image's own independent attribution, or use original
   illustrations) are in `EXAM-FACTS.md` §2. `CONVENTIONS.md` §9 records the
   same finding and instructs that no chapter may insert a real OpenStax
   figure under the assumed CC BY 4.0 credit line until the user resolves
   this.

5. **`CONVENTIONS.md`** written to `.superpowers/sdd/CONVENTIONS.md`, modeled
   on the ElectricPass sibling's structure, covering: item format (link to
   `ITEM-FORMAT.md`), `[VERIFY: OpenStax ...]` tag placement, arithmetic
   format (`A x B = C` / `A / B = C`, `->` for rounding), rationale shape,
   adult/plain tone (no superhero analogies, no "akin" habit, with a grep
   command to check it), original-passages-only rule, the claim bans, the
   trademark-line-on-the-copyright-page requirement (carrying forward Task
   1's minor finding for Task 3 to resolve), the US spelling list (extended
   with TEAS-specific medical terms: hemoglobin, esophagus, anemia, fetus,
   leukocyte), the figure-credit rule, and the corrected OpenStax-licence
   finding.

6. **`figures/SOURCES.md`** created as an empty table with exactly the
   columns the brief specifies: `file | book | figure number | url | license
   | modified`.

## Independent re-verification performed by this review

- Re-ran `python3 -m pytest qa/tests/test_fig_credit.py -v` from the book
  root: 6 passed (4 original + 2 added from the probe).
- Re-ran `python3 qa/fig_credit_check.py manuscript/*.md --sources figures/SOURCES.md`
  against the real manuscript: `fig_credit_check: 0 finding(s)`, rc=0 (no
  figures exist yet at this scaffolding stage, so this is the expected
  clean/no-op result, not a false pass).
- Re-ran `bash qa/run_all.sh`: `fig_credit_check` runs in its correct place
  under "whole-book gates," prints `0 finding(s)`, no traceback. The overall
  script still ends `GATES FAILED`, which is expected and documented in the
  script's own header comment (item-count and statistical gates correctly
  fail against the single Task-1 sample item; only a Python traceback would
  be a real regression, and there was none).
- Re-fetched `openstax.org/books/anatomy-and-physiology-2e/pages/preface`
  and independently grepped for "CC BY" / "NC-SA" / "Access for free at" —
  confirmed the CC BY-NC-SA finding directly, not just via a search-engine
  summary.
- Re-viewed the ATI content-specifications image
  (`teas-7-content-specifications.png`) directly (not just OCR/summary) and
  hand-checked every cell against the plan's Global Constraints table: exact
  match.

## Findings

**Blocking — OpenStax licence is CC BY-NC-SA 4.0, not CC BY 4.0.** See item 4
above and `EXAM-FACTS.md` §2 for full evidence. This blocks any later task
from drafting a chapter that inserts a real OpenStax figure under the
plan's assumed terms. It does not block Task 2's own deliverables, all of
which are complete; it blocks a downstream assumption baked into the design
doc's §6 ("~25 OpenStax figures... CC BY 4.0") that the user needs to
resolve before Chapter 4 (A&P) or Chapter 5 (Bio/Chem), the figure-bearing
chapters, are drafted.

**Minor (carried forward, not new) — trademark line on a separate
"Compliance notice" page.** Already flagged by Task 1's reviewer; restated in
`CONVENTIONS.md` §8 as an explicit instruction for Task 3 to resolve, since
Task 3 owns final front-matter layout.

No Critical findings in Task 2's own scope (the gate, its tests, and the two
required documents). No git commands were run. No subagents were dispatched.
Nothing outside `TEAS/Book-01-TEAS7/` was modified except this file's sibling
report at `.superpowers/sdd/2026-09-28-ati-teas7-book1/task-2-report.md`.
