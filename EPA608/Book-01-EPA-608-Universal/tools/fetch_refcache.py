#!/usr/bin/env python3
"""Fetch the EPA 608 primary-source refcache (EPA608 Book 1 scaffold, 2026-11-12).

Conventions carried from CRCST/CCMA: one .txt per source, line 1 =
"<URL>\tfetched YYYY-MM-DD", then the page text; index.json holds one row per
file {id, file, title, url, fetched, status, licence, words}. `id` is a stable
row number (R001, R002, ...): a file keeps the id it already has in index.json,
and a new file gets the next unused number, so ids never shift. Writers cite
the FILE name in [VERIFY: file (section)] tags; the id is for tables
(KEY-FACTS.md, GAPS.md).

Access policy (EPA608 brief, 2026-11-12):
  - Requests identify themselves honestly (USER_AGENT below). No browser
    impersonation, no alternate headers on retry, no mirrors of a blocked page.
  - A 401/403/429, a bot-check / "unblock" page, or a page that does not match
    the source's `expect` regex is NOT written: the row is kept in index.json
    with status "GAP: <reason>" and the same reason goes to stdout so GAPS.md
    can record it. The script never retries a blocked URL another way.

Usage (from the book dir):
    python3 tools/fetch_refcache.py tools/refcache                 # fetch every source
    python3 tools/fetch_refcache.py tools/refcache FILE_STEM ...    # refetch only these
Primary sources only (US regulation text, EPA, OSHA, NIOSH, DOT/PHMSA); never a
prep vendor, competitor, Wikipedia, or paywalled ASHRAE/AHRI/UL text.
"""
import datetime
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from bs4 import BeautifulSoup

USER_AGENT = "kbp-refcache/1.0 (study-guide source cache; honest client)"
TIMEOUT = 60
PAUSE = 1.0          # seconds between requests (polite)
GOV = "US government work (public domain); paraphrase only, never copied"
LII = "US regulation text via Cornell LII (public domain text; LII formatting); paraphrase only"
BOT = re.compile(r"(?i)captcha|are you a robot|unblock|access denied|request rejected|bot (?:check|detection)|"
                 r"verify you are human|enable javascript and cookies")

EPA = "https://www.epa.gov/"
S608 = EPA + "section608/"
HFC = EPA + "hfcs/"
SNAP = EPA + "snap/"
OZ = EPA + "ozone-layer-protection/"
LIIS = "https://www.law.cornell.edu/cfr/text/"

SOURCES: list[dict] = []


def add(file, title, url, expect=r".", licence=GOV, min_words=60):
    SOURCES.append(dict(file=file, title=title, url=url, expect=expect, licence=licence, min_words=min_words))


# ---- 1. EPA Section 608 program pages ------------------------------------------------------
for stem, path, title, ex in [
    ("epa608_home", "", "EPA, Section 608 of the Clean Air Act: Stationary Refrigeration and Air Conditioning (program home)", r"608"),
    ("epa608_tech_cert_requirements", "section-608-technician-certification-requirements", "EPA, Section 608 Technician Certification Requirements", r"[Tt]ype I"),
    ("epa608_test_topics", "test-topics", "EPA, Section 608 Test Topics", r"[Cc]ore"),
    ("epa608_tech_cert", "section-608-technician-certification-0", "EPA, Section 608 Technician Certification", r"[Cc]ertif"),
    ("epa608_cert_programs", "certification-programs-section-608-technicians", "EPA, Certification Programs for Section 608 Technicians", r"[Cc]ertif"),
    ("epa608_qa_certified", "epas-refrigerant-management-program-questions-and-answers-section-608-certified",
     "EPA, Refrigerant Management Program: Questions and Answers for Section 608 Certified Technicians", r"[Tt]echnician"),
    ("epa608_lost_card", "steps-replacing-lost-section-608-technician-certification-card", "EPA, Steps for Replacing a Lost Section 608 Technician Certification Card", r"[Cc]ard"),
    ("epa608_leak_repair", "stationary-refrigeration-leak-repair-requirements", "EPA, Stationary Refrigeration Leak Repair Requirements", r"leak rate"),
    ("epa608_service_practices", "stationary-refrigeration-service-practice-requirements", "EPA, Stationary Refrigeration Service Practice Requirements (evacuation, recovery equipment)", r"[Ee]vacuat"),
    ("epa608_venting", "stationary-refrigeration-prohibition-venting-refrigerants", "EPA, Stationary Refrigeration: Prohibition on Venting Refrigerants", r"[Vv]ent"),
    ("epa608_reclamation", "stationary-refrigeration-refrigerant-reclamation-requirements", "EPA, Stationary Refrigeration Refrigerant Reclamation Requirements", r"[Rr]eclaim"),
    ("epa608_safe_disposal", "stationary-refrigeration-safe-disposal-requirements", "EPA, Stationary Refrigeration Safe Disposal Requirements", r"[Dd]isposal"),
    ("epa608_sales_restriction", "refrigerant-sales-restriction", "EPA, Refrigerant Sales Restriction", r"[Ss]ale"),
    ("epa608_recordkeeping", "recordkeeping-and-reporting-requirements-stationary-refrigeration", "EPA, Recordkeeping and Reporting Requirements for Stationary Refrigeration", r"[Rr]ecord"),
    ("epa608_recovery_equipment_cert", "refrigerant-recovery-and-recycling-equipment-certification", "EPA, Refrigerant Recovery and Recycling Equipment Certification", r"[Rr]ecovery"),
    ("epa608_recover_recycle_reclaim", "recovering-recycling-and-reclaiming-refrigerants", "EPA, Recovering, Recycling and Reclaiming Refrigerants", r"[Rr]eclaim"),
    ("epa608_certified_reclaimers", "epa-certified-refrigerant-reclaimers", "EPA, EPA-Certified Refrigerant Reclaimers", r"[Rr]eclaim"),
    ("epa608_appliance_disposal", "appliance-disposal", "EPA, Appliance Disposal (Section 608)", r"[Dd]isposal"),
    ("epa608_managing_equipment", "managing-refrigeration-and-ac-equipment", "EPA, Managing Refrigeration and AC Equipment", r"."),
    ("epa608_equipment_owners", "stationary-equipment-owners", "EPA, Section 608 information for stationary equipment owners", r"."),
    ("epa608_regulatory_updates", "regulatory-updates-section-608-refrigerant-management-regulations", "EPA, Regulatory Updates to the Section 608 Refrigerant Management Regulations", r"20(16|18|20)"),
    ("epa608_section_608_caa", "section-608-clean-air-act", "EPA, Section 608 of the Clean Air Act (statute summary)", r"608"),
    ("epa608_608_vs_609", "overlap-between-section-608-and-section-609", "EPA, Overlap Between Section 608 and Section 609", r"609"),
    ("epa608_industrial_process_guide", "industrial-process-refrigeration-compliance-guide", "EPA, Industrial Process Refrigeration Compliance Guide", r"[Ii]ndustrial"),
    ("epa608_technician_resources", "resources-stationary-refrigeration-and-air-conditioning-equipment-technicians", "EPA, Resources for Stationary Refrigeration and Air Conditioning Equipment Technicians", r"."),
]:
    add(stem, title, S608 + path, ex)

# 2016 rule fact sheets (PDF) -- the technician sheet summarizes the 2016 update.
add("epa608_factsheet_technicians_2016", "EPA, Revised Section 608 Rule Fact Sheet: Technicians (2016, PDF)",
    "https://www.epa.gov/sites/default/files/2016-09/documents/608_fact_sheet_technicians_0.pdf", r"[Tt]echnician")
add("epa608_factsheet_appliance_disposal_2016", "EPA, Revised Section 608 Rule Fact Sheet: Appliance Disposal (2016, PDF)",
    "https://www.epa.gov/sites/default/files/2016-09/documents/608_fact_sheet_appliance_disposal_1.pdf", r"[Dd]isposal")
add("epa608_factsheet_supermarkets_2016", "EPA, Revised Section 608 Rule Fact Sheet: Supermarkets and Property Managers (2016, PDF)",
    "https://www.epa.gov/sites/default/files/2016-09/documents/608_fact_sheet_supermarkets_property_managers_0.pdf", r"[Ll]eak")
add("epa608_factsheet_distributors_2016", "EPA, Revised Section 608 Rule Fact Sheet: Distributors and Wholesalers (2016, PDF)",
    "https://www.epa.gov/sites/default/files/2016-09/documents/608_fact_sheet_distributors_and_wholesalers_0.pdf", r"[Ss]ale")

# ---- 2. AIM Act: HFC management (2024 Emissions Reduction and Reclamation rule) ---------------
for stem, path, title, ex in [
    ("hfc_aim_background", "background-hfcs-and-aim-act", "EPA, Background on HFCs and the AIM Act", r"AIM"),
    ("hfc_managing_use_reuse", "managing-use-and-reuse-hfcs-and-substitutes", "EPA, Managing Use and Reuse of HFCs and Substitutes", r"HFC"),
    ("hfc_regulatory_actions_err", "regulatory-actions-managing-hfc-use-and-reuse", "EPA, Regulatory Actions: Managing HFC Use and Reuse (Emissions Reduction and Reclamation rule)", r"[Rr]eclam"),
    ("hfc_resources_err", "resources-managing-hfc-use-and-reuse", "EPA, Resources: Managing HFC Use and Reuse", r"[Ff]act [Ss]heet"),
    ("hfc_technology_transitions", "technology-transitions", "EPA, Technology Transitions (HFC restrictions by sector)", r"[Tt]echnology"),
    ("hfc_regulatory_actions_tt", "regulatory-actions-technology-transitions", "EPA, Regulatory Actions: Technology Transitions", r"[Tt]echnology"),
    ("hfc_tt_restrictions_by_sector", "technology-transitions-hfc-restrictions-sector", "EPA, Technology Transitions HFC Restrictions by Sector", r"GWP|[Gg]lobal warming"),
    ("hfc_frequent_questions", "frequent-questions-phasedown-hydrofluorocarbons", "EPA, Frequent Questions on the Phasedown of Hydrofluorocarbons", r"HFC"),
]:
    add(stem, title, HFC + path, ex)
for stem, url, title, ex in [
    ("hfc_err_fact_sheet_2024", "https://www.epa.gov/system/files/documents/2024-09/err-fact-sheet.pdf",
     "EPA, Emissions Reduction and Reclamation Final Rule fact sheet (Sept 2024, PDF)", r"[Ll]eak"),
    ("hfc_err_fact_sheet_2025", "https://www.epa.gov/system/files/documents/2025-10/err-fact-sheet.pdf",
     "EPA, Emissions Reduction and Reclamation rule fact sheet (Oct 2025, PDF)", r"[Ll]eak|[Rr]eclaim"),
    ("hfc_err_fact_sheet_leak_repair_2026", "https://www.epa.gov/system/files/documents/2026-01/er-r-fact-sheet-leak-repair-2026-01-13_1.pdf",
     "EPA, ER&R rule fact sheet: Leak Repair (Jan 13 2026, PDF)", r"[Ll]eak"),
    ("hfc_err_fact_sheet_ald_2026", "https://www.epa.gov/system/files/documents/2026-01/er-r-fact-sheet-ald-2026-01-13.pdf",
     "EPA, ER&R rule fact sheet: Automatic Leak Detection (Jan 13 2026, PDF)", r"[Ll]eak"),
    ("hfc_err_fact_sheet_reclaim_2026", "https://www.epa.gov/system/files/documents/2026-01/er-r-fact-sheet-reclaim-2026-01-13.pdf",
     "EPA, ER&R rule fact sheet: Reclaimed Refrigerant (Jan 13 2026, PDF)", r"[Rr]eclaim"),
    ("hfc_high_level_refrigerant_fact_sheet_2026", "https://www.epa.gov/system/files/documents/2026-05/high-level-refrigerant-fact-sheet.pdf",
     "EPA, High-level refrigerant fact sheet (May 2026 reconsideration, PDF)", r"."),
    ("hfc_tt_final_rule_fact_sheet_2026", "https://www.epa.gov/system/files/documents/2026-05/technology-transitions-final-rule-fact-sheet-updated-may-2026.pdf",
     "EPA, Technology Transitions final rule fact sheet (updated May 2026, PDF)", r"."),
]:
    add(stem, title, url, ex)
add("fr_2024_21967_err_final_rule", "Federal Register 89 FR 82682 (Oct 11 2024), Phasedown of HFCs: Management of Certain HFCs and Substitutes under the AIM Act (ER&R final rule)",
    "https://www.federalregister.gov/documents/2024/10/11/2024-21967/phasedown-of-hydrofluorocarbons-management-of-certain-hydrofluorocarbons-and-substitutes-under-the",
    r"[Ll]eak", min_words=500)
add("fr_2026_10388_reconsideration", "Federal Register document 2026-10388 (May 2026), linked from EPA's Managing HFC Use and Reuse regulatory actions page",
    "https://www.federalregister.gov/d/2026-10388", r"HFC|hydrofluorocarbon", min_words=200)

# ---- 3. SNAP (A2L / A3 substitutes, refrigerant safety) -----------------------------------------
for stem, path, title, ex in [
    ("snap_refrigeration_ac", "substitutes-refrigeration-and-air-conditioning", "EPA SNAP, Substitutes in Refrigeration and Air Conditioning", r"[Ss]ubstitute"),
    ("snap_refrigerant_safety", "refrigerant-safety", "EPA SNAP, Refrigerant Safety", r"[Ff]lammab|[Tt]oxic"),
    ("snap_residential_ac_heat_pumps", "substitutes-residential-and-light-commercial-air-conditioning-and-heat-pumps", "EPA SNAP, Substitutes in Residential and Light Commercial AC and Heat Pumps", r"R-32|R-454B|HFC-32"),
    ("snap_household_refrigerators", "substitutes-household-refrigerators-and-freezers", "EPA SNAP, Substitutes in Household Refrigerators and Freezers", r"[Ii]sobutane|R-600a"),
    ("snap_chillers", "substitutes-chillers", "EPA SNAP, Substitutes in Chillers", r"[Cc]hiller"),
    ("snap_blend_compositions", "compositions-refrigerant-blends", "EPA SNAP, Compositions of Refrigerant Blends", r"R-4\d\d"),
    ("snap_unacceptable_refrigerants", "unacceptable-substitute-refrigerants", "EPA SNAP, Unacceptable Substitute Refrigerants", r"[Uu]nacceptable"),
    ("snap_r22a_safety_qa", "questions-and-answers-about-r-22a-safety", "EPA SNAP, Questions and Answers about R-22a Safety", r"22a"),
    ("snap_ten_questions", "ten-questions-ask-you-purchase-alternative-refrigerant", "EPA SNAP, Ten Questions to Ask Before You Purchase an Alternative Refrigerant", r"."),
    ("snap_program_overview", "snap-program-overview", "EPA SNAP, Program Overview", r"SNAP"),
]:
    add(stem, title, SNAP + path, ex)

# ---- 4. Ozone layer and ODS phaseout ----------------------------------------------------------
for stem, url, title, ex in [
    ("oz_basic_science", OZ + "basic-ozone-layer-science", "EPA, Basic Ozone Layer Science", r"[Ss]tratosph"),
    ("oz_ods", OZ + "ozone-depleting-substances", "EPA, Ozone-Depleting Substances (ODP/GWP lists)", r"ODP"),
    ("oz_health_effects", OZ + "health-and-environmental-effects-ozone-layer-depletion", "EPA, Health and Environmental Effects of Ozone Layer Depletion", r"UV|[Uu]ltraviolet"),
    ("oz_international_actions", OZ + "international-actions-protect-ozone-layer", "EPA, International Actions to Protect the Ozone Layer (Montreal Protocol)", r"Montreal"),
    ("oz_title_vi", OZ + "ozone-protection-under-title-vi-clean-air-act", "EPA, Ozone Protection under Title VI of the Clean Air Act", r"Title VI"),
    ("oz_enforcement_title_vi", OZ + "enforcement-actions-under-title-vi-clean-air-act", "EPA, Enforcement Actions under Title VI of the Clean Air Act", r"[Ee]nforce"),
    ("oz_current_state", OZ + "current-state-ozone-layer", "EPA, Current State of the Ozone Layer", r"[Oo]zone"),
    ("ods_phaseout_home", EPA + "ods-phaseout", "EPA, Phaseout of Ozone-Depleting Substances (ODS)", r"[Pp]haseout"),
    ("ods_phaseout_under_caa", EPA + "ods-phaseout/phaseout-ods-under-clean-air-act", "EPA, Phaseout of ODS under the Clean Air Act (class I / class II schedules)", r"HCFC"),
    ("ods_equipment_owners", EPA + "ods-phaseout/equipment-owners-operators-and-consumers", "EPA, ODS phaseout: equipment owners, operators and consumers (R-22)", r"R-22|HCFC-22"),
    ("ods_phaseout_class_i", EPA + "ods-phaseout/phaseout-class-i-ozone-depleting-substances", "EPA, Phaseout of Class I Ozone-Depleting Substances (schedule)", r"199[46]"),
    ("ods_phaseout_class_ii", EPA + "ods-phaseout/phaseout-class-ii-ozone-depleting-substances", "EPA, Phaseout of Class II Ozone-Depleting Substances (HCFC schedule)", r"20[123]0"),
    ("ods_technicians_faq", EPA + "ods-phaseout/technicians-and-contractors-frequent-questions", "EPA, HCFC phaseout: Technicians and Contractors Frequent Questions", r"HCFC"),
    ("ods_hcfc_123", EPA + "ods-phaseout/us-management-hcfc-123", "EPA, U.S. Management of HCFC-123", r"123"),
    ("ods_residential_ac_hcfc22", EPA + "ods-phaseout/residential-air-conditioning-and-phaseout-hcfc-22-what-you-need-know", "EPA, Residential Air Conditioning and the Phaseout of HCFC-22", r"HCFC-22|R-22"),
    ("ods_home_ac_r22", EPA + "ods-phaseout/purchasing-and-repairing-home-air-conditioners-or-heat-pumps", "EPA, Purchasing and Repairing Home Air Conditioners or Heat Pumps (R-22 phaseout)", r"R-22|HCFC-22"),
]:
    add(stem, title, url, ex)

# ---- 5. 40 CFR Part 82 Subpart F (Cornell LII) -------------------------------------------------
for sec, title, ex in [
    ("82.150", "Purpose and scope", r"[Ss]cope"),
    ("82.152", "Definitions", r"[Ss]mall appliance"),
    ("82.154", "Prohibitions", r"[Kk]nowingly vent|vent"),
    ("82.155", "Safe disposal of small appliances, MVACs, and MVAC-like appliances", r"[Dd]isposal"),
    ("82.156", "Proper evacuation of refrigerant from appliances", r"[Tt]able 1|inches of mercury|Hg"),
    ("82.157", "Appliance maintenance and leak repair", r"leak rate"),
    ("82.158", "Standards for recovery and/or recycling equipment", r"[Rr]ecovery"),
    ("82.160", "Approved equipment testing organizations", r"[Tt]esting"),
    ("82.161", "Technician certification", r"[Tt]ype I"),
    ("82.164", "Reclaimer certification", r"[Rr]eclaim"),
    ("82.166", "Reporting and recordkeeping requirements", r"[Rr]ecord"),
    ("82.168", "Incorporation by reference", r"AHRI|ARI"),
    ("82.169", "Suspension and revocation procedures", r"[Rr]evoc"),
]:
    add(f"cfr40_{sec.replace('.', '_')}", f"40 CFR {sec} {title} (Cornell LII)", LIIS + "40/" + sec, ex, licence=LII)
for app, title, ex in [
    ("A", "Specifications for Refrigerants (AHRI 700 purity)", r"[Pp]urity|[Ss]pecification"),
    ("B2", "Performance of Refrigerant Recovery, Recycling, and/or Reclaim Equipment", r"[Rr]ecovery"),
    ("B3", "Performance of Refrigerant Recovery, Recycling, and/or Reclaim Equipment (B3)", r"[Rr]ecovery"),
    ("B4", "Performance of Refrigerant Recovery, Recycling, and/or Reclaim Equipment (B4)", r"[Rr]ecovery"),
    ("C", "Method for Testing Recovery Devices for Use With Small Appliances", r"[Ss]mall appliance"),
    ("D", "Standards for Becoming a Certifying Program for Technicians", r"[Cc]ertifying"),
    ("E", "Test Procedure for Leaks from Containers Holding Two Pounds or Less of Refrigerant", r"[Cc]ontainer"),
]:
    add(f"cfr40_82F_appendix_{app}", f"40 CFR Part 82 Subpart F, Appendix {app}: {title} (Cornell LII)",
        LIIS + f"40/appendix-{app}_to_subpart_F_of_part_82", ex, licence=LII)

# ---- 6. 40 CFR Part 84 Subpart C (AIM Act management of HFCs; Cornell LII) ---------------------
for sec, title, ex in [
    ("84.100", "Purpose", r"[Pp]urpose"),
    ("84.102", "Definitions", r"[Dd]efinitions"),
    ("84.104", "Prohibitions", r"[Pp]rohibit"),
    ("84.106", "Leak repair", r"[Ll]eak"),
    ("84.108", "Automatic leak detection systems", r"[Aa]utomatic leak detection"),
    ("84.110", "Emissions from fire suppression equipment", r"[Ff]ire suppression"),
    ("84.112", "Reclamation", r"[Rr]eclaim"),
    ("84.114", "Exemptions", r"[Ee]xempt"),
    ("84.116", "Requirements for disposable cylinders", r"[Dd]isposable cylinder"),
    ("84.120", "Relationship to other laws", r"Clean Air Act"),
]:
    add(f"cfr40_{sec.replace('.', '_')}", f"40 CFR {sec} {title} (Part 84 Subpart C, AIM Act; Cornell LII)",
        LIIS + "40/" + sec, ex, licence=LII)

# ---- 6b. Statute and penalty inflation table (Cornell LII) ------------------------------------
add("usc42_7671g", "42 U.S.C. 7671g, National recycling and emission reduction program (Clean Air Act section 608) (Cornell LII)",
    "https://www.law.cornell.edu/uscode/text/42/7671g", r"[Rr]ecycling", licence=LII)
add("usc42_7671d", "42 U.S.C. 7671d, Phase-out of production and consumption of class II substances (Clean Air Act section 605) (Cornell LII)",
    "https://www.law.cornell.edu/uscode/text/42/7671d", r"class II", licence=LII)
add("usc42_7413", "42 U.S.C. 7413, Federal enforcement (Clean Air Act section 113, civil penalties) (Cornell LII)",
    "https://www.law.cornell.edu/uscode/text/42/7413", r"civil penalty", licence=LII, min_words=500)
add("cfr40_19_4", "40 CFR 19.4 Statutory civil monetary penalties, as adjusted for inflation (Cornell LII)",
    LIIS + "40/19.4", r"7413", licence=LII)

# ---- 7. Safety: OSHA / NIOSH / DOT-PHMSA (gaps recorded if blocked) -----------------------------
add("osha_compressed_gas_hazards", "OSHA, Compressed Gas and Equipment (safety and health topic)",
    "https://www.osha.gov/compressed-gas-equipment", r"[Cc]ylinder")
add("osha_confined_spaces", "OSHA, Confined Spaces (oxygen-deficient atmospheres)",
    "https://www.osha.gov/confined-spaces", r"[Oo]xygen|[Cc]onfined")
add("cfr29_1910_101", "29 CFR 1910.101 Compressed gases (general requirements) (Cornell LII)",
    LIIS + "29/1910.101", r"[Cc]ompressed gas", licence=LII)
add("cfr29_1910_132", "29 CFR 1910.132 Personal protective equipment, general requirements (Cornell LII)",
    LIIS + "29/1910.132", r"[Pp]rotective", licence=LII)
add("cfr29_1910_133", "29 CFR 1910.133 Eye and face protection (Cornell LII)",
    LIIS + "29/1910.133", r"[Ee]ye", licence=LII)
add("cfr29_1910_138", "29 CFR 1910.138 Hand protection (Cornell LII)",
    LIIS + "29/1910.138", r"[Hh]and", licence=LII)
add("cfr49_173_301", "49 CFR 173.301 General requirements for shipment of compressed gases and other hazardous materials in cylinders (Cornell LII)",
    LIIS + "49/173.301", r"[Cc]ylinder", licence=LII)
add("cfr49_173_304a", "49 CFR 173.304a Additional requirements for shipment of liquefied compressed gases (filling limits) (Cornell LII)",
    LIIS + "49/173.304a", r"[Ff]illing|[Ll]iquefied", licence=LII)
add("cfr49_172_400", "49 CFR 172.400 General labeling requirements (hazmat labels) (Cornell LII)",
    LIIS + "49/172.400", r"[Ll]abel", licence=LII)
add("niosh_pocket_guide_dichlorodifluoromethane", "NIOSH Pocket Guide: Dichlorodifluoromethane (R-12)",
    "https://www.cdc.gov/niosh/npg/npgd0192.html", r"[Dd]ichlorodifluoromethane")
add("niosh_pocket_guide_chlorodifluoromethane", "NIOSH Pocket Guide: Chlorodifluoromethane (R-22)",
    "https://www.cdc.gov/niosh/npg/npgd0124.html", r"[Cc]hlorodifluoromethane")
add("niosh_pocket_guide_phosgene", "NIOSH Pocket Guide: Phosgene (decomposition product of CFC/HCFC in flame)",
    "https://www.cdc.gov/niosh/npg/npgd0504.html", r"[Pp]hosgene")
add("phmsa_cylinder_safety", "PHMSA (DOT), Cylinder safety / hazmat cylinders information page",
    "https://www.phmsa.dot.gov/hazmat/cylinders", r"[Cc]ylinder")


def to_text(raw: bytes, ctype: str, url: str) -> str:
    if url.lower().endswith(".pdf") or "pdf" in ctype:
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(raw)
            f.flush()
            return subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True, text=True).stdout
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["script", "style", "noscript", "nav", "header", "footer", "form", "svg", "button"]):
        t.decompose()
    node = (soup.find("div", id="tab_default_1") or soup.find("main") or soup.find("article")
            or soup.find("div", id="main-content") or soup.body or soup)
    for img in node.find_all("img"):
        if img.get("alt"):
            img.replace_with(f"[Figure text: {img['alt']}]")
    lines = [re.sub(r"[ \t ]+", " ", ln).strip() for ln in node.get_text("\n").splitlines()]
    out, blank = [], False
    for ln in lines:
        if not ln:
            if not blank:
                out.append("")
            blank = True
            continue
        out.append(ln)
        blank = False
    return "\n".join(out).strip() + "\n"


def fetch(url: str) -> tuple[int, str, bytes]:
    with tempfile.NamedTemporaryFile() as body, tempfile.NamedTemporaryFile(mode="r") as hdr:
        p = subprocess.run(["curl", "-sL", "--max-time", str(TIMEOUT), "-A", USER_AGENT, "-D", hdr.name,
                            "-o", body.name, "-w", "%{http_code}", url], capture_output=True, text=True)
        code = int(p.stdout.strip() or 0)
        heads = Path(hdr.name).read_text(errors="replace").lower()
        ctype = (re.findall(r"content-type:\s*([^\r\n;]+)", heads) or [""])[-1]
        return code, ctype, Path(body.name).read_bytes()


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    only = set(argv[1:])
    today = datetime.date.today().isoformat()
    idx_path = out / "index.json"
    old = {r["file"]: r for r in json.loads(idx_path.read_text())} if idx_path.exists() else {}
    rows, gaps = [], []
    ids = {f: r["id"] for f, r in old.items() if r.get("id")}
    next_id = max((int(i[1:]) for i in ids.values()), default=0)
    for s in SOURCES:
        name = s["file"] + ".txt"
        if name not in ids:
            next_id += 1
            ids[name] = f"R{next_id:03d}"
        row = dict(id=ids[name], file=name, title=s["title"], url=s["url"], licence=s["licence"])
        if only and s["file"] not in only:
            prev = old.get(name)
            rows.append({**row, **{k: prev[k] for k in ("fetched", "status", "words") if prev and k in prev}}
                        if prev else {**row, "fetched": "", "status": "NOT FETCHED", "words": 0})
            continue
        time.sleep(PAUSE)
        try:
            code, ctype, raw = fetch(s["url"])
        except (OSError, ValueError) as e:
            code, ctype, raw = 0, "", b""
            print("ERR", s["file"], e)
        reason = None
        if code in (401, 403, 429):
            reason = f"HTTP {code} (blocked; not retried another way)"
        elif code != 200:
            reason = f"HTTP {code}"
        text = ""
        if not reason:
            text = to_text(raw, ctype, s["url"])
            words = len(text.split())
            if BOT.search(text[:3000]) and words < 400:
                reason = "bot-check / unblock page (not circumvented)"
            elif not re.search(s["expect"], text):
                reason = f"page did not match expected content /{s['expect']}/ (wrong page or error page)"
            elif words < s["min_words"]:
                reason = f"only {words} words (below {s['min_words']})"
        if reason:
            print(f"GAP  {row['id']} {s['file']}: {reason}")
            gaps.append((row["id"], s["file"], s["url"], reason))
            (out / name).unlink(missing_ok=True)
            rows.append({**row, "fetched": today, "status": f"GAP: {reason}", "words": 0})
            continue
        (out / name).write_text(f"{s['url']}\tfetched {today}\n{text}", encoding="utf-8")
        words = len(text.split())
        print(f"OK   {row['id']} {s['file']}: {words} words")
        rows.append({**row, "fetched": today, "status": "cached", "words": words})
    rows.sort(key=lambda r: r["id"])
    idx_path.write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{sum(r['status'] == 'cached' for r in rows)} cached, {len(gaps)} gap(s) this run; index: {idx_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
