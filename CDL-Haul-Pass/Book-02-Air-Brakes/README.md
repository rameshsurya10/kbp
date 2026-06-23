# CDL Air Brakes Study Guide 2026 — Haul Pass Book 2

**Status:** In build (started 2026-06-12)
**Series:** Haul Pass (Book 2 of 6) — see `../SERIES-OVERVIEW.md`
**Pen name:** Wade Calloway *(cleared 2026-06-12 — see Book 1 memory)*
**Trim:** 6 × 9, B&W · **Target:** ~150–175 pp, ~300+ original questions
**Pricing:** PB $16.99 / Kindle $6.99 *(confirm vs. RESEARCH-MARKET)*
**Posture:** Elevated KDP scrutiny — see `../SERIES-COMPLIANCE.md`

## What's different about this book
Air Brakes is a **restriction removal** (clears the "L" no-air-brakes restriction), not an endorsement. No TSA check, no air-brakes-specific ELDT gate. Content is more **procedural** (the seven-step air-brake check) and built on **safety-critical psi numbers** — accuracy bar is high.

## Files
| File | Purpose | Status |
|---|---|---|
| `RESEARCH-BLUEPRINT.md` | Air-brakes test facts, sourced-research plan | ✅ |
| `RESEARCH-MARKET.md` | Live Amazon competitor teardown + winnability + keywords + pricing | ⏳ (Trend Researcher) |
| `CONTENT-OUTLINE.md` | 8 chapters + 3 mixed reviews + 3 tests + drill + back matter | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ⏳ |
| `COVER-BRIEF.md` | Cover spec (series-consistent, Air Brakes = blue accent) | ⏳ |
| `research/sources/01-system-components.md` | Verified system/parts extraction | ⏳ (research agent) |
| `research/sources/02-specs-inspection-braking.md` | Verified psi numbers + 7-step check + braking | ⏳ (research agent) |
| `manuscript/` | Front matter + 8 chapters + 3 reviews + 3 tests + drill + back matter | ⏳ |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline (copied from Book 1) | ✅ |
| `output/CDL-AirBrakes-KDP.pdf` | Built paperback interior | ⏳ |

## Build sequence (gated)
1. **Batch 0:** front matter + Ch 1–2 (low fact-risk) — structural
2. **Sourced-research** → `research/sources/01–02` (RUNNING)
3. **Batch 1–3:** Ch 3–8 (drafted against sources)
4. **Batch 4:** Mixed Reviews 1–3 + Practice Tests 1–3 + Rapid-Review Drill
5. **Batch 5:** back matter + `[VERIFY]` sweep → verification pass

## Critical gates before publish (SERIES-COMPLIANCE §H)
1. Every `[VERIFY]` flag cleared against 49 CFR Part 393 / current manual.
2. Content confirmed 100% original vs. AAMVA/state manual (no lifted text/tables).
3. Non-affiliation disclaimer in front matter + listing.
4. No DMV/FMCSA/AAMVA in title or subtitle.
5. Cover bot-scan clean (no logos/seals/#1/stars).
6. AI-disclosure = Yes; submit Tue–Thu 9am–4pm ET.
