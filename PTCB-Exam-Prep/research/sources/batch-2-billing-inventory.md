# Batch 2 Source — Third-Party Billing + Inventory + Days Supply + Recall Handling

**Scope:** PTCE Content Outline 2026 — Order Entry & Processing domain (22.50% of exam); maps to manuscript Parts 4.4, 4.6, 4.7
**Compiled:** 2026-05-31 by sourced-research agent (Trend Researcher dispatch)
**Compliance gate:** COMPLIANCE-CHECKLIST.md §K — every fact in manuscript Parts 4.4–4.7 must trace to citation tag below
**Cross-references:** Part 5.4 (FDA recall framework, already drafted) in `/manuscript/part-05-federal-2026.md`; Federal Law Dossier §10 (340B scope) in `/research/deep-rd-federal-law-dossier.md`

**Per PTCB 2026 Content Outline:** Billing & Reimbursement is **embedded inside Order Entry & Processing**, not its own domain. The standalone PTCB Billing & Reimbursement Certificate (updated 2026-01-05) is a separate credential, out of scope for the base PTCE. This file targets the PTCE-tested subset only.

---

## 1. Third-Party Billing — The 5 Critical Fields on a Pharmacy Insurance Card

Pharmacy insurance claims route electronically using the **NCPDP Telecommunication Standard** (current production version: D.0). The standard defines fixed-position fields identifying patient, plan, and routing path. Five fields drive every claim.

| Field | What it is | Format | What it does |
|---|---|---|---|
| **BIN** (RxBIN, IIN) | Bank Identification Number / Issuer Identification Number | 6 numeric digits | Identifies which **processor/PBM** receives the claim. Routes the transaction to the correct adjudicator (Caremark, Express Scripts, OptumRx, etc.). |
| **PCN** (Processor Control Number) | Secondary routing identifier defined by the processor | Alphanumeric, variable length | Tells the processor **which plan or benefit package** within its book of business should adjudicate. A single BIN can serve many PCNs. |
| **Group ID** (RxGrp) | Identifies the **employer group / plan sponsor** | Alphanumeric | Determines the specific formulary, copay structure, and benefit design. |
| **Member ID / Cardholder ID** | Unique patient identifier | Alphanumeric, plan-defined | Identifies the individual policyholder. |
| **Person Code** | Distinguishes individuals on a **shared policy** | 2-3 digit suffix (01 = cardholder, 02 = spouse, 03+ = dependents) | Family-plan routing. Wrong person code = wrong patient on claim = potential HIPAA event + reject. |

**Where they appear on a real card:** NCPDP industry convention places routing fields on the **front** of the card in fixed order — RxBIN, RxPCN, RxGrp, Member ID, then dependents/person codes.

**Routing flow:** BIN → processor → PCN → which plan engine → Group ID → which formulary → Member ID + Person Code → which patient.

**PTCE relevance:** the exam tests whether you can identify each field on a card image and explain what happens if any one is wrong (e.g., Reject 06 "M/I Group ID", Reject 07 "M/I Cardholder ID").

---

## 2. Standard NCPDP Claim Rejection Codes

**M/I = Missing/Invalid.** "Resubmit" = fix the data field and re-send; "Call" = phone/portal step required before another claim attempt.

| Code | Meaning | Tech action |
|---|---|---|
| **07** | M/I Cardholder ID | Verify Member ID on card; resubmit. |
| **08** | M/I Person Code | Confirm which family member; resubmit. |
| **09** | M/I Birth Date | Verify DOB matches plan record; resubmit. |
| **13** | M/I Other Coverage Code | Patient has secondary coverage flag; resubmit with correct OCC. |
| **14** | M/I Eligibility Clarification Code | Specific eligibility scenario (student, override) needs the right ECC value; resubmit. |
| **19** | M/I Days Supply | Days-supply field blank or implausible; recalculate (see §4) and resubmit. |
| **21** | M/I Product/Service ID | NDC field blank or malformed; correct NDC and resubmit. |
| **25** | M/I Prescriber ID | Prescriber NPI missing or invalid; verify NPI in registry and resubmit. |
| **39** | M/I Diagnosis Code | ICD-10 required for this claim (diabetic supplies, some specialty drugs); call prescriber. |
| **54** | Non-Matched NDC Number / NDC Not on File | NDC not in plan's drug database; verify NDC is current; may need different NDC for same drug. |
| **64** | Claim Submitted Does Not Match Prior Authorization | PA exists but claim differs (NDC, quantity, prescriber, date). Pull PA details, correct claim, resubmit. |
| **65** | Patient Is Not Covered | Plan terminated or never effective for this DOS; call insurance; may need cash or different coverage. |
| **70** | Product/Service Not Covered (Plan/Benefit Exclusion) | Drug is non-formulary; call prescriber for therapeutic alternative on formulary, or initiate PA. |
| **75** | Prior Authorization Required | Initiate PA workflow (see §3). |
| **76** | Plan Limitations Exceeded | Quantity or days supply exceeds plan limit; recalculate, contact plan for override, or reduce dispensed quantity. |
| **79** | Refill Too Soon | Patient still has supply per plan's threshold (commonly 75%); see §4 and §7 trap #4. |
| **88** | DUR Reject Error | Drug Utilization Review intervention required (drug-drug interaction, therapeutic duplication, high dose); pharmacist must review; may submit DUR override codes. |

**Action pattern (PTCE-tested):**

- **Resubmit** the same claim → only when original was a data-entry error (07, 08, 09, 13, 14, 19, 21, 25).
- **Call insurance** → eligibility issues (65), plan-limit overrides (76), PA mismatches (64).
- **Call prescriber** → non-formulary alternatives (70), diagnosis code (39), PA initiation (75).
- **DUR override** → 88 requires pharmacist judgment, never auto-resubmit.
- **Patient cash** → only after above options exhausted and patient consents.

---

## 3. Prior Authorization Workflow

**When PA is required** (plan-design triggers, not a single drug list):

- **Non-formulary** (Tier 3+ specialty, or off-formulary entirely)
- **Step therapy** — patient must try a cheaper preferred drug first
- **Quantity limit** — exceeds plan-defined max (e.g., >2 inhalers/month)
- **Age restriction** — drug approved only for certain age ranges per FDA labeling
- **High-cost specialty** — biologics, oncology, MS drugs, GLP-1s for non-diabetes indications
- **Off-label use**

**Workflow (NCPDP SCRIPT standard messages):**

1. Claim submits → rejects with **Reject 75** (PA required).
2. Pharmacy notifies prescriber — fax form, ePA portal (CoverMyMeds, Surescripts), phone. NCPDP SCRIPT now supports electronic PA (ePA) messages prescriber-to-payer.
3. Prescriber submits clinical justification (diagnosis, prior therapy history, lab values).
4. Payer returns: **approved**, **denied**, or **request for more information**.
5. On approval, payer issues a **PA reference number** valid for a defined date range and tied to specific drug/strength/quantity.
6. Pharmacy resubmits claim with PA number → claim pays.

**Turnaround time (current Part D rules, 2026):** Part D plans must decide **standard PA within 72 hours** and **expedited PA within 24 hours**. Plans may request extensions in limited cases. `[UNVERIFIED — confirm 72/24 framework remains the testable answer for PTCE 2026.]`

---

## 4. Days Supply Calculation Patterns

Days supply directly determines refill timing and claim acceptance. Wrong days supply → Reject 19 (M/I Days Supply) or Reject 79 (Refill Too Soon).

**Standard formula:**
```
Days Supply = Total Quantity Dispensed / Quantity Used Per Day
```

### Eye drops
- **Industry convention: 20 drops per mL** for ophthalmic solutions.
- Suspensions are larger drops — **12-15 drops per mL** per most PBMs. Confirm the plan's factor.
- Formula:
```
Days Supply = (mL × 20) / (drops per dose × doses per day × eyes treated)
```
- Example: 5 mL bottle, 1 drop in each eye 4 times daily = (5 × 20) / (1 × 4 × 2) = 100 / 8 = **12 days**.
- `[UNVERIFIED — needs CPhT reviewer audit]` The 20 drops/mL convention is widely standardized but specific PBMs publish their own factors that may override.

### Inhalers
- Count **actuations per canister**, not mL.
- Common products (verify against current PI): ProAir HFA = 200 actuations; Ventolin HFA = 200; Symbicort = 60 or 120 by strength; Advair Diskus = 60.
- Formula:
```
Days Supply = total actuations / (puffs per dose × doses per day)
```
- Example: 200-actuation albuterol inhaler, 2 puffs Q6H = 200 / (2 × 4) = **25 days**.
- PRN inhalers default to a plan-defined dose assumption (commonly Q4-6H).
- `[UNVERIFIED — actuations per canister must be confirmed against current package insert per individual product.]`

### Insulin (vials and pens)
- U-100 insulin = **100 units per mL**.
- Standard vial = 10 mL = 1,000 units. Pen = typically 3 mL = 300 units (5-pen box = 1,500 units).
- Formula:
```
Days Supply = total units dispensed / units per day
```
- Example: 30 units TID = 90 units/day. One 10-mL vial (1,000 units) → 1,000 / 90 = **11 days** (round down — never overstate, which triggers refill-too-soon traps).
- Pen-priming convention: some plans require ~2 units per dose subtracted for priming.
- `[UNVERIFIED — pen priming subtraction is not uniform across PBMs.]`

### Topical creams
- Quantity per day depends on **BSA treated** and **fingertip-unit (FTU)** convention. PTCE rarely tests BSA math but does test that creams use **grams per application**, not mL.
- Standard FTU ≈ **0.5 g**, covers ~2% BSA.
- Formula:
```
Days Supply = total grams dispensed / (grams per application × applications per day)
```

### Birth control packs
- **Cycle = 28 days regardless of pack type.** A 21+7 pack (21 active + 7 placebo) covers 28 days. A 24+4 or 28-pill pack also covers 28 days.
- One pack = 28 days. Three packs = 84 days.
- Extended-cycle (e.g., Seasonale) = 84-day cycle per pack.

### Refill-too-soon and the 75% threshold
- Industry default: patient must have used **75% of previous fill** before plan covers refill. 30-day Rx → eligible to refill on day 23.
- States range 70-90%, average ~79% per the CMS Medicaid 2016 DUR Summary Report.
- Controlled substances often require **higher threshold** (90%) and may bar early refill entirely for CII.
- Vacation override: 90+ days outside US may justify extended supply (plan-specific).
- Reject 79 → tech checks last fill date, calculates expected exhaustion, then waits or calls insurance for one-time override (vacation, dose change, lost meds).

---

## 5. Inventory Management

### Par levels
- Par = **minimum quantity** that should always be on hand. Reorder triggered at par.
- Set from **historical utilization** with seasonal adjustment (allergy spring/summer; flu winter).
- Common target: ~30 days on hand for retail; less for fast movers, more for slow/high-cost.
- Max = ceiling above which excess capital is tied up in stock that may expire.

### Perpetual vs. periodic inventory
- **Perpetual:** running balance updated in real time at receipt, dispense, transfer, adjustment. Required for Schedule II under DEA recordkeeping; widely used for all CS.
- **Periodic:** physical counts at set intervals. DEA requires **biennial physical inventory** of all CS at minimum; many state boards require annual.

### Expired stock handling
- **FEFO** = First Expiry, First Out — rotate so soonest-expiring is dispensed first.
- **Short-date review** = monthly review of stock expiring in next 60-90 days.
- **Manufacturer return window:** most manufacturers accept returns of unexpired drugs within **3 months before** expiration, and expired drugs up to a defined window after (commonly 6-12 months past expiry, varies by manufacturer). Processed through a **reverse distributor**.
- **Credit recovery:** typically ~85-90% of wholesale value when returned within window. Far-past-expiry stock gets no credit.
- **Reverse distributor role:** licensed entity (separate DEA registration for CS) that handles return logistics, sorts returnable vs. destructible, processes manufacturer credit, and destroys unreturnable product per DEA/EPA standards.

### Pharmacy-level recall workflow
Cross-reference to manuscript Part 5.4 (FDA recall classifications under 21 CFR § 7) already drafted in `/manuscript/part-05-federal-2026.md`.

**Tech-side workflow when a recall notice arrives:**
1. Receive recall notice (manufacturer letter, FDA MedWatch, wholesaler bulletin).
2. Identify affected lot numbers and NDCs.
3. **Quarantine** all on-hand stock matching the lot/NDC — physically pull to labeled "DO NOT DISPENSE" bin.
4. Run **dispense report** for the affected NDC/lot over the recall date range to identify patients.
5. **Notify patients per recall class:**
   - **Class I** (reasonable probability of serious adverse health consequences / death) → patient notification required.
   - **Class II** (temporary or medically reversible adverse effects) → patient notification per pharmacist judgment.
   - **Class III** (not likely to cause adverse effects) → typically shelf-level removal only, no patient notification required.
6. Document return to reverse distributor or manufacturer per recall instructions.
7. Retain recall documentation per state board recordkeeping rules (commonly 2-3 years).

---

## 6. The 340B Program — Why It Is Out of Scope for PTCE

**Brief definition:** The 340B Drug Pricing Program (Section 340B of the Public Health Service Act, administered by HRSA) requires drug manufacturers to sell covered outpatient drugs to **eligible safety-net providers** (FQHCs, Ryan White clinics, disproportionate share hospitals, critical access hospitals, etc.) at **statutorily discounted prices** so those providers can "stretch scarce federal resources" to serve vulnerable patients.

**Why it is NOT testable in operational detail on PTCE:** per the project's Federal Law Dossier §10, 340B compliance is an **operational specialty** outside the base PTCE Knowledge Domains. The 2026 PTCE Content Outline lists 340B only under the **PTCB Billing & Reimbursement Certificate exam** (separate credential, updated 2026-01-05) — not the base CPhT exam.

**What the PTCE may test:** general awareness that 340B exists as a discount program for safety-net providers. That is the maximum depth. Do not test eligibility criteria, contract pharmacy mechanics, GPO prohibition, or duplicate-discount rules — those belong to the specialty exam.

**Manuscript guidance:** if any practice question references 340B, the rationale should explicitly state "operational detail beyond PTCE scope; recognized for awareness only." Cross-reference to `/research/deep-rd-federal-law-dossier.md` §10.

---

## 7. Common PTCE Traps in This Domain

### Trap 1 — Confusing BIN with Group ID
**Setup:** card shows RxBIN 003858, RxPCN ASPROD1, RxGrp WAEPDP, Member ID 123456789. Question: "which field tells the claim where to go?"

**Wrong answer learners pick:** Group ID (recognizable employer code).

**Correct answer:** BIN — it identifies the **processor**. Group ID identifies the employer/plan, but BIN routes the transaction to the right adjudicator first. Without BIN, the claim never reaches any plan.

### Trap 2 — Resubmitting a Reject 75 claim without changes
**Setup:** claim rejects with code 75. Distractor offers "resubmit the original claim."

**Wrong answer:** resubmit unchanged.

**Correct answer:** initiate PA workflow with prescriber, wait for approval, then resubmit **with the PA reference number** populated. Resubmitting unchanged just rejects 75 again.

### Trap 3 — Eye drop days supply with the wrong drops/mL factor
**Setup:** 10 mL ophthalmic **solution**, 2 drops each eye 4 times daily. Distractors use 10, 15, 20, 25 drops/mL.

**Correct factor (solution default):** **20 drops/mL.** (10 × 20) / (2 × 4 × 2) = 200 / 16 = **12.5 days, rounded down to 12**.

**Why learners miss it:** suspensions use 12-15 drops/mL — if the question says "suspension" the factor changes. Read the dosage form carefully.

### Trap 4 — Refill-too-soon scenario where 75% threshold isn't met
**Setup:** 30-day supply dispensed day 0. Patient returns day 18 wanting refill. Plan threshold = 75%.

**Wrong answer:** "refill because patient ran out early."

**Correct answer:** earliest refill is day 23 (30 × 0.75 = 22.5 → day 23). Patient must wait, OR pharmacy calls plan for override (lost meds, dose change, vacation), OR patient pays cash. Refill before day 23 → Reject 79.

### Trap 5 — Expired stock that gets re-dispensed
**Setup:** during recall investigation or shelf-pull, question describes expired drug inadvertently dispensed.

**Wrong answer:** "no action needed if patient hasn't complained."

**Correct answer:** pharmacist notified immediately; patient contacted; dispensing expired drug is a **state board reportable event** in many states and is a liability exposure. FEFO discipline and monthly short-date reviews are the prevention. The tech does not decide patient outreach — the pharmacist does.

---

## 8. Source Citations (for Auditable Source Margin)

| Tag for manuscript margin | Full citation |
|---|---|
| `[NCPDP Telecommunication Standard D.0]` | National Council for Prescription Drug Programs. *Telecommunication Standard Implementation Guide, Version D.0.* |
| `[NCPDP Reject Code XX]` | NCPDP reject code list, republished by Medi-Cal Rx Appendix D (effective 04/01/2026); Missouri DSS NCPDP v5.Ø Reject Codes; CT DSS Pharmacy NCPDP Reject Codes 2023; CVS Caremark Payer Sheet Appendix B. |
| `[NCPDP SCRIPT Standard]` | NCPDP SCRIPT Standard for electronic prescribing and electronic prior authorization. |
| `[CMS Appendix 13 — NCPDP Pharmacy ID Specifications]` | CMS Medicare Prescription Drug Coverage NCPDP Pharmacy Identification Specifications Information. |
| `[CMS Medicare Part D Manual]` | CMS Medicare Prescription Drug Benefit Manual — coverage determinations and PA chapters. |
| `[PTCB Content Outline 2026]` | PTCB. *PTCE Content Outline Effective January 2026.* |
| `[PTCB Billing & Reimbursement Update 2026-01-05]` | PTCB. *PTCB Announces Updates to Billing & Reimbursement Exam Content.* |
| `[FDA 21 CFR § 7.3]` | FDA recall classification definitions, Title 21 CFR Part 7. |
| `[ASHP Guidance on Medication Recalls]` | ASHP. *Guidance on Drug Recall Management.* |
| `[DEA 21 CFR § 1304]` | DEA recordkeeping for controlled substances, including biennial inventory. |
| `[CMS Medicaid 2016 DUR Summary Report]` | CMS Medicaid Drug Utilization Review State Comparison Summary Report 2016 — early refill threshold ranges. |
| `[HRSA 340B / 42 USC § 256b]` | HRSA Office of Pharmacy Affairs 340B Drug Pricing Program. |
| `[Federal Law Dossier §10]` | Internal: `/research/deep-rd-federal-law-dossier.md` §10 (340B scope). |

---

## 9. Reviewer Audit Flags (CPhT/PharmD must verify before manuscript ships)

1. **Eye drop drops/mL factor** — confirm 20 drops/mL is the default the PTCE 2026 sample items use; flag any variance for ophthalmic suspensions (12-15/mL range).
2. **Inhaler actuation counts** — re-verify each named product's actuations/canister against current package insert; PI updates change these.
3. **Insulin priming subtraction** — confirm whether the PTCE 2026 expects priming units subtracted from total. Industry practice varies by PBM.
4. **Refill-too-soon threshold** — confirm 75% is the PTCE default; some Medicaid programs use 80-90%.
5. **PA turnaround windows** — confirm 72-hour standard / 24-hour expedited remains current as of typeset date.
6. **Reverse distributor return windows** — manufacturer-specific. Confirm 3-months-before-expiry default still reflects current industry practice.
7. **340B scope statement** — confirm with current PTCE Content Outline that 340B remains awareness-only on the base CPhT exam.
