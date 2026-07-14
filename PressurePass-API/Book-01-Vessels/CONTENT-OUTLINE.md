# CONTENT OUTLINE — API 510 Exam Prep 2026-2027: Pressure Vessel Inspector Certification Prep

**Series:** PressurePass (API fixed-equipment inspector exam-prep line) · **Book 1 of 3**
Series roadmap: Book 1 = API 510 (Pressure Vessels, this book) → Book 2 = API 570 (Piping) →
Book 3 = API 653 (Aboveground Storage Tanks).
**Author (pen name):** Cole Brandt (same pen name as the WeldPass CWI series — deliberate,
heavy CWI ↔ API 510/570 audience overlap enables cross-sell both ways)
**Trim:** 6 × 9 in · **Target:** ~340–380 pp · **Reading level:** Grade 8–10 (technical)
**Item target:** 745 total practice items (marketed as "685 Practice Questions + 60
Rapid-Fire Flashcards"; "700+" retired 2026-07-13 as a C3 defect fix — it was only
defensible if flashcards were counted as questions, and read as a content-mill tell)

---

## Scope and the one hard rule

This book prepares candidates for the **API 510 Pressure Vessel Inspector** certification
exam: a 7.5-hour computer-based test at Prometric, split into a 110-question closed-book
half and a 60-question open-book half, where the reference standards are supplied on-screen
and cannot be brought in as tabbed hard copies. The exam rewards **document-structure mastery,
calculation fluency, and applied judgment** — not recitation of code text. This book teaches
exactly that model: navigate, calculate, pass.

**COPYRIGHT HARD RULE — applies to every chapter, every table, every drill, no exceptions
(the account is one strike from termination):**

- Reproduce **NO** text from API 510, API RP 571/572/576/577/578, ASME BPVC Section V,
  ASME BPVC Section VIII Division 1, ASME BPVC Section IX, or ASME PCC-2 — not a sentence,
  not a close paraphrase, not a reproduced table (not even a single row of an
  allowable-stress or joint-efficiency table).
- Teach by **LOCATION + TOPIC + original explanation only.** "Weld joint efficiency is
  selected from [table N] using joint type and RT level" is a fact and is safe. Writing out
  what the code *says* is not. Red-flag words that signal a slip into code prose: "shall be,"
  "shall not," or any long quoted string.
- Paragraph/table/article **numbers** and the **topic** of a provision are facts and are
  allowed. Code sentences, conditions text, notes, and figures are forbidden, full stop.
- **Every numeric input a calculation needs is stated in the problem stem** — invented,
  realistic values. Real ASME Section II-D allowable-stress values and real UCS-66 curve
  values are never cited as fact anywhere in this book.
- Formulas (t = PR/(SE−0.6P), corrosion rate = Δt/Δtime, 0.433 psi/ft static head, 0.7
  fillet throat↔leg factor, etc.) are facts/ideas — teach them in **original words** with
  **original worked examples**. Never copy the code's surrounding text.
- **Two sources of truth for numbers:**
  1. Claims about the **real** exam/codes (locations, scope, logistics, eligibility, pass
     rates) → each one is a `[VERIFY]` claim, cleared only via SME sign-off in
     `SME-PUNCHLIST.md`.
  2. Drills against the book's own invented **"PressurePass Practice Vessel File"**
     (`manuscript/19-practice-vessel-file.md`) use that file's end-of-file VALUES-INDEX
     comment as the single source of truth — no `[VERIFY]` needed, but values must stay
     internally consistent. Tag such drills **"(Practice Vessel File)."**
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
| `01-exam-decoded.md` | Ch 1 | Yes | 15 | 170/140 Qs, 110 CB + 60 OB, 7.5-h day, windows, eligibility ladder, pass-rate reality, effectivity-sheet system, the official exclusion list as strategy `[VERIFY]`-heavy |
| **Part 2 — closed-book core** | | | | |
| `02-api510-code-core.md` | Ch 2 | Yes | 35 | scope, definitions, owner/user-inspector-jurisdiction roles, certification rules |
| `03-inspection-practice-intervals.md` | Ch 3 | Yes | 35 | inspection types (internal/external/on-stream/CUI), RP 572 practices, interval-setting logic |
| `04-data-eval-records.md` | Ch 4 | Yes | 25 | data evaluation concepts, corrosion-monitoring CMLs, records & reports |
| `04b-mixed-review-1.md` | Mixed Review 1 | No (review only) | 20 | Ch 1–4 |
| `05-damage-mechanisms.md` | Ch 5 | Yes | 40 | exactly the 15 BOK-listed API 571 mechanisms + terms |
| `06-pressure-relief-devices.md` | Ch 6 | Yes | 25 | RP 576: device types, inspection, common deficiencies |
| `07-welding-for-inspectors.md` | Ch 7 | Yes | 30 | RP 577 + API 510/ASME VIII welding rules, PWHT concepts |
| `08-wps-pqr-workshop.md` | Ch 8 | Yes | 35 | Section IX review method: essential vs non-essential variables, P-numbers (1/3/4/5/8), mechanical tests, welder qualification — single-process limits per BOK |
| `08b-mixed-review-2.md` | Mixed Review 2 | No (review only) | 20 | Ch 5–8 |
| `09-nde-methods.md` | Ch 9 | Yes | 35 | ASME V Articles 1, 2, 6, 7, SE-797 + VIII/510 NDE rules |
| `10-material-verification.md` | Ch 10 | Yes | 15 | RP 578 PMI programs |
| `11-repairs-alterations-rerating.md` | Ch 11 | Yes | 35 | 510 repair/alteration/rerate authority chain + PCC-2's 14 tested articles (Article 101 Introduction, taught for its orientation role, plus 13 repair-technique articles as a repair-method decision map) |
| `11b-mixed-review-3.md` | Mixed Review 3 | No (review only) | 20 | Ch 9–11 |
| **Part 3 — calculation bench** | | | | |
| `12-calc-bench-core.md` | Ch 12 | Yes | 45 | stations 1–4: corrosion rate/remaining life/intervals · joint efficiency selection · static head · internal pressure (shell + heads, both directions t↔MAWP) |
| `12b-calc-bench-advanced.md` | Ch 12b | Yes | 35 | stations 5–9: test pressure w/ temp correction · impact-exemption logic · fillet throat↔leg + opening welds · nozzle-reinforcement concepts · external-pressure rules-only |
| **Part 4 — open-book navigation** | | | | |
| `13-navigation-maps.md` | Ch 13 | Yes | 50 | what-lives-where maps for all 10 reference documents + timed find-the-paragraph drills `[VERIFY]`-heaviest chapter |
| **Appendix dataset** | | | | |
| `19-practice-vessel-file.md` | Appendix | No (reference) | — | invented plant: 6–8 vessel data sheets, thickness surveys, practice E-table (PressurePass-original, clearly labeled), VALUES-INDEX comment at end of file |
| **Part 5 — simulation** | | | | |
| `21-sim-exam-closed-book.md` | Sim 1 | No (drill only) | 110 | timed 2.75 h, mirrors real closed-book half |
| `22-sim-exam-open-book.md` | Sim 2 | No (drill only) | 60 | timed 3.75 h, navigation + calculation style |
| `24-rapid-fire-drill.md` | Rapid-fire | No (drill only) | 60 | one-line recall, last-night cram |
| `99-back-matter.md` | Back matter | No | — | formula card (original layout), unit-conversion sheet, glossary, exam-day checklist, cross-sell (WeldPass + Books 2–3 forward-sell) |

**Total practice-item target: 745.** Arithmetic: 15 + 35 + 35 + 25 + 20 + 40 + 25 + 30 + 35 +
20 + 35 + 15 + 35 + 20 + 45 + 35 + 50 + 110 + 60 + 60 = **745**. Front matter, the mixed
reviews' surrounding chapter text, the Practice Vessel File appendix, and back matter carry
no independent item budget of their own beyond what's listed (mixed reviews DO carry their
own 20-item drill blocks, counted above; the Practice Vessel File and front/back matter are
reference/narrative only, contributing 0 practice items).

---

## Per-chapter teaching format (locked — mirrors the proven CDL/CWI pattern)

Each teaching section uses four short beats:

- **what it is** — the concept, mechanism, or method in plain words.
- **why it matters** — what it costs a candidate on the exam or in the field if missed.
- **on the test** — how the topic is typically framed on the API 510 exam.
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
patterns double-count keys, and the Practice Vessel File's structural headings must not match
the item regex.

**Calculation-item rule (locked):** for any drill item that requires a numeric solve, the
answer key shows the **full worked solution** — formula → substitution → result — compactly,
in **both unit systems** where the stem is dual-unit. Distractors for calculation items must
be plausible wrong paths (unit slip, forgot corrosion allowance, used diameter instead of
radius), never random numbers. Every keyed numeric answer must be recomputed before the
chapter is reported done — a wrong worked answer is a book-killer in this niche.

**Answer-key balance (locked):** vary the correct-answer letter toward ~25% each A/B/C/D per
file — no clustering on B, and every chapter must use D for a fair share (~1 in 4). The
correct-answer sequence must be shuffled, not just the tally (no predictable rotation, no run
longer than ~2 of any pattern).

Rapid-fire flashcards (`24-rapid-fire-drill.md`) use a different, one-line format:
`**1. Question?**` followed by the answer line — no A–D options, no separate key.

Navigation drills (Ch 13 + the open-book sim) are phrased as a **timed find-the-paragraph
task**: "Where does X live, and how do you get there fastest?" The keyed answer states the
**paragraph/table/article location** plus the **lookup path** plus one line of reasoning — it
never reproduces or paraphrases the provision's actual text. Every real-location answer
carries an inline `[VERIFY]` tag.

---

## Notes for drafters

- `19-practice-vessel-file.md` is a **reference appendix**, not a teaching chapter; it carries
  no independent practice-item budget. It is a fully **original**, invented plant — never a
  real API/ASME data set — and must state in-text that it is a teaching fiction. Its
  end-of-file `VALUES-INDEX` HTML comment is the single source of truth for every "(Practice
  Vessel File)"-tagged drill in the calculation bench and elsewhere.
- Chapter 13 and both simulated exams are the **highest copyright- and accuracy-risk chapters**
  in the book — every real paragraph/table/article location cited in them must carry
  `[VERIFY]` and must be swept into `SME-PUNCHLIST.md`.
- Units: every calculation chapter teaches and drills **both US customary and SI**, mirroring
  the real exam. Worked solutions show unit handling explicitly.
- This book launches into the **September 2026** exam cycle; the chapter scope above tracks
  the currently published Sept-2025→May-2026 BOK and must be reconciled against the
  September-2026 BOK + Publications Effectivity Sheet when API publishes them (Gate 0 — see
  `SME-PUNCHLIST.md`).
- Book 1 cross-sells to the WeldPass CWI series (shared audience, same pen name) and
  forward-sells Books 2 (API 570) and 3 (API 653) as "coming next," without dates.
