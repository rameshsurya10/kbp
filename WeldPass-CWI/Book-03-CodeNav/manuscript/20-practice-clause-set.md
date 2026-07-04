<!-- drafting-notes
Ch 20: WeldPass Practice Clause Set, Rev. A — the book's ORIGINAL, fictitious miniature
welding code, built so a reader without a real code copy can still rehearse the physical
lookup motion (find-the-location under a clock). This is a REFERENCE section: no drill,
no MCQs, no answer key of its own.

COPYRIGHT: every clause title, table, figure description, and numeric value in this
chapter is invented for this book. Nothing here is copied or paraphrased from AWS D1.1,
API 1104, ASME, A2.4, A3.0, or any other real standard. The disclaimer required by the
task brief appears in the opening section (20.0) in-text, not just in this comment.

[VERIFY] tags are NOT used in this chapter. Every clause/table/figure/annex location and
every value below is invented by construction and carries no real-world uncertainty —
per BOOK3-DRAFTING-CONVENTIONS.md, [VERIFY] marks only unconfirmed REAL facts, and
Practice-Clause-Set content is explicitly exempted.

RECONCILIATION NOTE: Chapter 12 (D1.1 drills, Block 5, Q45-Q55) and Chapter 15 (API 1104
drills, Block 5, Q41-Q50) were drafted before this chapter existed. Both chapters'
drafting-notes independently pre-committed to the same skeleton this chapter builds:
Section 1 Scope/General, Section 2 Definitions, Section 3 Design (Figure 3.1 prequalified
joint detail), Section 4 Qualification (Table 4.2 preheat, Subsection 4.5 essential-
variable ranges), Section 5 Fabrication (Table 5.1 minimum fillet size), Section 6
Inspection/Acceptance (Table 6.1 visual, Table 6.2 UT, Subsection 6.4 RT for a
qualification test weld), Annex I (informative, sample inspection report form), Annex N
(normative, alternate preheat method). This chapter was built to match that skeleton
exactly, location-for-location. Cross-checked against every "(Practice Clause Set)"
stem and key line in both chapters (via docs/superpowers/sdd equivalent
practice-set-references.md extraction) on the date this chapter was drafted: all 21
referenced locations (11 in Ch 12, 10 in Ch 15) exist below and hold the value each
drill's key already asserts. NO edits to Ch 12 or Ch 15 were required — both chapters'
Block 5 content was already internally consistent with each other and with the skeleton
built here. Question counts (Ch12=55, Ch15=50) and answer-letter balance are therefore
unchanged.

This file's end-of-file VALUES-INDEX comment is the single source of truth for every
"(Practice Clause Set)"-tagged item in this book, including any future sim-exam items.

Comment stripped at build.
-->

\newpage

# Chapter 20 · WeldPass Practice Clause Set, Rev. A

## 20.0 What This Chapter Is — and Is Not

The WeldPass Practice Clause Set (Rev. A) is a teaching fiction created for this book. It
is **not AWS D1.1, not API 1104, and not any real code or standard** — no section title,
clause number, table, figure, or value on the following pages is copied or paraphrased
from a real welding code. Every number below was invented for WeldPass and shaped to be
easy to teach, easy to remember, and easy to mis-key on purpose where a trap is useful.

Chapters 5 (universal lookup method), 10-11 (D1.1), and 13-14 (API 1104) taught you how a
real code is organized and how to move through one under a clock. This chapter exists for
one narrower purpose: if you are working through the timed drills in Chapter 12 or Chapter
15 and do not yet have your own code book in hand, the items tagged **(Practice Clause
Set)** in those chapters' final drill blocks let you rehearse the physical find-the-
location motion against *this* invented structure instead of standing idle. The moment you
have a real code copy, drill against Chapters 10-11 and 13-14 instead — this chapter is a
stand-in for the motion, not a substitute for either real code's content.

**The rule for the real exam:** the skill is the motion — scope check, then definitions if
a term is unclear, then the right numbered section, then the right table or figure inside
it, then confirm the value belongs to the scenario's stated condition before reading it.
Practice that motion here. Do not memorize a single number in this chapter as if it were a
real acceptance limit — none of them are.

---

## 20.1 Section 1 — Scope and General

Section 1 states what the Practice Clause Set covers before any other lookup applies, the
same role Clause 1 plays in the D1.1 track and Section 1 plays in the API 1104 track.

The Practice Clause Set covers shielded metal arc, gas metal arc, flux-cored arc, and
submerged arc welding of carbon-steel and low-alloy steel plate, for groove and fillet
welds joining plate members. It sorts covered base metal into three invented groups used
throughout the rest of this chapter:

| Group | Definition (this chapter only) |
|-------|-------------------------------|
| **Group I** | Lower carbon-equivalent carbon steel. |
| **Group II** | Higher carbon-equivalent carbon steel and low-alloy steel. |
| **Group III** | Higher-strength low-alloy steel, treated as the most crack-sensitive group in this chapter. |

Group letters and their exact carbon-equivalent boundaries exist only in this book — they
are not a real code's steel groupings, and you will not see "Group I/II/III" used this way
on the actual exam. Where a scenario tagged (Practice Clause Set) doesn't state a group,
default to Group II (the middle group) and note that assumption, mirroring the general
column-selection caution taught in Chapter 5.

**memory hook.** **Section 1 answers "does this even apply?" before any table answers "how much?"**

---

## 20.2 Section 2 — Definitions

Section 2 is the dedicated definitions clause — the lookup target whenever a scenario uses
a Practice-Clause-Set term you have not seen defined anywhere else in this chapter.

A short sample of terms Section 2 defines for this chapter's purposes:

- **Qualification test weld** — a weld made solely to qualify a welder or a procedure, not
  a weld that ends up in the finished structure.
- **Production weld** — a weld made as part of the actual structure being fabricated.
- **Essential variable** — a welding condition (amperage, travel speed, position, thickness
  range, and similar) that, if changed beyond a stated range, requires re-qualification.
- **Normative annex** — an annex whose content is binding, exactly as if it were printed in
  a numbered section.
- **Informative annex** — an annex provided for reference or example only, with no binding
  force.

---

## 20.3 Section 3 — Design

Section 3 covers joint design for the Practice Clause Set, including the one prequalified
joint detail this chapter provides.

**Figure 3.1 — Prequalified Groove Joint Detail.** Figure 3.1 shows the Practice Clause
Set's single prequalified groove joint: a double-vee groove butt joint between two plate
members of equal thickness. Each side of the vee is drawn at a 55-degree included angle
from the joint centerline, meeting at a 3/32 in (0.094 in) root face with a 1/8 in
(0.125 in) root opening. No backing is required or shown for this detail; the joint is
drawn as welded from both sides, matching the double-vee geometry. This is the only
prequalified joint detail figure in the Practice Clause Set — a scenario describing any
other groove geometry falls outside prequalification and would require its own
qualification test in a real code's design track, though that branch is outside this
invented chapter's scope.

---

## 20.4 Section 4 — Qualification

Section 4 covers qualifying a welding procedure and confirming a welder's completed test
result, and is the home of two of this chapter's most-cited items.

**4.1-4.4 (summary).** These subsections cover procedure qualification test setup,
required essential variables by process, and the destructive and nondestructive tests a
qualification test weld must pass before the procedure or welder is considered qualified.
No table numbers under 4.1-4.4 are cited by any drill in this book; they exist here only to
keep Section 4's shape realistic.

**Table 4.2 — Minimum Preheat and Interpass Temperature.** Table 4.2 gives the minimum
preheat and interpass temperature by base metal group (Section 1) and base metal
thickness, for a standard groove or fillet weld made under this chapter's rules.

| Base metal group | Thickness ≤ 1/2 in | Thickness > 1/2 in to 1 in | Thickness > 1 in |
|-------------------|--------------------|-----------------------------|--------------------|
| Group I | No preheat required (50°F / 10°C minimum ambient) | 100°F (38°C) | 175°F (79°C) |
| Group II | 100°F (38°C) | 175°F (79°C) | 250°F (121°C) |
| Group III | 175°F (79°C) | 250°F (121°C) | 325°F (163°C) |

**how to read this table.** Confirm the base metal group first (Section 1), then the
thickness column, then read the cell where they cross. A scenario that gives a thickness
but not a group defaults to Group II per Section 1's stated default.

**4.5 — Essential-Variable Ranges.** Subsection 4.5 is where a welder's completed
qualification test result is checked against the range of conditions that single test now
qualifies the welder for. The Practice Clause Set states this range as a simple multiplier
of the test coupon's own thickness: a welder qualifies to weld production thicknesses from
one-half the tested coupon thickness up to twice the tested coupon thickness, and the
qualified amperage range is the amperage recorded on the test weld, plus or minus 15
percent. Any production weld condition falling outside either range is outside that
welder's qualification and requires a new or extended test.

---

## 20.5 Section 5 — Fabrication

Section 5 covers fit-up, workmanship, and minimum sizing requirements applied during
actual construction, including the chapter's minimum fillet weld size table.

**Table 5.1 — Minimum Fillet Weld Size.** Table 5.1 gives the smallest fillet weld leg
size permitted for the thicker of the two base metal parts being joined, regardless of
base metal group.

| Thickness of thicker part joined | Minimum fillet leg size |
|-----------------------------------|--------------------------|
| ≤ 1/4 in | 1/8 in |
| > 1/4 in to 1/2 in | 3/16 in |
| > 1/2 in to 3/4 in | 1/4 in |
| > 3/4 in to 1-1/2 in | 5/16 in |
| > 1-1/2 in | 3/8 in |

**how to read this table.** Table 5.1 is a single-entry lookup — thickness in, minimum leg
size out — with no base-metal-group column, unlike Table 4.2. That single-column shape is
exactly why Table 4.2 and Table 5.1 make a convincing wrong-table trap for each other: both
answer a "value by thickness" question, but only one of them also asks which group applies.

---

## 20.6 Section 6 — Inspection and Acceptance

Section 6 houses every acceptance-criteria table an inspector applies to a completed weld
under the Practice Clause Set, across visual, ultrasonic, and radiographic examination.

**Table 6.1 — Visual Acceptance Criteria.** Table 6.1 gives the accept/reject limits an
inspector applies from a straight visual examination, with no NDE equipment involved.

| Discontinuity | Limit |
|----------------|-------|
| Cracks, any location | Not permitted — reject on detection |
| Undercut depth, maximum | 1/32 in (0.031 in) |
| Undercut, maximum accumulated length per 12 in of weld | 2 in |
| Surface porosity, maximum individual pore diameter | 1/8 in (0.125 in) |
| Weld face reinforcement, maximum height above base metal | 1/8 in (0.125 in) |

**Table 6.2 — Ultrasonic Testing (UT) Acceptance Criteria.** Table 6.2 gives the
accept/reject limits an inspector applies to a UT scan reading on a completed weld,
expressed as a maximum indication rating by base metal thickness.

| Base metal thickness | Maximum indication rating (length) |
|------------------------|--------------------------------------|
| ≤ 3/4 in | 3/4 in |
| > 3/4 in to 1-1/2 in | 1 in |
| > 1-1/2 in | 1-1/2 in |

**6.3 — Radiographic Testing (RT) Acceptance Criteria, Production Weld.** Subsection 6.3
gives the RT acceptance criteria applied to a completed production weld's radiograph. This
subsection exists to keep Section 6's shape realistic; no drill in this book cites it
directly, because production-weld RT and qualification-test-weld RT are deliberately kept
in separate subsections — the navigation caution this chapter is built to teach.

**6.4 — Radiographic Testing (RT) Acceptance Criteria, Qualification Test Weld.**
Subsection 6.4 gives the RT acceptance criteria applied specifically to a welder or
procedure qualification test weld's radiograph — a stricter, zero-tolerance-for-certain-
indication-types standard than the production-weld criteria in 6.3, reflecting that a
qualification test weld is judged on a single coupon rather than a full production run.
Confirm which kind of weld a scenario describes — qualification test or production —
before choosing between 6.3 and 6.4; the two subsections are not interchangeable.

**how to read this section.** Section 6 is organized by examination method first (visual,
UT, RT), then — for RT only — by weld purpose (production vs. qualification test). A
scenario that does not name its NDE method cannot be answered from Section 6 until that
method is identified; do not default to whichever table was most recently open.

---

## 20.7 Annexes

The Practice Clause Set carries a small set of lettered annexes. As in a real code, an
annex's letter carries no meaning about its binding status — only the printed label
"normative" or "informative" does.

**Annex I (Informative) — Sample Inspection Report Form.** Annex I reproduces a blank
sample inspection report form: fields for weld identification, base metal group and
thickness, welder identification, examination method, and accept/reject disposition. It
is provided purely as a layout example. Nothing in Annex I is binding — a real inspection
report may use any layout that captures the same information, and no scenario in this book
may be answered by treating Annex I's field order or wording as a requirement.

**Annex N (Normative) — Alternate Method for Determining Preheat.** Annex N provides a
binding alternate method for determining minimum preheat, for use when a stated field
condition falls outside Table 4.2's stated groups or thickness ranges (for example, a
repair on existing base metal of unknown group). The alternate method is a simple
carbon-equivalent-based formula: preheat, in degrees Fahrenheit, equals 400 times the
stated (or assumed, per a documented basis) carbon equivalent, rounded up to the nearest
25°F, with a 50°F floor. Because Annex N is normative, its result is exactly as binding as
a value read directly from Table 4.2 — it is a second binding path to the same kind of
answer, not a mere reference note like Annex I.

---

## 20.8 Index

A short alphabetical index, in the style of a real code's back-of-book index, mapping
topic to location within the Practice Clause Set.

| Topic | Location |
|-------|----------|
| Acceptance criteria, RT, production weld | Subsection 6.3, Section 6 |
| Acceptance criteria, RT, qualification test weld | Subsection 6.4, Section 6 |
| Acceptance criteria, UT | Table 6.2, Section 6 |
| Acceptance criteria, visual | Table 6.1, Section 6 |
| Base metal groups | Section 1 |
| Definitions | Section 2 |
| Essential-variable ranges | Subsection 4.5, Section 4 |
| Fillet weld, minimum size | Table 5.1, Section 5 |
| Inspection report form, sample | Annex I |
| Joint detail, prequalified groove | Figure 3.1, Section 3 |
| Preheat, alternate determination method | Annex N |
| Preheat, minimum, by group and thickness | Table 4.2, Section 4 |
| Scope | Section 1 |

\newpage

<!-- VALUES-INDEX
WeldPass Practice Clause Set, Rev. A — canonical clause/table/figure/annex locations and
values for downstream citation. Every "(Practice Clause Set)"-tagged item in this book
(Ch 12 Block 5, Ch 15 Block 5, and any future sim-exam item) must cite these exact
locations and values; do not invent new ones elsewhere.

section_1: Scope and General — states covered processes (SMAW, GMAW, FCAW, SAW), base
  metals (carbon/low-alloy steel plate), and the three invented base-metal groups
  (Group I, Group II, Group III); default group when unstated = Group II
section_2: Definitions
section_3: Design — home of Figure 3.1
figure_3_1: Prequalified groove joint detail — double-vee groove butt joint, equal
  thickness plates, 55-degree included angle per side, 3/32 in root face, 1/8 in root
  opening, no backing
section_4: Qualification — home of Table 4.2 and Subsection 4.5
table_4_2: Minimum Preheat and Interpass Temperature, by base metal group x thickness —
  Group I: no preheat (<=1/2in) / 100F (>1/2-1in) / 175F (>1in)
  Group II: 100F (<=1/2in) / 175F (>1/2-1in) / 250F (>1in)
  Group III: 175F (<=1/2in) / 250F (>1/2-1in) / 325F (>1in)
subsection_4_5: Essential-variable ranges — qualified thickness range = 0.5x to 2x tested
  coupon thickness; qualified amperage range = tested amperage +/- 15%
section_5: Fabrication — home of Table 5.1
table_5_1: Minimum Fillet Weld Size, by thickness of thicker part joined —
  <=1/4in: 1/8in | >1/4-1/2in: 3/16in | >1/2-3/4in: 1/4in | >3/4-1.5in: 5/16in | >1.5in: 3/8in
section_6: Inspection and Acceptance — home of Table 6.1, Table 6.2, Subsection 6.3,
  Subsection 6.4
table_6_1: Visual Acceptance Criteria — cracks: reject any; undercut depth max 1/32in;
  undercut accumulated length max 2in per 12in; porosity individual pore max 1/8in; face
  reinforcement max 1/8in
table_6_2: UT Acceptance Criteria, by thickness — <=3/4in: 3/4in max indication rating;
  >3/4-1.5in: 1in; >1.5in: 1.5in
subsection_6_3: RT Acceptance Criteria, production weld (not cited by any current drill;
  reserved location, kept distinct from 6.4 by design)
subsection_6_4: RT Acceptance Criteria, qualification test weld (stricter than 6.3)
annex_i: Informative — Sample Inspection Report Form; non-binding, reference/example only
annex_n: Normative — Alternate Method for Determining Preheat; binding; formula = 400 x
  carbon equivalent (deg F), rounded up to nearest 25F, 50F floor
-->
