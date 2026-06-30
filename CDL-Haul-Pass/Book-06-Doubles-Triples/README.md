# CDL Doubles & Triples (T) Endorsement Study Guide 2026 — Haul Pass Book 6

**Status:** Scaffolded (started 2026-06-24) — at research gate
**Series:** Haul Pass (Book 6 of 6 — the final book) — see `../SERIES-OVERVIEW.md`
**Pen name:** Wade Calloway (cleared)
**Trim:** 6 × 9, B&W · **Target:** ~110–135 pp, ~250+ original questions
**Pricing:** PB $16.99–17.99 / Kindle $7.99 *(confirm vs. RESEARCH-MARKET; Doubles/Triples is the thinnest-demand endorsement — may sit a dollar under the series norm)*
**Posture:** Elevated KDP scrutiny — see `../SERIES-COMPLIANCE.md`

## What's different about this book
The **Doubles & Triples (T) endorsement** is built around one hazard no other book in the series covers: **rearward amplification — the "crack-the-whip" effect.** A small, ordinary steering move at the tractor is *amplified* as it travels down a string of trailers, so the **last trailer** is the one that whips out and rolls over. Almost every driving, spacing, and coupling rule in the book traces back to controlling that. Sourced from the AAMVA Model CDL Manual **"Doubles and Triples"** section (confirm section number in research — commonly **Section 7**).

The other distinct content is **procedural**: the **correct order to couple and uncouple** twin/triple trailers and the **converter dolly**, and the **combination air-brake check** that confirms air actually reaches the rear trailer. These are step-sequence facts the test loves.

**Cross-sell = Book 2 (Air Brakes).** Unlike Tanker (N + H = X), T has no combined endorsement. Its natural pair is **Air Brakes**: every double/triple rig runs air brakes, and the doubles/triples air-brake check builds directly on Air-Brakes knowledge. Frame "rounds out the 6-book Haul Pass set" + the Air-Brakes pairing in the listing and back matter.

## Files
| File | Purpose | Status |
|---|---|---|
| `RESEARCH-BLUEPRINT.md` | T-test facts, sourced-research plan | ✅ |
| `RESEARCH-MARKET.md` | Live Amazon competitor teardown + winnability + keywords + pricing | ⏳ (research agent) |
| `CONTENT-OUTLINE.md` | 6 chapters + 3 mixed reviews + 3 tests + drill + back matter | ✅ |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, categories, pricing | ⏳ (keywords from RESEARCH-MARKET) |
| `COVER-BRIEF.md` | Cover spec (series-consistent, Doubles/Triples = violet/plum accent) | ✅ draft |
| `research/sources/01-doubles-triples-master.md` | Verified AAMVA "Doubles and Triples" extraction | ⏳ (research agent) |
| `manuscript/` | Front matter + 6 chapters + 3 reviews + 3 tests + drill + back matter | ⏳ |
| `generate_book.py` + `kdp_style.css` | 6×9 build pipeline (copied from Book 5) | ✅ copied |
| `compose_cover.py` | **ACTIVE cover** — live violet/plum type composited over the text-free white-doubles photo (`cover/doubles-art.png`, user-supplied 2026-06-24). Outputs `output/CDL-Doubles-Cover-Wrap-final.pdf` + `-eBook-final.jpg`. Spine on 128pp. ⚠ source art is 1024px wide → upscaled ~1.8× (~166 DPI); KDP may warn — regenerate art larger for best print quality | ✅ BUILT |
| `generate_cover.py` (vector) | BACKUP cover — violet/plum type-led + linked-trailers glyph (no photo). Safe-by-construction; outputs `CDL-Doubles-Cover-Wrap.pdf` + `-eBook.jpg` | ✅ built |

## Build sequence (gated)
1. Scaffold + research blueprint ✅
2. Sourced-research → `research/sources/01-doubles-triples-master.md` ⏳
3. Front matter + Ch 1 (structural)
4. Ch 2 (pulling / crack-the-whip) + Ch 3 (coupling) — high yield
5. Ch 4 (uncoupling/securing) + Ch 5 (inspecting the combination) — high yield
6. Ch 6 (combination air-brake check + ABS + emergencies)
7. Mixed Reviews 1–3 + Practice Tests 1–3 + Rapid-Review Drill
8. Back matter + answer-position rebalance + anti-AI scrub + integrity check
   **→ BEFORE FINAL UPLOAD: human SME clears the `[VERIFY]`/`[UNCONFIRMED]` facts → re-run `generate_book.py`; if page count changes, re-run the cover script.**
9. Cover (violet/plum vector) + KDP listing finalize + funnel quiz extension (optional)

## Critical gates before publish (SERIES-COMPLIANCE §H)
1. Every `[VERIFY]` flag cleared vs current state manual "Doubles and Triples" / FMCSA.
2. Content 100% original vs. AAMVA/state manual.
3. Non-affiliation disclaimer in front matter + listing.
4. No DMV/FMCSA/AAMVA in title or subtitle.
5. Cover bot-scan clean.
6. AI-disclosure = Yes; submit Tue–Thu.
</content>
</invoke>
