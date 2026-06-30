# CONTENT OUTLINE — CWI Exam Study Guide 2026: Part A Fundamentals

**Series:** WeldPass (welding-certification exam prep) · **Book 1 of 3**
**Author (pen name):** Marcus T. Webb *(placeholder — confirm before publish)*
**Trim:** 6 × 9 in · **Target:** ~150–170 pp · **Reading level:** Grade 8–10 (technical)

---

## Scope and the one hard rule

This book covers **Part A (Fundamentals)** of the AWS CWI examination — the
**closed-book** portion (≈150 questions). Part A is chosen deliberately as Book 1
because it is the largest single scoring block, the part candidates fail most,
and the **only part that can be written as 100% original content** with zero code
reproduction.

**HARD RULE — applies to every chapter:**
- Reproduce **NO** copyrighted code/standard text (AWS D1.1, A2.4, A3.0, ASME, API).
- Teach concepts in **original words and original diagrams**. Reference a standard
  by name and purpose; never quote, never reproduce its tables.
- Welding symbols and terminology are taught as *principles* in our own words and
  drawings — not as copies of AWS chart pages.
- Front matter carries a clear **"not affiliated with or endorsed by AWS"** disclaimer.

---

## Reading order & question budget

| File | Chapter | Teaching | Drill Qs | Notes |
|------|---------|----------|----------|-------|
| `00-front-matter` | Title, disclaimer, how-to-use, study plan | — | — | AWS disclaimer REQUIRED |
| `01-exam-at-a-glance` | The CWI Exam at a Glance | yes | 10 | 3-part structure, scoring |
| `02-inspectors-job` | The Inspector's Job — duties, ethics, QC1 | yes | 20 | high-yield, all original |
| `03-welding-processes` | Welding Processes (SMAW/GMAW/GTAW/FCAW/SAW) | yes | 30 | core fundamentals |
| `04-metallurgy-heat` | Metallurgy & Heat Effects | yes | 30 | hardest topic — HAZ, preheat, cracking |
| `04b-mixed-review-1` | Mixed Review 1 (Ch 1–4) | — | 20 | |
| `05-joints-symbols` | Joints, Weld Symbols & Terminology | yes | 30 | original diagrams only |
| `06-discontinuities-defects` | Discontinuities & Defects | yes | 30 | porosity, cracks, undercut, etc. |
| `06b-mixed-review-2` | Mixed Review 2 (Ch 5–6) | — | 20 | |
| `07-destructive-testing` | Destructive Testing | yes | 25 | tensile/bend/impact/hardness |
| `08-nondestructive-testing` | NDT (VT/PT/MT/RT/UT) | yes | 30 | biggest scoring block |
| `08b-mixed-review-3` | Mixed Review 3 (Ch 7–8) | — | 20 | |
| `09-wps-pqr-qualification` | WPS / PQR / Welder Qualification | yes | 25 | where inspectors work |
| `10-documents-records` | Documents, Reports & Records | yes | 15 | easy points |
| `11-fabrication-math` | Fabrication Math & Measurement | yes | 25 | 100% original, worked examples |
| `12-safety` | Safety | yes | 15 | easy points |
| `21-practice-exam-1` | Practice Exam 1 (timed, mixed) | — | 50 | full simulation |
| `22-practice-exam-2` | Practice Exam 2 (timed, mixed) | — | 50 | full simulation |
| `23-practice-exam-3` | Practice Exam 3 (timed, mixed) | — | 50 | full simulation |
| `24-rapid-fire-drill` | Rapid-Fire Review Drill | — | 80 | one-line recall, last-night cram |
| `99-back-matter` | Glossary, exam-day checklist, cross-sell to Book 2/3 | — | — | |

**Total question target: 700+** (≈400 chapter drills + 150 practice-exam + 80 rapid-fire +
mixed reviews). This is the "more content, higher value" mandate — well above the
250-Q CDL books, because CWI buyers pay more and expect depth.

---

## Per-chapter teaching format (locked — mirrors the proven CDL pattern)

Each teaching section uses four short beats:

- **what it is** — the concept in plain words.
- **why it matters** — what it protects / why an inspector cares.
- **on the test** — how the topic is typically asked.
- **memory hook** — a short mnemonic or one-liner.

Each chapter ends with a **drill block**: numbered MCQs (4 options, no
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
