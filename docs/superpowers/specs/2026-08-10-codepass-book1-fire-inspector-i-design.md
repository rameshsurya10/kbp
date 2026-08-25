# CodePass Book 1 — ICC Fire Inspector I (Exam 66) — Design

**Date:** 2026-08-10 · **Status:** DESIGN (awaiting user review) · **Series:** CodePass (new vertical)
**Working dir (to create):** `/home/development1/Desktop/kbp/CodePass-ICC/Book-01-Fire-Inspector-I/`

## 1. Overview & positioning

CodePass is a new premium exam-prep series for **ICC (International Code Council) certification exams**, chosen after a 12-agent US-market niche sweep (2026-08-10) as the strongest next vertical after the completed PressurePass API series. The strategic thesis: ICC exams are **open-book, code-navigation** exams — the exact skill the publisher already teaches profitably for API 510/570/653 and WeldPass CWI Part C. AI-churned "1,000-question" dumps cannot teach genuine code navigation; a disciplined navigation-first guide can.

**Book 1 = ICC Fire Inspector I, Exam 66, 2024 edition.** Lead beachhead chosen over B1 Residential Building Inspector because the B1 shelf is actively AI-flooding now, while the ICC-66-specific navigation angle is underserved (incumbents are either expensive institutional NFPA/IFSTA titles or a single aging workbook).

- **Pen name:** NEW fire/building-code persona — **proposed: "Marcus Vance"** (provisional; confirm or replace at spec review). Distinct from Cole Brandt (PressurePass/WeldPass), which reads as a petroleum/welding inspector.
- **Price:** $49.99 paperback / $12.99 Kindle (Kindle enrolled in KDP Select), matching the series-mate norm; ICC incumbents run $40–65 and buyers already spend $600–1,200 on the code books, so premium is supported.
- **Trim / build:** 6×9, same WeasyPrint pipeline as PressurePass (clone `generate_book.py`, `kdp_style.css`, `strip_verify.py`, `compose_cover.py`).

## 2. Verified exam facts (Gate-0 anchored)

Sourced from ICC's official Exam-66 content outline and ICC store/support (2026-08-10):

- **Exam 66 — Fire Inspector I.** 60 multiple-choice questions · 2-hour limit · **open book**.
- **On-demand, year-round** — no fixed testing windows (PRONTO remote proctoring 24/7, schedulable up to 90 min ahead; Pearson VUE by appointment, exam valid 1 year from purchase). *No window dependency for marketing.*
- Min age 18; no work experience required.
- **Referenced materials (2024 edition — the target):** 2024 IFC + 2024 IBC **+ IFSTA _Fire Inspection and Code Enforcement_, 8th ed.** (The 2021 edition of the exam uses only 2021 IFC + IBC — NOT our target.)
- **Domain weights (map all practice items to these exactly):**
  - 01 General Inspection Administration — **18%** (communication, permits, plan review, recordkeeping, complaints, appeals, legal)
  - 02 General Provisions for Fire Safety — **47%** (means of egress, construction types, system readiness, emergency access, fire flow, emergency planning, fire protection plan, hazardous conditions)
  - 03 Occupancies — **17%** (classification, occupant load calculation, occupancy-group inspection)
  - 04 Regulated Materials & Processes — **17%** (industrial/commercial, storage & handling, interior finishes, fire growth)
- **Passing score:** `[VERIFY]` — ICC does not cleanly publish it (commonly cited as a scaled 75). Book will direct candidates to confirm on iccsafe.org rather than assert a number.

**Editions:** I-Codes run 2021 → 2024 → **2027** (in development; no 2026 edition exists). Targeting 2024 gives ~2–3 years shelf life before 2027.

**Gate 0 before build:** reconcile every code-location claim against the current 2024 IFC/IBC and IFSTA 8th ed., and re-confirm the Exam-66 outline hasn't been revised.

## 3. Copyright-safe model (account is one strike from termination — non-negotiable)

- Reproduce **NO** text, tables, or figures from the IFC, IBC, or IFSTA — not a sentence, not a close paraphrase, not a table row.
- Teach by **section/chapter LOCATION + TOPIC + original explanation** only. The open-book exam skill *is* "find the provision fast," so navigation teaching is both the value proposition and the copyright-safe method.
- All practice scenarios/data invented ("CodePass Practice Building File" analog to the PressurePass Practice Tank File).
- Occupant-load and fire-flow calculations taught as method + original worked examples on invented numbers; never cite a real code table value as fact.
- `[VERIFY]` tags on every real code-location/exam-fact claim (keyed-option lines only), stripped for publish via `strip_verify.py`. Front matter carries ICC/IFSTA non-affiliation + no-reproduction disclaimers.
- Copyright self-check: 5- and 6-gram n-gram scan of new prose vs any code text before reporting.

## 4. Interior architecture (745 items = 685 MCQ + 60 flashcards, series parity)

Five parts, mirroring the proven PressurePass structure, adapted to the open-book fire-code exam:

1. **Part 1 — The Exam Decoded.** Exam-66 facts, the open-book *strategy* (tabbing/indexing the IFC, IBC, and IFSTA; time-per-question math; elimination tactics), and a study plan. The "decode the format" opener.
2. **Part 2 — Core Knowledge by Code Location.** The four domains taught in original words with pointers to where each concept lives in the 2024 IFC/IBC/IFSTA. Chapter allocation follows the domain weights (see below).
3. **Part 3 — Code Navigation Maps (flagship).** Timed "find-the-section" drills across all three references — the exact tested skill and the anti-AI differentiator. ICC analog of the PressurePass navigation-maps chapter.
4. **Part 4 — Practice Questions by domain.** ~685 original MCQs; answer keys give the **lookup path** ("2024 IFC Ch. 10 → egress capacity"), never copied text.
5. **Part 5 — 2 Simulated Exams + 60 Rapid-Fire Flashcards.** Two full timed 60-Q open-book sims, fully worked; flashcards for fast section-location recall.

**Item allocation to domain weights (of ~685 MCQ):** Admin ~18% (~123), Fire Safety Provisions ~47% (~322), Occupancies ~17% (~116), Regulated Materials ~17% (~116). The two 60-Q sims mirror the same weighting.

**Answer-key quality / gameability (carry over PressurePass conventions):** every keyed answer genuinely correct, other three genuinely wrong; recompute every occupant-load/fire-flow number; letter balance ~25% each with no run >2; keyed-option-longest ≤35% by >10% margin; formatting symmetry across options; absolutes measured as rates. Report these numbers per file before declaring a task done; they are independently re-measured.

## 5. Build tooling & QA

- Clone the PressurePass Book-03 toolchain: `generate_book.py`, `kdp_style.css`, `strip_verify.py`, `compose_cover.py`, `compose_paperback.py`. No `format_cover.py`.
- Dual manuscript: `manuscript/` (SME edition, `[VERIFY]` intact) + `manuscript-publish/` (tags stripped; verify 685 items all 4 options, 0 residual tags, keys byte-identical).
- SME clearance = documented-evidence pass vs ICC outline + 2024 code references + public fire-inspection literature (same standard that cleared Books 1–3 of PressurePass), tracked in `SME-PUNCHLIST.md` and `SME-PUNCHLIST-LOCATIONS.md`. Not a licensed-inspector sign-off; optional final SME spot-check noted.

## 6. Cover

Trade-cover style at true 300 DPI, live-composited text (the navy+gold split-panel method proven on PressurePass Book 3, or a fire-themed palette TBD at cover stage). Real, text-free, brand-free fire-inspection / commercial-building stock photo. Full wrap + eBook + EPUB. Never upload AI-baked mockups.

## 7. Series roadmap (the CodePass ladder)

Book 1 validates the template; the ICC catalog (37 code-professional certs) is the ladder:
1. **Fire Inspector I (Exam 66)** — this book.
2. **Fire Inspector II (Exam 67)** — direct sequel, F1→F2 cross-sell.
3. **Fire Plans Examiner** — completes the fire line.
4. Then branch to the building-trades inspector line (B1/B2 residential/commercial, or P1/M1/E1 → Combination Inspector capstone) as separate CodePass books.

## 8. Risks & mitigations

- **Copyright (highest):** mitigated by location-only teaching + invented data + n-gram self-check + disclaimers.
- **Edition drift:** 2024 chosen for shelf life; Gate 0 re-confirms outline/editions before build; 2027 is years out.
- **IFSTA third reference adds scope:** manageable — one more "teach where it lives" target; navigation chapter covers all three.
- **B1 AI-flood spillover:** avoided by leading with the less-saturated Fire Inspector I keyword.
- **Passing score unverified:** hedged to "confirm on iccsafe.org," not asserted.

## 9. Open items for spec review

- Confirm/replace the proposed pen name "Marcus Vance."
- Confirm cover palette direction (reuse navy+gold vs a fire-themed treatment) — can defer to cover stage.
