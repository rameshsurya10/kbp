<!-- drafting-notes
Chapter 10, section t2, 70 items, outline II.3-II.6 (II.3 Q1-Q18, II.4 Q19-Q42, II.5 Q43-Q58, II.6 Q59-Q70). Written 2026-11-12 to the writer brief.
Cached tier-1 sources used: the 82.152 definitions (appliance, opening an appliance, major repair, pressure classes, self-contained and system-dependent equipment, system receiver);
82.154(b)(2) (certified equipment); 82.156(a), (a)(1)(i), (a)(1)(iii), (a)(2), (e), (f), (g) and Table 1; 82.158(d)(7) (low-loss fittings); 82.161(a)(1)(ii) (Type II scope);
Appendix B3 3.10 and 4.6 (trapped refrigerant, clearing method); EPA pages epa608_service_practices (oil holds refrigerant), ods_home_ac_r22, snap_r22a_safety_qa,
snap_residential_ac_heat_pumps (flammability Class 3 unacceptable for retrofit of unitary split AC and heat pumps as of January 3, 2017), snap_ten_questions (EPA issues no retrofit procedures),
snap_refrigerant_safety (asphyxiation among refrigerant risks); EPA Test Topics (topic statements only: liquid first, chilling and heating, cross-contamination, pressure rise,
P-T and adding 14.7, component states, no hydrocarbon retrofits, hermetic compressors under vacuum, ASHRAE 15 oxygen-deprivation sensor, nitrogen with regulator and relief valve, 80 percent fill).
No leak-rate, repair-deadline or chronic-leaker items: those belong to Ch9 (II.1, II.2). No P-T chart values are printed as facts: every chart value in an item is given in the stem.
ASHRAE 15 is named only. No fictional names; roles only. No figures planned for this chapter.
-->

# Chapter 10: Type II: Recovery, Evacuation and Safety

You need Type II certification to work on, or scrap, appliances in the medium-, high- and very high-pressure classes. Small appliances, MVACs and MVAC-like appliances fall outside Type II. [VERIFY: cfr40_82_161 ((a)(1)(ii))] That is most of the work in the trade: split systems, rooftop units, walk-in coolers, supermarket racks and the high-pressure chillers that serve large buildings.

Chapter 9 dealt with finding leaks and the leak-repair rules. This chapter covers the rest of the Type II section: how to get a charge out quickly and cleanly, how deep you must pull a system before you open it, how to tell which refrigerant you are dealing with and what state it is in, and the safety points EPA's Type II topics single out. The Core chapters (6 and 7) introduced several of these ideas. Here they are applied to real Type II jobs, with the numbers you will be asked to use.

Everything below is what the Type II section expects a technician to know. The evacuation rules sit in Subpart F of 40 CFR Part 82. Rules get revised, so confirm the current text and ask your certifying program about changes; on the job, the equipment maker's instructions govern.

## Liquid first: where the fastest pounds come from (II.3) {#ch10-liquid-first}

EPA's Type II topics state that pulling liquid at the start of a job makes recovery faster. [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)] The reason is density. Refrigerant in its liquid form packs many times more pounds into each foot of hose than the same refrigerant as a vapor, so a liquid connection moves the bulk of a charge in a fraction of the time. Whatever liquid you leave behind has to boil off into vapor before the machine can take it, and boiling is slow, especially when the system is cool.

On a typical Type II system the liquid collects on the high side after the condenser: in the receiver, if there is one, and in the liquid line that runs from it toward the metering device. A liquid-line service port downstream of the receiver is the usual connection for liquid recovery. Once the liquid has been taken, you switch to vapor recovery from both sides of the system to finish the job.

Liquid recovery fills the recovery cylinder quickly, so it is also the moment you are most likely to overfill one. EPA's Core safety topics warn against filling a cylinder more than 80 percent full. [VERIFY: epa608_test_topics (Core, Safety)] Keep the cylinder on a scale and work out the limit before you start. If a cylinder would hold 40 lb of the refrigerant when completely full of liquid, stop at 40 x 0.8 = 32 lb. Chapter 7 explains why an overfilled cylinder is dangerous.

<!-- FACT-CHECK: liquid refrigerant is much denser than its vapor, so a liquid connection moves the charge faster; liquid gathers in the receiver and liquid line on the high side | epa608_test_topics Type 2 "Recovery Techniques" states liquid first speeds recovery; the density reason and the liquid-line connection point are general refrigeration practice, SME pass -->

## Other ways to speed up recovery (II.3) {#ch10-speeding-recovery}

Refrigerant moves from the vessel at higher pressure to the vessel at lower pressure, and the bigger that gap, the faster it moves. EPA's Type II topics name two ways to widen it: chill the recovery vessel and heat the appliance or vessel you are emptying. [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]

- **Chilling the recovery cylinder** condenses the vapor arriving inside it and lowers its pressure. Setting the cylinder in a container of ice water is a common way to do this.
- **Warming the appliance side** raises the pressure of the refrigerant still inside it, so it pushes harder toward the machine. Use a gentle, controlled heat source that the manufacturer allows, never an open flame on a cylinder or a sealed vessel.

The same idea explains why a job on a cold morning drags. An outdoor condensing unit at a low temperature also sits at a low pressure, so there is little push behind the refrigerant.

The path between the system and the cylinder matters too. EPA's Core topics list hose length and diameter, the ambient temperature and the size of the recovery machine as factors in recovery speed. [VERIFY: epa608_test_topics (Core, Recovery Techniques)] Short, wide hoses beat long, thin ones, and removing valve cores from access fittings with a core tool takes a common restriction out of the path. A larger machine will also move refrigerant faster than a small one.

<!-- FACT-CHECK: chilling the cylinder lowers its pressure; warming the appliance raises its pressure; ice water around the cylinder; no open flame on cylinders; a cold outdoor unit sits at low pressure; removing valve cores reduces restriction | epa608_test_topics Type 2 and Core "Recovery Techniques" name chilling, heating, hoses, ambient temperature and machine size; the mechanisms and methods are general practice, SME pass -->

## Switching refrigerants without cross-contamination (II.3) {#ch10-cross-contamination}

A busy Type II technician might recover R-22 in the morning and R-410A after lunch with the same machine and hoses. EPA's Type II topics expect you to know how to keep the first refrigerant out of the second job and how to keep emissions down while you switch. [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]

**Know what stays behind.** After any job, some refrigerant is left inside the recovery machine itself. The test standards for recovery equipment call this trapped refrigerant: what remains in the equipment after recovery but before it is cleared. [VERIFY: cfr40_82F_appendix_B3 (3.10)] If you start the next job without dealing with it, it rides along into the next cylinder.

**Clear it the maker's way.** When a machine is rated to handle several refrigerants, its maker has to supply a clearing method along with written instructions. [VERIFY: cfr40_82F_appendix_B3 (4.6)] Follow that procedure every time you change refrigerants, push the leftover refrigerant into the cylinder that holds the refrigerant you just recovered, and swap the filter-drier when the procedure tells you to. Clearing to a cylinder rather than to the air keeps the switch from becoming a release.

**Use tight fittings.** Every hose on a certified recovery machine must end in a low-loss fitting. [VERIFY: cfr40_82_158 ((d)(7))] These fittings close off as the hose comes off a port, so little refrigerant escapes each time you connect or disconnect. Keep them in good repair.

**Keep cylinders and hoses separate.** One refrigerant goes into one cylinder, and the cylinder is labeled with what it holds. A cylinder that holds two refrigerants can no longer be cleaned up to either one's purity standard without costly separation, and a reclaimer may refuse it. Hoses and a manifold set hold enough residue to taint a small charge, so either dedicate a set to each refrigerant or clear the set before you switch. Never blow hoses out with compressed air; that is a release and it puts air and moisture into the hoses.

<!-- FACT-CHECK: push leftover refrigerant into the cylinder of the refrigerant just recovered; low-loss fittings close as the hose is removed; mixed cylinders cannot be reprocessed to either specification without separation and may be refused; hose residue can taint a small charge | Appendix B3 4.6 requires a maker's clearing method; 82.158(d)(7) requires low-loss fittings; cfr40_82F_appendix_A sets per-refrigerant purity limits; the practices themselves are general, SME pass -->

## Waiting for a pressure rise (II.3) {#ch10-pressure-rise}

Reaching the required vacuum once does not prove the system is empty. Isolate the system from the recovery machine, wait a few minutes and watch the gauge. If the reading creeps back up toward zero, refrigerant is still coming out of hiding, either as liquid pooled in a low spot or as refrigerant dissolved in the compressor oil. EPA lists this check among the Type II recovery topics. [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)] Restart recovery, reach the level again and repeat the wait.

When the reading holds steady, you have reached the level the rule requires, and you have shown it. The regulation makes that confirmation your job: before you open the appliance, or the isolated part you pulled down, you must confirm on your gauge that the required level is there. [VERIFY: cfr40_82_156 ((a))]

## Table 1 for Type II appliances (II.4) {#ch10-table-one}

A Type II appliance that is about to be opened for service, or scrapped, first gets its whole charge, liquid and all, pulled out to the Table 1 level of 40 CFR 82.156 with equipment certified under 82.158. [VERIFY: cfr40_82_156 ((a))] Disposal is not a way out: a packaged unit headed for the scrap yard is pulled down to the same level as one going back into service.

Three facts decide the level, and you need all three:

1. **The pressure class**, which comes from the refrigerant. The definitions in 82.152 give examples for each class: R-410A, R-22, R-407C, R-502 and R-407A are high-pressure; R-134a, R-12, R-500, R-124 and R-114 are medium-pressure; R-23, R-13, R-508B, R-503 and R-508A are very high-pressure. [VERIFY: cfr40_82_152 ("High-pressure appliance"; "Medium-pressure appliance"; "Very high-pressure appliance")]
2. **The full charge**: under 200 lb, or 200 lb or more.
3. **When your recovery equipment was manufactured or imported**: before November 15, 1993, or on or after that date.

Here are the Type II rows of Table 1, written in this book's own layout. The figures are inches of mercury of vacuum, counted from standard atmospheric pressure of 29.9 in Hg. [VERIFY: cfr40_82_156 ((a) Table 1)]

| Type II appliance | Machine built before Nov 15, 1993 | Machine built Nov 15, 1993 or later |
|---|---|---|
| Very high-pressure (any charge size) | 0 in Hg | 0 in Hg |
| High-pressure, full charge below 200 lb | 0 in Hg | 0 in Hg |
| High-pressure, full charge of 200 lb and up | 4 in Hg | 10 in Hg |
| Medium-pressure, full charge below 200 lb | 4 in Hg | 10 in Hg |
| Medium-pressure, full charge of 200 lb and up | 4 in Hg | 15 in Hg |

A level of 0 in Hg means bringing the appliance down to atmospheric pressure (0 psig) with no vacuum beyond that. Three patterns make the table easy to rebuild from memory. Every older-machine figure above 0 is 4 in Hg. The newer-machine column never asks for less vacuum than the older-machine column. And within Type II, the medium-pressure systems of 200 lb and up ask for the most.

**Count each circuit on its own.** A system with several independent refrigerant circuits is treated as several appliances, one per circuit. [VERIFY: cfr40_82_152 ("Appliance")] Two separate 150-lb R-22 circuits on one rack are two appliances below 200 lb, not one 300-lb appliance.

## Before you open: verify, isolate, and what "opening" means (II.4) {#ch10-before-opening}

**What counts as opening.** Under 82.152, opening an appliance means any service, repair, maintenance or disposal step that would let refrigerant in it escape to the air, such as cutting or unbrazing a line or removing a component. Hooking up and removing hoses and gauges to read pressures, add refrigerant or recover refrigerant is not opening the appliance. [VERIFY: cfr40_82_152 ("Opening an appliance")]

**Do not mix up two definitions.** The same section's definition of a technician counts attaching or detaching hoses and gauges among the steps that break into the refrigerant circuit. [VERIFY: cfr40_82_152 ("Technician")] That list decides who must be certified to do the work. It does not turn a hose hookup into opening the appliance, so no evacuation level applies before you connect gauges.

**You may isolate part of the system.** Instead of evacuating the whole appliance, you may evacuate just the part you will work on, provided the refrigerant in that part can be held in a system receiver. [VERIFY: cfr40_82_156 ((a))] In the regulation's terms, a system receiver is the closed-off section of the appliance, or a vessel within it, used to store the charge during the repair. [VERIFY: cfr40_82_152 ("System receiver")] Pumping a supermarket rack's charge into its receiver and closing the valves lets you pull only the section with the failed evaporator down to the Table 1 level.

**Verify, then open.** Whether you evacuate the whole appliance or one isolated section, confirm on your gauge that the required level has been reached before you break into the circuit. [VERIFY: cfr40_82_156 ((a))]

## Major and non-major repairs (II.4) {#ch10-major-repair}

Table 1 is the default. The regulation relaxes it for small jobs, so you need to know which jobs count as major.

A repair is **major** if it removes the compressor, the condenser, the evaporator or an auxiliary heat-exchange coil. It is also major if it leaves a gap larger than 4 square inches of flow area open to the air for longer than 15 minutes, even when none of those four components comes out. [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")] Both parts of the second test are "more than": an opening of exactly 4 square inches, or one left open for exactly 15 minutes, does not trip it.

For a repair that is **not major**, where the appliance will not be evacuated to the atmosphere once the work is done, a Type II appliance has to come down to 0 psig or lower before you open it, rather than to its Table 1 level. [VERIFY: cfr40_82_156 ((a)(1)(i))] Replacing a leaking service-valve core on a large R-22 chiller is the classic case: the job is quick, the opening is tiny and the system will be put back into service, so the charge can be held at no more than 0 psig rather than pulled to 10 in Hg.

| Job | Repair type | Level before opening |
|---|---|---|
| Swap the compressor on a 25-lb R-410A split system | Major (compressor removed) | Table 1: 0 in Hg |
| Replace the condenser coil on a 260-lb R-22 chiller, recovery machine from 2018 | Major (condenser removed) | Table 1: 10 in Hg |
| Replace a valve core on that same chiller, put back in service afterward | Not major | 0 psig or lower |

## Oil changes and leaky appliances (II.4) {#ch10-oil-and-leaks}

**Oil changes.** Refrigerant dissolves readily in compressor oil, and a lot of it can be carried that way, which is why EPA requires the pressure to come down before the oil comes out. [VERIFY: epa608_service_practices (Changing Refrigerant Oil)] You have two choices. Bring the appliance, or the isolated part, to 5 psig or lower before the oil comes out. Or move the oil into a system receiver first and bring that receiver to 5 psig or lower. [VERIFY: cfr40_82_156 ((a)(1)(iii))] Draining oil at a higher pressure sends dissolved refrigerant out with it.

**Leaky appliances.** Sometimes a leak makes the Table 1 level impossible to reach, because the machine just pulls air in through the leak, or pulling that deep would badly contaminate the refrigerant you are saving. In that case you:

1. Wall off the leaking parts from the tight ones wherever the valves allow.
2. Bring the non-leaking parts down to their Table 1 level.
3. Bring the leaking parts as low as you can without badly contaminating the recovered refrigerant, and in no case higher than 0 psig.

[VERIFY: cfr40_82_156 ((a)(2))] The leak relaxes the target only for the part that leaks. A tight section of the same system still goes to Table 1. Repairing the leak and the deadlines for doing so are covered in Chapter 9.

## System-dependent equipment and the 15-lb limit (II.4) {#ch10-system-dependent}

Self-contained recovery equipment has its own compressor and can pull refrigerant out of an appliance without help from the appliance's parts. System-dependent equipment needs the appliance's own components, usually its compressor, to move the refrigerant out. [VERIFY: cfr40_82_152 ("Self-contained recovery equipment"; "System-dependent recovery equipment")]

The rule caps its use: it is off limits on any appliance whose full charge exceeds 15 lb. The one exception is a pump-out unit that is built onto that appliance and stays with it permanently. [VERIFY: cfr40_82_156 ((e))] On a 24-lb R-410A split system, then, you bring a certified self-contained machine.

Owners get one narrow break. An owner whose staff work on nothing but the owner's own appliances, all fitted with pump-out units, is excused from using certified self-contained recovery equipment on them. [VERIFY: cfr40_82_156 ((f))] Whatever equipment you use, run it the way its manufacturer's directions say, unless those directions conflict with Subpart F. [VERIFY: cfr40_82_156 ((g))]

### Practice set: recovery technique (Q1-Q18)

**Q1.** You are about to recover the charge from an R-410A rooftop unit. Why does pulling liquid at the start shorten the job?

A. Liquid carries less oil out of the unit, so the recovery machine runs cooler
B. A pound of liquid moves through the hose much faster than a pound of vapor
C. Vapor recovery is not permitted until every bit of liquid has been taken
D. Taking the liquid first lets you skip the required evacuation level

### Answer key
**Q1: B** — Correct: liquid packs far more refrigerant into each foot of hose than vapor, and EPA's Type II topics state that recovering liquid at the beginning speeds the process [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A gives a reason about oil and machine temperature that has nothing to do with how fast the charge moves; C invents an ordering rule, since vapor may be recovered at any point in the job; D confuses a speed technique with the evacuation requirement, which still applies in full.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-liquid-first -->

**Q2.** A walk-in cooler's condensing unit has a receiver. You want the fastest start to recovery. Where do you connect the recovery machine first?

A. The suction service valve, drawing vapor from the low side
B. The compressor discharge port, with the unit left running
C. The evaporator's drain pan fitting inside the box
D. The liquid-line service port downstream of the receiver

### Answer key
**Q2: D** — Correct: liquid collects in the receiver and liquid line on the high side, and pulling liquid at the start speeds recovery [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A draws vapor, the slow phase, from the side with the least liquid; B points to hot discharge vapor, not the liquid you want first; C is a condensate drain, not part of the refrigerant circuit at all.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-liquid-first -->

**Q3.** Why does chilling the recovery cylinder make recovery go faster?

A. It lowers the cylinder's pressure, widening the pressure difference
B. It thickens the oil in the hoses so that less oil reaches the recovery machine
C. It lets the cylinder lawfully hold more refrigerant than its normal fill limit
D. It condenses the noncondensable gases so they stay trapped in the liquid

### Answer key
**Q3: A** — Correct: a colder cylinder condenses the incoming vapor and drops its pressure, widening the gap that drives refrigerant toward it, and EPA lists chilling the recovery vessel as a speed-up method [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: B describes an effect on oil that does nothing for the rate of refrigerant transfer; C is wrong because cooling never raises the safe fill limit of a cylinder; D is wrong because noncondensables by definition do not condense at these temperatures.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-speeding-recovery -->

**Q4.** Which method do EPA's Type II topics name as a way to speed recovery?

A. Spraying the appliance with cold water before connecting
B. Heating the appliance or vessel that is being emptied
C. Adding hose length so the vapor has more room to expand
D. Running the recovery machine on its lowest speed setting

### Answer key
**Q4: B** — Correct: heat applied to the system being emptied lifts its pressure, and EPA's Type II topics list it with chilling the recovery vessel [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A cools the source, which lowers its pressure and slows the job; C adds resistance, since longer hoses slow the flow; D reduces the machine's pumping rate instead of increasing it.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-speeding-recovery -->

**Q5.** On a cold winter morning, recovery from an outdoor R-22 condensing unit is crawling. What is the most likely reason?

A. Cold weather shrinks the amount of refrigerant held in the unit
B. The cold unit has low pressure, so little force drives refrigerant out
C. Recovery machines are not allowed to run below freezing
D. The cylinder's relief valve opens in cold weather and bleeds off part of the flow

### Answer key
**Q5: B** — Correct: refrigerant pressure follows temperature, so a cold unit has little pressure behind the charge, and EPA names ambient temperature as a recovery-speed factor [VERIFY: epa608_test_topics (Core, Recovery Techniques)]. Why not the others: A confuses pressure with quantity, since the charge in pounds does not change with the weather; C invents an operating ban that no rule contains; D reverses relief-valve behavior, which opens on high pressure, not on cold.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-speeding-recovery -->

**Q6.** Which hose setup will move refrigerant to the recovery machine fastest?

A. Short hoses with a large inside diameter and the valve cores removed
B. Long hoses with a small inside diameter to keep the pressure up
C. Two long hoses coupled together so the machine can sit farther away
D. Standard hoses connected through access fittings with cores in place

### Answer key
**Q6: A** — Correct: hose length and diameter are recovery-speed factors, so a short, wide, unrestricted path moves refrigerant fastest [VERIFY: epa608_test_topics (Core, Recovery Techniques)]. Why not the others: B gets both factors backward, since length and a narrow bore add resistance; C doubles the hose length and adds a coupling restriction; D leaves the valve cores in the path, a common restriction.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-speeding-recovery -->

**Q7.** You finish recovering R-22 and your next job, with the same recovery machine, is an R-410A system. What should you do first?

A. Run the machine for a minute with its ports open to the air
B. Connect to the R-410A unit and let the new charge flush the old refrigerant out
C. Follow the maker's clearing procedure and change the filter if instructed
D. Recover the R-410A into the R-22 cylinder while it still has room

### Answer key
**Q7: C** — Correct: a multi-refrigerant machine comes with its maker's clearing method and instructions, which you follow whenever you change refrigerants [VERIFY: cfr40_82F_appendix_B3 (4.6)]. Why not the others: A releases the leftover R-22 to the air; B sends the old refrigerant into the new cylinder and contaminates it; D mixes two refrigerants in one cylinder, which spoils both.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

**Q8.** The recovery-equipment test standards use the term "trapped refrigerant." What does it mean?

A. Refrigerant still dissolved in the appliance's compressor oil after recovery ends
B. Refrigerant left inside the recovery equipment after a job, before it is cleared
C. Liquid caught in the appliance's accumulator ahead of the compressor
D. Vapor sitting above the liquid in a recovery cylinder

### Answer key
**Q8: B** — Correct: trapped refrigerant is the amount remaining in the recovery equipment after recovery but before the clearing step [VERIFY: cfr40_82F_appendix_B3 (3.10)]. Why not the others: A describes refrigerant in the appliance's oil, which the pressure-rise check deals with; C is liquid inside the appliance, not inside the machine; D is the normal vapor space in a cylinder.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

**Q9.** Which feature that every certified recovery machine must have keeps refrigerant loss low each time a hose is coupled or uncoupled?

A. Low-loss fittings on each of its hoses
B. A purge device for noncondensable gases
C. A high-pressure cut-out on the compressor
D. A float switch that reads cylinder liquid level

### Answer key
**Q9: A** — Correct: 82.158 requires a low-loss fitting on every hose of certified equipment, so little escapes at each connection [VERIFY: cfr40_82_158 ((d)(7))]. Why not the others: B removes noncondensables and has its own loss limit, not a connection seal; C protects against high discharge pressure; D guards against overfilling, not hose-connection losses.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

**Q10.** A recovery machine is rated for several refrigerants. Who must supply the method for clearing it between refrigerants?

A. The technician, who works out a method on each job
B. The equipment maker, with instructions supplied for the machine
C. EPA, which publishes one clearing bulletin for every machine
D. The reclaimer that will later receive the recovered refrigerant

### Answer key
**Q10: B** — Correct: the recovery-equipment standard puts the duty to supply a clearing method and instructions on the maker of any multi-refrigerant machine [VERIFY: cfr40_82F_appendix_B3 (4.6)]. Why not the others: A leaves the procedure to guesswork, which the standard does not do; C credits EPA with machine-specific instructions it does not issue; D names a downstream business that has no part in operating your machine.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

**Q11.** Why should each recovery cylinder hold one refrigerant only?

A. Two refrigerants in one cylinder raise its permitted fill level
B. Federal shipping rules forbid any one cylinder to hold two different gases at once
C. A mixture cannot meet either refrigerant's purity standard without separation
D. Mixed refrigerants react inside the cylinder over time and form a new CFC

### Answer key
**Q11: C** — Correct: reclaim standards set purity limits refrigerant by refrigerant, so a mixed cylinder needs separation before it can meet either one and may be refused [VERIFY: cfr40_82F_appendix_A (4.1.4)]. Why not the others: A invents a fill rule, since mixing changes nothing about safe fill; B overstates the shipping rules, which deal with labeling and packaging rather than banning blends; D is false, because mixing two refrigerants creates no new chlorine-based compound.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

**Q12.** You reach the required vacuum on an R-22 system, isolate it from the machine and wait. Over a few minutes the gauge climbs from 10 in Hg toward 4 in Hg. What does this tell you?

A. Recovery is complete and the system may now be opened
B. The vacuum gauge has drifted out of calibration and needs to be zeroed
C. Refrigerant is still boiling out of liquid or oil, so recovery must resume
D. Air is leaking into the recovery cylinder through its pressure relief valve

### Answer key
**Q12: C** — Correct: a pressure rise after isolation means liquid refrigerant or refrigerant in the oil is still giving off vapor, so you recover again [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A ignores that the system no longer holds the required level; B blames the instrument for what is a normal sign of remaining refrigerant; D looks at the cylinder, which was isolated from the system being watched.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-pressure-rise -->

**Q13.** You have drawn the liquid out of a split system through its liquid-line port. What is the best way to finish recovering the charge?

A. Stop there, because the liquid held all of the charge that counts
B. Vent the vapor that is left, since vapor holds very little refrigerant
C. Keep pulling through the liquid-line port alone until it reads 0 psig
D. Switch to vapor recovery and draw from both the high and low sides

### Answer key
**Q13: D** — Correct: liquid comes out first because it moves the most pounds fastest, and the vapor that remains is then recovered from both sides of the system to reach the required level [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A ignores the vapor still in the system, which the evacuation level counts; B is a release of refrigerant to the air; C draws from one side only, so vapor trapped beyond the metering device and compressor drains slowly.

<!-- FACT-CHECK: after liquid recovery, vapor is recovered from both high and low sides | epa608_test_topics Type 2 "Recovery Techniques" states liquid first; finishing on vapor from both sides is general practice, SME pass -->
<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-liquid-first -->

**Q14.** Under 82.156, what must you do immediately before you cut into an appliance you have just evacuated?

A. Run the recovery machine for another 30 minutes, since that is the set rule
B. Pressurize the system with oxygen to check for a leak
C. Verify on a gauge that the required evacuation level has been reached
D. Add refrigerant to bring the system back up to 0 psig

### Answer key
**Q14: C** — Correct: the technician must verify that the applicable evacuation level has been reached before opening the appliance or the isolated part [VERIFY: cfr40_82_156 ((a))]. Why not the others: A adds a fixed run time no rule requires; B uses oxygen, which must never be used to pressurize a system; D undoes the evacuation you just completed.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-pressure-rise -->

**Q15.** Your recovery machine has just finished an R-404A job, and the next one is R-134a. Which step reduces both contamination and emissions?

A. Purging the machine's leftover refrigerant to the air before the next job
B. Leaving the old filter-drier in place to save time on the next hookup
C. Pushing the old refrigerant out through the machine with the new charge
D. Clearing the leftover into the cylinder of the refrigerant just recovered

### Answer key
**Q15: D** — Correct: moving the trapped refrigerant into its own cylinder with the maker's method keeps it out of the next job and out of the air [VERIFY: cfr40_82F_appendix_B3 (4.6)]. Why not the others: A is a release of refrigerant to the atmosphere; B keeps contaminated parts in the path, against the clearing instructions; C mixes the two refrigerants in the new job's cylinder.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

**Q16.** Which of these will speed up recovery from a split system?

A. Wrapping the recovery cylinder in a heat blanket
B. Cooling down the appliance that is being emptied of its charge
C. Setting the recovery cylinder in a container of ice water
D. Switching to a smaller recovery machine

### Answer key
**Q16: C** — Correct: chilling the recovery vessel lowers its pressure and draws refrigerant in faster, a method EPA's Type II topics name [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A heats the vessel that should be chilled, which raises its pressure and slows the flow into it; B cools the source, which lowers its pressure and slows the flow; D reduces capacity, since machine size is itself a speed factor.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-speeding-recovery -->

**Q17.** You are pulling liquid R-410A into a recovery cylinder that sits on a scale. The cylinder would hold 45 lb of this refrigerant if it were completely full of liquid. What is the most it should hold?

A. 36 lb
B. 40.5 lb
C. 44.2 lb
D. 45 lb

### Answer key
**Q17: A** — Correct: EPA's Core safety topics warn against filling a cylinder more than 80 percent full, a test-topic guideline rather than a figure stated in the regulation, and 45 x 0.8 = 36 lb [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B takes 90 percent, the small-appliance recovery figure, which is not a fill limit; C subtracts 0.8 lb from the full amount instead of taking 80 percent of it; D fills the cylinder completely with liquid, leaving no room for expansion.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-liquid-first -->

**Q18.** You use one manifold and hose set on both R-22 and R-410A jobs. Which practice best reduces cross-contamination?

A. Blowing the hoses out with compressed air between jobs
B. Leaving refrigerant in the hoses so that air cannot enter
C. Using a dedicated hose set for each refrigerant, or clearing it first
D. Swapping the hose colors so the whole set matches the new refrigerant's code

### Answer key
**Q18: C** — Correct: hose and manifold residue can taint the next charge, so a dedicated or cleared set limits cross-contamination, a Type II recovery topic [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A releases refrigerant and loads the hoses with air and moisture; B is exactly how the old refrigerant reaches the next system; D changes the label on the hoses, not what is inside them.

<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-cross-contamination -->

### Practice set: evacuation levels and the major-repair test (Q19-Q30)

**Q19.** An R-134a chiller holds 300 lb. You will replace its compressor using a recovery machine built in 2012. To what level must you evacuate it before opening?

A. Atmospheric pressure (no vacuum)
B. 4 in Hg
C. 10 in Hg
D. 15 in Hg

### Answer key
**Q19: D** — Correct: R-134a makes it a medium-pressure appliance, it holds 200 lb or more, and the machine postdates November 15, 1993, so Table 1 calls for 15 in Hg [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A is the level for high-pressure systems under 200 lb and for very high-pressure systems; B is the figure for equipment built before November 15, 1993; C is the level for a medium-pressure appliance under 200 lb.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q20.** Which refrigerant puts an appliance in the Type II class whose Table 1 level is 0 in Hg no matter how large the charge or how old the recovery machine?

A. R-12
B. R-22
C. R-11
D. R-23

### Answer key
**Q20: D** — Correct: R-23 is a very high-pressure example in 82.152, and very high-pressure appliances need 0 in Hg in both Table 1 columns at any charge size [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A is medium-pressure, which needs 4, 10 or 15 in Hg; B is high-pressure, which needs a vacuum once the charge reaches 200 lb; C is a low-pressure Type III refrigerant, whose level is 25 mm Hg absolute.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q21.** An R-22 chiller holds 220 lb. The only recovery machine on the truck was manufactured in 1991. What level must you reach before opening the chiller for a major repair?

A. Atmospheric pressure (no vacuum)
B. 4 in Hg
C. 10 in Hg
D. 15 in Hg

### Answer key
**Q21: B** — Correct: R-22 is high-pressure, the charge is 200 lb or more, and a machine made before November 15, 1993 must reach 4 in Hg [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A is the level for a high-pressure appliance under 200 lb; C is the figure for a machine made on or after November 15, 1993; D belongs to a medium-pressure appliance of 200 lb or more with newer equipment.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q22.** An air-cooled R-407C chiller has a full charge of 260 lb. You will replace its evaporator using a recovery machine made in 2020. What evacuation level applies?

A. Atmospheric pressure (no vacuum)
B. 4 in Hg
C. 10 in Hg
D. 15 in Hg

### Answer key
**Q22: C** — Correct: R-407C is a high-pressure example, the charge is 200 lb or more, and a machine made on or after November 15, 1993 must reach 10 in Hg [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A ignores the 200-lb split for high-pressure appliances; B is the level for equipment made before November 15, 1993; D is the medium-pressure figure, not the high-pressure one.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q23.** A rooftop unit holds 40 lb of R-410A. You will change its condenser coil with a recovery machine bought last year. What level does Table 1 require?

A. Atmospheric pressure (no vacuum)
B. 4 in Hg
C. 10 in Hg
D. 15 in Hg

### Answer key
**Q23: A** — Correct: a high-pressure appliance with a full charge under 200 lb needs 0 in Hg, which is atmospheric pressure, with either age of recovery equipment [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: B is the older-equipment figure for larger or medium-pressure systems; C applies to high-pressure appliances of 200 lb or more, or medium-pressure ones under 200 lb; D is the medium-pressure, 200-lb-and-up level.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q24.** A 30-lb R-134a walk-in cooler needs a new evaporator. You have two recovery machines: one made in 1990 and one made in 2018. Which statement is correct?

A. The 2018 machine must reach 10 in Hg, while the 1990 machine must reach 4 in Hg
B. Both machines must reach 0 in Hg because the charge is under 200 lb
C. Both machines must reach 15 in Hg because R-134a is medium-pressure
D. Neither machine has a required level, because a walk-in counts as a small appliance

### Answer key
**Q24: A** — Correct: a medium-pressure appliance under 200 lb needs 4 in Hg with pre-November 15, 1993 equipment and 10 in Hg with newer equipment [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: B applies the high-pressure under-200-lb row to a medium-pressure refrigerant; C uses the level for medium-pressure systems of 200 lb or more; D is wrong because a 30-lb field-built walk-in is far above the 5-lb small-appliance limit.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q25.** A 12-lb R-22 packaged unit is being removed and sent for scrap. What does the regulation require before it goes?

A. Nothing, because R-22 production has already been phased out
B. Recovering 80 percent of the charge, as for small appliances
C. Recovering the liquid, after which the vapor may be released
D. Evacuating it to the Table 1 level with certified equipment

### Answer key
**Q25: D** — Correct: technicians must evacuate an appliance to the Table 1 levels with certified equipment before disposing of it, just as before opening it [VERIFY: cfr40_82_156 ((a))]. Why not the others: A confuses the end of new production with permission to release what is already in service; B applies the small-appliance rule to a unit holding more than 5 lb; C allows a release of vapor that the venting prohibition forbids.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

**Q26.** You have evacuated an isolated section of an R-22 system to its Table 1 level. What must you do before cutting into that section?

A. Wait 24 hours so that the oil can settle in the compressor
B. Confirm that the required level has actually been reached
C. Notify EPA that the system is about to be opened
D. Fill the section with oxygen to check for leaks

### Answer key
**Q26: B** — Correct: the rule makes the technician confirm that the evacuation level is actually there before the appliance or isolated part is opened [VERIFY: cfr40_82_156 ((a))]. Why not the others: A sets a waiting period that appears nowhere in the rule; C invents a notice requirement that does not exist for routine service; D uses oxygen, which is never a pressurizing gas.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-before-opening -->

**Q27.** A supermarket rack holds 600 lb of R-22, and one evaporator needs replacing. Instead of evacuating the whole system, what does 82.156(a) allow?

A. Venting the evaporator's share of the charge, since it is a small fraction
B. Opening the evaporator under pressure because the rest of the rack stays sealed
C. Using a system-dependent device on the evaporator alone
D. Holding the charge in a system receiver and evacuating the isolated section

### Answer key
**Q27: D** — Correct: technicians may evacuate the part to be serviced instead of the whole appliance if that part's refrigerant can be isolated in a system receiver [VERIFY: cfr40_82_156 ((a))]. Why not the others: A is a knowing release, whatever the fraction; B skips the evacuation the isolated part still needs; C ignores the 15-lb cap on system-dependent equipment for an appliance this size.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-before-opening -->

**Q28.** Which of these jobs is a major repair under 82.152?

A. Replacing a sight glass, with the line open for 5 minutes
B. Replacing the condenser coil
C. Adding refrigerant through gauge hoses
D. Changing a valve core in two minutes

### Answer key
**Q28: B** — Correct: removing the condenser is one of the four component removals that make a repair major [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]. Why not the others: A removes none of the four named components and leaves the line open for less than 15 minutes; C is not even opening the appliance, since connecting hoses to add refrigerant is excluded; D is a tiny opening for far less than 15 minutes, which is not major.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-major-repair -->

**Q29.** No major component is coming out. Which opening, left uncovered, makes the repair major anyway?

A. 3 square inches of flow area for 40 minutes
B. 4 square inches of flow area for 25 minutes
C. 5 square inches of flow area for 20 minutes
D. 8 square inches of flow area for 10 minutes

### Answer key
**Q29: C** — Correct: an opening makes the job major when its flow area is over 4 square inches and it stays open past 15 minutes, and this is the one choice that passes both tests [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]. Why not the others: A is too small, whatever the time; B is not more than 4 square inches, since the area must exceed that figure; D is large enough but open for less than 15 minutes.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-major-repair -->

**Q30.** Which of these repairs counts as major?

A. Swapping an expansion valve, with the lines open for 12 minutes
B. Connecting gauges to read operating pressures
C. Replacing a liquid-line solenoid valve, open for 8 minutes
D. Removing an auxiliary heat-exchange coil

### Answer key
**Q30: D** — Correct: the definition names removal of an auxiliary heat-exchange coil as major, along with the compressor, condenser and evaporator [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]. Why not the others: A removes a part that is not one of the four named components, and the opening lasts less than 15 minutes; B is excluded from opening an appliance altogether; C likewise removes an unnamed part and closes the line again well inside 15 minutes.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-major-repair -->

### Practice set: exceptions, oil, leaks and system-dependent equipment (Q31-Q42)

**Q31.** A 350-lb R-22 chiller needs a repair that is not major, and it will be returned to service without being evacuated to the atmosphere afterward. What is the highest pressure at which you may open it?

A. 0 psig
B. 5 psig
C. 10 psig
D. 15 psig

### Answer key
**Q31: A** — Correct: for a repair that is not major and not followed by evacuation to the atmosphere, a high-pressure appliance must be at 0 psig or lower before it is opened [VERIFY: cfr40_82_156 ((a)(1)(i))]. Why not the others: B is the oil-change limit; C borrows the number from the 10 in Hg Table 1 level and turns a vacuum into a positive pressure; D borrows the 15 in Hg medium-pressure figure the same way.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-major-repair -->

**Q32.** You need to drain the oil from the compressor on a 300-lb R-22 chiller. What does 82.156 require?

A. Evacuating the whole chiller to 10 in Hg before you touch any of the oil
B. Nothing, because compressor oil holds no refrigerant
C. Raising the pressure to 25 psig so the oil drains faster
D. Reaching 5 psig or less, or draining the oil to a receiver held there

### Answer key
**Q32: D** — Correct: an oil change needs the appliance at 5 psig or below before it is opened, or the oil moved to a system receiver that is then held at 5 psig or below [VERIFY: cfr40_82_156 ((a)(1)(iii))]. Why not the others: A applies the Table 1 level that the oil-change provision replaces; B ignores that oil can hold large amounts of dissolved refrigerant; C would push dissolved refrigerant out with the oil.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-oil-and-leaks -->

**Q33.** Why does the rule lower the pressure before compressor oil is removed?

A. Oil can carry a large amount of dissolved refrigerant
B. Oil under pressure damages the drain valve seals
C. Low pressure keeps moisture from entering the compressor
D. Oil drains only when the system is in a deep vacuum

### Answer key
**Q33: A** — Correct: EPA notes that oil in a system can hold a lot of refrigerant in solution, so lowering the pressure first lets most of it be recovered [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]. Why not the others: B gives a mechanical reason the rule does not rely on; C has the moisture risk backward, since the system is opened either way; D is false, because the limit is a positive pressure of 5 psig, not a vacuum.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-oil-and-leaks -->

**Q34.** A 280-lb R-410A system has a leak that keeps your recovery machine from reaching 10 in Hg. What does the regulation require?

A. Stop recovery once the gauge reads 5 psig and open the system
B. Keep the machine running until it reaches 10 in Hg, however long that takes to happen
C. Release whatever vapor remains, since the leak would lose that refrigerant anyway
D. Isolate leaking parts, take tight parts to Table 1, leaking parts as low as practical

### Answer key
**Q34: D** — Correct: when leaks make Table 1 unattainable, you isolate leaking from non-leaking components where possible, evacuate the non-leaking ones to Table 1, and take the leaking ones as low as you can without badly contaminating the refrigerant [VERIFY: cfr40_82_156 ((a)(2))]. Why not the others: A stops above the 0 psig ceiling that applies even to leaking parts; B pulls air through the leak and contaminates the refrigerant, which the rule avoids; C is a knowing release.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-oil-and-leaks -->

**Q35.** When a leaking component cannot reach its Table 1 level, what is the highest pressure it may be at when you open it?

A. Any pressure the leak allows, with no ceiling
B. No higher than 5 psig
C. No higher than 0 psig
D. No higher than 10 in Hg of vacuum in every case

### Answer key
**Q35: C** — Correct: leaking components go to the lowest level reachable without substantially contaminating the refrigerant, and that level may not exceed 0 psig [VERIFY: cfr40_82_156 ((a)(2)(iii))]. Why not the others: A ignores the ceiling the rule sets; B is the oil-change figure; D demands a Table 1 level that the leak makes unreachable.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-oil-and-leaks -->

**Q36.** A 220-lb R-22 system has a leaking condenser. You isolate the condenser and turn to the tight, non-leaking section, using a machine made in 2016. What level must that section reach?

A. Atmospheric pressure (no vacuum)
B. 4 in Hg
C. 10 in Hg
D. 15 in Hg

### Answer key
**Q36: C** — Correct: non-leaking components still go to their Table 1 level, and a high-pressure appliance of 200 lb or more with post-1993 equipment needs 10 in Hg [VERIFY: cfr40_82_156 ((a)(2)(ii))]. Why not the others: A treats the tight section as if the leak relaxed it too; B is the level for equipment made before November 15, 1993; D is the medium-pressure figure for 200 lb or more.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-oil-and-leaks -->

**Q37.** You must recover the charge from a 24-lb R-410A split system whose compressor runs. Which equipment may you use?

A. A system-dependent device driven by the unit's own compressor
B. A certified self-contained recovery machine
C. A vacuum pump that exhausts into a plastic bag
D. A passive device feeding a non-pressurized container

### Answer key
**Q37: B** — Correct: system-dependent equipment is barred once the full charge passes 15 lb, so a 24-lb system calls for self-contained equipment [VERIFY: cfr40_82_156 ((e))]. Why not the others: A uses system-dependent equipment above the 15-lb limit; C is not recovery equipment and the bag is no lawful container; D is another form of system-dependent recovery, also barred above 15 lb.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-system-dependent -->

**Q38.** When may system-dependent recovery equipment be used on an appliance holding more than 15 lb?

A. When the appliance's compressor still runs
B. When the technician holds Universal certification
C. When it is a pump-out unit permanently attached to that appliance
D. When the recovery equipment was manufactured before November 15, 1993

### Answer key
**Q38: C** — Correct: the 15-lb cap makes an exception for a pump-out unit fixed permanently to the appliance it serves [VERIFY: cfr40_82_156 ((e))]. Why not the others: A describes a working compressor, which does not lift the limit; B confuses the technician's credential with an equipment rule; D brings in the equipment date that matters for Table 1, not for this limit.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-system-dependent -->

**Q39.** A hospital's own maintenance staff service only the hospital's chillers, and each chiller has a pump-out unit. What does 82.156(f) allow them?

A. To skip evacuation entirely before opening any of the hospital's chillers
B. To vent refrigerant during non-major repairs
C. To work without any technician certification
D. To work on those chillers without certified self-contained equipment

### Answer key
**Q39: D** — Correct: an owner who works on nothing but its own appliances, and those appliances have pump-out units, is excused from using certified self-contained recovery equipment [VERIFY: cfr40_82_156 ((f))]. Why not the others: A stretches an equipment exemption into a waiver of evacuation; B ignores the venting prohibition, which still applies; C confuses an equipment rule with the certification requirement.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-system-dependent -->

**Q40.** The 15-lb limit on system-dependent recovery equipment is measured against which quantity?

A. The refrigerant left in the appliance after the liquid is taken out
B. The appliance's full charge, set by one of the methods in 82.152
C. The capacity of the recovery cylinder the device feeds into
D. The amount of refrigerant recovered so far on the job

### Answer key
**Q40: B** — Correct: the limit is stated in terms of the appliance's full charge [VERIFY: cfr40_82_156 ((e))], and 82.152 defines full charge by the maker's figure, a calculation, actual measurement or the midpoint of an established range [VERIFY: cfr40_82_152 ("Full charge")]. Why not the others: A measures a leftover amount, which would let any large system qualify once its liquid was removed; C looks at the container, not the appliance; D changes during the job and is not what the rule names.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-system-dependent -->

**Q41.** Which of these activities counts as "opening an appliance" under 82.152?

A. Connecting gauges to read pressures on a rooftop unit
B. Unbrazing a liquid line to replace a filter-drier
C. Disconnecting recovery hoses after a recovery job
D. Adding refrigerant through the suction service port

### Answer key
**Q41: B** — Correct: opening an appliance is any service step that would release refrigerant to the air, and cutting into a line does that, while hose and gauge connections are excluded [VERIFY: cfr40_82_152 ("Opening an appliance")], even though the separate "Technician" definition lists hose hookups to decide who needs certification [VERIFY: cfr40_82_152 ("Technician")]. Why not the others: A is a gauge connection, which the definition excludes; C is disconnecting hoses used for recovery, also excluded; D is adding refrigerant through hoses, likewise excluded.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-before-opening -->

**Q42.** A rack has two independent R-22 circuits, each with a full charge of 150 lb. You will replace the compressor on one circuit with a machine made in 2017. What level applies to that circuit?

A. 15 in Hg, because the two circuits are added together as one medium-pressure system
B. 10 in Hg, because the rack holds 300 lb in total
C. 4 in Hg, because two circuits use the older-equipment column
D. 0 in Hg, because each circuit is its own appliance under 200 lb

### Answer key
**Q42: D** — Correct: each independent circuit counts as a separate appliance, so this is a high-pressure appliance under 200 lb, which needs 0 in Hg [VERIFY: cfr40_82_152 ("Appliance")]. Why not the others: A adds the circuits together and also misclassifies R-22, which is high-pressure; B adds the two charges, which the definition does not allow; C invents a rule linking circuit count to the equipment-date column.

<!-- TAG: t2 | OUTLINE: II.4 | TEACH: ch10-table-one -->

## Identifying the refrigerant (II.5) {#ch10-identify-refrigerant}

Every rule in this chapter starts with knowing which refrigerant is in the system, because the refrigerant sets the pressure class and the pressure class sets the evacuation level. EPA lists identifying the refrigerant in an appliance as a Type II topic. [VERIFY: epa608_test_topics (Type 2, Refrigeration)]

Start with the nameplate. The equipment data plate names the refrigerant the system was built for and its factory charge. Then check the service history and any retrofit tag, since a system may have been converted to another refrigerant since it left the factory.

Confirm with pressure and temperature. Let the system sit off long enough to settle to a known, even temperature, read its standing pressure, and compare that reading with the P-T chart for the refrigerant you expect. A match supports the label. A reading clearly higher than the chart value points to air or another noncondensable in the system, or to a different refrigerant than the label says. Keep in mind that zeotropic blends have a temperature glide, so their charts list separate bubble and dew values.

Once you know the refrigerant, you know its class. For Type II work the definitions in 82.152 give the usual examples: R-22, R-410A, R-407C, R-407A and R-502 are high-pressure; R-134a, R-12, R-500, R-124 and R-114 are medium-pressure; R-23, R-13, R-503 and R-508A and R-508B are very high-pressure. [VERIFY: cfr40_82_152 ("High-pressure appliance"; "Medium-pressure appliance"; "Very high-pressure appliance")] R-123, R-11, R-113 and R-245fa are low-pressure refrigerants and belong to Type III. [VERIFY: cfr40_82_152 ("Low-pressure appliance")]

<!-- FACT-CHECK: the nameplate names the refrigerant and factory charge; a retrofit tag or service record shows a conversion; standing pressure at a settled temperature is compared with the chart; higher than chart points to noncondensables or a different refrigerant; zeotropic blends list bubble and dew values | epa608_test_topics Type 2 "Refrigeration" names identifying refrigerant and P-T relationships as topics; the field methods are general practice, SME pass -->

## P-T charts and the 14.7 conversion (II.5) {#ch10-pt-conversion}

Your gauges read psig, pressure above the surrounding air. Many pressure-temperature charts are printed in psia, pressure above a perfect vacuum. EPA's Type II topics remind you to add 14.7 to a psig reading to get psia before you compare it with such a chart. [VERIFY: epa608_test_topics (Type 2, Refrigeration)]

- Gauge to absolute: add 14.7. A gauge reading of 96 psig is 96 + 14.7 = 110.7 psia.
- Absolute to gauge: subtract 14.7. A chart value of 180 psia is 180 - 14.7 = 165.3 psig on your gauge.

The classic mistake is comparing a psig reading straight against a psia chart. The two numbers can look like a perfect match while the system is actually 14.7 psi above the chart value, which is exactly the sign of noncondensables. Check which unit the chart uses before you draw any conclusion.

## What state the refrigerant is in, component by component (II.5) {#ch10-component-states}

EPA's Type II topics ask you to know the main parts of a high-pressure system and whether the refrigerant inside each is a vapor or a liquid. [VERIFY: epa608_test_topics (Type 2, Refrigeration)] Trace one trip around the loop:

| Component | Side | Refrigerant state |
|---|---|---|
| Compressor discharge line | High | Hot vapor at high pressure |
| Condenser | High | Vapor entering, giving up heat and leaving as liquid |
| Receiver | High | Mostly liquid, stored after the condenser |
| Liquid line to the metering device | High | Liquid |
| Evaporator | Low | Liquid boiling to vapor as it picks up heat |
| Accumulator and suction line | Low | Vapor, with any unboiled liquid held back in the accumulator |

Two parts are easy to mix up. The **receiver** sits on the high side and stores liquid that has left the condenser; it is the best source of liquid for fast recovery. The **accumulator** sits on the low side just ahead of the compressor; its job is to catch liquid that leaves the evaporator unboiled, because liquid does not compress and a slug of it can wreck the compressor.

<!-- FACT-CHECK: discharge line hot high-pressure vapor; condenser vapor in, liquid out; receiver stores high-side liquid; evaporator boils liquid to vapor; accumulator on the low side holds back liquid ahead of the compressor because liquid does not compress | epa608_test_topics Type 2 "Refrigeration" names receiver, evaporator and accumulator and the state of refrigerant in them as a topic; the states are general refrigeration physics, SME pass -->

## No hydrocarbon retrofits (II.5) {#ch10-no-hydrocarbons}

EPA's Type II topics make the point plainly: hydrocarbons are not approved as retrofit refrigerants. [VERIFY: epa608_test_topics (Type 2, Refrigeration)] The concern is fire. Propane and similar products sold as "R-22a" are highly flammable, and household air conditioners built for R-22 were never designed to hold a flammable refrigerant, so charging one puts the homeowner and the next technician at risk of fire or explosion. [VERIFY: ods_home_ac_r22 (Propane and Home Air-Conditioning)] EPA describes R-22a as a blend of hydrocarbons such as propane and butane that can burn or explode if enough of it builds up near an ignition source. [VERIFY: snap_r22a_safety_qa (questions 1 and 2)]

Since January 3, 2017, EPA's SNAP program has listed every refrigerant that meets the flammability Class 3 criteria of ASHRAE Standard 34 as unacceptable for retrofitting unitary split air conditioners and heat pumps. That group includes propane (R-290), isobutane (R-600a) and propylene (R-1270), among others. [VERIFY: snap_residential_ac_heat_pumps (Class 3 retrofit note)]

A retrofit to a different refrigerant is lawful only when EPA has found that substitute acceptable for that kind of equipment. [VERIFY: ods_home_ac_r22 (Servicing Existing Units)] EPA does not publish retrofit procedures. For how a substitute will behave in a given unit, go to whoever made the equipment and its parts. [VERIFY: snap_ten_questions (retrofit procedures)] A new system designed and listed for an A2L or A3 refrigerant is a different matter: it was built for that refrigerant from the start (Chapter 4 covers the safety classes).

### Practice set: refrigerant identification, P-T and component states (Q43-Q58)

**Q43.** You arrive at an unfamiliar rooftop unit and need to know which refrigerant it uses. Where do you look first?

A. The equipment nameplate and any retrofit tag on the unit
B. The color of the refrigerant lines running to the condenser
C. The size of the suction line at the compressor
D. The brand of filter-drier installed in the liquid line

### Answer key
**Q43: A** — Correct: the data plate names the refrigerant the unit was built for, and a retrofit tag shows any later conversion, which matters because identifying the refrigerant is a Type II topic [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: B fails because copper lines are the same color whatever they carry; C reflects capacity, not refrigerant type; D tells you a part supplier, not what is in the system.

<!-- FACT-CHECK: the nameplate names the refrigerant; a retrofit tag shows a conversion | general practice; epa608_test_topics Type 2 "Refrigeration" names identifying refrigerant as a topic, SME pass -->
<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-identify-refrigerant -->

**Q44.** The nameplate says R-410A, but you want to confirm the refrigerant before recovery. Which check uses pressure and temperature correctly?

A. Let the idle unit settle, then compare its standing pressure with the chart
B. Read the running suction pressure and compare it with the chart's condensing value
C. Weigh the charge and compare the weight with the nameplate charge
D. Sniff a small release at the service port for the refrigerant's odor

### Answer key
**Q44: A** — Correct: a settled system's standing pressure matches its refrigerant's P-T value at that temperature, which is how pressure-temperature relationships identify a refrigerant [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: B compares a low-side running pressure with a high-side condensing value, which never match; C measures quantity, not identity; D releases refrigerant on purpose and identifies nothing.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-identify-refrigerant -->

**Q45.** Your P-T chart lists 132.7 psia for the refrigerant at the temperature you measured. What should your gauge read if the system matches the chart?

A. 102.8 psig
B. 118 psig
C. 132.7 psig
D. 147.4 psig

### Answer key
**Q45: B** — Correct: gauge pressure is absolute pressure minus 14.7, so 132.7 - 14.7 = 118 psig [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A subtracts 29.9, the atmospheric value in inches of mercury, from a value in psi; C reads the absolute number as if it were a gauge reading; D adds 14.7 when converting in the absolute-to-gauge direction.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-pt-conversion -->

**Q46.** A chart printed in psia lists 190 psia for a refrigerant at the system's temperature. What gauge reading matches that value?

A. 175.3 psig
B. 190 psig
C. 204.7 psig
D. 219.9 psig

### Answer key
**Q46: A** — Correct: to go from absolute to gauge you subtract 14.7, so 190 - 14.7 = 175.3 psig [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: B skips the conversion; C adds 14.7 instead of subtracting it; D adds 29.9, the inches-of-mercury atmospheric figure, to a psi value.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-pt-conversion -->

**Q47.** An idle system has settled to a known temperature. Your psia chart lists 155 psia for its refrigerant at that temperature, and your gauge reads 155 psig. What does this tell you?

A. The reading matches the chart exactly, so the refrigerant and charge are both confirmed
B. It reads 14.7 psi above the chart and points to noncondensables or another refrigerant
C. It reads 14.7 psi below the chart and points to a low refrigerant charge
D. The gauge must be faulty, since psig and psia can never be equal

### Answer key
**Q47: B** — Correct: 155 psig is 155 + 14.7 = 169.7 psia, and 169.7 - 155 = 14.7 psi above the chart, the sign of air or another noncondensable, or of a different refrigerant [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A compares a gauge number with an absolute number without converting; C converts in the wrong direction; D blames the gauge for a unit mismatch that the technician created.

<!-- FACT-CHECK: a standing pressure above the chart value points to noncondensables or a different refrigerant | general physics; epa608_test_topics names P-T relationships and the 14.7 conversion as Type 2 topics, SME pass -->
<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-pt-conversion -->

**Q48.** A settled system reads 125.3 psig. Your chart, printed in psia, lists 140 psia for the expected refrigerant at the measured temperature. What do you conclude?

A. The reading agrees with the chart for the expected refrigerant
B. The system holds noncondensables, because the numbers differ
C. The system holds a different refrigerant, because the numbers differ
D. Nothing, because a chart in psia cannot be used with gauge readings

### Answer key
**Q48: A** — Correct: converting the gauge reading gives 125.3 + 14.7 = 140 psia, which equals the chart value [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: B compares the raw numbers without converting units; C makes the same unit mistake and reaches a different wrong conclusion; D ignores that adding 14.7 is exactly how the two are compared.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-pt-conversion -->

**Q49.** A walk-in cooler's nameplate lists R-134a. Which pressure class does that put it in?

A. Low-pressure
B. High-pressure
C. Very high-pressure
D. Medium-pressure

### Answer key
**Q49: D** — Correct: 82.152 names R-134a as an example of a medium-pressure refrigerant [VERIFY: cfr40_82_152 ("Medium-pressure appliance")]. Why not the others: A is the class of R-123 and R-11, Type III refrigerants; B is the class of R-22 and R-410A; C is the class of R-23 and R-13.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-identify-refrigerant -->

**Q50.** Which of these refrigerants is a high-pressure refrigerant under 82.152?

A. R-123
B. R-134a
C. R-500
D. R-407C

### Answer key
**Q50: D** — Correct: 82.152 names R-407C as a high-pressure example, alongside R-410A and R-22 [VERIFY: cfr40_82_152 ("High-pressure appliance")]. Why not the others: A is a low-pressure example; B is a medium-pressure example; C is also a medium-pressure example.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-identify-refrigerant -->

**Q51.** In a running high-pressure system, what does the receiver normally hold?

A. Superheated vapor on its way to the compressor
B. Boiling refrigerant absorbing heat from the refrigerated space
C. Mostly liquid refrigerant that has left the condenser
D. Oil separated from the suction gas

### Answer key
**Q51: C** — Correct: the receiver sits on the high side after the condenser and stores liquid, and the state of refrigerant in each component is a Type II topic [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A describes the suction line on the low side; B describes the evaporator; D describes an oil separator, a different component.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-component-states -->

**Q52.** What is the job of the accumulator in a high-pressure system?

A. To catch liquid leaving the evaporator before it reaches the compressor
B. To store extra liquid refrigerant on the high side until the system needs it
C. To meter liquid into the evaporator at a steady rate
D. To cool the discharge vapor before it enters the condenser

### Answer key
**Q52: A** — Correct: the accumulator sits on the low side ahead of the compressor and holds back unboiled liquid, one of the components EPA's Type II topics name [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: B describes the receiver on the high side; C is the metering device's job; D is a function of the condenser, not a part on the suction side.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-component-states -->

**Q53.** What is in the discharge line between the compressor and the condenser?

A. Cold liquid at low pressure
B. Hot vapor at high pressure
C. A mix of liquid and vapor at low pressure
D. Subcooled liquid at high pressure

### Answer key
**Q53: B** — Correct: the compressor sends hot, high-pressure vapor to the condenser, and knowing the state in each part of the system is a Type II topic [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A has neither the right state nor the right side of the system; C describes the line leaving the metering device; D describes the liquid line after the condenser.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-component-states -->

**Q54.** Which statement best describes the refrigerant inside a working evaporator?

A. It is hot vapor giving off its heat to the outdoor air
B. It is liquid held in storage for later use
C. It is liquid boiling into vapor as it absorbs heat
D. It is vapor being squeezed to a higher pressure

### Answer key
**Q54: C** — Correct: the evaporator is where low-pressure liquid boils into vapor as it picks up heat, a component state EPA's Type II topics cover [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A describes the condenser; B describes the receiver; D describes the compressor.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-component-states -->

**Q55.** A homeowner asks you to top off an R-22 central air system with a propane-based "R-22a" product. What is the right response?

A. Agree, because R-22a is designed as a drop-in for R-22
B. Refuse: flammable Class 3 refrigerants are unacceptable as retrofits here
C. Agree, provided the system is first evacuated to 0 in Hg
D. Refuse, because hydrocarbons have a higher ozone-depletion potential than R-22 does

### Answer key
**Q55: B** — Correct: EPA's SNAP program lists refrigerants meeting the Class 3 flammability criteria as unacceptable for retrofit unitary split air conditioners and heat pumps [VERIFY: snap_residential_ac_heat_pumps (Class 3 retrofit note)]. Why not the others: A repeats a marketing claim, since a flammable product in a system not built for it is a fire hazard; C treats evacuation as if it made an unacceptable refrigerant lawful; D gives the wrong reason, because hydrocarbons contain no chlorine.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-no-hydrocarbons -->

**Q56.** Why is propane a hazard in an air conditioner built for R-22?

A. It raises the ozone-depletion potential of the whole system
B. It reacts with mineral oil and forms acid
C. It cannot be recovered with certified equipment
D. It is flammable, and the system was not built for a flammable gas

### Answer key
**Q56: D** — Correct: EPA warns that propane and other unapproved refrigerants in home air conditioning, which is not designed for flammable refrigerants, create a fire or explosion hazard [VERIFY: ods_home_ac_r22 (Propane and Home Air-Conditioning)]. Why not the others: A is wrong because propane contains no chlorine; B invents a chemical reaction the warning does not rest on; C is wrong because the concern is flammability, not whether recovery is possible.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-no-hydrocarbons -->

**Q57.** An owner wants to convert an existing R-22 system to a different refrigerant. When is the retrofit allowed?

A. Whenever the new refrigerant has a lower pressure than R-22
B. Whenever the new refrigerant has zero ozone-depletion potential of its own
C. When EPA has found the substitute acceptable for that type of use
D. When the system's charge is below 50 lb

### Answer key
**Q57: C** — Correct: EPA permits a conversion to a new refrigerant when that substitute has been judged acceptable for the kind of equipment involved [VERIFY: ods_home_ac_r22 (Servicing Existing Units)]. Why not the others: A uses a pressure comparison that has nothing to do with acceptability; B ignores flammability and other risks, since some zero-ODP products are unacceptable; D borrows a charge size from the leak-repair rule that has no bearing on retrofits.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-no-hydrocarbons -->

**Q58.** You are planning an approved retrofit on a commercial system. Where should you get the procedure?

A. From EPA's published national retrofit procedure manual
B. From the refrigerant wholesaler's sales counter
C. From the makers of the equipment and its components
D. From the certifying program that issued your card

### Answer key
**Q58: C** — Correct: EPA does not issue retrofit procedures, and points to the makers of the equipment and its parts as the best source on how a substitute will perform [VERIFY: snap_ten_questions (retrofit procedures)]. Why not the others: A names a document EPA does not produce; B is a sales source, not the designer of the equipment; D confuses the body that tests technicians with the source of equipment data.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch10-no-hydrocarbons -->

## Hermetic compressors and vacuum (II.6) {#ch10-hermetic-vacuum}

EPA's Type II safety topics include one rule that catches technicians in a hurry: do not energize a hermetic compressor while the system is under a vacuum. [VERIFY: epa608_test_topics (Type 2, Safety)] In a hermetic compressor the motor sits sealed inside the shell, surrounded by refrigerant vapor. Pull a deep vacuum and very little gas is left around the motor windings and terminals, so electrical insulation breaks down more easily and an arc or short can form. Starting the motor in that condition can burn out the windings or damage the terminals.

The rule matters at two points in a job. During recovery and evacuation, leave the compressor switched off and locked out; the recovery machine or vacuum pump does the work. After service, do not start the compressor until the vacuum has been broken and the system has been charged to a positive pressure. If you are unsure, follow the compressor manufacturer's instructions.

<!-- FACT-CHECK: in a deep vacuum little gas surrounds the motor windings, insulation breaks down more easily, and an arc or short can damage the motor; leave the compressor off during recovery and evacuation and start it only after the system is charged to positive pressure | epa608_test_topics Type 2 "Safety" states the rule; the electrical reason is general practice, hedged to the compressor manufacturer's instructions, SME pass -->

## Equipment rooms and oxygen deprivation (II.6) {#ch10-equipment-room}

Large high-pressure systems often sit in a mechanical equipment room. ASHRAE Standard 15 sets safety requirements for those rooms, and EPA's Type II topics single out one of them: an oxygen-deprivation sensor in equipment rooms, whatever the refrigerant. [VERIFY: epa608_test_topics (Type 2, Safety)] Check the edition of the standard and the local code that apply to the building, and follow the alarm and ventilation design the owner has in place.

The reason is asphyxiation, one of the refrigerant risks EPA lists. [VERIFY: snap_refrigerant_safety (opening paragraph)] Most refrigerant vapors are heavier than air. A large leak in an enclosed room can push the air out of low areas and pits without any warning smell, and a person who walks in can lose consciousness from lack of oxygen. EPA's Core safety topics name oxygen deprivation as an exposure risk and list a self-contained breathing apparatus (SCBA) as protection for extreme cases. [VERIFY: epa608_test_topics (Core, Safety)]

If the room alarm is sounding when you arrive, do not walk in to look for the leak. Stay out, start the room's ventilation from outside if you can, and wait for the alarm to clear or for trained responders with SCBA. A large release is an emergency, not a service call.

<!-- FACT-CHECK: most refrigerant vapors are heavier than air and collect in low areas; a large leak can displace oxygen without a warning smell; stay out of an alarmed room and ventilate from outside | snap_refrigerant_safety lists asphyxiation; epa608_test_topics Core "Safety" names oxygen deprivation and SCBA in extreme cases; snap_r22a_safety_qa notes R-22a is heavier than air; the general behavior and response steps are general practice, SME pass -->

## Pressure testing and cylinder safety on Type II jobs (II.6) {#ch10-pressure-test-safety}

Once a repair is done, you usually pressurize the system to prove it tight before you evacuate and charge it. EPA's Core safety topics set the ground rules: use nitrogen, not oxygen or compressed air, and use it through a pressure regulator with a relief valve. [VERIFY: epa608_test_topics (Core, Safety)]

- **Why not oxygen.** Oxygen under pressure reacts violently with compressor oil and can cause an explosion.
- **Why not compressed air.** Shop air carries moisture into the system and, being mostly nitrogen and oxygen, still brings oxygen into contact with hot oil.
- **Why a regulator and relief valve.** A nitrogen cylinder holds far more pressure than any system can take. The regulator brings it down to the test pressure, and the relief valve protects the system if the regulator fails. Never exceed the test pressure the equipment manufacturer lists on the nameplate or in the instructions.

The cylinder rules from Chapter 7 apply on every Type II job too. Recovery cylinders are refillable cylinders with a gray body and a yellow top; disposable cylinders are never refilled. Weigh what goes into a recovery cylinder and stop short of 80 percent full. [VERIFY: epa608_test_topics (Core, Safety)] Liquid expands as it warms, and an overfilled cylinder left in a hot truck can build pressure until the relief device opens or, worse, the cylinder fails.

<!-- FACT-CHECK: oxygen under pressure reacts violently with oil; compressed air brings moisture and oxygen; a nitrogen cylinder holds more pressure than a system can take, so a regulator lowers it and a relief valve backs it up; do not exceed the manufacturer's test pressure; liquid expands when warmed, so an overfilled cylinder can open its relief device or fail | epa608_test_topics Core "Safety" names nitrogen not oxygen or compressed air, regulator and relief valve, cylinder colors, no refilling disposables and the 80 percent risk; the reasons are general practice, SME pass -->

### Practice set: Type II safety (Q59-Q70)

**Q59.** While you evacuate an R-410A rooftop unit after a compressor swap, the building engineer suggests "bumping" the new compressor to check rotation. What do you do?

A. Keep it off, because a hermetic compressor should not be energized under vacuum
B. Bump it for a second or two, since a short start cannot hurt a brand-new compressor
C. Run it until the vacuum pump reaches its lowest reading
D. Run it with the service valves closed so it pumps against nothing

### Answer key
**Q59: A** — Correct: EPA's Type II safety topics state that hermetic compressors should not be energized while the system is under vacuum [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: B assumes a short start is harmless, when the risk to the windings is immediate; C runs the motor for longer in the very condition the rule forbids; D adds a closed-valve start on top of the vacuum problem.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-hermetic-vacuum -->

**Q60.** Why is energizing a hermetic compressor under a deep vacuum risky?

A. With little gas around the windings, the insulation can fail and short
B. The compressor's oil boils away the instant the motor starts in a vacuum
C. The vacuum pump reverses and pushes oil back into the system
D. The compressor pulls air in through its shaft seal

### Answer key
**Q60: A** — Correct: in a deep vacuum little gas surrounds the motor windings and terminals, so insulation fails more easily and an arc or short can damage the motor, which is why EPA lists the rule [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: B is not the reason the rule exists, which is electrical damage; C describes a vacuum-pump fault unrelated to starting the compressor; D describes an open-drive compressor, while a hermetic compressor has no shaft seal.

<!-- FACT-CHECK: little gas around windings in deep vacuum; insulation fails more easily; arc or short | general practice; epa608_test_topics Type 2 "Safety" states the rule only, SME pass -->
<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-hermetic-vacuum -->

**Q61.** After a repair you pulled a deep vacuum on a split system. When is it appropriate to start its hermetic compressor?

A. Right away, to help the vacuum pump finish
B. As soon as the vacuum gauge stops falling
C. After the vacuum is broken and the system is charged to a positive pressure
D. Before charging, so that the running compressor spreads oil through the system

### Answer key
**Q61: C** — Correct: the compressor should not run while the system is under vacuum, so it waits until the vacuum is broken and the system is charged [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: A starts the compressor in a vacuum, the condition the rule warns against; B is still under vacuum when the gauge stops falling; D runs the compressor with no charge in the system, which again means under vacuum.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-hermetic-vacuum -->

**Q62.** Which device do EPA's Type II safety topics list as an equipment-room requirement, whatever the refrigerant?

A. An oxygen-deprivation sensor
B. A water sprinkler over each compressor
C. A refrigerant reclaim unit
D. A purge unit on the largest system

### Answer key
**Q62: A** — Correct: EPA's Type II safety topics list an oxygen-deprivation sensor as an ASHRAE 15 equipment-room requirement with all refrigerants [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: B is a fire-protection feature, not the sensor the topic names; C is reclaim equipment that belongs at a reclaimer's plant; D is a feature of low-pressure chillers, not an equipment-room safety device.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-equipment-room -->

**Q63.** Why is a large refrigerant leak in a closed equipment room dangerous to a person who walks in?

A. Refrigerant vapor makes the room too warm to work in
B. Refrigerant vapor raises the oxygen content of the room to an unsafe level
C. The leaking refrigerant freezes the floor drains
D. The vapor can push air out of the room and starve a person of oxygen

### Answer key
**Q63: D** — Correct: asphyxiation is one of the refrigerant risks EPA lists, and vapor that displaces the air leaves too little oxygen to breathe [VERIFY: snap_refrigerant_safety (opening paragraph)]. Why not the others: A is wrong because an expanding refrigerant cools rather than heats; B has the effect backward, since displacement lowers oxygen; C names a minor nuisance, not the hazard to life.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-equipment-room -->

**Q64.** Which standard sets the equipment-room safety requirements EPA's Type II topics refer to?

A. ASHRAE Standard 34
B. ASHRAE Standard 15
C. AHRI Standard 700
D. DOT's hazardous materials rules

### Answer key
**Q64: B** — Correct: EPA's Type II topics tie equipment-room requirements, including the oxygen-deprivation sensor, to ASHRAE Standard 15 [VERIFY: epa608_test_topics (Type 2, Safety)]. Why not the others: A classifies refrigerants by toxicity and flammability; C sets purity specifications for refrigerant; D covers shipping and labeling of cylinders, not equipment rooms.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-equipment-room -->

**Q65.** You arrive for a service call and the equipment-room oxygen alarm is sounding. What should you do?

A. Go in quickly and find the leak before more of the refrigerant escapes
B. Enter with safety glasses and gloves and shut off the system
C. Stay out, ventilate from outside, and wait for responders with SCBA
D. Silence the alarm and begin recovery from the doorway

### Answer key
**Q65: C** — Correct: oxygen deprivation is a refrigerant exposure risk, and EPA's Core topics reserve SCBA for extreme cases like this one [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A walks into an atmosphere that may not support breathing; B uses eye and hand protection, which do nothing against lack of oxygen; D silences a warning before the hazard is cleared.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-equipment-room -->

**Q66.** After replacing a condenser coil, you want to pressurize the system to check it for leaks. What should you use?

A. Oxygen from a welding cylinder
B. Dry nitrogen from a cylinder
C. Compressed air from the shop compressor
D. Refrigerant vapor from a full disposable refrigerant cylinder

### Answer key
**Q66: B** — Correct: EPA's Core safety topics call for nitrogen rather than oxygen or compressed air, used with a pressure regulator and relief valve [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A creates an explosion hazard with the oil; C brings moisture and oxygen into the system; D uses refrigerant as a test gas, which is wasteful and releases it when the test is vented.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-pressure-test-safety -->

**Q67.** Why must oxygen never be used to pressurize a refrigeration system?

A. Under pressure it can react violently with the compressor oil and explode
B. It dissolves in the refrigerant and then cannot be separated out or recovered
C. It turns the system's oil acidic within a few minutes
D. It leaks out through joints faster than other test gases

### Answer key
**Q67: A** — Correct: oxygen under pressure reacts violently with oil, which is why EPA's safety topics require nitrogen rather than oxygen [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B describes a recovery problem that is not the danger; C names a slow chemistry concern instead of the explosion risk; D gives a leak-rate claim that has nothing to do with the hazard, which is the reaction with oil.

<!-- FACT-CHECK: oxygen under pressure reacts violently with oil | general practice; epa608_test_topics Core "Safety" names nitrogen rather than oxygen, SME pass -->
<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-pressure-test-safety -->

**Q68.** A full test-gas cylinder holds far more pressure than the system you are about to leak-test can take. What do EPA's Core safety topics call for between that cylinder and the system?

A. A refrigerant scale and a liquid-line sight glass
B. A vacuum pump and a micron gauge
C. A pressure regulator and a relief valve
D. A filter-drier and a check valve only

### Answer key
**Q68: C** — Correct: EPA's Core safety topics call for a pressure regulator and relief valve with nitrogen, so the high cylinder pressure is reduced and the system is protected [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A measures charge and liquid flow, not test pressure; B is evacuation equipment, not pressure control; D lacks any device to cut the cylinder pressure down.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-pressure-test-safety -->

**Q69.** Why should a recovery cylinder not be filled past 80 percent?

A. The recovery machine cannot push refrigerant past that level in a cylinder
B. The yellow top of the cylinder is rated for vapor
C. Disposal rules require 20 percent of the space to stay empty
D. Liquid expands as it warms, and a full cylinder can over-pressurize

### Answer key
**Q69: D** — Correct: EPA's Core safety topics warn of the risk in filling a cylinder more than 80 percent full, because warming liquid expands into the vapor space [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A is wrong because a machine can keep pushing, which is why you must watch the scale; B confuses the color code with a pressure rating; C invents a disposal rule.

<!-- FACT-CHECK: liquid expands as it warms, so a full cylinder can over-pressurize | general physics; epa608_test_topics Core "Safety" names the risk of filling more than 80 percent, SME pass -->
<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-pressure-test-safety -->

**Q70.** Midway through recovering a rooftop unit, your last recovery cylinder is nearly full. On the truck is an empty disposable cylinder that once held the same refrigerant. What should you do?

A. Leave the disposable cylinder alone and get another recovery cylinder
B. Fill the disposable cylinder, since it held the same refrigerant before
C. Fill the disposable cylinder to no more than 80 percent of its capacity
D. Fill the disposable cylinder once and then send it for scrap

### Answer key
**Q70: A** — Correct: EPA's Core safety topics separate reusable recovery cylinders from disposable ones and say a disposable cylinder is never refilled [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B assumes a matching refrigerant makes refilling acceptable; C applies the recovery-cylinder fill guideline to a cylinder that may not be refilled at all; D allows a single refill, which is still a refill.

<!-- TAG: t2 | OUTLINE: II.6 | TEACH: ch10-pressure-test-safety -->
