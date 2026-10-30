<!-- drafting-notes
Chapter 11, domain d3e, 48 items, outline codes 3E1-3E15 (PLAN.md section 3).
Drafted 2026-10-28 by the chapter writer. Figures F6 (antecubital veins) and F7
(order of draw) are drawn by the figure agent; the placement lines below use the
PLAN.md file names and a 6.5 in placed width until figures/design-widths.json
and figures/SOURCES.md carry their rows.
Written fresh: no text, scenario or rationale from the NHA CPT book.
Sources: tier 1 = MedlinePlus, NCI dictionary, eCFR (42 CFR 493, 49 CFR 173 and 40,
29 CFR 1910.1030), OSHA, CDC; NCBI StatPearls and PMC for procedure detail;
WHO 2010 phlebotomy guideline (intergovernmental, see sme ledger note);
TJC tier 2 attributed in print; university lab pages tier 3 in FACT-CHECK only.
-->

# Chapter 11: Phlebotomy

Drawing blood is one of the most visible clinical skills a medical assistant performs, and the CCMA exam gives it its own subdomain. The questions rarely stop at "where does the needle go." They ask what you check before you touch the patient, which tube comes first, what you do when the patient turns pale, and what happens to the specimen after it leaves your hands. This chapter follows a draw from the order on the screen to the result in the provider's inbox.

Two habits run through every section. First, the specimen is only as good as the steps before analysis: a perfect machine cannot rescue a tube from the wrong patient, the wrong additive or a tourniquet left on too long. Second, you work inside your role. You prepare, collect, label, process, ship and report as your facility's policy, your state's rules and the provider's order allow; interpreting a result for the patient belongs to the provider.

## Blood and its components (3E10) {#ch11-blood-components}

Blood has a liquid part and a cellular part. The cells are red blood cells, which carry oxygen; white blood cells, which fight infection; and platelets, which help start a clot. [VERIFY: medlineplus_venipuncture (Why the Test is Performed)] The liquid is where the difference between two words the exam loves to test comes in:

- **Plasma** is the straw-colored liquid of blood that has not clotted. It still holds the clotting proteins, so you only get plasma from a tube whose additive stops clotting (an anticoagulant) and then spinning it in a centrifuge. [VERIFY: nci_dictionary_plasma (definition)]
- **Serum** is the liquid left behind after blood has been allowed to clot. The clotting proteins have been used up in the clot, so serum lacks them. [VERIFY: nci_dictionary_serum (definition)] Serum comes from a tube with no anticoagulant, such as a red or gold top.
- **Whole blood** is blood kept liquid by an anticoagulant and tested without separating it. A complete blood count is run on whole blood from a lavender (EDTA) tube, because the lab needs the cells intact and evenly mixed. [VERIFY: who_drawing_blood_2010 (Table 2.3, EDTA row)]

After centrifuging, a tube settles into layers: liquid on top (serum or plasma), in an anticoagulated tube a thin pale band of leukocytes and platelets (the buffy coat), and packed red cells at the bottom. A gel separator tube puts a gel barrier between the liquid and the cells. [VERIFY: who_drawing_blood_2010 (Table 2.3, serum separator row)]

**Hemolysis** is the rupture of red blood cells. [VERIFY: nci_dictionary_hemolysis (definition)] When red cells burst in the tube, their contents spill into the serum or plasma and turn it pink to red. Because red cells hold far more potassium than the surrounding liquid, a hemolyzed specimen can report a falsely high potassium. [VERIFY: pmc8047790_order_of_draw_potassium (Introduction)] Most hemolysis is caused during collection and handling, which is why so many of the rules in this chapter exist.

**Bloodborne pathogens** ride along in every specimen. OSHA's Bloodborne Pathogens standard treats all human blood as potentially infectious, which is the idea behind universal precautions. [VERIFY: osha_29cfr1910_1030 (definitions, Universal Precautions)] For phlebotomy that means gloves for every draw, a sharps container within reach, no recapping or bending of used needles, and leakproof, labeled containers for specimens. [VERIFY: osha_29cfr1910_1030 (d)(2)(vii)] Chapter 9 covers the full exposure control plan.

## Verifying the order and requisition (3E2) {#ch11-order-requisition}

No draw starts without an order from an authorized provider. Under the CLIA regulations, every test needs a request from an authorized person, on paper or in electronic form. [VERIFY: ecfr_42cfr493_1241 (a)] A lab may accept a spoken request only if it follows up by securing a written or electronic sign-off within 30 days. [VERIFY: ecfr_42cfr493_1241 (b)] In a medical office, the practical rule is simple: if the provider asks for a test out loud, get it entered or signed in the EHR before you collect.

The requisition (paper or electronic) travels with the specimen and tells the lab what to do. CLIA requires the lab's requisition to ask for: [VERIFY: ecfr_42cfr493_1241 (c)(1)-(c)(8)]

- the ordering provider (name and address or another identifier), with a contact for urgent results
- the patient's name or a unique patient identifier
- the patient's sex, plus either age or birth date
- the test or tests to be performed
- the specimen source, when it matters
- the collection date and, when relevant, the time
- any other information the test needs to be run and reported correctly

Offices also add the diagnosis code or codes that explain why the test was ordered, because payers link each test to an ICD-10-CM diagnosis. [VERIFY: cms_icd10 (overview)] Notes such as "fasting" or "trough level" also belong on the requisition, since they change how the lab reads the result.

Before you gather supplies, compare three things: the order in the EHR, the requisition, and the patient in front of you. Check the test names, any special instructions (fasting, timing, a chilled or light-protected specimen) and whether the order is still current. If anything is missing or conflicts, stop and clarify with the ordering provider. Never guess at a test name, fill in another provider's name, or "draw an extra tube just in case" as a substitute for a valid order.

## Preparing the patient (3E1) {#ch11-patient-prep}

**Identify and explain.** Introduce yourself, confirm the patient's identity with at least two identifiers (for example, the patient's full name plus birth date) and match them to the requisition. [VERIFY: statpearls_phlebotomy (Preparation)] Explain what you are about to do and how long it will take. A patient may decline a draw at any point before the needle goes in; if that happens, do not proceed, tell the provider and document the refusal. [VERIFY: who_drawing_blood_2010 (Step 2, consent and right to refuse)]

**Check the preparation the test requires.** Ask when the patient last ate or drank and whether they took their usual medicines.

- **Fasting** usually means no food and no drink other than water for the stated period, most often 8 to 12 hours; gum, smoking and exercise are also off limits until the draw. [VERIFY: medlineplus_fasting_blood_test (How long do I have to fast)] Glucose tests and lipid panels are the common fasting tests. If the patient has not fasted as instructed, do not quietly proceed: tell the provider, who decides whether to draw anyway (and note "nonfasting" on the requisition) or reschedule.
- **Basal state** describes a patient who has slept, fasted overnight and not yet been active, so the body is at rest when the morning draw happens. Lab reference ranges are usually built from basal specimens, which is why many routine draws are scheduled for the morning. Strenuous exercise in the day before a draw and alcohol can change results. [VERIFY: statpearls_phlebotomy (Preparation, fasting and activity)]
- **Medications** matter in two ways. Some drugs must be timed to the draw (see therapeutic drug monitoring under special collections). Others affect the draw itself: a patient taking an anticoagulant, such as warfarin or heparin, will bleed longer at the site. Never tell a patient to stop or change a medicine for a test; that instruction comes from the provider. [VERIFY: medlineplus_venipuncture (How to Prepare for the Test)]
- **Position** affects some results, because standing versus lying down shifts fluid in and out of the blood vessels. Draw a seated outpatient after they have settled in the chair, and record it if a draw has to be done in an unusual position. [VERIFY: statpearls_phlebotomy (Preparation, position maintenance)]

**Assess comfort and anxiety.** Ask whether the patient has had trouble with blood draws, fainted before, or has a latex or adhesive allergy. A calm explanation and simple distraction help. A patient who has fainted during a past draw should lie down for the procedure. [VERIFY: medlineplus_fainting (Prevention, lying down for blood tests)] Use a phlebotomy chair with an armrest that locks in front of the patient, never a stool or the edge of an exam table.

## Special needs, witnesses and chain of custody (3E1) {#ch11-special-needs}

Some draws need extra planning.

- **Children.** Young children cannot be expected to hold still. Per facility policy, a parent or a second trained staff member gently steadies the child, often with the child seated on the parent's lap. [VERIFY: who_drawing_blood_2010 (5.1.2, child on parent's lap)] The goal is a brief, safe hold, not force; never use the tourniquet or tape as a restraint, and stop and get help if the hold is not safe.
- **Patients with cognitive impairment or developmental disability** may need a caregiver present, a quieter room and more time. Follow the facility's policy on physical holds, which are a last resort and usually need a provider's involvement.
- **Language and hearing needs.** Use a qualified interpreter rather than a family member for consent and instructions (Chapter 15 covers language access).
- **Witnesses.** Some facilities require a witness when a patient refuses a procedure or when a draw is done for legal purposes.

**Chain of custody** is the documented, unbroken record of who handled a specimen from collection through final disposal. The federal workplace drug-testing rules use this definition and require a custody and control form for each specimen. [VERIFY: ecfr_49cfr40_3_definitions (Chain of custody)] When a blood specimen may be used as legal or employment evidence (a blood alcohol or drug test, for example), the collector:

1. verifies the donor's identity, often with photo identification
2. collects the specimen while the donor watches
3. seals the tube with a tamper-evident seal that the donor initials
4. completes the custody form, and every person who later handles the specimen signs and dates it

A gap in the record can make the result useless in court or in an employment decision. For a blood alcohol specimen, lab instructions typically call for a non-alcohol antiseptic so the skin prep cannot add alcohol to the sample. <!-- FACT-CHECK: blood alcohol specimen needs a non-alcohol antiseptic | ummc_ethanol_blood.txt l.102 'Do not use alcohol or other volatile disinfectants at the site' -->

### Practice set: orders, preparation and special needs (Q1-Q10)

**Q1.** A chemistry test on the day's order list must be run on serum. Which description of serum should guide the medical assistant's tube choice?

A. The liquid of unclotted blood that still carries the clotting proteins
B. The layer of red cells, white cells and platelets at the tube's bottom
C. Whole blood that an additive has kept from forming a clot
D. The liquid that separates out after the blood in the tube has clotted

### Answer key
**Q1: D** — Correct: serum is the fluid left after blood clots, so the clotting proteins are gone and the tube must have no anticoagulant. [VERIFY: nci_dictionary_serum (definition)] Why not the others: A describes plasma, which needs an anticoagulant tube; B describes the cellular portion, not a liquid specimen; C describes an anticoagulated whole-blood specimen such as a CBC tube.

<!-- TAG: d3e | OUTLINE: 3E10 | TEACH: ch11-blood-components -->

**Q2.** A medical assistant spins a green-top lithium heparin tube in the centrifuge. What is the liquid layer above the cells?

A. Plasma, because the heparin kept the specimen from clotting
B. Serum, because the centrifuge has removed every cell from the tube
C. Whole blood, because the additive mixes cells and liquid evenly
D. Hemolysate, because the spinning breaks open the red cells

### Answer key
**Q2: A** — Correct: heparin is an anticoagulant, and the liquid from unclotted blood is plasma, which still holds the clotting proteins. [VERIFY: nci_dictionary_plasma (definition)] Why not the others: B serum comes only from blood that has clotted, and spinning does not change that; C whole blood is the unspun mixture, not the layer above the cells; D centrifuging correctly does not rupture red cells, and hemolysis is an error, not a normal layer.

<!-- TAG: d3e | OUTLINE: 3E10 | TEACH: ch11-blood-components -->

**Q3.** While preparing a draw, a medical assistant notices the lab requisition lists the tests and the patient's identifiers but has no ordering provider. What should the medical assistant do?

A. Write in the name of the provider who is working in the office today
B. Collect the specimen and leave the field blank for the laboratory to sort out later
C. Draw an extra tube so the lab can add the provider's tests later
D. Confirm the ordering provider in the EHR order and complete the form first

### Answer key
**Q3: D** — Correct: a requisition must identify the authorized person who ordered the test, so the gap is fixed from the actual EHR order first. [VERIFY: ecfr_42cfr493_1241 (c)(1)] Why not the others: A substitutes a provider who never placed the order, which can send critical results to the wrong person; B passes an incomplete request to the lab and delays or blocks testing; C collects blood without an order and does not fix the missing field.

<!-- TAG: d3e | OUTLINE: 3E2 | TEACH: ch11-order-requisition -->

**Q4.** Which requisition entry tells the laboratory and the payer why the provider ordered the test?

A. The specimen source
B. The diagnosis code
C. The collection time
D. The patient's date of birth

### Answer key
**Q4: B** — Correct: the ICD-10-CM diagnosis code links each test to the condition or reason that justifies it. [VERIFY: cms_icd10 (overview)] Why not the others: A names where the specimen came from, not the reason for testing; C records when the specimen was drawn, which matters for timed tests but does not justify the order; D is a patient identifier, not a reason for the test.

<!-- TAG: d3e | OUTLINE: 3E2 | TEACH: ch11-order-requisition -->

**Q5.** As a patient is being prepared for a draw, the provider passes in the hallway and says, "Add a magnesium level." What is the medical assistant's best next step?

A. Refuse the request, because labs can never act on a spoken order
B. Draw an extra tube now and hold it until a written order appears
C. Write the added test onto the requisition under the medical assistant's own name
D. Ask the provider to enter or sign the added test in the EHR before collecting

### Answer key
**Q5: D** — Correct: CLIA expects a written or electronic request, and a spoken request needs a follow-up written or electronic sign-off (within 30 days), so getting it entered first is the clean path. [VERIFY: ecfr_42cfr493_1241 (a), (b)] Why not the others: A misstates the rule, since an oral request can be accepted with follow-up authorization; B collects a specimen with no order behind it; C makes the medical assistant the orderer, which is outside the role.

<!-- TAG: d3e | OUTLINE: 3E2 | TEACH: ch11-order-requisition -->

**Q6.** A patient scheduled for a fasting lipid panel mentions a cup of black coffee on the drive in. What should the medical assistant do?

A. Proceed with the draw, because black coffee contains no fat
B. Have the patient drink water and wait 30 minutes before drawing
C. Tell the provider, who decides to draw as nonfasting or reschedule
D. Draw the specimen as planned and leave the coffee out of the documentation

### Answer key
**Q6: C** — Correct: fasting allows only plain water for the stated time (usually 8 to 12 hours), so the provider decides how to proceed and the requisition reflects it. [VERIFY: medlineplus_fasting_blood_test (How long do I have to fast)] Why not the others: A forgets that anything but water breaks the fast; B water does not undo the coffee, and waiting half an hour does not restore a fasting state; D hides information that changes how the result is read.

<!-- TAG: d3e | OUTLINE: 3E1 | TEACH: ch11-patient-prep -->

**Q7.** Which patient is in a basal state for a blood draw?

A. A patient seen at 7:30 a.m. after an overnight fast and no exercise yet
B. A patient seen at noon, two hours after a light breakfast
C. A patient seen after jogging to the office to make the appointment
D. A patient seen late in the afternoon after a full day of work

### Answer key
**Q7: A** — Correct: a basal patient has fasted overnight, rested and not yet exercised, which is the state most reference ranges assume. [VERIFY: statpearls_phlebotomy (Preparation, fasting and activity)] Why not the others: B has eaten, so glucose and lipids are affected; C has just exercised, which shifts several results; D has neither fasted nor rested.

<!-- TAG: d3e | OUTLINE: 3E1 | TEACH: ch11-patient-prep -->

**Q8.** Before a routine draw, a patient says she passed out the last time she had blood taken. How should the medical assistant position her?

A. Seated on a rolling stool so she can be moved quickly
B. Standing, so she can be watched for swaying
C. Lying down on the exam table for the procedure
D. Seated on the edge of the table with her legs dangling

### Answer key
**Q8: C** — Correct: a patient who has fainted with past draws should lie down, so a fall cannot happen if she faints again. [VERIFY: medlineplus_fainting (Prevention, lying down for blood tests)] Why not the others: A a stool has no back or arms and rolls away during a faint; B standing gives the longest fall; D the edge of a table offers no support if she loses consciousness.

<!-- TAG: d3e | OUTLINE: 3E1 | TEACH: ch11-patient-prep -->

**Q9.** A 3-year-old patient needs a venipuncture, and a parent is in the room. How is the child kept still, following typical facility policy?

A. The tourniquet is wrapped around both small wrists to steady the arms
B. A parent or a second trained person gently steadies the child and arm
C. The draw proceeds alone, with the child told firmly to hold still
D. The child is left alone in the room until calm enough to sit without help

### Answer key
**Q9: B** — Correct: young children are steadied by a parent (often with the child on the parent's lap) or a second trained person, using a gentle, brief hold. [VERIFY: who_drawing_blood_2010 (5.1.2, child on parent's lap)] Why not the others: A misuses the tourniquet as a restraint and can injure the child; C expects a toddler to hold still and invites a needle injury; D leaves a young child unattended and does not solve the problem.

<!-- TAG: d3e | OUTLINE: 3E1 | TEACH: ch11-special-needs -->

**Q10.** An employer sends a worker for a blood alcohol test that may be used in a disciplinary hearing. Which step is essential to this collection?

A. Prep the skin with an isopropyl alcohol wipe and let it dry fully
B. Send the tube with the routine courier bag and no extra paperwork
C. Let the worker carry the sealed tube to the laboratory personally
D. Complete a custody form that each person handling the tube signs

### Answer key
**Q10: D** — Correct: chain of custody is the unbroken documented record of everyone who handles the specimen from collection to disposal, which a legal or employment test requires. [VERIFY: ecfr_49cfr40_3_definitions (Chain of custody)] Why not the others: A an alcohol prep can add alcohol to a blood alcohol specimen, so a non-alcohol antiseptic is used; B routine transport leaves no record of handling; C the donor must not control the specimen after collection.

<!-- TAG: d3e | OUTLINE: 3E1 | TEACH: ch11-special-needs -->
<!-- FACT-CHECK: blood alcohol prep uses non-alcohol antiseptic (Q10 A clause) | ummc_ethanol_blood.txt l.102 -->

## Choosing the site (3E4) {#ch11-site-selection}

Most routine venipunctures use the antecubital area at the bend of the elbow; veins on the dorsal hand are the usual fallback. [VERIFY: medlineplus_venipuncture (How the Test is Performed)] Three superficial veins cross the antecubital area (Figure F6):

- **Median cubital vein.** It angles across the middle of the fossa as a bridge between the cephalic and basilic veins and is usually the first choice because it is large, sits close to the surface, is well anchored and is less painful to enter. [VERIFY: statpearls_phlebotomy (Anatomy and Physiology)]
- **Cephalic vein.** It runs along the thumb side (lateral) of the forearm and arm. It is the usual second choice, though it can roll and is sometimes harder to feel in a person with more tissue. [VERIFY: statpearls_cubital_fossa (Blood supply and lymphatics)]
- **Basilic vein.** It runs along the little-finger side (medial). It is the last choice in the antecubital area, because the brachial artery and a nerve lie just beneath it; entering it hurts more and risks hitting the artery or nerve. [VERIFY: statpearls_phlebotomy (Anatomy and Physiology)]

![Figure F6. Superficial veins of the right antecubital area in anatomical position: the median cubital vein crossing between the cephalic (thumb side) and basilic (little-finger side) veins.](../figures/src/f06-antecubital-veins.svg "Figure F6"){width=6.5in}

*Figure: original illustration by the author.*

Feel before you choose. A good vein feels springy and bounces back when pressed; an artery pulses; a tendon feels hard and cordlike; a sclerosed (scarred) vein feels hard and rolls without rebounding. Vein patterns vary from person to person, so trust your fingers over a diagram. [VERIFY: statpearls_cubital_fossa (Anatomical variations)]

**Sites to avoid.** Skip any site with: [VERIFY: statpearls_phlebotomy (Contraindications)]

- scar tissue from earlier punctures, burns or surgery
- a hematoma, which can give inaccurate results and hides the vein
- signs of infection such as cellulitis
- a vascular graft or a dialysis fistula; the fistula arm gets no tourniquet and no draw
- the arm on the same side as a past mastectomy, especially when lymph nodes were removed, unless the provider approves
- an arm with an IV catheter, central line or port; never draw from the IV site itself, because infusing fluid dilutes and changes the specimen [VERIFY: who_drawing_blood_2010 (Step 3, hospitalized patients)]

If the only usable arm has an IV running, the facility's policy (often a provider or nurse stopping the infusion for a set time, then drawing below the IV) applies; a medical assistant does not turn off an IV on their own.

**Age and condition.** Infants and toddlers usually need a capillary puncture (heel or finger) rather than a venipuncture, and very small or fragile veins in older adults often call for a winged set and smaller tubes. Edema (swelling) makes veins hard to find and dilutes the specimen with tissue fluid, so choose another site. Older adults may have thin skin that bruises easily and veins that roll; anchor firmly and use gentle pressure afterward.

## Collection systems and needles (3E3) {#ch11-supplies}

You will choose among three ways to draw venous blood.

1. **Evacuated tube system.** A double-ended needle threads into a plastic tube holder; each tube's vacuum pulls a set amount of blood, and several tubes can be filled from one puncture. This closed system is the standard for most adult draws. [VERIFY: who_drawing_blood_2010 (3.1 Vacuum extraction systems)]
2. **Syringe.** Useful for small or fragile veins, because you control the pull. The blood is then moved into tubes with a needleless transfer device, never by pushing the plunger hard or poking the tube by hand, which risks hemolysis and needlesticks. [VERIFY: osha_interp_2002_06_12_tube_holders (syringe transfer)]
3. **Winged infusion set (butterfly).** A short, fine needle with plastic wings and flexible tubing, attached to a tube holder or syringe. It suits hand veins, small veins, children and older adults.

**Needle gauge.** The gauge number goes up as the needle gets thinner. A 21 or 22 gauge needle is typical for an adult with average veins; a 23 gauge needle, usually on a winged set, is used for small veins and children. [VERIFY: who_drawing_blood_2010 (Table 3.1)] Needles that are too fine for the job (23 gauge and smaller) raise the risk of hemolysis, so do not reach for the smallest needle by habit. [VERIFY: who_drawing_blood_2010 (Introduction, factors that increase hemolysis)]

**Other supplies.** Gloves, a tourniquet (single-use is preferred), antiseptic pads, gauze, tape or a bandage, the correct tubes (check expiration dates, since expired tubes can lose vacuum), labels, a tube rack and a sharps container within arm's reach. [VERIFY: statpearls_phlebotomy (Equipment, Preparation)]

**Sharps safety.** After the draw, activate the needle's safety device and drop the tube holder into the sharps container with the needle still attached. OSHA's interpretation is that removing a used needle to reuse the holder exposes workers to both ends of a contaminated needle, so holders go out with their needles. [VERIFY: osha_interp_2002_06_12_tube_holders (interpretation)] Never recap, bend or break a used needle. [VERIFY: osha_29cfr1910_1030 (d)(2)(vii)]

## Tubes, additives, inversions and fill (3E3) {#ch11-tubes-additives}

Each tube's stopper color signals its additive, and the additive decides which tests it can serve. Stopper colors can vary by maker, so the label on the tube is the final word. [VERIFY: who_drawing_blood_2010 (Table 2.3, footnote b)]

| Tube (named by stopper) | Additive | What it does | Typical tests |
|---|---|---|---|
| Blood culture bottles | Nutrient broth | Keeps microorganisms alive and growing | Blood cultures (microbiology) |
| Light blue | Sodium citrate | Binds calcium so blood cannot clot | Coagulation tests such as PT/INR |
| Red | None (glass) or clot activator (plastic) | Lets or helps blood clot for serum | Chemistry, serology, blood bank by lab policy |
| Gold or red-and-gray ("tiger top") | Clot activator plus gel separator | Clots; gel separates serum on spinning | Chemistry panels |
| Green (dark green or light green) | Sodium or lithium heparin; light green adds gel | Blocks clotting by inactivating thrombin | Chemistry on plasma, often stat |
| Lavender (also pink) | EDTA | Binds calcium; keeps cells intact | CBC (hematology); pink for blood bank |
| Gray | Sodium fluoride and potassium oxalate | Fluoride stops cells from using up glucose; oxalate prevents clotting | Glucose |

[VERIFY: who_drawing_blood_2010 (Table 2.3)]

It helps to group tubes by lab section: microbiology uses blood culture bottles; hematology uses lavender EDTA; coagulation uses light blue citrate; chemistry uses serum tubes (red or gold) or heparin plasma (green), with gray for glucose when cells would otherwise consume it.

**Fill.** Let each evacuated tube draw until it stops on its own. Additive tubes are designed for a set ratio of blood to additive, and the light blue citrate tube is the strictest: it must be filled to its fill line, because a short draw upsets the citrate-to-blood balance and falsely prolongs clotting times. The lab rejects an underfilled light blue tube. [VERIFY: who_drawing_blood_2010 (Table 2.3, light blue "requires full draw")] An underfilled tube of any kind can also raise the hemolysis risk. [VERIFY: who_drawing_blood_2010 (Introduction, underfilling a tube)]

**Inversions.** As soon as each additive tube comes off the needle, gently turn it upside down and back, the number of times on the tube maker's chart, so the additive mixes evenly. Do not shake: rough mixing breaks red cells. [VERIFY: who_drawing_blood_2010 (Step 7, invert before dispatch; Introduction, mixing too vigorously)] An anticoagulant tube that is not mixed develops small clots and is rejected; a serum tube with clot activator is inverted so the activator reaches the blood. <!-- FACT-CHECK: inversion counts come from the manufacturer chart; example 8-10 gentle inversions | vcu_order_of_draw_rev2_2025.txt l.117 -->

## Order of draw (3E6) {#ch11-order-of-draw}

When several tubes come from one puncture, the order matters. A needle that passes through one tube's stopper can carry a trace of that additive into the next tube. The published order, based on CLSI guidance and used by most U.S. laboratories, places the tubes so that carryover does the least harm (Figure F7). [VERIFY: who_drawing_blood_2010 (Step 8 and Table 2.3)]

1. Blood culture bottles (sterile specimens) first, so nothing from another tube can contaminate them
2. Light blue (sodium citrate) for coagulation
3. Serum tubes: red, then gold or tiger top (gel)
4. Green (heparin), including light green with gel
5. Lavender or pink (EDTA)
6. Gray (sodium fluoride and potassium oxalate) last

![Figure F7. Order of draw for evacuated tubes as commonly published from CLSI guidance, each tube named by its stopper and additive: blood culture bottles, light blue citrate, red and gold serum, green heparin, lavender EDTA, gray fluoride/oxalate. Follow your laboratory's chart.](../figures/src/f07-order-of-draw.svg "Figure F7"){width=6.5in}

*Figure: original illustration by the author.*

Why this sequence? EDTA from a lavender tube carries potassium and binds calcium, so traces of it in a later serum tube can push potassium falsely high and calcium falsely low; that is the classic reason serum and heparin tubes come before lavender. [VERIFY: pmc8047790_order_of_draw_potassium (Introduction)] Studies with modern closed systems disagree on how often carryover really happens, but the sequence remains the standard and the exam tests it. [VERIFY: pmc8047790_order_of_draw_potassium (Abstract, conclusions)] Clot activator in a serum tube would interfere with coagulation tests, so light blue comes before serum tubes; fluoride and oxalate damage red cells and disturb other tests, so gray comes last.

The same order applies when you fill tubes from a syringe. If a light blue tube is the first tube drawn through a winged set, many lab procedures call for a discard tube first, because the air in the tubing would otherwise take the place of blood and short the citrate tube. [VERIFY: who_drawing_blood_2010 (Table 2.3, footnote d)] <!-- FACT-CHECK: discard tube primes the winged-set tubing before a citrate tube | vcu_order_of_draw_rev2_2025.txt l.22-25 -->

**Microcollection (capillary) order.** Capillary blood starts clotting the moment it reaches the skin, so the order flips: the EDTA (hematology) microtube is filled first, other additive microtubes next, and serum microtubes last. [VERIFY: who_drawing_blood_2010 (7.1.3 Order of draw)] A delayed EDTA microtube collects platelet clumps that ruin the count.

When your laboratory's chart differs from a textbook (for example, in where a less common tube goes), follow your laboratory.

### Practice set: sites, supplies, tubes and order (Q11-Q22)

**Q11.** In a patient's right antecubital area, a medical assistant can feel three veins that all seem adequate. Which should be the first choice?

A. The vein on the little-finger side, near the artery's pulse
B. The vein crossing the middle of the fossa between the other two
C. The vein on the thumb side that rolls slightly when pressed
D. A small but visible vein on the back of the same hand, below the fossa

### Answer key
**Q11: B** — Correct: the median cubital vein runs across the center of the fossa and is the usual first pick, being large, well anchored and comfortable. [VERIFY: statpearls_phlebotomy (Anatomy and Physiology)] Why not the others: A points to the basilic vein, the last antecubital choice because an artery and a nerve lie close beneath it; C is the cephalic vein, a reasonable second choice but not first; D hand veins are used when the antecubital veins are not usable.

<!-- TAG: d3e | OUTLINE: 3E4 | TEACH: ch11-site-selection -->

**Q12.** A patient had a left mastectomy with lymph node removal two years ago. Her left antecubital veins look better than her right ones. Where should the medical assistant draw?

A. The left antecubital area, because those veins are easier to see
B. The left hand, because it is below the area of the surgery
C. The right arm, unless the provider directs otherwise
D. Either arm, as long as the tourniquet stays on less than a minute

### Answer key
**Q12: C** — Correct: a draw on the mastectomy side is avoided, so the draw uses the right arm unless the provider orders otherwise. [VERIFY: statpearls_phlebotomy (Contraindications)] Why not the others: A places a tourniquet and puncture on the affected side; B is still the affected arm; D the restriction applies to the arm, not to tourniquet time.

<!-- TAG: d3e | OUTLINE: 3E4 | TEACH: ch11-site-selection -->

**Q13.** A patient on hemodialysis has an arteriovenous fistula in the left forearm. How should the medical assistant plan the draw?

A. Draw from the fistula, because blood flows briskly there
B. Use the left hand, keeping the tourniquet well below the fistula site
C. Apply the tourniquet to the left arm but draw above the fistula
D. Use the right arm and place no tourniquet or needle on the left

### Answer key
**Q13: D** — Correct: a vascular graft or fistula is a site to avoid, so the opposite arm is used and the fistula arm gets no tourniquet and no puncture. [VERIFY: statpearls_phlebotomy (Contraindications)] Why not the others: A puncturing the fistula can damage the patient's dialysis access; B still uses the fistula arm; C a tourniquet compresses the fistula even if the needle goes elsewhere.

<!-- TAG: d3e | OUTLINE: 3E4 | TEACH: ch11-site-selection -->

**Q14.** Why is the basilic vein the last choice among the antecubital veins?

A. It lies just above an artery and a nerve, raising injury risk
B. It is the deepest of the three and cannot be palpated
C. It drains only the hand, so its blood gives skewed results
D. It is too large for any standard venipuncture needle

### Answer key
**Q14: A** — Correct: the brachial artery and a nerve sit close to the basilic vein, so entering it hurts more and risks hitting the artery or the nerve. [VERIFY: statpearls_phlebotomy (Anatomy and Physiology)] Why not the others: B the basilic vein is a superficial vein that can usually be felt; C its blood is ordinary venous blood fit for testing; D vein size is not the problem, and large veins suit standard needles.

<!-- TAG: d3e | OUTLINE: 3E4 | TEACH: ch11-site-selection -->

**Q15.** Which needle gauge is typical for an adult with average antecubital veins having routine evacuated tubes drawn?

A. 16 gauge
B. 21 gauge
C. 25 gauge
D. 27 gauge

### Answer key
**Q15: B** — Correct: a 21 or 22 gauge needle is the usual choice for an adult whose veins are of average size. [VERIFY: who_drawing_blood_2010 (Table 3.1)] Why not the others: A suits blood donation, being far too large a bore for routine testing; C is finer than needed and raises hemolysis risk; D is an injection size far too fine for drawing tubes.

<!-- TAG: d3e | OUTLINE: 3E3 | TEACH: ch11-supplies -->

**Q16.** An 88-year-old patient has thin skin and small, fragile hand veins. Which equipment choice best suits this draw?

A. A large-bore needle so the blood flows quickly
B. A standard holder with the largest-volume tubes
C. A 25 gauge needle on a syringe pulled back firmly
D. A 23 gauge winged set with small-volume tubes

### Answer key
**Q16: D** — Correct: a 23 gauge winged set fits small veins, and smaller tubes pull with less vacuum so the vein is less likely to flatten. [VERIFY: who_drawing_blood_2010 (Table 3.1)] Why not the others: A a large bore can tear a small vein and cause a hematoma; B large tubes pull hard enough to collapse a fragile vein; C a very fine needle with strong suction is a classic cause of hemolysis.

<!-- TAG: d3e | OUTLINE: 3E3 | TEACH: ch11-supplies -->

**Q17.** After filling the last tube, a medical assistant withdraws the needle from the patient's arm. What happens to the needle and tube holder?

A. Activate the safety device and discard both in the sharps container
B. Unscrew the needle using the container's notch and keep the holder for reuse
C. Recap the needle with both hands and discard it in the biohazard bag
D. Rinse the holder in disinfectant and return it to the tray

### Answer key
**Q17: A** — Correct: OSHA's interpretation is that tube holders are discarded with the needle attached, after the safety feature is activated, rather than reused. [VERIFY: osha_interp_2002_06_12_tube_holders (interpretation)] Why not the others: B unscrewing a used double-ended needle puts the worker's hands near both of its sharp, bloody tips; C two-handed recapping is prohibited and sharps never go in a bag; D a used holder is contaminated and is not reprocessed for the next patient.

<!-- TAG: d3e | OUTLINE: 3E3 | TEACH: ch11-supplies -->

**Q18.** A light blue tube for a PT/INR stops filling about halfway to its fill line. What should the medical assistant do?

A. Send it as is, because the lab can correct for the volume
B. Collect a new light blue tube, since an underfilled one is rejected
C. Top it off with blood from the lavender tube that is drawn next in sequence
D. Shake it hard so the citrate mixes with the smaller volume

### Answer key
**Q18: B** — Correct: a citrate tube needs a full draw to keep its fixed blood-to-additive ratio, so a short tube gives falsely long clotting times and is redrawn. [VERIFY: who_drawing_blood_2010 (Table 2.3, light blue "requires full draw")] Why not the others: A the excess citrate cannot be corrected after the fact; C adds EDTA blood to a coagulation specimen and mixes two additives; D rough mixing causes hemolysis and does not fix the ratio.

<!-- TAG: d3e | OUTLINE: 3E3 | TEACH: ch11-tubes-additives -->

**Q19.** One patient's orders include a blood culture, a PT/INR, a chemistry panel in a gold tube and a CBC. Which is collected first?

A. The blood culture bottles
B. The light blue coagulation tube
C. The gold serum tube
D. The lavender CBC tube

### Answer key
**Q19: A** — Correct: sterile blood culture specimens come first in the order of draw so no additive or contamination from another tube reaches them. [VERIFY: who_drawing_blood_2010 (Table 2.3)] Why not the others: B light blue follows the cultures; C serum tubes come after light blue; D lavender comes near the end, after serum and heparin tubes.

<!-- TAG: d3e | OUTLINE: 3E6 | TEACH: ch11-order-of-draw -->

**Q20.** A new medical assistant fills a lavender tube before a gold serum tube for a chemistry panel. Which chemistry results are most likely to be falsely affected?

A. Potassium falsely high and calcium falsely low
B. Glucose falsely low and sodium falsely high
C. Clotting times falsely long and platelets falsely low
D. Cholesterol falsely high and protein falsely low

### Answer key
**Q20: A** — Correct: potassium EDTA carried into a serum tube adds potassium and binds calcium, so potassium reads high and calcium low. [VERIFY: pmc8047790_order_of_draw_potassium (Introduction)] Why not the others: B falsely low glucose comes from cells consuming it in an unpreserved tube, not from EDTA; C clotting times and platelet counts are not run on a serum chemistry tube; D lipids and protein are not the analytes EDTA carryover distorts.

<!-- TAG: d3e | OUTLINE: 3E6 | TEACH: ch11-order-of-draw -->

**Q21.** A requisition calls for a lavender, a light blue, a gray and a green tube. In what order should they be drawn?

A. Lavender, light blue, green, gray
B. Light blue, green, lavender, gray
C. Green, light blue, gray, lavender
D. Light blue, lavender, gray, green

### Answer key
**Q21: B** — Correct: the sequence runs citrate, then heparin, then EDTA, with fluoride/oxalate last. [VERIFY: who_drawing_blood_2010 (Table 2.3)] Why not the others: A starts with EDTA, where it can carry into every later tube; C puts heparin ahead of citrate and EDTA after gray; D puts green last, after EDTA and fluoride have passed through the needle.

<!-- TAG: d3e | OUTLINE: 3E6 | TEACH: ch11-order-of-draw -->

**Q22.** A fingerstick collection is ordered for a CBC in an EDTA microtube and a chemistry test in a serum microtube. Which is filled first, and why?

A. The serum microtube, so it has enough time to clot before it is spun
B. The EDTA microtube, before platelets clump in the clotting drop
C. Either one, because order of draw applies only to venipuncture
D. The serum microtube, because EDTA must never touch the skin

### Answer key
**Q22: B** — Correct: in capillary collection the hematology (EDTA) microtube goes first because capillary blood begins clotting at once and clumped platelets ruin the count. [VERIFY: who_drawing_blood_2010 (7.1.3 Order of draw)] Why not the others: A flips the capillary order and leaves the CBC to clot; C capillary collection has its own order; D the concern is clotting time, not EDTA contacting skin.

<!-- TAG: d3e | OUTLINE: 3E6 | TEACH: ch11-order-of-draw -->

## Preparing the site (3E5) {#ch11-site-prep}

Hand hygiene first, then gloves. Then work in this sequence.

1. **Tourniquet.** Tie it a few inches above the intended site, typically about 3 to 4 inches (roughly four finger widths). [VERIFY: statpearls_phlebotomy (Preparation, tourniquet placement); who_drawing_blood_2010 (Step 3, 4-5 finger widths)] It should slow the return of blood in the veins without stopping the arterial flow, so the patient's pulse at the wrist should still be felt. Loop it so one pull releases it.
2. **Find the vein.** Have the patient make a fist and hold it. Holding helps; pumping does not, because repeated clenching can raise the potassium result. [VERIFY: pmc8047790_order_of_draw_potassium (Introduction, fist clenching)] Feel for the vein using your index fingertip, trace the vein's direction and depth, then release the tourniquet if you will need more than a minute to get ready.
3. **Clean.** For routine draws, clean the site with 70% isopropyl alcohol, working outward from the center, and let it air-dry completely (about 30 seconds of contact and 30 seconds to dry). [VERIFY: who_drawing_blood_2010 (Step 5)] Wet alcohol stings, can hemolyze the specimen and has not finished killing skin organisms. Do not blow on, fan or blot the site.
4. **Hands off the clean site.** A second palpation after cleaning means a second cleaning.

Blood cultures need a stronger skin antisepsis, commonly chlorhexidine, applied by the facility's procedure, because skin bacteria in the bottle give a false-positive result. [VERIFY: medlineplus_blood_culture (How the Test is Performed)] A blood alcohol draw uses a non-alcohol antiseptic, as noted earlier.

**Tourniquet time.** Leave the tourniquet on for no more than about 1 minute. A tourniquet left longer pools blood in the arm, and the specimen becomes concentrated (hemoconcentration), so many results read falsely high. [VERIFY: statpearls_phlebotomy (Technique or Treatment)] If the search takes longer, release it, rest the arm for a couple of minutes, then tie it again just before you enter.

## Performing the venipuncture (3E7) {#ch11-venipuncture}

With the tourniquet on and the site dry:

1. Hold the needle with the bevel facing up, as published U.S. hospital venipuncture procedures direct, so the sharp point enters first and the opening lies flat in the vein. <!-- FACT-CHECK: bevel up at insertion (tier 3, two concordant hospital procedures; no tier-1 page states bevel orientation) | akron_childrens_performing_venipuncture.txt l.78; henry_ford_venipuncture_policy.txt l.74 -->
2. Anchor the vein: with your other hand, pull the skin taut with your thumb about 1 to 2 inches below the site, so the vein cannot roll. Never place a finger over or above the site.
3. Enter in one smooth motion, in line with the vein, with the needle held about 15 to 30 degrees from the skin surface. [VERIFY: statpearls_phlebotomy (Technique or Treatment)] Too steep an angle can push the needle out the far side of the vein; too shallow can leave the needle above it.
4. Steady the holder with one hand and seat the first tube on the inner needle; blood should flow at once. Work through the tubes by the order of draw, and turn every additive tube over gently as soon as it is off.
5. Let the tourniquet go once the flow is steady, or at the latest while the last tube fills, and in every case before withdrawal. [VERIFY: statpearls_phlebotomy (Technique or Treatment); who_drawing_blood_2010 (Step 6)] Removing the needle with the tourniquet on forces blood out of the puncture and causes a hematoma.
6. Have the patient open the hand, remove the last tube from the holder, place folded gauze lightly over the site, and withdraw the needle smoothly along the same angle. Apply pressure only after the needle is out.
7. Engage the safety feature and drop the whole assembly into the sharps container right away.

**If no blood flows**, adjust the needle slightly: the bevel may be against the vein wall, the needle may be too shallow or too deep, or the tube may have lost vacuum (try a new tube). Do not probe blindly from side to side, which hurts and can injure a nerve. Follow your facility's limit on how many attempts one person makes before asking a colleague to try.

**A syringe draw** follows the same steps, but you pull the plunger slowly to match the vein's flow. Filling the tubes afterward uses a needleless transfer device, in the order of draw, letting each tube's vacuum pull the blood rather than pushing the plunger. [VERIFY: who_drawing_blood_2010 (Step 7, do not press the plunger)]

## Capillary puncture (3E8) {#ch11-capillary}

A capillary (skin) puncture collects a few drops from the capillary bed. It is used for point-of-care tests such as glucose and hemoglobin, for infants and small children, and for adults with veins that must be saved or cannot be found. Capillary blood is a mix of arterial blood, venous blood and tissue fluid, so some tests (such as blood cultures and most coagulation tests) cannot use it, and some results differ slightly from venous values.

**Sites.**

- **Adults and older children: the finger.** Use the fleshy pad of the middle or ring finger of the nondominant hand, just off center toward the side, with the puncture running across (perpendicular to) the fingerprint lines so the drop beads instead of running down the grooves. Avoid the thumb and index finger (calluses) and the little finger (thin tissue over bone). [VERIFY: who_drawing_blood_2010 (Table 7.1)]
- **Infants: the heel.** Puncture the outer (lateral) or inner (medial) edge of the bottom (plantar surface) of the heel. Stay off the rounded back of the heel, where bone sits just under the skin, and off the arch, where nerves and vessels run. [VERIFY: who_drawing_blood_2010 (Table 7.1; 7.1.2, posterior heel)] The age at which a child moves from heel to finger varies by source and by the child's size, so follow your facility's chart.

**Lancet depth** is set by the device: shorter lancets for infants and children, longer for adults. Choose the one your facility's chart lists for the age and site; never improvise a deeper puncture, and use a fresh lancet and a fresh site for every puncture. [VERIFY: who_drawing_blood_2010 (7.1.2; 7.2.1)]

**Procedure.**

1. Warm the site if needed (a warm cloth or a commercial heel warmer for a few minutes increases blood flow).
2. Clean with 70% isopropyl alcohol and let it dry; wet alcohol hemolyzes the drops and interferes with glucose readings. [VERIFY: who_drawing_blood_2010 (7.2.2, apply alcohol and air dry)]
3. Grip the finger or heel securely and make the puncture in one quick motion.
4. Remove the first drop with a gauze wipe, since it carries tissue fluid that dilutes the sample. [VERIFY: who_drawing_blood_2010 (7.2.2, wipe away first drop)]
5. Let the following drops form. Apply gentle, steady pressure some distance from the site and release it, rather than squeezing ("milking") near the puncture, which pushes tissue fluid into the specimen and causes hemolysis. [VERIFY: who_drawing_blood_2010 (7.2.2, avoid squeezing)]
6. Bring the collection device to the drop without scraping the skin, and fill microtubes in the capillary order of draw (EDTA first). Cap and gently mix additive microtubes.
7. Apply pressure with gauze until bleeding stops, then label at the bedside.

## After the draw: care and complications (3E9) {#ch11-post-care}

**Routine post-draw care.**

- Hold firm pressure with gauze over the site until bleeding stops, with the arm straight (raised if helpful). A patient who folds the arm up over the gauze often ends up bruised. [VERIFY: who_drawing_blood_2010 (Step 6, do not bend the arm)]
- Check the site before you bandage. Most sites stop within a few minutes; a patient taking an anticoagulant or with a bleeding disorder needs pressure held longer, and you report bleeding that will not stop to the provider.
- **Bandaging.** Apply a bandage or tape over a folded gauze square. Ask about allergies first: a patient with a latex or adhesive allergy gets latex-free supplies, and paper tape or a self-adhering wrap over gauze avoids pulling on the thin skin of older adults, whose skin can tear with ordinary adhesive. [VERIFY: medlineplus_latex_allergy (overview); who_drawing_blood_2010 (7.1.4, skin breakdown from adhesive strips)] Tell the patient to leave it on for a short time as your facility instructs.
- Thank the patient, ask how they feel, and watch for dizziness before they stand.

**Complications and responses.**

| Problem | Signs | What the medical assistant does |
|---|---|---|
| Fainting (vasovagal syncope) | Pale, sweaty, lightheaded, yawning, loss of consciousness | Take off the tourniquet and withdraw the needle at once, press on the site, get the head low or the patient lying flat, summon help and remain at the patient's side |
| Hematoma | Swelling or bruise forming at the site during the draw | Take off the tourniquet, withdraw the needle, press firmly on the site |
| Nerve injury | Shooting or shock-like pain, pins and needles, or numbness running toward the fingers | Stop and remove the needle immediately, apply pressure, report and document |
| Arterial puncture | Bright red blood that spurts or fills the tube with pulsing force | Remove the needle and hold firm pressure longer than usual; report and label the specimen per policy |
| Excessive bleeding | Bleeding that continues after several minutes of pressure | Keep pressure on, elevate the arm, notify the provider |
| Petechiae | Tiny red spots below the tourniquet | Usually a sign of fragile capillaries or a clotting problem; expect longer bleeding and hold pressure longer |

[VERIFY: medlineplus_fainting (first aid, lying down for 10 to 15 minutes); who_drawing_blood_2010 (complications table, arterial puncture and nerve damage)]

A patient who faints should lie down for about 10 to 15 minutes and should not leave or drive until the provider has cleared them. [VERIFY: medlineplus_fainting (What to Do, keep lying down 10 to 15 minutes)] Document every complication and what you did.

### Practice set: site prep, the draw, capillary puncture and aftercare (Q23-Q36)

**Q23.** Where should the tourniquet go for a draw from the median cubital vein?

A. Roughly 3 to 4 inches higher on the arm than the puncture site
B. Directly over the vein at the point of entry
C. Roughly 3 to 4 inches below the elbow, toward the wrist
D. Around the wrist, to fill the forearm veins from below

### Answer key
**Q23: A** — Correct: the tourniquet is tied a few inches (typically about 3 to 4, or four finger widths) above the site to slow venous return. [VERIFY: statpearls_phlebotomy (Preparation, tourniquet placement)] Why not the others: B leaves no room to insert the needle and compresses the vein you want to enter; C sits below the site, so it cannot fill the antecubital veins; D is too far away to distend the antecubital veins.

<!-- TAG: d3e | OUTLINE: 3E5 | TEACH: ch11-site-prep -->

**Q24.** A medical assistant wipes the site with 70% isopropyl alcohol and is ready to insert the needle. What should happen before the needle goes in?

A. Blow gently across the site so that the alcohol evaporates faster
B. Blot the site with dry gauze to remove the extra alcohol
C. Let the alcohol air-dry completely without touching the site
D. Insert at once, before the skin can be recontaminated by air

### Answer key
**Q24: C** — Correct: alcohol needs its contact time and must air-dry fully (about 30 seconds each), or it stings, hemolyzes the specimen and has not finished disinfecting. [VERIFY: who_drawing_blood_2010 (Step 5)] Why not the others: A blowing adds organisms from the breath to the cleaned site; B blotting removes the antiseptic before it works and can recontaminate the site; D wet alcohol enters with the needle, stings and can cause hemolysis.

<!-- TAG: d3e | OUTLINE: 3E5 | TEACH: ch11-site-prep -->

**Q25.** After cleaning the site, a medical assistant loses track of which way the vein runs and wants to feel it again. What is the correct approach?

A. Feel it with a gloved finger and insert the needle right after
B. Touch only the edge of the cleaned area so it stays clean
C. Re-palpate as needed, then clean the site again before entering
D. Wipe the gloved fingertip with alcohol, then palpate the center of the site

### Answer key
**Q25: C** — Correct: touching a cleaned site recontaminates it, so the site is cleaned again (and allowed to dry) after any re-palpation. [VERIFY: who_drawing_blood_2010 (Step 5, if the site is touched, repeat the disinfection)] Why not the others: A puts organisms from the glove back on the puncture site; B any touch inside the cleaned area recontaminates it; D wiping the glove does not make it sterile, and the touch still requires re-cleaning.

<!-- TAG: d3e | OUTLINE: 3E5 | TEACH: ch11-site-prep -->

**Q26.** How should the needle bevel face as it enters the vein?

A. Facing down, toward the skin
B. Facing sideways, toward the thumb
C. Facing sideways, toward the little finger
D. Facing up, away from the skin

### Answer key
**Q26: D** — Correct: bevel up lets the sharp point lead into the vein with the least trauma and keeps the opening clear inside the vessel. Why not the others: A bevel down drags the blunt edge and can press the opening against the vein wall; B a sideways bevel cuts at an angle and can catch the wall; C has the same problem in the other direction.

<!-- TAG: d3e | OUTLINE: 3E7 | TEACH: ch11-venipuncture -->
<!-- FACT-CHECK: bevel-up insertion is the published standard (Q26 key) | akron_childrens_performing_venipuncture.txt l.78; henry_ford_venipuncture_policy.txt l.74 -->

**Q27.** At about what angle to the skin is a routine antecubital venipuncture needle inserted?

A. 15 to 30 degrees
B. 45 degrees
C. 60 degrees
D. 90 degrees

### Answer key
**Q27: A** — Correct: a shallow entry of about 15 to 30 degrees places the needle in the vein without passing through it. [VERIFY: statpearls_phlebotomy (Technique or Treatment)] Why not the others: B runs too steep for a superficial vein and risks going through the back wall; C is steeper still and invites a hematoma; D is the intramuscular injection angle, not a venipuncture angle.

<!-- TAG: d3e | OUTLINE: 3E7 | TEACH: ch11-venipuncture -->

**Q28.** During a three-tube draw, when should the medical assistant release the tourniquet?

A. Before cleaning the site, so the vein can relax
B. After the needle is withdrawn and gauze is in place
C. Once blood flows well, and before the needle comes out
D. Only if the patient reports numbness in the hand

### Answer key
**Q28: C** — Correct: the tourniquet comes off once flow is established (no later than the last tube) and always before withdrawal, keeping it on about a minute or less. [VERIFY: statpearls_phlebotomy (Technique or Treatment)] Why not the others: A releases it before the puncture, when it is still needed to fill the vein; B withdrawing under a tourniquet forces blood out of the puncture and causes a hematoma; D waits for a symptom while hemoconcentration is already changing results.

<!-- TAG: d3e | OUTLINE: 3E7 | TEACH: ch11-venipuncture -->

**Q29.** A lavender tube comes off the holder full. What should the medical assistant do with it right away?

A. Shake it firmly for several seconds to dissolve the EDTA
B. Gently invert it the number of times on the manufacturer's chart
C. Stand it upright in the rack and leave it untouched until processing
D. Tap the stopper against the counter to settle the cells

### Answer key
**Q29: B** — Correct: additive tubes are inverted gently, the number of times the tube maker specifies, so the anticoagulant mixes without breaking cells. [VERIFY: who_drawing_blood_2010 (Step 7, invert before dispatch)] Why not the others: A vigorous shaking hemolyzes the specimen; C an unmixed EDTA tube forms microclots and is rejected; D jarring the tube does not mix the additive and can damage cells.

<!-- TAG: d3e | OUTLINE: 3E7 | TEACH: ch11-venipuncture -->

**Q30.** Where should a medical assistant puncture an adult's finger for a capillary hemoglobin?

A. The very tip of the index finger, cutting along the fingerprint lines
B. The side of the middle or ring finger pad, across the print lines
C. The center of the thumb pad, where the skin is thickest
D. The side of the little finger, near the nail bed

### Answer key
**Q30: B** — Correct: a puncture on the middle or ring finger sits slightly off center on the pad, with the cut across the fingerprint lines so the drop beads. [VERIFY: who_drawing_blood_2010 (Table 7.1)] Why not the others: A the index finger is callused and a cut along the lines lets blood run off; C the thumb is callused and has a pulse; D the little finger has thin tissue over the bone.

<!-- TAG: d3e | OUTLINE: 3E8 | TEACH: ch11-capillary -->

**Q31.** After a clean fingerstick, the first drop of blood appears. What should the medical assistant do with it?

A. Apply it to the test strip, because it is the freshest blood
B. Squeeze the finger firmly so the drop grows larger first
C. Wipe it away with gauze and collect the drops that follow
D. Smear it over the site to keep the next drops from beading

### Answer key
**Q31: C** — Correct: tissue fluid contaminates the opening drop, so it is wiped off, and testing uses the following drops. [VERIFY: who_drawing_blood_2010 (7.2.2, wipe away first drop)] Why not the others: A the first drop is diluted with tissue fluid; B squeezing hard adds tissue fluid and causes hemolysis; D smearing makes the drops run instead of forming.

<!-- TAG: d3e | OUTLINE: 3E8 | TEACH: ch11-capillary -->

**Q32.** A 2-week-old infant needs a capillary specimen. Which site is appropriate?

A. The rounded back of the heel
B. The middle of the arch of the foot
C. The lateral or medial edge of the plantar heel
D. The pad of the infant's middle finger, as for an adult

### Answer key
**Q32: C** — Correct: infant heel punctures use the medial or lateral edge of the plantar heel, away from the bone and nerves. [VERIFY: who_drawing_blood_2010 (Table 7.1; 7.1.2, posterior heel)] Why not the others: A the posterior heel has the bone closest to the skin; B the arch holds nerves and vessels; D a newborn's finger is too small, and a puncture can reach the bone.

<!-- TAG: d3e | OUTLINE: 3E8 | TEACH: ch11-capillary -->

**Q33.** A patient who takes warfarin has just had blood drawn. What should the medical assistant expect and do?

A. Hold pressure longer and check that bleeding has stopped before bandaging
B. Apply a bandage at once, since warfarin speeds clotting at the site
C. Have the patient bend the elbow tightly over the gauze to stop bleeding
D. Tell the patient to skip the next dose to prevent bruising

### Answer key
**Q33: A** — Correct: an anticoagulant prolongs bleeding, so pressure stays on longer and the site is inspected before any bandage goes on. [VERIFY: statpearls_phlebotomy (Enhancing Healthcare Team Outcomes, blood thinners)] Why not the others: B warfarin slows clotting rather than speeding it; C bending the arm traps blood and causes a hematoma; D medication changes come only from the provider.

<!-- TAG: d3e | OUTLINE: 3E9 | TEACH: ch11-post-care -->
<!-- FACT-CHECK: anticoagulated patients bleed longer and need longer pressure | statpearls_phlebotomy.txt l.157 'consulted if the patient is on any blood thinners' -->

**Q34.** Midway through a draw, a seated patient becomes pale and sweaty and says the room is spinning. What should the medical assistant do first?

A. Finish filling the last tube quickly, and then turn to attend to the patient
B. Give the patient a sip of water while continuing the draw
C. Release the tourniquet, take out the needle and lower the patient's head
D. Leave the patient seated and go to find the provider

### Answer key
**Q34: C** — Correct: the draw stops at once, the tourniquet and needle come out, pressure goes on the site, and the patient is lowered and kept from falling while help is called. [VERIFY: medlineplus_fainting (first aid)] Why not the others: A risks a fall with a needle in the arm; B fluids by mouth are unsafe for a person who may lose consciousness; D leaves a fainting patient alone and unsupported.

<!-- TAG: d3e | OUTLINE: 3E9 | TEACH: ch11-post-care -->

**Q35.** Just after needle entry, a patient cries out at a jolt of shock-like pain that runs toward the fingers. What should the medical assistant do?

A. Advance the needle further to get past the nerve quickly
B. Ask the patient to hold still while the tubes finish filling
C. Remove the needle at once, apply pressure, report and document
D. Move the needle side to side to find the vein another way

### Answer key
**Q35: C** — Correct: shooting pain or tingling signals possible nerve contact, so the needle comes out immediately and the event is reported and charted. [VERIFY: who_drawing_blood_2010 (complications table, nerve damage)] Why not the others: A pushing deeper can worsen the nerve injury; B continuing ignores a warning sign of injury; D probing sideways is the move most likely to injure the nerve.

<!-- TAG: d3e | OUTLINE: 3E9 | TEACH: ch11-post-care -->

**Q36.** An older patient with a known latex allergy and thin, fragile skin is ready for a bandage. Which dressing is most appropriate?

A. Latex-free gauze held with paper tape or a self-adhering wrap
B. A standard adhesive bandage pressed firmly so it stays on
C. Gauze secured by wrapping the tourniquet around the arm
D. No dressing at all, to avoid any contact with the skin

### Answer key
**Q36: A** — Correct: latex-free supplies prevent an allergic reaction, and paper tape or a self-adhering wrap avoids tearing fragile skin. [VERIFY: medlineplus_latex_allergy (overview); who_drawing_blood_2010 (7.1.4, skin breakdown from adhesive strips)] Why not the others: B a standard adhesive strip may contain latex and can tear thin skin when removed; C a tourniquet left on the arm restricts blood flow; D leaves the site uncovered when it still needs a dressing.

<!-- TAG: d3e | OUTLINE: 3E9 | TEACH: ch11-post-care -->

## Special collections (3E10) {#ch11-special-collections}

Some tests depend as much on when and how the blood is drawn as on where.

**Fasting specimens.** Covered under patient preparation: plain water only for the stated period, most often 8 to 12 hours. [VERIFY: medlineplus_fasting_blood_test (How long do I have to fast)] Write the fasting status on the requisition.

**Timed specimens.** The draw time is part of the result, so record the actual collection time on the label and requisition. Examples:

- **Glucose tolerance test (GTT).** After at least 8 hours without food or drink, a fasting specimen is drawn; the patient drinks a measured glucose solution (usually 75 grams), and blood is drawn again every 30 to 60 minutes, for up to 3 hours. [VERIFY: medlineplus_glucose_tolerance (How the Test is Performed)] The patient may not eat during the test and should stay seated in the office, without smoking or exercise, because both change glucose use. Report vomiting of the drink to the provider; the test usually cannot continue.
- **Diurnal variation.** Some substances rise and fall through the day. Cortisol normally peaks in the morning and falls a good deal by about 4 p.m., so a cortisol order often names the time. [VERIFY: medlineplus_cortisol_test (What happens during a cortisol test)]
- **Therapeutic drug monitoring (TDM).** For certain medicines, such as some antibiotics, antiseizure drugs, digoxin and lithium, the provider orders blood levels to keep the dose effective but not toxic. [VERIFY: medlineplus_therapeutic_drug_monitoring (What is it used for)] Timing relative to the dose matters. A **trough** is the low point, collected shortly before the next scheduled dose; a **peak** is the high point, collected at the time after a dose that the provider or lab specifies. [VERIFY: medlineplus_therapeutic_drug_monitoring (Will I need to do anything to prepare)] Confirm when the last dose was taken and write it, with the draw time, on the requisition. <!-- FACT-CHECK: trough drawn shortly before next dose; peak timed after dose by lab | uiowa_tobramycin_peak_trough.txt l.28-30 -->

**Blood cultures** check the bloodstream for bacteria and fungi, usually when a patient may have sepsis. Because skin bacteria in the bottle cause a false-positive result, the skin is prepared with a stronger antiseptic such as chlorhexidine following the facility's procedure, the bottle tops are disinfected, and the bottles are filled first in the order of draw. [VERIFY: medlineplus_blood_culture (How the Test is Performed; What Abnormal Results Mean)] Because some infections release organisms into the blood only now and then, providers often order a series of cultures to raise the chance of catching one. [VERIFY: medlineplus_blood_culture (How the Test is Performed, series of cultures)] Fill the bottles with the volume the bottle maker lists; too little blood lowers the chance of finding an organism.

## Processing: centrifuge, aliquot, light and temperature (3E11) {#ch11-processing}

Processing turns a tube of blood into the specimen the lab tests. The lab writes procedures for how its specimens are processed, stored and transported, and you follow them. [VERIFY: ecfr_42cfr493_1242 (a)(4)-(a)(6)]

**Clotting first.** A serum tube must be allowed to clot fully, standing upright, before it is spun; the tube maker lists the minimum time. Spinning too early leaves a gel-like clot in the serum and gives a poor specimen. [VERIFY: who_drawing_blood_2010 (Table 2.3, clot activator row: blood clots, then serum is separated by centrifugation)] Anticoagulated tubes for plasma can be spun right away; whole-blood tubes (lavender for a CBC) are not spun at all.

**Centrifuge safety.** OSHA's centrifuge guidance comes down to a few rules: [VERIFY: osha_quickfacts_centrifuges (safe operation steps)]

- Use matched, intact tubes and inspect for cracks.
- Balance the load: every tube needs a tube of equal size and volume directly opposite it; use a tube filled with water if you have an odd number.
- Keep the stoppers on and close the lid before starting.
- Never open the lid until the rotor has stopped completely, and never slow it with your hand.

An unbalanced centrifuge shakes and can break tubes and release aerosols.

**Aliquots.** An aliquot is some of the serum or plasma moved into a separate, labeled transfer tube, so it can be sent to another lab, frozen, or split among tests. Use a transfer pipette, label the aliquot tube with the same identifiers as the original plus the specimen type (serum or plasma), and never pour from a gel tube in a way that disturbs the cells. <!-- FACT-CHECK: centrifuge then aliquot serum into a labeled plastic vial | mlabs_test_bilirubin_total.txt l.28 'Centrifuge, aliquot serum into a plastic vial and refrigerate' -->

**Light and temperature.** Some analytes break down unless handled a certain way. The lab's test directory gives each test's rule. Classic examples: [VERIFY: ecfr_42cfr493_1242 (a)(4) storage and preservation]

- **Protect from light:** light degrades bilirubin, so the tube is wrapped in foil or placed in an amber tube or bag. <!-- FACT-CHECK: bilirubin specimens protected from light (brown bag or tube) | mlabs_test_bilirubin_total.txt l.28, l.31 -->
- **Chill:** ammonia is placed in an ice slurry right after collection and delivered quickly. <!-- FACT-CHECK: ammonia specimen placed on ice immediately | mlabs_test_ammonia.txt l.29, l.31 -->
- **Keep warm:** a few tests (cold agglutinins are the textbook case) must be kept at body temperature until processed.
- **Frozen, refrigerated or room temperature:** the lab lists which for each test, and a specimen stored the wrong way may be rejected.

**Why specimens are rejected.** Labs set acceptance and rejection criteria. [VERIFY: ecfr_42cfr493_1242 (a)(7)] Common reasons: no label or a label that does not match the requisition, wrong tube, underfilled citrate tube, clotted anticoagulant tube, hemolysis, a specimen stored at the wrong temperature or exposed to light, or a specimen that arrived after its stability time.

## Labeling and matching (3E12) {#ch11-labeling}

A correct result on the wrong patient is worse than no result. Label every tube:

- at the patient's side, immediately after filling and before you leave the patient
- with the patient's full name and a second identifier (birth date or chart number), matching the requisition and the patient's own statement
- with the collection date and time, plus your initials or ID
- with any extra the test needs, such as "fasting," the specimen source, or the draw time for a timed test

[VERIFY: statpearls_phlebotomy (Preparation, labeling in the patient's presence); who_drawing_blood_2010 (Step 9, label content)]

CLIA requires the lab's procedures to cover specimen labeling, including the patient's name or unique identifier. [VERIFY: ecfr_42cfr493_1242 (a)(3)] Hospitals accredited by The Joint Commission must use at least two patient identifiers, and the room number never counts as one; many clinics adopt the same rule. [VERIFY: joint-commission-2026-hospital-npg (patient identification)]

Before the specimen leaves, match the tube labels to the requisition one more time. If you find a mislabeled or unlabeled tube after the patient has left, do not relabel it, and do not "fix" it from memory. Tell the provider or lab per policy and recollect the specimen.

## Out-of-range and critical results (3E13) {#ch11-critical-results}

Every lab report shows the reference interval (the "normal" range) the performing lab uses, and results outside it are flagged high or low. [VERIFY: ecfr_42cfr493_1291 (d)] Ranges vary by lab and by method, so always read a result against the range printed on its own report. Your role is to recognize "inside or outside the range," route flagged results to the provider promptly, and never interpret them for the patient.

A **critical value** (also called a panic or alert value) is a result so far from normal that it may signal a life-threatening condition. CLIA requires the lab to alert the ordering provider immediately. [VERIFY: ecfr_42cfr493_1291 (g)] Under The Joint Commission's 2026 goals, accredited organizations keep written procedures that define critical results, name who passes them on and to whom, and set the time allowed. [VERIFY: joint-commission-2026-hospital-npg (NPG.01.02.01)] When the lab calls the office with a critical value:

1. Write down the patient's name and identifier, the test, the value, the caller's name and the time.
2. Read the information back to the caller to confirm it.
3. Notify the provider immediately, in person or by the route your policy names, not by a message left for later.
4. Document the call, the notification and the provider's response.

**Unexpected results** can come from the specimen rather than the patient. A falsely high potassium is the classic case: hemolysis, a tourniquet left on too long, fist pumping, or EDTA carryover can all raise it. [VERIFY: pmc8047790_order_of_draw_potassium (Introduction)] When the lab report notes hemolysis or another specimen problem, pass that note to the provider with the result; the provider decides whether to repeat the test. Errors found after a report goes out are corrected by the lab, which must notify the ordering provider and issue a corrected report. [VERIFY: ecfr_42cfr493_1291 (k)]

## Preparing specimens for a reference laboratory (3E14) {#ch11-reference-lab}

Many offices send specimens to an outside (reference) laboratory. A lab that refers specimens must send them only to a CLIA-certified lab. [VERIFY: ecfr_42cfr493_1242 (c)] Before you process the specimen, look the test up in the reference lab's online test directory, which lists the tube, volume, processing, storage temperature and stability for each test. [VERIFY: ecfr_42cfr493_1242 (d)]

Clinical specimens shipped by courier or carrier are packaged as a Category B biological substance in triple packaging: [VERIFY: ecfr_49cfr173_199_category_b (a)(1), (b)(1)-(b)(3)]

1. a **leakproof primary receptacle** (the labeled tube or container)
2. **absorbent material** enough to soak up the whole contents, inside a **leakproof secondary package** (the sealed specimen bag)
3. a **rigid outer package** with cushioning, marked as required

Under OSHA's standard, specimen containers are closed, labeled or color-coded as biohazards, and placed in a second container if the outside is contaminated. [VERIFY: osha_29cfr1910_1030 (d)(2)(xiii)] Put the requisition in the bag's separate outer pocket so paperwork never sits with the specimen. Keep frozen, refrigerated and room-temperature specimens in the containers the lab provides for each, log what was sent, and keep the specimen at its required temperature until the courier picks it up.

## Distributing laboratory results (3E15) {#ch11-distributing-results}

Results go only to authorized persons: the provider who ordered the test (and, if different, the person responsible for using the result) and the lab that requested it. [VERIFY: ecfr_42cfr493_1291 (f)] Patients may also get their own completed results on request. [VERIFY: ecfr_42cfr493_1291 (l)]

When a result arrives:

- **Match the result to the patient** with at least two identifiers, not by name alone, since two patients can share a name.
- **Match it to the ordering provider** and route it to that provider's inbox or result queue for review; abnormal and critical results are flagged and handled first.
- **Share only what is needed.** HIPAA's minimum-necessary standard limits most uses and disclosures of results to what the task requires; disclosures to a provider for treatment are exempt from it. [VERIFY: ecfr_45cfr164_502 (b) minimum necessary]
- **Release to the patient** follows office policy, usually after the provider has reviewed it, through the patient portal, a call or a letter. You do not interpret a result for the patient; you relay the provider's message.

Results from an outside lab are filed in the chart as received. The office may not change a referral lab's result or its interpretation. [VERIFY: ecfr_42cfr493_1291 (i)(1)]

### Practice set: special collections, processing and results (Q37-Q48)

**Q37.** A provider orders blood cultures for a patient with fever and chills, plus a CBC. Which preparation is correct?

A. Clean with a routine alcohol wipe and draw the CBC tube first
B. Skip skin cleaning, because the culture media already contains antibiotics
C. Draw the CBC first so the culture bottles fill with clean blood
D. Use the stronger skin antiseptic and fill the culture bottles first

### Answer key
**Q37: D** — Correct: blood culture draws use a stronger antiseptic such as chlorhexidine to keep skin bacteria out, and the culture bottles come first in the order of draw. [VERIFY: medlineplus_blood_culture (How the Test is Performed)] Why not the others: A routine alcohol prep is not the culture prep and the CBC tube goes later; B skin bacteria in the bottle cause a false-positive result; C an EDTA tube before the cultures breaks the sterile-first rule.

<!-- TAG: d3e | OUTLINE: 3E10 | TEACH: ch11-special-collections -->

**Q38.** A provider orders a trough level for a patient taking an antibiotic that needs drug-level monitoring. When should the medical assistant draw it?

A. Right after the patient takes the dose
B. At whatever time the patient happens to arrive
C. Shortly before the next scheduled dose
D. Midway between two doses

### Answer key
**Q38: C** — Correct: trough means the drug's low point, so it is drawn just before the next dose, with the dose time and draw time written down. [VERIFY: medlineplus_therapeutic_drug_monitoring (Will I need to do anything to prepare)] Why not the others: A is when levels are rising toward the peak; B ignores that the result depends on its timing; D is neither the lowest nor the highest point.

<!-- TAG: d3e | OUTLINE: 3E10 | TEACH: ch11-special-collections -->

**Q39.** A medical assistant has three gold tubes to spin. How should the centrifuge be loaded?

A. Put all three on one side so they are easy to retrieve
B. Spread them in any three open slots and leave the lid up to watch the spin
C. Spin two now and hold the third for the next run
D. Add a water-filled tube so every tube has a balanced partner opposite it

### Answer key
**Q39: D** — Correct: a centrifuge must be balanced, so an odd tube gets a matching water-filled tube opposite it. [VERIFY: osha_quickfacts_centrifuges (safe operation steps)] Why not the others: A a lopsided load makes the rotor wobble, which can crack tubes and hurt staff; B balance requires opposite placement and the lid must stay closed while it runs; C delays processing for a problem a balance tube solves.

<!-- TAG: d3e | OUTLINE: 3E11 | TEACH: ch11-processing -->

**Q40.** A gold serum tube is placed in the centrifuge right after it is drawn. What problem is most likely?

A. The gel separator will dissolve into the serum
B. The serum will hold fibrin strands from incomplete clotting
C. The red cells will stay suspended in the serum
D. The tube will lose its vacuum during spinning

### Answer key
**Q40: B** — Correct: a serum tube must finish clotting upright before spinning, or clotting continues in the serum and leaves fibrin strands that spoil the serum. [VERIFY: who_drawing_blood_2010 (Table 2.3, clot activator row)] Why not the others: A the gel does not dissolve because of early spinning; C centrifuging separates cells whether or not clotting is complete; D the vacuum is already used up during filling and has nothing to do with timing.

<!-- TAG: d3e | OUTLINE: 3E11 | TEACH: ch11-processing -->

**Q41.** A specimen for a newborn's bilirubin is collected. How should it be handled until it reaches the lab?

A. Placed in an ice slurry immediately after collection
B. Protected from light in foil or an amber container
C. Kept warm at body temperature until it is processed
D. Left uncapped so it can air-dry

### Answer key
**Q41: B** — Correct: light degrades bilirubin, so the specimen is shielded with foil or an amber tube or bag. [VERIFY: ecfr_42cfr493_1242 (a)(4) storage and preservation] Why not the others: A ice is the rule for ammonia, not bilirubin; C warming is for cold agglutinins; D an uncapped tube can spill and is exposed to light and air.

<!-- TAG: d3e | OUTLINE: 3E11 | TEACH: ch11-processing -->
<!-- FACT-CHECK: bilirubin protect from light | mlabs_test_bilirubin_total.txt l.28, l.31 -->

**Q42.** When should the tubes from a venipuncture be labeled?

A. Before the patient enters the room, from the day's schedule
B. At the processing counter, after all the day's draws are done
C. When the specimen is picked up by the courier
D. At the patient's side, right after filling and before leaving

### Answer key
**Q42: D** — Correct: tubes are labeled in the patient's presence immediately after collection, so the label is matched to the person who was just drawn. [VERIFY: statpearls_phlebotomy (Preparation, labeling in the patient's presence)] Why not the others: A a label made from the schedule may end up on another patient's blood; B batching labels away from the patient invites mix-ups; C labeling at pickup separates the label from the identification step entirely.

<!-- TAG: d3e | OUTLINE: 3E12 | TEACH: ch11-labeling -->

**Q43.** After a patient leaves, a medical assistant notices one of the patient's tubes has another patient's label. What should happen?

A. Peel off the wrong label and apply the correct one
B. Cross out the name and write the right one by hand
C. Send it with a note explaining the mix-up
D. Report it per policy and recollect the specimen

### Answer key
**Q43: D** — Correct: a mislabeled tube cannot be trusted or corrected after the fact, so the error is reported and the patient is drawn again. [VERIFY: statpearls_phlebotomy (Preparation, defer sampling until discrepancies are resolved)] Why not the others: A relabeling assumes the blood is the right patient's, which no one can prove; B a hand correction has the same flaw and adds an altered label; C sends a specimen the lab should reject.

<!-- TAG: d3e | OUTLINE: 3E12 | TEACH: ch11-labeling -->

**Q44.** The reference lab calls the office with a critical potassium result on a patient. What should the medical assistant do?

A. Place the result in the provider's inbox for review at day's end
B. Record and read back the value, then notify the provider immediately
C. Call the patient and explain what the potassium level means
D. Ask the lab to fax the result and wait for the paper copy

### Answer key
**Q44: B** — Correct: critical values call for immediate notice, so the medical assistant confirms the details with the caller and tells the provider at once, then records the call. [VERIFY: ecfr_42cfr493_1291 (g)] Why not the others: A delays a possibly life-threatening result; C interpreting a result for the patient is outside the medical assistant's role; D waiting for paper delays care when the value is already in hand.

<!-- TAG: d3e | OUTLINE: 3E13 | TEACH: ch11-critical-results -->

**Q45.** A patient's potassium comes back high, and the lab report notes the specimen was hemolyzed. What is the medical assistant's best action?

A. Route the result with the hemolysis note to the provider, who may order a repeat
B. Delete the result from the chart, since the sample was flawed
C. Tell the patient the high value is only a lab mistake
D. Recollect a specimen without an order to clear up the question

### Answer key
**Q45: A** — Correct: hemolysis can falsely raise potassium, so the provider gets both the result and the specimen note and decides whether to repeat the test. [VERIFY: pmc8047790_order_of_draw_potassium (Introduction)] Why not the others: B results are not removed from the record; C judging the result for the patient is outside the role; D a new draw needs an order from the provider.

<!-- TAG: d3e | OUTLINE: 3E13 | TEACH: ch11-critical-results -->

**Q46.** A medical assistant is packing tubes for a courier to a reference lab. Which packaging is correct?

A. Tubes placed loose in a padded mailing envelope along with the requisition
B. Tubes wrapped in the requisition inside a paper bag
C. Tubes in a sealed specimen bag with no other packaging
D. Leakproof tubes and absorbent in a sealed bag, inside a rigid outer box

### Answer key
**Q46: D** — Correct: Category B specimens go in triple packaging: a leakproof primary tube, absorbent material in a leakproof secondary bag, and a rigid outer package. [VERIFY: ecfr_49cfr173_199_category_b (a)(1), (b)(1)-(b)(3)] Why not the others: A lacks both a leakproof secondary layer and absorbent material; B lets leaking blood soak the paperwork; C skips the rigid outer package.

<!-- TAG: d3e | OUTLINE: 3E14 | TEACH: ch11-reference-lab -->

**Q47.** The office receives an order for a test it has never sent out before. Where should the medical assistant find its tube type, storage temperature and stability?

A. The reference laboratory's test directory
B. A coworker's memory of a similar test
C. A general internet search for the test name
D. The color of the last tube used for that patient

### Answer key
**Q47: A** — Correct: the performing lab publishes collection and handling instructions for each test, and those instructions govern. [VERIFY: ecfr_42cfr493_1242 (d)] Why not the others: B memory of a different test can be wrong; C general web pages may not match the performing lab's requirements; D the last tube used tells nothing about a different test.

<!-- TAG: d3e | OUTLINE: 3E14 | TEACH: ch11-reference-lab -->

**Q48.** Lab results arrive for a patient whose first and last names match another patient in the practice. How should the medical assistant file them?

A. File them under the patient seen most recently
B. Hold them until one of the patients calls about them
C. Match two identifiers and route them to the ordering provider
D. Attach copies to both patients' charts so that neither one is missed

### Answer key
**Q48: C** — Correct: results are matched to the right patient with at least two identifiers and sent to the provider who ordered them. [VERIFY: ecfr_42cfr493_1291 (f)] Why not the others: A guessing by visit date can file results in the wrong chart; B delays results that may need action; D puts one patient's health information in another patient's record.

<!-- TAG: d3e | OUTLINE: 3E15 | TEACH: ch11-distributing-results -->
