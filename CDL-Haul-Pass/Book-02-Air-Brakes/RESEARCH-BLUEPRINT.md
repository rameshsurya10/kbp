# Research Blueprint — Haul Pass Book 2: CDL Air Brakes

**Compiled:** 2026-06-12. Single source-of-truth for the Air Brakes test facts, the competitor teardown, positioning, and the sourced-research plan. Live competitor data lives in `RESEARCH-MARKET.md` (Trend Researcher output).

> **Confidence convention:** **[HIGH]** = test-structure facts confirmed across sources; **[SOURCE-GATE]** = regulatory/technical detail that must be extracted into `research/sources/` from 49 CFR Part 393 / a current state CDL manual BEFORE any question or teaching sentence using it is drafted (SERIES-COMPLIANCE §F). **[TIME]** = re-verify at typeset.

---

## 1. The Air Brakes Knowledge Test

| Attribute | Value | Conf. |
|---|---|---|
| Test | Air Brakes knowledge test (part of CDL testing) | [HIGH] |
| What it controls | Passing **removes the "L" restriction**; without it (or without taking the skills test in an air-brake vehicle) the driver gets an **"L" = "no air brakes"** restriction and may not drive air-brake CMVs | [SOURCE-GATE] |
| Questions | **≈25** (commonly 25; some states vary) | [SOURCE-GATE: confirm count + variance] |
| Passing score | **80%** (federal uniform threshold) → 20 of 25 | [SOURCE-GATE: confirm] |
| Format | Multiple choice, 4 options | [HIGH] |
| In-vehicle catch | The skills/road test must be taken in a vehicle **equipped with air brakes** to clear the L restriction; the knowledge test alone is not enough | [SOURCE-GATE] |
| Extra federal gate | **No** Air-Brakes-specific TSA check; air brakes is part of basic CDL testing (ELDT applies to the underlying CDL/upgrade, not an "air brakes endorsement") | [SOURCE-GATE: confirm framing] |
| Source manual | State CDL manual **Section 5 (Air Brakes)**, derived from the **AAMVA Model CDL Manual (March 2025)**; underlying law is **49 CFR Part 393** (brakes) + **Part 396** (inspection) | [HIGH] |

**Two points the book MUST state plainly:**
1. The Air Brakes test removes the **L restriction** — it is not an "endorsement," it's a restriction-removal. *[SOURCE-GATE]*
2. You must also take the **skills test in an air-brake-equipped vehicle**, or the L restriction stays even if you pass the written part. *[SOURCE-GATE]*

**Sources:** [FMCSA CDL](https://www.fmcsa.dot.gov/cdl) · [49 CFR Part 393 (eCFR)](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393) · [49 CFR Part 396](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396) · current state CDL manual §5 (own-words only — AAMVA ©).

---

## 2. High-Yield Topics (drives chapter weighting)

The Air Brakes test concentrates on the system's parts, the pressure numbers, the inspection, and safe braking. Approximate emphasis (confirm against the current manual during sourced-research):

| Topic | Test emphasis | Book treatment |
|---|---|---|
| **The parts of the system** (compressor, governor, tanks, chambers, slack adjusters, gauges, low-air warning) | High | Ch. 3 |
| **Dual air systems, spring brakes, parking controls** | High | Ch. 4 |
| **The pressure numbers** (cut-in/out, warning, spring-brake apply, leak rates) | High | Ch. 5 |
| **The seven-step air-brake check / inspection** | High | Ch. 6 |
| **Using the brakes** (brake lag, controlled/stab braking, fade, downhill) | Medium–High | Ch. 7 |
| **ABS + responding to problems** | Medium | Ch. 8 |
| **Why air brakes / the three systems (service-parking-emergency)** | Foundational | Ch. 2 |

> Every item is **[SOURCE-GATE]**: specific psi numbers, leak-rate limits, the seven steps, and the spring-brake range must be extracted from 49 CFR Part 393 / the current manual into `research/sources/` before drafting. Do not write pressure numbers from memory.

---

## 3. Competitor Teardown

→ See **`RESEARCH-MARKET.md`** (live Amazon data, Trend Researcher, 2026-06-12) for the competitor table, winnability verdict, keyword set, and pricing recommendation.

**Strategic note carried from the series:** Air brakes is usually *bundled into general CDL guides* rather than sold as a dedicated title — so the dedicated long-tail may be thinner (fewer dedicated competitors) but also lower-volume. Confirm via RESEARCH-MARKET whether a standalone "Air Brakes" title is winnable the way the thin 68-page leader made Hazmat winnable, or whether general-CDL brands bury it. This decides how hard we lean on the standalone vs. cross-sell-from-Book-1 framing.

---

## 4. Positioning — How Book 2 Wins

Same three-legged moat as Book 1, tuned for air brakes:

1. **Accuracy moat** — 100% original questions, every psi number and leak-rate verified to current 49 CFR Part 393 / state manual (sourced-research gate + verification pass). Air-brake numbers wrong = safety + 1-star risk.
2. **Real teaching depth** — explains *how the system works* (what the part is → why it matters on the road → how it's tested), not a question dump. The seven-step check taught as a procedure you can actually perform.
3. **Match the leader's edge** — design-in QR → audio + flashcards (wired later).
4. **Steal the mnemonic edge** — a memory hook for the seven steps in order and for the pressure numbers.
5. **Series cross-sell** — Book 1 (Hazmat) and Book 2 (Air Brakes) cross-reference; Author Central lists the set. Air Brakes' near-universal need makes it a strong series on-ramp.

**The one-line promise:** *the air-brakes guide that teaches the system, not just the answers — and gets every number right.*

---

## 5. 2026 Currency Requirements

| Item | Status | Note |
|---|---|---|
| **AAMVA Model CDL Manual — March 2025 version** | Current | Align content/terminology (own words only). |
| **49 CFR Part 393 / 396 (brakes, inspection)** | Stable federal law | Core content; cite directly. Verify any post-2025 amendments at typeset. |
| **The "L" restriction rule** | In force | State plainly; confirm exact wording. |
| **English-proficiency enforcement** | Tightened 2025 | Reinforces the Grade 6–8 accessible writing bar. |

---

## 6. Sourced-Research Extraction Plan (DO BEFORE DRAFTING)

Research agents extract authoritative content into `research/sources/` BEFORE drafting teaching chapters and questions. Required source files:

| File | Contents to extract | Authority | Status |
|---|---|---|---|
| `sources/01-system-components.md` | The three braking systems; every part + its job; dual air systems; spring/parking brakes; ABS | 49 CFR §393.40–.52; AAMVA §5; FMCSA | RUNNING |
| `sources/02-specs-inspection-braking.md` | All psi numbers (cut-in/out, warning, spring-brake, build-up, leak rates, safety valve); the seven-step check; slack-adjuster/pushrod limits; braking technique, brake lag, downhill, wet brakes | 49 CFR Part 393/396 + Appendix A; AAMVA §5 | RUNNING |

**Drafting rule (binding):** any sentence stating a psi value, leak-rate, time limit, distance, or a step in the inspection sequence must trace to one of these source files, with the citation in the `[VERIFY]` tag at draft time. If no source file backs the claim, extract it first — do not draft from memory.

**Sources for extraction:** [49 CFR (eCFR Title 49)](https://www.ecfr.gov/current/title-49) · [FMCSA regulations](https://www.fmcsa.dot.gov/regulations) · current state CDL manual §5 (own-words only — AAMVA ©).

---

## 7. Re-Verify-Before-Print
1. Air Brakes test question count + passing threshold for common states (confirm 25 / 80%; note variance).
2. The exact pressure numbers (cut-in/out, low-air warning, spring-brake apply, leak-rate limits) against 49 CFR Part 393 / current manual.
3. The seven-step check order and content vs. the current manual.
4. The "L" restriction wording + the air-brake-equipped-skills-test requirement.
5. Any 49 CFR Part 393/396 amendments effective after March 2025.
6. Competitor prices + the standalone-vs-bundled winnability read (RESEARCH-MARKET).
