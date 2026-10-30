# SME ledger: Figures F1-F10 (figures/src/*.svg, built by figures/build_svgs.py)

Figure task (2026-10-28). One row per fact printed in a figure. Every row is
cleared from a source cached in `tools/refcache/` (file and line given; quotes
are 15 words or fewer). "file:line" names the SVG and the label as printed (the
SVGs are generated, so their line numbers move on every rebuild). The figures
print no key letters. A value no cached source supports was left off the
figure (see "Left off" at the end).

Sources fetched for this task (rows in `tools/refcache/_pending/figures.json`;
`index.json` not edited): `cdc_pinkbook_ch6_vaccine_administration.txt`,
`cdc_mantoux_tst_poster.txt`, `statpearls_electrocardiogram.txt`,
`openrn_advanced_skills_ch7_ecg.txt`. cdc.gov returned 403 and NCBI a reCAPTCHA
to scripted fetches, so these were read in a browser session and the page text
saved (CONVENTIONS section 4). Also used, already cached or pending from other
tasks: `nci_seer_directional_terms.txt`, `cdc_chain_of_infection.txt`,
`cdc_ppe_sequence.txt`, `statpearls_cubital_fossa.txt`,
`statpearls_upper_limb_veins.txt`, `statpearls_phlebotomy.txt`,
`who_drawing_blood_2010.txt` and `umich_mlabs_order_of_draw.txt` (both copied
from the Phlebotomy book's refcache; listed in `_pending/11.json`),
`pmc1122339_abc_ecg_leads_rate.txt` (`_pending/12-ekg.json`), and the
healthcare.gov glossary, CMS and HHS files for F10.

NCBI Bookshelf/PMC rows (StatPearls, Open RN, BMJ ABC) are cross-checked
against a second source in the same row (CONVENTIONS section 4, tier 1 note).

Result codes as in `sme/_TEMPLATE.md`. **Y** = supported as printed;
**Y-DERIVED** = follows directly from the cited definitions (reason in note).

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | f01 sagittal panel | Sagittal: vertical, front to back; divides into right and left sides | nci_seer_directional_terms.txt l.73-75 'A vertical plane running from front to back; divides ... into right and left sides' (https://training.seer.cancer.gov/anatomy/body/terminology.html) | Y | |
| 2 | f01 sagittal note | Median plane = sagittal plane through the midline | nci_seer_directional_terms.txt l.82-84 'Sagittal plane through the midline of the body' | Y | |
| 3 | f01 frontal panel | Frontal (coronal): vertical, side to side; anterior and posterior portions | nci_seer_directional_terms.txt l.69-71 'A vertical plane running from side to side; divides ... into anterior and posterior portions' | Y | |
| 4 | f01 transverse panel | Transverse (axial): horizontal; upper and lower parts | nci_seer_directional_terms.txt l.77-80 'A horizontal plane; divides the body or any of its parts into upper and lower parts' | Y | |
| 5 | f01 superior/inferior, anterior/posterior labels | Superior (cranial) toward head, upper; inferior (caudal) away, lower; anterior (ventral) front; posterior (dorsal) back | nci_seer_directional_terms.txt l.26-31 'toward the head end of the body; upper'; l.35-37 'away from the head; lower'; l.41-43 'or ventral - front'; l.45-48 'or dorsal - back' | Y | band heading "each is relative to another structure": l.24 'positions of structures relative to other structures' |
| 6 | f01 medial/lateral, proximal/distal labels | Medial toward midline; lateral away; proximal nearer trunk or point of origin; distal farther | nci_seer_directional_terms.txt l.51-55 'toward the midline' / 'away from the midline'; l.57-59 'toward or nearest the trunk or the point of origin'; l.64-65 'farther from the trunk or the point or origin' | Y | |
| 7 | f02 IM needle, "90°" | IM injections at a 90-degree angle | cdc_pinkbook_ch6_vaccine_administration.txt l.345 'Administer IM injections at a 90-degree angle into the muscle tissue.' (https://www.cdc.gov/pinkbook/hcp/table-of-contents/chapter-6-vaccine-administration.html) | Y | also l.364, l.390 |
| 8 | f02 IM note | IM goes through skin and subcutaneous tissue into muscle | cdc_pinkbook_ch6_vaccine_administration.txt l.351 'administered into the muscle through the skin and subcutaneous tissue' | Y | |
| 9 | f02 subcutaneous needle, "45°", note | Subcutaneous at 45 degrees into fatty tissue below dermis, above muscle | cdc_pinkbook_ch6_vaccine_administration.txt l.296 'at a 45-degree angle into the fatty tissue located beneath the dermis and above' | Y | l.311 repeats 45 degrees; the figure prints no 90-degree subcutaneous option (not in this source) |
| 10 | f02 intradermal needle, "5–15°", "Bevel up" | Intradermal (Mantoux) needle bevel up at 5 to 15 degrees | cdc_mantoux_tst_poster.txt l.133 'Insert slowly, bevel up, at a 5- to 15-degree angle' (https://stacks.cdc.gov/view/cdc/22018/cdc_22018_DS1.pdf) | Y | the brief's "10–15°" is NOT what CDC prints; figure follows CDC (5–15°). Ch7 text must match |
| 11 | f02 ID note; layer names | Bevel just under the skin surface; layers epidermis, dermis, subcutaneous, muscle | cdc_mantoux_tst_poster.txt l.141-142 'Needle bevel can be seen just below skin surface'; l.81, l.99 (Epidermis, Dermis labels); Pink Book l.296 (dermis, fatty tissue, muscle) | Y | |
| 12 | f03 deltoid and vastus lateralis panels | The two recommended IM vaccine sites: vastus lateralis (anterolateral thigh), deltoid (upper arm) | cdc_pinkbook_ch6_vaccine_administration.txt l.351-354 'only two recommended sites ... Vastus lateralis muscle in the anterolateral thigh / Deltoid muscle in the upper arm' | Y | |
| 13 | f03 deltoid note | Inject into the middle (thickest part) of the muscle | cdc_pinkbook_ch6_vaccine_administration.txt l.370 'into the middle of the muscle where the muscle tissue is thickest' | Y | applies to both sites |
| 14 | f03 deltoid CDC line | Deltoid recommended for adults; preferred ages 3–18 | cdc_pinkbook_ch6_vaccine_administration.txt l.390 'For adults, the deltoid muscle is recommended.'; l.386 'preferred for children age 3 through 18 years' | Y | vaccine context (Pink Book); hedged in print by the footer "Follow the provider's order and your facility's policy" |
| 15 | f03 vastus CDC line | Vastus lateralis: recommended for most infants; preferred for toddlers | cdc_pinkbook_ch6_vaccine_administration.txt l.374 'For most infants, the vastus lateralis ... is the recommended site'; l.378 'For toddlers, the vastus lateralis ... is preferred.' | Y | |
| 16 | f03 ventrogluteal panel | Center of triangle: anterior superior iliac spine, tubercle of iliac crest, upper border of greater trochanter; used when a gluteal site must be used | cdc_pinkbook_ch6_vaccine_administration.txt l.374 'center of a triangle bound by the anterior superior iliac spine, the tubercle' / 'If the gluteal muscle must be used' | Y | dorsogluteal NOT drawn (no source says "not preferred" in those words); landmark positions schematic |
| 17 | f04 six links and order | Agent leaves reservoir via portal of exit, mode of transmission, portal of entry, susceptible host | cdc_chain_of_infection.txt l.10-20 'leaves its reservoir ... portal of exit ... mode of transmission ... portal of entry ... susceptible host' (https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section10.html) | Y | |
| 18 | f04 link definitions | Reservoir = where agent lives and multiplies (humans, animals, environment); portal of exit = path out; portal of entry = how it enters | cdc_chain_of_infection.txt l.30 'habitat in which the agent normally lives, grows, and multiplies'; l.60 'path by which a pathogen leaves its host'; l.114 'manner in which a pathogen enters a susceptible host' | Y | |
| 19 | f04 mode box | Direct (contact, droplet) or indirect (airborne, vehicle, vector) | cdc_chain_of_infection.txt l.68-84 (Direct: contact, droplet; Indirect: airborne, vehicleborne, vectorborne) | Y | |
| 20 | f04 break: agent, reservoir | Treat infection (antibiotics); treat carriers; decontaminate or cover source | cdc_chain_of_infection.txt l.134 'treated with antibiotics'; 'treated both to clear the infection'; 'decontaminated or covered' | Y | |
| 21 | f04 break: mode | Isolation, hand washing, cleaning the vehicle, air filtering | cdc_chain_of_infection.txt l.136 'isolation'; 'decontamination of the vehicle'; 'promoting handwashing'; 'filtering or treating the air' | Y | |
| 22 | f04 break: exit, entry, host | Mask/gloves protect others from wearer; barriers (gloves, masks, long sleeves); vaccination | cdc_chain_of_infection.txt l.138 'as well to protect the patient from the dentist'; 'long pants and sleeves'; l.140 'Vaccinations promote development of specific antibodies' | Y | the "portal of exit" example is CDC's mask-and-gloves sentence read both ways (same line) |
| 23 | f04 center line | Breaking any one link breaks the chain | cdc_chain_of_infection.txt l.130 'control measures ... directed against the segment ... most susceptible to intervention' | Y-DERIVED | each link is necessary for transmission (l.10-20), so interrupting one stops it |
| 24 | f05 donning column | Gown, mask or respirator, goggles or face shield, gloves (with fit notes) | cdc_ppe_sequence.txt l.8-24 '1. GOWN ... 2. MASK OR RESPIRATOR ... 3. GOGGLES OR FACE SHIELD ... 4. GLOVES' (https://www.cdc.gov/hai/pdfs/ppe/ppe-sequence.pdf) | Y | high-risk row 18 |
| 25 | f05 doffing example 1 | Gloves, goggles/face shield, gown, mask/respirator, then hand hygiene | cdc_ppe_sequence.txt l.35-81 'EXAMPLE 1 ... 1. GLOVES ... 2. GOGGLES ... 3. GOWN ... 4. MASK ... 5. WASH HANDS' | Y | |
| 26 | f05 doffing example 2 | Gown and gloves together, goggles/face shield, mask/respirator, hand hygiene | cdc_ppe_sequence.txt l.91-148 'EXAMPLE 2 ... 1. GOWN AND GLOVES ... 2. GOGGLES ... 3. MASK ... 4. WASH HANDS' | Y | both CDC examples shown, never "the only" order (high-risk row 18 note) |
| 27 | f05 step notes | Glove outside contaminated; remove eye protection from back; grasp bottom ties then top | cdc_ppe_sequence.txt l.41, l.55, l.74-75 'Grasp bottom ties or elastics ... then the ones at the top' | Y | |
| 28 | f05 footer | Remove PPE before exiting except respirator (after closing door); hand hygiene between steps if contaminated | cdc_ppe_sequence.txt l.37-38 'Remove all PPE before exiting the patient room except a respirator'; l.85-87 | Y | |
| 29 | f06 three vein labels | Cephalic (lateral/radial side) and basilic (medial side) are the main superficial veins; median cubital links them | statpearls_upper_limb_veins.txt l.28 'cephalic vein will drain predominately the radial side ... basilic vein will drain the medial side'; statpearls_cubital_fossa.txt l.48 'communication in the roof of the cubital fossa - the median cubital vein' | Y | two NCBI chapters agree; anterolateral/anteromedial wrist origins l.48 |
| 30 | f06 median cubital note | Superficial; the most common venipuncture site | statpearls_cubital_fossa.txt l.101 'one of the most commonly used sites is the median cubital vein'; statpearls_phlebotomy.txt l.40 'most common choice' | Y | |
| 31 | f06 basilic note | Basilic lies near an artery and a nerve; extra care | statpearls_phlebotomy.txt l.42 'Extra precaution ... basilic vein is necessary because it runs with the artery and nerve' | Y | cross-check: statpearls_cubital_fossa.txt l.38-39 (brachial artery, median nerve medially in the fossa) |
| 32 | f06 variation note | Patterns vary; cephalic-to-basilic link is the most common | statpearls_cubital_fossa.txt l.81-83 'several variations' / 'connecting the basilic and cephalic veins (the most common'; statpearls_upper_limb_veins.txt l.128 'many variations' | Y | |
| 33 | f06 side labels | Thumb side = lateral on the forearm (radial side) | statpearls_upper_limb_veins.txt l.28 (cephalic drains the radial side); nci_seer_directional_terms.txt l.54 (lateral = away from midline) | Y-DERIVED | anatomical position, palm forward: the radius/thumb is lateral |
| 34 | f06 drawing | Drawn from scratch; no CPT-book SVG text or labels reused | figures/build_svgs.py f06() | Y | CONVENTIONS section 7 |
| 35 | f07 rows 1-6 order | Blood culture, light blue (citrate), red/gold serum, green heparin, lavender EDTA, gray fluoride/oxalate | who_drawing_blood_2010.txt l.1329-1335 'Draw blood collection tubes in the correct order' + Table 2.3 l.1342-1499 (1 culture ... 10 oxalate/fluoride); umich_mlabs_order_of_draw.txt l.13-22 (same sequence) | Y | high-risk row 7. Yellow ACD and royal blue omitted: the two sources place ACD differently (WHO 9 before gray; MLabs 10 after gray) |
| 36 | f07 additives | Sodium citrate; clot activator (gold adds gel); sodium/lithium heparin (light green PST gel); EDTA; sodium fluoride + potassium oxalate | who_drawing_blood_2010.txt Table 2.3 l.1379-1499 'Sodium citrate' / 'Clot activator' / 'Sodium heparin or lithium heparin' / 'EDTA' / 'Sodium fluoride and potassium oxalate'; umich_mlabs_order_of_draw.txt l.52-55 'SST (gold top) gel separator tubes with clot activator' | Y | culture "broth": WHO l.1360ff 'Broth mixture' |
| 37 | f07 uses | Microbiology; coagulation (full fill); serum chemistry/serology; plasma chemistry; hematology; glucose | who_drawing_blood_2010.txt Table 2.3 (Uses column: 'Microbiology', 'Coagulation tests ... requires full draw', 'Chemistries, immunology and serology', 'Chemistries', 'Haematology', 'Glucoses') | Y | "blood counts": pmc8047790_order_of_draw_potassium.txt l.128 'complete blood count' (K-EDTA) |
| 38 | f07 closure names in words | Light blue, red/gold, green/light green, lavender (purple), gray | who_drawing_blood_2010.txt Table 2.3 (light blue, red, gold, dark/light green, purple, light grey); umich_mlabs_order_of_draw.txt l.17-22 (Blue, Red, Gold, Green, Light Green, Lavender, Gray) | Y | no meaning carried by tone; icons identical |
| 39 | f07 first footer line | Order keeps one tube's additive out of the next | who_drawing_blood_2010.txt l.1330-1331 'to avoid cross-contamination of additives between tubes' | Y | |
| 40 | f07 second footer | Commonly published, based on CLSI; local orders and colors differ; follow your lab | who_drawing_blood_2010.txt l.1331-1332 'colour coding and tube additives may vary, verify recommendations with local laboratories' | Y | CLSI GP41 proprietary, not read; attribution only (CONVENTIONS section 4 tier 2) |
| 41 | f07 red vs gold | "Red or gold" shown as one step | umich_mlabs_order_of_draw.txt l.18 'Red top ... and Gold top (SST) (serum)' (same step) | Y | WHO lists red (4) then SST (5); footer notes positions differ |
| 42 | f08 V1, V2 | 4th intercostal space at the right / left sternal border | openrn_advanced_skills_ch7_ecg.txt l.806-807 'V1 – Fourth intercostal space on the right sternal border' (https://www.ncbi.nlm.nih.gov/books/NBK594493/); pmc1122339_abc_ecg_leads_rate.txt l.109 'V1: right sternal edge, 4th intercostal space' | Y | high-risk row 21 (was a gap). StatPearls l.125 confirms right/left of sternum |
| 43 | f08 V3 | Midway between V2 and V4 | openrn_advanced_skills_ch7_ecg.txt l.808 'Midway between placement of V2 and V4'; statpearls_electrocardiogram.txt l.126 'V3 is placed between V2 and V4' | Y | |
| 44 | f08 V4 | 5th intercostal space, midclavicular line | openrn_advanced_skills_ch7_ecg.txt l.809; statpearls_electrocardiogram.txt l.126 'fifth intercostal space in the mid-clavicular line' | Y | |
| 45 | f08 V5 | Anterior axillary line, level with V4 | openrn_advanced_skills_ch7_ecg.txt l.810 'Left anterior axillary line on the same horizontal level as V4'; pmc1122339_abc_ecg_leads_rate.txt l.109 | Y | |
| 46 | f08 V6 | Midaxillary line, level with V4 and V5 | openrn_advanced_skills_ch7_ecg.txt l.811; statpearls_electrocardiogram.txt l.128 'fifth intercostal space in the mid-axillary line' | Y | |
| 47 | f08 limb panel | Four limb electrodes RA, LA, RL, LL on the arms and legs | statpearls_electrocardiogram.txt l.123 'named RA, LA, RL, and LL'; openrn_advanced_skills_ch7_ecg.txt l.103 'four are placed bilaterally on their upper and lower extremities' | Y | exact limb spot not printed; drawn on lower arms/legs as a schematic. Wire colors NOT printed (sources differ; B&W) |
| 48 | f08 "10 electrodes in all" | 6 chest + 4 limb = 10 | statpearls_electrocardiogram.txt l.123 'organized into ten wires'; medlineplus_stress_test.txt l.8 '10 flat, sticky patches called electrodes' | Y | |
| 49 | f08 orientation note | In a front view the patient's right is on the viewer's left | (geometry of a front view) | Y-DERIVED | no number or clinical claim |
| 50 | f09 scale key | 25 mm/s; small box 0.04 s; large box 0.20 s; 10 mm = 1 mV | statpearls_electrocardiogram.txt l.121 'speed of 25 mm/sec ... 0.2 sec ... 0.04 sec each ... one mVolt ... 1 cm'; pmc1122339_abc_ecg_leads_rate.txt l.26, l.28 | Y | high-risk row 21 calibration (was a gap) |
| 51 | f09 PR interval | Normal 0.12–0.20 s (3–5 small boxes) | statpearls_electrocardiogram.txt l.164 '3 to 5 small squares (120 to 200 ms)'; openrn_advanced_skills_ch7_ecg.txt l.164 '0.12-0.20 seconds', l.259 '3-5 small boxes' | Y | Open RN derives from this StatPearls chapter (Open RN l.323): not an independent second source; see row 54 |
| 52 | f09 QRS | Normal under 0.12 s (under 3 small boxes) | statpearls_electrocardiogram.txt l.179 'less than three small squares (under 120 ms' ; openrn_advanced_skills_ch7_ecg.txt l.165 '0.06-0.12 seconds' | Y | Open RN's lower bounds disagree (0.04 vs 0.06), so only the shared upper bound is printed; same non-independence note as row 51 |
| 53 | f09 ST segment | End of QRS to start of T; normally level with the baseline | statpearls_electrocardiogram.txt l.201 'end of ventricular depolarization ... isoelectric line ... same level as PR-interval'; openrn_advanced_skills_ch7_ecg.txt l.289 | Y | no ST duration printed |
| 54 | f09 QT | Generally under 0.40–0.44 s; varies with heart rate and sex | statpearls_electrocardiogram.txt l.213 'normal QT interval is less than 400 to 440 milliseconds'; 'Women usually have a slightly longer QT'; openrn_advanced_skills_ch7_ecg.txt l.300 (same), l.169 'varies based on gender and heart rate' | Y | Open RN is a CC BY derivative of the same StatPearls chapter (l.323), so the two are not independent; tier-2 AHA attribution could be added at SME pass |
| 55 | f09 wave labels | P atrial depolarization, QRS ventricular depolarization, T wave | statpearls_electrocardiogram.txt l.160, l.179; openrn_advanced_skills_ch7_ecg.txt l.144 | Y | waveform drawn with PR 0.16 s, QRS 0.08 s, QT 0.36 s (XML comment in the SVG), inside the printed ranges |
| 56 | f09 footer | Ranges are typical adult values | statpearls_electrocardiogram.txt l.213 'The normal QT interval duration is somewhat controversial' | Y | hedge |
| 57 | f10 step 2 | Verify coverage (eligibility inquiry); preauthorization or referral may be required | hhs_hipaa_privacy_rule_summary.txt l.73 'claims, benefit eligibility inquiries, referral authorization requests'; healthcaregov_glossary_preauthorization.txt l.4 'may require preauthorization for certain services'; healthcaregov_glossary_referral.txt l.4 | Y | |
| 58 | f10 step 4 | Diagnosis codes ICD-10-CM; procedure codes CPT® and HCPCS | cms_icd10.txt l.14 'ICD-10 codes for diagnoses'; cms_hcpcs_overview.txt l.5-8 'HCPCS Level I ... Current Procedural Terminology (CPT®)' | Y | CPT® printed with ® (AMA mark, CONVENTIONS section 3) |
| 59 | f10 step 5 | Claim = request for payment sent to the health plan | healthcaregov_glossary_claim.txt l.4 'A request for payment that you or your health care provider submits' (https://www.healthcare.gov/glossary/claim/) | Y | |
| 60 | f10 step 6 | Plan adjudicates the claim; pays or denies | hhs_hipaa_privacy_rule_summary.txt l.210 'payment, claims adjudication'; healthcaregov_glossary_appeal.txt l.4-6 'a decision that denies a benefit or payment' | Y | |
| 61 | f10 step 7 | Patient's share: deductible, copay, coinsurance | healthcaregov_glossary_deductible.txt l.4; healthcaregov_glossary_co_payment.txt l.4; healthcaregov_glossary_co_insurance.txt l.4 | Y | no dollar or percent printed |
| 62 | f10 step 8 | Denied claims can be appealed | healthcaregov_glossary_appeal.txt l.4-6 'A request ... to review a decision that denies a benefit or payment' | Y | |
| 63 | f10 steps 1, 3 and loop | Scheduling, documentation and the loop are workflow structure | (process overview; no clinical, numeric or regulatory fact) | Y-DERIVED | structure follows PLAN.md section 4 (F10 row) |

## Left off (no cached primary source)

- F2: a 90-degree subcutaneous option and any needle gauge or length (not printed;
  the Pink Book's needle-length table is age/weight specific; Ch7 text territory).
- F3: dorsogluteal "not preferred" label, deltoid landmark distances
  (acromion), maximum volumes per site (high-risk row 9 stays open for the text).
- F7: yellow ACD and royal blue tubes (sources disagree on ACD position);
  inversion counts; "red vs gold first" ruling.
- F8: limb-lead wire colors (sources disagree; color cannot carry meaning in B&W).
- F9: P-wave duration and amplitude, ST duration, QTc.
