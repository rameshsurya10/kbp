# CDL Passenger Endorsement Study Guide 2026 — Haul Pass Book 4

**Status:** In build (started 2026-06-19)
**Series:** Haul Pass (Book 4 of 6) — see `../SERIES-OVERVIEW.md`
**Pen name:** Wade Calloway (cleared)
**Trim:** 6 × 9, B&W · **Target:** ~135–160 pp, ~250+ original questions
**Pricing:** PB $17.99–18.99 / Kindle $7.99 *(confirm vs. RESEARCH-MARKET; match live series price)*
**Posture:** Elevated KDP scrutiny — see `../SERIES-COMPLIANCE.md`

## What's different about this book
The **P endorsement** is the **foundation for the School Bus (S) endorsement** (P required first) and covers transit, motorcoach/charter buses. Strong **P+S cross-sell** with Book 3 (School Bus). Distinct content: the **standee line**, **hazmat-on-buses limits**, passenger management, **drawbridges**, and the passenger-vehicle inspection. Sourced from AAMVA Model CDL Manual **Section 4 (Transporting Passengers Safely)**.

## Files
| File | Purpose | Status |
|---|---|---|
| `RESEARCH-BLUEPRINT.md` | P-test facts, sourced-research plan | ✅ |
| `RESEARCH-MARKET.md` | Live Amazon competitor teardown + winnability + keywords + pricing | ⏳ (Trend Researcher) |
| `CONTENT-OUTLINE.md` | 6 chapters + 3 mixed reviews + 3 tests + drill + back matter | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ⏳ |
| `COVER-BRIEF.md` | Cover spec (series-consistent, Passenger = green accent) | ⏳ |
| `research/sources/01-passenger-master.md` | Verified AAMVA §4 extraction | ⏳ (research agent) |
| `manuscript/` | Front matter + 6 chapters + 3 reviews + 3 tests + drill + back matter | ⏳ |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline (copied from Book 3) | ✅ |
| `output/CDL-Passenger-KDP.pdf` | Built paperback interior | ⏳ |

## Build sequence (gated)
1. Front matter + Ch 1 (structural) ✅
2. Sourced-research → `research/sources/01-passenger-master.md` (RUNNING)
3. Ch 2–6 (drafted against sources)
4. Mixed Reviews 1–3 + Practice Tests 1–3 + Rapid-Review Drill
5. Back matter + `[VERIFY]` sweep → verify → strip → build

## Critical gates before publish (SERIES-COMPLIANCE §H)
1. Every `[VERIFY]` flag cleared vs current state manual §4 / FMCSA.
2. Content 100% original vs. AAMVA/state manual.
3. Non-affiliation disclaimer in front matter + listing.
4. No DMV/FMCSA/AAMVA in title or subtitle.
5. Cover bot-scan clean.
6. AI-disclosure = Yes; submit Tue–Thu.
