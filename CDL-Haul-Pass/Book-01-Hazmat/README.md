# CDL Hazmat Endorsement Study Guide 2026 — Haul Pass Book 1

**Status:** In build (started 2026-06-11)
**Series:** Haul Pass (Book 1 of 6) — see `../SERIES-OVERVIEW.md`
**Pen name:** Wade Calloway *(provisional — verify)*
**Trim:** 6 × 9, B&W · **Target:** ~150–180 pp, ~350+ original questions
**Pricing:** PB $16.99 / Kindle $6.99
**Posture:** Elevated KDP scrutiny — see `../SERIES-COMPLIANCE.md`

## Files
| File | Purpose | Status |
|---|---|---|
| `RESEARCH-BLUEPRINT.md` | H-test facts, competitor teardown, sourced-research plan | ✅ |
| `CONTENT-OUTLINE.md` | 10 chapters + 3 tests + back matter; question counts | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ✅ |
| `COVER-BRIEF.md` | Cover spec (series-consistent, Hazmat = orange/red) | ✅ |
| `manuscript/` | Front matter + 10 chapters + 3 tests + drill + back matter — **356 Qs, 168pp** | ✅ drafted |
| `research/sources/00-MASTER-49cfr-extraction.md` | Verified 49 CFR extraction (source-of-truth) | ✅ |
| `research/verify-flags.md` | 96 `[VERIFY]` flags for SME review | ✅ |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline | ✅ builds clean PDF |
| `output/CDL-Hazmat-KDP.pdf` | Built paperback interior (168pp) | ✅ |

## Build sequence (gated)
1. **Batch 0:** front matter + Ch 1–2 (low fact-risk) ← starting
2. **Sourced-research** → `research/sources/01–08`
3. **Batch 1–3:** Ch 3–10 (drafted against sources)
4. **Batch 4:** Practice Tests 1–3 + Rapid-Review Drill
5. **Batch 5:** back matter + `[VERIFY]` sweep → SME review

## Critical gates before publish
1. Every `[VERIFY]` flag cleared by a CDL/hazmat-trained reviewer.
2. Content confirmed 100% original vs. AAMVA/state manual (no lifted text/tables).
3. Non-affiliation disclaimer in front matter + listing.
4. Cover bot-scan clean (no logos/seals/#1/stars).
5. AI-disclosure = Yes; submit Tue–Thu.
6. Pen name cleared on Amazon/Goodreads.

## Build pipeline
Adapt `../../PTCB-Exam-Prep/{generate_book.py,generate_cover.py,kdp_style.css}` to 6×9. Reusable across all Haul Pass books.
