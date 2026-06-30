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
| `RESEARCH-MARKET.md` | Live Amazon competitor teardown + winnability + keywords + pricing | ✅ (2026-06-24: WINNABLE; PB $17.99/Kindle $7.99; 7 keywords) |
| `CONTENT-OUTLINE.md` | 6 chapters + 3 mixed reviews + 3 tests + drill + back matter | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ✅ keywords + pricing confirmed vs RESEARCH-MARKET (final risk-audit pending SME clear) |
| `COVER-BRIEF.md` | Cover spec (series-consistent, Tanker = steel/silver accent) | ✅ draft |
| `research/sources/01-tanker-master.md` | Verified AAMVA §6 extraction | ✅ (research agent, ~80 facts) |
| `manuscript/` | Front matter + 6 chapters + 3 reviews + 3 tests + drill + back matter | ✅ DRAFTED (274 Q) |
| `output/CDL-Tanker-KDP.pdf` | Paperback interior — **116 pages**, 6×9, **Times New Roman**, per-line MCQ options, no blank pages | ✅ DRAFT build (1 `[VERIFY]` tag still visible in Ch 1 by design) |
| `output/CDL-Tanker-Kindle.epub` + `.docx` | eBook interiors (cover embedded) | ✅ DRAFT build |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline (copied from Book 4) | ✅ copied |
| `compose_cover.py` | **ACTIVE cover** — text-free ChatGPT tanker photo (`cover/tanker-art.png`) + live code-drawn steel/charcoal type (top title, bottom author). Outputs `output/CDL-Tanker-Cover-Wrap-final.pdf` + `-eBook-final.jpg` | ✅ built (spine on PLACEHOLDER 140pp — recompute + rerun after interior build) |
| `generate_cover.py` (vector) | BACKUP cover — steel/silver type-led + tank-end-cap glyph (no photo) | ✅ built, kept as fallback |
| `output/CDL-Tanker-KDP.pdf` | Built paperback interior | ⏳ |

## Build sequence (gated)
1. Scaffold + research blueprint ✅
2. Sourced-research → `research/sources/01-tanker-master.md` ✅ (~80 facts)
3. Front matter + Ch 1 (structural) ✅
4. Ch 2 (inspection) + Ch 3 (surge & tank types) — high yield ✅
5. Ch 4 (loading/outage/weight) + Ch 5 (driving) — high yield ✅
6. Ch 6 (skids/braking/ABS/emergencies) ✅
7. Mixed Reviews 1–3 + Practice Tests 1–3 + Rapid-Review Drill ✅
8. Back matter ✅ + answer-position rebalance ✅ (A/B/C/D even) + anti-AI scrub ✅ + integrity check ✅ (274 Q, 0 problems)
   **DRAFT interiors built 2026-06-24** via `generate_book.py` → 111-page paperback PDF + Kindle epub/docx (pandoc vendored to `pandoc-temp/`). One `[VERIFY]` tag (119/1,000-gal def, Ch 1) is left visible by design.
   **→ BEFORE FINAL UPLOAD: human SME clears the [UNCONFIRMED] facts (see `research/sources/01-tanker-master.md` "Open questions") → remove the residual `[VERIFY]` tag → re-run `generate_book.py`; if page count changes, re-run `compose_cover.py`.**
9. Cover ✅ steel/silver palette + tank-end-cap glyph + Tanker back-copy applied to `generate_cover.py`; proof built to `output/CDL-Tanker-Cover-*` (⚠ spine uses PLACEHOLDER 140pp — regenerate after the interior PDF gives the real page count). + KDP listing finalize + funnel quiz extension

## Manuscript stats (drafted 2026-06-20)
- **274 original questions** (target "250+"): Ch1 10 · Ch2 18 · Ch3 18 · MR1 15 · Ch4 16 · Ch5 18 · MR2 15 · Ch6 14 · MR3 15 · PT1–3 60 · Drill 75.
- Answer-key distribution evened to **66 A / 74 B / 69 C / 65 D** (numeric/True-False options kept their natural order).
- Every fact traces to `research/sources/01-tanker-master.md`; high-stakes 119/1,000-gal definition inline-`[VERIFY]`-tagged in Ch 1.
- **Do NOT strip tags or build until the 8–10 [UNCONFIRMED] regulatory items are SME-verified** (ELDT/skills-test scope for N, placard-trigger reconciliation, AAMVA do-not-operate list, CA-specific flammable-liquid limits, retarder-section location, "rollover leading crash mode" phrasing).

## Critical gates before publish (SERIES-COMPLIANCE §H)
1. Every `[VERIFY]` flag cleared vs current state manual §6 / FMCSA.
2. Content 100% original vs. AAMVA/state manual.
3. Non-affiliation disclaimer in front matter + listing.
4. No DMV/FMCSA/AAMVA in title or subtitle.
5. Cover bot-scan clean.
6. AI-disclosure = Yes; submit Tue–Thu.
