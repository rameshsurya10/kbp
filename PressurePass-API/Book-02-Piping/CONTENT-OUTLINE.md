# CONTENT OUTLINE — API 570 Exam Prep 2026-2027: Piping Inspector Certification Prep

**Series:** PressurePass (API fixed-equipment inspector exam-prep line) · **Book 2 of 3**
Series roadmap: Book 1 = API 510 (Pressure Vessels, PUBLISH-READY/cleared) → **Book 2 = API 570
(Piping, this book)** → Book 3 = API 653 (Aboveground Storage Tanks).
**Author (pen name):** Cole Brandt (same pen name as Book 1 and the WeldPass CWI series —
deliberate, heavy CWI ↔ API 510/570 audience overlap enables cross-sell in every direction)
**Trim:** 6 × 9 in · **Target:** ~340–500 pp · **Reading level:** Grade 8–10 (technical)
**Item target:** 745 total practice items (marketed as "685 Practice Questions + 60
Rapid-Fire Flashcards" — same honest split framing Book 1 adopted 2026-07-13; never
market as "700+" or any rounded figure that blends questions and flashcards)

---

## Scope and the one hard rule

This book prepares candidates for the **API 570 Piping Inspector** certification exam: a
7.5-hour computer-based test at Prometric, split into a 110-question closed-book half and a
60-question open-book half, where the reference standards are supplied on-screen and cannot be
brought in as tabbed hard copies. The exam rewards **document-structure mastery, calculation
fluency, and applied judgment** — not recitation of code text. This book teaches exactly that
model: navigate, calculate, pass.

**COPYRIGHT HARD RULE — applies to every chapter, every table, every drill, no exceptions
(the account is one strike from termination):**

Reproduce **NO** text or tables from any of the following nine in-scope documents — not a
sentence, not a close paraphrase, not a single row or cell of a flange-rating, allowable-stress,
or quality-factor table:

1. API 570 (5th Ed, Feb 2024)
2. API RP 571 (3rd Ed, Mar 2020 — 15 listed piping mechanisms + Section 2 only)
3. API RP 574 (5th Ed, Feb 2024 + Add. 1)
4. API RP 576 (5th Ed, Sep 2024 — §5, 6.1–6.5, 7 only)
5. API RP 577 (3rd Ed, Oct 2020)
6. API RP 578 (4th Ed, Feb 2023)
7. ASME BPVC Section V (2023 Ed — Articles 1, 2, 6, 7, 9, 10, 23/SE-797 only) and Section IX
   (welding only, no brazing)
8. ASME B16.5 (2020 Ed) and ASME B31.3 (2024 Ed)
9. ASME PCC-2 (2022 Ed — 12 piping-relevant articles)

- Teach by **LOCATION + TOPIC + original explanation only.** "Pipe pressure-design thickness
  comes from B31.3 304.1.2 using S, E, and the diameter" is a fact and is safe. Writing out
  what the code *says* is not. Red-flag words that signal a slip into code prose: "shall be,"
  "shall not," or any long quoted string.
- Paragraph/table/article **numbers** and the **topic** of a provision are facts and are
  allowed. Code sentences, conditions text, notes, and figures are forbidden, full stop.
- **Every numeric input a calculation needs is stated in the problem stem** — invented,
  realistic values. Real B31.3 Appendix-A allowable-stress values and real B16.5 rating-table
  values are never cited as fact anywhere in this book.
- Formulas (Barlow `t = PD/2(SE+PY)`, corrosion rate `= Δt/Δtime`, remaining life
  `= (t_actual − t_min)/CR`, thermal expansion `ΔL = L·α·ΔT`, test-pressure ratios) are
  facts/ideas — teach them in **original words** with **original worked examples**. Never copy
  the code's surrounding conditions text, notes, or figures.
- **Two sources of truth for numbers:**
  1. Claims about the **real** exam/codes (locations, scope, logistics, eligibility, pass
     rates) → each one is a `[VERIFY]` claim, cleared only via SME sign-off in
     `SME-PUNCHLIST.md`.
  2. Drills against the book's own invented datasets use each dataset's end-of-file
     VALUES-INDEX comment as the single source of truth — no `[VERIFY]` needed, but values
     must stay internally consistent:
     - **"PressurePass Practice Piping Circuit File"** (`manuscript/19-practice-piping-file.md`)
       — invented plant, 6–8 piping-circuit data sheets (line list, TML/CML grids, injection
       points, deadlegs, soil-to-air interfaces). Tag drills **"(Practice Piping Circuit File)."**
     - **"PressurePass Practice Flange Table"** — a wholly-invented flange pressure-temperature
       rating dataset (fictional material-group labels, invented psi/bar values across a
       class × temperature grid), also housed in the same appendix file, NEVER a real B16.5
       value. Tag drills **"(Practice Flange Table)."** This is the book's fifth copyright-safe
       instrument and the largest new copyright-risk surface vs. Book 1 — every flange-rating
       drill (calculation bench station 8) runs on this table only.
- **Five copyright-safe instruments this book relies on:** (1) locations-and-concepts-only
  teaching, (2) all numeric inputs given per-problem, (3) the Practice Piping Circuit File,
  (4) formulas taught as facts in original words, (5) the Practice Flange Table.
- Front matter carries API, ASME, and ASM International non-affiliation disclaimers plus an
  explicit no-reproduction statement.

---

## Reading order & item budget

Manuscript file list (`CHAPTER_ORDER`), grouped by Part — copied verbatim from the
implementation plan's File Structure section:

| File | Chapter / Part | Teaching? | Item budget | Notes |
|---|---|---|---|---|
| `00-front-matter.md` | Front matter | No | — | title, disclaimers, how-to-use, 8-week study plan |
| **Part 1 — the exam, decoded** | | | | |
| `01-exam-decoded.md` | Ch 1 | Yes | 15 | 170/140 Qs, 110 CB + 60 OB, 7.5-h day, Feb/Jun/Oct windows, eligibility ladder, pass-rate reality, effectivity-sheet system, the 30-item B31.3 exclusion list as strategy `[VERIFY]`-heavy |
| **Part 2 — closed-book core** | | | | |
| `02-api570-code-core.md` | Ch 2 | Yes | 35 | API 570 scope, definitions, owner/user & inspector roles, certification rules, rerating authority chain |
| `03-inspection-practice-574.md` | Ch 3 | Yes | 35 | API 574 piping-component inspection: injection points, deadlegs, CUI, soil-to-air, small-bore/threaded, CML placement; interval-setting logic |
| `04-data-eval-records.md` | Ch 4 | Yes | 25 | data evaluation, CML corrosion monitoring, records & reports |
| `04b-mixed-review-1.md` | Mixed Review 1 | No (review only) | 20 | Ch 1–4 |
| `05-damage-mechanisms.md` | Ch 5 | Yes | 40 | exactly the 15 BOK-listed API 571 piping mechanisms + terms |
| `06-pressure-relief-devices.md` | Ch 6 | Yes | 25 | RP 576 (§5, 6.1–6.5, 7): device types, inspection, common deficiencies |
| `07-welding-for-inspectors.md` | Ch 7 | Yes | 30 | RP 577 + API 570/B31.3 Ch V welding rules, PWHT concepts |
| `08-wps-pqr-workshop.md` | Ch 8 | Yes | 35 | Section IX review method: essential vs non-essential variables, P-numbers (1/3/4/5/8), SMAW/GTAW/GMAW/SAW, mechanical tests, welder qualification — single-process limits per BOK; API 570 welding rules take precedence |
| `08b-mixed-review-2.md` | Mixed Review 2 | No (review only) | 20 | Ch 5–8 |
| `09-nde-methods.md` | Ch 9 | Yes | 35 | ASME V Articles 1, 2, 6, 7, 9, 10, 23 (SE-797) + B31.3 Ch VI and API 570 general NDE rules |
| `10-material-verification.md` | Ch 10 | Yes | 15 | RP 578 PMI programs |
| `11-repairs-alterations-rerating.md` | Ch 11 | Yes | 35 | API 570 repair/alteration/rerate authority chain + PCC-2's 12 tested articles as a repair-method decision map |
| `11b-mixed-review-3.md` | Mixed Review 3 | No (review only) | 20 | Ch 9–11 |
| **Part 3 — calculation bench** | | | | |
| `12-calc-bench-core.md` | Ch 12 | Yes | 45 | stations 1–4: corrosion rate/remaining life/interval · Ej weld-joint + Ec casting quality factors · pipe min-thickness & corroded MAWP (Barlow/B31.3 304.1) · pressure testing (B31.3 345) |
| `12b-calc-bench-advanced.md` | Ch 12b | Yes | 35 | stations 5–9: impact-exemption logic · preheat/PWHT · thermal expansion (App C) · flange rating & test pressure (B16.5, on Practice Flange Table) · permanent blank (304.5.3) |
| **Part 4 — open-book navigation** | | | | |
| `13-navigation-maps.md` | Ch 13 | Yes | 50 | what-lives-where maps for all 11 reference documents (adds B16.5, B31.3, API 574) + timed find-the-paragraph drills `[VERIFY]`-heaviest chapter |
| **Appendix dataset** | | | | |
| `19-practice-piping-file.md` | Appendix | No (reference) | — | invented plant: 6–8 piping-circuit data sheets (line list, TML/CML grids, injection points, deadlegs) + the PressurePass Practice Flange Table (both clearly labeled original), VALUES-INDEX comment at end of file |
| **Part 5 — simulation** | | | | |
| `21-sim-exam-closed-book.md` | Sim 1 | No (drill only) | 110 | timed 2.75 h, mirrors real closed-book half |
| `22-sim-exam-open-book.md` | Sim 2 | No (drill only) | 60 | timed 3.75 h, navigation + calculation style |
| `24-rapid-fire-drill.md` | Rapid-fire | No (drill only) | 60 | one-line recall, last-night cram |
| `99-back-matter.md` | Back matter | No | — | formula card (original layout), unit-conversion sheet, glossary, exam-day checklist, cross-sell (WeldPass + Book 1 back-sell + Book 3 forward-sell) |

**Total practice-item target: 745.** Arithmetic (Part 1 → Part 5, left to right):
15 + 35 + 35 + 25 + 20 + 40 + 25 + 30 + 35 + 20 + 35 + 15 + 35 + 20 + 45 + 35 + 50 + 110 + 60 +
60 = **745** (685 MCQ + 60 flashcards). Front matter, the mixed reviews' surrounding chapter
text, the Practice Piping Circuit File / Practice Flange Table appendix, and back matter carry
no independent item budget of their own beyond what's listed (mixed reviews DO carry their own
20-item drill blocks, counted above; the appendix and front/back matter are reference/narrative
only, contributing 0 practice items).

---

## Per-chapter teaching format (locked — mirrors the proven CDL/CWI/Book-1 pattern)

Each teaching section uses four short beats:

- **what it is** — the concept, mechanism, or method in plain words.
- **why it matters** — what it costs a candidate on the exam or in the field if missed.
- **on the test** — how the topic is typically framed on the API 570 exam.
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
patterns double-count keys, and the Practice Piping Circuit File / Practice Flange Table's
structural headings must not match the item regex.

**Calculation-item rule (locked):** for any drill item that requires a numeric solve, the
answer key shows the **full worked solution** — formula → substitution → result — compactly,
in **both unit systems** where the stem is dual-unit. Distractors for calculation items must
be plausible wrong paths (unit slip, forgot corrosion allowance, used OD for radius, wrong Ej),
never random numbers. Every keyed numeric answer must be recomputed before the chapter is
reported done — a wrong worked answer is a book-killer in this niche.

**Answer-key balance (locked):** vary the correct-answer letter toward ~25% each A/B/C/D per
file — no clustering on B, and every chapter must use D for a fair share (~1 in 4). The
correct-answer sequence must be shuffled, not just the tally (no predictable rotation, no run
longer than ~2 of any pattern; no repeated 4-letter window at any pair of positions).

Rapid-fire flashcards (`24-rapid-fire-drill.md`) use a different, one-line format:
`**1. Question?**` followed by the answer line — no A–D options, no separate key.

Navigation drills (Ch 13 + the open-book sim) are phrased as a **timed find-the-paragraph
task**: "Where does X live, and how do you get there fastest?" The keyed answer states the
**paragraph/table/article location** plus the **lookup path** plus one line of reasoning — it
never reproduces or paraphrases the provision's actual text. Every real-location answer
carries an inline `[VERIFY]` tag.

---

## Notes for drafters

- `19-practice-piping-file.md` is a **reference appendix**, not a teaching chapter; it carries
  no independent practice-item budget. It is a fully **original**, invented plant — never a
  real API/ASME data set — and must state in-text that it is a teaching fiction. Its
  end-of-file `VALUES-INDEX` HTML comment is the single source of truth for every "(Practice
  Piping Circuit File)"- and "(Practice Flange Table)"-tagged drill in the calculation bench
  and elsewhere.
- The Practice Flange Table specifically must use fictional material-group letters and invented
  psi/bar values on a realistic-but-original grid — never a real ASME B16.5 class/temperature
  rating, not even a single cell.
- Chapter 13 and both simulated exams are the **highest copyright- and accuracy-risk chapters**
  in the book — every real paragraph/table/article location cited in them must carry
  `[VERIFY]` and must be swept into `SME-PUNCHLIST.md`.
- Units: every calculation chapter teaches and drills **both US customary and SI**, mirroring
  the real exam. Worked solutions show unit handling explicitly.
- This book is grounded on the **currently published, live Feb/Jun/Oct 2026 API 570 Body of
  Knowledge** and the **2026 Publications Effectivity Sheet**, both fetched from api.org
  2026-07-15 — a lighter Gate 0 than Book 1's unpublished-BOK reconciliation. Before the SME
  pass, re-check api.org that no newer effectivity sheet has superseded this one (Gate 0 —
  see `SME-PUNCHLIST.md`).
- Book 2 cross-sells to the WeldPass CWI series and PressurePass Book 1 (API 510, back-sell,
  shared audience, same pen name) and forward-sells Book 3 (API 653) as "coming next," without
  dates.
