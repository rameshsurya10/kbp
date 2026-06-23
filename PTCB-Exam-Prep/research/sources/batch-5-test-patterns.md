# Batch 5 — Test Patterns Reference (Part 7: 5 Full Tests + 2 Drill Kits)

**Purpose:** Question-pattern reference the manuscript drafter mirrors when generating ~570 PTCE-style questions (5 × 90-Q full tests + 2 × 60-Q drill kits). This is not a source-content dispatch — it is the drafter's template kit.

**Binding:** COMPLIANCE-CHECKLIST §K (medical-content liability), VOICE-STYLE-GUIDE §Q (question quality), and the 4-way rationale lock from CONTENT-OUTLINE §Architectural decisions #6.

Sources cited: `[PTCB sample items]` (publicly released items, ptcb.org), `[Pearson VUE PTCE format spec]` (delivery model), `[VOICE-STYLE-GUIDE §Q]` (internal), `[ISMP]`, `[FDA PI]`, `[21 CFR]`, `[USP <797>/<800>]`, `[DSCSA §582]`. Flag uncertainties with `[VERIFY]`.

---

## 1. PTCE Actual Format Reminders

- **Total items per form:** 90 scored + unscored pretest items (candidate sees 90; ~10 of those are unscored, unmarked) `[Pearson VUE PTCE format spec]`.
- **Choice count:** 4-option MCQ. **No all-of-the-above, no none-of-the-above, no "both A and B" combos.** Single best answer. `[PTCB sample items]`
- **Conceptual vs numeric mix:** ~70% conceptual / ~30% numeric (math, days-supply, dosing, BUDs).
- **Stem length window:** 18–35 words for recall, 45–70 words for scenarios. Drafter rejects any stem outside this band.
- **Scenario rate:** 35–45% of items present a brief patient/workflow vignette before the question line.
- **Time:** 1 hr 50 min total session; ~67 sec per item average.
- **Scaled score:** passing = 1,400 on 1,000–1,600 scale `[PTCB sample items]`.

---

## 2. Domain Weights (Per 90-Q Test)

| Domain | PTCE 2026 weight | Items per 90-Q test |
|---|---|---|
| Medications | 35% | **32** |
| Patient Safety & Quality Assurance | 23.75% | **21** |
| Order Entry & Processing | 22.5% | **20** |
| Federal Requirements | 18.75% | **17** |
| **Total** | 100% | **90** |

Drafter holds ±1 item tolerance per domain per test; cumulative across all 5 tests must equal exact target.

---

## 3. Bloom-Band Targets (Per 90-Q Test)

| Bloom band | % | Items per 90-Q test |
|---|---|---|
| Recall | 35% | 32 |
| Understanding | 25% | 22 |
| Application | 30% | 27 |
| Analysis | 10% | 9 |
| **Total** | 100% | 90 |

Source: CONTENT-OUTLINE §Architectural decisions #9; `research/deep-rd-question-quality.md` §6.

---

## 4. Sub-Domain Matrix Per Test

### Test 1 — Diagnostic (balanced)
| Sub-area | Items |
|---|---|
| Top-200 drug classes (recall) | 12 |
| Drug-drug interactions / contraindications | 6 |
| High-alert + LASA | 6 |
| Federal: CSA scheduling | 5 |
| Federal: DSCSA basics | 4 |
| Federal: HIPAA + OBRA | 4 |
| Federal: REMS / recalls / FDA | 4 |
| Order entry: Rx components | 5 |
| Order entry: days supply / quantity | 6 |
| Order entry: refills / transfers | 4 |
| Order entry: insurance / DAW | 5 |
| Patient safety: USP <795>/<797>/<800> | 6 |
| Patient safety: error prevention | 6 |
| Patient safety: hygiene / PPE / ergonomics | 5 |
| QA: medication reconciliation / look-alike | 4 |

### Test 2 — Medications-heavy drug-class recall
- Medications 32 → tilt: 18 drug-class recall, 8 mechanism/indication, 6 interaction/side-effect.
- All other domains hit baseline.

### Test 3 — Federal / DSCSA tilt
- Federal 17 → tilt: 5 CSA recall, 4 CSA application (Schedule II Rx 30-day expiry, partial fill, e-prescribing), 4 DSCSA traceability + saleable returns + suspect/illegitimate product, 2 HIPAA, 2 OBRA/REMS/recalls.
- Embed 3 extra federal-flavored items inside Order Entry (transfer rules, Sch III–V refill limits) — counts toward Order Entry domain but tests federal reasoning.

### Test 4 — Math + Order Entry focus
- Order Entry 20 → tilt: 10 days-supply / quantity / IV-rate / alligation, 4 insurance / DAW codes / NDC, 6 Rx components / refills / transfers.
- Maintain 30% numeric exam-wide target → this test pushes to ~38% numeric.

### Test 5 — Exam-day simulation (hardest)
- Balanced across sub-domains (mirror Test 1).
- Bloom tilt: Recall 28 / Understanding 22 / Application 30 / **Analysis 10** (raise analysis by 1 vs other tests).
- Scenario rate: top of band (45%).
- Distractor difficulty: every item must include at least 2 of the 5 distractor archetypes (see §7).

---

## 5. Drill Kit Composition (60 Q each)

### Drill Kit A — Medications
| Block | Items |
|---|---|
| Drug-class recall (top 200) | 30 |
| Application (interactions, counseling-flag) | 15 |
| High-alert + LASA | 15 |

### Drill Kit B — Federal
| Block | Items |
|---|---|
| CSA (scheduling, Rx rules, DEA forms) | 25 |
| DSCSA (traceability, T3 docs, suspect product) | 15 |
| HIPAA (PHI, minimum necessary, breach) | 10 |
| OBRA / REMS / recalls | 10 |

Drill kits may deviate from 4-option MCQ — see §10.

---

## 6. Question Templates by Bloom Band (4 each)

### Recall
1. "Which of the following is the generic name for [brand]?"
2. "[Drug] is classified as which of the following?"
3. "Per federal law, which schedule is [substance] assigned?"
4. "What is the abbreviation for [Latin Rx term]?"

Example: "Which of the following is the generic name for Lipitor? A. atorvastatin B. rosuvastatin C. simvastatin D. pravastatin." `[PTCB sample items]`

### Understanding
1. "Why does [drug] require [monitoring parameter]?"
2. "Which of the following best explains the mechanism by which [drug class] lowers [outcome]?"
3. "A patient asks why [drug] must be taken with food. The most accurate response is:"
4. "Why is [drug A] avoided in patients taking [drug B]?"

Example: "Why does warfarin require routine INR monitoring? A. Narrow therapeutic index B. Causes hypokalemia C. Inhibits CYP3A4 substrates D. Prolongs QT interval." `[FDA PI: Coumadin]`

### Application
1. "A patient brings a Schedule II prescription dated 35 days ago. What is the most appropriate action?"
2. "A pharmacy technician receives a prescription for [drug] at [dose] for [duration]. Calculate the [quantity/days supply]."
3. "A patient is picking up [drug]. The technician notices [issue]. What is the next step?"
4. "According to USP <797>, a CSP with no preservative prepared in an ISO Class 5 hood has what BUD at room temperature?"

Example: "A patient brings a Schedule II Rx written 35 days ago to the pharmacy. Per federal law, what is the most appropriate action? A. Fill as written B. Return to patient; Schedule II Rx has no fill window beyond 30 days unless state law extends — verify state rule C. Call prescriber for new Rx automatically D. Fill but flag for partial fill." `[21 CFR 1306.11]` (Note: federal law does not impose a written-Rx expiration for Sch II; state law often does. Drafter must phrase to avoid implying a federal 30-day rule. `[VERIFY: DEA Practitioner's Manual — current]`)

### Analysis
1. "Two federal rules appear to conflict in this scenario: [rule A] and [rule B]. Which controls, and why?"
2. "A pharmacy receives a recall notice classified as Class II. Three lots are involved. Rank the technician's next three actions."
3. "Given the following insurance rejection code and prescription details, identify the root cause."
4. "Compare the BUD outcomes if the same CSP is stored at room temperature vs refrigerated. Which is correct and why?"

Example: "A state law allows up to 90-day fills of Sch III with no new Rx. Federal law allows 5 refills within 6 months. Which controls? A. Federal — always preempts B. State — the stricter rule controls C. Federal — refill window cannot extend past 6 months regardless of state D. Pharmacist discretion." Correct: **C** — when laws conflict, the stricter applies; the federal 6-month refill ceiling caps state-allowed quantity. `[21 CFR 1306.22]`

---

## 7. Five Distractor Archetypes

Every correct answer is paired with 3 distractors drawn from this catalog (mix-and-match; do not repeat the same archetype twice in one item):

1. **Off-by-one numeric** — correct days supply is 30; distractor is 28, 31, or 90. Catches careless division.
2. **Mechanism-vs-class swap** — atorvastatin labeled "ARB" instead of "statin"; metoprolol as "CCB" instead of "beta-blocker." Catches surface memorization.
3. **Schedule mix-up** — alprazolam shown as Sch II instead of Sch IV; hydrocodone combo as Sch III (pre-2014 rule). Catches outdated study guides.
4. **Decimal / unit trap** — mg vs mcg; mL vs L; "5.0 mg" trailing-zero trap that ISMP bans. `[ISMP error-prone abbreviations list]`
5. **Plausible non-compliant shortcut** — "transfer a Sch II Rx by phone" or "skip the DEA-222 because it's an emergency." Catches readers who guess what feels efficient instead of what's legal.

Source: `VOICE-STYLE-GUIDE §Q.distractor archetypes`.

---

## 8. Rationale Length and Structure (4-Move Lock)

Every Part 7 rationale follows this structure. Length 35–80 words.

**Move 1 — State correct + 1 reason:** "Correct: B. Atorvastatin is a statin (HMG-CoA reductase inhibitor)."
**Move 2 — Defend against closest distractor:** "Closest miss is D (pravastatin), also a statin but a different agent — the brand prompt was Lipitor, which is atorvastatin specifically."
**Move 3 — Eliminate top distractor by name:** "Rosuvastatin (Crestor) is the most common confuser; reject because brand-generic pair is Lipitor → atorvastatin, Crestor → rosuvastatin."
**Move 4 — Chapter back-reference:** "(See Chapter 2.9, Drug Profile Card: Atorvastatin; frequency tag HIGH.)"

Drill kits use **abbreviated 2-move rationales** (correct + 1 elimination + chapter ref) — 20–35 words — because drill density demands volume over depth.

Source: CONTENT-OUTLINE §Architectural decisions #6; `research/deep-rd-question-quality.md` §4.

---

## 9. Twenty Sample Question Templates

### A. High-Alert Medications (4)

**A1.** A patient picks up insulin glargine 100 units/mL and asks why it cannot be mixed in the same syringe with insulin lispro. Which response is most accurate?
A. Glargine is a basal insulin formulated at acidic pH; mixing alters absorption.
B. Lispro requires refrigeration after mixing.
C. The two are pharmacologically identical and mixing wastes drug.
D. Mixing causes precipitation only in pediatric patients.
*Correct: A. Glargine is acidic (pH ~4) and forms microprecipitates at neutral pH; mixing with lispro disrupts the delayed-release depot. Closest miss D — precipitation is not age-dependent. Reject B — refrigeration is not the issue; pH-mediated absorption change is. (See Chapter 3.4, High-Alert Insulins.)* `[ISMP High-Alert List]` `[FDA PI: Lantus]`

**A2.** Which of the following is the high-alert pairing most associated with wrong-route fatalities?
A. Vincristine — intrathecal vs IV
B. Acetaminophen — PO vs PR
C. Metformin — AM vs PM
D. Lisinopril — sublingual vs PO
*Correct: A. Vincristine given intrathecally is uniformly fatal; must be in a minibag, never a syringe. (See Chapter 3.6, ISMP High-Alert Pairings.)* `[ISMP]`

**A3.** A heparin 25,000 unit/250 mL bag is to infuse at 18 units/kg/hr for an 80 kg patient. What rate (mL/hr) does the technician set?
A. 14.4 mL/hr
B. 18 mL/hr
C. 1,440 mL/hr
D. 0.14 mL/hr
*Correct: A. 18 × 80 = 1,440 units/hr; concentration 100 units/mL → 14.4 mL/hr. Closest miss C — failed unit conversion. Reject D — decimal slip 100×. (See Chapter 4.6, IV Rate Calculations.)*

**A4.** Which abbreviation must NOT appear on a written or typed order per ISMP?
A. U (for units)
B. mg
C. mL
D. PO
*Correct: A. "U" is misread as zero; spell "units." (See Chapter 5.2, ISMP Error-Prone Abbreviations.)* `[ISMP error-prone abbreviations]`

### B. Federal Law / DSCSA (4)

**B1.** Under DSCSA, which document set must accompany each wholesale receipt of a prescription drug product?
A. Transaction Information, Transaction History, Transaction Statement (T3)
B. DEA-222, invoice, packing slip
C. Form FDA-3500, MSDS, transaction log
D. ARCOS report, perpetual inventory, recall log
*Correct: A. T3 (TI/TH/TS) defines the traceability chain. Closest miss B — DEA-222 is for Sch II controls, not DSCSA generally. (See Chapter 6.4, DSCSA.)* `[DSCSA §582]`

**B2.** A pharmacy technician identifies a sealed bottle whose lot number does not match the T3 record. Per DSCSA, this product is classified as:
A. Suspect product — quarantine and investigate
B. Illegitimate product — destroy immediately
C. Saleable return — return to wholesaler
D. Expired stock — credit memo
*Correct: A. Mismatched lot triggers "suspect" status; investigation precedes "illegitimate" classification and FDA-3911 notification. Closest miss B — illegitimate is the post-investigation finding, not the initial trigger. (See Chapter 6.4, DSCSA Suspect Product Workflow.)* `[DSCSA §582(c)(4)]`

**B3.** A Schedule II prescription is presented 35 days after the date issued. Per federal law:
A. There is no federal expiration on a written Sch II Rx; state law may impose one — verify state rule before dispensing
B. Federal law sets a 7-day window
C. Federal law sets a 30-day window
D. Federal law sets a 6-month window
*Correct: A. Federal law does not impose a written-Rx expiration on Sch II; partial fill rules and state law govern timing. Closest miss C — common misconception from older state rules. (See Chapter 6.2, CSA Schedule II Rules.)* `[21 CFR 1306.11]` `[VERIFY: DEA Practitioner's Manual current edition]`

**B4.** Which DEA form is required to order Schedule II controlled substances from a wholesaler?
A. DEA Form 222 (or CSOS electronic equivalent)
B. DEA Form 41
C. DEA Form 106
D. DEA Form 224
*Correct: A. Form 222 (paper) or CSOS (electronic) for Sch II ordering. Form 41 = destruction; 106 = theft/loss; 224 = pharmacy DEA registration. (See Chapter 6.3, DEA Forms.)* `[21 CFR 1305]`

### C. Sterile Compounding / USP (4)

**C1.** Per USP <797>, a Category 1 CSP compounded in an ISO Class 5 PEC located in a segregated compounding area has what maximum BUD at controlled room temperature?
A. 12 hours
B. 24 hours
C. 4 days
D. 10 days
*Correct: A. Category 1 CSP in SCA → 12 hr CRT, 24 hr refrigerated. Closest miss B — 24 hr is the refrigerated limit, not CRT. (See Chapter 5.4, USP <797> BUDs.)* `[USP <797> 2023]` `[VERIFY: USP <797> current revision]`

**C2.** Which garbing sequence is correct for entering an ISO Class 7 buffer room?
A. Shoe covers → hair/beard cover → mask → handwash → gown → sterile gloves
B. Gown → gloves → mask → shoe covers
C. Handwash → gloves → gown → mask
D. Mask → gloves → gown → shoe covers
*Correct: A. Dirtiest-to-cleanest order; gloves last after hand hygiene. (See Chapter 5.4, Garbing Sequence.)* `[USP <797>]`

**C3.** Per USP <800>, which class of drugs requires compounding in a C-PEC inside a C-SCA or ISO 7 buffer room?
A. Hazardous drugs on the NIOSH list
B. All sterile products
C. Only chemotherapy
D. Only Sch II controls
*Correct: A. USP <800> applies to all NIOSH hazardous drugs, not only chemo. (See Chapter 5.5, USP <800>.)* `[USP <800>]` `[NIOSH Hazardous Drug List]`

**C4.** A media-fill test is used to verify:
A. Aseptic technique of the compounder
B. HEPA filter integrity
C. Endotoxin levels in the final product
D. Beyond-use date accuracy
*Correct: A. Media-fill simulates a CSP using growth media to confirm technique sterility. (See Chapter 5.4, Competency Testing.)* `[USP <797>]`

### D. Days-Supply Math (4)

**D1.** Rx: amoxicillin 500 mg PO TID × 10 days. Days supply for 30 tablets?
A. 10 days
B. 7 days
C. 15 days
D. 30 days
*Correct: A. 30 tabs ÷ 3 tabs/day = 10 days. (See Chapter 4.2, Days Supply.)*

**D2.** Rx: latanoprost 0.005% ophthalmic, 1 drop OU QHS, dispense 2.5 mL. Days supply (use 20 drops/mL)?
A. 25 days
B. 50 days
C. 12 days
D. 30 days
*Correct: A. 2.5 mL × 20 gtt/mL = 50 gtt; 2 gtt/day (OU) → 25 days. Closest miss B — forgot OU = both eyes. (See Chapter 4.3, Ophthalmic Days Supply.)*

**D3.** Rx: insulin glargine 30 units SC QHS, dispense one 10 mL vial (100 units/mL). Days supply?
A. 33 days
B. 30 days
C. 100 days
D. 10 days
*Correct: A. 10 mL × 100 units/mL = 1,000 units; 1,000 ÷ 30 = 33.3 → 33 days. (See Chapter 4.4, Insulin Days Supply.)*

**D4.** Rx: albuterol HFA inhaler, 2 puffs Q4H PRN, dispense 1 inhaler (200 actuations). Days supply if used as scheduled max?
A. 16 days
B. 25 days
C. 100 days
D. 30 days
*Correct: A. 6 doses/day × 2 puffs = 12 puffs/day; 200 ÷ 12 ≈ 16 days. (See Chapter 4.5, Inhaler Days Supply.)* `[VERIFY: payer-specific PRN days-supply convention]`

### E. LASA / Drug Recognition (4)

**E1.** Which pair is a documented look-alike/sound-alike with fatal mix-up history?
A. hydrOXYzine / hydrALAZINE
B. metformin / metoprolol
C. omeprazole / esomeprazole
D. lisinopril / losartan
*Correct: A. ISMP tall-man lettering applied specifically to this pair. (See Chapter 3.7, LASA Pairs.)* `[ISMP Tall Man Lettering List]`

**E2.** A technician is about to pull "Celexa." Which is the highest-risk neighbor on the shelf?
A. Celebrex
B. Cymbalta
C. Cardizem
D. Claritin
*Correct: A. Celexa (citalopram, SSRI) vs Celebrex (celecoxib, NSAID) — classic LASA on shelf order. (See Chapter 3.7, Shelf-Adjacency LASA.)* `[ISMP LASA list]`

**E3.** Tall-man lettering on "predniSONE" vs "prednisoLONE" emphasizes which difference?
A. Suffix syllable — different salts/forms with different potencies
B. Brand vs generic
C. Sch II vs Sch IV
D. Oral vs IV only
*Correct: A. Both glucocorticoids; potency and conversion differ. (See Chapter 3.7, Tall-Man Rules.)* `[ISMP]`

**E4.** Which is the correct generic for the brand Toprol XL?
A. metoprolol succinate
B. metoprolol tartrate
C. metformin XR
D. atenolol
*Correct: A. Toprol XL = succinate (extended release for HF); tartrate is immediate release (Lopressor). Closest miss B — common error; the salt form matters clinically. (See Chapter 2.9, Drug Profile: Metoprolol; frequency tag HIGH.)* `[FDA PI: Toprol XL]`

---

## 10. Drill Kit Format Variation

PTCE itself uses standard 4-option single-best-answer MCQ exclusively. Drill kits inside this book may deviate slightly for higher-density drilling, **but only in two ways**:

1. **Grouped-class identification:** "Which of the following is in the SSRI class? A. fluoxetine B. paroxetine C. bupropion D. citalopram" — single-best-answer where 3 are in-class and 1 is the odd-one-out (NOT multiple-select; PTCE does not use multi-select and the book should not condition readers to expect it).

2. **Brief fill-in (front-matter only of the drill kit):** "Generic name for Lipitor: ____" — limited to the first 10 items of Drill Kit A as a warm-up. After the warm-up block, drill kits return to standard 4-option MCQ.

Drill kit rationales: **2-move (correct + 1 elimination + chapter ref), 20–35 words.** Full 4-move reserved for Part 7 full tests.

---

## 11. Stem-Language Patterns to USE

- "A patient brings…"
- "A pharmacy technician receives…"
- "Per federal law…"
- "According to USP <797>…"
- "Per DSCSA…"
- "Which of the following is…"
- "What is the most appropriate action…"
- "Calculate the days supply…"
- "Which of the following best describes…"
- "What is the correct generic name for…"

## 12. Stem-Language Patterns to AVOID

- "Always" / "Never" (absolutes are auto-flagged as bad-stem signals)
- "Which is best" / "Most correct" (PTCE uses "most appropriate")
- Double negatives ("Which is NOT not allowed")
- Rhetorical phrasing ("Did you know that…")
- "EXCEPT" stems in caps (PTCE retired these from sample items; if used, lowercase "except" only in scenarios where the negative form is unavoidable — cap at 2 per 90-Q test)
- "All of the following are X except…" (deprecated; replace with "Which of the following is NOT X")
- First-person voice in stems ("I want to know…")

Source: `[PTCB sample items]`, `VOICE-STYLE-GUIDE §Q.forbidden stem patterns`.

---

## Drafter's Checklist — 8-Item Binary Check Per Question

Before committing any question, drafter answers YES to all 8. Any NO → revise.

1. **Source-traceable?** Every fact in stem + correct answer + rationale has an inline source tag (`[ISMP]`, `[FDA PI]`, `[21 CFR X]`, `[USP <797>]`, `[VERIFY]`).
2. **Single correct answer?** Exactly one of A/B/C/D is defensibly correct; no "two could be right" ambiguity.
3. **Length parity?** Correct answer is not the longest or shortest option by more than ~30%. (PTCE distractor-balance norm.)
4. **No all-of/none-of-the-above?** Zero instances. No "both A and B" combo answers.
5. **Scenario rate on target?** Per-test scenario count tracks toward 35–45% of 90 items (32–40 scenarios per test).
6. **Rationale follows 4-move (full test) or 2-move (drill kit)?** Word count 35–80 (full test) or 20–35 (drill kit).
7. **Chapter back-reference present?** Format `(See Chapter X.Y, [section name])`; resolves to an actual chapter in CONTENT-OUTLINE.
8. **Frequency tag where applicable?** Medication items reference HIGH / MED / LOW PTCE-frequency tag from the drug profile card (per CONTENT-OUTLINE #12).

---

## Uncertainties Flagged

- **Sch II written-Rx expiration:** Federal law (21 CFR 1306.11) does not set an expiration; many states do. Stems must phrase to test the federal/state interaction, not imply a federal 30-day rule. `[VERIFY: DEA Practitioner's Manual current]`
- **USP <797> BUD tables:** 2023 revision restructured Category 1 / Category 2 / Category 3 CSPs. Drafter must verify against the current USP revision at typeset, not at write. `[VERIFY: USP <797> revision date current at typeset]`
- **NIOSH Hazardous Drug List:** Updated periodically; cite the list version active at typeset. `[VERIFY]`
- **DSCSA enhanced drug distribution security requirements:** Stabilization period and exemptions evolved through 2024–2025. Items testing T3 mechanics are safe; items testing implementation deadlines must be date-stamped. `[VERIFY: FDA DSCSA guidance current]`
- **Insurance/DAW codes:** Plan-specific variation; questions should test the published NCPDP DAW code definitions, not payer-specific overrides.

---

**End of pattern reference.** Drafter uses this file as the single source of truth for Part 7 question construction. Any deviation requires explicit note in the manuscript margin and CPhT reviewer sign-off.
