<!-- drafting-notes
Lane E3-t3, Universal Practice Exam 3, Section 4 (Type III), Q76-Q100, written 2026-11-12.
Anchors (lanes.md section 3, E3-t3 slice only): ch11-leak-testing (III.1: leak signs, maker's maximum test pressure),
ch11-inspections-records (III.2: 125 percent / March 1, comfort-cooling annual inspections, full-charge record),
ch11-recovery (III.3: recovery-device high-pressure cut-out, lower the pressure before an oil change),
ch11-recharging (III.4: evaporator charging valve, when to switch vapor to liquid),
ch11-evacuation-repairs (III.5: heat then nitrogen above 85 °F, R-113 exception, on-site dismantling same as service),
ch11-low-pressure-basics and ch11-purge-units (III.6: P-T on a low-pressure chiller, purge log),
ch11-equipment-room-safety (III.7: rupture-disc rating from the maker, all pressurizing below it).
Quotas: III.1 4, III.2 4, III.3 5, III.4 3, III.5 4, III.6 3, III.7 2 = 25.
R/A/N per item: Q76 A, Q77 R, Q78 A, Q79 A, Q80 A, Q81 A, Q82 A, Q83 A, Q84 A, Q85 A, Q86 N, Q87 A, Q88 R,
Q89 A, Q90 A, Q91 A, Q92 A, Q93 A, Q94 A, Q95 A, Q96 A, Q97 A, Q98 A, Q99 A, Q100 A (R 2, A 22, N 1).
Leak-repair stems name the refrigerant (class) and the full charge. No GAP value (maximum test pressure, cut-out setting,
rupture-disc rating) is printed or keyed. Calculation items: Q80, Q81 (125 percent chronic-leaker threshold).
Fictional names: none (roles only).
-->

**Q76.** Over two months, the log for an R-123 centrifugal chiller shows its condenser pressure climbing at the same load and the same entering condenser-water temperature, while the purge unit's daily run time has roughly doubled. What do these two trends point to?

A. An overcharge of refrigerant added at the last service visit
B. Fouled chilled-water tubes in the evaporator that need brushing
C. Air leaking into the low side and collecting in the condenser
D. A rupture disc that has started to weep refrigerant into the room

### Answer key
**Q76: C** — Correct: air drawn in through a low-side leak does not condense, so it builds up in the condenser and raises its pressure while the purge unit runs longer to remove it, and both are signs that a low-pressure chiller is leaking [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A adds refrigerant, and the purge unit sends refrigerant back to the chiller, so it would not run longer; B is an evaporator-side fault that brings in no air for the purge unit to remove; D describes refrigerant leaving the machine, which would not drive the condenser pressure up or the purge time with it.

<!-- FACT-CHECK: air entering through a low-side leak collects in the condenser and raises condensing pressure | ch11-purge-units teaching; epa608_test_topics Type 3 Leak Detection, leak-sign topic -->
<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q77.** During a service visit on a running R-11 chiller, which finding belongs with excessive purging as a sign that air is leaking into the machine?

A. Moisture showing up in the refrigerant circuit
B. Condenser pressure drifting lower than usual at the same load
C. A purge unit that has sat idle for weeks at a time
D. Chilled water leaving a degree colder than its setpoint

### Answer key
**Q77: A** — Correct: a leak on a low side that runs in a vacuum pulls in humid air, so moisture turning up in the system goes with excessive purging and rising condenser pressure as signs that air is getting into a low-pressure chiller [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B has the condenser pressure moving the wrong way, since incoming air drives it up; C describes a purge unit with nothing to remove, the opposite of what inflowing air causes; D is a control or load matter with no link to air entering the machine.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q78.** Your company's written procedure lists one nitrogen test pressure for all of its leak tests, most of them on rooftop units. The installation manual for the R-123 chiller you are about to test gives a lower maximum test pressure. Which value do you follow?

A. The company's value, because a written procedure overrides a manual
B. The higher of the two, so that small leaks show up more clearly
C. Whatever the nitrogen regulator delivers at its full setting
D. The chiller manufacturer's lower maximum for that machine

### Answer key
**Q78: D** — Correct: the maximum leak-test pressure for a low-pressure centrifugal chiller is a Type III topic, and the limit comes from the chiller's maker, which keeps the test under the burst rating of the rupture disc protecting the shell [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A applies a value written for rooftop equipment to a shell built for low internal pressure; B pushes past the maker's limit and can burst the rupture disc and release the charge; C lets the gas supply set the pressure, when the chiller being tested sets the limit.

<!-- FACT-CHECK: maximum leak-test pressure taught as the manufacturer's limit below the rupture disc rating; no number printed (GAP) | tools/refcache/GAPS.md "Values NOT found in any cached tier-1 text"; KEY-FACTS section 8 -->
<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q79.** The purge unit on an R-11 chiller now runs about three times as long each day as it did a year ago. To save energy, the building engineer proposes a timer that limits the purge to a few minutes a day. What is wrong with the plan?

A. Purge units are sealed by their maker and may not be fitted with any added controls
B. The extra purging signals air leaking in, and a timer hides that while the leak goes on
C. A timer would let refrigerant build up in the condenser until the rupture disc bursts
D. Limiting the purge would raise the evaporator pressure above 0 psig while the chiller runs

### Answer key
**Q79: B** — Correct: excessive purging is the sign EPA's Type III topics give that a low-pressure chiller is leaking, so the answer is to find and repair the leak, and capping the purge only leaves the incoming air in the condenser while the leak continues [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A invents a ban on purge controls, when the real problem is the leak being ignored; C confuses refrigerant with the noncondensable air the purge unit removes; D has the evaporator responding to the purge, when the air gathers in the condenser instead.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q80.** A campus owner reviews calendar year 2026 for two comfort-cooling chillers. The north chiller has a 600-lb full charge of R-123, an HCFC, and lost 690 lb during the year. The south chiller has a 480-lb full charge of R-11, a CFC, and lost 620 lb. Which chiller must be reported to EPA as a chronically leaking appliance by March 1, 2027?

A. The north chiller only
B. The south chiller only
C. Both chillers
D. Neither chiller

### Answer key
**Q80: B** — Correct: under 40 CFR 82.157 the report is owed when one year's leakage reaches at least 125 percent of the full charge, and for the south chiller 480 x 1.25 = 600 lb, which its 620 lb loss exceeds, while for the north chiller 600 x 1.25 = 750 lb, more than the 690 lb it lost [VERIFY: cfr40_82_157 ((j))]. Why not the others: A picks the chiller that lost more pounds but less than 125 percent of its own charge; C treats any loss above the full charge, the 100 percent level, as chronic; D misses that the south chiller crossed its own threshold.

<!-- FACT-CHECK: R-11 is a CFC and R-123 an HCFC, so 82.157 applies at 50 lb or more | epa608_test_topics Core glossary (CFC-11 among the most common CFCs); cfr40_82_157 (a) -->
<!-- ANCHOR: ch11-inspections-records -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q81.** An HFC refrigerant fills a comfort-cooling chiller whose full charge is 300 lb, so 40 CFR 84.106 covers it. During calendar year 2026, refrigerant was added three times to replace leakage: 110 lb, 95 lb and 160 lb. Does the owner owe EPA a chronic-leaker report by March 1, 2027?

A. No report is owed because its 365 lb of leakage is under the 375-lb level
B. A report is owed because any yearly loss above the full charge is reported
C. A report is owed because any chiller over its 10 percent rate is a chronic leaker
D. No report is owed because the report covers only CFC and HCFC appliances

### Answer key
**Q81: A** — Correct: the HFC rule uses the same 125 percent test, and here 110 + 95 + 160 = 365 lb against 300 x 1.25 = 375 lb, so the chiller falls just short of the report, although it is well over its leak rate and needs repair [VERIFY: cfr40_84_106 ((j))]. Why not the others: B uses 100 percent of the charge instead of 125 percent; C confuses the 10 percent repair trigger with the chronic-leaker threshold; D overlooks that 84.106 carries its own chronic-leaker report for HFC appliances of 15 lb or more.

<!-- FACT-CHECK: an HFC building chiller is not in the residential/light-commercial AC subsector, so 84.106 covers it at 15 lb or more | hfc_err_fact_sheet_leak_repair_2026 (note 3); cfr40_84_106 (a) -->
<!-- ANCHOR: ch11-inspections-records -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q82.** A downtown office tower is cooled by a chiller holding a full charge of 1,100 lb of R-123, an HCFC. It went over its leak rate, and the leaks were repaired and verified. Under 40 CFR 82.157, what leak-inspection schedule now applies?

A. Every three months, because the full charge is over 500 lb
B. Every month until the next chronic-leaker report is filed
C. Yearly, until its leak-rate figures show a full year below the rate
D. None, because the verification tests already proved the repair

### Answer key
**Q82: C** — Correct: comfort-cooling appliances of any covered size are inspected once per calendar year after an exceedance, until the leak-rate figures show a year under the rate, because the 500-lb split belongs to commercial and industrial process refrigeration [VERIFY: cfr40_82_157 ((g)(1)(iii))]. Why not the others: A borrows the quarterly schedule, which is for commercial or industrial process systems holding 500 lb or more; B invents a monthly schedule tied to a report that has nothing to do with inspections; D treats the verification tests as a stand-in for the ongoing inspections the rule adds.

<!-- ANCHOR: ch11-inspections-records -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q83.** An office chiller installed in 1998 holds a full charge of 850 lb of R-11, a CFC, and is still running. Its file holds the record of that full charge and how it was determined, written at installation. A records clerk wants to shred it because it is decades old and the leak-repair records need only three years. What should the owner do?

A. Shred it, since leak-repair records expire after three years
B. Send it to EPA, which keeps full-charge records for owners
C. Replace it with each new leak-rate calculation as it is done
D. Keep it until the chiller has been retired for three years

### Answer key
**Q83: D** — Correct: the full-charge record, with the method used to determine it, is kept until three years have passed since the appliance was retired, longer than the general three-year retention [VERIFY: cfr40_82_157 ((l)(1))]. Why not the others: A applies the general three-year period to a record the rule keeps for the life of the appliance plus three years; B gives EPA a filing role the rule leaves with the owner; C throws away the full-charge figure that every leak-rate calculation divides by.

<!-- ANCHOR: ch11-inspections-records -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q84.** Partway through recovering the charge from an R-123 chiller, the recovery device shuts itself off. Its discharge gauge reads far above normal, and the helper finds the recovery cylinder's inlet valve still closed. Which control stopped the device?

A. The device's high-pressure cut-out
B. The chiller's rupture disc
C. The chiller's purge unit
D. The device's low-side vacuum switch

### Answer key
**Q84: A** — Correct: with the cylinder valve shut, the device kept pushing against a closed outlet until its discharge pressure climbed too high, the condition a high-pressure cut-out on a recovery device used with low-pressure appliances is there to stop [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: B protects the chiller's shell and sits on the chiller, not on the device's discharge line; C removes noncondensables while the chiller runs and does not control recovery equipment; D would answer a deep vacuum on the inlet side, not a pressure build-up on the outlet side.

<!-- FACT-CHECK: high-pressure cut-out stops the device on excessive discharge pressure (closed cylinder valve as a cause); setting not printed (GAP) | epa608_test_topics Type 3 "High-pressure cut-out level of recovery devices"; ch11-recovery teaching; tools/refcache/GAPS.md -->
<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q85.** The high-pressure cut-out on a recovery device keeps tripping during an R-11 chiller job because the device's condenser is not getting enough cooling. A coworker suggests jumping out the cut-out to finish sooner. What is the right response?

A. Jump it out, since the chiller side is in a vacuum and cannot over-pressurize
B. Jump it out, but stand by the device and watch its gauge closely
C. Leave it at the maker's setting and restore the cooling to the device
D. Raise the cut-out to match the chiller's rupture disc rating instead

### Answer key
**Q85: C** — Correct: the rule says recovery equipment is to be operated per its maker's directions, so the cut-out stays where the maker set it and the fix is the cause of the trip, here the missing condenser cooling [VERIFY: cfr40_82_156 ((g))]. Why not the others: A ignores that the high pressure builds on the device's discharge side, whatever the chiller side reads; B still defeats a safety control the maker built into the device; D sets the device by a rating that belongs to the chiller's shell, not to the recovery device.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q86.** An apprentice asks why a recovery device used on low-pressure chillers needs a high-pressure cut-out at all, since the chiller it pulls from sits in a vacuum. What is the best answer?

A. The cut-out is there to protect the chiller's rupture disc
B. The cut-out moves the device between its liquid and vapor modes
C. The cut-out is left over from high-pressure models and does nothing
D. The device's outlet side can still build high pressure as it fills a cylinder

### Answer key
**Q86: D** — Correct: the chiller side may be in a vacuum, but the device compresses what it pulls out and pushes it into a cylinder, so pressure on its outlet side can climb with a closed cylinder valve or poor cooling, which is why EPA lists the cut-out on these devices as a Type III topic [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A puts the device's own safety control in charge of a relief part on the chiller; B gives the cut-out a phase-switching job that is the technician's to make; C dismisses a control that EPA's topic list treats as part of the job.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q87.** A technician has warmed an R-11 chiller with hot water, and its shell now sits well above atmospheric pressure. He wants to drain the compressor oil right away, while the pressure is up, so the oil flows out faster. What is the problem with that plan?

A. Warm oil is too thin to drain and will leave sludge behind
B. Refrigerant dissolved in the oil would leave with it, unrecovered
C. The oil would freeze the water in the condenser tubes as it drains
D. Draining under pressure would draw air into the low side of the chiller

### Answer key
**Q87: B** — Correct: EPA's oil-change rule calls for reducing the pressure first so that most of the refrigerant held in the oil is recovered, and oil drained from a pressurized shell carries that refrigerant out with it [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]. Why not the others: A makes up a drainage problem, when warming the oil is the recommended step; C confuses draining oil with the freezing risk of a deep vacuum; D has the flow backward, since a shell above atmospheric pressure pushes out, not in.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q88.** On a low-pressure chiller, the oil is drained into a system receiver instead of straight out of the machine. What must happen to that receiver before the oil is taken out of it?

A. It is evacuated or pressurized to the oil-change limit first
B. It is filled with nitrogen so the oil is pushed out faster
C. It is opened right away, since the oil has already left the chiller
D. It is cooled so that the oil thickens before it is drained

### Answer key
**Q88: A** — Correct: EPA's oil-change procedure allows draining the oil into a system receiver that is then evacuated or pressurized to the oil-change limit, so refrigerant coming out of the oil is recovered rather than lost when the receiver is opened [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]. Why not the others: B adds a noncondensable that must be purged later and recovers no refrigerant; C skips the pressure step, so refrigerant still dissolved in the oil escapes; D works against recovery, because cold oil holds more refrigerant than warm oil.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q89.** After a tube repair, a helper connects the charging hose to the relief-valve connection on top of an R-123 chiller's condenser because it is easy to reach. Where should the hose go instead?

A. A service valve on the purge unit
B. The compressor's oil-fill port
C. The condenser's water-box vent
D. The evaporator charging valve

### Answer key
**Q89: D** — Correct: EPA's Type III topics name the evaporator charging valve as the place to charge a centrifugal chiller, the fitting the maker intends for adding refrigerant [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A belongs to the device that separates air from refrigerant, not to charging; B feeds oil to the compressor and is not a refrigerant charging point; C opens the water side of the machine, which never takes refrigerant.

<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q90.** A technician has been charging R-123 vapor into an evacuated chiller with water flowing through its tubes, and the shell pressure is rising. How should he decide when to open the liquid valve?

A. Switch when the gauge needle first moves off its deepest reading
B. Switch after 15 minutes of vapor, whatever the gauge shows
C. Use the R-123 P-T chart and the maker's instructions to find a safe pressure
D. Switch when the purge unit makes its first run of the day

### Answer key
**Q90: C** — Correct: vapor goes in first to keep the tube water from freezing, so liquid may follow only once the shell pressure matches, on the chart for the refrigerant being charged, a temperature at which that water cannot freeze, as the manufacturer's instructions direct [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A switches while the shell is still close to its deepest vacuum, so liquid would flash and ice the tubes; B replaces a pressure check with a clock that ignores the gauge; D times the change by a purge cycle, which has no bearing on the freezing risk.

<!-- FACT-CHECK: switch to liquid once shell pressure is high enough that the tube water cannot freeze, read from the P-T chart and the maker's instructions (no temperature figure printed) | epa608_test_topics Type 3 Recharging Techniques; ch11-recharging teaching -->
<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q91.** A leak on an evacuated R-11 chiller has been repaired, and its initial verification test has passed. Which recharging plan is correct?

A. Vapor through the evaporator charging valve until the pressure is safe for the tubes, then liquid
B. Vapor through the condenser relief connection until the pressure is safe for the tubes, then liquid
C. Vapor through the evaporator charging valve, then liquid as soon as the needle leaves deep vacuum
D. Vapor through a purge unit service valve until its first purge cycle, then liquid

### Answer key
**Q91: A** — Correct: EPA's Type III topics call for charging centrifugal chillers through the evaporator charging valve, and liquid follows the vapor only once the shell pressure is high enough that the tube water cannot freeze [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: B uses a relief connection, which is not a charging point; C lets liquid in while the shell is still nearly at full vacuum, so it would flash and ice the tube water; D charges through the purge unit and times the switch by a purge cycle, neither of which the topics support.

<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q92.** A technician is raising the pressure of an R-113 low-pressure appliance up to 0 psig ahead of a non-major repair that will not be followed by evacuation. His helper wants to connect nitrogen first to save time. Which sequence does the rule call for?

A. Nitrogen first, then heat to finish off the last few inches of vacuum
B. Heat as far as it will go, then nitrogen from there up to atmospheric pressure
C. Nitrogen alone, since R-113 boils high enough to skip the heat step
D. Heat alone, since nitrogen may never be used on a low-pressure appliance

### Answer key
**Q92: B** — Correct: for refrigerants that boil above 85 °F at 29.9 in Hg, such as R-113 (the low-pressure refrigerant EPA's service page names for this exception), the rule requires heat first, as far as it can take the pressure, with nitrogen allowed only from that level up to atmospheric pressure [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)] [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A reverses the order the rule sets; C skips the heat the rule requires before any nitrogen; D overlooks the exception for refrigerants that boil above 85 °F, such as R-113.

<!-- FACT-CHECK: R-113 boils above 85 °F at 29.9 in Hg (consistent with EPA's R-113 nitrogen exception) | epa608_service_practices "except with appliances containing R-113"; cfr40_82_156 (a)(1)(ii) 85 °F split -->
<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q93.** A plant has three low-pressure machines: one charged with R-11, one with R-123 and one with R-113. Each needs a non-major repair and will be pressurized to 0 psig, with no evacuation afterward. On which machines may nitrogen be used, after heat, to finish raising the pressure?

A. All three, as long as heat is used first
B. The R-11 and R-123 machines
C. None of the three machines
D. The R-113 machine alone

### Answer key
**Q93: D** — Correct: the rule bars purge-requiring methods like nitrogen for refrigerants that boil at or below 85 °F at 29.9 in Hg and allows nitrogen, after heat, only for refrigerants that boil above it; EPA's service page names R-113 as the low-pressure refrigerant that qualifies [VERIFY: cfr40_82_156 ((a)(1)(ii))] [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)]. Why not the others: A stretches the above-85 °F exception to refrigerants EPA does not place under it; B picks the two refrigerants the exception leaves out; C overlooks the exception for refrigerants that boil above 85 °F, such as R-113.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q94.** One crew is opening an R-123 chiller to replace its condenser. A second crew is cutting up an identical chiller in the same basement for scrap. How do the evacuation requirements for the two jobs compare?

A. The scrap job may stop once the liquid is out, since nothing will be recharged
B. The scrap job is left to the scrap yard, which recovers whatever refrigerant remains
C. They are the same, because on-site dismantling follows the servicing requirements
D. The scrap job needs a deeper level, because disposal is stricter than service

### Answer key
**Q94: C** — Correct: chillers and other equipment taken apart where they stand are recovered according to EPA's servicing requirements before disposal, so the scrap job is evacuated just like the condenser job [VERIFY: epa608_safe_disposal (Disposal of Equipment Dismantled On-site)]. Why not the others: A leaves behind the vapor that the servicing requirements still require be recovered; B applies the final-processor arrangement for appliances discarded still holding refrigerant; D invents a separate, stricter level for disposal.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q95.** On an R-123 chiller, which job counts as a major repair under the 40 CFR 82.152 definition?

A. Replacing a sight-glass gasket, leaving a 2 square inch opening uncovered for about 40 minutes
B. Retubing the condenser in place, leaving 30 square inches of flow area uncovered all afternoon
C. Replacing a pressure sensor, leaving a 6 square inch opening uncovered for about 10 minutes
D. Changing a filter on the purge unit after valving it off, with no refrigerant-side opening

### Answer key
**Q95: B** — Correct: a repair is major when the compressor, evaporator, condenser or an auxiliary heat-exchange coil comes out, or when the work leaves an opening above 4 square inches of flow area uncovered for longer than 15 minutes, and a condenser retubed in place stays in the chiller but leaves 30 square inches open all afternoon, far past 15 minutes [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")] [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)]. Why not the others: A stays under 4 square inches, so the time does not matter; C passes the size test but not the time test, since 10 minutes is under 15; D removes none of the four named components and opens no flow area.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q96.** A chiller's original nameplate says R-11, but the service file shows it was converted to R-123 years ago. To turn its evaporator gauge reading into a saturation temperature, which chart should the technician use?

A. The R-123 chart, matching what the chiller now holds
B. The R-11 chart, because the nameplate always governs
C. Either chart, since both refrigerants are low-pressure
D. A medium-pressure chart, since retrofits change the class

### Answer key
**Q96: A** — Correct: the P-T relationship differs from one refrigerant to the next, so the reading has to be converted with the chart for the refrigerant the chiller now holds, part of the P-T topic EPA lists for Type III [VERIFY: epa608_test_topics (Type 3, Refrigeration)]. Why not the others: B trusts a label that the service history shows is out of date; C assumes two refrigerants in one pressure class share one P-T curve; D invents a class change, when R-123 is itself a low-pressure refrigerant.

<!-- ANCHOR: ch11-low-pressure-basics -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q97.** On a running R-123 chiller, the evaporator gauge reading has moved by about 1 in Hg since yesterday at the same load. A trainee writes it off as too small to matter. Why should the technician look closer?

A. Any vacuum change on a chiller means the rupture disc is about to open
B. A change that size means the 25 mm Hg absolute level has been crossed
C. Vacuum readings are not used on chillers, so the gauge itself must be faulty
D. Near atmospheric, a small pressure change is a real temperature change

### Answer key
**Q97: D** — Correct: a low-pressure chiller works close to atmospheric pressure, where a small move on the gauge stands for a real change in saturation temperature, which is why how low-pressure refrigerants' pressure and temperature relate is a Type III topic [VERIFY: epa608_test_topics (Type 3, Refrigeration)]. Why not the others: A ties a small vacuum change to a relief device that opens on high pressure; B confuses an operating reading with the level a chiller must reach before it is opened; C contradicts the normal practice of reading a low-pressure evaporator in inches of mercury vacuum.

<!-- ANCHOR: ch11-low-pressure-basics -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q98.** A facility manager wants one routine record that will warn of a low-side leak on an R-11 chiller months before the charge drops enough to notice. Which record fits best?

A. A daily log of purge run time, watched for a rising trend
B. A yearly note of the oil color taken at the annual teardown
C. A monthly reading of the chilled-water supply temperature
D. A copy of the last refrigerant invoice kept in the chiller file

### Answer key
**Q98: A** — Correct: air entering through a low-side leak is what the purge unit removes, so a rising trend in purge run time or counts is often the first warning, long before the charge falls enough to show elsewhere [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B comes once a year and does not track air entering the machine; C stays on setpoint while a small leak brings in air, so it gives no early warning; D records a purchase, not how the chiller is running.

<!-- ANCHOR: ch11-purge-units -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q99.** For a leak test on an R-123 chiller, a technician will raise the pressure with the chiller's built-in pressurization device instead of nitrogen. A helper says the rupture disc rating no longer matters, because heat cannot over-pressurize a chiller. Which response is correct?

A. The helper is right, because only nitrogen can push a shell past its relief rating
B. The helper is right, because a built-in device shuts itself off at 0 psig
C. The rating still applies, since heat raises the pressure too
D. The rating matters solely while the chiller carries its full design load

### Answer key
**Q99: C** — Correct: warming the charge lifts its saturation pressure, so hot water and pressurization devices can drive the shell up just as nitrogen can, and every pressurizing method stays within the manufacturer's limit, below the rupture disc's rating [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A ignores that warming the refrigerant raises the pressure inside the shell; B invents a cut-off point for the device, which must lift the pressure above atmospheric for a leak test; D ties a relief rating to load, when the disc protects the shell whether the chiller runs or not.

<!-- FACT-CHECK: rupture disc rating set by the chiller maker; all pressurizing methods stay below it; no rating printed (GAP) | ch11-equipment-room-safety teaching; tools/refcache/GAPS.md "Rupture-disc pressure on low-pressure chillers"; KEY-FACTS section 8 -->
<!-- ANCHOR: ch11-equipment-room-safety -->
<!-- TAG: t3 | OUTLINE: III.7 -->

**Q100.** During an inspection, the rupture disc on an R-123 chiller is found corroded and must be replaced. The building engineer wants a disc with a higher rating, so that future leak tests can use more pressure. What is the correct response?

A. Fit the higher rating, as long as leak tests stay below the new rating
B. Fit a disc with the rating the chiller manufacturer specifies
C. Fit a disc rated at 45 psia, the low-pressure class boundary
D. Fit any disc that matches the flange size, since discs of one size vent alike

### Answer key
**Q100: B** — Correct: the chiller's maker sets the disc's rating to protect that shell, so a replacement carries the maker's specified rating and every pressurizing job stays below it, the reason maximum test pressure is a Type III topic [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A raises the relief point above what the shell was designed for, so the vessel itself could fail first; C borrows a refrigerant classification line, which says nothing about the vessel's design limit; D picks a disc by fit alone, ignoring the pressure at which it is meant to burst.

<!-- FACT-CHECK: rupture disc rating comes from the chiller manufacturer; no rating printed (GAP) | ch11-equipment-room-safety teaching; tools/refcache/GAPS.md; KEY-FACTS section 8 -->
<!-- ANCHOR: ch11-equipment-room-safety -->
<!-- TAG: t3 | OUTLINE: III.7 -->
