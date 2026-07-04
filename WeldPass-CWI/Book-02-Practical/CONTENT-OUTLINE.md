# CONTENT OUTLINE — CWI Exam Study Guide 2026: Part B Practical Inspection

**Series:** WeldPass (welding-certification exam prep) · **Book 2 of 3**
**Author (pen name):** Cole Brandt
**Trim:** 6 × 9 in · **Target:** ~130–150 pp · **Reading level:** Grade 8–10 (technical)

---

## Scope and the one hard rule

This book covers **Part B (Practical Inspection)** of the AWS CWI examination — the
**hands-on portion** where candidates measure weld replicas with inspection gauges and
judge accept/reject decisions against a supplied Book of Specifications (BOS).

Part B is the portion most candidates underestimate: it is NOT an open-book code exam
(that is Part C). It requires candidates to work quickly with physical gauges against
an AWS-supplied specification booklet and physical weld replica specimens. This guide
teaches the measure-and-judge method from the ground up, ships an **original sample
Book of Specifications** (with our own acceptance values), and provides **3 original
simulated Part B exams** that mirror the format, timing pressure, and specimen types
of the real test.

**HARD RULE — applies to every chapter, every diagram, every acceptance table:**
- Reproduce **NO** copyrighted text: not AWS D1.1, A2.4, A3.0, ASME, API, and especially
  **NOT** the AWS Book of Specifications (BOS) used on the actual Part B exam.
- Every spec value, acceptance criterion, specimen description, gauge diagram, and
  report form in this book is **ORIGINAL** — created by the author, not excerpted from
  any standard or AWS exam material.
- Reference standards by **name and purpose only**; never quote, never reproduce their
  tables, tolerance values, or pass/fail criteria verbatim.
- Front matter carries a clear **"not affiliated with or endorsed by AWS"** disclaimer.
- The account is one strike from termination — violation of this rule ends the series.

---

## Reading order & question budget

| File | Chapter | Teaching | Practice items |
|------|---------|----------|----------------|
| `00-front-matter` | Title, AWS disclaimer, how-to-use, Part B exam-day plan | — | — |
| `01-partb-at-a-glance` | What Part B is: kit, replicas, BOS, scoring, timing | yes | 10 |
| `02-inspection-tools` | The gauges — fillet, Hi-Lo, undercut/V-WAC, bridge cam, caliper, loupe (original diagrams) | yes | 30 |
| `03-reading-replicas` | Recognizing discontinuities on specimens (porosity, undercut, overlap, cracks, underfill) | yes | 35 |
| `04-dimensional-measurement` | Leg / throat / reinforcement / misalignment — how to measure & read each gauge | yes | 35 |
| `04b-mixed-review-1` | Mixed Review 1 (Ch 1-4) | — | 20 |
| `05-working-the-spec` | How to work a spec book fast (using our original sample spec) | yes | 25 |
| `06-report-forms` | Filling inspection report forms; plotting; accept/reject logic | yes | 25 |
| `06b-mixed-review-2` | Mixed Review 2 (Ch 5-6) | — | 20 |
| `07-specimen-scenarios` | Bank of original "measure-then-judge" specimen problems | — | 80 |
| `08-traps-and-timing` | Common Part B traps, time management, tie-breaker tactics | yes | 20 |
| `20-sample-spec-book` | Original sample Book of Specifications (our own acceptance values) | reference | — |
| `21-sim-exam-1` | Simulated Part B Exam 1 (timed; specimens + report forms) | — | 46 |
| `22-sim-exam-2` | Simulated Part B Exam 2 | — | 46 |
| `23-sim-exam-3` | Simulated Part B Exam 3 | — | 46 |
| `24-rapid-fire-drill` | Last-night recall drill | — | 60 |
| `99-back-matter` | Glossary, exam-day checklist, cross-sell to Book 1 & Book 3 (Part C) | — | — |

**Total practice-item target: ~500** (column sums to 498). This reflects the
hands-on nature of Part B — the majority of items are applied measure-and-judge
scenarios rather than pure recall drills, which is appropriate for a practical exam.
Each simulated exam (46 Qs each) mirrors the reported Part B question count [VERIFY].

---

## Per-chapter teaching format (locked — mirrors the proven CDL/CWI pattern)

Each teaching section uses four short beats:

- **what it is** — the concept, tool, or procedure in plain words.
- **why it matters** — what it catches, what an inspector risks by missing it.
- **on the test** — how the topic is typically framed on the Part B exam.
- **memory hook** — a short mnemonic or one-liner.

Each chapter ends with a **drill block**: numbered MCQs (4 options A–D, no
"all/none of the above"), followed by an **answer key with one-line rationales**.

## Question format (locked — matches generate_book.py regex)

```
**Q1.** Stem text ends with a question mark?
A. option
B. option
C. option
D. option

**Q1: B** — one-line rationale explaining why B is right.
```

`**Q1.**` stems and `**Q1: B**` keys and `A.`–`D.` options are each force-broken
onto their own line by the build script. Vary the correct-answer position.

---

## Notes for drafters

- `20-sample-spec-book` is a **reference appendix**, not a teaching chapter; it has no
  practice items. It contains only our own invented acceptance values for the simulated
  exams — it must never reproduce or closely paraphrase any AWS BOS content.
- `07-specimen-scenarios` is a **scenario bank** only; it has no teaching prose, just
  a set of original specimen descriptions with measurements and accept/reject questions.
- All gauge diagrams in `02-inspection-tools` must be **original drawings** — do not
  reproduce manufacturer spec sheets or AWS illustration art.
- Part B cross-sells: direct readers to **Book 1 (Part A Fundamentals)** for the theory
  behind the discontinuities they are measuring, and to **Book 3 (Part C)** for the
  code-book lookup skills that complement practical inspection.
