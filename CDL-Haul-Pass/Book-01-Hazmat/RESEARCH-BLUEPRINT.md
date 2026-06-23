# Research Blueprint — Haul Pass Book 1: CDL Hazmat Endorsement

**Compiled:** 2026-06-11. Single source-of-truth for the H-endorsement test facts, the competitor teardown, positioning, and the sourced-research plan.

> **Confidence convention:** **[HIGH]** = test-structure facts confirmed across sources; **[SOURCE-GATE]** = regulatory detail that must be extracted into `research/sources/` from 49 CFR / a current state CDL manual BEFORE any question or teaching sentence using it is drafted (see SERIES-COMPLIANCE §F). **[TIME]** = re-verify at typeset (fees, dates).

---

## 1. The H Endorsement Test

| Attribute | Value | Conf. |
|---|---|---|
| Test | Hazardous Materials (H) endorsement knowledge test | [HIGH] |
| Questions | **30** (common/standard; a few states add items) | [HIGH] |
| Passing score | **80% = 24 of 30 correct** (federal 80% threshold is uniform) | [HIGH] |
| Format | Multiple choice, 4 options | [HIGH] |
| Skills test? | **No** — Hazmat has no skills/road test | [HIGH] |
| Extra requirement | **TSA Security Threat Assessment** (fingerprinting + background check), valid 5 years, fee **~$86.50-class, eff. 2025** | [TIME] |
| ELDT | Federal **ELDT theory required before the H knowledge test** (first-time H), from a Training Provider Registry provider — a SEPARATE step the book does not satisfy | [HIGH] |
| Reputation | Widely considered the **hardest endorsement** (~60–70% first-attempt pass) — demands precise reg knowledge, not simple memorization | [HIGH] |
| Source manual | State CDL manual Hazmat section, derived from the **AAMVA Model CDL Manual (March 2025 version)**; underlying law is **49 CFR Parts 100–185 (PHMSA HMR)** | [HIGH] |

**Two cautions the book MUST state plainly:**
1. The H endorsement also requires a **TSA background check** — passing the written test is not enough.
2. **ELDT theory training is a separate federal requirement** before a first-time H test. The book is a study aid for the knowledge test; it does **not** satisfy ELDT. (SERIES-COMPLIANCE §B: never claim it does.)

**Sources:** [FMCSA CDL/endorsements](https://www.fmcsa.dot.gov/cdl) · [TSA Hazmat endorsement](https://www.tsa.gov/for-industry/hazmat-endorsement) · [ELDT / Training Provider Registry](https://tpr.fmcsa.dot.gov/Drivers/Applicability) · [AAMVA CDL testing](https://www.aamva.org/topics/commercial-driver-license-testing)

---

## 2. High-Yield Topics (drives chapter weighting)

The H test concentrates on a handful of areas. Approximate emphasis (to confirm against the current manual during sourced-research):

| Topic | Test emphasis | Book treatment |
|---|---|---|
| **Hazard classes (1–9) & divisions** | High | Ch. 3 |
| **The Hazardous Materials Table (49 CFR §172.101)** — how to read it | High | Ch. 4 |
| **Shipping papers** (description, sequence, emergency info, retention, accessibility) | High | Ch. 5 |
| **Placarding** (when required, the placard tables, 4-sides rule, 1,001-lb rule) | High | Ch. 6 |
| **Marking & labeling** (packages vs. vehicle) | Medium | Ch. 5 |
| **Loading & unloading / segregation** (Segregation Table, no-smoking, securement) | Medium | Ch. 7 |
| **Driving & en-route rules** (routes, tunnels, railroad crossings, attendance, parking) | Medium | Ch. 8 |
| **Bulk packaging / cargo tanks** (basics) | Low–Med | Ch. 7 |
| **Emergencies** (Emergency Response Guidebook use, incident reporting, fires, leaks) | Medium | Ch. 9 |
| **Security** (security plans, awareness, the "why" of the TSA check) | Low–Med | Ch. 10 |
| **The driver's role & the "containment rules" / communication rules framing** | Foundational | Ch. 2 |

> Every item above is **[SOURCE-GATE]**: the specific numbers, table contents, class definitions, and rules must be extracted from 49 CFR / current manual into `research/sources/` before drafting. Do not write placard weights, class definitions, or segregation rules from memory.

---

## 3. Competitor Teardown (LIVE Amazon data, 2026-06-11)

| Book | Pages | Questions | Rating / count | Price | Edge | Weakness |
|---|---|---|---|---|---|---|
| **Leader** — "CDL Exam Guide: Hazmat" (Drive Safely Publishing, B0F93QFWFF) | **68** | 150 + 6 exams | **4.8★ / ~40** | ~$13–15 (USD; shown INR in geo-test) | **QR flashcards + full audio narration**; honest scope; series imprint | Thin (68pp); little teaching depth |
| TopBand 2026-2027 (B0G4VYQ853) | n/a | 600+ + 3 tests | **3.3★ / ~5** | n/a | Big bank, 7-day plan | **Low rating = quality/accuracy problems** (the cautionary tale: quantity without accuracy) |
| StudyHall 2025-2026 (B0FTTZW8T2) | n/a | 400+ | **4.2★ / ~3** | n/a | **Mnemonics**, "20 most-failed questions" | Tiny bank/new; thin reviews |

**Market velocity reality:** the leader sits at **BSR #736,292 overall, #32 in Driver's Education (Books)** — the dedicated-Hazmat segment is **low-volume**. Win the category badge with modest sales; don't expect high unit volume. (This is why it's a series — see SERIES-OVERVIEW.)

**Sources:** live Amazon search + product page, captured 2026-06-11 (`.playwright-mcp/` snapshots in repo root).

---

## 4. Positioning — How Book 1 Wins

The clones fail on **accuracy** (TopBand 3.3★) and **depth** (leader 68pp). The leader wins on **multi-modal delivery** (audio/QR). So Book 1 owns all three:

1. **Accuracy moat** — 100% original questions, every one verified to current 49 CFR / state manual (sourced-research gate + SME review). This directly beats the 3.3★ failure mode.
2. **Real teaching depth** — ~150–180 pages that actually *explain* (what the rule is → why it matters on the road → how it's tested), not a 68-page question dump.
3. **Match the leader's edge** — design-in QR → audio + flashcards (wired later).
4. **Steal StudyHall's edge** — mnemonics for every memorizable list + a "most-missed traps" section.
5. **Honest currency** — aligned to the current (FY2026 / March-2025 AAMVA) rules, date-stamped, no false "won't change" claims.

**The one-line promise:** *the Hazmat guide that's both deep enough to teach you and accurate enough to trust.*

---

## 5. 2026 Currency Requirements

| Item | Status | Note |
|---|---|---|
| **AAMVA Model CDL Manual — March 2025 version** | Current | Align content/terminology to it (own words only). |
| **49 CFR (HMR) Hazmat rules** | Stable federal law | Core content; cite directly. Verify any post-2025 amendments at typeset. |
| **TSA Hazmat fee / process** | [TIME] | Fee ~$86.50-class (eff. 2025); 5-yr validity. Re-confirm at publish. |
| **ELDT theory-before-H-test** | In force (since Feb 2022) | State plainly. |
| **English-proficiency enforcement** | Tightened 2025 | Relevant context; reinforces accessible writing. |

---

## 6. Sourced-Research Extraction Plan (DO BEFORE DRAFTING)

Dispatch a research agent to extract authoritative content into `research/sources/` BEFORE drafting the teaching chapters and questions. Required source files:

| File | Contents to extract | Authority |
|---|---|---|
| `sources/01-hazard-classes.md` | The 9 hazard classes + divisions, definitions, example materials, placard/label association | 49 CFR §172.101/§173; PHMSA |
| `sources/02-hazmat-table.md` | How to read the Hazardous Materials Table — the columns and what each means | 49 CFR §172.101 |
| `sources/03-shipping-papers.md` | Required description, sequencing, emergency response info, retention, accessibility rules | 49 CFR §172 Subpart C |
| `sources/04-marking-labeling.md` | Package marking & labeling rules | 49 CFR §172 Subparts D & E |
| `sources/05-placarding.md` | When placards required (incl. the 1,001-lb rule + Table 1/Table 2), placard table, 4-sides rule, sizing/placement | 49 CFR §172 Subpart F |
| `sources/06-loading-segregation.md` | Segregation Table, loading/unloading rules, no-smoking, securement, bulk basics | 49 CFR §177 |
| `sources/07-driving-enroute.md` | Routing, tunnels, railroad crossings, attendance, parking, fueling, the "containment rules" | 49 CFR §177; FMCSA |
| `sources/08-emergencies-security.md` | Emergency Response Guidebook use, incident reporting thresholds, security plans/awareness | 49 CFR §172 Subpart I/H; PHMSA ERG |

**Drafting rule (binding):** any sentence stating a specific number, class definition, table value, weight threshold, distance, or fee must trace to one of these source files, with the citation placed in the `[VERIFY]` tag at draft time. If no source file backs the claim, extract it first — do not draft from memory.

**Sources for extraction:** [PHMSA Hazmat regs](https://www.phmsa.dot.gov/hazmat) · [49 CFR (eCFR)](https://www.ecfr.gov/current/title-49) · [FMCSA Hazmat](https://www.fmcsa.dot.gov/regulations/hazardous-materials) · current state CDL manual Hazmat section (own-words only — AAMVA ©).

---

## 7. Re-Verify-Before-Print
1. H test question count for the target audience's common states (30 standard; note variance).
2. TSA fee + validity (time-sensitive).
3. Any 49 CFR amendments effective after March 2025.
4. Leader's current USD price (geo-test showed INR) — set our price relative to it.
5. ELDT applicability wording (first-time H requires ELDT theory).
