# SME ledger: 03-safety-and-compliance.md

Task 14 Step 2, per-tag source verification. 251 VERIFY tags + 18 FACT-CHECK comments = 269 rows, in file order.
Line numbers are manuscript lines after this pass; source line numbers (l.) are lines in the `tools/refcache/` file named. Claim column is a ≤15-word summary of the printed claim (item rows: key letter + clause).

| # | file:line | claim (≤15 words, as printed) | cited source → passage (file, line/section, ≤15-word quote) | result | note / change made |
|---|---|---|---|---|---|
| 1 | 03:21 | Agent leaves reservoir, exit, transmission, entry, susceptible host | cdc_chain_of_infection.txt l.15-25 'transmission occurs when the agent leaves its reservoir' | Y |  |
| 2 | 03:23 | Agents of most concern are bloodborne, such as HBV and HIV | osha_29cfr1910_1030.txt l.35 'include, but are not limited to, hepatitis B virus (HBV) and ... (HIV)' | Y |  |
| 3 | 03:24 | A person can carry an agent with no symptoms; chronic HBV carriers | cdc_chain_of_infection.txt l.37 'Chronic carriers ... harbor a pathogen such as hepatitis B virus' | Y |  |
| 4 | 03:25 | Hepatitis B can leave through breaks in the skin or a needle | cdc_chain_of_infection.txt l.57 'exit through cuts or needles in the skin (hepatitis B)' | Y |  |
| 5 | 03:26 | Direct: touch, droplet spray; indirect: air particles, objects, vectors | cdc_chain_of_infection.txt l.67-73 'by suspended air particles, inanimate objects (vehicles), or animate intermediaries (vectors)' | Y |  |
| 6 | 03:26 | Contaminated hands of staff are an important carrier between patients | cdc_isolation_precautions_2007.txt l.905-907 'contaminated hands of healthcare personnel are important contributors' | Y |  |
| 7 | 03:27 | Bloodborne agents get in through blood, broken skin and mucous membranes | cdc_chain_of_infection.txt l.89 'skin (hookworm), mucous membranes (syphilis), and blood (hepatitis B, ...)' | Y | 'broken' skin is the bloodborne route; OSHA (b) Exposure Incident (l.59) also lists non-intact skin and mucous membranes |
| 8 | 03:28 | Intact skin and mucosa are defenses; vaccine gives specific antibody protection | cdc_chain_of_infection.txt l.96 'Specific immunity refers to protective antibodies ... directed against a specific agent' | Y |  |
| 9 | 03:30 | Control aimed at easiest link: cleaning, hand hygiene, gloves, vaccination | cdc_chain_of_infection.txt l.98-103 'directed against the segment ... most susceptible to intervention' | Y | examples (decontamination, handwashing, mask and gloves, vaccination) all on l.100-103 |
| 10 | 03:38 | Standard Precautions: baseline for every patient, every setting | cdc_core_ipc_practices.txt l.53 'regardless of the patient's suspected or confirmed infectious state' | Y |  |
| 11 | 03:38 | Built on a risk assessment; protection chosen by the task | cdc_standard_precautions.txt l.5 'They're based on a risk assessment' | Y |  |
| 12 | 03:47 | List: hand hygiene, cleaning, injection safety, PPE, cough etiquette, reprocessing | cdc_core_ipc_practices.txt l.47-52 '5a. Hand hygiene ... 5f. Reprocessing of reusable medical equipment' | Y |  |
| 13 | 03:49 | Coughing patient: tissues, mask, hand cleaning, seated apart | cdc_core_ipc_practices.txt l.105-106 'providing tissues, masks, hand hygiene supplies'; 'separate patients with respiratory symptoms' | Y |  |
| 14 | 03:51 | Universal Precautions: blood treated as if infectious for HIV, HBV | osha_29cfr1910_1030.txt l.137 'treated as if known to be infectious for HIV, HBV' | Y |  |
| 15 | 03:55 | Hand hygiene = soap and water, or ABHS foam or gel | cdc_hand_hygiene_hcp_expanded.txt l.7-9 'Antiseptic hand rub (alcohol-based foam or gel hand sanitizer)' | Y |  |
| 16 | 03:64 | CDC's six moments for hand hygiene (list) | cdc_hand_hygiene_hcp_expanded.txt l.19-25 'Immediately before touching a patient ... Immediately after glove removal' | Y |  |
| 17 | 03:66 | ABHS preferred unless soiled; soap for soil, eating, restroom, C. diff/norovirus | cdc_hand_hygiene_hcp_expanded.txt l.28-37 'during outbreaks of C. difficile and norovirus' | Y |  |
| 18 | 03:66 | C. difficile spores; washing removes them mechanically | cdc_isolation_precautions_2007.txt l.1180-1181 'soap and water ... for mechanical removal of spores from hands' | Y |  |
| 19 | 03:66 | CDC recommends sanitizer with at least 60% alcohol | cdc_hand_hygiene_hcp.txt l.93 'recommends that ABHS contain at least 60% alcohol' | Y |  |
| 20 | 03:68 | Cover all surfaces, rub until dry, ~20 s; thumbs, fingertips, between fingers | cdc_hand_hygiene_hcp_expanded.txt l.41-43 'rub until hands feel dry. This should take around 20 seconds' | Y |  |
| 21 | 03:77 | Wash steps: 15 s (20 s accepted), rinse, towel faucet, avoid hot water | cdc_hand_hygiene_hcp_expanded.txt l.48-53 'at least 15 seconds'; 'Either time is acceptable' | Y |  |
| 22 | 03:79 | Clean hands before gloving and after removal; soiled gloves contaminate hands | cdc_hand_hygiene_hcp_expanded.txt l.65-68 'dirty gloves can soil hands' | Y |  |
| 23 | 03:79 | One pair of gloves per patient; disposable gloves never washed for reuse | cdc_core_ipc_practices.txt l.96-97 'Do not wash gloves for the purpose of reuse'; osha_29cfr1910_1030.txt l.461 | Y |  |
| 24 | 03:81 | Wash after PPE removal; antiseptic cleanser where no sink, then soap | osha_29cfr1910_1030.txt l.282-287 'hands shall be washed with soap and running water as soon as feasible' | Y |  |
| 25 | 03:85 | PPE is protective gear; ordinary uniform does not count | osha_29cfr1910_1030.txt l.116 'General work clothes (e.g., uniforms ...) ... are not considered' | Y |  |
| 26 | 03:85 | Employer supplies PPE free, in sizes, with hypoallergenic/powderless options | osha_29cfr1910_1030.txt l.403, 417 'Hypoallergenic gloves, glove liners, powderless gloves' | Y |  |
| 27 | 03:85 | CDC ranks PPE behind engineering and administrative controls | cdc_core_ipc_practices.txt l.99 'secondary to the more effective measures such as administrative and engineering controls' | Y |  |
| 28 | 03:89 | Gloves for blood/OPIM contact, contaminated items, vascular access | osha_29cfr1910_1030.txt l.453 'when performing vascular access procedures' | Y |  |
| 29 | 03:89 | Torn, punctured or contaminated glove replaced as soon as feasible | osha_29cfr1910_1030.txt l.456 'replaced ... as soon as feasible if they are torn, punctured' | Y | source: contaminated = 'as soon as practical'; same meaning for the reader |
| 30 | 03:90 | Mask with side-shield eyewear, or chin-length face shield, for splashes | osha_29cfr1910_1030.txt l.515 'goggles or glasses with solid side shields, or chin-length face shields' | Y |  |
| 31 | 03:91 | Gowns, lab coats or similar garments chosen by the task | osha_29cfr1910_1030.txt l.522 'type and characteristics will depend upon the task' | Y |  |
| 32 | 03:93 | Soaked garment off immediately; all PPE off before leaving work area | osha_29cfr1910_1030.txt l.434-444 'removed prior to leaving the work area' | Y |  |
| 33 | 03:97 | CDC: one donning sequence, two doffing examples; F10 follows example 1 | cdc_ppe_sequence.txt l.34-38, 90-94 'Here is one example'; 'Here is another way' | Y | CDC frames them as examples among 'a variety of ways'; text says follow facility (l.120) |
| 34 | 03:106 | Donning: gown, mask/respirator, goggles/face shield, gloves (details) | cdc_ppe_sequence.txt l.8-24 'Extend to cover wrist of isolation gown' | Y |  |
| 35 | 03:108 | Keep hands from face, limit surfaces, change torn gloves | cdc_ppe_sequence.txt l.26-30 'Keep hands away from face; Limit surfaces touched' | Y |  |
| 36 | 03:118 | Doffing ex. 1: gloves, goggles, gown, mask, hand hygiene | cdc_ppe_sequence.txt l.40-81 'Grasp bottom ties or elastics ... then the ones at the top' | Y |  |
| 37 | 03:120 | All but respirator off in room; respirator after door closed; ex. 2 | cdc_ppe_sequence.txt l.37-38, 107-108 'Remove the respirator after leaving the patient room and closing the door' | Y |  |
| 38 | 03:128 | TBP: second tier, added to Standard Precautions, known or suspected | cdc_transmission_based_precautions.txt l.5 'second tier ... used in addition to Standard Precautions' | Y |  |
| 39 | 03:128 | Start on suspicion by presentation, adjusted when results arrive | cdc_core_ipc_practices.txt l.121 'then adjust or discontinue precautions when ... confirmatory laboratory results' | Y |  |
| 40 | 03:136 | Table: contact/droplet/airborne routes, examples, PPE | cdc_transmission_based_precautions.txt l.7-26; cdc_isolation_precautions_2007.txt l.933-1003 (droplet: influenza, pertussis; airborne: TB, measles, varicella), l.1145-1181 (C. difficile) | FIXED-CITE | tag now also cites 2007 I.C.1.a for the C. difficile contact example |
| 41 | 03:138 | Contact: single room, gown and gloves at entry, dedicated or disinfected equipment | cdc_transmission_based_precautions.txt l.8-11 'clean and disinfect such equipment before use on another patient' | Y |  |
| 42 | 03:140 | Droplets large, short range, reach nose, eyes, mouth nearby | cdc_isolation_precautions_2007.txt l.935-938 'to susceptible mucosal surfaces ... generally over short distances' | Y | 'before falling' also in cdc_chain_of_infection.txt l.71 |
| 43 | 03:140 | Mask on entry; patient leaving room wears mask | cdc_transmission_based_precautions.txt l.18-19 'Don mask upon entry'; 'instruct patient to wear a mask' | Y |  |
| 44 | 03:140 | Droplet rooms need no special air handling | cdc_isolation_precautions_2007.txt l.981-982 'do not require special air handling and ventilation' | Y |  |
| 45 | 03:142 | Airborne particles drift; AIIR air handling contains and removes them | cdc_isolation_precautions_2007.txt l.995-1002 'special air handling and ventilation systems (e.g., AIIRs)' | Y |  |
| 46 | 03:142 | N95 fit-tested; patient masked if moved; non-immune staff stay out | cdc_transmission_based_precautions.txt l.25-27 'Restrict susceptible healthcare personnel from entering' | Y |  |
| 47 | 03:146 | Standard covers workers reasonably expected to contact blood or OPIM | osha_29cfr1910_1030.txt l.17, 92 'reasonably anticipated skin, eye, mucous membrane, or parenteral contact' | Y |  |
| 48 | 03:146 | OPIM: CSF, pleural, amniotic, blood-visible fluids, undifferentiated fluids | osha_29cfr1910_1030.txt l.100 'all body fluids ... difficult or impossible to differentiate' | Y |  |
| 49 | 03:150 | Written plan: job classes, tasks, implementation, incident evaluation, accessible | osha_29cfr1910_1030.txt l.155-182 'shall establish a written Exposure Control Plan' | Y |  |
| 50 | 03:150 | Reviewed yearly; new technology, safer devices, front-line input documented | osha_29cfr1910_1030.txt l.189-204 'reviewed and updated at least annually' | Y |  |
| 51 | 03:154 | Engineering and work practice controls first; PPE for residual exposure | osha_29cfr1910_1030.txt l.267 'Where occupational exposure remains ... personal protective equipment shall also be used' | Y |  |
| 52 | 03:156 | Engineering control: sharps containers, self-sheathing needles, needleless systems | osha_29cfr1910_1030.txt l.56 'sharps disposal containers, self-sheathing needles, safer medical devices' | Y |  |
| 53 | 03:156 | Engineering controls checked, maintained or replaced on a schedule | osha_29cfr1910_1030.txt l.272 'examined and maintained or replaced on a regular schedule' | Y |  |
| 54 | 03:157 | Work practice control: e.g., no two-handed recapping | osha_29cfr1910_1030.txt l.140 'prohibiting recapping of needles by a two-handed technique' | Y |  |
| 55 | 03:161 | Needles not bent/recapped/removed; rare exception via device or one hand | osha_29cfr1910_1030.txt l.297-307 'mechanical device or a one-handed technique' | Y | print merges the two exception grounds (no feasible alternative / specific procedure); meaning kept |
| 56 | 03:162 | No eating, drinking, cosmetics, lenses; no food where blood stored | osha_29cfr1910_1030.txt l.337-342 'Food and drink shall not be kept in refrigerators, freezers, shelves' | Y |  |
| 57 | 03:163 | Minimize splashing; no mouth pipetting | osha_29cfr1910_1030.txt l.347-352 'Mouth pipetting/suctioning ... is prohibited' | Y |  |
| 58 | 03:164 | Leakproof specimen containers; secondary, puncture-resistant if needed | osha_29cfr1910_1030.txt l.357-372 'placed within a second container which prevents leakage' | Y |  |
| 59 | 03:168 | HBV vaccine free, reasonable time/place, after training, 10 working days | osha_29cfr1910_1030.txt l.959-964, 992 'within 10 working days of initial assignment' | Y |  |
| 60 | 03:168 | Employer cannot require antibody screening before vaccine | osha_29cfr1910_1030.txt l.997 'shall not make participation in a prescreening program a prerequisite' | Y |  |
| 61 | 03:168 | Declination signed; later acceptance must be honored | osha_29cfr1910_1030.txt l.1002-1007; osha_factsheet_hbv_vaccine.txt l.62-67 'later decides to accept it' | Y |  |
| 62 | 03:168 | Vaccine made from yeast, not blood; cannot cause HBV | osha_factsheet_hbv_vaccine.txt l.9-14 'prepared from recombinant yeast cultures, rather than human blood' | Y |  |
| 63 | 03:172 | Training free, work hours, initial, annual, on change, understandable | osha_29cfr1910_1030.txt l.1249-1284 'appropriate in content and vocabulary to educational level, literacy, and language' | Y |  |
| 64 | 03:174 | Labels on waste, fridges, containers; orange/orange-red; red bags allowed | osha_29cfr1910_1030.txt l.1176-1196 'Red bags or red containers may be substituted for labels' | Y |  |
| 65 | 03:174 | In-house specimens under UP need no label; label once they leave | osha_29cfr1910_1030.txt l.362 'This exemption only applies while such specimens/containers remain within the facility' | Y |  |
| 66 | 03:176 | Confidential medical record per worker; training records | osha_29cfr1910_1030.txt l.1402-1449, 1467 'Kept confidential' | Y |  |
| 67 | 03:180 | NSPA signed Nov 6, 2000; CDC 62-88% preventable | publ_106_430_needlestick_act.txt l.80-84 '62 to 88 percent of sharps injuries can potentially be prevented'; l.198 | Y |  |
| 68 | 03:180 | Act directed OSHA to revise the standard (four groups of changes) | publ_106_430_needlestick_act.txt l.107-167 'shall be revised as follows' | Y | Act lists six items; book groups them into four (definitions 1-3, plan review 4, log 5, input 6) |
| 69 | 03:191 | Sharps container: closable, puncture resistant, leakproof, labeled | osha_29cfr1910_1030.txt l.587-607 'Closable; Puncture resistant; Leakproof on sides and bottom' | Y |  |
| 70 | 03:197 | Accessible and close; upright; replaced routinely, never overfilled | osha_29cfr1910_1030.txt l.612-627 'Replaced routinely and not be allowed to overfill' | Y |  |
| 71 | 03:199 | Replace at manufacturer's fill line per facility; never push contents down | osha_29cfr1910_1030.txt l.627; niosh_97_111_sharps_containers.txt l.1586 'Overfill level provided and current fill status is readily visible' | Y | SME-care fact 19: two sources (OSHA no-overfill + NIOSH fill level); no fraction printed |
| 72 | 03:200 | FACT-CHECK: replace at the manufacturer's marked fill line | osha_29cfr1910_1030.txt l.627 + niosh_97_111 l.988-989 'changing containers before they are overfilled', l.1586 | Y | cleared with two sources |
| 73 | 03:202 | Close before moving; secondary container; reusable never opened by hand | osha_29cfr1910_1030.txt l.637-662 'shall not be opened, emptied, or cleaned manually' | Y |  |
| 74 | 03:204 | Needle not unscrewed; discard with holder attached | osha_29cfr1910_1030.txt l.297; osha_interp_2002_06_12_tube_holders.txt l.25 'blood tube holders, with needles attached, must be immediately discarded' | Y | interp letter is the direct source for the holder step |
| 75 | 03:205 | FACT-CHECK: single-use holder discarded with needle attached | osha_interp_2002_06_12_tube_holders.txt l.25 'with needles attached ... after the safety feature has been activated' | Y | cleared |
| 76 | 03:207 | Regulated waste definition (liquid blood, squeezable, caked, sharps) | osha_29cfr1910_1030.txt l.122 'items that are caked with dried blood' | Y |  |
| 77 | 03:207 | Waste containers closable, leakproof, labeled; disposal per regulations | osha_29cfr1910_1030.txt l.674-724 'Disposal ... in accordance with applicable regulations' | Y |  |
| 78 | 03:209 | Broken glass by brush and dustpan, tongs or forceps | osha_29cfr1910_1030.txt l.564 'brush and dust pan, tongs, or forceps' | Y |  |
| 79 | 03:213 | Exposure incident: eye, mouth, mucosa, non-intact skin, parenteral | osha_29cfr1910_1030.txt l.59, 113 'piercing mucous membranes or the skin barrier' | Y |  |
| 80 | 03:223 | CDC first-aid steps after needlestick or splash (5 steps) | cdc_occupational_exposure_blood.txt l.53-60 'Irrigate eyes with clean water, saline, or sterile irrigants' | Y |  |
| 81 | 03:225 | Employer ensures skin washed, mucosa flushed immediately | osha_29cfr1910_1030.txt l.292 'flush mucous membranes with water immediately or as soon as feasible' | Y |  |
| 82 | 03:227 | Prompt reporting allows quick evaluation; early treatment matters | osha_factsheet_exposure_incidents.txt l.12-21 'Early reporting is crucial for beginning immediate intervention' | Y |  |
| 83 | 03:235 | Confidential free evaluation: route, source testing, 90-day sample, PEP, counseling | osha_29cfr1910_1030.txt l.959, 1021-1074 'the sample shall be preserved for at least 90 days' | Y |  |
| 84 | 03:237 | Written opinion within 15 days; limited content; rest confidential | osha_29cfr1910_1030.txt l.1124-1142 'within 15 days of the completion of the evaluation' | Y |  |
| 85 | 03:241 | Surfaces decontaminated immediately after a blood/OPIM spill | osha_29cfr1910_1030.txt l.549 'immediately or as soon as feasible ... after any spill' | Y |  |
| 86 | 03:248 | Spill steps: PPE, small vs large, absorb first, EPA disinfectant per label | cdc_env_services_spills.txt l.130-134 'first remove visible organic matter with absorbent material'; cdc_core_ipc_practices.txt l.74 | Y |  |
| 87 | 03:255 | Privacy Rule: national standards; plans, clearinghouses, e-transacting providers | hhs_hipaa_privacy_rule_summary.txt l.49, 69 'any health care provider who transmits health information in electronic form' | Y |  |
| 88 | 03:259 | PHI definition incl. demographics, any form (paper, screen, spoken) | hhs_hipaa_privacy_rule_summary.txt l.85-93 'in any form or media, whether electronic, paper, or oral' | Y |  |
| 89 | 03:259 | De-identified information not restricted | hhs_hipaa_privacy_rule_summary.txt l.97 'no restrictions on the use or disclosure of de-identified' | Y |  |
| 90 | 03:265 | TPO without permission; treatment includes coordination | hhs_hipaa_privacy_rule_summary.txt l.107-113 'provision, coordination, or management of health care' | Y |  |
| 91 | 03:265 | Patient's informal OK lets relative hear info tied to their role | hhs_hipaa_privacy_rule_summary.txt l.121, 126 'informal permission ... directly relevant to that person's involvement' | Y |  |
| 92 | 03:267 | Authorization needed; HHS example: employer pre-employment lab test | hhs_hipaa_privacy_rule_summary.txt l.162 'disclosures to an employer of the results of a pre-employment physical or lab test' | Y |  |
| 93 | 03:271 | Minimum necessary; access set by job role | hhs_hipaa_privacy_rule_summary.txt l.182, 186 'restrict access and uses ... based on the specific roles' | Y |  |
| 94 | 03:271 | Minimum necessary not applied to treatment or to the patient | hhs_hipaa_privacy_rule_summary.txt l.184 'disclosure to or a request by a health care provider for treatment' | Y |  |
| 95 | 03:275 | Safeguards; examples shredding and locks/passcodes | hhs_hipaa_privacy_rule_summary.txt l.237 'shredding documents ... securing medical records with lock and key or pass code' | Y |  |
| 96 | 03:283 | Workforce incl. unpaid trainees/volunteers; training and sanctions | hhs_hipaa_privacy_rule_summary.txt l.233 'employees, volunteers, trainees ... whether or not they are paid' | Y |  |
| 97 | 03:298 | Rights table: access, amendment, accounting, restriction, alt contact, complaint | hhs_hipaa_privacy_rule_summary.txt l.210-222, 239-243 'A covered entity is under no obligation to agree to requests' | Y |  |
| 98 | 03:300 | OCR enforces; civil penalties; criminal for knowing disclosure | hhs_hipaa_privacy_rule_summary.txt l.49, 288, 308 'knowingly obtains or discloses individually identifiable health information' | Y |  |
| 99 | 03:306 | BLS duties list (draw, explain, verify ID, label, database, clean, urine) | bls_ooh_phlebotomists.txt l.7-15 'Explain their work to help relax patients' | Y |  |
| 100 | 03:306 | Some states require accredited program, license or certification | bls_ooh_phlebotomists.txt l.27 'States may require that phlebotomists complete an accredited training program' | Y |  |
| 101 | 03:309 | FACT-CHECK: interpreting/diagnosing/advising outside scope; decline untrained tasks | none in refcache; BLS duties (l.7-15) omit them | SME | printed: 'Interpreting a result, naming a diagnosis ... belongs to the ordering provider' |
| 102 | 03:311 | Some employers require BLS card; course: CPR, AED, rescue breaths | bls_ooh_phlebotomists.txt l.29 'may need to have Basic Life Support certification'; aha_chain_of_survival.txt l.18 'CPR, AED use, and ventilations' | Y |  |
| 103 | 03:319 | JC NPG: respect values and beliefs, treat with dignity | joint-commission-2026-hospital-npg.txt l.1373, 1378 'respects the patient's cultural and personal values, beliefs' | Y |  |
| 104 | 03:320 | Patients may agree/refuse; may know if caregiver is a student | aha_patient_care_partnership.txt l.34-37, 91 'know when they are students, residents or other trainees' | Y |  |
| 105 | 03:329 | Check and record fridge, freezer, room temps daily; testing room before use | cdc_ready_set_test_2024.txt l.718-721 'Check and record temperatures of the refrigerators, freezers, and any rooms' | Y |  |
| 106 | 03:337 | Typical ranges 2-8 °C, -25 to -15 °C, 15-30 °C | cdc_ready_set_test_2024.txt l.758-764 'between 2 and 8 degrees Celsius' | Y |  |
| 107 | 03:339 | Log rules: post, inspect thermometer, alarm no substitute, blank, out-of-range, monthly | cdc_ready_set_test_2024.txt l.786-806 'Do not make up or guess what the temperature was' | Y |  |
| 108 | 03:350 | Certificate of Waiver: follow current manufacturer instructions | cdc_ready_set_test_2024.txt l.172 'follow the most current version of the manufacturer's test instructions' | Y |  |
| 109 | 03:355 | Internal vs external controls described | cdc_ready_set_test_2024.txt l.229-241 'Internal controls (also referred to as built-in or procedural controls)' | Y |  |
| 110 | 03:357 | Controls per manufacturer and each shipment, lot, new person; testers run QC | cdc_ready_set_test_2024.txt l.244-250 'Each new shipment ... Any change in lot numbers ... Each new testing personnel' | Y |  |
| 111 | 03:357 | Failed QC: no patient results until fixed; repeat QC then retest | cdc_ready_set_test_2024.txt l.268-283; joint-commission-2026-hospital-npg.txt l.1636 'not reporting individual patient results unless quality control is acceptable' | Y |  |
| 112 | 03:359 | Record lots/expiry, discard expired, single lot, warm to room temp | cdc_ready_set_test_2024.txt l.734-742 'be sure all reagents come from the same lot' | Y |  |
| 113 | 03:359 | JC: training per waived test; competency at orientation and yearly | joint-commission-2026-hospital-npg.txt l.1667, 1675 'at least at the time of orientation and annually thereafter' | Y |  |
| 114 | 03:367 | Arrest electrical vs heart attack circulation; immediate CPR doubles/triples survival | aha_what_is_cpr.txt l.7, 46-50 'Immediate CPR can double or triple chances of survival' | Y |  |
| 115 | 03:367 | Chain: recognition and activation, early compressions-first CPR, defibrillation | aha_what_is_cpr.txt l.14-17 'Early CPR with an emphasis on chest compressions' | Y |  |
| 116 | 03:374 | Table: 30:2, 100-120/min, ≥2 in; Hands-Only: call, push hard and fast | aha_what_is_cpr.txt l.28-32 'rate of 100 to 120/min and to a depth of at least 2 inches' | Y |  |
| 117 | 03:376 | JC NPG require an emergency management program | joint-commission-2026-hospital-npg-goals-list.txt l.12-14 'The hospital has an emergency management program' | Y |  |
| 118 | 03:377 | FACT-CHECK: code names and activation numbers are facility-specific | none in refcache (JC Goal 3 names the program only) | SME | printed: 'Code names and numbers differ between facilities' |
| 119 | 03:381 | Direct pressure is the key step; stops most external bleeding | medlineplus_bleeding.txt l.33 'The most important step for external bleeding is to apply direct pressure' | Y |  |
| 120 | 03:388 | Pressure, add gauze, raise part, lay faint person down, get help for thinners | medlineplus_bleeding.txt l.32, 71-76 'do not remove it. Simply place another cloth over the first' | Y |  |
| 121 | 03:392 | Fainting: brief loss from low brain flow; triggers fear, pain, anxiety | medlineplus_fainting.txt l.22, 32-34 'Emotional distress; Fear; Severe pain' | Y |  |
| 122 | 03:392 | Warning signs: sounds fade, tunnel vision, nausea, weak, pale, sweaty | medlineplus_fainting.txt l.24 'noises are fading into the background'; who_drawing_blood_2010.txt l.2282 'Pallor or sweating' | Y |  |
| 123 | 03:394 | Ask about prior fainting; such patients lie down | medlineplus_fainting.txt l.46 'Make sure that you are lying down when the test is done'; who_drawing_blood_2010.txt l.1158 | Y |  |
| 124 | 03:396 | Faint during draw: release tourniquet, withdraw needle, prevent fall | who_drawing_blood_2010.txt l.2292 'Discontinue donation'; hamad_venous_collection_complications.txt l.34 'Stop procedure, release tourniquet, discard needle' | FIXED-CITE | WHO says only 'discontinue'; added Hamad for the tourniquet/needle steps |
| 125 | 03:406 | Table: feet up 12 in, 10-15 min, side if vomiting, rise slowly, CPR, call | medlineplus_fainting.txt l.46-63 'Raise the person's feet above the level of their heart (about 12 inches' | Y |  |
| 126 | 03:408 | Do not move fallen patient with head, neck, back or leg injury | medlineplus_bleeding.txt l.77 'do not move the person if there has been a head, neck, back, or leg injury' | Y | sentence sits in the severe-bleeding paragraph; rule is general |
| 127 | 03:409 | FACT-CHECK: fallen patient stays down until nurse/provider assesses | mgh_post_fall_algorithm_2014.txt l.72 'DO NOT MOVE PATIENT UNTIL EXAMINED FOR SAFETY'; fraser_health_post_fall_algorithm.txt l.5 'DO NOT move patient until assessed and injuries stabilized'; also downstate_ven2_venipuncture.txt l.615 (stay with the patient) | FETCHED-Y | cleared in the Task 14 fix round (teaching text): two independent post-fall algorithms say not to move the patient until assessed |
| 128 | 03:413 | Low <70 mg/dL; symptoms list; severe: weakness, confusion, seizures, faint | cdc_low_blood_sugar.txt l.7, 23-28, 31-38 'Blood sugar below 70 mg/dL is considered low' | Y |  |
| 129 | 03:415 | 15-15 rule: 15 g fast carbs (4 oz juice, regular soda, tablets), recheck; fat/fiber slow | cdc_low_blood_sugar_treatment.txt l.10-23 'Foods high in fiber ... and foods high in fat (such as chocolate' | Y |  |
| 130 | 03:415 | Severe lows may need injectable glucagon and emergency care | cdc_low_blood_sugar_treatment.txt l.27-28 'Injectable glucagon is the best way to treat severely low' | Y | 'outside a phlebotomist's role' is framing |
| 131 | 03:415 | Never give food/drink to a patient not fully awake | cdc_low_blood_sugar_treatment.txt l.28 'If the person is awake and able to swallow' | Y | rule stated as the source's condition in reverse |
| 132 | 03:417 | DKA: insulin lack, type 1; thirst, urination, deep breathing, fruity breath | cdc_diabetic_ketoacidosis.txt l.7-26 'Fruity-smelling breath' | Y |  |
| 133 | 03:426 | Reports usually come first from frontline staff involved | ahrq_psnet_reporting_events.txt l.31 'Initial reports often come from the frontline personnel directly involved' | Y |  |
| 134 | 03:426 | Falls and medication errors among most frequently reported | ahrq_psnet_reporting_events.txt l.40 'medication errors and patient falls are among the most frequently reported' | Y |  |
| 135 | 03:431 | JC safety program covers close calls, hazards, serious events | joint-commission-2026-hospital-npg.txt l.471 'close calls ["near misses"] or good catches) to hazardous conditions' | Y |  |
| 136 | 03:432 | Hospitals monitor, report, investigate staff injuries and hazardous spills | joint-commission-2026-hospital-npg.txt l.1725-1730 'Hazardous materials and waste spills and exposures' | Y |  |
| 137 | 03:436 | WHO: report needle or sharps injury immediately | who_drawing_blood_2010.txt l.1064-1066 'DO immediately report any incident or accident linked to a needle' | Y |  |
| 138 | 03:437 | FACT-CHECK: non-sharps incidents reported promptly, within the shift | none in refcache gives a time limit | SME | printed: 'Report an incident as soon as you can, on the same shift' |
| 139 | 03:438 | Record what, when, where, response; log holds details, causes, management | who_drawing_blood_2010.txt l.864-866 'accurate details of the incident, possible causes and management' | Y |  |
| 140 | 03:439 | Leaders provide reporting without retaliation; negligence not excused | joint-commission-2026-hospital-npg.txt l.490-493 'without the risk of retaliation' | Y |  |
| 141 | 03:441 | System works with review/action, feedback, broad reporting, protection | ahrq_psnet_reporting_events.txt l.32-36 'A structured mechanism is in place for reviewing reports' | Y |  |
| 142 | 03:442 | FACT-CHECK: report wording objective, no speculation or blame | partial: WHO l.864-866 'accurate details' | SME | printed: 'Write what you saw, not guesses about cause and not blame' |
| 143 | 03:456 | Q1 key D: patient is reservoir; chronic HBV carriers | cdc_chain_of_infection.txt l.30, 37 | Y |  |
| 144 | 03:468 | Q2 key C: broken skin is portal of entry; gloves guard entry | cdc_chain_of_infection.txt l.89, 102 'mask and gloves are intended to protect' | Y |  |
| 145 | 03:480 | Q3 key B: vaccination strengthens host | cdc_chain_of_infection.txt l.96, 103 'Vaccinations promote development of specific antibodies' | Y |  |
| 146 | 03:492 | Q4 key A: indirect contact via staff hands | cdc_isolation_precautions_2007.txt l.902-911 'Hands of healthcare personnel may transmit pathogens' | Y |  |
| 147 | 03:504 | Q5 key C: breaking any link stops spread | cdc_chain_of_infection.txt l.15-25, 98 | Y |  |
| 148 | 03:516 | Q6 key C: HBV exits through cuts or needles | cdc_chain_of_infection.txt l.57 | Y |  |
| 149 | 03:530 | Q7 key A: Standard Precautions for every patient | cdc_core_ipc_practices.txt l.46, 53 | Y |  |
| 150 | 03:542 | Q8 key B: mask, tissues, separate coughing patient | cdc_core_ipc_practices.txt l.105-106 | Y |  |
| 151 | 03:554 | Q9 key B: ABHS preferred when not soiled | cdc_hand_hygiene_hcp_expanded.txt l.28-31; hot water l.52 | Y |  |
| 152 | 03:566 | Q10 key A: soiled hands washed; OSHA skin wash | cdc_hand_hygiene_hcp_expanded.txt l.34 'When hands are visibly soiled'; osha_29cfr1910_1030.txt l.292 | Y |  |
| 153 | 03:578 | Q11 key B: cover all surfaces, rub dry ~20 s | cdc_hand_hygiene_hcp_expanded.txt l.41-43 | Y |  |
| 154 | 03:590 | Q12 key A: hand hygiene right after glove removal | cdc_hand_hygiene_hcp_expanded.txt l.65-68 'Always clean your hands after removing gloves' | Y |  |
| 155 | 03:590 | Q12 D: disposable gloves not washed for reuse | osha_29cfr1910_1030.txt l.461 | Y |  |
| 156 | 03:602 | Q13 key A: soap and water in C. diff outbreaks | cdc_hand_hygiene_hcp_expanded.txt l.37, 85; cdc_isolation_precautions_2007.txt l.1180-1181 | Y | CDC still prefers ABHS outside outbreaks (H l.82); stem is outbreak-framed |
| 157 | 03:614 | Q14 key B: immediately before touching a patient | cdc_hand_hygiene_hcp_expanded.txt l.20 | Y |  |
| 158 | 03:626 | Q15 key D: antiseptic cleanser now, soap and water later | osha_29cfr1910_1030.txt l.282 | Y |  |
| 159 | 03:640 | Q16 key D: gown first | cdc_ppe_sequence.txt l.8-24 | Y |  |
| 160 | 03:652 | Q17 key A: mask/respirator last before hand hygiene | cdc_ppe_sequence.txt l.40-81 | Y |  |
| 161 | 03:664 | Q18 key D: respirator off after leaving, door closed | cdc_ppe_sequence.txt l.37-38 | Y |  |
| 162 | 03:676 | Q19 key C: gloves cover gown wrist | cdc_ppe_sequence.txt l.23-24 'Extend to cover wrist of isolation gown' | Y |  |
| 163 | 03:688 | Q20 key D: touch inside only, roll inside out | cdc_ppe_sequence.txt l.60-68 'touching inside of gown only; Turn gown inside out' | Y |  |
| 164 | 03:700 | Q21 key D: replace torn glove as soon as feasible | osha_29cfr1910_1030.txt l.456 | Y |  |
| 165 | 03:700 | Q21 C: gloves not washed for reuse | osha_29cfr1910_1030.txt l.461 | Y |  |
| 166 | 03:712 | Q22 key C: mask plus goggles, or chin-length shield | osha_29cfr1910_1030.txt l.515 | Y |  |
| 167 | 03:726 | Q23 key D: fit-tested N95 or higher | cdc_transmission_based_precautions.txt l.26 | Y |  |
| 168 | 03:738 | Q24 key B: mask on entry; influenza droplet | cdc_transmission_based_precautions.txt l.18; cdc_isolation_precautions_2007.txt l.984 'influenza virus' | Y |  |
| 169 | 03:750 | Q25 key A: gown and gloves at entry | cdc_transmission_based_precautions.txt l.9 | Y |  |
| 170 | 03:762 | Q26 key A: shared item cleaned and disinfected | cdc_transmission_based_precautions.txt l.11 | Y |  |
| 171 | 03:774 | Q27 key C: immune colleague draws measles patient | cdc_transmission_based_precautions.txt l.25 | Y |  |
| 172 | 03:786 | Q28 key D: AIIR air handling contains particles | cdc_isolation_precautions_2007.txt l.995-1002 | Y |  |
| 173 | 03:798 | Q29 key C: TBP added to Standard Precautions | cdc_transmission_based_precautions.txt l.5 | Y |  |
| 174 | 03:798 | Q29 B: start on suspicion, adjust with results | cdc_core_ipc_practices.txt l.121 | Y |  |
| 175 | 03:810 | Q30 key A: patient wears mask in transport | cdc_transmission_based_precautions.txt l.19 | Y |  |
| 176 | 03:824 | Q31 key B: written plan, annual review, accessible | osha_29cfr1910_1030.txt l.155-189 | Y |  |
| 177 | 03:836 | Q32 key C: safety-shield needle is engineering control | osha_29cfr1910_1030.txt l.56, 128 | Y |  |
| 178 | 03:848 | Q33 key B: no two-handed recapping = work practice | osha_29cfr1910_1030.txt l.140 | Y |  |
| 179 | 03:860 | Q34 key B: one-handed or mechanical recapping | osha_29cfr1910_1030.txt l.307 | Y |  |
| 180 | 03:872 | Q35 key D: vaccine free; after training; 10 working days | osha_29cfr1910_1030.txt l.959, 992 | Y |  |
| 181 | 03:872 | Q35 B: prescreening cannot be a condition | osha_29cfr1910_1030.txt l.997 | Y |  |
| 182 | 03:884 | Q36 key A: later acceptance honored; form says so | osha_29cfr1910_1030.txt l.1002, 1602 (App. A); HBV fact sheet l.62-67 | Y |  |
| 183 | 03:896 | Q37 key B: gloves for vascular access | osha_29cfr1910_1030.txt l.453 | Y |  |
| 184 | 03:896 | Q37 C: volunteer blood-center exception | osha_29cfr1910_1030.txt l.471-506 | Y |  |
| 185 | 03:908 | Q38 key A: no drinking in exposure work area | osha_29cfr1910_1030.txt l.337 | Y |  |
| 186 | 03:920 | Q39 key D: no food where blood stored | osha_29cfr1910_1030.txt l.342 | Y |  |
| 187 | 03:932 | Q40 key A: safer-device review, front-line input | publ_106_430_needlestick_act.txt l.132-167 | Y |  |
| 188 | 03:944 | Q41 key C: log records type and brand of device | publ_106_430_needlestick_act.txt l.141-154; osha_29cfr1910_1030.txt l.1535-1550 | Y |  |
| 189 | 03:958 | Q42 key B: container accessible, close to use | osha_29cfr1910_1030.txt l.617 | Y |  |
| 190 | 03:970 | Q43 key A: manufacturer's fill line; no overfill | osha_29cfr1910_1030.txt l.627; niosh_97_111 l.1586 | Y |  |
| 191 | 03:972 | FACT-CHECK (Q43): fill line by container maker; no fraction | niosh_97_111 l.1586 'Overfill level provided'; l.988-989 | Y | cleared |
| 192 | 03:984 | Q44 key A: safety engaged, needle discarded with holder | osha_29cfr1910_1030.txt l.297-307; osha_interp_2002_06_12 l.25 | Y |  |
| 193 | 03:986 | FACT-CHECK (Q44): single-use holder discarded with needle | osha_interp_2002_06_12_tube_holders.txt l.25 | Y | cleared |
| 194 | 03:998 | Q45 key D: closable, puncture resistant, leakproof, labeled | osha_29cfr1910_1030.txt l.587-607 | Y |  |
| 195 | 03:1010 | Q46 key C: red bag or fluorescent orange-red label | osha_29cfr1910_1030.txt l.1181-1196 | Y |  |
| 196 | 03:1022 | Q47 key B: brush and dustpan, tongs, forceps | osha_29cfr1910_1030.txt l.564 | Y |  |
| 197 | 03:1034 | Q48 key D: second leakproof labeled container | osha_29cfr1910_1030.txt l.367 | Y |  |
| 198 | 03:1048 | Q49 key B: wash needlestick with soap and water first | cdc_occupational_exposure_blood.txt l.55 | Y |  |
| 199 | 03:1060 | Q50 key C: irrigate eye | cdc_occupational_exposure_blood.txt l.57 | Y |  |
| 200 | 03:1072 | Q51 key C: report right away, medical evaluation | cdc_occupational_exposure_blood.txt l.58-59; exposure fact sheet l.12-21 | Y |  |
| 201 | 03:1084 | Q52 key B: confidential, no-cost evaluation | osha_29cfr1910_1030.txt l.959, 1021 | Y |  |
| 202 | 03:1084 | Q52 D: done by licensed physician or professional | osha_29cfr1910_1030.txt l.969 | Y |  |
| 203 | 03:1096 | Q53 key C: blood into mouth = exposure incident | osha_29cfr1910_1030.txt l.59 | Y |  |
| 204 | 03:1108 | Q54 key C: absorb visible blood, then disinfect | cdc_env_services_spills.txt l.130, 134 | Y |  |
| 205 | 03:1108 | Q54 D: OSHA decontaminate as soon as feasible | osha_29cfr1910_1030.txt l.549 | Y |  |
| 206 | 03:1120 | Q55 key D: label sets dilution and contact time | cdc_core_ipc_practices.txt l.73-74 'dilution, contact time' | Y |  |
| 207 | 03:1135 | Q56 key B: label sheet with names and tests is PHI | hhs_hipaa_privacy_rule_summary.txt l.85-93 | Y |  |
| 208 | 03:1147 | Q57 key B: role-based access; no work reason | hhs_hipaa_privacy_rule_summary.txt l.182, 186 | Y |  |
| 209 | 03:1159 | Q58 key C: employer test results need authorization | hhs_hipaa_privacy_rule_summary.txt l.162 | Y |  |
| 210 | 03:1171 | Q59 key D: spoken info is PHI; private area | hhs_hipaa_privacy_rule_summary.txt l.85, 237 | Y |  |
| 211 | 03:1183 | Q60 key D: shred bin | hhs_hipaa_privacy_rule_summary.txt l.237 | Y |  |
| 212 | 03:1195 | Q61 key B: lock or log off screen | hhs_hipaa_privacy_rule_summary.txt l.237 'pass code' | Y |  |
| 213 | 03:1207 | Q62 key A: right to a copy, with exceptions | hhs_hipaa_privacy_rule_summary.txt l.210 | Y |  |
| 214 | 03:1219 | Q63 key D: patient's informal permission for family | hhs_hipaa_privacy_rule_summary.txt l.121, 126 | Y |  |
| 215 | 03:1231 | Q64 key D: unpaid trainee is workforce | hhs_hipaa_privacy_rule_summary.txt l.233 | Y |  |
| 216 | 03:1243 | Q65 key A: complain to facility and HHS; no retaliation | hhs_hipaa_privacy_rule_summary.txt l.239-243 | Y |  |
| 217 | 03:1255 | Q66 key B: share for treatment | hhs_hipaa_privacy_rule_summary.txt l.111-113 | Y |  |
| 218 | 03:1267 | Q67 key C: labeled photo is PHI; not TPO | hhs_hipaa_privacy_rule_summary.txt l.85, 107-117 | Y |  |
| 219 | 03:1281 | Q68 key A: phlebotomist duties center on collecting, ID, labeling | bls_ooh_phlebotomists.txt l.7-15 | Y | interpretation-by-provider half rests on the FACT-CHECK below (SME) |
| 220 | 03:1283 | FACT-CHECK (Q68): result interpretation outside scope | none in refcache | SME | printed: 'interpreting results belongs to the ordering provider' |
| 221 | 03:1295 | Q69 key B: labeling errors among main collection errors | who_drawing_blood_2010.txt l.536-538 'haemolysis, contamination and inaccurate labelling' | Y |  |
| 222 | 03:1307 | Q70 key A: right to know students; agree or refuse | aha_patient_care_partnership.txt l.34-37, 91 | Y |  |
| 223 | 03:1319 | Q71 key C: respect cultural/personal values and preferences | joint-commission-2026-hospital-npg.txt l.1378 | Y |  |
| 224 | 03:1331 | Q72 key A: scope set by state, facility, training | bls_ooh_phlebotomists.txt l.27 (state requirements only) | Y | state part sourced; facility/training part rests on the FACT-CHECK below (SME) |
| 225 | 03:1333 | FACT-CHECK (Q72): line draws need training; nurse's request does not extend scope | none in refcache (SME-PUNCHLIST row 41 same gap) | SME | printed: 'a colleague's request does not authorize a procedure' |
| 226 | 03:1345 | Q73 key D: check new state's rules | bls_ooh_phlebotomists.txt l.27 'contact your state licensing agency' | Y |  |
| 227 | 03:1357 | Q74 key A: informed adult may refuse care | aha_patient_care_partnership.txt l.91 'your right to consent to or refuse a treatment' | Y |  |
| 228 | 03:1359 | FACT-CHECK (Q74): refusal reported to nurse and documented | downstate_venipuncture_policy.txt l.92-97 'notify the head nurse ... The patient refuses'; l.103-105 'documenting the patients whose blood specimen were not collected' | Y | cleared from cached Downstate VEN-01 |
| 229 | 03:1371 | Q75 key B: no job-related need to know | hhs_hipaa_privacy_rule_summary.txt l.182, 186 | Y |  |
| 230 | 03:1383 | Q76 key B: explain procedure to ease nervous patient | bls_ooh_phlebotomists.txt l.9 | Y |  |
| 231 | 03:1395 | Q77 key D: BLS = CPR and AED | bls_ooh_phlebotomists.txt l.29; aha_chain_of_survival.txt l.18 | Y |  |
| 232 | 03:1397 | FACT-CHECK (Q77): rhythm reading and code drugs are advanced, not BLS | AHA ACLS pages return 403 to WebFetch and curl; no free source cached | SME | printed: 'rhythm interpretation, which belongs to advanced-level training' |
| 233 | 03:1411 | Q78 key B: fridge 2-8 °C | cdc_ready_set_test_2024.txt l.758 | Y |  |
| 234 | 03:1423 | Q79 key D: missed reading left blank | cdc_ready_set_test_2024.txt l.799-800 | Y |  |
| 235 | 03:1435 | Q80 key A: stop, contact supervisor, document | cdc_ready_set_test_2024.txt l.801-803 | Y |  |
| 236 | 03:1447 | Q81 key A: daily check even with alarm | cdc_ready_set_test_2024.txt l.768-771, 793 | Y |  |
| 237 | 03:1459 | Q82 key C: QC with new lot | cdc_ready_set_test_2024.txt l.244-250 | Y |  |
| 238 | 03:1471 | Q83 key A: hold patient results until fixed | cdc_ready_set_test_2024.txt l.268-283; joint-commission-2026-hospital-npg.txt l.1636 | Y |  |
| 239 | 03:1483 | Q84 key A: liquid control tested like patient sample | cdc_ready_set_test_2024.txt l.236-241 | Y |  |
| 240 | 03:1495 | Q85 key C: kit to room temperature | cdc_ready_set_test_2024.txt l.742 | Y |  |
| 241 | 03:1507 | Q86 key B: current manufacturer instructions | cdc_ready_set_test_2024.txt l.172-177 | Y |  |
| 242 | 03:1519 | Q87 key C: orientation and annually | joint-commission-2026-hospital-npg.txt l.1675 | Y |  |
| 243 | 03:1533 | Q88 key D: recognize and activate response first | aha_what_is_cpr.txt l.15 | Y |  |
| 244 | 03:1545 | Q89 key C: 100-120/min | aha_what_is_cpr.txt l.28 | Y |  |
| 245 | 03:1557 | Q90 key B: push hard and fast, center of chest | aha_what_is_cpr.txt l.30-32 | Y |  |
| 246 | 03:1569 | Q91 key C: hospitals run own emergency programs | goals-list l.12-14 | Y | facility-specific codes rest on the FACT-CHECK below (SME) |
| 247 | 03:1571 | FACT-CHECK (Q91): code names facility-specific; any staff may activate | none in refcache | SME | printed: 'code names and activation steps differ between facilities' |
| 248 | 03:1583 | Q92 key A: firm direct pressure | medlineplus_bleeding.txt l.33, 74 | Y |  |
| 249 | 03:1595 | Q93 key A: blood thinner → medical attention; keep pressure | medlineplus_bleeding.txt l.32, 42 (ice wrapped) | Y |  |
| 250 | 03:1607 | Q94 key D: stop draw, protect from fall | who_drawing_blood_2010.txt l.2282-2292; medlineplus_fainting.txt l.24 | Y |  |
| 251 | 03:1619 | Q95 key D: not alert within minutes → emergency help | medlineplus_fainting.txt l.56 | Y |  |
| 252 | 03:1631 | Q96 key B: flat, feet raised, 10-15 min | medlineplus_fainting.txt l.50-52 | Y |  |
| 253 | 03:1633 | FACT-CHECK (Q96): ammonia inhalants not a standard step | medlineplus_fainting.txt l.47-52; downstate_ven2 l.605-614; hamad l.31-37 — none list ammonia | Y | cleared: three fainting procedures omit it; 'only if facility protocol calls for it' is the printed hedge |
| 254 | 03:1645 | Q97 key C: fainting history → lie down for draw | medlineplus_fainting.txt l.46; who_drawing_blood_2010.txt l.1158-1162 'ever fainted during previous injections or blood draws' | FIXED-CITE | StatPearls cite (lie down for panic attacks, not fainting) replaced with WHO 2.2.3 Step 2 |
| 255 | 03:1657 | Q98 key B: low sugar symptoms after fast | cdc_low_blood_sugar.txt l.31-38, 48 | Y |  |
| 256 | 03:1669 | Q99 key D: keep still, call help (leg/hip injury) | medlineplus_bleeding.txt l.77 | Y |  |
| 257 | 03:1671 | FACT-CHECK (Q99): fallen patient kept still until assessed | mgh_post_fall_algorithm_2014.txt l.72 'DO NOT MOVE PATIENT UNTIL EXAMINED FOR SAFETY'; fraser_health_post_fall_algorithm.txt l.5 'DO NOT move patient until assessed and injuries stabilized'; also downstate_ven2_venipuncture.txt l.615 (stay with the patient) | FETCHED-Y | cleared in the Task 14 fix round (Q99): two independent post-fall algorithms say not to move the patient until assessed |
| 258 | 03:1683 | Q100 key C: rest, then rise slowly | medlineplus_fainting.txt l.46, 52 | Y |  |
| 259 | 03:1695 | Q101 key D: DKA signs reported at once | cdc_diabetic_ketoacidosis.txt l.8, 15-21 | Y |  |
| 260 | 03:1707 | Q102 key C: half cup juice (15-15 rule) | cdc_low_blood_sugar_treatment.txt l.11, 19-20 | Y |  |
| 261 | 03:1721 | Q103 key C: near miss reported in safety program | joint-commission-2026-hospital-npg.txt l.471 | Y |  |
| 262 | 03:1733 | Q104 key A: frontline staff report | ahrq_psnet_reporting_events.txt l.31 | Y |  |
| 263 | 03:1745 | Q105 key D: factual entry with time | who_drawing_blood_2010.txt l.864-866 | Y |  |
| 264 | 03:1747 | FACT-CHECK (Q105): objective entries, no blame or speculation | partial: WHO l.864-866 | SME | printed rationale: 'A assigns blame instead of describing the event' |
| 265 | 03:1759 | Q106 key B: report without fear of retaliation | joint-commission-2026-hospital-npg.txt l.490-493 | Y |  |
| 266 | 03:1771 | Q107 key B: hazardous spill/exposure reported internally | joint-commission-2026-hospital-npg.txt l.1730 | Y |  |
| 267 | 03:1783 | Q108 key D: detect safety problems, act on reports | ahrq_psnet_reporting_events.txt l.31, 36 | Y |  |
| 268 | 03:1795 | Q109 key C: patient injuries reported internally | joint-commission-2026-hospital-npg.txt l.1725; who_drawing_blood_2010.txt l.864-866 | Y | 'during the same shift' timing rests on the FACT-CHECK below (SME) |
| 269 | 03:1797 | FACT-CHECK (Q109): non-sharps incidents within same shift | none in refcache gives a time limit | SME | printed: 'As soon as possible, during the same shift' |

## Counts

- Rows: 269 (VERIFY 251, FACT-CHECK 18)
- Y: 254
- FIXED-CITE: 3
- FETCHED-Y: 0
- CHANGED: 0
- SME: 12
- ESCALATE: 0

## Same-line tag edits (FIXED-CITE)

1. 03:136 table tag: `I.B.3.a-c` → `I.B.3.a-c, I.C.1.a` (C. difficile contact example).
2. 03:396: added `+ Hamad Medical Corporation lab guide, Complications, 3. Dizziness / Syncope (hamad_venous_collection_complications.txt)` (WHO Table 4.1 says only 'discontinue').
3. 03:1645 (Q97): `+ StatPearls Phlebotomy NBK574569` → `+ WHO 2010, 2.2.3 Step 2` (StatPearls covers lying down for panic attacks, not fainting).

No printed text changed. No key, option, domain tag or item count changed.

## FACT-CHECKs left for the SME (12)

Scope of practice (03:309, Q68 03:1283, Q72 03:1333); emergency codes facility-specific (03:377, Q91 03:1571); fallen patient stays down until assessed (03:409, Q99 03:1671); same-shift reporting of non-sharps incidents (03:437, Q109 03:1797); objective, blame-free report wording (03:442, Q105 03:1747); BLS vs advanced-course split (Q77 03:1397; AHA ACLS pages return 403).

Cleared with cached sources (6): sharps fill line ×2 (OSHA + NIOSH 97-111), tube holder discarded with needle ×2 (OSHA interpretation 2002-06-12), refusal reported to nurse (Downstate VEN-01), ammonia inhalant not a standard step (MedlinePlus, Downstate VEN-2, Hamad).
