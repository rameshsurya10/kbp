<!-- drafting-notes
Task 10 post-draft verification pass (2026-07-31), independently re-scripted (not copied from
an earlier draft comment):
- Count: 50 items (stems-only regex), all 50 answer-key letters present, 0 mismatches between
  inline [VERIFY]-marked option and answer-key letter.
- Letter tally: A=13, B=12, C=13, D=12 (~25% each incl. D).
- Run/window: max same-letter run = 2 (no run >2); 0 duplicate 4-letter windows.
- Length tell: BEFORE remediation, keyed-longest (strict unique-max) = 38.0%, (>10%-margin
  metric) = 36.0% — both over the 35% ceiling. Fixed by rewording 6 items (Q27, Q32, Q43, Q45,
  Q46, Q47) — trimming a verbose keyed enumeration (Q32) or lengthening terse distractors with
  already-established, accurate topic tags (Q27/Q43/Q45/Q46/Q47) — with ZERO change to any key
  letter, key sequence, item count, or the location a keyed answer cites. AFTER: strict = 30.0%,
  >10%-margin metric = 24.0% (both under the 35% ceiling, at the ~25% target).
- Em-dash formatting symmetry: 4 items (Q32, Q43, Q46, Q47) originally had an em-dash on the
  keyed option only (a formatting-asymmetry tell); fixed by adding matching em-dash/qualifier
  detail to distractors (Q32) or removing the keyed em-dash in favor of a comma (Q43/Q46/Q47,
  same location/meaning, punctuation only). AFTER: 0 items with an em-dash on the keyed option
  only.
- Absolutes (always/never/only/entirely/exclusively): keyed 1 occurrence/50 items (rate 0.02),
  distractor 18 occurrences/150 slots (rate 0.12) — distractor-concentrated, which is the safe
  direction (distractors wrong on substance, not flagged by absolute-language heuristics).
- 0 [VERIFY] tags on any distractor option anywhere in the 50-item drill (keyed-only, confirmed
  by script).
- Location-correctness sweep: all 86 distinct location claims in this chapter checked one-by-one
  against `API653-BOK-2026.txt` — 73 BOK-sourced, 5 well-known public document structure
  (4 ASME Section IX QW-series rows + 1 RP 571 Section 2/Section 3 organization row, both
  self-flagged in the chapter body as inferred/well-known, never mis-presented as BOK-sourced),
  8 qualitative topic-area claims (no number asserted). ZERO ungroundable/fabricated locations.
  Full itemization in `SME-PUNCHLIST-LOCATIONS.md` (86 rows, all Cleared=No pending SME review).
- 6-gram copyright scan vs `API653-BOK-2026.txt`: see task-10-report.md for the full run list —
  all shared runs are bare paragraph/table/figure/annex/article location citations or real
  document/topic proper-noun titles already established elsewhere in this book; zero reproduced
  code-provision prose.
-->
<!-- Prior placeholder note (superseded 2026-07-31): "PLACEHOLDER -- replaced after the
post-draft verification pass with final tallies..." -->


\newpage

# Part 4 · Open-Book Navigation

# Chapter 13 · The Navigation Maps — What Lives Where

## 13.1 Why This Chapter Is Different — Shape Over Sentences

**what it is.** Parts 1 through 3 built recall — the roles, definitions, damage
mechanisms, and calculation methods a candidate carries into the closed-book half from
memory alone (Chapter 1 §1.3). This chapter builds something different: a mental map of
the ten reference documents the open-book half draws from, so that when the exam hands
you an on-screen PDF and a clock, your hand goes to the right document — and the right
neighborhood of that document — on the first try instead of the third.

**why it matters.** The open-book half does not reward knowing what a paragraph SAYS from
memory. Candidates are not expected to have memorized code text, and this book has never
taught code text to memorize. It rewards knowing WHERE a topic lives well enough to
retrieve it inside a tight time budget (§13.2), using an unfamiliar on-screen interface
(§13.3), under exam-day pressure.

**on the test.** A candidate who has this chapter's ten shapes memorized is not "looking
things up" during the open-book half — they are confirming a location they already expect,
which is a fundamentally faster act than an open-ended search.

**memory hook.** **Closed-book: know it cold. Open-book: know where it lives.**

## 13.2 The 3.75-Minute Clock and How to Spend It

The open-book half runs 60 questions across 3.75 hours [VERIFY — Chapter 1 §1.2], which
works out to a 3.75-minute-per-question average pacing budget [VERIFY, arithmetic derived
directly from those already-flagged exam-format figures: 3.75 hours = 225 minutes ÷ 60
questions]. That average is a planning tool, not a target for every single question. Spend
well under it on any question whose reference location this chapter has already made
automatic, and bank the surplus time for the smaller number of genuinely unfamiliar lookups
every open-book half contains. A candidate who spends exactly 3.75 minutes on every question
has budgeted only for the average case and left nothing in reserve for the hard case — and
the hard case is exactly where a ten-document reference stack costs the most clock if the
wrong document gets opened first.

## 13.3 The On-Screen Lookup Method

Because the open-book reference documents are supplied on-screen rather than as
candidate-tabbed paper copies, and the on-screen viewer is understood to offer search and
bookmark-style navigation tools rather than physical page tabs [VERIFY — Chapter 1 §1.8],
this chapter's maps are built around three concrete moves.

**the search-term strategy.** Type the single most specific noun-phrase the stem hands
you — a mechanism name, a settlement term, a weld-figure subject, a lining-failure cause, a
relief-device term — directly into the on-screen search box rather than reading toward it.
Specific terms tend to appear in a document's own headings and paragraph titles, so a
well-chosen search term often lands within a line or two of the target paragraph. A vague
search term ("corrosion," "settlement," "weld") wastes the tool; a specific one ("hot tap,"
"cosine curve," "yoke," "Ethanol Stress Corrosion Cracking") usually does not.

**the TOC-jump strategy.** When a stem does not hand you an obvious search term — a
calculation scenario naming only a set of inputs and a formula shape, for instance, with no
single unique word to search on — jump through the on-screen table of contents or bookmark
panel straight to the memorized section skeleton this chapter provides, rather than
searching blind on a vague word and reading through irrelevant hits.

**when to skip.** If a scenario clearly points at a topic Chapter 1 §1.7 already flagged as
one of the BOK's excluded API 650/653 calculation or practical-knowledge categories, do not
spend clock time hunting for a location that is not tested at all — recognize the exclusion
and move on. And if the fact in question is something this book taught as closed-book-
memorized material, answer immediately without opening any reference document — every
second spent re-confirming a fact you already know is a second stolen from a question that
genuinely needs the clock.

## 13.4 Which Document Opens First — By Question Archetype

Before reading a single word of any reference document, a scenario's archetype usually
tells you which of the ten documents to open first:

| Question archetype | Open first |
|---|---|
| A thickness, corrosion-rate, remaining-life, or interval calculation | API 653 [VERIFY] |
| A joint-efficiency, weld-size, or reconstructed-shell calculation needing a table/figure the code itself carries | API 650 [VERIFY] |
| A settlement calculation (cosine-curve fit, edge settlement, survey-point count) | API 653 [VERIFY] |
| Damage/mechanism identification from a service-environment description | API RP 571 [VERIFY] |
| A general tank inspection-practice question (walk-down, MRT, change-of-service) not tied to a calculation | API RP 575 [VERIFY] |
| A weight-loaded pressure/vacuum relief-valve question | API RP 576 [VERIFY] |
| A welding-process, welding-inspection, or metallurgy question that is not a record review | API RP 577 [VERIFY] |
| A cathodic-protection question | API RP 651 [VERIFY] |
| A tank-bottom lining question | API RP 652 [VERIFY] |
| An NDE method/procedure question | ASME Section V [VERIFY] |
| A welding record (WPS/PQR/WPQ) review | ASME Section IX [VERIFY] |
| A repair/alteration/reconstruction or rerating procedural question not covered above | API 653 itself [VERIFY] |

**on the test.** This table is a first triage step, not a guarantee — a scenario can still
require a second document once the first confirms a detail (a settlement calculation that
also needs a repair-authority context, for instance). Treat it as "open this one first," not
"you will never need another."

\newpage

## 13.5 API 653 — Structure Map

**what it is.** API 653 is the exam's home document — the tank code this entire book is
built around, covering how an in-service tank gets inspected, evaluated, repaired, altered,
and reconstructed (Chapter 2). When a question does not clearly belong to one of the other
nine reference documents, API 653 itself is usually the right document to open first. The
BOK states plainly that the whole of API 653 is fair game for the exam, with no section
carved out as off-limits [VERIFY] — unlike some of the reference documents in this stack, API
653 carries no broad excluded region.

**the shape.** API 653 opens with scope, referenced-publications, and definitions content,
then moves into the program-roles content Chapter 2 teaches — owner/operator, Authorized
Aboveground Storage Tank Inspector, inspection organization, and repair organization —
before reaching its calculation core, its welding and settlement provisions, and its
repair/alteration/reconstruction/rerating provisions further along [VERIFY — this book
intentionally does not assert section numbers for the roles or the general repair/
alteration/reconstruction content itself; confirm both against your own copy's table of
contents]. A cluster of specific calculation-and-inspection locations carry confirmed
numbers straight from the exam's own Body of Knowledge:

| To find... | Look here |
|---|---|
| Metal loss and corrosion averaging | API 653, Section 4 [VERIFY] |
| Inspection interval rule | API 653, Section 6 [VERIFY] |
| Joint type / joint efficiency reading | API 653, Table 4.2 [VERIFY] |
| Maximum fill height / minimum thickness formula (S, E, t, D, G) | API 653, 4.3.3.1 [VERIFY] |
| Weld sizes for shell & roof openings | API 653, Figures 9.1, 9.2, 9.4, and 9.5 [VERIFY] |
| Hot tapping requirements generally | API 653, 9.15 [VERIFY] |
| Hot tap minimum spacing from an existing nozzle | API 653, 9.15.3 [VERIFY] |
| Edge settlement | API 653, Annex B.2.3 and Figure B.6 [VERIFY] |
| Bottom settlement near the tank shell | API 653, Annex B.2.4 [VERIFY] |
| Localized bottom settlement remote from the shell | API 653, Annex B.2.5 and Figure B.9 [VERIFY] |
| Number of settlement survey points | API 653, 12.5.2, Annex B, Figures B.1 and B.2 [VERIFY] |
| Corroded shell area — minimum thickness, critical length, average thickness | API 653, 4.3.2.1.a through 4.3.2.1.d and Figure 4.1 [VERIFY] |
| Corroded area tmin acceptance | API 653, 4.3.3.1.a and 4.3.3.1.b [VERIFY] |
| Maximum acceptable pit depth | API 653, 4.3.2.2.a [VERIFY] |
| Bottom-plate minimum remaining thickness (MRT) | API 653, 4.4.5.1 [VERIFY] |
| Lap-welded patch plates | API 653, 9.3 and Figure 9.3 [VERIFY] |
| General welding rules for tanks | API 653, Section 11 [VERIFY] |
| General NDE rules for tanks | API 653, Section 12 [VERIFY — see Ch 10 §10.6] |
| Inspection-task checklists | API 653, Annex C [VERIFY] |
| Single-unit tables (use as presented, do not convert) | API 653, Table 4.1a and Table 4.1b [VERIFY] |

**on the test.** This table is the single highest-value memorization target in the entire
open-book half — nearly every Chapter 12/12b calculation-bench station maps to exactly one
row here, and a scenario naming a specific calculation almost never requires a second
document once the right API 653 location is open.

**memory hook.** **4 for metal loss, 6 for interval, 4.3.3.1 for fill height, 9 for welds
and hot taps, Annex B for settlement — one hundred-digit or annex per job.**

\newpage

## 13.6 API 650 — Structure Map

**what it is.** API 650 is the tank *design* and construction code — the document API 653
reaches into whenever a repair, alteration, or reconstruction needs a design-basis figure or
table the inspection code does not itself carry (Chapter 2, Chapter 12). Unlike API 653, the
BOK does not state that the entire document is in scope; instead it lists a long excluded-
annex family (mostly new-tank design/construction annexes) alongside a small set of
BOK-named tables and figures the exam actually draws from [VERIFY — the excluded-annex
family already carries a SME-PUNCHLIST row from Chapter 1's exclusion-list teaching; this map
restates it, adding no new number].

**the shape.**

| To find... | Look here |
|---|---|
| Type and extent of radiography for a shell weld | API 650, Section 8.1 and Figure 8.1 [VERIFY] |
| Weld-size figures for shell & roof openings | API 650, Figures 5.7a, 5.7b, 5.8, 5.9, 5.12, 5.14, 5.16, 5.17, 5.19, 5.20, and 5.21 [VERIFY] |
| Weld-size tables for shell & roof openings | API 650, Tables 5.6a, 5.6b, 5.7a, 5.7b, 5.9a, and 5.9b [VERIFY] |
| Tank design metal temperature | API 650, 3.8, 4.2.10, and Figure 4.2 [VERIFY] |
| Plate Material Group Number | API 650, Tables 4.4a and 4.4b [VERIFY] |
| Whether impact testing is required at all | API 650, Figure 4.1a and Figure 4.1b [VERIFY] |
| Whether impact-test values are acceptable | API 650, Table 4.5a and Table 4.5b [VERIFY] |
| Design-condition / hydrostatic-test-condition allowable stress (paired with API 653, 8.4.2 and 8.4.3) | API 650, Tables 5.2a and 5.2b [VERIFY] |
| Reconstructed shell design and test thickness (tanks 200 ft / 61 m diameter and smaller) | API 650, 5.6.3.2 [VERIFY] |
| General NDE rules for tanks | API 650, Section 8 [VERIFY — see Ch 10 §10.6] |
| General welding rules for tanks | API 650, Section 9 [VERIFY — see Ch 8 §8.8] |
| Content NOT tested — most new-tank design/construction annexes | API 650's excluded annexes [VERIFY — see Ch 1 §1.7] |

**on the test.** A scenario naming "impact test" content is often a two-step lookup: Figure
4.1a/4.1b decides WHETHER a plate needs the test at all, and Table 4.5a/4.5b decides whether
already-reported VALUES pass — confusing the two wastes a full search.

**memory hook.** **8.1 for radiography, 4-series for impact and Material Group, 5-series for
welds and reconstructed-shell thickness — and most of the alphabet-lettered annexes are
someone else's exam.**

\newpage

## 13.7 API RP 571 — Structure Map

**what it is.** RP 571 is the damage-mechanism reference — the document explaining what a
specific deterioration mechanism looks like, where it tends to show up, and what makes it
worse. This exam tests exactly ten named mechanisms plus one terms section, not the whole
document (Chapter 5 §5.7).

**the shape.** RP 571 opens with a general terms-and-definitions section, then organizes
each damage mechanism under its own numbered paragraph within one larger numbered section
[VERIFY]. Chapter 5 §5.7 already tables the full ten-mechanism mapping used throughout this
book; this map restates every paragraph number for completeness, since the open-book half
may hand a candidate an environment description rather than a mechanism name outright:

| To find... | Look here |
|---|---|
| General terms/definitions | RP 571, Section 2 [VERIFY] |
| Atmospheric Corrosion | RP 571, 3.8 [VERIFY — see Ch 5 §5.7] |
| Brittle Fracture | RP 571, 3.11 [VERIFY — see Ch 5 §5.7] |
| Caustic Corrosion | RP 571, 3.14 [VERIFY — see Ch 5 §5.7] |
| Caustic Stress Corrosion Cracking | RP 571, 3.15 [VERIFY — see Ch 5 §5.7] |
| Concentration Cell Corrosion | RP 571, 3.19 [VERIFY — see Ch 5 §5.7] |
| Corrosion Under Insulation | RP 571, 3.22 [VERIFY — see Ch 5 §5.7] |
| Ethanol Stress Corrosion Cracking | RP 571, 3.28 [VERIFY — see Ch 5 §5.7] |
| Microbiologically Influenced Corrosion | RP 571, 3.45 [VERIFY — see Ch 5 §5.7] |
| Soil Corrosion | RP 571, 3.57 [VERIFY — see Ch 5 §5.7] |
| Sulfuric Acid Corrosion | RP 571, 3.62 [VERIFY — see Ch 5 §5.7] |

**on the test.** A scenario naming an environment ("ordinary exterior weather exposure,"
"stored fuel-grade ethanol blend") rather than a mechanism outright is testing whether you
can translate environment to mechanism to paragraph in one step — memorizing Chapter 5
§5.7's table cold is worth more open-book time saved here than almost anywhere else in the
book, and four of these ten mechanisms (Brittle Fracture, Concentration Cell Corrosion,
Ethanol SCC, Sulfuric Acid Corrosion) are tank-specific additions not shared with this
series' vessel or piping books.

**memory hook.** **Section 2 for words, Section 3 for damage — ten mechanisms, not fifteen,
and four of them are tank-only.**

\newpage

## 13.8 API RP 575 — Structure Map

**what it is.** RP 575 is the tank inspection-practices reference — how to walk down, enter,
and evaluate a tank in the field, feeding Chapter 3's teaching. The BOK states plainly that
RP 575's entire text is fair game for the exam unless a specific piece is carved out [VERIFY],
and flags that some of its content reads as guidance ("it is best to," "an inspector would
normally") rather than a strict pass/fail rule.

**the shape.** One RP 575 location carries a confirmed number straight from the BOK — the
corrosion-rate/inspection-interval calculation methodology underlying API 653's own Section 4
and Section 6 citations. Everything else in RP 575 is tested in full with no BOK-stated
internal section numbers, so this map names topic areas for a search-term lookup (§13.3)
rather than inventing numbers this book has no confirmed source for:

| To find... | Look here |
|---|---|
| Corrosion-rate / inspection-interval calculation methodology | RP 575, 7.1 and 7.2 [VERIFY] |
| Whole-document scope | The entire document, unless specifically excluded [VERIFY] |
| External inspection practice (walk-down, tank in service) | RP 575's external-inspection content [VERIFY qualitative] |
| Internal inspection practice (drained/cleaned/entered) | RP 575's internal-inspection content [VERIFY qualitative] |
| Auxiliary-equipment and insulation condition | RP 575's auxiliary-equipment content [VERIFY qualitative] |
| Foundation condition | RP 575's foundation content [VERIFY qualitative] |

**on the test.** Because there is no numbered scope boundary to route around beyond the 7.1/
7.2 pairing, most RP 575 lookups are about matching a scenario's component or inspection
question to the right topic area — search on the component name itself, not a paragraph
number this book has never asserted.

**memory hook.** **7.1/7.2 is the one number worth memorizing. Everything else — search the
component, not a section.**

\newpage

## 13.9 API RP 576 — Structure Map

**what it is.** RP 576 is the relief-device inspection reference; this exam's RP 576 scope is
the narrowest in the entire ten-document stack, feeding Chapter 8 §8.1.

**the shape.** The BOK names exactly two paragraphs as in scope, with everything else in the
document excluded [VERIFY — this scope claim already carries a SME-PUNCHLIST row from
Chapter 8; this map restates it, adding no new number]:

| To find... | Look here |
|---|---|
| Weight-loaded pressure/vacuum-relief valve description | RP 576, §4.3.2 [VERIFY] |
| Field inspection, upkeep, and set-point verification of weight-loaded vents | RP 576, §6.7 [VERIFY] |
| Content NOT tested | Every other RP 576 section, including its annexes and any spring-loaded, balanced-bellows, pilot-operated, or rupture-disk device content [VERIFY] |

**on the test.** Because the tested scope is exactly two paragraphs, an RP 576 lookup that
lands anywhere else in the document is a sign the scenario is not actually asking about the
tested weight-loaded device family at all.

**memory hook.** **4.3.2 and 6.7. That's the whole tested map — nothing else in RP 576
counts.**

\newpage

## 13.10 API RP 577 — Structure Map

**what it is.** RP 577 covers welding processes, welding inspection, and metallurgy for
tanks, feeding Chapter 8 §8.4–§8.7. The BOK states no separate excluded-section list for RP
577; instead it defines the tested scope as a named list of topic areas.

**the shape.** RP 577's body moves from welding-process and welding-materials content into
welder-qualification and welding-inspection oversight content, then into metallurgy,
terminology, and practical-response content — including a filler-metal-selection guide and
an example radiographic-report format [VERIFY — the whole-topic-list scope claim already
carries a SME-PUNCHLIST row from Chapter 8; this map restates it, adding no new number]:

| To find... | Look here |
|---|---|
| Tested topic list | Definitions; welding inspection; welding processes; welding procedure; welding materials; welder qualifications; NDE; metallurgy; refinery/petrochemical welding issues; terminology and symbols; responding to a deficient production weld; welding-procedure review; filler-metal-selection guide; example RT-result report [VERIFY] |
| Filler-metal-selection guidance | RP 577's filler-metal-selection guide content [VERIFY qualitative] |
| Welding-inspection oversight guidance | RP 577's welding-inspection content [VERIFY qualitative] |
| Example radiographic-report format | RP 577's example-RT-report content [VERIFY qualitative] |

**on the test.** Because the whole topic list is fair game and no region is excluded, RP 577
lookups are less about routing around excluded territory (as with RP 576) and more about
recognizing which of its many named topic areas a scenario is actually asking about.

**memory hook.** **No excluded room here — fourteen named topics, and the filler-metal guide
and example RT report are the two most literal reference-lookup items in the whole stack.**

\newpage

## 13.11 API RP 651 — Structure Map

**what it is.** RP 651 is the cathodic-protection reference — a tank-unique document with no
counterpart in this series' vessel or piping books, feeding Chapter 6.

**the shape.** The BOK names a specific in-scope section list and a short, explicit
exclusion list — the only reference document in this stack, besides RP 576, carrying a
BOK-stated positive section list [VERIFY — the section-list and exclusion claims already
carry a SME-PUNCHLIST row from Chapter 6; this map restates them, adding no new number]:

| To find... | Look here |
|---|---|
| In-scope sections | RP 651, Sections 1, 2, 3, 4, 5, 6, 8, and 11 [VERIFY] |
| Corrosion of aboveground steel storage tanks | RP 651's corrosion-background topic area [VERIFY] |
| Determination of need for cathodic protection | RP 651's need-determination topic area [VERIFY] |
| Methods of cathodic protection for corrosion control | RP 651's CP-methods topic area [VERIFY] |
| Operation and maintenance of cathodic protection systems | RP 651's O&M topic area [VERIFY] |
| Content NOT tested — design of CP systems | Excluded [VERIFY] |
| Content NOT tested — identifying, locating, and controlling outside-source interference currents | Excluded [VERIFY] |

**on the test.** RP 651 is the one document in this stack where "is this section even
in scope" is itself a testable navigation question, distinct from "which topic area answers
this" — check the section-list row first before searching for content.

**memory hook.** **Sections 1-6, 8, and 11 are in. Designing a system from scratch, and
interference-current work, are both explicitly out.**

\newpage

## 13.12 API RP 652 — Structure Map

**what it is.** RP 652 is the tank-bottom lining reference — another tank-unique document,
feeding Chapter 7. Unlike RP 651, the BOK states no exclusion list for RP 652 at all; its
six named topic areas are the whole tested scope.

**the shape.**

| To find... | Look here |
|---|---|
| Lining types and their advantages/disadvantages | RP 652's lining-types topic area [VERIFY] |
| Considerations for recommending a lining | RP 652's recommendation-considerations topic area [VERIFY] |
| Causes of tank bottom lining failures | RP 652's lining-failure-causes topic area [VERIFY] |
| Types of tank bottom lining materials | RP 652's lining-materials topic area [VERIFY] |
| Surface preparation requirements for lining installation | RP 652's surface-preparation topic area [VERIFY] |
| Issues affecting lining application | RP 652's application-issues topic area [VERIFY] |

**on the test.** With six topic areas and no excluded territory, an RP 652 lookup is
entirely about matching a scenario's failure symptom or installation step to the right one
of the six — search the symptom or step itself, not a section number this book has no BOK
source for.

**memory hook.** **Six topics, zero exclusions — types, why-recommend, why-fail,
materials, prep, and application issues.**

\newpage

## 13.13 ASME Section V — Structure Map

**what it is.** ASME Section V is the toolbox of nondestructive examination methods; it
does not decide on its own whether a method is required — API 650 and API 653 do that
(Chapter 10). This exam's Section V scope is exactly four Articles, and the BOK states the
exam draws only from each cited Article's core text, leaving appendices out unless one is
separately called out by name.

**the shape.**

| To find... | Look here |
|---|---|
| General requirements, calibration concept, Owner/User responsibilities | Article 1 [VERIFY] |
| Radiographic examination (typically applied to horizontal/vertical shell seams) | Article 2 [VERIFY] |
| Liquid penetrant examination, including Mandatory Appendix II | Article 6 [VERIFY] |
| Magnetic particle examination — limited to the yoke and prod methods; T-765 and T-766 sit outside the tested scope | Article 7 [VERIFY] |
| Manual ultrasonic thickness by pulse-echo contact method | Article 23, Section SE-797 [VERIFY] |
| Content NOT tested — every other Article, and every unnamed appendix beyond Article 6's Mandatory Appendix II | Excluded [VERIFY] |

**on the test.** A scenario naming the NDE method by name almost always maps directly to
one Article; the harder open-book skill Chapter 10 builds is remembering that Article 7's
tested scope stops short of its own multidirectional-technique paragraphs (T-765/T-766) even
though yoke and prod themselves are fully tested.

**memory hook.** **One Article per method: 1 general, 2 RT, 6 PT (+ Appendix II), 7 MT
(yoke/prod only, not T-765/T-766), 23/SE-797 UT thickness — four Articles, main body only.**

\newpage

## 13.14 ASME Section IX — Structure Map

**what it is.** ASME Section IX is the welding (and brazing) qualification standard; this
exam's Section IX scope is welding only — brazing is explicitly out, and any WPS/PQR pair
on the exam is reviewed with heat-treatment requirements carved out entirely (Chapter 9 §9.3).

**the shape.** Section IX's content is organized into numbered families by function
[VERIFY — well-known code structure, not itself BOK-numbered]. Chapter 9's WPS/PQR/WPQ
review workshop taught the review method without naming these series; this map names them
for the first time in this manuscript:

| To find... | Look here |
|---|---|
| General requirements / overall scope | The QW-100 series [VERIFY] |
| Welding procedure qualification (WPS review, supporting PQR) | The QW-200 series [VERIFY] |
| Welding performance qualification (WPQ, welder/operator) | The QW-300 series [VERIFY] |
| Essential/nonessential/supplementary-essential variable definitions | The QW-400 series [VERIFY] |
| Content NOT tested — brazing qualification | Excluded [VERIFY] |
| Content NOT tested — heat-treatment requirements on any exam WPS/PQR | Excluded [VERIFY] |

**on the test.** A scenario naming a WPS or PQR is a QW-200-series lookup; a scenario
naming a welder's test coupon or WPQ is a QW-300-series lookup — Chapter 9's entire review
method rests on keeping those two apart, and neither ever needs a heat-treatment paragraph
on this exam's version of the record set.

**memory hook.** **200 qualifies the paper (WPS/PQR), 300 qualifies the person (WPQ), 400
defines the variables that connect them — and brazing and heat treatment both stay closed.**

\newpage

## 13.15 Chapter 13 Drill — 50 Find-the-Paragraph Items

Each item below describes a scenario. Choose the fastest, most precise real-document
location for it — not what the provision says, only where it lives.

**Q1.** A scenario supplies two thickness readings on a tank shell course and asks you to
determine the metal loss, including how to average readings across a corroded area. Which
API 653 location governs?
A. API 653, Section 6
B. API 653, Annex B.2.4
C. API 653, Section 4 [VERIFY]
D. API 653, Section 11

**Q2.** A scenario asks how the next external or internal inspection interval gets set for a
tank, given its calculated remaining life. Which API 653 location is the target?
A. API 653, Section 4
B. API 653, 9.15.3
C. API 653, Annex C
D. API 653, Section 6 [VERIFY]

**Q3.** A scenario names a specific shell weld's joint type and asks you to read off its
joint efficiency value for a thickness calculation. Where do you look?
A. API 653, Table 4.2 [VERIFY]
B. API 653, Annex B.2.3
C. API 650, Tables 5.6a and 5.6b
D. API 653, 4.4.5.1

**Q4.** A scenario supplies allowable stress, joint efficiency, minimum thickness, tank
diameter, and specific gravity, and asks for the maximum permitted liquid fill height for a
shell course. Which paragraph is the target?
A. API 653, 9.3
B. API 653, 4.3.3.1 [VERIFY]
C. API 650, 5.6.3.2
D. API 653, 12.5.2

**Q5.** A scenario needs the size and spacing of a weld around a new shell manway. Which
API 653 location is the fastest route?
A. API 653, Table 4.2
B. API 653, Figures 9.1, 9.2, 9.4, and 9.5 [VERIFY]
C. API 650, Figures 5.7a and 5.7b
D. API 653, Annex B.2.5

**Q6.** A scenario asks for the minimum spacing between an existing shell nozzle and a
proposed new hot-tap connection. Which paragraph governs?
A. API 653, 9.15.3 [VERIFY]
B. API 653, 9.15
C. API 653, Section 11
D. API 653, 4.3.2.2.a

**Q7.** A scenario supplies elevation readings around a tank's perimeter and asks whether
the shell's edge settlement, measured against the theoretical cosine-curve fit, is
acceptable. Which location governs?
A. API 653, Annex B.2.4
B. API 653, Annex B.2.3 and Figure B.6 [VERIFY]
C. API 653, Annex B.2.5 and Figure B.9
D. API 653, 12.5.2

**Q8.** A scenario supplies bottom-plate elevation readings taken near the shell-to-bottom
junction and asks whether that settlement is acceptable. Which location governs?
A. API 653, Annex B.2.3 and Figure B.6
B. API 653, Annex B.2.5 and Figure B.9
C. API 653, 4.4.5.1
D. API 653, Annex B.2.4 [VERIFY]

**Q9.** A scenario supplies bottom-plate elevation readings from an isolated low spot well
away from the shell and asks whether that localized settlement is acceptable. Which
location governs?
A. API 653, Annex B.2.4
B. API 653, Annex B.2.5 and Figure B.9 [VERIFY]
C. API 653, Annex B.2.3 and Figure B.6
D. API 653, Section 11

**Q10.** A scenario asks how many survey points a settlement measurement plan needs around a
tank's circumference. Which location governs?
A. API 653, 9.15.3
B. API 653, 12.5.2, Annex B, and Figures B.1 and B.2 [VERIFY]
C. API 653, Annex B.2.4
D. API 653, Table 4.2

**Q11.** A scenario supplies a corroded shell area's plotted profile and asks for the
critical length used in the corroded-area evaluation. Which paragraph governs?
A. API 653, 4.3.2.2.a
B. API 653, 4.4.5.1
C. API 653, 4.3.2.1.b and Figure 4.1 [VERIFY]
D. API 650, 5.6.3.2

**Q12.** A scenario describes a bolted-and-welded lap patch installed over a corroded shell
area and asks for the minimum thickness and weld-size rules that apply. Which location
governs?
A. API 653, Figures 9.1, 9.2, 9.4, and 9.5
B. API 650, Tables 5.6a and 5.6b
C. API 653, Section 11
D. API 653, 9.3 and Figure 9.3 [VERIFY]

**Q13.** A scenario asks what type and extent of radiography a new shell butt weld
requires, expressed as a figure reference. Which API 650 location governs?
A. API 650, Tables 4.4a and 4.4b
B. API 650, Section 8.1 and Figure 8.1 [VERIFY]
C. API 650, Tables 5.6a and 5.6b
D. API 650, 5.6.3.2

**Q14.** A scenario needs the minimum weld size for a shell nozzle opening, expressed as a
table rather than a figure. Which API 650 location governs?
A. API 650, Figure 4.1a and Figure 4.1b
B. API 650, Tables 5.2a and 5.2b
C. API 650, Tables 5.6a, 5.6b, 5.7a, 5.7b, 5.9a, and 5.9b [VERIFY]
D. API 650, Section 9

**Q15.** A scenario supplies a tank's design metal temperature calculation inputs and asks
which API 650 location sets the method. Which location governs?
A. API 650, 3.8, 4.2.10, and Figure 4.2 [VERIFY]
B. API 650, Tables 4.4a and 4.4b
C. API 650, Figure 4.1a and Figure 4.1b
D. API 650, Table 4.5a and Table 4.5b

**Q16.** A scenario asks which table identifies a shell plate's Material Group Number for
impact-test purposes. Which API 650 location governs?
A. API 650, Tables 4.4a and 4.4b [VERIFY]
B. API 650, Table 4.5a and Table 4.5b
C. API 650, Figure 4.1a and Figure 4.1b
D. API 650, 3.8, 4.2.10, and Figure 4.2

**Q17.** A scenario asks which API 650 figure tells you WHETHER impact testing is required
at all for a given plate, before checking whether the values pass. Which location governs?
A. API 650, Table 4.5a and Table 4.5b
B. API 650, Figure 4.1a and Figure 4.1b [VERIFY]
C. API 650, Tables 4.4a and 4.4b
D. API 650, Section 8.1 and Figure 8.1

**Q18.** A scenario supplies a set of impact-test results and asks whether the VALUES
themselves are acceptable. Which location governs?
A. API 650, Figure 4.1a and Figure 4.1b
B. API 650, Table 4.5a and Table 4.5b [VERIFY]
C. API 650, Tables 4.4a and 4.4b
D. API 650, Tables 5.2a and 5.2b

**Q19.** A scenario describes a reconstructed tank 150 ft in diameter and asks for the
location that governs the design shell thickness formula. Which API 650 location governs?
A. API 650, Section 8.1 and Figure 8.1
B. API 653, 8.4.2
C. API 650, Tables 5.2a and 5.2b
D. API 650, 5.6.3.2 [VERIFY]

**Q20.** A scenario asks for the allowable stress values used with API 653's reconstructed-
shell rerating provisions for both the design condition and the hydrostatic-test condition.
Which location governs?
A. API 650, 5.6.3.2
B. API 653, 9.3 and Figure 9.3
C. API 650, Section 9
D. API 650, Tables 5.2a and 5.2b, paired with API 653, 8.4.2 and 8.4.3 [VERIFY]

**Q21.** A scenario asks you to confirm RP 571's general terminology before diagnosing a
specific mechanism. Where do you look first?
A. RP 571, 3.11
B. RP 571, 3.45
C. RP 571, Section 2 [VERIFY]
D. RP 571, 3.62

**Q22.** A scenario describes a tank shell that fails suddenly, with little prior warning,
at a low ambient temperature. Which RP 571 paragraph is the target?
A. RP 571, 3.19
B. RP 571, 3.57
C. RP 571, 3.8
D. RP 571, 3.11 [VERIFY]

**Q23.** A scenario describes galvanic attack concentrated where a tank bottom plate
contacts a dissimilar metal or a crevice under a patch plate. Which RP 571 paragraph
governs?
A. RP 571, 3.62
B. RP 571, 3.28
C. RP 571, 3.19 [VERIFY]
D. RP 571, Section 2

**Q24.** A scenario describes cracking in a tank shell storing a fuel-grade ethanol blend.
Which RP 571 paragraph governs?
A. RP 571, 3.15
B. RP 571, 3.28 [VERIFY]
C. RP 571, 3.14
D. RP 571, 3.45

**Q25.** A scenario describes exterior shell corrosion driven by ordinary weather exposure
rather than the stored product. Which RP 571 paragraph governs?
A. RP 571, 3.8 [VERIFY]
B. RP 571, 3.57
C. RP 571, 3.22
D. RP 571, 3.11

**Q26.** A scenario describes a tank bottom corroding from below, where the plate contacts
foundation soil. Which RP 571 paragraph governs?
A. RP 571, 3.19
B. RP 571, 3.8
C. RP 571, 3.45
D. RP 571, 3.57 [VERIFY]

**Q27.** How much of API RP 575 is fair game on exam day?
A. The entire document, unless a specific section is stated as excluded [VERIFY]
B. Only its inspection-checklist annexes, not the rest of the document
C. Only Sections 1 through 6 of the document, not the rest
D. RP 575 is a closed-book-only reference, never used open-book

**Q28.** A scenario supplies two thickness readings and asks which RP 575 location governs
the underlying corrosion-rate and inspection-interval methodology that API 653 Section 4 and
Section 6 build on. Which location governs?
A. RP 575's general condition-evaluation content
B. RP 575's foundation-inspection content
C. RP 575, 7.1 and 7.2 [VERIFY]
D. RP 575's auxiliary-equipment content

**Q29.** A scenario asks where RP 575 addresses the general condition of a tank's mixers,
heaters, and gauging devices, as distinct from the tank's shell or bottom itself. Which
content area governs?
A. RP 575's auxiliary-equipment content [VERIFY qualitative]
B. RP 575, 7.1 and 7.2
C. RP 575's foundation-inspection content
D. RP 575's insulation-condition content

**Q30.** A scenario describes a weight-loaded pressure/vacuum relief valve on a fixed-roof
tank and asks where RP 576 addresses that device type. Which location governs?
A. RP 576, §6.7
B. RP 576's excluded annexes
C. RP 576, §4.3.2 [VERIFY]
D. RP 576's excluded main-body sections beyond §4.3.2 and §6.7

**Q31.** A scenario asks where RP 576 addresses how often a weight-loaded pressure/vacuum
vent gets pulled, tested, and reset. Which location governs?
A. RP 576, §4.3.2
B. RP 576's excluded main-body content
C. RP 576, §6.7 [VERIFY]
D. RP 576's excluded annexes

**Q32.** How much of API RP 577 is fair game on exam day, given the BOK states no separate
excluded-section list for it?
A. The full BOK-named topic list; RP 577 carries no separate excluded-section list [VERIFY]
B. Only its metallurgy content, not the rest of the BOK-named topic list
C. Only its welder-qualification content, not the rest of the topic list
D. RP 577 is treated as a closed-book-only reference, never used open-book on this exam

**Q33.** A scenario asks where RP 577 addresses selecting an appropriate filler metal for a
given base-metal combination. Which content area governs?
A. RP 577's filler-metal-selection guide content [VERIFY qualitative]
B. RP 577's example-RT-report content
C. RP 577's terminology-and-symbols content
D. RP 577's production-weld-deficiency-response content

**Q34.** A scenario asks which sections of API RP 651 the exam actually draws from. Which
is correct?
A. The entire document, no sections excluded
B. Only Sections 1 through 6
C. Only Section 11
D. Sections 1, 2, 3, 4, 5, 6, 8, and 11 [VERIFY]

**Q35.** A scenario describes evaluating whether a specific tank actually requires a
cathodic-protection system in the first place, before selecting a method. Which RP 651
topic area governs?
A. Determination of need for cathodic protection [VERIFY]
B. Methods of cathodic protection for corrosion control
C. Operation and maintenance of cathodic protection systems
D. Corrosion of aboveground steel storage tanks

**Q36.** A scenario describes a tank bottom's ordinary corrosion behavior against soil, as
background before a cathodic-protection decision. Which RP 651 topic area governs?
A. Corrosion of aboveground steel storage tanks [VERIFY]
B. Determination of need for cathodic protection
C. Methods of cathodic protection for corrosion control
D. Operation and maintenance of cathodic protection systems

**Q37.** A scenario asks whether the exam expects a candidate to size and design a
cathodic-protection system from scratch. What's the correct call?
A. Yes — full CP system design is tested
B. Only impressed-current design is tested, not galvanic
C. Only galvanic design is tested, not impressed-current
D. No — design of cathodic-protection systems is explicitly not examined [VERIFY]

**Q38.** A scenario describes a tank bottom lining that failed prematurely and asks where
RP 652 addresses WHY linings fail. Which topic area governs?
A. Types of tank bottom linings and their advantages and disadvantages
B. Surface preparation requirements for the installation of a lining
C. Causes of tank bottom lining failures [VERIFY]
D. Issues affecting lining application

**Q39.** A scenario asks where RP 652 addresses how a tank bottom plate must be prepared
before a new lining goes on. Which topic area governs?
A. Types of tank bottom lining materials
B. Surface preparation requirements for the installation of a lining [VERIFY]
C. Considerations for recommending a lining
D. Causes of tank bottom lining failures

**Q40.** A scenario asks where RP 652 addresses the physical composition options for a
tank-bottom lining, as distinct from why one might fail or how one gets installed. Which
topic area governs?
A. Considerations for recommending a lining
B. Types of tank bottom lining materials [VERIFY]
C. Causes of tank bottom lining failures
D. Issues affecting lining application

**Q41.** A scenario asks which ASME Section V Article establishes calibration
responsibility and the Owner/User's general obligations before any specific method is
applied. Which Article governs?
A. Article 2
B. Article 6
C. Article 7
D. Article 1 [VERIFY]

**Q42.** A scenario describes radiographing a tank shell's vertical seam and asks about
required IQI placement and marking. Which Article governs?
A. Article 2 [VERIFY]
B. Article 6
C. Article 7
D. Article 23 / SE-797

**Q43.** A scenario describes a magnetic-particle exam performed with a yoke on a shell
weld, and asks whether the paragraphs on multidirectional prod-spacing techniques (T-765 and
T-766) are fair game. What's the correct call?
A. Yes, T-765 and T-766 are fully tested along with the yoke and prod techniques
B. Only T-765 is tested; T-766 is excluded from this exam's Article 7 scope
C. No, T-765 and T-766 are excluded even though the yoke/prod technique itself is tested [VERIFY]
D. Yoke and prod techniques are both entirely excluded from this exam's Article 7 scope

**Q44.** A scenario describes checking a liquid-penetrant indication's visibility against a
mandatory-appendix requirement. Which Article and appendix governs?
A. Article 7, Mandatory Appendix II
B. Article 23, Mandatory Appendix II
C. Article 6, including Mandatory Appendix II [VERIFY]
D. Article 2, Mandatory Appendix II

**Q45.** A scenario asks for the specific manual pulse-echo procedure used to confirm a
shell plate's remaining thickness. Which Article governs?
A. Article 1, general requirements
B. Article 2, radiographic examination
C. Article 6, liquid penetrant examination
D. Article 23, Section SE-797 [VERIFY]

**Q46.** A candidate wonders whether ASME Section IX's brazing-qualification content is
fair game on this exam. What's the correct call?
A. Yes, brazing qualification is tested alongside welding on this exam
B. Only furnace brazing is tested on this exam, not torch brazing
C. No, this exam's Section IX scope is welding only; brazing is not covered [VERIFY]
D. Brazing was folded into the welding qualification scope in the current code edition

**Q47.** A scenario presents a WPS/PQR pair for review and asks whether heat-treatment
requirements are part of what the exam expects you to check. What's the correct call?
A. No, this exam's WPS/PQR review carves out heat-treatment requirements entirely [VERIFY]
B. Yes, PWHT variables are always reviewed as part of this exam's WPS/PQR check
C. Only preheat is reviewed on this exam, not postweld heat treatment
D. Heat-treatment review applies only to reconstructed-tank WPS/PQR pairs on this exam

**Q48.** A scenario names a WPS and its supporting PQR and asks which numbered series of
ASME Section IX governs their qualification. Which series governs?
A. The QW-100 series
B. The QW-200 series [VERIFY]
C. The QW-300 series
D. The QW-400 series

**Q49.** A scenario names a welder's qualification test coupon and asks which numbered
series of ASME Section IX governs the welder's own performance qualification. Which series
governs?
A. The QW-100 series
B. The QW-200 series
C. The QW-300 series [VERIFY]
D. The QW-400 series

**Q50.** A scenario asks which numbered series of ASME Section IX defines what counts as an
essential variable in the first place, before any WPS or WPQ review begins. Which series
governs?
A. The QW-100 series
B. The QW-200 series
C. The QW-300 series
D. The QW-400 series [VERIFY]

### Answer key

**Q1: C** — Metal loss and corrosion averaging sit at API 653, Section 4 [VERIFY].
**Q2: D** — The inspection-interval rule sits at API 653, Section 6 [VERIFY], distinct from
the metal-loss calculation that feeds it.
**Q3: A** — Joint-efficiency values are read from API 653, Table 4.2 [VERIFY].
**Q4: B** — Maximum fill height is governed by API 653, 4.3.3.1 [VERIFY], the same paragraph
that carries the minimum-thickness formula this exam's calc-bench chapters teach.
**Q5: B** — Weld sizes for shell and roof openings are governed by API 653, Figures 9.1, 9.2,
9.4, and 9.5 [VERIFY].
**Q6: A** — Hot-tap minimum spacing from an existing nozzle sits at API 653, 9.15.3 [VERIFY],
one level more specific than the general hot-tapping paragraph, 9.15.
**Q7: B** — Edge settlement is governed by API 653, Annex B.2.3 and Figure B.6 [VERIFY].
**Q8: D** — Bottom settlement near the tank shell is governed by API 653, Annex B.2.4
[VERIFY].
**Q9: B** — Localized bottom settlement remote from the shell is governed by API 653, Annex
B.2.5 and Figure B.9 [VERIFY].
**Q10: B** — The number of settlement survey points is governed by API 653, 12.5.2, Annex B,
and Figures B.1 and B.2 [VERIFY].
**Q11: C** — Critical length for a corroded shell area is governed by API 653, 4.3.2.1.b and
Figure 4.1 [VERIFY].
**Q12: D** — Lap-welded patch plates are governed by API 653, 9.3 and Figure 9.3 [VERIFY].
**Q13: B** — Radiography type and extent is governed by API 650, Section 8.1 and Figure 8.1
[VERIFY].
**Q14: C** — Weld-size tables for shell and roof openings sit at API 650, Tables 5.6a, 5.6b,
5.7a, 5.7b, 5.9a, and 5.9b [VERIFY], the table-family companion to the Q5/Q13-style figure
citations.
**Q15: A** — Tank design metal temperature is governed by API 650, 3.8, 4.2.10, and Figure
4.2 [VERIFY].
**Q16: A** — Material Group Number is read from API 650, Tables 4.4a and 4.4b [VERIFY].
**Q17: B** — Whether impact testing is required at all is governed by API 650, Figure 4.1a
and Figure 4.1b [VERIFY]; this is a different question than whether reported values pass.
**Q18: B** — Whether impact-test values are acceptable is governed by API 650, Table 4.5a
and Table 4.5b [VERIFY].
**Q19: D** — Reconstructed shell design thickness for a tank of this diameter is governed by
API 650, 5.6.3.2 [VERIFY].
**Q20: D** — Design-condition and hydrostatic-test-condition allowable stress are governed
by API 650, Tables 5.2a and 5.2b, paired with API 653, 8.4.2 and 8.4.3 [VERIFY].
**Q21: C** — General terms and definitions sit at RP 571, Section 2 [VERIFY], ahead of the
individual mechanism paragraphs.
**Q22: D** — Brittle Fracture sits at RP 571, 3.11 [VERIFY — see Ch 5 §5.7].
**Q23: C** — Concentration Cell Corrosion sits at RP 571, 3.19 [VERIFY — see Ch 5 §5.7].
**Q24: B** — Ethanol Stress Corrosion Cracking sits at RP 571, 3.28 [VERIFY — see Ch 5
§5.7].
**Q25: A** — Atmospheric Corrosion sits at RP 571, 3.8 [VERIFY — see Ch 5 §5.7].
**Q26: D** — Soil Corrosion sits at RP 571, 3.57 [VERIFY — see Ch 5 §5.7].
**Q27: A** — RP 575 is tested in its entirety unless a specific section is excluded [VERIFY].
**Q28: C** — The corrosion-rate/inspection-interval calculation methodology behind API 653's
own Section 4/Section 6 citations sits at RP 575, 7.1 and 7.2 [VERIFY].
**Q29: A** — Auxiliary-equipment condition (mixers, heaters, gauging devices) lives in RP
575's auxiliary-equipment content [VERIFY qualitative]; RP 575 has no BOK-stated section
number for this topic.
**Q30: C** — The weight-loaded pressure/vacuum-relief valve description sits at RP 576,
§4.3.2 [VERIFY].
**Q31: C** — Inspection, testing, maintenance, and setting guidance for weight-loaded vents
sits at RP 576, §6.7 [VERIFY].
**Q32: A** — RP 577's tested scope is the full topic list the BOK itself names [VERIFY];
there is no separate excluded-section list to route around.
**Q33: A** — Filler-metal-selection guidance lives in RP 577's filler-metal-selection guide
content [VERIFY qualitative].
**Q34: D** — RP 651's tested scope is Sections 1, 2, 3, 4, 5, 6, 8, and 11 [VERIFY].
**Q35: A** — Determination of need for cathodic protection is one of RP 651's four tested
topic areas [VERIFY].
**Q36: A** — Corrosion of aboveground steel storage tanks — the background topic behind a
cathodic-protection decision — is one of RP 651's four tested topic areas [VERIFY].
**Q37: D** — Design of cathodic-protection systems is explicitly not examined [VERIFY]; this
exam tests determining the need for CP and understanding existing CP methods, not designing a
system from scratch.
**Q38: C** — Causes of tank bottom lining failures is one of RP 652's six tested topic areas
[VERIFY].
**Q39: B** — Surface preparation requirements for lining installation is one of RP 652's six
tested topic areas [VERIFY].
**Q40: B** — Types of tank bottom lining materials is one of RP 652's six tested topic areas
[VERIFY], distinct from the causes-of-failure and application-issues areas.
**Q41: D** — General requirements, the calibration concept, and Owner/User responsibilities
sit under ASME Section V, Article 1 [VERIFY].
**Q42: A** — Radiographic examination, including IQI and marking requirements as typically
applied to tank shell seams, is governed by ASME Section V, Article 2 [VERIFY].
**Q43: C** — T-765 and T-766 are excluded from this exam's Article 7 scope even though the
yoke-and-prod technique itself is tested [VERIFY].
**Q44: C** — Liquid penetrant examination, including Mandatory Appendix II, is governed by
ASME Section V, Article 6 [VERIFY].
**Q45: D** — Manual ultrasonic pulse-echo thickness measurement is governed by ASME Section
V, Article 23, Section SE-797 [VERIFY].
**Q46: C** — This exam's Section IX scope is welding only; brazing is not covered [VERIFY].
**Q47: A** — This exam's WPS/PQR review carves out heat-treatment requirements entirely [VERIFY].
**Q48: B** — WPS/PQR qualification falls under the QW-200 series of ASME Section IX
[VERIFY].
**Q49: C** — WPQ (welder performance) qualification falls under the QW-300 series [VERIFY].
**Q50: D** — Essential-variable definitions fall under the QW-400 series [VERIFY].
