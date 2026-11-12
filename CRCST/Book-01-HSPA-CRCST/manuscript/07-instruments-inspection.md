<!-- drafting-notes
Chapter 7, section s3, 54 items, outline 3.I.A-3.III.D. Drafted 2026-11-03 per WRITER-BRIEF.md.
Every VERIFY names a file in tools/refcache/. New sources this chapter (tools/refcache/_pending/07-instruments-inspection.json):
ecfr_21cfr878_4800 (manual surgical instruments), ecfr_21cfr878_4400 (electrosurgical device), ecfr_29cfr1910_22
(walking-working surfaces), fda_electrosurgical_guidance (FDA 510(k) guidance for electrosurgical devices, 2020, labeling
warnings on insulation inspection). All plain scripted fetches; no bot check met.
No cached tier-1 source gives a sharpness-test material, a ratchet-test method, a lighting level, a magnification power or
a lubricant dilution, so those are taught as "the method the IFU names" and no item is keyed on a specific test material
or setting. Calculation items use only givens in their own stems. Figure F5 is marked by a FIGURE comment only (drawn by
the figure task). No fictional names; roles only.
-->

# Chapter 7: Surgical Instruments: Identification, Inspection and Care

Every instrument that reaches a surgeon passed across a prep table first. That table is where a technician catches the speck of dried blood in a hinge, the scissors that chew instead of cut, and the laparoscopic grasper whose coating has a pinhole that could burn a patient. Decontamination gets an instrument clean; inspection proves it, and proves it still works.

This chapter covers the safety habits and equipment of the preparation and packaging area, how to set up an inspection station, how to name the instruments and their parts, and the checks every item gets before it goes into a set: cleanliness, function, damage and lubrication. The exam tests what a central service technician should know about each of these steps. In practice, the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern each step.

## Staying safe in the prep and pack area (3.I.A) {#ch07-area-safety}

The prep and pack area feels calmer than the decontamination room, but it has its own hazards: hot items, wet floors, sharp edges and crowded aisles.

**Hot trays and carts.** Items that have just come out of a steam sterilizer, or out of a heated drying cycle, can burn the hands. CDC's disinfection and sterilization guideline tells staff to let steam- or heat-sterilized items cool before anyone handles them. [VERIFY: cdc_ds_summary_recommendations (14.b, cool steam- or heat-sterilized items before handling)] Give a loaded cart the cooling time your procedure and the sterilizer's IFU call for, and warn coworkers before you move one past them.

**Wet floors.** Water travels: drips from drying cabinets, condensation from carts, a spilled rinse bottle. OSHA's walking-working surfaces rule, 29 CFR 1910.22, requires workroom floors to be kept clean and, as far as feasible, dry. [VERIFY: ecfr_29cfr1910_22 ((a)(2) floor of each workroom clean and dry)] Where a process keeps a floor wet, the employer must keep drainage working and provide dry places to stand, such as mats or platforms. [VERIFY: ecfr_29cfr1910_22 ((a)(2) dry standing places, mats, platforms)] The same paragraph set requires walking surfaces to be free of hazards such as spills, leaks and sharp or protruding objects. [VERIFY: ecfr_29cfr1910_22 ((a)(3) sharp or protruding objects, leaks, spills)] In practice: make a spill safe right away, get it cleaned up, and report the leak that caused it.

**Sharps.** Clean scissors, scalpel handles, skin hooks and trocars cut just as well as dirty ones. Carry sharp items with points and edges turned away from your body, and never feel blindly through a basket for a small sharp item; lift the basket contents out where you can see them. For contaminated reusable sharps the rule is written into federal law: OSHA's standard on bloodborne pathogens (29 CFR 1910.1030) forbids storing or processing them in a way that makes a worker reach by hand into the container that holds them. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(E) reusable sharps, no reaching by hand)] CDC adds that staff should retrieve such items with an engineering control such as forceps rather than gloved fingers. [VERIFY: cdc_ds_sterilizing_practices (Cleaning: use forceps to retrieve reusable sharps)] Possibly contaminated broken glass does not get picked up by hand; OSHA requires it to be gathered with a tool (a dustpan and brush, tongs or forceps). [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(D) broken glassware, mechanical means)]

### Practice set: safety in the prep and pack area (Q1-Q6)

**Q1.** A cart of wrapped trays has just been pulled from a steam sterilizer. A busy coworker asks a technician to start moving the trays to the storage shelves right away. What should the technician do?

A. Move them now, since warm trays stay sterile longer than cool ones
B. Mist the trays with water so they reach room temperature faster
C. Wrap each tray in a towel and carry it to the shelves immediately
D. Let the trays cool as the procedure directs first

### Answer key
**Q1: D** — Correct: CDC directs that steam- or heat-sterilized items cool before they are handled, which protects hands from burns and the packs from damage. [VERIFY: cdc_ds_summary_recommendations (14.b, cool before handling)] Why not the others: A invents a link between warmth and sterility and ignores the burn risk; B wets the packs, and moisture on a sterile package is a contamination problem; C still handles hot items before they have cooled.

<!-- TAG: s3 | OUTLINE: 3.I.A | TEACH: ch07-area-safety -->

**Q2.** Water is dripping from a drying cabinet and pooling on the floor beside a packing table. What is the best response?

A. Keep assembling and mention the drip at the end of the shift
B. Step around the water, because it is clean and not a body fluid
C. Drop a towel over the puddle and go back to the set
D. Make the spot safe, get it cleaned up and report the leak

### Answer key
**Q2: D** — Correct: OSHA requires workroom floors to be kept clean and as dry as feasible and walking surfaces to be free of leaks and spills, so the hazard is handled now and the source is reported. [VERIFY: ecfr_29cfr1910_22 ((a)(2) and (a)(3))] Why not the others: A leaves a slip hazard in place for hours; B confuses an infection risk with a fall risk, and clean water still causes falls; C hides the puddle without drying it or fixing the leak.

<!-- TAG: s3 | OUTLINE: 3.I.A | TEACH: ch07-area-safety -->

**Q3.** Which practice does OSHA's bloodborne pathogens standard require for contaminated reusable sharps?

A. Handling them so no one has to reach by hand into their container
B. Rinsing them under running water before sorting them by hand
C. Recapping sharp points with a gloved hand before transport
D. Storing them loose in a tray so they are easy to see and grab

### Answer key
**Q3: A** — Correct: 29 CFR 1910.1030 forbids storing or processing contaminated reusable sharps in a way that requires a worker to reach by hand into their container. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(E))] Why not the others: B still has the worker sorting sharps by hand; C puts a gloved hand right at the point, and gloves do not stop punctures; D invites grabbing by hand, the exact action the rule targets.

<!-- TAG: s3 | OUTLINE: 3.I.A | TEACH: ch07-area-safety -->

**Q4.** A glass container that may be contaminated breaks on the floor near a workstation. How should the pieces be picked up?

A. Gather the large pieces with double gloves, then wipe up the rest
B. Push the pieces under the counter to deal with after the rush
C. Blot the area with a damp towel and lift the glass inside the towel
D. Gather it with tools such as tongs or a dustpan and brush

### Answer key
**Q4: D** — Correct: OSHA bars picking up possibly contaminated broken glass by hand and calls for a tool, for example tongs, forceps or a dustpan with a brush. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(D))] Why not the others: A still picks glass up by hand, and extra gloves do not stop a cut; B leaves a sharps hazard where others walk and clean; C presses the hand onto the glass through a thin towel.

<!-- TAG: s3 | OUTLINE: 3.I.A | TEACH: ch07-area-safety -->

**Q5.** A full case cart is parked in the main aisle of the prep area with a metal bracket sticking out at shin height. Which problem does OSHA's walking-working surfaces rule point to?

A. The cart has been left in the aisle longer than one hour
B. The cart should have been placed in the sterile storage room
C. The cart is too heavy for the floor to support safely
D. Walking surfaces must be kept clear of protruding objects

### Answer key
**Q5: D** — Correct: 29 CFR 1910.22 lists sharp or protruding objects among the hazards walking-working surfaces must be kept free of. [VERIFY: ecfr_29cfr1910_22 ((a)(3) sharp or protruding objects)] Why not the others: A invents a time limit the rule does not contain; B moves the problem without addressing the hazard and puts a case cart in the wrong area; C raises floor loading, which the stem gives no reason to doubt.

<!-- TAG: s3 | OUTLINE: 3.I.A | TEACH: ch07-area-safety -->

**Q6.** In one workroom a cleaning process keeps part of the floor wet all day. What does OSHA expect the employer to provide there?

A. A sign at the door and nothing further, because the water is expected
B. Working drainage and dry places to stand, such as mats
C. Shoe covers for staff, replaced at the end of each shift
D. A rule that staff mop the floor once after the evening shift

### Answer key
**Q6: B** — Correct: where wet processes are used, OSHA wants drainage kept working and, where it can be done, raised or dry spots to stand on, for example mats or platforms. [VERIFY: ecfr_29cfr1910_22 ((a)(2) drainage and dry standing places)] Why not the others: A treats a warning sign as a substitute for the controls the rule names; C protects shoes but does nothing about the slip hazard; D leaves the floor wet through the entire shift.

<!-- TAG: s3 | OUTLINE: 3.I.A | TEACH: ch07-area-safety -->

## Operating prep-area equipment (3.I.B) {#ch07-equipment}

Three kinds of equipment show up again and again at the prep table, and each needs training before you run it. Read the unit's IFU, use the settings it gives, and take any unit that fails its checks out of service and report it. Do not use a heat sealer, tester or light source with a frayed cord, a cracked housing or a fault light, and do not try to repair one yourself; tag it and route it to the repair path your department uses.

**Heat sealers** close peel pouches by pressing the seal area between heated jaws. The jaws are hot enough to burn, so keep fingers clear and let the unit's own guard or platen do the work. Use the temperature and dwell settings the sealer's IFU and the pouch manufacturer give; never raise them just to "make sure." CDC lists heat-sealed and self-sealed pouches among the accepted ways to package instruments. [VERIFY: cdc_ds_sterilizing_practices (Packaging: self-sealed or heat-sealed plastic and paper pouches)]

**Insulation testers** check the plastic coating on insulated electrosurgical instruments, such as monopolar laparoscopic graspers and scissors. An electrosurgical device uses high-frequency electrical current to remove tissue and control bleeding. [VERIFY: ecfr_21cfr878_4400 ((a) identification, high-frequency electrical current)] If the insulation along the shaft has a crack or pinhole, current can leak out where the surgeon cannot see it. FDA's guidance for electrosurgical devices tells manufacturers to warn users to inspect instruments, especially the insulation of laparoscopic instruments, either by a magnified visual check or with a high-voltage tester, because insulation failures can burn the patient or the operator. [VERIFY: fda_electrosurgical_guidance (Labeling warnings e., inspect insulation)] For reusable instruments it adds a warning that looking alone may not be enough to confirm the insulation is intact. [VERIFY: fda_electrosurgical_guidance (Labeling warnings j., visual inspection alone may not be sufficient)] A tester applies high voltage, so run it exactly as trained and as its IFU directs.

**Lighted magnifiers and scope inspection cameras** help you see what the unaided eye misses. FDA expects device reprocessing instructions to include visual inspection, which may use magnification and good lighting. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, magnification and adequate lighting)] Some departments also use a borescope, a slim lighted camera that can be passed into a channel, when the IFU or policy calls for one.

### Practice set: prep-area equipment (Q7-Q12)

**Q7.** Which two methods does FDA's electrosurgical device guidance name for checking the insulation on laparoscopic instruments?

A. An ultrasonic cycle followed by a long rinse of the shaft
B. Visual inspection under magnification or a high-voltage tester
C. A water-immersion leak test with the instrument held under pressure
D. Bending the shaft gently and listening for cracks in the coating

### Answer key
**Q7: B** — Correct: FDA's guidance has manufacturers warn users to check insulation by looking at it magnified or by running a high-voltage insulation tester on it. [VERIFY: fda_electrosurgical_guidance (Labeling warnings e.)] Why not the others: A is a cleaning step and tests nothing about the coating; C describes a leak test for sealed flexible endoscopes, not insulation; D stresses the coating and could cause the damage it claims to find.

<!-- TAG: s3 | OUTLINE: 3.I.B | TEACH: ch07-equipment -->

**Q8.** While setting up for the day, a technician notices that the power cord on the heat sealer is frayed near the plug. What should the technician do?

A. Wrap the frayed spot with tape and use the sealer carefully
B. Use the sealer until the pouch backlog is finished, then report it
C. Ask a coworker to hold the cord still while the pouches are sealed
D. Stop using it, tag it out of service and report it per policy

### Answer key
**Q8: D** — Correct: equipment that is damaged comes out of service, is tagged and is reported through the department's repair path, which matches CDC's direction to repair or discard equipment that no longer works as intended. [VERIFY: cdc_ds_summary_recommendations (2.f, discard or repair equipment)] Why not the others: A is an improvised repair that leaves a shock hazard in use; B keeps a known hazard running; C puts a second person's hands near the damaged cord.

<!-- FACT-CHECK: damaged prep equipment is tagged out of service and reported per policy | cdc_ds_summary_recommendations 2.f (discard or repair equipment that no longer functions as intended) -->
<!-- TAG: s3 | OUTLINE: 3.I.B | TEACH: ch07-equipment -->

**Q9.** A reusable insulated laparoscopic grasper looks perfect under a lighted magnifier. Why might the department's procedure still call for the insulation tester?

A. The tester also sterilizes the shaft while it runs
B. Looking alone may miss an insulation breach on a reusable instrument
C. Magnifiers are approved for metal parts but not for plastic coatings
D. The tester replaces the need to check the jaws and hinge

### Answer key
**Q9: B** — Correct: FDA's guidance warns that for reusable instruments, visual inspection alone may not be enough to confirm the insulation is intact. [VERIFY: fda_electrosurgical_guidance (Labeling warnings j.)] Why not the others: A credits the tester with a sterilizing effect it does not have; C invents a rule against magnifying coatings, when FDA names magnification as one inspection method; D drops the jaw and hinge checks that every hinged instrument still needs.

<!-- TAG: s3 | OUTLINE: 3.I.B | TEACH: ch07-equipment -->

**Q10.** An OR nurse asks why central service tests the coating on monopolar laparoscopic instruments. Which explanation is accurate?

A. A coating breach lets high-frequency current burn the patient or user
B. The coating holds the instrument's lubricant, which runs out when it cracks
C. The coating is cosmetic, and testing it keeps sets looking uniform
D. A cracked coating makes the instrument too heavy for its tray

### Answer key
**Q10: A** — Correct: an electrosurgical device uses high-frequency current to cut tissue and control bleeding, and FDA notes that insulation failures may burn the patient or the operator. [VERIFY: ecfr_21cfr878_4400 ((a) identification)] [VERIFY: fda_electrosurgical_guidance (Labeling warnings e.)] Why not the others: B confuses insulation with lubrication, which is applied to moving joints; C treats a safety barrier as decoration; D links a coating defect to weight, which it does not change.

<!-- TAG: s3 | OUTLINE: 3.I.B | TEACH: ch07-equipment -->

**Q11.** What is the purpose of a lighted magnifier or borescope at the inspection station?

A. To dry instruments faster under the heat of the lamp
B. To see soil or damage that the unaided eye can miss
C. To read the expiration date printed on each instrument
D. To confirm that the instrument is sterile before packaging

### Answer key
**Q11: B** — Correct: FDA expects inspection instructions to include visual inspection, which may use magnification and good lighting, because small soil and early damage are easy to overlook. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection)] Why not the others: A uses an inspection light as a dryer, which it is not designed to be; C assumes reusable instruments carry expiration dates, which they do not; D confuses inspection with sterilization, which happens later and cannot be seen.

<!-- TAG: s3 | OUTLINE: 3.I.B | TEACH: ch07-equipment -->

**Q12.** A newly hired technician is assigned to the heat sealer for the first time. What should come first?

A. Turn the temperature to its highest setting so every seal holds
B. Be trained on the unit and review its IFU before sealing any pouch
C. Copy the settings used on a different sealer model in another room
D. Seal a pouch holding instruments and inspect it afterward

### Answer key
**Q12: B** — Correct: equipment is run as trained and as its IFU directs, including the temperature and dwell settings the sealer and pouch manufacturers give. Why not the others: A can scorch or weaken the seal and ignores the IFU; C assumes two models share settings, which the IFU must confirm; D practices on a real package before the operator knows how to run the unit.

<!-- FACT-CHECK: heat sealers run as trained at IFU settings | fda_reprocessing_guidance_pdf (users follow the device labeling); cdc_ds_sterilizing_practices (heat-sealed pouches) -->
<!-- TAG: s3 | OUTLINE: 3.I.B | TEACH: ch07-equipment -->

## Stocking the workstation (3.II.A) {#ch07-supplies}

Set up before you start a set. Walking away from a half-built tray to hunt for supplies invites mistakes, missing items and mix-ups. A typical prep station keeps:

- **Chemical indicators and integrators** for inside each package. CDC tells departments to monitor each load with mechanical indicators (time, temperature, pressure) and with chemical indicators inside and outside packages, and it adds that an external indicator is not needed when the internal one can be seen from outside. [VERIFY: cdc_ds_summary_recommendations (monitor each load; internal visible, external not needed)] Chapter 8 covers indicator classes and placement.
- **Tip protectors** to guard delicate tips and sharp points. Use only protectors made for the sterilization method in use, as their IFU states; a protector that blocks the sterilant defeats the purpose.
- **Tray liners** and other protective inserts that cushion instruments and keep them from shifting. CDC notes that heavy items should be placed so they do not damage delicate ones. [VERIFY: cdc_ds_sterilizing_practices (Packaging: heavy items positioned not to damage delicate items)]
- **Indicator tape, labels and count sheets** for closing and documenting each package.
- **The lubricant** your department approved for the instruments you process (see the lubrication section below).

Check each supply before you use it: the right product for the cycle, the package intact, the date on it current, and storage that matches the manufacturer's directions. Storage matters because a badly stored test product can give a misleading result; CDC lists improper storage among the causes of false-positive biological indicators. [VERIFY: cdc_ds_sterilizing_practices (False-positive BIs: improper storage)] Supplies that belong at the decontamination sink, such as enzymatic detergent, cleaning brushes and heavy household-type utility gloves, stay there. [VERIFY: cdc_ds_sterilizing_practices (Cleaning: household-cleaning-type rubber or plastic gloves in decontamination)]

### Practice set: supplies for inspection and assembly (Q13-Q17)

**Q13.** According to CDC, when is an external chemical indicator not needed on a package?

A. When the package is going to a high-volume operating room
B. When the load also contains a biological indicator
C. When the internal indicator is visible from outside
D. When the package was assembled by a certified technician

### Answer key
**Q13: C** — Correct: CDC calls for internal and external chemical indicators but notes that an external indicator is not needed when the internal indicator is visible. [VERIFY: cdc_ds_summary_recommendations (internal visible, external not needed)] Why not the others: A ties indicator use to the destination, which does not affect indicator use; B swaps one monitoring tool for another, but a BI in the load does not show whether this package was exposed; D makes the indicator depend on who packed the set rather than on what can be seen.

<!-- TAG: s3 | OUTLINE: 3.II.A | TEACH: ch07-supplies -->

**Q14.** Why does a prep station keep tip protectors that are made for the sterilization method in use?

A. They let the technician skip inspecting the tips of the instrument
B. They guard delicate tips and points without blocking the sterilant
C. They replace the internal chemical indicator in small sets
D. They keep the instrument lubricated during the sterilization cycle

### Answer key
**Q14: B** — Correct: tip protectors cushion fragile tips and sharp points, and a protector not made for the method could keep the sterilant from reaching the tip, so the IFU decides which one is used. Why not the others: A treats protection as a substitute for inspection, which still comes first; C confuses a protective sleeve with a process indicator; D gives the protector a lubricating job it does not have.

<!-- FACT-CHECK: tip protectors must suit the sterilization method (sterilant contact) | cdc_ds_sterilizing_practices (packaging must allow sterilant to penetrate) -->
<!-- TAG: s3 | OUTLINE: 3.II.A | TEACH: ch07-supplies -->

**Q15.** A box of biological indicators has been kept on a shelf above a hot sterilizer instead of where its label directs. Why does that matter?

A. The box will be too warm to open safely for a few hours
B. The indicators will cost more to replace if they are opened
C. Improper storage can make the indicators give false results
D. Heat makes the indicators fit poorly inside the test pack

### Answer key
**Q15: C** — Correct: CDC lists improper storage among the causes of faulty, false-positive biological indicators, so indicators are stored the way their label says. [VERIFY: cdc_ds_sterilizing_practices (false-positive BIs: improper storage)] Why not the others: A sees a burn issue when the real problem is a misleading test; B turns a quality concern into a cost concern; D invents a size change that has nothing to do with test accuracy.

<!-- TAG: s3 | OUTLINE: 3.II.A | TEACH: ch07-supplies -->

**Q16.** Which supply belongs at an inspection and assembly station rather than at the decontamination sink?

A. Enzymatic detergent concentrate for soaking
B. Brushes sized for instrument channels
C. Heavy household-type utility gloves
D. Sterilization-compatible tray liners

### Answer key
**Q16: D** — Correct: tray liners protect instruments inside a set during packaging, so they are stocked where sets are built. [VERIFY: cdc_ds_sterilizing_practices (Packaging: heavy items positioned not to damage delicate items)] Why not the others: A is a cleaning chemistry used at the sink; B are cleaning tools for removing soil in decontamination; C are the heavy gloves CDC describes for handling contaminated instruments in decontamination.

<!-- TAG: s3 | OUTLINE: 3.II.A | TEACH: ch07-supplies -->

**Q17.** While setting up, a technician finds that a box of internal chemical indicators is past the date printed on it. What should the technician do?

A. Use them, because indicators keep working past the printed date
B. Use them for small sets and save the newer box for large trays
C. Set them aside per policy and use indicators that are in date
D. Double the number of expired indicators in each set to make up for it

### Answer key
**Q17: C** — Correct: supplies are checked before use, and an out-of-date indicator is removed and replaced with one that is in date, as the manufacturer and department policy direct. Why not the others: A assumes performance past the date the manufacturer stands behind; B still relies on a product that may not respond correctly; D multiplies an unreliable result instead of fixing it.

<!-- FACT-CHECK: expired indicators are not used; replace per manufacturer date and policy | hedged principle; no tier-1 page states indicator expiration handling -->
<!-- TAG: s3 | OUTLINE: 3.II.A | TEACH: ch07-supplies -->

## Preparing the work area (3.II.B) {#ch07-work-area}

CDC describes the packaging area as the place for inspecting, assembling and packaging material that is clean but not yet sterile. [VERIFY: cdc_ds_sterilizing_practices (packaging area: clean, but not sterile, material)] Everything about the work area follows from that: keep it clean enough that it does not add soil back onto clean items, and bright enough that you can see what you are inspecting.

**Clean surfaces.** CDC's environmental guideline asks that housekeeping surfaces such as floors and tabletops be kept visibly clean on a regular schedule, with spills cleaned up promptly. [VERIFY: cdc_env_recommendations (E.I. keep housekeeping surfaces visibly clean, clean spills promptly)] When it is unclear whether soil on such a surface in a patient-care area is blood or body fluid rather than ordinary dust, it describes a one-step process using an EPA-registered hospital disinfectant/detergent. [VERIFY: cdc_env_recommendations (E.I. one-step process when nature of soil is uncertain)] Your department's schedule and products apply in the SP department. If a surface ever becomes contaminated with blood, OSHA requires it to be decontaminated with an appropriate disinfectant right away or as soon as feasible, and again when the shift ends if it could have been soiled after its last cleaning. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(A) decontaminate work surfaces)] Blood on a prep table also means an instrument arrived dirty, so find the item and send it back.

**Lighting and magnification.** FDA's reprocessing guidance expects inspection to include magnification and adequate lighting where needed. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection)] Your department sets the lighting level and the magnifier type; if a light fails, report it and move to a fully lit station rather than inspecting in shadow.

**Order.** Keep the station uncluttered: one set at a time, its count sheet beside it, the supplies within reach and nothing personal on the table.

### Practice set: preparing the work area (Q18-Q23)

**Q18.** How does CDC describe the material handled in the packaging area?

A. Sterile items waiting to be placed on storage shelves
B. Clean, not yet sterile items being inspected and packed
C. Contaminated items waiting for their first rinse at the sink
D. Single-use items being returned to the vendor for credit

### Answer key
**Q18: B** — Correct: CDC describes the packaging area as the place where clean items that are not yet sterile get inspected, assembled and packaged. [VERIFY: cdc_ds_sterilizing_practices (packaging area)] Why not the others: A describes sterile storage, which comes after sterilization; C describes decontamination; D describes a supply or returns function, not the packaging area.

<!-- TAG: s3 | OUTLINE: 3.II.B | TEACH: ch07-work-area -->

**Q19.** Why does FDA expect device inspection instructions to mention magnification and adequate lighting?

A. Bright light helps instruments dry before they are packaged
B. Small soil and early damage are easy to miss without them
C. Magnified inspection replaces the need for a cleaning step
D. Lighting standards are what decide an instrument's sterility

### Answer key
**Q19: B** — Correct: FDA's guidance says visual inspection may include magnification and adequate lighting, because tiny residue and early wear are hard to see at a glance. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection)] Why not the others: A gives a light a drying job; C reverses the order, since inspection checks cleaning and never replaces it; D confuses seeing an item with sterilizing it.

<!-- TAG: s3 | OUTLINE: 3.II.B | TEACH: ch07-work-area -->

**Q20.** A tabletop in a patient-care area is soiled, and no one can tell whether the soil is dust or dried body fluid. What does CDC's environmental guideline describe for this case?

A. A one-step EPA-registered hospital disinfectant/detergent process
B. A dry cloth wipe at the start of each day without any chemical product
C. A liquid chemical sterilant left on the surface overnight to soak
D. Plain tap water applied with a sponge reused from the day before

### Answer key
**Q20: A** — Correct: when the nature of the soil on a patient-care housekeeping surface is uncertain, CDC describes a one-step process with an EPA-registered hospital disinfectant/detergent. [VERIFY: cdc_env_recommendations (E.I. one-step process when nature of soil is uncertain)] Why not the others: B spreads dust without cleaning or disinfecting; C applies a sterilant to a surface that does not need one; D uses no detergent or disinfectant and a sponge that can carry germs.

<!-- TAG: s3 | OUTLINE: 3.II.B | TEACH: ch07-work-area -->

**Q21.** A technician finds a smear of what appears to be dried blood on the prep table. What should happen?

A. Keep packing and let housekeeping wipe it after the last case
B. Cover the smear with a clean towel and keep assembling
C. Wipe it with a dry gauze pad and continue with the set
D. Decontaminate the surface promptly and trace the dirty item back

### Answer key
**Q21: D** — Correct: under OSHA's rule a soiled work surface gets a suitable disinfectant right away or as soon as it can be done, and blood on a prep table means an item needs to go back to decontamination. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(A))] Why not the others: A leaves contamination under clean items for hours; B hides the smear without removing it; C wipes without a disinfectant and ignores the item that carried the blood in.

<!-- TAG: s3 | OUTLINE: 3.II.B | TEACH: ch07-work-area -->

**Q22.** One of the two lights over an inspection station has burned out. What is the best response?

A. Inspect closer to the lamp that still works and keep going
B. Use a phone flashlight held in one hand during inspection
C. Report it and work at a fully lit station for now
D. Skip magnified checks until the light is replaced

### Answer key
**Q22: C** — Correct: adequate lighting is part of visual inspection, so the fault is reported and work moves to a station with full lighting. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, adequate lighting)] Why not the others: A accepts dim light for inspection; B leaves one hand to inspect and brings a personal device to the clean table; D drops a check the inspection depends on.

<!-- FACT-CHECK: report failed station lighting and move to a lit station | fda_reprocessing_guidance_pdf H. (adequate lighting) -->
<!-- TAG: s3 | OUTLINE: 3.II.B | TEACH: ch07-work-area -->

**Q23.** Under OSHA's bloodborne pathogens standard, which of these situations calls for decontaminating a work surface?

A. At shift end, if it may have been soiled since its last cleaning
B. At the start of each month, whether or not the surface was soiled
C. Whenever a different supervisor comes on duty in the department
D. Each time a delivery of new packaging supplies reaches the station

### Answer key
**Q23: A** — Correct: OSHA lists three triggers for decontaminating a work surface: after procedures, soon after obvious soiling, and when a shift ends if the surface could have been soiled after it was last cleaned. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(A))] Why not the others: B sets a monthly schedule the rule does not use; C ties cleaning to staffing rather than to contamination; D links it to a delivery that does not contaminate anything.

<!-- TAG: s3 | OUTLINE: 3.II.B | TEACH: ch07-work-area -->

## Naming instruments and their parts (3.III.B, 3.III.C) {#ch07-instrument-anatomy}

You cannot inspect a part you cannot name, and you cannot report a defect clearly without the right words. Under 21 CFR 878.4800, FDA puts nonpowered hand-held surgical instruments meant for general surgery in Class I. [VERIFY: ecfr_21cfr878_4800 ((a) identification; (b) Class I)] The regulation's list reads like a central service catalog: clamps, curettes, dissectors, elevators, forceps, hemostats, osteotomes, rasps, retractors, scalpel handles and more. [VERIFY: ecfr_21cfr878_4800 ((a) device list)]

**Families by job.** Sorting instruments by what they do makes them easier to recognize.

- **Cutting and dissecting:** scissors, scalpel handles (the blade is single-use), osteotomes (chisel-like bone cutters), curettes (scoop-shaped scrapers) and rasps (filing tools for bone).
- **Grasping and holding:** forceps of many styles, and needle holders that grip a suture needle.
- **Clamping:** hemostats and other clamps that close on tissue or vessels.
- **Retracting and exposing:** retractors that hold an incision or tissue open, and elevators that lift tissue away from bone.

**Word parts help.** Instrument names are built from the same word parts as medical terms. *Hem-* means blood and the ending *-stasis* means unchanging or level; a hemostat is named for stopping the flow of blood. *Osteo-* means bone and *-tomy* means cutting, which is why an osteotome is a bone-cutting tool. *Arthro-* means joint and *-scope* means an instrument for examining, so an arthroscope examines a joint. [VERIFY: medlineplus_word_parts_a (hem-, -stasis, osteo-, -tomy, arthr-, -scope)]

**Anatomy of a ring-handled instrument.** Hemostats, needle holders and many scissors share one layout. From the user's hand outward:

1. **Finger rings**, which the user's thumb and finger pass through.
2. **Shanks**, the two arms between the rings and the joint.
3. **Ratchet**, interlocking teeth on the shanks near the rings that hold the jaws closed at a chosen tension.
4. **Box lock**, the joint where one half passes through the other and pivots; it traps soil easily and is a common place for cracks.
5. **Jaws**, the working end, often lined with **serrations** (grooves) that grip.
6. **Tips**, which should meet evenly when the jaws close.

Figure F5 labels these parts on a closed hemostat-style instrument.

![Figure F5. Parts of a ring-handled instrument: finger rings, shanks, ratchet, box lock, jaws, serrations and tips (schematic, not to scale).](../figures/src/f05-instrument-anatomy.svg "Figure F5"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: naming instruments and parts (Q24-Q30)

**Q24.** On a ring-handled instrument, what is the joint where one half passes through the other and pivots?

A. The ratchet
B. The shank
C. The box lock
D. The serration

### Answer key
**Q24: C** — Correct: the box lock is the joint where one half passes through the other and pivots, and it is a common place for trapped soil and cracks. Why not the others: A is the set of teeth near the rings that holds the jaws closed; B is the arm between the rings and the joint; D is the grooved gripping surface inside the jaws.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-instrument-anatomy -->

**Q25.** Which part of a hemostat holds the jaws closed at a chosen tension after the user lets go?

A. The finger rings
B. The tips
C. The box lock
D. The ratchet

### Answer key
**Q25: D** — Correct: the ratchet's interlocking teeth near the rings hold the jaws closed at the tension the user sets. Why not the others: A is where the thumb and finger go and has no locking teeth; B is the far end of the jaws, which must meet evenly but does not lock; C is the pivot joint, not the locking mechanism.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-instrument-anatomy -->

**Q26.** Using word parts, what is an osteotome designed to do?

A. Examine the inside of a joint
B. Clamp a vessel to stop bleeding
C. Cut bone
D. Hold an incision open

### Answer key
**Q26: C** — Correct: *osteo-* means bone and *-tomy* means cutting, so an osteotome is a bone-cutting tool. [VERIFY: medlineplus_word_parts_a (osteo-; -tomy)] Why not the others: A describes an arthroscope (*arthro-* plus *-scope*); B describes a hemostat or clamp; D describes a retractor.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-instrument-anatomy -->

**Q27.** A new technician asks what a hemostat's name says about its use. Which answer fits the word parts?

A. It lifts tissue away from bone
B. It scrapes tissue from a cavity
C. It clamps to stop blood flow
D. It grips a suture needle

### Answer key
**Q27: C** — Correct: *hem-* is the blood word part and *-stasis* names an unchanging state; a hemostat is named for stopping the flow of blood by clamping. [VERIFY: medlineplus_word_parts_a (hem-; -stasis)] Why not the others: A describes an elevator; B describes a curette; D describes a needle holder.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-instrument-anatomy -->

**Q28.** Under 21 CFR 878.4800, which device class does FDA assign to general-use manual surgical instruments?

A. Class I
B. Class II
C. Class III
D. Not regulated as a medical device

### Answer key
**Q28: A** — Correct: 21 CFR 878.4800 puts these hand-held, nonpowered instruments in Class I (general controls). [VERIFY: ecfr_21cfr878_4800 ((b) Classification, Class I)] Why not the others: B is the class the same chapter gives electrosurgical cutting and coagulation devices; C is the highest-risk class, which this rule does not assign; D contradicts the rule, which classifies these instruments as devices.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-instrument-anatomy -->

**Q29.** A set label lists an arthroscope. Based on its word parts, what does this instrument do?

A. Cuts through cartilage
B. Examines the inside of a joint
C. Holds a joint open during repair
D. Measures the angle of a joint

### Answer key
**Q29: B** — Correct: *arthro-* means joint and *-scope* means an instrument for examining, so an arthroscope is used to look inside a joint. [VERIFY: medlineplus_word_parts_a (arthr-; -scope)] Why not the others: A would need a cutting root such as *-tomy*; C describes a retractor's job; D would call for *-meter*, the word part for a measuring device.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-instrument-anatomy -->

**Q30.** While sorting a set by function, a technician picks up an instrument designed to hold an incision open so the surgeon can see. What is it?

A. A curette
B. An osteotome
C. A hemostat
D. A retractor

### Answer key
**Q30: D** — Correct: a retractor holds tissue or an incision open to expose the surgical field. Why not the others: A is a scoop-shaped scraper; B is a chisel-like bone cutter; C is a clamp for vessels or tissue.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-instrument-anatomy -->

## Inspecting for cleanliness (3.III.A) {#ch07-clean-inspection}

Every item is inspected after cleaning and before it goes into a set. FDA expects a device's cleaning instructions to include visual inspection and to tell users that a device that is not visually clean at the end of cleaning goes back through the relevant cleaning steps or is safely disposed of. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, repeat cleaning or dispose)] At the prep table that means one thing: **soil found in prep goes back to decontamination.** Do not scrub, pick or wipe it off at the clean table, which would bring contamination into a clean area and skip the cleaning process the item needs.

**Why look so closely.** Instruments can look clean and still not be. CDC cites a study in which 91% of instruments were judged clean by eye, yet microscopic examination found residual debris on 84% of them. [VERIFY: cdc_ds_sterilizing_practices (91% visually clean; 84% residual debris)] Debris sat at the junctions between insulating sheaths and the working mechanisms of laparoscopic instruments and in the joints and grooves of forceps. [VERIFY: cdc_ds_sterilizing_practices (residual debris sites)] Soil matters because organic matter such as blood and serum can react with a germicide and leave less of it free to kill microbes [VERIFY: cdc_ds_efficacy_factors (organic matter interferes with germicides)], and residue can shield microorganisms from the sterilant.

**Where soil hides.** FDA lists design features that make cleaning hard, including hinges, rough surfaces such as jaws, ridges and grooves, crevices, O-rings, luer locks and the junctions of insulating sheaths. [VERIFY: fda_reprocessing_guidance_pdf (Appendix: features that make cleaning difficult)] On a ring-handled instrument, open it fully and look at the box lock, the serrations, the ratchet teeth and the tips. Look into lumens and through cannulated items as the IFU directs.

**What you are looking for.**

- **Organic matter:** blood, tissue, bone fragments or fat, often dull and brown in a joint or groove.
- **Bone cement:** hardened, glassy or chalky deposits on orthopedic instruments.
- **Adhesive:** sticky residue from tape or labels. Remove it only by a method the instrument's IFU allows; never scrape with a blade or an abrasive pad, which scratches the surface.
- **Stains and discoloration:** some are surface films, but FDA names corrosion, discoloration and pitting among signs of unacceptable deterioration. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, corrosion, discoloration, pitting)] Rust-colored spots that leave pits under magnification are damage, handled as the next sections describe.

### Practice set: inspecting for cleanliness (Q31-Q38)

**Q31.** Under a magnifier, a technician finds dried blood in the box lock of a needle holder at the prep table. What should happen next?

A. Send it back to decontamination to be cleaned again
B. Pick the soil out with a dental probe and continue assembly
C. Clean the spot with an alcohol wipe and set it in the tray
D. Leave it in the set, since sterilization will kill any germs

### Answer key
**Q31: A** — Correct: a device that is not visually clean after cleaning goes back through the cleaning steps, so soil found in prep returns to decontamination. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, repeat cleaning)] Why not the others: B brings soil into the clean area and does not reclean the joint; C only wipes the surface and cannot reach inside the box lock; D ignores that residue can shield microbes from the sterilant.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q32.** Why do departments use magnification rather than a quick look when they inspect instruments for cleanliness?

A. A CDC-cited study found debris on most instruments that looked clean
B. Magnification is required to read the serial number on each instrument
C. A quick look actually takes longer than inspecting under a magnifier
D. Magnified inspection removes the need for a lubrication step

### Answer key
**Q32: A** — Correct: CDC cites a study where 91% of instruments looked clean by eye but microscopy found residual debris on 84%, which is why close inspection matters. [VERIFY: cdc_ds_sterilizing_practices (91% visually clean; 84% residual debris)] Why not the others: B confuses identification with cleanliness inspection; C gets the time comparison backward; D links two unrelated steps.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q33.** On a reusable laparoscopic instrument, where did the CDC-cited study find residual debris?

A. On the smooth outer grip surface of the handle
B. Where the insulating sheath meets the working mechanism
C. On the printed identification marking near the hub of the shaft
D. On the plastic cap used to protect the tip during transport

### Answer key
**Q33: B** — Correct: the study found debris where laparoscopic instruments' insulating sheaths join the mechanisms that work them, as well as in the joints and grooves of forceps. [VERIFY: cdc_ds_sterilizing_practices (residual debris sites)] Why not the others: A names a smooth, easy-to-clean surface rather than a junction; C points to a marking, not a soil trap; D names a protective accessory, not part of the instrument.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q34.** A retractor arrives in prep with sticky tape residue along its handle. How should the technician handle it?

A. Scrape the residue off with a scalpel blade at the prep table
B. Scrub it away with an abrasive pad so the surface looks bright
C. Return it for removal by a method its IFU allows, then reinspect
D. Pack it as is, since adhesive does not count as soil

### Answer key
**Q34: C** — Correct: adhesive residue means the item is not clean, and it is removed only by a method the instrument's IFU allows before the item is inspected again. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, not visually clean: repeat cleaning)] Why not the others: A brings a blade to the surface and scratches it; B damages the finish that protects the metal; D ignores residue that can trap soil and block the sterilant.

<!-- FACT-CHECK: adhesive residue removed only by an IFU-allowed method; no scraping or abrasives | hedged to the IFU; fda_reprocessing_guidance_pdf H. -->
<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q35.** Which finding means an orthopedic instrument is not ready for assembly?

A. Hardened bone cement in the serrations of the jaws
B. The manufacturer's laser-etched marking on the shank
C. An intact identification band applied by the department
D. A matte finish the manufacturer applied to reduce glare

### Answer key
**Q35: A** — Correct: bone cement is residue, so an instrument carrying it is not clean and goes back for removal before assembly. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, not visually clean)] Why not the others: B is a permanent identification marking, not soil; C is an approved identification method in good condition; D is an intended surface finish, not a deposit.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q36.** According to FDA's reprocessing guidance, what should cleaning instructions tell a user to do if a device is not visually clean at the end of cleaning?

A. Send it on to sterilization, which will finish removing the soil
B. Soak it in disinfectant at the prep table until the soil softens
C. Repeat the relevant cleaning steps or dispose of it safely
D. Mark it as clean once a second technician has also looked at it

### Answer key
**Q36: C** — Correct: FDA's guidance says instructions should direct users to run a device that still looks soiled back through the relevant cleaning steps, or to discard it safely. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, repeat cleaning or dispose)] Why not the others: A expects sterilization to clean, which it cannot do reliably through soil; B brings a decontamination step into the clean area; D replaces recleaning with a second opinion.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q37.** Why does leftover blood or serum on an instrument matter even after a germicide is used?

A. Organic matter can react with a germicide and leave less of it active
B. Organic matter makes the instrument heavier than the tray allows
C. Organic matter changes the color of the chemical indicator in advance
D. Organic matter improves the germicide's contact with the surface

### Answer key
**Q37: A** — Correct: CDC explains that organic matter such as serum and blood can react with a germicide, forming a complex with less killing power and leaving less active germicide. [VERIFY: cdc_ds_efficacy_factors (organic matter)] Why not the others: B treats a film of soil as a weight problem; C invents an indicator effect; D reverses the effect, since soil blocks contact rather than improving it.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

**Q38.** During inspection a technician sees reddish-brown spots on a pair of scissors that do not come off with the approved cleaning method, and the magnifier shows small pits beneath them. How should this be treated?

A. As a cosmetic film that can be packed and safely ignored
B. As tape residue that needs a different cleaner
C. As corrosion damage that takes it out of service
D. As a normal mark left by the sterilizer's steam

### Answer key
**Q38: C** — Correct: FDA names corrosion, discoloration and pitting among signs of unacceptable deterioration, so the scissors are removed from service and reported. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, corrosion, pitting)] Why not the others: A ignores pitting, which shows the metal itself is damaged; B mistakes corrosion for adhesive; D treats damage as normal wear the process leaves.

<!-- TAG: s3 | OUTLINE: 3.III.A | TEACH: ch07-clean-inspection -->

## Testing function (3.III.B) {#ch07-function-testing}

A clean instrument that does not work is still a failed instrument. Test each item the way its IFU describes; the checks below are the common ones.

- **Hinged instruments:** open and close each one. The action should be smooth, not stiff or gritty. Look for cracks at the box lock.
- **Jaws and tips:** close the jaws and look at them against the light. The tips should meet evenly, without overlapping or gapping, and the serrations should mesh.
- **Ratchets:** close the instrument through its ratchet teeth. The ratchet should engage and hold the jaws closed, and it should release cleanly; if it springs open, the instrument fails.
- **Scissors and other cutting edges:** test sharpness with the test material and method the IFU names, checking that the blades cut cleanly along their working length. Nicks, burrs and chewing mean the item needs sharpening or replacement.
- **Needle holders:** the jaws should grip a needle without letting it rotate.
- **Insulated instruments:** inspect the coating under magnification and use the insulation tester as described earlier in this chapter.
- **Flexible endoscopes:** CDC recommends leak testing each flexible endoscope as part of every reprocessing cycle and removing any that fails from clinical use for repair. [VERIFY: cdc_ds_summary_recommendations (7.a, leak test each reprocessing cycle)]
- **Devices that come apart:** FDA expects disassembly instructions to include visual checks for wear on parts that cannot be judged once the device is put back together, and a validated way to confirm that reassembly was done correctly. [VERIFY: fda_reprocessing_guidance_pdf (C. Disassembly and Reassembly)] Inspect each part while it is apart, then reassemble and confirm function as the IFU directs.
- **Powered equipment:** check cords, hoses and attachments for cuts, kinks and loose fittings.

### Practice set: testing function (Q39-Q44)

**Q39.** How often does CDC recommend leak testing a flexible endoscope?

A. Once a month
B. Once a week
C. As part of every reprocessing cycle
D. Only when visible damage is found

### Answer key
**Q39: C** — Correct: CDC recommends leak testing each flexible endoscope as part of each reprocessing cycle and removing any that fails from clinical use. [VERIFY: cdc_ds_summary_recommendations (7.a)] Why not the others: A and B leave many cycles between checks, so a leak could go unnoticed through several patients; D waits for damage that a leak test exists to find before it can be seen.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-function-testing -->

**Q40.** How should a technician check that a pair of surgical scissors is sharp?

A. Run a thumb along each blade to feel for a keen edge
B. Cut the IFU's test material and look for a clean cut
C. Cut a folded paper towel near the tips only
D. Look at the blades under bright light and judge the shine of the edge

### Answer key
**Q40: B** — Correct: sharpness is tested with the material and method the instrument's IFU names, checking that the blades cut cleanly along their working length. Why not the others: A risks a cut and cannot judge the edge reliably; C tests only the tips and uses a material the IFU may not specify; D judges sharpness by appearance, which does not show how the blades cut.

<!-- FACT-CHECK: scissors sharpness tested with the IFU-named test material along the blade length | hedged to the IFU; no tier-1 page names a test material -->
<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-function-testing -->

**Q41.** When a technician closes a hemostat and looks at its jaws, what result shows good alignment?

A. The tips overlap slightly so they grip harder
B. The tips meet evenly and the serrations mesh
C. A small gap remains at the tips to protect tissue
D. One jaw sits slightly ahead of the other to guide clamping

### Answer key
**Q41: B** — Correct: aligned jaws close with the tips meeting evenly and the serrations meshing along their length. Why not the others: A describes overlapping tips, a sign of misalignment; C describes gapping, which keeps the jaws from holding; D describes jaws that are out of line with each other.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-function-testing -->

**Q42.** A device must be taken apart for cleaning. According to FDA's reprocessing guidance, what do good instructions include about inspection?

A. A note that disassembly is optional when the department is busy
B. Inspection after sterilization, since parts cannot be checked before
C. Checks for wear on parts while apart and a way to confirm reassembly
D. Checking only the assembled device, since parts are hidden when apart

### Answer key
**Q42: C** — Correct: FDA expects instructions to include visual checks for wear on parts that cannot be judged once assembled, plus a validated way to confirm reassembly was done correctly. [VERIFY: fda_reprocessing_guidance_pdf (C. Disassembly and Reassembly)] Why not the others: A treats disassembly as optional, wording FDA tells manufacturers to avoid; B moves inspection to the wrong end of the process; D gets it backward, since parts are easiest to see when the device is apart.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-function-testing -->

**Q43.** The insulation tester alarms partway along the shaft of a laparoscopic scissors. What should the technician do?

A. Remove it from service, tag it and report it per policy
B. Cover the spot with tape and return the scissors to the set
C. Retest it until it passes once, then pack it
D. Pack it but write a warning on the outside of the tray

### Answer key
**Q43: A** — Correct: an insulation failure can burn the patient or the operator, so the instrument comes out of service and is reported for repair or replacement. [VERIFY: fda_electrosurgical_guidance (Labeling warnings e., insulation failures may cause burns)] Why not the others: B is an improvised repair that does not restore insulation; C ignores a real failure in favor of a lucky pass; D sends a known hazard to the OR.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-function-testing -->

**Q44.** A technician closes a needle holder through its ratchet, and the jaws spring open by themselves. What does this mean?

A. The instrument needs more lubricant before packaging
B. The ratchet is working as designed and releases on its own
C. The needle holder should be closed one more tooth in the set
D. The ratchet fails the function check and the item is pulled

### Answer key
**Q44: D** — Correct: a ratchet should engage and hold the jaws closed until it is released, so one that springs open fails and the item is pulled for repair. Why not the others: A treats a mechanical failure as a lubrication problem; B describes the opposite of a working ratchet; C stores the instrument in a stressed closed position and hides the defect.

<!-- TAG: s3 | OUTLINE: 3.III.B | TEACH: ch07-function-testing -->

## Damaged instruments: pull, tag, document (3.III.C) {#ch07-damaged}

CDC's guidance is short: inspect equipment for breaks that would interfere with cleaning or sterilization, and repair or discard anything that stops working the way it should or can no longer be properly cleaned and then sterilized. [VERIFY: cdc_ds_summary_recommendations (2.f, inspect surfaces; discard or repair)] FDA adds that inspection instructions should name failure criteria and tell users how to dispose of devices that fail. [VERIFY: fda_reprocessing_guidance_pdf (H. Visual Inspection, acceptance or failure criteria)]

**Common defects.** Dull or nicked edges; misaligned jaws or tips; cracked box locks or hinges; burrs, chips and missing teeth; loose screws or pins; bent shafts; damaged insulation; corrosion and pitting; cracked seals; a failed leak test.

**What the technician does.**

1. Remove the item from the set.
2. Tag it as out of service so no one puts it back.
3. Document what policy requires, typically the item, the set it came from, the defect, the date and your identification.
4. Replace it with a working spare if one is available; if not, record the missing item the way policy directs and tell the lead technician.
5. Route the item to repair or replacement through the department's process.

The technician does not repair instruments: no sharpening, bending or straightening at the prep table. Repair belongs to a qualified repair service. Many departments also track defect counts to spot trends, which is simple arithmetic: defects divided by items inspected, times 100.

### Practice set: damaged instruments (Q45-Q49)

**Q45.** During inspection a technician finds a hairline crack in the box lock of a hemostat. What should the technician do?

A. Lubricate the joint so the crack does not spread during the case
B. Leave it in the set, since the jaws still close
C. Pull it, tag it out of service and document the defect per policy
D. Tighten the box lock with pliers and return it to the set

### Answer key
**Q45: C** — Correct: equipment that no longer works as intended is repaired or discarded, so the hemostat is pulled, tagged and documented. [VERIFY: cdc_ds_summary_recommendations (2.f)] Why not the others: A treats a structural crack as a friction problem; B ignores a defect that can fail during surgery; D is an improvised repair outside the technician's role.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-damaged -->

**Q46.** A coworker suggests bending a misaligned forceps tip back into line with pliers to save time. What is the right response?

A. Bend it, then check the alignment under the lighted magnifier
B. Bend it, but only if the set is needed for an urgent case
C. Bend it and add a note on the count sheet
D. Decline, and route it to repair per department process

### Answer key
**Q46: D** — Correct: technicians pull and report damaged instruments, and repair belongs to a qualified repair service working through the department's process. [VERIFY: cdc_ds_summary_recommendations (2.f, repair or discard)] Why not the others: A performs a repair the technician is not qualified to do, even if it is checked afterward; B lets urgency override safe practice; C documents an improper repair instead of preventing it.

<!-- FACT-CHECK: technicians do not repair instruments; route to qualified repair | CONVENTIONS technician scope; cdc_ds_summary_recommendations 2.f -->
<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-damaged -->

**Q47.** When a technician pulls a damaged instrument from a set, what does documentation typically include?

A. Item, set, defect, date and technician, as policy requires
B. The name of the surgeon who last used the instrument in a case
C. The patient's name from the last procedure the set was used for
D. The price of a replacement instrument

### Answer key
**Q47: A** — Correct: documentation records what was pulled, from which set, why, when and by whom, as department policy directs. Why not the others: B assigns blame instead of describing the defect; C records patient information that a repair record does not need; D is a purchasing detail, not a record of the defect.

<!-- FACT-CHECK: damaged-item documentation fields | hedged "as policy requires"; fda_reprocessing_guidance_pdf H. (failure criteria, disposal instructions) -->
<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-damaged -->

**Q48.** In a monthly audit, technicians inspected 36 pairs of scissors and pulled 9 of them as dull. What percentage of the scissors failed?

A. 9%
B. 20%
C. 25%
D. 33.3%

### Answer key
**Q48: C** — Correct: 9 / 36 x 100 = 25 percent of the scissors failed. Why not the others: A reports the count of failed scissors as if it were a percentage; B divides by 45, adding the failures to the total a second time, and 9 / 45 = 0.2; D divides by the 27 that passed instead of all 36 inspected, and 9 / 27 = 0.33.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-damaged -->

**Q49.** A technician pulls a broken needle holder from a set, and no spare is available. What should happen next?

A. Record the missing item as policy directs and tell the lead technician
B. Put the broken needle holder back, since the set must be complete
C. Borrow a needle holder of a different pattern from another set without noting it
D. Throw the needle holder away and say nothing, since it cannot be fixed

### Answer key
**Q49: A** — Correct: when a pulled item cannot be replaced, the missing item is documented as policy directs and the lead is told so the set's user is not surprised. Why not the others: B sends a broken instrument to surgery; C breaks two sets' records at once; D skips the documentation and the repair-or-discard decision that policy assigns.

<!-- TAG: s3 | OUTLINE: 3.III.C | TEACH: ch07-damaged -->

## Lubrication (3.III.D) {#ch07-lubrication}

Instruments with moving metal parts, such as hinges, box locks and ratchets, wear as metal rubs on metal. FDA's reprocessing guidance notes that lubricating agents can extend the use life of some devices by reducing that friction, along with wear and corrosion. [VERIFY: fda_reprocessing_guidance_pdf (G. Lubricating Agents)]

**Which lubricant.** Use the lubricant, or class of lubricant, the device's IFU recommends; FDA gives water-soluble lubricants as an example, and the agent must be compatible with the device and with the sterilization that follows. [VERIFY: fda_reprocessing_guidance_pdf (G. Lubricating Agents, water soluble, compatible with sterilization)] FDA cautions that oil-based and silicone-based lubricants can cover surface microbes like a shield, leave steam and ethylene oxide less able to kill them, and may even give microbes something to grow on. [VERIFY: fda_reprocessing_guidance_pdf (G. Lubricating Agents, oil-based and silicone-based)] Steam itself can affect some lubricants; CDC notes combustion of lubricants used in dental handpieces as one of steam's effects on materials. [VERIFY: cdc_ds_steam_sterilization (corrosion and combustion of lubricants, dental handpieces)]

**When and how.** Lubricate clean items only, after cleaning and inspection and before packaging, as the IFU directs. Lubricant spread over soil traps the soil, and CDC lists lubricant material among the organic loads that can interfere with germicides. [VERIFY: cdc_ds_efficacy_factors (lubricant material)] Mix a lubricant bath only at the dilution on its label, apply it as the label directs, and change the bath on the schedule your policy sets. Work the joint open and closed after lubricating so the agent reaches the moving surfaces.

**Mixing to the label.** A dilution is a multiplication: the amount of concentrate per unit of water, times the units of water. A ratio label such as "1 part concentrate to 15 parts water" means 15 times as much water as concentrate.

### Practice set: lubrication (Q50-Q54)

**Q50.** Why does FDA's reprocessing guidance say lubricants are used on some reusable instruments?

A. To make the instrument look polished for the surgeon
B. To replace cleaning for hinged instruments
C. To keep sterilant away from the joint during the cycle
D. To reduce metal-on-metal friction, wear and corrosion

### Answer key
**Q50: D** — Correct: FDA notes that lubricants reduce the friction of metal-on-metal movement and with it device wear and corrosion, which extends use life. [VERIFY: fda_reprocessing_guidance_pdf (G. Lubricating Agents)] Why not the others: A treats a functional step as cosmetic; B swaps lubrication for cleaning, which must come first; C describes the harm a wrong lubricant can cause, not the reason to use one.

<!-- TAG: s3 | OUTLINE: 3.III.D | TEACH: ch07-lubrication -->

**Q51.** A lubricant label in the prep area calls for 2 oz of concentrate per gallon of water. The bath container holds 4 gallons, but the technician fills it with 3 gallons of water. How much concentrate should be added?

A. 2 oz
B. 6 oz
C. 8 oz
D. 12 oz

### Answer key
**Q51: B** — Correct: 2 x 3 = 6 oz, the label rate times the 3 gallons actually in the bath. Why not the others: A is the amount for one gallon, not three; C uses the 4-gallon capacity instead of the water present, and 2 x 4 = 8; D doubles the correct amount, which the label does not call for.

<!-- TAG: s3 | OUTLINE: 3.III.D | TEACH: ch07-lubrication -->

**Q52.** Why does FDA caution against oil-based and silicone-based lubricants on devices that will be sterilized?

A. They may shield microbes and weaken steam or ethylene oxide
B. They dissolve the identification markings etched onto instruments
C. They make chemical indicators change color too early
D. They are too thin to stay on a hinge through the cycle

### Answer key
**Q52: A** — Correct: FDA warns that oil-based and silicone-based lubricants can form a film that shelters microbes on the surface, making steam and ethylene oxide sterilization less effective. [VERIFY: fda_reprocessing_guidance_pdf (G. Lubricating Agents, oil-based and silicone-based)] Why not the others: B invents an effect on etched markings; C invents an indicator effect; D gets the concern backward, since the problem is a coating that stays and shields microbes.

<!-- TAG: s3 | OUTLINE: 3.III.D | TEACH: ch07-lubrication -->

**Q53.** A lubricant label calls for 1 part concentrate to 15 parts water. A technician measures 4 oz of concentrate. How much water should be added?

A. 15 oz
B. 19 oz
C. 56 oz
D. 60 oz

### Answer key
**Q53: D** — Correct: 4 x 15 = 60 oz of water, fifteen parts of water for each part of concentrate. Why not the others: A uses the ratio number as the amount and ignores the 4 oz measured; B adds the numbers instead of multiplying, and 4 + 15 = 19; C reads the label as 1 part in 15 total parts, and 4 x 14 = 56.

<!-- TAG: s3 | OUTLINE: 3.III.D | TEACH: ch07-lubrication -->

**Q54.** Which approach to lubricating hinged instruments matches FDA's reprocessing guidance and the order of work in prep?

A. Use the lubricant the IFU recommends on clean, inspected items before packaging
B. Lubricate in decontamination before cleaning so soil slides off more easily
C. Use any household oil that is on hand, since all lubricants work alike
D. Lubricate after sterilization so the lubricant is not affected by the cycle

### Answer key
**Q54: A** — Correct: FDA expects the IFU to name a lubricant compatible with the device and with sterilization, and lubricant goes on clean, inspected items so it does not trap soil. [VERIFY: fda_reprocessing_guidance_pdf (G. Lubricating Agents, water soluble, compatible with sterilization)] Why not the others: B coats soil before it is removed, and lubricant can interfere with germicides; C ignores FDA's caution about oil-based lubricants and the IFU; D opens a sterile package or applies an unsterile agent after the cycle.

<!-- TAG: s3 | OUTLINE: 3.III.D | TEACH: ch07-lubrication -->
