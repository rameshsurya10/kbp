<!-- drafting-notes
Lane E2-t3, Universal Practice Exam 2, Section 4 (Type III), Q76-Q100, written 2026-11-12.
Anchors (lanes.md section 3, E2-t3 slice only): ch11-leak-testing (III.1), ch11-leak-repair-rules and
ch11-inspections-records (III.2), ch11-recovery (III.3), ch11-recharging (III.4), ch11-evacuation-repairs (III.5),
ch11-purge-units (III.6), ch11-equipment-room-safety (III.7).
Quotas: III.1 4, III.2 4, III.3 5, III.4 3, III.5 4, III.6 3, III.7 2 = 25.
R/A/N per item: Q76 A, Q77 N, Q78 A, Q79 A, Q80 A, Q81 N, Q82 A, Q83 A, Q84 A, Q85 N, Q86 A, Q87 A, Q88 A,
Q89 A, Q90 N, Q91 A, Q92 A, Q93 N, Q94 A, Q95 A, Q96 R, Q97 A, Q98 R, Q99 N, Q100 N (R 2, A 16, N 7).
Leak-repair stems name the refrigerant (class) and the full charge. No GAP value is printed or keyed.
Fictional names: none (roles only).
-->

**Q76.** A technician has run controlled hot water through the tubes of an idle R-11 chiller, and the shell pressure has climbed as far as the warm water will take it. It is still too low for refrigerant to push out at a leak. What is the acceptable next step for the leak test?

A. Add dry nitrogen through a regulator to make up the pressure the heat could not reach
B. Turn the water temperature up as far as the boiler allows until the pressure is reached
C. Start the compressor so it pumps the shell pressure up to leak-test level
D. Bleed compressed shop air into the shell, since it contains no refrigerant to lose

### Answer key
**Q76: A** — Correct: EPA's Type III leak-detection topics rank heat ahead of nitrogen, which makes nitrogen the method for the part of the job that heat cannot do, here finishing the climb once warm water has given all it can [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B drops the control on the water temperature, which can carry the shell past the manufacturer's test limit; C would pull the evaporator further into a vacuum instead of raising its pressure; D brings air and moisture into the refrigerant circuit, and compressed air is not a gas for pressurizing a refrigerant system.

<!-- FACT-CHECK: running a low-pressure chiller's compressor lowers evaporator pressure (low side runs in a vacuum) | cfr40_82F_appendix_A (5.2.3.2) boiling near room temperature; ch11-low-pressure-basics -->
<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q77.** Two crews leak-tested identical R-123 chillers in the same plant. One crew warmed its chiller with controlled hot water. The other used nitrogen from the start, although hot water was available. Over the following week, only the nitrogen-tested chiller showed long purge-unit run times and needed refrigerant added. What best explains the extra refrigerant?

A. Nitrogen reacts with R-123 and breaks part of the charge down into other compounds inside the shell
B. The nitrogen had to be purged back out, and refrigerant left the chiller along with it
C. Nitrogen dries out the gasket material, so the joints leaked faster after the test
D. Nitrogen thins the oil, so the oil released refrigerant that was later drained away

### Answer key
**Q77: B** — Correct: nitrogen does not condense in the chiller, so after the test it has to be removed by purging, and refrigerant goes out with it, which is why the regulation restricts pressurizing methods "such as nitrogen" that need later purging and why the Type III topics put heat first [VERIFY: cfr40_82_156 ((a)(1)(ii))] [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A invents a chemical reaction, when nitrogen is used as a test gas because it does not react with the refrigerant; C blames gaskets, which the scenario gives no sign of and which would not explain the long purge run times; D describes an oil effect that has nothing to do with the purge unit carrying refrigerant out.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q78.** In which situation does the order of preference in EPA's Type III topics lead a technician to use nitrogen to raise the pressure of a low-pressure chiller for a leak test?

A. The chiller has a built-in pressurization device, but nitrogen is quicker to hook up
B. Hot water is available, but the suspected leak is small and needs a strong push
C. The chiller is charged with R-11, and the hot-water method is reserved for R-123
D. The chiller has no pressurization device, and no controlled hot water is on site

### Answer key
**Q78: D** — Correct: the Type III topics list the hot-water method or a built-in heating or pressurization device first and nitrogen after them, so nitrogen comes in when neither heat source can be used [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A puts speed ahead of the ranked order, when the built-in device is available and comes first; B skips the available heat source because of the leak's size, which the order does not allow for; C makes up a refrigerant split, when the order applies to low-pressure systems in general.

<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q79.** During a nitrogen leak test on a 700-lb R-123 chiller, an apprentice keeps opening the regulator because the detector has not found anything yet. The lead technician stops him. What outcome is the lead most concerned about?

A. The nitrogen cylinder running empty before the test is finished
B. The rupture disc bursting and sending the chiller's refrigerant into the room
C. The purge unit tripping off and needing a manual reset afterward
D. The evaporator tubes chilling enough to freeze the water that is sitting inside them

### Answer key
**Q79: B** — Correct: the shell is protected by a rupture disc, so pushing the test pressure up without limit can burst it and release the very charge the test is meant to protect, which is why EPA lists the top allowable leak-test pressure for centrifugal low-pressure machines as a Type III topic [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A is an inconvenience, not a release of refrigerant; C names a nuisance that the scenario gives no reason to expect; D is the freezing hazard of deep vacuum during recovery and charging, not of raising the pressure.

<!-- FACT-CHECK: over-pressurizing a low-pressure chiller during a leak test can burst the rupture disc and release the charge; principle only, no rating printed (GAP) | tools/refcache/GAPS.md "Rupture-disc pressure on low-pressure chillers"; KEY-FACTS section 8 -->
<!-- ANCHOR: ch11-leak-testing -->
<!-- TAG: t3 | OUTLINE: III.1 -->

**Q80.** A university's chiller plant has four machines. Which one falls under the leak-repair requirements of 40 CFR 82.157?

A. A 120-lb chiller charged with an HFC refrigerant and nothing else
B. A 45-lb chiller charged with R-123, an HCFC
C. A 90-lb chiller charged with R-11, a CFC
D. A 48-lb chiller charged with R-11, a CFC

### Answer key
**Q80: C** — Correct: since April 10, 2020, 82.157 reaches a chiller when it is charged with a CFC or HCFC (class I or class II) and its full charge is at least 50 lb, and 90 lb of a CFC clears both tests [VERIFY: cfr40_82_157 ((a))]. Why not the others: A holds an HFC alone, and 82.157 leaves out appliances whose charge is entirely a substitute refrigerant; B holds an HCFC but falls short of the 50-lb mark; D holds a CFC but also falls short of the 50-lb mark.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q81.** In 2026 the owner of a 350-lb R-123 comfort-cooling chiller reads that the AIM Act leak-repair rule reaches appliances with as little as 15 lb of refrigerant. Which leak-repair rule governs this chiller?

A. 40 CFR 82.157 alone, since it holds an HCFC and its full charge is 50 lb or more
B. 40 CFR 84.106 alone, since its full charge is far above the 15-lb mark
C. Both rules at once, so the owner must meet whichever of the two deadlines is shorter
D. Neither rule, since production of R-123 for new equipment has ended

### Answer key
**Q81: A** — Correct: R-123 is an HCFC, so a 350-lb charge puts the chiller within 82.157, which starts at 50 lb for CFC and HCFC machines, and 84.106 expressly sets aside any appliance whose refrigerant is entirely ozone-depleting, so an R-123 machine stays with 82.157 [VERIFY: cfr40_82_157 ((a))] [VERIFY: cfr40_84_106 ((a)(3)(i))]. Why not the others: B overlooks the AIM Act rule's exclusion of appliances that hold only an ozone-depleting refrigerant; C assumes an overlap that the exclusion prevents; D confuses the end of new production with the leak-repair rules, which still apply to existing HCFC chillers.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q82.** A comfort-cooling chiller holding 600 lb of R-11, a CFC, is covered by 40 CFR 82.157. Refrigerant added on one visit puts it over its leak rate, which starts the owner's 30-day repair period. Ten days later the owner has the chiller evacuated to atmospheric pressure and shuts it down while parts are ordered. Months later, refrigerant is added back. How many days of the repair period remain at that point?

A. 10 days
B. 20 days
C. 30 days
D. 40 days

### Answer key
**Q82: B** — Correct: evacuating the chiller to at least atmospheric pressure and shutting it down temporarily is mothballing, which suspends the repair time frames until refrigerant is added again, so the clock resumes with 30 - 10 = 20 days left [VERIFY: cfr40_82_152 ("Mothball")] [VERIFY: cfr40_82_157 ((d)(3))]. Why not the others: A gives the days already used instead of the days left; C restarts the period from the beginning, when the rule says the time resumes; D adds the days already used on top of a fresh 30-day period.

<!-- ANCHOR: ch11-leak-repair-rules -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q83.** An office building's comfort-cooling chiller holds 700 lb of R-123, an HCFC, and falls under 40 CFR 82.157. It went over its leak rate and was repaired, so leak inspections are now due on a schedule. An automatic leak detection system monitors the entire chiller continuously and is calibrated every year. What does that system mean for the scheduled inspections?

A. They are not required for the parts of the chiller the calibrated system watches
B. The system replaces them once it has run four quarters in a row without an alarm
C. The system can stand in for them on HFC appliances of 1,500 lb or more, not on this one
D. They stay due on the usual schedule, and the system merely adds alarms between them

### Answer key
**Q83: A** — Correct: the rule excuses appliances, or portions of them, from the quarterly or annual leak inspections when an automatic leak detection system monitors them continuously and is audited or calibrated each year [VERIFY: cfr40_82_157 ((g)(4))]. Why not the others: B borrows the four-quarter idea from the inspection schedule, which is not a condition for using the system; C confuses the size at which the AIM Act rule makes the system mandatory with the conditions for using one in place of inspections; D ignores the exception the rule writes for continuously monitored equipment.

<!-- ANCHOR: ch11-inspections-records -->
<!-- TAG: t3 | OUTLINE: III.2 -->

**Q84.** A technician is pulling the last of the vapor out of an R-123 chiller toward the required recovery vacuum. The building engineer wants to shut off the chilled-water and condenser-water pumps to save energy while the chiller is down. What should the technician tell him?

A. Shut them off, since water stays well above freezing while the machine is idle
B. Keep them running unless the tubes are drained, since boiling refrigerant can freeze the water
C. Shut them off, since moving water warms the shell and slows the recovery
D. Keep the condenser pump on and stop the chilled-water pump, since evaporator tubes cannot freeze

### Answer key
**Q84: B** — Correct: EPA's Type III recovery topics want the tube water kept moving, or taken out, during evacuation, because refrigerant boiling at falling pressure chills the tubes and can freeze the water in them [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A forgets that the refrigerant in the shell is still boiling and cooling the tubes even with the compressor off; C trades the freezing hazard for speed, when warmth in the shell actually helps refrigerant boil off; D leaves still water in the evaporator, where the boiling refrigerant does the most chilling.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q85.** Why can letting the tube water freeze during recovery from a low-pressure chiller turn a routine job into a much bigger repair?

A. Ice can split a tube, and the split lets water into the chiller's refrigerant side
B. Ice raises the shell pressure past the rupture disc's rating and dumps the whole charge
C. Frozen water stops the recovery machine's compressor from pulling any vapor
D. Ice forms in the purge unit and blocks it from separating air from refrigerant

### Answer key
**Q85: A** — Correct: the Type III recovery topics require circulating or removing the water so it cannot freeze, because water expanding into ice can crack a tube, and a cracked tube opens a path for water into the refrigerant circuit [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: B reverses the direction of the pressure change, since freezing comes with deep vacuum, not high pressure; C confuses ice in the water tubes with the recovery machine, which keeps running; D places the ice in the purge unit, which is not where the freezing hazard lies.

<!-- FACT-CHECK: frozen tube water can split a tube and let water into the refrigerant circuit (reason behind the topic) | epa608_test_topics (Type 3, Recovery Techniques) "prevent freezing"; ch11-recovery teaching -->
<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q86.** The condenser-water pump on an R-11 chiller has failed, and recovery has to begin today. The chilled-water pump still works. Which plan deals with the freezing risk in the condenser tubes?

A. Recover the liquid and leave the vapor behind, so the shell stays out of a deep vacuum for good
B. Recover as fast as possible, so the condenser tubes have no time to cool down
C. Leave the condenser water standing in the tubes, since still water resists freezing
D. Drain the water out of the condenser tubes before pulling the shell into a deep vacuum

### Answer key
**Q86: D** — Correct: the Type III topics give two ways to protect the tubes during evacuation, keeping the water circulating or removing it, so with no pump to move the condenser water, draining those tubes is the remaining choice [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A stops short of the vapor, which also has to be recovered down to the required level; B relies on speed, when the chilling comes from boiling refrigerant at low pressure however fast the job runs; C gets it backward, since standing water is the water most likely to freeze.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q87.** An R-123 chiller has just reached the required recovery vacuum. The technician valves off the recovery machine and watches the gauge, and over the next ten minutes the pressure in the chiller climbs. What is the right next step?

A. Open the chiller, since a small rise after valving off is normal warming of the shell
B. Resume recovery, since refrigerant is still coming out of trapped liquid or the oil
C. Pressurize the chiller with nitrogen to stop the rise before it is opened
D. Leave the job as finished, since the required level was reached once

### Answer key
**Q87: B** — Correct: EPA's Type III recovery topics call for waiting a few minutes after the recovery vacuum is reached, because a pressure rise shows liquid refrigerant still sitting in the machine or dissolved in its oil, so recovery has to continue [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)]. Why not the others: A explains away the rise, which is the sign of refrigerant still boiling off; C covers the symptom with nitrogen and leaves the refrigerant in the machine; D treats a level reached for a moment as the job done, when refrigerant is still coming out.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q88.** A contractor is shopping for a recovery machine to use on R-123 chillers, and it must be certified for low-pressure appliances. Under Table 2 of 40 CFR 82.158, what level of evacuation must such a machine be able to reach?

A. 10 in Hg vacuum, the level for high-pressure appliances under 200 lb
B. 15 in Hg vacuum, the level for medium-pressure appliances of 200 lb or more
C. 25 mm Hg absolute, the level listed for low-pressure appliances
D. No set level, since a low-pressure chiller already runs in a vacuum

### Answer key
**Q88: C** — Correct: Table 2 lists 25 mm Hg absolute as the level a recovery or recycling machine meant for low-pressure appliances must achieve, whether it was made before or after November 15, 1993 [VERIFY: cfr40_82_158 (Table 2)]. Why not the others: A is the Table 2 level for newer machines used on other high-pressure appliances under 200 lb; B is the deepest inches-of-vacuum level in the table, but the low-pressure row goes deeper still; D confuses how a chiller runs with what its recovery machine must prove it can reach.

<!-- ANCHOR: ch11-recovery -->
<!-- TAG: t3 | OUTLINE: III.3 -->

**Q89.** A leaking tube joint on a 900-lb R-123 comfort-cooling chiller, covered by 40 CFR 82.157, was repaired after the chiller was evacuated. Each plan below charges vapor before liquid. Which plan puts the initial verification test where the rule requires it?

A. Repair, vapor charge, liquid charge, initial verification test, and then the follow-up test
B. Repair, vapor charge, initial verification test, liquid charge, then the follow-up test
C. Repair, initial verification test, vapor charge, liquid charge, follow-up test
D. Repair, vapor charge, liquid charge, follow-up test, initial verification test

### Answer key
**Q89: C** — Correct: when a repair needed the appliance or part of it evacuated, the initial verification test has to be done before any refrigerant is added, so it sits between the repair and the first vapor charge [VERIFY: cfr40_82_157 ((e)(1)(ii))]. Why not the others: A waits for the whole charge to go in, which is the opposite of the rule; B lets vapor refrigerant in before the test; D also puts the follow-up test ahead of the initial test it is meant to follow.

<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q90.** On a 1,200-lb R-11 chiller covered by 40 CFR 82.157, only the condenser was valved off and evacuated to replace a leaking tube, while the rest of the charge stayed isolated in the evaporator. The repair is finished. The lead wants to open the isolation valves and let refrigerant flow back into the condenser now, and do the initial verification test later. What does the rule say?

A. Go ahead, since the test rule is limited to repairs where the entire chiller was evacuated
B. Go ahead, since refrigerant moved inside the chiller is not an addition
C. Wait, since no test may begin until the chiller has run for 10 days
D. Wait, since the test has to come before refrigerant goes back into the evacuated part

### Answer key
**Q90: D** — Correct: the initial verification test must be done before refrigerant is added when the repair required evacuating the appliance or a portion of it, so the evacuated condenser is tested before refrigerant returns to it [VERIFY: cfr40_82_157 ((e)(1)(ii))]. Why not the others: A reads the rule as covering whole-appliance evacuations alone, when it names a portion of the appliance too; B reasons from where the refrigerant comes from, when the rule looks at whether refrigerant goes into the evacuated part before the test; C turns the 10-day window for the follow-up test into a waiting period before the initial test.

<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q91.** A technician is charging vapor into an evacuated R-123 chiller and notices that the chilled-water pump is off. The chiller maker's instructions call for water flow through the tubes during charging. What should the technician do?

A. Keep charging, since vapor going in first already removes any freezing risk
B. Switch to liquid at once, so the charging finishes before the tubes cool
C. Start the water flowing through the tubes before charging continues
D. Drain the water and finish charging, since dry tubes cannot freeze

### Answer key
**Q91: C** — Correct: refrigerant entering a shell at deep vacuum can chill the tubes enough to freeze the water, the hazard EPA's Type III recharging topics guard against, and keeping water moving through the tubes as the maker directs is part of that protection [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A treats vapor-first as the whole answer, when the maker's instructions also call for flow; B makes the freezing hazard worse, since liquid flashing at low pressure chills the tubes fastest; D sets aside the maker's instructions to suit the technician.

<!-- FACT-CHECK: most manufacturers call for water flowing through the tubes while a low-pressure chiller is charged; follow the maker's instructions | ch11-recharging teaching; epa608_test_topics (Type 3, Recharging Techniques) "prevent freezing of water in the tubes" -->
<!-- ANCHOR: ch11-recharging -->
<!-- TAG: t3 | OUTLINE: III.4 -->

**Q92.** A technician must replace a leaking gasket on a sight glass of an R-123 chiller. The job is a non-major repair, and the chiller will not be evacuated after it. The chiller now sits a few inches of mercury below atmospheric pressure. How should it be prepared before the gasket joint is opened?

A. Open it as it is, since the vacuum keeps refrigerant from escaping
B. Add nitrogen until the gauge reads a few psig, so the opening blows clean
C. Warm it until the pressure is up to, but not above, 0 psig, then open it
D. Warm it until it reaches several psig, so escaping vapor keeps the air out

### Answer key
**Q92: C** — Correct: for a non-major repair not followed by evacuation, a low-pressure appliance must be pressurized to no higher than 0 psig before it is opened, and heat is the way to do it for this chiller [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A opens the chiller in a vacuum, so air and moisture rush in at the opening; B uses a purge-requiring gas and also goes above the 0 psig ceiling; D overshoots the 0 psig ceiling, so refrigerant would push out of the open joint.

<!-- FACT-CHECK: R-123 boils below 85 °F at 29.9 in Hg (so nitrogen is not allowed for this pressurizing) | cfr40_82F_appendix_A (5.2.3.2) R-123 boils near room temperature; epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation) nitrogen only with R-113 -->
<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q93.** For a non-major repair with no evacuation afterward, 40 CFR 82.156 has a low-pressure chiller pressurized to no higher than 0 psig before it is opened, rather than opened in its usual vacuum or raised well above 0 psig. What does that pressure accomplish at the opening?

A. Inside and outside pressures nearly match, so little air is drawn in and little refrigerant is pushed out
B. The refrigerant can no longer boil at that pressure, so none of it can turn to vapor and escape
C. Any refrigerant lost at the opening is then left out of the appliance's leak-rate calculation
D. The refrigerant cannot chill the tube water to freezing while the shell stands open

### Answer key
**Q93: A** — Correct: the rule requires pressurizing a low-pressure appliance to no higher than 0 psig before opening it for this kind of repair [VERIFY: cfr40_82_156 ((a)(1)(ii))], and 0 psig is atmospheric pressure, so the inside sits close to the outside pressure and neither air nor refrigerant moves much through the opening. Why not the others: B misstates the P-T relationship, since refrigerant still boils and evaporates at atmospheric pressure; C invents a leak-rate exclusion, since the leak rate is figured from the refrigerant added to the appliance, whatever the pressure when it was opened [VERIFY: cfr40_82_152 ("Leak rate")]; D borrows the tube-freezing hazard of charging a chiller in deep vacuum, which is not why the rule sets the opening pressure.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q94.** The data sheet for a low-pressure chiller lists its refrigerant's boiling point at 29.9 in Hg as 75 °F. For a non-major repair, warm water has raised the chiller to a few inches of mercury vacuum, but no further. What may the technician do next to bring the pressure up?

A. Add nitrogen to reach 0 psig, since heat has done what it can
B. Open the chiller as it is, since a few inches of vacuum is close enough to atmospheric
C. Add nitrogen to reach 5 psig, the limit that applies to oil changes
D. Keep using heat, such as warmer controlled water, since nitrogen is not allowed here

### Answer key
**Q94: D** — Correct: a low-pressure appliance whose refrigerant boils at or below 85 °F at 29.9 in Hg may not be pressurized with methods such as nitrogen that need later purging, so heat is the only route [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A is the step allowed only for refrigerants that boil above 85 °F; B opens the chiller below atmospheric pressure, so air and moisture rush in; C borrows the oil-change limit and still relies on nitrogen.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q95.** A plant has two low-pressure chillers that each need a non-major repair with no evacuation afterward. Chiller 1's refrigerant boils at exactly 85 °F at 29.9 in Hg. Chiller 2's refrigerant boils at 118 °F at 29.9 in Hg. On which chiller is nitrogen ruled out entirely for raising the pressure?

A. Chiller 2, since its higher boiling point keeps its pressure lower
B. Both chillers, since nitrogen may never be used on a low-pressure appliance
C. Chiller 1, since its refrigerant's boiling point is not above 85 °F
D. Neither chiller, since nitrogen may follow heat on any low-pressure appliance

### Answer key
**Q95: C** — Correct: the ban on purge-requiring methods such as nitrogen covers refrigerants that boil at or below 85 °F at 29.9 in Hg, and a boiling point of exactly 85 °F sits inside that group [VERIFY: cfr40_82_156 ((a)(1)(ii))] [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)]. Why not the others: A has the rule backward, since heat first and then nitrogen is the method for refrigerants that boil above 85 °F; B overlooks the case the rule allows for higher-boiling refrigerants such as R-113; D ignores the 85 °F line, at or below which nitrogen is barred.

<!-- ANCHOR: ch11-evacuation-repairs -->
<!-- TAG: t3 | OUTLINE: III.5 -->

**Q96.** Where does the purge unit on a low-pressure chiller draw the vapor it processes, and why there?

A. From the top of the condenser, where air that will not condense collects
B. From the bottom of the evaporator, where the oil and the liquid refrigerant pool
C. From the compressor discharge, where the pressure in the chiller peaks
D. From the evaporator charging valve, where vapor enters during charging

### Answer key
**Q96: A** — Correct: noncondensable air does not condense at condenser conditions, so it gathers at the top of the condenser, and the purge unit draws its sample there, separates the air, returns the refrigerant and discharges the air [VERIFY: epa608_test_topics (Type 3, Refrigeration)]. Why not the others: B is where oil and liquid collect, not air; C is a point of high pressure in the refrigerant flow, but air does not settle there; D is the connection used to recharge the chiller, not a place where air collects.

<!-- ANCHOR: ch11-purge-units -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q97.** The owner of an 800-lb R-123 comfort-cooling chiller, covered by 40 CFR 82.157, routes the purge discharge into a destruction unit. Its verification test showed that of every 50 lb of refrigerant fed in, 47 lb was destroyed. May the owner leave this purged refrigerant out of the annual leak-rate calculation?

A. It may: any verified destruction lets purged refrigerant be left out
B. It may: purge emissions are normal-operation releases that do not count
C. It may not: 94 percent destruction falls short of the rule's requirement
D. It may not: that exclusion is limited to HFC appliances under 84.106

### Answer key
**Q97: C** — Correct: 47 / 50 = 0.94, and 0.94 x 100 = 94 percent, while the rule excludes purged refrigerant from the leak rate only when it is destroyed at a verifiable efficiency of 98 percent or more [VERIFY: cfr40_82_157 ((k))]. Why not the others: A drops the 98 percent efficiency floor; B mixes up the venting prohibition's permitted releases with the leak-rate calculation, where purged refrigerant counts unless destroyed at the required efficiency; D overlooks that 82.157 itself carries the exclusion.

<!-- ANCHOR: ch11-purge-units -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q98.** The owner of a 1,000-lb R-11 comfort-cooling chiller, covered by 40 CFR 82.157, leaves purged refrigerant sent to a qualifying destruction device out of the leak-rate calculation. What records must back up that exclusion?

A. The technician's service records showing how much refrigerant was added
B. The purchase invoice for the destruction device and its warranty
C. A yearly letter from the device maker stating its rated efficiency
D. Monitoring data such as purge flow rate, refrigerant in the vent stream and purge periods

### Answer key
**Q98: D** — Correct: an owner who excludes destroyed purge refrigerant must keep records, based on a reliable monitoring strategy, that include the flow rate, the quantity or concentration of refrigerant in the vent stream and the periods of purge flow [VERIFY: cfr40_82_157 ((l)(9))]. Why not the others: A records refrigerant added, which does not show how much was purged and destroyed; B proves the device was bought, not what it destroyed; C gives a rating, when the rule asks for monitoring data showing the claimed amount was actually purged and destroyed.

<!-- ANCHOR: ch11-purge-units -->
<!-- TAG: t3 | OUTLINE: III.6 -->

**Q99.** Before a nitrogen leak test, a building engineer suggests capping the outlet of an R-123 chiller's rupture disc so that no refrigerant could escape there if the disc burst. Why is that a dangerous idea?

A. The cap would trap moisture against the disc and corrode it over time
B. The cap would stop the purge unit from discharging the air it separates
C. The disc lets the chiller breathe in air during normal running, and capping it would starve the evaporator
D. The disc vents the shell when pressure passes its rating, and a capped outlet leaves the shell to fail instead

### Answer key
**Q99: D** — Correct: once shell pressure goes beyond the disc's rating, the disc gives way and vents so that the vessel is spared, and blocking its outlet removes that protection just when a pressurizing job could need it, which is why test pressure limits are a Type III topic [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A names a slow wear problem, not the immediate hazard; B confuses the rupture disc with the purge unit's discharge; C invents an air-intake role, when air leaking into a chiller is a fault, not a design feature.

<!-- FACT-CHECK: rupture disc function (bursts above its rating, vents so the shell does not fail); no rating printed (GAP) | tools/refcache/GAPS.md "Rupture-disc pressure on low-pressure chillers"; KEY-FACTS section 8 -->
<!-- ANCHOR: ch11-equipment-room-safety -->
<!-- TAG: t3 | OUTLINE: III.7 -->

**Q100.** A fire in the next room heated the equipment room of an R-11 chiller. Afterward, a technician finds the chiller's rupture disc burst and its charge gone. What does the burst disc tell her?

A. Pressure in the shell rose past the disc's rating, and the disc vented so the shell itself did not fail
B. The disc reached the end of its service life and gave way under normal operating pressure
C. The chiller pulled too deep a vacuum, which drew the disc inward until it tore
D. The purge unit failed, and the disc took over the job of venting the trapped air

### Answer key
**Q100: A** — Correct: a rupture disc is a relief device built to fail first once shell pressure exceeds its rating, and heat from the fire raised the refrigerant's pressure until it did, so the shell was spared at the cost of the charge, the same reason pressurizing jobs stay within the maker's limits [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B ignores the fire, which explains the rise in pressure; C reverses the direction of the pressure change, since heat raises it; D gives the disc the purge unit's job, which it does not share.

<!-- FACT-CHECK: rupture disc function and heat raising a refrigerant's saturation pressure; no rating printed (GAP) | tools/refcache/GAPS.md "Rupture-disc pressure on low-pressure chillers"; ch11-equipment-room-safety teaching -->
<!-- ANCHOR: ch11-equipment-room-safety -->
<!-- TAG: t3 | OUTLINE: III.7 -->
