# Research Blueprint — Haul Pass Book 5: CDL Tank Vehicles (N) Endorsement

**Compiled:** 2026-06-20. Single source-of-truth for the N-endorsement test facts, positioning, and sourced-research plan. Live competitor data in `RESEARCH-MARKET.md`.

> **Confidence convention:** **[HIGH]** = test-structure facts confirmed across sources; **[SOURCE-GATE]** = detail that must be extracted into `research/sources/` from the current state CDL manual (AAMVA §6) / FMCSA BEFORE any question or sentence using it is drafted. **[TIME]** = re-verify at typeset.

---

## 1. The Tank Vehicles (N) Endorsement Test
| Attribute | Value | Conf. |
|---|---|---|
| Test | Tank Vehicles (N) endorsement knowledge test | [HIGH] |
| Questions | **~20** (commonly 20; some states vary) | [SOURCE-GATE] |
| Passing score | **80%** | [SOURCE-GATE] |
| Format | Multiple choice, 4 options | [HIGH] |
| What counts as a tank vehicle | Vehicle hauling liquid/gas in a permanently-mounted or portable tank above a threshold capacity (confirm the **gallons / aggregate-rated-capacity** definition) | [SOURCE-GATE] |
| The X endorsement | **X = H (Hazmat) + N (Tank)** — required to haul bulk liquid hazmat; a single combined endorsement | [SOURCE-GATE] |
| Source manual | AAMVA Model CDL Manual **"Tank Vehicles"** section — reprinted as **Section 8** in most state editions (CA/GA/NY/RI/FL), *not* §6; FMCSA / 49 CFR Part 383 | [HIGH] |

**Two points the book MUST state plainly:**
1. The defining hazard is **liquid surge** — the test concentrates on inspecting tanks, controlling surge, and managing a high center of gravity. *[SOURCE-GATE]*
2. **N + H = X.** A driver who needs to haul liquid hazardous materials in bulk needs the **X** endorsement, which combines this test with the Hazmat test. *[SOURCE-GATE]*

---

## 2. High-Yield Topics
| Topic | Emphasis | Chapter |
|---|---|---|
| **Inspecting tank vehicles** (leaks, vapor vents, manhole covers/gaskets, intake/discharge/cutoff valves, pipes, special-purpose equipment) | High | Ch. 2 |
| **Liquid surge** — how liquid moves in a partly-filled tank; the wave; effect on braking/turning | High | Ch. 3 |
| **Tank types** — **baffled** (front-to-back control, side-to-side surge), **smooth-bore / unbaffled**, **compartmented** | High | Ch. 3 |
| **Outage** — never load a tank totally full; liquids expand with heat; leave room | High | Ch. 4 |
| **How much to load** — limited by liquid **weight/density**, legal weight limits, and tank capacity | Medium | Ch. 4 |
| **High center of gravity / rollover** — keep load low, danger of rollover, the #1 tank crash mode | High | Ch. 5 |
| **Driving smoothly** — controlling surge: braking, accelerating, curves, stopping distance, before-curve speed | High | Ch. 5 |
| **Skids, braking, ABS, retarders, emergencies** | Medium | Ch. 6 |

> Every item is **[SOURCE-GATE]**: the tank-vehicle definition/threshold, the surge mechanics by tank type, the outage rule, the weight/density limits, and the inspection items must be extracted from the current manual into `research/sources/` before drafting.

---

## 3. Competitor Teardown
→ See **`RESEARCH-MARKET.md`** (live Amazon data, Trend Researcher — TODO) for competitor table, winnability verdict, keywords, pricing.

**Strategic note:** N serves bulk-liquid haulers (food-grade, fuel, chemical) AND is half of the **X** endorsement. Strong **H+N → X cross-sell** with Book 1 (Hazmat) — frame the pairing in the listing; consider a future H+N (X-prep) bundle. Per series roadmap, dedicated tanker titles are fewer than Hazmat/Air-Brakes — a winnable long-tail slot. *(Confirm live in RESEARCH-MARKET.)*

---

## 4. Positioning — How Book 5 Wins
1. **Accuracy moat** — 100% original questions, every rule/threshold/amount verified to the current manual.
2. **Real teaching depth** — explains *why* surge behaves as it does and how to drive around it, not a question dump.
3. **Match the leader's edge** — design-in QR → audio + flashcards (wired later).
4. **Mnemonic edge** — memory hooks for the inspection items, the three tank types vs. surge direction, and the outage/weight rules.
5. **Series cross-sell** — Books 1–4 + the natural N→X pairing with Hazmat; Author Central lists the set.

**One-line promise:** *the tanker guide that teaches you to feel and control the surge — inspection, tank types, outage, and the high-center-of-gravity driving technique — not just memorize the answers.*

---

## 5. Sourced-Research Extraction Plan (DO BEFORE DRAFTING)
| File | Contents | Authority | Status |
|---|---|---|---|
| `sources/01-tanker-master.md` | Test structure + N/X relationship; tank-vehicle definition/threshold; tank-vehicle inspection items; liquid surge mechanics; baffled / smooth-bore / compartmented tank behavior; outage + expansion; how-much-to-load (weight/density/legal limits); high center of gravity / rollover; smooth driving, curves, stopping distance; skids/braking/ABS/retarders/emergencies | AAMVA §6 (own words); FMCSA; 49 CFR 383 | ⏳ RUNNING |

**Drafting rule (binding):** any sentence stating a rule, threshold, distance, or amount must trace to the source file, with the citation in the `[VERIFY]` tag at draft time.

---

## 6. Re-Verify-Before-Print
1. N test question count + threshold for common states (~20 / 80%; note variance).
2. The tank-vehicle definition/capacity threshold vs current manual.
3. The surge behavior by tank type (baffled vs. smooth-bore vs. compartmented) wording.
4. The outage rule + the weight/density loading limits.
5. The high-center-of-gravity / rollover and before-curve-speed guidance.
6. The N+H=X endorsement relationship wording.
7. Competitor prices + winnability (RESEARCH-MARKET).
