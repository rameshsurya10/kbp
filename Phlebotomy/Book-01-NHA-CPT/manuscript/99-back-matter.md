<!-- drafting-notes
Back matter, Task 14 Step 1. generate_book.py (EXAM_KEYS_TO_BACK_MATTER) moves
each exam's answer keys out of 09-/10- and inserts them as h1 sections titled
"Answers and Explanations: Practice Exam N" BEFORE this file, so the printed
back matter opens with the two keys and continues with the sections below.
Generated blocks, do not hand-edit:
- the two worksheet tables between the DOMAIN-LOOKUP markers come from the
  TAG comments in 09-/10- via tools/domain_lookup.py (run it with the write
  flag after Exam 2 merges; until then the Exam 2 table is a marked
  placeholder that its check flag reports);
- the sources list between the SOURCES markers comes from
  tools/build_sources.py (refcache rows cited in a VERIFY tag only);
- the figure credits between the FIGURE-CREDITS markers come from
  tools/build_figure_credits.py (Servier sentence verbatim).
The quick reference restates Ch5/Ch6 and figures F10/F9 in new wording, with
the CONVENTIONS hedges (inversions, ammonia, lithium, royal blue, red vs gold,
yellow ACD). No pass/fail line and no scaled-score conversion anywhere. The
glossary heading starts with "Glossary" so qa/giveaway_check.py reads it
against both exams; definitions are definitional, not procedural.
Comment stripped at build.
-->

\newpage

# Score-by-Domain Worksheet

::: {.compact}

Score each practice exam by domain as soon as you have checked it against its key. Find each item you answered correctly in the "Item numbers" column, count the correct items in each row, and write the count in "Number correct". Then work out the percent for that row:

Percent = number correct / items in the domain x 100

For example, 21 correct out of the 28 Routine Blood Collections items gives 21 / 28 = 0.75, and 0.75 x 100 = 75, so that row's percent is 75%.

These raw percentages point to the domains that need more study; they do not convert to, or predict, a scaled score on the real exam.

#### Practice Exam 1

<!-- DOMAIN-LOOKUP:09:BEGIN -->

| Domain | Items | Item numbers | Number correct | Percent |
|---|---|---|---|---|
| Safety and Compliance | 26 | 5, 10, 12, 15, 20, 27, 29, 35, 38, 41, 43, 46, 48, 54, 56, 62, 69, 71, 73, 80, 83, 85, 88, 94, 96, 100 | | |
| Patient Preparation | 20 | 4, 6, 8, 13, 18, 21, 23, 32, 39, 42, 57, 60, 64, 66, 72, 74, 76, 84, 91, 93 | | |
| Routine Blood Collections | 28 | 1, 2, 9, 11, 17, 19, 22, 25, 28, 31, 33, 36, 37, 50, 52, 55, 59, 61, 63, 65, 67, 75, 78, 86, 90, 95, 97, 99 | | |
| Special Collections | 12 | 3, 24, 26, 40, 44, 47, 51, 53, 58, 81, 87, 89 | | |
| Processing | 14 | 7, 14, 16, 30, 34, 45, 49, 68, 70, 77, 79, 82, 92, 98 | | |
| **Total** | **100** | | | |

<!-- DOMAIN-LOOKUP:09:END -->

#### Practice Exam 2

<!-- DOMAIN-LOOKUP:10:BEGIN -->

| Domain | Items | Item numbers | Number correct | Percent |
|---|---|---|---|---|
| Safety and Compliance | 26 | 2, 6, 10, 14, 17, 21, 24, 28, 32, 36, 40, 43, 47, 51, 53, 57, 62, 67, 76, 79, 83, 87, 90, 91, 98, 100 | | |
| Patient Preparation | 20 | 3, 8, 13, 19, 25, 29, 35, 39, 44, 50, 52, 59, 63, 69, 71, 73, 78, 85, 88, 93 | | |
| Routine Blood Collections | 28 | 1, 5, 9, 12, 16, 20, 22, 27, 30, 34, 37, 41, 45, 48, 54, 55, 58, 60, 61, 64, 66, 74, 77, 81, 82, 86, 94, 95 | | |
| Special Collections | 12 | 7, 15, 23, 31, 38, 46, 56, 68, 70, 75, 92, 96 | | |
| Processing | 14 | 4, 11, 18, 26, 33, 42, 49, 65, 72, 80, 84, 89, 97, 99 | | |
| **Total** | **100** | | | |

<!-- DOMAIN-LOOKUP:10:END -->

Reread the chapter for your lowest domain and redo its practice items: Chapter 3 for Safety and Compliance, Chapter 4 for Patient Preparation, Chapters 5 and 6 for Routine Blood Collections, Chapter 7 for Special Collections and Chapter 8 for Processing. If the same idea trips you up in several domains, check Chapter 2 as well.

:::

\newpage

# Tube and Order-of-Draw Quick Reference

::: {.compact}

This page condenses Figures F10 and F9 and the capillary sequence from Chapter 6. The venipuncture order below is the sequence commonly published by U.S. clinical laboratories, based on CLSI guidance. Laboratories differ on a few points, noted under the table. Always follow your facility's procedure, and identify every tube by the additive printed on its label, not by the cap color alone.

#### Venipuncture: fill in this order

| Step | Cap (check the label) | Additive | Specimen | Mix* | Example tests |
|---|---|---|---|---|---|
| 1 | Blood culture bottles, aerobic and anaerobic | Nutrient broth | Whole blood in broth | Gently, as the bottle maker directs | Cultures for a suspected bloodstream infection |
| 2 | Light blue | Sodium citrate, 3.2% (binds calcium) | Plasma | 3 to 4 | PT/INR, aPTT, D-dimer, fibrinogen; fill to the line for 9 parts blood to 1 part citrate |
| 3 | Red (plastic) or gold | Clot activator; gold also has separator gel. A glass red tube has no additive | Serum | 5 (glass red: none) | Chemistry, serology, drug levels; on gold, chemistry and lipid panels, hepatitis and HIV antibody tests |
| 4 | Green or light green | Lithium or sodium heparin (blocks thrombin); light green adds gel | Plasma | 8 to 10 | Plasma chemistry, including many STAT panels; ammonia is commonly drawn here and sent on ice, though some laboratories specify EDTA |
| 5 | Lavender or pink | K2EDTA (binds calcium; contains potassium) | Whole blood | 8 to 10 | Lavender: CBC, hemoglobin A1c, ESR. Pink: blood type and antibody screen |
| 6 | Gray | Sodium fluoride with potassium oxalate | Plasma | 8 to 10 | Fasting or timed glucose, lactate, blood alcohol |

\*Mixing counts are those commonly published by tube makers and U.S. laboratories; some guides use a single count for all tubes. Follow the tube maker's instructions and your facility's procedure. Never shake a tube.

#### Points that vary or catch people out

- **Red or gold first.** Both are serum tubes in step 3; which one goes first differs between facilities.
- **Lithium levels.** Draw them in sodium heparin, never in lithium heparin, or in the serum tube your laboratory specifies.
- **Royal blue** (trace elements) comes in a serum version with no anticoagulant, drawn with step 3, and an EDTA version, drawn with step 5. The label says which.
- **Yellow (ACD solution)**, for tissue typing, DNA and paternity testing: published guides disagree, some placing it after gray and others just before gray.
- **Tan** holds K2EDTA certified low in lead, for lead testing.
- **Discard tube.** With a winged set, when light blue is the first tube, draw a plain or citrate discard tube first to clear the air from the tubing; it need not fill and is not sent.
- **Syringe draws** fill the tubes through a blood transfer device in the same order.
- **Culture bottles.** With a winged set or tube holder, the aerobic bottle goes first; for needle-and-syringe draws, published procedures disagree.
- **Wrong tube?** Collect the correct tube. Never pour blood from one tube into another.

#### Skin puncture: a different order

| Order | Container | Why it sits here |
|---|---|---|
| 1 | EDTA (lavender), for hematology | Platelets start to clump at the wound almost at once, so blood counts go first |
| 2 | Other additive containers, such as heparin (green) | Additive containers before the one that is meant to clot |
| 3 | Serum (red or gold) | It is supposed to clot, so it comes last |

Where capillary blood gases fit in this order differs between laboratories.

:::

\newpage

# Glossary

::: {.glossary}

Plain definitions of terms used in this book, in the sense the chapters use them. The chapter that teaches a term gives the full detail.

**ABO system**: the blood-group system defined by whether the A antigen, the B antigen, both or neither sits on a person's red cells.

**Additive**: any substance a tube maker places inside a collection tube, such as an anticoagulant, a clot activator, separator gel or a preservative.

**Aerobic bottle**: the blood-culture bottle meant for microbes that need oxygen to grow.

**Airborne infection isolation room (AIIR)**: a single-patient room with negative air pressure, used under Airborne Precautions.

**Aliquot**: a portion of serum, plasma or another specimen moved into its own tube so it can be tested or stored apart from the original.

**Anaerobic bottle**: the blood-culture bottle meant for microbes that grow without oxygen.

**Analytical phase**: the stage of laboratory work in which the test itself is run.

**Antecubital fossa**: the shallow hollow on the front of the elbow, crossed by the superficial veins most used for venipuncture.

**Antibody**: a protein made by the immune system that binds to one particular antigen.

**Anticoagulant**: a tube additive or a medicine that keeps blood from clotting.

**Antigen**: a marker the immune system can recognize; antigens on the red-cell surface set a person's blood group.

**Antiseptic**: a product applied to skin to cut down the number of microorganisms on it before a puncture.

**Arteriole**: one of the smallest branches of an artery, leading into a capillary bed.

**Artery**: a vessel that carries blood away from the heart, under higher pressure than a vein.

**Basal state**: the body's resting condition early in the morning, after an overnight fast and before food or exercise.

**Basilic vein**: the superficial vein on the little-finger (ulnar) side of the forearm and arm.

**Bevel**: the slanted, sharpened face at the tip of a needle.

**Bilirubin**: a yellow-orange pigment the body makes when it breaks down worn-out red cells.

**Blood culture**: a test in which blood is incubated in nutrient broth to look for bacteria or fungi in the bloodstream.

**Blood transfer device**: a shielded holder with a needle inside it, used to move blood from a syringe into evacuated tubes.

**Bloodborne pathogens**: microorganisms carried in blood that can cause disease, such as hepatitis B virus, hepatitis C virus and HIV.

**Bloodborne Pathogens Standard**: the OSHA regulation, 29 CFR 1910.1030, that sets out what employers must do to protect workers who may contact blood.

**Buffy coat**: the thin, pale band of white cells and platelets that settles between the plasma and the red cells in a spun anticoagulated tube.

**Calcaneus**: the heel bone.

**Capillary**: the smallest kind of blood vessel, whose thin wall lets oxygen, nutrients and wastes pass between blood and tissue.

**Carryover**: the passing of a trace of one tube's additive into the next tube on the back end of the needle.

**Category B**: the U.S. Department of Transportation category under which most diagnostic specimens travel by courier or air, marked UN3373.

**Centrifuge**: a machine that spins tubes at high speed so their contents separate into layers.

**Cephalic vein**: the superficial vein on the thumb (radial) side of the forearm and arm.

**Chain of custody**: a continuous, signed record of every person who has charge of a specimen from collection until testing, kept for specimens whose results may be used for legal or employment purposes.

**Chain of infection**: the six linked conditions that let an infection spread: an infectious agent, a reservoir, a portal of exit, a mode of transmission, a portal of entry and a susceptible host.

**CLIA**: the Clinical Laboratory Improvement Amendments, the federal program, run by CMS, that certifies U.S. sites testing human specimens.

**CLIA-waived test**: a test CMS considers simple enough, and unlikely enough to go wrong when its instructions are followed, to run under a Certificate of Waiver.

**Clean-catch urine**: a midstream urine specimen collected after the area around the urinary opening has been cleaned, so that skin bacteria are less likely to enter it.

**Clot activator**: a tube additive that speeds clotting so serum is ready sooner.

**Coagulation**: the chain of clotting-factor reactions that ends in a fibrin clot; the third stage of hemostasis.

**Collapsed vein**: a vein whose walls fall together during a draw, so blood stops flowing into the tube.

**Critical value**: a test result so far outside the expected range that it may point to a threat to the patient's health and calls for urgent reporting.

**Cryoglobulins**: blood proteins that come out of solution as blood cools and dissolve again once it is warmed.

**Custody and control form**: the form that accompanies a drug-test specimen and documents its collection and each hand-off.

**Discard tube**: a tube filled first and then thrown away, so that the air in a winged set's tubing does not take the place of blood in the tube that follows.

**Donning and doffing**: putting personal protective equipment on and taking it off, each in a set sequence.

**Dorsal venous arch**: the network of superficial veins on the back of the hand.

**Edema**: swelling caused by fluid collecting in the tissues.

**EDTA**: an anticoagulant that ties up calcium; lavender and pink tubes hold its potassium form, K2EDTA.

**Engineering control**: a device or design feature that isolates or removes a hazard, such as a sharps container or a needle with a built-in safety shield.

**Erythrocyte**: a red blood cell, which carries oxygen to the tissues.

**Evacuated tube system**: a closed system made up of a multisample needle, a tube holder and tubes sealed with a vacuum.

**Expressed consent**: agreement the patient gives in words, spoken or written.

**Exposure control plan**: an employer's written plan for removing or reducing workers' contact with blood and other potentially infectious materials.

**Fasting**: taking no food and no drink except plain water for the length of time a test calls for.

**Fibrin**: the threadlike protein that weaves platelets and cells into a stable clot.

**Fibrinogen**: a clotting protein in plasma that is converted into fibrin.

**Fibrinolysis**: the dissolving of a clot by plasmin after the vessel has healed; the fourth stage of hemostasis.

**Fistula** (for dialysis): a connection made surgically between an artery and a vein, usually in the arm, to give access for dialysis.

**Formed elements**: the cells and cell fragments in blood: red cells, white cells and platelets.

**Gauge**: the number that describes a needle's width; the larger the number, the narrower the needle.

**Gel separator tube**: a tube holding a gel that moves up to form a barrier between the cells and the liquid when the tube is centrifuged.

**Glucose tolerance test (OGTT)**: a test that measures blood glucose at set times after the patient drinks a measured dose of glucose.

**Hand hygiene**: cleaning the hands, either with an alcohol-based hand rub or with soap and water.

**Hematocrit**: the share of a blood sample's volume made up of packed red cells; also called the packed cell volume.

**Hematoma**: a collection of blood that has leaked out of a vessel into the surrounding tissue, seen as a swelling and later a bruise.

**Hemoconcentration**: a rise in the concentration of blood cells and large molecules relative to the liquid part of the blood.

**Hemolysis**: the breaking apart of red blood cells, which releases their contents into the surrounding liquid.

**Hemophilia**: an inherited bleeding disorder in which a clotting factor is low or missing.

**Hemostasis**: the body's way of stopping bleeding, taught in this book as four stages: vascular, platelet, coagulation and fibrinolysis.

**Heparin**: an anticoagulant that works by blocking thrombin; tubes carry it as a lithium or a sodium salt.

**HIPAA Privacy Rule**: the federal rule that limits how health plans, health-care providers and other covered entities may use and share patients' health information.

**Hypoglycemia**: a blood glucose level that is too low.

**ICD-10-CM**: the code set used in the United States to record diagnoses.

**Implied consent**: agreement a patient shows through actions rather than words.

**Informed consent**: agreement given after a licensed practitioner has explained a proposed procedure, its benefits and risks, and the alternatives.

**INR (international normalized ratio)**: a standardized way of reporting a prothrombin time, so results from different laboratories can be compared.

**Inversion**: turning a tube completely upside down and back upright once, to mix the blood with the additive.

**Laboratory information system (LIS)**: the computer system that follows a specimen from the order to the reported result.

**Lancet**: a sterile device with a short point or blade for puncturing the skin.

**Leukocyte**: a white blood cell, part of the body's defense against infection.

**Mastectomy**: surgery that removes all or part of a breast.

**Median cubital vein**: the superficial vein that slants across the antecubital fossa, joining the cephalic and basilic veins.

**Microcollection container**: a small tube made to receive the drops of blood from a skin puncture.

**Multisample needle**: a needle sharpened at both ends, made for evacuated tubes, so that several tubes can be filled from a single puncture.

**Near miss (close call)**: a mistake that is stopped in time, so no one is affected by it.

**Needlestick Safety and Prevention Act**: the federal law that revised the Bloodborne Pathogens Standard, adding requirements for safer sharps devices, input from front-line workers and a sharps injury log.

**Newborn screening**: the state public-health testing done on drops of a newborn's blood, collected on the printed circles of a filter-paper card.

**Occult blood**: blood in a specimen, such as stool, in amounts too small to see.

**Order of draw**: the fixed sequence for filling tubes during a multi-tube collection, arranged so that additive carried from one tube cannot change the results of the next.

**Osteomyelitis**: an infection of bone.

**Palpation**: examining by touch, as when feeling for a vein.

**Partial thromboplastin time (PTT)**: a clotting test of the intrinsic pathway, used to monitor heparin therapy.

**Peak level**: the highest concentration a drug reaches in the blood after a dose.

**Personal protective equipment (PPE)**: gloves, gowns, masks, respirators, goggles and face shields worn as a barrier against infectious material.

**Petechiae**: tiny red spots caused by pinpoint bleeding into the skin.

**Plantar**: on the sole of the foot.

**Plasma**: the liquid part of blood that has been kept from clotting, with its clotting proteins still in it.

**Plasmin**: the enzyme that breaks fibrin down during fibrinolysis.

**Platelet (thrombocyte)**: a cell fragment that helps seal a damaged vessel by forming a plug.

**Point-of-care testing (POCT)**: testing done at or near the patient instead of in the main laboratory.

**Post-analytical phase**: the stage after testing, in which results are reported and interpreted.

**Potassium oxalate**: an additive that ties up calcium, paired with sodium fluoride in the gray tube.

**Pre-analytical phase**: everything that happens before a specimen is tested, including patient preparation, collection, handling and transport.

**Primary hemostasis**: the forming of the platelet plug.

**Prothrombin time (PT)**: a clotting test of the extrinsic pathway, used to see how well warfarin is working.

**Quality control (QC)**: routine checks, such as testing materials whose results are already known, that show whether a test method or instrument is performing as expected.

**Quantity not sufficient (QNS)**: a specimen with too little volume for the test ordered.

**Requisition**: the order, on paper or in the computer, that names the patient, the tests requested and the ordering provider.

**Reservoir**: the place where an infectious agent lives and multiplies, such as a person, an animal or a contaminated surface.

**Respirator**: a close-fitting face piece, such as an N95, that filters small airborne particles from the air the wearer breathes.

**Rh**: a protein (antigen) that may sit on the red cells; blood that carries it is Rh-positive, and blood that lacks it is Rh-negative.

**Secondary hemostasis**: the clotting-factor cascade that builds the fibrin mesh around the platelet plug.

**Serum**: the liquid left after blood has clotted; it lacks the clotting proteins that plasma still contains.

**Sharps container**: a closable, puncture-resistant, leakproof and labeled container for used needles, lancets and other sharp items.

**Sharps injury log**: an employer's confidential record of injuries caused by contaminated sharps.

**Skin puncture**: collection of capillary blood through a small puncture in a finger or heel; also called capillary or dermal puncture.

**Sodium citrate**: an anticoagulant that ties up calcium, held as a 3.2% solution in the light blue tube.

**Sodium fluoride**: a preservative additive in the gray tube, paired with potassium oxalate.

**Sputum**: mucus coughed up from deep in the lungs, as distinct from saliva.

**Standard Precautions**: the infection-control practices used with every patient in every setting, whatever the patient's infection status.

**STAT**: an order to be collected and tested immediately.

**Susceptible host**: a person whose defenses cannot stop a particular infectious agent.

**Syncope**: fainting; a brief loss of consciousness.

**Teach-back**: asking patients to explain in their own words what they have just been told, to confirm they understood it.

**Therapeutic drug monitoring (TDM)**: measuring the level of a drug in the blood so the dose can be kept effective and safe.

**Thrombin**: the clotting enzyme that converts fibrinogen into fibrin.

**Tourniquet**: a band placed around the upper arm to hold back blood leaving the arm, so the veins below it fill and are easier to find.

**Transmission-Based Precautions**: Contact, Droplet or Airborne Precautions, used in addition to Standard Precautions for certain infections.

**Triple packaging**: the three layers used to ship specimens: a leakproof primary container, a leakproof secondary layer and a sturdy outer package.

**Trough level**: the lowest concentration a drug reaches in the blood between doses.

**Tube holder**: the plastic barrel that a multisample needle screws into, keeping each tube lined up with the back of the needle.

**Universal Precautions**: the older approach, still named in OSHA's standard, of treating human blood and certain body fluids as if they carry bloodborne pathogens.

**Vasovagal reaction**: the common fainting response that can occur during or after a blood draw.

**Vein**: a vessel that returns blood to the heart under low pressure; valves in the medium and large veins keep blood from flowing backward.

**Venipuncture**: puncturing a vein with a needle to collect blood.

**Venule**: a small vessel that gathers blood from capillaries and drains into a vein.

**Winged collection set**: a short needle with flexible plastic wings, attached to thin tubing; often called a butterfly.

**Work practice control**: a change in the way a task is done that lowers the risk of exposure, such as a rule against recapping a needle with two hands.

:::

\newpage

# Sources

The teaching in this book was checked against the free public sources listed below, all retrieved in October 2026. Web addresses change; if one no longer works, search for the title on the publisher's site. Listing a source does not mean that its publisher has reviewed or approved this book. Text from these sources was paraphrased, never copied.

U.S. laboratory practice for blood collection, including the order of draw, is based on standards published by the Clinical and Laboratory Standards Institute (CLSI). Those standards are sold rather than published free, and this book does not reproduce them; it teaches the practices as U.S. clinical laboratories commonly publish them in the sources below.

::: {.sources}

<!-- SOURCES:BEGIN -->

#### Federal laws and regulations

- 49 CFR 173.134 Class 6, Division 6.2 definitions and exceptions (Category B for diagnostic purposes, UN3373, patient specimens). <https://www.ecfr.gov/current/title-49/section-173.134>
- DOT, 49 CFR 173.199, Category B infectious substances. <https://www.ecfr.gov/current/title-49/section-173.199>
- DOT, 49 CFR 40.3, Definitions. <https://www.ecfr.gov/current/title-49/section-40.3>
- DOT, 49 CFR 40.83, How laboratories process incoming specimens. <https://www.ecfr.gov/current/title-49/section-40.83>
- DOT, 49 CFR Part 40, Procedures for Transportation Workplace Drug and Alcohol Testing Programs. <https://www.ecfr.gov/current/title-49/subtitle-A/part-40>
- FDA, 21 CFR 630.10, General donor eligibility requirements. <https://www.ecfr.gov/current/title-21/section-630.10>
- FDA, 21 CFR 630.15, Donor eligibility requirements specific to Whole Blood. <https://www.ecfr.gov/current/title-21/section-630.15>
- HHS, 45 CFR 92.201, Meaningful access for individuals with limited English proficiency. <https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-92/subpart-C/section-92.201>
- Needlestick Safety and Prevention Act, Public Law 106-430. <https://www.govinfo.gov/content/pkg/PLAW-106publ430/html/PLAW-106publ430.htm>
- Occupational Safety and Health Administration, 29 CFR 1910.1030 (bloodborne pathogens). <https://www.ecfr.gov/current/title-29/section-1910.1030>

#### Federal agencies: CDC, OSHA, FDA, CMS, HHS and others

- AHRQ Patient Safety Network, Reporting Patient Safety Events (primer). <https://psnet.ahrq.gov/primer/reporting-patient-safety-events>
- AHRQ, Health Literacy Universal Precautions Toolkit, Tool 5: Teach-Back. <https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html>
- CDC and HICPAC, 2007 Guideline for Isolation Precautions. <https://www.cdc.gov/infection-control/media/pdfs/Guideline-Isolation-H.pdf>
- CDC and HICPAC, Guidelines for Environmental Infection Control: Environmental Services. <https://www.cdc.gov/infection-control/hcp/environmental-control/environmental-services.html>
- CDC, About Newborn Dried Blood Spot Screening. <https://www.cdc.gov/newborn-screening/about/index.html>
- CDC, Best Practices for Occupational Exposure to Blood. <https://www.cdc.gov/dental-infection-control/hcp/dental-ipc-faqs/occupational-exposure.html>
- CDC, Clinical Safety: Hand Hygiene for Healthcare Workers. <https://www.cdc.gov/clean-hands/hcp/clinical-safety/index.html>
- CDC, Core Infection Prevention and Control Practices. <https://www.cdc.gov/infection-control/hcp/core-practices/index.html>
- CDC, Diabetic Ketoacidosis. <https://www.cdc.gov/diabetes/about/diabetic-ketoacidosis.html>
- CDC, First Aid for Seizures (Epilepsy). <https://www.cdc.gov/epilepsy/first-aid-for-seizures/index.html>
- CDC, Guidelines for Collecting and Handling of Clinical Specimens for COVID-19 Testing. <https://www.cdc.gov/covid/hcp/clinical-care/clinical-specimen-guidelines.html>
- CDC, Low Blood Sugar (Hypoglycemia). <https://www.cdc.gov/diabetes/about/low-blood-sugar-hypoglycemia.html>
- CDC, National Center for Health Statistics, ICD-10-CM. <https://www.cdc.gov/nchs/icd/icd-10-cm/index.html>
- CDC, Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 1, Section 10: Chain of Infection. <https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section10.html>
- CDC, Ready? Set? Test! (waived testing booklet, 2024). <https://www.cdc.gov/lab-quality/docs/waived-tests/ReadySetTest_2024_Final.pdf>
- CDC, Sequence for Putting On and Removing PPE. <https://www.cdc.gov/hai/pdfs/ppe/ppe-sequence.pdf>
- CDC, Standard Precautions for All Patient Care. <https://www.cdc.gov/infection-control/hcp/basics/standard-precautions.html>
- CDC, Transmission-Based Precautions. <https://www.cdc.gov/infection-control/hcp/basics/transmission-based-precautions.html>
- CDC, Treatment of Low Blood Sugar (Hypoglycemia). <https://www.cdc.gov/diabetes/treatment/treatment-low-blood-sugar-hypoglycemia.html>
- CMS, How to Obtain a CLIA Certificate of Waiver. <https://www.cms.gov/regulations-and-guidance/legislation/clia/downloads/howobtaincertificateofwaiver.pdf>
- CMS, ICD-10 Codes. <https://www.cms.gov/medicare/coding-billing/icd-10-codes>
- FDA, Blood Glucose Monitoring Devices. <https://www.fda.gov/medical-devices/in-vitro-diagnostics/blood-glucose-monitoring-devices>
- FDA, Home Use Tests: Pregnancy. <https://www.fda.gov/medical-devices/home-use-tests/pregnancy>
- HealthCare.gov Glossary, Coinsurance. <https://www.healthcare.gov/glossary/co-insurance/>
- HealthCare.gov Glossary, Copayment. <https://www.healthcare.gov/glossary/co-payment/>
- HealthCare.gov Glossary, Deductible. <https://www.healthcare.gov/glossary/deductible/>
- HealthIT.gov, What are electronic health records (EHRs)?. <https://www.healthit.gov/topic/health-it-and-health-information-exchange-basics/what-are-electronic-health-records-ehrs>
- HHS HIPAA FAQ, May physician's offices use patient sign-in sheets or call out the names of their patients in their waiting rooms?. <https://www.hhs.gov/hipaa/for-professionals/faq/may-health-care-providers-use-sign-in-sheets/index.html>
- HHS Office for Civil Rights, Limited English Proficiency. <https://www.hhs.gov/civil-rights/for-individuals/special-topics/limited-english-proficiency/index.html>
- HHS, Summary of the HIPAA Privacy Rule. <https://www.hhs.gov/hipaa/for-professionals/privacy/laws-regulations/index.html>
- HRSA, Newborn Screening Process. <https://newbornscreening.hrsa.gov/newborn-screening-process>
- NIOSH Publication 97-111, Selecting, Evaluating, and Using Sharps Disposal Containers. <https://stacks.cdc.gov/view/cdc/6386>
- OSHA Fact Sheet, Bloodborne Pathogen Exposure Incidents. <https://www.osha.gov/sites/default/files/publications/bbfact04.pdf>
- OSHA Fact Sheet, Hepatitis B Vaccination Protection. <https://www.osha.gov/sites/default/files/publications/bbfact05.pdf>
- OSHA QuickFacts, Laboratory Safety: Centrifuges. <https://www.osha.gov/sites/default/files/publications/OSHAquickfacts-lab-safety-centrifuges.pdf>
- OSHA, Standard Interpretation of June 12, 2002, on reuse of blood tube holders. <https://www.osha.gov/laws-regs/standardinterpretations/2002-06-12>
- U.S. Bureau of Labor Statistics, Occupational Outlook Handbook: Phlebotomists. <https://www.bls.gov/ooh/healthcare/phlebotomists.htm>

#### National Library of Medicine and National Institutes of Health

- MedlinePlus Lab Tests, Blood Alcohol Level. <https://medlineplus.gov/lab-tests/blood-alcohol-level/>
- MedlinePlus Lab Tests, Cortisol Test. <https://medlineplus.gov/lab-tests/cortisol-test/>
- MedlinePlus Lab Tests, Crystals in Urine. <https://medlineplus.gov/lab-tests/crystals-in-urine/>
- MedlinePlus Lab Tests, Fasting for a Blood Test. <https://medlineplus.gov/lab-tests/fasting-for-a-blood-test/>
- MedlinePlus Lab Tests, Fecal Occult Blood Test. <https://medlineplus.gov/lab-tests/fecal-occult-blood-test-fobt/>
- MedlinePlus Lab Tests, Partial Thromboplastin Time (PTT) Test. <https://medlineplus.gov/lab-tests/partial-thromboplastin-time-ptt-test/>
- MedlinePlus Lab Tests, Prothrombin Time Test and INR. <https://medlineplus.gov/lab-tests/prothrombin-time-test-and-inr-ptinr/>
- MedlinePlus Lab Tests, Semen Analysis. <https://medlineplus.gov/lab-tests/semen-analysis/>
- MedlinePlus Lab Tests, Sputum Culture. <https://medlineplus.gov/lab-tests/sputum-culture/>
- MedlinePlus Lab Tests, Therapeutic Drug Monitoring. <https://medlineplus.gov/lab-tests/therapeutic-drug-monitoring/>
- MedlinePlus Medical Encyclopedia, Bleeding. <https://medlineplus.gov/ency/article/000045.htm>
- MedlinePlus Medical Encyclopedia, Bleeding disorders. <https://medlineplus.gov/ency/article/001304.htm>
- MedlinePlus Medical Encyclopedia, Bleeding into the skin. <https://medlineplus.gov/ency/article/003235.htm>
- MedlinePlus Medical Encyclopedia, Blood culture. <https://medlineplus.gov/ency/article/003744.htm>
- MedlinePlus Medical Encyclopedia, Blood typing. <https://medlineplus.gov/ency/article/003345.htm>
- MedlinePlus Medical Encyclopedia, Fainting. <https://medlineplus.gov/ency/article/003092.htm>
- MedlinePlus Medical Encyclopedia, Glucose tolerance test. <https://medlineplus.gov/ency/article/003466.htm>
- MedlinePlus Medical Encyclopedia, Nasopharyngeal culture. <https://medlineplus.gov/ency/article/003747.htm>
- MedlinePlus Medical Encyclopedia, Newborn screening tests. <https://medlineplus.gov/ency/article/007257.htm>
- MedlinePlus Medical Encyclopedia, Potassium test. <https://medlineplus.gov/ency/article/003484.htm>
- MedlinePlus Medical Encyclopedia, Rh incompatibility. <https://medlineplus.gov/ency/article/001600.htm>
- MedlinePlus Medical Encyclopedia, Throat swab culture. <https://medlineplus.gov/ency/article/003746.htm>
- MedlinePlus Medical Encyclopedia, Venipuncture. <https://medlineplus.gov/ency/article/003423.htm>
- MedlinePlus, Appendix A: Word parts and what they mean. <https://medlineplus.gov/appendixa.html>
- MedlinePlus, Blood (health topic). <https://medlineplus.gov/blood.html>
- MedlinePlus, Latex Allergy (health topic). <https://medlineplus.gov/latexallergy.html>
- National Cancer Institute, NCI Dictionary of Cancer Terms: hemolysis. <https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hemolysis>
- National Cancer Institute, NCI Dictionary of Cancer Terms: plasma. <https://www.cancer.gov/publications/dictionaries/cancer-terms/def/plasma>
- National Cancer Institute, NCI Dictionary of Cancer Terms: serum. <https://www.cancer.gov/publications/dictionaries/cancer-terms/def/serum>
- National Cancer Institute, SEER Training: Circulatory Pathways. <https://training.seer.cancer.gov/anatomy/cardiovascular/blood/pathways.html>
- National Cancer Institute, SEER Training: Classification and Structure of Blood Vessels. <https://training.seer.cancer.gov/anatomy/cardiovascular/blood/classification.html>
- National Cancer Institute, SEER Training: Physiology of Circulation. <https://training.seer.cancer.gov/anatomy/cardiovascular/blood/physiology.html>
- NIDDK, Diabetes Tests and Diagnosis. <https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis>

#### World Health Organization

- Howie SRC, Blood sample volumes in child health research: review of safe limits, Bulletin of the World Health Organization 2011;89:46-53. <https://pmc.ncbi.nlm.nih.gov/articles/PMC3040020/>
- World Health Organization, WHO Guidelines on Drawing Blood: Best Practices in Phlebotomy (2010). <https://iris.who.int/items/5f1beec7-cb76-4699-a226-433c09de6145>

#### State and local government

- Minnesota Department of Health, Newborn Screening Blood Specimen Collection and Handling Procedure. <https://www.health.state.mn.us/people/newbornscreening/providers/bloodspecimenprocedure.pdf>
- Pennsylvania Department of Health, How to Collect a Throat Swab for Culture. <https://www.pa.gov/content/dam/copapwp-pagov/en/health/documents/topics/documents/programs/haip-as/How%20to%20Collect%20a%20Throat%20Swab%20for%20Culture.pdf>
- Pennsylvania Department of Health, How to Collect a Wound Culture. <https://www.pa.gov/content/dam/copapwp-pagov/en/health/documents/topics/documents/programs/haip-as/How%20to%20Collect%20a%20Wound%20Culture_v3.pdf>
- San Diego Police Department Crime Laboratory, Alcohol Manual (2025). <https://www.sandiego.gov/sites/default/files/2025-08/2025-jul-fcu-alcohol-2025.pdf>
- West Virginia Office of Laboratory Services, Blood Collection on Filter Paper for Newborn Screening. <https://dhhr.wv.gov/ols/labs/Documents/NBS/Newborn%20Specimen%20Collection%20Procedure.pdf>

#### Accrediting and professional organizations

- American Heart Association, Chain of Survival. <https://cpr.heart.org/en/resources/cpr-facts-and-stats/chain-of-survival>
- American Heart Association, What Is CPR. <https://cpr.heart.org/en/resources/what-is-cpr>
- American Hospital Association, The Patient Care Partnership. <https://www.aha.org/system/files/2018-01/aha-patient-care-partnership.pdf>
- American Red Cross, Eligibility Requirements. <https://www.redcrossblood.org/donate-blood/how-to-donate/eligibility-requirements.html>
- The Joint Commission, National Performance Goals (2026), hospital goal list. <https://digitalassets.jointcommission.org/api/public/content/8d49c3ffa9934ffda2ff83b5ad860ea7?v=aae10901>
- The Joint Commission, National Performance Goals (2026), Hospital Program. <https://digitalassets.jointcommission.org/api/public/content/9ca80055182b4274842a5780a94f2c82>

#### Reference texts and journal articles

- Clinical anatomy of the cephalic vein for safe performance of venipuncture (PubMed Central PMC5804645). <https://pmc.ncbi.nlm.nih.gov/articles/PMC5804645/>
- Krishnan and Kasthuri, Informed Consent, Medical Journal Armed Forces India (PubMed Central PMC4925362). <https://pmc.ncbi.nlm.nih.gov/articles/PMC4925362/>
- LibreTexts, James Madison University A&P: Fibrinolysis. <https://med.libretexts.org/Courses/James_Madison_University/A_and_P_for_STEM_Educators/14%3A_Cardiovascular_System_-_Blood/14.05%3A_Hemostasis/14.5G%3A_Fibrinolysis>
- LibreTexts, James Madison University A&P: Overview of Hemostasis. <https://med.libretexts.org/Courses/James_Madison_University/A_and_P_for_STEM_Educators/14%3A_Cardiovascular_System_-_Blood/14.05%3A_Hemostasis/14.5A%3A_Overview_of_Hemostasis>
- Order of draw of blood samples affect potassium results without K-EDTA contamination, Biochemia Medica 2021 (PubMed Central PMC8047790). <https://pmc.ncbi.nlm.nih.gov/articles/PMC8047790/>
- Patterns of superficial veins in the cubital fossa (PubMed Central PMC9256478). <https://pmc.ncbi.nlm.nih.gov/articles/PMC9256478/>
- StatPearls, ABO Blood Group System (NBK580518). <https://www.ncbi.nlm.nih.gov/books/NBK580518/>
- StatPearls, Anatomy, Shoulder and Upper Limb, Cubital Fossa (NBK551674). <https://www.ncbi.nlm.nih.gov/books/NBK551674/>
- StatPearls, Anatomy, Shoulder and Upper Limb, Veins (NBK546676). <https://www.ncbi.nlm.nih.gov/books/NBK546676/>
- StatPearls, Hematocrit (NBK542276). <https://www.ncbi.nlm.nih.gov/books/NBK542276/>
- StatPearls, Informed Consent (NBK430827). <https://www.ncbi.nlm.nih.gov/books/NBK430827/>
- StatPearls, Overview on Ordering and Evaluation of Laboratory Tests (NBK570615). <https://www.ncbi.nlm.nih.gov/books/NBK570615/>
- StatPearls, Phlebotomy (NBK574569). <https://www.ncbi.nlm.nih.gov/books/NBK574569/>
- StatPearls, Physiology, Coagulation Pathways (NBK482253). <https://www.ncbi.nlm.nih.gov/books/NBK482253/>
- StatPearls, Physiology, Hemostasis (NBK545263). <https://www.ncbi.nlm.nih.gov/books/NBK545263/>
- University of Texas at Arlington, Respecting Patient Pronouns and Using Gender-Affirming Language. <https://academicpartnerships.uta.edu/healthcare-nursing-online-programs/rn-to-bsn/respecting-patient-pronouns-medical-care/>

#### Laboratory and hospital procedures

- A blood-culture bottle manufacturer's needle-and-syringe collection poster (2026).
- A second tube manufacturer's order-of-draw and mixing flyer.
- ACL Laboratories, Blood Culture Collection and Preparation (2023). <https://referencemanual.aclab.com/wp-content/uploads/2023/08/BloodCulturePreparation823.pdf>
- Akron Children's Hospital Laboratory, Blood Culture. <https://www.akronchildrens.org/lab_tests/Blood-Culture.html>
- Akron Children's Hospital Laboratory, Performing a Venipuncture. <https://akronchildrens.org/lab_test_specimen_procedures/PERFORMING_A_VENIPUNCTURE.html>
- Akron Children's Hospital Laboratory, test directory: Ammonia. <https://akronchildrens.org/lab_tests/Ammonia.html>
- Akron Children's Hospital Laboratory, test directory: Lactic Acid. <https://akronchildrens.org/lab_tests/Lactic-Acid3.html>
- Alabama Department of Public Health, Bureau of Clinical Laboratories, Collect Stool Specimens At Home Instructions. <https://www.alabamapublichealth.gov/infectiousdiseases/assets/bcl_collect_stool.pdf>
- ARUP Laboratories, Hemostasis/Thrombosis Specimen Collection and Handling. <https://ltd.aruplab.com/Tests/Pdf/60>
- Ascend Clinical reference manual, Red/Yellow Top Tube (gel, clot activator): clot 30 min to 2 h, separate serum within 2 h of collection, never re-spin the same tube. <https://referencemanual.aclab.com/?p=53>
- Bassett Healthcare Network, laboratory testing directory: Bilirubin, Direct. <https://www.bassett.org/sites/default/files/lab-manual/testing-directory/b-files/Bilirubin%2C%20Direct.pdf>
- Brant Community Healthcare System, Blood Culture. <https://www.bchsys.org/lab-testing-info/a-z-services-microbiology/b/blood-culture/>
- California Institute of Technology, Neurotechnology Laboratory, Syringe needle gauge chart. <https://leech.caltech.edu/cntl/?p=303>
- CaroMont Health Laboratory, Specimen Collection and Preparation. <https://www.caromonthealth.org/media/ybpnhmuh/page-5c_specimen-collection-and-preparation.pdf>
- Center for Phlebotomy Education, The Order of Draw Series Part Six: Potassium Oxalate & Sodium Fluoride Tubes. <https://centerforphlebotomyeducation.substack.com/p/the-order-of-draw-series-part-six>
- CHI Health Laboratory, Best Specimens for the Laboratory. <https://www.chihealth.com/content/dam/chihealthcom/documents/services/laboratory/best-specimens-for-laboratory.pdf>
- Children's Minnesota Laboratory, Alcohol, Ethyl. <https://www.childrensmn.org/Manuals/Lab/chemistry/alcohol-ethyl.pdf>
- Children's Minnesota Laboratory, Appropriate Maximum Phlebotomy Volumes. <https://www.childrensmn.org/departments/lab/pdf/phleb2.pdf>
- Children's Minnesota Laboratory, Throat Culture, Routine. <https://www.childrensmn.org/Manuals/Lab/microbioviral/throat-culture-routine.pdf>
- Conway Medical Center, LAB-SPC-04.02, Order of Draw for Blood Collections. <https://www.conwaymedicalcenter.com/wp-content/uploads/2018/09/LAB04.02.pdf>
- Creighton University Research and Compliance SOP CLN-29.00, Obtaining a Blood Sample (rev. 8/30/2010). <https://creighton.edu/sites/default/files/2024-03/CLN-29_00_Obtaining_a_Blood_Sample.pdf>
- Darwin Microfluidics, Syringe Needle Gauge Table (2023). <https://blog.darwin-microfluidics.com/syringe-needle-gauge-table/>
- Hamad Medical Corporation Lab Guide, Adult Venous Blood Collection: Complications. <https://hamad.qa/EN/LabGuide/Adult-Venous-Blood-Collection/Pages/Complications.aspx>
- Henry Ford Health, Lab User's Guide: Venipuncture and Arterial Puncture Policy. <https://lug.hfhs.org/veni.htm>
- Labcorp, test 002022: Glucose, Two-hour Postprandial. <https://www.labcorp.com/tests/002022/glucose-two-hour-postprandial>
- Labcorp, test 101200: Glucose Tolerance Test, Two-hour. <https://www.labcorp.com/tests/101200/glucose-tolerance-test-gtt-two-hour-oral-who-protocol>
- Main Line Health Laboratories, Micro Blood Collection. <https://www.mainlinehealth.org/specialties/pathology/services-for-health-care-professionals/micro-blood-collection>
- Michigan Medicine Laboratories (MLabs), Order of draw for multiple tube collections. <https://mlabs.umich.edu/media/179>
- Michigan Medicine Laboratories (MLabs), Submitting a Specimen. <https://mlabs.umich.edu/tests/submitting-specimen>
- Michigan Medicine Laboratories (MLabs), test directory: Ammonia. <https://mlabs.umich.edu/tests/ammonia>
- Michigan Medicine Laboratories (MLabs), test directory: Bilirubin, Total. <https://mlabs.umich.edu/tests/bilirubin-total>
- Michigan Medicine Laboratories (MLabs), test directory: Cold Agglutinins. <https://mlabs.umich.edu/tests/cold-agglutinins>
- Michigan Medicine Laboratories (MLabs), test directory: Lactic Acid, Plasma. <https://mlabs.umich.edu/tests/lactic-acid-plasma>
- Nationwide Children's Hospital Laboratory Services, Blood Collection Guidelines. <https://www.nationwidechildrens.org/-/media/nch/specialties/laboratory-services/live-sitecore-lab-services-documents/blood-collection-guidelines.pdf>
- Quest Diagnostics, Specimen Collection Tubes. <https://questdiagnostics.com/content/dam/corporate/restricted/documents/test-center/specimen_collection_tubes/specimen_collection_tubes.pdf>
- Royal United Hospitals Bath NHS, Pathology phlebotomy: blood cultures (butterfly order of collection). <https://www.ruh.nhs.uk/pathology/phlebotomy/cultures.asp?menu_id=6>
- SUNY Downstate Laboratory Services, VEN-2, Venipuncture procedure. <https://www.downstate.edu/patient-care/lab-services/_documents/VEN-2.pdf>
- SUNY Downstate University Hospital, Policy VEN-1, Venipuncture. <https://www.downstate.edu/patient-care/lab-services/_documents/ven-01.pdf>
- Tallahassee Memorial HealthCare, Laboratory Services Manual. <https://www.tmh.org/sites/default/files/hg_features/mercury_standard_layout/99d794fb07014cca540606a7493adb4b.pdf>
- Texas Department of State Health Services Laboratory, order-of-draw and tube-mixing sheet (2010). <https://www.dshs.texas.gov/sites/default/files/lab/STL/t5orderOfDraw.pdf>
- U.S. DOJ ADA.gov, ADA Business Brief: Communicating with People Who Are Deaf or Hard of Hearing in Hospital Settings (written notes, lip reading). <https://www.ada.gov/resources/business-brief-hospital/>
- U.S. DOJ ADA.gov, ADA Requirements: Effective Communication (large print, qualified reader, written materials). <https://www.ada.gov/resources/effective-communication/>
- UF Health Pathology Laboratories test directory, Lithium (serum): red-top or gel-barrier tube. <https://pathlabs.ufl.edu/tests/test-directory-l/lithium-eskalithr-serum/>
- UF Health Pathology Laboratories, Routine Capillary Puncture Blood Collection Guidelines (PDF). <https://pathlabs.ufl.edu/wordpress/files/2019/10/uf-health-pathology-laboratories-capillary-puncture-procedure.pdf>
- UF Health Pathology Laboratories, Routine Venipuncture Guidelines. <https://pathlabs.ufl.edu/wordpress/files/2019/10/uf-health-pathology-laboratories-venipuncture-procedure.pdf>
- University of Iowa Health Care, Pathology Laboratory Services Handbook: Tobramycin. <https://www.healthcare.uiowa.edu/path_handbook/rhandbook/test1843.html>
- University of Mississippi Medical Center Lab Services, Ammonia. <https://umc.edu/som/Departments%20and%20Offices/SOM%20Departments/Pathology/UMMC%20Lab%20Services/Lab%20Test%20List/Laboratory/Tests/Ammonia.html>
- University of Mississippi Medical Center Lab Services, Cryoglobulin. <https://umc.edu/som/Departments%20and%20Offices/SOM%20Departments/Pathology/UMMC%20Lab%20Services/Lab%20Test%20List/Laboratory/Tests/Cryoglobulin.html>
- University of Mississippi Medical Center Lab Services, Lactate (Lactic Acid). <https://umc.edu/som/Departments%20and%20Offices/SOM%20Departments/Pathology/UMMC%20LAb%20Services/Lab%20Test%20List/Laboratory/Tests/Lactate--Lactic-Acid-.html>
- University of Saskatchewan SOP TE0005 Centrifuge Safe Handling (balance with containers in pairs directly opposite; inspect tubes). <https://engineering.usask.ca/documents/depts/mech/safety/biomechanics-and-bioengineering%20documents/te0005---centrifuge-safe-handling.pdf>
- University of Tennessee EHS LS-BIO-004 Centrifuge Safety (balance tubes, pay attention to volumes; stop on vibration). <https://ehs.utk.edu/wp-content/uploads/2025/01/LS-BIO-004_Centrifuge-Safety.pdf>
- University of Toledo Medical Center, Policy 3364-107-109, Phlebotomy Guidelines. <https://www.utoledo.edu/policies/utmc/laboratory/pdfs/3364-107-109.pdf>
- University of Utah, WebPath Phlebotomy Tutorial. <https://webpath.med.utah.edu/TUTORIAL/PHLEB/PHLEB.html>
- UTMB Laboratory Services, test directory: Bilirubin (Delta). <https://www.utmb.edu/lsg2/Home/Details?id=1556>
- UW Medicine Laboratory Test Guide, Cryoglobulins. <https://testguide.labmed.uw.edu/view/CRYOG?tabs=no>
- VCU Health Pathology, Order of Draw Guide (rev. 2025). <https://pathology.vcu.edu/media/pathology/catalog/PathologyOrderofDrawGuiderev2.2025.pdf>

<!-- SOURCES:END -->

:::

# About the Author {.runon}

Leah Brennan's study guides are written for adults working toward a credential in health care. For this book she set out to cover what a new phlebotomist needs for the Certified Phlebotomy Technician (CPT) exam, from the first identity check to the specimen's arrival in the laboratory, and to explain each practice question so the reasoning behind every option is clear. The National Healthcareer Association® (NHA) has neither reviewed nor endorsed this book, and the author has no connection with NHA or with Assessment Technologies Institute, L.L.C.

# Figure Credits

::: {.compact}

<!-- FIGURE-CREDITS:BEGIN -->

Image(s) provided by Servier Medical Art (https://smart.servier.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

Each Servier Medical Art drawing used here was lifted from its slide deck as a separate object, resized and given titles and labels written by the author, which is why it is credited as modified. Every other figure is an original illustration made for this book.

| Figure | Credit |
|---|---|
| F1. A capillary network between an arteriole and a venule, and a valve inside a vein | Servier Medical Art, CC BY 4.0, modified |
| F2. Veins of the antecubital fossa in the H and M patterns, ranked by first choice | Original illustration by the author |
| F3. Superficial veins on the back of the hand | Original illustration by the author |
| F4. A centrifuged tube with anticoagulant beside a clotted gel tube | Original illustration by the author |
| F5. The four stages of hemostasis | Original illustration by the author |
| F6. The six links of the chain of infection | Original illustration by the author |
| F7. Donning and doffing order for gown, mask or respirator, eye protection and gloves | Original illustration by the author |
| F8. Common needle gauges drawn to scale | Original illustration by the author |
| F9. Common collection tubes by cap and additive | Original illustration by the author |
| F10. The order of draw for multiple tubes | Original illustration by the author |
| F11. Bevel up and the 15- to 30-degree insertion angle | Original illustration by the author |
| F12. Finger-stick site | Original illustration by the author |
| F13. Infant heel-stick safe zones on the medial and lateral plantar heel | Original illustration by the author |
| F14. Blood-culture bottle order with a winged set or tube holder, and with a needle and syringe | Original illustration by the author |

<!-- FIGURE-CREDITS:END -->

:::
