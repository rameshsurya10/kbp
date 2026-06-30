# Design Spec — WeldPass Book 2: CWI Part B (Practical Inspection + Full Simulated Exams)

**Date:** 2026-06-30
**Series:** WeldPass (welding-certification exam prep)
**This book:** Part B — Practical Application of Welding Inspection
**Publish position:** **Book 2 of 3** (series renumbered — see "Renumbering" below)
**Author (pen name):** Cole Brandt *(confirmed clean KDP namespace, same as Book 1)*
**Trim:** 6 × 9 in · **Target:** ~130–150 pp · **Reading level:** Grade 8–10 (technical)
**Status:** Design approved 2026-06-30. Build now, in parallel with Book 1's SME gate.

---

## 1. Purpose

Help CWI candidates pass **Part B** of the AWS Certified Welding Inspector exam — the
hands-on "Practical Application" portion. Part B is scored on the candidate's ability
to **measure weld replicas with inspection gauges** and **judge accept/reject against a
supplied specification** under time pressure.

This is the second book *produced* in the WeldPass line and will be *published* as
Book 2 (ahead of Part C, which becomes Book 3).

## 2. The one hard rule (series-wide, inherited from Book 1)

- Reproduce **NO** copyrighted text: not AWS D1.1, not A2.4/A3.0, and **not the AWS
  Book of Specifications (BOS)** used at the real exam. The BOS is itself a controlled
  AWS document — it must never be copied or paraphrased clause-for-clause.
- Every specification value, acceptance criterion, specimen, gauge diagram, and report
  form in this book is **original content** authored for the book.
- D1.1-style acceptance values may be referenced **in original words only**, where it
  genuinely helps teaching — never as quoted tables or reproduced clauses.
- Front matter carries the **"not affiliated with or endorsed by AWS"** disclaimer.

## 3. Scope decisions (locked)

| Decision | Choice | Rationale |
|---|---|---|
| Which book | Part B (Practical Inspection + Simulated Exams) | User selected over Part C |
| Framing | Practical method + original simulated specimens/exams | Faithful to what Part B actually scores; near-zero copyright surface |
| Code reference | D1.1-style values, original words only | Part B uses the BOS, not D1.1 directly; keep copyright surface minimal |
| Publish position | Book 2 (renumber series) | Build order = publish order; cleaner for buyers |
| Sequencing | Build now, in parallel with Book 1 | Drafting carries no KDP risk; both clear SME-gate before publish |

## 4. Architecture — Approach C (Hybrid)

The design problem: the real exam is hands-on (physically measuring plastic replicas),
but a printed book cannot put a gauge in the reader's hand. Approach C solves this by
mirroring Book 1's proven **teach → drill → simulate** arc, adapted to practical skills:

1. **Tool mastery** — teach each inspection gauge with original diagrams (what it
   measures, how to read it).
2. **Method** — how to work a specification fast and fill inspection report forms;
   the accept/reject decision logic.
3. **Specimen scenarios** — a large bank of original "here are the measured readings on
   this specimen — now judge it against the spec" problems. This isolates the
   *judgment* skill that Part B actually scores.
4. **Simulate** — 3 full timed simulated Part B exams, each using an **original** sample
   Book of Specifications authored for this book.

### Per-chapter teaching format (locked — mirrors Book 1 / the proven CDL pattern)

Four short beats per teaching section:
- **what it is** — the concept in plain words
- **why it matters** — what it protects / why an inspector cares
- **on the test** — how the topic is typically asked
- **memory hook** — a short mnemonic or one-liner

Each chapter ends with a **drill block**: numbered MCQs (4 options, no "all/none of the
above"), followed by an **answer key with one-line rationales**. Specimen-scenario and
simulated-exam items additionally show the worked measurement reasoning.

## 5. Content outline

| File | Chapter | Teaching | Practice items |
|------|---------|----------|----------------|
| `00-front-matter` | Title, AWS disclaimer, how-to-use, Part B exam-day plan | — | — |
| `01-partb-at-a-glance` | What Part B is: kit, replicas, BOS, scoring, timing | yes | 10 |
| `02-inspection-tools` | The gauges — fillet, Hi-Lo, undercut/V-WAC, bridge cam, caliper, loupe (original diagrams) | yes | 30 |
| `03-reading-replicas` | Recognizing discontinuities on specimens (porosity, undercut, overlap, cracks, underfill) | yes | 35 |
| `04-dimensional-measurement` | Leg / throat / reinforcement / misalignment — how to measure & read each gauge | yes | 35 |
| `04b-mixed-review-1` | Mixed Review 1 (Ch 1–4) | — | 20 |
| `05-working-the-spec` | How to work a spec book fast (using our original sample spec) | yes | 25 |
| `06-report-forms` | Filling inspection report forms; plotting; accept/reject logic | yes | 25 |
| `06b-mixed-review-2` | Mixed Review 2 (Ch 5–6) | — | 20 |
| `07-specimen-scenarios` | Bank of original "measure-then-judge" specimen problems | — | 60 |
| `08-traps-and-timing` | Common Part B traps, time management, tie-breaker tactics | yes | 20 |
| `20-sample-spec-book` | Original sample Book of Specifications (our own acceptance values) | reference | — |
| `21-sim-exam-1` | Simulated Part B Exam 1 (timed; specimens + report forms) | — | ~46 |
| `22-sim-exam-2` | Simulated Part B Exam 2 | — | ~46 |
| `23-sim-exam-3` | Simulated Part B Exam 3 | — | ~46 |
| `24-rapid-fire-drill` | Last-night recall drill | — | 60 |
| `99-back-matter` | Glossary, exam-day checklist, cross-sell to Book 1 & Book 3 (Part C) | — | — |

**Item target: ~500** (chapter drills + 60 scenarios + ~138 simulated-exam + 60
rapid-fire + mixed reviews). Above Book 1's 700-Q raw count in *value density* because
practical items carry worked reasoning; raw count is lower but each item is heavier.

## 6. Components & tooling (reuse from Book 1)

Copy into `WeldPass-CWI/Book-02-Practical/` and edit the header constants only:

- `generate_book.py` — set `TITLE`, `AUTHOR` (Cole Brandt), `SLUG` (`CWI-PartB-Practical`),
  `CHAPTER_ORDER` to the outline above. Strips drafting-notes/comments at build; leaves
  `[VERIFY]` tags in until SME clearance.
- `compose_cover.py` / `compose_paperback.py` — cover + KDP wrap, same pipeline as Book 1.
- `kdp_style.css` (+ optional `kindle_style.css`) — unchanged.
- `manuscript/` — one `.md` per outline row.
- `CONTENT-OUTLINE.md`, `KDP-LISTING.md`, `SME-PUNCHLIST.md` — book-specific.

Outputs (in `output/`): KDP paperback PDF, Kindle EPUB + DOCX, HTML, cover eBook JPG +
wrap PDF. Build modes inherited: `--smoke`, `--pdf`, `--epub`, `--clean`.

## 7. Data flow

Manuscript `.md` (with drafting scaffolding + `[VERIFY]` tags)
→ `generate_book.py` strips notes/comments, concatenates in `CHAPTER_ORDER`
→ pandoc → HTML → WeasyPrint → KDP PDF; pandoc → EPUB/DOCX
→ `compose_cover.py` / `compose_paperback.py` → cover assets.

## 8. Error handling / quality gates

- Missing manuscript files are skipped with a warning (partial batch builds work).
- `[VERIFY]` tags are **intentionally left visible** in any pre-SME build so unverified
  facts (gauge tolerances, exam timing, scoring rules) are obvious.
- `SME-PUNCHLIST.md` enumerates every claim needing subject-matter-expert sign-off.
- **No publish** until the SME gate clears all `[VERIFY]` items — same gate as Book 1.

## 9. Renumbering side task

The series currently cross-sells Part C as Book 2 and Part B as Book 3. Since Part B now
publishes as Book 2:

- Update `Book-01-Fundamentals/manuscript/99-back-matter.md` "Keep Going" section:
  Book 2 = Part B (this book), Book 3 = Part C (Code-Book Navigation).
- This book's `99-back-matter.md` cross-sells back to Book 1 (Part A) and forward to
  Book 3 (Part C).
- New book folder named `Book-02-Practical`.

## 10. Out of scope (YAGNI)

- No physical/printed gauge templates or punch-out tools.
- No reproduction of any real code or the real BOS (hard rule).
- No Part C (D1.1 navigation) content — that's Book 3.
- No publish/upload actions in this build cycle (SME gate first).

## 11. Build sequence

1. Scaffold `Book-02-Practical/` + copy tooling, edit constants.
2. Write `CONTENT-OUTLINE.md`.
3. Draft manuscript chapter-batch by batch (front matter + tools first).
4. Smoke-build to verify pipeline.
5. Full build (PDF/EPUB/DOCX).
6. Cover.
7. `SME-PUNCHLIST.md` + renumber side task.
8. Hand off for SME review. (No publish.)

## 12. Git note

Per project convention, the user handles all git commits in the kbp repo manually. This
spec is written to disk but **not committed by the agent**; the user commits after review.
