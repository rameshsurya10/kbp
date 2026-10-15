<!-- drafting-notes
Chapter 5, Task 8. 58 items tagged d3. Every fact carries a VERIFY tag naming a
file in tools/refcache/ (fetched 2026-10-08). Figures F10, F9 and F8 (Task 4)
are placed at their design widths. Order of draw, additive, discard-tube and
inversion statements follow the approved F10/F9/F8 text and the hedges in
figures/SOURCES.md (C1 red vs gold, C2 yellow ACD, C3 inversions, C6 discard
scope). No brand names; no CLSI text. Written fresh: no sibling (TEAS, HESI,
PTCB) covers tubes or collection equipment; the Ch3 holder-disposal item (Q44)
is not repeated here.
-->

::: {.sec-d3}

# Chapter 5: Routine Collections I — Equipment, Tubes and Order of Draw

Routine collections is the largest domain on the CPT exam: 28 of the 100 scored items. This book splits it across two chapters. This one covers what is on your tray before the needle goes in: the needle, the device that holds it, the tubes and what is inside each one, and the sequence in which the tubes are filled. Chapter 6 covers the draw itself, skin punctures and complications.

Two habits run through the whole chapter. First, read the tube label, not just the cap: the label names the additive, and the additive is what matters to the laboratory. Second, when your facility's written procedure differs from a chart in a book, including this one, the facility's procedure is the one you follow.

## Needles and gauge

### What the gauge number tells you

A needle's gauge describes how wide it is, and the scale runs backward: the higher the number, the narrower the needle. A 23 G needle is thinner than a 21 G needle, and a 16 G needle is much wider than either. Figure F8 draws the common sizes at the same scale. [VERIFY: Darwin Microfluidics needle gauge table S19 (darwin_needle_gauge_table.txt) + Caltech gauge chart S20 (caltech_needle_gauge_chart.txt), figures/SOURCES.md F8 row]

How the sizes are used in practice:

| Gauge | Typical use |
|---|---|
| 16-18 G | Blood donation, where a large volume is collected for transfusion |
| 21 G | The routine size for an adult venipuncture |
| 22 G | Adults, including somewhat smaller veins |
| 23 G | Usually on a winged set, for small or fragile veins, children and older adults |
| 25 G | Usually avoided for blood collection because of the risk of hemolysis |

[VERIFY: WHO 2010, Table 3.1 and section 6 (who_drawing_blood_2010.txt) + figures/SOURCES.md F8 rows]

A needle that is too narrow for the job forces blood through a tight opening, which can damage red cells; a needle that is too wide for the vein can tear it and cause a hematoma. Choose the size that fits the vein you have. [VERIFY: WHO 2010, 3.1.1 Choice of gauge (who_drawing_blood_2010.txt)] The gauge is printed on the needle package. Read it there, and do not rely on the color of the hub or cap.

![Figure F8. Common needle gauges drawn to scale, with the typical use of each size](../figures/src/f13-needle-gauge.svg "Figure F8"){width=6.5in}

*Figure: original illustration by the author.*

### The multisample needle

The needle used with evacuated tubes is pointed at both ends. The front end goes into the vein. The back end, sheathed in a rubber sleeve, sits inside the tube holder once the needle is screwed in, and it pierces the stopper of each tube you push onto it. [VERIFY: WHO 2010, 3.1.1 Vacuum extraction systems (who_drawing_blood_2010.txt)] Because the back end stays inside the holder, several tubes can be filled in turn from a single puncture.

WHO's equipment table lists adult venipuncture needles of about 1 to 1.5 inches and much shorter needles, about half an inch, on winged sets; lengths vary by product. [VERIFY: WHO 2010, Table 3.1 (who_drawing_blood_2010.txt)] Before you use any needle, check that its package is sealed and in date, and look at the tip after you uncap it. A needle with a burr, a bend or any other flaw is not used; take a new sterile one and tell your supervisor about the defect. [VERIFY: Nationwide Children's Blood Collection Guidelines, syringe step d (nationwide_childrens_blood_collection.txt) + Downstate VEN-2, supplies note (downstate_ven2_venipuncture.txt)]

## Collection devices

### The tube holder

In the evacuated tube system, the needle screws into a plastic **tube holder** (also called a barrel). The holder keeps each tube in line with the back of the needle, and it puts a wall between your fingers and the blood. The vacuum that pulls the blood comes from the tube, not the holder. [VERIFY: WHO 2010, 3.1.1 (who_drawing_blood_2010.txt) + Downstate VEN-2, step 6 (downstate_ven2_venipuncture.txt)] Because the system is closed from vein to tube, it limits contact with blood and lets you collect several specimens with one puncture. [VERIFY: WHO 2010, 3.1.1 (who_drawing_blood_2010.txt)]

Holders are single-use. Taking a used needle off a holder means handling a device with two contaminated points, one at each end, and a holder can carry blood on it after one draw. OSHA's position is that the holder, with the needle still attached and its safety feature activated, goes straight into the sharps container. [VERIFY: OSHA interpretation letter 2002-06-12, tube holders (osha_interp_2002_06_12_tube_holders.txt) + OSHA 29 CFR 1910.1030(d)(2)(vii)(A) (osha_29cfr1910_1030.txt)] Chapter 3 covers sharps disposal in full.

### Safety features

Needles, winged sets and holders come with built-in sharps injury protection: a sheath or cover that closes over the used needle, or a mechanism that pulls the needle back into the device. [VERIFY: WHO 2010, 3.1.1 (who_drawing_blood_2010.txt) + OSHA 29 CFR 1910.1030(b), engineering controls, self-sheathing needles (osha_29cfr1910_1030.txt) + Akron Children's, safety device covers the needle (akron_childrens_performing_venipuncture.txt) + OSHA interpretation letter 2002-06-12 (osha_interp_2002_06_12_tube_holders.txt)] Each design works a little differently, so learn the ones your facility stocks, and activate the feature as the device's instructions direct, before the device leaves your hand.

### The winged collection set

A **winged collection set** (often called a butterfly) is a short needle with flexible plastic wings, joined to a length of thin tubing. The tubing ends in a connector that fits a tube holder or a syringe. [VERIFY: WHO 2010, 3.1.1 and section 6 (who_drawing_blood_2010.txt)] Holding the wings flat gives you fine control of a short needle, which is why the set suits small or fragile veins, hand veins, children and older adults (Figure F8). [VERIFY: WHO 2010, Table 3.1 and section 6 (who_drawing_blood_2010.txt) + figures/SOURCES.md F8 row]

The tubing has a cost. It starts out full of air, and the first tube filled through it receives that air in place of some blood. For most tubes the shortfall does not matter; for a citrate tube it does. The order-of-draw section below explains the fix, the discard tube.

### Small veins and vacuum

WHO's phlebotomy guideline warns that a large tube or a large syringe can pull hard enough to collapse a small vein, which stops the flow. For those veins it recommends a small-volume tube with a lower vacuum, or a small syringe pulled gently. [VERIFY: WHO 2010, section 6, equipment for paediatric patients (who_drawing_blood_2010.txt)]

### Syringes and the transfer device

A syringe lets you control the pull yourself, so some phlebotomists use one on a difficult vein. Pull the plunger back slowly: a hard pull can break red cells. [VERIFY: Akron Children's, preventing hemolysis (akron_childrens_performing_venipuncture.txt) + Downstate VEN-2, step 6 (downstate_ven2_venipuncture.txt)]

Once the blood is in the syringe, it goes into tubes through a **blood transfer device**: a shielded holder with a needle inside that screws onto the syringe. Push each tube into the device and let the tube's own vacuum draw the blood in. Do not press the plunger to speed things up, because forcing blood through a needle damages red cells, and do not pull a stopper off to pour blood in. [VERIFY: VCU Order of Draw 2025, collection using a syringe (vcu_order_of_draw_rev2_2025.txt) + Nationwide Children's, syringe steps k-m (nationwide_childrens_blood_collection.txt) + WHO 2010, 2.2.3 step 7] The shield matters too: it keeps your hand away from a contaminated needle, which is why OSHA expects a needleless transfer device whenever blood drawn with a syringe goes into tubes. [VERIFY: OSHA interpretation letter 2002-06-12 (osha_interp_2002_06_12_tube_holders.txt)] Tubes filled from a syringe go in the same order of draw as tubes filled directly from the vein. [VERIFY: Akron Children's, order of draw (akron_childrens_performing_venipuncture.txt) + Conway Medical Center LAB-SPC-04.02 (conway_order_of_draw.txt)]

## Tubes, additives and the tests they serve

### How an evacuated tube works

Each evacuated tube is sealed with a set amount of vacuum, enough to pull in the volume printed on its label. Most also hold an **additive**: something that keeps the blood from clotting, helps it clot, protects a substance being measured, or separates the layers after the tube is spun. [VERIFY: Downstate VEN-2, step 6 (downstate_ven2_venipuncture.txt) + TMH Laboratory Services Manual, Appendix B (tmh_lab_services_manual.txt)] The additive decides whether the laboratory gets **plasma** (the anticoagulant kept the blood liquid) or **serum** (the blood clotted first). Chapter 2 explains the difference.

The additives you will meet:

- **Sodium citrate** (3.2%) and **EDTA** both remove calcium, which the clotting process needs, so the blood stays liquid. [VERIFY: WHO 2010, Table 2.3 (who_drawing_blood_2010.txt) + Quest Specimen Collection Tubes (quest_specimen_collection_tubes.txt)]
- **Heparin** (lithium or sodium) stops clotting by inactivating thrombin. [VERIFY: WHO 2010, Table 2.3 (who_drawing_blood_2010.txt) + figures/SOURCES.md additives row]
- **Clot activator** speeds clotting so serum can be separated. [VERIFY: WHO 2010, Table 2.3 + Quest Specimen Collection Tubes]
- **Separator gel** settles between the liquid and the cells when the tube is centrifuged and holds them apart. [VERIFY: WHO 2010, Table 2.3 + MLabs Order of Draw, Groups 5 and 7 (umich_mlabs_order_of_draw.txt)]
- **Sodium fluoride** stops blood cells from using up glucose after collection; the **potassium oxalate** beside it binds calcium so the tube gives plasma. [VERIFY: WHO 2010, Table 2.3 + Quest Specimen Collection Tubes, gray row + CPE Order of Draw Part Six, oxalate removes calcium (cpe_order_of_draw_part6_gray_tube.txt)]

### The tube guide

Figure F9 sets out each common tube by its cap and additive, with the specimen it gives and some typical tests. Tests per tube vary by laboratory, so treat the last column as examples and check your laboratory's test directory. [VERIFY: VCU Order of Draw 2025 (vcu_order_of_draw_rev2_2025.txt) + WHO 2010, Table 2.3 + Quest Specimen Collection Tubes]

![Figure F9. Common collection tubes by cap and additive, with the action, mixing count, specimen type and example tests for each](../figures/src/f02-tube-guide.svg "Figure F9"){width=6.5in}

*Figure: original illustration by the author.*

A few pairings are worth committing to memory, because they are where requisitions and exam items catch people out:

- **Coagulation tests** (PT/INR, aPTT, D-dimer, fibrinogen) go in the **light blue sodium citrate** tube. [VERIFY: VCU Order of Draw 2025 (vcu_order_of_draw_rev2_2025.txt) + Quest Specimen Collection Tubes]
- **Hematology** (CBC, hemoglobin A1c, ESR) goes in the **lavender K2EDTA** tube; blood bank typing and antibody screens commonly use the **pink K2EDTA** tube. [VERIFY: VCU Order of Draw 2025 + MLabs Order of Draw, Group 8 (umich_mlabs_order_of_draw.txt)]
- **Glucose that must hold steady** before testing (fasting or timed glucose), lactate and blood alcohol go in the **gray sodium fluoride/potassium oxalate** tube. [VERIFY: VCU Order of Draw 2025 + WHO 2010, Table 2.3]
- **A lithium level** collected in a heparin tube must use **sodium heparin**, never the lithium heparin tube, which would add lithium to the specimen; some laboratories use a serum tube instead. [VERIFY: WHO 2010, Table 2.3 + VCU Order of Draw 2025, green (sodium heparin) list + UF Health Pathology Laboratories, Lithium serum test (uf_pathlabs_lithium_serum.txt)]
- **STAT chemistry** often goes in the **light green lithium heparin tube with gel**: it gives plasma, so there is no wait for a clot. [VERIFY: VCU Order of Draw 2025, "If ordered STAT, draw light green tube" + MLabs Order of Draw, Group 7]
- **Ammonia** is commonly collected in a **heparin** tube and sent on ice, though some laboratories specify an EDTA tube instead, so check the test directory. [VERIFY: VCU Order of Draw 2025, ammonia (transport on ice) + WHO 2010, Table 2.3, ammonia + mlabs_test_ammonia + ummc_ammonia (EDTA)]
- The **red** serum tube in plastic contains clot activator; a red tube made of glass has no additive at all. [VERIFY: Quest Specimen Collection Tubes, red row (quest_specimen_collection_tubes.txt) + MLabs Order of Draw, Group 5]

Less common tubes: the **royal blue** tube for trace elements comes in two versions, a serum version with no anticoagulant and one with EDTA, and its label says which. The **tan** tube holds K2EDTA certified low in lead, for lead testing. The **yellow** tube with ACD solution is used for tissue typing (HLA), paternity and DNA testing. [VERIFY: MLabs Order of Draw, Groups 6, 8 and 10 (umich_mlabs_order_of_draw.txt) + Quest Specimen Collection Tubes, tan, royal blue and yellow rows + WHO 2010, Table 2.3]

Cap colors are a convention, and conventions vary. Two caps can look alike, colors can differ between makers, and a few colors are used for more than one additive. Before every draw, read the label for the additive. [VERIFY: Quest Specimen Collection Tubes, header note (quest_specimen_collection_tubes.txt) + WHO 2010, Table 2.3 note b]

## The order of draw

### The sequence

When one puncture fills several tubes, the tubes go in a fixed sequence. The order shown in Figure F10 is the sequence commonly published by U.S. clinical laboratories, based on CLSI guidance: [VERIFY: VCU Order of Draw 2025 (vcu_order_of_draw_rev2_2025.txt) + MLabs Order of Draw (umich_mlabs_order_of_draw.txt) + WHO 2010, Table 2.3 + Nationwide Children's, syringe step j]

1. Blood culture bottles
2. Light blue tube: sodium citrate
3. Serum tubes: red (clot activator) and gold (clot activator and gel)
4. Green and light green tubes: heparin
5. Lavender and pink tubes: K2EDTA
6. Gray tube: sodium fluoride and potassium oxalate

The same sequence applies whether the tubes are filled straight from the vein through a holder or from a syringe through a transfer device. [VERIFY: Conway Medical Center LAB-SPC-04.02 (conway_order_of_draw.txt) + Akron Children's, order of draw (akron_childrens_performing_venipuncture.txt)] Always follow your facility's procedure.

![Figure F10. The order of draw for multiple tubes, with the additive in each tube and the reason it sits at its step](../figures/src/f01-order-of-draw.svg "Figure F10"){width=6.5in}

*Figure: original illustration by the author.*

### Why the order matters: carryover

As the back of the needle passes through one stopper after another, a trace of one tube's additive can ride along into the next tube. The sequence is arranged so that whatever is carried forward cannot change the next tube's results. [VERIFY: WHO 2010, 2.2.3 step 8 (who_drawing_blood_2010.txt) + Akron Children's, order of draw (akron_childrens_performing_venipuncture.txt) + Conway Medical Center LAB-SPC-04.02] Read the list as a chain of reasons:

- **Culture bottles first.** The culture sample must stay sterile, so it is taken before any stopper or additive has touched the needle. [VERIFY: VCU Order of Draw 2025, "Blood Cultures are ALWAYS drawn prior to other labs" + MLabs Order of Draw, Group 1]
- **Citrate next.** Clotting tests are easily thrown off, so the citrate tube comes before any tube whose clot activator or heparin could reach it. [VERIFY: figures/SOURCES.md order row (S2, S3, S1) + Akron Children's, order of draw]
- **Serum, then heparin.** Clot activator from the serum tubes must not reach the citrate tube, and heparin, which blocks clotting, must not reach the serum tubes drawn before it. [VERIFY: figures/SOURCES.md order row + WHO 2010, Table 2.3]
- **EDTA late.** K2EDTA removes calcium and contains potassium, so it is drawn after the chemistry tubes, where none of it can be carried into them. [VERIFY: Quest Specimen Collection Tubes, K2EDTA (quest_specimen_collection_tubes.txt) + WHO 2010, Table 2.3] Studies disagree on how often carryover actually happens with modern closed systems, but the sequence is still the standard. [VERIFY: PMC8047790, order of draw and potassium (pmc8047790_order_of_draw_potassium.txt)]
- **Fluoride last.** Its fluoride and oxalate should not reach any other tube. [VERIFY: figures/SOURCES.md order row + MLabs Order of Draw, Group 9]

If you drew the wrong tube, collect the right one. Never pour blood from one tube into another: the blood already carries the first tube's additive. [VERIFY: Downstate VEN-2, step 16 note (downstate_ven2_venipuncture.txt) + WHO 2010, 2.1.4 supplies (decanting blood)]

### Where published orders differ

Three points vary between laboratories, and an exam item that depends on one of them will say which convention it is using.

- **Red or gold first?** Both are serum tubes and sit in the same step. Some laboratories put the plain red tube before the gold gel tube, others put gold first, and others treat them as one step. Whether red or gold goes first differs by facility. [VERIFY: figures/SOURCES.md conflict C1 (WHO 2010 Table 2.3, Akron; Quest, Conway; MLabs, tube maker's sheet)]
- **Yellow ACD.** Published guides disagree. Several U.S. laboratory guides place it after gray; others, and the 2010 WHO guideline, place it just before gray. [VERIFY: figures/SOURCES.md conflict C2 (VCU, MLabs, Quest; WHO 2010, Akron)]
- **Royal blue.** Draw it with the group that matches its additive: the serum version (no anticoagulant) with the serum tubes, the EDTA version with the lavender tubes. [VERIFY: MLabs Order of Draw, Groups 6 and 8 (umich_mlabs_order_of_draw.txt) + Quest Specimen Collection Tubes, royal blue row]

Capillary (skin-puncture) collections use a different order, covered in Chapter 6, and the order of the two culture bottles is covered in Chapter 7.

### The discard tube

When you use a winged set and the first tube is the light blue citrate tube, draw a **discard tube** first. Its only job is to push the air out of the winged-set tubing, so that the citrate tube receives its full volume of blood and keeps the right blood-to-citrate ratio. Use a plain (no-additive) tube or another citrate tube; it does not need to be filled, and it is thrown away rather than sent for testing. [VERIFY: VCU Order of Draw 2025, winged collection set note (vcu_order_of_draw_rev2_2025.txt) + tube maker's order-of-draw sheet (tube_maker_order_of_draw_sheet.txt) + ARUP Hemostasis Specimen Collection, step 2 (arup_hemostasis_specimen_collection.txt)]
<!-- FACT-CHECK: discard scope beyond the winged-set rule varies (MLabs: before any coagulation-only draw; WHO: non-additive tube first if tissue-fluid contamination is a concern; ARUP: not required with other devices). The book teaches the winged-set rule only; figures/SOURCES.md C6, SME-PUNCHLIST row 2 -->

## Filling and mixing

### Fill to the line

Let every tube fill until its vacuum is spent. An additive tube holds the right amount of additive for a full draw, so a tube that is overfilled or underfilled has the wrong mix of blood and additive, and its results can be wrong. [VERIFY: TMH Laboratory Services Manual, Appendix B (tmh_lab_services_manual.txt) + CaroMont Specimen Collection and Preparation (caromont_specimen_collection.txt) + VCU Order of Draw 2025, "Allow vacuum to be completely exhausted"]

The light blue tube is the strictest. Coagulation testing depends on a fixed proportion of **nine parts blood to one part citrate** (9:1), and a tube filled to its line gives exactly that. [VERIFY: ARUP Hemostasis Specimen Collection, step 3 (arup_hemostasis_specimen_collection.txt) + WHO 2010, 1.1.1 (ratio 1:9) (who_drawing_blood_2010.txt)] Two worked examples show the arithmetic:

- A tube that holds 0.2 mL of citrate needs nine times that volume of blood: 0.2 x 9 = 1.8 mL of blood, for 2 mL in all.
- If a tube holding 0.5 mL of citrate receives only 3 mL of blood, the ratio is 3 / 0.5 = 6, or 6 parts blood to 1 part citrate instead of 9 to 1.

A short draw leaves too much citrate for the blood in the tube, which makes the coagulation results unreliable. An underfilled light blue tube is not sent as it is; it is recollected. [VERIFY: CaroMont Specimen Collection and Preparation, common errors 1 and 6 (caromont_specimen_collection.txt) + ARUP Hemostasis Specimen Collection, step 3 (arup_hemostasis_specimen_collection.txt)]
<!-- FACT-CHECK: "recollected" for an underfilled citrate tube; acceptance and rejection rules are set by each laboratory | CaroMont + ARUP; SME -->

### Mix by gentle inversion

As soon as an additive tube comes off the needle, turn it gently upside down and back, again and again. One inversion is a full turn over and back. Mixing spreads an anticoagulant through the blood before clots can form, and spreads clot activator so the blood clots evenly. Do not shake a tube: rough mixing can break red cells. [VERIFY: Quest Specimen Collection Tubes, inversion notes (quest_specimen_collection_tubes.txt) + second tube maker's sheet, one complete inversion (tube_maker2_order_of_draw_inversion_sheet.txt) + Akron Children's, preventing hemolysis (akron_childrens_performing_venipuncture.txt) + WHO 2010, 1.1.1]

How many inversions? The counts commonly published by tube makers and U.S. laboratories are:

| Tube (by additive) | Inversions |
|---|---|
| Light blue, sodium citrate | 3 to 4 |
| Red, plastic with clot activator | 5 (a glass red tube with no additive needs none) |
| Gold, clot activator and gel | 5 |
| Green or light green, heparin | 8 to 10 |
| Lavender or pink, K2EDTA | 8 to 10 |
| Gray, sodium fluoride and potassium oxalate | 8 to 10 |

[VERIFY: tube maker's order-of-draw sheet (tube_maker_order_of_draw_sheet.txt) + Quest Specimen Collection Tubes + Conway Medical Center LAB-SPC-04.02 (conway_order_of_draw.txt)]

Other guides use a single count for every tube, such as 6 to 8 or 8 to 10, and one coagulation reference laboratory gives 5 to 6 for citrate. Follow the instructions of the tube maker and your facility. [VERIFY: VCU Order of Draw 2025 (8-10 for all) + MLabs Order of Draw (6-8 for all) + ARUP Hemostasis Specimen Collection, step 3 + figures/SOURCES.md conflict C3] Culture bottles are mixed gently as the bottle maker directs.

## Checking your equipment

Quality control at the draw station is mostly a matter of looking before you use something:

- **Expiration dates.** Check the date on every tube and culture bottle before the draw. An expired tube may have lost part of its vacuum and so underfill, and its additive may no longer work as it should. Citrate tubes are a known problem: an expired one can underfill and give wrong coagulation results. [VERIFY: Downstate VEN-2, supplies note and step 16 note (downstate_ven2_venipuncture.txt) + CaroMont, common error 4 (caromont_specimen_collection.txt) + StatPearls Phlebotomy NBK574569, Equipment (statpearls_phlebotomy.txt)]
- **Vacuum.** A tube whose stopper has been taken off, even briefly, has lost its vacuum. If a tube fails to fill while the needle is in the vein, try another tube; the first may not have had enough vacuum. [VERIFY: WHO 2010, 2.2.3 step 7 (who_drawing_blood_2010.txt) + Downstate VEN-2 (downstate_ven2_venipuncture.txt) + Akron Children's (akron_childrens_performing_venipuncture.txt)]
- **Defects.** Packages must be sealed, needles free of burrs, tubes uncracked. Set aside anything defective and report it to your supervisor, especially when several items from one box fail. [VERIFY: Downstate VEN-2, supplies note (downstate_ven2_venipuncture.txt) + Nationwide Children's, syringe step d]
<!-- FACT-CHECK: reporting a failing lot of tubes to the supervisor (removing the lot from use) | Downstate VEN-2 "notify supervisor ... if defected material is found"; lot handling is facility policy; SME -->

### Practice set: needles and gauge (Q1-Q7)

**Q1.** A supply drawer holds two needle packages, one marked 21 G and one marked 23 G. What does the higher gauge number tell the phlebotomist about the 23 G needle?

A. It has the narrower bore of the two
B. It is the longer needle of the two
C. It has the wider bore of the two
D. It is the size used for blood donation

### Answer key
**Q1: A** — Correct: the gauge scale runs backward, so a higher number means a narrower needle; the 23 G is thinner than the 21 G (Figure F8) [VERIFY: Darwin Microfluidics needle gauge table S19 (darwin_needle_gauge_table.txt) + Caltech gauge chart S20 (caltech_needle_gauge_chart.txt)]. Why not the others: B confuses gauge with length, which is a separate measurement; C reverses the scale, since the 21 G is the wider needle; D names the job of the widest needles, 16 to 18 G.

<!-- TAG: d3 -->

**Q2.** A donor center collects a full unit of blood for transfusion. Which needle size range is typical for this collection?

A. 16 to 18 G
B. 21 to 22 G
C. 23 G
D. 25 G

### Answer key
**Q2: A** — Correct: collecting blood for transfusion calls for a wider needle than a routine draw, and 16 to 18 G is the donation range [VERIFY: WHO 2010, section 4 and Table 3.1 + figures/SOURCES.md F8 rows]. Why not the others: B is the routine range for an adult laboratory draw, not a donation; C is a winged-set size for small or fragile veins; D is narrow enough that it is usually avoided for blood collection because of hemolysis risk.

<!-- TAG: d3 -->

**Q3.** An older adult's only usable vein is a small, fragile vein on the back of the hand, and the phlebotomist picks a winged set. Which needle size is the common choice for this draw?

A. 18 G
B. 23 G
C. 25 G
D. 27 G

### Answer key
**Q3: B** — Correct: a 23 G needle on a winged set is the common choice for small or fragile veins, children and older adults (Figure F8) [VERIFY: WHO 2010, Table 3.1 and section 6]. Why not the others: A is a donation-range needle, far too wide for a small hand vein; C is usually avoided for blood collection because of hemolysis risk; D is thinner still than 25 G, so it carries the same problem.

<!-- TAG: d3 -->

**Q4.** A phlebotomist reaches for a needle much narrower than the patient's vein requires. Which specimen problem does a needle that is too narrow make more likely?

A. Hemoconcentration from the tourniquet
B. Dilution of the specimen with tissue fluid
C. Hemolysis of red cells in the specimen
D. Contamination of the specimen with skin bacteria

### Answer key
**Q4: C** — Correct: forcing blood through a needle that is too small for the job can damage red cells, so hemolysis becomes more likely [VERIFY: WHO 2010, 3.1.1 Choice of gauge + 1.1.1]. Why not the others: A comes from leaving the tourniquet on too long, not from the needle's width; B comes from squeezing a skin-puncture site, not from a venipuncture needle; D is controlled by skin antisepsis, which needle size does not change.

<!-- TAG: d3 -->

**Q5.** A multisample needle is screwed into a tube holder. What does the end covered by the rubber sleeve do during the draw?

A. It pierces the stopper of each tube pushed onto it
B. It enters the vein after the tourniquet is applied
C. It lets air escape from the tube as blood flows in
D. It locks the needle's safety shield in the open position

### Answer key
**Q5: A** — Correct: the sleeved back end sits inside the holder and punctures each tube's stopper in turn, so several tubes fill from one puncture [VERIFY: WHO 2010, 3.1.1 Vacuum extraction systems]. Why not the others: B describes the front end, the one that goes into the vein; C misreads the system, since the tube is under vacuum and has no air to vent; D gives the sleeve a job it does not have, since the safety feature is a separate part activated after the draw.

<!-- TAG: d3 -->

**Q6.** For a small vein on the back of a patient's hand, a phlebotomist chooses a winged collection set over a straight needle on a holder. Which feature makes the winged set suit this vein?

A. Its tubing and connector add anticoagulant to the blood
B. Its short needle and flat wings give fine control
C. Its wings and tubing remove the need for a tourniquet
D. Its tubing and needle fill tubes faster than a holder

### Answer key
**Q6: B** — Correct: held by its flat wings, the short needle of a winged set is easy to place and steady in a small vein, which is why the set is the usual choice for small or fragile veins [VERIFY: WHO 2010, Table 3.1 and section 6 + figures/SOURCES.md F8 row]. Why not the others: A is false, since the tubing and connector hold no additive and only carry blood to the tube or syringe; C is wrong, since the choice of device does not decide whether a tourniquet is used; D is false, since the tubes still fill by their own vacuum, and the set's tubing first has to clear its air space.

<!-- TAG: d3 -->

**Q7.** After uncapping a sterile needle, a phlebotomist notices a small burr on the tip. What should the phlebotomist do?

A. Use it, as long as the bevel faces up at insertion
B. Smooth the tip against a sterile gauze pad
C. Set it aside as defective and open a new needle
D. Use it now and mention the burr at the end of the shift

### Answer key
**Q7: C** — Correct: a needle with a burr or any other flaw is not used; it is set aside, a new sterile needle is opened, and the defect is reported [VERIFY: Nationwide Children's, syringe step d + Downstate VEN-2, supplies note]. Why not the others: A ignores the damage, and bevel position does not fix a flawed tip; B handles the tip, which ruins its sterility without removing the defect; D still punctures the patient with a defective needle.

<!-- TAG: d3 -->

### Practice set: holders, winged sets, syringes and safety devices (Q8-Q17)

**Q8.** A student asks what the plastic tube holder does in the evacuated tube system. Which answer is accurate?

A. It creates the vacuum that pulls the blood into each tube in turn
B. It holds each tube in line with the back of the needle
C. It measures how much blood each tube receives
D. It mixes the additive into the blood as the tube fills

### Answer key
**Q8: B** — Correct: the holder keeps each tube aligned with the back of the needle, and it also puts a barrier between the phlebotomist's fingers and the blood [VERIFY: WHO 2010, 3.1.1 + Downstate VEN-2, step 6]. Why not the others: A belongs to the tube, which is sealed with its own vacuum; C is also set by the tube's vacuum, not by the holder; D happens afterward, when the phlebotomist inverts the tube.

<!-- TAG: d3 -->

**Q9.** A coworker suggests saving supplies by unscrewing used needles so the tube holders can be used again. What is the main safety problem with this practice?

A. The holder can no longer be cleaned and sterilized in the autoclave
B. A reused holder makes the next tube underfill
C. The used needle will no longer fit through a sharps container opening
D. Removing the needle exposes the worker to both contaminated ends

### Answer key
**Q9: D** — Correct: a used multisample needle is contaminated at the front and the back, so unscrewing it adds handling and the risk of a stick from either end; OSHA expects the holder and needle to be discarded together [VERIFY: OSHA interpretation letter 2002-06-12 + OSHA 29 CFR 1910.1030(d)(2)(vii)(A)]. Why not the others: A invents a cleaning process, since holders are single-use and are not sterilized for reuse; B blames the holder for fill volume, which the tube's vacuum controls; C misses the point, since the hazard lies in removing the needle, not in disposing of it.

<!-- TAG: d3 -->

**Q10.** Blood has been drawn into a syringe from a fragile vein, and it now needs to go into evacuated tubes. How should the phlebotomist fill the tubes?

A. Attach a transfer device and let each tube's vacuum draw the blood
B. Remove each stopper and pour the blood in up to the fill line
C. Push the syringe needle through each stopper and press the plunger
D. Hold each tube in one hand and inject the blood through the stopper

### Answer key
**Q10: A** — Correct: a transfer device connects the syringe to each tube, and the tube's own vacuum pulls the blood in without the plunger being pressed [VERIFY: VCU Order of Draw 2025, collection using a syringe + Nationwide Children's, syringe steps k-m]. Why not the others: B removes the stopper, which releases the vacuum and opens the specimen [VERIFY: WHO 2010, 2.2.3 step 7]; C forces blood through the needle, which can break red cells; D holds the tube in the hand opposite an exposed needle, inviting a needlestick.

<!-- TAG: d3 -->

**Q11.** A syringe draw collected enough blood for a light blue sodium citrate tube, a lavender K2EDTA tube and a gold tube with clot activator and gel. In what order should the tubes be filled from the syringe?

A. Sodium citrate, then clot activator and gel, then K2EDTA
B. Clot activator and gel, then sodium citrate, then K2EDTA
C. K2EDTA, then sodium citrate, then clot activator and gel
D. Any order, since the blood has already left the vein

### Answer key
**Q11: A** — Correct: tubes filled through a transfer device follow the same order of draw as tubes filled from the vein: citrate, then serum, then EDTA [VERIFY: Akron Children's, order of draw + Conway Medical Center LAB-SPC-04.02 + VCU Order of Draw 2025]. Why not the others: B puts the serum tube ahead of the citrate tube, so clot activator could reach the coagulation sample; C puts EDTA first, where it could be carried into both later tubes; D ignores that carryover happens at the stoppers, which the transfer device still passes through.

<!-- TAG: d3 -->

**Q12.** A phlebotomist drawing blood with a syringe is told to pull the plunger back slowly. Why?

A. A slow pull can shorten the time the tourniquet stays on
B. A hard pull can damage red cells in the specimen
C. A slow pull can add anticoagulant to the syringe
D. A hard pull can draw tissue fluid into the syringe

### Answer key
**Q12: B** — Correct: pulling the plunger too hard can damage red cells and hemolyze the specimen, so the plunger is drawn back slowly [VERIFY: Akron Children's, preventing hemolysis + Downstate VEN-2, step 6 + CaroMont, common error 2]. Why not the others: A has the timing backward, since a slower pull lengthens the draw rather than shortening tourniquet time; C is false, since a plain syringe holds no anticoagulant; D describes a skin-puncture problem caused by squeezing, not by syringe suction.

<!-- TAG: d3 -->

**Q13.** A child's veins are narrow, and the phlebotomist plans to use evacuated tubes. Which tube choice does WHO's phlebotomy guideline recommend to help keep the vein from collapsing?

A. The largest tube, so the draw finishes quickly
B. A tube with no additive, whatever the test
C. Two tubes pushed onto the needle at once
D. A small-volume tube with a lower vacuum

### Answer key
**Q13: D** — Correct: WHO's guideline recommends a small-volume, low-vacuum tube for children, because it pulls more gently, which helps keep the vein open and may reduce hemolysis [VERIFY: WHO 2010, section 6, equipment for paediatric patients]. Why not the others: A brings the strongest vacuum, the pull WHO warns can collapse a small vein; B ignores the test, since the additive is chosen by what the laboratory needs; C is not possible with a single back needle, and more suction would not help a small vein anyway.

<!-- TAG: d3 -->

**Q14.** Which advantage of the evacuated tube system makes it the usual choice when several tubes are ordered?

A. It removes the need to label the tubes at the bedside afterward
B. Multiple tubes fill from one puncture with little blood contact
C. It lets the phlebotomist fill the tubes in whatever order is easiest
D. It works without a tourniquet on any patient

### Answer key
**Q14: B** — Correct: the system is closed from vein to tube, so tubes can be changed one after another from a single puncture while exposure to blood stays low [VERIFY: WHO 2010, 3.1.1 + 2.2.3 step 7]. Why not the others: A is false, since every tube is still labeled at the bedside; C ignores carryover between stoppers, which the order of draw prevents in any collection system; D has nothing to do with the tube system, since tourniquet use depends on the patient and the site.

<!-- TAG: d3 -->

**Q15.** The needle is in the vein, but when the phlebotomist pushes a tube onto the holder, no blood enters it. Before moving the needle, what is a reasonable first step?

A. Remove the needle at once and apply a second tourniquet higher up
B. Pull the stopper off so blood can flow in freely by gravity
C. Shake the tube, which may restart the vacuum
D. Try another tube, since this one may have lost its vacuum

### Answer key
**Q15: D** — Correct: a tube can lack enough vacuum, so trying a fresh tube is a quick first check before adjusting the needle [VERIFY: Akron Children's, if blood does not flow + Downstate VEN-2, if a sample cannot be obtained]. Why not the others: A abandons a puncture that may still work and adds a second band; B destroys whatever vacuum is left and exposes the specimen [VERIFY: WHO 2010, 2.2.3 step 7]; C cannot restore a vacuum, and shaking does nothing for flow.

<!-- TAG: d3 -->

**Q16.** A phlebotomist realizes that blood for a CBC went into a gold tube with clot activator and gel instead of a lavender K2EDTA tube. What should be done?

A. Pour the blood from the gold tube into a lavender tube
B. Send the gold tube with a note asking for a CBC
C. Add a few drops of EDTA solution to the gold tube
D. Collect a new specimen in a lavender K2EDTA tube

### Answer key
**Q16: D** — Correct: the right tube is collected; blood is never poured from one tube to another, because it already carries the first tube's additive [VERIFY: Downstate VEN-2, step 16 note + WHO 2010, 2.1.4 supplies (decanting blood)]. Why not the others: A moves blood that already holds clot activator into the EDTA tube; B sends a specimen that has begun to clot, which cannot give whole blood for a CBC; C adds a chemical by hand to a tube built for a different purpose.

<!-- TAG: d3 -->

**Q17.** Why is a shielded transfer device safer than pushing a syringe needle directly through a tube stopper?

A. It adds an anticoagulant to the blood as it passes into the tube
B. It keeps the phlebotomist's hand away from an exposed needle
C. It lets the phlebotomist skip the order of draw for syringe draws
D. It removes the need to mix the tubes afterward

### Answer key
**Q17: B** — Correct: the needle inside a transfer device sits behind a shield, so the hand holding the tube is never in line with a bare contaminated needle; OSHA expects a needleless transfer device for syringe draws [VERIFY: OSHA interpretation letter 2002-06-12 + Nationwide Children's, syringe step l]. Why not the others: A is false, since the device only connects the syringe to the tube; C is wrong, because tubes filled through it follow the usual order of draw; D is wrong, because additive tubes are still inverted after filling.

<!-- TAG: d3 -->

### Practice set: tubes, additives and tests (Q18-Q31)

**Q18.** The light blue tube contains 3.2% sodium citrate. How does this additive keep the blood from clotting?

A. It blocks the action of thrombin
B. It speeds clotting so serum can be removed
C. It binds the calcium that clotting requires
D. It stops blood cells from using up glucose

### Answer key
**Q18: C** — Correct: sodium citrate removes calcium from the clotting process, so the blood stays liquid for coagulation testing [VERIFY: WHO 2010, Table 2.3 + Quest Specimen Collection Tubes]. Why not the others: A is how heparin works; B describes clot activator, the opposite effect; D is the job of sodium fluoride in the gray tube.

<!-- TAG: d3 -->

**Q19.** A green tube's label reads "lithium heparin." How does heparin act on the blood?

A. It removes calcium from the blood
B. It forms a gel layer between cells and plasma during centrifuging
C. It preserves the glucose in the specimen for later testing
D. It inactivates thrombin

### Answer key
**Q19: D** — Correct: heparin works by inactivating thrombin, which keeps the blood from clotting and gives a plasma specimen [VERIFY: WHO 2010, Table 2.3]. Why not the others: A is how citrate and EDTA work; B is the job of separator gel, which some heparin tubes add but heparin itself does not form; C is the job of sodium fluoride.

<!-- TAG: d3 -->

**Q20.** A timed glucose specimen may wait before it reaches the analyzer. Why is it collected in a tube containing sodium fluoride and potassium oxalate?

A. The oxalate makes the blood clot faster for serum
B. The fluoride adds glucose lost during transport
C. The tube's gel keeps cells away from the glucose
D. The fluoride stops cells from using up the glucose

### Answer key
**Q20: D** — Correct: sodium fluoride stops blood cells from consuming glucose after collection, so the level holds steady until testing; the oxalate binds calcium so the tube gives plasma [VERIFY: WHO 2010, Table 2.3 + Quest Specimen Collection Tubes, gray row + CPE Order of Draw Part Six (cpe_order_of_draw_part6_gray_tube.txt)]. Why not the others: A reverses the oxalate's role, since it prevents clotting; B is false, since no additive adds glucose; C describes a gel tube, and this tube has no gel.

<!-- TAG: d3 -->

**Q21.** A requisition orders a complete blood count. Which tube, identified by its additive, is used?

A. Light blue tube with sodium citrate
B. Gold tube with clot activator and gel
C. Lavender tube with K2EDTA
D. Gray tube with sodium fluoride

### Answer key
**Q21: C** — Correct: a CBC is a hematology test run on EDTA whole blood, collected in the lavender K2EDTA tube [VERIFY: VCU Order of Draw 2025 + Quest Specimen Collection Tubes, lavender row]. Why not the others: A is the coagulation tube; B gives serum for chemistry, and its clotted blood cannot be counted as whole blood; D preserves glucose and is used for glucose, lactate and blood alcohol.

<!-- TAG: d3 -->

**Q22.** An outpatient on warfarin needs a PT/INR. Which tube, identified by its additive, is collected?

A. Lavender tube with K2EDTA
B. Light blue tube with sodium citrate
C. Green tube with lithium heparin
D. Red plastic tube with clot activator

### Answer key
**Q22: B** — Correct: coagulation tests such as PT/INR, aPTT, D-dimer and fibrinogen are run on citrated plasma from the light blue tube [VERIFY: VCU Order of Draw 2025 + Quest Specimen Collection Tubes, light blue row]. Why not the others: A is for hematology such as the CBC; C gives heparinized plasma, and heparin interferes with clotting tests; D lets the blood clot, which uses up the clotting proteins a PT measures.

<!-- TAG: d3 -->

**Q23.** A patient taking lithium needs a lithium level. Which tube, identified by its additive, should be used?

A. Light green tube with lithium heparin and gel
B. Gray tube with sodium fluoride and potassium oxalate
C. Lavender tube with K2EDTA
D. Green tube with sodium heparin

### Answer key
**Q23: D** — Correct: a lithium level is collected in sodium heparin, because a lithium heparin tube would add lithium to the specimen [VERIFY: WHO 2010, Table 2.3 + VCU Order of Draw 2025, green (sodium heparin) list]. Why not the others: A adds lithium from its own anticoagulant and would raise the result; B is used for glucose, lactate and blood alcohol; C is the hematology tube, while the published guidance names sodium heparin for a lithium level.

<!-- TAG: d3 -->

**Q24.** A plastic red tube is labeled for serum. What does it contain?

A. Sodium citrate
B. Lithium heparin
C. Clot activator
D. No additive of any kind

### Answer key
**Q24: C** — Correct: a plastic red serum tube contains clot activator so the blood clots well inside it [VERIFY: Quest Specimen Collection Tubes, red row + MLabs Order of Draw, Group 5]. Why not the others: A is the anticoagulant in the light blue coagulation tube; B is an anticoagulant, which would stop the blood from giving serum; D describes a glass red tube, which needs no activator.

<!-- TAG: d3 -->

**Q25.** A gold tube contains clot activator and separator gel. What does the gel do?

A. It keeps the blood from clotting until the tube has been centrifuged
B. It forms a barrier between serum and cells after centrifuging
C. It preserves the glucose in the specimen until the sample is tested
D. It binds calcium in the specimen

### Answer key
**Q25: B** — Correct: during centrifuging the gel moves between the serum and the cells and holds them apart [VERIFY: WHO 2010, Table 2.3 + MLabs Order of Draw, Group 5]. Why not the others: A describes an anticoagulant, while this tube is built to clot; C is the job of sodium fluoride; D is how citrate, EDTA and oxalate work.

<!-- TAG: d3 -->

**Q26.** A pregnant patient needs a blood type and antibody screen. Which tube, identified by its additive and use, is commonly collected?

A. Light blue sodium citrate tube for coagulation
B. Gray sodium fluoride tube for glucose
C. Pink K2EDTA tube for blood bank testing
D. Yellow ACD tube for DNA testing

### Answer key
**Q26: C** — Correct: typing and antibody screens are commonly collected in the pink K2EDTA tube, the blood bank tube in many laboratories [VERIFY: VCU Order of Draw 2025, pink + MLabs Order of Draw, Group 8]. Why not the others: A is the coagulation tube; B preserves glucose for glucose, lactate and blood alcohol tests; D is used for tissue typing, paternity and DNA studies, not routine blood bank testing.

<!-- TAG: d3 -->

**Q27.** A test must be run on serum. Which tube, identified by its additive, gives serum?

A. Light green tube with lithium heparin and gel
B. Gold tube with clot activator and gel
C. Lavender tube with K2EDTA
D. Light blue tube with sodium citrate

### Answer key
**Q27: B** — Correct: blood in a clot-activator tube clots first, and the liquid separated from the clot is serum [VERIFY: WHO 2010, Table 2.3 + Quest Specimen Collection Tubes, gold row]. Why not the others: A contains heparin, so its liquid is plasma; C contains EDTA, an anticoagulant, so it gives whole blood or plasma; D contains citrate, also an anticoagulant, so it gives plasma.

<!-- TAG: d3 -->

**Q28.** Two tubes in a drawer have similar blue caps. One is the coagulation tube, and the other is a royal blue tube for trace-element testing. How should the phlebotomist tell them apart?

A. Pick the tube with the darker cap for trace elements
B. Read each label for the additive and intended use
C. Hold each tube to the light to look for gel
D. Use the tube from the drawer marked for coagulation

### Answer key
**Q28: B** — Correct: the label names the additive and use, while cap shades can look alike and vary between makers; never identify a tube by cap color alone [VERIFY: Quest Specimen Collection Tubes, header note + WHO 2010, Table 2.3 note b]. Why not the others: A relies on cap shade, the exact cue the guidance warns against; C looks for a feature neither tube is defined by; D trusts a storage drawer, which anyone could have restocked wrongly.

<!-- TAG: d3 -->

**Q29.** The test directory says an ammonia specimen goes in a plasma tube of the kind used for chemistry, sent on ice. Which tube, identified by its additive, fits that instruction?

A. Red plastic tube with clot activator
B. Gold tube with clot activator and gel
C. Light blue tube with sodium citrate
D. Green tube with heparin

### Answer key
**Q29: D** — Correct: ammonia is commonly collected in a heparin tube and transported on ice [VERIFY: VCU Order of Draw 2025, ammonia (transport on ice) + WHO 2010, Table 2.3]. Why not the others: A is a clotting tube that gives serum, not plasma; B also clots and gives serum, and its gel does not change that; C gives plasma, but it is the coagulation tube, used for clotting tests rather than chemistry.

<!-- TAG: d3 -->

**Q30.** A requisition calls for HLA tissue typing. Which tube, identified by its additive, is commonly used?

A. Gray tube with sodium fluoride
B. Yellow tube with ACD solution
C. Gold tube with clot activator and gel
D. Tan tube with K2EDTA for lead

### Answer key
**Q30: B** — Correct: the yellow tube with ACD solution is used for HLA tissue typing, paternity and DNA studies [VERIFY: WHO 2010, Table 2.3 + Quest Specimen Collection Tubes, yellow row + MLabs Order of Draw, Group 10]. Why not the others: A preserves glucose; C gives serum for chemistry and serology; D is certified low in lead and is used for lead testing.

<!-- TAG: d3 -->

**Q31.** An emergency department orders a STAT chemistry panel, and the laboratory wants plasma it can spin at once, without waiting for clotting. Which tube, identified by its additive, fits?

A. Light green tube with lithium heparin and gel
B. Gold tube with clot activator and gel
C. Lavender tube with K2EDTA
D. Gray tube with sodium fluoride and potassium oxalate

### Answer key
**Q31: A** — Correct: lithium heparin keeps the blood liquid, so plasma can be spun off at once, and the gel separates it; laboratories commonly use this tube for STAT chemistry [VERIFY: VCU Order of Draw 2025, "If ordered STAT, draw light green tube" + MLabs Order of Draw, Group 7]. Why not the others: B must clot before it is spun, which is the delay the laboratory wants to avoid; C contains potassium-based EDTA and is the hematology tube; D is reserved for glucose, lactate and blood alcohol.

<!-- TAG: d3 -->

### Practice set: order of draw, carryover and the discard tube (Q32-Q45)

**Q32.** A patient needs blood cultures, a light blue sodium citrate tube and a lavender K2EDTA tube from one venipuncture. What is filled first?

A. The light blue sodium citrate tube
B. The lavender K2EDTA tube
C. The blood culture bottles
D. Whichever tube is needed most urgently

### Answer key
**Q32: C** — Correct: culture bottles are filled before any tube, so the sterile sample is taken before a stopper or additive has touched the needle [VERIFY: VCU Order of Draw 2025 + MLabs Order of Draw, Group 1 + WHO 2010, Table 2.3]. Why not the others: A belongs second, right after the cultures; B comes after the serum and heparin tubes; D lets urgency override the sequence, which exists to protect every specimen in it.

<!-- TAG: d3 -->

**Q33.** No blood cultures are ordered. Using a straight needle and tube holder, a phlebotomist will fill a light blue sodium citrate tube, a gold tube with clot activator and gel, and a gray tube with sodium fluoride. Which tube comes first?

A. The light blue sodium citrate tube
B. The gold tube with clot activator and gel
C. The gray tube with sodium fluoride
D. Any of the three, since none is a culture bottle

### Answer key
**Q33: A** — Correct: with no cultures ordered, the citrate tube is first, ahead of any tube whose additive could reach the coagulation sample [VERIFY: VCU Order of Draw 2025 + MLabs Order of Draw + Akron Children's, order of draw]. Why not the others: B comes after citrate, so its clot activator cannot be carried into the coagulation tube; C is the last tube in the sequence; D treats the order as mattering only for cultures, when it protects every additive tube.

<!-- TAG: d3 -->

**Q34.** A phlebotomist will fill a green tube with lithium heparin, a light blue tube with sodium citrate and a gold tube with clot activator and gel. Which sequence follows the commonly published order of draw?

A. Sodium citrate, clot activator and gel, lithium heparin
B. Lithium heparin, sodium citrate, clot activator and gel
C. Clot activator and gel, lithium heparin, sodium citrate
D. Sodium citrate, lithium heparin, clot activator and gel

### Answer key
**Q34: A** — Correct: the sequence commonly published by U.S. clinical laboratories, based on CLSI guidance, runs citrate, then serum, then heparin (Figure F10) [VERIFY: VCU Order of Draw 2025 + MLabs Order of Draw + WHO 2010, Table 2.3]. Why not the others: B puts heparin first, where it could reach both the coagulation and serum tubes; C ends with the citrate tube, after clot activator and heparin have both passed through the needle; D puts heparin ahead of the serum tube, so heparin could keep that tube from clotting.

<!-- TAG: d3 -->

**Q35.** Of a lavender K2EDTA tube and a gray sodium fluoride/potassium oxalate tube, which is filled last in the commonly published order?

A. The lavender K2EDTA tube
B. The gray sodium fluoride/potassium oxalate tube
C. Whichever tube holds the larger volume of blood when full
D. Whichever tube the requisition happens to list first

### Answer key
**Q35: B** — Correct: the gray tube ends the sequence, after the EDTA tubes, so its fluoride and oxalate reach no other tube [VERIFY: VCU Order of Draw 2025 + MLabs Order of Draw, Groups 8 and 9 + Nationwide Children's, syringe step j]. Why not the others: A comes just before the gray tube; C ties the order to tube size, which plays no part in it; D ties the order to how the requisition happens to list the tests.

<!-- TAG: d3 -->

**Q36.** Why are blood culture bottles filled before any other container?

A. Their broth must reach body temperature quickly
B. The sterile sample is taken before stoppers or additives touch the needle
C. They need the largest volume, so they are filled while the flow is strongest
D. Their additive prevents carryover into the tubes that follow

### Answer key
**Q36: B** — Correct: a culture looks for microbes in the blood, so it is drawn first, before the needle has passed through any stopper or additive that could contaminate it [VERIFY: VCU Order of Draw 2025, "Blood Cultures are ALWAYS drawn prior to other labs to reduce contamination" + figures/SOURCES.md order row]. Why not the others: A invents a temperature rule unrelated to the order; C gives a volume reason that is not why cultures lead; D reverses the logic, since the order protects the culture rather than relying on the broth to protect later tubes.

<!-- TAG: d3 -->

**Q37.** In the commonly published order, the light blue citrate tube is filled before the serum tubes. What is the reason?

A. Citrate tubes hold the smallest volume, so they fill fastest
B. The citrate must be carried into the serum tubes to help them clot
C. Clot activator carried over from a serum tube could alter clotting tests
D. Serum tubes might not clot if they are filled early in a draw

### Answer key
**Q37: C** — Correct: if a serum tube came first, a trace of its clot activator could ride into the citrate tube and throw off the coagulation results (Figure F10) [VERIFY: figures/SOURCES.md order row + Akron Children's, order of draw + WHO 2010, 2.2.3 step 8]. Why not the others: A gives a size reason the sequence does not use; B is backward, since citrate prevents clotting and the order is designed to stop additives moving between tubes; D is false, since serum tubes clot normally early in a draw: what would stop them clotting is heparin carried in from a tube drawn before them.

<!-- TAG: d3 -->

**Q38.** In the sequence commonly published by U.S. clinical laboratories, why is the lavender K2EDTA tube filled after the serum and heparin tubes?

A. Its additive works only on the slower flow late in a draw
B. It holds the largest volume, so it needs the fullest vein of the draw
C. Its additive could change calcium and potassium in chemistry tubes
D. It could crack if filled while vein pressure is still high

### Answer key
**Q38: C** — Correct: K2EDTA binds calcium and carries potassium, so it is placed after the chemistry tubes, where none of it can be carried into them; studies disagree on how often carryover happens with closed systems, but the sequence remains the standard [VERIFY: Quest Specimen Collection Tubes, K2EDTA + WHO 2010, Table 2.3 + PMC8047790]. Why not the others: A invents a flow requirement, since EDTA works at any flow rate; B gives a volume reason, and tube volume plays no part in the order; D invents a breakage risk, since vein pressure does not crack tubes.

<!-- TAG: d3 -->

**Q39.** A phlebotomist uses a winged collection set, and the only test ordered is a PT/INR in a light blue sodium citrate tube. What should be done before the citrate tube is filled?

A. Fill a lavender K2EDTA tube to flush the tubing
B. Fill the citrate tube halfway, then remove it and fill another
C. Tap the tubing to move the air toward the needle
D. Draw a discard tube to fill the tubing's air space

### Answer key
**Q39: D** — Correct: with a winged set and a citrate tube first, a discard tube is drawn to push the air out of the tubing so the citrate tube fills completely [VERIFY: VCU Order of Draw 2025, winged collection set note + tube maker's order-of-draw sheet + ARUP Hemostasis Specimen Collection, step 2]. Why not the others: A puts an EDTA tube ahead of the coagulation tube, where its additive does not belong; B leaves the first citrate tube short and wastes it; C does not remove the air, which would still enter the citrate tube.

<!-- TAG: d3 -->

**Q40.** What is the purpose of the discard tube drawn before a citrate tube on a winged set?

A. It collects the first blood, which carries skin bacteria
B. It warms the blood before it reaches the citrate tube
C. It tests whether the vein has enough flow for a draw
D. It fills the tubing so the citrate tube gets its full volume

### Answer key
**Q40: D** — Correct: the winged-set tubing starts full of air; the discard tube takes that air, so the citrate tube receives a full draw and keeps the right blood-to-citrate ratio [VERIFY: tube maker's order-of-draw sheet + Downstate VEN-2, step 16 + VCU Order of Draw 2025]. Why not the others: A describes diverting the first blood to reduce skin contamination of blood cultures, a different practice, while the citrate discard tube only clears air from the tubing; B invents a warming step that no procedure calls for; C gives the tube a testing role it does not have, since it is simply thrown away.

<!-- TAG: d3 -->

**Q41.** Which statement about the discard tube for a winged-set citrate draw is accurate?

A. It is a plain or citrate tube, and it does not need to be filled
B. It must be a lavender tube, and it must be completely filled
C. It is sent to the laboratory with the specimen for testing
D. It is drawn after the citrate tube instead of before it

### Answer key
**Q41: A** — Correct: a plain or citrate tube is used, it only has to take up the air in the tubing, and it is thrown away [VERIFY: tube maker's order-of-draw sheet + ARUP Hemostasis Specimen Collection, step 2 + VCU Order of Draw 2025]. Why not the others: B names an EDTA tube, whose additive must not come before the coagulation tube, and demands a full fill that is not needed; C sends a tube whose only job was to clear the tubing; D puts it after the citrate tube, too late to clear the air.

<!-- TAG: d3 -->

**Q42.** A royal blue trace-element tube whose label lists K2EDTA is ordered with several other tubes. Where does it fit in the order of draw?

A. First, ahead of the blood culture bottles
B. After the heparin tubes and before the gray tube
C. Right after the citrate tube, in the serum step
D. Last, after the gray tube

### Answer key
**Q42: B** — Correct: a royal blue tube is drawn with the group that matches its additive, so the EDTA version goes with the lavender tubes, after the heparin tubes and before the gray tube [VERIFY: MLabs Order of Draw, Groups 6 and 8 + Quest Specimen Collection Tubes, royal blue row]. Why not the others: A puts an additive tube ahead of the sterile cultures; C is where the serum royal blue tube (no anticoagulant) belongs, not the EDTA version; D places it after the gray tube, whose fluoride and oxalate could then be carried into it.

<!-- TAG: d3 -->

**Q43.** A phlebotomist will fill a plain red serum tube and a gold gel tube after a light blue citrate tube. Which statement about the order of the red and gold tubes is accurate?

A. Both are in the serum step, and which goes first differs by facility
B. The gold tube belongs before the citrate tube, and the red tube after it
C. Either may go first, as long as both are drawn after the EDTA tube
D. The red tube belongs at the end of the draw, after the gray tube

### Answer key
**Q43: A** — Correct: red and gold are both serum tubes in the same step, after citrate; some laboratories put red first, others gold, so follow your facility's procedure [VERIFY: figures/SOURCES.md conflict C1 (WHO 2010 Table 2.3, Akron; Quest, Conway; MLabs)]. Why not the others: B moves a clot-activator tube ahead of the coagulation tube; C puts serum tubes after EDTA, which could carry potassium and a calcium binder into them; D sends a serum tube to the end, after the fluoride tube.

<!-- TAG: d3 -->

**Q44.** A phlebotomist filled tubes in this sequence: light blue sodium citrate, lavender K2EDTA, gold with clot activator and gel, gray sodium fluoride. Which tube was out of place?

A. The lavender K2EDTA tube, drawn before the gold tube
B. The light blue sodium citrate tube, drawn first
C. The gray sodium fluoride tube, drawn last
D. The gold tube, drawn after the citrate tube

### Answer key
**Q44: A** — Correct: EDTA belongs after the serum tube, so drawing the lavender tube ahead of the gold tube risks carrying EDTA into a chemistry specimen [VERIFY: VCU Order of Draw 2025 + MLabs Order of Draw + Quest Specimen Collection Tubes]. Why not the others: B was in its proper place, since citrate leads when no cultures are drawn; C was in its proper place, since the gray tube ends the sequence; D followed the citrate tube, which is where serum tubes belong.

<!-- TAG: d3 -->

**Q45.** A newly hired phlebotomist notices that the facility's posted order-of-draw chart differs in one detail from the chart in her study guide. What should she do?

A. Follow her study guide, since it reflects the exam
B. Ask each patient's nurse which order to use
C. Follow the facility's written procedure
D. Alternate between the two charts until a supervisor decides

### Answer key
**Q45: C** — Correct: published orders differ in a few details, such as red versus gold and yellow ACD placement, and on the job the facility's written procedure governs [VERIFY: VCU Order of Draw 2025 + tube maker's order-of-draw sheet, "follow your facility's protocol" + WHO 2010, 2.2.3 step 8]. Why not the others: A puts a book ahead of the workplace procedure that applies to the specimen; B hands a laboratory procedure to staff who do not set it; D makes the procedure inconsistent from patient to patient.

<!-- TAG: d3 -->

### Practice set: filling, the 9:1 ratio and inversions (Q46-Q53)

**Q46.** A light blue tube holds 0.3 mL of sodium citrate. To keep the ratio of nine parts blood to one part citrate, how much blood should the tube receive?

A. 0.9 mL
B. 1.8 mL
C. 2.7 mL
D. 3 mL

### Answer key
**Q46: C** — Correct: nine parts blood for each part citrate means 0.3 x 9 = 2.7 mL of blood [VERIFY: ARUP Hemostasis Specimen Collection, step 3 + WHO 2010, 1.1.1]. Why not the others: A multiplies by 3 instead of 9; B would leave a 6 to 1 ratio, too little blood for the citrate; D is the total of blood plus citrate, 0.3 x 10 = 3 mL, not the blood alone.

<!-- TAG: d3 -->

**Q47.** A light blue tube holding 0.3 mL of citrate receives only 1.8 mL of blood. What is the blood-to-citrate ratio in this tube?

A. 3:1
B. 6:1
C. 9:1
D. 12:1

### Answer key
**Q47: B** — Correct: 1.8 / 0.3 = 6, so the tube holds 6 parts blood to 1 part citrate, short of the 9:1 a full tube gives [VERIFY: ARUP Hemostasis Specimen Collection, step 3]. Why not the others: A would need only 0.9 mL of blood; C would need the full 2.7 mL; D would need 3.6 mL, more blood than the tube is made to hold.

<!-- TAG: d3 -->

**Q48.** A light blue sodium citrate tube reaches the laboratory well below its fill line. What is the problem with this specimen?

A. It has too much citrate for its blood, so clotting results are unreliable
B. It holds too little citrate, so the specimen will clot in the tube
C. The short draw only lowers the volume, so the results remain valid as reported
D. The empty space lets the plasma evaporate before testing

### Answer key
**Q48: A** — Correct: the citrate is measured for a full tube, so a short draw leaves extra citrate for the blood present, and the coagulation results become unreliable; such tubes are recollected [VERIFY: CaroMont, common errors 1 and 6 + ARUP Hemostasis Specimen Collection, step 3]. Why not the others: B reverses the imbalance, since a short draw leaves too much citrate, not too little; C ignores the ratio, which is what coagulation testing depends on; D invents an effect, since the problem is the ratio, not evaporation.

<!-- TAG: d3 -->

**Q49.** A light blue tube is made to receive 4.5 mL of blood at a ratio of nine parts blood to one part citrate. How much citrate does the tube contain?

A. 0.25 mL
B. 0.3 mL
C. 0.45 mL
D. 0.5 mL

### Answer key
**Q49: D** — Correct: the citrate is one-ninth of the blood volume, so 4.5 / 9 = 0.5 mL [VERIFY: ARUP Hemostasis Specimen Collection, step 3]. Why not the others: A is half the correct amount; B is the citrate in a tube made for 2.7 mL of blood, since 2.7 / 9 = 0.3; C divides by 10, treating the blood as the whole tube, since 4.5 / 10 = 0.45.

<!-- TAG: d3 -->

**Q50.** Right after a lavender K2EDTA tube fills, the phlebotomist inverts it gently several times. Why?

A. To spread the separator gel along the tube wall
B. To release the leftover vacuum so the label sticks to the tube
C. To mix the anticoagulant through the blood before clots form
D. To speed clotting so that the serum can be separated and tested sooner

### Answer key
**Q50: C** — Correct: inversion spreads the EDTA through the blood at once, which keeps small clots from forming [VERIFY: Quest Specimen Collection Tubes, lavender row + CaroMont, specimen collection]. Why not the others: A describes a gel tube, and the lavender tube has no gel; B misstates the purpose, since mixing has nothing to do with the vacuum; D is the opposite of what an anticoagulant tube is for.

<!-- TAG: d3 -->

**Q51.** Using the counts commonly published by tube makers and U.S. laboratories, how many gentle inversions does a lavender K2EDTA tube receive?

A. 2
B. 3 to 4
C. 5
D. 8 to 10

### Answer key
**Q51: D** — Correct: the commonly published count for EDTA tubes is 8 to 10 gentle inversions; other guides use one count for every tube, such as 6 to 8, so follow the tube maker and your facility [VERIFY: tube maker's order-of-draw sheet + Quest Specimen Collection Tubes + Conway Medical Center LAB-SPC-04.02 + figures/SOURCES.md conflict C3]. Why not the others: A is too few turns to mix an anticoagulant through the blood; B is the commonly published count for the citrate tube; C is the commonly published count for the gold and plastic red serum tubes.

<!-- TAG: d3 -->

**Q52.** To save time, a phlebotomist shakes each additive tube hard instead of inverting it. What can this cause?

A. Red cells may break, hemolyzing the specimen
B. The additive may be pushed back out through the stopper
C. The tube may draw extra blood after it is removed
D. The specimen may fail to mix with its additive at all

### Answer key
**Q52: A** — Correct: rough mixing can damage red cells, so tubes are inverted gently and never shaken [VERIFY: Akron Children's, preventing hemolysis + WHO 2010, 1.1.1 + Downstate VEN-2, step 15]. Why not the others: B invents a leak, since a sealed stopper holds the additive in; C is impossible, since a tube off the needle cannot draw blood; D is wrong, since shaking does mix the blood, but harms the cells.

<!-- TAG: d3 -->

**Q53.** When is an evacuated additive tube properly filled?

A. When its vacuum is spent and the blood has reached the line marked on the label
B. When the blood reaches about halfway and the flow slows
C. After a fixed count of 10 seconds on the needle
D. As soon as blood first appears in the tube

### Answer key
**Q53: A** — Correct: each tube is left on until its vacuum is exhausted, which brings the blood to the fill line and gives the right blood-to-additive ratio [VERIFY: VCU Order of Draw 2025, "Allow vacuum to be completely exhausted" + CaroMont, specimen collection + TMH Laboratory Services Manual, Appendix B]. Why not the others: B underfills the tube and upsets the ratio; C replaces the fill line with a timer, which cannot account for flow from vein to vein; D removes the tube almost empty.

<!-- TAG: d3 -->

### Practice set: checking your equipment (Q54-Q58)

**Q54.** While stocking a tray, a phlebotomist finds tubes whose expiration date passed last month. Why should they not be used?

A. Expired tubes may crack in the centrifuge and leak their contents
B. The labels on expired tubes can no longer be printed on cleanly
C. Expired tubes contain twice the usual additive
D. Their vacuum may be weak and their additive may not work

### Answer key
**Q54: D** — Correct: past its date, a tube may have lost vacuum and so underfill, and its additive may not perform, which can give wrong results [VERIFY: CaroMont, common error 4 + Downstate VEN-2, step 16 note + StatPearls Phlebotomy NBK574569, Equipment]. Why not the others: A invents a breakage problem the guidance does not name; B misstates the concern, which is the tube's contents, not its label; C is false, since the amount of additive does not grow over time.

<!-- TAG: d3 -->

**Q55.** A phlebotomist is setting up a tray before a draw that includes blood cultures. Which check belongs in the setup?

A. Confirming that the tubes in the tray all share one cap color
B. Warming the tubes in a pocket before use
C. Checking the expiration dates on the tubes and bottles on the tray
D. Removing each stopper to look inside the tube

### Answer key
**Q55: C** — Correct: the dates on tubes and culture bottles are checked before blood is drawn, and anything expired is replaced [VERIFY: Downstate VEN-2, supplies note]. Why not the others: A makes no sense, since different tests need different tubes; B invents a warming step that no procedure calls for; D releases the vacuum the tube needs to fill [VERIFY: WHO 2010, 2.2.3 step 7].

<!-- TAG: d3 -->

**Q56.** During one morning, several tubes from the same box fail to draw any blood even though the needle is well placed. What should the phlebotomist do?

A. Keep using the box, since one tube in three still works
B. Remove the stoppers so the tubes fill by gravity
C. Stop using that box and report it to the supervisor
D. Return the box to stock for another phlebotomist to try

### Answer key
**Q56: C** — Correct: repeated failures from one box point to lost vacuum or a defect, so the box is taken out of use and the supervisor is told [VERIFY: Downstate VEN-2, supplies note + Akron Children's, if blood does not flow]. Why not the others: A keeps sticking patients with tubes known to fail; B destroys the vacuum and opens the specimen [VERIFY: WHO 2010, 2.2.3 step 7]; D passes the defect to a coworker and to their patients.

<!-- TAG: d3 -->

**Q57.** A light blue sodium citrate tube for a PT/INR is clearly underfilled. What is the right course?

A. Top it up with blood from the lavender tube drawn at the same time
B. Add sterile saline until the level comes up to the fill line marked
C. Send it as it is, with a note that the tube is short
D. Recollect the specimen in a new tube of the same kind, filled to its line

### Answer key
**Q57: D** — Correct: an underfilled citrate tube cannot give a valid coagulation result, so the specimen is recollected [VERIFY: CaroMont, common errors 1 and 6 + ARUP Hemostasis Specimen Collection, step 3]. Why not the others: A pours EDTA blood into the coagulation tube, mixing two additives [VERIFY: Downstate VEN-2, step 16 note]; B dilutes the specimen and still leaves the ratio wrong; C sends a specimen whose ratio is already known to be wrong.

<!-- TAG: d3 -->

**Q58.** A tube's stopper was pulled off and pushed back on before the draw. What problem will this tube have?

A. Its vacuum is gone, so it will not draw its full volume
B. Its additive will have hardened into a gel on the wall
C. Its label will no longer match its cap color
D. It will fill faster, since the air inside helps the flow

### Answer key
**Q58: A** — Correct: removing the stopper lets air in and releases the vacuum, so the tube will not fill as designed [VERIFY: WHO 2010, 2.2.3 step 7 + Nationwide Children's, syringe step k]. Why not the others: B invents a chemical change that opening a tube does not cause; C confuses the problem, since the label and cap are unchanged; D is backward, since with no vacuum the tube fills poorly or not at all.

<!-- TAG: d3 -->

:::
