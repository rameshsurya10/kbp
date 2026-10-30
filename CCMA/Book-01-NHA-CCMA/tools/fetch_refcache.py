#!/usr/bin/env python3
"""Fetch the CCMA primary-source refcache (CCMA Book 1 scaffold, 2026-10-28).

Ported from SIE Book 1's tools/fetch_refcache.py. Conventions (Phlebotomy/SIE):
one .txt per source, line 1 = "<URL>\tfetched YYYY-MM-DD", then the page text,
plus index.json rows {file, title, url, fetched, licence, words}. Each source
carries an `expect` regex; a fetched page that does not match it (error page,
captcha, wrong document) is NOT written and is reported.

Changes from the SIE version:
  - Sources are the CCMA tiers in CONVENTIONS.md section 4 (NHA for exam facts;
    CDC, OSHA/eCFR, CMS, HHS, FDA, NIH/MedlinePlus, DEA, USDA for content).
  - Rows already in index.json whose file this script does not produce (rows a
    writer added by hand through _pending/*.json and the controller merged) are
    KEPT. The SIE version silently dropped them on a full run.
  - ecfr.gov human URLs are recorded; the renderer API is what is fetched.

Usage (from the book dir):
    python3 tools/fetch_refcache.py tools/refcache                 # fetch every source
    python3 tools/fetch_refcache.py tools/refcache FILE_STEM ...    # refetch only these
Add a source with add(file, title, url, expect_regex, licence) and re-run with
its stem. Primary sources only (CONVENTIONS section 4); never a prep vendor,
competitor, Wikipedia, or NHA's paid practice tests.
"""
import datetime, json, re, subprocess, sys, tempfile, time
from pathlib import Path
from bs4 import BeautifulSoup

if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    print(__doc__); sys.exit(0)
OUT = Path(sys.argv[1])
TODAY = datetime.date.today().isoformat()
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"
GOV = "US government work (public domain); paraphrase only, never copied"
NHA = "(c) Assessment Technologies Institute / NHA; exam facts only, paraphrase, never copied"
NHA_REF = "(c) Assessment Technologies Institute / NHA; REFERENCE CORPUS ONLY, never transcribed"
NCBI = "(c) authors (NCBI Bookshelf / PMC); fact-check and paraphrase only, never copied"
TJC = "(c) The Joint Commission; tier-2 professional body, fact-check and paraphrase only"
ECFR = "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/"


def ecfr(title, section=None, part=None, subpart=None):
    if section:
        return (f"https://www.ecfr.gov/current/title-{title}/section-{section}",
                f"{ECFR}title-{title}?part={section.split('.')[0]}&section={section}")
    q = f"part={part}" + (f"&subpart={subpart}" if subpart else "")
    human = f"https://www.ecfr.gov/current/title-{title}/part-{part}" + (f"/subpart-{subpart}" if subpart else "")
    return human, f"{ECFR}title-{title}?{q}"


S = []
def add(file, title, url, expect, licence, fetch=None, sub="", min=120):
    S.append(dict(file=file, title=title, url=url, fetch=fetch or url, expect=expect, licence=licence, sub=sub, min=min))


# ---- NHA: exam facts (Gate 0, EXAM-FACTS.md) --------------------------------
add("_reference_only/nha_ccma_test_plan_2022", "NHA, Test Plan for the CCMA Exam (job analysis completed 2022) -- REFERENCE CORPUS ONLY",
    "https://www.nhanow.com/docs/default-source/test-plans/nha_ccma_test_plan_2022.pdf", r"150 Scored Items", NHA_REF)
add("nha_candidate_handbook_2026_10", "NHA Candidate Handbook (Updated 10/05/2026)",
    "https://www.nhanow.com/docs/default-source/test-plans/candidate_handbook.pdf?sfvrsn=523d64d7_39", r"passing\s+score\s+of\s+390|390 or higher", NHA)
add("nha_ccma_page", "NHA, Certified Clinical Medical Assistant (CCMA) certification page",
    "https://www.nhanow.com/certifications/clinical-medical-assistant", r"CCMA exam eligibility", NHA)
add("nha_news_ccma_3_0", "NHA News Center, Now Available: CCMA 3.0 Certification Exam & Study Materials (May 2023)",
    "https://info.nhanow.com/mediacenter/coming-soon-new-ccma-certification-exam-study-materials", r"January 10, 2024", NHA, min=80)
add("nha_news_cet_update_2027", "NHA News Center, Updated CET Certification Exam & Study Materials Coming in 2027/28 (Sep 2026)",
    "https://info.nhanow.com/mediacenter/updated-cet-certification-exam-study-materials-coming", r"Winter 2027/2028", NHA, min=80)
add("nha_annual_pass_rates", "NHA, Annual exam volumes and pass rates (PDF)",
    "https://www.nhanow.com/docs/default-source/annual-pass-rates/nha-annual-pass-rates.pdf", r"CCMA", NHA, min=40)

# ---- Infection control and safety (D3C) -------------------------------------
h, api = ecfr(29, section="1910.1030")
add("osha_29cfr1910_1030", "29 CFR 1910.1030, Bloodborne Pathogens", h, r".", GOV, fetch=api, sub=r"[Ee]xposure [Cc]ontrol [Pp]lan")
h, api = ecfr(29, section="1910.1200")
add("osha_29cfr1910_1200", "29 CFR 1910.1200, Hazard Communication (Safety Data Sheets)", h, r".", GOV, fetch=api, sub=r"[Ss]afety data sheet")
h, api = ecfr(29, section="1910.151")
add("osha_29cfr1910_151", "29 CFR 1910.151, Medical services and first aid (eyewash)", h, r".", GOV, fetch=api, sub=r"flushing", min=60)
add("osha_factsheet_bbp_standard", "OSHA Fact Sheet, Bloodborne Pathogen Standard",
    "https://www.osha.gov/sites/default/files/publications/bbfact01.pdf", r"[Bb]loodborne", GOV)
add("osha_factsheet_exposure_incidents", "OSHA Fact Sheet, Reporting Exposure Incidents",
    "https://www.osha.gov/sites/default/files/publications/bbfact04.pdf", r"[Ee]xposure", GOV)
add("osha_factsheet_hbv_vaccine", "OSHA Fact Sheet, Hepatitis B Vaccination",
    "https://www.osha.gov/sites/default/files/publications/bbfact05.pdf", r"[Hh]epatitis", GOV)
add("cdc_standard_precautions", "CDC, Standard Precautions for All Patient Care",
    "https://www.cdc.gov/infection-control/hcp/basics/standard-precautions.html", r"[Ss]tandard [Pp]recautions", GOV, min=80)
add("cdc_transmission_based_precautions", "CDC, Transmission-Based Precautions",
    "https://www.cdc.gov/infection-control/hcp/basics/transmission-based-precautions.html", r"[Aa]irborne", GOV)
add("cdc_core_ipc_practices", "CDC, Core Infection Prevention and Control Practices",
    "https://www.cdc.gov/infection-control/hcp/core-practices/index.html", r"[Hh]and hygiene", GOV)
add("cdc_isolation_precautions_2007", "CDC/HICPAC, 2007 Guideline for Isolation Precautions",
    "https://www.cdc.gov/infection-control/media/pdfs/Guideline-Isolation-H.pdf", r"[Ss]tandard [Pp]recautions", GOV)
add("cdc_hand_hygiene_hcp", "CDC, Clinical Safety: Hand Hygiene for Healthcare Workers",
    "https://www.cdc.gov/clean-hands/hcp/clinical-safety/index.html", r"[Aa]lcohol", GOV)
add("cdc_ppe_sequence", "CDC, Sequence for Putting On and Removing PPE (poster)",
    "https://www.cdc.gov/hai/pdfs/ppe/ppe-sequence.pdf", r"[Gg]own", GOV)
add("cdc_disinfection_sterilization_2008", "CDC/HICPAC, Guideline for Disinfection and Sterilization in Healthcare Facilities (2008, updated)",
    "https://www.cdc.gov/infection-control/media/pdfs/guideline-disinfection-h.pdf", r"[Ss]paulding", GOV)
add("cdc_chain_of_infection", "CDC, Principles of Epidemiology, Lesson 1 Section 10: Chain of Infection",
    "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section10.html", r"[Rr]eservoir", GOV)
add("cdc_env_services_spills", "CDC, Environmental Services (environmental infection control)",
    "https://www.cdc.gov/infection-control/hcp/environmental-control/environmental-services.html", r"[Dd]isinfect", GOV)
add("cdc_occupational_exposure_blood", "CDC, Occupational exposure to blood (FAQ)",
    "https://www.cdc.gov/dental-infection-control/hcp/dental-ipc-faqs/occupational-exposure.html", r"[Ee]xposure", GOV)

# ---- Immunization, TB, POCT/CLIA (D3B, D3D, D4) ------------------------------
add("cdc_child_immunization_schedule", "CDC, Child and Adolescent Immunization Schedule by Age",
    "https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html", r"[Hh]epatitis B", GOV)
add("cdc_adult_immunization_schedule", "CDC, Adult Immunization Schedule by Age",
    "https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html", r"[Ii]nfluenza", GOV)
add("cdc_vaccine_storage_handling", "CDC, Vaccine Storage and Handling Toolkit",
    "https://www.cdc.gov/vaccines/hcp/storage-handling/index.html", r"[Ss]torage", GOV, min=60)
add("cdc_vis_about", "CDC, About Vaccine Information Statements",
    "https://www.cdc.gov/vaccines/hcp/current-vis/about/index.html", r"[Vv]accine [Ii]nformation [Ss]tatement", GOV, min=80)
add("hhs_vaers_about", "HHS, Vaccine Adverse Event Reporting System (VAERS), About",
    "https://vaers.hhs.gov/about.html", r"VAERS", GOV, min=60)
add("cdc_tb_skin_test", "CDC, Clinical Testing Guidance for Tuberculosis: Tuberculin Skin Test",
    "https://www.cdc.gov/tb/hcp/testing-diagnosis/tuberculin-skin-test.html", r"48 to 72 hours|48-72", GOV)
add("cdc_ready_set_test_2024", "CDC, Ready? Set? Test! Patient Testing Is Important (waived testing booklet, 2024)",
    "https://www.cdc.gov/lab-quality/docs/waived-tests/ReadySetTest_2024_Final.pdf", r"[Ww]aived", GOV)
add("cms_clia_certificate_brochure", "CMS, How to Obtain a CLIA Certificate of Waiver",
    "https://www.cms.gov/regulations-and-guidance/legislation/clia/downloads/howobtaincertificateofwaiver.pdf", r"[Ww]aiver", GOV)
add("fda_blood_glucose_monitoring_devices", "FDA, Blood Glucose Monitoring Devices",
    "https://www.fda.gov/medical-devices/in-vitro-diagnostics/blood-glucose-monitoring-devices", r"[Gg]lucose", GOV)

# ---- Vital signs, anthropometrics, A&P, conditions (D2, D3A) -----------------
add("medlineplus_vital_signs", "MedlinePlus, Vital Signs",
    "https://medlineplus.gov/vitalsigns.html", r"[Vv]ital [Ss]igns", GOV, min=60)
add("medlineplus_blood_pressure", "MedlinePlus, Understanding your blood pressure / High blood pressure",
    "https://medlineplus.gov/highbloodpressure.html", r"[Bb]lood pressure", GOV, min=60)
add("nhlbi_high_blood_pressure", "NHLBI, High Blood Pressure: Diagnosis",
    "https://www.nhlbi.nih.gov/health/high-blood-pressure/diagnosis", r"mm ?Hg", GOV)
add("medlineplus_pulse", "MedlinePlus, Pulse", "https://medlineplus.gov/ency/article/003399.htm", r"beats per minute", GOV)
add("medlineplus_body_temperature", "MedlinePlus, Body temperature norms",
    "https://medlineplus.gov/ency/article/001982.htm", r"98\.6", GOV)
add("medlineplus_breathing_rate", "MedlinePlus, Rapid shallow breathing (tachypnea) / respiratory rate",
    "https://medlineplus.gov/ency/article/007198.htm", r"[Bb]reath", GOV, min=60)
add("medlineplus_pulse_oximetry", "MedlinePlus, Pulse oximetry",
    "https://medlineplus.gov/ency/article/003403.htm", r"[Oo]xygen", GOV, min=60)
add("cdc_adult_bmi", "CDC, Adult BMI Categories",
    "https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html", r"18\.5", GOV, min=60)
add("cdc_growth_charts", "CDC, Growth Charts (clinical growth charts)",
    "https://www.cdc.gov/growthcharts/cdc-growth-charts.htm", r"[Gg]rowth [Cc]harts", GOV, min=60)
add("medlineplus_orthostatic_hypotension", "MedlinePlus, Low blood pressure / orthostatic hypotension",
    "https://medlineplus.gov/ency/article/007278.htm", r"stand", GOV, min=80)
add("medlineplus_word_parts_a", "MedlinePlus, Appendix A: Word parts and what they mean",
    "https://medlineplus.gov/appendixa.html", r"pertaining to", GOV)
add("medlineplus_word_parts_b", "MedlinePlus, Appendix B: Some common abbreviations",
    "https://medlineplus.gov/appendixb.html", r"[Aa]bbreviation", GOV)
add("nci_seer_body_systems", "NCI SEER Training, Body Functions and Life Process / organ systems",
    "https://training.seer.cancer.gov/anatomy/body/functions.html", r"[Hh]omeostasis", GOV, min=60)
add("nci_seer_cell_structure", "NCI SEER Training, Cell Structure",
    "https://training.seer.cancer.gov/anatomy/cells_tissues_membranes/cells/structure.html", r"[Nn]ucleus|[Cc]ytoplasm", GOV, min=60)
add("nci_seer_directional_terms", "NCI SEER Training, Directional Terms",
    "https://training.seer.cancer.gov/anatomy/body/terminology.html", r"[Ss]uperior|[Pp]roximal", GOV, min=60)
add("nimh_depression", "NIMH, Depression", "https://www.nimh.nih.gov/health/topics/depression", r"[Dd]epression", GOV)
add("nimh_anxiety", "NIMH, Anxiety Disorders", "https://www.nimh.nih.gov/health/topics/anxiety-disorders", r"[Aa]nxiety", GOV)

# ---- EKG, emergencies (D3B, D3F) -------------------------------------------
add("medlineplus_ekg", "MedlinePlus, Electrocardiogram", "https://medlineplus.gov/ency/article/003868.htm", r"[Ee]lectrode", GOV)
add("medlineplus_holter", "MedlinePlus, Holter heart monitor (24h)", "https://medlineplus.gov/ency/article/003877.htm", r"[Hh]olter", GOV)
add("medlineplus_stress_test", "MedlinePlus, Exercise stress test", "https://medlineplus.gov/ency/article/003878.htm", r"[Tt]readmill", GOV)
add("nhlbi_arrhythmias", "NHLBI, Arrhythmias: Types", "https://www.nhlbi.nih.gov/health/arrhythmias/types", r"[Ff]ibrillation", GOV)
add("medlineplus_anaphylaxis", "MedlinePlus, Anaphylaxis", "https://medlineplus.gov/ency/article/000844.htm", r"[Ee]pinephrine", GOV)
add("cdc_seizure_first_aid", "CDC, First Aid for Seizures", "https://www.cdc.gov/epilepsy/first-aid-for-seizures/index.html", r"[Ss]eizure", GOV)
add("cdc_low_blood_sugar", "CDC, Low Blood Sugar (Hypoglycemia)", "https://www.cdc.gov/diabetes/about/low-blood-sugar-hypoglycemia.html", r"[Hh]ypoglycemia", GOV)
add("cdc_heat_illness", "CDC, Heat and Health: Heat-related illnesses",
    "https://www.cdc.gov/heat-health/hcp/clinical-overview/heat-related-illnesses.html", r"[Hh]eat stroke", GOV)
add("medlineplus_choking_adult", "MedlinePlus, Choking - adult or child over 1 year",
    "https://medlineplus.gov/ency/article/000049.htm", r"Heimlich|abdominal thrust", GOV)
add("medlineplus_fainting", "MedlinePlus, Fainting", "https://medlineplus.gov/ency/article/003092.htm", r"[Ff]aint", GOV)
add("medlineplus_suture_removal", "MedlinePlus, Taking care of your wound after surgery / stitches",
    "https://medlineplus.gov/ency/patientinstructions/000040.htm", r"[Ss]titches|[Ss]utures", GOV, min=80)

# ---- Pharmacology, medication administration, nutrition (D1, D3B) -----------
h, api = ecfr(21, section="1308.11")
add("ecfr_21cfr1308_11", "21 CFR 1308.11, Schedule I", h, r".", GOV, fetch=api, sub=r"[Hh]eroin")
add("niddk_celiac_eating", "NIDDK, Eating, Diet, & Nutrition for Celiac Disease",
    "https://www.niddk.nih.gov/health-information/digestive-diseases/celiac-disease/eating-diet-nutrition", r"[Gg]luten", GOV)
add("nimh_eating_disorders", "NIMH, Eating Disorders", "https://www.nimh.nih.gov/health/topics/eating-disorders", r"[Ee]ating [Dd]isorder", GOV)

# ---- Administrative, billing, coding (D5) -----------------------------------
add("cms_abn", "CMS, FFS Advance Beneficiary Notice of Noncoverage (ABN)",
    "https://www.cms.gov/medicare/forms-notices/beneficiary-notices-initiative/ffs-abn", r"ABN", GOV)
add("cms_icd10", "CMS, ICD-10 Codes", "https://www.cms.gov/medicare/coding-billing/icd-10-codes", r"ICD-10", GOV)
add("cms_hcpcs_overview", "CMS, HCPCS Level II Coding Procedures / overview",
    "https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system", r"HCPCS", GOV, min=80)
add("hhs_onc_information_blocking", "ASTP/ONC, Information Blocking (21st Century Cures Act)",
    "https://www.healthit.gov/topic/information-blocking", r"[Ii]nformation [Bb]locking", GOV, min=80)

# ---- Law and ethics (D7) ----------------------------------------------------
add("hhs_hipaa_privacy_rule_summary", "HHS OCR, Summary of the HIPAA Privacy Rule",
    "https://www.hhs.gov/hipaa/for-professionals/privacy/laws-regulations/index.html", r"[Mm]inimum [Nn]ecessary", GOV)
add("hhs_hipaa_faq_sign_in_sheets", "HHS OCR FAQ, May providers use sign-in sheets or call out names?",
    "https://www.hhs.gov/hipaa/for-professionals/faq/may-health-care-providers-use-sign-in-sheets/index.html", r"sign-in", GOV, min=60)
add("medlineplus_advance_directives", "MedlinePlus, Advance Directives", "https://medlineplus.gov/advancedirectives.html", r"[Ll]iving [Ww]ill", GOV, min=60)
add("cms_patient_rights_acp", "CMS, Advance care planning (Medicare)",
    "https://www.medicare.gov/coverage/advance-care-planning", r"[Aa]dvance", GOV, min=40)
add("ada_effective_communication", "DOJ ADA, Effective Communication", "https://www.ada.gov/resources/effective-communication/", r"[Ii]nterpreter", GOV)
add("hhs_ocr_lep", "HHS OCR, Limited English Proficiency",
    "https://www.hhs.gov/civil-rights/for-individuals/special-topics/limited-english-proficiency/index.html", r"[Ll]imited [Ee]nglish", GOV, min=80)
add("ahrq_teach_back", "AHRQ, Health Literacy Universal Precautions Toolkit, Tool 5: Teach-Back",
    "https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html", r"[Tt]each-[Bb]ack", GOV)
add("ahrq_psnet_reporting_events", "AHRQ PSNet, Reporting Patient Safety Events",
    "https://psnet.ahrq.gov/primer/reporting-patient-safety-events", r"[Ii]ncident", GOV)
add("statpearls_informed_consent", "StatPearls (NCBI Bookshelf), Informed Consent",
    "https://www.ncbi.nlm.nih.gov/books/NBK430827/", r"[Ii]nformed [Cc]onsent", NCBI)

# ---- Phlebotomy (D3E); order of draw itself is CLSI (not read, see CONVENTIONS) --
add("medlineplus_venipuncture", "MedlinePlus, Venipuncture", "https://medlineplus.gov/ency/article/003423.htm", r"[Tt]ourniquet|band", GOV)
add("statpearls_phlebotomy", "StatPearls (NCBI Bookshelf), Phlebotomy", "https://www.ncbi.nlm.nih.gov/books/NBK574569/", r"[Oo]rder of draw", NCBI)
add("medlineplus_fasting_blood_test", "MedlinePlus, Fasting for a Blood Test", "https://medlineplus.gov/lab-tests/fasting-for-a-blood-test/", r"[Ff]ast", GOV)
add("medlineplus_blood_culture", "MedlinePlus, Blood culture", "https://medlineplus.gov/ency/article/003744.htm", r"[Cc]ulture", GOV)

# ---- eCFR primary text for HIPAA, CSA prescriptions, CLIA (hhs.gov / dea.gov refuse scripted fetches) --
for t, sec, title, ex in [
    (45, "160.103", "45 CFR 160.103, Definitions (protected health information, covered entity)", r"[Pp]rotected health information"),
    (45, "164.502", "45 CFR 164.502, Uses and disclosures of PHI: general rules (minimum necessary)", r"[Mm]inimum necessary"),
    (45, "164.508", "45 CFR 164.508, Uses and disclosures for which an authorization is required", r"[Aa]uthorization"),
    (45, "164.510", "45 CFR 164.510, Uses and disclosures requiring an opportunity to agree or object", r"object"),
    (45, "164.512", "45 CFR 164.512, Uses and disclosures without authorization (public health, abuse reporting)", r"[Aa]buse"),
    (45, "164.524", "45 CFR 164.524, Access of individuals to PHI", r"30 days"),
    (45, "164.404", "45 CFR 164.404, Breach notification to individuals", r"60 calendar days"),
    (45, "164.308", "45 CFR 164.308, Security Rule administrative safeguards", r"[Ss]ecurity"),
    (21, "1306.04", "21 CFR 1306.04, Purpose of issue of prescription", r"legitimate medical purpose"),
    (21, "1306.12", "21 CFR 1306.12, Refilling prescriptions; Schedule II", r"refilling"),
    (21, "1306.22", "21 CFR 1306.22, Refilling of prescriptions; Schedules III and IV", r"six months"),
    (21, "1308.12", "21 CFR 1308.12, Schedule II", r"[Oo]xycodone|[Mm]orphine"),
    (21, "1308.13", "21 CFR 1308.13, Schedule III", r"[Ss]chedule III"),
    (21, "1308.14", "21 CFR 1308.14, Schedule IV", r"[Ss]chedule IV"),
    (21, "1308.15", "21 CFR 1308.15, Schedule V", r"[Ss]chedule V"),
    (42, "493.15", "42 CFR 493.15, Laboratories performing waived tests", r"[Ww]aived"),
    (42, "411.408", "42 CFR 411.408, Limitation on liability (advance beneficiary notice basis)", r"[Nn]otice"),
]:
    h, api = ecfr(t, section=sec)
    add(f"ecfr_{t}cfr{sec.replace('.', '_')}", title, h, r".", GOV, fetch=api, sub=ex, min=60)


def html_text(raw: bytes) -> str:
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["script", "style", "noscript", "nav", "header", "footer", "aside", "form", "svg", "button"]):
        t.decompose()
    root = soup.find("main") or soup.find("article") or soup.body or soup
    text = root.get_text("\n")
    lines = [re.sub(r"[ \t\xa0]+", " ", l).strip() for l in text.splitlines()]
    out, blank = [], 0
    for l in lines:
        if not l:
            blank += 1
            if blank == 1: out.append("")
        else:
            blank = 0; out.append(l)
    return "\n".join(out).strip() + "\n"


def fetch(url: str) -> tuple[bytes, str]:
    code = "?"
    for attempt in range(4):
        if attempt:
            time.sleep(5 * attempt)
        r = subprocess.run(["curl", "-sS", "-L", "-m", "60", "-A", UA, "-w", "\n%{http_code} %{content_type}", url],
                           capture_output=True)
        body, _, meta = r.stdout.rpartition(b"\n")
        code, _, ctype = meta.decode(errors="replace").partition(" ")
        if code == "200":
            return body, ctype
        if code not in ("429", "503"):
            break
    raise RuntimeError(f"HTTP {code}")


def to_text(body: bytes, ctype: str, url: str) -> str:
    if "pdf" in ctype or url.lower().split("?")[0].endswith(".pdf") or body[:5] == b"%PDF-":
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(body); f.flush()
            return subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True, text=True).stdout
    return html_text(body)


def main() -> int:
    index, failed = [], []
    only = set(sys.argv[2:])
    old = {r["file"]: r for r in json.loads((OUT / "index.json").read_text())} if (OUT / "index.json").exists() else {}
    produced = {s["file"] + ".txt" for s in S}
    for s in S:
        if only and s["file"] not in only:
            if s["file"] + ".txt" in old:
                index.append(old[s["file"] + ".txt"])
            continue
        try:
            body, ctype = fetch(s["fetch"])
            text = to_text(body, ctype, s["fetch"])
            if not re.search(s["expect"], text) or (s["sub"] and not re.search(s["sub"], text)):
                raise RuntimeError(f"expected /{s['sub'] or s['expect']}/ not found ({len(text.split())} words)")
            if len(text.split()) < s.get("min", 120):
                raise RuntimeError(f"only {len(text.split())} words")
        except Exception as e:  # noqa: BLE001 -- any fetch/parse failure is reported, never written
            failed.append((s["file"], s["fetch"], str(e)))
            print("FAIL", s["file"], e)
            if s["file"] + ".txt" in old:
                index.append(old[s["file"] + ".txt"])   # keep the last good copy's row
            continue
        path = OUT / f"{s['file']}.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"{s['url']}\tfetched {TODAY}\n{text}", encoding="utf-8")
        index.append(dict(file=f"{s['file']}.txt", title=s["title"], url=s["url"], fetched=TODAY,
                          licence=s["licence"], words=len(text.split())))
        print("ok  ", s["file"], len(text.split()))
    # Hand-added rows (merged from _pending/) are kept, not dropped.
    index += [r for f, r in old.items() if f not in produced]
    (OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")
    print(f"{len(index)} indexed, {len(failed)} failed this run")
    for f in failed:
        print("FAILED", *f)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
