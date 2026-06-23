# Batch 2 Source — USP <797> + USP <800> + NIOSH HD List + § 503A/§ 503B

**Scope:** Part 3.4 (USP <797>) + Part 3.5 (USP <800> / NIOSH) + crosswalk references in Part 4 and Part 5
**Compiled:** 2026-05-31 by sourced-research agent (Trend Researcher dispatch)
**Compliance gate:** COMPLIANCE-CHECKLIST.md §K binding — every fact-sensitive sentence in the manuscript must trace to a citation tag in this file
**Reviewer audit posture:** items marked `[UNVERIFIED — needs CPhT reviewer audit]` must be confirmed against live USP/NIOSH/FDA primary sources before publication

**Primary sources used:**
- USP General Chapter <797> Pharmaceutical Compounding — Sterile Preparations (2023 revision; official Nov 1, 2023)
- USP General Chapter <800> Hazardous Drugs — Handling in Healthcare Settings (official Dec 1, 2019; aligned with <797> 2023 revision)
- NIOSH List of Hazardous Drugs in Healthcare Settings, 2024 (DHHS/CDC Publication No. 2025-103; Federal Register Dec 20, 2024)
- FFDCA § 503A (21 U.S.C. § 353a) and § 503B (21 U.S.C. § 353b)
- FDA compounding guidance: 503A bulks list policy; 503B outsourcing facility guidance
- ASHP Guidelines on Handling Hazardous Drugs

---

## 1. USP <797> — Sterile Compounding (Part 3.4)

### 1.1 CSP Category framework (2023 revision)

The 2023 revision **replaced** the prior low/medium/high microbial-risk taxonomy with a category-based system. PTCE candidates educated on legacy materials may answer wrong if they apply the old low/medium/high framework — flag this in the Common Trap callout.

| Category | Where compounded | BUD ceiling | Sterility testing |
|---|---|---|---|
| **Category 1** | ISO Class 5 (or better) PEC, may sit in an **unclassified Segregated Compounding Area (SCA)** | ≤ 12 hr controlled room temperature; ≤ 24 hr refrigerated | Not required |
| **Category 2** | ISO Class 5 PEC inside an ISO Class 7 buffer room + ISO Class 8 ante-room (full cleanroom suite) | Up to 90 days frozen (see § 1.2 table) | Required for longest BUDs |
| **Category 3** | Cleanroom suite + stricter personnel, environmental, and quality controls | Up to **180 days** maximum | Required; passing sterility + endotoxin tests mandatory |

`[USP <797> 2023 revision, §§ 7, 8, 14]`

### 1.2 Category 2 BUD matrix (high-yield PTCE table)

| Preparation method | Sterility test passed? | Room temp BUD | Refrigerated BUD | Frozen BUD |
|---|---|---|---|---|
| Aseptically processed CSP | No | 4 days | 10 days | 45 days |
| Aseptically processed CSP | **Yes** | 30 days | 45 days | 60 days |
| Terminally sterilized CSP | No | 14 days | 28 days | 45 days |
| Terminally sterilized CSP | **Yes** | 45 days | 60 days | 90 days |

`[USP <797> §14.3, Tables 11–12 (2023 revision)]`

**Category 1 BUD (separate from Category 2 table):** ≤ 12 hr at controlled room temperature OR ≤ 24 hr refrigerated 2–8 °C. `[USP <797> §14.2]`

**Category 3 BUD:** maximum 180 days when ALL Category 3 requirements met (passing sterility test + endotoxin test + container closure integrity + extended stability data). `[USP <797> §14.4]`

### 1.3 ISO classifications

| Area | ISO Class | Function |
|---|---|---|
| PEC (LAFW, BSC, CAI, CACI) | ISO Class 5 | Direct compounding zone — DCA |
| Buffer room | ISO Class 7 | Houses PEC for Category 2 / 3 |
| Ante-room | ISO Class 8 (or ISO 7 if opens into negative-pressure buffer) | Garbing, hand hygiene, staging |
| SCA | Unclassified | Category 1 only — PEC sits inside; no buffer/ante required |

`[USP <797> §§ 4, 5]`

### 1.4 Air change rates (ACPH)

| Space | Minimum ACPH | Source |
|---|---|---|
| ISO Class 7 buffer room | 30 ACPH | `[USP <797> §4.3]` |
| ISO Class 8 ante-room | 20 ACPH | `[USP <797> §4.3]` |
| SCA (unclassified) | No HVAC ACPH minimum; PEC provides ISO 5 | `[USP <797> §4.2]` |

**Pressure differentials:** minimum 0.020 inches water column (in. w.c.) **positive** pressure between cleaner and dirtier non-HD spaces. `[USP <797> §4.3]` (HD spaces invert to negative — see § 2.3.)

### 1.5 Garbing sequence — dirty-to-clean (PTCE trap zone)

USP <797> requires garbing **in a defined order, from dirtiest to cleanest activity zone**, but does not mandate one universal sequence — facilities establish in SOP. The widely taught and ASHP-aligned sequence used as the PTCE answer model:

1. Remove outer garments, visible jewelry on hands/wrists/arms, makeup; no artificial nails or extenders
2. **Shoe covers / dedicated shoes** (one at a time, crossing the line of demarcation)
3. **Head and facial hair covers** (bouffant, beard cover if applicable)
4. **Face mask** (covering nose and mouth)
5. **Hand hygiene** — wash hands and forearms up to the elbows with soap and water (≥ 30 seconds)
6. **Non-shedding gown** (closed back, closed cuffs)
7. Enter buffer area
8. **Alcohol-based hand rub** with persistent activity, allowed to dry
9. **Sterile gloves** (donned inside the buffer area / SCA)
10. Disinfect gloves with **sterile 70% IPA** before each compounding activity

`[USP <797> §§ 3.1, 3.2]` and `[ASHP Sterile Compounding Guidelines]`

**Common trap:** Sterile gloves are the LAST item donned. Candidates who answer "gloves first" or "gloves before gown" are wrong.

### 1.6 Environmental sampling frequency

| Test | Category 1 & 2 | Category 3 |
|---|---|---|
| Viable air sampling (volumetric) | Every 6 months | Every month |
| Surface sampling | Every month | Every week |
| Gloved fingertip + thumb sampling (post-garbing competency) | Every 6 months | Every 3 months |
| Media-fill test (personnel) | Every 6 months | Every 3 months |
| Visual hand-hygiene and garbing observation | Every 6 months | Every 3 months |

`[USP <797> §§ 6.3, 7, 8]`

### 1.7 Primary Engineering Controls (PECs) — types

| PEC type | Use case |
|---|---|
| **LAFW** (Laminar Airflow Workbench) | Non-HD sterile compounding |
| **BSC** (Biological Safety Cabinet — Class II A2/B1/B2 or Class III) | HD sterile compounding (per <800>) |
| **CAI** (Compounding Aseptic Isolator) | Non-HD sterile compounding |
| **CACI** (Compounding Aseptic Containment Isolator) | HD sterile compounding (per <800>) |

`[USP <797> §4; USP <800> §5.3]`

**Trap:** PEC ≠ SEC. PEC = the cabinet (ISO 5). SEC = the room around it (ISO 7 buffer / ISO 8 ante). PTCE distractors swap these.

### 1.8 Personnel competency checkpoints

- Initial training + competency demonstration before unsupervised compounding
- Recompetency on the cadence in § 1.6
- Failure of any sampling/media-fill test = retrain + retest before resuming compounding

`[USP <797> §§ 2.3, 6.2]`

---

## 2. USP <800> — Hazardous Drug Handling (Part 3.5)

### 2.1 Definition of hazardous drug

A drug is "hazardous" if it meets any of the criteria on the NIOSH list (see § 3) — based on carcinogenicity, teratogenicity, reproductive toxicity, organ toxicity at low doses, genotoxicity, or structural/toxicity similarity to existing hazardous drugs. `[USP <800> §2]`

### 2.2 Containment Primary Engineering Controls (C-PEC)

All C-PECs used to manipulate **sterile HD** preparations must:
- Provide ISO Class 5 or better air quality
- Be **externally vented** (HEPA-filtered exhaust to outside)
- Be one of: Class II BSC Type A2 / B1 / B2, Class III BSC, or CACI

`[USP <800> §5.3]`

**Notes:**
- Class II Type B2 BSCs are typically used when volatile HDs are present.
- For nonsterile HD compounding, the C-PEC needs only to provide containment (e.g., Class I BSC or ventilated enclosure); ISO 5 not required.

### 2.3 Containment Secondary Engineering Control (C-SEC)

| Requirement | Specification |
|---|---|
| Pressure | **Negative pressure 0.01–0.03 in. w.c.** relative to adjacent areas |
| ACPH | **Minimum 12 ACPH** |
| Venting | Externally vented |
| Configuration option A (preferred) | ISO 7 buffer room + ISO 7 ante-room (or ISO 8 ante if buffer is ISO 7 negative) |
| Configuration option B | Unclassified **Containment SCA (C-SCA)** for low/medium-risk HD compounding only |

`[USP <800> §5.3]`

**Trap:** Non-HD cleanrooms are **positive** pressure (≥ +0.020 in. w.c.). HD cleanrooms are **negative** pressure (–0.01 to –0.03 in. w.c.). Pressure direction is the single most common PTCE distractor in this domain.

### 2.4 PPE requirements

| Item | Specification |
|---|---|
| Chemo-tested gloves | **ASTM D6978**-compliant; powder-free; sterile if sterile compounding; **double-gloved** for HD compounding |
| Glove change frequency | **Every 30 minutes** OR immediately if torn, punctured, or contaminated |
| Gown | Disposable, polyethylene-coated polypropylene or equivalent; closed back; long sleeves with closed cuffs; **change every 2–3 hr or per manufacturer**; immediately after spill/splash |
| Head cover, hair cover, facial hair cover | Required |
| Shoe covers | Two pairs (second pair donned upon entry to C-PEC area; remove before exit) |
| Sleeve covers | Required if gown not designed for HD work |
| Eye/face protection | Required when splash risk exists (administration, spills, working outside C-PEC) |
| Respiratory protection | NIOSH-approved **N95 minimum** for known HD exposure events; **PAPR** for spills larger than spill kit or for unknown airborne HD events |

`[USP <800> §7]`

### 2.5 Spill kit components (USP <800>-compliant)

| Category | Items |
|---|---|
| PPE | Chemotherapy gown, two pairs ASTM D6978 chemo gloves, shoe covers, face shield, N95 (or higher) respirator, hair/head cover |
| Containment | Absorbent spill pads/pillows, spill solidifier, scoop and scraper (no glass — disposable plastic) |
| Disposal | Sealable yellow/labeled chemo-waste bag, sharps container, twist ties |
| Signage | Warning signs to cordon off the spill area |

`[USP <800> §15; ASHP HD Guidelines]`

**Use rule:** Spill kit covers spills **up to the kit's stated capacity**. Larger spills require an institutional spill response team and respiratory protection (PAPR). `[USP <800> §15]`

### 2.6 Segregated Compounding Area (SCA) — HD context

A C-SCA may be used **only for low- and medium-risk** sterile HD compounding (BUDs limited per <797> Category 1 framework) and for nonsterile HD compounding. High-risk / extended-BUD HD compounding requires a full negative-pressure cleanroom suite. `[USP <800> §5.3]`

### 2.7 Medical surveillance

USP <800> directs employers to establish a medical surveillance program for personnel handling HDs. Components:
- Baseline assessment (history, physical, baseline labs)
- Periodic monitoring during employment
- **Exit examination** when employment ends
- Follow-up evaluation when HD exposure event occurs or when health changes suggest toxicity

`[USP <800> §18]`

**Trap:** Medical surveillance is required per USP <800> as part of a worker-protection program, but specific test panels are determined by the institution's hazard assessment — not prescribed in <800> itself. PTCE candidates who think <800> dictates specific blood tests are wrong.

### 2.8 Deactivation → Decontamination → Cleaning → Disinfection (four-step)

| Step | Purpose | Acceptable agents |
|---|---|---|
| 1. **Deactivation** | Chemically neutralize HD residue | EPA-registered oxidizing agents: **sodium hypochlorite (bleach)**, peroxide, peroxyacetic acid |
| 2. **Decontamination** | Physically remove inactivated residue | Alcohol, water, peroxide, or sodium hypochlorite wipes |
| 3. **Cleaning** | Remove general soil and residues | Germicidal detergent + water |
| 4. **Disinfection** | Kill microbes (sterile compounding only) | **Sterile 70% IPA** or EPA-registered disinfectant |

Steps 1–3 apply to all HD areas. Step 4 applies only to **sterile** HD compounding areas (because they must also comply with <797>). `[USP <800> §15; USP <797> §6.4]`

**Trap:** Order is **deactivate first, disinfect last**. Distractors will offer a reversed order ("disinfect, then deactivate"). Wrong.

### 2.9 Closed-System Transfer Devices (CSTD)

| Use case | <800> requirement |
|---|---|
| Compounding antineoplastic HDs | **SHOULD** be used when the dosage form allows |
| Administration of antineoplastic HDs | **MUST** be used when the dosage form allows |

`[USP <800> §13]`

**Trap:** Candidates often invert this — they answer "CSTD required for compounding" when in fact <800> requires it for **administration**. Compounding "should" use a CSTD when dosage form allows.

### 2.10 Assessment of Risk (AoR)

For HDs in **final dosage forms** that do not require manipulation other than counting or repackaging, an entity may perform an Assessment of Risk to determine alternative containment strategies and/or PPE. Antineoplastic HDs requiring any manipulation beyond counting/repackaging **cannot** be subject to AoR — full <800> controls apply. `[USP <800> §2]`

---

## 3. NIOSH List of Hazardous Drugs in Healthcare Settings, 2024

**Critical update for 2026 PTCE:** The 2024 NIOSH list (DHHS/CDC Publication 2025-103, published December 2024) **restructured the list from three tables to two tables**. Reproductive-hazard-only drugs (formerly Table 3) were merged into Table 2 with a column flag, and "antineoplastic" was removed from Table 1's title.

`[NIOSH 2024 List; Federal Register 89 FR 103674, Dec 20, 2024]`

### 3.1 Current (2024) table structure

| Table | Contents |
|---|---|
| **Table 1** | Drugs with Manufacturer's Special Handling Information (MSHI) in the package insert, OR meet NIOSH HD definition AND are NTP-classified "known human carcinogen" OR IARC group 1 / group 2A |
| **Table 2** | Drugs meeting NIOSH HD definition that are NOT in Table 1; column flag indicates if drug has reproductive/developmental hazard |
| ~~Table 3~~ | **REMOVED in 2024** — content merged into Table 2 with reproductive-hazard column |

`[NIOSH 2024 List Tables 1–2]`

**Trap (2026-specific):** Older test prep books and pre-2024 study guides still teach three tables. PTCE candidates educated on legacy materials may answer "Table 3 = reproductive hazard" — that is **wrong as of the 2024 revision**. Reproductive hazard is now a Table 2 column.

### 3.2 Common Table 1 examples (PTCE-frequency)

| Drug | Class |
|---|---|
| Cyclophosphamide | Alkylating |
| Cisplatin | Platinum |
| Carmustine | Alkylating (nitrosourea) |
| Doxorubicin | Anthracycline |
| Methotrexate | Antimetabolite (folate antagonist) |
| Fluorouracil (5-FU) | Antimetabolite (pyrimidine) |
| Vincristine | Vinca alkaloid |
| Paclitaxel | Taxane |
| Tamoxifen | SERM (hormonal antineoplastic) |
| Etoposide | Topoisomerase II inhibitor |

`[NIOSH 2024 Table 1 — partial; full list at CDC Pub 2025-103]`

### 3.3 Common Table 2 examples (PTCE-frequency)

Drugs that meet the NIOSH HD definition but are not in Table 1. Often surprise students because they appear in routine outpatient pharmacy workflow:

| Drug | Why classified HD |
|---|---|
| Warfarin | Teratogen — reproductive hazard flag |
| Carbamazepine | Reproductive/developmental hazard |
| Phenytoin | Teratogen |
| Valproic acid | Teratogen |
| Finasteride / dutasteride | Reproductive hazard (5-alpha-reductase inhibitors) |
| Spironolactone | Reproductive hazard |
| Testosterone | Reproductive hazard |
| Mycophenolate mofetil | Teratogen / immunosuppressant |
| Oxytocin | Reproductive hazard |
| Misoprostol | Abortifacient / reproductive hazard |

`[NIOSH 2024 Table 2 with reproductive-hazard column — partial; full list at CDC Pub 2025-103]`

**Trap:** Warfarin and the antiepileptics are the most-missed Table 2 items. Candidates assume "hazardous drug = chemo only." Wrong — many routine drugs are on Table 2 because of teratogenicity.

### 3.4 NIOSH definition of hazardous drug

A drug is hazardous if it has **manufacturer's special handling information (MSHI)** in the FDA-approved package insert, OR if NIOSH evaluation finds it meets criteria for:
- Carcinogenicity
- Teratogenicity / developmental toxicity
- Reproductive toxicity
- Organ toxicity at low doses
- Genotoxicity
- Structure/toxicity similarity to existing HDs

`[NIOSH 2024 List, definition section]`

### 3.5 2024 list scope changes (high-yield for 2026 PTCE)

- 25 drugs added (12 with MSHI from package insert)
- 7 drugs removed (including liraglutide and pertuzumab)
- 15 drugs moved from Table 2 to Table 1 (estrogens and estrogen combinations are notable additions to Table 1)

`[NIOSH 2024 List; Federal Register 89 FR 103674]`

---

## 4. § 503A vs § 503B — The Compounding Statutory Distinction

### 4.1 Side-by-side

| Dimension | § 503A (Traditional Compounding) | § 503B (Outsourcing Facility) |
|---|---|---|
| Statute | FFDCA § 503A; 21 U.S.C. § 353a | FFDCA § 503B; 21 U.S.C. § 353b (added by DQSA 2013) |
| Trigger | Patient-specific prescription | Office use / batch; prescription not required |
| Licensure | State-licensed pharmacy or licensed physician | **FDA-registered** outsourcing facility |
| FDA inspection | Generally for-cause only | Routine FDA inspection |
| cGMP compliance | Not required | **Required** (21 CFR Parts 210/211) |
| Reporting | State board reporting | FDA adverse event reporting; product reporting twice yearly |
| Bulk drug substances | Only those that meet USP/NF monograph, are components of FDA-approved drugs, or appear on **FDA 503A bulks list** | Only those on **FDA 503B bulks list** or on the FDA drug shortage list |
| USP compliance | Subject to USP <797>, <800> per state board | Subject to cGMP (a higher bar); USP <797> remains in scope |

`[FFDCA § 503A — 21 U.S.C. § 353a; FFDCA § 503B — 21 U.S.C. § 353b; DQSA Public Law 113-54 (2013)]`

### 4.2 What this means at the pharmacy bench

- A community / hospital pharmacy compounding a CSP for a specific patient on a specific prescription is operating under **§ 503A** — USP <797>/<800> apply, FDA generally not inspecting.
- A pharmacy compounding batch lots of CSPs for office-use distribution to hospitals or clinics (no patient-specific Rx) must register as a **§ 503B** outsourcing facility — full cGMP applies, USP <797> remains in scope as a minimum, FDA inspects.
- Both must comply with the **DEA Controlled Substances Act** when controlled substances are involved.

`[FDA Compounding and the FDA: Questions and Answers]`

### 4.3 Historical context (one-line for PTCE)

§ 503B was added by the **Drug Quality and Security Act (DQSA) of 2013**, enacted after the 2012 New England Compounding Center (NECC) meningitis outbreak. Pre-DQSA, all compounding sat under § 503A. `[DQSA — Public Law 113-54]`

---

## 5. Common PTCE Traps — USP/NIOSH Domain

| # | Trap | Wrong answer pattern | Correct answer |
|---|---|---|---|
| **T1** | Category 1 vs Category 2 BUD | "Category 1 = 30 days room temp" | Category 1 = **≤ 12 hr room temp / ≤ 24 hr refrigerated**. 30 days is Category 2 aseptically processed with sterility testing. `[USP <797> §§14.2, 14.3]` |
| **T2** | PEC vs SEC | "PEC is the room" | PEC is the **cabinet** (ISO 5 — LAFW/BSC/CAI/CACI). SEC is the **room** (ISO 7 buffer / ISO 8 ante). `[USP <797> §4]` |
| **T3** | Chemo glove change frequency | "Every shift" or "every 2 hours" | **Every 30 minutes** OR immediately if torn/punctured/contaminated. `[USP <800> §7]` |
| **T4** | CSTD requirement | "CSTD required for compounding all HDs" | CSTD **must** be used for **administration** of antineoplastic HDs when dosage form allows. For **compounding**, USP <800> says "should be used when dosage form allows" — not "must." `[USP <800> §13]` |
| **T5** | HD room pressure | "Positive pressure" | HD cleanroom = **negative pressure** (–0.01 to –0.03 in. w.c.). Non-HD cleanroom = positive pressure (≥ +0.020 in. w.c.). `[USP <800> §5.3; USP <797> §4.3]` |
| **T6** (2026-specific) | NIOSH list table count | "Table 3 = reproductive hazard" | 2024 NIOSH list has **2 tables**. Reproductive hazard is a Table 2 **column flag**, not a separate table. `[NIOSH 2024 List]` |

---

## 6. What is NOT Testable in This Domain

| Out-of-scope topic | Why |
|---|---|
| USP <795> Nonsterile Compounding | Removed from PTCE 2026 Content Outline. Do not draft questions on <795>-specific BUD math or nonsterile beyond-use dating. |
| State-specific USP enforcement variations | PTCE is national; state-specific carve-outs (e.g., California Board of Pharmacy modifications) are not testable. |
| Specific Biosafety Level (BSL) ratings | BSL 1/2/3/4 lab classifications are CDC/NIH lab-safety framework, **not** USP — not on the PTCE. |
| Engineering-control manufacturer brand names | Baker, NuAire, Esco, etc. — brand names not testable. Use generic descriptors only. |
| Specific CSTD brand names | Equashield, ChemoLock, OnGuard, ChemoClave — generic CSTD concept is testable; brand names are not. |
| Detailed cGMP regulations under § 503B | Existence of cGMP applicability is testable; the contents of 21 CFR Parts 210/211 are not. |

---

## 7. Source Citation Index (for Auditable Source Margin)

| Citation tag | Source | Specific anchor |
|---|---|---|
| `[USP <797> §3.1]` | USP <797> 2023 | Personnel preparation and garbing |
| `[USP <797> §3.2]` | USP <797> 2023 | Hand hygiene |
| `[USP <797> §4]` | USP <797> 2023 | Facilities and engineering controls |
| `[USP <797> §4.2]` | USP <797> 2023 | SCA requirements |
| `[USP <797> §4.3]` | USP <797> 2023 | Cleanroom suite, ACPH, pressure |
| `[USP <797> §6.3]` | USP <797> 2023 | Environmental monitoring |
| `[USP <797> §6.4]` | USP <797> 2023 | Cleaning and disinfecting |
| `[USP <797> §7]` | USP <797> 2023 | Introduction to BUD framework |
| `[USP <797> §14.2]` | USP <797> 2023 | Category 1 BUD |
| `[USP <797> §14.3]` | USP <797> 2023 | Category 2 BUD tables |
| `[USP <797> §14.4]` | USP <797> 2023 | Category 3 BUD (180-day max) |
| `[USP <800> §2]` | USP <800> | HD definition, Assessment of Risk |
| `[USP <800> §5.3]` | USP <800> | C-PEC and C-SEC requirements |
| `[USP <800> §7]` | USP <800> | PPE specifications |
| `[USP <800> §13]` | USP <800> | CSTD requirements |
| `[USP <800> §15]` | USP <800> | Spill control, four-step cleaning |
| `[USP <800> §18]` | USP <800> | Medical surveillance |
| `[NIOSH 2024 Table 1]` | CDC Pub 2025-103 | MSHI / NTP / IARC carcinogens |
| `[NIOSH 2024 Table 2]` | CDC Pub 2025-103 | Non-Table-1 HDs; reproductive flag column |
| `[Federal Register 89 FR 103674]` | Federal Register Dec 20, 2024 | NIOSH 2024 list publication notice |
| `[FFDCA § 503A]` | 21 U.S.C. § 353a | Traditional compounding statutory authority |
| `[FFDCA § 503B]` | 21 U.S.C. § 353b | Outsourcing facility statutory authority |
| `[DQSA Public Law 113-54]` | Drug Quality and Security Act of 2013 | Created § 503B |
| `[ASTM D6978]` | ASTM International standard | Chemotherapy-glove permeation test |
| `[ASHP HD Guidelines]` | ASHP Guidelines on Handling Hazardous Drugs | Practical implementation guidance |

---

## 8. Unverified / Reviewer-Audit Items

- `[UNVERIFIED]` Exact ACPH minimum for an HD ante-room that is the *only* ante-room serving both HD and non-HD buffer areas (configurations vary; <800> §5.3 references defer to <797> §4.3 for non-HD spaces, but compound-suite configurations are facility-design dependent).
- `[UNVERIFIED]` Whether the 2024 NIOSH list reclassified specific commonly tested drugs (e.g., methotrexate, finasteride) into different table positions vs. 2016 list. **Reviewer must spot-check** each example in §§ 3.2–3.3 against the published CDC Pub 2025-103 PDF before manuscript publication.
- `[UNVERIFIED]` Exact glove permeation contact-time threshold under ASTM D6978 (commonly cited as ≤ 240 minutes acceptable breakthrough but exact threshold is in the ASTM standard, not USP).
- `[UNVERIFIED]` Whether USP <797> 2023 requires a specific quantitative endotoxin limit for Category 3 CSPs (endotoxin testing is required; specific limit values are in <85> and depend on route/dose).
- `[UNVERIFIED]` The exact FDA-listed bulk drug substances on the 503A list as of 2026-05 (list evolves via Federal Register notices; verify against FDA's current 503A bulks list page before any reference in manuscript).
- `[UNVERIFIED]` Exact pressure-differential numeric for the ISO 7 ante-room to ISO 8 transition when ante-room is non-HD (commonly cited as ≥ 0.020 in. w.c. positive; <797> §4.3 is the authoritative anchor but exact figure text needs primary-source confirmation).

---

## 9. Notes for Drafter (Part 3.4 and Part 3.5)

- **Do not draft USP <795> content.** Confirmed out of 2026 outline.
- **Use the Category 2 BUD matrix verbatim from § 1.2 above** — this is one of the highest-frequency PTCE table-recall questions.
- **The 5 named traps in § 5** map directly to the per-sub-chapter Common Trap callout format. T1, T2, T3 → Part 3.4 (sterile compounding). T4, T5 → Part 3.5 (HD handling). T6 → either Part 3.5 or a 2026-update sidebar.
- **NIOSH 2024 restructure is the single biggest content drift since the 2016 list** — flag it as a 2026 update sidebar in Part 3.5.
- **§ 503A vs § 503B** belongs in a brief crosswalk in Part 3.4 intro AND in Part 5.6 (FDCA basics). Do not duplicate the table; reference back.
- **Drug profile cards** in Part 2.9 for any drug appearing in NIOSH Table 1 must include an HD-handling note. Crosswalk drug list against § 3.2 before Batch 4 dispatch.
