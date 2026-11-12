<!-- drafting-notes
Chapter 13, section s6, 30 items, outline 6.I-6.V (6.I.A, 6.II.A-B, 6.III.A-B, 6.IV.A-C, 6.V.A-D). Figures: none.
Drafted 2026-11-03 per WRITER-BRIEF.md. New refcache sources (listed in tools/refcache/_pending/13-patient-care-equipment.json):
ecfr_29cfr1910_334 (OSHA electrical, use of equipment), ecfr_42cfr482_41 (CMS physical environment), ecfr_21cfr870_5800
(compressible limb sleeve), ecfr_21cfr880_5725 (infusion pump), fda_rfid_notes and fda_infusion_pump_biomed_notes
(hand-saved reading notes; scripted fetch returned 404).
Other sources already cached: 29 CFR 1910.1030, 21 CFR 803.30, CDC/HICPAC disinfection and environmental guidelines,
CDC standard and transmission-based precautions, VA PG-18-12 design guide.
No source gives a PM interval, a battery-check interval or a charging time, so none is printed; those defer to the IFU,
biomed and department policy. Clean-label and cover practices are hedged to department policy.
Calculation items: Q23 (boxes of tubing sets, rounds up), Q28 (charging ports). Roles only; no fictional names.
-->

# Chapter 13: Patient Care Equipment

Infusion pumps, compression-device controllers, suction regulators, warming units, feeding pumps, bed scales and specialty carts all belong to a part of the job that looks nothing like instrument trays. These devices never go into a sterilizer. They touch intact skin or sit at the bedside, so they are cleaned and disinfected, inspected, checked for safety and maintenance status, tracked, stored ready for use and delivered where they are needed, often within minutes of a call.

The exam gives this area its smallest share of items, but the questions it asks are practical: what you protect yourself from, what you check before a device leaves the department, what you do with a device that fails a check, and how you keep track of equipment that moves all over the building. What follows is what the exam expects a central service technician to know. In real practice the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern each step, and Biomedical (Clinical) Engineering owns repair, testing and preventive maintenance.

## Safety in the equipment processing area (6.I.A) {#ch13-safety}

**Bloodborne pathogens.** A pump or controller that comes back from a patient room is a contaminated item until it has been cleaned. OSHA's bloodborne pathogens standard requires gloves any time your hands could reasonably meet blood or other infectious material, including when you touch soiled items or surfaces. [VERIFY: osha_29cfr1910_1030 ((d)(3)(ix) gloves)] The employer supplies other personal protective equipment (PPE), such as gowns, face shields and eye protection, at no cost, and the PPE must keep blood from reaching your clothes, skin, eyes or mouth. [VERIFY: osha_29cfr1910_1030 ((d)(3)(i) provision at no cost; "appropriate" PPE)] CDC's standard precautions apply the same idea to every patient: use PPE whenever you expect exposure, and treat every reusable patient device as something to clean and disinfect correctly. [VERIFY: cdc_standard_precautions (PPE; patient care equipment)] Choose PPE for the task in front of you. Wiping down a pump housing calls for gloves at minimum; anything that can splash calls for more.

**Equipment that cannot be fully cleaned.** Some devices carry contamination inside where you cannot reach it. OSHA requires equipment that may be contaminated with blood to be examined before it is serviced or shipped and to be decontaminated as necessary. When part of it cannot be decontaminated, a readily visible biohazard label must go on the equipment naming the parts that remain contaminated, and that information goes to the employees, service representative or manufacturer who will handle it before they do. [VERIFY: osha_29cfr1910_1030 ((d)(2)(xiv) examined prior to servicing or shipping; label stating which portions remain contaminated)]

**Electrical safety.** Almost every device in this area plugs in or charges. OSHA's electrical rule for cord-and-plug equipment sets the habits the exam looks for: [VERIFY: ecfr_29cfr1910_334 ((a) portable electric equipment)]

- Look at the cord, plug and housing before use on each shift for outside defects (loose parts, bent or missing prongs, a damaged outer jacket) and for signs of hidden damage, such as a cord that has been pinched or crushed. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(i) visually inspected before use on any shift)]
- A defect that could injure someone takes the item out of service. Nobody uses it until the repairs and tests that make it safe are done. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(ii) removed from service)]
- Never lift, lower or drag equipment by its cord, and never staple or hang a cord in a way that damages its jacket. [VERIFY: ecfr_29cfr1910_334 ((a)(1) handling)]
- Keep the grounding path intact: no adapters or altered plugs that defeat the ground prong. [VERIFY: ecfr_29cfr1910_334 ((a)(3) grounding-type equipment)]
- Hands must not be wet when you plug or unplug energized equipment. In a cleaning area, that means drying your hands or changing out of wet gloves first. [VERIFY: ecfr_29cfr1910_334 ((a)(5)(i) hands may not be wet)]

Repairs and electrical testing belong to qualified people, which in a hospital usually means Biomedical Engineering. [VERIFY: ecfr_29cfr1910_334 ((c)(1) only qualified persons)] Your job is to spot the defect, keep the device out of circulation and report it.

### Practice set: safety (Q1-Q4)

**Q1.** A technician is about to wipe down an infusion pump returned from a medical unit. Dried blood is visible on the pole clamp. What should the technician do before touching the pump?

A. Wipe the clamp with bare hands and wash right after the task
B. Glove up first, adding whatever other PPE this cleaning job requires
C. Send the pump to Biomedical Engineering without cleaning it
D. Spray the clamp with disinfectant and leave it for the next shift

### Answer key
**Q1: B** — Correct: gloves are required when handling contaminated items or surfaces, and other PPE is added for the task's splash risk. [VERIFY: osha_29cfr1910_1030 ((d)(3)(ix) gloves)] Why not the others: A exposes bare skin to blood, and washing afterward does not replace a barrier; C passes a contaminated device to another department without examining or decontaminating it; D leaves soiled equipment for others and skips the cleaning step that has to come before disinfection works.

<!-- TAG: s6 | OUTLINE: 6.I.A | TEACH: ch13-safety -->

**Q2.** A suction regulator has to go to an outside repair vendor. Its internal parts may hold blood that cannot be reached for decontamination. What does OSHA's bloodborne pathogens rule require to be attached before it leaves?

A. A copy of the patient's isolation order
B. A sealed bag with no other marking
C. A note asking the vendor to clean it on arrival before opening the housing
D. An easily seen biohazard label that says which parts remain soiled

### Answer key
**Q2: D** — Correct: equipment that cannot be fully decontaminated carries a readily observable label stating which portions remain contaminated, so those who service it know before they handle it. [VERIFY: osha_29cfr1910_1030 ((d)(2)(xiv) equipment label)] Why not the others: A sends private clinical details the repair shop has no use for and leaves the hazard unmarked on the device; B hides the hazard instead of labeling it; C leaves the receiving workers unwarned and shifts a decontamination duty the hospital must handle first.

<!-- TAG: s6 | OUTLINE: 6.I.A | TEACH: ch13-safety -->

**Q3.** At the start of the shift, a technician notices that the ground prong is missing from the plug of a patient warming unit. What is the right response?

A. Remove it from service and tag it until it is repaired and tested
B. Use a two-prong adapter so the unit can still reach the unit that ordered it
C. Tape the plug and send the unit out with a note to the nurse
D. Return the unit to the shelf until someone asks for it

### Answer key
**Q3: A** — Correct: a defect that could injure someone takes cord-and-plug equipment out of service until repairs and tests make it safe. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(ii) removed from service)] Why not the others: B uses an adapter that breaks the grounding path, which OSHA forbids; C sends a known electrical hazard to a patient area; D puts a defective device back where it can be issued.

<!-- TAG: s6 | OUTLINE: 6.I.A | TEACH: ch13-safety -->

**Q4.** A technician has just finished wiping a feeding pump with a disinfectant wipe, and both gloves are wet. The pump is still plugged in and running its self-check. What should the technician do before unplugging it?

A. Pull the plug out by the cord to keep wet gloves away from it
B. Unplug it quickly, since the exposure lasts only a second
C. Remove the wet gloves and dry the hands before touching the plug
D. Ask a coworker to unplug it with a dry towel over the cord

### Answer key
**Q4: C** — Correct: hands must not be wet when plugging or unplugging energized equipment. [VERIFY: ecfr_29cfr1910_334 ((a)(5)(i) hands may not be wet)] Why not the others: A yanks on the cord, the kind of handling that can damage it and that OSHA's rule warns against; B ignores the hazard because it is brief; D moves the task to someone else without a safe method and still handles the cord.

<!-- TAG: s6 | OUTLINE: 6.I.A | TEACH: ch13-safety -->

## Preparing the equipment work area (6.II.A, 6.II.B) {#ch13-work-area}

**Supplies to have on hand.** Before you start a batch, stock what each device needs so you never leave a contaminated device half-done:

- **The operator manual or IFU** for each device type. CDC's environmental guideline tells facilities to clean and maintain noncritical devices the way their makers instruct, so those instructions belong at the workstation, not in a drawer. [VERIFY: cdc_env_recommendations (manufacturers' instructions, noncritical equipment)]
- **Cleaning and disinfecting products** the device's IFU allows, at the right dilution, with their label instructions available.
- **Replacement single-use parts** the next patient needs, such as sequential compression device (SCD) sleeves, pads, tubing or filters, as the IFU and your department stock them. An SCD is a compressible limb sleeve system: a sleeve around the leg inflates on a cycle so blood does not pool in the limb. [VERIFY: ecfr_21cfr870_5800 ((a) identification)]
- **Equipment covers and clean labels or stickers.** Many departments bag or cover a processed device and apply a label showing it was cleaned, by whom and when, so the next user can tell clean from used at a glance. The form, content and color of that label follow your department's policy. <!-- FACT-CHECK: clean label / cover after processing is a department-policy practice; printed hedged | cdc_standard_precautions (patient care equipment bullet) -->
- **Barrier coverings** for surfaces that are touched often with gloved hands, likely to get blood on them, or hard to clean, such as a keypad or keyboard. [VERIFY: cdc_env_recommendations (barrier protective coverings; difficult to clean, e.g., computer keyboards)]

**Work area requirements.** The area has to support a one-way path. Soiled equipment enters on the dirty side, is cleaned and inspected, and moves forward to a clean holding area; clean equipment does not travel back past soiled equipment. The VA's sterile processing design guide states the same principle for the whole department: soiled items move progressively toward clean work areas, and clean items move on toward storage and issue. [VERIFY: va_pg1812_sps_logistics_design_guide (internal workflow should be unidirectional)] Hand-washing sinks or hand-rub dispensers should be visible and easy to reach. [VERIFY: va_pg1812_sps_logistics_design_guide (hand-washing sinks visible and accessible)]

Clean the work surfaces themselves. Under the OSHA bloodborne pathogens rule, a soiled counter gets an appropriate disinfectant when a task ends, at once (or as soon as you feasibly can) after a visible splash or spill, and again at shift's end if anything could have soiled it after it was last wiped. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(A) contaminated work surfaces)]

**Power and charging.** Battery-powered devices need dedicated charging stations with enough outlets for the equipment the area holds; design guides call for receptacles chosen by analyzing the equipment and for power to charge equipment. [VERIFY: va_pg1812_sps_logistics_design_guide (special purpose receptacles; power for charging equipment)] Charging belongs on the clean side, and cords should be routed so they are not crushed, stretched or tripped over.

### Practice set: work area preparation (Q5-Q8)

**Q5.** A technician is assigned a type of bladder scanner the department has never processed before. Which item should be at the workstation before cleaning begins?

A. The manufacturer's IFU with its cleaning instructions
B. A high-level disinfectant soak basin sized for the scanner probe
C. The cleaning steps used for the department's infusion pumps
D. A sterilization pouch large enough to hold the scanner

### Answer key
**Q5: A** — Correct: CDC tells facilities to clean and maintain noncritical devices as their makers direct, so the IFU is the first supply. [VERIFY: cdc_env_recommendations (manufacturers' instructions, noncritical equipment)] Why not the others: B picks a high-level disinfectant, which is counter to label instructions for noncritical devices; C borrows steps written for a different device; D assumes a sterilization process the IFU has not called for.

<!-- TAG: s6 | OUTLINE: 6.II.A | TEACH: ch13-work-area -->

**Q6.** A device's touchscreen keypad has deep seams that are hard to wipe clean, and nurses touch it often with gloved hands. What does CDC suggest for a surface like this?

A. Cleaning it once a week with a damp cloth only
B. A barrier protective covering, used as appropriate
C. Wiping it with alcohol after each use as the only cleaning step
D. Leaving it uncleaned because only intact skin touches it

### Answer key
**Q6: B** — Correct: CDC suggests barrier covers where gloved hands touch a device often or where its surface is hard to clean. [VERIFY: cdc_env_recommendations (barrier protective coverings)] Why not the others: A sets a weekly schedule with no disinfectant for a high-touch surface; C uses alcohol as the whole process, skipping cleaning and the device's IFU; D confuses a noncritical classification with needing no cleaning at all.

<!-- TAG: s6 | OUTLINE: 6.II.A | TEACH: ch13-work-area -->

**Q7.** A technician finishes cleaning a pump and sets it on the counter where incoming soiled pumps are dropped off. Which principle has been broken?

A. Battery-powered devices are charged before they are cleaned
B. Every device needs a second cleaning by another technician
C. Soiled equipment is held on the clean side until a cart arrives
D. Equipment moves one way, from soiled to clean

### Answer key
**Q7: D** — Correct: workflow is unidirectional, so a cleaned device moves forward to clean holding and never sits with incoming soiled items. [VERIFY: va_pg1812_sps_logistics_design_guide (internal workflow should be unidirectional)] Why not the others: A reverses the order and plugs in a dirty device; B invents a double-cleaning rule the scenario does not involve; C moves soiled equipment into the clean area, which is the same error in the other direction.

<!-- TAG: s6 | OUTLINE: 6.II.B | TEACH: ch13-work-area -->

**Q8.** While a technician is cleaning a suction canister holder, blood drips onto the work counter. When must the counter be decontaminated?

A. At the end of the week during deep cleaning
B. Only if the drip is larger than a coin
C. Right away, or as soon as feasible, with a suitable disinfectant
D. When the next soiled device is placed there

### Answer key
**Q8: C** — Correct: after a visible blood spill, OSHA wants the surface disinfected at once, or as soon as that can feasibly be done. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(A) work surfaces)] Why not the others: A waits days on a known contaminated surface; B sets a size threshold the standard does not have; D lets another device land on blood before the counter is cleaned.

<!-- TAG: s6 | OUTLINE: 6.II.B | TEACH: ch13-work-area -->

## Tracking and documenting equipment (6.III.A, 6.III.B) {#ch13-tracking}

Patient care equipment is mobile, expensive and often in short supply. A tracking system answers three questions at any moment: where each device is, what condition it is in (clean, in use, soiled, out for repair), and when its maintenance is due.

**Types of tracking systems.**

- **Manual:** sign-out sheets, logbooks or cards. Cheap, but only as accurate as the last person who wrote in it, and entries must be made at the moment the device changes hands.
- **Computer:** a database, often with barcode scanning at each hand-off. Faster to search and easier to report from, but still depends on staff scanning every move.
- **Radio frequency identification (RFID):** tags on the equipment talk to readers placed around the building. FDA describes RFID as a wireless system of tags and readers; readers send out radio waves through antennas, and tags send back identifying data. A passive tag has no battery and is powered by the reader, while an active tag carries its own battery. FDA lists inventory control and equipment tracking among RFID's health care uses. [VERIFY: fda_rfid_notes (tags and readers; passive tags powered by the reader; equipment tracking)]
- **Hybrid:** a mix, such as barcode scanning for routine moves plus a paper log for downtime, or RFID for locating devices plus manual entries for repair status.

**What gets documented.** Each device has a unique identifier (asset or equipment number) so its record can be found. A typical record shows each receipt from a unit, cleaning and the technician who did it, inspection results, distribution with destination and time, and any transfer to Biomedical Engineering. Write or scan entries when the event happens, not at the end of the shift.

**Rental and loaned equipment.** Specialty beds, pumps or monitors rented from a vendor, or borrowed from another facility, need the same control as owned devices, plus a few extra steps:

1. Log the device on receipt with its identifier, source, date and the unit it serves.
2. Route it for incoming inspection before it reaches a patient, following your facility's policy. Biomedical Engineering commonly stores new items until they are released for medical use. [VERIFY: va_pg1812_sps_logistics_design_guide (Biomedical Engineering; temporary storage of new equipment items before they are released)]
3. Track it while in use like any other device.
4. When it is no longer needed, remove patient consumables, clean and disinfect it, document the return date, and return it promptly.

### Practice set: tracking and documentation (Q9-Q13)

**Q9.** A department adds RFID tags to its infusion pumps. Which description fits a passive RFID tag?

A. It needs a technician to scan it by hand with a barcode reader
B. It draws its power from the reader and carries no battery
C. It stores the pump's full cleaning history in its own memory
D. It replaces the need for an equipment identification number

### Answer key
**Q9: B** — Correct: FDA describes passive RFID tags as powered by the reader, with no battery of their own. [VERIFY: fda_rfid_notes (passive RFID tags are powered by the reader)] Why not the others: A describes barcode scanning, a different technology; C claims a record-keeping role the tag does not have, since the database holds the history; D drops the asset number the record is built on.

<!-- TAG: s6 | OUTLINE: 6.III.A | TEACH: ch13-tracking -->

**Q10.** A department scans equipment barcodes into a database for routine moves, and switches to a paper sign-out log whenever the network is down. How is this tracking system classified?

A. Hybrid
B. Manual
C. Computer
D. RFID

### Answer key
**Q10: A** — Correct: a system that combines a computer method with a manual backup is a hybrid. Why not the others: B describes paper alone, which is only the downtime part; C describes the database alone and ignores the paper log; D needs tags and readers, which the scenario does not use.

<!-- TAG: s6 | OUTLINE: 6.III.A | TEACH: ch13-tracking -->

**Q11.** A unit calls asking where its loaned feeding pump went. The department uses a manual sign-out log, and the last entry for that pump is three days old. What practice would have prevented the gap?

A. Checking the log once a week against the shelves
B. Leaving the pump's asset tag blank to save time
C. Letting units move pumps between themselves without telling anyone
D. Writing each hand-off in the log at the moment it happens

### Answer key
**Q11: D** — Correct: a manual system is only as current as its entries, so every transfer is recorded when it occurs. Why not the others: A finds gaps days late instead of preventing them; B removes the identifier that ties a device to its record; C creates the very untracked moves that caused the gap.

<!-- TAG: s6 | OUTLINE: 6.III.A | TEACH: ch13-tracking -->

**Q12.** A rented specialty bed arrives at the dock for a patient on the surgical unit. What should happen before it is delivered to the patient's room?

A. Deliver it straight to the room, since the vendor cleaned it
B. Log its receipt and route it for incoming inspection
C. Store it in clean holding until a nurse calls for it a second time
D. Remove its vendor labels so it matches the hospital's owned beds

### Answer key
**Q12: B** — Correct: rental equipment is logged on receipt and inspected before it reaches a patient; Biomedical Engineering commonly holds new items until they are released for medical use. [VERIFY: va_pg1812_sps_logistics_design_guide (temporary storage of new equipment items before they are released)] Why not the others: A trusts the vendor's cleaning and skips the facility's own receipt and inspection; C delays a bed the patient needs and still skips the inspection; D strips the labels that identify who owns the bed and where it must go back.

<!-- TAG: s6 | OUTLINE: 6.III.B | TEACH: ch13-tracking -->

**Q13.** A rented low-air-loss mattress is no longer needed on the medical unit. Which step belongs in returning it?

A. Leave it in the patient room for the vendor to collect whenever convenient
B. Remove consumables, clean and disinfect it, and record the return date
C. Return it in the condition it came back from the unit to save processing time
D. Move it to the department's own bed pool so it is ready next time

### Answer key
**Q13: B** — Correct: a returned rental is cleaned and disinfected like any used device, consumables are removed, and the return is documented so the tracking record closes out. [VERIFY: osha_29cfr1910_1030 ((d)(2)(xiv) examined prior to shipping and decontaminated as necessary)] Why not the others: A leaves the device untracked and unprocessed in a patient room; C ships equipment that may be contaminated without examining or decontaminating it; D absorbs a vendor's device into owned stock, which breaks the rental record.

<!-- TAG: s6 | OUTLINE: 6.III.B | TEACH: ch13-tracking -->

## Cleaning and identifying patient care equipment (6.IV.A) {#ch13-cleaning}

**Where these devices sit in the Spaulding scheme.** Most patient care equipment touches only intact skin, so it is a noncritical item. CDC gives blood pressure cuffs, bedpans, crutches and computers as examples, and notes that many noncritical items can be disinfected where they are used rather than sent to central processing. [VERIFY: cdc_ds_rational_approach_spaulding (Noncritical Items)] Noncritical equipment calls for low-level disinfection with an EPA-registered hospital disinfectant, following the label's safety precautions and use directions. [VERIFY: cdc_ds_summary_recommendations (4.b noncritical medical devices, EPA-registered hospital disinfectant)] High-level disinfectants and liquid chemical sterilants are not used on noncritical devices or environmental surfaces; that use is counter to their label instructions. [VERIFY: cdc_env_recommendations (do not use high-level disinfectants for noncritical instrument/devices)]

**A typical sequence.** The IFU for each device sets the details; the order below is the pattern the exam expects:

1. Put on the PPE the task calls for.
2. Remove and discard consumables: tubing, single-use SCD sleeves, pads, filters, tape, labels from the last patient and anything the IFU marks single use. [VERIFY: ecfr_21cfr870_5800 ((a) compressible limb sleeve)]
3. Unplug the device (dry hands) and keep liquid out of vents, ports and connectors as the IFU directs.
4. Clean, then disinfect, with products and contact times the IFU and the disinfectant label allow. When a device has no cleaning instructions, CDC says to clean its surfaces with a detergent/disinfectant, which may be followed by an EPA-registered hospital disinfectant applied per its label. [VERIFY: cdc_env_recommendations (in the absence of a manufacturer's cleaning instructions)]
5. Let it dry, inspect it (next section), then cover and label it as clean per department policy.

**How often.** At a minimum, CDC wants noncritical devices disinfected whenever soil is visible and also on a set routine, for example between patients, once a day or once a week. [VERIFY: cdc_ds_summary_recommendations (4.c minimum frequency)] A device used for a patient on contact precautions should be dedicated or disposable; if it must be shared, it is cleaned and disinfected before it goes to the next patient. [VERIFY: cdc_transmission_based_precautions (Contact Precautions: disposable or dedicated patient-care equipment)]

**Identification.** Every device carries an asset or equipment number that ties it to its tracking record, and a preventive maintenance (PM) label applied by Biomedical Engineering showing when the device was last checked and when it is next due. CMS requires hospitals to keep their buildings, supplies and equipment safe and of sound quality through maintenance, and the PM program is how that is shown for each device. [VERIFY: ecfr_42cfr482_41 ((d)(2) equipment must be maintained)] Reading the PM label is part of every processing cycle.

### Practice set: cleaning and identification (Q14-Q16)

**Q14.** A sequential compression device controller comes back from a unit with the patient's leg sleeves still connected to its tubing. What comes first after putting on PPE?

A. Disconnect and discard the single-use sleeves as the IFU directs
B. Spray the controller and sleeves together so both are disinfected
C. Plug the controller in to confirm it still inflates the sleeves
D. Bag the sleeves with the controller so the next patient has a set

### Answer key
**Q14: A** — Correct: consumables from the last patient come off first, and sleeves the IFU marks single use are discarded before the controller is cleaned. Why not the others: B disinfects items that are thrown away and leaves the connections uncleaned; C tests a soiled device before cleaning and uses the old patient's sleeves; D sends a used patient's sleeves to the next patient.

<!-- TAG: s6 | OUTLINE: 6.IV.A | TEACH: ch13-cleaning -->

**Q15.** A technician suggests soaking the removable tray of a bed scale in the department's high-level disinfectant to be extra safe. The tray touches only intact skin. What does CDC recommend instead?

A. A full sterilization cycle, since a higher level of processing adds safety
B. A rinse in tap water with no disinfectant
C. A soak in alcohol as the only step
D. Cleaning plus an EPA-registered hospital disinfectant used per its label

### Answer key
**Q15: D** — Correct: noncritical devices get low-level disinfection with an EPA-registered hospital disinfectant, and high-level disinfectants are not used on them because that use is counter to their labels. [VERIFY: cdc_env_recommendations (do not use high-level disinfectants for noncritical devices)] Why not the others: A applies a process the tray does not need and its IFU may not allow; B skips disinfection altogether; C replaces cleaning with alcohol, which does not remove soil and is not a full process.

<!-- TAG: s6 | OUTLINE: 6.IV.A | TEACH: ch13-cleaning -->

**Q16.** A portable vital signs monitor was used for a patient on contact precautions, and no dedicated monitor was available. What is required before a different patient can have it?

A. It can go to the next patient once the cuff is turned inside out
B. It is held for 24 hours so organisms die off on their own
C. It is cleaned and then disinfected, as any shared device would be
D. It goes back to the unit's shelf after a visual check

### Answer key
**Q16: C** — Correct: when a contact precautions room has to share a device, CDC requires cleaning and disinfection before a different patient uses it. [VERIFY: cdc_transmission_based_precautions (Contact Precautions, shared equipment)] Why not the others: A leaves the soil on the cuff exactly where it was; B waits out the clock in place of disinfecting; D puts a contaminated device back in circulation with no process.

<!-- TAG: s6 | OUTLINE: 6.IV.A | TEACH: ch13-cleaning -->

## Inspecting equipment and acting on problems (6.IV.B, 6.IV.C) {#ch13-inspection}

**What to inspect.** After cleaning and before a device is labeled ready, look at:

- **Cleanliness:** no residue in seams, keypad edges, wheels, pole clamps or cord wraps. A device that is not clean goes back to cleaning.
- **Cords and plugs:** fraying, cuts, crushed spots, exposed wires, bent or missing prongs. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(i) external defects)]
- **Housing and moving parts:** cracks, loose or missing parts, broken doors, latches, clamps or wheels. FDA names damaged doors and latches, along with battery failures and software problems, among the causes of infusion pump performance problems that can lead to over-infusion, under-infusion or delayed therapy. [VERIFY: fda_infusion_pump_biomed_notes (damaged mechanical parts such as doors and latches; battery failures)]
- **Labels:** asset number present, PM label present and in date.
- **Fluid entry or odor:** signs that liquid got inside, or a burning smell.

**When equipment is out of compliance.** A device with a defect, a missing PM label or a PM label past its due date does not go out. The corrective action is the same in each case:

1. Take it out of service: do not distribute it, even if it seems to work. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(ii) removed from service)]
2. Tag it as defective or out of service, with the problem described.
3. Send it to Biomedical Engineering, the support department responsible for checking, fixing, testing and servicing patient care equipment. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions, Biomedical Engineering)] FDA advises biomedical engineers to schedule PM the way the device maker's protocol lays it out. [VERIFY: fda_infusion_pump_biomed_notes (Plan ahead, preventive maintenance)]
4. Document it in the tracking system so the device shows as out of service, and tell the unit if it is waiting for that device.

You do not open housings, tape cords, reset faults beyond what the IFU allows the user to do, or apply a new PM label yourself.

**When a device may have harmed a patient.** If a unit returns a device saying it malfunctioned during care, especially with a patient injury, the device and anything sent with it are kept out of service and handled under your facility's event-reporting policy, which may tell you to hold the device as received. Report it at once through the chain of command. The facility, not the individual technician, files the federal report: under FDA's medical device reporting rule, a user facility reports a device-related death to FDA, and a serious injury to the manufacturer, within 10 work days of learning of it. [VERIFY: ecfr_21cfr803_30 ((a)(1) reports of death, (a)(2) reports of serious injury)]

### Practice set: inspection and corrective action (Q17-Q22)

**Q17.** After cleaning a feeding pump, a technician sees dried formula in the seam around the keypad. What is the next step?

A. Apply the clean label, since the rest of the pump looks clean
B. Send it to Biomedical Engineering for repair
C. Return it to cleaning and inspect it again before labeling
D. Cover the seam with a barrier film so users cannot see the residue

### Answer key
**Q17: C** — Correct: an inspection that finds soil sends the device back to cleaning; only a device that passes inspection is labeled ready. Why not the others: A labels a device clean when it is not; B treats a cleaning failure as a repair problem; D hides soil under a cover, which leaves it in place.

<!-- TAG: s6 | OUTLINE: 6.IV.B | TEACH: ch13-inspection -->

**Q18.** During inspection, a technician finds the outer jacket of a hypothermia unit's power cord frayed, with inner wires showing. What should the technician do?

A. Take it out of service, tag it and send it to Biomedical Engineering
B. Wrap the frayed section with electrical tape and return it to clean holding
C. Use it only in rooms where the outlet is close to the bed
D. Note the fray on the tracking record and distribute it as usual

### Answer key
**Q18: A** — Correct: damage that could injure someone takes cord-and-plug equipment out of service until repairs and tests make it safe, and repair belongs to qualified staff. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(ii) removed from service)] Why not the others: B is a repair the technician is not qualified to make; C keeps a hazard in use with a restriction that does nothing for the damaged cord; D documents the hazard and then sends it out anyway.

<!-- TAG: s6 | OUTLINE: 6.IV.B | TEACH: ch13-inspection -->

**Q19.** An infusion pump powers on and passes its startup screen, but its door latch is cracked and the door does not stay firmly closed. What should happen to the pump?

A. Distribute it, because it passed the startup screen
B. Tape the door shut and add a warning note for the nurse
C. Swap its door with one from a pump waiting for repair
D. Hold it out of service and send it to Biomedical Engineering

### Answer key
**Q19: D** — Correct: a damaged door or latch is a defect FDA links to pump performance problems, so the pump comes out of service for Biomedical Engineering whether or not it powers on. [VERIFY: fda_infusion_pump_biomed_notes (damaged mechanical parts such as doors and latches)] Why not the others: A treats a startup screen as proof of safe function; B patches a mechanical defect and shifts the risk to the nurse; C is a parts repair outside the technician's role.

<!-- TAG: s6 | OUTLINE: 6.IV.B | TEACH: ch13-inspection -->

**Q20.** A clean IV pump is ready for distribution, but its preventive maintenance label shows the due date has passed. What is the correct corrective action?

A. Send it out and ask the nurse to call Biomedical Engineering
B. Write a new due date on the label so the pump can go out today
C. Hold it out of service, tag it and route it to Biomedical Engineering
D. Distribute it if the pump has had no reported problems

### Answer key
**Q20: C** — Correct: CMS requires hospital equipment to be kept safe and of sound quality through maintenance, so a device past its PM due date is held for Biomedical Engineering instead of issued. [VERIFY: ecfr_42cfr482_41 ((d)(2) equipment must be maintained)] Why not the others: A issues an out-of-compliance device and hands the follow-up to the user; B falsifies a maintenance record; D treats a clean history as a substitute for maintenance.

<!-- TAG: s6 | OUTLINE: 6.IV.C | TEACH: ch13-inspection -->

**Q21.** A suction regulator that just passed cleaning and visual inspection has no PM label at all. What should the technician do?

A. Treat it as out of compliance and have Biomedical Engineering confirm its status
B. Apply a PM label from the supply drawer with today's date
C. Distribute it, since the label probably fell off during cleaning
D. Keep it in clean holding and issue it only if no other unit is available

### Answer key
**Q21: A** — Correct: a missing PM label means its maintenance status cannot be confirmed, so the device is held and sent to Biomedical Engineering. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions, Biomedical Engineering)] Why not the others: B creates a maintenance record for work that was not done; C guesses at the device's status; D still plans to issue an unverified device under pressure.

<!-- TAG: s6 | OUTLINE: 6.IV.C | TEACH: ch13-inspection -->

**Q22.** A nurse returns an infusion pump with a note saying it delivered a medication too fast and the patient was seriously harmed. What is the technician's correct action?

A. Clean the pump, reset it to factory settings and return it to the unit
B. Keep it out of service and report it at once per the event-reporting policy
C. File the FDA report personally within the 10 work days
D. Ship the pump back to its manufacturer directly from the department for testing

### Answer key
**Q22: B** — Correct: a device suspected of harming a patient is taken out of service and handled through the facility's event-reporting process, and the facility meets the medical device reporting deadline of 10 work days. [VERIFY: ecfr_21cfr803_30 ((a)(2) reports of serious injury)] Why not the others: A returns a suspect device to patient use and may destroy evidence the review needs; C assigns the facility's reporting duty to an individual technician; D ships the device outside the facility's reporting process.

<!-- TAG: s6 | OUTLINE: 6.IV.C | TEACH: ch13-inspection -->

## Preparing, storing and delivering equipment (6.V.A, 6.V.B, 6.V.C, 6.V.D) {#ch13-distribution}

**Assembly for distribution.** A device leaves the department ready for its next use. Following the IFU, that can mean attaching the accessories it ships with (a power cord, pole clamp or mounting bracket), adding the single-use disposable parts the department sends with it, and confirming that each accessory is one the manufacturer lists as compatible. Do not substitute a part because it fits; a mismatched accessory can change how a device performs. Specialty carts (for example, an airway cart or a labor and delivery supply cart) are stocked to a written list, with counts checked and the cart secured or sealed per policy.

**Testing before release.** Run whatever function checks the IFU tells the user to perform before release, such as a power-on self-test, battery status check or alarm check. The IFU sets the test and how often; deeper performance testing and calibration belong to Biomedical Engineering. A device that fails a user check is handled like any other defect: out of service, tagged, to Biomedical Engineering.

**Location and storage.** Store processed equipment in a clean, dry, secure area away from soiled equipment, covered or labeled as clean per policy. Battery-powered devices are kept charged as their IFU directs, on charging stations with dedicated outlets; FDA lists battery failures among the causes of infusion pump problems, so a pump stored without charge can fail in use. [VERIFY: fda_infusion_pump_biomed_notes (battery failures)] Battery replacement follows the IFU and is usually Biomedical Engineering's job. Keep cords coiled or wrapped without kinks, and do not stack equipment where it can fall or crush cords. [VERIFY: ecfr_29cfr1910_334 ((a)(1) handling; cords not hung so as to damage the jacket)]

**Transport to the user.** Deliver equipment in a way that keeps it clean and undamaged: covered, on a clean cart or its own wheels, with cords secured so they cannot drag or catch. [VERIFY: ecfr_29cfr1910_334 ((a)(1) handled in a manner which will not cause damage)] Follow the receiving department's hand-off rules: the operating room, emergency department and labor and delivery each have their own drop-off points and who signs for equipment. Urgent requests (an emergency department needing a pump now) are prioritized by department policy. Record each delivery in the tracking system, and bring back any soiled equipment in a separate soiled cart or covered container, never alongside clean equipment.

### Practice set: preparing, storing and delivering (Q23-Q30)

**Q23.** A specialty cart for labor and delivery must carry 14 single-use tubing sets. The sets come 4 to a box. How many full boxes must the technician open to stock the cart?

A. 3 boxes
B. 4 boxes
C. 5 boxes
D. 14 boxes

### Answer key
**Q23: B** — Correct: 14 / 4 = 3.5 -> rounds up to 4 boxes, because 3 x 4 = 12 sets leaves the cart short, so the count is 3 + 1 = 4 boxes. Why not the others: A rounds down and leaves the cart 2 sets short; C opens a box the cart does not need; D confuses the number of sets with the number of boxes.

<!-- TAG: s6 | OUTLINE: 6.V.A | TEACH: ch13-distribution -->

**Q24.** While assembling an infusion pump for distribution, a technician finds that the listed pole clamp is out of stock. A clamp from a different manufacturer's pump fits the mount. What should the technician do?

A. Use the other clamp, since it fits the mount securely
B. Send the pump without any clamp and let the unit make do
C. Order a replacement clamp and send the pump with the borrowed clamp in the meantime
D. Use only an accessory the IFU lists, and hold the pump if none is available

### Answer key
**Q24: D** — Correct: assembly follows the IFU, and accessories are ones the manufacturer lists as compatible; a part that merely fits is not a substitute. Why not the others: A judges compatibility by fit alone; B sends an incomplete device and hands the problem to the unit; C still issues the unlisted part for the time being.

<!-- TAG: s6 | OUTLINE: 6.V.A | TEACH: ch13-distribution -->

**Q25.** Before a clean pump is released, its IFU calls for a power-on self-test. The self-test reports an alarm fault. What should the technician do?

A. Restart it until the self-test passes once, then release it
B. Release it with a note that the alarm may not sound
C. Remove it from service, tag the fault and notify Biomedical Engineering
D. Clear the fault code from the service menu and release it to the unit as usual

### Answer key
**Q25: C** — Correct: a device that fails a user check required by its IFU is treated as defective and goes to Biomedical Engineering. [VERIFY: ecfr_29cfr1910_334 ((a)(2)(ii) removed from service)] Why not the others: A hides an intermittent fault behind a single passing retry; B sends a pump whose alarm may not protect the patient; D uses service functions outside the technician's role.

<!-- TAG: s6 | OUTLINE: 6.V.B | TEACH: ch13-distribution -->

**Q26.** A new model of feeding pump joins the department's fleet. Who or what decides which function checks the technician runs before each release?

A. The manufacturer's IFU for that model
B. The checks used on the department's older pumps
C. The nurse who will use the pump on the unit
D. Whatever the vendor representative says on the phone

### Answer key
**Q26: A** — Correct: user testing before release follows the IFU for that model, while deeper performance testing belongs to Biomedical Engineering. [VERIFY: cdc_env_recommendations (follow manufacturers' instructions for maintaining noncritical medical equipment)] Why not the others: B applies another model's steps; C moves a processing decision to the end user; D relies on an informal source instead of the written IFU.

<!-- TAG: s6 | OUTLINE: 6.V.B | TEACH: ch13-distribution -->

**Q27.** Where should a cleaned, battery-powered pump be kept while it waits for a request?

A. On the decontamination counter so it is close to the dock
B. In an unlocked hallway alcove where units can take it freely
C. Unplugged on a high shelf with its cord wrapped tightly around the pole
D. In clean, dry, secure storage on a charging station per its IFU

### Answer key
**Q27: D** — Correct: processed equipment is stored clean, dry and secure, and battery devices stay charged as the IFU directs, since battery failure is a known cause of pump problems. [VERIFY: fda_infusion_pump_biomed_notes (battery failures)] Why not the others: A stores clean equipment in the soiled area; B loses control of the device and its tracking; C lets the battery drain and stresses the cord.

<!-- TAG: s6 | OUTLINE: 6.V.C | TEACH: ch13-distribution -->

**Q28.** The clean equipment room has 3 charging racks with 8 ports each. How many pumps can charge at once?

A. 11 pumps
B. 24 pumps
C. 32 pumps
D. 40 pumps

### Answer key
**Q28: B** — Correct: 3 x 8 = 24 pumps, one per port across the three racks. Why not the others: A adds the racks and the ports instead of multiplying them; C counts a fourth rack the room does not have; D counts five racks instead of the three the room has.

<!-- TAG: s6 | OUTLINE: 6.V.C | TEACH: ch13-distribution -->

**Q29.** A technician is delivering two pumps on a cart to the emergency department. How should the power cords be handled during transport?

A. Let them hang free so they are ready to plug in
B. Use them as handles to steady the pumps on the cart
C. Coil and secure them so they cannot drag or catch
D. Tie them to the cart rail tightly enough to kink them

### Answer key
**Q29: C** — Correct: equipment is handled so it is not damaged, and secured cords cannot be run over, snagged or crushed. [VERIFY: ecfr_29cfr1910_334 ((a)(1) handled in a manner which will not cause damage)] Why not the others: A lets cords drag under wheels; B uses cords to move equipment, which damages them; D bends and crushes the cord jacket.

<!-- TAG: s6 | OUTLINE: 6.V.D | TEACH: ch13-distribution -->

**Q30.** A technician delivers a clean warming unit to the operating room and must pick up a soiled one from the same area. How should the trip be handled?

A. Carry the soiled unit back separately, covered, and record the delivery
B. Put the soiled unit on the clean cart beside the clean one to save a trip
C. Leave the clean unit in the OR corridor and take the soiled one first
D. Wipe the soiled unit in the OR so it can ride back on the clean cart

### Answer key
**Q30: A** — Correct: clean and soiled equipment travel separately, the soiled device is contained, and the delivery is recorded in the tracking system. [VERIFY: va_pg1812_sps_logistics_design_guide (soiled items flow progressively to the clean work areas)] Why not the others: B mixes soiled and clean equipment on one cart; C leaves clean equipment unattended outside the hand-off point; D does an incomplete cleaning outside the department to justify mixing clean and soiled.

<!-- TAG: s6 | OUTLINE: 6.V.D | TEACH: ch13-distribution -->
