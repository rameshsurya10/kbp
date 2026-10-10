# EXAM-FACTS.md — ATI TEAS 7 Study Guide, Book 1

Gate 0 fact base. Every number below is re-confirmed against a primary source as
of 2026-09-28, with the exact URL. If a later drafting task needs a fact not
listed here, it does not go in the manuscript until it is added here first,
sourced.

## 1. Section / sub-domain counts — CONFIRMED, matches Global Constraints exactly

Re-confirmed against **two independent primary sources**:

1. `https://help.atitesting.com/what-are-the-specific-content-and-sub-content-areas-of-the-ati-teas-version-7-exam/`
   — this page embeds ATI's own specification table as an image,
   `https://www.atitesting.com/images/default-source/teas/teas-7-content-specifications.png`
   (fetched directly and read; see Task 2 report for the rendered table).
2. `https://www.mcfattertechnicalcollege.edu/wp-content/uploads/2022/07/ATI_TEAS7_content_outline.pdf`
   — ATI's own official "ATI TEAS, Version 7 — Content Outline" PDF (©2022
   Assessment Technologies Institute, L.L.C.), fetched via a text-extraction
   proxy after Cloudflare blocked a direct `curl`/`WebFetch` (see Task 2
   report §"Access notes" for how it was retrieved).

Both sources agree, digit for digit, with the plan's Global Constraints table:

| Section | Scored items | Time | Sub-domains |
|---|---|---|---|
| Reading | 39 | 55 min | Key Ideas and Details 15, Craft and Structure 9, Integration of Knowledge and Ideas 15 |
| Math | 34 | 57 min | Number and Algebra 18, Measurement and Data 16 |
| Science | 44 | 60 min | Human Anatomy and Physiology 18, Biology 9, Chemistry 8, Scientific Reasoning 9 |
| English and Language Usage | 33 | 37 min | Conventions of Standard English 12, Knowledge of Language 11, Vocabulary Acquisition (Using Language and Vocabulary to Express Ideas in Writing) 10 |

- Totals: 170 items (150 scored + 20 unscored pretest items, "distributed
  proportionally across the four sections" per the outline PDF), 209 minutes.
- Format (outline PDF): "Multiple-choice, multiple-select, fill-in-the-blank
  numeric, hot spot & ordered response."
- A 4-function on-screen calculator (+ %, √, memory) is provided; personal
  calculators are not allowed (plan's existing constraint; not contradicted by
  either source fetched this pass — reconfirm with a dedicated fetch of
  `https://help.atitesting.com/how-do-i-prepare-for-the-ati-teas-version-7-exam/`
  or the outline PDF's calculator section before Chapter 3 Math cites it verbatim).

**Verdict: no STOP required on this sub-check.** Every count in the plan's
Global Constraints table is correct as written.

**1a. Purpose of the 20 unscored pretest items — CONFIRMED 2026-09-28
(fix round 1).** Logged retroactively: this fact was already stated in
Chapter 1 ("ATI is trying out for a future version of the exam... no way to
tell a pretest item from a scored one") before it was recorded here, an
independent review flagged as a process miss (the claim itself checked out,
but the source was never logged first). Source:
`https://help.atitesting.com/what-is-an-unscored-item-on-the-ati-teas-version-7/`
(primary source, `help.atitesting.com`), fetched 2026-09-28. Verbatim:

> Unscored, pretest items "do not count towards your final TEAS score but do
> provide useful information on the quality and relative difficulty of the
> questions... If a question is too hard or too easy, it will be reworked
> and resubmitted."
>
> On telling a pretest item from a scored one while testing: "You can't."

**Verdict: CONFIRMED.** Safe to state in Chapter 1 as already written: the
20 unscored items are pretest items ATI is trying out for a future version
of the exam, and a candidate cannot identify which items are unscored while
testing.

## 2. OpenStax figure licence — BLOCKED, do not use OpenStax figures as planned

The plan's Global Constraints assume *Anatomy and Physiology 2e*, *Biology 2e*
and *Chemistry 2e* are **CC BY 4.0** ("commercial use allowed with
attribution"). **This is false as of 2026-09-28.** Confirmed from three
independent sources, all fetched directly this pass:

1. **Each book's own Preface page** (primary source — the book's own printed
   licence statement), fetched with `curl` (not JS-rendered; static HTML):
   - `https://openstax.org/books/anatomy-and-physiology-2e/pages/preface`
   - `https://openstax.org/books/biology-2e/pages/preface`
   - `https://openstax.org/books/chemistry-2e/pages/preface`

   All three state, verbatim (Biology 2e's wording shown; A&P 2e and
   Chemistry 2e are identical apart from the book title):

   > "Biology 2e is licensed under a Creative Commons
   > Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA) license, which
   > means that you can non-commercially distribute, remix, and build upon
   > the content, as long as you provide attribution to OpenStax and its
   > content contributors, and distribute all derivatives under the same
   > license."

   And, on art/figures specifically:

   > "For any art that is openly licensed, non-commercial users or
   > organizations may reuse the art as long as they provide the same
   > attribution to its original source. **(Commercial entities should
   > contact OpenStax to discuss reuse rights and permissions.)** To maximize
   > readability and content flow, some art does not include attribution in
   > the text. If you reuse art from this text that does not have attribution
   > provided, use the following attribution: **Copyright Rice University,
   > OpenStax, under CC BY-NC-SA 4.0 license.**"

2. **Cross-check against a fourth, unrelated OpenStax title**
   (`https://openstax.org/books/university-physics-volume-1/pages/preface`,
   historically a CC BY 4.0 book) shows the identical CC BY-NC-SA 4.0
   language — confirming this is OpenStax's current catalogue-wide default,
   not something specific to these three titles or a one-off fetch error.

3. **OpenStax's own help article**, "Commercial use under the Creative
   Commons License" (`https://help.openstax.org/s/article/Commercial-use-under-the-Creative-Commons-License`,
   confirmed via search-engine-indexed content after the page itself required
   JS the fetch tools here could not execute): "OpenStax books are published
   under the Creative Commons Attribution-NonCommercial-ShareAlike (CC
   BY-NC-SA) license, which allows sharing, adapting, and translating the
   material but **prohibits commercial use**... If you need to use OpenStax
   content for commercial purposes, commercial entities should contact
   OpenStax to discuss reuse rights and permissions."

**What this means for this book:** this is a $39.99 paperback / $12.99 Kindle
commercial product. Reusing an OpenStax A&P/Biology/Chemistry figure under the
book's own blanket licence would be **NonCommercial** use under someone else's
name — a licence breach, not a grey area, and this account is explicitly on an
"elevated scrutiny posture" with "one more strike = account termination"
(project memory). The design doc's "~25 OpenStax figures, CC BY 4.0, credit
line only" plan (§6) **cannot proceed as written.**

**Nuance found, not yet exhausted:** the preface language implies that a
*specific individual image* inside one of these books could, in principle,
carry its own distinct, narrower attribution to a source that itself licensed
that one image CC BY (or public domain) independent of the book's blanket
licence — the preface's "some art does not include attribution in the text...
if you reuse art from this text that does *not* have attribution provided,
use [the CC BY-NC-SA attribution]" phrasing implies some art *does* carry its
own separate, different attribution. This was not individually verified for
any specific figure this pass (no figure has been selected yet — Task 2 is
scaffolding, not chapter drafting). **Before any specific OpenStax image is
proposed for this book, its own caption/attribution must be read on the live
book page and independently confirmed as something other than the book's own
CC BY-NC-SA default before it is treated as reusable.**

**Recommended path (for the user to decide, not this agent):** (a) contact
OpenStax via their Content Reuse Request Form to ask about commercial reuse
terms for a handful of named figures, (b) commission original illustrations
instead (the book's `figures/SOURCES.md` and `fig_credit_check.py` already
support an "original illustration" credit path with no OpenStax dependency —
see `test_original_svg_needs_original_credit`), or (c) use only figures
individually confirmed to carry their own non-OpenStax-default CC BY/public
domain attribution. This is a scope/legal decision, not one this task can make
unilaterally.

**Verdict: BLOCKED.** The figures sub-check of Gate 0 does not confirm what
the brief asked it to confirm. `CONVENTIONS.md` records the corrected licence
facts and forbids drafting any manuscript chapter that inserts a real
OpenStax figure under the assumed CC BY 4.0 terms until the user has chosen
one of the paths above (or another path) and this file is updated to record
that decision with its own evidence.

## 3. On-screen calculator — CONFIRMED 2026-09-28

Re-confirmed per this file's own §1 note, via a dedicated fetch of
`https://help.atitesting.com/do-i-need-to-bring-a-calculator/` (primary
source, `help.atitesting.com`), fetched 2026-09-28.

Verbatim:

> "Do not bring your own: personal calculators, phone calculators, and
> calculator watches are not allowed for any TEAS exam, at home or in
> person."
>
> "A basic calculator is part of the ATI TEAS® exam and opens on screen from
> the calculator icon next to the timer."

The on-screen calculator provides basic arithmetic (+, −, ×, ÷), percent,
square root, backspace, and memory keys, and stays available throughout the
entire exam, all sections. This confirms the plan's existing assumption
(§1 above): no personal calculator of any kind, on-screen calculator
provided. **Verdict: CONFIRMED, safe to state in Chapter 1 as written above.**

## 4. Scoring — Academic Preparedness Levels, percentile, no universal pass score — CONFIRMED 2026-09-28

Source: `https://help.atitesting.com/what-is-an-individual-performance-profile-for-teas/`
(primary source, `help.atitesting.com`), fetched 2026-09-28.

- A candidate's score report (the "Individual Performance Profile") reports:
  an adjusted individual total score; section scores for Reading, Math,
  Science, and English and Language Usage, each with national comparison
  data; a **national percentile rank**; national and program means; and a
  **Topics to Review** list of missed objectives.
- **Academic Preparedness Levels — five named categories, verbatim:**
  Developmental, Basic, Proficient, Advanced, Exemplary.
- **No universal passing score.** The source states explicitly: "Each school
  sets its own requirement," directing candidates to check their own
  program's required score. **This book must never state a single numeric or
  percentile cutoff as "passing" — every scoring discussion reads "your
  program sets its own cutoff; confirm yours before test day," per
  `CONVENTIONS.md` §7.**

**Verdict: CONFIRMED.** Safe to state in Chapter 1: total score, section
scores, national percentile rank, the five named Academic Preparedness
Levels, and "your program sets its own cutoff" — nothing beyond that.

## 5. Retakes — no ATI-set limit or waiting period — CONFIRMED 2026-09-28

Sources (both primary, `help.atitesting.com`, fetched 2026-09-28):
- `https://help.atitesting.com/how-many-times-can-i-take-the-ati-teas-exam/`
- `https://help.atitesting.com/how-soon-can-i-retake-the-ati-teas-exam/`

Verbatim:

> "Be sure to contact the school in which you are applying to understand its
> important deadlines and the number of attempts allowed to pass the ATI
> TEAS® Exam."
>
> "ATI does not require a waiting period between TEAS attempts." "Retake
> rules are set by the school or program you are applying to, not by ATI."

**Verdict: CONFIRMED.** ATI itself sets no retake limit and no mandatory
waiting period; both are set by each program. Chapter 1 states this as
"as of 2026 — confirm on atitesting.com" per the brief, and never states a
specific attempt count or waiting period as if it applied universally.

## 6. Delivery options — CONFIRMED 2026-09-28

Source: `https://help.atitesting.com/where-do-i-take-the-ati-teas-exam/`
(primary source, `help.atitesting.com`), fetched 2026-09-28.

Four delivery options, verbatim labels:
1. "TEAS at Institution (in person): on campus or at a testing center,
   proctored by the school."
2. "TEAS at Online at Institution (remote): at home, proctored by your
   school's proctor using Proctorio or Respondus."
3. "TEAS at ATI (remote): at home, proctored live by ATI proctors using
   Respondus."
4. "TEAS at PSI (in person or remote): at a PSI testing center, or at home
   through PSI's online proctoring."

Each school decides which of these options it accepts, so a candidate must
confirm with their own program before registering. **Verdict: CONFIRMED.**
Chapter 1 states these four options and, per the brief, flags the whole
section "as of 2026 — confirm on atitesting.com."

## Source list

- https://help.atitesting.com/what-are-the-specific-content-and-sub-content-areas-of-the-ati-teas-version-7-exam/
- https://www.atitesting.com/images/default-source/teas/teas-7-content-specifications.png
- https://www.mcfattertechnicalcollege.edu/wp-content/uploads/2022/07/ATI_TEAS7_content_outline.pdf
- https://openstax.org/books/anatomy-and-physiology-2e/pages/preface
- https://openstax.org/books/biology-2e/pages/preface
- https://openstax.org/books/chemistry-2e/pages/preface
- https://openstax.org/books/university-physics-volume-1/pages/preface (cross-check only)
- https://help.openstax.org/s/article/Commercial-use-under-the-Creative-Commons-License
- https://help.atitesting.com/do-i-need-to-bring-a-calculator/ (§3, fetched 2026-09-28)
- https://help.atitesting.com/what-is-an-individual-performance-profile-for-teas/ (§4, fetched 2026-09-28)
- https://help.atitesting.com/how-many-times-can-i-take-the-ati-teas-exam/ (§5, fetched 2026-09-28)
- https://help.atitesting.com/how-soon-can-i-retake-the-ati-teas-exam/ (§5, fetched 2026-09-28)
- https://help.atitesting.com/where-do-i-take-the-ati-teas-exam/ (§6, fetched 2026-09-28)
- https://help.atitesting.com/what-is-an-unscored-item-on-the-ati-teas-version-7/ (§1a, fetched 2026-09-28)
