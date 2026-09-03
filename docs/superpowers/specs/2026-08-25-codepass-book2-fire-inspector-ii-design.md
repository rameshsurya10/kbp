# CodePass Book 2 — ICC Fire Inspector II (Exam 67) — Design

**Date:** 2026-08-25 · **Status:** DESIGN (awaiting user review) · **Series:** CodePass (Book 2 of 3 in the fire line)
**Working dir (to create):** `/home/development1/Desktop/kbp/CodePass-ICC/Book-02-Fire-Inspector-II/`

## 1. Decision record — why this book, and what nearly stopped it

A demand check on amazon.com (2026-08-25) returned a **negative** result for this title, and the user
elected to build it anyway to complete the fire line. That decision is recorded here so it is not
re-litigated mid-build, and so the book's goals are set realistically.

**What the check found:**

| Test | Result |
|------|--------|
| Amazon autocomplete `fire inspector 2` / `fire inspector ii` | zero suggestions |
| Books on the shelf for FI-II | zero (36 results, none FI-II) |
| Control: autocomplete `fire` | 10 suggestions — API confirmed working |

**Category-level context (Best Sellers Rank, US Books):**

| Niche | Top-3 BSR | Band |
|-------|-----------|------|
| ASVAB (benchmark) | #585 · #3,850 · #14,223 | high volume |
| Journeyman electrician / NEC | #23,373 · #30,979 · #37,724 | high volume |
| **ICC (CodePass)** | #452k · #717k · #751k | ~1 sale / 1–3 weeks |
| **CWI (WeldPass)** | #451k · #499k · #503k | ~1 sale / 1–3 weeks |
| **API 510 (PressurePass)** | #1,051,140, two unranked | near zero |

BSR→units conversions are public rules of thumb, not Amazon figures — order-of-magnitude only.

**Consequence for this book's goals.** Book 2 is a **series-completion and cross-sell** asset, not a
revenue driver. Success = a complete, credible 3-book fire line that makes the CodePass series page
worth landing on, and a Book 1 → Book 2 upgrade path. It is explicitly NOT expected to change
revenue. Scope decisions during build should favour *finishing correctly* over *maximising volume*.

The ICC fire line is exactly three certifications: **66 Fire Inspector I** (published), **67 Fire
Inspector II** (this book), **F3 Fire Plans Examiner** (Book 3). All three are offered in the 2024
edition, so the 2024 targeting holds across the line.

## 2. Verified exam facts (Gate 0)

Sourced from ICC's official Exam-67 content outline PDF, the ICC store listing, and ICC's current
national exams list (all retrieved 2026-08-25):

| Fact | Value | Confidence |
|------|-------|-----------|
| Exam ID | 67 — Fire Inspector II | Verified |
| Questions | **50 multiple-choice** | Verified (outline + store page) |
| Time limit | 2 hours | Verified (outline + store page) |
| Format | **Open book** | Verified (outline) |
| Editions offered | 2021 **and** 2024 → target **2024** | Verified (national exams list) |
| Domain weights | 20% / 36% / 22% / 22% | Verified (outline) |
| **Permitted references** | **`[VERIFY]` — UNRESOLVED** | ICC store page is JS-rendered; the permitted-reference list could not be confirmed. **Do NOT assume it matches Exam 66.** Gate-0 blocker. |
| Passing score | Not asserted anywhere in the book | Same policy as Book 1 — direct reader to iccsafe.org |

**Note the difference from Book 1:** Exam 66 is 60 questions; Exam 67 is **50**. All timing math,
per-question pacing advice, and both simulated exams must be built to 50, not copied from Book 1.

### Domain weights (Exam 67 vs Exam 66)

| Domain | Exam 67 | Exam 66 |
|--------|---------|---------|
| 01 General Inspection Administration | **20%** | 18% |
| 02 General Provisions for Fire Safety | **36%** | 47% |
| 03 Occupancies | **22%** | 17% |
| 04 Regulated Materials & Processes | **22%** | 17% |

## 3. The overlap problem — and the differentiation strategy

Joining the two official outlines on ICC's stable sub-topic codes gives an exact overlap measure:

- **22 of 26** Exam 67 sub-topics also appear on Exam 66.
- Only **4** are unique to Exam 67, together worth **12%** of the exam:
  - `0213` Installation — compare an approved plan against the installed system (4%)
  - `0211` Fire Protection inspections (4%)
  - `0212` Exposures (2%)
  - `0112` Scheduling (2%)

**88% of Exam 67 covers ground Book 1 already covers.** This creates two risks:

1. **Buyer value** — a Book 1 owner buying Book 2 would find most of it familiar, inviting
   "recycled content" reviews.
2. **Account risk (severe)** — Amazon prohibits publishing substantially similar content. This
   account is **one strike from termination**. A Book 2 that reads as a re-skin of Book 1 is an
   account-ending category of risk, not a minor one.

**The differentiation is by cognitive level, not by topic.** ICC's own scope language separates the
two certifications by verb: FI-I *identifies*; FI-II *evaluates*, *witnesses acceptance testing*, and
*compares approved plans to installed systems*, handling "complex life safety issues... height and
area limitations."

Therefore, as a binding rule for this book:

> **Every practice item is a judgment call on an invented scenario containing a defect to find.
> No item may be answerable by lookup alone.** Shared code sections are taught at FI-II evaluation
> depth. The 12% of genuinely new material receives far more than 12% of the page count.

This is harder to author than Book 1's lookup items and cannot be mass-produced. That constraint is
intentional and must not be relaxed to hit an item count — if the two conflict, cut items.

## 4. Item allocation (510 items)

**450 MCQ = 350 domain practice + 100 simulated (2 × 50-question exams). Plus 60 flashcards.**

Sizing was chosen deliberately over matching Book 1's 745 items: scenario stems consume roughly 2×
the page space of lookup stems, so item parity would produce a ~700-page book. Page count is a direct
per-copy tax (`print cost = $1.00 + pages × $0.012`), so the smaller book earns more per sale.

### Domain practice — 350 items

| Domain | Weight | Items |
|--------|--------|-------|
| 01 General Inspection Administration | 20% | 70 |
| 02 General Provisions for Fire Safety | 36% | 126 |
| 03 Occupancies | 22% | 77 |
| 04 Regulated Materials & Processes | 22% | 77 |
| **Total** | **100%** | **350** |

### Sub-topic allocation (all sums verified)

**Domain 01 (70 items)** — ten sub-topics at 2% each → **7 items each**:
`0101` Communication · `0102` Inquiry Response · `0103` Inspection Reports · `0104` Research ·
`0105` Permitting · `0108` Recordkeeping · `0109` Complaints · `0110` Appeals Correspondence ·
`0111` Legal Proceedings · `0112` Scheduling

**Domain 02 (126 items)** — mapped to chapters:

| Chapter | Sub-topics | Weight | Items |
|---------|-----------|--------|-------|
| Ch04 Egress & construction type | `0201` (6%), `0202` (2%), `0209` (2%) | 10% | 35 |
| Ch05 Readiness / access / flow / planning | `0203` (6%), `0204` (2%), `0205` (4%), `0207` (4%) | 16% | 56 |
| Ch06 Acceptance testing & plan-vs-installed | `0211` (4%), `0213` (4%) | 8% | 28 |
| Ch07 Exposures | `0212` (2%) | 2% | 7 |
| | | **36%** | **126** |

**Domain 03 (77 items):** `0301` Occupancy Classification 4% → 14 · `0302` Number of Occupants 8% → 28 ·
`0303` Inspection 10% → 35

**Domain 04 (77 items):** `0401` Industrial/Commercial 8% → 28 · `0402` Storage and Handling 10% → 35 ·
`0403` Interior Finishes 4% → 14

### Simulated exams

Two exams of **50 questions each**, mirroring the real format exactly, each internally weighted to the
Exam 67 domain split: **10 / 18 / 11 / 11**.

## 5. Chapter architecture

Deliberately **not** Book 1's domain-by-domain layout — structural distance is part of the
duplicate-content defence.

| Ch | File | Content | Items |
|----|------|---------|-------|
| 00 | `00-front-matter.md` | Front matter, ICC/IFSTA non-affiliation + no-reproduction disclaimers | — |
| 01 | `01-exam-decoded.md` | Exam 67 facts, open-book strategy, 50-question pacing math, **what changes from FI-I** (cross-sell chapter) | — |
| 02 | `02-evaluation-mindset.md` | *Identify* vs *evaluate* — the FI-II verb shift; how to read a scenario for defects | — |
| 03 | `03-domain01-admin.md` | Administration at FI-II depth: appeals correspondence, legal testimony, scheduling | 70 |
| 04 | `04-domain02a-egress-construction.md` | Egress & construction-type evaluation | 35 |
| 05 | `05-domain02b-readiness-flow-planning.md` | System readiness, emergency access, flow test, emergency planning | 56 |
| 06 | `06-domain02c-acceptance-testing.md` | **FLAGSHIP** — acceptance testing & plan-vs-installed comparison (`0213`+`0211`) | 28 |
| 07 | `07-domain02d-exposures.md` | Exposures (`0212`) | 7 |
| 08 | `08-domain03-occupancies.md` | Occupancies & occupant load at FI-II depth | 77 |
| 09 | `09-domain04-regulated-materials.md` | Regulated materials & processes | 77 |
| 10 | `10-calc-workshop.md` | Occupant load, fire flow, **height & area limits** (new for FI-II) | — |
| 11 | `11-navigation-maps.md` | FI-II-specific timed find-the-section drills | — |
| 19 | `19-practice-building-file.md` | **All-new invented buildings** — none reused from Book 1 | — |
| 21 | `21-sim-exam-1.md` | Simulated exam 1 (50 Q) | 50 |
| 22 | `22-sim-exam-2.md` | Simulated exam 2 (50 Q) | 50 |
| 24 | `24-rapid-fire-flashcards.md` | Rapid-fire flashcards | 60 |
| 99 | `99-back-matter.md` | Formula card, glossary, review request | — |

Chapters 06 and 07 cover 10% of the exam but receive flagship treatment: they are the material no
competing book teaches, and the strongest evidence this is not Book 1 repackaged.

## 6. Copyright-safe model (account is one strike from termination — non-negotiable)

Unchanged from Book 1:

- Reproduce **NO** text, tables, or figures from the IFC, IBC, or IFSTA — not a sentence, not a close
  paraphrase, not a table row.
- Teach by **section/chapter LOCATION + TOPIC + original explanation** only.
- All scenarios and data invented (all-new Practice Building File).
- Calculations taught as method + original worked examples on invented numbers; never cite a real
  code table value as fact.
- `[VERIFY]` tags on every real code-location/exam-fact claim (keyed-option lines only), stripped for
  publish via `strip_verify.py`.
- 5- and 6-gram scan of new prose against any code text before reporting.

**One addition specific to this book:** the Exam 67 content outline is itself ICC's copyrighted text.
Use its domain **names and percentages** (uncopyrightable facts). Never reproduce its descriptive
sentences.

## 7. QA gates

Carried over from Book 1 (report numbers per file before declaring any task done; all are
independently re-measured):

- Every keyed answer genuinely correct, other three genuinely wrong
- Every calculation recomputed and asserted
- Letter balance ~25% each, no run > 2, no repeated 4-window
- Keyed-option-longest ≤ 35%; ≤ 27% at > 10% margin
- Absolutes measured as **rates** — keyed vs distractor within ~8 points **in both directions**
  (Book 1 overcorrected this to a reversed tell and needed a repair pass; do not repeat)
- All items exactly 4 options; keys byte-identical between `manuscript/` and `manuscript-publish/`;
  0 residual `[VERIFY]` in the publish edition

**New, book-specific, and blocking:**

- **Cross-book overlap gate** — n-gram overlap check of the Book 2 manuscript against the Book 1
  manuscript. This gate protects the KDP account and therefore **blocks the build on failure**
  rather than warning. Concrete thresholds:
  Thresholds are **measured, not invented** — calibrated 2026-08-25 against real book pairs, comparing
  **body chapters only** (front/back matter legitimately repeats across a series and buries the signal):

  | pair | 6-gram overlap | shared 8-grams |
  |------|----------------|----------------|
  | genuinely different books (CodePass B1 vs PressurePass B3) | 0.11% | 44 |
  | well-built same series (WeldPass B1 vs B3) | 0.21% | 67 |
  | **badly-built same series (PressurePass B1 vs B2)** | **30.93%** | **28,171** |

  - **≤ 1.00%** 6-gram overlap across body chapters (~5× the worst legitimate case, ~30× below failure).
  - **≤ 150** shared 8-grams across body chapters (~2× the worst legitimate case, ~187× below failure).
  - **Zero** reused Practice Building File buildings, dimensions, occupancies, or scenario numbers.
  - Any single practice item sharing > 12 consecutive words with a Book 1 item is rejected outright.
- **Scenario gate** — every practice item must contain a scenario with a defect; any item answerable
  by lookup alone is rejected.

## 8. Build tooling

Clone Book 1's toolchain: `generate_book.py`, `kdp_style.css`, `strip_verify.py`, `compose_cover.py`.
**No `format_cover.py`.**

- `CHAPTER_ORDER` must remain **glob-driven** (`sorted(p.name for p in MANUSCRIPT_DIR.glob("*.md"))`).
  Book 1 shipped a hand-listed order trimmed to two stub files, silently omitting every domain chapter
  from the build while still reporting success. Never hand-list chapters.
- Dual manuscript: `manuscript/` (SME edition, tags intact) + `manuscript-publish/` (stripped).
- SME clearance tracked in `SME-PUNCHLIST.md` and `SME-PUNCHLIST-LOCATIONS.md`, same
  documented-evidence standard as Books 1–3 of PressurePass. Not a licensed-inspector sign-off.

## 9. Cover

Identical CodePass layout and gold accent (series identity); base hue shifts **navy → deep oxblood**
so Book 1 and Book 2 are distinguishable at thumbnail size on the series page. Real, text-free,
brand-free stock photo. Live-composited text at true 300 DPI. `SAFE = 0.45in` (0.45in, not 0.375in —
`round(0.375 * 300)` = 112px is *under* KDP's stated minimum and caused Book 1's rejection).
`verify_safe_zone()` must pass before output. Full wrap + eBook JPG + EPUB cover.
**Never upload AI-generated mockups with baked-in text.**

## 10. Production targets

| Item | Value |
|------|-------|
| Author | Marcus Vance (same as Book 1) |
| Series | CodePass, Book 2 |
| Trim | 6 × 9 |
| Estimated pages | ~480 (±15%) |
| Estimated print cost | ~$6.76 |
| Paperback price | $39.99 → **~$17.23 royalty** (0.60 × 39.99 − (1.00 + 480 × 0.012)) |
| Kindle price | $10.99 (KDP Select), 70% band |

## 11. Folded-in fix to Book 1

Book 1 teaches appeals (sub-topic `0110`) but never cites **IFC §112 Means of Appeals**, where appeals
actually live — a wrong pointer in a book whose entire value proposition is navigation. Book 2 also
covers `0110`, so §112 must be correct in both. **Correct Book 1's interior in the same pass** and
re-upload; KDP interior updates do not affect reviews, ranking, or the live listing.

Also outstanding on Book 1 and to be closed in the same pass: the topic-attribution check on
IFC §§104/105/107/113/114, and flipping the 879 punchlist rows to Cleared.

## 12. Risks & mitigations

| Risk | Severity | Mitigation |
|------|----------|------------|
| Duplicate content vs Book 1 → account termination | **Critical** | Scenario-evaluation rule; different chapter architecture; all-new building file; blocking n-gram cross-book gate |
| Code-text reproduction → account termination | **Critical** | Location-only teaching; invented data; n-gram scan; disclaimers |
| Permitted-reference list unverified | High | Gate-0 blocker — resolve before build; do not assume Exam 66's list |
| Scenario items can't be mass-produced | Medium | Sizing already cut to 450; cut items further rather than relax the scenario rule |
| Low ceiling — book may not sell | Accepted | Recorded in §1; this is a series-completion asset by explicit decision |
| Exam 67 outline revised before publish | Medium | Re-confirm outline at Gate 0 and again before upload |

## 13. Open items

- Resolve the permitted-reference list for Exam 67 (`[VERIFY]`, Gate-0 blocker).
- Set the numeric threshold for the cross-book n-gram overlap gate (implementation plan).
- Confirm pen name and price tier (assumed above: Marcus Vance, $39.99 / $10.99).
