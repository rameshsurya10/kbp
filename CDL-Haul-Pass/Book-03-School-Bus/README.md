# CDL School Bus Endorsement Study Guide 2026 — Haul Pass Book 3

**Status:** In build (started 2026-06-12)
**Series:** Haul Pass (Book 3 of 6) — see `../SERIES-OVERVIEW.md`
**Pen name:** Wade Calloway (cleared)
**Trim:** 6 × 9, B&W · **Target:** ~140–165 pp, ~300+ original questions
**Pricing:** PB $16.99 / Kindle $6.99 *(confirm vs. RESEARCH-MARKET)*
**Posture:** Elevated KDP scrutiny — see `../SERIES-COMPLIANCE.md`

## What's different about this book
The **S endorsement** has a **prerequisite**: you need the **P (Passenger) endorsement** first, plus a **skills test in a school bus**. The buyer is distinct (district-hired drivers, career changers) and the content is **child-safety critical** — danger zones, loading/unloading, railroad crossings, and evacuation. Sourced from AAMVA Model CDL Manual **Section 10**.

## Files
| File | Purpose | Status |
|---|---|---|
| `RESEARCH-BLUEPRINT.md` | S-test facts, sourced-research plan | ✅ |
| `RESEARCH-MARKET.md` | Live Amazon competitor teardown + winnability + keywords + pricing | ⏳ (Trend Researcher) |
| `CONTENT-OUTLINE.md` | 7 chapters + 3 mixed reviews + 3 tests + drill + back matter | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ⏳ |
| `COVER-BRIEF.md` | Cover spec (series-consistent, School Bus = yellow accent) | ⏳ |
| `research/sources/01-school-bus-master.md` | Verified AAMVA §10 extraction | ⏳ (research agent) |
| `manuscript/` | Front matter + 7 chapters + 3 reviews + 3 tests + drill + back matter | ⏳ |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline (copied from Book 2) | ✅ |
| `output/CDL-SchoolBus-KDP.pdf` | Built paperback interior | ⏳ |

## Build sequence (gated)
1. **Batch 0:** front matter + Ch 1 (structural)
2. **Sourced-research** → `research/sources/01-school-bus-master.md` (RUNNING)
3. **Batch 1–3:** Ch 2–7 (drafted against sources)
4. **Batch 4:** Mixed Reviews 1–3 + Practice Tests 1–3 + Rapid-Review Drill
5. **Batch 5:** back matter + `[VERIFY]` sweep → verify → strip → build

## Critical gates before publish (SERIES-COMPLIANCE §H)
1. Every `[VERIFY]` flag cleared vs current state manual §10 / FMCSA.
2. Content 100% original vs. AAMVA/state manual (no lifted text/tables).
3. Non-affiliation disclaimer in front matter + listing.
4. No DMV/FMCSA/AAMVA in title or subtitle.
5. Cover bot-scan clean (no logos/seals/#1/stars).
6. AI-disclosure = Yes; submit Tue–Thu 9am–4pm ET.
