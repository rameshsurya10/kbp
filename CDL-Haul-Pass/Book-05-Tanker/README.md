# CDL Tank Vehicles (N) Endorsement Study Guide 2026 — Haul Pass Book 5

**Status:** Scaffolded (started 2026-06-20) — at research gate
**Series:** Haul Pass (Book 5 of 6) — see `../SERIES-OVERVIEW.md`
**Pen name:** Wade Calloway (cleared)
**Trim:** 6 × 9, B&W · **Target:** ~135–160 pp, ~250+ original questions
**Pricing:** PB $17.99–18.99 / Kindle $7.99 *(confirm vs. RESEARCH-MARKET; match live series price)*
**Posture:** Elevated KDP scrutiny — see `../SERIES-COMPLIANCE.md`

## What's different about this book
The **N (Tank Vehicles) endorsement** is built around one hazard no other book in the series covers: **liquid surge** — the wave of liquid in a partially filled tank that pushes the truck when you brake, turn, or stop. The whole book teaches the driver to manage it. Sourced from the AAMVA Model CDL Manual **Section 6 (Tank Vehicles)**.

Strong **H+N → X cross-sell with Book 1 (Hazmat):** a driver hauling liquid hazmat in bulk needs the **X endorsement, which is H (Hazmat) + N (Tank) combined.** This makes Book 5 the natural pair to Book 1 — the same structural pairing as Passenger↔School Bus (Books 3 & 4). Frame the H+N=X path in the listing and back matter.

Distinct content: liquid surge; **baffled vs. smooth-bore vs. compartmented** tanks; **outage** (room for expansion); how much to load (liquid density/weight); **high center of gravity / rollover**; smooth driving and curve/stopping technique; the special tank-vehicle inspection.

## Files
| File | Purpose | Status |
|---|---|---|
| `RESEARCH-BLUEPRINT.md` | N-test facts, sourced-research plan | ✅ |
| `RESEARCH-MARKET.md` | Live Amazon competitor teardown + winnability + keywords + pricing | ⏳ (Trend Researcher) |
| `CONTENT-OUTLINE.md` | 6 chapters + 3 mixed reviews + 3 tests + drill + back matter | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ⏳ draft |
| `COVER-BRIEF.md` | Cover spec (series-consistent, Tanker = steel/silver accent) | ✅ draft |
| `research/sources/01-tanker-master.md` | Verified AAMVA §6 extraction | ⏳ (research agent) |
| `manuscript/` | Front matter + 6 chapters + 3 reviews + 3 tests + drill + back matter | ⏳ |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline (copied from Book 4) | ✅ copied |
| `generate_cover.py` + `format_cover.py` | Cover pipeline (copied from Book 4; needs steel/silver palette + title swap) | ⏳ |
| `output/CDL-Tanker-KDP.pdf` | Built paperback interior | ⏳ |

## Build sequence (gated)
1. Scaffold + research blueprint ✅ *(this session — STOP here)*
2. Sourced-research → `research/sources/01-tanker-master.md` (RUNNING)
3. Front matter + Ch 1 (structural)
4. Ch 2 (inspection) + Ch 3 (surge & tank types) — high yield
5. Ch 4 (loading/outage/weight) + Ch 5 (driving) — high yield
6. Ch 6 (skids/braking/ABS/emergencies)
7. Mixed Reviews 1–3 + Practice Tests 1–3 + Rapid-Review Drill
8. Back matter + `[VERIFY]` sweep → verify → strip → build
9. Cover (steel/silver palette in `generate_cover.py`) + KDP listing + funnel quiz extension

## Critical gates before publish (SERIES-COMPLIANCE §H)
1. Every `[VERIFY]` flag cleared vs current state manual §6 / FMCSA.
2. Content 100% original vs. AAMVA/state manual.
3. Non-affiliation disclaimer in front matter + listing.
4. No DMV/FMCSA/AAMVA in title or subtitle.
5. Cover bot-scan clean.
6. AI-disclosure = Yes; submit Tue–Thu.
