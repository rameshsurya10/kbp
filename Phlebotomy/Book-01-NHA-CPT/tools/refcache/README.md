# Reference cache (NOT book content)

`qa/source_overlap.py` uses this directory as its DEFAULT_CORPUS: every `*.txt`
file here (recursively) is compared with every manuscript line, and a shared
run of 12+ words FAILS. An empty cache is an ERROR (the gate exits 1 with "no
.txt reference files"), never a pass. **Nothing here is built into the book, and
no sentence from these files may be copied into it.** Government sources are
paraphrased; every other source is fact-check only.

Format: one plain-text file per source, line 1 = `URL<TAB>fetched YYYY-MM-DD`.
`index.json` lists each file with title, URL, fetch date, licence/copy status
and word count.

Filled 2026-10-08 (Task 3, carrying Task 2 Step 6): 28 files (the candidate handbook added in Task 3 fix round 1). curl where the
server allowed it; CDC, HHS, HRSA and PMC pages returned 403/recaptcha to curl,
so they were read in a Playwright browser (`document.body.innerText`, or the PDF
fetched in-page and run through `pdftotext`). WHO IRIS PDF via the DSpace
bitstream API.

| File | Source | Copy status |
|---|---|---|
| osha_29cfr1910_1030.txt | OSHA Bloodborne Pathogens, 29 CFR 1910.1030 (eCFR) | US gov; paraphrase |
| publ_106_430_needlestick_act.txt | Needlestick Safety and Prevention Act, Pub. L. 106-430 (govinfo) | US gov; paraphrase |
| cdc_hand_hygiene_hcp.txt | CDC hand hygiene for healthcare workers | US gov; paraphrase |
| cdc_isolation_precautions_2007.txt | CDC/HICPAC 2007 Isolation Precautions (full) | US gov; paraphrase |
| cdc_ppe_sequence.txt | CDC PPE donning/doffing sequence | US gov; paraphrase |
| cdc_standard_precautions.txt, cdc_transmission_based_precautions.txt, cdc_core_ipc_practices.txt | CDC infection-control basics and core practices (injection/sharps safety) | US gov; paraphrase |
| cdc_ready_set_test_2024.txt | CDC "Ready? Set? Test!" 2024 (waived testing) | US gov; paraphrase |
| cdc_newborn_screening.txt, hrsa_newborn_screening_process.txt | CDC / HRSA newborn screening | US gov; paraphrase |
| hhs_hipaa_privacy_rule_summary.txt | HHS Summary of the HIPAA Privacy Rule | US gov; paraphrase |
| fda_21cfr630_10.txt | FDA 21 CFR 630.10 donor eligibility (eCFR) | US gov; paraphrase |
| joint-commission-2026-hospital-npg.txt, joint-commission-2026-hospital-npg-goals-list.txt | The Joint Commission, 2026 Hospital National Performance Goals (the NPSG chapter was retired Jan 1, 2026; two-identifier requirement carried into NPG Goal 1) | (c) TJC; fact-check only |
| medlineplus_*.txt (7) | MedlinePlus: venipuncture, heel stick, blood culture, GTT, newborn screening, drug testing, blood alcohol | encyclopedia (c) A.D.A.M.; fact-check only |
| vcu_order_of_draw_rev2_2025.txt | VCU Health Pathology Order of Draw Guide rev. 2.2025 | (c); fact-check only |
| umich_mlabs_order_of_draw.txt | Michigan Medicine MLabs order of draw | (c); fact-check only |
| who_drawing_blood_2010.txt | WHO Guidelines on Drawing Blood (2010) | (c) WHO, CC BY-NC-SA; fact-check only |
| howie_2011_bull_who_pediatric_volumes.txt | Howie 2011, Bull WHO 89:46-53 (PMC3040020) | fact-check only |
| nha_candidate_handbook_2026-10-05_REFERENCE_ONLY.txt | NHA Candidate Handbook, updated 10/05/2026 (EXAM-FACTS S2; browser fetch) | (c) ATI/NHA; REFERENCE CORPUS ONLY |
| nha_cpt_test_plan_REFERENCE_ONLY.txt | NHA CPT test plan (2024 job analysis) | (c) NHA/ATI; REFERENCE CORPUS ONLY |

Not yet cached (add when a chapter first relies on them, same format, then
re-run source_overlap): Rush lab tube guide (the order of draw already has VCU,
MLabs and WHO), any StatPearls page a chapter cites, CMS CLIA pages if used.

### Added 2026-10-08 (Task 5, Chapter 2 core knowledge)

24 more files (52 total). SEER and MedlinePlus pages by curl (HTML stripped to
text); StatPearls pages in a Playwright browser (`innerText` of the article);
NCI dictionary definitions from the NCI glossary API (the page itself renders
the definition by script).

| File | Source | Copy status |
|---|---|---|
| seer_blood_vessels.txt, seer_circulatory_pathways.txt, seer_heart_structure.txt, seer_circulation_physiology.txt | NCI SEER Training, cardiovascular module | US gov; paraphrase |
| nci_dictionary_serum.txt, nci_dictionary_plasma.txt, nci_dictionary_hemolysis.txt | NCI Dictionary of Cancer Terms | US gov; paraphrase |
| medlineplus_blood_topic.txt, medlineplus_pt_inr.txt, medlineplus_ptt.txt, medlineplus_word_parts_a.txt, medlineplus_word_parts_b.txt | MedlinePlus (NLM) health topic, lab-test and appendix pages | US gov; paraphrase |
| medlineplus_blood_typing.txt, medlineplus_rh_incompatibility.txt, medlineplus_bleeding_disorders.txt | MedlinePlus encyclopedia | (c) A.D.A.M.; fact-check only |
| statpearls_*.txt (10) | StatPearls: hemostasis, coagulation pathways, phlebotomy, upper-limb veins, cubital fossa, ABO, Rh, hematocrit, lab-test overview | CC BY-NC-ND; fact-check only |

Added 2026-10-08 (Task 6 Part A, Ch3 safety): cdc_chain_of_infection.txt (CDC archive, curl), cdc_occupational_exposure_blood.txt, cdc_hand_hygiene_hcp_expanded.txt, cdc_env_services_spills.txt (Playwright innerText/textContent), osha_factsheet_exposure_incidents.txt, osha_factsheet_hbv_vaccine.txt, osha_factsheet_bbp_standard.txt (curl + pdftotext). All US gov; paraphrase only.

### Added 2026-10-08 (Task 6 Part B, Chapter 3 HIPAA/ethics/QC/first aid/incidents)

10 files. CDC and AHA pages read in a Playwright browser (in-page `fetch` + DOMParser text); BLS tab text via `innerText`; MedlinePlus, PSNet and the AHA (hospital association) PDF by curl (pdftotext). The Red Cross first-aid page returned a maintenance error, so first-aid facts are checked against MedlinePlus and AHA instead.

| File | Source | Copy status |
|---|---|---|
| cdc_low_blood_sugar.txt, cdc_low_blood_sugar_treatment.txt, cdc_diabetic_ketoacidosis.txt | CDC diabetes pages | US gov; paraphrase |
| bls_ooh_phlebotomists.txt | BLS Occupational Outlook Handbook, Phlebotomists | US gov; paraphrase |
| aha_what_is_cpr.txt, aha_chain_of_survival.txt | American Heart Association CPR pages | (c) AHA; fact-check only |
| medlineplus_fainting.txt, medlineplus_bleeding.txt | MedlinePlus encyclopedia first aid | (c) A.D.A.M.; fact-check only |
| ahrq_psnet_reporting_events.txt | AHRQ PSNet primer, Reporting Patient Safety Events | UC Davis/AHRQ; fact-check only |
| aha_patient_care_partnership.txt | American Hospital Association, The Patient Care Partnership | (c) AHA; fact-check only |

### Added 2026-10-08 (Task 5 fix round 1)

| File | Source | Copy status |
|---|---|---|
| nationwide_childrens_blood_collection.txt | Nationwide Children's Hospital Laboratory, Blood Collection Guidelines (tourniquet 1 minute) | (c); fact-check only |
| akron_childrens_performing_venipuncture.txt | Akron Children's Hospital laboratory, Performing a Venipuncture (tourniquet 1 minute, foot/ankle last resort, hemoconcentration) | (c); fact-check only |
| medlineplus_potassium_test.txt | MedlinePlus encyclopedia, Potassium test (falsely high potassium from red-cell injury) | (c) A.D.A.M.; fact-check only |
| pmc9256478_cubital_fossa_vein_patterns.txt | Cubital fossa superficial vein patterns study (M-shaped pattern) | CC BY-NC; fact-check only |

### Added 2026-10-08 (Task 5 fix round 2)

| File | Source | Copy status |
|---|---|---|
| libretexts_jmu_hemostasis_overview.txt, libretexts_jmu_fibrinolysis.txt | LibreTexts (JMU A&P) 14.5A Overview of Hemostasis and 14.5G Fibrinolysis (figure source S25) | open textbook; fact-check only |

Added 2026-10-08 (Task 7, Ch4 patient preparation): 25 files. US gov, paraphrase only:
medlineplus_fasting_blood_test, medlineplus_therapeutic_drug_monitoring, medlineplus_urine_crystals_clean_catch,
medlineplus_sputum_culture, medlineplus_semen_analysis, medlineplus_fobt, medlineplus_cortisol_test,
medlineplus_latex_allergy (NLM lab-test/topic pages, curl), cms_icd10, cdc_nchs_icd10cm, healthcare_gov_copayment,
healthcare_gov_deductible, healthcare_gov_coinsurance, ahrq_teach_back, healthit_what_are_ehrs,
ecfr_45cfr92_201_language_access, hhs_ocr_lep. Fact-check only: uiowa_tobramycin_peak_trough,
downstate_venipuncture_policy, tmh_lab_services_manual, utoledo_phlebotomy_guidelines_2025 (hospital lab
policies, curl + pdftotext), statpearls_informed_consent, pmc4925362_informed_consent,
uta_gender_affirming_language, pmc5804645_cephalic_vein_venipuncture_anatomy (Playwright innerText). A.D.A.M. encyclopedia pages were deliberately not added
(their terms bar automated extraction); the NLM lab-test pages cover the same collection steps.

### Added 2026-10-08 (Task 6 fix round)

| File | Source | Copy status |
|---|---|---|
| niosh_97_111_sharps_containers.txt | NIOSH Pub. 97-111, Selecting, Evaluating, and Using Sharps Disposal Containers (stacks.cdc.gov/view/cdc/6386; PDF fetched in-page in a Playwright browser, curl gets 403; pdftotext) | US gov; paraphrase |

### Added 2026-10-08 (Task 9, Chapter 6 draw, capillary, complications)

9 files. curl + pdftotext or HTML-to-text, except the CDC seizure page and the
MedlinePlus page (Playwright `innerText`; curl gets 403 from CDC).

| File | Source | Copy status |
|---|---|---|
| mn_mdh_newborn_blood_specimen_procedure.txt, wv_ols_newborn_specimen_collection.txt | Minnesota MDH and West Virginia OLS newborn-screening heel-stick procedures (2.0 mm lancet tip, heel zones, warming, first drop) | US state gov; paraphrase |
| cdc_seizure_first_aid.txt | CDC, First Aid for Seizures | US gov; paraphrase |
| mainline_micro_blood_collection.txt | Main Line Health Laboratories, Micro Blood Collection (finger site, heel zones, capillary order EDTA / other additive / red) | (c); fact-check only |
| uf_health_venipuncture_procedure.txt | UF Health Pathology Laboratories, Routine Venipuncture Guidelines (tourniquet 3-4 in, labeling, two attempts) | (c); fact-check only |
| utah_webpath_phlebotomy_tutorial.txt | University of Utah WebPath phlebotomy tutorial (troubleshooting, collapsed vein, arterial blood) | (c); fact-check only |
| henry_ford_venipuncture_policy.txt | Henry Ford Health venipuncture policy (angle, nerve symptoms, bleeding > 5 min, bandage 20 min) | (c); fact-check only |
| hamad_venous_collection_complications.txt | Hamad Medical Corporation lab guide, complications (arterial pressure >= 5 min, nausea, hematoma prevention) | (c); fact-check only |
| medlineplus_bleeding_into_skin.txt | MedlinePlus encyclopedia, Bleeding into the skin (petechiae causes) | (c) A.D.A.M.; fact-check only |

**Removed 2026-10-08 (controller):** `medlineplus_heel_stick.txt` held the wrong article (URL 003406 = chorionic villus sampling); nothing cited it, so the file and its index row were deleted.
(URL ency/article/003406.htm) actually contains the MedlinePlus *Chorionic villus
sampling* article, not the heel-stick page. Nothing in the manuscript cites it.

Added 2026-10-08 (Task 11, Ch8 processing; 18 files, curl + HTML/PDF to text): osha_quickfacts_centrifuges.txt, ecfr_49cfr173_199_category_b.txt, ecfr_49cfr40_3_definitions.txt, ecfr_49cfr40_83_lab_accessioning.txt (US gov; paraphrase only); chi_health_best_specimens.txt, mlabs_test_ammonia.txt, mlabs_test_bilirubin_total.txt, mlabs_test_lactic_acid_plasma.txt, mlabs_test_cold_agglutinins.txt, mlabs_submitting_specimen.txt, uw_testguide_cryoglobulin.txt, ummc_cryoglobulin.txt, ummc_lactate.txt, ummc_ammonia.txt, utmb_bilirubin_delta.txt, akron_childrens_lactic_acid.txt, akron_childrens_ammonia.txt, bassett_bilirubin_direct.txt (lab test directories and handling guides; fact check only). PHMSA's infectious-substances guide returned 403 to curl, so shipping rests on the eCFR text of 49 CFR 173.199.
