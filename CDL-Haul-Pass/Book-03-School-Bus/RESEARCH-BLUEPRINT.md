# Research Blueprint — Haul Pass Book 3: CDL School Bus (S) Endorsement

**Compiled:** 2026-06-12. Single source-of-truth for the S-endorsement test facts, positioning, and the sourced-research plan. Live competitor data lives in `RESEARCH-MARKET.md` (Trend Researcher output).

> **Confidence convention:** **[HIGH]** = test-structure facts confirmed across sources; **[SOURCE-GATE]** = detail that must be extracted into `research/sources/` from the current state CDL manual (AAMVA §10) / FMCSA BEFORE any question or teaching sentence using it is drafted (SERIES-COMPLIANCE §F). **[TIME]** = re-verify at typeset.

---

## 1. The School Bus (S) Endorsement Test

| Attribute | Value | Conf. |
|---|---|---|
| Test | School Bus (S) endorsement knowledge test | [HIGH] |
| Questions | **~20** (commonly 20; some states vary) | [SOURCE-GATE: confirm count + variance] |
| Passing score | **80%** (federal uniform threshold) | [SOURCE-GATE: confirm] |
| Format | Multiple choice, 4 options | [HIGH] |
| **Prerequisite** | The **P (Passenger) endorsement** is required first; S also requires a **skills test in a school bus** | [SOURCE-GATE: confirm] |
| Source manual | State CDL manual **Section 10 (School Buses)**, derived from the **AAMVA Model CDL Manual**; FMCSA endorsement rules (49 CFR Part 383) | [HIGH] |

**Two points the book MUST state plainly:**
1. S is **not standalone** — you need the **P endorsement** first (and a school-bus skills test). *[SOURCE-GATE]*
2. The test concentrates on **child-safety procedures** — danger zones, loading/unloading, railroad crossings, evacuation. *[SOURCE-GATE]*

**Sources:** [FMCSA CDL](https://www.fmcsa.dot.gov/cdl) · current state CDL manual §10 (own-words only — AAMVA ©) · 49 CFR Part 383.

---

## 2. High-Yield Topics (drives chapter weighting)

| Topic | Test emphasis | Book treatment |
|---|---|---|
| **Danger zones & mirror use** | High | Ch. 2 |
| **Loading & unloading** (the most dangerous time) | High | Ch. 3 |
| **Railroad-highway crossings** (15–50 ft, door/window, no shifting) | High | Ch. 4 |
| **Emergency exits & evacuation** (mandatory situations) | High | Ch. 5 |
| **Student management** | Medium | Ch. 6 |
| **Backing, tail swing, strobe, weather, post-trip check, ABS** | Medium | Ch. 7 |

> Every item is **[SOURCE-GATE]**: danger-zone distances, the RR-crossing stop rule, the mandatory-evacuation list, and the mirror set must be extracted from the current manual into `research/sources/` before drafting. Do not write distances or rules from memory.

---

## 3. Competitor Teardown
→ See **`RESEARCH-MARKET.md`** (live Amazon data, Trend Researcher, 2026-06-12) for the competitor table, winnability verdict, keyword set, and pricing.

**Strategic note:** School Bus is a **distinct, smaller, more specialized buyer** (district-hired drivers, career changers) than air brakes — likely lower volume but potentially under-served. The **P-prerequisite** creates a natural cross-sell (a future Passenger book = Book 4). Confirm winnability + whether to lean on the P+S pairing in RESEARCH-MARKET.

---

## 4. Positioning — How Book 3 Wins
Same three-legged moat, tuned for child-safety content:
1. **Accuracy moat** — 100% original questions, every danger-zone distance/RR rule/evacuation step verified to the current manual. Child-safety content wrong = credibility + liability risk.
2. **Real teaching depth** — explains the *why* behind each procedure (kids' lives), not a question dump.
3. **Match the leader's edge** — design-in QR → audio + flashcards (wired later).
4. **Mnemonic edge** — memory hooks for the mirror set, the RR-crossing sequence, and the mandatory-evacuation list.
5. **Series cross-sell** — Books 1–2 + the natural P→S pairing; Author Central lists the set.

**One-line promise:** *the school-bus guide that teaches the safety procedures cold — danger zones, the crossing sequence, and when to evacuate — not just the answers.*

---

## 5. Sourced-Research Extraction Plan (DO BEFORE DRAFTING)

| File | Contents | Authority | Status |
|---|---|---|---|
| `sources/01-school-bus-master.md` | Test structure + P-prereq; danger zones & mirrors; loading/unloading; RR crossings; evacuation (mandatory situations); student management; backing/tail-swing/strobe/weather/post-trip; ABS | AAMVA §10 (own words); FMCSA; 49 CFR 383 | RUNNING |

**Drafting rule (binding):** any sentence stating a distance, a stop rule, a step in a sequence, or a mandatory-evacuation trigger must trace to the source file, with the citation in the `[VERIFY]` tag at draft time. If no source file backs it, extract it first.

---

## 6. Re-Verify-Before-Print
1. S test question count + threshold for common states (confirm ~20 / 80%; note variance).
2. The danger-zone distances + the railroad-crossing 15–50 ft rule vs. the current manual.
3. The mandatory-evacuation list + the mirror-system names vs. the current manual.
4. The P-endorsement-prerequisite + school-bus skills-test wording.
5. Competitor prices + winnability read (RESEARCH-MARKET).
