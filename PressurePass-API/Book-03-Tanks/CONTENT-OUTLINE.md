# CONTENT OUTLINE — API 653 Exam Prep 2026-2027: Aboveground Storage Tank Inspector Certification Prep

**Series:** PressurePass (API fixed-equipment inspector exam-prep line) · **Book 3 of 3 (FINAL)**
Series roadmap: Book 1 = API 510 (Pressure Vessels, PUBLISHED) → Book 2 = API 570 (Piping,
PUBLISHED) → **Book 3 = API 653 (Aboveground Storage Tanks, this book)** — completes the series.
**Author (pen name):** Cole Brandt (same pen name as Books 1–2 and the WeldPass CWI series —
deliberate, heavy CWI ↔ API 510/570/653 audience overlap enables cross-sell in every direction)
**Trim:** 6 × 9 in · **Target:** ~340–530 pp · **Reading level:** Grade 8–10 (technical)
**Item target:** 745 total practice items (marketed as "685 Practice Questions + 60
Rapid-Fire Flashcards" — same honest split framing Books 1 and 2 use; never market as "700+"
or any rounded figure that blends questions and flashcards)

---

## Scope and the one hard rule

This book prepares candidates for the **API 653 Aboveground Storage Tank Inspector**
certification exam: a 7.5-hour computer-based test at Prometric, split into a 110-question
closed-book half (2.75 h) and a 60-question open-book half (3.75 h), where the reference
standards are supplied on-screen and cannot be brought in as tabbed hard copies. The exam
rewards **document-structure mastery, calculation fluency, and applied judgment** — not
recitation of code text. This book teaches exactly that model: navigate, calculate, pass.

**COPYRIGHT HARD RULE — applies to every chapter, every table, every drill, no exceptions
(the account is one strike from termination):**

Reproduce **NO** text or tables from any of the following ten in-scope documents — not a
sentence, not a close paraphrase, not a single row or cell of a joint-efficiency, allowable-stress,
or settlement-acceptance table:

1. API Standard 653 (Tank Inspection, Repair, Alteration, Reconstruction — the core code;
   entire document unless excluded)
2. API Standard 650 (Welded Steel Tanks for Oil Storage — the tank design/construction code;
   the API-653 analog of Book 2's B31.3 / Book 1's ASME VIII)
3. API RP 571 (10 listed tank damage mechanisms + Section 2 terms only)
4. API RP 575 (Inspection Practices for Atmospheric & Low-pressure Storage Tanks — entire
   document unless excluded; the tank analog of Book 2's RP 574 / Book 1's RP 572)
5. API RP 576 (§4.3.2 and §6.7 only — weight-loaded pressure/vacuum-relief valve, minimal scope)
6. API RP 577 (welding processes, inspection, metallurgy)
7. API RP 651 (Cathodic Protection of Aboveground Petroleum Storage Tanks — tank-unique,
   with a stated "not examined on" exclusion list)
8. API RP 652 (Lining of Aboveground Petroleum Storage Tank Bottoms — tank-unique)
9. ASME BPVC Section V (Articles 1, 2, 6 incl. Mandatory Appendix II, 7 — yoke & prod only,
   excluding T-765/T-766 — and 23/SE-797 only)
10. ASME BPVC Section IX (welding only, no brazing; PQR/WPS on the exam do NOT include
    heat-treatment requirements)

There is **NO ASME PCC-2, NO ASME B16.5, NO ASME B31.3, and NO ASME Section VIII** in this
book — API 653 handles repair, alteration, and reconstruction internally.

- Teach by **LOCATION + TOPIC + original explanation only.** "Maximum fill height comes from
  API 653 §4.3.3.1 using S, E, t_min, D, and G" is a fact and is safe. Writing out what the
  code *says* is not. Red-flag words that signal a slip into code prose: "shall be," "shall
  not," or any long quoted string.
- Paragraph/table/annex/article **numbers** and the **topic** of a provision are facts and are
  allowed. Code sentences, conditions text, notes, and figures are forbidden, full stop.
- **Every numeric input a calculation needs is stated in the problem stem** — invented,
  realistic values. Real API 653 Table 4.2 joint-efficiency values and real API 650
  allowable-stress or settlement-acceptance values are never cited as fact anywhere in this book.
- Formulas (remaining life `= (t_actual − t_min)/CR`, corrosion averaging, **maximum fill
  height `H = S·E·t_min / (2.6·D·G)`**, settlement cosine-curve fit) are facts/ideas — teach
  them in **original words** with **original worked examples**. Never copy the code's
  surrounding conditions text, notes, or figures.
- **Two sources of truth for numbers:**
  1. Claims about the **real** exam/codes (locations, scope, logistics, eligibility, pass
     rates) → each one is a `[VERIFY]` claim, cleared only via SME sign-off in
     `SME-PUNCHLIST.md`.
  2. Drills against the book's own invented dataset use the dataset's end-of-file
     VALUES-INDEX comment as the single source of truth — no `[VERIFY]` needed, but values
     must stay internally consistent:
     - **"PressurePass Practice Tank File"** (`manuscript/19-practice-tank-file.md`) —
       invented aboveground storage tank: shell-course data (diameters, nominal thicknesses,
       materials, corrosion allowance), bottom-plate thickness readings, a settlement-survey
       point set (for cosine-curve/edge-settlement drills), roof and nozzle data, and dated
       thickness histories per location. Tag drills **"(Practice Tank File)."**
     - **Joint-efficiency drills** use invented practice E-selection values in the stem
       (teaching the API 653 Table 4.2 / API 650 §8.1 *lookup method*; never a real table
       value). No separate flange-rating table exists in this book — Book 2's Practice Flange
       Table has no Book 3 analog.
- **Copyright-safe instruments this book relies on:** (1) locations-and-concepts-only teaching,
  (2) all numeric inputs given per-problem, (3) the Practice Tank File, (4) formulas taught as
  facts in original words, (5) invented joint-efficiency practice values.
- Front matter carries API, ASME, and ASM International non-affiliation disclaimers plus an
  explicit no-reproduction statement.

---

## Reading order & item budget

Manuscript file list (`CHAPTER_ORDER`), grouped by Part — copied verbatim from the
implementation plan's File Structure section:

```
00-front-matter.md                     —   title, disclaimers, how-to-use, 8-week study plan
# Part 1
01-exam-decoded.md                     15  170/140, 110 CB + 60 OB, 7.5-h day, March/Jul/Nov windows,
                                           eligibility, effectivity system, excluded-topics list as strategy
# Part 2 — closed-book core
02-api653-code-core.md                 35  API 653 scope, defs, inspection types & intervals, suitability-for-service
02b-repair-alteration-reconstruction.md 30 API 653 repair/alteration/reconstruction/rerating authority chain
                                           (replaces Book 2's PCC-2 chapter — API 653 handles repair itself)
03-inspection-practice-575.md          40  API 575 AST inspection: external/internal, floor/shell/roof/appurtenances, MRT
04-data-eval-records.md                25  data evaluation, corrosion monitoring, records & reports
04b-mixed-review-1.md                  20  Ch 1–3 + 2b
05-damage-mechanisms.md                35  the 10 BOK-listed API 571 tank mechanisms + Section 2 terms
06-cathodic-protection-651.md          30  API RP 651 cathodic protection (tank-unique)
07-linings-652.md                      20  API RP 652 tank-bottom linings (tank-unique)
08-relief-and-welding.md               30  RP 576 §4.3.2/6.7 (weight-loaded PV valve, minimal) + RP 577 welding
09-wps-pqr-workshop.md                 35  Section IX WPS/PQR/WPQ review (no heat-treatment per BOK)
09b-mixed-review-2.md                  20  Ch 5–9
10-nde-methods.md                      30  ASME V Articles 1, 2, 6, 7 (yoke/prod), 23 (SE-797)
10b-mixed-review-3.md                  20  Ch 6–10
# Part 3 — calculation bench
12-calc-bench-core.md                  45  stations 1–5: metal loss/corrosion averaging/remaining life/interval ·
                                           joint efficiency E · max fill height H=SEt/(2.6DG) · weld sizes · hot tapping
12b-calc-bench-advanced.md             35  stations 6–9: settlement evaluation (cosine-curve/edge) · settlement points ·
                                           impact-exemption · existing-shell minimum thickness
# Part 4 — open-book navigation
13-navigation-maps.md                  50  what-lives-where maps for all 10 documents + timed find-the-paragraph drills
# Appendix dataset
19-practice-tank-file.md               —   invented tank: shell courses, bottom readings, settlement survey, VALUES-INDEX
# Part 5 — simulation
21-sim-exam-closed-book.md             110 timed 2.75 h
22-sim-exam-open-book.md               60  timed 3.75 h
24-rapid-fire-drill.md                 60  one-line flashcards (last-night cram)
99-back-matter.md                      —   formula card, unit sheet, glossary, checklist, cross-sell (Books 1&2 + WeldPass)
```

**Total practice-item target: 745.** Budget arithmetic (Part 1 → Part 5, left to right):

15 + 35 + 30 + 40 + 25 + 20 + 35 + 30 + 20 + 30 + 35 + 20 + 30 + 20 + 45 + 35 + 50 + 110 + 60 =
**685 MCQ** + 60 flashcards = **745 total**.

**Sum verified arithmetically: 685.** (Running total by term: 15, 50, 80, 120, 145, 165, 200,
230, 250, 280, 315, 335, 365, 385, 430, 465, 515, 625, 685 — the last two terms are the two
simulated exams, 110 + 60, bringing the running total from 515 to 685.) Front matter, the mixed
reviews' surrounding chapter text, the Practice Tank File appendix, and back matter carry no
independent item budget of their own beyond what's listed (mixed reviews DO carry their own
20-item drill blocks, counted above; the appendix and front/back matter are reference/narrative
only, contributing 0 practice items).

---

## Per-chapter teaching format (locked — mirrors the proven CDL/CWI/Books-1-2 pattern)

Each teaching section uses four short beats:

- **what it is** — the concept, mechanism, or method in plain words.
- **why it matters** — what it costs a candidate on the exam or in the field if missed.
- **on the test** — how the topic is typically framed on the API 653 exam.
- **memory hook** — a short mnemonic or one-liner.

**Damage-mechanism template (Ch 5 only, in place of the four-beat format above):** what it is
/ where it lives (susceptible materials & equipment) / what it looks like (morphology) /
critical factors / on the test / memory hook.

Each teaching chapter ends with a **drill block**: numbered MCQs (4 options A–D, no
"all/none of the above"), followed by an **answer key with one-line rationales** (calculation
items get the full worked solution — see format below).

---

## Question format (locked — matches generate_book.py regex)

```
**Q1.** Stem text ends with a question mark?
A. option
B. option
C. option
D. option

**Q1: B** — one-line rationale explaining why B is right.
```

`**Q1.**` stems, `**Q1: B**` keys, and `A.`–`D.` options are each force-broken onto their own
line by the build script. Item counting uses the STEMS-ONLY pattern `^\*\*Q[0-9]+\.` — loose
patterns double-count keys, and the Practice Tank File's structural headings must not match the
item regex or the flashcard regex `^\*\*[0-9]+\.\s`.

**Calculation-item rule (locked):** for any drill item that requires a numeric solve, the
answer key shows the **full worked solution** — formula → substitution → result — compactly,
in **both unit systems** where the stem is dual-unit. Distractors for calculation items must
be plausible wrong paths (unit slip, forgot corrosion allowance, used diameter for radius,
wrong E), never random numbers. Every keyed numeric answer must be recomputed before the
chapter is reported done — a wrong worked answer is a book-killer in this niche.

**Answer-key balance (locked):** vary the correct-answer letter toward ~25% each A/B/C/D per
file — no clustering on B, and every chapter must use D for a fair share (~1 in 4). The
correct-answer sequence must be shuffled, not just the tally (no predictable rotation, no run
longer than ~2 of any pattern; no repeated 4-letter window at any pair of positions).

Rapid-fire flashcards (`24-rapid-fire-drill.md`) use a different, one-line format:
`**1. Question?**` followed by the answer line — no A–D options, no separate key.

Navigation drills (Ch 13 + the open-book sim) are phrased as a **timed find-the-paragraph
task**: "Where does X live, and how do you get there fastest?" The keyed answer states the
**paragraph/table/annex/article location** plus the **lookup path** plus one line of
reasoning — it never reproduces or paraphrases the provision's actual text. Every real-location
answer carries an inline `[VERIFY]` tag.

---

## Notes for drafters

- `19-practice-tank-file.md` is a **reference appendix**, not a teaching chapter; it carries no
  independent practice-item budget. It is a fully **original**, invented aboveground storage
  tank — never a real API/ASME data set — and must state in-text that it is a teaching
  fiction. Its end-of-file `VALUES-INDEX` HTML comment is the single source of truth for
  every "(Practice Tank File)"-tagged drill in the calculation bench and elsewhere.
- Chapter 13 and both simulated exams are the **highest copyright- and accuracy-risk chapters**
  in the book — every real paragraph/table/annex/article location cited in them must carry
  `[VERIFY]` and must be swept into `SME-PUNCHLIST.md` (or `SME-PUNCHLIST-LOCATIONS.md` if the
  location count exceeds ~30, mirroring Books 1–2).
- Units: every calculation chapter teaches and drills **both US customary and SI**, mirroring
  the real exam; note that some API 653 tables (e.g., Table 4.1a/4.1b) are single-unit and
  must be used as the question presents — this is itself a teaching point, not a contradiction
  of the dual-unit claim.
- **The 10 tested API 571 tank damage mechanisms** (RP 571 paragraph numbers) — EXACTLY these,
  no more/fewer: Atmospheric Corrosion (3.8), Brittle Fracture (3.11), Caustic Corrosion (3.14),
  Caustic SCC (3.15), Concentration Cell Corrosion (3.19), CUI (3.22), Ethanol SCC (3.28), MIC
  (3.45), Soil Corrosion (3.57), Sulfuric Acid Corrosion (3.62) + Section 2 terms. Brittle
  Fracture, Concentration Cell, Ethanol SCC, and Sulfuric Acid Corrosion are TANK-specific and
  are NOT in Book 1's vessel set or Book 2's piping set — a wrong list (adding a 510/570-only
  mechanism, or dropping one) is a Critical defect.
- **The 9 calculation-bench stations** (tank-specific — see the reading-order table above for
  file placement): (1) metal loss/corrosion averaging/rate/remaining life/remaining CA/interval
  (API 653 §4/§6, API 575 §7.1/7.2); (2) joint efficiency E (API 653 Table 4.2/§12; API 650
  §8.1 — method only); (3) maximum fill height `H = S·E·t_min/(2.6·D·G)` (API 653 §4.3.3.1 —
  the signature AST calc); (4) weld sizes for shell & roof openings; (5) hot tapping; (6)
  settlement evaluation — cosine-curve (planar/rigid tilt vs out-of-plane) + edge settlement
  (API 653 Annex B); (7) number of settlement measurement points; (8) impact-test exemption;
  (9) existing tank shell minimum thickness.
- This book is grounded on the **currently published, live March/July/November 2026 API 653
  Body of Knowledge** ("Replaces March 2025"), fetched from api.org 2026-07-20 and saved to
  `.superpowers/sdd/API653-BOK-2026.txt` — a lighter Gate 0 than a book launched against an
  unpublished future BOK. Before the SME pass, re-check api.org that no newer effectivity
  sheet has superseded this one (Gate 0 — see `SME-PUNCHLIST.md`).
- Book 3 cross-sells to the WeldPass CWI series and PressurePass Books 1 (API 510) and 2 (API
  570) — both PUBLISHED, back-sell, shared audience, same pen name — and, being the final book
  in the series, back-matter should frame the three-book set as complete rather than
  forward-selling a "coming next" book.
