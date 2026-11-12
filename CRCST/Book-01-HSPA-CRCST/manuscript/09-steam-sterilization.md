<!-- drafting-notes
Chapter 9, section s4, 54 items, outline 4.I (A, B), 4.II (A-C), 4.IV (A, C, D, E), 4.V (A-E). Figures F8 and F9 marked with FIGURE comments for the figure task.
Drafted 2026-11-03 per WRITER-BRIEF.md. Sources: CDC/HICPAC Guideline for Disinfection and Sterilization (steam sterilization, Table 7 cycle times,
Table 8 flash parameters, flash sterilization, sterilizing practices, other sterilization methods, Table 6, glossary, summary of recommendations);
OSHA Hospitals eTool (central supply burns/cuts); 29 CFR 1910.1047; 21 CFR 880.6880; NIST US-to-metric table; VHA Directive 1116(2).
New refcache files (listed in tools/refcache/_pending/09-steam-sterilization.json): cdc_reach_autoclave_job_aid (CDC lab training job aid:
jacket and chamber gauges, door gasket, drain screen, opening the door) and osha_quickfacts_autoclaves (OSHA 3405).
CDC Tables 7 and 8 date from 2008 and are "modified from AAMI": values are printed in prose with "typically"/"follow the IFU", never as a reproduced table.
Cut for lack of a cached tier-1 source: the purpose of the steam jacket beyond "a steam-filled space with its own gauge", the thermostatic trap,
textile-above-metal mixed-load placement, and any "standard vs advanced" cycle definition beyond "follow the manufacturer's programmed cycle and the device IFU".
Calculation items: Q19 (F to C), Q37 (exposure plus dry time), Q48 (lb to kg). Roles only; no fictional names.
-->

# Chapter 9: Steam Sterilization: Sterilizers, Cycles, Loading and IUSS

Steam does most of the sterilizing in most hospitals. It is cheap, it leaves nothing toxic behind, and it kills bacterial spores quickly, which is why the exam spends a large share of its sterilization items on it. Steam also burns people, rusts instruments that leave the chamber wet, and fails quietly when air stays trapped in a pack or a drain clogs.

This chapter follows a steam load from the work area to the start button: staying safe at the sterilizer, getting the area and the machine ready, the high-temperature methods and how a steam sterilizer is built, the phases and types of cycles (including immediate-use steam sterilization), and how to check, prioritize and arrange a load, with its biological indicator in the right spot. What happens after the cycle ends (reading the printout, releasing or quarantining the load, failures and recalls) is Chapter 11. All of it is exam-level knowledge for a central service technician. In real practice the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern every step.

## Staying safe at the sterilizer (4.I.A, 4.I.B) {#ch09-safety}

**Heat is the main hazard.** CDC names two common steam sterilizing temperatures, 250 °F (121 °C) and 270 °F (132 °C), both far above the boiling point of water. [VERIFY: cdc_ds_steam_sterilization (two common steam-sterilizing temperatures)] OSHA's Hospitals eTool for central supply names the hazards at this station: burns from hot items coming out of a sterilizer, burns from the steam lines that feed it, and cuts from sharp instruments. [VERIFY: osha_etool_csupply_burns_cuts (Hazards)] CDC's own table of sterilization methods carries the same warning: steam can burn. [VERIFY: cdc_ds_sterilization_adv_disadv (Steam: potential for burns)]

**What OSHA requires and recommends.** Under 29 CFR 1910.132 the employer assesses the hazards and provides personal protective equipment (PPE) that employees then use. [VERIFY: osha_etool_csupply_burns_cuts (29 CFR 1910.132)] Under 29 CFR 1910.138(a) the employer requires hand protection when hands face thermal burns or severe cuts; gloves made for hot items and cut-resistant gloves for sorting sharps are OSHA's examples. [VERIFY: osha_etool_csupply_burns_cuts (29 CFR 1910.138(a))] OSHA's recommended work practices are simple:

- Start a cycle only once the door is shut and latched. [VERIFY: osha_quickfacts_autoclaves (door is closed and locked)]
- Let items cool before you take them out of the sterilizer. [VERIFY: osha_etool_csupply_burns_cuts (Do not remove items from sterilizers until cooled)]
- Keep your hands away from sharp ends and lift sharp instruments out of baskets with forceps or another tool. [VERIFY: osha_etool_csupply_burns_cuts (Use forceps or other devices)]

CDC's recommendations add that steam- or heat-sterilized items are cooled before anyone handles them or uses them in surgery. [VERIFY: cdc_ds_summary_recommendations (14.b)]

**Opening the door.** A CDC laboratory training job aid for a jacketed steam autoclave shows the safe sequence: confirm the chamber pressure gauge reads zero, put on heat-resistant gloves, stand clear of the door, and crack it open only slightly so the remaining steam escapes before the door is fully opened. That job aid is written for a laboratory waste autoclave, so follow your own sterilizer's IFU and your department's policy for the exact wait. [VERIFY: cdc_reach_autoclave_job_aid (Steps 19-23)] If the chamber gauge does not return to zero, you do not force the door; you tell your supervisor. [VERIFY: cdc_reach_autoclave_job_aid (Step 19 note)]

**Hot instruments can burn patients, too.** CDC describes two patients who were burned during surgery by instruments that came straight from a flash (immediate-use) cycle, and it advises staff to carry hot trays with heat-protective gloves. [VERIFY: cdc_ds_flash_sterilization (burns; heat-protective gloves)] How an instrument is cooled on the sterile field is the surgical team's decision; your part is to deliver it safely and say that it is hot.

**Exposure monitoring.** Steam itself is nontoxic to patients, staff and the environment. [VERIFY: cdc_ds_sterilization_adv_disadv (Steam: Nontoxic)] Personnel and area exposure monitoring in the sterilization area is about the chemical sterilants used in the low-temperature units nearby (Chapter 10). For ethylene oxide (EO), OSHA's standard, 29 CFR 1910.1047, caps an employee's exposure at an 8-hour time-weighted average of 1 ppm and at 5 ppm over any 15-minute sampling period (the excursion limit). [VERIFY: ecfr_29cfr1910_1047 (Permissible exposure limits; Excursion limit)] The employer runs the monitoring program. The technician wears any monitoring badge as directed and reports odors, alarms or leaks at once.

**Operating the equipment.** You run high-temperature sterilizers (steam, dry heat), low-temperature sterilizers and biological indicator incubators only after you have been trained on them. CDC recommends hands-on training, supervision until competency is documented for each task, and competency testing at hire and regularly afterward (annually is its example). [VERIFY: cdc_ds_summary_recommendations (19.a)] Cycle parameters come from the sterilizer manufacturer's instructions, not from habit or memory. [VERIFY: cdc_ds_summary_recommendations (14.i)] Steam is the method of choice for critical items that tolerate heat, steam, pressure and moisture; heat- or moisture-sensitive critical items go to a low-temperature technology such as EO or hydrogen peroxide gas plasma. [VERIFY: cdc_ds_summary_recommendations (14.a, 14.d)] Incubators must match the indicator: CDC states that steam indicators (*Geobacillus stearothermophilus*) incubate at 55-60 °C (131-140 °F) and EO and dry-heat indicators (*Bacillus atrophaeus*) at 35-37 °C (95-98.6 °F); always confirm against the indicator manufacturer's IFU. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: incubated at 55-60°C; 35-37°C)]

### Practice set: safety at the sterilizer (Q1-Q7)

**Q1.** A steam cycle has just ended and the chamber gauge reads zero. The OR is waiting for one of the trays. According to OSHA's work-practice guidance for central supply, what should the technician do with the load?

A. Let the items cool before taking them out of the sterilizer
B. Lift the waiting tray out barehanded while the wrap is still dry
C. Carry the hot tray straight to the OR while wearing exam gloves
D. Rest the tray on the sink edge so the wrap cools faster

### Answer key
**Q1: A** — Correct: OSHA's central supply guidance tells workers not to remove items from sterilizers until they have cooled. [VERIFY: osha_etool_csupply_burns_cuts (Do not remove items from sterilizers until cooled)] Why not the others: B handles hot metal with no hand protection, which 29 CFR 1910.138(a) is written to prevent; C moves the tray before it has cooled, and thin exam gloves are not heat protection; D sets a sterile package by a sink, where it can get wet and become contaminated.

<!-- TAG: s4 | OUTLINE: 4.I.A | TEACH: ch09-safety -->

**Q2.** Which pair of OSHA requirements obliges a facility to assess sterilizer-area hazards and to provide hand protection against thermal burns?

A. 29 CFR 1910.132 and 29 CFR 1910.138(a)
B. 29 CFR 1910.1047 and 29 CFR 1910.1048
C. 29 CFR 1910.151 and 29 CFR 1910.133
D. 29 CFR 1904.29 and 29 CFR 1904.33

### Answer key
**Q2: A** — Correct: 1910.132 requires the hazard assessment and PPE, and 1910.138(a) requires hand protection for thermal burns and cuts. [VERIFY: osha_etool_csupply_burns_cuts (29 CFR 1910.132; 29 CFR 1910.138(a))] Why not the others: B pairs the ethylene oxide and formaldehyde standards, which set chemical exposure limits instead of burn protection; C pairs the first-aid eyewash rule with eye and face protection, neither of which covers hands; D pairs OSHA's injury recordkeeping rules, which log injuries after they happen instead of requiring protection.

<!-- TAG: s4 | OUTLINE: 4.I.A | TEACH: ch09-safety -->

**Q3.** A technician is about to open a steam sterilizer at the end of a cycle. Which sequence matches the safe practice CDC's autoclave job aid demonstrates?

A. Open the door wide at once so the steam clears from the room quickly
B. Open the door as soon as the display says complete, whatever the gauge reads
C. Ask a coworker to open the door while you hold the cart steady
D. Check the chamber gauge reads zero, glove up, stand clear and crack the door

### Answer key
**Q3: D** — Correct: the job aid confirms zero chamber pressure, adds heat-resistant gloves, keeps the worker clear of the door and opens it only slightly so steam escapes first. [VERIFY: cdc_reach_autoclave_job_aid (Steps 19-22)] Why not the others: A releases a rush of steam toward the operator, the burn the slow opening is meant to prevent; B ignores the chamber gauge, which must read zero before the door opens; C still puts a person at the door without the gauge check or glove step.

<!-- TAG: s4 | OUTLINE: 4.I.A | TEACH: ch09-safety -->

**Q4.** A new technician asks why the department tracks ethylene oxide exposure in the sterilization area but not steam exposure. Which statement is accurate?

A. Steam leaves toxic residue on packs, so it is tracked through wipe tests
B. Steam is nontoxic, while EO has OSHA exposure limits under 29 CFR 1910.1047
C. EO exposure is tracked only when a steam sterilizer fails its daily test
D. Neither is tracked because both are sealed inside the chamber during a cycle

### Answer key
**Q4: B** — Correct: CDC lists steam as nontoxic to patients, staff and the environment, and OSHA's EO standard sets an 8-hour limit of 1 ppm and a 15-minute excursion limit of 5 ppm. [VERIFY: cdc_ds_sterilization_adv_disadv (Steam: Nontoxic)] [VERIFY: ecfr_29cfr1910_1047 (Permissible exposure limits)] Why not the others: A invents a toxic residue that steam does not leave; C ties EO monitoring to a steam test, when the EO standard applies wherever EO is used; D ignores that EO can escape during unloading and aeration, which is why OSHA set limits.

<!-- TAG: s4 | OUTLINE: 4.I.A | TEACH: ch09-safety -->

**Q5.** A technician has just transferred to the sterilization area and has never run its steam sterilizers. What does CDC recommend before the technician runs loads alone?

A. Reading the operator manual once and then running loads the same day
B. Hands-on training and supervised work until competency is documented
C. Watching one shift and then working alone if no alarms sounded
D. Passing a written quiz on sterilizer history before touching the controls

### Answer key
**Q5: B** — Correct: CDC wants hands-on training, supervised work until each task's competency is on record, and competency checks at hire and on a regular schedule. [VERIFY: cdc_ds_summary_recommendations (19.a)] Why not the others: A skips the hands-on and supervised stages CDC lists; C treats a quiet shift as proof of competency, which nothing documents; D tests history knowledge instead of the hands-on skill CDC wants checked.

<!-- TAG: s4 | OUTLINE: 4.I.B | TEACH: ch09-safety -->

**Q6.** A technician is setting up an incubator for steam-cycle biological indicators that contain *Geobacillus stearothermophilus*. Per CDC, which incubation temperature range fits these indicators?

A. 20-25 °C (68-77 °F)
B. 35-37 °C (95-98.6 °F)
C. 55-60 °C (131-140 °F)
D. 121-123 °C (250-254 °F)

### Answer key
**Q6: C** — Correct: CDC states that *G. stearothermophilus* indicators incubate at 55-60 °C, so the incubator must match the steam indicator and its IFU. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: incubated at 55-60°C)] Why not the others: A is room temperature, which no spore indicator in CDC's text uses; B is the range CDC gives for *Bacillus atrophaeus*, the EO and dry-heat organism; D is a gravity sterilizer operating range, which would kill the spores instead of growing survivors.

<!-- TAG: s4 | OUTLINE: 4.I.B | TEACH: ch09-safety -->

**Q7.** A cart of heat-sensitive critical items reaches the sterilizers, and the only machine open is a steam sterilizer. What fits CDC's guidance on choosing the method?

A. Run the items in steam on the shortest cycle to limit the damage
B. Run the items in steam as long as the door gasket looks undamaged
C. Hold them for a low-temperature method such as EO or gas plasma
D. Wrap them in extra layers so the steam reaches them more gently

### Answer key
**Q7: C** — Correct: CDC reserves steam for items that tolerate heat, steam, pressure and moisture and sends heat- or moisture-sensitive critical items to a low-temperature technology. [VERIFY: cdc_ds_summary_recommendations (14.a, 14.d)] Why not the others: A still exposes heat-sensitive items to steam temperatures, and a short cycle may not sterilize either; B judges the method by the sterilizer's condition instead of what the device can tolerate; D does nothing to lower the temperature the items reach inside the chamber.

<!-- TAG: s4 | OUTLINE: 4.I.B | TEACH: ch09-safety -->

## Getting the work area and the sterilizer ready (4.II.A, 4.II.B, 4.II.C) {#ch09-work-area}

**Stock the station before the first load.** A load that cannot be labeled, recorded or tested cannot be released, so check supplies at the start of the shift:

- **Recorder supplies.** The printout or chart is the steam sterilizer's mechanical monitor: it records the cycle's time and temperature, and the pressure is read from the gauge. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: temperature record chart (or computer printout))] Keep paper and ink (or ribbon) loaded so no cycle runs unrecorded.
- **Load labels and the label gun.** CDC recommends a load number on each sterilized item that names the sterilizer, the cycle or load, the day it was sterilized and, where a facility uses one, an expiration date. [VERIFY: cdc_ds_summary_recommendations (18.c)]
- **Indicators and test packs.** Chemical indicators, biological indicators (BIs) and test packs or process challenge devices must be the kind made for that sterilizer and cycle; CDC wants FDA-cleared spore products made for the kind of sterilizer and the cycles it runs. [VERIFY: cdc_ds_summary_recommendations (16.d)]
- **The cycle record.** For each cycle CDC lists what to record: which sterilizer and cycle ran, the load ID, what was in the load, the exposure time and temperature, who ran it (name or initials), plus what the mechanical, chemical and biological monitors showed. [VERIFY: cdc_ds_summary_recommendations (19.e)]

**Maintenance is scheduled and done by qualified people.** CDC wants sterilizers serviced on a schedule by qualified people working from the manufacturer's instructions, under a maintenance contract that keeps service records. [VERIFY: cdc_ds_summary_recommendations (19.i, 19.d)] The technician does not repair a sterilizer. Your daily part is the operator check the IFU and your department's policy assign, which typically includes:

- **The log.** Read the sterilizer log for errors or malfunction notes from the previous run before you start. [VERIFY: cdc_reach_autoclave_job_aid (Step 1: check the log)]
- **The door gasket.** Look for nicks, gouges and tears. A damaged gasket lets steam and pressure escape. [VERIFY: cdc_reach_autoclave_job_aid (Step 7)]
- **The drain screen.** The screen on the chamber floor keeps debris out of the drain line. A clogged drain can spoil air removal and drying and can stop the chamber from reaching its pressure and temperature, so a blocked drain is reported, not ignored. [VERIFY: cdc_reach_autoclave_job_aid (Step 10)]
- **The chamber.** Clean the chamber and carts only with the agents and at the intervals the sterilizer IFU names.

**Equipment functionality: alarms, printers, incubators.** A sterilizer that shows an error code, aborts a cycle or reads the wrong temperature or pressure is a sterilizer to stop using: you record what happened, tell your supervisor and follow the department's procedure; you do not clear alarms to "make it run". [VERIFY: cdc_reach_autoclave_job_aid (Step 16 note: inform your supervisor)] Each load is monitored with mechanical indicators (time, temperature, pressure) and chemical indicators, and items are not used if those indicators suggest the process was inadequate. [VERIFY: cdc_ds_summary_recommendations (16.b, 16.c)] A printer that jams or runs out mid-cycle therefore matters: without the record, nobody can confirm the parameters were met, so report it and follow policy for that load. A dynamic-air-removal (prevacuum) sterilizer also gets an air-removal (Bowie-Dick type) test on each day of use, ahead of the first real load; a sterilizer that fails it stays out of use until maintenance inspects it and it passes. [VERIFY: cdc_ds_steam_sterilization (Bowie-Dick test each day; do not use the sterilizer)] Chapter 11 covers that test in detail. Check the incubator's temperature reading against the range the BI manufacturer requires before you load indicators into it.

### Practice set: work area preparation (Q8-Q16)

**Q8.** At the start of the shift a technician checks the steam sterilizer station. Which supply, if missing, would leave the next cycle without its mechanical monitoring record?

A. The external chemical indicator tape for wrapped packs
B. The heat-resistant gloves used to unload the cart
C. The wire baskets used to hold loose small items
D. Paper and ink for the sterilizer's recording printer

### Answer key
**Q8: D** — Correct: the temperature chart or printout is the steam sterilizer's mechanical monitor of time and temperature, so the recorder must be stocked. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: temperature record chart (or computer printout))] Why not the others: A is a chemical indicator on the outside of packs, not the cycle's time and temperature record; B protects the worker but records nothing about the cycle; C holds items in the load and has no part in monitoring.

<!-- TAG: s4 | OUTLINE: 4.II.A | TEACH: ch09-work-area -->

**Q9.** A technician reloads the label gun for steam loads. According to CDC, what should the load label on a sterilized item identify?

A. The surgeon's name, the case time and the operating room number
B. The packer's initials only, since the sterilizer is recorded elsewhere
C. The tray's purchase date and the vendor who supplied the instruments
D. The sterilizer, the load or cycle number, the date and any expiration date

### Answer key
**Q9: D** — Correct: CDC's load number names the sterilizer, the cycle or load, the date of sterilization and, where a facility uses one, the expiration date. [VERIFY: cdc_ds_summary_recommendations (18.c)] Why not the others: A puts case scheduling details on the pack instead of the information that traces it to a load; B drops the sterilizer, load and date that make a recall possible; C records purchasing history, which does nothing to trace a sterilization cycle.

<!-- TAG: s4 | OUTLINE: 4.II.A | TEACH: ch09-work-area -->

**Q10.** While stocking the station, a technician finds a box of biological indicators labeled for a different kind of sterilizer than the steam units in the room. What does CDC's guidance point to?

A. Use them for steam loads as long as they have not expired
B. Use only FDA-cleared indicators made for the sterilizer type and its cycle
C. Use them every other week and the correct steam indicators in the weeks between
D. Use them in the incubator as controls instead of the steam lot

### Answer key
**Q10: B** — Correct: CDC wants an FDA-cleared spore product that is made for the kind of sterilizer and the cycle it runs. [VERIFY: cdc_ds_summary_recommendations (16.d)] Why not the others: A treats an unexpired date as enough, when the indicator is not designed for steam; C still monitors steam with the wrong indicator half the time; D uses a mismatched lot as a control, which cannot vouch for the steam lot's viability.

<!-- TAG: s4 | OUTLINE: 4.II.A | TEACH: ch09-work-area -->

**Q11.** During the daily operator check, a technician finds a small tear in the steam sterilizer's door gasket. Why does this matter?

A. A torn gasket changes the color of the external chemical indicators
B. A torn gasket blocks the drain screen so condensate cannot leave
C. A torn gasket is cosmetic and can wait for the next annual service
D. A torn gasket can let steam and pressure escape from the chamber

### Answer key
**Q11: D** — Correct: the closed door holds the chamber shut, and a damaged gasket can let steam and pressure escape, so the tear is reported and the sterilizer is checked by maintenance. [VERIFY: cdc_reach_autoclave_job_aid (Step 7 note)] Why not the others: A credits the gasket with an indicator effect it does not have; B confuses the gasket with the drain screen on the chamber floor; C treats a seal that holds pressure as cosmetic, when a leak can keep the chamber from its set conditions.

<!-- TAG: s4 | OUTLINE: 4.II.B | TEACH: ch09-work-area -->

**Q12.** Before the first load, a technician pulls out the chamber's drain screen and finds it packed with lint and label scraps. What problem can a blocked drain cause?

A. Poor air removal and drying, and a chamber that misses its set conditions
B. A faster cycle, because condensate stays in the chamber and heats the load longer
C. Brighter color change on the internal chemical indicators in the load
D. Higher jacket pressure that shortens the exposure phase on its own

### Answer key
**Q12: A** — Correct: a clogged or blocked drain can spoil air removal and drying and can keep the steam from reaching the right pressure and temperature, so it is cleared per the IFU or reported. [VERIFY: cdc_reach_autoclave_job_aid (Step 10 caution)] Why not the others: B gets the effect backward, since trapped condensate and air slow and spoil a cycle; C treats a blockage as something that improves indicator results, when it can cause failures; D invents a link between the drain and the jacket gauge that the sterilizer does not have.

<!-- TAG: s4 | OUTLINE: 4.II.B | TEACH: ch09-work-area -->

**Q13.** A steam sterilizer is due for its scheduled preventive maintenance. Who should perform it, according to CDC?

A. The technician who runs the most loads on that sterilizer
B. Qualified personnel following the manufacturer's instructions
C. The infection preventionist during annual rounds of the department
D. Any staff member who has read the operator section of the manual

### Answer key
**Q13: B** — Correct: CDC assigns scheduled sterilizer servicing to qualified people working from the manufacturer's instructions, with service records kept. [VERIFY: cdc_ds_summary_recommendations (19.i, 19.d)] Why not the others: A confuses frequent operation with being qualified to service the machine; C gives a maintenance task to the infection preventionist, whose rounds review practice instead of servicing equipment; D treats reading the operator section as maintenance training.

<!-- TAG: s4 | OUTLINE: 4.II.B | TEACH: ch09-work-area -->

**Q14.** Halfway through a cycle, a steam sterilizer stops and shows an error code. What is the technician's correct first response?

A. Record what happened, tell the supervisor and follow the department procedure
B. Clear the code and restart the same cycle so the case is not delayed
C. Open the door at once to check whether the packs inside are wet
D. Move the load to the next sterilizer and leave the error code for the next shift to sort out

### Answer key
**Q14: A** — Correct: when a sterilizer misbehaves, CDC's job aid has the operator inform the supervisor and follow the written procedure; the technician documents and reports instead of repairing or overriding. [VERIFY: cdc_reach_autoclave_job_aid (Step 16 note)] Why not the others: B overrides a fault that may mean the sterilizer cannot reach its conditions; C opens a chamber that may still be under pressure, a burn hazard; D hides a malfunction from the people who must fix it and from the log.

<!-- TAG: s4 | OUTLINE: 4.II.C | TEACH: ch09-work-area -->

**Q15.** A prevacuum steam sterilizer has been switched on for the day. Which test does CDC say it gets on each day of use, ahead of the first real load?

A. A biological indicator incubated for 7 days
B. A leak check of the door with soapy water
C. A wipe test of the chamber walls for residue
D. An air-removal test of the Bowie-Dick type

### Answer key
**Q15: D** — Correct: CDC calls for a Bowie-Dick type air-removal test on every day a prevacuum sterilizer runs, ahead of that day's first real load. [VERIFY: cdc_ds_steam_sterilization (each day the vacuum-type steam sterilizer is used)] Why not the others: A names a biological test, which checks lethality on a different schedule instead of daily air removal; B is not a test CDC describes for steam sterilizers; C checks surfaces instead of whether air is removed from the chamber.

<!-- TAG: s4 | OUTLINE: 4.II.C | TEACH: ch09-work-area -->

**Q16.** The recording printer on a steam sterilizer ran out of paper partway through a cycle, so there is no record of time and temperature for that load. Why is this a problem?

A. The chemical indicators inside the packs will not change color without the printer running
B. The load must be resterilized in a different method such as EO
C. The mechanical monitor is missing, so nobody can confirm the cycle parameters
D. The biological indicator cannot be incubated until the printout is found

### Answer key
**Q16: C** — Correct: each load is monitored with mechanical indicators of time, temperature and pressure, and items are not used when those monitors suggest inadequate processing, so a missing record is reported and handled by policy. [VERIFY: cdc_ds_summary_recommendations (16.b, 16.c)] Why not the others: A ties indicator chemistry to the printer, when indicators react to conditions in the chamber; B jumps to a different method that the items may not be labeled or packaged for; D links incubation to the printout, which it does not depend on.

<!-- TAG: s4 | OUTLINE: 4.II.C | TEACH: ch09-work-area -->

## High-temperature methods: steam and dry heat (4.IV.A) {#ch09-high-temp}

**Why steam is first choice.** CDC calls saturated steam under pressure the most widely used and most dependable sterilization method: it is nontoxic, inexpensive, kills microbes (spores included) quickly, and heats and penetrates fabrics fast. [VERIFY: cdc_ds_steam_sterilization (Overview: most widely used and the most dependable)] CDC's comparison table adds that, of the methods it lists, steam is the least affected by organic and inorganic soil, and that it penetrates packaging and device lumens. [VERIFY: cdc_ds_sterilization_adv_disadv (Steam advantages)] It is the preferred method for critical instruments that are not harmed by heat, steam, pressure or moisture. [VERIFY: cdc_ds_summary_recommendations (14.a)] Moist heat kills by coagulating and denaturing the enzymes and structural proteins inside microbes, and moisture lowers the temperature at which that happens. [VERIFY: cdc_ds_steam_sterilization (Mode of Action)]

**The four things a steam cycle needs.** CDC lists steam, pressure, temperature and time. Steam has to touch every surface of every item, at the set temperature and pressure, for the full set time. [VERIFY: cdc_ds_steam_sterilization (four parameters of steam sterilization)] Pressure is not the killer itself; it is how the sterilizer pushes steam to temperatures well above boiling. The steam should be dry saturated steam: CDC's glossary says its dryness fraction, the share of the steam that is dry vapor instead of water droplets, should not fall below 97%. [VERIFY: cdc_ds_glossary (Steam quality: should not fall below 97%)]

**Temperatures you will see.** The two common steam temperatures are 250 °F (121 °C) and 270 °F (132 °C). [VERIFY: cdc_ds_steam_sterilization (two common steam-sterilizing temperatures)] To convert a Fahrenheit reading to Celsius, subtract 32 and multiply by 5/9; to go the other way, multiply by 9/5 and add 32.

**Where steam falls short.** CDC's comparison table lists the downsides: steam damages heat-sensitive instruments, repeated cycles can harm microsurgical instruments, items that come out wet can rust, and there is a burn risk. [VERIFY: cdc_ds_sterilization_adv_disadv (Steam disadvantages)]

**Dry heat.** Hot-air sterilization is for materials that moist heat would damage or that steam cannot penetrate, such as powders, petroleum products and some sharp instruments. It is nontoxic and does not corrode metal or sharp edges, but heat moves slowly, so cycles are long and the high temperatures rule out most materials. [VERIFY: cdc_ds_other_sterilization_methods (Dry-Heat Sterilizers)] CDC gives the most common pairs as 60 minutes at 340 °F (170 °C), 120 minutes at 320 °F (160 °C) and 150 minutes at 300 °F (150 °C); the hotter the air, the shorter the time. Follow the dry-heat sterilizer's and the device's IFU. [VERIFY: cdc_ds_other_sterilization_methods (170°C (340°F) for 60 minutes)] A static-air (oven-type) unit heats by gravity convection from coils in its base and is slower and less even; a forced-air unit uses a blower to circulate hot air quickly and more uniformly. [VERIFY: cdc_ds_other_sterilization_methods (static-air type and the forced-air type)] Dry heat is monitored with *Bacillus atrophaeus* spores, the same organism used for EO. [VERIFY: cdc_ds_sterilizing_practices (B. atrophaeus spores ... ETO and dry heat)]

## Anatomy of a steam sterilizer (4.IV.C) {#ch09-anatomy}

The FDA classifies the steam sterilizer (autoclave), a device that sterilizes medical products with pressurized steam, as a Class II device under 21 CFR 880.6880. [VERIFY: ecfr_21cfr880_6880 ((a) Identification; (b) Class II)] Large hospital units differ by maker, but the parts the exam names are common to most:

- **Chamber.** The space that holds the load on its shelves or cart. Its own **chamber pressure gauge** shows the pressure inside it during the cycle, and that gauge must read zero before the door is opened. [VERIFY: cdc_reach_autoclave_job_aid (Step 5)]
- **Jacket.** In a jacketed sterilizer, a steam-filled space surrounds the chamber. It has a separate **jacket pressure gauge**, so the jacket reading and the chamber reading are two different numbers; check the expected jacket reading in the manufacturer's guide. [VERIFY: cdc_reach_autoclave_job_aid (Step 4)]
- **Door and door gasket.** The closed door shuts the chamber off from the room and holds the steam in. The gasket is the seal, so it is inspected for nicks, gouges and tears. [VERIFY: cdc_reach_autoclave_job_aid (Steps 6-7)]
- **Drain and drain screen.** The drain sits in the chamber floor. In a gravity sterilizer, steam comes in at the top or sides and, since it is lighter than air, drives the air down and out by way of the drain. [VERIFY: cdc_ds_steam_sterilization (forces air out the bottom of the chamber through the drain vent)] The drain screen keeps debris out of the drain line. [VERIFY: cdc_reach_autoclave_job_aid (Step 10)] CDC treats the front bottom of the chamber, close to the drain, as the hardest place to sterilize, which is why the biological test pack goes there. [VERIFY: cdc_ds_sterilizing_practices (front, bottom section of the sterilizer, near the drain)]
- **Vacuum pump or ejector.** A prevacuum sterilizer adds one, which clears air out of the chamber and the packs before steam comes in. [VERIFY: cdc_ds_steam_sterilization (fitted with a vacuum pump (or ejector))]
- **Controls and recorder.** The control panel selects the cycle, and the printer or chart records time, temperature and pressure for each load (the mechanical monitor). [VERIFY: cdc_ds_glossary (Mechanical indicator: graphs, gauges, printouts)]

**Tabletop units.** A tabletop steam sterilizer is a compact gravity-displacement unit with a chamber of no more than 2 cubic feet that makes its own steam from distilled or deionized water poured into it. [VERIFY: cdc_ds_glossary (Tabletop steam sterilizer)] Clinics use them for small instruments, and they are monitored with mechanical, chemical and biological indicators like any other sterilizer. [VERIFY: cdc_ds_steam_sterilization (Portable (table-top) steam sterilizers)]

Figure F8 names the main parts of a jacketed steam sterilizer.

![Figure F8. Cutaway of a jacketed steam sterilizer: chamber and load cart, jacket, pressure gauges, door and gasket, drain screen and drain, vacuum pump or ejector, and the control panel with its recording printer.](../figures/src/f08-steam-sterilizer.svg "Figure F8"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: methods and the machine (Q17-Q26)

**Q17.** A trainee lists what a steam cycle must deliver to every surface of every item. Which list matches CDC's four parameters of steam sterilization?

A. Steam, detergent, temperature and time
B. Steam, pressure, temperature and time
C. Vacuum, humidity, temperature and drying
D. Pressure, ventilation, aeration and time

### Answer key
**Q17: B** — Correct: CDC names steam, pressure, temperature and time as the four parameters of steam sterilization. [VERIFY: cdc_ds_steam_sterilization (four parameters of steam sterilization)] Why not the others: A puts detergent, a cleaning step, in place of pressure; C lists features of some cycles, such as vacuum and drying, instead of the four parameters; D adds aeration and ventilation, which belong to EO processing, and drops steam itself.

<!-- TAG: s4 | OUTLINE: 4.IV.A | TEACH: ch09-high-temp -->

**Q18.** A pharmacy asks central service to sterilize a sealed jar of petroleum-based ointment base. Which method fits CDC's description of what this kind of material needs?

A. A gravity steam cycle at 250 °F (121 °C)
B. A prevacuum steam cycle at 270 °F (132 °C)
C. An immediate-use steam cycle in an open tray
D. Dry heat, because steam cannot penetrate it

### Answer key
**Q18: D** — Correct: CDC reserves dry heat for materials that moist heat would damage or cannot penetrate, and lists petroleum products and powders as examples. [VERIFY: cdc_ds_other_sterilization_methods (powders, petroleum products, sharp instruments)] Why not the others: A relies on steam contact that an oily, water-repelling material blocks; B uses a faster steam cycle but still depends on steam reaching the material; C adds the drawbacks of an unwrapped immediate-use cycle to the same penetration problem.

<!-- TAG: s4 | OUTLINE: 4.IV.A | TEACH: ch09-high-temp -->

**Q19.** A sterilizer's display shows 270 °F. A visiting nurse asks what that is in Celsius. Rounded to one decimal place, what is the answer?

A. 119 °C
B. 121.1 °C
C. 132.2 °C
D. 150 °C

### Answer key
**Q19: C** — Correct: subtract 32 and multiply by 5/9: 270 - 32 = 238, and 238 x 5 / 9 = 132.2 °C, which matches CDC's pairing of 270 °F with 132 °C. [VERIFY: cdc_ds_steam_sterilization (132°C (270°F))] Why not the others: A halves the difference as a shortcut, 238 / 2 = 119, instead of multiplying by 5/9; B is the Celsius value for 250 °F, the lower common steam temperature; D skips subtracting 32 and converts the whole reading, 270 x 5 / 9 = 150.

<!-- TAG: s4 | OUTLINE: 4.IV.A | TEACH: ch09-high-temp -->

**Q20.** A dry-heat sterilizer is set to 340 °F (170 °C). Using CDC's most common time and temperature pairs, how long is the exposure at that temperature?

A. 30 minutes
B. 60 minutes
C. 120 minutes
D. 150 minutes

### Answer key
**Q20: B** — Correct: CDC pairs 340 °F (170 °C) with a 60-minute exposure among its common hot-air settings; always follow the sterilizer's and the device's IFU. [VERIFY: cdc_ds_other_sterilization_methods (170°C (340°F) for 60 minutes)] Why not the others: A falls below every dry-heat time CDC lists; C is the time CDC pairs with the lower 160 °C (320 °F) setting; D is the time CDC pairs with 150 °C (300 °F), the coolest setting.

<!-- TAG: s4 | OUTLINE: 4.IV.A | TEACH: ch09-high-temp -->

**Q21.** A set of fine microsurgical instruments keeps coming back with rust spots and worn tips after many steam cycles. Which steam disadvantage in CDC's comparison table explains this?

A. Repeated cycles damage microsurgical instruments, and wet items can rust
B. Steam leaves a toxic residue that slowly eats into the stainless steel of fine tips
C. Steam is slowed so much by soil that it never reaches fine tips
D. Steam requires a long aeration period that keeps the metal damp

### Answer key
**Q21: A** — Correct: CDC lists damage to microsurgical instruments from repeated exposure and wet instruments that rust among steam's disadvantages. [VERIFY: cdc_ds_sterilization_adv_disadv (Steam disadvantages)] Why not the others: B contradicts CDC, which calls steam nontoxic; C overstates the soil effect, since CDC rates steam the least affected by soils of the methods listed; D borrows aeration from EO processing, which steam does not need.

<!-- TAG: s4 | OUTLINE: 4.IV.A | TEACH: ch09-high-temp -->

**Q22.** Engineering reports that the steam reaching the sterilizers carries too many water droplets. Below what dryness fraction does CDC's glossary say steam quality should not fall?

A. 50 %
B. 85 %
C. 97 %
D. 100 %

### Answer key
**Q22: C** — Correct: CDC's glossary says the dryness fraction of steam for sterilization should not fall below 97%. [VERIFY: cdc_ds_glossary (Steam quality: should not fall below 97%)] Why not the others: A would allow half the steam to be water, far wetter than CDC accepts; B is still below the floor CDC states; D sets an ideal of no water at all, which is not the floor CDC gives.

<!-- TAG: s4 | OUTLINE: 4.IV.A | TEACH: ch09-high-temp -->

**Q23.** A technician's daily check of a jacketed steam sterilizer shows two pressure gauges on the front panel. What does each one show?

A. One shows incoming water pressure and the other shows the speed of the vacuum pump
B. One shows chamber temperature and the other shows drying time remaining
C. One shows pressure in the jacket and the other shows pressure in the chamber
D. Both show the chamber, one as a backup in case the first one fails

### Answer key
**Q23: C** — Correct: a jacketed autoclave has a jacket pressure gauge for the steam-filled space around the chamber and a separate chamber pressure gauge for the chamber itself. [VERIFY: cdc_reach_autoclave_job_aid (Steps 4-5)] Why not the others: A names readings that are not what these two gauges display; B mixes up a pressure gauge with temperature and timer readouts; D misses that the jacket has its own gauge with its own expected reading.

<!-- TAG: s4 | OUTLINE: 4.IV.C | TEACH: ch09-anatomy -->

**Q24.** In a gravity-displacement steam sterilizer, where does the air in the chamber leave as steam comes in?

A. Down and out of the chamber by way of the drain
B. Out the top of the chamber through the door seal
C. Into the jacket through openings in the chamber wall
D. Into the vacuum pump before any steam is admitted

### Answer key
**Q24: A** — Correct: steam comes in at the top or sides and, since it is lighter than air, drives the air down and out by way of the drain. [VERIFY: cdc_ds_steam_sterilization (forces air out the bottom of the chamber through the drain vent)] Why not the others: B treats the door seal as an exit, when it is meant to keep steam and pressure in; C invents a path into the jacket, which is separate from the chamber; D describes a prevacuum sterilizer, which a gravity unit does not have.

<!-- TAG: s4 | OUTLINE: 4.IV.C | TEACH: ch09-anatomy -->

**Q25.** An outpatient clinic uses a compact steam sterilizer that is filled by hand with distilled water. How does CDC's glossary describe this kind of unit?

A. A prevacuum unit of any chamber size that is piped to the hospital's steam supply
B. A dry-heat oven that adds a little water for faster heating
C. A low-temperature unit that uses water vapor instead of steam
D. A gravity unit of no more than 2 cubic feet that makes its own steam

### Answer key
**Q25: D** — Correct: CDC defines the tabletop steam sterilizer as a compact gravity-displacement unit of no more than 2 cubic feet that generates its own steam from added distilled or deionized water. [VERIFY: cdc_ds_glossary (Tabletop steam sterilizer)] Why not the others: A gives it a vacuum system and house steam, the opposite of a self-contained gravity unit; B calls it dry heat, which uses hot air instead of steam; C calls it low-temperature, when it sterilizes with steam under pressure.

<!-- TAG: s4 | OUTLINE: 4.IV.C | TEACH: ch09-anatomy -->

**Q26.** Which part does a prevacuum steam sterilizer have that a basic gravity-displacement sterilizer does not?

A. A vacuum pump or ejector that clears air before steam comes in
B. A door gasket that seals the chamber during the cycle
C. A drain in the chamber floor where air and condensate leave
D. A chamber pressure gauge that reads zero after exhaust

### Answer key
**Q26: A** — Correct: CDC says a prevacuum unit is like a gravity unit with one addition, a vacuum pump or ejector that clears air out before steam comes in. [VERIFY: cdc_ds_steam_sterilization (fitted with a vacuum pump (or ejector))] Why not the others: B is on every steam sterilizer, since every chamber must be sealed; C is shared by both designs, and the gravity design depends on it to push air out; D is also a common part, since every chamber needs its pressure shown.

<!-- TAG: s4 | OUTLINE: 4.IV.C | TEACH: ch09-anatomy -->

## Phases of a steam cycle (4.IV.D) {#ch09-phases}

Departments and printouts name the stages of a steam cycle in slightly different words, but every cycle moves through the same four jobs. Your sterilizer's IFU and its printout use the names that apply to your machine.

1. **Conditioning (air removal and heat-up).** Air is the enemy of steam contact, so the cycle starts by getting rid of it while the load heats. A gravity cycle lets incoming steam push air out through the drain. [VERIFY: cdc_ds_glossary (Sterilizer, gravity-displacement type)] A prevacuum cycle swings between vacuum and steam pressure one or more times at the start, pulling air out of the chamber and out of the packs. [VERIFY: cdc_ds_glossary (Sterilizer, prevacuum type)] A steam-flush pressure-pulse cycle alternates bursts of steam with pressure pulses while staying above room pressure. [VERIFY: cdc_ds_glossary (Sterilizer, steam-flush pressure-pulse type)]
2. **Exposure.** The period during which the items sit in saturated steam at the set temperature; that period is the exposure time. [VERIFY: cdc_ds_glossary (Exposure time)]
3. **Exhaust.** Steam is released and the chamber returns toward room pressure. The chamber pressure gauge must read zero before the door is opened. [VERIFY: cdc_reach_autoclave_job_aid (Step 19)]
4. **Drying.** A prevacuum sterilizer typically draws one more vacuum after exposure, which helps the load dry faster. [VERIFY: cdc_ds_glossary (accelerated drying of fabric loads)] Drying times are part of the cycle the manufacturer validated; CDC's minimum-cycle table lists drying times next to exposure times, typically from 5 up to 30 minutes depending on sterilizer type and load. [VERIFY: cdc_ds_steam_cycle_times (Drying time)]

Figure F9 plots these four phases as chamber pressure over time.

![Figure F9. Chamber pressure over a dynamic-air-removal (prevacuum) cycle: conditioning pulses, exposure plateau, exhaust and drying (schematic, no values).](../figures/src/f09-cycle-phases.svg "Figure F9"){width=6.5in}

*Figure: original illustration by the author.*

## Types of steam cycles, including IUSS (4.IV.E) {#ch09-cycle-types}

**Gravity displacement.** Steam enters and pushes air out through the drain. CDC lists their main uses as lab culture media, water, drug products, regulated medical waste, and nonporous items that steam can touch directly; in porous loads, trapped air makes steam penetration slow. [VERIFY: cdc_ds_steam_sterilization (gravity displacement autoclaves are primarily used)] CDC's glossary gives typical gravity operating temperatures of 250-254 °F (121-123 °C) and 270-275 °F (132-135 °C). [VERIFY: cdc_ds_glossary (Sterilizer, gravity-displacement type)]

**Dynamic air removal.** CDC uses this as the umbrella for two designs that remove air actively. [VERIFY: cdc_ds_glossary (Steam sterilization, dynamic air removal type)]

- **Prevacuum.** A vacuum pump clears the air first, so steam gets into even porous loads almost at once. [VERIFY: cdc_ds_steam_sterilization (nearly instantaneous steam penetration)] Typical operating temperatures are 270-275 °F (132-135 °C) and, on some units, 285-291 °F (141-144 °C). [VERIFY: cdc_ds_glossary (Sterilizer, prevacuum type)]
- **Steam-flush pressure-pulse (SFPP).** Repeated bursts of steam and pressure pulses push the air out while the chamber stays above room pressure, so a leak cannot draw room air in. CDC gives typical SFPP settings of 270-275 °F (132-135 °C) and an exposure of 3-4 minutes for instruments and porous loads. [VERIFY: cdc_ds_steam_sterilization (steam flush-pressure pulsing; 3 to 4 minutes)]

**Minimum cycle times, as CDC reports them.** CDC's Table 7 (2008, adapted from AAMI) lists typical minimum exposure times for wrapped items. In a gravity sterilizer: wrapped instruments 30 minutes at 250 °F (121 °C) or 15 minutes at 270 °F (132 °C), dried 15-30 minutes; textile packs 30 minutes at 250 °F or 25 minutes at 270 °F, dried 15 minutes. In a dynamic-air-removal (prevacuum) sterilizer: wrapped instruments 4 minutes at 270 °F, dried 20-30 minutes; textile packs 4 minutes at 270 °F, dried 5-20 minutes. [VERIFY: cdc_ds_steam_cycle_times (Table 7)] Exposure time also changes with what the item is made of, whether it has lumens, and whether it is wrapped. [VERIFY: cdc_ds_steam_sterilization (sterilization times vary depending on the type of item)]

**Standard and extended (advanced) cycles.** Modern sterilizers come with cycles the manufacturer has programmed and validated for particular load types, and some devices' IFUs call for a longer exposure or drying time than the sterilizer's standard cycle. CDC's rule is to follow the times, temperatures and other parameters recommended by whoever made the instrument, the sterilizer, and the wrap or container. [VERIFY: cdc_ds_summary_recommendations (14.c)] If those instructions conflict, CDC recommends resolving it by contacting both manufacturers, which in practice is the lead tech's or manager's job, not a guess at the control panel. [VERIFY: cdc_ds_summary_recommendations (19.b)]

**Immediate-use steam sterilization (IUSS).** CDC's guideline still calls it "flash" sterilization: steam sterilization of an unwrapped item for immediate use, or of an item in a covered rigid container built to let steam in fast. [VERIFY: cdc_ds_glossary (Flash sterilization)] Newer documents call it immediate-use steam sterilization (IUSS); the VA's sterile processing directive, for example, limits IUSS to trained, competent staff and requires the IUSS measures to be reported every month for review. [VERIFY: va_vha_directive_1116 (7.a(1), 7.a(3))] CDC's Table 8 gives example IUSS parameters at 270 °F (132 °C): in a gravity sterilizer, 3 minutes for nonporous items only and 10 minutes when porous items (such as rubber, plastic or lumened items) go in with them; in a prevacuum sterilizer, 3 minutes for nonporous items and 4 minutes for mixed loads; in an SFPP sterilizer, per the manufacturer's instructions. [VERIFY: cdc_ds_flash_parameters (Table 8)] The device and container IFUs govern.

The rules the exam expects you to know, from CDC's recommendations:

- Use IUSS for items that will be used immediately, such as an instrument dropped during a case, or for items that cannot be wrapped, sterilized and stored ahead of the case. [VERIFY: cdc_ds_summary_recommendations (13.e, 13.f)]
- Never treat it as a shortcut, a stand-in for owning enough sets, or a time saver. [VERIFY: cdc_ds_summary_recommendations (13.b)]
- Clean the item first, use only containers cleared for IUSS, protect the item from contamination on the way to the patient, and monitor the cycle with mechanical, chemical and biological monitors. [VERIFY: cdc_ds_summary_recommendations (13.c)] Packaging or containers go into an IUSS cycle only when both the sterilizer and the container are designed for it. [VERIFY: cdc_ds_summary_recommendations (13.d)]
- Do not use IUSS for implants unless it cannot be avoided. [VERIFY: cdc_ds_summary_recommendations (13.a)] When it cannot be avoided, keep the load identification, the patient's name or identifier and the biological indicator result, so the item can be traced to the patient. [VERIFY: cdc_ds_flash_sterilization (recordkeeping ... load identification, patient's name/hospital identifier)]

### Practice set: cycle phases and cycle types (Q27-Q37)

**Q27.** On a steam sterilizer printout, which phase is the period during which the load sits in saturated steam at the set temperature, the time that counts toward sterilization?

A. Conditioning
B. Exhaust
C. Drying
D. Exposure

### Answer key
**Q27: D** — Correct: CDC's glossary describes exposure time as the stretch when the load sits in saturated steam at the set temperature. [VERIFY: cdc_ds_glossary (Exposure time)] Why not the others: A is the air-removal and heat-up stage that comes before exposure; B releases the steam and brings the chamber back toward room pressure; C removes moisture after exposure has ended.

<!-- TAG: s4 | OUTLINE: 4.IV.D | TEACH: ch09-phases -->

**Q28.** During the first minutes of a prevacuum cycle, the chamber pressure swings repeatedly up and down on the printout. What is the sterilizer doing?

A. Exhausting steam so that the door can be opened safely at the end
B. Holding the load at sterilizing temperature
C. Pulling a final vacuum to dry the textile packs
D. Removing air from the chamber and load before exposure

### Answer key
**Q28: D** — Correct: early swings between vacuum and steam pressure are how a prevacuum unit pulls air out during conditioning. [VERIFY: cdc_ds_glossary (Sterilizer, prevacuum type)] Why not the others: A describes exhaust, which comes after exposure; B describes exposure, a steady plateau instead of swings; C describes drying, which happens at the end of the cycle.

<!-- TAG: s4 | OUTLINE: 4.IV.D | TEACH: ch09-phases -->

**Q29.** The exhaust phase has ended and the cycle display reads complete. What should the technician confirm before opening the door?

A. The chamber pressure gauge reads zero
B. The jacket pressure gauge reads zero
C. The biological indicator has turned negative
D. The drying phase was skipped to save time

### Answer key
**Q29: A** — Correct: the chamber pressure gauge must read zero before the sterilizer is opened, and if it does not, you report it to your supervisor. [VERIFY: cdc_reach_autoclave_job_aid (Step 19)] Why not the others: B reads the jacket, which may stay pressurized and does not show chamber pressure; C confuses a BI result, which takes incubation time, with a door check; D describes skipping a cycle phase, which is not a door-safety check at all.

<!-- TAG: s4 | OUTLINE: 4.IV.D | TEACH: ch09-phases -->

**Q30.** Why does a prevacuum steam sterilizer typically pull a further vacuum at the very end of its cycle?

A. To check whether the door gasket is leaking
B. To remove air before the exposure phase begins
C. To speed the drying of the load before unloading
D. To cool the chamber so the BI can be read

### Answer key
**Q30: C** — Correct: CDC's glossary explains that a prevacuum unit draws one more vacuum once exposure ends, which helps fabric loads dry faster. [VERIFY: cdc_ds_glossary (accelerated drying of fabric loads)] Why not the others: A describes a leak test, which is run on its own and not as the end of every cycle; B describes conditioning at the start of the cycle; D ties the vacuum to reading a BI, which is incubated after the cycle.

<!-- TAG: s4 | OUTLINE: 4.IV.D | TEACH: ch09-phases -->

**Q31.** Which load is CDC's example of what gravity-displacement sterilizers are mainly used for?

A. Dense wrapped textile packs that need fast and complete steam penetration throughout
B. Laboratory media, water and nonporous items steam can reach directly
C. Heat-sensitive plastic devices that cannot tolerate 270 °F
D. Long narrow-lumen devices that need forced flow of steam

### Answer key
**Q31: B** — Correct: CDC names lab culture media, water, drug products, regulated medical waste and nonporous items that steam touches directly as the main gravity loads. [VERIFY: cdc_ds_steam_sterilization (gravity displacement autoclaves are primarily used)] Why not the others: A is the porous load that trapped air slows down in a gravity unit; C needs a low-temperature method, not any steam cycle; D is a narrow-lumen challenge that gravity air removal handles poorly.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

**Q32.** A steam-flush pressure-pulse sterilizer develops a small air leak. Why does CDC say the leak does not affect its air removal?

A. Its vacuum pump runs harder to make up for the leak
B. Its exposure time doubles automatically when a leak is found
C. Its chamber stays above atmospheric pressure the whole time
D. Its drain closes during air removal so no air can enter

### Answer key
**Q32: C** — Correct: SFPP clears air while the chamber stays above room pressure, so a leak pushes steam out instead of drawing air in. [VERIFY: cdc_ds_steam_sterilization (steam in the sterilizing chamber is always above atmospheric pressure)] Why not the others: A gives SFPP a vacuum pump, which it does not need; B invents an automatic extension that CDC does not describe; D closes the drain, the very path air must take to leave.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

**Q33.** In CDC's minimum cycle table, what is the exposure time for wrapped instruments in a dynamic-air-removal (prevacuum) sterilizer at 270 °F (132 °C)?

A. 3 minutes
B. 4 minutes
C. 10 minutes
D. 15 minutes

### Answer key
**Q33: B** — Correct: CDC's Table 7 lists 4 minutes at 270 °F for wrapped instruments in a prevacuum sterilizer; follow the sterilizer's and the device's IFU. [VERIFY: cdc_ds_steam_cycle_times (Table 7: Dynamic-air-removal, wrapped instruments, 4 min)] Why not the others: A is CDC's example immediate-use time for unwrapped nonporous items, not wrapped ones; C is CDC's example immediate-use time for a mixed load in a gravity sterilizer; D is the gravity time for wrapped instruments at 270 °F.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

**Q34.** Midway through a case, the only sterile hemostat of its kind drops to the floor and the surgeon needs it again within minutes. Which use of steam sterilization fits CDC's guidance?

A. Wrap it, run a full prevacuum cycle and send it after the BI reads negative
B. Wipe it with alcohol and return it to the field because it touched the floor briefly
C. Clean it and run it in an immediate-use cycle for use right away
D. Send it to low-temperature sterilization because it is now contaminated

### Answer key
**Q34: C** — Correct: CDC accepts an immediate-use cycle when an item is needed at once, and a dropped instrument is its example; the item is cleaned first. [VERIFY: cdc_ds_summary_recommendations (13.e, 13.c)] Why not the others: A is the preferred route for routine work but would not return the instrument in minutes; B returns a contaminated critical item without sterilizing it; D sends a heat-tolerant item away from steam, the method CDC prefers when heat is not a problem.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

**Q35.** The OR asks central service to run a set through immediate-use cycles every morning because the department owns only one set and the first two cases both need it. How does this fit CDC's recommendations?

A. It is acceptable if each cycle uses a BI that reads in one hour
B. It is acceptable if a rigid container is used for each cycle
C. It is not acceptable, because IUSS should not replace buying enough sets
D. It is not acceptable, because IUSS may be used only for urgently needed implant devices

### Answer key
**Q35: C** — Correct: CDC rules out immediate-use cycles as a shortcut, as a stand-in for owning enough sets, and as a way to gain time. [VERIFY: cdc_ds_summary_recommendations (13.b)] Why not the others: A treats a rapid BI as permission, when the purpose of the request is the problem; B treats a container as permission, which does not change the reason for the request; D reverses CDC, which says not to use IUSS for implants unless unavoidable.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

**Q36.** A bone screw has to go through an immediate-use cycle because there is no other way to have it for the case. Which records does CDC call essential?

A. Load identification, the patient's name or identifier, and the BI result
B. Only the time the cycle started, written on the tray tag
C. The surgeon's preference card and the instrument's purchase date
D. The sterilizer's serial number, the room temperature at loading and the shift

### Answer key
**Q36: A** — Correct: when an implant must go through IUSS, CDC calls load identification, the patient's name or hospital identifier and the BI result essential for tracing the item back to the person who received it. [VERIFY: cdc_ds_flash_sterilization (recordkeeping ... load identification, patient's name/hospital identifier, and biological indicator result)] Why not the others: B records a start time but cannot link the load to the patient or its test result; C records preferences and purchasing, which trace nothing about sterilization; D records equipment and room details instead of the load, the patient and the BI.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

**Q37.** A textile pack is run in a gravity-displacement sterilizer at 250 °F (121 °C). Using the exposure and drying times in CDC's minimum cycle table, how many minutes do exposure and drying take together?

A. 30 minutes
B. 40 minutes
C. 45 minutes
D. 55 minutes

### Answer key
**Q37: C** — Correct: CDC's Table 7 lists 30 minutes of exposure and 15 minutes of drying for textile packs in a gravity sterilizer at 250 °F, so 30 + 15 = 45 minutes; follow the IFU. [VERIFY: cdc_ds_steam_cycle_times (Table 7: Gravity displacement, textile packs, 30 min, 15 min)] Why not the others: A counts the exposure time and leaves out drying; B adds only 10 minutes of drying, which is not the table's figure; D adds the 25-minute exposure for 270 °F instead of the drying time.

<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->

## Checking packages before they go in (4.V.A) {#ch09-package-checks}

Every package gets a last look on the way onto the cart. Packaging has to let the sterilant in, protect the contents from contact contamination and act as a microbial barrier, and it should be strong enough to resist punctures and tears. [VERIFY: cdc_ds_sterilizing_practices (Packaging: packaging material must allow penetration of the sterilant)] [VERIFY: cdc_ds_summary_recommendations (15.b)] Packaging materials must also be compatible with the sterilization process and FDA-cleared. [VERIFY: cdc_ds_summary_recommendations (15.a)] Before loading, check that:

- **The wrap or pouch is intact.** No holes, tears, punctures or wet spots; a package that is wet, torn or punctured goes back to be repackaged instead of into the load. [VERIFY: cdc_ds_summary_recommendations (18.f)] Wrapping should have no tenting or gapping. [VERIFY: cdc_ds_sterilizing_practices (avoid tenting and gapping)]
- **Rigid containers are complete.** Filters or valves are in place and undamaged, and latches, locks or tamper-evident seals are present as the container's IFU requires. A missing filter or broken lock means the container goes back to prep.
- **The external indicator is there.** A chemical indicator on the outside of each pack shows later that the package went through a cycle; it does not prove the contents are sterile. [VERIFY: cdc_ds_sterilizing_practices (affixed on the outside of each pack)] Before the cycle, it should show its unprocessed state.
- **The load label is on it.** The label traces the item to the sterilizer, load and date (see the work-area section).

**Handle packages as little as possible.** The chance that a sterile item becomes contaminated rises with handling, so carry packs flat and supported, do not stack or crush them, and do not drag them across counters. [VERIFY: cdc_ds_sterilizing_practices (probability of contamination increases with increased handling)]

## Deciding what goes first (4.V.B) {#ch09-load-priority}

Item prioritization is a planning job. Sets needed for scheduled or in-progress cases, and for emergencies, go into the next appropriate cycle, and you ask the OR or your lead when you are unsure what is needed first. Two rules shape the order:

- **Implant loads need time for the biological indicator.** CDC recommends a BI in every load that contains implantable items and quarantine of those items, whenever possible, until the BI reads negative. [VERIFY: cdc_ds_summary_recommendations (16.g)] An implant set started at the last minute is a set that may have to be released early or not at all, so implant loads go in early. Rapid-readout indicators shorten the wait; CDC reports readout times such as 1 hour after a 132 °C gravity cycle, and 3 hours after either a 121 °C gravity cycle or a 132 °C prevacuum cycle, but the BI manufacturer's IFU sets the time for the product you use. [VERIFY: cdc_ds_sterilizing_practices (rapid-readout tests ... 1 hour ... 3 hrs)]
- **IUSS is not a scheduling tool.** Rushing a set through an immediate-use cycle to make up for poor planning, or to save time, is what CDC says not to do. [VERIFY: cdc_ds_summary_recommendations (13.b)]

## Load configuration (4.V.C) {#ch09-load-config}

The whole point of loading is steam contact: items go in so that every surface is directly exposed and steam can circulate freely around each item, placed correctly and loosely on the basket, shelf or cart. [VERIFY: cdc_ds_sterilizing_practices (Loading: free circulation of steam)] [VERIFY: cdc_ds_summary_recommendations (17.a)] CDC's basic loading principles:

- Perforated instrument trays lie flat, parallel to the shelf.
- Nonperforated containers such as basins go on their edges.
- Small items go loosely in wire baskets.
- Peel pouches stand on their edges in baskets or racks with mesh or perforated bottoms. [VERIFY: cdc_ds_sterilizing_practices (several important basic principles for loading a sterilizer)]

Inside the set, hinged instruments are opened, concave surfaces are positioned to drain, and heavy items are placed so they do not damage delicate ones. [VERIFY: cdc_ds_sterilizing_practices (hinged instruments should be opened)] Items on the cart should not touch the chamber walls. [VERIFY: cdc_reach_autoclave_job_aid (Step 12)]

**Weight and wet packs.** CDC notes that surgical sets no longer have one fixed weight limit, yet a large mass of metal is one reason packs come out wet, with moisture left inside the case or tray after the cycle; how dense the wraps are and how the set is designed also change drying. [VERIFY: cdc_ds_sterilizing_practices (heavy metal mass is a cause of wet packs)] For pack size and density, consult the textile, container and sterilizer manufacturers. [VERIFY: cdc_ds_sterilizing_practices (should be consulted for instructions on pack preparation and density parameters)] Container IFUs often state a maximum content weight in kilograms; to compare a set weighed in pounds, multiply pounds by 0.45 to get kilograms, NIST's rounded conversion factor. [VERIFY: nist_us_to_metric (pound 0.45 kilogram)]

**Metal, wrapped, rigid container, peel pouch.** Each package type has its place: wrapped trays and rigid containers flat (unless the container IFU says otherwise), peel pouches on edge, basins on edge, loose items in baskets. When the IFUs of the container and the sterilizer differ on how to load, you follow your department's written loading procedure, which was built from them.

## Matching the item to the method (4.V.D) {#ch09-method-check}

A steam load can hold only items meant for steam. Before an item goes on the steam cart, confirm its method from:

- **The device IFU.** It names the validated method and cycle. Heat- or moisture-sensitive critical items need a low-temperature method. [VERIFY: cdc_ds_summary_recommendations (14.d)]
- **The packaging.** Some packaging only works with some methods. CDC lists foil, polyvinyl chloride and kitchen-type plastic wrap as unacceptable for EO, and linens and paper as unacceptable for hydrogen peroxide gas plasma. [VERIFY: cdc_ds_sterilizing_practices (Unacceptable packaging for use with ETO ... hydrogen peroxide gas plasma (e.g., linens and paper))]
- **The label and indicators.** Chemical indicators are made to react to the conditions of a specific method, for example steam time, temperature and saturated steam versus EO time, temperature, humidity and gas concentration. [VERIFY: cdc_ds_sterilizing_practices (Chemical indicators usually are either heat-or chemical-sensitive inks)] Biological indicators differ too: *Geobacillus stearothermophilus* for steam, peracetic acid and hydrogen peroxide gas plasma; *Bacillus atrophaeus* for EO and dry heat. [VERIFY: cdc_ds_sterilizing_practices (B. atrophaeus ... G. stearothermophilus)] The load label and the indicator on the pack should name or match the method.

If the item, its package and its label disagree, stop and ask the lead tech; do not guess.

## Biological indicators and process challenge devices in the load (4.V.E) {#ch09-bi-pcd}

**Selection.** Use an FDA-cleared BI made for the sterilizer type and the cycle you are running, *G. stearothermophilus* for steam. [VERIFY: cdc_ds_summary_recommendations (16.d)] The standard BI for full-length steam cycles is not reliable for monitoring immediate-use cycles; BIs designed for those cycles exist. [VERIFY: cdc_ds_sterilizing_practices (does not provide reliable monitoring flash sterilizers)] A process challenge device (PCD) is a test pack or tray built to be a defined challenge to the process; inside it is a BI, an enzyme-only indicator, or a Class 5 integrating indicator. [VERIFY: cdc_ds_glossary (Process challenge device (PCD))] Commercially made disposable test packs shown to be equivalent to the traditional towel pack may be used. [VERIFY: cdc_ds_sterilizing_practices (Commercially available disposable test packs)]

**How often.** CDC recommends BI monitoring of steam sterilizers at least weekly, notes that daily use allows earlier discovery of problems in busy sterilizers, and calls for a BI in every load with implantable items. [VERIFY: cdc_ds_sterilizing_practices (at least weekly; daily use)] [VERIFY: cdc_ds_summary_recommendations (16.g)] Many departments test more often than the minimum, so follow the standards your department follows.

**Placement.** For routine BI testing, CDC places the test pack flat in an otherwise fully loaded chamber at the spot hardest to sterilize, normally the front, bottom section near the drain. [VERIFY: cdc_ds_sterilizing_practices (front, bottom section of the sterilizer, near the drain)] That is different from the daily air-removal test, which runs in an empty chamber (Chapter 11).

**Lot numbers and the control.** A control BI from the same lot as the test BI is left unexposed and incubated with it; its growth proves the spores in that lot were alive before the cycle and that the incubation worked. CDC calls a control with every run the most conservative approach and less frequent controls (for example weekly) possibly adequate. [VERIFY: cdc_ds_sterilizing_practices (A control biological indicator from the lot used for testing)] Before you run the test, check that the control and test BIs share a lot number, that the lot is not expired, and that the lot number goes into the sterilization record as your department's policy requires.

### Practice set: loading the sterilizer (Q38-Q54)

**Q38.** While loading a cart, a technician notices a small puncture in the wrap of an instrument tray. What should happen to the tray?

A. Load it as is, because steam will sterilize through the hole
B. Cover the hole with indicator tape and load it on the top shelf
C. Load it and mark the hole on the label for the OR to check
D. Pull it from the load and send it back to be repackaged

### Answer key
**Q38: D** — Correct: packaging must resist punctures and tears to stay a microbial barrier, and a punctured pack is repackaged and reprocessed. [VERIFY: cdc_ds_summary_recommendations (15.b, 18.f)] Why not the others: A ignores that the wrap must keep microbes out after the cycle, not only let steam in; B patches a breach with tape, which does not restore the barrier; C passes a known defect to the OR instead of fixing it before sterilization.

<!-- TAG: s4 | OUTLINE: 4.V.A | TEACH: ch09-package-checks -->

**Q39.** A rigid container reaches the sterilizer with one of its lid filters missing. What is the best action?

A. Load it, because the container's metal walls protect the contents
B. Load it filter-side down so steam enters from below
C. Load it and add an extra internal indicator to watch the result
D. Return it to prep so the container is completed per its IFU

### Answer key
**Q39: D** — Correct: packaging must let sterilant in and then serve as a barrier to microbes, so a container missing a filter is not complete and goes back to prep to be finished per its IFU. [VERIFY: cdc_ds_sterilizing_practices (packaging material must allow penetration of the sterilant ... effective barrier)] Why not the others: A ignores the open port, which leaves the contents unprotected after the cycle; B changes the orientation without fixing the missing barrier; C adds monitoring but cannot replace a missing barrier.

<!-- TAG: s4 | OUTLINE: 4.V.A | TEACH: ch09-package-checks -->

**Q40.** Before a pack goes into the sterilizer, a technician checks for the chemical indicator on the outside. What will that indicator show after the cycle?

A. That the contents inside the pack have been proven sterile by the cycle
B. That the BI in the load is negative
C. That the pack has been through a sterilization cycle
D. That the pack's shelf life has started

### Answer key
**Q40: C** — Correct: an outside chemical indicator tells you the package went through a cycle, and nothing more; it is not proof that the contents are sterile. [VERIFY: cdc_ds_sterilizing_practices (affixed on the outside of each pack)] Why not the others: A claims more than any chemical indicator can show; B confuses a chemical indicator with a biological test; D links the indicator to shelf life, which the label and policy handle.

<!-- TAG: s4 | OUTLINE: 4.V.A | TEACH: ch09-package-checks -->

**Q41.** Two technicians are loading a cart. One carries each pack flat to the cart. The other slides packs along the counter and stacks them three high to save trips. Why is the first approach better?

A. Stacked packs heat faster and finish the cycle sooner
B. Stacked packs make the external indicators change color
C. Contamination risk rises with handling, so careful transfer protects the packs
D. Sliding packs stretches the wrap slightly so that steam can pass through more easily

### Answer key
**Q41: C** — Correct: CDC notes that the probability of contaminating a sterile item rises with handling, so packs are carried and placed with care. [VERIFY: cdc_ds_sterilizing_practices (probability of contamination increases with increased handling)] Why not the others: A claims a speed benefit, when stacking blocks free steam circulation; B ties indicator color to stacking, when only the cycle changes it; D treats stretched wrap as a benefit, when a damaged wrap weakens the barrier.

<!-- TAG: s4 | OUTLINE: 4.V.A | TEACH: ch09-package-checks -->

**Q42.** A technician has a full cart of routine supply packs ready and an orthopedic implant set that the OR needs tomorrow morning. How should the implant set be scheduled?

A. Last, so it spends less time in storage before the case
B. Early, so its BI result can be known before the items are used
C. Through an immediate-use cycle tomorrow morning in the OR
D. With the supply packs, but without a BI to avoid quarantine

### Answer key
**Q42: B** — Correct: CDC calls for a BI in every implant load and quarantine, whenever possible, until the BI is negative, so the implant set needs time for its result. [VERIFY: cdc_ds_summary_recommendations (16.g)] Why not the others: A leaves no time for the BI result before the case; C plans IUSS for an implant, which CDC says to avoid unless it cannot be avoided; D drops the BI that CDC requires for implant loads.

<!-- TAG: s4 | OUTLINE: 4.V.B | TEACH: ch09-load-priority -->

**Q43.** An OR coordinator asks central service to "just flash" a tray every day at noon because it is faster than waiting for the next full cycle. What is the best response?

A. Explain that IUSS is not for saving time and plan the tray into a regular cycle
B. Agree, because immediate-use cycles are as good as wrapped cycles for daily use
C. Agree, as long as the tray is placed in an open basket for faster drying
D. Refuse to process the tray at all until the coordinator files a complaint

### Answer key
**Q43: A** — Correct: CDC rules out immediate-use cycles as a shortcut or a time saver, so the fix is to plan the tray into a regular cycle. [VERIFY: cdc_ds_summary_recommendations (13.b)] Why not the others: B ignores CDC's limits on routine IUSS; C adds a loading detail but keeps the convenience use CDC rules out; D blocks patient care instead of offering the right process.

<!-- TAG: s4 | OUTLINE: 4.V.B | TEACH: ch09-load-priority -->

**Q44.** How should a perforated-bottom instrument tray be positioned on the sterilizer cart?

A. Flat, parallel to the shelf
B. On its edge, like a basin
C. Upside down, to drain the lid
D. Stacked under a heavier tray

### Answer key
**Q44: A** — Correct: CDC's loading principles lay a perforated tray level with the shelf it sits on. [VERIFY: cdc_ds_sterilizing_practices (perforated trays should be placed so the tray is parallel to the shelf)] Why not the others: B applies the rule for nonperforated containers such as basins; C inverts the tray and its contents, which no loading principle calls for; D crowds the tray and blocks circulation around it.

<!-- TAG: s4 | OUTLINE: 4.V.C | TEACH: ch09-load-config -->

**Q45.** A technician is loading paper-plastic peel pouches. How does CDC say they should be placed?

A. Flat in a stack, paper side up, on the bottom shelf
B. Loose on the shelf between the wrapped trays
C. On edge in a basket with a mesh or perforated bottom
D. Inside a solid-bottom basin to keep them together

### Answer key
**Q45: C** — Correct: CDC stands peel packs on their edges in baskets or racks with mesh or perforated bottoms. [VERIFY: cdc_ds_sterilizing_practices (peel packs should be placed on edge)] Why not the others: A stacks pouches flat, when CDC stands them on edge; B leaves pouches loose on the shelf instead of in a rack or basket; D puts pouches in a solid-bottom container instead of the mesh or perforated basket CDC calls for.

<!-- TAG: s4 | OUTLINE: 4.V.C | TEACH: ch09-load-config -->

**Q46.** A department keeps getting wet packs from one heavy orthopedic set, even though the cycle printouts look normal. What does CDC name as a cause of wet packs?

A. Using peel pouches in the same load
B. Running the BI test pack on the bottom shelf
C. Opening the hinged instruments in the set
D. Heavy metal mass in the instrument set

### Answer key
**Q46: D** — Correct: CDC points to a large mass of metal as one reason packs come out wet, along with wrap density and set design, even though sets have no fixed weight limit. [VERIFY: cdc_ds_sterilizing_practices (heavy metal mass is a cause of wet packs)] Why not the others: A blames another package type in the load instead of the set's own mass; B moves the test pack, which does not change how the heavy set dries; C is a correct preparation step that helps steam contact instead of causing moisture.

<!-- TAG: s4 | OUTLINE: 4.V.C | TEACH: ch09-load-config -->

**Q47.** Which loading choice best follows CDC's principle for steam sterilizer loads?

A. Arrange items loosely so steam can reach every surface
B. Pack items tightly so they hold heat and dry faster
C. Lean trays against the chamber wall to save space
D. Nest basins inside each other with the openings up

### Answer key
**Q47: A** — Correct: CDC asks that items be placed correctly and loosely so every surface is directly exposed and steam can circulate around each item. [VERIFY: cdc_ds_summary_recommendations (17.a)] [VERIFY: cdc_ds_sterilizing_practices (free circulation of steam)] Why not the others: B packs items tightly, which blocks steam contact; C puts items against the wall, which loads should not touch; D nests basins openings-up, when CDC sets nonperforated containers such as basins on their edges.

<!-- TAG: s4 | OUTLINE: 4.V.C | TEACH: ch09-load-config -->

**Q48.** A container IFU lists a maximum content weight in kilograms. The instrument set weighs 22 lb. Using NIST's conversion factor of 0.45 kg per pound, what is the set's weight in kilograms?

A. 8.8 kg
B. 9.9 kg
C. 11 kg
D. 48.9 kg

### Answer key
**Q48: B** — Correct: multiply pounds by 0.45, so 22 x 0.45 = 9.9 kg, then compare that with the container IFU's limit. [VERIFY: nist_us_to_metric (pound 0.45 kilogram)] Why not the others: A rounds the factor down to 0.4, so 22 x 0.4 = 8.8; C simply halves the pounds, 22 / 2 = 11, which overstates the weight; D divides instead of multiplying, 22 / 0.45 = 48.89, rounded to 48.9.

<!-- TAG: s4 | OUTLINE: 4.V.C | TEACH: ch09-load-config -->

**Q49.** A heat-sensitive device arrives at the steam cart wrapped in a linen-type textile. Its IFU says it is processed only in hydrogen peroxide gas plasma. What is the problem?

A. Linen cannot be steam sterilized under any conditions
B. The item needs gas plasma, and CDC lists linens as unacceptable for that method
C. The device can go in steam as long as the exposure is shortened to 3 minutes at 270 °F
D. Linen-wrapped items must go through EO first and steam second

### Answer key
**Q49: B** — Correct: the device IFU calls for a low-temperature method, and CDC lists linens and paper as unacceptable packaging for hydrogen peroxide gas plasma, so the item goes back to be repackaged for the right method. [VERIFY: cdc_ds_sterilizing_practices (hydrogen peroxide gas plasma (e.g., linens and paper))] Why not the others: A gets textiles wrong, since they are a common steam wrap; C still exposes a heat-sensitive item to steam; D invents a two-method sequence that no IFU here calls for.

<!-- TAG: s4 | OUTLINE: 4.V.D | TEACH: ch09-method-check -->

**Q50.** Which indicator organism tells a technician that a biological indicator is meant for steam, not for ethylene oxide?

A. *Bacillus atrophaeus*
B. *Bacillus coagulans*
C. *Staphylococcus aureus*
D. *Geobacillus stearothermophilus*

### Answer key
**Q50: D** — Correct: CDC lists *G. stearothermophilus* spores for steam (and for peracetic acid and gas plasma), while *B. atrophaeus* is used for EO and dry heat. [VERIFY: cdc_ds_sterilizing_practices (G. stearothermophilus spores ... are used to monitor steam sterilization)] Why not the others: A is the EO and dry-heat organism; B is a contaminant CDC describes in a growth medium, not an indicator organism; C is a vegetative bacterium far less resistant than the spores used in BIs.

<!-- TAG: s4 | OUTLINE: 4.V.D | TEACH: ch09-method-check -->

**Q51.** A technician finds a wrapped tray on the steam cart whose label and indicator are made for a low-temperature method. What should the technician do?

A. Run it in steam because the steam cycle is the stronger process
B. Hold it and confirm the method with the IFU and the lead tech
C. Run it in steam and replace the label after the cycle
D. Remove the indicator so the steam cycle can be documented

### Answer key
**Q51: B** — Correct: chemical indicators are made for the conditions of a specific method, and heat-sensitive critical items need low-temperature processing, so a mismatch is stopped and checked against the IFU. [VERIFY: cdc_ds_sterilizing_practices (Chemical indicators usually are either heat-or chemical-sensitive inks)] [VERIFY: cdc_ds_summary_recommendations (14.d)] Why not the others: A risks damaging a heat-sensitive device in steam; C relabels after the fact instead of confirming the method first; D removes monitoring instead of resolving the mismatch.

<!-- TAG: s4 | OUTLINE: 4.V.D | TEACH: ch09-method-check -->

**Q52.** Where does CDC place the biological indicator test pack for routine testing of a steam sterilizer?

A. On the top shelf at the back, in an empty chamber
B. Flat at the front bottom near the drain, in a full load
C. In the middle shelf, standing on edge, in a half load
D. On top of the heaviest tray, wherever space allows

### Answer key
**Q52: B** — Correct: CDC lays the test pack flat in a chamber that is otherwise full, at the hardest spot to sterilize, which is usually low and at the front, close to the drain. [VERIFY: cdc_ds_sterilizing_practices (front, bottom section of the sterilizer, near the drain)] Why not the others: A uses an empty chamber and an easier spot, which describes neither routine BI testing nor the hardest place; C puts the pack in an easier spot and the wrong position; D leaves placement to chance instead of the hardest spot.

<!-- TAG: s4 | OUTLINE: 4.V.E | TEACH: ch09-bi-pcd -->

**Q53.** A technician runs a steam BI test. Why is a control BI from the same lot incubated without going through the cycle?

A. To show the lot's spores were alive and the incubation worked
B. To give the sterilizer a second chance if the test BI is positive
C. To replace the test BI when the load contains implants
D. To check that the external chemical indicators changed color

### Answer key
**Q53: A** — Correct: CDC's unexposed control from the lot used for testing verifies the spores were viable before sterilization and that incubation was correct. [VERIFY: cdc_ds_sterilizing_practices (A control biological indicator from the lot used for testing)] Why not the others: B misreads the control as a backup test of the cycle; C would leave an implant load with no exposed BI at all; D confuses a biological control with a chemical indicator check.

<!-- TAG: s4 | OUTLINE: 4.V.E | TEACH: ch09-bi-pcd -->

**Q54.** A steam sterilizer runs several loads a day. Which BI schedule matches CDC's guidance?

A. At least weekly, daily for earlier warning, and every load with implants
B. Once a month, plus an extra test after any load the OR asks questions about
C. Only after major repairs, since printouts cover daily loads
D. Only in loads that contain textile packs

### Answer key
**Q54: A** — Correct: CDC recommends BI monitoring at least weekly, notes that daily use in busy sterilizers finds problems sooner, and calls for a BI in every implant load, and your department's standards may call for more. [VERIFY: cdc_ds_sterilizing_practices (at least weekly; daily use)] [VERIFY: cdc_ds_summary_recommendations (16.g)] Why not the others: B tests less often than CDC's weekly minimum; C relies on printouts, which do not measure lethality the way spores do; D ties testing to load type instead of a schedule and implants.

<!-- TAG: s4 | OUTLINE: 4.V.E | TEACH: ch09-bi-pcd -->
