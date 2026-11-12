<!-- drafting-notes
Lane E1-t3, Universal Practice Exam 1, Section 4 (Type III), Q76-Q100, written 2026-11-12; re-ordered and partly re-angled 2026-11-12 after the blind solve (same-fact items spread apart).
Anchors (lanes.md section 3, E1-t3 slice only): ch11-leak-testing (III.1), ch11-leak-repair-rules (III.2),
ch11-recovery (III.3), ch11-recharging (III.4), ch11-evacuation-repairs (III.5), ch11-low-pressure-basics (III.6),
ch11-equipment-room-safety (III.7).
Quotas: III.1 4 (Q76, Q82, Q91, Q96), III.2 4 (Q79, Q85, Q89, Q95), III.3 5 (Q77, Q83, Q88, Q94, Q98),
III.4 3 (Q78, Q86, Q93), III.5 4 (Q80, Q87, Q92, Q99), III.6 3 (Q84, Q90, Q97), III.7 2 (Q81, Q100) = 25.
R/A/N per item: Q76 A, Q77 A, Q78 A, Q79 A, Q80 A, Q81 A, Q82 A, Q83 A, Q84 A, Q85 A, Q86 N, Q87 A, Q88 N,
Q89 A, Q90 R, Q91 A, Q92 R, Q93 A, Q94 N, Q95 A, Q96 A, Q97 N, Q98 A, Q99 N, Q100 A (R 2, A 18, N 5).
Leak-repair stems name the refrigerant (class) and the full charge. No GAP value is printed or keyed.
Fictional name: Hollis Grange (Q84).
-->

**Q76.** A technician arrives at an idle R-123 chiller whose evaporator gauge shows a few inches of mercury vacuum. She brushes bubble solution over every flange, sees no bubbles and reports the chiller tight. What is wrong with that conclusion?

A. Bubble solution works on R-123 after the chiller has run at full load for an hour
B. A bubble test cannot show where a leak is, so it is not a leak-locating method
C. The shell is in a vacuum, so air leaks inward and nothing pushes out to bubble
D. R-123 vapor dissolves the bubble film before a bubble can form at the leak

### Answer key
**Q76: C** — Correct: with the inside of the chiller below atmospheric pressure, the flow at any opening runs inward, so the pressure has to be raised above atmospheric before a bubble, detector or ultrasonic check can find anything, a step EPA's Type III topics address by ranking the ways to pressurize these machines [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A makes up a run-time condition, and a running chiller's low side is still in a vacuum; B contradicts the leak-inspection definition, which names bubble tests among the methods that locate leaks; D invents a chemical effect, when the real problem is that no refrigerant is pushing outward.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q77.** An R-11 chiller is being taken out of service for scrap, and an apprentice drafts its recovery steps. Which plan matches EPA's Type III recovery topics?

A. Recover vapor first, then the liquid, so the machine starts on the easier phase
B. Recover the liquid, then stop, since the vapor left in the shells hardly counts
C. Recover the liquid first, then keep recovering vapor until the required level is reached
D. Recover vapor only, because pulling liquid from a low-pressure chiller is not allowed

### Answer key
**Q77: C** — Correct: EPA's Type III recovery topics say that taking liquid at the start speeds the job and that vapor must be recovered as well, and a chiller headed for disposal still has an evacuation level to reach [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)]. Why not the others: A starts with the slow vapor phase and leaves the fast liquid phase for last; B leaves the vapor in the shells, which the topics say must be recovered too; D bans the liquid step the topics put first.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q78.** An R-123 chiller has just been evacuated to 25 mm Hg absolute after a compressor replacement, and its tubes are full of water. An apprentice is about to open the liquid valve on the refrigerant drum to start charging. What is the risk?

A. The liquid will carry too much oil into the evaporator shell
B. The purge unit will flood with liquid and shut the chiller down
C. The rupture disc will burst from the sudden rise in pressure
D. The water in the tubes can freeze and split them

### Answer key
**Q78: D** — Correct: liquid entering a shell held at deep vacuum boils off at a very low saturation temperature and chills the tubes, and EPA's Type III topics guard against that by having vapor go in ahead of liquid so tube water cannot freeze [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A names an oil-carryover worry that is not the reason for the vapor-first rule; B pins the problem on the purge unit, whose job is removing air while the chiller runs; C has the pressure doing the wrong thing, since charging a shell at deep vacuum starts far below any relief rating.

<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q79.** A small medical office building is cooled by an air-cooled chiller holding 40 lb of an HFC refrigerant. In 2026 the owner says no leak-repair rule can apply because the building counts as light commercial. Which statement is correct?

A. The owner is right, because 84.106 excludes equipment in small commercial buildings
B. It is covered by 84.106, since chillers are not in the residential and light commercial AC subsector
C. It is covered by 82.157, since the charge tops the 15-lb mark for HFCs
D. Neither rule applies, because the charge is under 50 lb

### Answer key
**Q79: B** — Correct: 84.106 covers appliances holding 15 lb or more of an HFC from January 1, 2026, and its carve-out for air conditioners and heat pumps serving homes and light commercial buildings does not reach this machine, because EPA's fact sheet places chillers in subsectors of their own [VERIFY: cfr40_84_106 ((a)(1), (a)(3)(ii), (a)(4))] [VERIFY: hfc_err_fact_sheet_leak_repair_2026 (note 3)]. Why not the others: A reads the exclusion by building size, when it turns on the type of equipment and chillers sit outside it; C names the Section 608 rule, which covers CFC and HCFC appliances and not HFC-only ones; D applies the 50-lb threshold of 82.157 to an HFC appliance.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q80.** A recovery company sends a 1990-built recovery machine to a hospital for a compressor replacement on a 1,800-lb R-123 chiller. The crew lead says the old machine and the large charge move the chiller into a different column and row of Table 1. What level must the chiller reach before it is opened?

A. 10 in Hg vacuum, the newer-equipment figure for large high-pressure charges
B. 15 in Hg vacuum, the large-charge figure for medium pressure
C. 25 mm Hg absolute, whatever the machine's age or the charge size
D. Atmospheric pressure, because a pre-1993 machine cannot pull a deep vacuum

### Answer key
**Q80: C** — Correct: Table 1 lists one low-pressure figure, 25 mm Hg absolute, under the older-equipment and newer-equipment columns alike, with no 200-lb split [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A takes a figure from the high-pressure rows, which do not apply to a low-pressure chiller; B uses the medium-pressure row, which does not apply to an R-123 chiller either; D stops far short of the required vacuum, and the table sets the low-pressure level the same for older and newer equipment.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q81.** A building owner is replacing an old chiller with a new R-123 machine in the same equipment room, which already has an oxygen deprivation sensor. What else do EPA's Type III topics say the room needs under ASHRAE Standard 15 for the new machine?

A. A second oxygen deprivation sensor mounted beside the chiller
B. A carbon dioxide sensor near the floor
C. A refrigerant sensor for the R-123
D. A smoke detector over the purge unit

### Answer key
**Q81: C** — Correct: EPA's Type III safety topics call under ASHRAE Standard 15 for a refrigerant sensor in the room where an R-123 chiller sits, in addition to the oxygen deprivation sensor the room already has [VERIFY: epa608_test_topics (Type 3, Safety)]. Why not the others: A duplicates the sensor the room already has instead of adding the refrigerant sensor; B watches for a gas that is not the hazard the topic names; D detects smoke, not refrigerant.

<!-- ANCHOR: ch11-equipment-room-safety -->
<!-- TAG: t3 | OUTLINE: III.7 -->

**Q82.** A 900-lb R-11 chiller has a built-in pressurization device, and a nitrogen cylinder with a regulator is on the truck. The helper wants to start with nitrogen because it is quicker to hook up. Which plan follows the order of preference in EPA's Type III topics?

A. Run the built-in pressurization device first, and add nitrogen if heat falls short
B. Start with nitrogen, and switch over to the built-in device if the cylinder runs low
C. Use whichever is quicker, since the topics give the two methods the same rank
D. Add vapor from a drum of R-22 to raise the shell pressure faster than either

### Answer key
**Q82: A** — Correct: EPA's Type III leak-detection topics place a chiller's own heating or pressurization device, like the hot-water method, before nitrogen, so the device goes first and nitrogen is the fallback [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B reverses the order the topics give; C ignores that the topics list the methods in an order of preference; D mixes a second refrigerant into the R-11 charge and contaminates it.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q83.** Before an oil change on an R-123 chiller, the technician finds the oil in the sump at about 70 °F. What do EPA's Type III topics call for before the oil is drained?

A. Heat the oil to 130 °F, then drain it
B. Drain it right away, while it is still cool
C. Chill the oil so the refrigerant stays in it
D. Add fresh oil to dilute the old oil first

### Answer key
**Q83: A** — Correct: the Type III recovery topics say to bring the oil up to 130 °F ahead of draining, so refrigerant dissolved in it boils off and is recovered instead of leaving with the oil [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: B drains cool oil, which still holds dissolved refrigerant; C keeps refrigerant in the oil on purpose, so it leaves the machine when the oil does; D adds oil without driving any refrigerant out of the old charge of oil.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q84.** Hollis Grange holds Type II certification and no other type. A customer asks him to replace a leaking valve on a chiller charged with R-245fa. What should he tell the customer?

A. He may do the job, since R-245fa is a newer refrigerant that Type II covers
B. He may not, since R-245fa makes it a low-pressure appliance that needs Type III
C. He may do the job, provided the chiller holds less than 200 lb
D. He may do the job, since the chiller cools a commercial building

### Answer key
**Q84: B** — Correct: R-245fa is one of the regulation's examples for low-pressure appliances, and anyone servicing or repairing that class of equipment needs Type III certification, which a Universal card includes [VERIFY: cfr40_82_152 ("Low-pressure appliance")] [VERIFY: cfr40_82_161 ((a)(1)(iii))]. Why not the others: A judges the certification by how new the refrigerant is, when the pressure class decides it; C brings in the 200-lb split from the evacuation table, which does not set certification; D ties certification to the kind of building, which the rule does not use.

<!-- ANCHOR: ch11-low-pressure-basics -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q85.** The comfort-cooling chiller in a law firm's office building has a 500-lb full charge of R-123, an HCFC, and falls under 40 CFR 82.157. Over the past 365 days, 50 lb were added, and no follow-up verification test in that time showed the leaks repaired. The owner's rolling-average result comes out at exactly 10 percent. What does the rule require?

A. Repair within 30 days, because the chiller has now reached the comfort-cooling rate
B. A retrofit or retirement plan within 30 days, because 10 percent is the ceiling
C. Repair within 120 days, because a chiller of this size gets the longer period
D. No repair is triggered since the rate must be over 10 percent and not equal to it

### Answer key
**Q85: D** — Correct: 50 / 500 x 100 = 10 percent, and the rule requires repair of appliances whose leak rate is over the applicable rate, which for comfort cooling is 10 percent, so a rate equal to it does not trigger repair [VERIFY: cfr40_82_157 ((c)(1), (c)(2)(iii))]. Why not the others: A treats reaching the rate as going over it; B jumps to a retrofit or retirement plan, which follows an owner's election or a failed repair, not a rate at the threshold; C borrows the 120-day period reserved for repairs that need an industrial process shutdown.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q86.** Liquid R-11 is let into the evaporator shell of a chiller that is still at deep vacuum. What sets how cold that refrigerant gets as it boils?

A. The temperature of the liquid in the drum it came from
B. The pressure in the shell, since a lower pressure means a lower boiling point
C. The purge unit, which draws heat out of the shell while it is in a vacuum
D. The outdoor temperature at the chiller's cooling tower

### Answer key
**Q86: B** — Correct: liquid entering the shell boils at the saturation temperature for the shell's pressure, and at deep vacuum that temperature is far below the freezing point of water, which is the hazard behind EPA's Type III rule of vapor before liquid [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A ties the refrigerant's temperature to the drum, when the shell's pressure sets how cold boiling refrigerant gets; C gives the purge unit a cooling role it does not have; D names a temperature that does not reach the refrigerant boiling inside the shell.

<!-- FACT-CHECK: water freezes at 32 °F; saturation temperature falls with pressure | ch11 teaching "Vapor first, then liquid"; epa608_test_topics Type 3 Recharging Techniques -->
<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q87.** During evacuation of an R-11 chiller before a major repair, the technician's absolute-pressure gauge reads 60 mm Hg absolute. What does that reading mean?

A. It has not reached Table 1, since a higher absolute reading means more pressure
B. It has gone past Table 1, because 60 is a deeper vacuum than 25
C. It meets Table 1, because any reading given in mm Hg absolute is acceptable for a chiller
D. The gauge is faulty, because absolute gauges stop at 25 mm Hg

### Answer key
**Q87: A** — Correct: an absolute scale counts up from a perfect vacuum, so 60 mm Hg absolute is more pressure than the 25 mm Hg absolute Table 1 requires for a low-pressure appliance, and evacuation must continue [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: B reads the absolute scale backward, as if it counted vacuum down from atmosphere; C treats the unit as the requirement, when the requirement is a value on that scale; D blames the gauge for a reading that is normal partway through evacuation.

<!-- FACT-CHECK: an absolute pressure scale starts at zero (a perfect vacuum), so a larger reading is more pressure | cfr40_82_156 Table 1 heading (other rows in inches of Hg vacuum relative to 29.9 in Hg; low-pressure row "25 mm Hg absolute") -->
<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q88.** Recovery from a large R-11 chiller moved many pounds per hour at first, then slowed sharply although the recovery machine is working normally. What is the most likely explanation, and what comes next?

A. The machine's high-pressure cut-out has tripped, which means the job is finished
B. Noncondensables have filled the shell, so the purge unit should take over
C. The oil is saturated with refrigerant, so it should be drained before going on
D. The liquid is gone and vapor moves fewer pounds, so vapor recovery continues

### Answer key
**Q88: D** — Correct: liquid comes out fastest, which is why it is taken first, and once it is gone the rest of the charge leaves as vapor at far fewer pounds per hour, yet that vapor still has to be recovered [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A reads a safety shutdown as a sign of completion, and a tripped cut-out would stop recovery rather than slow it; B gives the purge unit a recovery job it does not do; C drains oil partway through recovery and without heating it first.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q89.** An office tower cools its floors with a chiller whose full charge is 800 lb of R-123, an HCFC, under 40 CFR 82.157. Its owner figures leak rates by the rolling-average method (the sum of pounds added in the last 365 days, over the full charge, multiplied by 100). The owner added 30 lb in May and 42 lb in October, both inside the past 365 days, and no follow-up verification test in that time showed the leaks repaired. What is the leak rate at the October addition?

A. 5.25 percent
B. 9 percent
C. 9.9 percent
D. 10 percent

### Answer key
**Q89: B** — Correct: 30 + 42 = 72 lb added within the 365 days, and 72 / 800 = 0.09, and 0.09 x 100 = 9 percent, which stays at or under the comfort-cooling trigger of 10 percent [VERIFY: cfr40_82_152 ("Leak rate")] [VERIFY: cfr40_82_157 ((c)(2)(iii))]. Why not the others: A counts the October addition alone, 42 / 800 x 100 = 5.25, leaving out the May addition that falls inside the period; C uses the charge remaining after the leak as the divisor, 800 - 72 = 728 and 72 / 728 x 100 = 9.9, rather than by the full charge; D is the comfort-cooling trigger rate, not a value calculated from these additions.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q90.** Which list names only refrigerants that 40 CFR 82.152 gives as examples for low-pressure appliances?

A. R-113, R-11 and R-245fa
B. R-123, R-11 and R-134a
C. R-113, R-12 and R-500
D. R-123, R-245fa and R-410A

### Answer key
**Q90: A** — Correct: the low-pressure definition lists R-11, R-123, R-113 and R-245fa as examples, and this list holds three of them and nothing else [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: B includes R-134a, a medium-pressure example; C includes R-12 and R-500, both medium-pressure examples; D includes R-410A, a high-pressure example.

<!-- ANCHOR: ch11-low-pressure-basics -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q91.** A contractor's proposal for a required leak inspection on a 600-lb R-11 chiller offers four plans. Which plan satisfies what 40 CFR 82.152 says a leak inspection must do?

A. A standing vacuum decay test, followed by a sight glass check
B. A pressure check, followed by a comparison against the charging chart
C. A standing pressure test, followed by an ultrasonic test at each joint
D. A receiver level reading, followed by a standing pressure test

### Answer key
**Q91: C** — Correct: a standing pressure or vacuum decay test shows only that a machine is losing refrigerant, so the definition requires pairing it with a method that finds the leak's location, and ultrasonic testing is one of those [VERIFY: cfr40_82_152 ("Leak inspection")]. Why not the others: A pairs two checks that the definition lists as showing a loss but not its location; B relies on a pressure check and a charging chart, which also cannot point to the leak; D combines a receiver level and a decay test, neither of which locates a leak.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q92.** Using recovery equipment made in 2018, which appliance must be pulled to the deepest vacuum under Table 1 of 40 CFR 82.156 before it is opened for a major repair?

A. A very high-pressure appliance
B. A high-pressure appliance holding 300 lb
C. A medium-pressure appliance holding 300 lb
D. A low-pressure appliance holding 300 lb

### Answer key
**Q92: D** — Correct: the low-pressure row is 25 mm Hg absolute, counted up from a perfect vacuum, which is closer to a perfect vacuum than any of the inches-of-vacuum rows measured down from 29.9 in Hg [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A has a Table 1 level of 0 in Hg vacuum, the shallowest in the table; B has a level of 10 in Hg vacuum with this equipment, far short of a near-perfect vacuum; C has the deepest of the inches-of-vacuum rows, 15 in Hg, but it is still well short of 25 mm Hg absolute.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q93.** A centrifugal R-11 chiller sits at deep vacuum after a compressor replacement. The refrigerant drum has a vapor valve and a liquid valve. How should charging begin?

A. With vapor, raising the shell pressure before any liquid goes in
B. With liquid, since liquid moves more pounds per minute
C. With both valves open at once, to split the load evenly
D. With liquid, after the condenser and chilled-water pumps have been shut off

### Answer key
**Q93: A** — Correct: the Type III recharging topics put vapor ahead of liquid, so the shell pressure comes up before any liquid can flash and freeze the water in the tubes [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: B puts speed ahead of the freezing hazard; C still sends liquid into a shell at deep vacuum; D charges liquid first and also leaves the tube water standing still where the shell is coldest.

<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q94.** Two technicians each drain 5 gallons of oil from identical R-11 chillers. One drains it cold, at 60 °F, and the other warms it to 120 °F first. Which statement is correct?

A. Both remove the same refrigerant, since oil temperature has no effect on it
B. The heated oil removes more refrigerant, because heat helps refrigerant dissolve in oil
C. The cold oil removes more refrigerant, because cold oil holds more of it dissolved
D. Neither removes refrigerant, because chiller oil holds none once recovery starts

### Answer key
**Q94: C** — Correct: chiller oil can carry a great deal of refrigerant in solution, and warm oil holds less of it than cold oil, which is the reason for the 130 °F step in EPA's Type III topics [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]. Why not the others: A ignores the temperature effect behind the 130 °F step in EPA's topics; B reverses it, since heat drives refrigerant out of the oil; D contradicts EPA's point that an appliance's oil can carry plenty of refrigerant in it.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q95.** Over four months, a technician adds R-123 on three separate visits to a comfort-cooling chiller with a 600-lb full charge, covered by 40 CFR 82.157, each time to replace refrigerant lost through leaks. The owner plans to work out one leak rate at the end of the four months. What does the rule require instead?

A. A leak-rate calculation by the owner after each of the three additions
B. A leak-rate calculation by the technician before leaving each visit
C. A single calculation covering the whole calendar year, completed by March 1
D. A calculation once the total added passes 10 percent of the charge

### Answer key
**Q95: A** — Correct: a fresh leak-rate figure is owed by the owner or operator whenever refrigerant goes in, except additions made just after a retrofit or a new installation, or that count as a seasonal variance, and the technician supplies the service record the calculation uses [VERIFY: cfr40_82_157 ((b))]. Why not the others: B moves the owner's calculation onto the technician, whose duty is to hand over documentation of the service; C borrows the March 1 date that belongs to the chronic-leaker report; D makes the calculation wait for the very result it is supposed to measure.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q96.** Before a leak test, controlled hot water is pumped through the tube bundles of a shut-down R-11 chiller whose shell started below atmospheric pressure, and the shell gauge climbs above 0 psig. Where does that added pressure come from?

A. Water seeping out of the tubes into the shell and taking up room there
B. The charge itself, whose saturation pressure rises as it is warmed
C. Air drawn in through the purge unit while the shell is being heated
D. The chilled-water pump, whose pressure carries through the tube walls

### Answer key
**Q96: B** — Correct: a refrigerant's saturation pressure rises with its temperature, so warming the charge lifts the shell above atmospheric pressure with nothing added to the system, the method EPA's Type III topics rank first for pressurizing before a leak test [VERIFY: epa608_test_topics (Type 3, Leak Detection)] [VERIFY: epa608_test_topics (Type 3, Refrigeration)]. Why not the others: A describes a tube leak, a failure rather than the way the method works; C would mean air getting into the machine, the problem a leak causes and nothing a leak test relies on; D treats the water circuit and the refrigerant circuit as one, when the tube walls keep them apart.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q97.** Two machines are running side by side: an R-123 chiller and an R-410A rooftop unit. A leak of the same size opens on each one's evaporator. How do the two leaks differ?

A. Both push refrigerant out, but the R-123 leak is faster because its charge is larger
B. The R-123 leak draws air and moisture in, while the R-410A leak pushes refrigerant out
C. Both draw air in, since evaporators run below atmospheric pressure
D. The R-410A leak draws air in, while the R-123 leak pushes refrigerant out

### Answer key
**Q97: B** — Correct: at atmospheric pressure R-123's boiling point is close to room temperature, so a working R-123 evaporator sits below atmospheric and pulls outside air and moisture in at a leak, while a high-pressure R-410A system stays above atmospheric and loses refrigerant outward [VERIFY: cfr40_82F_appendix_A (5.2.3.2)] [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: A ignores that the R-123 evaporator runs in a vacuum, and charge size does not decide which way the leak flows; C treats the high-pressure unit's evaporator as if it were in a vacuum too; D swaps the two systems.

<!-- FACT-CHECK: an R-410A (high-pressure) evaporator runs above atmospheric pressure in normal operation | cfr40_82_152 "High-pressure appliance" (R-410A listed); ch05 teaching on high side vs low side -->
<!-- ANCHOR: ch11-low-pressure-basics -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q98.** A technician is planning recovery of a 2,000-lb R-123 charge before an evaporator replacement. Which plan is fastest and still meets the rule?

A. Recover vapor from the top of the condenser first, then the liquid
B. Recover vapor alone, so no liquid reaches the recovery machine
C. Pull the liquid, then open the chiller as soon as the gauge reads 0 psig
D. Pull the liquid first, then recover vapor down to 25 mm Hg absolute

### Answer key
**Q98: D** — Correct: taking liquid at the start speeds recovery, vapor must then be recovered too, and removing the evaporator is a major repair, so the chiller must reach 25 mm Hg absolute, the low-pressure evacuation level in Table 1 [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A begins with the slow vapor phase and holds back most of the charge until the end; B moves a huge charge as vapor alone, the slowest way to do the job; C stops at the ceiling used for repairs that are not major, short of the level a major repair needs.

<!-- FACT-CHECK: evaporator removal is a major repair | cfr40_82_152 "Major maintenance, service, or repair" (evaporator named) -->
<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q99.** A chiller reaches 25 mm Hg absolute, but the only other gauge on the job reads in inches of mercury vacuum below a standard atmosphere of 29.9 in Hg. About where should that gauge read?

A. Just under 29.9 in Hg vacuum, since the chiller is near a perfect vacuum
B. At atmospheric pressure on that gauge, since both kinds of scale start at the same point
C. Near 25 in Hg vacuum, since the two scales use the same numbers
D. Near 15 in Hg vacuum, halfway between atmosphere and a perfect vacuum

### Answer key
**Q99: A** — Correct: 25 mm Hg absolute sits just above a perfect vacuum, and on a scale that counts vacuum down from the 29.9 in Hg standard atmosphere used in Table 1, a near-perfect vacuum reads just under 29.9 in Hg [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: B puts the reading at atmospheric pressure, where an inches-of-vacuum scale starts; C carries the number across scales and units as if they matched; D places the chiller halfway to a vacuum, far shallower than 25 mm Hg absolute.

<!-- FACT-CHECK: 25 mm Hg absolute is close to a perfect vacuum, so an inches-of-vacuum gauge reads just under 29.9 in Hg | cfr40_82_156 Table 1 heading "relative to standard atmospheric pressure of 29.9 inches Hg"; ch11 teaching "Absolute versus vacuum" -->
<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q100.** A plant has two equipment rooms: one houses an R-11 chiller and the other an R-123 chiller. Going by EPA's Type III safety topics that cite ASHRAE Standard 15, which sensor plan fits the two rooms?

A. A refrigerant sensor in each room, with no oxygen deprivation sensor needed in either room
B. An oxygen deprivation sensor in the R-123 room alone, because R-11 is a CFC and not an HCFC
C. A refrigerant sensor in the R-11 room alone, because R-11 has the higher ozone depletion potential
D. An oxygen deprivation sensor in both rooms, plus a refrigerant sensor in the R-123 room

### Answer key
**Q100: D** — Correct: the Type III safety topics list an oxygen deprivation sensor in the equipment room with all refrigerants and add a refrigerant sensor for R-123, so both rooms get the oxygen sensor and only the R-123 room gets the refrigerant sensor [VERIFY: epa608_test_topics (Type 3, Safety)]. Why not the others: A drops the oxygen sensor, which the topics apply whatever the refrigerant; B ties the oxygen sensor to the refrigerant family, though it guards against displaced air in any room; C moves the refrigerant sensor to the R-11 room, when the topics name it for R-123.

<!-- ANCHOR: ch11-equipment-room-safety -->
<!-- TAG: t3 | OUTLINE: III.7 -->
