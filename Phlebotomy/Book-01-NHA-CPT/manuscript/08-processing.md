<!-- drafting-notes
Chapter 8, Task 11. 59 items tagged d5. Every handling temperature, time limit
and clotting or separation time carries a VERIFY tag naming a file in
tools/refcache/ (fetched 2026-10-08). Shipping rules are paraphrased from
49 CFR 173.199 (DOT); chain of custody from 49 CFR 40.3 and 40.83. No CLSI
text, no brand names, no universal critical values. Written fresh against the
sibling avoid-list in task-11-report.md (no refrigerator 2-8 C storage ladders,
no Fahrenheit conversions, no room-temperature/refrigerator option skeletons,
no transport-deadline clock arithmetic, no vaccine cold-chain framing, no
hemolysis vocabulary item, no barcode-encoding item). No person names.
-->

::: {.sec-d5}

# Chapter 8: Processing

Processing is Domain 5 of the Certified Phlebotomy Technician (CPT) exam, and it carries 14 of the 100 scored items. It covers the stretch between the moment a tube leaves the patient's arm and the moment a result lands in the chart. A specimen drawn perfectly can still be ruined in that stretch: left on a counter when it needed ice, spun before it clotted, bagged with the paperwork inside, or received under the wrong order. Most items in this domain describe a specimen and ask what should happen to it next.

The exact times and temperatures for each test live in your laboratory's test directory and processing manual. This chapter gives the common rules and the reasons behind them. When the directory and this book differ, the directory wins.

## The clock starts at collection

Blood keeps changing after it enters the tube. The cells stay alive for a while, and as they go on working they use up some substances and release others into the liquid around them. Ammonia is the textbook example: in a tube left at room temperature its level climbs, which is why laboratories give it only a short room-temperature window. [VERIFY: MLabs Ammonia, Additional Information (mlabs_test_ammonia.txt) + Akron Children's Ammonia, storage (akron_childrens_ammonia.txt)] The gray fluoride tube in Chapter 5 exists for the same reason: it stops cells from using up glucose.

So every handling rule in this chapter answers one of three questions:

- **Temperature.** Does the specimen need ice, body warmth, or neither?
- **Light.** Does it need to be shielded?
- **Time.** How soon must it be spun, separated or delivered?

## Special handling: temperature and light

### Specimens that go on ice

**Ammonia** and **lactate** (lactic acid) are chilled. Set the tube in ice as soon as it is drawn, keep it cold, and get it to the laboratory quickly. [VERIFY: MLabs Ammonia + MLabs Lactic Acid, Special Handling (mlabs_test_ammonia.txt, mlabs_test_lactic_acid_plasma.txt) + UMMC Ammonia + UMMC Lactate, Collection and Transport Information (ummc_ammonia.txt, ummc_lactate.txt) + VCU Order of Draw 2025, ammonia (transport on ice)] The windows are short and each laboratory sets its own. For lactate, the directories checked for this book all ask for the specimen to reach the laboratory, or to be spun and its plasma separated, within about 15 minutes. [VERIFY: MLabs Lactic Acid, Special Handling + UMMC Lactate, Reference Clients + Akron Children's Lactic Acid, Storage (akron_childrens_lactic_acid.txt)] For ammonia the limits vary more, from about 15 to 30 minutes, and an ammonia tube that has sat out of ice past its limit can be rejected. [VERIFY: MLabs Ammonia, Special Handling + UMMC Ammonia, Reference Clients + Akron Children's Ammonia, rejection criteria] Chapter 5 covers which tubes these tests use.

If a nurse or a courier will carry one of these tubes, tell them it is on ice for a reason and needs to go straight to the laboratory, not into the next routine batch.

### Specimens kept at body temperature

**Cold agglutinins** and **cryoglobulins** are the opposite case. Both are proteins that change when blood cools. One university test guide describes cryoglobulins as proteins that come out of solution at refrigerator temperatures and go back into solution once warmed to 37 °C. [VERIFY: UW Laboratory Test Guide, Cryoglobulins, method (uw_testguide_cryoglobulin.txt)] Cold agglutinins are antibodies against red-cell antigens; one university laboratory notes that they are usually of the IgM class. [VERIFY: MLabs Cold Agglutinins, Additional Information (mlabs_test_cold_agglutinins.txt)] If the tube cools before the serum is removed, the protein the test is looking for can end up in the clot instead of the serum. [VERIFY: UW Laboratory Test Guide, Cryoglobulins, processing (uw_testguide_cryoglobulin.txt)]

The rule for both: keep the blood at 37 °C (body temperature) from the moment it is collected until the serum has been separated from the cells. [VERIFY: MLabs Cold Agglutinins, Collection Instructions + UMMC Cryoglobulin, Additional Information (ummc_cryoglobulin.txt) + UW Cryoglobulins, Collection] In practice:

- Warm the empty tube before the draw. [VERIFY: MLabs Cold Agglutinins, Collection Instructions + UMMC Cryoglobulin, Collection Information]
- Use the plain red serum tube the directory names. One university laboratory lists a gel tube as unacceptable for cold agglutinins. [VERIFY: MLabs Cold Agglutinins, Special Handling and Rejection Criteria + UW Cryoglobulins, Collection (red top) + UMMC Cryoglobulin, Acceptable Container]
- Carry the tube warm: wrapped in a heel warmer or warm pack, in a warmed insulated container, or bagged and held close to your body. [VERIFY: UMMC Cryoglobulin, Transport Information + MLabs Cold Agglutinins, Special Handling + UW Cryoglobulins, Handling Instructions + WHO 2010, Annex B Table B.1, transportation of laboratory samples (who_drawing_blood_2010.txt)]
- Never refrigerate or ice the tube before the serum is off the cells. A specimen that was chilled first is rejected. [VERIFY: MLabs Cold Agglutinins, Rejection Criteria + UMMC Cryoglobulin, Causes for Rejection]

### Specimens shielded from light

**Bilirubin** breaks down in light, so a specimen left exposed reads falsely low. One hospital laboratory notes that an hour of direct sunlight can halve a bilirubin result. [VERIFY: Bassett Bilirubin, Direct (bassett_bilirubin_direct.txt)] Shield the tube from the time it is drawn: use an amber tube, or wrap the labeled tube in aluminum foil or put it in a brown bag. [VERIFY: MLabs Bilirubin, Total, Collection Instructions (mlabs_test_bilirubin_total.txt) + UTMB Bilirubin (Delta), Storage/Transport (utmb_bilirubin_delta.txt)] An unprotected bilirubin specimen can be rejected. [VERIFY: UTMB Bilirubin (Delta), Causes for Rejection]

### Coagulation specimens

Light blue citrate tubes for clotting tests are not routinely chilled. One national reference laboratory's instructions, for example, say coagulation specimens should not be refrigerated or put on ice, and give different room-temperature limits for different tests. Follow your own laboratory's limits. [VERIFY: ARUP Hemostasis/Thrombosis Specimen Collection and Handling (arup_hemostasis_specimen_collection.txt)]

### Quick reference

| What the specimen needs | Examples | What you do |
|---|---|---|
| Chilling | Ammonia, lactate | Into ice right after the draw; to the laboratory within minutes |
| Body temperature (37 °C) | Cold agglutinins, cryoglobulins | Prewarmed plain red tube; kept warm until the serum is separated; never chilled first |
| Protection from light | Bilirubin | Amber tube, foil wrap or brown bag from the draw onward |

[VERIFY: MLabs Ammonia, Lactic Acid, Cold Agglutinins and Bilirubin, Total + UMMC Ammonia, Lactate and Cryoglobulin + UTMB Bilirubin (Delta)]

## Serum tubes: let them clot first

A serum tube has to clot completely before it goes in the centrifuge. Stand it upright and give it time. Tubes with clot activator, including gold gel tubes, are commonly given at least 30 minutes. [VERIFY: Quest Specimen Collection Tubes, gold row (quest_specimen_collection_tubes.txt) + CaroMont Specimen Collection and Preparation, error 5 (caromont_specimen_collection.txt) + CHI Health Best Specimens, Specimen Processing (chi_health_best_specimens.txt)] Guides differ for the plain red tube: one tube guide gives 30 to 60 minutes, and one hospital laboratory asks for at least 60. [VERIFY: Quest Specimen Collection Tubes, red row + CHI Health Best Specimens, Specimen Processing] The same hospital guide notes that blood from a patient taking an anticoagulant can be slow to clot. [VERIFY: CHI Health Best Specimens, Specimen Processing]

Spinning too soon causes trouble. A serum tube that has not finished clotting can form fibrin strands or small clots in the serum, and an incomplete clot is one of the listed causes of hemolysis. [VERIFY: CaroMont Specimen Collection and Preparation, errors 2 and 5]

Tubes with an anticoagulant are different: they give plasma, there is no clot to wait for, and they can be centrifuged once they have been mixed. [VERIFY: CHI Health Best Specimens, Specimen Processing] That is why STAT chemistry often goes in the light green lithium heparin tube with gel, as Chapter 5 explains.

### Separating within the time limit

Once the clot has formed, do not let the tube sit. Serum or plasma is commonly separated from the cells within 2 hours of collection, and some laboratories ask for sooner. [VERIFY: CHI Health Best Specimens, Specimen Processing and Centrifugation + UTMB Bilirubin (Delta), Specimen Preparation + Bassett Bilirubin, Direct + Ascend Reference Manual, Red/Yellow Top Tube (ascend_gel_clot_activator_tube.txt)] Left in contact, the cells and the liquid keep trading substances, and the results drift. One hospital laboratory recommends recollecting a gel tube that was not spun within 2 hours. [VERIFY: CHI Health Best Specimens, Specimen Processing and Centrifugation]
<!-- FACT-CHECK: no general-procedure source states exactly 2 hours as the rule; UTMB and Bassett give it on bilirubin test sheets, CHI prefers 1 hour with recollection at 2 | SME (review M7) -->

The same guide warns against spinning a gel tube a second time in its original tube; if separation is incomplete, it has the serum moved to an aliquot tube, and that tube is spun instead. [VERIFY: CHI Health Best Specimens, Centrifugation]

## The centrifuge

A centrifuge spins tubes fast enough to pack the cells at the bottom, and OSHA warns that, run carelessly, it can badly hurt the person using it: an unbalanced rotor can injure or even kill, and a tube that breaks during a run releases aerosols that should not be breathed. OSHA also notes that most centrifuge accidents trace back to user error. [VERIFY: OSHA QuickFacts, Laboratory Safety: Centrifuges (osha_quickfacts_centrifuges.txt)]

Before, during and after a run:

1. Check every tube for cracks or flaws, and do not overfill tubes. [VERIFY: OSHA QuickFacts, Centrifuges]
2. Load the tubes in a balanced pattern: tubes of the same size and fill, placed opposite each other. If one tube has no partner, add a balance tube of the same size, filled to the same level. [VERIFY: OSHA QuickFacts, Centrifuges (matched sets, balanced in the rotor) + CHI Health Best Specimens, Centrifugation (balanced properly) + USask SOP TE0005, 5.2 (pairs directly opposite) (usask_centrifuge_safe_handling_sop.txt) + UTK EHS Centrifuge Safety, before centrifugation (volumes in tubes) (utk_ehs_centrifuge_safety.txt)]
3. Use the safety cups the centrifuge provides to contain spills and aerosols, and close the lid before starting. [VERIFY: OSHA QuickFacts, Centrifuges]
4. Run it at the speed and time your procedure sets, never above the rotor's maximum. [VERIFY: OSHA QuickFacts, Centrifuges] Times depend on the machine. One hospital laboratory, for example, gives 15 minutes in a fixed-angle centrifuge and 10 minutes in a swinging-bucket one. [VERIFY: CHI Health Best Specimens, Centrifugation]
5. Stay until it is running normally, and keep the lid closed until the rotor has stopped completely. For infectious materials, OSHA advises waiting 10 minutes after the rotor stops before opening the lid. [VERIFY: OSHA QuickFacts, Centrifuges, page 2]
6. If a tube breaks, clean up as described for blood spills in Chapter 3, and report the accident to your supervisor right away. [VERIFY: OSHA QuickFacts, Centrifuges, page 2]
<!-- FACT-CHECK: "opposite each other" and the balance tube "of the same size, filled to the same level" (commonly with water) are standard laboratory practice; OSHA and CHI say only "balanced"/"matched sets" | SME -->

A worked example of placing a balance tube. In a rotor with 12 positions, the position directly across from any slot is half the rotor away: 12 / 2 = 6 positions. So a tube in position 2 is balanced by position 8 (2 + 6 = 8), straight across the rotor.

## Aliquoting

An **aliquot** is a portion of the separated serum or plasma moved into its own tube. Aliquots let one specimen go to several departments, travel to an outside laboratory, or be frozen while the original stays behind. [VERIFY: MLabs Ammonia and Bilirubin, Collection Instructions (aliquot into a plastic vial) + ARUP Hemostasis/Thrombosis, step 5]

- **Label every aliquot** before it leaves your hands, with the same patient identifiers as the original tube and the kind of specimen it holds (serum or plasma). [VERIFY: MLabs Submitting a Specimen, labeling (mlabs_submitting_specimen.txt) + ARUP Hemostasis/Thrombosis, step 5 (mark the vial contents as plasma)]
- **Use plastic.** Laboratories ask for plastic aliquot or transport tubes, and a coagulation reference laboratory rejects glass vials. [VERIFY: MLabs Bilirubin, Collection Instructions + UTMB Bilirubin (Delta), Specimen Preparation (plastic transport tube) + ARUP Hemostasis/Thrombosis, step 5]
- **Take the liquid, not the cells.** Draw the serum or plasma off with a transfer pipette and leave the red cells and gel behind. [VERIFY: CHI Health Best Specimens, Centrifugation + ARUP Hemostasis/Thrombosis, step 5]
- **Cap and store** each aliquot as the directory says, and freeze it if the test calls for frozen plasma. [VERIFY: ARUP Hemostasis/Thrombosis, step 6 + MLabs Ammonia, Collection Instructions]

Chapter 3 covers the protective equipment for work where blood could splash.

How much blood is enough? Serum is only part of the tube's volume, so the draw has to be larger than the amount of serum the test needs. One hospital laboratory's rule of thumb is to draw about 2.5 times the serum volume required: a test needing 1.5 mL of serum would call for at least 3.75 mL of whole blood, since 1.5 x 2.5 = 3.75. [VERIFY: CaroMont Specimen Collection and Preparation, error 1 (QNS)]

## When the laboratory rejects a specimen

A rejected specimen means a second stick for the patient and a delayed result, so most rejection rules are worth knowing by heart. The common reasons:

- **Unlabeled or mislabeled.** The specimen is not tested. It is not relabeled after the fact; a new specimen is collected. [VERIFY: CaroMont Specimen Collection and Preparation, Specimen Labeling + MLabs Submitting a Specimen, labeling] Chapter 6 covers labeling at the bedside.
- **Hemolyzed.** After centrifuging, hemolyzed serum or plasma looks pink to red instead of clear pale yellow. Many tests cannot use it. [VERIFY: CaroMont, error 2 (hemolysis) + ARUP Hemostasis/Thrombosis, step 4 + UTMB Bilirubin (Delta), Causes for Rejection (gross hemolysis)] Processing can cause it too: one hospital laboratory lists spinning a tube before it has clotted fully, and spinning it far longer than needed, among the causes. [VERIFY: CaroMont, error 2, possible causes]
- **Quantity not sufficient (QNS).** There is too little specimen to run the test. [VERIFY: CaroMont, error 1 + UMMC Lactate, Causes for Rejection]
- **Clotted anticoagulant tube.** An EDTA or citrate tube that was not mixed right after the draw can clot. [VERIFY: CaroMont, error 3]
- **Underfilled citrate tube.** The 9:1 ratio from Chapter 5 is off, so the coagulation results cannot be trusted. [VERIFY: CaroMont, errors 1 and 6 + ARUP Hemostasis/Thrombosis, step 3]
- **Wrong container.** The test needed a different tube. [VERIFY: UMMC Cryoglobulin and UMMC Lactate, Causes for Rejection + MLabs Cold Agglutinins, Rejection Criteria]
- **Handling failures.** The specimen arrived too late, at the wrong temperature, or unshielded from light. [VERIFY: UMMC Lactate, Causes for Rejection (incorrect/delay in transport) + UTMB Bilirubin (Delta), Causes for Rejection + Akron Children's Ammonia, rejection criteria]

### Recollection

When a specimen is rejected, the fix is a new collection. [VERIFY: CaroMont, Specimen Labeling and error 1 + MLabs Submitting a Specimen, labeling] For an inpatient, tell the patient's nurse. For an outpatient, contact the patient, say plainly that the sample could not be tested and that a new one is needed, and set up the return visit. Keep phone messages free of test details, since a voicemail can be heard by others (Chapter 3 covers privacy). The new draw is a fresh collection: identify the patient again and label the new tubes at the bedside.
<!-- FACT-CHECK: who contacts the patient for recollection and what is said is facility policy; minimum-necessary voicemail content follows the HIPAA teaching in Ch3 | SME -->

## Chain of custody

Some specimens may end up as evidence: workplace drug tests, and blood alcohol drawn for legal purposes. Chapter 7 covers collecting them. In processing and transport, what matters is the **chain of custody**: a written record of everyone who handled the specimen, from the moment it was collected until it is disposed of. Federal workplace drug-testing rules define the chain of custody this way and use a custody and control form to record it. [VERIFY: 49 CFR 40.3, Chain of custody (ecfr_49cfr40_3_definitions.txt)] Blood alcohol results may be used as legal evidence. [VERIFY: MedlinePlus Blood Alcohol Level (medlineplus_blood_alcohol.txt)]

What that means for you:

- The specimen stays sealed with its tamper-evident seal. Never open it.
- Each hand-off is recorded on the custody form at the moment it happens: who gave the specimen, who received it, the date and the time.
- The specimen ID on the container must match the ID on the form.
<!-- FACT-CHECK: recording each transfer (names, date, time) on the custody form, and keeping custody specimens secured between transfers, are facility and legal procedure; 49 CFR 40.3 defines the chain only in general terms | SME, cross-check Ch7 sources -->

The receiving laboratory checks the record. Under the federal drug-testing rules, a laboratory that finds a broken or tampered seal, or ID numbers that differ between the specimen and the form, documents the problem and stops the testing. [VERIFY: 49 CFR 40.83(c)(5)-(6) and (d) (ecfr_49cfr40_83_lab_accessioning.txt)] A gap anywhere in the record can cost the specimen.

## Transport and packaging

### Inside the facility

OSHA requires every blood specimen to sit in a leak-proof container at every stage, from the draw through processing, storage and shipping. A container is closed before it is stored or sent anywhere, and it carries the biohazard label or is red. One exception applies inside the building: a facility that handles every specimen under universal precautions may skip the label while its containers stay on site and are plainly recognizable as specimens. Once a container leaves the facility, the label or red color is required. If blood is on the outside of a tube, the tube goes into a second leak-proof, labeled container; if the specimen could puncture its container, the second one must also resist punctures. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xiii)(A)-(C) (osha_29cfr1910_1030.txt)]

The everyday version is the specimen bag: a sealable, leak-proof biohazard bag with a separate outside pocket. The tubes go in the sealed part and the requisition goes in the outside pocket, which keeps the paper away from the blood. [VERIFY: WHO 2010, 2.2.3 Step 10 (who_drawing_blood_2010.txt) + CHI Health Best Specimens, Specimen Transport] When there are several tubes, a rack or a padded holder keeps them upright and unbroken. [VERIFY: WHO 2010, 2.2.3 Step 10] One hospital laboratory also asks for each patient's specimens to go in a separate bag. [VERIFY: CHI Health Best Specimens, Specimen Transport] A specimen with special handling travels in its condition: in ice, in a warm pack, or wrapped against light.

### Shipping to another laboratory

Diagnostic specimens shipped by courier or air are usually handled under the U.S. Department of Transportation category for Category B infectious substances (UN3373). The rules, paraphrased: [VERIFY: 49 CFR 173.199 (ecfr_49cfr173_199_category_b.txt) + 49 CFR 173.134(a)(1)(ii), Category B, diagnostic purposes, UN3373 (ecfr_49cfr173_134_infectious_definitions.txt)]

- **Triple packaging.** The tube is the inner, leakproof layer; a leakproof second layer holds it; a sturdy, cushioned outer box holds both.
- **Absorbent material** between the primary and secondary packaging, enough to soak up all the liquid; fragile tubes packed together are wrapped or separated so they cannot touch.
- **Markings.** The outer package shows the UN3373 diamond mark, with the shipping name "Biological substances, Category B" next to it.
- **A contact.** The name and phone number of a person who knows about the shipment appear on the package or on a shipping document such as an air waybill.
- **Ice or dry ice** goes outside the secondary packaging, with supports that keep the inner packages in place.
- **Closing instructions.** The package is filled and closed as its maker's instructions say, and anyone who prepares these packages must know the requirements.

Clinical research studies often send their own collection kits, with study tubes, labels, requisitions and shipping forms such as a pre-printed air waybill. Process those specimens exactly as the study's laboratory manual says, even where it differs from your routine.
<!-- FACT-CHECK: research kits and protocol-specific processing (study tubes, kit labels, pre-printed air waybills) | no free source fetched; SME -->

## The laboratory information system

The **laboratory information system (LIS)** is the computer system that tracks a specimen from order to result.

- **Orders.** In many hospitals, orders entered in the system generate the collection list, and printed labels carry a barcode. [VERIFY: Downstate Venipuncture Policy (downstate_venipuncture_policy.txt) + Nationwide Children's Blood Collection, labeling (nationwide_childrens_blood_collection.txt)]
- **Receipt.** Specimens are delivered to the laboratory's accessioning area, where they are received before testing. [VERIFY: TMH Laboratory Services Manual, cytology delivery to accessioning (tmh_lab_services_manual.txt)] Chapter 4 covers what you record at collection.
- **Results.** Finished results pass from the LIS to the hospital's record system by electronic interface, where clinicians view them in the chart; results for outside clients go out by interface, printed report or fax. [VERIFY: TMH Laboratory Services Manual, Appendix Q, Laboratory Report Distribution]
- **Access.** Look up only what your job needs, and give test reports only to authorized persons. [VERIFY: CDC Ready? Set? Test! 2024, Recording Results (cdc_ready_set_test_2024.txt) + HHS Summary of the HIPAA Privacy Rule, Minimum Necessary and Access and Uses (hhs_hipaa_privacy_rule_summary.txt)] Chapter 3 covers HIPAA.

## Critical values

A **critical value** is a result that needs immediate evaluation or treatment by the patient's provider. [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values + TMH Laboratory Services Manual, Critical Value definition] There is no universal list. Each testing site decides which tests have critical values, and where the limits sit, and you follow that list. [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values + Joint Commission 2026 Hospital NPG, NPG.01.02.01 EP 1 (joint-commission-2026-hospital-npg.txt)]

Under The Joint Commission's National Performance Goals (2026), a hospital's written procedure for critical results states what counts as critical, who reports to whom, and how long may pass between the result and the report; the hospital then checks how fast its reports are made. [VERIFY: Joint Commission 2026 Hospital NPG, NPG.01.02.01 EP 1-2]

If you run a point-of-care test and the result is on your site's critical list:

1. Alert the provider or nurse responsible for the patient right away, as your procedure directs. [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values]
2. Document when the result was reported and to whom. [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values]
3. Follow a result given by phone with a written report. [VERIFY: CDC Ready? Set? Test! 2024, Recording Results]

Explaining what a result means for the patient's health is the provider's job, not the phlebotomist's (Chapter 3 covers scope of practice).

## Practice items

### Practice set: temperature and light (Q1-Q12)

**Q1.** A phlebotomist has just drawn a specimen for an ammonia level. What should be done with the tube?

A. Hold it in the rack until the next scheduled courier run
B. Wrap it in foil and add it to the routine outpatient batch
C. Set it in ice at once and get it to the laboratory fast
D. Tuck it into a warm pack until it reaches the laboratory

### Answer key
**Q1: C** — Correct: ammonia is chilled right after the draw and delivered within a short window, because its level climbs in a warm tube [VERIFY: MLabs Ammonia (mlabs_test_ammonia.txt) + UMMC Ammonia (ummc_ammonia.txt) + Akron Children's Ammonia (akron_childrens_ammonia.txt)]. Why not the others: A lets the tube sit unchilled while the ammonia rises; B shields against light, which is a bilirubin need, and the routine batch is too slow; D warms the tube, which suits cold agglutinins and cryoglobulins and lets the ammonia climb.

<!-- TAG: d5 -->

**Q2.** A cryoglobulin test is ordered. How should the tube be handled between the draw and the laboratory?

A. Chill it in ice so the serum stays clear
B. Keep it at body temperature the whole way
C. Wrap it in foil and store it in the refrigerator
D. Let it cool on the counter before it is spun

### Answer key
**Q2: B** — Correct: blood for cryoglobulins is held at 37 °C from collection until the serum is off the cells, so the proteins are not lost in the clot [VERIFY: UW Cryoglobulins (uw_testguide_cryoglobulin.txt) + UMMC Cryoglobulin (ummc_cryoglobulin.txt)]. Why not the others: A chills the tube, and cryoglobulins come out of solution in the cold; C refrigerates it, and failing to keep the blood at 37 °C is a listed cause for rejection; D lets it cool, with the same loss of the protein.

<!-- TAG: d5 -->

**Q3.** A total bilirubin is drawn in a gel serum tube. Which step protects the specimen on its way to the laboratory?

A. Wrap the tube in foil or use an amber tube
B. Set the tube in ice for the trip to the laboratory
C. Keep the tube at body temperature in a warm pack
D. Centrifuge it at once without waiting for a clot

### Answer key
**Q3: A** — Correct: bilirubin is light-sensitive, so the tube is shielded with an amber tube, foil or a brown bag [VERIFY: MLabs Bilirubin, Total (mlabs_test_bilirubin_total.txt) + UTMB Bilirubin (Delta) (utmb_bilirubin_delta.txt)]. Why not the others: B is the ice treatment for ammonia and lactate and does nothing about light; C is the warm treatment for cold agglutinins and cryoglobulins; D spins a serum tube before it has clotted, which can leave fibrin in the serum.

<!-- TAG: d5 -->

**Q4.** A cold agglutinin specimen was put in a refrigerator before its serum was removed, and the result came back lower than expected. What most likely happened?

A. The cold sped up clotting and left too little serum to test
B. The cold made the antibodies cling to the cells
C. The cold broke red cells and diluted the serum
D. The cold let bacteria break the antibodies down

### Answer key
**Q4: B** — Correct: cold agglutinins are antibodies against red-cell antigens, and laboratories require the blood to stay at 37 °C until separation and reject a specimen refrigerated first, because a chilled tube loses the antibodies to the cells [VERIFY: MLabs Cold Agglutinins (mlabs_test_cold_agglutinins.txt) + MLabs Cold Agglutinins, Test Limitations (false negatives if refrigerated on the clot)]. Why not the others: A blames the serum volume, which chilling does not reduce; C describes hemolysis, which is not the reason these specimens are kept warm; D invents bacterial action, which cold slows rather than speeds.

<!-- FACT-CHECK: cold agglutinins bind red cells as the specimen cools (cold-reacting antibodies), so chilling before separation loses them with the cells | MLabs Cold Agglutinins + UW Cryoglobulins (trapped in clot); SME -->

<!-- TAG: d5 -->

**Q5.** A nurse has collected a lactate specimen on the unit and asks how to send it. What should the phlebotomist advise?

A. Bag it with the routine tubes and send it on the next courier run
B. Place it in a warm pack and send it within the next two hours
C. Wrap it in foil and keep it at the station until the pickup
D. Set it in ice now and send it to the laboratory at once

### Answer key
**Q5: D** — Correct: lactate goes into ice immediately and is commonly due at the laboratory, or spun and separated, within about 15 minutes [VERIFY: MLabs Lactic Acid (mlabs_test_lactic_acid_plasma.txt) + UMMC Lactate (ummc_lactate.txt) + Akron Children's Lactic Acid (akron_childrens_lactic_acid.txt)]. Why not the others: A treats it as routine and misses the short window; B warms it and allows hours, both wrong for lactate; C shields it from light, which lactate does not need, and lets it wait.

<!-- TAG: d5 -->

**Q6.** Two tubes are drawn at one visit: one for a lactate level and one for cryoglobulins. How should they travel to the laboratory?

A. Both in ice, together in one bag
B. Lactate in ice; cryoglobulins in a warm pack
C. Lactate in a warm pack; cryoglobulins in a bag of ice
D. Both upright in a rack at room temperature

### Answer key
**Q6: B** — Correct: lactate is chilled right after the draw, while blood for cryoglobulins is kept at body temperature until the serum is separated [VERIFY: MLabs Lactic Acid + UMMC Lactate + UMMC Cryoglobulin + UW Cryoglobulins]. Why not the others: A chills the cryoglobulin tube, which loses the protein; C reverses both rules; D lets the lactate tube sit unchilled and the cryoglobulin tube cool.

<!-- TAG: d5 -->

**Q7.** A cryoglobulin specimen must be carried from the draw station to the laboratory. Which method keeps it at the right temperature?

A. A biohazard bag packed with crushed ice
B. A tube rack carried on an open cart
C. A heel warmer wrapped around the bagged tube
D. A shelf in the unit's specimen refrigerator

### Answer key
**Q7: C** — Correct: warm carriers such as a heel warmer, a warm pack or the body's own warmth keep the tube near 37 °C on the way [VERIFY: UMMC Cryoglobulin, Transport Information + UW Cryoglobulins, Handling Instructions + MLabs Cold Agglutinins, Special Handling]. Why not the others: A chills the tube, and cryoglobulins come out of solution in the cold; B lets it drift to room temperature; D refrigerates it, a listed cause for rejection.

<!-- TAG: d5 -->

**Q8.** Before drawing blood for a cold agglutinin test, what should be done to the empty tube?

A. Warm it to body temperature
B. Chill it in ice for a few minutes
C. Wrap it in foil to block the light
D. Remove its stopper to let air in

### Answer key
**Q8: A** — Correct: the tube is prewarmed so the blood never cools below 37 °C [VERIFY: MLabs Cold Agglutinins, Collection Instructions + UMMC Cryoglobulin, Collection Information]. Why not the others: B cools the tube, the very thing the test must avoid; C is the light protection used for bilirubin; D breaks the tube's vacuum, so it will not fill.

<!-- TAG: d5 -->

**Q9.** A bilirubin specimen in a clear tube sat on a sunny windowsill for an hour before pickup. What is the most likely outcome?

A. It may be accepted, since the cap stayed on the whole time
B. It may be rejected as unprotected from light
C. It is warmed to 37 °C before it is tested
D. It is chilled in ice to restore the result

### Answer key
**Q9: B** — Correct: light breaks bilirubin down, and laboratories list an unprotected specimen as a reason for rejection [VERIFY: UTMB Bilirubin (Delta), Causes for Rejection + Bassett Bilirubin, Direct (bassett_bilirubin_direct.txt)]. Why not the others: A ignores the light, since a cap does not block it; C confuses bilirubin with the specimens kept warm; D cannot undo the loss, and chilling is for ammonia and lactate.

<!-- TAG: d5 -->

**Q10.** Why do laboratories set a short time limit for an ammonia specimen left unchilled?

A. Its ammonia level climbs as the tube sits at room temperature
B. Its red cells take up the ammonia unless the tube is chilled
C. Its plasma turns cloudy and cannot be read once it warms
D. Its clot forms slowly, which delays separating the plasma

### Answer key
**Q10: A** — Correct: ammonia rises in a specimen held at room temperature, so labs allow only a brief window before chilling or separation [VERIFY: MLabs Ammonia, Additional Information + Akron Children's Ammonia, storage and rejection]. Why not the others: B reverses the problem, since the level goes up, not down; C names a change the directories do not cite; D does not apply, since ammonia is collected in an anticoagulant tube and gives plasma, not a clot.

<!-- TAG: d5 -->

**Q11.** The laboratory's limit for getting a lactate specimen chilled and delivered is 15 minutes. One drawn 50 minutes ago has sat on the counter, never chilled. What should the processor do?

A. Spin it now and send the plasma on as usual
B. Put it in ice now and send it to the laboratory
C. Wrap it in foil to protect it before sending it
D. Report the delay and arrange a recollection

### Answer key
**Q11: D** — Correct: lactate is due on ice or separated within about 15 minutes, and a delay in transport is a listed cause for rejection, so a new specimen is needed [VERIFY: UMMC Lactate, Reference Clients and Causes for Rejection + MLabs Lactic Acid, Special Handling]. Why not the others: A sends a specimen already outside its limit; B chills it too late to undo the change; C protects against light, which is not the problem.

<!-- TAG: d5 -->

**Q12.** Which test is matched with its correct handling?

A. Cold agglutinins: chilled in ice
B. Bilirubin: shielded from light
C. Lactate: held at body temperature
D. Ammonia: left at room temperature

### Answer key
**Q12: B** — Correct: bilirubin is protected from light with an amber tube, foil or a brown bag [VERIFY: MLabs Bilirubin, Total + UTMB Bilirubin (Delta)]. Why not the others: A reverses the rule, since cold agglutinins are kept warm; C reverses it for lactate, which is chilled; D ignores that ammonia goes into ice right away.

<!-- TAG: d5 -->

### Practice set: clotting, the centrifuge and aliquots (Q13-Q26)

**Q13.** A processor knows a plain red serum tube needs more clotting time than a gold gel tube. Which clotting time does one widely used tube guide give for the plain red tube?

A. 5 to 10 minutes
B. 30 to 60 minutes
C. 2 to 3 hours
D. 6 to 8 hours

### Answer key
**Q13: B** — Correct: one tube guide gives 30 to 60 minutes for the plain red tube, and one hospital laboratory asks for at least 60 [VERIFY: Quest Specimen Collection Tubes, red row (quest_specimen_collection_tubes.txt) + CHI Health Best Specimens, Specimen Processing (chi_health_best_specimens.txt)]. Why not the others: A is too short for a complete clot, and even gel tubes are given at least 30 minutes; C and D keep the serum on the cells past the usual 2-hour separation limit.

<!-- TAG: d5 -->

**Q14.** In a 12-position centrifuge rotor, one gold tube sits in position 3. In which position should its balance tube go?

A. 4
B. 6
C. 8
D. 9

### Answer key
**Q14: D** — Correct: the balance tube goes directly across the rotor, which is half of the 12 positions away: 3 + 6 = 9 [VERIFY: OSHA QuickFacts, Centrifuges (osha_quickfacts_centrifuges.txt) + CHI Health Best Specimens, Centrifugation + USask SOP TE0005, 5.2 (pairs directly opposite) (usask_centrifuge_safe_handling_sop.txt)]. Why not the others: A puts the second tube right beside the first, so the load sits on one side; B is the number of positions to count across, not the slot itself; C stops one position short of the opposite slot.

<!-- FACT-CHECK: balance tubes sit directly opposite (half a rotor away) | standard practice; OSHA/CHI say only "balanced"; SME -->

<!-- TAG: d5 -->

**Q15.** Why must a centrifuge be balanced before a run starts?

A. An unbalanced rotor can shake, break tubes and injure workers
B. An unbalanced rotor can run slower and leave the serum cloudy
C. An unbalanced rotor heats the tubes and breaks the red cells
D. An unbalanced rotor stirs the gel back into the serum layer

### Answer key
**Q15: A** — Correct: OSHA warns that unbalanced rotors can cause injury or death, and broken tubes release aerosols [VERIFY: OSHA QuickFacts, Centrifuges]. Why not the others: B gives a cloudy-serum effect that is not the hazard OSHA describes; C invents a heating effect, while the danger is mechanical; D names a separation problem rather than the safety risk.

<!-- TAG: d5 -->

**Q16.** Blood specimens have just finished spinning. What does OSHA's centrifuge guidance advise for infectious materials once the rotor has stopped?

A. Open the lid at once and lift out the tubes
B. Wait 10 minutes before opening the lid
C. Restart the run for 5 minutes to settle loose cells
D. Lift the lid slightly to let the air escape

### Answer key
**Q16: B** — Correct: for infectious materials, OSHA advises leaving the lid shut for 10 minutes once the rotor has stopped fully [VERIFY: OSHA QuickFacts, Centrifuges, page 2]. Why not the others: A skips the waiting time meant to let aerosols settle; C runs the tubes again for no reason; D opens the lid early, which is what the waiting time prevents.

<!-- TAG: d5 -->

**Q17.** A test needs 2 mL of serum. A laboratory's rule of thumb is to draw whole blood equal to 2.5 times the serum volume needed. How much whole blood should be collected?

A. 2.5 mL
B. 4 mL
C. 5 mL
D. 7.5 mL

### Answer key
**Q17: C** — Correct: 2 x 2.5 = 5, so at least 5 mL of whole blood is drawn to yield 2 mL of serum [VERIFY: CaroMont, error 1 (QNS rule of thumb)]. Why not the others: A uses the multiplier as if it were the volume; B only doubles the serum volume, which is short of the rule; D collects more blood than the rule calls for.

<!-- TAG: d5 -->

**Q18.** A STAT order arrives in processing in a gold tube with clot activator and gel that was drawn 5 minutes ago. What should happen next?

A. Spin it at once, since the order is STAT
B. Pour the blood into a heparin tube and spin it
C. Let it finish clotting, then spin it
D. Set it in ice so the clot forms faster

### Answer key
**Q18: C** — Correct: a serum tube must clot completely before it is spun, and gel tubes are commonly given at least 30 minutes, whatever the priority [VERIFY: Quest Specimen Collection Tubes, gold row + CaroMont, error 5 (caromont_specimen_collection.txt) + CHI Health Best Specimens, Specimen Processing]. Why not the others: A spins an unclotted serum tube, which can leave fibrin in the serum; B pours blood from one tube into another, which Chapter 5 rules out; D chills a serum tube, which does not replace clotting time.

<!-- TAG: d5 -->

**Q19.** A serum tube is put in the centrifuge 10 minutes after collection. What problem can this cause?

A. The gel may settle above the serum layer
B. The serum may hold strands of fibrin
C. The specimen may become too cold to test
D. The clot activator may tint the serum blue

### Answer key
**Q19: B** — Correct: a serum tube spun before its clot is complete can keep clotting afterward, so fibrin turns up in the separated serum; the usual wait is about 30 minutes [VERIFY: CaroMont, error 5 + Quest Specimen Collection Tubes, gold row]. Why not the others: A describes a gel failure that early spinning is not known to cause; C confuses timing with temperature; D invents a color change that clot activator does not produce.

<!-- TAG: d5 -->

**Q20.** At an outpatient clinic, a gold tube will not be picked up for 3 hours. Which step keeps the serum usable?

A. Refrigerate it unspun for up to 4 hours, then send it
B. Keep it unspun on the counter, then send it with the courier
C. Let it clot, then spin it within 2 hours of collection
D. Freeze the whole tube, then thaw it before it is spun

### Answer key
**Q20: C** — Correct: once clotted, serum is commonly separated from the cells within 2 hours of collection [VERIFY: CHI Health Best Specimens, Specimen Processing + UTMB Bilirubin (Delta), Specimen Preparation + Bassett Bilirubin, Direct]. Why not the others: A and B both leave the serum on the cells past the usual limit, and A adds cold storage; D freezes whole blood, which breaks the red cells.

<!-- FACT-CHECK: freezing whole blood ruptures red cells (D) | MLabs Ammonia/Lactic Acid "do not freeze whole blood"; SME -->

<!-- TAG: d5 -->

**Q21.** Serum from one gold tube is split into two aliquot tubes for two departments. How should the aliquots be labeled?

A. With the patient's identifiers and the specimen type
B. With the test name only, since they stay in the laboratory
C. With the department's name, since the original is kept
D. With the color of the original tube's cap

### Answer key
**Q21: A** — Correct: each aliquot carries the same patient identifiers as the original and says what it holds, such as serum or plasma [VERIFY: MLabs Submitting a Specimen, labeling + ARUP Hemostasis/Thrombosis, step 5]. Why not the others: B leaves off the patient, so the aliquot cannot be matched to anyone; C names a destination, not a patient; D records a cap color, which does not identify the patient or the specimen.

<!-- TAG: d5 -->

**Q22.** Which equipment suits the transfer of citrated plasma into an aliquot tube for coagulation testing?

A. A plastic pipette and a plastic tube
B. A glass pipette and a glass tube
C. A plastic pipette and a glass vial
D. A glass pipette and a plastic tube

### Answer key
**Q22: A** — Correct: laboratories ask for plastic aliquot tubes, and one coagulation reference laboratory uses a plastic transfer pipette because glass can activate clotting, and it rejects glass vials [VERIFY: ARUP Hemostasis/Thrombosis, step 5 (arup_hemostasis_specimen_collection.txt) + MLabs Bilirubin, Collection Instructions + UTMB Bilirubin (Delta), Specimen Preparation (plastic transport tube)]. Why not the others: B uses glass at both steps; C ends in a glass vial, which that laboratory rejects; D draws the plasma through glass, which can start clotting.

<!-- TAG: d5 -->

**Q23.** While aliquoting serum from a spun gel tube, what should the processor avoid?

A. Capping the aliquot tube after the transfer
B. Labeling the aliquot tube before it leaves
C. Drawing up the cell layer with the liquid
D. Logging the aliquot in the laboratory's system

### Answer key
**Q23: C** — Correct: only the liquid is transferred, and the cells and gel are left behind [VERIFY: CHI Health Best Specimens, Centrifugation + ARUP Hemostasis/Thrombosis, step 5]. Why not the others: A is a required step, since aliquots are stored capped; B is required too, since every aliquot is labeled; D is part of tracking the specimen, not an error.

<!-- TAG: d5 -->

**Q24.** Before loading a centrifuge, the processor inspects each tube. What is the processor looking for?

A. The tube's cap color, to sort the run by department
B. The fill level, so the fullest tubes spin first
C. The test name, so one test's tubes spin together
D. The tube walls, for cracks or flaws

### Answer key
**Q24: D** — Correct: OSHA's centrifuge steps include checking tubes for cracks or flaws before use [VERIFY: OSHA QuickFacts, Centrifuges]. Why not the others: A sorts by color, which has nothing to do with a safe run; B confuses fill level with run order, and matched fill matters for balance; C groups by test, which is not a safety check.

<!-- TAG: d5 -->

**Q25.** Which centrifuge event should be reported to a supervisor right away?

A. A run that ended a minute later than usual
B. A rotor that hummed as it came up to speed
C. A batch that held tubes with different caps
D. A tube that broke and spilled during the run

### Answer key
**Q25: D** — Correct: a broken tube is an accident that needs spill cleanup, and OSHA says to report all centrifuge accidents to a supervisor immediately [VERIFY: OSHA QuickFacts, Centrifuges, page 2]. Why not the others: A is a normal variation in run time; B describes ordinary start-up noise; C is routine, since cap color does not affect a run.

<!-- TAG: d5 -->

**Q26.** Why is serum or plasma separated from the cells within the time the laboratory sets?

A. The gel in the tube loses its color after a few hours
B. Unseparated blood freezes faster in the courier box
C. The liquid keeps changing while the two stay in contact
D. The stopper seal weakens and lets air into the tube

### Answer key
**Q26: C** — Correct: while the liquid sits on the cells, the cells go on releasing and using substances, which shifts the results [VERIFY: CHI Health Best Specimens, Centrifugation (cellular leakage/exchange) + MLabs Ammonia, Additional Information]. Why not the others: A invents a change in the gel; B confuses separation with freezing; D names a stopper problem that is not the reason for the limit.

<!-- TAG: d5 -->

### Practice set: rejection and recollection (Q27-Q38)

**Q27.** A tube arrives in processing with no label, though its requisition is in the bag. What happens?

A. The processor labels it from the requisition and sends it on
B. The collector is called back to put a label on the tube
C. The tube is tested, and the result is marked unverified
D. The tube is not tested, and a new specimen is collected

### Answer key
**Q27: D** — Correct: an unlabeled specimen is not tested and may not be labeled after the fact; a new specimen is collected [VERIFY: CaroMont, Specimen Labeling (caromont_specimen_collection.txt) + MLabs Submitting a Specimen, labeling]. Why not the others: A labels it away from the patient, which is what the rule forbids; B is still labeling after the fact; C tests a specimen whose source cannot be proved.

<!-- TAG: d5 -->

**Q28.** After centrifuging, the serum in a gold tube is pink to red instead of pale yellow. What does this most likely mean?

A. The patient ate a fatty meal before the draw
B. The gel separator has leaked into the serum
C. The red cells have broken open
D. The clot activator was mixed in too well

### Answer key
**Q28: C** — Correct: when red cells rupture, their hemoglobin escapes into the liquid and tints it pink or red, where normal serum is clear and pale yellow [VERIFY: CaroMont, error 2 (hemolysis)]. Why not the others: A describes a fatty specimen, which looks cloudy rather than red; B would not color the serum red, since the gel holds no hemoglobin; D is not a cause, since proper mixing spreads the activator without breaking cells.

<!-- FACT-CHECK: lipemic (post-meal) serum looks cloudy/milky rather than red | SME -->

<!-- TAG: d5 -->

**Q29.** A laboratory marks a specimen "QNS." What does this mean?

A. It was not labeled at the bedside
B. It was drawn in the wrong order
C. It was too small a volume to test
D. It arrived outside its time limit

### Answer key
**Q29: C** — Correct: QNS stands for quantity not sufficient, too little specimen to run the test [VERIFY: CaroMont, error 1 + UMMC Lactate, Causes for Rejection]. Why not the others: A is a labeling failure; B is an order-of-draw error; D is a transport delay.

<!-- TAG: d5 -->

**Q30.** A lavender EDTA tube arrives in processing with small clots. What most likely caused them?

A. The tube was set upright in the rack after the draw
B. The tube was filled all the way to its line
C. The tube was labeled at the bedside before transport
D. The tube was not mixed right after it was filled

### Answer key
**Q30: D** — Correct: anticoagulant tubes are mixed as soon as they are filled, and a tube that is not mixed can clot [VERIFY: CaroMont, error 3]. Why not the others: A is ordinary handling and does not cause clots; B is correct practice; C is correct practice and has no bearing on clotting.

<!-- TAG: d5 -->

**Q31.** Four light blue citrate tubes for coagulation tests arrive in processing. Which one can be accepted?

A. Filled to half its line, never chilled
B. Filled to its line, carried in ice
C. Filled to its line, with small clots
D. Filled to its line, never chilled

### Answer key
**Q31: D** — Correct: a citrate tube filled to its line keeps the 9:1 ratio, and coagulation specimens are not routinely chilled [VERIFY: CaroMont, errors 3 and 6 + ARUP Hemostasis/Thrombosis, step 3 and storage notes]. Why not the others: A has too much citrate for its blood; B was iced, which one national reference laboratory says coagulation specimens should not be; C has clotted, so its clotting factors are already used up.

<!-- FACT-CHECK: a clotted citrate specimen is unacceptable for coagulation testing (C) | CaroMont error 3 (clotted anticoagulant tubes canceled); SME -->

<!-- TAG: d5 -->

**Q32.** A cold agglutinin specimen arrives in a gold gel tube, though the test directory calls for a plain red tube. What is the likely result?

A. It is rejected as the wrong container
B. It is moved to a red tube and tested
C. It is tested, since both tubes give serum
D. It is spun twice to remove the gel

### Answer key
**Q32: A** — Correct: laboratories reject specimens sent in the wrong container, and one lists the gel tube as unacceptable for cold agglutinins [VERIFY: MLabs Cold Agglutinins, Rejection Criteria + UMMC Cryoglobulin, Causes for Rejection]. Why not the others: B pours the blood into another tube, which does not correct the error; C overlooks the directory's container rule; D cannot take the gel back out of the specimen.

<!-- TAG: d5 -->

**Q33.** An outpatient's specimen was rejected, and the phlebotomist calls the patient. Which approach is appropriate?

A. Say the laboratory misplaced the specimen
B. Ask the patient's employer to pass the news on
C. Explain it could not be tested and book a new draw
D. Leave a voicemail naming the test and what went wrong

### Answer key
**Q33: C** — Correct: a rejected specimen is recollected, so the patient is told plainly that the sample could not be tested and a new collection is arranged [VERIFY: CaroMont, Specimen Labeling and error 1 + MLabs Submitting a Specimen, labeling]. Why not the others: A gives the patient a false reason; B shares the patient's health information with an employer; D puts test details in a message others may hear.

<!-- FACT-CHECK: recollection call content (plain explanation, no test details in voicemail) | facility policy + Ch3 HIPAA teaching; SME -->

<!-- TAG: d5 -->

**Q34.** Which specimen problem arises during processing rather than during the draw?

A. A tube labeled with another patient's name
B. A gel tube left unspun on its cells too long
C. A light blue tube filled short of its line
D. A gold tube filled after the lavender tube

### Answer key
**Q34: B** — Correct: separating the serum within the laboratory's time limit is a processing step, and one hospital laboratory recommends recollecting a gel tube not spun within 2 hours [VERIFY: CHI Health Best Specimens, Specimen Processing + UTMB Bilirubin (Delta), Specimen Preparation]. Why not the others: A happens at labeling, during collection; C happens while the tube fills at the draw; D is an order-of-draw error made at the draw.

<!-- TAG: d5 -->

**Q35.** A cryoglobulin specimen was placed in a refrigerator before its serum was separated. What should happen?

A. It is warmed back to 37 °C and then tested
B. It is rejected and then recollected
C. It is tested with a comment about the cooling
D. It is frozen and sent on to a reference laboratory

### Answer key
**Q35: B** — Correct: failure to keep the blood at 37 °C until separation is a cause for rejection, so the test is recollected [VERIFY: UMMC Cryoglobulin, Causes for Rejection + MLabs Cold Agglutinins, Rejection Criteria (refrigerated before separation)]. Why not the others: A rewarms the tube, but the result is already invalid; C reports a result the laboratory has said is invalid; D adds more cold and still tests a spoiled specimen.

<!-- TAG: d5 -->

**Q36.** A specimen bag holds a correctly labeled tube, but the requisition in its pocket belongs to a different patient. What should the processor do?

A. Hold it and call the collecting unit to sort it out
B. Test the tube under the name on the requisition
C. Throw out the tube and the requisition together
D. Rewrite the tube label so it matches the requisition

### Answer key
**Q36: A** — Correct: a mismatch between specimen and paperwork is held and resolved under the laboratory's procedure, never by guessing [VERIFY: MLabs Submitting a Specimen, labeling (two identifiers) + CaroMont, Specimen Labeling]. Why not the others: B could report one patient's result under another's name; C discards a specimen that may be recoverable through the procedure; D relabels a tube, which labs forbid.

<!-- FACT-CHECK: requisition/specimen mismatch is held and resolved per laboratory procedure (not discarded on sight) | facility policy; SME -->

<!-- TAG: d5 -->

**Q37.** Why is a mislabeled tube not simply relabeled in the laboratory?

A. Relabeling would push the result past its time limit
B. Relabeling would cost more than a second draw
C. No one can prove whose blood it is
D. Glue from the old label would damage the stopper

### Answer key
**Q37: C** — Correct: once a tube has left the patient with the wrong label, its source cannot be confirmed, so it is not relabeled and a new specimen is drawn [VERIFY: CaroMont, Specimen Labeling (may not be relabeled; recollection required)]. Why not the others: A names a timing concern that is not the reason; B gives a cost reason the rule is not based on; D invents a physical problem with labels.

<!-- FACT-CHECK: rationale that a mislabeled specimen's source cannot be verified | CaroMont states the rule, not the reason; SME -->

<!-- TAG: d5 -->

**Q38.** Which handling error is most likely to cause hemolysis in an already-collected specimen?

A. Leaving a bilirubin tube unwrapped on the counter
B. Spinning a tube far longer than the procedure says
C. Sending a lactate tube to the laboratory without ice
D. Labeling an aliquot after it has left the bench

### Answer key
**Q38: B** — Correct: one hospital laboratory lists centrifuging a specimen for an extended time among the causes of hemolysis [VERIFY: CaroMont, error 2, possible causes]. Why not the others: A lets light break down bilirubin, which lowers the result without breaking cells; C lets the lactate level change, again without hemolysis; D is a labeling error, not damage to the cells.

<!-- TAG: d5 -->

### Practice set: chain of custody (Q39-Q43)

**Q39.** What is the purpose of a chain-of-custody form?

A. To record the patient's insurance details before testing
B. To list the tests ordered and their tube colors
C. To log the courier's route and arrival times
D. To document who handled the specimen

### Answer key
**Q39: D** — Correct: the chain of custody documents the handling of a specimen from collection until it is destroyed, recorded on a custody and control form [VERIFY: 49 CFR 40.3, Chain of custody (ecfr_49cfr40_3_definitions.txt)]. Why not the others: A describes registration; B describes a requisition; C describes a courier log, which tracks a route rather than the specimen's handlers.

<!-- TAG: d5 -->

**Q40.** A custody specimen arrives at the laboratory with its tamper-evident seal broken. What happens?

A. Testing stops, and the problem is documented
B. The laboratory reseals it and goes on testing
C. It is tested, and the collector is called about it
D. It is tested, with the seal noted on the report

### Answer key
**Q40: A** — Correct: under the federal drug-testing rules, a broken or tampered seal is a fatal flaw, so the laboratory documents it and stops testing [VERIFY: 49 CFR 40.83(c)(6) and (d) (ecfr_49cfr40_83_lab_accessioning.txt)]. Why not the others: B hides the break and destroys the evidence of tampering; C and D both test a specimen whose integrity can no longer be shown.

<!-- TAG: d5 -->

**Q41.** A phlebotomist hands a sealed blood alcohol specimen to the police officer who requested it. What must happen at that moment?

A. The officer opens the bag to count the tubes
B. The phlebotomist keeps the form for the clinic's files
C. The officer writes on the requisition instead of the form
D. The form records the giver, the receiver and the time

### Answer key
**Q41: D** — Correct: the chain of custody documents every hand-off, so the custody form records who released the specimen, who received it, and the date and time [VERIFY: 49 CFR 40.3, Chain of custody (ecfr_49cfr40_3_definitions.txt) + 49 CFR 40.79(a)(2), collector's chain-of-custody entries (ecfr_49cfr40_drug_testing.txt)]. Why not the others: A opens a sealed specimen and breaks the chain; B separates the form from the specimen it must travel with; C records the hand-off on the wrong document.

<!-- FACT-CHECK: each transfer recorded on the custody form (giver, receiver, date, time) | facility/legal procedure; 49 CFR 40.3 gives the definition only; SME -->

<!-- TAG: d5 -->

**Q42.** Under the federal workplace drug-testing rules, which finding at the laboratory stops a test?

A. The box was delivered after the lunch hour
B. The specimen was collected on a weekend
C. The bottle was packed in absorbent material
D. The ID numbers on the bottle and form differ

### Answer key
**Q42: D** — Correct: a specimen ID on the bottle that does not match the form is a fatal flaw, and testing stops [VERIFY: 49 CFR 40.83(c)(5) and (d)]. Why not the others: A and B are timing details that do not affect the specimen's identity; C is proper packing, not a flaw.

<!-- TAG: d5 -->

**Q43.** Which specimen calls for chain-of-custody handling?

A. A blood alcohol level drawn at police request
B. A lipid panel drawn for a yearly checkup
C. A CBC drawn before outpatient surgery
D. A fasting glucose drawn for a diabetes follow-up visit

### Answer key
**Q43: A** — Correct: a blood alcohol level drawn for law enforcement may become legal evidence, so its handling is documented from collection on [VERIFY: MedlinePlus Blood Alcohol Level, legal evidence (medlineplus_blood_alcohol.txt) + 49 CFR 40.3, Chain of custody]. Why not the others: B, C and D are routine clinical tests with no legal use, handled under ordinary labeling and transport rules.

<!-- FACT-CHECK: forensic blood alcohol specimens are handled under chain of custody | facility/legal procedure; cross-check Ch7 sources; SME -->

<!-- TAG: d5 -->

### Practice set: transport and packaging (Q44-Q50)

**Q44.** When a specimen is bagged for transport, where does the paper requisition go?

A. Inside the sealed part, wrapped around the tube
B. Taped to the tube, under the patient label
C. Folded into the bottom of the specimen rack
D. In the bag's separate outside pocket

### Answer key
**Q44: D** — Correct: the tube rides in the sealed compartment and the paperwork in the separate outer pocket, so the form stays clean [VERIFY: WHO 2010, 2.2.3 Step 10 (who_drawing_blood_2010.txt) + CHI Health Best Specimens, Specimen Transport]. Why not the others: A puts the paper where a leak would soak it; B covers the tube with paper and can hide the label; C separates the form from its specimen.

<!-- TAG: d5 -->

**Q45.** A facility handles every specimen under universal precautions, and its specimen containers are plainly recognizable as specimens. Under OSHA's Bloodborne Pathogens Standard, when must a container carry the biohazard label or red color-coding?

A. While it stays in the facility's draw room
B. Whenever it holds a coagulation tube
C. Once it leaves the facility
D. When a phlebotomist carries it by hand to the lab

### Answer key
**Q45: C** — Correct: a facility that treats every specimen with universal precautions may skip the label inside the building if containers are recognizable as specimens, but the label or red color is required once they leave [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xiii)(A) (osha_29cfr1910_1030.txt)]. Why not the others: A is the in-facility case the exemption covers; B ties labeling to tube type, which the rule does not; D ties it to who carries the container rather than where it goes.

<!-- TAG: d5 -->

**Q46.** A specimen could pierce its primary container. Under OSHA's standard, the second container must be leak-proof and labeled. What else must it be?

A. Transparent, so the specimen shows
B. Insulated, so it holds the specimen's temperature
C. Puncture-resistant, so nothing pokes through
D. Sterile, so nothing grows inside it

### Answer key
**Q46: C** — Correct: when a specimen could puncture its primary container, OSHA requires the second container to resist punctures as well as prevent leaks [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xiii)(C) (osha_29cfr1910_1030.txt)]. Why not the others: A, B and D name features the standard does not require for this case.

<!-- TAG: d5 -->

**Q47.** Under DOT rules for Category B diagnostic specimens, what is triple packaging?

A. Leakproof primary, leakproof secondary, rigid outer box
B. Three tubes from one patient sealed in a single bag
C. A tube, its requisition and an air waybill together
D. A rack, a cooler and an insulated courier bag

### Answer key
**Q47: A** — Correct: a Category B shipment has three layers: the tube itself, a leakproof second layer, and a sturdy outer box, with both inner layers leakproof for liquids [VERIFY: 49 CFR 173.199(a)(1) and (b) (ecfr_49cfr173_199_category_b.txt)]. Why not the others: B counts tubes, not packaging layers; C lists paperwork, not packaging; D names courier gear rather than the three regulated layers.

<!-- TAG: d5 -->

**Q48.** Liquid specimens are being packed for shipment as Category B. What goes between the primary tube and the secondary packaging?

A. Dry ice packed right up against the tube itself
B. Enough absorbent to take up the entire contents
C. The requisition, folded around the tube
D. A biohazard label wrapped over the tube

### Answer key
**Q48: B** — Correct: absorbent material sits between the primary receptacle and the secondary packaging, in an amount able to absorb the entire contents [VERIFY: 49 CFR 173.199(b)(2)]. Why not the others: A misplaces the dry ice, which belongs outside the secondary packaging; C puts paperwork where a leak would ruin it; D adds a label, which does nothing to contain a leak.

<!-- TAG: d5 -->

**Q49.** A frozen research specimen is shipped with dry ice. Where does the dry ice go?

A. Inside the primary tube
B. Outside the secondary packaging
C. Inside the secondary bag, by the tube
D. Taped to the outside of the box

### Answer key
**Q49: B** — Correct: ice or dry ice belongs outside the second layer of packaging (or in an overpack), and supports keep the inner packages from shifting [VERIFY: 49 CFR 173.199(d)(1)]. Why not the others: A puts dry ice in contact with the specimen itself; C places it inside the secondary packaging, against the rule; D leaves it outside the package, where it protects nothing.

<!-- TAG: d5 -->

**Q50.** Which marking belongs on the outer package of a Category B diagnostic shipment?

A. The patient's name and date of birth
B. A Class 7 radioactive-materials label
C. The UN3373 mark and shipping name
D. The ordering provider's signature and phone number

### Answer key
**Q50: C** — Correct: the outer packaging shows the diamond-shaped UN3373 mark, with the shipping name "Biological substances, Category B" next to it [VERIFY: 49 CFR 173.199(a)(5) + 49 CFR 173.134(a)(1)(ii), UN3373 (ecfr_49cfr173_134_infectious_definitions.txt)]. Why not the others: A puts patient information on the outside, which the rule does not call for and privacy rules discourage; B is the wrong hazard class; D is not a shipping marking.

<!-- TAG: d5 -->

### Practice set: the information system, critical values and results (Q51-Q59)

**Q51.** In many hospitals, how does a routine order reach the phlebotomist's collection list?

A. The nurse phones each order to the draw station
B. The courier brings a paper copy each morning
C. The patient hands over a handwritten list
D. The order is entered in the information system

### Answer key
**Q51: D** — Correct: requests entered in the laboratory information system are placed on a collection list for the phlebotomy team [VERIFY: Downstate Venipuncture Policy (downstate_venipuncture_policy.txt)]. Why not the others: A, B and C describe informal routes that bypass the system the orders are entered in.

<!-- TAG: d5 -->

**Q52.** After a result is finalized in the laboratory information system, how does it usually reach the clinicians caring for an inpatient?

A. It stays in the system until a provider phones
B. It passes by interface into the hospital record
C. It is mailed to the provider once a week
D. It is printed and filed at the draw station

### Answer key
**Q52: B** — Correct: the LIS sends inpatient results to the hospital information system by electronic interface, where clinicians view them in the chart [VERIFY: TMH Laboratory Services Manual, Appendix Q (tmh_lab_services_manual.txt)]. Why not the others: A leaves results waiting for a call; C is far too slow for patient care; D files results where clinicians do not look for them.

<!-- TAG: d5 -->

**Q53.** What is a critical value?

A. A result just outside the reference range
B. A result needing immediate action
C. A result the laboratory could not report after a rejection
D. A result that must be repeated before release

### Answer key
**Q53: B** — Correct: a critical value is a test result that calls for immediate evaluation or treatment by the provider [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values (cdc_ready_set_test_2024.txt) + TMH Laboratory Services Manual, Critical Value definition]. Why not the others: A describes an abnormal result that may not be urgent; C describes a canceled or rejected test; D describes a repeat-testing rule, not a critical result.

<!-- TAG: d5 -->

**Q54.** Who decides which point-of-care results count as critical values?

A. The facility, in its written procedure
B. The company that makes and sells the test kits
C. The patient's health insurance plan
D. A national table that all sites share

### Answer key
**Q54: A** — Correct: each testing site defines which tests have critical values, and a hospital's written procedure states what counts as critical [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values + Joint Commission 2026 Hospital NPG, NPG.01.02.01 EP 1 (joint-commission-2026-hospital-npg.txt)]. Why not the others: B supplies the test, not the facility's alert limits; C has no role in clinical alerts; D does not exist, since critical values are set site by site.

<!-- TAG: d5 -->

**Q55.** A point-of-care glucose result appears on the facility's critical list. What should the phlebotomist do first?

A. Alert the responsible provider at once
B. Chart the result and go on to the next patient
C. Tell the patient which illness the result points to
D. Repeat the test every hour until it returns to normal

### Answer key
**Q55: A** — Correct: staff must know the critical values and how to alert the provider promptly [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values]. Why not the others: B records the result but leaves the provider unaware; C interprets the result, which is outside the phlebotomist's role; D delays the alert while the patient may need treatment.

<!-- TAG: d5 -->

**Q56.** After phoning a critical result, what must be documented?

A. How the patient reacted on hearing the news
B. The color of the tube that was tested
C. The courier who carried the specimen
D. The time of the report and the person told

### Answer key
**Q56: D** — Correct: the site documents when, and to whom, each critical value was reported [VERIFY: CDC Ready? Set? Test! 2024, Guidelines for Critical Values]. Why not the others: A, B and C record details that do not show whether the urgent result reached the right person in time.

<!-- TAG: d5 -->

**Q57.** Under The Joint Commission's National Performance Goals (2026), a hospital's written procedure for critical results must address which item?

A. The acceptable time from result to report
B. The color used to flag a critical alert
C. The patient's consent to be notified
D. The charge for each critical report

### Answer key
**Q57: A** — Correct: the procedure covers the definition of critical results, who reports them to whom, and how much time may pass before the result is reported [VERIFY: Joint Commission 2026 Hospital NPG, NPG.01.02.01 EP 1]. Why not the others: B, C and D are not among the elements the goal requires.

<!-- TAG: d5 -->

**Q58.** A test result is given to a provider over the phone. What should follow?

A. A written report of the result
B. A second phone call the next day
C. A copy of the specimen's label
D. A form signed by the patient

### Answer key
**Q58: A** — Correct: a result communicated verbally is documented, and a written report follows it [VERIFY: CDC Ready? Set? Test! 2024, Recording Results]. Why not the others: B repeats the call without creating a record; C copies a label, not the result; D involves the patient in a provider-to-provider report.

<!-- TAG: d5 -->

**Q59.** A clinic employee who is not involved in a patient's care asks the phlebotomist to look up that patient's results. What should the phlebotomist do?

A. Look it up, since both of them work at the clinic
B. Print the report and leave it at the front desk
C. Decline, since reports go only to authorized persons
D. Read the result aloud but keep the printout

### Answer key
**Q59: C** — Correct: test reports are given only to authorized persons, in line with HIPAA [VERIFY: CDC Ready? Set? Test! 2024, Recording Results + HHS Summary of the HIPAA Privacy Rule (hhs_hipaa_privacy_rule_summary.txt)]. Why not the others: A treats working at the same clinic as a reason to see the record; B leaves the report where anyone can read it; D still discloses the result to someone not entitled to it.

<!-- TAG: d5 -->

:::
