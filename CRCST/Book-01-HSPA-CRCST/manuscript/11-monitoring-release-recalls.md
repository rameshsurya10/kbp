<!-- drafting-notes
Chapter 11, section s4, 42 items, outline 4.III (A, B), 4.VI (A, B, C), 4.VII (A-G), 4.VIII (A, B), 4.IX (A, B, C). Drafted 2026-11-03 per WRITER-BRIEF.md.
Every tag names a file already in tools/refcache/. Three cited files sit in other writers' pending lists, not yet in index.json:
va_vha_directive_1116 (05 pending), cdc_reach_autoclave_job_aid and osha_quickfacts_autoclaves (09 pending). No new sources fetched.
No cached tier-1 source states a cooling time, a leak-test schedule or pass value, or a fixed early-release form; those are taught
hedged (IFU, department policy, the standards your facility follows) and no item keys on a number for them. AAMI ST79 is named only.
Calculation items: Q11 (incubator temperature conversion), Q24 (BI read day), Q36 (trays to retrieve); all givens are in the stems.
Figure F10 is marked by a FIGURE comment only (drawn by the figure task). No fictional names; roles only.
-->

# Chapter 11: Monitoring, Load Release, Failures and Recalls

A sterilizer can finish a cycle, beep and unlock its door whether or not the load inside was actually sterilized. Nothing about a wrapped tray tells you by looking at it. That is why sterile processing does not take the machine's word for it: every load is checked by more than one kind of monitor, every result is written down, and nothing leaves the department until the evidence says it may.

This chapter covers the tests that prove a sterilizer works, the checks you make before and after each cycle, how a load is cooled, staged, quarantined and released, how to recognize a failed process and what happens next, and the load records that make a recall possible. What follows is the knowledge the exam expects of a central service technician. In real practice the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern each step.

## Sterilizer quality tests (4.III.A) {#ch11-test-types}

**Three kinds of evidence.** CDC's *Guideline for Disinfection and Sterilization in Healthcare Facilities* recommends judging every sterilization process by three kinds of monitor used together: mechanical, chemical and biological. [VERIFY: cdc_ds_summary_recommendations (16.a)] Mechanical (physical) monitors are the sterilizer's own graphs, gauges and printouts; they show the machine reached its settings. Chemical indicators change visibly when they meet one or more process conditions, which shows a pack was exposed but does not prove it is sterile. Biological indicators are the only monitors that measure killing power directly, because they carry live, highly resistant spores. [VERIFY: cdc_ds_glossary (Mechanical indicator; Chemical indicator)] [VERIFY: cdc_ds_sterilizing_practices (Monitoring: directly monitor the lethality)]

**The air-removal test: Bowie-Dick or DART.** A dynamic-air-removal sterilizer, such as a prevacuum steam sterilizer, pumps air out of the chamber and the packs before steam comes in. Any air left behind blocks steam from reaching surfaces. The air-removal test, long called the Bowie-Dick test and now often the dynamic air removal test (DART), checks that this step works and that the chamber has no air leaks. It is run every day the sterilizer is used, in an empty chamber, before the first load of the day. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: daily in an empty dynamic-air-removal sterilizer)] [VERIFY: cdc_ds_steam_sterilization (each day ... before the first processed load)] In CDC's description the test pack lies flat on the bottom shelf at the front, close to the door and above the drain, and the cycle runs 3.5 minutes at 134 °C; follow the test pack's IFU for the cycle it requires. [VERIFY: cdc_ds_steam_sterilization (134°C for 3.5 minutes)]

A pass is an even color change across the whole test sheet. A spot that did not change marks a pocket of trapped air. A failed test takes the sterilizer out of use until maintenance staff inspect it and it passes again. [VERIFY: cdc_ds_steam_sterilization (uniform color change; do not use the sterilizer until it is inspected)] Keep the limits of this test in mind: it proves air removal, not sterility. [VERIFY: cdc_ds_glossary (Bowie-Dick test: not a test for sterilization)] A gravity-displacement sterilizer, which pushes air out with steam instead of a pump, does not use this test.

**Leak tests.** Because a leak lets room air back into a chamber under vacuum, many dynamic-air-removal sterilizers can also run an automated vacuum leak test. How often it runs and what counts as a pass come from the sterilizer manufacturer's IFU and your department's policy, not from a number to memorize. [VERIFY: cdc_ds_steam_sterilization (detect air leaks and inadequate air removal)]

<!-- FACT-CHECK: an automated vacuum leak test exists on many dynamic-air-removal sterilizers; its schedule and pass value are left to the IFU and policy | cdc_ds_steam_sterilization (Bowie-Dick detects air leaks); no cached tier-1 source gives a leak-test frequency or limit; HEDGED -->

**Biological indicators.** A biological indicator (BI) holds a counted population of microorganisms, whose resistance is known, on a carrier sealed in a protective package; after the cycle it is incubated, and growth or no growth shows whether the process was adequate. FDA classifies both biological and chemical sterilization process indicators as Class II devices. [VERIFY: ecfr_21cfr880_2800 ((a)(1), (a)(2), (b)(2))] Steam sterilizers, hydrogen peroxide gas plasma systems and liquid peracetic acid systems are monitored with *Geobacillus stearothermophilus* spores; ethylene oxide and dry heat with *Bacillus atrophaeus* spores. [VERIFY: cdc_ds_sterilizing_practices (B. atrophaeus ... G. stearothermophilus)] CDC sets the floor at least weekly, using an FDA-cleared spore preparation made for that sterilizer type and cycle; it adds that daily testing on a busy sterilizer finds a malfunction sooner and shrinks any recall, and that every load containing an implant gets a BI. [VERIFY: cdc_ds_summary_recommendations (16.d, 16.g)] [VERIFY: cdc_ds_sterilizing_practices (several loads per day ... daily use)] Many facilities test more often than that floor; the VA health system, for example, runs a BI with every load. [VERIFY: va_vha_directive_1116 (f. Biological Sterilization Monitoring (1))] Your department's policy sets your schedule.

A **process challenge device (PCD)** is a test pack or tray built to mimic the load and to be harder to sterilize than it. Inside it sits a BI, an enzyme-only indicator, or else a Class 5 integrating indicator. [VERIFY: cdc_ds_glossary (Process challenge device (PCD))]

**The biological control.** A control BI comes from the same lot as the test BI but never goes through the cycle. It is incubated alongside the test BI and must grow. Growth proves the spores in that lot were alive and that the incubator can grow them; without it, a "no growth" result on the test BI means nothing. [VERIFY: cdc_ds_glossary (Control, positive)] CDC calls a control with every run the most conservative approach and says less frequent use, weekly for example, may be adequate; your BI's IFU and policy decide. [VERIFY: cdc_ds_sterilizing_practices (control for each run; e.g., weekly)]

### Practice set: sterilizer quality tests (Q1-Q4)

**Q1.** At the start of the day a technician runs an air-removal test pack in an empty prevacuum steam sterilizer, and the sheet shows an even color change. What does this result tell the department?

A. Air was removed well enough for steam to reach the load
B. Every item processed in that sterilizer today will be sterile
C. The weekly biological indicator test can be skipped this week
D. The gravity cycle on the same sterilizer is working correctly

### Answer key
**Q1: A** — Correct: the air-removal (Bowie-Dick) test checks that a dynamic-air-removal sterilizer removes air and has no air leaks, and a pass is an even color change. [VERIFY: cdc_ds_steam_sterilization (uniform color change)] Why not the others: B treats an air-removal check as proof of sterility, which CDC says it is not; C swaps one test for another, but the two measure different things; D stretches a prevacuum test to a cycle type that does not depend on pumped air removal.

<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-test-types -->

**Q2.** The morning air-removal test sheet from a prevacuum sterilizer shows a pale patch in its center that did not change color. What should happen next?

A. Run the day's loads and repeat the test the following morning
B. Keep the sterilizer out of use until it is inspected and passes
C. Run the first load with an extra internal chemical indicator in each tray
D. Record it as a pass, because most of the sheet changed color

### Answer key
**Q2: B** — Correct: an unchanged spot marks trapped air, and a sterilizer that fails is not used until maintenance inspects it and it passes the test. [VERIFY: cdc_ds_steam_sterilization (do not use the sterilizer until it is inspected)] Why not the others: A processes patient loads in a sterilizer known to leave air behind; C adds indicators but leaves the air-removal fault in place; D misreads the sheet, since a pass requires an even change over the whole sheet.

<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-test-types -->

**Q3.** A technician places a biological indicator from the day's lot straight into the incubator without running it through any cycle. What is this indicator for?

A. To show the lot's spores were alive and could grow
B. To show the chamber reached its programmed exposure temperature
C. To give a second result to use if the test indicator grows
D. To measure how much moisture the steam carried into the load

### Answer key
**Q3: A** — Correct: an unprocessed control from the same lot must grow, which confirms the spores were viable and the incubation worked. [VERIFY: cdc_ds_glossary (Control, positive)] Why not the others: B is the job of the mechanical monitors, the printout and gauges; C misuses the control as a spare test, but it never saw the cycle; D describes steam quality, which a BI does not measure.

<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-test-types -->

**Q4.** A department runs both steam and hydrogen peroxide gas plasma sterilizers. Which spore does CDC name for biological monitoring of both methods?

A. *Bacillus atrophaeus*, a spore former
B. *Staphylococcus aureus*, a skin bacterium
C. *Geobacillus stearothermophilus*
D. *Escherichia coli*, a gut bacterium

### Answer key
**Q4: C** — Correct: CDC lists *G. stearothermophilus* spores for steam, for hydrogen peroxide gas plasma and for liquid peracetic acid systems. [VERIFY: cdc_ds_sterilizing_practices (G. stearothermophilus ... steam sterilization, hydrogen peroxide gas plasma)] Why not the others: A is the spore CDC names for ethylene oxide and dry heat; B is a vegetative skin bacterium, far less resistant than spores; D is a vegetative gut bacterium that also lacks the resistance a BI needs.

<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-test-types -->

## Testing at installation, after repair and after failure (4.III.B, 4.VI.B) {#ch11-qualification}

**Before a sterilizer goes into routine use.** A sterilization process is proved before it is relied on. CDC describes testing steam, ethylene oxide and other low-temperature sterilizers with biological and chemical indicators when they are installed, when they are moved or redesigned, after a major repair, and after any sterilization failure. [VERIFY: cdc_ds_sterilizing_practices (Sterilization Cycle Verification)] For steam, that means three empty cycles in a row, each with a BI and a chemical indicator in a suitable test pack or tray. Every steam cycle type the sterilizer will be used for, such as gravity and vacuum-assisted, is tested on its own. A prevacuum sterilizer also gets three consecutive empty cycles with an air-removal test. The sterilizer stays out of service until every BI is negative and every chemical indicator reaches its correct end point. [VERIFY: cdc_ds_sterilizing_practices (Three consecutive empty steam cycles; each type of steam cycle)] Newer editions of the standards your facility follows (AAMI ST79 for steam) may set a different number of test cycles for some situations; follow your department's written procedure.

**What counts as major repair.** The repair report and your department's policy, guided by the sterilizer manufacturer, define which repairs trigger this testing. A technician does not decide that a repair was minor; when a sterilizer comes back from service, check the policy or ask the lead before running patient loads.

<!-- FACT-CHECK: the definition of major repair is left to the manufacturer, the repair report and department policy | cdc_ds_sterilizing_practices (after major repair) gives no definition; HEDGED -->

**Changes to what you sterilize.** The same logic applies to products. When packaging, wrap or load configuration changes in a major way, BIs and chemical indicators go inside the actual products in a full load. Three consecutive cycles with negative BIs and correct chemical indicator results allow the change into routine use, and the items processed in those three trial cycles are quarantined until the results are negative. [VERIFY: cdc_ds_sterilizing_practices (major changes are made in packaging, wraps, or load configuration; quarantined)]

**Routine testing and maintenance.** Between those events, the daily air-removal test and the routine BI schedule are the sterilizer's ongoing proof. Preventive maintenance is done by qualified personnel following the manufacturer's instructions [VERIFY: cdc_ds_summary_recommendations (19.i)], and a sterilizer maintenance contract with service records is part of CDC's quality control list. [VERIFY: cdc_ds_summary_recommendations (19.d)] When a sterilizer malfunctions, take it out of service, tag it, report it and record what happened; the department's procedure decides which tests it needs before it returns.

### Practice set: qualification and repair testing (Q5-Q8)

**Q5.** A new steam sterilizer has just been installed. Before it processes patient loads, what testing does CDC's guideline describe?

A. Three empty cycles in a row, each with a BI and a chemical indicator
B. One full load of instruments with an external chemical indicator on each pack
C. A single BI run at the end of the first week of routine patient use
D. A review of the installer's printout from the factory test cycle

### Answer key
**Q5: A** — Correct: CDC describes three consecutive empty cycles, each with a BI and a chemical indicator in a test pack, before routine use. [VERIFY: cdc_ds_sterilizing_practices (Three consecutive empty steam cycles)] Why not the others: B relies on external indicators, which show exposure but not sterility; C uses the sterilizer on patients before any biological proof exists; D trusts a factory record instead of testing the installed unit.

<!-- TAG: s4 | OUTLINE: 4.III.B | TEACH: ch11-qualification -->

**Q6.** The department switches its orthopedic sets to a new kind of rigid container. Following CDC's guideline, how is the change brought into routine use?

A. Three full-load test cycles with BIs and indicators inside the products
B. The new containers are used at once, since the sterilizer itself has not changed
C. A single air-removal test is run with the new container placed in the empty chamber
D. The containers are used after the vendor confirms by phone that they are compatible

### Answer key
**Q6: A** — Correct: a major packaging change is tested in full loads with BIs and chemical indicators over three consecutive cycles, and items from those cycles are quarantined until negative. [VERIFY: cdc_ds_sterilizing_practices (major changes are made in packaging; quarantined until the test results are negative)] Why not the others: B skips product testing although the package is what changed; C uses an air-removal test, which checks the sterilizer, not the new package; D replaces testing with a verbal assurance.

<!-- TAG: s4 | OUTLINE: 4.III.B | TEACH: ch11-qualification -->

**Q7.** A prevacuum steam sterilizer returns from a major repair. Which testing does CDC describe before it goes back into service?

A. One air-removal test, then the next routine weekly BI as usual
B. Three empty BI cycles plus three empty air-removal tests
C. A vacuum leak test alone, since the repair involved the chamber
D. Three full patient loads, each with external chemical indicators

### Answer key
**Q7: B** — Correct: after major repair a steam sterilizer gets three consecutive empty cycles with BIs and chemical indicators, and a prevacuum unit also gets three consecutive empty air-removal tests. [VERIFY: cdc_ds_sterilizing_practices (after major repair; three consecutive empty cycles are also run with a Bowie-Dick test)] Why not the others: A returns the unit to use on far less evidence than CDC describes; C checks only chamber tightness, not killing power; D runs patient loads before the repaired unit is proved.

<!-- TAG: s4 | OUTLINE: 4.VI.B | TEACH: ch11-qualification -->

**Q8.** The repaired sterilizer offers both a gravity cycle and a prevacuum cycle, and the department uses both. How are the cycles tested before return to service?

A. Testing the prevacuum cycle also covers the gravity cycle
B. The cycle the department runs most often is tested, and it covers the rest
C. The gravity cycle is tested, because the air-removal test covers prevacuum
D. Each cycle type the department uses is tested separately

### Answer key
**Q8: D** — Correct: CDC says each type of steam cycle used, such as vacuum-assisted and gravity, is tested on its own. [VERIFY: cdc_ds_sterilizing_practices (Each type of steam cycle used for sterilization ... is tested separately)] Why not the others: A assumes one cycle's result proves another's, which CDC does not accept; B leaves a cycle in use that was never tested; C confuses an air-removal check with biological proof of a cycle.

<!-- TAG: s4 | OUTLINE: 4.VI.B | TEACH: ch11-qualification -->

## Daily checks on the sterilizer and the incubator (4.VI.A) {#ch11-component-checks}

**Before the first cycle.** Each sterilizer's IFU lists its own daily checks, and your department turns them into a checklist. CDC's laboratory autoclave job aid shows the kind of checks involved: read the log for errors or problems noted on earlier runs, look at the jacket and chamber pressure gauges, inspect the door gasket for nicks, gouges and tears, make sure the drain screen on the chamber floor is free of debris, and look over the loading cart and pans for damage. [VERIFY: cdc_reach_autoclave_job_aid (Steps 1-10)] Each check has a reason:

- **Door gasket.** A torn or gouged gasket lets steam and pressure escape. [VERIFY: cdc_reach_autoclave_job_aid (Step 7: A damaged door gasket can allow steam and pressure to escape)]
- **Drain.** Lint, tape and label scraps collect on the drain screen. A blocked drain can upset air removal and drying and can keep the chamber from reaching its pressure and temperature. [VERIFY: cdc_reach_autoclave_job_aid (Step 10: clogged or blocked drain)]
- **Carts and pans.** A cracked or damaged pan is taken out of use and replaced as the procedure directs. [VERIFY: cdc_reach_autoclave_job_aid (Step 9)]
- **The log.** If the previous run recorded a malfunction, find out whether it was resolved before you load.

Any fault goes to your supervisor, and the sterilizer is not run until it is fixed. Cleaning the drain strainer and the chamber is operator care done the way the manufacturer's IFU says; deeper maintenance belongs to qualified service personnel. [VERIFY: cdc_ds_summary_recommendations (19.i)]

**The incubator.** An incubator holds a steady temperature that lets surviving organisms grow. [VERIFY: cdc_ds_glossary (Incubator)] Each BI type needs its own range: CDC gives 55-60 °C for *G. stearothermophilus* and 35-37 °C for *B. atrophaeus*. [VERIFY: cdc_ds_sterilizing_practices (incubated at 55-60°C ... 35-37°C)] Before you load BIs, read the incubator's temperature against the range in the BI's IFU and record the check if your policy requires it. A reading outside the range is reported, and BIs incubated out of range cannot be trusted; follow the BI IFU and your department's procedure for what to repeat.

<!-- FACT-CHECK: incubator temperature is verified against the BI IFU range before use and an out-of-range incubator invalidates results, per policy | cdc_ds_sterilizing_practices (incubation ranges); cdc_ds_glossary (Incubator); HEDGED to BI IFU and department procedure -->

### Practice set: daily checks (Q9-Q11)

**Q9.** During the morning checks, a technician finds a small tear in a steam sterilizer's door gasket. What is the correct response?

A. Run the cycle, since heat makes the gasket swell and close the tear
B. Report it and keep the sterilizer out of use until the gasket is repaired
C. Trim the torn edge flat with scissors and continue with the day's loads
D. Cover the tear with indicator tape for the rest of the shift

### Answer key
**Q9: B** — Correct: a damaged door gasket can let steam and pressure escape, so the fault is reported and the sterilizer waits for repair. [VERIFY: cdc_reach_autoclave_job_aid (Step 7)] Why not the others: A assumes a damaged seal will hold under pressure; C makes an unauthorized repair to a sealing part; D uses indicator tape as a patch, which it was never designed to be.

<!-- TAG: s4 | OUTLINE: 4.VI.A | TEACH: ch11-component-checks -->

**Q10.** Why does the morning check include the drain screen on the floor of the steam sterilizer's chamber?

A. A dirty screen affects how the chamber looks to surveyors, not how it runs
B. A blocked drain raises the chamber temperature far above the setting
C. A blocked drain can upset air removal and drying
D. The screen is checked at the next preventive maintenance visit instead

### Answer key
**Q10: C** — Correct: CDC's job aid warns that a clogged drain can lead to poor air removal and wrong drying times and can stop the chamber reaching its pressure and temperature. [VERIFY: cdc_reach_autoclave_job_aid (Step 10)] Why not the others: A treats a functional part as cosmetic; B reverses the effect, since trapped air and condensate keep conditions from being reached; D postpones a daily operator check to a service visit.

<!-- TAG: s4 | OUTLINE: 4.VI.A | TEACH: ch11-component-checks -->

**Q11.** CDC gives 55-60 °C as the incubation range for *G. stearothermophilus* biological indicators. The department's incubator displays only degrees Fahrenheit. What reading equals the top of that range?

A. 122 °F
B. 131 °F
C. 140 °F
D. 149 °F

### Answer key
**Q11: C** — Correct: 60 x 9 / 5 + 32 = 140 °F, the Fahrenheit value of the 60 °C upper limit. [VERIFY: cdc_ds_sterilizing_practices (incubated at 55-60°C)] Why not the others: A is 50 °C, below the bottom of the range; B is 55 °C, the bottom of the range rather than the top; D is 65 °C, five degrees Celsius above the range.

<!-- TAG: s4 | OUTLINE: 4.VI.A | TEACH: ch11-component-checks -->

## Choosing the right cycle (4.VI.C) {#ch11-cycle-selection}

**The IFU decides.** Every reusable device's IFU names the sterilization method, the cycle type (gravity or dynamic air removal for steam), the exposure temperature, the exposure time and the drying time the manufacturer validated. Your job is to pick the sterilizer cycle that matches those values exactly, not the closest one. FDA expects reprocessing instructions to match the specific parameters that FDA-cleared sterilizers and accessories were cleared for, and it advises against cycle "ranges," because a range implies every value in between was validated. [VERIFY: fda_reprocessing_guidance_pdf (Your reprocessing instructions should match these specific process parameters; ranges)]

**Drying time counts too.** A device may be validated with a longer drying time than the sterilizer's preset. FDA has accepted validated drying times in labeling that exceed those on cleared sterilizers and that require setting the dry time by hand. [VERIFY: fda_reprocessing_guidance_pdf (validated drying time specifications)] If the IFU calls for more drying, the cycle is set to that dry time as your procedure directs; a short dry time is a common cause of wet packs.

**Extended cycles.** An "extended cycle" uses longer exposure times or higher or in-between temperatures than common FDA-cleared sterilizers offer, and few or no FDA-cleared indicators or packaging exist for it. FDA calls these cycles a serious technical challenge in health care settings. [VERIFY: fda_reprocessing_guidance_pdf (Extended Cycles)] An IFU that asks for one goes to the lead tech and department leadership before anything is run.

**Typical values, not universal ones.** CDC's table of minimum steam cycle times shows how much the answer depends on sterilizer type and load. In that table, wrapped instruments in a gravity-displacement sterilizer typically get 30 minutes of exposure at 250 °F (121 °C); the same wrapped instruments in a dynamic-air-removal sterilizer get 4 minutes at 270 °F (132 °C), followed by 20-30 minutes of drying. [VERIFY: cdc_ds_steam_cycle_times (Table 7)] Those 2008 figures are minimums for typical items; the device's and the sterilizer's IFU always govern, and Chapter 9 covers cycle types in detail. The BI and chemical indicators you add must also be made for that cycle type and its parameters. [VERIFY: cdc_ds_summary_recommendations (16.d: intended specifically for the type and cycle parameters)] Low-temperature sterilizers work the same way: the device IFU names the system and cycle (Chapter 10).

### Practice set: cycle selection (Q12-Q13)

**Q12.** A device's IFU calls for a prevacuum steam cycle of 4 minutes at 270 °F with 30 minutes of drying. The sterilizer's preset cycle dries for 20 minutes. What should the technician do?

A. Run the preset, since the sterilizer's own cycles are already FDA-cleared
B. Run the cycle with the drying time set to the 30 minutes the IFU validated
C. Run a gravity cycle instead, which typically has a longer dry phase
D. Add 10 minutes of exposure time to make up for the shorter drying phase

### Answer key
**Q12: B** — Correct: the cycle must match the device's validated parameters, and FDA has accepted validated drying times longer than a sterilizer's preset that are set by hand. [VERIFY: fda_reprocessing_guidance_pdf (validated drying time specifications ... manually setting the drying time controls)] Why not the others: A ignores the device's validated dry time; C changes the cycle type the device was validated for; D swaps drying for exposure, two phases that do different jobs.

<!-- TAG: s4 | OUTLINE: 4.VI.C | TEACH: ch11-cycle-selection -->

**Q13.** A loaned device's IFU calls for an exposure time and temperature that none of the department's sterilizers offers as a preset. What is the best response?

A. Pick the preset cycle closest to the IFU values and note it on the load record
B. Run the device twice through the standard cycle to make up the difference
C. Hold the device and escalate so a validated cycle can be confirmed with the manufacturer
D. Sterilize it in whatever low-temperature system is free that day

### Answer key
**Q13: C** — Correct: cycles outside common FDA-cleared settings are extended cycles with limited cleared accessories, and FDA calls them a serious challenge, so the device is held while the department confirms a validated cycle with the manufacturer. [VERIFY: fda_reprocessing_guidance_pdf (Extended Cycles)] Why not the others: A runs a cycle the device was not validated for; B assumes two short exposures equal one validated one, which no IFU says; D switches to a method the IFU may not allow.

<!-- TAG: s4 | OUTLINE: 4.VI.C | TEACH: ch11-cycle-selection -->

## Reading the printout and signing for the load (4.VII.A, 4.VII.B) {#ch11-printout}

**Physical monitors for every load.** Each load is monitored with mechanical indicators (time, temperature and pressure) and chemical indicators. [VERIFY: cdc_ds_summary_recommendations (16.b)] For steam, check the recorded time and temperature on the printout or chart and the pressure on the gauge or record. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: temperature record chart (or computer printout))] When the cycle ends, read the printout before you touch the load and confirm:

1. The cycle type is the one the load needed.
2. The chamber reached the set exposure temperature.
3. It held that temperature for the full exposure time.
4. The pressure readings follow the expected pattern for that cycle.
5. Drying ran for its set time and the cycle ended without an alarm or abort.

If the mechanical or chemical indicators suggest the load was not processed properly, the items are not used. [VERIFY: cdc_ds_summary_recommendations (16.c)] For ethylene oxide, the recorders show time, temperature and pressure, but two essentials, gas concentration and humidity, generally cannot be monitored in health care sterilizers. [VERIFY: cdc_ds_sterilizing_practices (gas concentration and humidity cannot be monitored)]

**Accountability.** Every cycle record names the operator by name or initials, alongside the sterilizer and cycle, the load number, the contents, the exposure parameters and the monitor results. [VERIFY: cdc_ds_summary_recommendations (19.e)] Many departments have the operator initial the printout to show who reviewed it, and some add a second reviewer. Electronic signatures inside a tracking system can serve the same purpose where the system verifies who signed. [VERIFY: va_vha_directive_1116 (Electronic signatures (within an ITS))] Initial only what you personally checked. A missing review or signature is reported and corrected under your policy, never filled in after the fact by someone who did not do the check.

<!-- FACT-CHECK: initialing the printout (and a second reviewer) is taught as department practice; CDC lists the operator's name or initials in each cycle record | cdc_ds_summary_recommendations 19.e; HEDGED to department policy -->

### Practice set: physical monitors and accountability (Q14-Q17)

**Q14.** A steam cycle's printout shows the chamber reached its exposure temperature, but the exposure time ran 2 minutes short of the programmed time. The external indicators on the packs changed color. What should happen to the load?

A. Release it, because the chamber reached the correct temperature
B. Release it, because the external chemical indicators changed
C. Release the instruments but hold linen packs for a second cycle
D. Do not release it, report the short cycle and reprocess per policy

### Answer key
**Q14: D** — Correct: when a mechanical indicator shows the process was not met, the processed items are not used. [VERIFY: cdc_ds_summary_recommendations (16.c)] Why not the others: A ignores that temperature must be held for the full time; B lets an exposure indicator overrule a failed physical record; C splits a load that failed as a whole.

<!-- TAG: s4 | OUTLINE: 4.VII.A | TEACH: ch11-printout -->

**Q15.** What can a technician confirm by reading a steam sterilizer's cycle printout?

A. The cycle type and its recorded time, temperature and pressure
B. The number of spores the cycle killed inside each wrapped tray
C. That every pack in the load is now sterile
D. How much moisture remains inside each package

### Answer key
**Q15: A** — Correct: the printout is a mechanical monitor that records the cycle's time, temperature and pressure. [VERIFY: cdc_ds_sterilizing_practices (Monitoring: temperature record chart (or computer printout))] Why not the others: B is what a biological indicator measures, not the printout; C claims proof of sterility no single monitor gives; D is not recorded, and wet packs are found by inspection.

<!-- TAG: s4 | OUTLINE: 4.VII.A | TEACH: ch11-printout -->

**Q16.** Why does the sterilizer operator write initials on the cycle printout after reviewing it?

A. It shows who reviewed the cycle and is answerable for it
B. It replaces the separate load record that is kept for that cycle
C. It extends the shelf life of the items in that load
D. It shows that the biological indicator came back negative

### Answer key
**Q16: A** — Correct: the operator's name or initials are part of each cycle's record, which makes the person who checked the load identifiable. [VERIFY: cdc_ds_summary_recommendations (19.e)] Why not the others: B confuses one entry with the full record of contents and results; C links initials to shelf life, which depends on package integrity; D claims a BI result that may still be incubating.

<!-- TAG: s4 | OUTLINE: 4.VII.B | TEACH: ch11-printout -->

**Q17.** On the evening shift, a technician finds that several day-shift printouts were filed without the operator's initials. What is the best response?

A. Add her own initials so the file is complete for the next survey
B. Throw out the unsigned printouts, since they are not valid records
C. Report the gap to the lead tech to document and correct
D. Leave them as they are, because the cycles have already finished

### Answer key
**Q17: C** — Correct: CDC calls for documenting deviations from policy and agreeing on corrective action, and records name the person who actually ran each cycle. [VERIFY: cdc_ds_summary_recommendations (19.c, 19.e)] Why not the others: A creates a false record of a review she did not do; B destroys load records the department must keep; D ignores a documentation failure that weakens traceability.

<!-- TAG: s4 | OUTLINE: 4.VII.B | TEACH: ch11-printout -->

## Cooling, staging and keeping the load sterile (4.VII.C, 4.VII.D) {#ch11-cooling-staging}

**Let it cool.** Items sterilized by steam or heat cool before anyone handles them. [VERIFY: cdc_ds_summary_recommendations (Cool steam- or heat-sterilized items)] OSHA's sterilizer safety sheet makes the same point for worker safety: wait until items have cooled before removing them, and use hand protection rated for thermal burns. [VERIFY: osha_quickfacts_autoclaves (Do not remove items ... until they have cooled; oven mitts)] How long a load takes to cool depends on the load, its packaging and the IFU; your department's procedure, based on the standards it follows, sets the time.

**Why handling matters.** After sterilization, items are handled with aseptic technique, and the chance that a package becomes contaminated rises with every extra touch. [VERIFY: cdc_ds_sterilizing_practices (probability of contamination increases with increased handling)] Moisture is the other enemy: a sterile item that gets wet is considered contaminated, because water carries microorganisms in from the air and surfaces. [VERIFY: cdc_ds_sterilizing_practices (Sterile items that become wet are considered contaminated)] Any package that is torn, wet or punctured is repackaged and reprocessed. [VERIFY: cdc_ds_summary_recommendations (18.f)]

**Equipment failure during the cycle.** If a cycle aborts, alarms or ends with a printout that does not meet the parameters, the load is treated as not processed, whatever the packages look like. [VERIFY: cdc_ds_summary_recommendations (16.c)]

**Staging the cooling cart.** Leave the load on the sterilizer cart and move the cart to the cooling area your department designates. CDC lists air movement, traffic, location and humidity among the events that can contaminate a package, so the cooling spot is out of traffic lanes and away from strong air currents such as supply vents. [VERIFY: cdc_ds_sterilizing_practices (Event-related factors ... air movement, traffic, location, humidity)] Do not stack, sort or shelve items until they have reached room temperature, and do not hurry cooling with fans.

<!-- FACT-CHECK: cooling-cart placement out of traffic and away from vents and fans is taught from CDC's event-related contamination factors; cooling time is left to the IFU and department procedure | cdc_ds_sterilizing_practices (Storage); no cached tier-1 source gives a cooling time; HEDGED -->

### Practice set: cooling and staging (Q18-Q21)

**Q18.** A steam load has just finished, and the OR is waiting for one tray from it. What is the correct handling for the load?

A. Pull the tray out hot and carry it straight to the OR
B. Set a fan beside the cart so the tray cools faster
C. Unload the tray onto a sterile storage shelf at once
D. Let the load cool undisturbed before handling the tray

### Answer key
**Q18: D** — Correct: CDC recommends letting items sterilized by steam or heat cool before anyone handles them, and OSHA advises waiting until items cool. [VERIFY: cdc_ds_summary_recommendations (Cool steam- or heat-sterilized items)] Why not the others: A handles a hot pack and risks a burn; B pushes air across the packs, and air movement is one of the events CDC lists as a contamination risk; C handles and shelves the tray before it has cooled.

<!-- TAG: s4 | OUTLINE: 4.VII.C | TEACH: ch11-cooling-staging -->

**Q19.** While unloading a cooled cart, a technician sees water droplets inside a peel pouch. What should be done with the pouch?

A. Put it on the shelf so the moisture can dry before use
B. Wipe the outside of the pouch dry and release it
C. Release it with a note asking the OR to check it
D. Treat it as contaminated and reprocess it

### Answer key
**Q19: D** — Correct: a sterile item that becomes wet is considered contaminated, and a wet package is repackaged and reprocessed. [VERIFY: cdc_ds_summary_recommendations (18.f)] Why not the others: A lets a contaminated item dry and look normal; B treats the outside while the moisture is inside; C passes a known problem to the user instead of reprocessing it.

<!-- TAG: s4 | OUTLINE: 4.VII.C | TEACH: ch11-cooling-staging -->

**Q20.** Where is the best place to stage a cart of freshly sterilized trays while they cool?

A. Beside the doorway to decontamination, where carts are easy to reach
B. Out of traffic and away from strong air flow until cool
C. Directly under a supply air vent, so the trays cool sooner
D. Stacked two high on a counter to free the cart for the next load

### Answer key
**Q20: B** — Correct: CDC lists air movement, traffic and location among the events that can contaminate a package, so cooling carts stand where those are least. [VERIFY: cdc_ds_sterilizing_practices (Event-related factors)] Why not the others: A places sterile items in a busy path next to the dirty area; C puts the packs in strong air movement; D handles and stacks hot packs.

<!-- TAG: s4 | OUTLINE: 4.VII.D | TEACH: ch11-cooling-staging -->

**Q21.** Why are trays left on the sterilizer cart to cool instead of being moved one by one to a counter?

A. The cart keeps the trays above the temperature needed to stay sterile
B. Trays on a counter cannot be scanned into the tracking system
C. More handling means more chance of contamination
D. The cart's shelves absorb any moisture left in the packs

### Answer key
**Q21: C** — Correct: contamination is event-related and becomes more likely with more handling, and items sterilized by heat cool before anyone touches them. [VERIFY: cdc_ds_sterilizing_practices (probability of contamination increases with increased handling)] Why not the others: A suggests heat keeps items sterile, but sterility depends on package integrity; B invents a scanning limit unrelated to cooling; D credits a metal cart with absorbing moisture, which it does not do.

<!-- TAG: s4 | OUTLINE: 4.VII.D | TEACH: ch11-cooling-staging -->

## Handling and incubating biological indicators (4.VII.E) {#ch11-bi-handling}

**Taking the BI out.** A BI or PCD comes out of the load only after the cycle is complete and it has cooled as its IFU directs. Wear the PPE your department's hazard assessment calls for: OSHA requires employers to assess hazards and provide suitable PPE, and hand protection is needed where heat could burn. [VERIFY: osha_quickfacts_autoclaves (29 CFR 1910.132; hand protection; thermal burns)] A self-contained BI is a plastic vial holding a spore strip and growth medium sealed in a crushable glass ampoule. [VERIFY: cdc_ds_sterilizing_practices (crushable glass ampoule)] You activate it by crushing the ampoule so the medium reaches the spores, exactly as the IFU describes; because glass breaks inside the vial, many departments require eye protection and gloves for this step.

<!-- FACT-CHECK: eye protection and gloves when crushing a self-contained BI are taught as department PPE practice from the IFU and hazard assessment | osha_quickfacts_autoclaves (1910.132 hazard assessment); cdc_ds_sterilizing_practices (crushable glass ampoule); HEDGED -->

**Labeling and incubating.** Label each BI with its load number, sterilizer and date before it goes into the incubator, so a result can never be matched to the wrong load. Incubate it, with a control from the same lot, at the temperature in its IFU. [VERIFY: cdc_ds_sterilizing_practices (control biological indicator from the lot used for testing)]

**Read times vary by indicator.** Read the BI at the time its IFU states. CDC traces how read times have shortened: early spore strips needed up to 7 days of incubation, self-contained vials had a maximum of 48 hours with most significant failures showing within 24 hours, and rapid-readout indicators for steam read in as little as 1 to 3 hours depending on the cycle. [VERIFY: cdc_ds_sterilizing_practices (up to 7 days; maximum incubation of 48 hours; 1 hour ... 3 hrs)] The exam may test the idea; your department follows the IFU of the indicator it buys.

### Practice set: handling biological indicators (Q22-Q24)

**Q22.** A technician removes a self-contained BI from a steam load to activate it. Which approach is correct?

A. Let it cool per its IFU and wear the required PPE
B. Crush the ampoule right away while the vial is still hot
C. Place it in the incubator without crushing the ampoule
D. Activate it bare-handed so the vial is less likely to slip

### Answer key
**Q22: A** — Correct: the BI is handled after cooling, with the PPE the employer's hazard assessment requires, including hand protection where heat could burn. [VERIFY: osha_quickfacts_autoclaves (1910.132; hand protection; thermal burns)] Why not the others: B handles a hot glass vial before it cools, against its IFU; C leaves the growth medium sealed away from the spores, so no result can show; D skips the hand protection OSHA describes for heat hazards.

<!-- TAG: s4 | OUTLINE: 4.VII.E | TEACH: ch11-bi-handling -->

**Q23.** A biological indicator from an ethylene oxide load contains *Bacillus atrophaeus* spores. At what temperature does CDC say this organism is incubated?

A. 25-30 °C
B. 35-37 °C
C. 55-60 °C
D. 65-70 °C

### Answer key
**Q23: B** — Correct: CDC gives 35-37 °C for *B. atrophaeus*. [VERIFY: cdc_ds_sterilizing_practices (B. atrophaeus is incubated at 35-37°C)] Why not the others: A is below the range CDC gives for this spore; C is the range for *G. stearothermophilus*, the steam spore; D is above both of CDC's ranges.

<!-- TAG: s4 | OUTLINE: 4.VII.E | TEACH: ch11-bi-handling -->

**Q24.** A self-contained BI's IFU sets its final read at 48 hours. The technician places it in the incubator on Monday at 7:00 a.m. How many days later, at 7:00 a.m., is the final read due?

A. 1 day
B. 2 days
C. 3 days
D. 7 days

### Answer key
**Q24: B** — Correct: 48 / 24 = 2 days, so the final read falls on Wednesday at 7:00 a.m. Why not the others: A reads at 24 hours, half the incubation the IFU sets; C waits 72 hours, a day past the stated read; D uses the 7-day period of older spore strips, not this indicator's IFU.

<!-- TAG: s4 | OUTLINE: 4.VII.E | TEACH: ch11-bi-handling -->

## Quarantine, implants and early release (4.VII.F) {#ch11-quarantine}

**Implant loads wait for the BI.** Every load that contains an implantable item gets a BI, and the items are quarantined, whenever possible, until the BI is negative. [VERIFY: cdc_ds_summary_recommendations (16.g)] An implant is a device put into a body cavity, whether that cavity was made by surgery or occurs naturally. [VERIFY: cdc_ds_flash_sterilization (implantable devices)] Quarantine means the items are clearly held apart and labeled so that no one can pull them by mistake. Items from qualification or product-testing cycles are quarantined the same way until their results are negative. [VERIFY: cdc_ds_sterilizing_practices (quarantined until the test results are negative)]

**Early release.** Sometimes a surgeon needs an implant before its BI has a final result. That is a clinical decision, made by the people your policy names, not by the technician at the release window. Facilities handle it with a written early-release procedure and form. In the VA system, for example, the using service starts an early implant release form, a senior physician leader signs it, and SPS receives it before the item leaves; every early release and load failure is reported for review, and a recall starts if the BI later shows growth. [VERIFY: va_vha_directive_1116 (Early Implant Release Form)] Your part is to follow the procedure, keep the paperwork with the load record, and watch the BI to its final read.

**Implants and immediate-use steam sterilization.** CDC does not recommend flash (immediate-use) sterilization of implants. When it cannot be avoided, keeping the load identification, the patient's name or hospital identifier and the BI result is essential, so results can be traced to the patient who received the item. [VERIFY: cdc_ds_flash_sterilization (recordkeeping (i.e., load identification, patient's name/hospital identifier, and biological indicator result))]

### Practice set: quarantine and early release (Q25-Q27)

**Q25.** A steam load includes a hip implant set, and its BI is still incubating. The OR calls to ask for the set for a case that has not started yet. What should the technician do?

A. Hold it in quarantine unless the early-release procedure is completed
B. Release the set, since its internal chemical indicators reached their end point
C. Release the set, since the cycle printout showed every parameter was met
D. Run the set through an immediate-use cycle so it can go right away

### Answer key
**Q25: A** — Correct: implant loads are quarantined, when possible, until the BI is negative, and any exception runs through the written early-release procedure. [VERIFY: cdc_ds_summary_recommendations (16.g)] Why not the others: B treats a chemical indicator as proof of sterility, which it is not; C relies on the physical record alone; D uses immediate-use sterilization on an implant, which CDC does not recommend.

<!-- TAG: s4 | OUTLINE: 4.VII.F | TEACH: ch11-quarantine -->

**Q26.** An implant must be used before its BI has a final result. What does the department's written early-release procedure provide?

A. Permission for the technician on duty to decide alone
B. A way to skip reading the BI once the item has been used
C. A signed, documented approval that keeps the item traceable
D. A rule that chemical indicators are not needed in trays

### Answer key
**Q26: C** — Correct: early release is documented and signed off under a written procedure, and a recall starts if the BI later shows growth. [VERIFY: va_vha_directive_1116 (Early Implant Release Form; recall ... if biological growth is evidenced)] Why not the others: A puts a clinical decision on the technician; B abandons the BI result the patient's follow-up depends on; D drops a monitor that every load still needs.

<!-- TAG: s4 | OUTLINE: 4.VII.F | TEACH: ch11-quarantine -->

**Q27.** An orthopedic plate had to go through an immediate-use steam cycle because no alternative existed. Which records does CDC call essential?

A. The surgeon's preference card and the case start time
B. The plate's purchase price and its vendor's invoice number
C. Load ID, patient identifier and the BI result
D. The room temperature and humidity in the OR at the time

### Answer key
**Q27: C** — Correct: CDC names load identification, patient identifier and the BI result as the records that let results be traced to the patient. [VERIFY: cdc_ds_flash_sterilization (recordkeeping (i.e., load identification, patient's name/hospital identifier, and biological indicator result))] Why not the others: A records the procedure setup, not the item's processing; B is purchasing data that traces nothing to a patient; D records the room, not the load the implant came from.

<!-- TAG: s4 | OUTLINE: 4.VII.F | TEACH: ch11-quarantine -->

## Reading and recording test results (4.VII.G) {#ch11-results}

**Chemical indicators.** A chemical indicator that reached the end point its manufacturer specifies shows the item was exposed; an internal one shows the sterilant got inside the pack. Neither proves sterility. When any indicator, inside the pack or outside it, points to inadequate processing, the item is not used. [VERIFY: cdc_ds_sterilizing_practices (If the internal and/or external indicator suggests inadequate processing)] [VERIFY: cdc_ds_glossary (Chemical indicator: does not prove the item ... is sterile)]

**Biological indicators.** Read the test BI and its control together. [VERIFY: cdc_ds_glossary (Control, positive)] [VERIFY: cdc_ds_positive_bi_management (Table 12)]

| Test BI | Control BI | What it means |
|---|---|---|
| No growth (negative) | Growth (positive) | Acceptable result; record it |
| Growth (positive) | Growth (positive) | Failure; start the failure procedure |
| Any result | No growth | Invalid run; the spores or incubation are in doubt, so report it and repeat the test |

A positive BI is never written off as a "false positive" on a hunch. False positives do happen, from faulty indicators or poor test technique, but CDC says a result is not treated as false until a thorough review of the whole sterilization process shows that is likely. [VERIFY: cdc_ds_sterilizing_practices (should not be considered a false-positive indicator until a thorough analysis)]

**Release.** A routine load is released when its mechanical and chemical results are acceptable and your policy's BI requirements are met; an implant load waits for its BI as described above. Every result, mechanical, chemical and biological, goes on that cycle's record. [VERIFY: cdc_ds_summary_recommendations (19.e)]

Figure F10 puts the monitoring results in order, from the printout to the release decision.

![Figure F10. Reading the monitors in order: physical monitors, chemical indicators and the biological indicator lead to the release decision, with the failure path below.](../figures/src/f10-monitoring-release.svg "Figure F10"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: interpreting results (Q28-Q29)

**Q28.** After incubation, a steam test BI shows no growth, and the control BI from the same lot also shows no growth. How should the result be handled?

A. Record the test as a pass, since the test BI did not grow
B. Treat the run as invalid, report it and repeat the test
C. Record a sterilizer failure and recall every load since the last test
D. Incubate both for another week and then record a pass

### Answer key
**Q28: B** — Correct: the control must grow to show the spores were alive and the incubation worked, so a dead control means the test result cannot be trusted. [VERIFY: cdc_ds_glossary (Control, positive)] Why not the others: A trusts a negative result that the failed control has made meaningless; C calls a sterilizer failure on a test with no valid evidence either way; D stretches the incubation without fixing what failed.

<!-- TAG: s4 | OUTLINE: 4.VII.G | TEACH: ch11-results -->

**Q29.** An OR nurse calls central service: inside a tray, the internal chemical indicator did not reach its end point, though the external indicator on the wrap did. Following CDC's guidance, what should happen to the tray?

A. Use it, since the external indicator shows it went through a cycle
B. Do not use it, return it for reprocessing and review the load
C. Use it if the sterilizer printout for that load looked normal
D. Re-tape the wrap with a new external indicator and send it back

### Answer key
**Q29: B** — Correct: an indicator, inside the pack or outside it, that points to inadequate processing means the item is not used. [VERIFY: cdc_ds_sterilizing_practices (If the internal and/or external indicator suggests inadequate processing)] Why not the others: A trusts an outside indicator over evidence that sterilant did not reach the contents; C lets a normal chamber record override a failed indicator inside the pack; D hides the failure under fresh tape.

<!-- TAG: s4 | OUTLINE: 4.VII.G | TEACH: ch11-results -->

## Recognizing a process failure (4.VIII.A) {#ch11-failures}

A process failure is any sign that a load may not have met sterilizing conditions. The common ones:

- **A positive BI.** Spore growth in a test BI with a growing control. Positive spore tests are relatively rare and can come from operator error, poor steam delivery or equipment malfunction. [VERIFY: cdc_ds_steam_sterilization (operator error, inadequate steam delivery, or equipment malfunction)] CDC estimates steam sterilization failure at about 1%. [VERIFY: cdc_ds_sterilizing_practices (about 1% for steam)]
- **Parameters not met.** A printout with a short exposure time, a low temperature, an abort or an alarm, or a chemical indicator that did not reach its end point. Those items are not used. [VERIFY: cdc_ds_summary_recommendations (16.c)]
- **A failed air-removal test.** The sterilizer stays out of use until it is inspected and passes. [VERIFY: cdc_ds_steam_sterilization (fails the Bowie-Dick test)]
- **Wet packs.** Moisture found in the tray or its case once the cycle has ended. Heavy metal mass in a set is one cause; how dense the wrap is and how the set is designed also affect drying. [VERIFY: cdc_ds_sterilizing_practices (heavy metal mass is a cause of wet packs)] A blocked drain or a dry time shorter than the IFU calls for are other causes. [VERIFY: cdc_ds_sterilizing_practices (Packaging: other parameters that may influence drying)] [VERIFY: cdc_reach_autoclave_job_aid (Step 10)] A wet pack is treated as contaminated and reprocessed. [VERIFY: cdc_ds_summary_recommendations (18.f)]
- **Steam quality problems.** CDC's protocol for a positive BI includes checking the hospital's steam supply against its standard of at least 97% steam and less than 3% moisture. [VERIFY: cdc_ds_positive_bi_management (≥97% steam, <3% moisture)]

When you find one of these, stop, keep the evidence (printout, indicators, the wet pack itself), tell your supervisor and record it. You report the failure; the investigation and recall decisions follow your department's procedure.

### Practice set: recognizing failures (Q30-Q33)

**Q30.** On opening the sterilizer, a technician finds moisture pooled inside the rigid container of a heavy orthopedic set. What is this, and how is the set handled?

A. Normal condensation that dries in storage, so it is shelved as usual
B. A sign of a positive BI, so the set is sent to the lab for culture
C. An acceptable result if the internal chemical indicator changed color
D. A wet pack, treated as contaminated, reported and reprocessed

### Answer key
**Q30: D** — Correct: moisture in the tray or case once the cycle has ended is a wet pack, and a wet package is treated as contaminated and reprocessed. [VERIFY: cdc_ds_sterilizing_practices (Packaging: wet packs defined)] Why not the others: A stores an item that wet conditions have contaminated; B confuses a drying failure with a biological test result; C lets an exposure indicator excuse moisture that compromises the package.

<!-- TAG: s4 | OUTLINE: 4.VIII.A | TEACH: ch11-failures -->

**Q31.** Which factor does CDC name as a cause of wet packs?

A. Heavy metal mass in the instrument set
B. Running the air-removal test that morning
C. Incubating the day's BIs at 55-60 °C
D. Placing peel pouches on edge in a basket

### Answer key
**Q31: A** — Correct: CDC names heavy metal mass as a cause of wet packs, with wrap density and set design also affecting drying. [VERIFY: cdc_ds_sterilizing_practices (heavy metal mass is a cause of wet packs)] Why not the others: B is the daily air-removal check of an empty chamber, not a feature of the set being dried; C is the correct incubation range for a steam BI and has no effect on packs; D is the loading position CDC recommends for peel packs.

<!-- TAG: s4 | OUTLINE: 4.VIII.A | TEACH: ch11-failures -->

**Q32.** A steam test BI grows, and its control grows as expected. Which causes does CDC name for positive spore tests in steam sterilization?

A. A control BI that grew, which makes the test read positive
B. Operator error, poor steam delivery or equipment malfunction
C. Packing peel pouches on edge in mesh-bottom baskets
D. Running the air-removal test before the first load

### Answer key
**Q32: B** — Correct: CDC attributes positive steam spore tests to operator error, inadequate steam delivery or equipment malfunction. [VERIFY: cdc_ds_steam_sterilization (operator error, inadequate steam delivery, or equipment malfunction)] Why not the others: A misreads a growing control, which is the expected, valid result; C is correct loading practice; D is the required daily test, not a cause of failure.

<!-- TAG: s4 | OUTLINE: 4.VIII.A | TEACH: ch11-failures -->

**Q33.** During a failure investigation, maintenance checks the hospital's steam supply. What standard for steam does CDC's positive-BI protocol cite?

A. At least 85% steam
B. At least 90% steam
C. At least 95% steam
D. At least 97% steam

### Answer key
**Q33: D** — Correct: CDC's table cites a standard of at least 97% steam with less than 3% moisture. [VERIFY: cdc_ds_positive_bi_management (≥97% steam, <3% moisture)] Why not the others: A allows far more moisture than the standard; B still falls short of the standard by seven points; C is close but below the 97% CDC cites.

<!-- TAG: s4 | OUTLINE: 4.VIII.A | TEACH: ch11-failures -->

## After a failure: recall, records and notification (4.VIII.B) {#ch11-recall}

**A positive BI in a steam sterilizer.** CDC's suggested protocol, in order: [VERIFY: cdc_ds_positive_bi_management (Table 12)]

1. Remove the sterilizer from service, then tell the area supervisor and the infection control department.
2. Repeat the BI as soon as possible in three consecutive cycles. A single positive does not by itself require recalling non-implant items unless the sterilizer or the procedure is found defective. If repeat tests stay positive, the items are nonsterile, and everything processed since the last negative BI is recalled and reprocessed.
3. Check that the sterilizer was used correctly (for example, the right time and temperature settings). If not, recall and reprocess everything that was processed inadequately.
4. Have hospital maintenance check for electrical problems and changes in the steam supply, and report abnormalities to whoever services the sterilizer.
5. Check that the right BI was used and read correctly.
6. If all three repeat BIs are negative, the sterilizer returns to service. If not, escalate (sterilizer service inspection, steam line inspection, discussion with the sterilizer manufacturer, a BI from a different manufacturer) and keep the sterilizer closed until the manufacturer confirms it works, then retest with three consecutive cycles.

Implants are the exception to the single-positive rule: they are not used until their BI is negative, so a positive BI in an implant load means those implants are recalled. [VERIFY: cdc_ds_summary_recommendations (16.f, 16.g)]

**Other methods are stricter.** For ethylene oxide, hydrogen peroxide gas plasma and other non-steam methods, a single positive BI makes every item processed in that sterilizer nonsterile, from the cycle with the last negative BI up to the next cycle with a satisfactory BI. Those items are retrieved if possible and reprocessed. [VERIFY: cdc_ds_summary_recommendations (16.e)]

**Who decides about items already used.** If items were used on patients before they could be retrieved, the infection control professional assesses the infection risk, together with staff from surgical services, risk management and central processing. [VERIFY: cdc_ds_sterilizing_practices (infection control professional should assess the risk)] The technician's role is to supply accurate load records and to document what was retrieved.

**Documenting the recall.** Record the failed result, the sterilizer and loads involved, each item located and retrieved, items that could not be retrieved, the people notified and the corrective action. Load numbers and contents lists make this possible (next section).

**Manufacturer recalls.** A recall can also come from outside. FDA defines a recall as the removal or correction, by a firm, of a product on the market that breaks the laws FDA enforces, and it classifies device recalls as Class I, II or III by how serious the health risk is. [VERIFY: ecfr_21cfr7_3 ((g), (m))] A recall does not always mean a device is returned; it may mean inspecting, adjusting, relabeling or repairing it, and a company may recall a whole lot, model or product line. [VERIFY: fda_what_is_recall (Examples of the types of actions)] When a notice arrives, the department uses its records to find every affected item by lot or identifier, quarantines it, follows the notice's instructions and documents what it did.

### Practice set: recall and follow-up (Q34-Q37)

**Q34.** A steam sterilizer's routine BI comes back positive, with a growing control. Following CDC's protocol, what comes first?

A. Recall every item the sterilizer has processed in the past month
B. Run the next scheduled load and recheck the BI next week
C. Remove it from service and notify supervisor and infection control
D. Throw away the BI and record the test as a likely false positive result

### Answer key
**Q34: C** — Correct: CDC's protocol begins by taking the sterilizer out of service and notifying the area supervisor and infection control. [VERIFY: cdc_ds_positive_bi_management (Take the sterilizer out of service)] Why not the others: A recalls far beyond the loads at issue before any repeat test; B keeps using a sterilizer with a positive BI; D labels a result false without the thorough review CDC requires.

<!-- TAG: s4 | OUTLINE: 4.VIII.B | TEACH: ch11-recall -->

**Q35.** A hydrogen peroxide gas plasma sterilizer has a single positive BI. Which items does CDC say are treated as nonsterile?

A. Every item processed since the last negative BI, until a satisfactory BI follows
B. The contents of the single load that carried the positive BI
C. Implantable items from the past week, since other items are exempt
D. No items, unless a second BI also turns positive

### Answer key
**Q35: A** — Correct: for methods other than steam, a single positive BI makes every item processed since the last negative BI nonsterile until a satisfactory BI follows. [VERIFY: cdc_ds_summary_recommendations (16.e)] Why not the others: B applies a narrower scope than CDC gives for non-steam methods; C borrows the steam rule's implant exception and gets it backwards; D waits for a repeat, which is the steam protocol, not the rule here.

<!-- TAG: s4 | OUTLINE: 4.VIII.B | TEACH: ch11-recall -->

**Q36.** After a single positive BI in an ethylene oxide sterilizer, the department must retrieve everything processed since the last negative BI. Load records show 3 loads a day on each of 4 days in that window, and each load held 8 trays. How many trays must be retrieved?

A. 24 trays
B. 32 trays
C. 72 trays
D. 96 trays

### Answer key
**Q36: D** — Correct: 3 x 4 = 12 loads, and 12 x 8 = 96 trays, every tray processed in the window. [VERIFY: cdc_ds_summary_recommendations (16.e)] Why not the others: A counts one day only, 3 loads of 8 trays; B counts one load a day for 4 days; C counts 3 days instead of 4, so 9 loads of 8 trays.

<!-- TAG: s4 | OUTLINE: 4.VIII.B | TEACH: ch11-recall -->

**Q37.** Trays from a recalled steam load were used on two patients before they could be retrieved. Who assesses the infection risk to those patients?

A. The technician who ran the load, working alone
B. The sterilizer manufacturer's field service representative
C. The surgeon who used the trays, working alone
D. Infection prevention, with CS, surgery and risk management staff

### Answer key
**Q37: D** — Correct: CDC assigns the risk assessment to the infection control professional, working with staff from surgical services, risk management and central processing. [VERIFY: cdc_ds_sterilizing_practices (infection control professional should assess the risk)] Why not the others: A places a clinical judgment on the technician; B gives a patient-risk decision to an equipment servicer; C leaves out the team CDC names.

<!-- TAG: s4 | OUTLINE: 4.VIII.B | TEACH: ch11-recall -->

## Load control numbers and traceability (4.IX.A, 4.IX.B, 4.IX.C) {#ch11-load-records}

**The load label.** Each sterilized item carries a load (lot) control number that shows which sterilizer ran it, the load or cycle number, and the sterilization date, plus an expiration date when one applies. [VERIFY: cdc_ds_summary_recommendations (18.c)] A department that uses time-related shelf life labels each pack with an expiration date at sterilization and reprocesses it when the date passes. A department that uses event-related shelf life treats an item as sterile until something compromises the package, so it does not need a calendar expiration date. [VERIFY: cdc_ds_summary_recommendations (18.d, 18.g)]

**The load record.** Each cycle's record captures six things: the sterilizer and cycle type, the load ID number, a list of the contents, the exposure time and temperature, the operator, and the results from all three kinds of monitor. [VERIFY: cdc_ds_summary_recommendations (19.e)] Traceability of load contents is part of CDC's quality control program for sterilized items. [VERIFY: cdc_ds_summary_recommendations (19.d)]

**Manual or computer tracking.** Some departments still keep handwritten load cards and logbooks and print labels with a hand-held label gun. Many now use computer-based instrument tracking systems that scan barcodes on trays and labels; the VA, for example, requires a tracking system that documents all of its reusable device processing. [VERIFY: va_vha_directive_1116 (instrument tracking system (ITS) ... document all RMD processing activity)] FDA's unique device identifier (UDI) appears in plain text and also in a machine-readable form, such as a barcode, that tracking systems scan using automatic identification and data capture (AIDC). [VERIFY: fda_udi_basics (Automatic identification and data capture (AIDC))] Whatever the method, the same information is captured, and it is captured completely and at the time of the work.

**Why the records matter.** Load records are what make a recall precise: they show which items were in a suspect load and where those items went, so the department can retrieve them, and they let infection prevention staff trace results to patients. [VERIFY: cdc_ds_flash_sterilization (epidemiological tracking)] Sterilization records are kept for a period that satisfies the standards your facility follows (CDC cites 3 years as an example), legal time limits for claims (statutes of limitations), plus any state or federal rule. [VERIFY: cdc_ds_summary_recommendations (19.f)] Chapter 3 covers retention and record handling in general.

### Practice set: load records and traceability (Q38-Q42)

**Q38.** Which information should a sterilized item's load control label carry, according to CDC?

A. Sterilizer, load number, sterilization date, any expiration date
B. The patient's name and the surgeon scheduled to use the item
C. The technician's home unit and the shift that packaged it
D. The BI lot number and the incubator's temperature reading

### Answer key
**Q38: A** — Correct: CDC recommends a load number on each sterilized item that shows the sterilizer, the load or cycle, the sterilization date and, where one is used, an expiration date. [VERIFY: cdc_ds_summary_recommendations (18.c)] Why not the others: B adds patient details that are not known when the item is sterilized; C records staffing details instead of the load; D lists BI test data that belong on the load record, not on each item.

<!-- TAG: s4 | OUTLINE: 4.IX.A | TEACH: ch11-load-records -->

**Q39.** A department uses event-related shelf life for its sterile packs. Which element of the load label can it leave off?

A. The sterilizer number
B. The cycle or load number
C. The date of sterilization
D. An expiration date

### Answer key
**Q39: D** — Correct: under event-related practice an item stays usable until its package is compromised, so an expiration date applies only when time-related shelf life is used. [VERIFY: cdc_ds_summary_recommendations (18.c, 18.d)] Why not the others: A drops the sterilizer, which a recall needs to find suspect loads; B drops the cycle number that ties the item to one load's results; C drops the date CDC lists on every load label.

<!-- TAG: s4 | OUTLINE: 4.IX.A | TEACH: ch11-load-records -->

**Q40.** A department replaces its handwritten load cards with a computer tracking system that scans barcodes on trays and labels. What stays the same after the change?

A. Biological indicators are no longer needed for routine loads
B. Load labels are no longer needed on wrapped trays
C. What each cycle's load record must contain
D. Records may be deleted once each load's BI reads negative

### Answer key
**Q40: C** — Correct: the method of recording changes, but CDC's list for each cycle stays the same. [VERIFY: cdc_ds_summary_recommendations (19.e)] Why not the others: A confuses a records tool with a sterility test; B drops the load label that links each item to its cycle; D destroys records that must be kept for the retention period.

<!-- TAG: s4 | OUTLINE: 4.IX.B | TEACH: ch11-load-records -->

**Q41.** During a recall, why does the department need each load's contents list?

A. It sets the shelf life of the items in the load
B. It is needed to bill each procedure to the right patient
C. It replaces the biological indicator for that load
D. It shows which items to find and retrieve

### Answer key
**Q41: D** — Correct: traceability of load contents is part of CDC's quality control program, and the contents list is how a recall finds each affected item. [VERIFY: cdc_ds_summary_recommendations (19.d)] Why not the others: A ties shelf life to a list, but it depends on package integrity; B is a billing purpose unrelated to sterility; C swaps a record for a biological test.

<!-- TAG: s4 | OUTLINE: 4.IX.C | TEACH: ch11-load-records -->

**Q42.** CDC ties how long sterilization records are kept to statutes of limitations as well as to standards. Why do legal time limits matter here?

A. They tell the department how often to run biological indicators
B. They set the expiration date printed on each load label
C. Records may be needed as evidence in a later claim
D. They decide which sterilizer cycle a device should receive

### Answer key
**Q42: C** — Correct: CDC says to keep sterilization records for a period that meets standards, statutes of limitations, and any state or federal rule, because a claim can come long after the care. [VERIFY: cdc_ds_summary_recommendations (19.f)] Why not the others: A confuses retention with test frequency; B confuses records retention with package dating; D confuses a legal time limit with the device's IFU.

<!-- TAG: s4 | OUTLINE: 4.IX.C | TEACH: ch11-load-records -->
