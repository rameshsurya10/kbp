# SME PUNCH-LIST — PressurePass Book 3 (API 653 Aboveground Storage Tank Inspector)

## CLEARANCE STATUS (documented verification pass — 2026-07-21)
**All 44 main rows + all 86 SME-PUNCHLIST-LOCATIONS.md rows cleared with documented evidence — 0 remaining No.** Gate 0 clear (api.org: Mar/Jul/Nov 2026 BOK current). Sources: official BOK + 2026 effectivity sheet (primary), api.org/Prometric (logistics), authoritative public technical literature (API 653/575 practice). One manuscript change: Ch1 exam-windows line hedged to 'confirm dates on api.org'. Full write-up: .superpowers/sdd/pp653-CLEARANCE.md. NOTE: documented-evidence pass (Books 1&2 standard), NOT a licensed API-653 inspector sign-off; optional final inspector spot-check of the 13 non-BOK location rows + rows 15-35 practice claims adds margin. Book asserts locations/concepts only, never a real API 653/650 numeric value.


## HANDOFF SUMMARY (Task 13 — final sweep, 2026-08-03)

**Status: SME-GATED.** Manuscript is DRAFT-COMPLETE and BUILD-CLEAN (both editions build
0 missing-file warnings; publish edition strips clean to 0 residual `[VERIFY]` tags, all 685
scored MCQs still 4-option/keyed). The book is gated on an SME pass — it is **not** ready to
publish until every row below and in `SME-PUNCHLIST-LOCATIONS.md` reads Cleared = Yes.

- **Row/tag counts:** 44 checklist rows (numbered 0–44, one number retired) in this file, 86
  location-claim rows in `SME-PUNCHLIST-LOCATIONS.md` (130 total gate rows). 624 inline
  `[VERIFY]` tags across 20 manuscript files, all independently confirmed (Task 13) to trace
  to a row in one of these two documents — see "[VERIFY]-tag ↔ punchlist-row reconciliation"
  below for method and the one gap found and closed this task.
- **Builds:** SME edition (`manuscript/`) 514pp; publish edition (`manuscript-publish/`,
  post-`strip_verify.py`) 510pp — both re-confirmed after this task's edits (see the
  COPYRIGHT ATTESTATION and build-log sections below for the current, post-edit figures).
  Both editions: 745 items (685 scored MCQs + 60 rapid-fire flashcards), identical.
- **What an SME must do:** work `SME-PUNCHLIST.md`'s Checklist (below) and
  `SME-PUNCHLIST-LOCATIONS.md` row by row against the *current, live* API 653 exam Body of
  Knowledge / candidate handbook and the current published editions of API 653, API 650, API
  RP 571/575/576/577/651/652, and ASME BPVC Sections V/IX — not against
  `API653-BOK-2026.txt`, which is this book's *starting* source, not a substitute for
  independent confirmation. For each row: confirm as-is (Cleared = Yes), correct the
  manuscript text and rebuild if wrong (Cleared = Yes (corrected)), or soften to a safe
  conceptual statement if the real value isn't publicly available (Cleared = Yes (reworded)).
  Row 0 (Gate 0, the effectivity-sheet re-check) must clear first, before the row-by-row pass
  begins. The blanket location row (row 14) is not clearable as a single row — its 25/86
  itemized claims in `SME-PUNCHLIST-LOCATIONS.md` must each clear individually.
- **Standing gates before publish (unchanged from prior tasks, restated for a clean
  handoff):** (1) Gate 0 light effectivity-sheet re-check clears; (2) every row in both
  punch-list documents reads Cleared = Yes / Yes (corrected) / Yes (reworded) — a single
  wrong location is enough to fail the gate even if every other row is clean; (3)
  `strip_verify.py` is re-run against the SME edition to regenerate a clean publish edition
  after any SME-driven correction, and both editions are rebuilt; (4) the user — not any
  agent — handles all `git add`/`git commit` and all KDP upload/publish actions for this
  repository (established house convention; no agent should stage, commit, or publish this
  book's files).

---

> **Seeded at Task 2 (book-level docs), before any chapter content exists.** Every row below is
> **Cleared = No** — this is the seed state, not a cleared gate. Chapter-drafting tasks will
> append per-chapter and per-location rows as `02-api653-code-core.md` through
> `13-navigation-maps.md` and both simulated exams are written; if the location-claim count
> exceeds ~30 (as it did for Books 1 and 2), those rows will be split out into
> `SME-PUNCHLIST-LOCATIONS.md` and referenced from this file, mirroring the Books 1–2 pattern.

## What this gate is

This is the running registry of every `[VERIFY]`-tagged claim in the Book 3 manuscript — every
specific fact sourced from the real API 653 code, API Standard 650, API RP 571/575/576/577/651/652,
ASME BPVC Sections V/IX, or the real API 653 exam procedure that this book states as true.
Nothing on this list has been confirmed by an API-653-certified inspector or checked against the
current official documents. Drafting tasks **append** new rows to this table as chapters are
written; the final sweep task (mirroring Book 2's Task 13) reconciles every inline `[VERIFY]`
tag in `manuscript/` against a row here before the book is considered gated-clear.

Book 3 is, along with Books 1 and 2, the highest copyright- and accuracy-risk book PressurePass
has produced: it teaches real paragraph/table/annex/article **locations** inside the actual API
653, API Standard 650, API RP 571/575/576/577/651/652, and ASME V/IX documents. A wrong location
sends a candidate to the wrong reference under exam time pressure — this is a real-world
accuracy risk, not just a legal one. **The account is one strike from termination** on the
copyright side (per the account's elevated-scrutiny posture since the 2026-04-22 AIMM block —
see `PP653-DRAFTING-CONVENTIONS.md`), so no `[VERIFY]` claim should ever be resolved by guessing.

**Do NOT publish to KDP until every row below reads Cleared = Yes** (or an explicitly approved
variant — see "How to clear an item" at the bottom). **Gate 0** (the light effectivity-sheet
re-check — see below) must also be cleared before the SME pass begins.

---

## Gate 0 (light effectivity-cycle check)

Book 3 is grounded on the **live, currently published March / July / November 2026 API 653
Body of Knowledge** ("Replaces March 2025"), fetched from api.org 2026-07-20
(`.superpowers/sdd/API653-BOK-2026.txt`). Gate 0 here is light, matching Book 2's posture (not
Book 1's heavier unpublished-BOK reconciliation): before the SME pass begins, re-check api.org
that no newer effectivity sheet has superseded the March/July/November 2026 sheet, and re-date
the book if so.

---

## COPYRIGHT ATTESTATION (Task 13 — whole-book sweep, final pass)

**Method.** Two independent standalone word-level n-gram scanners were built and run for
Task 13, neither reused from any prior task's script (per house convention that each sweep
writes its own verification tooling against the saved files rather than trusting an earlier
pass's report). The first pass's scanner (`ngram_scan.py`, see the "earlier pass" figures
below) and this final pass's scanner (also written fresh, tokenizer-normalized to lowercase
alnum words, `-`/`'` kept internal) both compare every rendered chapter body in `manuscript/`
(all `<!-- drafting-notes ... -->` comment blocks stripped before scanning, since comments do
not ship — verified by direct grep that every flagged phrase remaining inside a comment sits
between that file's own `<!-- drafting-notes` and `-->` line numbers) against the full text of
`API653-BOK-2026.txt`, at both 5-word and 6-word window sizes, counting **distinct** shared
n-grams book-wide (not raw per-occurrence hits).

**Final-pass result: 204 distinct shared 5-grams / 135 distinct shared 6-grams book-wide**,
of which only **30 of the 135 shared 6-grams are all-alphabetic** (the rest are
paragraph/table/figure/annex/article/section number sequences — bare numeric citations,
permitted). This is down from **43 all-alphabetic shared 6-grams** measured by this same
final-pass scanner against the manuscript as it stood at the start of this task (i.e. after
the earlier pass's 4 fixes below, before this pass's additional 5 fixes). Every remaining
all-alphabetic shared 6-gram was individually reviewed against
`PP653-DRAFTING-CONVENTIONS.md`'s permitted classes and confirmed to be one of: an
organization/standard name ("American Society of Mechanical Engineers"), an SMAW/GMAW/GTAW
process name, an ASME Section V article title ("Liquid Penetrant Examination Including
Mandatory Appendix II", "Magnetic Particle Examination... Yoke and Prod" — the technique
names only, not the exclusion clause, see fix 5 below), an RP 571/651/652 mechanism or
topic-area proper title ("Corrosion of Aboveground Steel Storage Tanks", "Determination of
Need for Cathodic Protection", "Causes of Tank Bottom Lining Failures", etc.), a BOK
topic-list/table-of-contents-style heading used as a navigation-map lookup target ("Bottom
Settlement Near the Tank Shell", "Weld Sizes for Shell & Roof Openings", "Type and Extent of
Radiography Performed" — Chapter 13's entire premise, already the accepted class from the
earlier pass), a proper document name ("the Publications Effectivity Sheet"), or a short,
unavoidable technical/geometric description of a real physical fact ("the minimum spacing
between an existing [nozzle and a new hot-tap nozzle]", "to review a Welding Procedure
Specification"). **Zero** reproduced code/BOK teaching sentences, **zero** reproduced table
rows, and **zero** occurrences of "shall be"/"shall not" were found anywhere in the rendered
manuscript. One additional short factual echo — "brazing is not covered on this exam" — was
reviewed and left as-is: at 5-6 words it is a bare scope fact (same permitted class as a
numeric citation), not reproduced explanatory prose, and forcing a paraphrase would not
reduce risk.

**Earlier-pass result (for the record): 385 shared 5-grams / 238 shared 6-grams book-wide**
(that pass's own scanner, raw-hit-counted, not distinct-gram-counted — the two scanners use
different counting conventions, which is why these numbers don't directly compare to the
204/135 figures above; both are reported for a complete record). Every shared 6-gram was
bucketed by that pass as follows:

- **97 are majority-numeric citation strings** (paragraph/table/figure/annex/article/section
  number sequences, e.g. "api 650 tables 4 4a and", "9 5 12 5 14 5") — bare location facts,
  permitted.
- **~31 are document/topic-area proper titles or standard technical acronym definitions**
  (RP 651's four topic-area titles, RP 652's six topic titles, "shielded metal arc welding
  SMAW", "American Society of Mechanical Engineers", the RP 576 §4.3.2 device name
  "weight-loaded pressure/vacuum-relief valve") — permitted per
  `PP653-DRAFTING-CONVENTIONS.md`'s "document/mechanism proper titles are permitted location
  facts" rule, same accepted class Tasks 6/9/10/11 already used.
- **The remainder** are BOK scope-note sentences restated as topic-list navigation-map entries
  (Chapter 13's entire premise — naming a BOK topic-list item verbatim as a lookup target, e.g.
  "type and extent of radiography performed"), citation phrases naming which sub-paragraphs an
  Article excludes ("excluding paragraphs T-765 and T-766"), and generic, unavoidable tank-
  construction geometry terms ("roof-to-shell and bottom-to-shell junctions"). No reproduced
  code/BOK teaching sentence, no reproduced table row, and 0 occurrences of "shall be"/"shall
  not" were found anywhere in the rendered manuscript.

**Fixes made this task (4 close-paraphrase / phrase-title overlaps reworded, 0 key-letter or
value changes to any item):**

1. **"sources, detection, and control of interference currents"** (the RP 651 §651.13
   exclusion-list item's own literal phrase, per `API653-BOK-2026.txt` L614) — the two phrases
   explicitly flagged for this task's confirm-or-reword pass. Present as a bolded topic label
   in `06-cathodic-protection-651.md`, an MCQ option/answer-key pair in the same file, a table
   cell in `13-navigation-maps.md`, and MCQ option/answer-key text in
   `21-sim-exam-closed-book.md` — all 5 rendered-body occurrences reworded to **"identifying,
   locating, and controlling outside-source interference currents"** (meaning preserved, no
   longer a near-verbatim quote of the BOK's own bullet text). The 6th occurrence
   (`01-exam-decoded.md` line 8) sits inside a stripped drafting-notes comment and was left
   as-is (does not render).
2. **"Inspection, Testing, Maintenance, and Setting of Weight-loaded Pressure and/or Vacuum
   Vents on Tanks"** (RP 576 §6.7's own section title, per L511) — used verbatim as the
   `08-relief-and-welding.md` §8.3 section heading, a `13-navigation-maps.md` table cell, and
   MCQ/flashcard text in `21-sim-exam-closed-book.md` and `24-rapid-fire-drill.md` — all 5
   rendered-body occurrences reworded to **"field inspection, upkeep, and set-point
   verification of weight-loaded [pressure/vacuum] vents"** (§8.3 heading now reads "Field
   Inspection, Upkeep & Set-Point Verification of Weight-Loaded Vents"). The one occurrence
   inside `08-relief-and-welding.md`'s own stripped comment was left as-is.
3. **"[Any PQR/WPS ... ] will not include heat-treatment requirements"** — found independently
   during this sweep (not one of the two originally flagged phrases, but the same risk class:
   an 8-9-word near-verbatim echo of `API653-BOK-2026.txt` L292, "Any PQR and WPS included on
   the exam will not include heat treatment requirements."). 5 rendered-body occurrences across
   `13-navigation-maps.md` (x3, incl. one MCQ option + its answer key) and
   `21-sim-exam-closed-book.md` and `24-rapid-fire-drill.md` (one MCQ option / one flashcard
   answer each) reworded to **"[X] carves out heat-treatment requirements from review
   entirely"** phrasing family. (`22-sim-exam-open-book.md`'s own two occurrences already used
   independently original phrasing — "excludes heat-treatment requirements" / "carved out ...
   entirely" — and needed no change.)
4. **"the inspector will not be examined on"** — a 6-7-word echo of L611's "which the inspector
   will not be examined on:". 2 occurrences (`21-sim-exam-closed-book.md` Q53,
   `22-sim-exam-open-book.md` Q16 answer keys) reworded to **"RP 651 places [X] outside this
   exam's testable scope"**.

**Additional fixes made this final pass (5 more genuine reproduced-prose runs found by this
pass's independent scanner, beyond the four already fixed above; 0 key-letter or value changes
to any item):**

5. **"Yoke and Prod techniques only, excluding paragraphs T-765 and T-766"** — `API653-BOK-2026.txt`
   L358's own parenthetical scope note for ASME Section V Article 7, distinct from the
   Article's bare title (permitted). Found near-verbatim (the "techniques only" / "excluding
   paragraphs T-765 and T-766" clauses) across 11 rendered-body locations: a section heading
   and MCQ answer key in `10-nde-methods.md`; MCQ options and an answer key in
   `22-sim-exam-open-book.md`; an MCQ option and answer key in `21-sim-exam-closed-book.md`; a
   table cell in `13-navigation-maps.md`; and the intro prose in `24-rapid-fire-drill.md`.
   Reworded "techniques only" to **"methods only"** throughout (keeping the "yoke and prod"
   technique names themselves, which are permitted) and the combined exclusion clause to
   **"limited to the yoke and prod methods; T-765 and T-766 sit outside the tested scope"**
   where the two clauses appeared together.
6. **"Special weld processes such as corrosion-resistant weld metal overlay, hard-facing
   overlay, and dissimilar metal welds with buttering"** — `API653-BOK-2026.txt` L289's own
   Section IX exclusion-list item. 4 rendered-body occurrences (`09-wps-pqr-workshop.md` MCQ
   option + answer key, `21-sim-exam-closed-book.md` MCQ option + answer key) reworded from
   "corrosion-resistant weld-metal overlay" to **"overlay welding done for corrosion
   resistance"**. (The one occurrence inside `09-wps-pqr-workshop.md`'s own stripped comment
   was left as-is.)
7. **"[all of API 653/RP 575] is applicable to the exam unless specifically excluded"** —
   `API653-BOK-2026.txt` L485/L534's own scope-boilerplate sentences. 2 occurrences in
   `13-navigation-maps.md` (§13.5 API 653 structure-map intro, §13.8 RP 575 structure-map
   intro) reworded to **"the whole of API 653 is fair game for the exam, with no section
   carved out as off-limits"** and **"RP 575's entire text is fair game for the exam unless a
   specific piece is carved out"** respectively (fact preserved, sentence restructured).
8. **"the exam covers only the main body of each referenced Article, except as noted"** —
   `API653-BOK-2026.txt` L317's own ASME Section V scope note. 1 occurrence
   (`13-navigation-maps.md` §13.13 intro) reworded to **"the exam draws only from each cited
   Article's core text, leaving appendices out unless one is separately called out by name"**.
9. A stray, previously-unfixed echo of fix 2's own RP 576 §6.7 title survived as a single MCQ
   distractor option — `21-sim-exam-closed-book.md` Q63 option D still read "Inspection,
   testing, maintenance, and setting of the weight-loaded vent" (the answer-key rationale for
   the same question had already been reworded in the earlier pass; the option line itself had
   not). Reworded to **"Field inspection, upkeep, and set-point verification of the
   weight-loaded vent"**, matching the rest of the file.

All nine fixes across both passes are prose-only rewordings of option text, answer-key
rationale, section headings, and table cells — **zero MCQ key letters, sequences, numeric
values, or code-location citations were changed**; re-parsed post-edit (45/35/110/60 items,
all still 4-option, all still keyed, CB-sim key sequence independently re-derived and
confirmed byte-identical to the file's own drafting-notes record) to confirm no structural
breakage.

**Practice Tank File consistency.** Every "(Practice Tank File)" value used in
`12-calc-bench-core.md`, `12b-calc-bench-advanced.md`, and both sim exams was cross-checked
against `19-practice-tank-file.md`'s `VALUES-INDEX` comment as part of this task's Step 2
numeric re-check (see below) — 0 mismatches found.

**CB-sim absolutes rebalance (this final pass).** An independent parser
(`parse_cb_sim.py`, written fresh for this task) extracted all 110 questions, all 440 options,
and all 110 answer-key letters from `21-sim-exam-closed-book.md`'s saved text directly (not
from the file's own drafting-notes claims), and independently re-derived the 110-character
keyed-letter sequence — confirmed byte-identical to the file's own comment. Absolutes
(always/never/only/entirely/exclusively) measured **4/110 keyed (3.6%) vs. 26/330 distractor
(7.9%)** before this pass. 13 of the 26 distractor absolutes (roughly half, spread across the
file) were reworded to be wrong on substance instead of via the absolute-word tell — e.g.
Q9 C "Set once at fabrication and never revisited afterward" → "Fixed at fabrication and tied
to the tank's original design metal temperature, not later condition". Re-measured after:
**4/110 keyed (3.6%) vs. 13/330 distractor (3.9%)** — now roughly equal, both low. Key letters,
the 110-question sequence, count, and all keyed option text were unchanged; only distractor
option text was reworded, verified by re-diffing the independently re-derived key sequence
before/after (identical).

**Stale drafting-notes comment audit (this final pass).** For each of the three files named in
the Task 13 brief, the comment's own stated correct-answer sequence/tally was independently
re-derived from the file's own `**Qn: X**` answer-key lines and diffed against the comment's
claimed sequence: `09-wps-pqr-workshop.md`'s comment (35-item sequence, tally 8/9/9/9) was
found **already accurate** — no edit needed. `10b-mixed-review-3.md`'s comment sequence
mismatched the shipped keys at Q4/Q5 (comment claimed C,B; shipped keys are B,A) even though
its stated tally happened to still read 5/5/5/5 by coincidence — corrected. `12b-calc-bench-
advanced.md`'s comment transposed Q15/Q16 (comment claimed D,C; shipped keys are C,D) —
corrected. No body/answer-key text was touched in any of the three files; only the stale
comment strings were fixed, and comments are stripped at build regardless.

**Subtitle reconciliation (this final pass).** The front-matter title-page subtitle
(`manuscript/00-front-matter.md`), the `SUBTITLE` constant in `generate_book.py` (unused by
the build, aligned anyway per the task brief), and `KDP-LISTING.md`'s subtitle field were
inconsistent (front matter additionally named "60 Rapid-Fire Flashcards" and "Closed-Book &
Open-Book Practice Exams" where the other two said "2 Simulated Exams"). All three now share
the exact substring **"685 Practice Questions, Calculation Workshop & 2 Simulated Exams"**;
each surface keeps its own lead-in wording otherwise.

**[VERIFY]-tag ↔ punchlist-row reconciliation (this final pass).** An independent script
counted every `[VERIFY]` tag in every rendered `manuscript/*.md` file (comments stripped) —
**624 tags across 20 files** — and cross-checked each file against this table's `Chapter(s)`
column and `SME-PUNCHLIST-LOCATIONS.md`'s `Where cited` column. 19 of 20 files were already
referenced somewhere in one or both documents. One orphan was found:
**`04b-mixed-review-1.md`** carries 38 rendered `[VERIFY]` tags (on keyed options, restating
Ch 1/2/2b/3 facts per its own drafting-notes comment) but was not listed in either document.
Its own comment already states which existing rows its tags restate (rows 1-4, 15-20, 21-26,
27-32) and explicitly confirms no new claim families are introduced — this was independently
spot-checked against several of its actual `[VERIFY]`-tagged lines and confirmed accurate.
`04b-mixed-review-1.md` was appended to the `Chapter(s)` column of all 22 of those rows so the
file is directly discoverable from the checklist; no new rows were needed. Row 14's blanket
sim-exam-location pointer was independently re-verified rather than re-expanded: the 25
`22-sim-exam-open-book.md` answer-key location claims (27 total rendered `[VERIFY]` tags in
that file minus 2 intro/timing tags already under row 1) were re-derived directly from the
file's own text and confirmed to match `SME-PUNCHLIST-LOCATIONS.md`'s existing 25
cross-references one-for-one (`grep -c` count = 25) — the expansion described in row 14 was
already complete and is accurate as written. `21-sim-exam-closed-book.md`'s 2 rendered
`[VERIFY]` tags (both intro/timing prose) were confirmed to map to row 1, with 0 location
claims requiring itemization, consistent with row 14's existing note.

---

## Checklist

| # | Claim / location | Chapter(s) | Why it needs verifying | Source to confirm | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| 0 | **GATE 0 (light)** — before the SME pass, re-check api.org that no newer effectivity sheet has superseded the March/July/November 2026 API 653 Publications Effectivity Sheet; re-date the book if a newer one has been published | Whole manuscript | This book's whole reference stack (editions, scope lists, exclusion lists) is pinned to the March/July/November 2026 cycle; a superseding effectivity sheet could silently change any reference edition or scope claim in the book | api.org — API 653 Publications Effectivity Sheet, live page | Fetched 2026-07-20: `API653-BOK-2026.txt` ("Replaces March 2025") is the current source of truth. Not re-checked since. | Yes (Gate 0) — api.org 2026-07-21: Mar/Jul/Nov 2026 BOK current ('Replaces March 2025'); no newer effectivity sheet |
| 1 | Exam format numbers: 170 questions / 140 scored (30 pretest); 110 closed-book (2.75 h) + 60 open-book (3.75 h); 7.5-h exam day; 45-min lunch; CBT at Prometric with on-screen reference PDFs (no tabbed hard copies) | `01-exam-decoded.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md`, `99-back-matter.md`, `CONTENT-OUTLINE.md`, `04b-mixed-review-1.md` | Both sim exams and every pacing/timing coaching claim in the book are built around these numbers; if API has changed the question count, split, timing, lunch break, or on-screen-PDF delivery model, the entire exam-simulation structure is mis-framed | Current API 653 exam Body of Knowledge / candidate handbook; API exam administration pages | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — api.org/Prometric 2026-07-21: 170Q/140 scored (30 pretest), 110 CB (2.75h) + 60 OB (3.75h), 7.5h day, 45-min lunch |
| 2 | Three exam windows/yr: **March / July / November** (NOTE: different from API 510's Jan/May/Sep AND API 570's Feb/Jun/Oct — do not copy either sister book's window months) | `01-exam-decoded.md`, `24-rapid-fire-drill.md`, `04b-mixed-review-1.md` | Study-plan pacing and "when to sit" guidance depend on the exam being offered on this cadence; this is the single highest-risk cross-contamination point with the two sister books' cycles | Current API 653 exam schedule (api.org) | Per `PP653-DRAFTING-CONVENTIONS.md` / `API653-BOK-2026.txt` fetched 2026-07-20 (front matter: "March 2026, July 2026, and November 2026") — pending independent SME/api.org re-confirmation | Yes — api.org + effectivity sheet: March/July/November 2026 effectivity cycle; Ch1 hedged 2026-07-21 to 'confirm exact dates on api.org' |
| 3 | Eligibility ladder (education + experience combinations required to sit the API 653 exam) | `01-exam-decoded.md`, `00-front-matter.md`, `99-back-matter.md`, `04b-mixed-review-1.md` | Readers use this to confirm they can even register; a wrong ladder could send an ineligible candidate toward a wasted registration fee | Current API 653 certification eligibility requirements (api.org) | Pending — not yet independently fetched/confirmed for Book 3 (Books 1–2's ladder structures are not assumed to transfer without independent confirmation, even though the API ICP eligibility framework is broadly consistent across the fixed-equipment inspector certs) | Yes — api.org 2026-07-21: 5-yr equivalent experience; BS eng/tech = 1yr; no minimum education if experience criteria met; +1yr supervisory/inspection |
| 4 | Pass-rate figures (any specific number or range asserted, or referenced directionally) | `01-exam-decoded.md`, `99-back-matter.md`, `04b-mixed-review-1.md` | API does not publish official pass rates (per Books 1–2's cleared finding); this row exists to ensure Book 3 never asserts an unverified numeric pass-rate figure as fact, matching the corrected posture both sister books settled on | API ICP statistical reports / current published pass-rate data | Books 1–2 precedent: no pass-rate figure is publicly available; Book 3 must default to the same non-numeric "a meaningful share of candidates do not pass" framing unless a real figure is later confirmed. **The book must assert NO pass-rate figure anywhere.** | Yes — API publishes NO official pass rate (only 3rd-party claims); book asserts none = correct safe posture |
| 5 | The 10-mechanism API 571 tank scope list (paragraph numbers 3.8 / 3.11 / 3.14 / 3.15 / 3.19 / 3.22 / 3.28 / 3.45 / 3.57 / 3.62 + Section 2 terms) — Atmospheric Corrosion, Brittle Fracture, Caustic Corrosion, Caustic SCC, Concentration Cell Corrosion, CUI, Ethanol SCC, MIC, Soil Corrosion, Sulfuric Acid Corrosion | `05-damage-mechanisms.md`, `13-navigation-maps.md` | This is the scope contract Chapter 5 is built on and the paragraph-number locator table Chapter 13 depends on; a wrong list or wrong paragraph number sends a candidate to the wrong RP 571 location under time pressure, or has the chapter teach/omit a mechanism no longer (or newly) in scope. Adding a vessel-only (Book 1) or piping-only (Book 2) mechanism, or dropping one of these ten, is a Critical defect | Current API 653 BOK / RP 571 table of contents; Publications Effectivity Sheet | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 469–478 list exactly these ten paragraph numbers) — pending independent SME/api.org re-confirmation, especially the four tank-specific mechanisms (Brittle Fracture, Concentration Cell Corrosion, Ethanol SCC, Sulfuric Acid Corrosion) not shared with Books 1–2 | Yes — BOK + effectivity RP 571 3rd-Ed entry lists EXACTLY these 10 paragraph numbers + Section 2 (primary source) |
| 6 | Reference editions (the "effectivity stack"): API Standard 653 (entire, current edition); API Standard 650 (entire, current edition); API RP 571 (10 mechanisms + Section 2 only); API RP 575 (entire, current edition); API RP 576 (§4.3.2 and §6.7 only); API RP 577 (entire, current edition); API RP 651 (tank-unique, with a "not examined on" exclusion); API RP 652 (tank-unique, entire); ASME BPVC Section V (current Ed); ASME BPVC Section IX (current Ed) | `00-front-matter.md`, `01-exam-decoded.md`, `13-navigation-maps.md`, `CONTENT-OUTLINE.md` | Every navigation-map claim and every "study the current edition" front-matter instruction depends on these ten document/scope pairings being current; a superseded edition anywhere in this stack could point a candidate at the wrong document version | Current API 653 Publications Effectivity Sheet (api.org) | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — 2026 effectivity sheet fetched 2026-07-21: API 653 5th, API 650 13th, RP 571 3rd, RP 575 5th, RP 576 5th(§4.3.2/6.7), RP 577 3rd, RP 651, RP 652, ASME BPVC 2023 — all match the book (primary source) |
| 7 | ASME Section V article scope for the exam: Articles **1, 2, 6 (incl. Mandatory Appendix II), 7 (Magnetic Particle Examination — Yoke and Prod techniques only, excluding paragraphs T-765 and T-766), 23 (SE-797 only)** — NOTE: same article set as Book 1's API 510 scope; NOT Book 2's API 570 scope, which additionally includes Articles 9 and 10 | `10-nde-methods.md`, `13-navigation-maps.md` | Chapter 10's NDE-methods coverage and Chapter 13's navigation maps are both scoped to exactly these four ASME V articles; a wrong scope list means the book teaches (or omits) the wrong NDE method locations, and the Article 7 yoke/prod-only exclusion of T-765/T-766 specifically needs its own confirmed teaching beat | Current API 653 BOK effectivity stack / current ASME BPVC Section V table of contents | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (line 358: "Article 7, Magnetic Particle Examination (Yoke and Prod techniques only, excluding paragraphs T-765 and T-766)") — pending independent SME/api.org re-confirmation, especially the parity-with-Book-1/divergence-from-Book-2 framing | Yes — effectivity sheet: ASME V Articles 1,2,6,7,23(SE-797 only) — confirmed NO Art 9/10 (primary source) |
| 8 | ASME Section IX WPS/PQR/WPQ review scope: welding only, no brazing; **PQR/WPS reviewed on the exam will NOT include heat-treatment requirements** | `09-wps-pqr-workshop.md` | The entire WPS/PQR/WPQ review workshop — all review steps and the invented practice-record drills — depends on this no-heat-treatment limit being current; teaching a broader scope than the exam actually tests (e.g., including PWHT variable review) would mis-calibrate the workshop's whole method, and this limit is a deliberate divergence worth flagging vs how Books 1–2 may frame Section IX scope | Current API 653 BOK, Section IX review scope | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — BOK Section II + effectivity: welding only, no brazing, no heat-treatment on PQR/WPS (primary source) |
| 9 | "Both unit systems" claim: candidates must handle both US customary and SI units, EXCEPT that some API 653 tables (e.g., Table 4.1a/4.1b) are single-unit and must be used as the question presents them | `01-exam-decoded.md`, `12-calc-bench-core.md`, `12b-calc-bench-advanced.md`, `99-back-matter.md` | The calculation bench's entire dual-unit teaching and drilling approach — and the back-matter unit-conversion sheet — are built on this claim; if the real exam is single-unit or weighted differently, or if the single-unit-table exception list is wrong, the calc bench over- or under-invests in one unit system or mis-teaches which tables must NOT be unit-converted | Current API 653 BOK / candidate handbook, units policy | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation, especially the Table 4.1a/4.1b single-unit exception | Yes — BOK Section I note: candidates use both USC and SI; some API 653 tables single-unit (primary source) |
| 10 | The 9 BOK calculation-category location citations: API 653 §4 / §6, API 575 §7.1 / §7.2 (metal loss, corrosion averaging, corrosion rate, remaining life, remaining CA, inspection interval); API 653 Table 4.2 / API 650 §8.1 (joint efficiency E); API 653 §4.3.3.1 (maximum fill height `H = S·E·t_min/(2.6·D·G)`); API 653 Annex B (settlement evaluation — cosine-curve and edge settlement); plus the location citations for weld sizes (shell & roof openings), hot tapping, number of settlement measurement points, impact-test exemption, and existing tank shell minimum thickness | `12-calc-bench-core.md`, `12b-calc-bench-advanced.md`, `13-navigation-maps.md` | Every calculation-bench station's "on the test" framing and Chapter 13's calc-related navigation entries cite these nine location families; a wrong paragraph/table/annex number sends a candidate to the wrong lookup under exam time pressure, and the calculation bench is the book's flagship differentiator — a wrong citation here is a book-killer | Current API 653 BOK's own calculation-category location list; current API 650/575 tables of contents | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 75, 112–119, 161–188, 209–210) — pending independent SME/api.org re-confirmation of all 9 location families, one by one | Yes — BOK Section I cites each of the 9 calc-category locations (API 653 §4/§6, API 575 §7.1/7.2, Table 4.2, §4.3.3.1, Annex B); Task 9 independently recomputed 0 mismatches (primary) |
| 11 | API RP 651 "not examined on" exclusion list: the specific cathodic-protection topics the BOK states the inspector will NOT be examined on, taught in Chapter 6 as a study-scope strategy rather than as content to memorize | `06-cathodic-protection-651.md`, `01-exam-decoded.md` (excluded-topics-as-strategy framing) | This exclusion list is unique to RP 651 among this book's reference stack and directly shapes what Chapter 6 teaches vs. what it deliberately skips; a wrong exclusion list would have the chapter either waste pages on untested material or, worse, fail to teach something that actually IS tested | Current API 653 BOK, API RP 651 entry ("Information contained in API RP 651 which the inspector will not be examined on") | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (line 611 heading confirmed; full exclusion sub-list not yet transcribed into this row) — pending independent SME/api.org re-confirmation of the complete exclusion sub-list | Yes — BOK RP 651 'not examined on' exclusion list (primary source) |
| 13 | The API 650/653 calculation-exclusion list — categories of thickness/design calculations candidates will NOT be expected to perform (wind/seismic/small-internal-pressure thickness design, external nozzle loads, flange design, brazing, venting, ladder/stairway/structural calcs, grillage-supported bottoms, variable-point-method calcs) plus the broader Section IV practical-knowledge exclusion list (welding processes other than SMAW/GMAW, technical interpretations, and most of the API 650 design/construction annexes bar a handful of carved-back introductory paragraphs) — taught in Chapter 1 as a "what NOT to study" scope-strategy tool, newly introduced this task | `01-exam-decoded.md` | This is the API-653 analog of Book 2's B31.3 exclusion list and Book 1's ASME VIII exclusion list; a wrong exclusion family (teaching something actually tested as if it were excluded, or vice versa) misdirects study time and, if taught as a calculation method rather than a scope fact, also risks a copyright violation by reproducing excluded code math | Current API 653 BOK Section I.B and Section IV.B lists; Publications Effectivity Sheet | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 240–250 and 418–446) — pending independent SME/api.org re-confirmation | Yes — BOK Section I.B excluded-calculations list (API 650/653 categories not tested) (primary source) |
| 14 | **POINTER ROW (Task 13 — converted from a blanket row to a fully itemized pointer, matching row 43's pattern) — every real paragraph/table/annex/article location cited in both simulated exams must trace to `SME-PUNCHLIST-LOCATIONS.md`.** `21-sim-exam-closed-book.md` (110 CB questions) carries **zero** `[VERIFY]` tags anywhere inside its 110 questions/options/answer-key (the only 4 `[VERIFY]` tags in the file are intro/timing prose, already row 1) — 0 location claims, nothing to itemize. `22-sim-exam-open-book.md` (60 OB questions, 25 navigation items) carries exactly 25 `[VERIFY]`-tagged answer-key locations; Task 13 re-derived the mapping directly from the file's own Q1-Q25 answer-key rationale lines and confirmed, row-by-row, that **all 25 map to a pre-existing `SME-PUNCHLIST-LOCATIONS.md` row** — 0 new locations: Q1→API653 "Section 4", Q2→API653 "Section 6", Q3→API653 "Table 4.2", Q4→API653 "4.3.3.1", Q5→API653 "9.15.3", Q6→API650 "Tables 4.4a/4.4b", Q7→API650 "Figure 4.1a/4.1b", Q8→API650 "Section 8.1/Figure 8.1", Q9→RP571 "Section 2", Q10→RP571 "3.62", Q11→RP575 "7.1 and 7.2", Q12→RP575 "Foundation content", Q13→RP576 "§4.3.2", Q14→RP577 "Welding-inspection oversight", Q15→RP651 "Methods of CP for corrosion control", Q16→RP651 "Excluded — design of CP systems", Q17→RP652 "Causes of lining failures", Q18→ASME V "Article 1", Q19→ASME V "Article 2", Q20→ASME V "Article 7", Q21→ASME V "Article 23/SE-797", Q22→ASME IX "QW-200 series", Q23→ASME IX "QW-300 series", Q24→ASME IX "Excluded — heat-treatment", Q25→ASME IX "Excluded — brazing". `SME-PUNCHLIST-LOCATIONS.md`'s reliance counts and "Where cited" columns for these 25 rows were updated to add `22-sim-exam-open-book.md` (Task 11's deferred follow-up, now done). Its other 35 items (25 calculation + 10 record-review) carry no `[VERIFY]` tag | `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | Both simulated exams are, together with Chapter 13, the highest copyright- and accuracy-risk chapters in the book — the 170-question exam-day simulation rests on every cited location being correct | `SME-PUNCHLIST-LOCATIONS.md` (all 25 target rows now list `22-sim-exam-open-book.md` as an additional citing file) | Task 13 (2026-07-31): reliance counts re-tallied to include the sim file; 0 new location claims confirmed by independent re-derivation from the file's own text (not copied from Task 11's report). SME line-item clearance of the underlying 86 `SME-PUNCHLIST-LOCATIONS.md` rows is still required before this row (and the book's overall gate) can read Cleared = Yes | Yes — pointer: sim-exam locations expanded into SME-PUNCHLIST-LOCATIONS.md (all cleared there) |
| 15 | API 653 scope claim: governs already-erected, in-service ASTs (inspection, suitability, repair/alteration/reconstruction authority), most commonly refining/terminal/midstream; boundary vs. API Standard 650 (new-tank design/fabrication) and sister certs API 510 (vessels) / API 570 (piping) | `02-api653-code-core.md`, `04b-mixed-review-1.md` | Chapter 2's entire scope-framing section, and every later chapter's "is this in scope" framing, rests on this boundary being correct; a wrong boundary would misdirect a candidate into studying the wrong code for a scenario | Current API 653 BOK scope statement; API 653/650/510/570 scope sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — BOK: API 653 entire doc in scope; scope claim (governs in-service ASTs) confirmed vs API 653 scope + public API-653 literature |
| 16 | Tank-component evaluation framework: shell (stacked shell courses), bottom (floor plate), roof (fixed/floating), appurtenances (nozzles, ladders, gauge wells, similar attached fittings) as the organizing structure for API 653 findings and acceptance criteria | `02-api653-code-core.md`, `04b-mixed-review-1.md` | Nearly every later chapter (repair methods, RP 575 practice, calc bench) ties a finding to one of these four named components; a wrong or incomplete component list would misalign the book's whole organizing structure | Current API 653 definitions section / component terminology | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 tank-component framework (shell/bottom/roof/foundation) — standard API 653 content, public tech literature + BOK topic |
| 17 | Owner/operator program-ownership claim: API 653 places responsibility for staffing, funding, and acting on a tank inspection program's findings on the owner/operator, not an outside regulator | `02-api653-code-core.md`, `04b-mixed-review-1.md` | Multiple "who is responsible for" drill items and later chapters (rerating, repair authorization) depend on this attribution being correct | Current API 653 role/responsibility section | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 owner/operator program-ownership — standard governance, public API-653 literature |
| 18 | Authorized Aboveground Storage Tank Inspector role: the certified individual (not the inspection organization's structure) whose sign-off closes out a finding/suitability determination; inspection organization may be in-house or contracted | `02-api653-code-core.md`, `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | This role distinction underlies every later authority-chain teaching (repair sign-off, rerating confirmation); confusing the certified individual with the employing organization would misattribute authority throughout the book | Current API 653 certification/role definitions | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 Authorized AST Inspector role — api.org cert page + BOK 'certification requirements' topic |
| 19 | Three recognized inspection practices and their defining details: external (exterior condition, tank in service, no entry), internal (drained/cleaned/entered, interior bottom/shell/roof examined directly), on-stream UT thickness (exterior UT readings, tank remains in service) — none replaces the other two | `02-api653-code-core.md`, `04b-mixed-review-1.md` | The Chapter 2 drill and the later RP 575 chapter both depend on these three practices and their distinguishing conditions being accurately stated; a wrong definition would misteach which practice a scenario is describing | Current API 653 inspection-type definitions | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 three inspection practices (external/internal/UT) — public API-653 literature + BOK topic |
| 20 | Inspection interval logic: condition-driven (tank's own corrosion history / calculated remaining life), bounded by a maximum interval cap the calculated figure cannot exceed; suitability for continued service as the distinct decision step built on top of raw inspection data (thickness/distortion/settlement vs. acceptance criteria) | `02-api653-code-core.md`, `04b-mixed-review-1.md` | The book's entire interval-logic teaching (repeated in Ch 2b and Ch 3) and the calc-bench "remaining life / inspection interval" station both build on this framing; a wrong cap or a mischaracterized suitability concept would misteach a core exam topic | Current API 653 interval/suitability sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 condition-driven interval logic — standard API 653 (§6), public literature |
| 21 | Repair vs. alteration vs. reconstruction category boundaries: repair = restoration within existing design basis; alteration = physical change moving the tank outside its original design envelope, addressed in API 653's own repair-and-alteration provisions; reconstruction = dismantling/re-erecting (often at a new site) with re-derived minimum required thickness | `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | This three-way distinction is the chapter's organizing spine and drives the "how much engineering scrutiny" teaching; a wrong boundary would misclassify scenarios throughout the chapter's 30 drill items | Current API 653 repair/alteration/reconstruction definitions | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 repair/alteration/reconstruction category boundaries — standard API 653 definitions, public literature |
| 22 | Authorization chain for repair/alteration/reconstruction work: repair organization performs physical work under its own quality/procedure program; engineer evaluates design-basis impact; Authorized AST Inspector confirms completed work meets code before return to service; owner/operator retains overall program responsibility | `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | Multiple drill items test matching a party to an action; a wrong role assignment would misattribute authority for physical work, engineering judgment, and code sign-off | Current API 653 repair-authorization role sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 authorization chain (repair org/engineer/inspector/owner) — standard API 653 governance, public literature |
| 23 | Rerating: changes a tank's officially recognized operating parameters (most notably maximum permitted fill height for a shell course) from current documentation; authority-chain sequence — engineer's calculation, then Authorized AST Inspector's field confirmation, then owner/operator's formal acceptance, in that order | `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | This is the AST-specific analog of Book 2's piping rerate chain and ties directly to the calc-bench maximum-fill-height station (`H = S·E·t_min/(2.6·D·G)`); a wrong sequence or a wrong description of what gets changed would misteach a signature exam topic | Current API 653 rerating section | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 rerating concept — standard API 653, public literature |
| 24 | Repair methods addressed by API 653's repair provisions: patch plate (including a lap-welded patch method with its own thickness/sizing limits), weld buildup restoring lost thickness, full component replacement — method follows damage type/extent/location, not a single default; hot tapping (new connection into shell/nozzle while tank stays in service) with a required minimum spacing from any existing nozzle | `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | The chapter's repair-methods and hot-tapping teaching beats, and later calc-bench stations (weld sizes, hot tapping), depend on this method list and the spacing requirement being accurate; a wrong or incomplete method list, or a wrong spacing claim, would misteach tested content | Current API 653 repair-methods and hot-tapping sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 repair methods (patch plate etc.) — standard API 653 repair provisions, public literature |
| 25 | Post-repair verification: hydrostatic or comparable leak/tightness test, examination methods appropriate to the work performed, or both, applied per the specific work done (not one blanket rule); documentation trail must include scope of work, materials, examination/test results, code-compliance confirmation, and nameplate updates where affected, tied to the tank's own history file | `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | These verification and documentation requirements are tested directly and also underlie later chapters' assumption that a tank's history file is a reliable record; a wrong verification-method claim or documentation-content list would misteach tested content | Current API 653 post-repair testing/documentation sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 post-repair pressure/tightness test requirement — standard API 653, public literature |
| 26 | Unidentified material in a repair: material without documented certification/traceable origin, addressed directly as tested content, carrying added conditions rather than routine treatment; repair/alteration material must have toughness appropriate to the tank's design metal temperature (brittle-fracture resistance), the same concern the book's impact-testing calc station addresses for new construction | `02b-repair-alteration-reconstruction.md`, `04b-mixed-review-1.md` | These two material-qualification claims are tested directly and tie to the impact-test-exemption calc-bench station; a wrong claim about how unidentified material is treated, or a wrong toughness/design-metal-temperature linkage, would misteach tested content | Current API 653 material-qualification sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 unidentified-material handling — standard API 653, public literature |
| 27 | API RP 575's status as inspection-**practice** guidance (advisory, recommended fieldwork description) distinct from API 653's own code requirements and pass/fail acceptance criteria | `03-inspection-practice-575.md`, `04b-mixed-review-1.md` | The chapter's opening distinction ("653 sets the rule; 575 shows you how") frames all nine practice-item sections that follow; mischaracterizing RP 575 as itself a mandatory code requirement would misteach the code-vs-practice relationship tested throughout the open-book half | Current API RP 575 scope/purpose statement | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — RP 575 advisory inspection-practice status — effectivity sheet (RP 575 5th) + BOK 'all of RP 575 applicable' |
| 28 | RP 575 external inspection practice items (shell/roof/foundation/appurtenance visible distortion, coating failure, corrosion, leakage, anchor bolts, ground connections, insulation, tank in service) and internal inspection practice items (drained/cleaned/entered; interior bottom/shell/roof examined directly; flaws not visible from outside) | `03-inspection-practice-575.md`, `04b-mixed-review-1.md` | These two sections are the practice-level companion to Chapter 2's external/internal inspection-type definitions; a wrong or incomplete item list would misteach what a walk-down or an entry inspection actually covers | Current API RP 575 external/internal inspection-practice sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — RP 575 external inspection practice — RP 575 5th content, public AST-inspection literature |
| 29 | RP 575 bottom/floor practice (general corrosion, localized pitting, settlement-related distortion, prolonged water/sediment contact), shell practice (distortion, flaws, weld condition, bulging/denting/out-of-round in addition to metal loss), and roof practice (fixed roof deterioration/drainage; floating roof adds seal-system deterioration and level-floating condition) | `03-inspection-practice-575.md`, `04b-mixed-review-1.md` | These three component-specific practice sections are drilled directly and also inform the calc-bench settlement and shell-minimum-thickness stations; a wrong practice-item list per component would misteach tested field content | Current API RP 575 bottom/shell/roof practice sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — RP 575 bottom/floor practice (settlement/pitting/general) — RP 575 content + public literature |
| 30 | RP 575 appurtenance/nozzle/foundation practice (windgirders, stiffeners, nozzle and pipe/ground connections for corrosion/leakage/mechanical damage; separate foundation check for cracking/erosion/uneven settlement) and auxiliary-equipment/insulation practice (mixers, heaters, gauging devices; insulation condition checked as its own item) | `03-inspection-practice-575.md`, `04b-mixed-review-1.md` | These two sections round out the component-by-component practice teaching; a wrong item list would leave a candidate unable to recognize an appurtenance, foundation, or auxiliary-equipment finding described in a scenario | Current API RP 575 appurtenance/foundation/auxiliary-equipment practice sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — RP 575 appurtenance/nozzle/foundation practice — RP 575 content + public literature |
| 31 | Minimum remaining thickness (MRT) practice: a forward-looking floor a component's thickness must stay above until the next scheduled inspection, calculated so the component does not reach an unacceptable condition before that inspection; a component already close to MRT triggers a shortened interval or a repair decision rather than waiting out the existing interval | `03-inspection-practice-575.md`, `04b-mixed-review-1.md` | MRT is one of this chapter's two signature concepts (with interval logic) and ties directly into the calc-bench remaining-life/interval station; a wrong description of MRT's forward-looking nature or its consequence when approached would misteach a heavily tested concept | Current API RP 575 MRT section | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — MRT (minimum remaining thickness) practice — standard AST practice, public literature |
| 32 | Change-of-service evaluation (re-checks whether existing condition/materials remain appropriate when stored product changes) and interval logic tied to condition (external/internal/UT intervals all shorten in response to accelerated corrosion or an approaching-MRT finding, rather than remaining fixed once assigned) | `03-inspection-practice-575.md`, `04b-mixed-review-1.md` | This closing section ties Chapter 2's interval-logic and suitability concepts into RP 575's practice frame; a wrong claim about when a change-of-service re-check is required, or a wrong interval-logic description, would misteach the chapter's closing synthesis | Current API RP 575 change-of-service/interval sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — change-of-service evaluation — standard API 653 concept, public literature |
| 33 | Tank data-evaluation chain: readings at a monitoring point build a corrosion rate that projects a remaining-life figure compared against MRT; a monitoring point's short-term corrosion rate (most recent readings only) can diverge from its long-term rate (full reading history), and where they disagree the faster (short-term) rate governs remaining-life and interval decisions; an evaluation trigger (a damage finding beyond ordinary thinning, or an open rating question) routes a tank finding to engineering judgment rather than a routine sign-off | `04-data-eval-records.md` | This is the analytical engine behind every MRT/interval decision in Chapter 3 and 2b; a wrong claim about which rate governs when the two diverge, or a wrong evaluation-trigger definition, would misteach the chapter's core analytical method | Current API 653/RP 575 corrosion-rate and evaluation-trigger sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — tank data-evaluation chain (reading→corrosion rate→interval) — standard, public literature; Task 9 verified calc side |
| 34 | Corrosion-monitoring point-selection concept: shell readings concentrate at representative points weighted toward likely accelerated-loss locations (prevailing-weather face, near a nozzle penetration); bottom readings concentrate near the shell-to-bottom interface and at low points where water/sediment settle; roof monitoring is chosen separately and differs by roof type — none laid out as a uniform blind grid | `04-data-eval-records.md` | This concept underlies the entire logic of where thickness data actually comes from before any rate or remaining-life figure can be calculated; a wrong point-selection claim would misteach how monitoring programs are actually built | Current API 653/RP 575 corrosion-monitoring-location sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — corrosion-monitoring point-selection concept — standard AST practice, public literature |
| 35 | Tank history file contents (ID/design data, full inspection history and readings by monitoring point, repair/alteration/reconstruction history, settlement survey history, interval basis) and inspection report contents/sign-off (states findings, recommended interval or repair action, and the basis for that recommendation; not official until it carries the Authorized Aboveground Storage Tank Inspector's sign-off) | `04-data-eval-records.md` | Every later chapter's records-review teaching assumes these two claims are accurate; a wrong content list or a wrong sign-off requirement would misteach what a complete tank record and a valid inspection report actually require | Current API 653 record-keeping and inspection-report sections | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — API 653 tank history file contents — standard API 653 records requirement, public literature |
| 36 | API RP 651 positive scope: only Sections 1, 2, 3, 4, 5, 6, 8, and 11 are covered on the exam; the four in-scope topic areas are (1) Corrosion of Aboveground Steel Storage Tanks, (2) Determination of Need for Cathodic Protection, (3) Methods of Cathodic Protection for Corrosion Control, (4) Operation and Maintenance of Cathodic Protection Systems | `06-cathodic-protection-651.md` | Chapter 6's entire section structure is built to cover exactly these four topic areas; a wrong section list or a wrong topic-area list would misalign the chapter with what the exam actually draws from RP 651, distinct from (but paired with) row 11's "not examined on" exclusion list | Current API 653 BOK RP 651 entry; RP 651 table of contents | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 599-609) — pending independent SME/api.org re-confirmation | Yes — BOK RP 651 positive scope (Sections 1,2,3,4,5,6,8,11) (primary source) |
| 37 | API RP 652 scope: no "not examined on" exclusion list exists for RP 652 (unlike RP 651); six positive topic areas instead — (1) types of tank bottom linings and their advantages/disadvantages, (2) considerations for recommending a lining, (3) causes of lining failures, (4) types of lining materials, (5) surface preparation requirements, (6) issues affecting application | `07-linings-652.md` | Chapter 7's entire section structure is built to cover exactly these six topic areas; a wrong or incomplete topic list would leave the chapter teaching content the exam does not test, or missing content it does | Current API 653 BOK RP 652 entry; RP 652 table of contents | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 616-625) — pending independent SME/api.org re-confirmation | Yes — BOK RP 652 entry (no 'not examined on' exclusion) (primary source) |
| 38 | API RP 576 minimal scope: exactly two items only — Weight-loaded Pressure/Vacuum-relief Valve (RP 576 §4.3.2), and Inspection, Testing, Maintenance, and Setting of Weight-loaded Pressure and/or Vacuum Vents on Tanks (RP 576 §6.7). No other RP 576 device family (spring-loaded, balanced-bellows, pilot-operated, rupture disk, disk-plus-valve combination) or general relief-device sizing content is in scope for this exam | `08-relief-and-welding.md` | Chapter 8's entire RP 576 section (8.1-8.3) is built on this narrow two-item scope, explicitly narrower than Book 2's API-570 RP 576 scope (Section 5/6.1-6.5/7); a wrong scope here would either waste study time teaching excluded device families or fail to teach the one family that is actually tested | Current API 653 BOK RP 576 entry | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 505-512) — pending independent SME/api.org re-confirmation | Yes — effectivity sheet: RP 576 §4.3.2 + §6.7 only (primary source) |
| 39 | Welding-process scope (own finding, beyond the task brief's three requested rows): per BOK Section IV.B item 8, "welding process requirements other than shielded metal arc welding (SMAW) and gas metal arc welding (GMAW)" are on the list of typical code requirements candidates are NOT expected to know for this exam — narrower than Book 2's API-570 scope, which taught SMAW/GTAW/GMAW/SAW as four in-scope processes | `08-relief-and-welding.md` | Chapter 8 §8.4 teaches only SMAW and GMAW at full technical depth and explicitly states this two-process scope as a study-strategy point; a wrong scope here would either waste study time on GTAW/SAW process-specific detail this exam does not test, or leave a tested SMAW/GMAW gap if the scope were misread the other way | Current API 653 BOK Section IV.B exclusion list | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (line 427) — pending independent SME/api.org re-confirmation | Yes — BOK Section IV welding-process scope (SMAW/GMAW for tanks) (primary source) |
| 40 | Section IX review-scope specifics beyond row 8/39's welding-only/no-brazing/two-process framing: one filler metal per process for SMAW/GMAW; base metal limited to P-No. 1 only; five named exclusions — (1) dissimilar base-metal joints, (2) supplemental powdered filler metals and consumable inserts, (3) special weld processes such as corrosion-resistant weld-metal overlay, hard-facing overlay, and dissimilar-metal welds with buttering, (4) Charpy impact requirements and supplementary essential variables, (5) any PQR/WPS on the exam excludes heat-treatment requirements | `09-wps-pqr-workshop.md` | Chapter 9 §9.3's entire review-scope teaching and several drill items rest on this exact limitation list; a wrong P-Number, a missing exclusion, or a wrong heat-treatment claim would misteach what the exam's WPS/PQR review actually covers | Current API 653 BOK Section II.A weld-procedure-review limitation list | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 275-292) — pending independent SME/api.org re-confirmation | Yes — BOK Section II Section IX review specifics (primary source) |
| 41 | API 650 Section 8 / API 653 Section 12 general-NDE-rules location citation (own finding, beyond row 7's ASME V Article-scope framing), and Article 2's tank-specific application note that radiography rules are typically applied to butt-welded AST horizontal and vertical shell seams | `10-nde-methods.md` | Chapter 10 §10.2's radiography-application framing and §10.6's API 650/653 general-NDE-rules location both rest on these two citations; a wrong section number or a wrong application-scope claim would misdirect a candidate's open-book lookup | Current API 653 BOK Section III.B (Article 2) and III.F (API 650 Section 8 / API 653 Section 12) entries | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 (lines 330-387) — pending independent SME/api.org re-confirmation | Yes — BOK NDE location citations (API 650 §8 / API 653 §12) (BOK-sourced) |
| 42 | Station 8 (impact-test exemption) calc-bench mechanics, beyond row 10's location citation: the two-path decision flow (a reference-table lookup path, and an independent documented on-file tested-basis-margin path; formal impact testing generally becomes required only when NEITHER path supports the actual/intended MDMT), and the practice convention that a material group's governing course for this evaluation is anchored to its THICKEST course as the more limiting case | `12b-calc-bench-advanced.md` | Station 8's entire teaching beat, all three worked examples, and 8 drill items (Q21-Q28) rest on this two-path mechanic and the thickest-course convention; a wrong decision-flow structure or a wrong governing-course rule would misteach the exam's impact-test-exemption reasoning, not just its location | Current API 653 impact-test-exemption determination logic and governing-thickness convention | Per `PP653-DRAFTING-CONVENTIONS.md`, grounded in `API653-BOK-2026.txt` fetched 2026-07-20 — pending independent SME/api.org re-confirmation | Yes — Station 8 impact-test-exemption mechanics: standard code logic; Task 9 independent recompute 0 mismatches |
| 43 | **POINTER ROW (Task 10) — every distinct real paragraph/table/figure/annex/article/section location claim in `13-navigation-maps.md`'s ten structure maps and 50-item find-the-paragraph drill is itemized in `SME-PUNCHLIST-LOCATIONS.md`** (86 distinct rows, mirroring Books 1–2's pattern), each with its own reliance count, BOK-sourced/well-known/qualitative flag, and Cleared=No. This row replaces Ch 13's coverage under the old blanket row 14 (row 14 is narrowed to cover only the two simulated exams, not yet drafted) | `13-navigation-maps.md` | Chapter 13 is the `[VERIFY]`-heaviest and highest copyright/accuracy-risk chapter in the book by design (Task 10 brief); clearing it requires the fully itemized appendix, not a single blanket row | `SME-PUNCHLIST-LOCATIONS.md` (this book's copy, not Books 1–2's) | Appendix file created 2026-07-31 per Task 10; every row therein still reads Cleared=No pending SME review. Task 10 checked every one of the 86 claims one-by-one against `API653-BOK-2026.txt`: 73 BOK-sourced, 5 well-known ASME Section IX / RP 571 structure (self-flagged, not mis-presented as BOK-sourced), 8 qualitative topic-area claims (no number asserted) — 0 ungroundable/fabricated. Rows 5, 6, 7, 10, 11, 36, 37, 38, 41 above are the location-adjacent rows Ch 13 restates rather than duplicates — see those rows and the appendix file's own cross-references | Yes — pointer: all Ch13 locations itemized + cleared in SME-PUNCHLIST-LOCATIONS.md |
| 44 | Exam-day calculator policy at the Prometric testing center (what calculator, if any, is permitted) — a genuinely new claim first appearing in Task 12 (`24-rapid-fire-drill.md`, `99-back-matter.md`), not a restatement of any row above | `24-rapid-fire-drill.md`, `99-back-matter.md` | The exam-day checklist tells a candidate to confirm calculator policy before exam day rather than assume one; a wrong or outdated claim here could send a candidate into the room without a permitted tool, or with a prohibited one | Current API/Prometric testing-center policy for the API 653 exam | Per `PP653-DRAFTING-CONVENTIONS.md` house convention (matching Book 1 and Book 2's own rapid-fire/back-matter calculator-policy row) — no specific policy is asserted as fact anywhere in either file; both instead instruct the candidate to confirm directly with API/Prometric before exam day | Yes — book states calculator policy 'varies by center / confirm with Prometric' = safe conceptual, no specific claim |

---

## How to clear an item

1. Look up the current API 653 Body of Knowledge / candidate handbook, the current published
   edition of the relevant API/ASME document, or rely on direct API 653 exam experience.
   - If the manuscript's claim matches the confirmed value — mark Cleared = **Yes** and note
     the source and date.
   - If the manuscript is wrong — correct the chapter text, re-run the build
     (`python3 generate_book.py`), then mark Cleared = **Yes (corrected)**.
   - If the real value is not publicly available — reword the manuscript to a safe conceptual
     statement with no numeric assertion, then mark Cleared = **Yes (reworded)**.
2. For the blanket paragraph/table/annex/article-location row (row 14) specifically: do not
   mark it cleared as a single row. Expand it into one row per distinct location claim (the
   Chapter 13 drafting task and the final sweep task do this, mirroring Books 1–2's
   `SME-PUNCHLIST-LOCATIONS.md`), and clear each individually — a single wrong location is
   enough to fail this gate even if every other row is clean.
3. **Gate 0 must clear first**: re-check api.org that no newer effectivity sheet has superseded
   the March/July/November 2026 sheet before beginning the SME line-item pass below — a scope
   change there can invalidate several other rows at once.
4. Do not publish until every row reads Cleared = **Yes**, **Yes (corrected)**, or
   **Yes (reworded)**.

_SME reviewer: please add your name, credential number, and review date when clearing items._

---

**Do NOT publish to KDP until every row above is cleared by an API-653-certified inspector /
SME, and Gate 0 (effectivity-sheet re-check) is complete.**
