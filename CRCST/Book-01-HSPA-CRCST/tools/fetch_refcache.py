#!/usr/bin/env python3
"""Fetch the CRCST primary-source refcache (CRCST Book 1 scaffold, 2026-11-03).

Ported from CCMA Book 1's tools/fetch_refcache.py. Conventions (Phlebotomy/SIE/CCMA):
one .txt per source, line 1 = "<URL>\tfetched YYYY-MM-DD", then the page text,
plus index.json rows {file, title, url, fetched, licence, words}. Each source
carries an `expect` regex; a fetched page that does not match it (error page,
captcha, wrong document) is NOT written and is reported.

Changes from the CCMA version:
  - Sources follow EXAM-FACTS.md section 8 (CDC/HICPAC disinfection and
    sterilization + environmental guidelines, OSHA/eCFR, FDA, EPA, CMS).
  - cdc.gov and fda.gov answer 403 to a bare User-Agent but serve normally when
    the request carries ordinary browser Accept / Accept-Language headers, so
    fetch() sends them. No bot check or CAPTCHA is bypassed.
  - REUSE: files already cached by CCMA Book 1 are copied verbatim (their own
    fetch-date line is kept) instead of being refetched.
  - REGISTER: the four HSPA PDFs in _hspa_pdfs/ (cached by hand at Gate 0) get
    index rows; the folder itself is never written to.
  - Rows already in index.json whose file this script does not produce are KEPT.

Usage (from the book dir):
    python3 tools/fetch_refcache.py tools/refcache                 # fetch every source
    python3 tools/fetch_refcache.py tools/refcache FILE_STEM ...    # refetch only these
Primary sources only; never a prep vendor, competitor, Wikipedia, AAMI/AORN
paywalled text, or HSPA's SP Technical Manual.
"""
import datetime, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from bs4 import BeautifulSoup

if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    print(__doc__); sys.exit(0)
OUT = Path(sys.argv[1])
TODAY = datetime.date.today().isoformat()
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
HEADERS = ["Accept: text/html,application/xhtml+xml,application/xml,application/pdf;q=0.9,*/*;q=0.8",
           "Accept-Language: en-US,en;q=0.9"]
GOV = "US government work (public domain); paraphrase only, never copied"
HSPA = "(c) HSPA; exam facts only, paraphrase, never copied"
ECFR = "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/"
CCMA_CACHE = Path(__file__).resolve().parents[3] / "CCMA/Book-01-NHA-CCMA/tools/refcache"
CDC = "https://www.cdc.gov/infection-control/hcp/"


def ecfr(title, section):
    return (f"https://www.ecfr.gov/current/title-{title}/section-{section}",
            f"{ECFR}title-{title}?part={section.split('.')[0]}&section={section}")


S = []
def add(file, title, url, expect, licence=GOV, fetch=None, sub="", min=120):
    S.append(dict(file=file, title=title, url=url, fetch=fetch or url, expect=expect, licence=licence, sub=sub, min=min))


# ---- 1. CDC/HICPAC Guideline for Disinfection and Sterilization (2008, updated) ----
add("cdc_ds_guideline_full_pdf", "CDC/HICPAC, Guideline for Disinfection and Sterilization in Healthcare Facilities, 2008 (full PDF, last update June 2024)",
    "https://www.cdc.gov/infection-control/media/pdfs/Guideline-Disinfection-H.pdf", r"[Ss]paulding", min=20000)
DS = "disinfection-sterilization/"
DSA = "disinfection-and-sterilization/"
for stem, path, title, ex in [
    ("index", DSA + "index.html", "Guideline overview (index)", r"[Dd]isinfection"),
    ("updates", DS + "updates.html", "Updates", r"[Uu]pdate"),
    ("executive_summary", DS + "executive-summary.html", "Executive Summary", r"[Ss]terilization"),
    ("efficacy_factors", DS + "efficacy-factors.html", "Factors Affecting the Efficacy of Disinfection and Sterilization", r"[Oo]rganic"),
    ("healthcare_equipment", DS + "healthcare-equipment.html", "Disinfection of Healthcare Equipment (endoscopes, HLD, semicritical items)", r"[Ee]ndoscop"),
    ("disinfection_methods", DS + "disinfection-methods.html", "Disinfection methods (pasteurization, UV, flushing/washer-disinfectors)", r"[Dd]isinfect"),
    ("chemical_disinfectants", DS + "chemical-disinfectants.html", "Chemical Disinfectants (alcohol, chlorine, formaldehyde, glutaraldehyde, H2O2, iodophors, OPA, peracetic acid, phenolics, quats)", r"[Gg]lutaraldehyde"),
    ("miscellaneous_inactivating", DS + "miscellaneous-inactivating-ingredients.html", "Miscellaneous Inactivating Agents", r"."),
    ("regulatory_framework", DS + "regulatory-framework-disinfectants-sterilants.html", "Regulatory Framework for Disinfectants and Sterilants (EPA/FDA/CDC roles)", r"EPA"),
    ("germicide_neutralization", DS + "germicide-neutralization.html", "Neutralization of Germicides", r"."),
    ("sterilization", DS + "sterilization.html", "Sterilization (overview)", r"[Ss]terili"),
    ("steam_sterilization", DS + "steam-sterilization.html", "Steam Sterilization", r"121"),
    ("flash_sterilization", DS + "flash-sterilization.html", "Flash Sterilization (immediate-use steam sterilization)", r"[Ff]lash|[Ii]mmediate"),
    ("low_temperature_sterilization", DS + "low-temperature-sterilization.html", "Low-Temperature Sterilization Technologies", r"[Ll]ow-temperature|[Ll]ow temperature"),
    ("ethylene_oxide", DS + "ethylene-oxide-sterilization.html", "Ethylene Oxide Sterilization", r"[Ee]thylene oxide|ETO"),
    ("h2o2_gas_plasma", DS + "hydrogen-peroxide-gas-plasma-file-name.html", "Hydrogen Peroxide Gas Plasma", r"[Pp]lasma"),
    ("peracetic_acid_sterilization", DS + "peracetic-acid-sterilization.html", "Peracetic Acid Sterilization", r"[Pp]eracetic"),
    ("microbicidal_activity_lowtemp", DS + "microbicidal-activity-low-temperature-sterilization.html", "Microbicidal Activity of Low-Temperature Sterilization Technologies", r"."),
    ("bioburden_surgical_devices", DS + "bioburden-surgical-devices.html", "Bioburden of Surgical Devices", r"."),
    ("cleaning_effect_sterilization", DS + "cleaning-effect-sterilization.html", "Effect of Cleaning on Sterilization Efficacy", r"[Cc]lean"),
    ("other_sterilization_methods", DS + "other-sterilization-methods.html", "Other Sterilization Methods (ionizing radiation, dry heat, liquid chemicals, formaldehyde, VHP, ozone)", r"[Oo]zone"),
    ("sterilizing_practices", DS + "sterilizing-practices.html", "Sterilizing Practices (monitoring, packaging, loading, storage, event-related shelf life)", r"[Bb]iological indicator"),
    ("reuse_single_use_devices", DS + "reuse-single-use-devices.html", "Reuse of Single-Use Medical Devices", r"[Ss]ingle-use|[Ss]ingle use"),
    ("conclusion", DS + "conclusion.html", "Conclusion", r"."),
    ("summary_recommendations", DS + "summary-recommendations.html", "Recommendations for Disinfection and Sterilization in Healthcare Facilities", r"[Rr]ecommend"),
    ("performance_indicators", DS + "performance-indicators.html", "Performance Indicators", r"."),
    ("glossary", DS + "glossary.html", "Glossary", r"[Bb]ioburden|[Bb]iological indicator"),
    ("tables_figure", DSA + "tables-figure.html", "Tables and Figure (list)", r"[Tt]able"),
    ("epidemiologic_evidence", DSA + "epidemiologic-evidence.html", "Table 2: Epidemiologic evidence (endoscope-associated infections)", r"."),
    ("comparison_chemicals", DSA + "comparison-chemicals.html", "Table: Comparison of chemicals used as high-level disinfectants or chemical sterilants", r"[Gg]lutaraldehyde"),
    ("ideal_disinfectant", DSA + "ideal-disinfectant.html", "Table: Properties of an ideal disinfectant", r"."),
    ("microbicidal_activity", DSA + "microbicidal-activity.html", "Table: Summary of advantages/disadvantages and microbicidal activity of chemical agents", r"."),
    ("advantages_disadvantages", DSA + "advantages-disadvantages.html", "Table: Advantages and disadvantages of commonly used disinfectants", r"."),
    ("resistance", DSA + "resistance.html", "Figure: Descending order of resistance to germicidal chemicals", r"[Pp]rion|[Ss]pore"),
    ("steam_cycle_times", DSA + "steam-sterilization-cycle-times.html", "Table: Minimum cycle times for steam sterilization cycles", r"[Gg]ravity|[Pp]revacuum"),
    ("flash_parameters", DSA + "flash-steam-sterilization-parameters.html", "Table: Examples of flash steam sterilization parameters", r"[Gg]ravity|[Pp]revacuum"),
    ("factors_affecting_sterilization", DSA + "factors-affecting-sterilization.html", "Table: Factors affecting the efficacy of sterilization", r"."),
    ("sterilization_adv_disadv", DSA + "sterilization-advantages-disadvantages.html", "Table: Advantages and disadvantages of commonly used sterilization technologies", r"[Ss]team"),
    ("ideal_low_temp", DSA + "ideal-low-temp-sterilization.html", "Table: Properties of an ideal low-temperature sterilization technology", r"."),
    ("positive_bi_management", DSA + "management-positive-indicator.html", "Table/Figure: Management of a positive biological indicator (steam)", r"[Bb]iological|[Ss]pore"),
]:
    add(f"cdc_ds_{stem}", f"CDC/HICPAC Disinfection & Sterilization Guideline: {title}", CDC + path, ex, min=60)

# ---- 2. CDC/HICPAC Guidelines for Environmental Infection Control (2003, updated) ----
add("cdc_env_guideline_full_pdf", "CDC/HICPAC, Guidelines for Environmental Infection Control in Health-Care Facilities, 2003 (full PDF, updated)",
    "https://www.cdc.gov/infection-control/media/pdfs/Guideline-Environmental-H.pdf", r"[Ss]terile", min=20000)
EC = "environmental-control/"
for stem, path, title, ex in [
    ("index", EC + "index.html", "Overview (index)", r"[Ee]nvironmental"),
    ("air", EC + "air.html", "Background: Air", r"[Vv]entilation"),
    ("appendix_b_air", EC + "appendix-b-air.html", "Appendix B: Air (ventilation tables incl. sterile processing / soiled & clean areas)", r"[Ss]oiled|[Ss]terile"),
    ("recommendations", EC + "recommendations.html", "Recommendations", r"[Rr]ecommend"),
    ("summary_recommendations", EC + "summary-recommendations.html", "Summary of Recommendations", r"[Rr]ecommend"),
    ("key_terms", EC + "key-terms.html", "Key Terms", r"."),
    ("glossary", EC + "glossary.html", "Glossary", r"."),
    ("regulated_medical_waste", EC + "regulated-medical-waste.html", "Regulated Medical Waste", r"[Ww]aste"),
    ("laundry_bedding", EC + "laundry-bedding.html", "Laundry and Bedding", r"[Ll]aundry"),
]:
    add(f"cdc_env_{stem}", f"CDC/HICPAC Environmental Infection Control Guidelines: {title}", CDC + path, ex, min=60)

# ---- 3. eCFR primary text -----------------------------------------------------
for t, sec, title, ex in [
    (29, "1910.1047", "29 CFR 1910.1047, Ethylene oxide", r"[Ee]thylene oxide"),
    (29, "1910.132", "29 CFR 1910.132, Personal protective equipment: general requirements", r"[Hh]azard assessment"),
    (29, "1910.133", "29 CFR 1910.133, Eye and face protection", r"[Ee]ye"),
    (29, "1910.138", "29 CFR 1910.138, Hand protection", r"[Hh]and"),
    (29, "1910.1048", "29 CFR 1910.1048, Formaldehyde", r"[Ff]ormaldehyde"),
    (21, "801.20", "21 CFR 801.20, Label to bear a unique device identifier", r"unique device identifier"),
    (21, "801.40", "21 CFR 801.40, Form of a unique device identifier", r"AIDC|automatic identification"),
    (21, "801.45", "21 CFR 801.45, Devices that must be directly marked with a UDI (reusable devices reprocessed)", r"reprocess"),
    (21, "830.3", "21 CFR 830.3, Definitions (UDI system)", r"[Uu]nique device identifier"),
    (21, "7.3", "21 CFR 7.3, Recalls: definitions (Class I, II, III)", r"Class I"),
    (21, "7.41", "21 CFR 7.41, Health hazard evaluation and recall classification", r"[Hh]ealth hazard"),
    (21, "803.30", "21 CFR 803.30, Medical device reporting: user facility reports", r"10 work days"),
    (21, "820.3", "21 CFR 820.3, Quality management system regulation: definitions", r"."),
    (21, "880.6885", "21 CFR 880.6885, Liquid chemical sterilants/high level disinfectants (FDA device classification)", r"[Hh]igh level disinfectant"),
    (21, "880.6880", "21 CFR 880.6880, Steam sterilizer", r"[Ss]team"),
    (21, "880.6860", "21 CFR 880.6860, Ethylene oxide gas sterilizer", r"[Ee]thylene oxide"),
    (21, "880.2800", "21 CFR 880.2800, Sterilization process indicator (biological and chemical)", r"[Ii]ndicator"),
    (21, "880.6850", "21 CFR 880.6850, Sterilization wrap", r"wrap"),
    (21, "880.6992", "21 CFR 880.6992, Medical washer-disinfector", r"[Ww]asher"),
    (42, "482.42", "42 CFR 482.42, CMS Condition of Participation: Infection prevention and control and antibiotic stewardship", r"[Ii]nfection"),
    (42, "482.51", "42 CFR 482.51, CMS Condition of Participation: Surgical services", r"[Ss]urgical"),
]:
    h, api = ecfr(t, sec)
    add(f"ecfr_{t}cfr{sec.replace('.', '_')}", title, h, r".", fetch=api, sub=ex, min=40)

# ---- 4. FDA and EPA ---------------------------------------------------------
FDA = "https://www.fda.gov/medical-devices/"
FDR = FDA + "reprocessing-reusable-medical-devices/"
for stem, url, title, ex in [
    ("fda_reprocessing_main", FDA + "products-and-medical-procedures/reprocessing-reusable-medical-devices", "FDA, Reprocessing of Reusable Medical Devices", r"[Rr]eprocess"),
    ("fda_reprocessing_what_are", FDR + "what-are-reusable-medical-devices", "FDA, What are Reusable Medical Devices?", r"[Rr]eusable"),
    ("fda_reprocessing_how", FDR + "how-are-reusable-medical-devices-reprocessed", "FDA, How are Reusable Medical Devices Reprocessed?", r"[Cc]lean"),
    ("fda_reprocessing_factors", FDR + "factors-affecting-quality-reprocessing", "FDA, Factors Affecting Quality of Reprocessing", r"[Rr]eprocess"),
    ("fda_reprocessing_hcf_info", FDR + "information-health-care-facilities-reprocessing-reusable-medical-devices", "FDA, Information for Health Care Facilities: Reprocessing Reusable Medical Devices", r"[Rr]eprocess"),
    ("fda_reprocessing_reporting", FDR + "reporting-problems-reusable-medical-devices-or-reprocessing", "FDA, Reporting Problems with Reusable Medical Devices or Reprocessing", r"MedWatch|[Rr]eport"),
    ("fda_reprocessing_aers", FDR + "information-about-automated-endoscope-reprocessors-aers-and-fdas-evaluation", "FDA, Automated Endoscope Reprocessors (AERs)", r"[Ee]ndoscope"),
    ("fda_reprocessing_duodenoscopes", FDR + "infections-associated-reprocessed-duodenoscopes", "FDA, Infections Associated with Reprocessed Duodenoscopes", r"[Dd]uodenoscope"),
    ("fda_reprocessing_guidance_landing", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/reprocessing-medical-devices-health-care-settings-validation-methods-and-labeling",
     "FDA guidance landing page, Reprocessing Medical Devices in Health Care Settings: Validation Methods and Labeling (2015, updated 2017)", r"[Rr]eprocess"),
    ("fda_reprocessing_guidance_pdf", "https://www.fda.gov/media/80265/download",
     "FDA guidance, Reprocessing Medical Devices in Health Care Settings: Validation Methods and Labeling (PDF)", r"[Cc]leaning"),
    ("fda_cleared_sterilants_hld", FDA + "reprocessing-reusable-medical-devices-information-manufacturers/fda-cleared-sterilants-and-high-level-disinfectants-general-claims-processing-reusable-medical-and",
     "FDA, FDA-Cleared Sterilants and High Level Disinfectants with General Claims for Processing Reusable Medical and Dental Devices", r"[Hh]igh [Ll]evel [Dd]isinfect"),
    ("fda_udi_system", FDA + "device-advice-comprehensive-regulatory-assistance/unique-device-identification-system-udi-system", "FDA, Unique Device Identification System (UDI System)", r"UDI"),
    ("fda_udi_basics", FDA + "unique-device-identification-system-udi-system/udi-basics", "FDA, UDI Basics", r"[Dd]evice identifier"),
    ("fda_device_recalls", FDA + "medical-device-safety/medical-device-recalls", "FDA, Medical Device Recalls", r"[Rr]ecall"),
    ("fda_what_is_recall", FDA + "medical-device-recalls/what-medical-device-recall", "FDA, What is a Medical Device Recall?", r"Class I"),
    ("epa_selected_registered_disinfectants", "https://www.epa.gov/pesticide-registration/selected-epa-registered-disinfectants",
     "EPA, Selected EPA-Registered Disinfectants (List K, etc.)", r"EPA"),
]:
    add(stem, title, url, ex, min=60)

# ---- 5. OSHA ----------------------------------------------------------------
for stem, url, title, ex in [
    ("osha_hazcom", "https://www.osha.gov/hazcom", "OSHA, Hazard Communication (overview)", r"[Ss]afety [Dd]ata [Ss]heet"),
    ("osha_3514_sds_brief", "https://www.osha.gov/sites/default/files/publications/OSHA3514.pdf", "OSHA Brief 3514, Hazard Communication Standard: Safety Data Sheets", r"[Ss]ection 1"),
    ("osha_ethylene_oxide", "https://www.osha.gov/ethylene-oxide", "OSHA, Ethylene Oxide (safety and health topic)", r"[Ee]thylene [Oo]xide"),
    ("osha_eto_factsheet", "https://www.osha.gov/sites/default/files/publications/ethylene-oxide-factsheet.pdf", "OSHA Fact Sheet, Ethylene Oxide", r"[Ee]thylene [Oo]xide"),
    ("osha_glutaraldehyde_best_practices", "https://www.osha.gov/sites/default/files/publications/glutaraldehyde.pdf", "OSHA 3258-08N, Best Practices for the Safe Use of Glutaraldehyde in Health Care", r"[Gg]lutaraldehyde"),
]:
    add(stem, title, url, ex, min=60)

# ---- Reused from CCMA Book 1's refcache (copied verbatim, original fetch date kept) ----
REUSE = [
    "cdc_ds_cleaning", "cdc_ds_definitions", "cdc_ds_methods_table1", "cdc_ds_rational_approach_spaulding",
    "cdc_chain_of_infection", "cdc_standard_precautions", "cdc_transmission_based_precautions",
    "cdc_core_ipc_practices", "cdc_isolation_precautions_2007", "cdc_ppe_sequence",
    "cdc_hand_hygiene_hcp", "cdc_hand_hygiene_hcp_expanded", "cdc_env_services_spills",
    "cdc_niosh_bloodborne_risk", "niosh_97_111_sharps_containers",
    "osha_29cfr1910_1030", "osha_29cfr1910_1200", "osha_29cfr1910_151",
    "osha_factsheet_bbp_standard", "osha_factsheet_exposure_incidents", "osha_factsheet_hbv_vaccine",
    "medlineplus_word_parts_a", "medlineplus_word_parts_b", "medlineplus_latex_allergy",
    "nist_metric_prefixes", "nist_metric_to_us", "nist_us_to_metric",
]

# ---- HSPA PDFs cached by hand at Gate 0 (registered, never rewritten) -----------
REGISTER = [
    ("_hspa_pdfs/hspa_crcst_content_outline_2023.txt", "HSPA, CRCST Exam Content Outline (Revised November 2023) [S1]",
     "https://myhspa.org/wp-content/uploads/2024/01/HSPA_CRCST_Content_Outline_2023.Revision.pdf"),
    ("_hspa_pdfs/hspa_handbook_2026_b.txt", "HSPA Certification Handbook, Revised January 2026 (68-pp. version) [S2]",
     "https://myhspa.org/wp-content/uploads/2026/08/2026-Certification-Handbook.pdf"),
    ("_hspa_pdfs/hspa_handbook_2026_a.txt", "HSPA Certification Handbook, Revised January 2026 (35-pp. variant; same CRCST text as S2)",
     "(variant of S2; source URL not recorded in EXAM-FACTS.md)"),
    ("_hspa_pdfs/hspa_crcst_application_2026.txt", "HSPA, CRCST Exam application, Revised January 2026 [S3]",
     "https://myhspa.org/wp-content/uploads/2024/02/V6_HSPA_CRCST_Application_2026.pdf"),
]


def html_text(raw: bytes) -> str:
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["script", "style", "noscript", "nav", "header", "footer", "aside", "form", "svg", "button"]):
        t.decompose()
    for img in soup.find_all("img"):   # CDC figures carry their content in long alt text
        alt = (img.get("alt") or "").strip()
        if len(alt) > 40:
            img.replace_with(f"\n[Figure text: {alt}]\n")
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
    hdr = [a for h in HEADERS for a in ("-H", h)]
    for attempt in range(4):
        if attempt:
            time.sleep(5 * attempt)
        r = subprocess.run(["curl", "-sS", "-L", "--compressed", "-m", "90", "-A", UA, *hdr,
                            "-w", "\n%{http_code} %{content_type}", url], capture_output=True)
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


def reuse_rows() -> list[dict]:
    """Copy CCMA cache files not yet present here; return their index rows."""
    ccma = {r["file"]: r for r in json.loads((CCMA_CACHE / "index.json").read_text())}
    rows = []
    for stem in REUSE:
        name = stem + ".txt"
        src, dst = CCMA_CACHE / name, OUT / name
        if not src.exists():
            print("MISS", stem, "(not in CCMA cache)"); continue
        if not dst.exists():
            shutil.copy2(src, dst)
        first = dst.read_text(encoding="utf-8").split("\n", 1)
        url, _, fetched = first[0].partition("\tfetched ")
        r = ccma.get(name, {})
        rows.append(dict(file=name, title=r.get("title", stem), url=url, fetched=fetched.strip(),
                         licence=GOV, words=len(first[1].split()) if len(first) > 1 else 0))
    return rows


def register_rows() -> list[dict]:
    rows = []
    for name, title, url in REGISTER:
        p = OUT / name
        if not p.exists():
            print("MISS", name); continue
        fetched = datetime.date.fromtimestamp(p.stat().st_mtime).isoformat()
        rows.append(dict(file=name, title=title, url=url, fetched=fetched, licence=HSPA,
                         words=len(p.read_text(encoding="utf-8", errors="replace").split())))
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    index, failed = [], []
    only = set(sys.argv[2:])
    old = {r["file"]: r for r in json.loads((OUT / "index.json").read_text())} if (OUT / "index.json").exists() else {}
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
        path.write_text(f"{s['url']}\tfetched {TODAY}\n{text}", encoding="utf-8")
        index.append(dict(file=f"{s['file']}.txt", title=s["title"], url=s["url"], fetched=TODAY,
                          licence=s["licence"], words=len(text.split())))
        print("ok  ", s["file"], len(text.split()))
    index += reuse_rows() + register_rows()
    produced = {r["file"] for r in index}
    index += [r for f, r in old.items() if f not in produced]   # hand-added rows are kept
    (OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")
    print(f"{len(index)} indexed, {len(failed)} failed this run")
    for f in failed:
        print("FAILED", *f)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
