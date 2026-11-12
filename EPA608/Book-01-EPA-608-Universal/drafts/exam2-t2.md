<!-- drafting-notes
Lane E2-t2, Universal Practice Exam 2, Section 3 (Type II), Q51-Q75, written 2026-11-12.
Anchors (lanes.md section 3, E2-t2 slice only): ch09-leak-test-before-charging (II.1), ch09-leak-rate-thresholds,
ch09-repair-extensions, ch09-chronic-leakers-records (II.2), ch10-speeding-recovery (II.3), ch10-before-opening,
ch10-major-repair (II.4), ch10-identify-refrigerant, ch10-no-hydrocarbons (II.5), ch10-equipment-room (alarm slice),
ch10-hermetic-vacuum (after-service slice) (II.6).
Quotas: II.1 4, II.2 6, II.3 4, II.4 5, II.5 3, II.6 3 = 25.
R/A/N per item: Q51 A, Q52 A, Q53 A, Q54 A, Q55 A, Q56 A, Q57 N, Q58 N, Q59 A, Q60 R, Q61 A, Q62 A, Q63 A,
Q64 N, Q65 N, Q66 N, Q67 A, Q68 N, Q69 A, Q70 R, Q71 A, Q72 R, Q73 A, Q74 A, Q75 A (R 3, A 16, N 6).
Leak-repair stems name the refrigerant (class) and the full charge. No GAP value is printed or keyed.
Fictional names: none (roles only).
-->

**Q51.** A technician will check a newly brazed joint on an empty R-407C condensing unit using bubble solution only. The truck carries a cylinder of nitrogen, a cylinder of nitrogen premixed with a trace of R-22, and a cylinder of R-407C. Which should pressurize the unit for this test?

A. The plain nitrogen, which EPA ranks first and which bubble solution can reveal
B. The trace-gas mix, since the topics rank it above nitrogen for every test
C. The R-407C, since it is the unit's own refrigerant and cannot contaminate it
D. The trace-gas mix and the R-407C together, to raise the pressure faster

### Answer key
**Q51: A** — Correct: EPA's Type II topics put nitrogen by itself at the top of the test-gas ranking, and a bubble test shows escaping gas of any kind, so the trace of refrigerant that an electronic detector would need adds nothing here [VERIFY: epa608_test_topics (Type 2, Leak Detection)]. Why not the others: B reverses the ranking, which places the trace-gas mix second, behind nitrogen alone; C picks the choice the ranking puts last and puts refrigerant at risk of escaping through the leak; D adds refrigerant to the test gas for speed, which the ranking does not support and which mixes R-22 into an R-407C unit.

<!-- ANCHOR: ch09-leak-test-before-charging -->
<!-- TAG: t2 | OUTLINE: II.1 -->

**Q52.** After brazing a new filter-drier into an empty R-410A split system, a technician pressurizes it with plain nitrogen. Over an hour the gauge drops, yet an electronic leak detector passed along every joint never alarms. What best explains the silent detector?

A. The nitrogen cooled as it expanded, and the cold gas hides the leak from the sensor
B. The pressure drop proves the leak is inside a coil, beyond the detector's reach
C. The detector responds to refrigerant, and plain nitrogen gives it nothing to sense
D. Electronic detectors work on a system only after it is pulled into a vacuum

### Answer key
**Q52: C** — Correct: an electronic detector senses refrigerant, so with plain nitrogen in the system there is nothing for it to pick up, which is why EPA's ranking lists nitrogen carrying a trace quantity of R-22 as the next choice when a detector will be used [VERIFY: epa608_test_topics (Type 2, Leak Detection)]. Why not the others: A invents a cooling effect, when the issue is what the sensor can detect at all; B treats a pressure drop as locating the leak, though a drop shows only that a leak exists somewhere; D reverses the physics, since nothing flows outward to a detector while the system is in a vacuum.

<!-- FACT-CHECK: electronic detectors respond to refrigerant, not to plain nitrogen, which is why a trace gas is added | epa608_test_topics Type 2 ranks the gases but gives no reason; the reason is general practice, SME pass -->
<!-- ANCHOR: ch09-leak-test-before-charging -->
<!-- TAG: t2 | OUTLINE: II.1 -->

**Q53.** A rooftop unit holding 22 lb of R-410A has needed refrigerant twice since spring. The owner asks you to top it off and skip the leak search to save money. Why do EPA's Type II topics call for a leak test before you recharge it?

A. The leak test result is what the owner files with EPA after each refrigerant addition
B. A recharge without a leak test cancels the unit's pressure-class listing under the rules
C. Refrigerant added to a system with an open leak escapes the way the first charge did
D. Adding refrigerant twice in one year bars any further charging until the unit is replaced

### Answer key
**Q53: C** — Correct: EPA's Type II topics call for leak testing before a recharge, because a new charge put into a leaking system follows the old one out, which wastes refrigerant and releases it to the air [VERIFY: epa608_test_topics (Type 2, Leak Detection)]. Why not the others: A invents a filing duty for every addition on this unit; B invents a listing, when the pressure class comes from the refrigerant's saturation pressure, not from service history; D invents a two-addition limit that appears nowhere in the rules.

<!-- ANCHOR: ch09-leak-test-before-charging -->
<!-- TAG: t2 | OUTLINE: II.1 -->

**Q54.** A technician has replaced the compressor on the condensing unit of an R-404A walk-in cooler. The old charge was recovered, and the unit is empty. Which order of work fits EPA's Type II leak-detection topics?

A. Braze, charge with refrigerant, then leak-test the joints under refrigerant pressure
B. Braze, evacuate and charge, then leak-test once the system is running
C. Braze, charge partway with refrigerant, leak-test, then finish the charge
D. Braze, pressurize with nitrogen and leak-test, then evacuate and charge

### Answer key
**Q54: D** — Correct: EPA's Type II topics put a leak test ahead of any charge and rank nitrogen alone as the preferred test gas, so the new joints are proven tight under nitrogen before refrigerant goes in [VERIFY: epa608_test_topics (Type 2, Leak Detection)]. Why not the others: A charges refrigerant into joints that have never been tested; B waits until the full charge is in and running before looking for leaks; C uses part of the refrigerant charge as the test gas, the choice the ranking puts last.

<!-- ANCHOR: ch09-leak-test-before-charging -->
<!-- TAG: t2 | OUTLINE: II.1 -->

**Q55.** A convenience store's walk-in cooler and its reach-in cases run on one condensing unit with a full charge of 75 lb of R-22, an HCFC. Under 40 CFR 82.157, above what leak rate must the owner repair it?

A. 10 percent
B. 20 percent
C. 30 percent
D. 35 percent

### Answer key
**Q55: B** — Correct: refrigeration in convenience stores falls under retail food, which the definitions place in commercial refrigeration, and for a CFC or HCFC appliance of this size 82.157 sets the commercial refrigeration rate at 20 percent [VERIFY: cfr40_82_152 ("Commercial refrigeration")] [VERIFY: cfr40_82_157 ((c)(2)(i))]. Why not the others: A is the rate for comfort cooling and other appliances, not for retail food refrigeration; C is the industrial process refrigeration rate, and a store cooler is not tied to an industrial process; D is not a trigger rate in either leak-repair rule.

<!-- ANCHOR: ch09-leak-rate-thresholds -->
<!-- TAG: t2 | OUTLINE: II.2 -->

**Q56.** At a gas-fired power plant, an appliance with a full charge of 220 lb of R-134a, an HFC, cools equipment used directly in generating electricity. In 2026, which trigger rate does 40 CFR 84.106 apply to it?

A. 10 percent
B. 15 percent
C. 20 percent
D. 30 percent

### Answer key
**Q56: D** — Correct: the definition of industrial process refrigeration includes appliances used directly in generating electricity, and 84.106 sets 30 percent for industrial process refrigeration [VERIFY: cfr40_84_102 ("Industrial process refrigeration")] [VERIFY: cfr40_84_106 ((c)(2)(ii))]. Why not the others: A treats the appliance as comfort cooling because R-134a is common in chillers, but its use is power generation; B confuses the 15 lb coverage threshold with a leak rate; C is the 20 percent rate set for supermarkets, restaurants and cold storage warehouses.

<!-- ANCHOR: ch09-leak-rate-thresholds -->
<!-- TAG: t2 | OUTLINE: II.2 -->

**Q57.** At a dairy plant, one appliance with a full charge of 400 lb of R-22, an HCFC, has 80 tons of operating capacity: 40 tons chill the production line and 40 tons cool the plant's offices. Which category does 40 CFR 82.157 place it in?

A. Industrial process refrigeration because half or more of its capacity serves the process
B. Comfort cooling because the process does not use a majority of the operating capacity
C. Commercial refrigeration because a dairy plant handles perishable products
D. Two appliances with the process half and the office half rated separately

### Answer key
**Q57: A** — Correct: an appliance that serves both a process and other uses is treated as industrial process refrigeration if at least half its operating capacity is used for the process, and 40 / 80 = 0.5, exactly half, so it qualifies and takes the 30 percent industrial process rate under 82.157 [VERIFY: cfr40_82_152 ("Industrial process refrigeration")] [VERIFY: cfr40_82_157 ((c)(2)(ii))]. Why not the others: B demands more than half of the capacity, when the definition says half or more; C applies the retail food and cold storage category to process chilling on a production line; D splits one appliance by its uses, which the definition does not allow.

<!-- ANCHOR: ch09-leak-rate-thresholds -->
<!-- TAG: t2 | OUTLINE: II.2 -->

**Q58.** A refinery's process refrigeration appliance with a full charge of 900 lb of R-22, an HCFC, exceeded its leak rate. The repair requires an industrial process shutdown, and a replacement part is delivered 240 days after the exceedance. If the owner qualifies for the 82.157 extension for late parts, how many days from the exceedance may the repair take?

A. 120 days
B. 180 days
C. 240 days
D. 270 days

### Answer key
**Q58: D** — Correct: with an industrial process shutdown, the late-parts extension allows as much as 30 days past delivery but never beyond 270 days from the exceedance, so 240 + 30 = 270 days, which is within the cap [VERIFY: cfr40_82_157 ((f)(1)(iii))]. Why not the others: A is the normal repair window with a shutdown, before any extension; B is the cap that applies when no industrial process shutdown is needed; C stops on the delivery day and leaves out the 30 days the rule allows after delivery.

<!-- ANCHOR: ch09-repair-extensions -->
<!-- TAG: t2 | OUTLINE: II.2 -->

**Q59.** The owner of a cold storage system with a full charge of 550 lb of R-22, an HCFC, is over the leak rate and asks about more time for the repairs under 40 CFR 82.157. Which situation is **NOT** a condition that allows an extension?

A. A local regulation makes finishing the repair within 30 days impossible
B. A component that must be replaced cannot be delivered within 30 days
C. The owner's usual contractor has no opening for six weeks
D. The system sits where radiological contamination is present

### Answer key
**Q59: C** — Correct: the rule allows more time only for radiological contamination, other federal, state or local requirements that make the deadline impossible, or replacement components that cannot be obtained in time, and a busy contractor is none of these [VERIFY: cfr40_82_157 ((f)(1))]. Why not the others: A is the other-regulations condition the rule lists; B is the parts-availability condition; D is the radiological-contamination condition.

<!-- ANCHOR: ch09-repair-extensions -->
<!-- TAG: t2 | OUTLINE: II.2 -->

**Q60.** A contractor repairs a restaurant refrigeration system with a full charge of 180 lb of R-22, an HCFC, adds refrigerant, and must leave the owner a service record under 40 CFR 82.157. Which entry must that record include?

A. The technician's certification card number and its issue date
B. The leak rate and the method used to calculate it
C. Each part worked on and the type of work done on that part
D. The invoice number from the refrigerant's purchase

### Answer key
**Q60: C** — Correct: a servicer who is not the owner hands over a record naming the appliance and its location, the date, the parts serviced, the kind of work done on each part, the person who did it, and the amount and type of refrigerant added [VERIFY: cfr40_82_157 ((l)(2))]. Why not the others: A asks for a card number, when the record names the person but not a certification number; B is an owner's entry that an outside servicer does not have to supply; D asks for purchase paperwork, when the record covers the amount and type of refrigerant, not where it was bought.

<!-- ANCHOR: ch09-chronic-leakers-records -->
<!-- TAG: t2 | OUTLINE: II.2 -->

**Q61.** On a 95 °F afternoon you are recovering R-410A from a rooftop unit, and the recovery cylinder has been sitting in direct sun beside the machine. Recovery has slowed to a crawl. Which change addresses the cause?

A. Wrap the cylinder in a heat blanket so the incoming refrigerant stays in the vapor state
B. Move the cylinder into shade and chill it, for example in a container of ice water
C. Switch the hose from the liquid port to the vapor port to cut the flow rate
D. Close the cylinder's vapor valve partway to build back pressure in the hose

### Answer key
**Q61: B** — Correct: a sun-heated cylinder sits at a high pressure, which shrinks the pressure difference that drives refrigerant out of the unit, and chilling the recovery vessel is one of the speed-up methods EPA's Type II topics name [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A heats the cylinder further and raises its pressure even more; C slows the job, since liquid moves faster than vapor; D adds a restriction and raises the pressure the machine must push against.

<!-- FACT-CHECK: a warm cylinder sits at a higher pressure, which narrows the pressure difference; ice water chills a cylinder | epa608_test_topics Type 2 names chilling the recovery vessel; the mechanism is general practice, SME pass -->
<!-- ANCHOR: ch10-speeding-recovery -->
<!-- TAG: t2 | OUTLINE: II.3 -->

**Q62.** Recovery from a split system through its core-type access fittings is slow, even though you are already using short hoses with a large inside diameter. Which step removes the restriction that remains?

A. Remove the valve cores with a core-removal tool before recovery
B. Swap the recovery machine's filter for one with a larger shell
C. Add a second, longer hose in series with the first
D. Raise the setting on the recovery machine's high-pressure switch

### Answer key
**Q62: A** — Correct: the valve cores in the access fittings are a common restriction in the recovery path, and taking them out with a core tool opens that path up, alongside the speed-up methods EPA's topics name [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: B changes a part inside the machine and leaves the fitting restriction in place; C makes the path longer, which slows recovery; D tampers with a safety control and does nothing about the restriction at the fittings.

<!-- FACT-CHECK: valve cores restrict flow through access fittings; removing them with a core tool speeds recovery | general practice, not stated in the cached text; SME pass -->
<!-- ANCHOR: ch10-speeding-recovery -->
<!-- TAG: t2 | OUTLINE: II.3 -->

**Q63.** To push more R-22 out of a split system's outdoor unit on a cool morning, you decide to warm the appliance side. Which method fits EPA's speed-up topic and safe practice?

A. Hold a torch flame on the receiver shell until the frost on it melts
B. Warm the recovery cylinder instead, since heat on either side helps
C. Apply gentle, controlled heat that the equipment maker permits
D. Wait for the afternoon, since heating a charged system is forbidden

### Answer key
**Q63: C** — Correct: heating the appliance or vessel being emptied is one of the speed-up methods EPA's Type II topics name, and the heat should be gentle, controlled and allowed by the equipment maker [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A puts an open flame on a pressurized vessel, which can overheat it and decompose the refrigerant; B heats the wrong side and raises the cylinder's pressure, which slows recovery; D invents a ban, when warming the appliance side is a named speed-up method.

<!-- ANCHOR: ch10-speeding-recovery -->
<!-- TAG: t2 | OUTLINE: II.3 -->

**Q64.** Recovery speed depends on the pressure difference between the appliance and the recovery cylinder. Which of these would **NOT** speed up the job?

A. Chilling the recovery cylinder in ice water
B. Warming the recovery cylinder with a heat blanket
C. Removing the valve cores from the system's access fittings
D. Warming the appliance with controlled heat

### Answer key
**Q64: B** — Correct: warming the recovery cylinder raises its pressure and narrows the pressure difference, the reverse of the two moves EPA's Type II topics recommend, which cool the cylinder and warm the system side [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A lowers the cylinder's pressure and widens the difference; C takes a restriction out of the flow path; D raises the appliance's pressure and widens the difference.

<!-- ANCHOR: ch10-speeding-recovery -->
<!-- TAG: t2 | OUTLINE: II.3 -->

**Q65.** An apprentice notes that the 82.152 definition of a technician lists attaching and detaching hoses and gauges among the steps that can breach the refrigerant circuit. He concludes that hooking gauges to a 40-lb R-410A packaged unit to add refrigerant is opening the appliance, so the unit must be evacuated first. What is the correct reply?

A. He is right, so the unit must reach its Table 1 level before the hoses go on
B. The hookup needs a certified technician but is not opening the appliance
C. He is right, but only for appliances holding 200 lb or more of refrigerant
D. The hookup is a non-major repair, so the unit must first come down to 0 psig

### Answer key
**Q65: B** — Correct: the technician definition settles who must be certified to do the work, while the separate definition of opening an appliance leaves out hooking up and removing hoses and gauges used to read pressures, charge or recover, so no evacuation level applies before the hookup [VERIFY: cfr40_82_152 ("Opening an appliance")] [VERIFY: cfr40_82_152 ("Technician")]. Why not the others: A reads the certification list as if it defined opening the appliance; C invents a charge-size condition that neither definition contains; D treats a gauge hookup as a repair, when the opening definition excludes it altogether.

<!-- ANCHOR: ch10-before-opening -->
<!-- TAG: t2 | OUTLINE: II.4 -->

**Q66.** A filter-drier is being replaced on a chiller holding 300 lb of R-22. No compressor, condenser, evaporator or auxiliary heat-exchange coil comes out. The cut leaves 6 square inches of flow area uncovered, and the new drier is brazed in and the opening closed within 12 minutes. Is this a major repair?

A. Yes, because the opening is larger than 4 square inches
B. Yes, because work on an appliance of 200 lb or more is major
C. No, because the opening was not uncovered for more than 15 minutes
D. No, because a filter-drier swap stays non-major whatever the opening

### Answer key
**Q66: C** — Correct: without removing one of the four named components, a repair is major only if it uncovers more than 4 square inches of flow area for more than 15 minutes, and here the size test is met but the time test is not [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]. Why not the others: A applies only half of the opening test and ignores the time limit; B ties the definition to charge size, which it does not mention; D ignores that a long enough, large enough opening would make any repair major.

<!-- ANCHOR: ch10-major-repair -->
<!-- TAG: t2 | OUTLINE: II.4 -->

**Q67.** A technician replaces the compressor on a rooftop unit holding 60 lb of R-407C. The lines are capped within minutes, so no opening larger than 2 square inches stays uncovered for more than 10 minutes. How does 40 CFR 82.152 classify the job?

A. Not major, because no opening exceeded 4 square inches
B. Major, because removing the compressor makes a repair major by itself
C. Not major, because nothing was left open for more than 15 minutes
D. Major only if the unit had held 200 lb or more of refrigerant

### Answer key
**Q67: B** — Correct: the definition of a major repair has two separate parts, and taking out any one of the four named components, the compressor among them, makes a repair major on its own, whatever the size or duration of the opening [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]. Why not the others: A applies the opening-size test, which matters only when none of the four components comes out; C applies the time test, which also matters only when none of the four components comes out; D adds a charge-size condition the definition does not contain.

<!-- ANCHOR: ch10-major-repair -->
<!-- TAG: t2 | OUTLINE: II.4 -->

**Q68.** Two non-major repairs are scheduled this week: a sight glass on a cooler holding 120 lb of R-134a, and a sight glass on a low-temperature freezer holding 90 lb of R-23. Each opening is small and brief, and neither appliance will be evacuated to the atmosphere afterward. What does 40 CFR 82.156 require before each is opened?

A. The R-134a cooler to 0 psig or lower, and the R-23 freezer to its Table 1 level
B. Both brought down to 0 psig or lower before they are opened
C. The R-23 freezer to 0 psig or lower, and the R-134a cooler to its Table 1 level
D. No pressure reduction for either, since a non-major repair is exempt

### Answer key
**Q68: B** — Correct: for a non-major repair on an appliance that will not be evacuated to the atmosphere afterward, medium-, high- and very high-pressure appliances alike are evacuated to no higher than 0 psig before opening, and R-134a is medium-pressure while R-23 is very high-pressure [VERIFY: cfr40_82_156 ((a)(1)(i))] [VERIFY: cfr40_82_152 ("Medium-pressure appliance"; "Very high-pressure appliance")]. Why not the others: A holds the R-23 freezer to Table 1, though the 0 psig rule covers very high-pressure appliances too; C holds the R-134a cooler to Table 1, though the rule covers medium-pressure appliances too; D treats non-major work as exempt, when it still has to reach 0 psig.

<!-- ANCHOR: ch10-major-repair -->
<!-- TAG: t2 | OUTLINE: II.4 -->

**Q69.** A technician must replace the evaporator coil on a system holding 85 lb of R-407C. The system has no receiver and no service valves that could hold the charge apart from the evaporator section. What does 40 CFR 82.156(a) require?

A. Evacuating the evaporator section alone, since it is the only part being opened
B. Lowering the evaporator section to 0 psig, since a coil swap is not a major repair
C. Pumping the charge into the compressor shell and opening the coil right away
D. Evacuating the whole appliance, since no system receiver can hold the charge

### Answer key
**Q69: D** — Correct: a technician may evacuate just the part being serviced only if its refrigerant can be held in a system receiver, the closed-off section or vessel that holds the charge during the work, so with nothing to hold the charge the whole appliance is evacuated [VERIFY: cfr40_82_156 ((a))] [VERIFY: cfr40_82_152 ("System receiver")]. Why not the others: A skips the condition that the rest of the charge must be held in a system receiver; B treats evaporator removal as non-major, though removing the evaporator makes a repair major; C stores refrigerant in a place that cannot be valved off and opens the coil without reaching any required level.

<!-- ANCHOR: ch10-before-opening -->
<!-- TAG: t2 | OUTLINE: II.4 -->

**Q70.** Which list contains only medium-pressure refrigerants, as the 82.152 definitions classify them?

A. R-22, R-134a and R-114
B. R-12, R-410A and R-500
C. R-12, R-500 and R-124
D. R-23, R-124 and R-134a

### Answer key
**Q70: C** — Correct: the medium-pressure definition names R-114, R-124, R-12, R-134a and R-500 as examples, and all three in this list are on it [VERIFY: cfr40_82_152 ("Medium-pressure appliance")]. Why not the others: A includes R-22, which the definitions list as high-pressure; B includes R-410A, which is high-pressure; D includes R-23, which is very high-pressure.

<!-- ANCHOR: ch10-identify-refrigerant -->
<!-- TAG: t2 | OUTLINE: II.5 -->

**Q71.** A walk-in cooler's nameplate lists R-22, but a tag on the condensing unit shows a retrofit to R-407A three years ago, and the service log agrees. Before you recover the charge, which refrigerant should you plan for?

A. Neither, until a laboratory analysis of a sample comes back
B. R-22, because the factory nameplate outranks any later tag
C. A mix of both, so recover into a cylinder already holding R-22
D. R-407A, as the retrofit tag and log show, checked against its P-T chart

### Answer key
**Q71: D** — Correct: identifying the refrigerant in an appliance is a Type II topic, and the nameplate gives only what the system was built for, so the retrofit tag and service history show what is in it now, with a standing-pressure check against the chart as confirmation [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A stalls the job, when the tag, the log and a P-T check together identify the refrigerant; B ignores a documented conversion that changed the refrigerant; C mixes two refrigerants in one cylinder and ruins both for reclaim.

<!-- FACT-CHECK: the nameplate shows the original refrigerant; a retrofit tag and service history show a conversion; a P-T check confirms | epa608_test_topics Type 2 names identifying refrigerant as a topic; the field method is general practice, SME pass -->
<!-- ANCHOR: ch10-identify-refrigerant -->
<!-- TAG: t2 | OUTLINE: II.5 -->

**Q72.** Since what date has EPA's SNAP program barred refrigerants meeting ASHRAE Standard 34's Class 3 flammability criteria, propane among them, from use in converting existing unitary split air conditioners and heat pumps?

A. July 1, 1992
B. January 3, 2017
C. January 1, 2020
D. January 1, 2025

### Answer key
**Q72: B** — Correct: the SNAP listing for residential and light commercial air conditioning makes Class 3 refrigerants such as propane, isobutane and propylene unacceptable in retrofitted unitary split systems as of January 3, 2017 [VERIFY: snap_residential_ac_heat_pumps (Class 3 retrofit note)]. Why not the others: A is when the Clean Air Act ban on venting during service and disposal took effect, not a SNAP retrofit listing; C is the year production and import of HCFC-22 ended; D is the compliance date for the GWP limit on new residential air-conditioning systems, not a retrofit listing.

<!-- ANCHOR: ch10-no-hydrocarbons -->
<!-- TAG: t2 | OUTLINE: II.5 -->

**Q73.** You reach a supermarket's machine room as its oxygen-deprivation alarm is sounding, and through the door window you see a coworker lying on the floor beside the rack. What is the right action?

A. Take a deep breath, hold it, and run in to drag the coworker out
B. Walk in with an electronic leak detector to find and isolate the leak first
C. Stay out, start the room ventilation from outside, and call responders with SCBA
D. Silence the alarm at the panel, then enter as soon as the horn stops

### Answer key
**Q73: C** — Correct: an oxygen-deprivation alarm means the air inside may not support breathing, so you stay out, ventilate from outside and leave the entry to responders with self-contained breathing apparatus, which EPA's Core topics list as protection in extreme cases [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A sends a second person into the same low-oxygen air that dropped the first one; B puts finding the leak ahead of the hazard to life and sends you into the room; D silences the warning without changing the air in the room.

<!-- FACT-CHECK: stay out of an alarmed equipment room, ventilate from outside, wait for responders with SCBA | epa608_test_topics Type 2 "Safety" names the oxygen-deprivation sensor and Core "Safety" names SCBA for extreme cases; the response steps are general practice, SME pass -->
<!-- ANCHOR: ch10-equipment-room -->
<!-- TAG: t2 | OUTLINE: II.6 -->

**Q74.** You have just finished evacuating a split system holding 30 lb of R-410A after a coil repair. The customer asks you to start the compressor right away so it can pull the refrigerant in. Which sequence fits EPA's Type II safety topic?

A. Start the compressor now, then open the cylinder so it draws vapor in
B. Run the compressor for a few seconds to check rotation, then charge
C. Charge liquid into the suction line with the compressor running from the start
D. Break the vacuum and charge to a positive pressure, then start the compressor

### Answer key
**Q74: D** — Correct: EPA's Type II safety topics say not to energize a hermetic compressor under a vacuum, so the vacuum is broken and the system charged to a positive pressure before the compressor runs [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: A energizes the compressor while the system is still in a deep vacuum; B also energizes it under vacuum, just for a shorter time; C runs the compressor from the start, while the system is still in a vacuum.

<!-- ANCHOR: ch10-hermetic-vacuum -->
<!-- TAG: t2 | OUTLINE: II.6 -->

**Q75.** Partway through charging a split system that had been pulled into a deep vacuum, your compound gauge still shows 5 in Hg of vacuum. May you energize the hermetic compressor yet?

A. Yes, because some refrigerant has already gone into the system
B. No, keep charging until the system is at a positive pressure
C. Yes, as long as the gauge has held steady for 10 minutes
D. No, the system has to sit at a positive pressure for 24 hours first

### Answer key
**Q75: B** — Correct: a reading in inches of mercury vacuum means the system is still below atmospheric pressure, and EPA's Type II safety topics say a hermetic compressor should not be energized under a vacuum, so charging continues until the pressure is positive [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: A starts the compressor while the system is still in a vacuum; C treats a steady gauge as permission, though the system is still below atmospheric pressure; D adds a waiting period the safety topic does not call for.

<!-- ANCHOR: ch10-hermetic-vacuum -->
<!-- TAG: t2 | OUTLINE: II.6 -->
