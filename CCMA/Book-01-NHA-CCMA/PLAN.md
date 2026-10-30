# PLAN — NHA CCMA Exam Study Guide 2027 (CCMA Book 1)

Scaffolded 2026-10-28. Pen name **Leah Brennan** (shared with the NHA CPT book).
B&W interior, 8.5 x 11, US market, US spelling. Target upload **Jan 5–12, 2027**
(docs/next-book-research-2026-10-28.md §2). Exam facts: EXAM-FACTS.md (Gate 0
PASS). Rules: CONVENTIONS.md. Item contract: ITEM-FORMAT.md.

## 1. Title, counts, format

| Field | Value |
|---|---|
| Title | NHA CCMA Exam Study Guide 2027 |
| Subtitle (draft) | 900 Practice Questions, 2 Full-Length 150-Question Practice Exams and Plain-English Review for the Certified Clinical Medical Assistant Exam |
| Slug | CCMA2027 |
| Items | **900** = 600 chapter items + 2 x 150-item practice exams (`qa/domain_mix.BOOK_TOTAL`, `strip_verify.EXPECTED_TOTALS`) |
| Exams | 2 x 150 items at the exact test-plan split, 150 minutes each (the real exam is 180 items in 180 minutes = 1 min/item) |
| Interior | B&W, mirrored margins 0.875 in outside-to-gutter shift (SIE kdp_style.css: `@page :right 0.875/0.625`) |
| Page budget | ~420 pp (estimate from SIE 750 items → 328 pp with more teaching per item here); hard ceiling 480 |
| Price (placeholder) | $32.99 paperback (royalty ≈ $11.65 at 420 pp); Kindle $12.99 — **user decision** (§6) |

## 2. Item allocation (proportional to the test plan; 600 = 4 x the 150 split)

| Code | Domain | Exam items (each exam) | Chapter items | Part a / b |
|---|---|---|---|---|
| d1 | Foundational Knowledge and Basic Science | 15 | 60 (Ch2 30 + Ch3 30) | 8 / 7 |
| d2 | Anatomy and Physiology | 8 | 32 (Ch4) | 4 / 4 |
| d3a | Patient Intake and Vitals | 14 | 56 (Ch5) | 7 / 7 |
| d3b | General Patient Care | 28 | 112 (Ch6 40 + Ch7 44 + Ch8 28) | 14 / 14 |
| d3c | Infection Control and Safety | 15 | 60 (Ch9) | 7 / 8 |
| d3d | Point of Care Testing and Laboratory Procedures | 9 | 36 (Ch10) | 4 / 5 |
| d3e | Phlebotomy | 12 | 48 (Ch11) | 6 / 6 |
| d3f | EKG and Cardiovascular Testing | 6 | 24 (Ch12) | 3 / 3 |
| d4 | Patient Care Coordination and Education | 12 | 48 (Ch13) | 6 / 6 |
| d5 | Administrative Assisting | 12 | 48 (Ch14) | 6 / 6 |
| d6 | Communication and Customer Service | 12 | 48 (Ch15) | 6 / 6 |
| d7 | Medical Law and Ethics | 7 | 28 (Ch16) | 4 / 3 |
| | **Total** | **150** | **600** | **75 / 75** |

The multiplier is exactly 4 for every domain, so no rounding was needed.

## 3. Chapter plan (16 chapters + 2 exams + back matter)

Outline codes per CONVENTIONS/ITEM-FORMAT (`1A`-`1E` for Domain 1's knowledge
areas, NHA task codes elsewhere). Every teaching heading carries its code(s)
and an anchor `{#chNN-name}`; every item's TEACH anchor is in its own chapter.
Knowledge-statement ranges (k-numbers) are for writers; they never print.

| File | Ch | Title | Domain | Items | Outline codes (knowledge) | Figures |
|---|---|---|---|---|---|---|
| 00-front-matter.md | — | Title, copyright + disclaimer, how to use, study plans | — | 0 | — | — |
| 01-exam-decoded.md | 1 | The CCMA Exam Decoded | — | 0 | EXAM-FACTS only | — |
| 02-health-care-systems-terminology.md | 2 | Health Care Systems, Roles and Medical Terminology | d1 | 30 | 1A (k1-k8) ~14, 1B (k9-k13) ~16 | F1 |
| 03-pharmacology-nutrition-psychology.md | 3 | Pharmacology Basics, Nutrition and Psychology | d1 | 30 | 1C (k14-k24) ~18, 1D (k25-k28) ~6, 1E (k29-k34) ~6 | — |
| 04-anatomy-physiology-disease.md | 4 | Anatomy, Physiology and Disease | d2 | 32 | 2A (k35-k38) 16, 2B (k39-k42) 16 | — |
| 05-intake-vital-signs.md | 5 | Patient Intake and Vital Signs | d3a | 56 | 3A1-3A7 (k43-k58) | — |
| 06-exam-room-procedures.md | 6 | Exam Room, Positioning and Minor Procedures | d3b | 40 | 3B1-3B4, 3B8-3B10, 3B12-3B14 (k59-k65, k75-k80) | — |
| 07-medication-administration.md | 7 | Medication Administration and Injections | d3b | 44 | 3B5-3B7 (k66-k74) | F2, F3 |
| 08-emergencies-orders-ehr.md | 8 | Emergencies, Prescriptions, Records and Telehealth | d3b | 28 | 3B11, 3B15-3B21 (k81-k91) | — |
| 09-infection-control-safety.md | 9 | Infection Control and Safety | d3c | 60 | 3C1-3C9 (k92-k110) | F4, F5 |
| 10-poct-laboratory.md | 10 | Point-of-Care Testing and Laboratory Procedures | d3d | 36 | 3D1-3D9 (k111-k121) | — |
| 11-phlebotomy.md | 11 | Phlebotomy | d3e | 48 | 3E1-3E15 (k122-k146) | F6, F7 |
| 12-ekg.md | 12 | EKG and Cardiovascular Testing | d3f | 24 | 3F1-3F7 (k147-k157) | F8, F9 |
| 13-care-coordination-education.md | 13 | Care Coordination and Patient Education | d4 | 48 | 4A-4J (k158-k169) | — |
| 14-administrative-assisting.md | 14 | Administrative Assisting: Scheduling, Insurance, Coding and Billing | d5 | 48 | 5A-5V (k170-k192) | F10 |
| 15-communication-customer-service.md | 15 | Communication and Customer Service | d6 | 48 | 6A-6M (k193-k213) | — |
| 16-law-ethics.md | 16 | Medical Law and Ethics | d7 | 28 | 7A-7G (k214-k222) | — |
| 17-practice-exam-1.md | — | Practice Exam 1 (150 questions, 150 minutes) | all | 150 | all codes | — |
| 18-practice-exam-2.md | — | Practice Exam 2 (150 questions, 150 minutes) | all | 150 | all codes | — |
| 99-back-matter.md | — | Scoring worksheets by domain, Numbers to Know, abbreviations, glossary, figure credits, Sources | — | 0 | — | — |

### Teaching scope per chapter (sections → code)

- **Ch2 (d1):** the MA's role, scope and titles; provider and allied-health credentials (1A); licensure vs certification and maintaining it (1A); care settings and delivery models — outpatient/inpatient, PCMH, collaborative care, ACO, hospice, home health, mobile units (1A); telehealth and patient portals (1A); payment models — fee-for-service, value-based (1A); general vs specialty care, ancillary and complementary services (1A); abbreviations, acronyms, symbols and TJC's "Do Not Use" list (1B); word building — roots, prefixes, suffixes, plurals (1B); lay vs medical terms (1B); positional and directional terms, body planes (1B, F1).
- **Ch3 (d1):** drug classes and common indications (1C); controlled-substance schedules (1C, eCFR 21 CFR 1308); side vs adverse effects, indications vs contraindications (1C); metric/household measurement, conversions and dosage math (1C); dosage forms (1C); look-alike/sound-alike drugs (1C); routes (1C); pharmacokinetics (1C); rights of medication administration (1C); storage and disposal (1C); drug references and FDA's role (1C); nutrients, dietary guidelines, food labels (1D); therapeutic diets — diabetes, kidney disease, celiac (1D); vitamins and supplements (1D); eating disorders (1D); developmental stages (1E); signs of common mental-health conditions (1E); stressors, disability and chronic illness (1E); defense mechanisms (1E); end of life and grief stages (1E).
- **Ch4 (d2):** cell structure (2A); anatomical structures and positions (2A); the organ systems — structure, function, organ locations (2A); homeostasis and system interactions (2A); common diseases by system — signs, symptoms, causes (2B); diagnostic measures and treatment modalities (2B); incidence, prevalence, risk factors, comorbidities (2B); epidemics and pandemics (2B).
- **Ch5 (d3a):** clinical-setting safety and patient identification (two identifiers) (3A1, 3A2); intake — chief complaint, medical/surgical/family/social history, purpose of visit (3A3); screenings — tobacco, alcohol, HIV; mental-health and cognitive screening tools (3A3); blood pressure — manual, palpatory, electronic; cuff sizing; errors (3A4); orthostatic vital signs (3A4); pulse sites and rhythms (3A4); respirations and abnormal patterns (3A4); pulse oximetry (3A4); temperature routes and ranges (3A4); pain scales; menstrual status and LMP (3A3); factors affecting vital signs (3A7); converting units (3A5); height, weight, BMI, waist/body circumference (3A6); pediatric measurements and growth charts (3A6); documenting and reporting abnormal findings (3A7).
- **Ch6 (d3b):** preparing the exam room (3B1); sterile field and sterile technique (3B2); patient positioning and draping (3B3, 3B4); equipment and instruments for general and specialty exams (3B4); patient preparation and pre/post-procedure instructions (3B3, 3B14); suture and staple removal, suture types and sizes (3B8); eye and ear irrigation (3B9); first aid and wound care, wound-infection signs (3B10, 3B12); assisting with minor surgery (3B13); discharge instructions and plan of care (3B14).
- **Ch7 (d3b):** rights of medication administration (3B5, 3B6); nonparenteral routes — oral, sublingual/buccal, topical/transdermal, inhaled, eye and ear (3B5); parenteral (non-IV) — IM, subcutaneous, intradermal: angle, gauge, length, sites (3B6, F2, F3); dosage calculations for oral and injectable doses (3B5, 3B6); immunization schedules, requirements, registries; VIS; adverse-event reporting (VAERS) (3B6, 3B7); allergies and anaphylaxis response (3B6); storage, labeling, expiration; injection, controlled-substance, immunization and TB logs (3B7).
- **Ch8 (d3b):** recognizing and responding to emergencies — diabetic emergencies, heat illness, allergic reactions, choking, syncope, seizure (3B11); crash cart and emergency medications; CPR/BLS/AED at MA scope (3B11); prescriptions — required content, transmission by e-prescribing/phone/fax, refills, controlled-substance rules (3B15); specialty pharmacies (3B15); prior authorization for medications and DME; ordering DME (3B16); documentation and required record components (3B17); EMR/EHR functions, quality measures, alerts, population health (3B18, 3B19); CPOE (3B20); telehealth suitability and screenings (3B21).
- **Ch9 (d3c):** pathogens and microorganisms; the chain of infection (3C1, F4); transmission modes; signs of infectious disease; CDC guidance and reportable diseases (3C2); standard vs universal precautions; transmission-based precautions (3C1); PPE donning and doffing (3C3, F5); hand hygiene and alcohol-based rubs (3C4); sanitization, disinfection, order of cleaning (3C5); sterilization — autoclave, indicators, maintenance (3C6); medical vs surgical asepsis (3C7); SDS and chemical hazards (3C2); biohazard and sharps disposal (3C8); exposure control plan; post-exposure steps, eyewash (3C9); maintenance, temperature and QC logs (3C5, 3C6); controlling epidemics/pandemics (3C2).
- **Ch10 (d3d):** point-of-care testing and CLIA waived status (3D2); internal and external quality control (3D2); requisition content (3D4); nonblood specimens — clean-catch and 24-hour urine, stool/occult blood, throat and nasal swabs, sputum, wound cultures (3D1); common waived tests and in/out-of-range values (3D2, 3D3); pre- and post-analytical errors (3D9); matching, labeling, chain of custody, transport and storage (3D4, 3D5); vision tests (3D6); hearing tests (3D6); allergy testing — scratch and intradermal (3D7); spirometry and peak flow (3D8).
- **Ch11 (d3e):** blood components (3E10); verifying the order and requisition (3E2); patient preparation — fasting, medications, basal state, positioning, anxiety (3E1); special needs, witnesses, restraints, chain of custody (3E1); site selection and contraindications (3E4, F6); supplies — evacuated tube system, syringe, butterfly; needle gauges (3E3); tubes, additives, inversions, fill (3E3, tubes named in words); order of draw — venipuncture and microtubes (3E6, F7); venipuncture technique (3E5, 3E7); capillary puncture (3E8); complications and post-procedure care, bandaging (3E9); special collections — timed, drug levels, blood cultures, fasting (3E10); centrifuge, aliquot, light and temperature (3E11); labeling and matching (3E12); out-of-range and critical results (3E13); reference-lab transport (3E14); distributing results (3E15).
- **Ch12 (d3f):** patient preparation, skin prep, positioning and draping (3F1); leads and electrode placement — limb and chest (3F2, F8); performing a 12-lead EKG (3F3); waveforms, intervals and segments (3F4, F9); recognizing emergent rhythms vs artifact (3F4); artifacts and how to fix them (3F3); Holter, event monitor and stress test (3F5); signs of distress during testing (3F5); transmitting results (3F6); calibration, supplies and equipment care (3F7).
- **Ch13 (d4):** pre-visit chart review (4A); preventive care and screening timelines (4B, 4C); clinical quality measures (4A); patient education methods, learning styles, teach-back (4I, 4F); nutrition education (4F); community resources — clinical and nonclinical (4D); referrals and care coordination (4E); PCMH/team-based care roles (4G); transitions of care (4H); barriers to care (4E); adherence and follow-up (4F); telehealth education (4I); communicable-disease prevention education (4J).
- **Ch14 (d5):** scheduling systems and appointment types; triage by urgency (5A-5C); check-in/out and patient flow; superbills and encounter forms (5D, 5F); insurance eligibility, terminology, sliding scales (5E); prior authorization and precertification (5H); referrals (5P); diagnostic and procedural codes — ICD-10-CM, CPT® (AMA), HCPCS (5G, 5I); claims, billing and third-party requirements (5I, 5L); ABN (5J); denials and appeals (5M); charge reconciliation, posting, adjustments, aging reports, collections (5K); regulations — MACRA/QPP, promoting interoperability (5J); records management and retention (5N); mail and faxes (5O); calls and confirmations (5Q); data entry (5R); safety evaluations, inventory, equipment inspection logs (5S, 5T); patient portals and telehealth tech support (5U, 5V); revenue cycle overview (F10).
- **Ch15 (d6):** cultural, religious and socioeconomic considerations; gender identity and pronouns (6A); bias and stereotypes (6B); adapting communication by audience and special needs (6C, 6D); by visit type, in person vs telehealth (6E); communication cycle, therapeutic communication, active listening, questioning (6F); telephone etiquette and HIPAA on the phone (6G); written and email correspondence, business letters (6H); difficult situations, escalation, chain of command (6I); conflict management and complaint resolution; satisfaction surveys (6J); crucial conversations (6K); teamwork, coaching and feedback (6L); professionalism; incident reports and risk management (6M).
- **Ch16 (d7):** laws — HIPAA, HITECH, ACA, 21st Century Cures, Controlled Substances Act (7A); Patient's Bill of Rights (7A); informed, implied and verbal/written consent; minors (7B); codes of ethics (7C); advance directives, DNR/DNI, MOLST/POLST, POA, guardianship (7D); privacy, confidentiality and release of information; records retention and disposal (7E); criminal vs civil law, malpractice, negligence (7F); mandatory reporting and signs of abuse (7F); unbiased care (7G).

## 4. Figures (≤ 10, original code-drawn B&W SVG; numbered by first reference)

| # | File (planned) | Chapter | Content | Design notes |
|---|---|---|---|---|
| F1 | f01-body-planes-directions.svg | 2 | Anatomical position with sagittal, frontal (coronal) and transverse planes; superior/inferior, anterior/posterior, medial/lateral, proximal/distal arrows | simple outline figure; labels ≥ 7 pt |
| F2 | f02-injection-angles.svg | 7 | Skin cross-section (epidermis, dermis, subcutaneous tissue, muscle) with needles at the IM, subcutaneous and intradermal angles | angles labeled in degrees; values from the cached CDC source (high-risk row 8) |
| F3 | f03-im-injection-sites.svg | 7 | Deltoid, vastus lateralis, ventrogluteal (and dorsogluteal marked "not preferred" only if a primary source says so) | outline silhouettes with landmark labels |
| F4 | f04-chain-of-infection.svg | 9 | Six-link chain: infectious agent → reservoir → portal of exit → mode of transmission → portal of entry → susceptible host, with a break-the-chain example at each link | ring of labeled boxes; cdc_chain_of_infection |
| F5 | f05-ppe-don-doff.svg | 9 | Two numbered columns: donning order and doffing order | text-forward flow; cdc_ppe_sequence |
| F6 | f06-antecubital-veins.svg | 11 | Anterior forearm/antecubital fossa: median cubital, cephalic, basilic veins | **redrawn from scratch** (not the CPT book's SVG); statpearls_cubital_fossa |
| F7 | f07-order-of-draw.svg | 11 | Evacuated-tube order of draw as a numbered column; each tube labeled by closure name **in words** and additive | **redrawn from scratch**; no color meaning; attributed to CLSI in the caption |
| F8 | f08-ekg-electrode-placement.svg | 12 | Chest outline with V1-V6 positions and intercostal landmarks; limb electrodes RA/LA/RL/LL | high-risk row 21 (gap) |
| F9 | f09-ekg-waveform.svg | 12 | One P-QRS-T complex on grid paper with PR interval, QRS complex, ST segment, QT interval labeled | small and large boxes; no numbers until sourced |
| F10 | f10-revenue-cycle.svg | 14 | Revenue cycle loop: scheduling → registration and eligibility → encounter and coding → claim → adjudication and EOB → patient statement → collections/posting | text-forward flow |

`figures/build_svgs.py` is written in the figure task (SIE's file is the
pattern: one function per figure, viewBox width / 72 = placed inches, every SVG
validated as XML, `figures/design-widths.json` rows added with each figure).

## 5. Build sequence (recommended)

1. **Sources first:** browser-fetch the refcache gaps (§6 item 4) into
   `tools/refcache/` before the chapters that need them (Ch5, Ch7, Ch9, Ch10, Ch12).
2. **Ch2-Ch16 in parallel** (one writer per file, WRITER-BRIEF.md), each with its
   `sme/NN-file.md` ledger; blind solve per chapter.
3. **Figures F1-F10** (one agent), then placement in the chapters.
4. **Ch1 + front matter + back matter** (EXAM-FACTS only; Numbers to Know;
   glossary; `tools/domain_lookup.py --write`; `tools/build_sources.py`).
5. **Exams:** `tools/banned_targets.py --exams > exam-briefs/banned-targets-chapters.md`;
   write `exam-briefs/lanes.md`; four parallel halves (exam-briefs/EXAM-BRIEF.md);
   `tools/merge_exam.py --exam N`; `tools/fix_exam_sequence.py --apply`.
6. **Final QA:** `bash qa/run_all.sh` (with `domain_mix.py --strict`,
   `fig_order_check.py` without `--drafting`), pytest, `strip_verify.py --build`,
   publish build with `MANUSCRIPT_DIR_OVERRIDE`, `grep -c VERIFY` = 0,
   `page_split_check.py`, US-spelling grep, real-name grep, SME punch list 0 open.
7. **Cover + listing:** KDP-LISTING.md, cover (show the finished wrap to the
   user), `qa/listing_consistency.py --final`.

## 6. Open decisions for the user

1. **Price.** Research memo: shelf ceiling ≈ $30 (MED PREP $24.90–29.99; Mometrix
   $37.99 ranks #401k); suggests $29.99–32.99 B&W. Memory rule from the PSI RE
   launch: "flagship paperbacks do NOT go below $40". The scaffold uses **$32.99**
   as a placeholder. Decide before the listing.
2. **SME pass.** The research memo advises one clinical SME review (clinical
   errors are account-damaging). `sme/00-high-risk.md` seeds 25 rows for it.
3. **Subtitle wording** (draft above; counts are final by construction).
4. **Source gaps.** cdc.gov, hhs.gov, dea.gov, fda.gov (several URLs moved) and
   jointcommission.org refused scripted fetches on 2026-10-28. 40 CDC/HHS/NCBI
   pages were copied from the CPT book's refcache (dated 2026-10-08); still
   uncached: CDC immunization schedules (child, adult), vaccine storage, VIS, TB
   skin test, disinfection/sterilization guideline, adult BMI, growth charts,
   heat illness, vaccine administration (angles/sites); FDA medication guides,
   disposal, OTC/nutrition labels; NIH ODS; TJC "Do Not Use"; QPP/MACRA;
   telehealth.hhs.gov; Child Welfare mandatory reporters. Writers fetch these
   in a browser when drafting; they are never bypassed.
5. **Kindle edition** (same as SIE: DOCX upload; pandoc EPUBs have been rejected).
