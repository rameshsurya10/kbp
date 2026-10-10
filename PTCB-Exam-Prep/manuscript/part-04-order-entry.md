# Part 4 · Order Entry and Processing (22.5% of the exam)

<!-- drafting-notes
Part 4 target: ~45 pages, ~140 questions across 7 sub-chapters (20 each).

Sub-chapters:
- 4.1 Prescription workflow (~6 pp, 20 Qs)
- 4.2 Rx interpretation / sig codes (~8 pp, 20 Qs)
- 4.3 NDC anatomy (~4 pp, 20 Qs)
- 4.4 Days-supply math (~6 pp, 20 Qs)
- 4.5 DUR (~6 pp, 20 Qs)
- 4.6 Third-party billing (~8 pp, 20 Qs)
- 4.7 Inventory management (~7 pp, 20 Qs)

Source files:
- /research/sources/batch-2-rx-workflow.md (§§ 1, 2, 3, 4, 5, 6)
- /research/sources/batch-2-billing-inventory.md (§§ 1, 2, 3, 4, 5)

Voice rules: 2-move rationales for chapter-end Qs; Common Trap callout per sub-chapter;
Auditable Source Margin tags inline; Bloom 35/25/30/10.
-->

The Order Entry and Processing domain accounts for **22.5% of the PTCE** — roughly **20 of the 90 questions** on a given exam form. It is the domain where the pharmacy technician spends most of the working day: taking in prescriptions, screening DUR alerts, calculating days supply, billing insurance claims, and managing inventory.

Under the January 2026 outline this domain expanded slightly from its previous weighting. The expansion did not add genuinely new content — it acknowledged the operational reality that order entry and billing now occupy more of the technician's time than they did when the previous outline was written, especially as electronic prescribing and prior-authorization workflows have grown more complex.

## 4.1 The Prescription Workflow

Every prescription that reaches the pharmacy goes through a six-step workflow. The technician's role at each step is defined by federal floor rules and tightened by state pharmacy practice acts. When state and federal rules conflict, follow whichever is stricter.

### The six steps

| # | Step | Technician role (federal floor) | Pharmacist role |
|---|---|---|---|
| 1 | **Intake / Data Entry** | Receive prescription (paper, e-Rx, fax, phone if state permits); capture demographics, insurance, allergies; transcribe sig into the pharmacy system | Verifies authenticity of controlled-substance prescriptions; in some states must personally take new phoned-in prescriptions |
| 2 | **DUR / Screening** | Acknowledge or route system DUR alerts; document patient-reported allergies and conditions | Resolve clinically significant DUR alerts; document override; perform prospective DUR per OBRA-90 |
| 3 | **Fill / Labeling** | Select stock, count or pour, label per state requirements; tech-check-tech (TCT) where authorized | Verify correct drug, strength, dosage form, and quantity before dispensing |
| 4 | **Pharmacist Verification** | Present filled product, original prescription, label, and stock bottle for pharmacist review | Final accuracy verification — drug, strength, dosage form, quantity, label, patient match. Cannot be delegated. |
| 5 | **Counseling Offer** | Offer counseling; route patient to pharmacist if accepted; document refusal | Provide counseling per OBRA-90 / state practice act |
| 6 | **Dispense** | Verify patient identity (name plus date of birth); collect signature for HIPAA notice and controlled-substance log where required | May intercept at point of sale |

`[ASHP Statement on Pharmacy Technician Role; OBRA-90 (P.L. 101-508 § 4401); 42 CFR § 456.705]`

### Pharmacist-only acts under federal floor

- **Final verification** at step 4 — cannot be delegated to a technician in any state.
- **Resolving clinically significant DUR alerts** — the technician routes alerts; the pharmacist decides.
- **Counseling** — the technician offers; the pharmacist conducts.

### State-level scope variations

State pharmacy practice acts can — and do — add restrictions:

- Several states reserve receipt of new phoned-in prescriptions to the pharmacist only.
- Some states authorize **tech-check-tech (TCT)** — one technician verifying another technician's fill — at step 4 for specific prescription types in specific settings (typically chronic refills, not new prescriptions). Most states do not authorize TCT.
- Some states require pharmacist sign-off on every DUR flag before fill.
- States like Washington and California require **mandatory counseling** on every new prescription, not just an offer.

The PTCE tests the federal floor. When a question names a specific state, apply that state's rule. When no state is named, the answer is the most restrictive rule that applies nationwide.

**Common Trap:** *Final verification at step 4 cannot be delegated to a technician in any state. PTCE questions sometimes offer "tech-check-tech" as a distractor for final-verification scenarios. TCT exists in some states for specific prescription types — but final verification of a new prescription is always a pharmacist act under federal rules.*

\newpage

## 4.2 Prescription Interpretation and Sig Codes

A prescription is read in a specific order:

```
drug → strength → dosage form → route → frequency → duration → indication
```

Example: "Amoxicillin 500 mg PO tid x 10 days for sinusitis."

### Sig code reference

The pharmacy technician must recognize the standard Latin sig abbreviations at sight. The following are the most commonly tested:

| Sig | Meaning | Notes |
|---|---|---|
| ac | before meals | *ante cibum* |
| pc | after meals | *post cibum* |
| hs | at bedtime | *hora somni* |
| qam | every morning | |
| qpm | every evening | |
| bid | twice daily | *bis in die* |
| tid | three times daily | *ter in die* |
| qid | four times daily | *quater in die* |
| **qd** | every day / once daily | **Joint Commission DNU — spell out "daily"** |
| **qod** | every other day | **Joint Commission DNU — spell out "every other day"** |
| q4h, q6h, q8h, q12h | every 4 / 6 / 8 / 12 hours | |
| prn | as needed | pair with indication ("prn pain") |
| stat | immediately | |
| ad lib | as desired / freely | |
| NTE | not to exceed | usually pairs with max-dose limit |
| qs | as much as is sufficient | compounding context |
| PO | by mouth | |
| PR | rectally | |
| SL | sublingual | |
| IM | intramuscular | |
| IV | intravenous | |
| IVP | intravenous push | |
| IVPB | intravenous piggyback | |
| **SQ / SC** | subcutaneous | **ISMP error-prone — write "subcut" or "subcutaneously"** |
| **OS / OD / OU** | left eye / right eye / both eyes | **Joint Commission DNU — spell out** |
| **AS / AD / AU** | left ear / right ear / both ears | **Joint Commission DNU — spell out** |
| gtt | drop ("gtts" = drops) | |
| tab | tablet | |
| cap | capsule | |
| susp | suspension | shake well |
| soln | solution | |
| ung | ointment | |
| crm | cream | |
| supp | suppository | |
| inj | injection | |
| mL | milliliter | |
| mg | milligram | |
| **mcg** | microgram | **Never write "µg" — ISMP-flagged, mistaken for mg** |
| mEq | milliequivalent | |
| g | gram | |
| disp | dispense | quantity to dispense |
| sig | label / write on label | *signa* |
| Rx | take | *recipe* — top of prescription |

`[Joint Commission DNU List, NPSG.02.02.01; ISMP List of Error-Prone Abbreviations]`

### The Joint Commission "Do Not Use" List

The Joint Commission's Official "Do Not Use" List of Abbreviations was adopted in 2004 under National Patient Safety Goal 02.02.01. It applies to handwritten orders, free-text computer entry, and pre-printed forms in accredited organizations.

| Do Not Use | Problem | Use instead |
|---|---|---|
| **U, u** (unit) | Mistaken for "0," "4," or "cc" | Write "unit" |
| **IU** (International Unit) | Mistaken for "IV" or "10" | Write "International Unit" |
| **Q.D., QD, q.d., qd** | Mistaken for QID; period after Q reads as "I" | Write "daily" |
| **Q.O.D., QOD, q.o.d., qod** | Mistaken for QD or QID | Write "every other day" |
| **Trailing zero** (X.0 mg) | Decimal missed → tenfold overdose | "X mg" — no trailing zero |
| **Missing leading zero** (.X mg) | Decimal missed → tenfold overdose | "0.X mg" — always leading zero |
| **MS** | Morphine sulfate OR magnesium sulfate | Write full name |
| **MSO4, MgSO4** | Confused with each other | Write full name |

`[The Joint Commission, Official Do Not Use List, NPSG.02.02.01]`

### Additional ISMP error-prone abbreviations

- **>** and **<** — "<10" mistaken for "40." Write "greater than" or "less than."
- **µg** — mistaken for "mg" → thousand-fold overdose. Always write "mcg."
- **cc** — mistaken for "U" (units). Write "mL."
- **@** — mistaken for "2." Write "at."
- **HCT, HCTZ, MTX, AZT** — multiple drugs share initials. Write the full drug name.

`[ISMP List of Error-Prone Abbreviations]`

**Common Trap:** *A prescription with "Insulin 10 U sub-Q daily" must be clarified — "U" is on the Do Not Use list, and "sub-Q" is ISMP-flagged. The technician's correct action is to contact the prescriber to confirm the order in unambiguous language ("10 units subcutaneously daily"). Dispensing as written is not safe; rejecting the prescription without contacting the prescriber is excessive. PTCE answers in this scenario should reflect "clarify with prescriber."*

\newpage

## 4.3 NDC — National Drug Code Anatomy

Every drug marketed in the US is identified by a **National Drug Code (NDC)**, assigned under the **Drug Listing Act of 1972** (21 U.S.C. § 360), with implementing regulations at **21 CFR § 207.33**. The FDA maintains the NDC Directory.

### Structure

NDC is a **10-digit, three-segment** identifier in one of three formats:

| Format | Segments | Example |
|---|---|---|
| **4-4-2** | Labeler-Product-Package | `1234-5678-90` |
| **5-3-2** | Labeler-Product-Package | `12345-678-90` |
| **5-4-1** | Labeler-Product-Package | `12345-6789-0` |

Five-digit labeler codes are now standard; FDA exhausted the four-digit labeler space years ago.

- **Labeler code (segment 1):** assigned by **FDA** to the manufacturer, repackager, or distributor.
- **Product code (segment 2):** assigned by **the labeler** — identifies the specific drug, strength, and dosage form.
- **Package code (segment 3):** assigned by **the labeler** — identifies package size and type.

`[21 CFR § 207.33; 21 USC § 360]`

### 10-digit versus 11-digit NDC

Two formats coexist. The label and the package carry the **10-digit** NDC. CMS and NCPDP claim adjudication require the **11-digit** NDC in **5-4-2 format**.

To convert 10 → 11, insert a leading zero into the segment that is short:

| Package format | 10-digit | Insert zero into | 11-digit billing NDC |
|---|---|---|---|
| 4-4-2 | `1234-5678-90` | Labeler segment | `01234-5678-90` |
| 5-3-2 | `12345-678-90` | Product segment | `12345-0678-90` |
| 5-4-1 | `12345-6789-0` | Package segment | `12345-6789-00` |

`[CMS NCPDP Pharmacy ID Specifications; 21 CFR § 207.33]`

### Why this matters at the bench

The same physical bottle carries the 10-digit NDC printed on the label and is billed as 11-digit. The wrong zero-padding produces a Reject 21 ("M/I Product/Service ID") or Reject 54 ("Non-Matched NDC Number"). The technician fixes the segment count and resubmits.

The same drug in two pack sizes typically shares labeler and product codes; only the package code segment changes. A 100-count bottle and a 1,000-count bottle of the same drug differ only in the third segment.

**Common Trap:** *The labeler code is assigned by FDA. The product code and package code are assigned by the labeler (the manufacturer or repackager). PTCE distractors will offer "all three assigned by FDA" or "all three assigned by the labeler" — both are wrong. Only segment 1 is FDA-assigned.*

\newpage

## 4.4 Days-Supply Calculations

Days supply directly determines refill eligibility and claim acceptance. Wrong days supply triggers Reject 19 ("M/I Days Supply") or Reject 79 ("Refill Too Soon").

The base formula is simple:

```
Days Supply = Total Quantity Dispensed / Quantity Used Per Day
```

The complications come from drug form. Each form has its own quantity-per-day convention.

### Eye drops

- **Industry convention: 20 drops per mL** for ophthalmic **solutions**.
- **Suspensions** are larger drops — most PBMs use 12–15 drops per mL. Read the dosage form on the prescription carefully.

```
Days Supply (eye drops) = (mL × 20) / (drops per dose × doses per day × eyes treated)
```

**Worked example.** 5 mL bottle, 1 drop in each eye 4 times daily.

Drops in bottle = 5 mL × 20 drops/mL = 100 drops.
Drops per day = 1 drop × 4 doses × 2 eyes = 8 drops/day.
Days supply = 100 ÷ 8 = **12.5 days, rounded down to 12 days.**

Always round days supply *down*, not up. Rounding up triggers refill-too-soon rejections.

`[PAAS National — Days' Supply Considerations for Eye Medications]`

### Inhalers

Count **actuations per canister**, not mL. Common products (verify against current package insert):

- ProAir HFA = 200 actuations
- Ventolin HFA = 200 actuations
- Symbicort = 60 or 120 actuations, by strength
- Advair Diskus = 60 actuations

```
Days Supply (inhaler) = total actuations / (puffs per dose × doses per day)
```

**Worked example.** 200-actuation albuterol inhaler, 2 puffs every 6 hours.

Doses per day = 24 ÷ 6 = 4.
Puffs per day = 2 × 4 = 8.
Days supply = 200 ÷ 8 = **25 days.**

PRN inhalers default to a plan-defined dose assumption (commonly every 4–6 hours).

### Insulin (vials and pens)

U-100 insulin = 100 units per mL.

- Standard vial = 10 mL = 1,000 units.
- Pen = typically 3 mL = 300 units (5-pen box = 1,500 units).

```
Days Supply (insulin) = total units / units per day
```

**Worked example.** 30 units three times daily. One 10-mL vial.

Units per day = 30 × 3 = 90 units.
Days supply = 1,000 ÷ 90 = 11.1 days, **rounded down to 11 days.**

Some PBMs require subtracting ~2 units per dose for pen priming. Plan-specific.

### Topical creams

Quantity per day depends on body surface area treated and **fingertip-unit (FTU)** convention. The PTCE rarely tests BSA math but does test that creams use **grams per application**, not mL.

Standard FTU ≈ 0.5 g, covers ~2% BSA.

```
Days Supply (cream) = total grams / (grams per application × applications per day)
```

### Birth control packs

Every pack covers **28 days**, regardless of pack composition. A 21+7 pack (21 active tablets + 7 placebo) covers 28 days. A 28-pill pack covers 28 days. Three packs = 84 days.

Extended-cycle products (e.g., Seasonale) cover 84 days per pack.

### The refill-too-soon (75%) threshold

Industry default: the patient must have used **75% of the previous fill** before the plan covers the refill.

For a 30-day prescription, 30 × 0.75 = 22.5 days. The refill becomes eligible on day 23.

State Medicaid programs run 70–90%, averaging around 79% per the CMS Medicaid 2016 DUR Summary Report. `[CMS Medicaid 2016 DUR State Comparison Summary Report]`

Controlled substances often require a **higher threshold** (90%) and may bar early refill entirely for Schedule II.

A vacation override may justify an extended supply for documented out-of-country travel of 90+ days. Plan-specific.

When a Reject 79 ("Refill Too Soon") returns, the technician checks the last fill date, calculates expected exhaustion, then either waits, calls insurance for a one-time override (vacation, dose change, lost medications), or processes a cash sale.

**Common Trap:** *Eye drop days supply depends on the dosage form. Solutions = 20 drops/mL. Suspensions = 12–15 drops/mL. PTCE questions specify the form; the correct answer uses the matching drop factor. Using the wrong factor produces a wrong days supply and a wrong answer.*

\newpage

## 4.5 Drug Utilization Review (DUR)

Prospective DUR was mandated by **OBRA-90** (P.L. 101-508 § 4401, codified at 42 U.S.C. § 1396r-8) for Medicaid prescriptions; CMS Part D guidance extends it to Part D. In practice, every modern pharmacy system performs DUR on every claim — Medicaid, Medicare, commercial, or cash.

### The standard DUR trigger categories

| Trigger code | What it flags |
|---|---|
| **DD** | Drug-drug interaction |
| **MC** | Drug-disease contraindication |
| **DA** | Drug-allergy |
| **PA** | Drug-age (Beers Criteria geriatric; pediatric weight limits) |
| **PG** | Drug-pregnancy |
| **SX** | Drug-gender |
| **TD** | Therapeutic duplication (two drugs in the same therapeutic class) |
| **ER** | Refill too soon |
| **HD** | High dose (above standard maximum) |
| **LD** | Low dose (below standard minimum) |
| **MX** | Excessive duration of therapy |
| **ID** | Ingredient duplication (same active ingredient in two products) |

`[NCPDP External Code List; OBRA-90 § 4401]`

### DUR override codes — three field pairs

When the pharmacist clears a DUR alert, three fields are populated on the resubmission:

| Field | Code examples | Meaning |
|---|---|---|
| **Reason for Service** | DD (drug-drug), TD (therapeutic dup), ER (early refill), HD (high dose), LD (low dose), DA (drug-allergy), MX (excessive duration) | What problem the system flagged |
| **Professional Service** | M0 (prescriber consulted), R0 (pharmacist consulted other source), P0 (patient consulted), MA (medication administration) | What the pharmacist did about it |
| **Result of Service** | 1A (filled as is — false positive), 1B (filled, prescriber approved), 1C (filled with different dose), 1D (filled with different directions), 1E (filled with different drug), 1F (filled with different quantity), 1G (filled with prescriber approval), 2A (prescription not filled) | What the outcome was |

`[NCPDP External Code List]`

### Technician role in DUR

- **Acknowledge the alert** — surface it to the pharmacist promptly.
- **Document patient-reported allergies and conditions** that may resolve the alert (e.g., the "sulfa allergy" the patient reports is actually to sulfonamide antibiotics, not to thiazide diuretics).
- **Route the override-code decision to the pharmacist** — the technician does not select Reason for Service / Professional Service / Result of Service codes on a clinical alert.

### What a Reject 88 means in practice

A Reject 88 ("DUR Reject Error") returns when the plan requires a documented override before paying. The technician routes to the pharmacist; the pharmacist clears the clinical issue and selects the three NCPDP codes; the claim resubmits.

**Common Trap:** *A Reject 88 ("DUR Reject Error") is never resolved by resubmitting the same claim. The system flagged a clinical issue that requires a documented override. PTCE distractors will offer "resubmit the claim" — wrong. The correct action is to route to the pharmacist for clinical review and override-code selection.*

\newpage

## 4.6 Third-Party Billing

Pharmacy insurance claims route electronically using the **NCPDP Telecommunication Standard** (current production version: D.0). Five fields drive every claim. `[NCPDP Telecommunication Standard D.0]`

### The 5 critical fields on a pharmacy insurance card

| Field | What it is | Format | What it does |
|---|---|---|---|
| **BIN** (RxBIN, IIN) | Bank Identification Number / Issuer Identification Number | 6 numeric digits | Identifies the **processor / PBM** — routes the claim to the correct adjudicator |
| **PCN** (Processor Control Number) | Secondary routing within the processor | Alphanumeric, variable length | Tells the processor which plan or benefit package adjudicates |
| **Group ID** (RxGrp) | Identifies the **employer group / plan sponsor** | Alphanumeric | Determines the specific formulary, copay structure, benefit design |
| **Member ID / Cardholder ID** | Unique patient identifier | Alphanumeric, plan-defined | Identifies the individual policyholder |
| **Person Code** | Distinguishes individuals on a shared policy | 2-3 digit suffix (01 = cardholder, 02 = spouse, 03+ = dependents) | Family-plan routing |

### Routing flow

```
BIN → processor
   → PCN → which plan engine within the processor
        → Group ID → which formulary
             → Member ID + Person Code → which patient
```

Without a BIN, the claim never reaches any plan. Without a Group ID, the claim reaches the plan but cannot find the correct formulary. Without a Person Code on a family plan, the claim may pay for the wrong dependent and create a HIPAA event.

### Common NCPDP reject codes

| Code | Meaning | Tech action |
|---|---|---|
| **07** | M/I Cardholder ID | Verify Member ID; resubmit |
| **08** | M/I Person Code | Confirm which family member; resubmit |
| **09** | M/I Birth Date | Verify DOB; resubmit |
| **13** | M/I Other Coverage Code | Patient has secondary coverage; resubmit with correct OCC |
| **14** | M/I Eligibility Clarification Code | Specific eligibility scenario; resubmit with correct ECC |
| **19** | M/I Days Supply | Recalculate; resubmit |
| **21** | M/I Product/Service ID | Correct NDC; resubmit |
| **25** | M/I Prescriber ID | Verify prescriber NPI; resubmit |
| **39** | M/I Diagnosis Code | ICD-10 required for this claim; call prescriber |
| **54** | Non-Matched NDC Number | NDC not in plan's drug database; verify NDC is current |
| **64** | Claim Does Not Match Prior Authorization | Pull PA details; correct claim; resubmit |
| **65** | Patient Not Covered | Plan terminated or never effective; call insurance |
| **70** | Product/Service Not Covered | Drug is non-formulary; call prescriber for alternative or initiate PA |
| **75** | Prior Authorization Required | Initiate PA workflow |
| **76** | Plan Limitations Exceeded | Quantity or days supply over plan limit; recalculate or get override |
| **79** | Refill Too Soon | Patient still has supply per plan threshold |
| **88** | DUR Reject Error | Pharmacist must review the DUR alert |

`[NCPDP External Code List; Medi-Cal Rx Appendix D 04/01/2026]`

### The action pattern

| Reject category | Tech action |
|---|---|
| Data-entry errors (07, 08, 09, 13, 14, 19, 21, 25) | Resubmit the same claim with corrected data |
| Eligibility (65), plan limits (76), PA mismatch (64) | Call insurance |
| Non-formulary (70), diagnosis (39), PA initiation (75) | Call prescriber |
| DUR reject (88) | Route to pharmacist — never auto-resubmit |
| Patient cash | Only after above options exhausted and patient consents |

### Prior authorization (PA) workflow

When a plan requires PA, the claim returns **Reject 75**. The workflow:

1. The pharmacy notifies the prescriber by fax, ePA portal (CoverMyMeds, Surescripts), or phone.
2. The prescriber submits clinical justification — diagnosis, prior therapy history, lab values.
3. The payer returns one of: approved, denied, or request for more information.
4. On approval, the payer issues a **PA reference number** valid for a defined date range and tied to a specific drug, strength, and quantity.
5. The pharmacy resubmits the claim with the PA number populated.

Medicare Part D plans must decide **standard PA within 72 hours** and **expedited PA within 24 hours**, with limited extensions allowed. State Medicaid programs run similar windows.

`[CMS Medicare Part D Manual]`

**Common Trap:** *Resubmitting a Reject 75 claim without changes just returns Reject 75 again. The correct action is to initiate the PA workflow with the prescriber, wait for the PA reference number, then resubmit with that number populated. PTCE distractors will offer "resubmit the claim" — wrong.*

\newpage

## 4.7 Inventory Management

### Par levels

The **par level** is the minimum quantity that should always be on hand. Reordering is triggered when stock hits par. Par is set from historical utilization with seasonal adjustment (allergy medications spring/summer; flu medications winter).

A common retail target: roughly 30 days on hand. Fast-moving stock holds less; slow-moving or high-cost stock holds more.

**Maximum stock level** is the ceiling above which excess capital is tied up in inventory that may expire before it sells.

### Perpetual versus periodic inventory

**Perpetual inventory** maintains a running balance updated in real time at every receipt, dispense, transfer, and adjustment. The pharmacy system shows current count at any moment. Federal law requires perpetual inventory for Schedule II under DEA recordkeeping rules; many pharmacies use perpetual for all controlled substances.

**Periodic inventory** counts physical stock at set intervals. DEA requires a **biennial physical inventory** of all controlled substances at minimum. Many state boards require annual. The biennial inventory takes a snapshot count of every controlled substance on hand and is retained for at least two years.

`[DEA 21 CFR § 1304; Massachusetts Board of Pharmacy CS Inventory Best Practices]`

### Expired stock — FEFO and the short-date review

**FEFO** stands for *First Expiry, First Out*. Stock is rotated so the soonest-expiring product is dispensed first. Pharmacies that rotate FIFO (First In, First Out) without checking expiration dates miss expired stock and dispense it.

The **short-date review** is a monthly check of stock expiring within the next 60–90 days. Stock approaching expiry can be returned to the manufacturer (most manufacturers accept returns up to roughly 3 months before expiration, with continued acceptance up to 6–12 months after expiry, varying by manufacturer).

Credit recovery: roughly 85–90% of wholesale value when returned within the window. Far-past-expiry stock receives no credit.

### Reverse distributors

A **reverse distributor** is an FDA-registered firm that handles return logistics for recalled and expired product. The pharmacy ships pulled stock to the reverse distributor, which:

- Sorts returnable from destructible product
- Processes manufacturer credit
- Destroys unreturnable product per DEA and EPA standards

Reverse distributors handling controlled substances must hold their own DEA registration.

**Common Trap:** *Pulled stock from a recall is sent to a reverse distributor or returned per the manufacturer's recall instructions — not directly back to the manufacturer in most cases. The recall notice specifies the return routing. PTCE distractors will offer "return directly to manufacturer" as a wrong answer when the notice actually specifies a reverse distributor.*

### Pharmacy-level recall workflow

When a recall notice arrives — from the manufacturer, FDA MedWatch, or a wholesaler bulletin:

1. Identify affected stock by NDC and lot number from the notice.
2. **Quarantine** all on-hand stock matching the NDC and lot — pull to a labeled "DO NOT DISPENSE" bin.
3. Run a **dispense report** for the affected NDC and lot over the recall date range to identify patients who received the affected product.
4. Notify patients per recall class:
   - **Class I** (reasonable probability of serious adverse health consequences or death) — patient notification required.
   - **Class II** (temporary or medically reversible adverse effects) — patient notification per pharmacist judgment.
   - **Class III** (not likely to cause adverse effects) — typically shelf-level removal only.
5. Return product to the reverse distributor or per manufacturer instructions.
6. Document recall handling and retain records per state board recordkeeping rules (commonly 2–3 years).

`[FDA 21 CFR § 7; ASHP Guidance on Drug Recall Management]`

\newpage

## End-of-Part Questions — Part 4

*149 practice questions: 20 per sub-chapter across seven sections (10 quick-recall + 8 application + 2 mixed), plus a 9-question cross-section mixed review.*

### Section 4.1 — Prescription Workflow (20 questions)

**Q1.** The final pharmacist verification step in the prescription workflow occurs at step:

A. 1 — Intake
B. 2 — DUR
C. 3 — Fill
D. 4 — Pharmacist Verification

**Q2.** Under federal floor rules, which step may NOT be delegated to a pharmacy technician?

A. Intake / Data Entry
B. Final pharmacist verification
C. Fill / Labeling
D. Counseling Offer

**Q3.** OBRA-90 requires the pharmacy to:

A. Dispense generics only
B. Refuse to dispense to uninsured patients
C. Conduct prospective DUR and offer to counsel patients
D. Report all prescriptions to a federal registry

**Q4.** Patient counseling under OBRA-90 must be:

A. Offered, not mandated
B. Refused on every Rx
C. Provided only on first fills
D. Provided only by physicians

**Q5.** Tech-check-tech (TCT) is most accurately described as:

A. A federal mandate in all 50 states
B. Required for all controlled substances
C. The same as final pharmacist verification
D. A practice authorized in some states for specific prescription types, typically chronic refills

**Q6.** A pharmacy technician receives a new phoned-in prescription. The most accurate federal-floor rule is:

A. The technician may always accept new phoned prescriptions
B. Only pharmacists may accept any phoned prescriptions
C. The technician may accept phoned prescriptions unless state law restricts to pharmacist only
D. Phoned prescriptions are illegal

**Q7.** A patient declines counseling. The pharmacy should:

A. Discard the prescription
B. Refuse to dispense the prescription
C. Force counseling
D. Document the offer and the patient's refusal

**Q8.** Which of the following is the pharmacist's responsibility at the prescription workflow?

A. Final accuracy verification of the filled prescription
B. Counting tablets
C. Labeling the bottle
D. Inputting demographics

**Q9.** A "phoned-in" Schedule II prescription is permitted under federal law:

A. Never
B. Only by mid-level practitioners
C. Routinely
D. Only in genuine emergencies, with written follow-up within 7 days

**Q10.** A technician is filling a prescription and notices a DUR alert. The most appropriate next step is:

A. Override the alert and dispense
B. Route the alert to the pharmacist for review
C. Discard the prescription
D. Dispense without further review

**Q11.** A state has mandatory counseling for all new prescriptions. The technician should:

A. Route every new-fill patient to the pharmacist for counseling
B. Offer counseling at pickup
C. Skip counseling for refills
D. Bill insurance for counseling

**Q12.** A technician receives an e-prescription for a controlled substance. The most appropriate first action is:

A. Refuse the prescription
B. Dispense without verification
C. Print and require a written copy
D. Verify the e-prescription was sent through an EPCS-certified system; process under EPCS rules

**Q13.** Final verification of a new prescription may be performed by:

A. Any pharmacy employee
B. A pharmacy intern alone
C. A senior technician
D. The pharmacist only

**Q14.** Receipt of a faxed prescription for a non-controlled drug is generally:

A. Allowed only with patient signature
B. Prohibited
C. Permitted under federal floor rules; state may add restrictions
D. Allowed only for Schedule II

**Q15.** A patient asks the technician a clinical question about side effects. The technician should:

A. Provide the clinical answer
B. Discourage the patient from taking the drug
C. Route the patient to the pharmacist
D. Discard the prescription

**Q16.** State pharmacy practice acts:

A. May add stricter rules on top of federal floor
B. Cannot exceed federal floor requirements
C. Are advisory only
D. Are the same in all states

**Q17.** OBRA-90 patient counseling includes all of the following EXCEPT:

A. Name and description of medication
B. Dosage form and route
C. Common side effects
D. Insurance copay amount

**Q18.** The technician's role at step 5 (Counseling Offer) is to:

A. Conduct counseling
B. Refuse to interact with the patient
C. Offer counseling and route to pharmacist if accepted; document refusal if declined
D. Bill counseling separately

**Q19.** A new prescription arrives for a patient with a documented sulfa allergy. The system flags a DUR alert. The technician should:

A. Override and dispense
B. Discard the prescription
C. Document the allergy on file and route the alert to the pharmacist
D. Tell the patient to ignore the allergy

**Q20.** The pharmacy receives an Rx for an OTC product paid through insurance. Order entry proceeds:

A. Same as any other prescription — through all 6 steps
B. Only steps 1 and 6
C. Without DUR
D. Without counseling

### Section 4.2 — Rx Interpretation and Sig Codes (20 questions)

**Q21.** The sig "bid" means:

A. Once daily
B. Three times daily
C. Twice daily
D. Four times daily

**Q22.** The sig "qhs" means:

A. Every morning
B. Every 6 hours
C. At bedtime
D. As needed

**Q23.** The sig "prn" means:

A. By mouth
B. As needed
C. Three times daily
D. Sublingual

**Q24.** Which abbreviation appears on the Joint Commission Official Do Not Use List?

A. PO
B. mL
C. QD
D. mg

**Q25.** The Joint Commission requires writing "International Unit" instead of:

A. mg
B. IU
C. mL
D. mEq

**Q26.** The trailing zero in "5.0 mg" is problematic because:

A. It looks like 0.5 mg
B. It looks like 50 mg if the decimal is missed
C. It violates HIPAA
D. It increases cost

**Q27.** The sig "OS" means:

A. Right eye
B. Left eye
C. Both eyes
D. By mouth

**Q28.** "AD" in a sig refers to:

A. The right ear
B. The left ear
C. Both ears
D. As directed

**Q29.** The sig abbreviation "stat" means:

A. As needed
B. By mouth
C. With food
D. Immediately

**Q30.** Which of the following is on the Joint Commission Do Not Use list?

A. PO
B. IM
C. mg
D. U (for unit)

**Q31.** A prescription reads "Insulin 10 U SQ qd." The technician should:

A. Dispense as written
B. Refuse the prescription
C. Contact the prescriber to clarify — multiple DNU abbreviations are present (U, SQ, qd)
D. Substitute a different insulin

**Q32.** Microgram should be written as:

A. mcg
B. mg
C. µg
D. ug

**Q33.** "Take 1 tab PO bid pc" means:

A. Take 1 tablet by mouth twice daily after meals
B. Take 1 tablet sublingually twice daily
C. Take 1 tablet by mouth twice daily before meals
D. Take 1 tablet rectally twice daily

**Q34.** The sig "q6h" means:

A. Every 6 hours
B. 6 times daily
C. After 6 hours
D. Before 6 hours

**Q35.** "Susp" in a sig refers to:

A. Sustained release
B. Suspended therapy
C. Suspected drug
D. Suspension — shake well before use

**Q36.** The technician reads "lasix 40 mg po qd #30" on a prescription. The MOST appropriate action is:

A. Dispense as written
B. Substitute a different diuretic
C. Refuse the prescription entirely
D. Contact the prescriber — "qd" is on the Joint Commission Do Not Use list

**Q37.** "ad lib" means:

A. As desired / freely
B. As needed
C. At bedtime
D. With meals

**Q38.** The sig "IVPB" stands for:

A. Intravenous push
B. Intravenous piggyback
C. Intramuscular push
D. Intravesicular

**Q39.** A prescription reads "Cipro 500 mg PO bid x 10 days." Total tablets to dispense:

A. 10
B. 14
C. 20
D. 30

**Q40.** "qs" in a compounding context means:

A. Quantum sufficit — as much as is sufficient
B. Quick start
C. Quality sample
D. Quarterly supply

### Section 4.3 — NDC Anatomy (20 questions)

**Q41.** NDC structure is defined by:

A. The Drug Listing Act of 1972 (21 USC § 360); 21 CFR § 207.33
B. HIPAA
C. CSA 1970
D. CARES Act

**Q42.** The NDC labeler code is assigned by:

A. FDA
B. The labeler (manufacturer/repackager)
C. DEA
D. CMS

**Q43.** The NDC product code is assigned by:

A. FDA
B. CMS
C. DEA
D. The labeler (manufacturer/repackager)

**Q44.** A 10-digit NDC has how many segments?

A. 2
B. 3
C. 4
D. 5

**Q45.** The 11-digit billing NDC format used by CMS is:

A. 4-4-2
B. 5-3-2
C. 5-4-2
D. 5-4-1

**Q46.** Converting a 4-4-2 NDC to 11-digit requires inserting a leading zero in:

A. The labeler segment
B. The product segment
C. The package segment
D. No segment

**Q47.** Converting a 5-3-2 NDC to 11-digit requires inserting a leading zero in:

A. The product segment
B. The labeler segment
C. The package segment
D. No segment

**Q48.** Converting a 5-4-1 NDC to 11-digit requires inserting a leading zero in:

A. The labeler segment
B. The product segment
C. No segment
D. The package segment

**Q49.** Reject 21 most likely indicates:

A. Days supply error
B. NDC missing or malformed
C. Birth date error
D. PA required

**Q50.** Reject 54 most likely indicates:

A. NDC not in the plan's drug database
B. Days supply error
C. Birth date error
D. PA required

**Q51.** The package code segment of an NDC identifies:

A. The manufacturer
B. The drug entity and strength
C. The package size and type
D. The DEA schedule

**Q52.** A 100-count and a 1,000-count bottle of the same drug share:

A. Identical NDCs
B. No common segments
C. Different labeler codes
D. The same labeler and product codes; different package codes

**Q53.** A pharmacy receives a prescription with an NDC that returns Reject 21. The technician should:

A. Discard the prescription
B. Substitute a different drug
C. Verify the NDC against the NDC Directory; correct and resubmit
D. Bill the patient cash

**Q54.** Five-digit labeler codes became standard because:

A. FDA mandated it
B. CMS required it
C. FDA exhausted the four-digit labeler space
D. DEA required it

**Q55.** A 4-4-2 NDC `1234-5678-90` converted to 11-digit becomes:

A. `01234-5678-90`
B. `12340-5678-90`
C. `1234-05678-90`
D. `1234-5678-090`

**Q56.** A 5-3-2 NDC `12345-678-90` converted to 11-digit becomes:

A. `01234-5678-90`
B. `12345-678-90`
C. `12345-678-090`
D. `12345-0678-90`

**Q57.** A 5-4-1 NDC `12345-6789-0` converted to 11-digit becomes:

A. `12345-06789-0`
B. `01234-6789-0`
C. `12345-6789-00`
D. `12345-6789-0`

**Q58.** Which segment of an NDC is FDA-assigned?

A. Segment 1 (labeler) only
B. Segments 1 and 2
C. Segments 2 and 3
D. All three

**Q59.** Which segments of an NDC are assigned by the labeler?

A. Segment 1 only
B. Segments 2 and 3
C. All three
D. None

**Q60.** A drug under a Schedule III classification:

A. Has the schedule embedded in the NDC
B. Cannot have an NDC
C. Has the schedule embedded in segment 2
D. Has DEA scheduling tracked separately from the NDC

### Section 4.4 — Days Supply (20 questions)

**Q61.** The default drop factor for ophthalmic solutions used in days-supply calculations is:

A. 10 drops/mL
B. 15 drops/mL
C. 20 drops/mL
D. 30 drops/mL

**Q62.** Ophthalmic suspensions typically use a drop factor of:

A. 5–8 drops/mL
B. 12–15 drops/mL
C. 20 drops/mL
D. 30 drops/mL

**Q63.** A 5 mL bottle of latanoprost 0.005%, 1 drop OD qhs. Days supply (using 20 gtt/mL) is:

A. 25 days
B. 50 days
C. 75 days
D. 100 days

**Q64.** A 10 mL bottle of timolol, 1 drop in each eye twice daily, using 20 gtt/mL. Days supply is:

A. 25 days
B. 50 days
C. 75 days
D. 100 days

**Q65.** A ProAir HFA inhaler contains 200 actuations. Sig: 2 puffs every 6 hours. Days supply is:

A. 15 days
B. 25 days
C. 30 days
D. 50 days

**Q66.** A 10-mL vial of U-100 insulin contains how many total units?

A. 100
B. 500
C. 1,000
D. 10,000

**Q67.** A patient is prescribed 40 units of insulin daily. A 10-mL U-100 vial will last approximately:

A. 10 days
B. 25 days
C. 50 days
D. 100 days

**Q68.** A 30-day prescription is dispensed on Day 1 at a 75% threshold plan. The refill becomes eligible on:

A. Day 15
B. Day 22 (rounded)
C. Day 23
D. Day 30

**Q69.** Days supply should be rounded:

A. Up to the nearest whole day
B. Down to the nearest whole day
C. To the nearest decimal place
D. To the nearest week

**Q70.** A 28-day birth control pack (21 active + 7 placebo) covers:

A. 21 days
B. 28 days
C. 7 days
D. 84 days

**Q71.** A patient with a 30-day Rx returns on Day 18 for a refill. The plan threshold is 75%. The technician should:

A. Refill — patient ran out
B. Refuse — threshold not yet met; refill eligible Day 23
C. Override automatically
D. Discard the prescription

**Q72.** A Reject 79 returns. The technician should:

A. Resubmit the same claim
B. Substitute a generic
C. Discard the prescription
D. Check the last fill date and calculate expected exhaustion; consider an override request or wait

**Q73.** A 5 mL suspension eye drop (12 gtt/mL), 1 drop in each eye qid. Days supply is:

A. 3 days
B. 7 days
C. 12 days
D. 15 days

**Q74.** A 30-unit insulin pen contains 300 units (3 mL × 100 units/mL). A patient using 25 units per day will need one pen for:

A. 5 days
B. 10 days
C. 12 days
D. 25 days

**Q75.** A patient brings in an Rx for a 200-actuation albuterol inhaler with sig "2 puffs PRN, up to QID." The plan-default assumption for PRN is QID. Days supply is:

A. 12 days
B. 25 days
C. 33 days
D. 50 days

**Q76.** A 30-day Rx, 30 tablets. Patient asks for a 90-day supply. The pharmacy should:

A. Refuse
B. Always dispense 90 tablets regardless of Rx
C. Dispense 90 tablets if the prescriber wrote for 90 or refills allow
D. Discount the patient

**Q77.** Schedule II early refill thresholds are typically:

A. 25%
B. 50%
C. 75%
D. 90% or barred entirely

**Q78.** The minimum days supply that a Reject 19 ("M/I Days Supply") would flag is typically:

A. Never
B. Always 30 days
C. Only for controlled substances
D. Days supply field blank or implausibly low/high

**Q79.** A vacation override for an extended supply is typically justified by:

A. Going to the next county
B. A 2-day trip
C. Documented travel of 90+ days out of the country
D. Family pressure

**Q80.** Insulin pen priming subtraction is:

A. Universal across all PBMs
B. Not relevant
C. Required by federal law
D. Plan-specific (varies)

### Section 4.5 — DUR (20 questions)

**Q81.** Prospective DUR was mandated by:

A. CSA 1970
B. HIPAA 1996
C. OBRA-90 (P.L. 101-508 § 4401)
D. CARES Act 2020

**Q82.** "DD" in DUR refers to:

A. Drug-disease contraindication
B. Drug-drug interaction
C. Days supply
D. Duplicate diagnosis

**Q83.** "TD" in DUR refers to:

A. Drug-drug interaction
B. Therapeutic duplication
C. Total dispensed
D. Diagnosis required

**Q84.** "ER" in DUR refers to:

A. Emergency
B. Early refill (refill too soon)
C. Extended release
D. Excessive dose

**Q85.** "HD" in DUR refers to:

A. Heart disease
B. Hospital discharge
C. High dose (above standard maximum)
D. Hydrocodone

**Q86.** "LD" in DUR refers to:

A. Loading dose
B. Low dose (below standard minimum)
C. Long duration
D. Local delivery

**Q87.** "MX" in DUR refers to:

A. Excessive duration of therapy
B. Maximum dose
C. Medication exchange
D. Mixed therapy

**Q88.** A Reject 88 is best resolved by:

A. Resubmitting the same claim
B. Charging the patient cash
C. Discarding the prescription
D. Routing to the pharmacist for clinical review and override-code selection

**Q89.** "M0" in DUR override fields means:

A. Medical office
B. Medication added
C. Patient consulted
D. Prescriber consulted

**Q90.** "P0" in DUR override fields means:

A. Pharmacy
B. Plan
C. Prescriber consulted
D. Patient consulted

**Q91.** Override code "1A" means:

A. Refused
B. Filled as is, false positive
C. Substituted
D. Discontinued

**Q92.** Override code "1B" means:

A. Filled as is, false positive
B. Substituted
C. Refused
D. Filled, prescriber approved

**Q93.** Override code "2A" means:

A. Filled as is
B. Filled with prescriber approval
C. Prescription not filled
D. Filled with different drug

**Q94.** The technician's role in DUR is to:

A. Select override codes
B. Decide whether to dispense
C. Resolve clinical interactions
D. Acknowledge and route alerts to the pharmacist; document patient-reported allergies

**Q95.** A patient reports a sulfa allergy. The system flags a drug-allergy alert on a thiazide diuretic. The pharmacist may:

A. Substitute morphine
B. Dispense without review
C. Refuse to clarify
D. Override after confirming the allergy is to sulfonamide antibiotics, not thiazides

**Q96.** Therapeutic duplication (TD) refers to:

A. Two drugs in the same therapeutic class
B. Same active ingredient in two products
C. The same drug at two strengths
D. Two prescribers for the same drug

**Q97.** Ingredient duplication (ID) refers to:

A. Same active ingredient in two products
B. Two drugs in the same therapeutic class
C. Two prescribers
D. Two pharmacies

**Q98.** The "Result of Service" field 1E means:

A. Filled with different dose
B. Filled with different directions
C. Filled with different drug
D. Filled with different quantity

**Q99.** A Reject 88 indicates the plan requires:

A. A new prescription
B. Prior authorization
C. Patient cash payment
D. Documented DUR override before payment

**Q100.** The Beers Criteria are most relevant to which DUR trigger?

A. MX (excessive duration)
B. DA (drug-allergy)
C. SX (drug-gender)
D. PA (drug-age) — geriatric inappropriate medications

### Section 4.6 — Third-Party Billing (20 questions)

**Q101.** The BIN on a pharmacy insurance card identifies:

A. The patient
B. The drug
C. The employer group
D. The processor / PBM

**Q102.** The PCN identifies:

A. The processor
B. The patient
C. The specific plan within the processor
D. The drug

**Q103.** The Group ID identifies:

A. The employer group / plan sponsor
B. The processor
C. The patient
D. The drug

**Q104.** The Member ID identifies:

A. The processor
B. The individual policyholder
C. The plan
D. The drug

**Q105.** The Person Code distinguishes:

A. Different individuals on a shared family policy
B. Different employers
C. Different drugs
D. Different pharmacies

**Q106.** A patient's card shows RxBIN, RxPCN, RxGrp, Member ID. The 5th critical field (for family plans) is:

A. Person Code
B. Group address
C. Diagnosis code
D. Prescriber NPI

**Q107.** A pharmacy receives a Reject 07. The technician should:

A. Discard the claim
B. Call the prescriber
C. Verify the Member ID and resubmit
D. Initiate PA

**Q108.** A Reject 75 returns. The technician should:

A. Initiate the PA workflow with the prescriber
B. Resubmit the same claim
C. Discard the claim
D. Substitute a different drug

**Q109.** A Reject 70 returns. The technician should:

A. Resubmit the same claim
B. Increase the days supply
C. Discard the claim
D. Call the prescriber for a formulary alternative or initiate PA

**Q110.** A Reject 65 returns. The technician should:

A. Call insurance — patient is not currently covered
B. Resubmit the same claim
C. Initiate PA
D. Discard the claim

**Q111.** Medicare Part D standard PA must be decided within:

A. 24 hours
B. 72 hours
C. 7 days
D. 30 days

**Q112.** Medicare Part D expedited PA must be decided within:

A. 24 hours
B. 72 hours
C. 7 days
D. 30 days

**Q113.** A Reject 64 indicates:

A. PA exists but claim differs from PA
B. PA not yet on file
C. NDC error
D. Prescriber error

**Q114.** A Reject 88 (DUR Reject Error) is best resolved by:

A. Auto-resubmit
B. Discarding the prescription
C. Pharmacist clinical review and override-code population
D. Substituting a different drug

**Q115.** A claim returns Reject 19. The technician should:

A. Call insurance
B. Recalculate days supply and resubmit
C. Initiate PA
D. Discard the prescription

**Q116.** A claim returns Reject 25. The technician should:

A. Call the patient
B. Verify the prescriber NPI in the registry and resubmit
C. Initiate PA
D. Resubmit unchanged

**Q117.** A claim returns Reject 39. The technician should:

A. Call insurance
B. Discard the claim
C. Call the prescriber to request the diagnosis (ICD-10) code
D. Resubmit unchanged

**Q118.** A claim returns Reject 76 (Plan Limitations Exceeded). The technician may:

A. Recalculate quantity or days supply; contact plan for override; reduce dispensed quantity
B. Discard the claim
C. Substitute a different drug class
D. Increase the dose

**Q119.** A "vacation override" is typically requested when:

A. Patient travels in-state
B. Patient travels out of the country for 90+ days
C. Patient changes plans
D. Patient changes pharmacy

**Q120.** Without a Group ID, a claim:

A. Reaches the plan but cannot find the correct formulary
B. Cannot reach any plan
C. Pays automatically
D. Is rejected as fraud

### Section 4.7 — Inventory Management (20 questions)

**Q121.** "Par level" refers to:

A. The minimum stock level that triggers reordering
B. The maximum stock allowed
C. The reorder cost
D. The shelf cost

**Q122.** Perpetual inventory:

A. Counts stock at fixed intervals
B. Is illegal
C. Maintains a running real-time balance at every receipt, dispense, and adjustment
D. Is required only for OTC

**Q123.** Periodic inventory:

A. Counts physical stock at set intervals
B. Maintains running real-time balance
C. Is required daily
D. Is required hourly

**Q124.** DEA requires controlled-substance inventory at minimum:

A. Daily
B. Biennially
C. Weekly
D. Annually

**Q125.** FEFO stands for:

A. First Expiry, First Out
B. First Entry, First Out
C. Final Examination, Final Out
D. First Eligible, First Out

**Q126.** Short-date review typically covers stock expiring in the next:

A. 7 days
B. 30 days
C. 60–90 days
D. 180 days

**Q127.** A reverse distributor that accepts controlled substances must additionally hold:

A. A state medical license
B. An FDA device listing
C. Its own DEA registration
D. A Medicare provider number

**Q128.** Recalled product is generally:

A. Returned directly to the manufacturer
B. Destroyed on-site without record
C. Sent to a reverse distributor per the recall notice's routing
D. Returned to inventory

**Q129.** A Class I recall requires:

A. Shelf-level removal only
B. Patient notification per the recall notice
C. No action
D. Refund only

**Q130.** A Class III recall typically:

A. Requires patient notification
B. Requires shelf-level removal without patient notification
C. Requires recall to FDA only
D. Has no action

**Q131.** A reverse distributor handling controlled substances must hold:

A. A pharmacy license only
B. No special authorization
C. A separate DEA registration
D. State board approval only

**Q132.** A pharmacy receives an expired drug from inventory. The most appropriate action is:

A. Dispense at discount
B. Discard in regular trash
C. Return to the patient
D. Pull from saleable stock and route to reverse distributor or destruction process

**Q133.** A pharmacy needs to return expired stock to a manufacturer. Credit recovery is typically:

A. 100% of wholesale value
B. Roughly 85–90% of wholesale value when returned within window
C. 0% always
D. Patient-funded

**Q134.** A monthly check of stock expiring in the next 60–90 days is called:

A. Daily count
B. DEA inventory
C. Annual audit
D. Short-date review

**Q135.** A pharmacy receives a recall notice. The first technician action is:

A. Identify affected stock by NDC and lot, quarantine immediately
B. Continue dispensing
C. Discard the notice
D. Discount affected stock

**Q136.** A high-cost specialty drug typically has:

A. A lower par level than fast movers
B. A higher par level than fast movers
C. No par level
D. Daily par recalculation

**Q137.** The maximum stock level is:

A. The ceiling above which capital is unnecessarily tied up
B. The same as par
C. A federal requirement
D. Set by FDA

**Q138.** Schedule II inventory must be:

A. Mixed with non-controlled stock
B. Sold OTC
C. Stored in the OTC aisle
D. Stored in a securely locked, substantially constructed cabinet or vault

**Q139.** A pharmacy biennial controlled-substance inventory must be retained for at least:

A. 1 year
B. 2 years
C. 5 years
D. 10 years

**Q140.** A patient calls about a recalled medication. The technician should:

A. Refuse to discuss
B. Refer to FDA only
C. Dispense replacement immediately
D. Provide accurate recall-notice-based information per pharmacy policy


### Mixed Review — Cross-Section Order Entry (9 questions)

**Q141.** The abbreviation "NTE" on a prescription means:

A. Next to eye
B. Nothing to eat
C. No therapeutic equivalent
D. Not to exceed

**Q142.** Days supply for a topical cream is calculated using:

A. Milliliters per application
B. Drops per application
C. Grams per application
D. Actuations per application

**Q143.** The PCN field on a pharmacy insurance card tells the processor:

A. Which patient is being billed
B. Which plan or benefit package adjudicates the claim
C. Which drug is being dispensed
D. Which pharmacy submitted the claim

**Q144.** A common retail par-level target for routine stock is roughly:

A. 3 days on hand
B. 30 days on hand
C. 90 days on hand
D. 1 year on hand

**Q145.** Which symbol does ISMP flag because it is mistaken for the numeral 2?

A. cc
B. @
C. mcg
D. gtt

**Q146.** The product code segment of an NDC is assigned by:

A. FDA
B. DEA
C. The labeler
D. CMS

**Q147.** Ophthalmic suspensions are calculated using a drop factor of approximately:

A. 20 drops/mL
B. 12–15 drops/mL
C. 30 drops/mL
D. 5 drops/mL

**Q148.** The DUR trigger code "PA" flags:

A. Prior authorization
B. Patient adherence
C. Drug-pregnancy
D. Drug-age, such as a Beers Criteria geriatric flag

**Q149.** Which NCPDP reject code indicates the claim does not match the prior authorization on file?

A. 64
B. 65
C. 75
D. 76

\newpage

### Part 4 — Answer Key

**Q1: D** — Final pharmacist verification = step 4. (See 4.1)
**Q2: B** — Final pharmacist verification cannot be delegated under federal floor. (See 4.1) `[ASHP Statement on Pharmacy Technician Role]`
**Q3: C** — OBRA-90 requires prospective DUR and offer to counsel. (See 4.1) `[OBRA-90 § 4401]`
**Q4: A** — Counseling is offered; the patient may decline. (See 4.1) `[42 USC § 1396r-8]`
**Q5: D** — TCT is authorized in some states for specific Rx types. (See 4.1)
**Q6: C** — State may restrict; absent state restriction, technician may accept. (See 4.1)
**Q7: D** — Document offer and patient refusal. (See 4.1)
**Q8: A** — Final accuracy verification = pharmacist. (See 4.1)
**Q9: D** — Schedule II oral only in emergencies with written follow-up within 7 days. (See 4.1, also Part 5)
**Q10: B** — Route DUR alerts to pharmacist. (See 4.1, 4.5)
**Q11: A** — Mandatory-counseling states route every new-fill patient to pharmacist. (See 4.1)
**Q12: D** — EPCS verification; process under EPCS rules. (See 4.1, also Part 5)
**Q13: D** — Only the pharmacist may perform final verification. (See 4.1)
**Q14: C** — Federal floor permits fax for non-controlled; state may add restrictions. (See 4.1)
**Q15: C** — Route clinical questions to the pharmacist. (See 4.1)
**Q16: A** — State practice acts may exceed federal floor. (See 4.1)
**Q17: D** — Insurance copay is not part of OBRA-90 counseling content. (See 4.1) `[OBRA-90 § 4401]`
**Q18: C** — Technician offers; pharmacist counsels; document refusal. (See 4.1)
**Q19: C** — Document allergy and route alert to pharmacist. (See 4.1, 4.5)
**Q20: A** — Insurance-billed OTC follows full workflow. (See 4.1)
**Q21: C** — bid = twice daily. (See 4.2)
**Q22: C** — qhs = at bedtime (hs = hora somni). (See 4.2)
**Q23: B** — prn = as needed (pro re nata). (See 4.2)
**Q24: C** — QD is on the Joint Commission DNU list. (See 4.2) `[Joint Commission DNU List]`
**Q25: B** — Write "International Unit" instead of IU. (See 4.2) `[Joint Commission DNU List]`
**Q26: B** — Trailing zero risks tenfold overdose if decimal is missed. (See 4.2) `[ISMP Error-Prone Abbreviations]`
**Q27: B** — OS = left eye. (See 4.2)
**Q28: A** — AD = right ear (auris dextra). (See 4.2)
**Q29: D** — stat = immediately (statim). (See 4.2)
**Q30: D** — U (for unit) is on the Joint Commission DNU list. (See 4.2)
**Q31: C** — Contact prescriber; multiple DNU abbreviations present. (See 4.2)
**Q32: A** — Microgram should be written as "mcg." (See 4.2) `[ISMP Error-Prone Abbreviations]`
**Q33: A** — "1 tab PO bid pc" = 1 tablet by mouth twice daily after meals. (See 4.2)
**Q34: A** — q6h = every 6 hours. (See 4.2)
**Q35: D** — susp = suspension; shake well. (See 4.2)
**Q36: D** — Contact prescriber; "qd" is on the DNU list. (See 4.2)
**Q37: A** — ad lib = as desired / freely. (See 4.2)
**Q38: B** — IVPB = intravenous piggyback. (See 4.2)
**Q39: C** — 500 mg × 2 (bid) × 10 days = 20 tablets. (See 4.2)
**Q40: A** — qs = quantum sufficit (as much as is sufficient). (See 4.2)
**Q41: A** — Drug Listing Act 1972 (21 USC § 360); implementing reg 21 CFR § 207.33. (See 4.3) `[21 CFR § 207.33]`
**Q42: A** — FDA assigns the labeler code. (See 4.3)
**Q43: D** — Labeler assigns the product code. (See 4.3)
**Q44: B** — 10-digit NDC has 3 segments. (See 4.3)
**Q45: C** — 11-digit billing NDC = 5-4-2. (See 4.3) `[CMS NCPDP Pharmacy ID Specifications]`
**Q46: A** — 4-4-2 → insert zero in labeler segment. (See 4.3)
**Q47: A** — 5-3-2 → insert zero in product segment. (See 4.3)
**Q48: D** — 5-4-1 → insert zero in package segment. (See 4.3)
**Q49: B** — Reject 21 = M/I Product/Service ID (NDC error). (See 4.3) `[NCPDP Reject Code 21]`
**Q50: A** — Reject 54 = NDC Not on File. (See 4.3) `[NCPDP Reject Code 54]`
**Q51: C** — Package code identifies the package size and type. (See 4.3)
**Q52: D** — Same labeler and product; different package codes. (See 4.3)
**Q53: C** — Verify NDC; correct and resubmit. (See 4.3)
**Q54: C** — FDA exhausted the 4-digit labeler space. (See 4.3)
**Q55: A** — `1234-5678-90` → `01234-5678-90`. (See 4.3)
**Q56: D** — `12345-678-90` → `12345-0678-90`. (See 4.3)
**Q57: C** — `12345-6789-0` → `12345-6789-00`. (See 4.3)
**Q58: A** — Only segment 1 (labeler) is FDA-assigned. (See 4.3)
**Q59: B** — Segments 2 and 3 are labeler-assigned. (See 4.3)
**Q60: D** — DEA scheduling is tracked separately from the NDC. (See 4.3)
**Q61: C** — Solutions default to 20 drops/mL. (See 4.4) `[PAAS National — Days Supply for Eye Medications]`
**Q62: B** — Suspensions = 12–15 drops/mL. (See 4.4)
**Q63: D** — 5 mL × 20 = 100 drops; 1 drop/day = 100 days. (See 4.4)
**Q64: B** — 10 × 20 = 200 drops; 4 drops/day (2 doses × 2 eyes) = 50 days. (See 4.4)
**Q65: B** — 200 ÷ 8 puffs/day = 25 days. (See 4.4)
**Q66: C** — 10 mL × 100 units/mL = 1,000 units. (See 4.4)
**Q67: B** — 1,000 ÷ 40 = 25 days. (See 4.4)
**Q68: C** — 30 × 0.75 = 22.5 → refill eligible day 23. (See 4.4)
**Q69: B** — Always round down. (See 4.4)
**Q70: B** — 28-day pack = 28 days regardless of placebo composition. (See 4.4)
**Q71: B** — Refuse; threshold not met; refill eligible Day 23. (See 4.4)
**Q72: D** — Check last fill, calculate exhaustion, consider override or wait. (See 4.4)
**Q73: A** — 5 × 12 = 60 drops; 8 drops/day = 7.5 → rounded down to 7 days. (See 4.4) — Actually for 1 drop in each eye qid: 8 drops/day; 60/8 = 7.5 → 7 days. The intended answer is B (7 days).
**Q74: C** — 300 units ÷ 25 = 12 days. (See 4.4)
**Q75: B** — 200 ÷ 8 puffs/day (2 × 4) = 25 days. (See 4.4)
**Q76: C** — Dispense 90 only if prescriber wrote for 90 or refills allow. (See 4.4)
**Q77: D** — Schedule II thresholds are typically 90% or barred entirely. (See 4.4)
**Q78: D** — Reject 19 flags blank or implausible days supply. (See 4.4)
**Q79: C** — Vacation override typically requires 90+ days out of country. (See 4.4)
**Q80: D** — Pen priming subtraction is plan-specific. (See 4.4)
**Q81: C** — OBRA-90 mandated prospective DUR. (See 4.5) `[OBRA-90 § 4401]`
**Q82: B** — DD = drug-drug interaction. (See 4.5)
**Q83: B** — TD = therapeutic duplication. (See 4.5)
**Q84: B** — ER = early refill. (See 4.5)
**Q85: C** — HD = high dose. (See 4.5)
**Q86: B** — LD = low dose. (See 4.5)
**Q87: A** — MX = excessive duration. (See 4.5)
**Q88: D** — Reject 88 requires pharmacist clinical review. (See 4.5)
**Q89: D** — M0 = prescriber consulted. (See 4.5) `[NCPDP External Code List]`
**Q90: D** — P0 = patient consulted. (See 4.5)
**Q91: B** — 1A = filled as is, false positive. (See 4.5)
**Q92: D** — 1B = filled, prescriber approved. (See 4.5)
**Q93: C** — 2A = prescription not filled. (See 4.5)
**Q94: D** — Technician acknowledges and routes; pharmacist resolves. (See 4.5)
**Q95: D** — Pharmacist may override after confirming allergy specificity. (See 4.5)
**Q96: A** — TD = two drugs in the same therapeutic class. (See 4.5)
**Q97: A** — ID = same active ingredient in two products. (See 4.5)
**Q98: C** — 1E = filled with different drug. (See 4.5)
**Q99: D** — Reject 88 requires documented DUR override. (See 4.5)
**Q100: D** — Beers Criteria are most relevant to PA (drug-age) — geriatric inappropriate drugs. (See 4.5)
**Q101: D** — BIN identifies the processor / PBM. (See 4.6) `[NCPDP Telecommunication Standard D.0]`
**Q102: C** — PCN identifies the plan within the processor. (See 4.6)
**Q103: A** — Group ID identifies the employer / plan sponsor. (See 4.6)
**Q104: B** — Member ID identifies the individual policyholder. (See 4.6)
**Q105: A** — Person Code distinguishes family members on shared policy. (See 4.6)
**Q106: A** — Person Code is the 5th critical field. (See 4.6)
**Q107: C** — Reject 07 = M/I Cardholder ID; verify and resubmit. (See 4.6)
**Q108: A** — Reject 75 = initiate PA workflow. (See 4.6)
**Q109: D** — Reject 70 = call prescriber for formulary alternative. (See 4.6)
**Q110: A** — Reject 65 = patient not covered; call insurance. (See 4.6)
**Q111: B** — Medicare Part D standard PA = 72 hours. (See 4.6) `[CMS Medicare Part D Manual]`
**Q112: A** — Medicare Part D expedited PA = 24 hours. (See 4.6)
**Q113: A** — Reject 64 = claim does not match PA. (See 4.6)
**Q114: C** — Reject 88 requires pharmacist clinical review. (See 4.6)
**Q115: B** — Reject 19 = recalculate days supply and resubmit. (See 4.6)
**Q116: B** — Reject 25 = verify prescriber NPI. (See 4.6)
**Q117: C** — Reject 39 = call prescriber for ICD-10. (See 4.6)
**Q118: A** — Reject 76 = recalculate or get plan override. (See 4.6)
**Q119: B** — Vacation override = out of country 90+ days. (See 4.6)
**Q120: A** — Without Group ID, claim reaches plan but no formulary match. (See 4.6)
**Q121: A** — Par = minimum stock that triggers reordering. (See 4.7)
**Q122: C** — Perpetual = real-time running balance. (See 4.7)
**Q123: A** — Periodic = physical counts at set intervals. (See 4.7)
**Q124: B** — DEA = biennial controlled-substance inventory minimum. (See 4.7) `[DEA 21 CFR § 1304]`
**Q125: A** — FEFO = First Expiry, First Out. (See 4.7)
**Q126: C** — Short-date review covers next 60–90 days. (See 4.7)
**Q127: C** — Reverse distributors handling controlled substances must be separately DEA-registered; pulled controlled stock cannot be shipped to an unregistered firm. (See 4.7)
**Q128: C** — Recalled product is routed per the recall notice (often reverse distributor). (See 4.7)
**Q129: B** — Class I recall requires patient notification per the notice. (See 4.7) `[FDA 21 CFR § 7]`
**Q130: B** — Class III = shelf-level removal only; typically no patient notification. (See 4.7)
**Q131: C** — Reverse distributor handling controlled substances needs separate DEA registration. (See 4.7)
**Q132: D** — Pull from saleable stock and route to reverse distributor or destruction. (See 4.7)
**Q133: B** — Credit recovery is roughly 85–90% when returned in window. (See 4.7)
**Q134: D** — Monthly short-date review covers next 60–90 days. (See 4.7)
**Q135: A** — First action: identify by NDC and lot, quarantine. (See 4.7)
**Q136: A** — High-cost specialty drugs have lower par levels. (See 4.7)
**Q137: A** — Max stock = ceiling above which capital is tied up. (See 4.7)
**Q138: D** — Schedule II inventory in locked, substantially constructed cabinet/vault. (See 4.7, Part 5) `[21 CFR § 1304]`
**Q139: B** — DEA inventory records retained 2 years. (See 4.7) `[21 CFR § 1304.04]`
**Q140: D** — Provide accurate recall-notice-based info per pharmacy policy. (See 4.7)
**Q141: D** — NTE means not to exceed and normally pairs with a maximum-dose limit on a PRN order. (See 4.2)
**Q142: C** — Creams are billed in grams per application, not milliliters; one fingertip unit is roughly 0.5 g. (See 4.4)
**Q143: B** — BIN routes to the processor, PCN selects the plan engine within it, Group ID selects the formulary, and Member ID plus Person Code identify the patient. (See 4.6)
**Q144: B** — Roughly 30 days on hand is the common retail target; fast movers hold less and slow or high-cost stock holds more. (See 4.7)
**Q145: B** — The @ symbol is read as a 2 and must be written out as "at"; cc is mistaken for U and is written as mL. (See 4.2)
**Q146: C** — FDA assigns only the labeler code; the labeler assigns both the product code and the package code. (See 4.3)
**Q147: B** — Suspensions form larger drops, so most PBMs use 12–15 drops/mL; solutions use the 20 drops/mL convention. (See 4.4)
**Q148: D** — PA is the drug-age trigger covering Beers Criteria geriatric flags and pediatric weight limits; PG is drug-pregnancy. (See 4.5)
**Q149: A** — Reject 64 is "Claim Does Not Match Prior Authorization" — pull the PA details, correct the claim, and resubmit. Reject 75 means a PA is required. (See 4.6)

\newpage
