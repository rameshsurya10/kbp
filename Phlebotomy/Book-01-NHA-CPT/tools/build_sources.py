"""Generate the Sources list in manuscript/99-back-matter.md.

A source is listed only if the manuscript actually relies on it: its refcache
file name (tools/refcache/index.json "file", without .txt) must appear inside
at least one [VERIFY: ...] tag in manuscript/*.md. Rows fetched only as a
reference corpus or only for fact-checking, and never cited in a VERIFY tag,
are left out. Rows that share a URL are listed once.

Each listed row prints as "Title. URL" under a group heading (federal
regulations; federal agencies; NLM/NIH; WHO; state and local government;
accrediting and professional bodies; laboratory and hospital procedures;
reference texts and articles). DISPLAY overrides the refcache title where the
cache title carries working notes (fetch method, facts quoted, etc.) that must
not print. The block between the SOURCES:BEGIN and SOURCES:END markers is
rewritten; do not hand-edit it.

Usage:
    python3 tools/build_sources.py           # rewrite the block
    python3 tools/build_sources.py --check   # exit 1 if the block is stale
    python3 tools/build_sources.py --list    # print cited and uncited rows
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
INDEX = ROOT / "tools" / "refcache" / "index.json"
BACK = MANUSCRIPT / "99-back-matter.md"
BEGIN = "<!-- SOURCES:BEGIN -->"
END = "<!-- SOURCES:END -->"
VERIFY_RE = re.compile(r"\[VERIFY:[^\]]*\]")
# CONVENTIONS section 5: the book names no device, tube or bottle maker. A
# source hosted on a maker's own site would print the brand in its URL, so such
# rows are listed under a generic description with NO address. The same
# pattern is the publish-time brand-domain grep (qa/brand_domain_check.py).
BRAND_DOMAIN_RE = re.compile(r"biomerieux|bact-?alert|bactec|gbo\.com|greiner|bd\.com|becton", re.I)

# (heading, predicate on the refcache file stem), first match wins.
GROUPS = [
    ("Federal laws and regulations",
     lambda s: s.startswith(("osha_29cfr", "publ_", "fda_21cfr", "ecfr_"))),
    ("Federal agencies: CDC, OSHA, FDA, CMS, HHS and others",
     lambda s: s.startswith(("cdc_", "osha_", "niosh_", "fda_", "cms_", "hhs_", "hrsa_",
                             "ahrq_", "healthcare_gov_", "healthit_", "bls_"))),
    ("National Library of Medicine and National Institutes of Health",
     lambda s: s.startswith(("medlineplus_", "seer_", "nci_", "niddk_"))),
    ("World Health Organization",
     lambda s: s.startswith(("who_", "howie_"))),
    ("State and local government",
     lambda s: s.startswith(("pa_doh_", "mn_mdh_", "wv_ols_", "sdpd_"))),
    ("Accrediting and professional organizations",
     lambda s: s.startswith(("joint-commission", "aha_", "redcross_"))),
    ("Reference texts and journal articles",
     lambda s: s.startswith(("statpearls_", "pmc", "libretexts_", "uta_"))),
    ("Laboratory and hospital procedures", lambda s: True),
]

# Print titles for rows whose cache title carries working notes.
DISPLAY = {
    "bottle_maker_syringe_poster_2026": "A blood-culture bottle manufacturer's needle-and-syringe collection poster (2026)",
    "tube_maker2_order_of_draw_inversion_sheet": "A second tube manufacturer's order-of-draw and mixing flyer",
    "darwin_needle_gauge_table": "Darwin Microfluidics, Syringe Needle Gauge Table (2023)",
    "caltech_needle_gauge_chart": "California Institute of Technology, Neurotechnology Laboratory, Syringe needle gauge chart",
    "osha_29cfr1910_1030": "Occupational Safety and Health Administration, 29 CFR 1910.1030 (bloodborne pathogens)",
    "publ_106_430_needlestick_act": "Needlestick Safety and Prevention Act, Public Law 106-430",
    "fda_21cfr630_10": "FDA, 21 CFR 630.10, General donor eligibility requirements",
    "ecfr_21cfr630_15": "FDA, 21 CFR 630.15, Donor eligibility requirements specific to Whole Blood",
    "ecfr_45cfr92_201_language_access": "HHS, 45 CFR 92.201, Meaningful access for individuals with limited English proficiency",
    "ecfr_49cfr40_drug_testing": "DOT, 49 CFR Part 40, Procedures for Transportation Workplace Drug and Alcohol Testing Programs",
    "ecfr_49cfr40_3_definitions": "DOT, 49 CFR 40.3, Definitions",
    "ecfr_49cfr40_83_lab_accessioning": "DOT, 49 CFR 40.83, How laboratories process incoming specimens",
    "ecfr_49cfr173_199_category_b": "DOT, 49 CFR 173.199, Category B infectious substances",
    "cdc_hand_hygiene_hcp": "CDC, Clinical Safety: Hand Hygiene for Healthcare Workers",
    "cdc_isolation_precautions_2007": "CDC and HICPAC, 2007 Guideline for Isolation Precautions",
    "cdc_ready_set_test_2024": "CDC, Ready? Set? Test! (waived testing booklet, 2024)",
    "cdc_core_ipc_practices": "CDC, Core Infection Prevention and Control Practices",
    "cdc_chain_of_infection": "CDC, Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 1, Section 10: Chain of Infection",
    "cdc_occupational_exposure_blood": "CDC, Best Practices for Occupational Exposure to Blood",
    "cdc_env_services_spills": "CDC and HICPAC, Guidelines for Environmental Infection Control: Environmental Services",
    "cdc_low_blood_sugar_treatment": "CDC, Treatment of Low Blood Sugar (Hypoglycemia)",
    "cdc_nchs_icd10cm": "CDC, National Center for Health Statistics, ICD-10-CM",
    "cdc_covid_clinical_specimen_guidelines": "CDC, Guidelines for Collecting and Handling of Clinical Specimens for COVID-19 Testing",
    "osha_factsheet_exposure_incidents": "OSHA Fact Sheet, Bloodborne Pathogen Exposure Incidents",
    "osha_factsheet_hbv_vaccine": "OSHA Fact Sheet, Hepatitis B Vaccination Protection",
    "osha_interp_2002_06_12_tube_holders": "OSHA, Standard Interpretation of June 12, 2002, on reuse of blood tube holders",
    "osha_quickfacts_centrifuges": "OSHA QuickFacts, Laboratory Safety: Centrifuges",
    "niosh_97_111_sharps_containers": "NIOSH Publication 97-111, Selecting, Evaluating, and Using Sharps Disposal Containers",
    "cms_icd10": "CMS, ICD-10 Codes",
    "cms_clia_certificate_brochure": "CMS, How to Obtain a CLIA Certificate of Waiver",
    "fda_home_pregnancy_tests": "FDA, Home Use Tests: Pregnancy",
    "fda_blood_glucose_monitoring_devices": "FDA, Blood Glucose Monitoring Devices",
    "hhs_ocr_lep": "HHS Office for Civil Rights, Limited English Proficiency",
    "ahrq_psnet_reporting_events": "AHRQ Patient Safety Network, Reporting Patient Safety Events (primer)",
    "ahrq_teach_back": "AHRQ, Health Literacy Universal Precautions Toolkit, Tool 5: Teach-Back",
    "healthcare_gov_copayment": "HealthCare.gov Glossary, Copayment",
    "healthcare_gov_deductible": "HealthCare.gov Glossary, Deductible",
    "healthcare_gov_coinsurance": "HealthCare.gov Glossary, Coinsurance",
    "healthit_what_are_ehrs": "HealthIT.gov, What are electronic health records (EHRs)?",
    "bls_ooh_phlebotomists": "U.S. Bureau of Labor Statistics, Occupational Outlook Handbook: Phlebotomists",
    "niddk_diabetes_tests_diagnosis": "NIDDK, Diabetes Tests and Diagnosis",
    "nci_dictionary_serum": "National Cancer Institute, NCI Dictionary of Cancer Terms: serum",
    "nci_dictionary_plasma": "National Cancer Institute, NCI Dictionary of Cancer Terms: plasma",
    "nci_dictionary_hemolysis": "National Cancer Institute, NCI Dictionary of Cancer Terms: hemolysis",
    "seer_blood_vessels": "National Cancer Institute, SEER Training: Classification and Structure of Blood Vessels",
    "seer_circulatory_pathways": "National Cancer Institute, SEER Training: Circulatory Pathways",
    "seer_circulation_physiology": "National Cancer Institute, SEER Training: Physiology of Circulation",
    "medlineplus_blood_topic": "MedlinePlus, Blood (health topic)",
    "medlineplus_blood_typing": "MedlinePlus Medical Encyclopedia, Blood typing",
    "medlineplus_rh_incompatibility": "MedlinePlus Medical Encyclopedia, Rh incompatibility",
    "medlineplus_bleeding_disorders": "MedlinePlus Medical Encyclopedia, Bleeding disorders",
    "medlineplus_pt_inr": "MedlinePlus Lab Tests, Prothrombin Time Test and INR",
    "medlineplus_ptt": "MedlinePlus Lab Tests, Partial Thromboplastin Time (PTT) Test",
    "medlineplus_word_parts_a": "MedlinePlus, Appendix A: Word parts and what they mean",
    "medlineplus_fainting": "MedlinePlus Medical Encyclopedia, Fainting",
    "medlineplus_bleeding": "MedlinePlus Medical Encyclopedia, Bleeding",
    "medlineplus_potassium_test": "MedlinePlus Medical Encyclopedia, Potassium test",
    "medlineplus_fasting_blood_test": "MedlinePlus Lab Tests, Fasting for a Blood Test",
    "medlineplus_therapeutic_drug_monitoring": "MedlinePlus Lab Tests, Therapeutic Drug Monitoring",
    "medlineplus_urine_crystals_clean_catch": "MedlinePlus Lab Tests, Crystals in Urine",
    "medlineplus_sputum_culture": "MedlinePlus Lab Tests, Sputum Culture",
    "medlineplus_semen_analysis": "MedlinePlus Lab Tests, Semen Analysis",
    "medlineplus_fobt": "MedlinePlus Lab Tests, Fecal Occult Blood Test",
    "medlineplus_cortisol_test": "MedlinePlus Lab Tests, Cortisol Test",
    "medlineplus_latex_allergy": "MedlinePlus, Latex Allergy (health topic)",
    "medlineplus_throat_swab_culture": "MedlinePlus Medical Encyclopedia, Throat swab culture",
    "medlineplus_nasopharyngeal_culture": "MedlinePlus Medical Encyclopedia, Nasopharyngeal culture",
    "medlineplus_bleeding_into_skin": "MedlinePlus Medical Encyclopedia, Bleeding into the skin",
    "who_drawing_blood_2010": "World Health Organization, WHO Guidelines on Drawing Blood: Best Practices in Phlebotomy (2010)",
    "howie_2011_bull_who_pediatric_volumes": "Howie SRC, Blood sample volumes in child health research: review of safe limits, Bulletin of the World Health Organization 2011;89:46-53",
    "pa_doh_throat_swab_culture": "Pennsylvania Department of Health, How to Collect a Throat Swab for Culture",
    "pa_doh_wound_culture": "Pennsylvania Department of Health, How to Collect a Wound Culture",
    "mn_mdh_newborn_blood_specimen_procedure": "Minnesota Department of Health, Newborn Screening Blood Specimen Collection and Handling Procedure",
    "wv_ols_newborn_specimen_collection": "West Virginia Office of Laboratory Services, Blood Collection on Filter Paper for Newborn Screening",
    "sdpd_crime_lab_alcohol_manual_2025": "San Diego Police Department Crime Laboratory, Alcohol Manual (2025)",
    "joint-commission-2026-hospital-npg": "The Joint Commission, National Performance Goals (2026), Hospital Program",
    "joint-commission-2026-hospital-npg-goals-list": "The Joint Commission, National Performance Goals (2026), hospital goal list",
    "aha_what_is_cpr": "American Heart Association, What Is CPR",
    "aha_chain_of_survival": "American Heart Association, Chain of Survival",
    "aha_patient_care_partnership": "American Hospital Association, The Patient Care Partnership",
    "redcross_donor_eligibility": "American Red Cross, Eligibility Requirements",
    "statpearls_hemostasis": "StatPearls, Physiology, Hemostasis (NBK545263)",
    "statpearls_coagulation_pathways": "StatPearls, Physiology, Coagulation Pathways (NBK482253)",
    "statpearls_phlebotomy": "StatPearls, Phlebotomy (NBK574569)",
    "statpearls_upper_limb_veins": "StatPearls, Anatomy, Shoulder and Upper Limb, Veins (NBK546676)",
    "statpearls_cubital_fossa": "StatPearls, Anatomy, Shoulder and Upper Limb, Cubital Fossa (NBK551674)",
    "statpearls_abo_blood_group": "StatPearls, ABO Blood Group System (NBK580518)",
    "statpearls_lab_test_overview": "StatPearls, Overview on Ordering and Evaluation of Laboratory Tests (NBK570615)",
    "statpearls_hematocrit": "StatPearls, Hematocrit (NBK542276)",
    "statpearls_informed_consent": "StatPearls, Informed Consent (NBK430827)",
    "pmc9256478_cubital_fossa_vein_patterns": "Patterns of superficial veins in the cubital fossa (PubMed Central PMC9256478)",
    "pmc4925362_informed_consent": "Krishnan and Kasthuri, Informed Consent, Medical Journal Armed Forces India (PubMed Central PMC4925362)",
    "pmc5804645_cephalic_vein_venipuncture_anatomy": "Clinical anatomy of the cephalic vein for safe performance of venipuncture (PubMed Central PMC5804645)",
    "pmc8047790_order_of_draw_potassium": "Order of draw of blood samples affect potassium results without K-EDTA contamination, Biochemia Medica 2021 (PubMed Central PMC8047790)",
    "libretexts_jmu_hemostasis_overview": "LibreTexts, James Madison University A&P: Overview of Hemostasis",
    "libretexts_jmu_fibrinolysis": "LibreTexts, James Madison University A&P: Fibrinolysis",
    "uta_gender_affirming_language": "University of Texas at Arlington, Respecting Patient Pronouns and Using Gender-Affirming Language",
    "vcu_order_of_draw_rev2_2025": "VCU Health Pathology, Order of Draw Guide (rev. 2025)",
    "umich_mlabs_order_of_draw": "Michigan Medicine Laboratories (MLabs), Order of draw for multiple tube collections",
    "mlabs_test_ammonia": "Michigan Medicine Laboratories (MLabs), test directory: Ammonia",
    "mlabs_test_bilirubin_total": "Michigan Medicine Laboratories (MLabs), test directory: Bilirubin, Total",
    "mlabs_test_lactic_acid_plasma": "Michigan Medicine Laboratories (MLabs), test directory: Lactic Acid, Plasma",
    "mlabs_test_cold_agglutinins": "Michigan Medicine Laboratories (MLabs), test directory: Cold Agglutinins",
    "mlabs_submitting_specimen": "Michigan Medicine Laboratories (MLabs), Submitting a Specimen",
    "nationwide_childrens_blood_collection": "Nationwide Children's Hospital Laboratory Services, Blood Collection Guidelines",
    "akron_childrens_performing_venipuncture": "Akron Children's Hospital Laboratory, Performing a Venipuncture",
    "akron_childrens_blood_culture": "Akron Children's Hospital Laboratory, Blood Culture",
    "akron_childrens_lactic_acid": "Akron Children's Hospital Laboratory, test directory: Lactic Acid",
    "akron_childrens_ammonia": "Akron Children's Hospital Laboratory, test directory: Ammonia",
    "uiowa_tobramycin_peak_trough": "University of Iowa Health Care, Pathology Laboratory Services Handbook: Tobramycin",
    "downstate_venipuncture_policy": "SUNY Downstate University Hospital, Policy VEN-1, Venipuncture",
    "downstate_ven2_venipuncture": "SUNY Downstate Laboratory Services, VEN-2, Venipuncture procedure",
    "tmh_lab_services_manual": "Tallahassee Memorial HealthCare, Laboratory Services Manual",
    "utoledo_phlebotomy_guidelines_2025": "University of Toledo Medical Center, Policy 3364-107-109, Phlebotomy Guidelines",
    "tube_maker_order_of_draw_sheet": "Texas Department of State Health Services Laboratory, order-of-draw and tube-mixing sheet (2010)",
    "quest_specimen_collection_tubes": "Quest Diagnostics, Specimen Collection Tubes",
    "conway_order_of_draw": "Conway Medical Center, LAB-SPC-04.02, Order of Draw for Blood Collections",
    "arup_hemostasis_specimen_collection": "ARUP Laboratories, Hemostasis/Thrombosis Specimen Collection and Handling",
    "caromont_specimen_collection": "CaroMont Health Laboratory, Specimen Collection and Preparation",
    "acl_blood_culture_preparation_2023": "ACL Laboratories, Blood Culture Collection and Preparation (2023)",
    "brant_blood_culture": "Brant Community Healthcare System, Blood Culture",
    "labcorp_gtt_101200": "Labcorp, test 101200: Glucose Tolerance Test, Two-hour",
    "labcorp_2h_postprandial_002022": "Labcorp, test 002022: Glucose, Two-hour Postprandial",
    "childrensmn_max_phlebotomy_volumes": "Children's Minnesota Laboratory, Appropriate Maximum Phlebotomy Volumes",
    "childrensmn_throat_culture": "Children's Minnesota Laboratory, Throat Culture, Routine",
    "childrensmn_ethyl_alcohol": "Children's Minnesota Laboratory, Alcohol, Ethyl",
    "chi_health_best_specimens": "CHI Health Laboratory, Best Specimens for the Laboratory",
    "uw_testguide_cryoglobulin": "UW Medicine Laboratory Test Guide, Cryoglobulins",
    "ummc_cryoglobulin": "University of Mississippi Medical Center Lab Services, Cryoglobulin",
    "ummc_lactate": "University of Mississippi Medical Center Lab Services, Lactate (Lactic Acid)",
    "ummc_ammonia": "University of Mississippi Medical Center Lab Services, Ammonia",
    "utmb_bilirubin_delta": "UTMB Laboratory Services, test directory: Bilirubin (Delta)",
    "bassett_bilirubin_direct": "Bassett Healthcare Network, laboratory testing directory: Bilirubin, Direct",
    "mainline_micro_blood_collection": "Main Line Health Laboratories, Micro Blood Collection",
    "uf_health_venipuncture_procedure": "UF Health Pathology Laboratories, Routine Venipuncture Guidelines",
    "utah_webpath_phlebotomy_tutorial": "University of Utah, WebPath Phlebotomy Tutorial",
    "henry_ford_venipuncture_policy": "Henry Ford Health, Lab User's Guide: Venipuncture and Arterial Puncture Policy",
    "hamad_venous_collection_complications": "Hamad Medical Corporation Lab Guide, Adult Venous Blood Collection: Complications",
}


def cited_text() -> str:
    tags = []
    for md in sorted(MANUSCRIPT.glob("*.md")):
        tags += VERIFY_RE.findall(md.read_text(encoding="utf-8"))
    return "\n".join(tags)


def clean_url(url: str) -> str:
    return url.split()[0]          # drop "(PDF: ...)" style notes after the address


def cited_rows() -> tuple[list[dict], list[dict]]:
    tags = cited_text()
    cited, uncited, seen = [], [], set()
    for row in json.loads(INDEX.read_text(encoding="utf-8")):
        stem = row["file"].removesuffix(".txt")
        if not re.search(rf"(?<![\w-]){re.escape(stem)}(?![\w-])", tags):
            uncited.append(row)
            continue
        url = clean_url(row["url"])
        if url in seen:
            continue
        seen.add(url)
        cited.append({"stem": stem, "title": DISPLAY.get(stem, row["title"]), "url": url})
    return cited, uncited


def group_of(stem: str) -> str:
    return next(name for name, test in GROUPS if test(stem))


def build_block() -> str:
    cited, _ = cited_rows()
    lines = [BEGIN, ""]
    for name, _test in GROUPS:
        rows = sorted((r for r in cited if group_of(r["stem"]) == name), key=lambda r: r["title"].lower())
        if not rows:
            continue
        lines += [f"#### {name}", ""]
        lines += [f"- {r['title']}." if BRAND_DOMAIN_RE.search(r["url"]) else f"- {r['title']}. <{r['url']}>"
                  for r in rows]
        lines.append("")
    lines.append(END)
    return "\n".join(lines)


def main() -> int:
    if "--list" in sys.argv:
        cited, uncited = cited_rows()
        print(f"cited ({len(cited)}):")
        for r in cited:
            print(f"  [{group_of(r['stem'])}] {r['title']}")
        print(f"not cited in any VERIFY tag ({len(uncited)}):")
        for r in uncited:
            print(f"  {r['file']}")
        return 0
    text = BACK.read_text(encoding="utf-8")
    start, stop = text.index(BEGIN), text.index(END) + len(END)
    new = text[:start] + build_block() + text[stop:]
    if "--check" in sys.argv:
        stale = new != text
        print("sources: STALE" if stale else "sources: up to date")
        return 1 if stale else 0
    BACK.write_text(new, encoding="utf-8")
    print(f"sources: wrote {len(cited_rows()[0])} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
