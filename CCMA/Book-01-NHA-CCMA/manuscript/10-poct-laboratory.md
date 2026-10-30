<!-- drafting-notes
Chapter 10, domain d3d, 36 items, outline codes 3D1-3D9 (k111-k121). Drafted 2026-10-28.
Sources: CDC Ready? Set? Test! (2024), CMS CLIA certificate brochure, 42 CFR 493.15,
49 CFR 173.199 and 49 CFR Part 40 (eCFR), MedlinePlus lab-test and encyclopedia pages
(fetched 2026-10-28 into tools/refcache, listed in tools/refcache/_pending/10-poct-laboratory.json),
NIDDK diabetes tests, StatPearls lab-test overview (testing phases only, cross-checked
against the CDC booklet). Written fresh: no test-plan wording, no agency text copied,
no CPT-book wording. No person names (roles only). No figures in this chapter (PLAN.md section 4).
Peak-flow zone percentages are NOT printed (no cached primary source states them); the
peak-flow arithmetic item uses numbers given in its own stem.
Allocation: 3D2 6, 3D4 4, 3D1 5, 3D5 3, 3D3 4, 3D9 3, 3D6 5, 3D7 3, 3D8 3 = 36.
-->

# Chapter 10: Point-of-Care Testing and Laboratory Procedures

Much of the testing in an outpatient office happens a few steps from the exam room. You dip a urine strip, swab a sore throat, check a fingerstick glucose, read a vision chart or coach a patient through a breathing test, and the result is in the chart before the patient leaves. This chapter covers what the exam expects a CCMA to know about that work: the federal rules for simple office tests, quality control, the requisition and the label, how to collect specimens that are not blood, how to store and ship them, how to read and record results, where errors creep in, and the screening tests for vision, hearing, allergies and lung function. Throughout, your role is to prepare, collect, perform as trained, document and report. Interpreting a result for a diagnosis belongs to the provider, and every procedure follows your facility's policy and the provider's order.

## Point-of-care testing and CLIA waived status (3D2) {#ch10-clia-waived}

**Point-of-care testing (POCT)** is testing done right where the patient is being seen, instead of shipping the specimen to an outside laboratory. Speed is the benefit: the provider can act on the result during the visit. The trade-off is that the person running the test is usually not a laboratory scientist, so the rules are built around simple tests and careful technique.

The rules come from the **Clinical Laboratory Improvement Amendments (CLIA)**, passed by Congress in 1988 and administered through CMS (the Centers for Medicare & Medicaid Services). [VERIFY: cms_clia_certificate_brochure (NOTE, p. 1)] CLIA treats any site that tests human specimens to diagnose, prevent or treat disease, or to assess health, as a laboratory, even if it runs a single test, and that site generally needs a CLIA certificate matched to the complexity of its testing. [VERIFY: cms_clia_certificate_brochure (Do I need to have a CLIA certificate?)] A practice that runs only waived tests holds a **Certificate of Waiver**; other certificate types cover provider-performed microscopy and moderate- or high-complexity (nonwaived) testing, and the certificates are generally good for two years. [VERIFY: cms_clia_certificate_brochure (What are the different types of CLIA certificates)]

A **waived test** is a simple procedure with only a slight chance of giving a wrong answer. The Food and Drug Administration decides which tests qualify when it reviews a manufacturer's application. [VERIFY: cms_clia_certificate_brochure (What is a waived test?)] The federal rule describes waived tests as ones cleared for home use, ones so simple and accurate that errors are unlikely, or ones that would not harm the patient if done wrong. [VERIFY: ecfr_42cfr493_15 (b)] The original list in the rule includes nonautomated dipstick or tablet urinalysis, nonautomated fecal occult blood, visual color-comparison urine pregnancy and ovulation tests, nonautomated erythrocyte sedimentation rate, blood glucose by meters cleared for home use, spun microhematocrit and some single-analyte hemoglobin methods. [VERIFY: ecfr_42cfr493_15 (c)] Many more tests have been waived since; the current menu lives in FDA's CLIA database, so check it rather than memorizing a list. [VERIFY: cms_clia_certificate_brochure (Where can I find a list of waived tests?)]

Two duties come with a Certificate of Waiver: follow the manufacturer's instructions for performing the test, and meet the certificate requirements. [VERIFY: ecfr_42cfr493_15 (e)] CDC adds that the instructions you follow must be the most current version, so compare the package insert in each new lot or shipment with the one on file. [VERIFY: cdc_ready_set_test_2024 (Following the Manufacturer's Instructions)] Changing how a cleared test is used (a different specimen type, a skipped step) turns it into "off-label" use that the manufacturer's data no longer support. [VERIFY: cdc_ready_set_test_2024 (Understanding "Off-Label Use" of Waived Tests)] Waived methods also run only on unprocessed specimens, for example whole blood from a fingerstick or a vein, urine, swabs, stool or saliva. [VERIFY: cdc_ready_set_test_2024 (Collecting the Sample)] Some states add their own rules on top of CLIA, so your facility's policy and your state's requirements still apply.

## Quality control for waived tests (3D2) {#ch10-quality-control}

**Quality control (QC)** proves that the test, the supplies and the person running it are producing trustworthy results. Waived tests use two kinds of controls. [VERIFY: cdc_ready_set_test_2024 (What are the Types of Controls?)]

- **Internal (built-in or procedural) controls** are part of the device. A control line in a cassette window or a meter's start-up self-check tells you the test is working, enough sample was applied, the sample moved through the strip, and the electronics are functioning.
- **External controls** are liquid or other materials, made to resemble a patient specimen, that you test exactly as you would a patient's sample. They check the whole process from applying the sample to reading the result, and each must land within the range printed on the control or its insert.

The manufacturer's insert sets the minimum QC schedule. CDC also advises testing controls whenever a shipment of kits arrives, whenever the lot number changes and whenever someone new starts running the test, and the people who test patients are the ones who run QC. [VERIFY: cdc_ready_set_test_2024 (Who Should Perform QC Testing and How Often)] Power outages, equipment trouble and temperature swings are other reasons to run QC.

If a control fails, **patient results wait.** Check that the instructions were followed, look for expired or badly stored reagents and controls, make sure caps were not swapped, follow the troubleshooting steps, and call the supervisor or manufacturer if needed. After the problem is fixed and QC passes, retest the patient samples and only then report. [VERIFY: cdc_ready_set_test_2024 (Actions for Unexpected QC Results)]

Daily habits support QC. Read and record refrigerator, freezer and room temperatures each day; if a reading was missed, leave that space blank rather than guessing. [VERIFY: cdc_ready_set_test_2024 (Temperature Log Instructions)] Check and record expiration dates and discard expired kits; keep all components of a kit from the same lot; let refrigerated reagents and specimens reach room temperature before testing. [VERIFY: cdc_ready_set_test_2024 (Ready?, best practices)] A glucose meter is checked with control solution when a new vial of strips is opened, after the meter is dropped and when a result does not fit how the patient feels. [VERIFY: fda_blood_glucose_monitoring_devices (Control solutions)]

**Proficiency testing** is a different tool: an outside program sends unknown samples so a site can confirm its accuracy against other labs. CDC describes it as a regular external check on testing quality. [VERIFY: cdc_ready_set_test_2024 (Proficiency Testing)]

### Practice set: waived testing and quality control (Q1-Q6)

**Q1.** Under CLIA, which feature makes a laboratory test eligible for waived status?

A. It must be performed by a licensed laboratory scientist
B. It is simple and carries little risk of an erroneous result
C. It requires a specimen that has been centrifuged first
D. It is reported only to the patient's insurance company

### Answer key
**Q1: B** — Correct: CLIA defines waived tests as simple examinations with an insignificant risk of a wrong result, and FDA decides which tests qualify [VERIFY: cms_clia_certificate_brochure (What is a waived test?)]. Why not the others: A describes the staffing that nonwaived testing may need, not what makes a test waived; C is the opposite of the rule, since waived methods use unprocessed specimens; D has nothing to do with test complexity, because results are sent to the provider who ordered them and to the chart.

<!-- TAG: d3d | OUTLINE: 3D2 | TEACH: ch10-clia-waived -->

**Q2.** A family practice holds a CLIA Certificate of Waiver. A new medical assistant asks what the certificate requires when running a rapid test. What is the best answer?

A. Each result must be confirmed by an outside laboratory before it is charted
B. The practice may change the steps if a shortcut saves time
C. A pathologist must sign every result before the provider sees it
D. Staff must follow the current manufacturer's instructions exactly

### Answer key
**Q2: D** — Correct: a waived laboratory must follow the manufacturer's instructions for performing the test, and CDC adds that it must be the most current version of those instructions [VERIFY: ecfr_42cfr493_15 (e)]. Why not the others: A invents a routine confirmation step, when only some results call for confirmatory testing; B describes off-label modification, which leaves the test without the manufacturer's supporting data; C adds a pathologist sign-off that the waiver does not require.

<!-- TAG: d3d | OUTLINE: 3D2 | TEACH: ch10-clia-waived -->

**Q3.** Which test appears on the federal list of waived tests in the CLIA regulations?

A. Nonautomated dipstick urinalysis
B. Throat culture plated and incubated on site
C. Microscopic review of urine sediment by the provider
D. Tissue biopsy examination

### Answer key
**Q3: A** — Correct: the CLIA waived-test list includes dipstick or tablet urinalysis done without automation [VERIFY: ecfr_42cfr493_15 (c)(1)]. Why not the others: B is a culture, which is grown and identified in a nonwaived laboratory; C is provider-performed microscopy, which has its own certificate type; D is high-complexity pathology work, far beyond a waived test.

<!-- TAG: d3d | OUTLINE: 3D2 | TEACH: ch10-clia-waived -->

**Q4.** During a rapid strep test, a line appears in the "C" window of the cassette. What does this line tell the medical assistant?

A. The patient's result is positive for strep
B. The external control solution was run and fell within its range
C. The device worked and enough sample moved through the strip
D. The test kit has passed its proficiency testing

### Answer key
**Q4: C** — Correct: a built-in (internal) control shows that the test is working, that the sample amount was adequate and that the sample moved along the test strip as designed [VERIFY: cdc_ready_set_test_2024 (What are the Types of Controls?)]. Why not the others: A confuses the control line with the test line, which carries the patient result; B describes an external control, a separate material run like a patient sample; D confuses a built-in control with proficiency testing, an outside program of unknown samples.

<!-- TAG: d3d | OUTLINE: 3D2 | TEACH: ch10-quality-control -->

**Q5.** A box of urine pregnancy test kits arrives with a lot number the office has not used before. What should happen before patient testing with the new kits?

A. Run external controls on the new lot
B. Run one patient sample on both lots and average the results
C. Combine the new kits' reagents with the old lot's leftovers
D. Use the new kits right away because the old lot passed QC

### Answer key
**Q5: A** — Correct: CDC advises testing controls with each new shipment and any change in lot number, besides the manufacturer's schedule [VERIFY: cdc_ready_set_test_2024 (Who Should Perform QC Testing and How Often)]. Why not the others: B uses a patient as a control, and averaging hides a failing lot; C mixes components from different lots, which CDC says not to do; D carries the old lot's QC over to a lot that has never been checked.

<!-- TAG: d3d | OUTLINE: 3D2 | TEACH: ch10-quality-control -->

**Q6.** The morning external control on the glucose meter reads outside the range printed on the control bottle. Two patients are waiting for fingerstick tests. What should the medical assistant do?

A. Test the patients and add a note that QC was out of range
B. Rerun the control until one reading falls in range and record that one
C. Report the patients' results but flag them as preliminary
D. Hold patient testing, troubleshoot, and repeat QC before reporting

### Answer key
**Q6: D** — Correct: when controls fail, patient results wait until someone tracks down the cause, corrects it and gets a passing repeat QC [VERIFY: cdc_ready_set_test_2024 (Actions for Unexpected QC Results)]. Why not the others: A releases results from a system known to be failing; B hides the failure instead of finding its cause, such as expired or badly stored strips; C still reports numbers that cannot be trusted.

<!-- TAG: d3d | OUTLINE: 3D2 | TEACH: ch10-quality-control -->

## The requisition, labeling and matching (3D4) {#ch10-requisition-labeling}

Every test starts with an order. Before you collect anything, confirm what was ordered, and if anything about the order looks wrong, ask the person who ordered it. [VERIFY: cdc_ready_set_test_2024 (Considering the Test Order)] Then identify the patient with **at least two patient-specific identifiers**, such as full name and date of birth; similar names are a well-known source of mix-ups. [VERIFY: cdc_ready_set_test_2024 (Considering the Test Order)]

Under the federal CLIA rules, a laboratory tests a patient only on a written or electronic request from an authorized person, and its requisition must ask for: the name or another identifier of the person ordering the test; the patient's name or a unique identifier; the patient's sex, and either age or date of birth; the test or tests wanted; the specimen source, when it matters; the collection date, plus the time when relevant; for a Pap test, the last menstrual period and any earlier abnormal report, treatment or biopsy; and any other detail the test needs to be run and reported correctly. [VERIFY: ecfr_42cfr493_1241 ((a); (c)(1)-(8))] Many forms also ask for the diagnosis code that supports the order; diagnosis codes are ICD-10-CM codes, the system for reporting diagnoses. [VERIFY: cdc_nchs_icd10cm (ICD-10-CM definition)] Your facility's form sets the exact fields, so complete every one it asks for.

**Label at the patient's side.** Label each specimen right after collection, in front of the patient, with at least two identifiers; many labels also show when it was collected and who collected it. If the sample goes straight onto a test device (a strip or cassette), write the patient identifier on the device before you collect. [VERIFY: cdc_ready_set_test_2024 (Labeling Samples)] Never prelabel a stack of empty containers for patients you have not yet seen, and never label at a desk away from the patient.

**Match before it leaves the room.** The name and identifiers on the container must match the requisition and the patient exactly. An unlabeled or mislabeled specimen is a testing problem to document and report, not something to fix by guessing. [VERIFY: cdc_ready_set_test_2024 (Resolving Problems)] Follow your facility's policy, which usually means the specimen is not tested and a new one is collected.

## Collecting nonblood specimens (3D1) {#ch10-nonblood-specimens}

The MA often explains these collections to the patient, hands over the right container and checks that the sample came back correctly. The manufacturer's or laboratory's instructions name the container, the amount and the handling for each test. [VERIFY: cdc_ready_set_test_2024 (Collecting the Sample)]

**Clean-catch (midstream) urine.** The goal is a sample free of skin germs. Steps the patient follows: [VERIFY: medlineplus_urine_crystals_clean_catch (Clean Catch)]

1. Wash and dry the hands, then open the sterile cup without touching its inside.
2. Wipe the genital area with the towelette supplied: the head of the penis (foreskin pulled back), or the inner labia, wiping front to back.
3. Begin voiding into the toilet, pause, then catch the midstream portion in the cup, keeping its rim away from the skin.
4. Fill to the marked line, void the rest into the toilet, then put the lid on.

**First-morning urine** is more concentrated. For a urine pregnancy test, FDA notes it holds more hCG than later samples, which helps an early test turn positive. [VERIFY: fda_home_pregnancy_tests (first morning urine)]

**24-hour urine.** To begin, the patient empties the bladder into the toilet without saving it and notes the clock time. All urine passed over the following 24 hours goes into the container, kept in a refrigerator or on ice. When the 24 hours are up, the patient voids one final time into the container and brings it in. [VERIFY: medlineplus_urine_crystals_clean_catch (24-hour Urine Test)] A missed void means the collection is incomplete; tell the provider rather than turning in a partial sample as complete.

**Stool for occult blood.** The guaiac test (gFOBT) usually needs stool from 2 or 3 different bowel movements; the immunochemical test (FIT) needs one to three, depending on the kit. [VERIFY: medlineplus_fobt (two main types)] Urine must not mix with a guaiac sample. Some guaiac kits come with a list from the provider of things to skip for a set time beforehand: red meat, certain raw fruits and vegetables, vitamin C above 250 mg a day, and some anti-inflammatory pain relievers. [VERIFY: medlineplus_fobt (prepare for the test)]

**Stool culture.** The patient catches the stool in plastic wrap over the toilet bowl or a collection hat, keeps urine, water and toilet tissue out of it, and returns it to the lab as soon as possible. [VERIFY: medlineplus_stool_culture (How the Test is Performed)]

**Throat swab.** The patient tilts the head back and opens wide; the sterile swab is rubbed over the back of the throat near the tonsils. The patient should not use antiseptic mouthwash beforehand. [VERIFY: medlineplus_throat_swab_culture (How the Test is Performed; How to Prepare)] A rapid strep test gives a result in about 10 to 20 minutes; a throat culture is more accurate but takes 24 to 48 hours, and a provider may order one after a negative rapid test. [VERIFY: medlineplus_strep_a_test (Rapid strep test; Throat culture)]

**Nasal swabs.** For an anterior nasal swab, insert the whole collection tip (usually 1/2 to 3/4 inch) into the nostril, rotate it at least 4 times while pressing on the inside wall of the nostril, taking about 15 seconds, and repeat in the other nostril with the same swab. A nasopharyngeal swab is passed parallel to the palate, not upward, by a trained collector. [VERIFY: cdc_covid_clinical_specimen_guidelines (Anterior nasal specimen; NP specimen)] Use the swab packaged with the kit, because a different swab material can interfere with the result. [VERIFY: cdc_ready_set_test_2024 (Using Collection Devices)]

**Sputum.** Sputum is mucus from the lungs, not saliva. The patient rinses the mouth with water, breathes deeply and coughs deeply into a sterile cup; early morning collection is common, and extra fluids the night before can help. [VERIFY: medlineplus_sputum_culture (What happens during a sputum culture?)]

**Wound culture.** A special swab collects cells or pus from the wound; deeper wounds may need a syringe sample or tissue taken by the provider. [VERIFY: medlineplus_bacteria_culture_test (Wound Culture)] A culture grows and identifies the organism, and a **sensitivity** test then shows which antibiotics will work against it. [VERIFY: medlineplus_sensitivity_analysis (Why the Test is Performed)]

### Practice set: orders, labels and nonblood specimens (Q7-Q15)

**Q7.** A medical assistant is about to collect a urine sample for a waived test. Which step best confirms that the specimen comes from the right patient?

A. Asking the patient, "Are you here for the urine test?"
B. Matching the patient's stated name and birth date to the order
C. Checking the patient's name on the sign-in clipboard at the front desk
D. Confirming the patient's room number on the schedule

### Answer key
**Q7: B** — Correct: CDC advises confirming two patient-specific identifiers, for example name and birth date, before any sample is collected [VERIFY: cdc_ready_set_test_2024 (Considering the Test Order)]. Why not the others: A is a yes-or-no question that any patient might answer "yes" to; C relies on a single identifier from a list that may hold similar names; D uses a location, which is not a patient-specific identifier.

<!-- TAG: d3d | OUTLINE: 3D4 | TEACH: ch10-requisition-labeling -->

**Q8.** A waived test is performed by placing a drop of blood directly into a test cassette. When should the cassette be labeled with the patient's identifier?

A. After the result is read
B. When the result is entered into the chart
C. Before the sample is collected
D. At the end of the day with the other cassettes

### Answer key
**Q8: C** — Correct: when a sample is applied straight to a device, CDC advises putting the patient's identifier on the device ahead of the collection [VERIFY: cdc_ready_set_test_2024 (Labeling Samples)]. Why not the others: A leaves an unlabeled device on the counter while it develops; B delays the label until after the result has already been read; D invites a mix-up between several unlabeled devices.

<!-- TAG: d3d | OUTLINE: 3D4 | TEACH: ch10-requisition-labeling -->

**Q9.** A medical assistant is completing a requisition for a urine culture to send to a reference laboratory. Besides the patient's name, the ordering provider and the test, which item does the federal CLIA rule say the requisition must ask for?

A. The pharmacy where the patient fills prescriptions
B. The patient's emergency contact
C. The patient's copay amount
D. Where the specimen came from and the date it was collected

### Answer key
**Q9: D** — Correct: the CLIA test-request rule lists the specimen source (when appropriate) and the date of collection among the items a requisition must ask for [VERIFY: ecfr_42cfr493_1241 ((c)(5)-(6))]. Why not the others: A belongs to prescription routing, not a lab order; B is registration information the lab does not need to run a test; C is a billing detail collected at check-in, not on the requisition.

<!-- TAG: d3d | OUTLINE: 3D4 | TEACH: ch10-requisition-labeling -->

**Q10.** A urine container reaches the in-office lab area with a label whose date of birth differs from the date of birth on the requisition. What should the medical assistant do?

A. Withhold testing, report the mismatch and follow policy for recollection
B. Correct the label to match the requisition and run the test
C. Run the test and note the mismatch in the result comments
D. Ask a coworker which of the two dates of birth is more likely to be correct

### Answer key
**Q10: A** — Correct: a mislabeled specimen is a problem to document and report, and policy usually calls for a new collection rather than testing [VERIFY: cdc_ready_set_test_2024 (Resolving Problems)]. Why not the others: B guesses at identity after the fact, which is how specimens end up on the wrong patient; C produces a result that cannot be tied to one patient; D replaces verification with an opinion.

<!-- TAG: d3d | OUTLINE: 3D4 | TEACH: ch10-requisition-labeling -->

**Q11.** A patient has cleaned the genital area with the wipe for a clean-catch urine sample. What should the patient do next?

A. Fill the cup with the first urine that comes out
B. Fill the cup halfway, then finish in the toilet before capping
C. Start urinating into the toilet, then collect the midstream portion
D. Pour urine from a clean toilet hat into the cup

### Answer key
**Q11: C** — Correct: in a clean catch the first few seconds of urine go into the toilet to rinse away skin germs, and the middle of the stream goes into the cup [VERIFY: medlineplus_urine_crystals_clean_catch (Clean Catch)]. Why not the others: A collects the first stream, which carries the most skin contamination; B skips the initial flush into the toilet; D passes the urine through a nonsterile container.

<!-- TAG: d3d | OUTLINE: 3D1 | TEACH: ch10-nonblood-specimens -->

**Q12.** A patient will start a 24-hour urine collection at 7 a.m. on Monday. What should the patient do with the 7 a.m. void?

A. Save it in the container as the first sample
B. Flush it and write down the time
C. Save it in a separate cup to bring in
D. Skip urinating until the container is cold

### Answer key
**Q12: B** — Correct: the collection begins with an empty bladder: that opening void goes down the toilet with its clock time noted, and everything after it is kept [VERIFY: medlineplus_urine_crystals_clean_catch (24-hour Urine Test)]. Why not the others: A includes urine the bladder held before the clock started, which stretches the sample past a single day; C still collects the urine that should be discarded; D delays the start and has no basis in the instructions.

<!-- TAG: d3d | OUTLINE: 3D1 | TEACH: ch10-nonblood-specimens -->

**Q13.** A provider orders a guaiac fecal occult blood test (gFOBT) kit for home use. Which instruction should the medical assistant reinforce?

A. Collect one sample from a single bowel movement only
B. Mix a little water into the stool so it spreads evenly on the card
C. Avoid listed foods and medicines, and keep urine out of the sample
D. Refrigerate the finished cards for one week before mailing them back

### Answer key
**Q13: C** — Correct: for some guaiac tests the provider lists foods, vitamin C and medicines to avoid, and urine must not mix with the stool [VERIFY: medlineplus_fobt (prepare for the test)]. Why not the others: A matches some FIT kits, while gFOBT usually needs two or three separate bowel movements; B dilutes the specimen; D adds a delay and a storage step the kit does not call for.

<!-- TAG: d3d | OUTLINE: 3D1 | TEACH: ch10-nonblood-specimens -->

**Q14.** A provider orders a throat swab for suspected strep throat. Where should the swab make contact?

A. The inside of each cheek
B. The back of the throat near the tonsils
C. The top surface of the tongue, near the tip
D. The front of the nasal passage

### Answer key
**Q14: B** — Correct: the sterile swab is rubbed over the back of the throat near the tonsils, where the bacteria are found [VERIFY: medlineplus_throat_swab_culture (How the Test is Performed)]. Why not the others: A collects cheek cells and saliva, which miss the infected area; C samples the tongue, which is not where the infection sits; D is where an anterior nasal sample comes from, not a throat sample.

<!-- TAG: d3d | OUTLINE: 3D1 | TEACH: ch10-nonblood-specimens -->

**Q15.** A patient is to give a sputum sample for culture. Which instruction is correct?

A. Spit saliva from the mouth into the cup until it reaches the fill line
B. Gargle with antiseptic mouthwash first, then spit into the cup
C. Collect the sample right after eating breakfast
D. Rinse the mouth with water, then cough deeply into the sterile cup

### Answer key
**Q15: D** — Correct: the patient rinses with water, breathes deeply and coughs deeply to bring up mucus from the lungs into a sterile cup [VERIFY: medlineplus_sputum_culture (What happens during a sputum culture?)]. Why not the others: A gathers spit from the mouth rather than mucus from the lungs; B adds an antiseptic that can affect what grows in the culture; C ignores the advice to hold food for one to two hours ahead of the test.

<!-- TAG: d3d | OUTLINE: 3D1 | TEACH: ch10-nonblood-specimens -->

## Handling, storage, transport and chain of custody (3D5, 3D4) {#ch10-handling-transport}

A good collection can still be ruined after it leaves the room. Handle every specimen as potentially infectious, wear the right PPE, and keep work surfaces disinfected. [VERIFY: cdc_ready_set_test_2024 (Safety Issues)]

**Temperature.** CDC describes typical storage ranges: a specimen refrigerator kept between 2 and 8 °C (36 and 46 °F), a freezer often between -25 and -15 °C (-13 and 5 °F), and testing and storage rooms between 15 and 30 °C (59 and 86 °F). [VERIFY: cdc_ready_set_test_2024 (Temperature Log Instructions)] The right range for any one product is the one in its instructions, so check the insert before storing. To convert a Celsius reading: °F = °C x 9 / 5 + 32.

**Timing.** Some specimens must reach the lab quickly (a stool culture goes back as soon as possible), and some must be kept cold (a 24-hour urine stays refrigerated or on ice). [VERIFY: medlineplus_stool_culture (How the Test is Performed)] Record what the specimen is, when it was collected and how it was stored.

**Shipping.** A specimen sent to a reference lab by courier or mail is often shipped as a Category B infectious substance in **triple packaging**: a leakproof primary container, absorbent material around it, a leakproof secondary package, and a rigid outer package with cushioning. [VERIFY: ecfr_49cfr173_199_category_b ((a) and (b))] Keep a record that links each referred specimen to the patient, the lab, the test and the date sent, and track when the result comes back. [VERIFY: cdc_ready_set_test_2024 (Confirmatory or Supplemental Testing)]

**Chain of custody.** When a result could end up in court or in a hiring decision, as with a workplace drug screen, every hand-off is documented. Under the federal transportation drug-testing rules, the chain of custody is the paper trail on the custody and control form that follows the urine specimen from the moment the donor hands it to the collector until it is destroyed. [VERIFY: ecfr_49cfr40_3_definitions (Chain of custody)] In that program the collector reads the temperature strip on the cup within 4 minutes, with an acceptable range of 90 to 100 °F, seals the bottles with tamper-evident seals, and has the donor initial them. [VERIFY: ecfr_49cfr40_drug_testing (40.65(b); 40.71)] Your facility's chain-of-custody procedure may differ by program, so follow its form step by step. A positive screening result is usually followed by a more accurate confirmatory test. [VERIFY: medlineplus_drug_testing (What do the results mean?)]

## Common waived tests and reading results (3D3) {#ch10-results}

Results come in two forms. **Quantitative** results are numbers with units (a glucose in mg/dL). **Qualitative** results are words: positive, negative, reactive, nonreactive or invalid. [VERIFY: cdc_ready_set_test_2024 (Reading the Results)] Record a quantitative result with its units, and write qualitative results as words or standard abbreviations ("Positive" or "Pos," "Negative" or "Neg"), not as + or - symbols. [VERIFY: cdc_ready_set_test_2024 (Recording Results)] If a test has to be repeated, record the first (invalid) result, fix the problem, retest, and record the repeat; report only the final acceptable result.

**Reference ranges.** A reference range is the span of results found in healthy people, and it varies between laboratories and methods, so compare a result with the range printed on that report. A value outside the range is not always a disease, and a value inside it is not a guarantee of health; that judgment is the provider's. [VERIFY: medlineplus_understand_lab_results (What is a reference range?)] Your job is to recognize in-range versus out-of-range, document accurately and report out-of-range results to the provider per policy.

**Critical values** are results that need immediate evaluation or treatment. Know which tests in your office have them, alert the provider promptly, and document when and to whom you reported. [VERIFY: cdc_ready_set_test_2024 (Guidelines for Critical Values)] A result given by phone is documented and followed by a written report. [VERIFY: cdc_ready_set_test_2024 (Issuing Test Results)]

Typical values for common waived and office tests (cited source's numbers; your lab's report rules):

| Test | Typical expected finding | Notes |
|---|---|---|
| Urine dipstick | Glucose, ketones, protein and bilirubin usually not detected; nitrites, white cells, red cells and hemoglobin not normally present [VERIFY: medlineplus_urinalysis (Normal Results)] | Color ranges from nearly colorless to dark yellow; some foods and medicines change it |
| Fasting plasma glucose | 99 mg/dL or below; 100 to 125 mg/dL is the prediabetes range; 126 mg/dL or above is the diabetes range [VERIFY: niddk_diabetes_tests_diagnosis (Fasting Plasma Glucose)] | Fasting means at least 8 hours without food |
| Hemoglobin A1C | Below 5.7% typical; 5.7% to 6.4% prediabetes; 6.5% or higher diabetes [VERIFY: medlineplus_a1c_test (What do the results mean?)] | No fasting needed |
| Total cholesterol, adults 20 and older | Less than 200 mg/dL [VERIFY: medlineplus_cholesterol_levels (What do the results mean?)] | Fasting of 9 to 12 hours may be ordered |
| Hematocrit | Reported as the percent of blood made of red cells; normal varies by sex, age, altitude and smoking [VERIFY: medlineplus_hematocrit_test (What do the results mean?)] | Spun microhematocrit is a waived method |
| Hemoglobin | Range varies by lab, age and sex [VERIFY: medlineplus_hemoglobin_test (What do the results mean?)] | Living at high altitude can raise it |
| Urine hCG (pregnancy) | Negative or positive | Testing too early can give a false negative [VERIFY: fda_home_pregnancy_tests (negative test results)] |

## Testing errors before, during and after the test (3D9) {#ch10-testing-errors}

Laboratories group errors by phase: **preanalytical** (before the test is run), **analytical** (while it runs) and **postanalytical** (verifying, recording and communicating the result). [VERIFY: statpearls_lab_test_overview (Quality control across phases)] Most office errors happen outside the analytical step, which is why so much of this chapter is about the steps around the test.

**Before the test (preanalytical).** Wrong patient or missing identifiers; an unlabeled or mislabeled specimen; the wrong container or a substitute swab; prep not followed (a "fasting" patient who ate); a contaminated clean catch; a specimen stored at the wrong temperature or held too long; reagents used cold, expired or mixed between lots. [VERIFY: cdc_ready_set_test_2024 (Preparing the Patient; Collecting the Sample)] Ask whether the patient followed the pretest instructions before you collect.

**During the test (analytical).** Skipped or reordered steps, failed QC, or reading at the wrong time. Use a timer: reading too early can give an invalid or false-negative result; reading too late can show a false positive from overdeveloped color, a false negative from a faded reaction, or an invalid result. [VERIFY: cdc_ready_set_test_2024 (Performing the Test)] Repeat a test that gives an invalid result, a result that does not fit the patient's clinical picture, or a value beyond the meter's measurable range. [VERIFY: cdc_ready_set_test_2024 (Actions for Invalid or Questionable Test Results)]

**After the test (postanalytical).** Transcribing a result into the wrong chart, typing the wrong number or units, using + and - symbols that are misread, sending a report to someone not authorized to see it, or a delayed call on a critical value. [VERIFY: cdc_ready_set_test_2024 (Recording Results; Issuing Test Results)] Read back numbers, recheck the chart against the patient's identifiers, and report problems so trends can be found and fixed. [VERIFY: cdc_ready_set_test_2024 (Resolving Problems)]

### Practice set: handling, results and errors (Q16-Q25)

**Q16.** The digital display on the specimen refrigerator reads 5 °C, but the office's temperature log is kept in °F. What should the medical assistant record?

A. 41 °F
B. 46 °F
C. 50 °F
D. 59 °F

### Answer key
**Q16: A** — Correct: °F = °C x 9 / 5 + 32, so 5 x 9 = 45, 45 / 5 = 9 and 9 + 32 = 41 °F, which sits inside CDC's typical refrigerator range of 36 to 46 °F [VERIFY: cdc_ready_set_test_2024 (Temperature Log Instructions)]. Why not the others: B copies the upper limit of the range instead of converting the reading; C doubles 5 and adds 40, a rough shortcut that overshoots; D is the low end of the typical room-temperature range, not this reading.

<!-- TAG: d3d | OUTLINE: 3D5 | TEACH: ch10-handling-transport -->

**Q17.** A urine culture is being shipped to a reference laboratory in triple packaging. What belongs between the leakproof primary container and the secondary packaging?

A. The completed requisition in an open envelope
B. Enough absorbent material to soak up a leak
C. A frozen gel pack placed directly against the cup
D. A second specimen from the same patient

### Answer key
**Q17: B** — Correct: in Category B triple packaging, absorbent material sits around the primary receptacle, inside the secondary packaging [VERIFY: ecfr_49cfr173_199_category_b ((b)(2))]. Why not the others: A puts paperwork where a leak would soak it, instead of outside the secondary package; C is not the layer the rule describes, and direct contact can freeze a specimen meant to stay cool; D adds a second container where the absorbent layer belongs.

<!-- TAG: d3d | OUTLINE: 3D5 | TEACH: ch10-handling-transport -->

**Q18.** An employer sends a new hire for a urine drug screen that requires chain of custody. What is the purpose of the chain-of-custody form?

A. To document every person who handles the specimen from collection on
B. To record the employee's health insurance details for the billing office
C. To list the medicines the employee has taken this month
D. To replace the specimen label on the collection cup

### Answer key
**Q18: A** — Correct: chain of custody is the documented record of the specimen's handling from the time the donor gives it to the collector until it is destroyed [VERIFY: ecfr_49cfr40_3_definitions (Chain of custody)]. Why not the others: B is a billing record that tracks nothing about the specimen; C may be gathered elsewhere, but it does not trace who handled the specimen; D removes the identifying label, when the form works alongside a sealed, labeled container.

<!-- TAG: d3d | OUTLINE: 3D5 | TEACH: ch10-handling-transport -->

**Q19.** A patient's fasting plasma glucose, run on a lab method, is 112 mg/dL. On the NIDDK chart, which range does this value fall in?

A. Normal range
B. Low (hypoglycemia) range
C. Diabetes range
D. Prediabetes range

### Answer key
**Q19: D** — Correct: NIDDK lists 100 to 125 mg/dL as the prediabetes range for fasting plasma glucose, so the MA documents the value and reports it to the provider [VERIFY: niddk_diabetes_tests_diagnosis (Fasting Plasma Glucose)]. Why not the others: A is 99 mg/dL or below; B describes values below normal, not above it; C starts at 126 mg/dL.

<!-- TAG: d3d | OUTLINE: 3D3 | TEACH: ch10-results -->

**Q20.** A rapid influenza test is positive. How should the medical assistant record the result?

A. As "+" in the result field
B. As a check mark next to the test name
C. As the word "Positive" (or "Pos")
D. As "1" to show one line appeared

### Answer key
**Q20: C** — Correct: CDC advises writing qualitative results as words or standard abbreviations rather than plus or minus signs [VERIFY: cdc_ready_set_test_2024 (Recording Results)]. Why not the others: A is a symbol that is easy to misread or lose; B does not say what the result was; D records a number for a qualitative result.

<!-- TAG: d3d | OUTLINE: 3D3 | TEACH: ch10-results -->

**Q21.** A fingerstick test run in the office returns a value that is on the office's critical-value list. What should the medical assistant do first?

A. Enter the result in the chart and let the provider see it at the end of clinic
B. Repeat the test three times and average the results
C. Call the patient's pharmacy about the result
D. Notify the provider promptly and document when and to whom it was reported

### Answer key
**Q21: D** — Correct: a critical value needs prompt attention, so staff alert the provider right away and document the time and the person told [VERIFY: cdc_ready_set_test_2024 (Guidelines for Critical Values)]. Why not the others: A delays a result that needs immediate evaluation; B delays the report and averaging is not how a result is confirmed; C shares the result with someone who is not the treating provider.

<!-- TAG: d3d | OUTLINE: 3D3 | TEACH: ch10-results -->

**Q22.** On a routine urine dipstick, which finding is outside the expected result and should be reported to the provider?

A. Pale yellow color
B. No glucose detected
C. Nitrite detected
D. No ketones detected

### Answer key
**Q22: C** — Correct: nitrites are not normally found in urine, so a nitrite pad that turns positive is an out-of-range finding to document and report [VERIFY: medlineplus_urinalysis (Normal Results)]. Why not the others: A falls within normal urine color; B is expected, since glucose is usually not detectable; D is expected, since ketones are usually not detectable.

<!-- TAG: d3d | OUTLINE: 3D3 | TEACH: ch10-results -->

**Q23.** A medical assistant gets busy and reads a rapid test cassette 15 minutes after the reading window in the instructions closed. What is the problem?

A. The reaction may have overdeveloped or faded, so the result is unreliable
B. The cassette must be refrigerated for an hour before it can be read
C. The control line becomes more accurate the longer the cassette is left to sit
D. A late reading is acceptable as long as the room was kept warm

### Answer key
**Q23: A** — Correct: reading after the stated time can show a false positive from overdeveloped color, a false negative from a faded reaction, or an invalid result [VERIFY: cdc_ready_set_test_2024 (Performing the Test)]. Why not the others: B invents a storage step that does nothing for a late reading; C assumes waiting improves a result, when timing is fixed by the manufacturer; D treats room temperature as a reason to ignore the timer.

<!-- TAG: d3d | OUTLINE: 3D9 | TEACH: ch10-testing-errors -->

**Q24.** Which of these is a preanalytical error?

A. A result is typed into the wrong patient's chart
B. A patient eats breakfast before a fasting glucose test
C. A positive result is recorded with a plus sign
D. A critical result is reported to the provider an hour late

### Answer key
**Q24: B** — Correct: errors in patient preparation happen before the test is run, which is the preanalytical phase [VERIFY: statpearls_lab_test_overview (Quality control across phases)]. Why not the others: A happens after testing, when the result is recorded; C is a recording problem after the test; D is a communication delay after the result exists.

<!-- TAG: d3d | OUTLINE: 3D9 | TEACH: ch10-testing-errors -->

**Q25.** A correctly performed hemoglobin result is entered into the record of a different patient with a similar name. In which phase did the error occur?

A. Postanalytical
B. Preanalytical
C. Analytical
D. Proficiency testing

### Answer key
**Q25: A** — Correct: recording and reporting a result belong to the postanalytical phase, after the test itself [VERIFY: statpearls_lab_test_overview (Quality control across phases)]. Why not the others: B covers steps before the test, such as identifying the patient and collecting the sample; C is the run itself, which went correctly here; D is an outside accuracy program, not a phase of patient testing.

<!-- TAG: d3d | OUTLINE: 3D9 | TEACH: ch10-testing-errors -->

## Vision tests (3D6) {#ch10-vision}

**Distance acuity (Snellen chart).** The patient stands or sits 20 feet (6 meters) from the chart; shorter rooms use special charts made for a shorter distance. [VERIFY: medlineplus_visual_acuity_test (first paragraph)] Steps:

1. For **uncorrected** acuity, the patient removes glasses or contacts. For **corrected** acuity, the patient wears them. Record which one you measured.
2. The patient keeps both eyes open and covers one eye with a palm, a card or a small paddle.
3. Test one eye at a time, reading aloud the smallest line the patient can see; patients who cannot read use a chart of numbers, shapes or pictures. [VERIFY: medlineplus_visual_acuity_test (How the Test is Performed)]

Acuity is written as a fraction. The top number is the testing distance; the bottom number is how far away someone with normal sight could stand and still read that same line. So 20/20 is considered normal, and 20/40 means the patient read at 20 feet what a person with normal vision reads at 40 feet. A patient who misses a letter or two on the smallest line read is still credited with that line. [VERIFY: medlineplus_visual_acuity_test (Normal Results)]

**Near vision.** The patient reads a card held about 14 inches from the face; this screens for farsightedness and for presbyopia, the age-related loss of close focus that often begins around age 45. [VERIFY: medlineplus_vision_screening (Close-up vision test; Presbyopia)]

**Color vision.** The common test uses Ishihara plates, cards of colored dots that hide a number or symbol. The patient covers one eye and names the symbol on each plate held about 14 inches away; patients who wear glasses keep them on. [VERIFY: medlineplus_color_vision_test (How the Test is Performed)]

**Children.** Screening of near and far vision may begin at about ages 3 to 5 in a child who can describe what is on the chart. [VERIFY: medlineplus_vision_screening (In general)] Patients should bring their glasses or contacts to a screening. [VERIFY: medlineplus_vision_screening (prepare for vision screening)]

## Hearing tests (3D6) {#ch10-hearing}

In a primary care office, a hearing screen may be as simple as a **whisper test**, checking how well the patient hears whispered words in each ear. [VERIFY: medlineplus_hearing_tests_adults (What happens during a hearing test?)]

**Pure-tone audiometry** uses an audiometer and headphones. Tones of set pitches and loudness go to one ear at a time, and the patient signals (raises a hand, presses a button or says "yes") each time a tone is heard; the softest level heard at each pitch is graphed as an audiogram. [VERIFY: medlineplus_audiometry (Pure tone testing)] Loudness is measured in decibels (dB) and pitch in hertz (Hz). In detailed audiometry, hearing every test tone between 250 and 8,000 Hz at a level of 25 dB or quieter is described as normal. [VERIFY: medlineplus_audiometry (Normal Results)] Screening should happen in a quiet room so background noise does not mask the tones.

**Tuning fork tests** compare air conduction (sound traveling through the ear canal) with bone conduction (vibration through the skull bones). Normal hearing is better through air; hearing better through bone suggests something, such as wax or fluid, is blocking sound from the inner ear. [VERIFY: medlineplus_hearing_tests_adults (Tuning fork tests)] That blocked pattern is **conductive** hearing loss; damage to the inner ear or hearing nerve is **sensorineural** loss. [VERIFY: medlineplus_hearing_tests_adults (three main types of hearing loss)]

**Tympanometry** measures how the eardrum moves with changes in air pressure, and **otoacoustic emissions (OAE)** testing, often used in newborn screening, checks the inner ear's response to sound. [VERIFY: medlineplus_audiometry (Tympanometry; Considerations)]

## Allergy skin testing (3D7) {#ch10-allergy}

Allergy skin tests show which allergens trigger a patient's reactions. They are ordered and interpreted by the provider; depending on state rules and facility policy, the MA may prepare the patient, apply or time tests, and watch for reactions.

**Before the test.** Antihistamines, prescription or over-the-counter, can blunt a skin test, so the provider tells the patient which medicines to stop and when. Medicines such as asthma inhalers and nasal steroids usually do not need to be stopped. [VERIFY: medlineplus_allergy_testing_skin (How to Prepare for the Test)]

**Scratch (prick) test.** Small drops of allergen go on the forearm or back, and the skin is lightly pricked or scratched through each drop. A positive reaction is a red, raised bump called a **wheal**, which typically shows up 15 to 20 minutes after the prick. [VERIFY: medlineplus_allergy_testing_skin (skin prick test)] This is the most common skin test. [VERIFY: medlineplus_allergy_skin_test (allergy scratch test)]

**Intradermal test.** A small amount of allergen is injected just under the skin surface, usually on the upper arm, and the site is watched for a reaction. It is more likely used for insect venom or penicillin allergy, or when a prick test was negative but the provider still suspects an allergy. It is not used for food allergy, because of false positives and the risk of a severe reaction. [VERIFY: medlineplus_allergy_testing_skin (intradermal skin test)]

**Patch test.** Patches holding suspected allergens stay on the skin for about 48 hours to look for contact dermatitis, with a later visit to read the area. [VERIFY: medlineplus_allergy_testing_skin (Patch testing)]

**Safety.** Anaphylaxis is rare with skin testing but can be life threatening, which is why testing happens where emergency equipment is ready. [VERIFY: medlineplus_allergy_skin_test (Are there any risks to the test?)] Watch the patient during the reading period and report hives beyond the test sites, wheezing, throat tightness or faintness at once.

## Spirometry and peak flow (3D8) {#ch10-spirometry-peak-flow}

**Spirometry** measures how much air a patient can blow out and how fast. The patient sits, wears a nose clip and breathes through a mouthpiece connected to the spirometer; some maneuvers are quiet breathing and others are forced breaths after a full inhalation. [VERIFY: medlineplus_pulmonary_function_tests (How the Test is Performed)] Common measurements include forced vital capacity (FVC) and forced expiratory volume in 1 second (FEV1). [VERIFY: medlineplus_pulmonary_function_tests (Normal Results)] Results are compared with predicted values for the patient's age, sex, height and weight, which is why accurate height and weight matter. [VERIFY: medlineplus_pulmonary_function_tests (Normal Results)]

Preparation: no heavy meal before the test and no smoking for 4 to 6 hours; the provider gives specific instructions about holding bronchodilators or other inhaled medicines. [VERIFY: medlineplus_pulmonary_function_tests (How to Prepare for the Test)] During the test, coach the patient to seal the lips tightly around the mouthpiece, since a poor seal can produce inaccurate results. [VERIFY: medlineplus_pulmonary_function_tests (How the Test will Feel)] Forced breathing can cause brief lightheadedness, shortness of breath or coughing, so the patient stays seated and you watch for distress. The test is not given to someone with a recent heart attack, certain other heart disease or a recent collapsed lung; flag these for the provider. [VERIFY: medlineplus_pulmonary_function_tests (Risks)]

**Peak flow** is the fastest rate a patient can blow air out, measured with a small handheld meter, often by patients with asthma at home. [VERIFY: medlineplus_peak_flow_meter_use (How to Measure Peak Flow)] Steps to teach:

1. Reset the indicator to the lowest number on the scale and stand up straight.
2. Take the deepest possible breath, seal the lips around the mouthpiece (tongue clear of the opening) and blow out once, as hard and fast as possible.
3. Repeat for three blows in all, and record the highest of the three; a blow with a cough or a technique error is not written down but redone.

[VERIFY: medlineplus_peak_flow_meter_use (How to Measure Peak Flow)] A patient's **personal best** comes from daily readings over 2 to 3 weeks while asthma is under control. [VERIFY: medlineplus_peak_flow_meter_use (Find Your Personal Best)] Daily readings are compared with that number using the green, yellow and red zones on the provider's asthma action plan, and a patient who uses meters in more than one place should use the same brand. [VERIFY: medlineplus_peak_flow_habit (Use Your Peak Flow Meter Every Day)] Many children younger than 5 have trouble using a meter. [VERIFY: medlineplus_peak_flow_meter_use (How to Measure Peak Flow)]

### Practice set: vision, hearing, allergy and lung function (Q26-Q36)

**Q26.** A medical assistant sets up a standard Snellen chart for a distance acuity screen. How far from the chart should the patient be?

A. 10 feet
B. 14 feet
C. 20 feet
D. 30 feet

### Answer key
**Q26: C** — Correct: the standard Snellen test is read from 20 feet (6 meters) [VERIFY: medlineplus_visual_acuity_test (first paragraph)]. Why not the others: A needs a special chart made for shorter distances; B confuses the 14-inch near-vision card with the distance chart; D lengthens the distance, so the fraction no longer means what it should.

<!-- TAG: d3d | OUTLINE: 3D6 | TEACH: ch10-vision -->

**Q27.** A patient's right eye measures 20/40 on a Snellen chart. What does this mean?

A. The patient read at 40 feet what a person with normal vision reads at only 20 feet
B. The patient read at 20 feet what a person with normal vision reads at 40 feet
C. The patient read 20 of the 40 letters on the chart
D. The patient has twice the normal visual acuity in that eye

### Answer key
**Q27: B** — Correct: the top number is the testing distance and the bottom number is how far away normal sight could read that line [VERIFY: medlineplus_visual_acuity_test (Normal Results)]. Why not the others: A reverses the two numbers; C treats the fraction as a letter count; D reverses the meaning, since a bigger bottom number means poorer acuity.

<!-- TAG: d3d | OUTLINE: 3D6 | TEACH: ch10-vision -->

**Q28.** The provider orders uncorrected distance visual acuity for a patient who wears glasses. How should the medical assistant perform it?

A. Leave the glasses on and test both eyes together
B. Leave the glasses on and test each eye separately
C. Remove the glasses and test both eyes together
D. Remove the glasses and test each eye separately

### Answer key
**Q28: D** — Correct: uncorrected acuity is measured without glasses or contacts, one eye at a time with the other eye covered [VERIFY: medlineplus_visual_acuity_test (How the Test is Performed)]. Why not the others: A measures corrected vision and skips the eye-by-eye check; B measures corrected, not uncorrected, acuity; C misses a weak eye, because the better eye does the reading.

<!-- TAG: d3d | OUTLINE: 3D6 | TEACH: ch10-vision -->

**Q29.** During a tuning fork screen, a patient hears the fork better through the bone behind the ear than through the air beside it. What does this pattern suggest to the provider?

A. A normal result
B. A problem with the color-sensing cells of the eye
C. Something such as wax or fluid keeping sound from reaching the inner ear
D. Inner-ear damage that this finding has now ruled out for the provider

### Answer key
**Q29: C** — Correct: normal hearing is better through air, and better hearing through bone points toward a blockage such as wax or fluid, a conductive pattern the provider evaluates [VERIFY: medlineplus_hearing_tests_adults (Tuning fork tests)]. Why not the others: A reverses the normal pattern, which is better hearing through air; B mixes in a vision test that has nothing to do with hearing; D claims the screen rules something out, when it only flags a finding for the provider.

<!-- TAG: d3d | OUTLINE: 3D6 | TEACH: ch10-hearing -->

**Q30.** A patient is having a pure-tone audiometry screen with headphones. What is the patient asked to do?

A. Repeat each word the medical assistant whispers
B. Signal each time a tone is heard
C. Keep both ears uncovered during the test
D. Hum along with the tone to match its pitch

### Answer key
**Q30: B** — Correct: tones are sent to one ear at a time through earphones, and the patient signals whenever a tone is heard [VERIFY: medlineplus_audiometry (Pure tone testing)]. Why not the others: A describes a whisper test, a different screen; C cannot work, since the tones are delivered through the headphones; D is not part of the procedure.

<!-- TAG: d3d | OUTLINE: 3D6 | TEACH: ch10-hearing -->

**Q31.** During a skin prick allergy test, what does a positive reaction look like at a test site?

A. A red, raised, itchy bump called a wheal
B. A flat, pale patch with no itching
C. A small blister that forms days later
D. A bruise around the scratch mark

### Answer key
**Q31: A** — Correct: a positive skin test becomes a red, raised, itchy area called a wheal, usually within 15 to 20 minutes for a prick test [VERIFY: medlineplus_allergy_testing_skin (What Abnormal Results Mean)]. Why not the others: B describes no reaction; C describes the timing of a patch-test reading, not a prick test; D describes bleeding into the skin, not an allergic response.

<!-- TAG: d3d | OUTLINE: 3D7 | TEACH: ch10-allergy -->

**Q32.** A patient is scheduled for allergy skin testing next week and takes an over-the-counter allergy pill daily. What should the medical assistant tell the patient?

A. Double the allergy pill the night before to prevent a reaction
B. The pill does not matter because skin tests are not affected by medicine
C. Stop every medicine, including inhalers, a week before
D. Follow the provider's instructions on stopping antihistamines before the test

### Answer key
**Q32: D** — Correct: antihistamines can change skin-test results, so the provider says which ones to stop and when [VERIFY: medlineplus_allergy_testing_skin (How to Prepare for the Test)]. Why not the others: A raises the antihistamine dose, which blunts the test further; B ignores how antihistamines affect the result; C stops medicines such as inhalers that usually do not need to be stopped.

<!-- TAG: d3d | OUTLINE: 3D7 | TEACH: ch10-allergy -->

**Q33.** In which situation is an intradermal allergy test most likely to be ordered?

A. A suspected peanut allergy in a child
B. A suspected bee venom allergy after a negative prick test
C. A suspected reaction to a laundry detergent on the skin
D. A routine screen before a flu shot

### Answer key
**Q33: B** — Correct: intradermal testing is more likely used for venom or penicillin allergy, or when a prick test is negative but allergy is still suspected [VERIFY: medlineplus_allergy_testing_skin (intradermal skin test)]. Why not the others: A is a food allergy, which intradermal testing is not used for; C is contact dermatitis, which a patch test checks; D is not a reason for allergy skin testing.

<!-- TAG: d3d | OUTLINE: 3D7 | TEACH: ch10-allergy -->

**Q34.** A patient is scheduled for spirometry this afternoon. Which instruction should the medical assistant give?

A. Eat a large lunch so you have energy for the test
B. Smoke as usual, since it has no effect on the result
C. Stop all inhaled medicines tonight without asking the provider
D. Skip smoking for 4 to 6 hours and avoid a heavy meal before the test

### Answer key
**Q34: D** — Correct: before pulmonary function testing, the patient avoids a heavy meal and avoids smoking in the 4 to 6 hours beforehand [VERIFY: medlineplus_pulmonary_function_tests (How to Prepare for the Test)]. Why not the others: A is the heavy meal patients should skip; B ignores the no-smoking window; C stops medicines on the patient's own say, when the provider gives specific instructions about inhaled medicines.

<!-- TAG: d3d | OUTLINE: 3D8 | TEACH: ch10-spirometry-peak-flow -->

**Q35.** A patient with asthma blows into a peak flow meter three times with good technique. The readings are 380, 410 and 395. Which number goes in the patient's log?

A. 380
B. 395
C. 410
D. 1,185

### Answer key
**Q35: C** — Correct: the patient blows three times and records the highest of the three readings, which is 410 [VERIFY: medlineplus_peak_flow_meter_use (How to Measure Peak Flow)]. Why not the others: A is the lowest reading; B is the middle reading, not the best; D adds all three readings (380 + 410 + 395) into a total that the meter never measures.

<!-- TAG: d3d | OUTLINE: 3D8 | TEACH: ch10-spirometry-peak-flow -->

**Q36.** During spirometry, the medical assistant notices air escaping around the patient's lips on a forced breath. What should the medical assistant do?

A. Coach the patient to seal the lips tightly and repeat the effort
B. Accept the effort, since leaks do not affect spirometry
C. Remove the nose clip so the patient can breathe more easily
D. Have the patient lie flat for the next attempt

### Answer key
**Q36: A** — Correct: a poor seal around the mouthpiece can make spirometry results inaccurate, so the patient is coached to seal tightly and the effort is repeated [VERIFY: medlineplus_pulmonary_function_tests (How the Test will Feel)]. Why not the others: B ignores a known cause of inaccurate results; C lets air escape through the nose, another leak; D changes the position, when the test is done sitting.

<!-- TAG: d3d | OUTLINE: 3D8 | TEACH: ch10-spirometry-peak-flow -->
