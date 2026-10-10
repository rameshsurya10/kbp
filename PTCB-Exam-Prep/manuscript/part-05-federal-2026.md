# Part 5 · Federal Requirements (18.75% of the exam)

<!-- drafting-notes
Part 5 target: 55 pages. The differentiator chapter.

Sections:
- 5.1 Controlled Substances Act (CSA) — 10 pp
- 5.2 DEA procedures (Form 222, e-CS, partial fills, theft/loss) — 8 pp
- 5.3 DSCSA — Drug Supply Chain Security Act (NEW for 2026) — 12 pp
- 5.4 FDA medication recalls (EXPANDED for 2026) — 8 pp
- 5.5 HIPAA — 8 pp
- 5.6 OBRA '90, FDCA, REMS — 9 pp

End-of-Part: 120 Qs (20 per sub-chapter: 10 quick-recall + 8 application + 1 card-pull retrieval + 1 common-trap callout in body).

Federal law content requires [VERIFY] flags on every specific date, penalty, fine, and drug-scheduling assertion. The DEA reschedules drugs periodically; verify against current ptcb.org/wp-content/uploads/2025/07/PTCE-Content-Outline.pdf at time of typeset.
-->

The Federal Requirements domain grew more than any other under the January 2026 outline — from 12.5% of the exam to 18.75%. On a 90-question test, that is roughly 17 questions, up from 11.

Two changes drive the increase. The Drug Supply Chain Security Act (DSCSA) entered testable scope after its November 2023 full-enforcement milestone gave the entire industry two years of operational experience with serialization. Medication recalls expanded from a brief topic into a fuller treatment that covers Class I/II/III, MedWatch reporting, and pharmacy-level handling.

This chapter walks both — along with the federal foundations every PTCE candidate has had to know for years: the Controlled Substances Act, HIPAA, OBRA '90, and the structure of federal pharmacy oversight under the FDCA. If you used a study guide aligned to the pre-2026 outline, the material on DSCSA and the expanded recalls treatment is almost certainly absent or thin. That gap is the single most-targeted question cluster on the new outline.

## 5.1 The Controlled Substances Act

The Controlled Substances Act (CSA) was enacted October 27, 1970 as Title II of the Comprehensive Drug Abuse Prevention and Control Act (Pub. L. 91-513). Codified at 21 U.S.C. §§ 801–971 with implementing regulations at 21 CFR Parts 1300–1321, it establishes federal authority over the manufacture, distribution, and dispensing of substances with abuse potential and creates the five-schedule framework the DEA still uses today.

Every pharmacy technician who handles controlled substances operates under the CSA. State pharmacy practice acts often add stricter rules on top of the federal floor, but they cannot loosen federal rules. When the two conflict, follow whichever is stricter.

### The five schedules

| Schedule | Definition (DEA) | Examples |
|---|---|---|
| **I** | High abuse potential; no currently accepted medical use; lack of accepted safety even under medical supervision | Heroin, LSD, MDMA, botanical/recreational marijuana (FDA-approved marijuana drug products and state-licensed medical marijuana moved to Schedule III by DOJ/DEA Final Order on April 28, 2026; botanical and recreational marijuana remains in Schedule I pending administrative hearing) |
| **II** | High abuse potential; currently accepted medical use; abuse may lead to severe psychological or physical dependence | Oxycodone, hydrocodone, fentanyl, methadone, morphine, methylphenidate, amphetamine, secobarbital |
| **III** | Less abuse potential than II; currently accepted medical use; abuse may lead to moderate to low physical dependence or high psychological dependence | Buprenorphine, codeine combinations (e.g., Tylenol with codeine), ketamine, anabolic steroids |
| **IV** | Less abuse potential than III | Alprazolam, lorazepam, diazepam, clonazepam, zolpidem, tramadol, modafinil |
| **V** | Lowest abuse potential of all schedules | Pregabalin, certain low-strength codeine cough preparations, diphenoxylate-atropine (Lomotil) |

Two patterns are testable:
- **Schedule I substances have no FDA-approved medical use** at the federal level. Marijuana's federal status changed substantially in April 2026: DOJ/DEA issued a Final Order placing FDA-approved marijuana drug products and state-licensed medical marijuana in Schedule III, while botanical and recreational marijuana remained in Schedule I pending an administrative hearing that began June 29, 2026. Expect testable updates on PTCE forms administered after Q3 2026.
- **Schedule II substances have the strictest dispensing rules of any commercially dispensed drug.** Every other dispensing rule in this section follows from that.

### Schedule II dispensing rules

| Rule | Detail |
|---|---|
| **No refills** | A Schedule II prescription cannot have any refills written or dispensed. A new prescription is required each time. |
| **Written or e-prescribed only** | Phone-in Schedule II is permitted only in genuine emergency (and even then, follow-up written prescription must arrive within 7 days). E-prescribing of Schedule II is permitted under the 21st Century Cures Act using EPCS-certified software. |
| **Partial fills** | Permitted under the Comprehensive Addiction and Recovery Act (CARA) of 2016 (Pub. L. 114-198, § 702; codified at 21 U.S.C. § 829(f); implementing regulation 21 CFR § 1306.13). Remainder of a written or e-prescribed Schedule II must be dispensed within 30 days of the prescription date; for emergency oral Schedule II, the remainder must be filled within 72 hours of the emergency dispense. |
| **Transfers** | Paper Schedule II prescriptions cannot be transferred between pharmacies. Under 21 CFR § 1306.27 (DEA Final Rule effective 2023), an unfilled electronic Schedule II prescription may be transferred between EPCS-certified pharmacies **one time only** at the patient's request, with prescriber and DEA-registered transfer protocols followed. |
| **Maximum supply** | No federal maximum-supply limit, but most states cap at 30-day or 90-day supply. Verify state rules. |
| **Date of fill** | Schedule II must be filled within a reasonable time of issuance (often interpreted as within 90 days; some states stricter). |

### Schedule III–V dispensing rules

| Rule | Detail |
|---|---|
| **Refills** | Up to 5 refills permitted within 6 months of original date of issue. After that, a new prescription is required. |
| **Written, phone, fax, or e-prescribed** | All formats acceptable. |
| **Transfers** | Permitted up to the number of refills authorized (some states limit to one transfer; verify state rules). |
| **Schedule V OTC** | Some Schedule V substances (low-strength codeine cough syrups, certain antidiarrheals) may be sold without a prescription in some states — buyer must be 18+, sign a logbook, and is limited to a specific quantity per 48-hour period under federal rule. Many states prohibit this entirely. |

### Prescriber DEA registration

Every prescriber who writes Schedule II–V prescriptions must hold a current DEA registration. The DEA number on a controlled prescription is verified by a checksum the technician can compute mentally.

**Checksum check for a DEA number:**

A DEA number has format: 2 letters + 7 digits, e.g., **AB1234563**.

The first letter is the registrant type (most common: **A** or **B** for hospital/practitioner, **M** for mid-level practitioners). The second letter is the first letter of the prescriber's last name (e.g., "B" for Dr. Brown).

To verify the 7 digits:
1. Add digits in positions 1, 3, 5: e.g., 1+3+5 = 9
2. Add digits in positions 2, 4, 6: e.g., 2+4+6 = 12. Multiply by 2 = 24.
3. Sum the two results: 9 + 24 = 33.
4. The last digit of this sum (3) must match the 7th digit of the DEA number.

For **AB1234563**: 1+3+5 = 9. (2+4+6) × 2 = 24. 9 + 24 = 33. Last digit = 3. Matches the 7th digit (3) — DEA number is valid. ✓

If the math doesn't check, the prescription is fraudulent or transcribed wrong. Either way, do not dispense.

**Common Trap:** *The DEA checksum confirms only that the number is internally consistent. It does NOT confirm that the registration is active or that the prescriber is authorized to prescribe controlled substances. The technician must still check the registration status against DEA's database (or pharmacy software equivalent) before dispensing.*

## 5.2 DEA Form 222 and Controlled Substance Procedures

### DEA Form 222 — ordering Schedule II

Form 222 is used to order Schedule II controlled substances from a wholesaler. Two practical points:

- **Paper Form 222** is being phased out. Most pharmacies now use the **Controlled Substance Ordering System (CSOS)** — DEA's electronic equivalent. CSOS uses a digital certificate to sign orders.
- **Paper Form 222 retention** — if used, retain for **2 years** from the date of the order per 21 CFR § 1304.04(a). Records for Schedules I and II must be maintained separately from other records; records for Schedules III–V may be either separately maintained or kept in a "readily retrievable" form.

### Receiving controlled substances

When a Schedule II shipment arrives:
1. The pharmacist (or designated technician under state law) verifies the receipt against the original order.
2. Date received and quantity received are noted on the Form 222 (or recorded electronically in CSOS).
3. Schedule II inventory must be stored in a securely locked, substantially constructed cabinet or vault.
4. Schedule III–V inventory must be either stored separately or dispersed throughout the pharmacy's stock to minimize theft target value.

### Inventory of controlled substances

Every DEA-registered pharmacy must maintain inventory records:

- **Initial inventory** taken at the date of first registration
- **Biennial inventory** every two years thereafter (some states require annual)
- **Newly scheduled drug inventory** when the DEA reschedules a substance into a controlled schedule
- Inventory records retained for **2 years**

### Theft, loss, and reporting

If controlled substances are lost or stolen, the pharmacy must report via:

- **DEA Form 106** for theft or significant loss
- Filed with the local DEA field office promptly
- Local police report often required as well (state rules vary)

A "significant loss" is judged in context — a few tablets missing from a sealed bottle may be reported in routine records, but a missing bottle, pallet, or evidence of forced entry is always a significant loss requiring DEA-106.

### Partial fills (revisited)

Schedule II partial fills became broadly permitted under CARA 2016. The rules:
- Patient or prescriber may request a partial fill
- Total dispensed cannot exceed the originally prescribed quantity
- Remainder must be filled at the same pharmacy within **30 days** of the original prescription date
- Each partial fill recorded with date, quantity, and pharmacist initials

**Common Trap:** *A common test scenario presents a Schedule II partial fill request and asks how long the patient has to come back for the remainder. The answer is 30 days from the original prescription date — not 30 days from the partial fill date. If 35 days pass between the original prescription and the request for the balance, the balance cannot be dispensed against the original prescription; a new prescription is required.*

### Schedule II emergency oral prescriptions

Emergency oral Schedule II prescriptions are permitted in genuinely urgent situations:
- Pharmacist must reasonably believe the emergency requires immediate dispensing
- Quantity limited to the amount needed during the emergency period
- The prescriber must follow up with a written or e-prescribed prescription **within 7 days**
- The pharmacy must notify DEA if the follow-up prescription does not arrive

## 5.3 DSCSA — Drug Supply Chain Security Act (New in 2026)

The Drug Supply Chain Security Act of 2013 (DSCSA) is Title II of the Drug Quality and Security Act (Pub. L. 113-54, enacted November 27, 2013). It is codified at 21 U.S.C. § 360eee et seq., with operational requirements at FFDCA § 582 (21 U.S.C. § 360eee-1) and the enhanced drug distribution security milestone at § 582(g)(1) — reached November 27, 2023. DSCSA established a 10-year phased framework to secure the US prescription drug supply chain through serialized product identifiers and interoperable electronic traceability. The January 2026 PTCE outline added DSCSA to testable scope.

**Current enforcement-discretion posture (as of 2026):** FDA's October 2024 "Waivers and Exemptions Beyond the Stabilization Period" guidance exempts small dispensers — defined as a parent company with 25 or fewer FTE licensed pharmacists or qualified pharmacy technicians — from § 582(g)(1) compliance through November 27, 2026. Authorized Trading Partner verification, suspect-product quarantine, and FDA Form 3911 reporting remain fully in effect with no enforcement discretion.

This is the single most-tested new topic on the 2026 outline. Expect 4–6 questions across a test form.

### What DSCSA does

DSCSA requires that every prescription drug sold in the US be tracked from manufacturer to dispenser using a unique serialized product identifier. The goal is to detect counterfeit, diverted, or otherwise illegitimate drugs before they reach the patient.

### The Product Identifier

Every saleable unit of prescription drug must carry a **Product Identifier** in both human-readable and machine-readable (2D data matrix barcode) form. The Product Identifier includes:

1. **Standardized Numerical Identifier (SNI)** — a unique serial number per package
2. **Lot number**
3. **Expiration date**
4. **National Drug Code (NDC)**

The SNI distinguishes one package from every other package of the same drug. This is what makes serialization different from earlier lot-level tracking.

### The Three "T3" Pieces of Transaction Information

Every transfer of a prescription drug between trading partners (manufacturer → wholesaler → pharmacy) requires three pieces of information, often called the **T3**:

| T3 Piece | Definition |
|---|---|
| **Transaction Information (TI)** | Product name, strength, dosage form, container size, number of containers, NDC, lot numbers, transaction date, shipment date, names and addresses of seller and buyer |
| **Transaction History (TH)** | Each prior transaction back to the manufacturer (under post-November-2023 interoperable trace, this is implicit in the SNI lookup chain rather than a literal historical document) |
| **Transaction Statement (TS)** | A signed statement by the seller attesting that the product was handled in compliance with DSCSA |

The pharmacy receives and stores the T3 (or its electronic equivalent) for every controlled and non-controlled prescription drug shipment.

### Verification and Suspect Product

When the pharmacy receives a shipment, the technician (under pharmacist supervision) verifies:
1. The Product Identifier scans correctly
2. The T3 information is complete and matches the physical product
3. There are no indications of tampering, mislabeling, or counterfeit

If any of these checks fails, the product is classified as **suspect product** and must be:
- Quarantined immediately (physically separated from sellable stock)
- Investigated — contact the previous trading partner for verification
- If suspect status is confirmed, classified as **illegitimate product** and reported to FDA via Form 3911

### Authorized Trading Partners

Under DSCSA, pharmacies may only receive prescription drugs from **Authorized Trading Partners**:
- Manufacturers registered with FDA
- Wholesale distributors licensed by their state
- Repackagers registered with FDA
- Other pharmacies (only under limited circumstances such as patient-specific dispensing or for sale to other DEA-registered customers under specific rules)

A pharmacy may not buy prescription drugs from an unlicensed source. This is the most basic DSCSA compliance rule and is testable in scenario form.

### Storage of DSCSA Records

DSCSA records must be retained for **6 years**. This is longer than DEA's 2-year requirement for controlled substance records and longer than HIPAA's 6-year minimum for some records. When in doubt about a federal retention period, 6 years is a safe default for many pharmacy records — but verify the specific rule for the specific record type.

### Pharmacy-Level DSCSA Workflow

Day-to-day at a pharmacy, DSCSA shows up in:

1. **Receiving**: scan each container's Product Identifier on arrival; verify against the packing slip and T3 information
2. **Internal record-keeping**: maintain electronic records of every receipt for 6 years
3. **Suspect product**: quarantine and report any package that fails verification
4. **Returns to wholesaler**: include T3 with the return; do not discard

**Common Trap:** *Candidates often confuse DSCSA's 6-year recordkeeping with DEA's 2-year requirement. They are different. DSCSA = 6 years. DEA controlled substance records = 2 years. HIPAA = 6 years for certain records. When the question asks "for how long must records be retained?" — read the question for which type of record is being asked about.*

## 5.4 FDA Medication Recalls (Expanded in 2026)

Drug recalls were touched lightly in the pre-2026 outline. The new outline expects deeper knowledge of how recalls are classified, reported, and handled at the pharmacy bench.

### Three classes of recall

| Class | Definition | Example |
|---|---|---|
| **Class I** | Reasonable probability that use of the product will cause serious adverse health consequences or death | Mislabeled drug with allergen; counterfeit product; sterile injectable contaminated with bacteria |
| **Class II** | Use may cause temporary or medically reversible adverse health consequences; probability of serious adverse health consequences is remote | Subpotent oral medication; minor label error not affecting safety in most patients |
| **Class III** | Use is not likely to cause adverse health consequences | Container defect not affecting drug; minor typographical error on insert |

Class I recalls are the most urgent. Class III recalls often do not require patient notification — only stock removal.

### Who initiates recalls

| Type | Initiated by |
|---|---|
| **Voluntary recall** | The manufacturer, distributor, or other responsible party initiates the recall on its own. Most common type for human prescription drugs. |
| **FDA-requested recall** | The FDA formally requests the responsible party to issue a recall under 21 CFR Part 7. |
| **FDA enforcement actions** | If a firm refuses to recall a human prescription drug, FDA does not have general mandatory recall authority. FDA can pursue **seizure, injunction, or criminal referral** to remove the product from commerce. (Mandatory recall authority does exist for medical devices under FFDCA § 518(e), biologics under the PHS Act, food under FSMA § 206, infant formula under 21 U.S.C. § 350a, and tobacco under 21 U.S.C. § 387h — but NOT for human prescription drugs.) |

**Common Trap:** *Section 506C of the FFDCA is sometimes confused with mandatory recall authority. Section 506C (21 U.S.C. § 356c) is actually the statute requiring manufacturers to notify FDA of a permanent discontinuance or interruption in production of certain critical drugs — it is not a recall provision. Recalls of human prescription drugs are governed by 21 CFR Part 7 and remain technically voluntary, though FDA has substantial enforcement leverage to compel one.*

### MedWatch Reporting

**MedWatch** is the FDA's voluntary reporting program for adverse events, product quality problems, and medication errors. Healthcare professionals, consumers, and patients can submit reports.

- For drugs and most medical products, use **FDA Form 3500**
- For mandatory reporting by manufacturers, distributors, etc., use **FDA Form 3500A**
- For DSCSA suspect-product reporting, use **FDA Form 3911**

Pharmacy technicians do not typically file MedWatch reports themselves, but they should know how to recognize a reportable event and route it to the pharmacist.

### Pharmacy-Level Recall Workflow

When a recall notice is received:

1. **Acknowledge receipt** of the recall notice promptly (within hours, not days)
2. **Identify affected stock** by NDC, lot number, and expiration date — these are the three things every recall notice specifies
3. **Pull affected stock** from saleable inventory immediately; quarantine in a clearly labeled container
4. **Document the quantity pulled** for the return-to-manufacturer process
5. **Patient notification (for Class I and most Class II)** — identify patients who received affected lots and notify per the recall instructions
6. **Return to manufacturer** or destroy per the recall instructions; do not return to general inventory under any circumstances

### Patient Notification

For Class I recalls and significant Class II recalls, the pharmacy must notify patients who received the affected medication. The recall notice will specify the notification method (often phone call followed by written confirmation). Document each notification.

**Common Trap:** *A recall notice often arrives with a "Reverse Distributor" contact for returns. Reverse distributors are FDA-registered firms that handle returns of recalled product. The pharmacy ships pulled stock to the reverse distributor, not back to the original manufacturer directly. Confusing the two is a frequent test trap.*

## 5.5 HIPAA and Patient Privacy

The Health Insurance Portability and Accountability Act of 1996 (HIPAA) established federal protection for patient health information. The **Privacy Rule** governs how Protected Health Information (PHI) may be used and disclosed. The **Security Rule** governs the protection of electronic PHI (ePHI).

### Protected Health Information (PHI)

PHI is any individually identifiable health information held or transmitted by a covered entity. The 18 identifiers that make information individually identifiable include:

1. Names
2. Geographic subdivisions smaller than a state (street address, city, county, ZIP code)
3. Dates directly related to an individual (birth, admission, discharge, death — exception: year of birth alone is not PHI for most uses)
4. Telephone numbers
5. Fax numbers
6. Email addresses
7. Social Security numbers
8. Medical record numbers
9. Health plan beneficiary numbers
10. Account numbers
11. Certificate/license numbers
12. Vehicle identifiers
13. Device identifiers
14. URLs
15. IP addresses
16. Biometric identifiers (fingerprints, voice prints)
17. Full-face photographs
18. Any other unique identifying number, characteristic, or code

When all 18 identifiers are removed, the information is considered de-identified and no longer PHI.

### The Minimum Necessary Standard

Under the Privacy Rule's **minimum necessary** standard, covered entities must take reasonable steps to limit use, disclosure, or request of PHI to the minimum necessary to accomplish the intended purpose.

- A pharmacist counseling a patient on a new medication uses all of the patient's relevant PHI
- A pharmacy technician processing an insurance claim uses only the PHI needed for billing
- A pharmacy assistant restocking shelves should not access PHI at all

### Permitted Disclosures Without Authorization

PHI may be disclosed without patient authorization for:
- **Treatment**: sharing with other healthcare providers caring for the patient
- **Payment**: billing, claims, and reimbursement
- **Healthcare Operations**: quality assessment, training, audits, performance evaluation

For most other purposes (research, marketing, fundraising), the patient must sign a HIPAA authorization.

### Patient Rights Under HIPAA

Patients have the right to:
- Access their own PHI (within 30 days of request; one 30-day extension permitted)
- Request amendments to their PHI
- Receive an Accounting of Disclosures
- Request restrictions on use and disclosure
- Request confidential communications (e.g., not to leave voicemails)
- File a complaint with the covered entity or the Office for Civil Rights (OCR)

### Breach Notification

Under the HITECH Act amendments, covered entities must report breaches:
- To affected individuals: within **60 days** of discovery
- To HHS (Department of Health and Human Services): within 60 days, or annually for small breaches affecting fewer than 500 individuals
- To prominent media outlets: within 60 days, for breaches affecting more than 500 individuals in a state or jurisdiction

### Penalties

Civil penalties for HIPAA violations are inflation-adjusted annually by HHS under 45 CFR § 102.3. The 2025 schedule (HHS Final Rule, 90 FR 24850, effective June 12, 2025):

| Tier (culpability) | Per-violation minimum | Per-violation maximum | Annual cap |
|---|---|---|---|
| 1 — Lack of Knowledge | $141 | $71,162 | $2,134,831 |
| 2 — Reasonable Cause | $1,424 | $71,162 | $2,134,831 |
| 3 — Willful Neglect, Corrected within 30 days | $14,232 | $71,162 | $2,134,831 |
| 4 — Willful Neglect, Not Corrected within 30 days | $71,162 | $2,134,831 | $2,134,831 |

Criminal penalties (42 U.S.C. § 1320d-6, unchanged): up to $50,000 and 1 year imprisonment for knowing violation; up to $100,000 and 5 years for false pretenses; up to $250,000 and 10 years for knowing disclosure with intent to sell, transfer, or use for commercial advantage, personal gain, or malicious harm.

**Common Trap:** *Year of birth alone is not always PHI when paired with no other identifiers. A pharmacy demographic report stating "we filled 12 prescriptions for patients born in 1965 last week" is generally not PHI. The same report stating "we filled 12 prescriptions for patients born in 1965 in ZIP code 90210 last week" may be PHI because the combination becomes individually identifiable. Test scenarios often hinge on whether the combination of two pieces of information uniquely identifies someone.*

## 5.6 OBRA '90, FDCA, and REMS

### Omnibus Budget Reconciliation Act of 1990 (OBRA '90)

OBRA '90 created two federal pharmacy obligations that apply to Medicaid prescriptions and have been adopted broadly by states for all prescriptions:

1. **Prospective Drug Utilization Review (DUR)** — the pharmacy must review every prescription before dispensing for therapeutic duplication, drug-disease contraindication, drug-drug interaction, incorrect dosage, drug-allergy interaction, and clinical abuse/misuse
2. **Patient Counseling** — the pharmacist must offer to counsel every Medicaid patient (and most state laws extend this to all patients) on new prescriptions, including name and description, dosage form and route, special directions, common side effects, techniques for self-monitoring, proper storage, refill information, and what to do if a dose is missed

The "offer to counsel" language is important. The pharmacist is not required to counsel every patient, but must offer counseling. If the patient declines, the offer and refusal are documented.

### Federal Food, Drug, and Cosmetic Act (FDCA)

The FDCA, first enacted in 1938 and amended many times since, is the foundational federal statute governing drug regulation. Major amendments include:

| Year | Amendment | What it added |
|---|---|---|
| 1938 | Original FDCA | Created FDA; required new drug approval before market |
| 1951 | Durham-Humphrey | Created prescription-only ("Rx") vs. over-the-counter (OTC) categories |
| 1962 | Kefauver-Harris | Required proof of efficacy in addition to safety; created adverse event reporting |
| 1983 | Orphan Drug Act | Incentives for drugs treating rare diseases (< 200,000 US patients) |
| 1984 | Hatch-Waxman | Created modern generic-drug approval (ANDA) pathway |
| 1992 | PDUFA | Prescription Drug User Fee Act — accelerated FDA review through industry fees |
| 1997 | FDAMA | Modernized FDA processes; expanded fast-track designation |
| 2002 | Best Pharmaceuticals for Children | Pediatric study incentives |
| 2007 | FDAAA | Created REMS authority (Section 505-1 of FDCA) |
| 2012 | FDASIA | Established Breakthrough Therapy designation |
| 2013 | DSCSA (Title II of DQSA) | The supply chain security framework now in Section 5.3 |
| 2016 | 21st Century Cures Act | Accelerated approvals; expanded EPCS |
| 2020 | CARES Act | OTC monograph reforms |

You do not need to memorize every act and date, but the highlighted ones — Durham-Humphrey, Hatch-Waxman, DSCSA, and CARES — appear regularly on the exam.

### Risk Evaluation and Mitigation Strategies (REMS)

REMS programs are FDA-required risk-management plans for certain drugs whose benefits outweigh risks only under specific safety measures.

| REMS feature | Example |
|---|---|
| **Medication Guide** | Required for many drugs (e.g., antidepressants for adolescents) — must be given to the patient with each dispense |
| **Restricted distribution** | Drug available only through certified pharmacies (e.g., isotretinoin, mifepristone, lenalidomide) |
| **Prescriber certification** | Prescriber must complete training and register (e.g., isotretinoin under iPLEDGE; mifepristone prescriber certification) |
| **Patient enrollment** | Patient must enroll in a registry or sign an agreement form (e.g., REVLIMID REMS for lenalidomide) |
| **Lab monitoring** | Required monitoring before dispense (e.g., pregnancy test before each isotretinoin and mifepristone dispense; pre-dispense survey for lenalidomide) |
| **Elements to Assure Safe Use (ETASU)** | Combinations of the above tied to specific drugs |

The most-tested REMS examples on the 2026 outline are **isotretinoin (iPLEDGE)** — the prototypical shared-system ETASU with prescriber, patient, and pharmacy certification; **mifepristone REMS** — restricted to certified prescribers and certified pharmacies; and **REVLIMID REMS** (lenalidomide) — teratogenicity-prevention ETASU with patient enrollment. Opioid REMS programs (OA REMS and TIRF REMS) are also testable as class-wide examples.

**Note on Clozapine REMS:** The FDA removed the clozapine REMS effective June 13, 2025. ANC monitoring for clozapine remains in the drug's FDA-approved labeling and remains clinically required, but it is no longer enforced through a REMS program. If your prior PTCE study material describes clozapine as a restricted-distribution REMS example, that information is no longer current.

### OTC Drug Monographs

OTC drugs are regulated under the OTC Drug Monograph system. A monograph is essentially a recipe book that says "if your drug contains these active ingredients in these strengths and is labeled this way, you can market it OTC without separate FDA approval." Examples: ibuprofen, acetaminophen, loratadine.

The CARES Act of 2020 modernized the monograph system, replacing the slow rulemaking process with an administrative order process and providing user-fee funding for OTC review.

**Common Trap:** *Drugs that switch from Rx to OTC ("Rx-to-OTC switch") undergo a specific FDA process. Once switched, the product is OTC at the strength and indication specified. The same active ingredient at a higher strength or different indication may remain Rx (example: omeprazole 20 mg is OTC for heartburn 14-day use; the same drug at higher doses or for longer use remains Rx). Test scenarios often hinge on recognizing that strength + indication, not the chemical entity alone, determines Rx-vs-OTC status.*

\newpage

## End-of-Part Questions — Part 5

*126 practice questions: 20 per section across six sections (10 quick-recall + 8 application + 2 mixed), plus a 6-question cross-section mixed review.*

### Section 5.1 — Controlled Substances Act (20 questions)

**Q1.** Which DEA schedule contains substances with no currently accepted medical use at the federal level?

A. Schedule I
B. Schedule II
C. Schedule III
D. Schedule IV

**Q2.** Which of the following is a Schedule II controlled substance?

A. Oxycodone
B. Codeine + acetaminophen
C. Lorazepam
D. Pregabalin

**Q3.** Which of the following is a Schedule IV controlled substance?

A. Hydrocodone
B. Alprazolam
C. Buprenorphine
D. Pregabalin

**Q4.** What is the maximum number of refills allowed for a Schedule III prescription?

A. 0
B. 3
C. 5
D. Unlimited within 6 months

**Q5.** Within what time period may a Schedule III–V prescription be refilled up to its allowed refills?

A. 30 days from original issue
B. 90 days from original issue
C. 6 months from original issue
D. 1 year from original issue

**Q6.** What is the maximum number of refills allowed for a Schedule II prescription?

A. 0
B. 1
C. 5
D. Unlimited within 6 months

**Q7.** Phone-in (oral) prescriptions for Schedule II are permitted in what circumstance?

A. Never
B. Only for hospice patients
C. Routinely, like Schedule III prescriptions
D. Only in genuine emergencies, with follow-up written prescription within 7 days

**Q8.** Under CARA 2016, Schedule II partial-fill remainders must be dispensed within how many days of the original prescription date?

A. 7 days
B. 14 days
C. 30 days
D. 90 days

**Q9.** Under DEA's 2023 EPCS final rule (21 CFR § 1306.27), an unfilled electronic Schedule II prescription may be transferred between EPCS-certified pharmacies how many times?

A. Zero — Schedule II prescriptions can never be transferred under any circumstance
B. Up to five transfers
C. One time only, at the patient's request, with prescriber and DEA-registered transfer protocols followed
D. Unlimited transfers within 6 months

**Q10.** Which of the following is a Schedule V controlled substance?

A. Pregabalin
B. Methamphetamine
C. Methylphenidate
D. Diazepam

**Q11.** A patient brings in a Schedule II prescription dated 6 months ago. What is the most appropriate action?

A. Fill it normally
B. Refuse to fill — the prescription is generally considered stale and a new prescription is required
C. Fill it but call the prescriber to verify
D. Fill it for half the quantity

**Q12.** A prescription for hydrocodone-acetaminophen has the DEA number "AB1234563". The technician computes (1+3+5) + 2×(2+4+6) = 9 + 24 = 33. The last digit, 3, matches the 7th digit of the DEA number. What has the technician verified?

A. The DEA number passes the mathematical checksum and is internally consistent
B. The registration is currently active and not suspended
C. The prescriber is authorized to prescribe controlled substances at the current location
D. The prescription is legitimate and ready to fill

**Q13.** A patient asks if their hydrocodone-acetaminophen (Schedule II) can be refilled. The pharmacy technician should:

A. Refill it if there are refills written on the prescription
B. Inform the patient that Schedule II prescriptions cannot be refilled and a new prescription is needed
C. Refill it because Schedule II allows up to 5 refills within 6 months
D. Transfer the prescription to another pharmacy

**Q14.** A Schedule II controlled substance is being delivered. The receiving area must be:

A. Open to all employees
B. Returned to the wholesaler
C. Stored in the OTC section
D. Locked away in a substantially constructed cabinet or vault

**Q15.** Under federal law, Schedule II controlled substances may be dispensed:

A. Over the counter in any state, with a logbook entry from the buyer
B. Only with a valid Schedule II prescription, with no over-the-counter sales permitted
C. Over the counter only in states whose pharmacy practice acts permit it
D. Without a prescription if the buyer signs an age-verification form

**Q16.** A patient presents a prescription for alprazolam 0.5 mg #60 with 5 refills. The prescription is dated 8 months ago and 3 refills have been used. The pharmacy technician should:

A. Refill it because refills remain
B. Refill it but call the prescriber
C. Refuse — the 6-month window for Schedule IV refills has expired; a new prescription is required
D. Refill it for half the quantity

**Q17.** Which of these prescribers commonly holds a DEA number beginning with the letter "M"?

A. Mid-level practitioner (e.g., nurse practitioner)
B. Veterinarian
C. Pharmacist
D. Hospital pharmacist

**Q18.** Schedule II e-prescribing is permitted under what federal authority?

A. CSA 1970
B. HIPAA 1996
C. OBRA '90
D. 21st Century Cures Act

**Q19.** A Schedule II prescription is written for 60 tablets. The patient requests a partial fill of 30. What's the rule on the remainder?

A. The pharmacy may not partial-fill Schedule II
B. The remaining 30 can be filled at the same pharmacy within 30 days of the original prescription date
C. The remaining 30 can be filled at any pharmacy within 6 months
D. The remaining 30 expires immediately and a new prescription is required

**Q20.** Loss of a sealed bottle of oxycodone is most likely classified as:

A. Routine inventory variance — no report needed
B. Damage — file an insurance claim only
C. Discrepancy — verify count tomorrow
D. Significant loss — DEA-106 filed promptly

### Section 5.2 — DEA procedures (20 questions)

**Q21.** DEA Form 222 is used for:

A. Reporting theft of controlled substances
B. Patient counseling documentation
C. Ordering Schedule II controlled substances from a wholesaler
D. Inventory reporting

**Q22.** The electronic equivalent of DEA Form 222 is:

A. CSOS — Controlled Substance Ordering System
B. EPCS
C. DEA-106
D. MedWatch

**Q23.** Paper DEA Form 222 must be retained for:

A. 6 months
B. 1 year
C. 2 years
D. 5 years

**Q24.** A controlled substance inventory must be conducted:

A. Daily
B. Every 2 years (biennial)
C. Weekly
D. Every 5 years

**Q25.** DEA Form 106 is used for:

A. Ordering Schedule II
B. Reporting theft or significant loss of controlled substances
C. Recording patient counseling
D. Filing a HIPAA complaint

**Q26.** A pharmacy receives an emergency Schedule II oral prescription. Within how many days must the prescriber provide written follow-up?

A. 3 days
B. 7 days
C. 14 days
D. 30 days

**Q27.** Schedule III–V controlled substances may be:

A. Stored only in a locked cabinet
B. Stored only in the refrigerator
C. Stored separately OR dispersed throughout regular stock
D. Stored only in the safe with Schedule II

**Q28.** Which of the following is required on DEA Form 222 (paper version)?

A. Pharmacist's home address
B. Patient name
C. Date of order, supplier name and DEA number, drugs ordered with quantities
D. Insurance billing information

**Q29.** A pharmacy discovers that 100 tablets of hydrocodone are missing. What is the most appropriate first action?

A. Continue dispensing
B. Conduct an internal investigation, notify the pharmacist-in-charge, and file DEA Form 106 promptly
C. File a tax loss form
D. Order replacement stock immediately

**Q30.** Inventory records of controlled substances must be retained for:

A. 6 months
B. 1 year
C. 2 years
D. 5 years

**Q31.** A pharmacy technician receives a Schedule II shipment. Who must verify the receipt against the original DEA Form 222 or CSOS order?

A. The technician alone, under federal law
B. The DEA field office representative
C. The wholesaler, before delivery is accepted
D. The pharmacist (or a designee permitted by state law)

**Q32.** Schedule II partial fill remainder must be dispensed at:

A. Any pharmacy within 6 months
B. Any pharmacy within 30 days
C. The same pharmacy as the original partial fill, within 30 days of the original prescription date
D. The prescriber's office

**Q33.** A common-trap scenario: a patient receives a Schedule II partial fill on Day 1 and returns on Day 35 asking for the remainder. The remainder:

A. Requires a new prescription because more than 30 days have elapsed from the original prescription date
B. May be dispensed against the original prescription
C. May be dispensed for half the remainder
D. May be transferred to another pharmacy

**Q34.** The biennial inventory of controlled substances must include:

A. Schedule I only
B. Non-controlled drugs only
C. Schedule V only
D. All schedules of controlled substances handled by the pharmacy

**Q35.** Schedule II partial fills became broadly permitted under which federal law?

A. CSA 1970
B. HIPAA 1996
C. CARA 2016
D. DSCSA 2013

**Q36.** A DEA Form 222 has been completed incorrectly. What's the correct action?

A. Erase the error and overwrite
B. Tear up the form and start over without documentation
C. Cross out the error, initial, and complete a new form for the corrected order
D. Submit the incorrect form

**Q37.** An emergency Schedule II oral prescription is permitted. The pharmacy notifies DEA if:

A. The patient does not return for a refill
B. The prescriber retires
C. The patient is hospitalized
D. The follow-up written prescription does not arrive within 7 days

**Q38.** A pharmacy receives a shipment that includes 100 oxycodone 5 mg tablets but the packing slip says 90 tablets. The most appropriate action is:

A. Accept the shipment and record what arrived
B. Notify the pharmacist and the wholesaler immediately; quarantine the discrepant product; document the discrepancy
C. Send back without notification
D. Sell the extra 10 tablets

**Q39.** Which of these is true about DEA Form 222?

A. It is specifically for Schedule II substances
B. It can be used for ordering any prescription drug
C. It can be used for ordering Schedule III–V substances
D. It is used for HIPAA disclosures

**Q40.** A pharmacy technician suspects a Schedule II prescription is fraudulent. What is the most appropriate action?

A. Refuse to fill, document the encounter, retain the prescription (or copy), and inform the pharmacist and DEA per pharmacy policy
B. Fill it and report to authorities afterward
C. Confront the patient
D. Tear up the prescription

### Section 5.3 — DSCSA (20 questions)

**Q41.** The Drug Supply Chain Security Act was enacted in:

A. 1996
B. 2003
C. 2013
D. 2020

**Q42.** The DSCSA requires that every prescription drug sold in the US be tracked using a:

A. Lot number only
B. Standardized Numerical Identifier (SNI) — a unique serial number per package — along with lot number, expiration date, and NDC
C. Manufacturer name
D. Generic drug name

**Q43.** When was the DSCSA interoperable electronic traceability requirement fully enforced?

A. November 2013
B. November 2018
C. November 2023
D. November 2026

**Q44.** Which of the following is part of the "T3" transaction information under DSCSA?

A. Patient address
B. Transaction Information, Transaction History, Transaction Statement
C. Insurance billing codes
D. DEA Form 222

**Q45.** A package's 2D data matrix barcode under DSCSA encodes:

A. Patient name
B. The Product Identifier including SNI, lot number, expiration date, and NDC
C. Insurance group number
D. Pharmacist license number

**Q46.** "Suspect product" under DSCSA is defined as a drug that:

A. Is more than 6 months old
B. Is generic
C. Has been recalled
D. May be counterfeit, diverted, contaminated, intentionally adulterated, or unfit for distribution — requires verification before dispensing

**Q47.** When suspect-product status is confirmed (now "illegitimate"), the pharmacy reports via:

A. FDA Form 3911
B. FDA Form 3500
C. DEA Form 106
D. HHS OCR portal

**Q48.** DSCSA records must be retained for:

A. 1 year
B. 2 years
C. 6 years
D. 10 years

**Q49.** Authorized Trading Partners under DSCSA include:

A. Manufacturers registered with FDA
B. Wholesale distributors licensed by their state
C. Repackagers registered with FDA
D. All of the above (in PTCE format: choose the option that covers all three) — but in the actual PTCE format, the correct answer is the option that describes manufacturers, licensed wholesalers, and registered repackagers as a group

**Q50.** The common trap: candidates often confuse DSCSA recordkeeping (___ years) with DEA controlled-substance recordkeeping (___ years).

A. 2 / 6
B. 6 / 2
C. 2 / 2
D. 6 / 6

**Q51.** A shipment arrives with a damaged outer container, broken seal, and an unscannable Product Identifier. What is the appropriate first action?

A. Accept and place in regular stock
B. Destroy in the parking lot
C. Sell to a discount wholesaler
D. Quarantine the product, investigate by contacting the previous trading partner, and report if illegitimate via FDA Form 3911

**Q52.** Which T3 piece is signed by the seller attesting compliance with DSCSA?

A. Transaction Statement (TS)
B. Transaction History (TH)
C. Transaction Information (TI)
D. T3 Receipt

**Q53.** Under DSCSA, a pharmacy may receive prescription drugs from:

A. Any vendor offering competitive pricing
B. Online auction sites
C. Patients reselling their unused medications
D. Only Authorized Trading Partners — FDA-registered manufacturers, state-licensed wholesalers, FDA-registered repackagers

**Q54.** The Product Identifier under DSCSA must appear in:

A. Machine-readable form only
B. Human-readable form only
C. Both human-readable and machine-readable (2D data matrix) forms
D. QR code only

**Q55.** The DSCSA was enacted as Title II of which broader 2013 law?

A. The Affordable Care Act
B. The Modernization Act
C. The 21st Century Cures Act
D. The Drug Quality and Security Act (DQSA)

**Q56.** A pharmacy returns expired stock to its wholesaler. Under DSCSA, the return must:

A. Not include any documentation
B. Be accompanied by a DEA Form 222
C. Include the T3 information so the wholesaler can validate origin
D. Be reported to the FDA

**Q57.** DSCSA enforcement at the dispenser (pharmacy) level for receiving and quarantining suspect product was a key milestone in:

A. 2013
B. 2018
C. 2023
D. 2030

**Q58.** Which of the following best describes a "Standardized Numerical Identifier" (SNI)?

A. The drug's generic name
B. The pharmacy's NDC code
C. The manufacturer's batch ID
D. A unique serial number per individual saleable unit

**Q59.** Why was DSCSA added to the PTCE outline in January 2026?

A. It replaced the CSA
B. PTCB always adds new federal acts
C. It became operationally mature after November 2023 full-enforcement
D. It is now the leading cause of drug recalls

**Q60.** Counterfeit drugs detected in the US prescription supply chain pre-DSCSA were estimated to have caused harm at the patient level. DSCSA's primary purpose is to:

A. Provide an interoperable, package-level traceability mechanism that allows participants in the supply chain to detect and quarantine illegitimate product before it reaches the patient
B. Reduce drug prices
C. Set minimum drug prices
D. Replace the CSA

### Section 5.4 — FDA medication recalls (20 questions)

**Q61.** A recall in which use of the product would likely cause serious adverse health consequences or death is classified as:

A. Class I
B. Class II
C. Class III
D. Class IV

**Q62.** A recall in which use of the product may cause temporary or medically reversible health consequences is classified as:

A. Class I
B. Class II
C. Class III
D. Class IV

**Q63.** A recall in which use of the product is not likely to cause adverse health consequences is classified as:

A. Class I
B. Class II
C. Class III
D. Class IV

**Q64.** Most drug recalls are initiated by:

A. The manufacturer voluntarily (often after FDA notification of concerns)
B. The FDA mandatorily
C. The state board of pharmacy
D. The DEA

**Q65.** Which of the following statements about FDA recall authority for human prescription drugs is correct?

A. FDA holds general mandatory recall authority under FFDCA Section 506C
B. FDA does not hold general mandatory recall authority for human prescription drugs; recalls remain technically voluntary, though FDA may pursue seizure or injunction if a firm refuses
C. FDA holds general mandatory recall authority under 21 CFR Part 7
D. FDA holds mandatory recall authority for all drugs except controlled substances

**Q66.** Pharmacy technicians do not typically file MedWatch reports themselves; however, they should know that the form for healthcare-professional voluntary reporting is:

A. DEA Form 106
B. FDA Form 3500A
C. FDA Form 3911
D. FDA Form 3500

**Q67.** The form for DSCSA suspect-product reporting is:

A. FDA Form 3500
B. FDA Form 3500A
C. DEA Form 106
D. FDA Form 3911

**Q68.** A pharmacy receives a Class I recall notice. The first action should be to:

A. Continue dispensing until current stock is depleted
B. Issue a refund to all patients
C. Wait for FDA to send pickup personnel
D. Identify affected stock by NDC and lot number, pull from saleable inventory immediately, quarantine in a clearly labeled container

**Q69.** Which of these is true about a Class III recall?

A. Class III always requires patient notification
B. Class III generally requires removal of affected stock without patient notification, since the health risk is minimal
C. Class III is the most urgent class
D. Class III applies only to controlled substances

**Q70.** A "reverse distributor" in the recall context is:

A. The original manufacturer
B. The pharmacist-in-charge
C. A wholesale distributor
D. An FDA-registered firm that handles returns of recalled product from pharmacies back to the manufacturer

**Q71.** When a recall notice arrives, three pieces of information identify affected stock:

A. NDC, lot number, expiration date
B. Brand name, generic name, manufacturer
C. NDC, patient name, dispense date
D. Prescriber DEA, NDC, refill count

**Q72.** A patient calls to ask about a recall. The pharmacist or pharmacy technician should:

A. Refuse to discuss the recall
B. Tell the patient the recall is not their concern
C. Direct the patient to call FDA
D. Provide accurate, recall-notice-based information about what stock is affected and what the patient should do — following pharmacy policy

**Q73.** A Class I recall is associated with:

A. Subpotent drug
B. Minor labeling typo
C. Container defect not affecting product safety
D. Mislabeled drug with allergen present that could cause serious adverse reaction

**Q74.** A Class II recall is most associated with:

A. Counterfeit injectable contaminated with bacteria
B. Container size discrepancy
C. Minor labeling typo
D. Subpotent or superpotent oral drug — adverse health consequences possible but generally reversible

**Q75.** When stock is pulled for recall, it is most often:

A. Sent to a reverse distributor or returned per the manufacturer's recall instructions
B. Returned to the original manufacturer directly by the pharmacy
C. Destroyed on-site without record
D. Put back in inventory

**Q76.** Patient notification for a Class I recall is:

A. Optional in all cases
B. Performed only by mail
C. Generally required and documented per the recall notice's instructions
D. Performed only by the prescriber

**Q77.** A common-trap scenario: the recall notice includes BOTH a manufacturer return address AND a reverse-distributor contact. The pharmacy should:

A. Follow the recall notice's specific routing instructions — most often shipping to the reverse distributor as designated
B. Send the product to whichever is closer
C. Ignore the reverse-distributor contact
D. Hold the product indefinitely

**Q78.** A pharmacist receives a drug-quality complaint from a patient. The pharmacist may report to FDA via:

A. MedWatch (FDA Form 3500 for healthcare professional voluntary reporting)
B. DEA Form 222
C. CSOS
D. DSCSA T3

**Q79.** Recall classifications (I, II, III) reflect:

A. The size of the recall
B. The health risk severity associated with using the affected product
C. The geographic scope
D. The number of patients

**Q80.** A pharmacy receives a Class I recall notice on a sterile injectable. Recommended urgency for pulling stock:

A. Within 30 days
B. Same day — Class I recalls require immediate stock removal and rapid patient notification per the recall instructions
C. Within a week
D. Within a year

### Section 5.5 — HIPAA (20 questions)

**Q81.** HIPAA was enacted in:

A. 1990
B. 1996
C. 2003
D. 2010

**Q82.** Which of the following is one of the 18 identifiers that classify health information as PHI?

A. Generic name of a prescribed medication
B. Pharmacy hours
C. Drug class
D. Patient address (street, city, ZIP)

**Q83.** The "Minimum Necessary" standard requires that PHI use, disclosure, or request be limited to:

A. Whatever the prescriber requests
B. The maximum available
C. Whatever the patient consents to in writing
D. The minimum needed to accomplish the purpose

**Q84.** PHI may be disclosed without patient authorization for:

A. Treatment, Payment, or Healthcare Operations (TPO)
B. Research
C. Marketing
D. Personal interest

**Q85.** Under HIPAA, patients have the right to access their own PHI within:

A. 7 days
B. 14 days
C. 30 days (one 30-day extension permitted)
D. 90 days

**Q86.** A breach of PHI affecting more than 500 individuals in a state requires notification to:

A. The patient only
B. The patient and HHS only
C. The patient, HHS, and prominent media outlets in the state — within 60 days of discovery
D. The pharmacist's spouse

**Q87.** A patient's son calls the pharmacy asking what medications his mother is on. The technician should:

A. Provide all information
B. Without prior patient authorization, deny the request unless the son is the patient's personal representative under HIPAA (e.g., legal guardian); follow pharmacy policy
C. Confirm only public information
D. Provide the information only if the son works in healthcare

**Q88.** Which is generally NOT PHI?

A. Patient SSN
B. Patient ZIP code combined with date of birth
C. Patient's medication list
D. Generic name of a medication, with no patient identifier attached

**Q89.** A pharmacy fax containing PHI is sent to the wrong number. This is:

A. Not a HIPAA issue
B. A potential breach — requires breach assessment per HIPAA Privacy and Security Rules and may require breach notification depending on risk assessment
C. Acceptable as long as the fax was sent to a covered entity
D. Acceptable if it was sent to a pharmacist

**Q90.** A pharmacy technician is asked by a friend about a patient's medications. The technician should:

A. Provide the information since the technician is the friend's friend
B. Refuse — disclosing PHI without authorization violates HIPAA and pharmacy policy
C. Provide only the brand name
D. Provide only the generic name

**Q91.** Per the 2025 HHS inflation-adjusted Civil Monetary Penalty schedule (45 CFR § 102.3), the annual maximum HIPAA civil penalty for "willful neglect — not corrected" is approximately:

A. $50,000
B. $250,000
C. $500,000
D. ~$2.13 million ($2,134,831 in 2025)

**Q92.** A patient requests the pharmacy not leave voicemails about prescription refills. Under HIPAA, the pharmacy should:

A. Refuse the request — refill reminders are part of healthcare operations
B. Honor the request for confidential communications per the patient's right under HIPAA
C. Honor only if in writing
D. Tell the patient to call instead

**Q93.** The HIPAA Privacy Rule applies to:

A. Pharmacy employees only
B. All employees of any company
C. Federal employees only
D. Covered entities (healthcare providers, health plans, healthcare clearinghouses) and their business associates

**Q94.** ePHI is:

A. Protected health information stored or transmitted in electronic form
B. Public health information
C. Encrypted PHI only
D. PHI on paper

**Q95.** When PHI is de-identified (all 18 identifiers removed), it:

A. Remains PHI under all circumstances
B. Must still be retained for 7 years
C. Is no longer PHI and may be used without HIPAA authorization
D. Becomes Schedule II controlled information

**Q96.** A patient may file a HIPAA complaint with:

A. The covered entity
B. The Office for Civil Rights (OCR) at HHS
C. Both — patient may choose either or both
D. Only the prescriber

**Q97.** "Minimum Necessary" does NOT apply to disclosures:

A. To the patient about their own PHI
B. For payment
C. For treatment between healthcare providers
D. For healthcare operations

**Q98.** A pharmacy technician finds a printout of a patient's PHI on a public hallway. The most appropriate action is:

A. Discard in any nearby trash
B. Take it home for safekeeping
C. Ignore it
D. Bring the document to the pharmacist immediately for proper secure disposal and breach assessment

**Q99.** The HIPAA Security Rule specifically addresses:

A. Drug labeling
B. PHI on paper only
C. Pharmacy facility security
D. PHI stored or transmitted electronically (ePHI)

**Q100.** A common-trap scenario: a pharmacy demographic report says "12 patients born in 1965 had prescriptions filled last week in ZIP code 90210." This is:

A. Not PHI because no name is attached
B. Required by HIPAA to be published
C. Public information
D. PHI because the combination of ZIP, birth year, and small group becomes individually identifiable

### Section 5.6 — OBRA '90, FDCA, REMS (20 questions)

**Q101.** OBRA '90 requires the pharmacist to:

A. Conduct prospective drug utilization review AND offer to counsel Medicaid patients (broadly extended by states to all patients)
B. Refuse to dispense to uninsured patients
C. Dispense generics only
D. Report all prescriptions to a federal registry

**Q102.** Prospective DUR under OBRA '90 screens for therapeutic duplication, drug-disease contraindications, drug-drug interactions, incorrect dosage, drug-allergy interactions, and:

A. Clinical abuse or misuse
B. Insurance eligibility
C. Prescriber licensure status
D. Generic substitution rules

**Q103.** Which of these established the modern generic-drug approval pathway (ANDA)?

A. Durham-Humphrey 1951
B. Kefauver-Harris 1962
C. Hatch-Waxman 1984
D. PDUFA 1992

**Q104.** Which act distinguished prescription-only ("Rx") from over-the-counter (OTC) categories?

A. Durham-Humphrey Amendment 1951
B. Pure Food and Drug Act 1906
C. Orphan Drug Act 1983
D. HIPAA 1996

**Q105.** Which act required drug efficacy in addition to safety for new drug approval?

A. Durham-Humphrey 1951
B. Kefauver-Harris 1962
C. Hatch-Waxman 1984
D. FDAMA 1997

**Q106.** Which of the following requires the dispensing pharmacy to verify patient enrollment in a registry?

A. REMS (Risk Evaluation and Mitigation Strategies) for certain drugs (e.g., clozapine, isotretinoin)
B. HIPAA
C. CSA
D. DSCSA

**Q107.** A medication guide is required to be given to the patient with each dispense under:

A. CSA
B. FDA REMS requirements for certain drugs
C. HIPAA
D. DSCSA

**Q108.** Which of the following is an example of a drug with a current restricted distribution REMS program (as of 2026)?

A. Lisinopril
B. Lenalidomide (REVLIMID REMS)
C. Acetaminophen
D. Metformin

**Q109.** What is iPLEDGE associated with?

A. Anticoagulant management
B. Vaccine scheduling
C. Diabetes management
D. Isotretinoin REMS (acne medication with significant teratogenicity risk)

**Q110.** The original Federal Food, Drug, and Cosmetic Act was enacted in:

A. 1906
B. 1938
C. 1962
D. 1996

**Q111.** Patient counseling under OBRA '90 includes:

A. Only generic substitution
B. Insurance information
C. Only price information
D. Name and description of the medication, dosage form and route, special directions, common side effects, self-monitoring, proper storage, refill information, and missed-dose instructions

**Q112.** "Rx-to-OTC switch" of omeprazole 20 mg:

A. Reclassified ALL omeprazole as OTC
B. Reclassified all PPIs as OTC
C. Reclassified only the 20 mg strength for short-duration heartburn — higher strengths and longer use remain prescription-only
D. Was reversed by FDA

**Q113.** PDUFA (Prescription Drug User Fee Act) of 1992:

A. Established industry user fees to fund and accelerate FDA review of drug applications
B. Created REMS
C. Created the DEA
D. Established the OTC monograph system

**Q114.** A drug is granted Orphan Drug designation when it treats a US patient population of:

A. Fewer than 200,000 patients
B. Fewer than 1 million patients
C. More than 200,000 patients
D. More than 1 million patients

**Q115.** Which act established the REMS authority?

A. FDAAA 2007 (Section 505-1 of the FDCA)
B. CSA 1970
C. HIPAA 1996
D. CARES Act 2020

**Q116.** Pharmacists may offer to counsel patients but the patient may decline. Documentation of the offer and refusal is:

A. Optional
B. Important and typically required under state-extended OBRA '90 frameworks; protects the pharmacy in audit
C. Forbidden
D. Done only by the technician

**Q117.** The CARES Act 2020 modernized:

A. The OTC Drug Monograph system, including user fees
B. The DEA
C. HIPAA
D. The CSA

**Q118.** A current 2026 REMS program requires the patient to enroll, the prescriber to complete certification, and a pregnancy test to be documented before each dispense. This is most likely:

A. Acetaminophen REMS
B. Lisinopril REMS
C. Isotretinoin (iPLEDGE) REMS
D. Loratadine REMS

**Q119.** Hatch-Waxman 1984 is best known for:

A. Creating the modern ANDA generic drug approval pathway and patent-restoration provisions
B. Banning generic drugs
C. Creating the DEA
D. Establishing the CSA

**Q120.** A common-trap scenario: omeprazole 20 mg is OTC, but omeprazole 40 mg is Rx. This is because:

A. The chemical entity is different
B. HIPAA requires it
C. The DEA scheduled 40 mg
D. Strength and indication, not the chemical entity, determine Rx-vs-OTC status under the Rx-to-OTC switch framework


### Mixed Review — Cross-Section Federal Requirements (6 questions)

**Q121.** In a DEA number, the letter M in the first position identifies:

A. A hospital
B. A mid-level practitioner
C. A manufacturer
D. A military prescriber

**Q122.** Where a state permits the OTC sale of a Schedule V codeine cough preparation, federal rule requires the buyer to be at least:

A. 16 years old
B. 18 years old
C. 21 years old
D. 25 years old

**Q123.** An emergency oral Schedule II prescription that is partially filled must have its remainder dispensed within:

A. 24 hours
B. 72 hours of the emergency dispense
C. 7 days
D. 30 days

**Q124.** Which T3 element is the seller's signed attestation that the product was handled in compliance with DSCSA?

A. Transaction Information
B. Transaction History
C. Transaction Statement
D. Transaction Identifier

**Q125.** Section 506C of the FFDCA (21 U.S.C. § 356c) requires manufacturers to notify FDA of:

A. A permanent discontinuance or production interruption of certain critical drugs
B. A drug recall
C. A REMS modification
D. A labeling change

**Q126.** Under the OTC drug monograph system, a product whose active ingredients, strengths, and labeling conform to an applicable monograph may be marketed:

A. Without separate FDA approval
B. Only after a new drug application is approved
C. Only under a REMS
D. Only by prescription

\newpage

### Part 5 — Answer Key

**Q1: A** — Schedule I substances have no currently accepted medical use at the federal level (e.g., heroin, LSD, federally-scheduled marijuana). (See 5.1)
**Q2: A** — Oxycodone is Schedule II. Lorazepam is IV; codeine combination is III; pregabalin is V. (See 5.1)
**Q3: B** — Alprazolam is Schedule IV. Hydrocodone is II; buprenorphine is III; pregabalin is V. (See 5.1)
**Q4: C** — Schedule III–V permits up to 5 refills within 6 months of original issue. (See 5.1)
**Q5: C** — 6 months from the original date of issue. (See 5.1)
**Q6: A** — Schedule II prescriptions cannot be refilled — zero refills. (See 5.1)
**Q7: D** — Schedule II oral prescriptions allowed only in genuine emergency with written follow-up within 7 days. (See 5.1)
**Q8: C** — 30 days from the original prescription date. (See 5.1, also 5.2)
**Q9: C** — Per 21 CFR § 1306.27 (DEA Final Rule effective 2023), an unfilled electronic Schedule II prescription may be transferred one time only between EPCS-certified pharmacies at the patient's request. Option A is the older rule that applied before the 2023 final rule and still applies to paper Schedule II prescriptions. (See 5.1)
**Q10: A** — Pregabalin is Schedule V. (See 5.1)
**Q11: B** — A Schedule II prescription 6 months old is generally stale; a new prescription is required (state rules may apply stricter rules). (See 5.1)
**Q12: A** — The DEA checksum verifies only mathematical internal consistency of the number. Active registration status (B), authorization to prescribe at the location (C), and prescription legitimacy as a whole (D) all require additional verification — typically against the DEA registration database via pharmacy software. A valid checksum on a forged prescription does not make it legitimate. (See 5.1)
**Q13: B** — Schedule II prescriptions cannot be refilled; a new prescription is required. (See 5.1)
**Q14: D** — Schedule II inventory must be locked in a substantially constructed cabinet/vault. (See 5.1)
**Q15: B** — Schedule II substances may not be sold over the counter under federal law in any state. A valid Schedule II prescription is required for every dispense. Logbook OTC sales are permitted only for certain Schedule V substances (e.g., low-strength codeine cough syrups) in states whose pharmacy practice acts allow it. (See 5.1)
**Q16: C** — Schedule IV refills must be within 6 months of original issue; 8 months means a new prescription is needed. (See 5.1)
**Q17: A** — "M" DEA registrant letter typically indicates Mid-level Practitioner (e.g., NP, PA). (See 5.1)
**Q18: D** — 21st Century Cures Act enabled e-prescribing of controlled substances. (See 5.1)
**Q19: B** — Partial fill remainder must be filled at the same pharmacy within 30 days of the original prescription date. (See 5.1, 5.2)
**Q20: D** — Loss of a sealed bottle is generally a significant loss → DEA-106 filed promptly. (See 5.2)
**Q21: C** — Form 222 orders Schedule II from a wholesaler. (See 5.2)
**Q22: A** — CSOS is the electronic equivalent of Form 222. (See 5.2)
**Q23: C** — DEA Form 222 retained for 2 years. (See 5.2)
**Q24: B** — Biennial controlled substance inventory (every 2 years). Some states require annual. (See 5.2)
**Q25: B** — DEA-106 is for theft or significant loss. (See 5.2)
**Q26: B** — Emergency Schedule II oral prescription requires written follow-up within 7 days. (See 5.2)
**Q27: C** — Schedule III–V may be stored separately OR dispersed throughout regular stock. (See 5.2)
**Q28: C** — Form 222 requires date, supplier name and DEA, drugs ordered with quantities. (See 5.2)
**Q29: B** — Conduct investigation, notify PIC, file DEA-106 promptly. (See 5.2)
**Q30: C** — Inventory records retained for 2 years. (See 5.2)
**Q31: D** — Federal regulations require the pharmacist (or a designee permitted by state law) to verify the Schedule II receipt against the original DEA Form 222 or CSOS order. The technician may participate in receiving and physical verification, but the pharmacist holds the accountability. Options A, C, and D each misplace the verification responsibility. (See 5.2)
**Q32: C** — Same pharmacy as original, within 30 days of original prescription date. (See 5.2)
**Q33: A** — More than 30 days elapsed → new prescription required. (See 5.2)
**Q34: D** — Biennial inventory covers all schedules handled. (See 5.2)
**Q35: C** — CARA 2016 broadly permitted Schedule II partial fills. (See 5.2)
**Q36: C** — Cross out, initial, and complete a new form for the corrected order; retain original. (See 5.2)
**Q37: D** — DEA notified if written follow-up does not arrive within 7 days. (See 5.2)
**Q38: B** — Discrepancy: notify PIC and wholesaler; quarantine; document. (See 5.2)
**Q39: A** — Form 222 is for Schedule II only. (See 5.2)
**Q40: A** — Refuse, document, retain copy of prescription, inform pharmacist and follow pharmacy policy for DEA notification. (See 5.2)
**Q41: C** — DSCSA enacted 2013 (Title II of the Drug Quality and Security Act). (See 5.3)
**Q42: B** — SNI + lot + expiration + NDC = the Product Identifier. (See 5.3)
**Q43: C** — November 2023 was the operational deadline for interoperable electronic traceability. (See 5.3)
**Q44: B** — Transaction Information, Transaction History, Transaction Statement — the T3. (See 5.3)
**Q45: B** — The 2D data matrix encodes the Product Identifier. (See 5.3)
**Q46: D** — Suspect product = potentially counterfeit, diverted, contaminated, adulterated, or unfit. Requires verification. (See 5.3)
**Q47: A** — FDA Form 3911 for illegitimate product. (See 5.3, 5.4)
**Q48: C** — DSCSA records retained 6 years. (See 5.3)
**Q49: D** — All three: FDA-registered manufacturers, state-licensed wholesalers, FDA-registered repackagers. (See 5.3)
**Q50: B** — DSCSA = 6 years; DEA controlled-substance records = 2 years. (See 5.3)
**Q51: D** — Quarantine, investigate with prior trading partner, report via Form 3911 if illegitimate. (See 5.3)
**Q52: A** — Transaction Statement is the signed attestation. (See 5.3)
**Q53: D** — Only Authorized Trading Partners. (See 5.3)
**Q54: C** — Both human-readable and machine-readable (2D data matrix) forms. (See 5.3)
**Q55: D** — Drug Quality and Security Act (DQSA). (See 5.3)
**Q56: C** — Returns must include T3 information. (See 5.3)
**Q57: C** — 2023 is the operational milestone. (See 5.3)
**Q58: D** — SNI = unique serial number per saleable unit. (See 5.3)
**Q59: C** — DSCSA became operationally mature post-November 2023; PTCB added to 2026 outline. (See 5.3, also 1.2)
**Q60: A** — DSCSA's primary purpose is package-level traceability to detect/quarantine illegitimate product. (See 5.3)
**Q61: A** — Class I = reasonable probability of serious adverse health consequences or death. (See 5.4)
**Q62: B** — Class II = temporary or medically reversible. (See 5.4)
**Q63: C** — Class III = not likely to cause adverse health consequences. (See 5.4)
**Q64: A** — Most recalls are voluntary, often initiated after FDA notification of concerns. (See 5.4)
**Q65: B** — FDA does not hold general mandatory recall authority for human prescription drugs; recalls are governed by 21 CFR Part 7 and remain technically voluntary. FDA can request a recall and pursue seizure or injunction if a firm refuses. Section 506C (21 U.S.C. § 356c) is the manufacturer-discontinuance notification statute, not a recall authority. Mandatory recall authority does exist for medical devices, biologics, food, infant formula, and tobacco products under separate statutes. (See 5.4)
**Q66: D** — FDA Form 3500 for healthcare-professional voluntary MedWatch reporting. (See 5.4)
**Q67: D** — FDA Form 3911 for DSCSA suspect-product reporting. (See 5.4)
**Q68: D** — Identify by NDC + lot, pull from saleable inventory immediately, quarantine. (See 5.4)
**Q69: B** — Class III generally requires stock removal but not patient notification. (See 5.4)
**Q70: D** — Reverse distributor handles returns of recalled product from pharmacies. (See 5.4)
**Q71: A** — Affected stock identified by NDC + lot + expiration. (See 5.4)
**Q72: D** — Provide accurate recall-notice-based information per pharmacy policy. (See 5.4)
**Q73: D** — Mislabeled drug with undeclared allergen is a Class I scenario. (See 5.4)
**Q74: D** — Subpotent or superpotent oral drug — reversible consequences. (See 5.4)
**Q75: A** — Pulled stock sent to reverse distributor or returned per manufacturer's recall instructions. (See 5.4)
**Q76: C** — Class I patient notification is generally required and documented. (See 5.4)
**Q77: A** — Follow the recall notice's specific routing instructions (usually reverse distributor). (See 5.4)
**Q78: A** — MedWatch (FDA Form 3500). (See 5.4)
**Q79: B** — Classes reflect health-risk severity. (See 5.4)
**Q80: B** — Class I recalls: same-day stock removal and rapid patient notification per recall instructions. (See 5.4)
**Q81: B** — HIPAA enacted 1996. (See 5.5)
**Q82: D** — Patient address (street, city, ZIP) is one of the 18 identifiers. (See 5.5)
**Q83: D** — Minimum Necessary = limit to what's needed for the purpose. (See 5.5)
**Q84: A** — TPO (Treatment, Payment, Healthcare Operations) does not require authorization. (See 5.5)
**Q85: C** — 30 days, with one 30-day extension permitted. (See 5.5)
**Q86: C** — More than 500 individuals in a state: patient + HHS + prominent media outlets, within 60 days. (See 5.5)
**Q87: B** — Deny without prior authorization or personal-representative status; follow pharmacy policy. (See 5.5)
**Q88: D** — A generic name alone, with no patient identifier, is not PHI. (See 5.5)
**Q89: B** — Misdirected fax is a potential breach requiring breach assessment under HIPAA. (See 5.5)
**Q90: B** — Refuse — disclosing PHI without authorization violates HIPAA. (See 5.5)
**Q91: D** — Per HHS Final Rule at 90 FR 24850 (June 12, 2025), codified at 45 CFR § 102.3, the per-violation maximum and annual cap for willful neglect not corrected within 30 days is $2,134,831 for 2025. (HHS publishes inflation-adjusted figures annually.) (See 5.5)
**Q92: B** — Honor the request for confidential communications under HIPAA. (See 5.5)
**Q93: D** — Covered entities + business associates. (See 5.5)
**Q94: A** — ePHI = PHI in electronic form. (See 5.5)
**Q95: C** — Properly de-identified information is no longer PHI. (See 5.5)
**Q96: C** — Patient may complain to covered entity, OCR/HHS, or both. (See 5.5)
**Q97: C** — Minimum Necessary does not apply to provider-to-provider treatment disclosures. (See 5.5)
**Q98: D** — Secure and report; potential breach. (See 5.5)
**Q99: D** — HIPAA Security Rule addresses ePHI. (See 5.5)
**Q100: D** — Combination of ZIP + birth year + small group can be individually identifiable. (See 5.5)
**Q101: A** — Prospective DUR and offer to counsel — Medicaid framework extended by states. (See 5.6)
**Q102: A** — Clinical abuse/misuse is one of the six prospective DUR screening categories OBRA '90 names. (See 5.6, 4.5)
**Q103: C** — Hatch-Waxman 1984 created the ANDA pathway. (See 5.6)
**Q104: A** — Durham-Humphrey 1951 created Rx vs OTC. (See 5.6)
**Q105: B** — Kefauver-Harris 1962 added efficacy requirement. (See 5.6)
**Q106: A** — REMS programs require registry enrollment for certain drugs. (See 5.6)
**Q107: B** — REMS medication guides are required for certain drugs. (See 5.6)
**Q108: B** — Lenalidomide (REVLIMID REMS) is a current restricted-distribution REMS drug with patient enrollment and prescriber/pharmacy certification due to teratogenicity risk. Clozapine REMS was removed effective June 13, 2025 and is no longer an active REMS program (ANC monitoring remains in labeling but is no longer REMS-enforced). (See 5.6)
**Q109: D** — iPLEDGE is isotretinoin REMS. (See 5.6)
**Q110: B** — FDCA originally enacted 1938. (See 5.6)
**Q111: D** — OBRA '90 counseling includes name/description, dosage form/route, special directions, common side effects, self-monitoring, storage, refill info, missed-dose. (See 5.6)
**Q112: C** — Omeprazole 20 mg OTC for short heartburn use; higher strengths and longer use remain Rx. (See 5.6)
**Q113: A** — PDUFA established industry user fees to fund FDA review. (See 5.6)
**Q114: A** — Orphan Drug Act: < 200,000 US patients. (See 5.6)
**Q115: A** — FDAAA 2007 (Section 505-1 of FDCA) created REMS authority. (See 5.6)
**Q116: B** — Offer and refusal documentation is important; protects in audit. (See 5.6)
**Q117: A** — CARES Act 2020 modernized OTC Monograph system. (See 5.6)
**Q118: C** — Isotretinoin (iPLEDGE) REMS: patient enrollment, prescriber certification, and documented pregnancy testing before each dispense (due to severe teratogenicity). iPLEDGE REMS was modified February 9, 2026 to reduce burden but the three-element structure remains intact. Clozapine is no longer an active REMS as of June 13, 2025. (See 5.6)
**Q119: A** — Hatch-Waxman established ANDA generic-drug approval. (See 5.6)
**Q120: D** — Strength + indication determine Rx-vs-OTC, not chemical entity. (See 5.6)
**Q121: B** — A and B are the common practitioner and hospital prefixes; M designates a mid-level practitioner. The second letter is the first letter of the prescriber's last name. (See 5.1)
**Q122: B** — The federal floor requires the buyer to be 18 or older, to sign a logbook, and limits quantity per 48-hour period; many states prohibit the sale entirely. (See 5.1)
**Q123: B** — For an emergency oral Schedule II the remainder window is 72 hours; for a written or e-prescribed Schedule II it is 30 days from the prescription date. (See 5.2) `[21 CFR § 1306.13]`
**Q124: C** — The Transaction Statement is the signed compliance attestation; Transaction Information carries the product and party data. (See 5.3)
**Q125: A** — Section 506C is the drug-shortage notification statute, not a recall provision; recalls of human prescription drugs run under 21 CFR Part 7. (See 5.4)
**Q126: A** — A conforming product may be marketed OTC without a separate FDA approval; the CARES Act of 2020 replaced monograph rulemaking with an administrative order process. (See 5.6)

\newpage
