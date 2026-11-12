<!-- drafting-notes
Chapter 11, section t3, 80 items, outline III.1-III.7 (every heading carries its code). Written on 2026-11-12 to the chapter brief.
Tier-1 cached rows used: 82.152 definitions (low-, medium-pressure appliance; major repair; leak inspection; leak rate; comfort cooling;
industrial process refrigeration; mothball); 82.154(a) venting; 82.156(a), (a)(1)(ii)-(iii), (a)(2), (e)-(h) and Table 1; 82.157(a)-(l);
82.158 Table 2; 82.161(a)(1)(iii); 84.106(a), (c)-(e), (g), (j)-(l); Appendix A 5.2.3.2 (boiling points near room temperature);
EPA pages epa608_test_topics (Type 3 and Core safety topic statements only), epa608_service_practices, epa608_venting,
epa608_safe_disposal, hfc_err_fact_sheet_leak_repair_2026 (chillers are not in the residential/light-commercial AC subsector),
snap_chillers, snap_refrigerant_safety, ods_phaseout_class_ii.
GAP values (GAPS.md) are taught as principles only, no number printed or keyed: Type III maximum leak-test pressure,
recovery-device high-pressure cut-out setting, rupture-disc setting. The device trade name in EPA's topic list is never printed.
Leak-repair stems name the refrigerant class and the full charge: R-11 (CFC) and R-123 (HCFC) are under 82.157; "an HFC refrigerant"
is under 84.106. No HFC-specific chiller refrigerant is named because no cached tier-1 row gives its GWP.
Figure F8 (f08-low-pressure-chiller.svg) is drawn and placed in the first section (no pressure values).
Calculation items: Q3 (psig to psia), Q25 (rolling-average leak rate), Q35 (125 percent chronic-leaker threshold). Roles only; no fictional names.
-->

# Chapter 11: Type III: Low-Pressure Systems and Chillers

Type III is the section about the big machines: the centrifugal chillers in basements and mechanical rooms that cool water for whole buildings and industrial plants. What sets them apart is the refrigerant. A low-pressure refrigerant spends most of its working life near or below atmospheric pressure, and that single fact changes how you find leaks, how you recover the charge, how you open the machine for repair and how you put refrigerant back in.

This chapter teaches what the Type III section expects you to know: what makes an appliance low-pressure, what the purge unit does, how to pressurize a chiller to find leaks, the two leak-repair programs as they apply to chillers, recovery and evacuation, recharging, and equipment-room safety. The rules are in Subpart F of 40 CFR Part 82, plus Subpart C of 40 CFR Part 84 for HFC chillers. Rules change, so confirm them against the current regulation and with your certifying program, and on the job do what the chiller's manufacturer specifies.

## What makes an appliance low-pressure (III.6) {#ch11-low-pressure-basics}

Figure F8 shows the parts of a low-pressure chiller that this chapter keeps returning to: the purge unit, the evaporator that runs in a vacuum, the rupture disc and the evaporator charging valve.

![Figure F8. A low-pressure centrifugal chiller: condenser with purge unit, evaporator running in a vacuum, rupture disc and evaporator charging valve (no pressure values shown).](../figures/src/f08-low-pressure-chiller.svg "Figure F8"){width=6.5in}

*Figure: original illustration by the author.*

**The definition.** Section 608 sorts appliances into pressure classes by their refrigerant, not by size or compressor type. An appliance is low-pressure when its refrigerant, as a saturated liquid at 104 °F, sits under 45 psia. Among the examples the regulation lists are R-123, R-11, R-245fa and R-113. [VERIFY: cfr40_82_152 ("Low-pressure appliance")] The next class up, medium-pressure, runs from 45 to 170 psia at that same temperature and takes in R-134a, R-500 and R-12. [VERIFY: cfr40_82_152 ("Medium-pressure appliance")]

The class limits are written in psia (absolute pressure). Your gauges read psig. At sea level the two differ by atmospheric pressure, so psia = psig + 14.7. The 45 psia line therefore sits at 45 - 14.7 = 30.3 psig on a gauge. A refrigerant whose saturated liquid reads 22 psig at 104 °F is at 22 + 14.7 = 36.7 psia, which puts it in the low-pressure class.

**Who may work on them.** Anyone who maintains, services, repairs or disposes of a low-pressure appliance must hold Type III certification. [VERIFY: cfr40_82_161 ((a)(1)(iii))] A Universal certificate covers Type III as well, since Universal means passing Core plus all three type sections.

**The typical machine.** Most low-pressure appliances you will meet are centrifugal chillers. A chiller cools water, and that water is pumped through the building to provide comfort cooling. A centrifugal compressor is a water-cooled, turbine-style machine that turns the kinetic energy of fast-moving gas into pressure, and EPA lists centrifugal chiller capacities from about 60 up to 6,000 refrigeration tons. [VERIFY: snap_chillers (Centrifugal chillers)] Their charges are large, often hundreds of pounds, which is why the leak-repair rules matter so much on this equipment.

**Why the low side runs in a vacuum.** Appendix A to Subpart F notes that R-11, R-113, R-123 and R-245fa all boil at or near room temperature at normal atmospheric pressure. [VERIFY: cfr40_82F_appendix_A (5.2.3.2)] A chiller's evaporator has to run well below room temperature to make cold water. At those colder temperatures the refrigerant's saturation pressure falls below atmospheric pressure, so the evaporator of a running low-pressure chiller is normally in a vacuum. Two consequences follow, and the rest of this chapter keeps coming back to them:

- A leak on the low side lets **air and moisture in** instead of letting refrigerant out. Air will not condense in the condenser, and moisture helps form acids.
- To find a leak you usually have to **raise the internal pressure** above atmospheric first, so that refrigerant pushes out through the hole where your detector can sense it.

**Pressure-temperature (P-T) relationships.** A pure refrigerant that is boiling or condensing has one saturation temperature for each pressure, and every refrigerant has its own P-T curve. On a low-pressure chiller the whole working range sits close to atmospheric pressure, so evaporator readings are usually in inches of mercury vacuum, and a small change on the gauge means a real change in temperature. Read the saturation temperature from the P-T chart for the refrigerant actually in the machine. EPA lists the P-T behavior of low-pressure refrigerants as a Type III topic. [VERIFY: epa608_test_topics (Type 3, Refrigeration)] Two chillers with different refrigerants can show the same gauge reading and be at different temperatures.

**Where the refrigerants stand.** R-11 is a CFC and R-123 is an HCFC, so both are ozone-depleting refrigerants. For HCFCs such as R-123, the U.S. phaseout schedule ended production and import in 2015 except as refrigerants for equipment made before January 1, 2020, and all HCFC production and import ends in 2030. [VERIFY: ods_phaseout_class_ii (U.S. Action to Meet the Montreal Protocol Phaseout Schedule)] Existing R-123 chillers will keep running on recovered, reclaimed and previously produced refrigerant, which is one more reason to keep that refrigerant in the machine.

### Practice set: low-pressure basics (Q1-Q7)

**Q1.** Under 40 CFR 82.152, what places an appliance in the low-pressure class?

A. Its refrigerant's saturated liquid is under 45 psia at 104 °F
B. Its refrigerant's saturated liquid is between 45 and 170 psia at 104 °F
C. Its compressor is centrifugal instead of reciprocating, screw or scroll
D. Its full charge of refrigerant is less than 200 lb

### Answer key
**Q1: A** — Correct: the regulation defines a low-pressure appliance by its refrigerant, whose liquid-phase saturation pressure at 104 °F is below 45 psia [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: B is the medium-pressure band that takes in R-12 and R-134a; C confuses the compressor design with the pressure class, which depends on the refrigerant; D borrows the 200-lb split from the evacuation table, which has nothing to do with how a class is defined.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

**Q2.** Which refrigerant does 40 CFR 82.152 name as an example for a low-pressure appliance?

A. R-134a
B. R-410A
C. R-500
D. R-123

### Answer key
**Q2: D** — Correct: R-123 is one of the regulation's listed low-pressure examples, along with R-11, R-113 and R-245fa [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: A is a medium-pressure example in the same section; B is a high-pressure refrigerant used in comfort-cooling split systems; C is a medium-pressure example listed next to R-12.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

**Q3.** A chiller manufacturer's data sheet lists a refrigerant's saturated-liquid pressure at 104 °F as 22 psig. At sea level, what absolute pressure is that, the unit the 82.152 pressure classes use?

A. 14.7 psia
B. 22 psia
C. 36.7 psia
D. 51.4 psia

### Answer key
**Q3: C** — Correct: absolute pressure is gauge pressure plus atmospheric pressure, so 22 + 14.7 = 36.7 psia, which is under the 45 psia line for a low-pressure refrigerant [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: A is atmospheric pressure alone, with the gauge reading dropped; B leaves the reading unconverted, as if psig and psia were the same; D adds atmospheric pressure twice.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

**Q4.** A building owner hires a contractor to replace a leaking gasket on an R-123 centrifugal chiller. What is the minimum certification the technician doing the work must hold?

A. Type III, which a Universal card also covers
B. Type II, because the chiller serves a commercial building
C. Type I, because a gasket is a small component
D. No certification, since a gasket is not part of the refrigerant itself

### Answer key
**Q4: A** — Correct: R-123 makes the chiller a low-pressure appliance, and servicing or repairing a low-pressure appliance requires Type III certification [VERIFY: cfr40_82_161 ((a)(1)(iii))]. Why not the others: B is the certification for medium-, high- and very high-pressure appliances; C covers small appliances, and the size of the part being replaced does not change the appliance's class; D ignores that replacing a gasket opens the refrigerant circuit, which is certified work.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

**Q5.** Why is the evaporator of a running R-123 chiller normally below atmospheric pressure?

A. The purge unit draws the evaporator down into a vacuum during every run cycle
B. Its refrigerant boils near room temperature, so a colder evaporator is below atmospheric
C. The regulation requires low-pressure evaporators to stay at 25 mm Hg absolute while running
D. The condenser water pump pulls the evaporator pressure down as it circulates

### Answer key
**Q5: B** — Correct: R-123 boils near room temperature at atmospheric pressure, and an evaporator making chilled water runs well below room temperature, so its saturation pressure falls below atmospheric [VERIFY: cfr40_82F_appendix_A (5.2.3.2)]. Why not the others: A gives the purge unit a job it does not do, since it removes noncondensables rather than setting evaporator pressure; C turns the evacuation level for opening a chiller into an operating rule; D credits a water pump with controlling refrigerant pressure, which the refrigerant's own P-T relationship sets.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

**Q6.** A small leak develops in a flange on the evaporator of a running low-pressure chiller. What happens at the leak?

A. Liquid refrigerant sprays out and leaves an oily spot
B. The evaporator pressure climbs past the rupture disc rating
C. Air and moisture are drawn into the system
D. The condenser pressure falls because less refrigerant reaches it

### Answer key
**Q6: C** — Correct: the evaporator runs below atmospheric pressure, so outside air and its moisture flow in through the opening, which is why EPA's Type III topics describe air leaking into a low-pressure machine [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A describes a leak on a positive-pressure system, where refrigerant pushes out; B has the pressure moving the wrong way, since inflowing air does not drive the evaporator to a relief rating; D ignores that air entering the system collects in the condenser and pushes its pressure up, not down.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

**Q7.** Two chillers in the same plant, one charged with R-11 and one with R-123, show the same evaporator gauge reading. What can the technician conclude about their evaporator temperatures?

A. They are identical because both machines are low-pressure appliances
B. They are both 32 °F because any vacuum reading means freezing conditions
C. Each must be read from its own refrigerant's P-T chart
D. They differ only if one chiller holds more than 200 lb of refrigerant

### Answer key
**Q7: C** — Correct: each refrigerant has its own pressure-temperature relationship, so the same pressure maps to a different saturation temperature on each chart, and EPA lists the P-T behavior of low-pressure refrigerants as a Type III topic [VERIFY: epa608_test_topics (Type 3, Refrigeration)]. Why not the others: A treats a shared pressure class as a shared P-T curve; B ties a vacuum reading to one fixed temperature, which no P-T chart supports; D links temperature to charge size, which does not change the saturation temperature at a given pressure.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-low-pressure-basics -->

## Purge units and noncondensables (III.6) {#ch11-purge-units}

Because the low side of a running chiller is in a vacuum, small leaks there let air and water vapor in. Air does not condense at condenser conditions. It collects in the condenser, takes up surface that refrigerant needs, and drives the condensing pressure and the power bill up. Moisture mixes with refrigerant and oil and leads to acids.

The **purge unit** is the chiller's answer. It draws a sample of vapor from the top of the condenser, where noncondensables gather, separates the refrigerant from the air, sends the refrigerant back to the chiller and discharges the air. EPA lists the purpose of the purge unit as a Type III topic. [VERIFY: epa608_test_topics (Type 3, Refrigeration)]

**Purging as a warning sign.** A tight chiller lets in little air, so its purge unit runs little. When the purge unit starts running far more often or longer than it used to, more air is getting in, and that means a leak on the low side. EPA's Type III topics treat excessive purging as a sign that a low-pressure system is leaking. [VERIFY: epa608_test_topics (Type 3, Leak Detection)] Keep a log of purge run time or purge counts; a rising trend is often the first sign of a leak, long before the charge drops enough to show anywhere else.

**What the purge unit releases.** No purge unit separates air perfectly, so some refrigerant leaves with the air. EPA's venting page counts refrigerant emitted during normal operation, giving mechanical purging and leaks as examples, among the releases that are not violations of the venting prohibition, while still requiring repair of larger leaks. [VERIFY: epa608_venting (Only three types of releases are permitted)] That does not make purge losses free. In the leak-rate calculation, purged refrigerant counts as lost refrigerant unless it is sent to destruction that can be verified at 98 percent efficiency or better; refrigerant destroyed that way may be left out of the annual leak rate. [VERIFY: cfr40_82_157 ((k))] The HFC leak-repair rule contains the same provision. [VERIFY: cfr40_84_106 ((k))] An owner who leaves destroyed purge refrigerant out of the calculation must keep records that back up the amount claimed, such as purge flow rates, how much refrigerant the exhaust carries, and when the purge was running. [VERIFY: cfr40_82_157 ((l)(9))]

### Practice set: purge units (Q8-Q11)

**Q8.** What is the purpose of the purge unit on a low-pressure chiller?

A. It removes air and other noncondensables that leak in and returns the refrigerant
B. It raises the evaporator pressure above atmospheric so leaks can be found
C. It recovers the full refrigerant charge to cylinders before a major repair
D. It warms the compressor oil to drive refrigerant out before an oil change

### Answer key
**Q8: A** — Correct: the purge unit takes vapor from the condenser, separates out the noncondensable air that leaks into a machine running below atmospheric pressure, returns the refrigerant and discharges the air, the purpose EPA lists as a Type III topic [VERIFY: epa608_test_topics (Type 3, Refrigeration)]. Why not the others: B is the job of controlled hot water or a built-in pressurization device before a leak test; C is the job of certified recovery equipment; D describes heating oil before draining it, a separate recovery step.

<!-- FACT-CHECK: purge unit function (separates noncondensables from refrigerant, returns refrigerant, vents air) | epa608_test_topics Type 3 Refrigeration "Purpose of purge unit"; epa608_venting "mechanical purging"; cfr40_82_157 (k) "purged refrigerant" -->
<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-purge-units -->

**Q9.** The plant log shows that the purge unit on an R-123 chiller now runs several times longer each day than it did last season. What is the most likely cause?

A. Air is leaking into the low-pressure side of the chiller
B. The refrigerant charge has been overfilled with liquid
C. The chilled-water flow through the evaporator tubes has stopped
D. The compressor oil has absorbed too much refrigerant

### Answer key
**Q9: A** — Correct: more purging means more noncondensables arriving, and on a machine whose low side runs in a vacuum that points to air leaking in, the sign of leakage EPA's Type III topics describe [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B adds refrigerant, which the purge unit returns rather than discharging; C would trip the chiller's flow safeties and cause freezing worries, not added air; D concerns refrigerant in the oil, which is not a noncondensable for the purge unit to remove.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-purge-units -->

**Q10.** The owner of a comfort-cooling chiller holding 900 lb of R-123, an HCFC, pipes the purge exhaust to a destruction device verified at 99 percent destruction efficiency. How is the refrigerant destroyed this way handled in the annual leak-rate calculation under 40 CFR 82.157?

A. It is counted twice, as a penalty for purging
B. It may be left out of the leak rate
C. It is counted in full, like any other loss
D. It is counted only for months the purge runs daily

### Answer key
**Q10: B** — Correct: purged refrigerant destroyed at a verifiable efficiency of 98 percent or more does not count toward the leak rate, and 99 percent meets that bar [VERIFY: cfr40_82_157 ((k))]. Why not the others: A invents a penalty the rule does not contain; C ignores the express exclusion for destroyed purge refrigerant; D makes up a monthly test that appears nowhere in the rule.

<!-- FACT-CHECK: R-123 is an HCFC (class II), so 82.157 applies at 50 lb or more | oz_ods HCFC-123 row; cfr40_82_157 (a) -->
<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-purge-units -->

**Q11.** How does EPA's venting-prohibition page treat refrigerant that a working purge unit releases during the chiller's normal operation?

A. As a knowing release, banned whenever the chiller is running
B. As allowed solely for the exempt hydrocarbon refrigerants
C. As a loss that must be recovered into a cylinder every day
D. As a normal-operation emission, one of the releases the page permits

### Answer key
**Q11: D** — Correct: EPA lists refrigerant emitted during normal operation, with mechanical purging and leaks as examples, among the three kinds of release that are permitted, while larger leaks must still be repaired [VERIFY: epa608_venting (Only three types of releases are permitted)]. Why not the others: A applies the venting ban, which covers releases during maintenance, service, repair or disposal, to normal operation; B confuses purging with the separate exemption for certain substitute refrigerants; C invents a daily recovery duty for purge discharge.

<!-- TAG: t3 | OUTLINE: III.6 | TEACH: ch11-purge-units -->

## Pressurizing a low-pressure chiller to find leaks (III.1) {#ch11-leak-testing}

**Why you must raise the pressure first.** A leak detector senses refrigerant that escapes. On a low-pressure chiller sitting at or below atmospheric pressure, nothing escapes: air flows in through the hole instead. Before you can locate a leak with a detector, bubbles or an ultrasonic tool, you have to bring the inside of the machine above atmospheric pressure so refrigerant pushes outward at the leak.

**The order of preference.** EPA's Type III topics rank the ways to raise that pressure. [VERIFY: epa608_test_topics (Type 3, Leak Detection)]

1. **Heat first.** Run controlled hot water through the chiller's tubes, or use the chiller's built-in heating or pressurization device if it has one. Warming the refrigerant raises its saturation pressure, so the machine's own charge does the work.
2. **Nitrogen second.** Add dry nitrogen only when heat is not available or not enough.

The reason for that order is what happens afterward. Heat adds nothing to the system. Nitrogen will not condense either, so once the leak test is over it has to come back out through purging, and some refrigerant goes with it. The regulation reflects the same concern when a low-pressure appliance is pressurized for a non-major repair: methods "such as nitrogen" that require later purging are restricted (see the evacuation section later in this chapter). [VERIFY: cfr40_82_156 ((a)(1)(ii))]

**Nitrogen safety.** When you do use nitrogen, feed it through a pressure regulator and protect the system with a relief valve. Never use oxygen or compressed air to pressurize a refrigerant system. [VERIFY: epa608_test_topics (Core, Safety)] Oxygen in contact with compressor oil under pressure is an explosion hazard, and shop air brings in moisture and more noncondensables.

**Maximum test pressure.** Low-pressure chillers are built for low internal pressures, and their shells are protected by a rupture disc, a relief device that bursts if the pressure goes past its rating. EPA's Type III topic list asks about the highest pressure a centrifugal low-pressure chiller may be tested at. [VERIFY: epa608_test_topics (Type 3, Leak Detection)] No cached regulation states a number for it, so this book prints none: use the test pressure the chiller manufacturer specifies, and stay below the rupture disc's rating. Over-pressurizing a chiller during a leak test can burst the disc and dump the charge, the exact release the test was meant to prevent. Control the hot water for the same reason; you want the pressure up, not as high as the water can push it.

**Signs of leakage.** On a running low-pressure chiller the signs point to air coming in: excessive purging (the purge unit running more often or longer than normal), rising condenser pressure as noncondensables build up, and moisture showing up in the system. [VERIFY: epa608_test_topics (Type 3, Leak Detection)]

**Locating versus detecting.** The regulation's definition of a leak inspection separates the two. Methods that pinpoint a leak include bubble solution where it suits the job, ultrasonic listening, gas-imaging cameras, and leak detectors used and maintained according to their maker's guidelines. Methods that only show that a machine is losing refrigerant, such as watching a standing pressure or vacuum decay, a sight glass, a receiver's level, gauge pressures or a charging chart, have to be paired with a method that locates the leak. [VERIFY: cfr40_82_152 ("Leak inspection")] When a leak inspection is required under the leak-repair rules, a certified technician performs it, using whatever method the technician judges right for that appliance. [VERIFY: cfr40_82_157 ((g)(2))]

### Practice set: pressurizing and leak testing (Q12-Q22)

**Q12.** A technician needs to raise the pressure inside a low-pressure chiller to leak-test it. Which method do EPA's Type III topics rank first?

A. Adding dry nitrogen through a regulator at the evaporator
B. Bleeding compressed shop air in through the purge connection until pressure rises
C. Warming the system with controlled hot water or its built-in pressurization device
D. Adding high-pressure refrigerant vapor to raise the pressure quickly

### Answer key
**Q12: C** — Correct: EPA's Type III leak-detection topics put the hot-water method or a built-in heating or pressurization device ahead of nitrogen [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A is the second choice, used when heat is not enough; B brings in moisture and noncondensables, and compressed air is never used to pressurize a refrigerant system; D mixes a second refrigerant into the charge, contaminating it.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q13.** Why must a low-pressure chiller sitting at or below atmospheric pressure be pressurized before a technician hunts for leaks with an electronic detector?

A. Electronic detectors respond to refrigerant only when nitrogen is also present in the sample
B. Leak inspections are allowed only while the chiller is running at full load
C. Below atmospheric pressure, air flows in at a leak and no refrigerant escapes to be sensed
D. Pressurizing removes the noncondensables that would otherwise hide the leak

### Answer key
**Q13: C** — Correct: a detector senses escaping refrigerant, and with the inside of the machine at or below atmospheric pressure the flow at a leak runs inward, which is why EPA's Type III topics cover how to pressurize a low-pressure system for leak testing [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A invents a need for nitrogen that no detector has; B makes up an operating condition the leak-inspection rules do not set; D confuses pressurizing with purging, and noncondensables do not hide a leak's location.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q14.** Why is heat preferred over nitrogen for raising the pressure in a low-pressure chiller?

A. Nitrogen is an ozone-depleting gas whose release is banned
B. Nitrogen must be purged out later, and some refrigerant leaves with it
C. Heat allows the test to exceed the manufacturer's maximum pressure safely
D. Nitrogen reacts with low-pressure refrigerants to form acids in the oil

### Answer key
**Q14: B** — Correct: heat raises pressure using the refrigerant already in the machine, while nitrogen is a noncondensable that has to be purged afterward, carrying refrigerant out with it, the concern the regulation names when it limits pressurizing methods, nitrogen among them, that need purging afterward [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A is false, since nitrogen depletes no ozone and is exempt from the venting prohibition; C reverses the safety rule, because no method justifies going past the manufacturer's limit; D invents a chemical reaction that is not the reason for the preference.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q15.** Heat cannot bring a low-pressure chiller high enough for a leak test, so the technician will use nitrogen. What must be fitted on the nitrogen supply?

A. A check valve alone, so refrigerant cannot back up into the cylinder
B. A pressure regulator, with a relief valve protecting the system
C. A recovery machine set to push mode between cylinder and chiller
D. A vacuum pump on the cylinder outlet to meter the gas

### Answer key
**Q15: B** — Correct: EPA's Core safety topics call for a pressure regulator and a relief valve whenever nitrogen is used [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A leaves a high-pressure cylinder connected to a low-pressure shell with nothing limiting the pressure; C misuses recovery equipment, which moves refrigerant and does not regulate nitrogen; D puts a vacuum pump where a pressure-reducing device belongs.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q16.** A technician is planning a nitrogen leak test on a low-pressure centrifugal chiller. Where should the maximum test pressure come from?

A. The evacuation levels in Table 1 of 40 CFR 82.156
B. The 45 psia line that defines a low-pressure appliance
C. Whatever the nitrogen regulator's relief valve happens to be set at
D. The chiller manufacturer's limit, kept below the rupture disc's rating

### Answer key
**Q16: D** — Correct: EPA lists the maximum leak-test pressure for these chillers as a Type III topic, and the value to use is the one the chiller's manufacturer sets, below the rating of the rupture disc that protects the shell [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A gives the vacuum levels for opening an appliance, not a test pressure; B is a classification boundary for refrigerants, not a design limit for the vessel; C lets the regulator's setting decide, when the limit belongs to the chiller.

<!-- FACT-CHECK: maximum leak-test pressure taught as the manufacturer's limit below the rupture disc rating; no number printed (GAP) | tools/refcache/GAPS.md "Values NOT found in any cached tier-1 text"; KEY-FACTS section 8 -->
<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q17.** What is the main risk of over-pressurizing a low-pressure chiller during a leak test?

A. Bursting the rupture disc and releasing the charge
B. Freezing the water inside the condenser tubes
C. Forcing oil from the compressor into the evaporator
D. Pulling the evaporator back down into a deep vacuum

### Answer key
**Q17: A** — Correct: the rupture disc relieves pressure above its rating, so pushing the chiller past the manufacturer's test limit can burst it and send the charge to the atmosphere, which is why the maximum test pressure is a Type III topic [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B is the hazard of low pressure during evacuation and charging, not of high pressure; C names an oil-migration problem unrelated to test pressure; D has the pressure moving the wrong way.

<!-- FACT-CHECK: rupture disc bursts above its rating and would release the charge; principle only, no setting printed (GAP) | tools/refcache/GAPS.md; KEY-FACTS section 8 "never exceed the maximum test pressure set by the manufacturer/rupture disc" -->
<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q18.** During a leak inspection of a low-pressure chiller, which method can show where a leak is, rather than only that refrigerant is being lost?

A. A standing vacuum decay test held over several hours
B. A leak detector used and maintained per its maker's guidelines
C. A check of the refrigerant level in the sight glass
D. A comparison of operating pressures against a charging chart

### Answer key
**Q18: B** — Correct: the leak-inspection definition lists leak detectors operated and maintained to their manufacturer's guidelines, along with ultrasonic tests, gas-imaging cameras and bubble tests, as methods that find a leak's location [VERIFY: cfr40_82_152 ("Leak inspection")]. Why not the others: A shows only that the system is leaking, not where; C is a sight-glass check, which the definition names as a detect-only method; D is a charging-chart comparison, another method that cannot point to the leak.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q19.** A standing vacuum test shows a chiller's pressure creeping up over several hours. Under the 82.152 definition of a leak inspection, what has to go with this test?

A. Nothing more; the decay test is a full leak inspection by itself
B. A method that pinpoints the leak, such as a bubble or ultrasonic test
C. A written report to EPA within 10 days of the test
D. A full evacuation of the chiller to 25 mm Hg absolute

### Answer key
**Q19: B** — Correct: decay tests show that a system leaks but not where, so the definition requires them to be used together with a method that can find the leak's location [VERIFY: cfr40_82_152 ("Leak inspection")]. Why not the others: A treats a detect-only method as complete when the definition says it is not; C invents a reporting duty that the leak-inspection definition does not create; D is the evacuation level for opening the chiller, not part of locating a leak.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q20.** A 600-lb R-11 chiller has gone over its leak rate, and 40 CFR 82.157 requires a leak inspection. Who decides which inspection method is used?

A. The building's maintenance supervisor
B. The EPA regional office responsible for the site
C. The certified technician doing the inspection
D. The refrigerant supplier

### Answer key
**Q20: C** — Correct: the leak inspection must be done by a certified technician, using the method or methods the technician judges appropriate for that appliance [VERIFY: cfr40_82_157 ((g)(2))]. Why not the others: A hands the choice to someone the rule does not name, who may not be certified; B gives EPA a field role the rule leaves to the technician; D makes the refrigerant seller responsible for a service decision.

<!-- FACT-CHECK: R-11 is a CFC (class I), so 82.157 applies at 50 lb or more | epa608_test_topics Core glossary "most common CFCs are CFC-11..."; cfr40_82_157 (a) -->
<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q21.** A technician is using controlled hot water to raise the pressure of a low-pressure chiller for a leak test. Why does the water temperature need to be controlled rather than run as hot as possible?

A. Hot water above 85 °F is banned for any low-pressure appliance
B. Very hot water would boil the oil and contaminate the refrigerant
C. Too much heat can raise the pressure past the safe test limit
D. The water must stay cold enough for the purge unit to keep running

### Answer key
**Q21: C** — Correct: heat raises the refrigerant's pressure, so uncontrolled heat can carry the chiller past the manufacturer's maximum test pressure and open the rupture disc, the limit EPA flags as a Type III topic [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: A misreads the 85 °F figure, which is a refrigerant boiling-point test in the repair rule, not a water-temperature limit; B invents an oil-boiling effect that is not the concern; D ties the water temperature to the purge unit, which has nothing to do with the test.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

**Q22.** After a repair, a low-pressure chiller's shell is empty of refrigerant and needs a pressure test before evacuation. Which gas is acceptable?

A. Oxygen, because it reveals leaks faster than other gases
B. Compressed air from the shop system
C. Refrigerant vapor, vented once the test ends
D. Dry nitrogen through a regulator, with a relief valve

### Answer key
**Q22: D** — Correct: EPA's Core safety topics call for nitrogen and rule out oxygen and compressed air, with the nitrogen fed through a pressure regulator with a relief valve [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A creates an explosion hazard in contact with compressor oil; B introduces moisture and air the evacuation then has to remove, and the topics rule it out; C ends in a knowing release of refrigerant, which the venting prohibition bans.

<!-- TAG: t3 | OUTLINE: III.1 | TEACH: ch11-leak-testing -->

## Leak-repair rules for low-pressure chillers (III.2) {#ch11-leak-repair-rules}

Big chillers carry big charges, so they are squarely inside the leak-repair rules. Two programs now exist, and the refrigerant in the machine decides which one applies. (Chapter 9 covers both programs for Type II equipment; the rates and deadlines are the same here.)

| | 40 CFR 82.157 (CAA Section 608 program) | 40 CFR 84.106 (AIM Act) |
|---|---|---|
| Refrigerant | Class I or class II (CFC or HCFC, or a blend containing one), such as R-11 or R-123 | An HFC, or a substitute with a GWP above 53 |
| Size covered | Full charge of 50 lb or more | Full charge of 15 lb or more |
| In effect | Applies today; limited to CFC/HCFC appliances since April 10, 2020 | From January 1, 2026 |
| Not covered | Appliances holding only substitute refrigerants | Appliances holding only an ozone-depleting refrigerant; air conditioners and heat pumps for homes and light commercial use |

[VERIFY: cfr40_82_157 ((a))] [VERIFY: cfr40_84_106 ((a)(1)-(4))]

A building chiller is not part of the residential and light commercial subsector. EPA's leak-repair fact sheet notes that chillers fall under their own subsectors, so an HFC chiller of 15 lb or more is covered by 84.106. [VERIFY: hfc_err_fact_sheet_leak_repair_2026 (note 3)]

**The leak rates.** Both rules use the same three trigger rates, set by what the appliance does. [VERIFY: cfr40_82_157 ((c)(2))] [VERIFY: cfr40_84_106 ((c)(2))]

- **20 percent** for commercial refrigeration (supermarkets, restaurants and other retail food, plus cold storage warehouses).
- **30 percent** for industrial process refrigeration (appliances tied directly to processes in industries such as chemical, pharmaceutical, petrochemical and manufacturing, plus ice rinks and power generation).
- **10 percent** for comfort cooling and every other covered appliance. The 84.106 list also names refrigerated transport here.

Most chillers you service cool occupied buildings, and the regulation names chillers as an example of comfort-cooling appliances, so 10 percent is the rate you will apply most often. [VERIFY: cfr40_82_152 ("Comfort cooling")] A chiller that cools a manufacturing process is industrial process refrigeration and uses 30 percent; one appliance used for both counts as industrial process refrigeration when at least half its operating capacity goes to the process. [VERIFY: cfr40_82_152 ("Industrial process refrigeration")]

**Calculating the leak rate.** The leak rate is the share of the full charge the appliance would lose over 12 months at its current rate of loss. The regulation gives two methods, and an operating facility must use the same one for all of its covered appliances. [VERIFY: cfr40_82_152 ("Leak rate")]

- **Rolling average:** total the pounds added during the last 365 days (or, if a successful follow-up verification test happened more recently, since that test), divide by the full charge and multiply by 100.
- **Annualizing:** divide the pounds added by the full charge, multiply by 365 divided by the days since the last addition (365 at most), then multiply by 100.

Example: a comfort-cooling chiller holds 650 lb of R-123, and 91 lb were added over the past 365 days. The rolling-average rate is 91 / 650 x 100 = 14 percent, which is above the 10 percent comfort-cooling rate.

**Whose job is what.** The leak-repair duties fall mainly on the owner or operator. Whoever adds or removes refrigerant (usually you) must give the owner a service record when the job is done, and the owner works out a new leak rate after each refrigerant addition, except right after a retrofit, after installing a new appliance, or when the addition counts as a seasonal variance. [VERIFY: cfr40_82_157 ((b))] [VERIFY: cfr40_84_106 ((b))]

**The repair clock.** Once refrigerant is added to an appliance that is over its rate, the owner has 30 days to find and fix the leaks, or 120 days when the repair needs an industrial process shutdown. A certified technician must do the leak inspection that locates the leaks. [VERIFY: cfr40_82_157 ((d))] [VERIFY: cfr40_84_106 ((d))]

**Proving the repair.** Each repaired leak gets two verification tests. The initial test comes within the same 30-day (or 120-day) window; if the repair required evacuating the appliance or part of it, the initial test must be done before any refrigerant goes back in. The follow-up test comes no more than 10 days after the initial test passes, or, for an evacuated appliance, no more than 10 days after it is back at normal operating conditions. [VERIFY: cfr40_82_157 ((e))]

**More time when parts are late.** If a needed component cannot arrive within the 30-day (or 120-day) period and the other conditions are met, the owner may take up to 30 days after the part is delivered, but no more than 180 days from the date the appliance went over its rate (270 days when an industrial process shutdown is needed). [VERIFY: cfr40_82_157 ((f)(1)(iii))] Extensions also exist for radiological contamination and for conflicts with other federal, state or local rules. The owner must document the repair efforts and request the extension from EPA within the repair period. [VERIFY: cfr40_82_157 ((f)(3)-(4))]

**Retrofit or retire instead.** The owner may choose to retrofit the chiller to another refrigerant or retire it instead of repairing it, and must do so if repairs fail to bring the rate down. The owner has 30 days to write that plan, and one year from the plan's date to complete the work, unless EPA allows longer. [VERIFY: cfr40_82_157 ((h)(1), (h)(5))]

**Mothballing.** If the owner evacuates the chiller (or the affected part) to at least atmospheric pressure and shuts it down temporarily, the repair deadlines pause and start again the day refrigerant is added back. [VERIFY: cfr40_82_157 ((d)(3))] [VERIFY: cfr40_82_152 ("Mothball")]

### Practice set: leak-repair rules (Q23-Q32)

**Q23.** An office building's centrifugal chiller holds 550 lb of R-123, an HCFC. Which leak-repair rule and trigger rate apply?

A. 40 CFR 84.106 at 10 percent
B. 40 CFR 82.157 at 20 percent
C. 40 CFR 82.157 at 10 percent
D. 40 CFR 84.106 at 30 percent

### Answer key
**Q23: C** — Correct: an HCFC appliance holding 50 lb or more is under 82.157, and a chiller cooling an occupied building is comfort cooling, whose trigger rate is 10 percent [VERIFY: cfr40_82_157 ((a), (c)(2)(iii))]. Why not the others: A names the AIM Act rule, which excludes appliances holding only an ozone-depleting refrigerant; B uses the commercial-refrigeration rate meant for retail food and cold storage; D combines the wrong rule with the industrial-process rate.

<!-- FACT-CHECK: an office-building chiller is comfort cooling | cfr40_82_152 "Comfort cooling" (chillers named as an example) -->
<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q24.** A hospital's low-pressure chiller holds 400 lb of an HFC refrigerant. As of 2026, which rule sets its leak-repair requirements?

A. 40 CFR 82.157, because any charge over 50 lb falls under the Section 608 rule
B. Neither rule, because leaks of HFC refrigerants are not regulated for chillers
C. 40 CFR 84.106, which covers HFC appliances of 15 lb or more from January 1, 2026
D. 40 CFR 84.106, but only if the chiller serves process loads rather than comfort cooling

### Answer key
**Q24: C** — Correct: 84.106 covers, from January 1, 2026, HFC appliances whose full charge is 15 lb or more, and a chiller is not in the excluded residential and light commercial subsector [VERIFY: cfr40_84_106 ((a)(1), (a)(4))]. Why not the others: A ignores that 82.157 now covers only CFC and HCFC appliances; B overlooks the AIM Act leak-repair rule that took effect in 2026; D limits 84.106 to process refrigeration, when it also covers comfort-cooling appliances such as this chiller, at the 10 percent rate.

<!-- FACT-CHECK: chillers are not in the residential and light commercial AC subsector | hfc_err_fact_sheet_leak_repair_2026 note 3 "chillers ... are covered under their own subsectors" -->
<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q25.** A comfort-cooling chiller holds a full charge of 650 lb of R-123, an HCFC. The facility uses the rolling-average method: pounds added over the past 365 days, divided by the full charge, times 100. Over the past 365 days, 91 lb were added. What is the leak rate?

A. 14 percent
B. 16.3 percent
C. 20 percent
D. 30 percent

### Answer key
**Q25: A** — Correct: 91 / 650 x 100 = 14 percent, which is above the 10 percent comfort-cooling rate, so repair is required [VERIFY: cfr40_82_152 ("Leak rate")]. Why not the others: B divides by the charge left after the loss, since 650 - 91 = 559 and 91 / 559 x 100 = 16.3, instead of by the full charge; C is the commercial-refrigeration trigger rate, not a calculated value; D is the industrial-process trigger rate, also not calculated from these numbers.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q26.** On March 3, refrigerant is added to a 650-lb R-123 comfort-cooling chiller, and the owner's calculation shows it is over its leak rate. No industrial process shutdown is involved. When must the leaks be repaired?

A. Within 10 days of the addition
B. Within 30 days of the next annual inspection
C. Within 30 days of the addition
D. Within 120 days of the addition

### Answer key
**Q26: C** — Correct: the owner must find and repair the leaks within 30 days of the refrigerant addition to an appliance over its rate [VERIFY: cfr40_82_157 ((d))]. Why not the others: A is the follow-up verification-test window, not the repair deadline; B starts the clock from an inspection date instead of from the addition; D is the period allowed only when an industrial process shutdown is needed.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q27.** A low-pressure chiller cooling a pharmaceutical process line holds 700 lb of R-11, a CFC, and is over its leak rate. The repair requires shutting the process down. Without an extension, how long does the owner have to repair the leaks?

A. 30 days
B. 60 days
C. 90 days
D. 120 days

### Answer key
**Q27: D** — Correct: when a repair needs an industrial process shutdown, the 30-day repair period becomes 120 days [VERIFY: cfr40_82_157 ((d))]. Why not the others: A is the standard period without a shutdown; B is a figure that appears nowhere in the repair rule; C is also not a period the rule sets.

<!-- FACT-CHECK: a chiller cooling a pharmaceutical process is industrial process refrigeration | cfr40_82_152 "Industrial process refrigeration" (pharmaceutical named) -->
<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q28.** What leak rate triggers the repair requirement for that pharmaceutical-process chiller holding 700 lb of R-11?

A. 10 percent
B. 15 percent
C. 20 percent
D. 30 percent

### Answer key
**Q28: D** — Correct: industrial process refrigeration has a 30 percent trigger rate under 82.157 [VERIFY: cfr40_82_157 ((c)(2)(ii))]. Why not the others: A is the comfort-cooling rate for building chillers; B mistakes the 15-lb coverage threshold of the HFC rule for a percentage; C is the commercial-refrigeration rate for retail food and cold storage.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q29.** A repaired leak on a 500-lb R-123 chiller passed its initial verification test with no evacuation needed. When must the follow-up verification test be done?

A. Before any refrigerant is added, on the same day as the repair
B. Within 10 days after the initial test succeeds
C. Within 30 days after the initial test succeeds
D. At the chiller's next annual leak inspection

### Answer key
**Q29: B** — Correct: the follow-up verification test is due no later than 10 days after the initial verification test succeeds [VERIFY: cfr40_82_157 ((e)(2))]. Why not the others: A describes the timing of an initial test after an evacuated repair; C stretches the follow-up window to the length of the repair period; D pushes the test out to an inspection schedule that does not govern verification.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q30.** Replacement tubes for a leaking 500-lb R-123 comfort-cooling chiller cannot arrive within the 30-day repair period, and the owner meets the other extension conditions. No industrial process shutdown is involved. What is the outside limit for the repair, counted from the date the chiller went over its leak rate?

A. 180 days
B. 270 days
C. 365 days
D. No limit, as long as the parts are on order

### Answer key
**Q30: A** — Correct: the owner may take up to 30 days after the parts arrive, but no more than 180 days from the date the leak rate was exceeded [VERIFY: cfr40_82_157 ((f)(1)(iii))]. Why not the others: B is the limit only when an industrial process shutdown is required; C borrows the one-year schedule that applies to retrofit or retirement plans; D ignores the cap the rule places on parts-delay extensions.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q31.** The owner of an 800-lb R-11 chiller that is over its leak rate decides to retire it instead of repairing it. When must the retirement plan be created?

A. Before the next refrigerant addition
B. Within 10 days of the decision
C. Within one year of the exceedance
D. Within 30 days of the exceedance

### Answer key
**Q31: D** — Correct: an owner choosing retrofit or retirement over repair has to write the plan within 30 days of the appliance leaking above its rate [VERIFY: cfr40_82_157 ((h)(1))]. Why not the others: A ties the deadline to an event the rule does not use; B borrows the follow-up verification-test window; C is the time allowed to finish the retirement work, not to write the plan.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

**Q32.** A technician adds 40 lb of R-123 to a 500-lb comfort-cooling chiller. Under 40 CFR 82.157, who must calculate the leak rate?

A. The technician, before leaving the site
B. The distributor that sold the refrigerant
C. EPA, using the monthly refrigerant report the technician files
D. The owner or operator, using the technician's service record

### Answer key
**Q32: D** — Correct: the person adding refrigerant gives the owner or operator a service record, and the owner or operator then works out the leak rate after every addition [VERIFY: cfr40_82_157 ((b))]. Why not the others: A shifts an owner duty to the technician, whose part is the documentation; B gives the seller a service duty it does not have; C invents a monthly report to EPA that the rule does not require.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-leak-repair-rules -->

## Inspections, chronic leakers and records (III.2) {#ch11-inspections-records}

**Leak inspections after an exceedance.** Once an appliance goes over its rate, the owner must keep inspecting it on a schedule. [VERIFY: cfr40_82_157 ((g)(1))]

- Commercial refrigeration and industrial process refrigeration with a full charge of **500 lb or more**: an inspection **every three months**, until the owner's leak-rate figures stay below the trigger for four straight quarters.
- Commercial and industrial process appliances below 500 lb, and **comfort cooling and other appliances of any covered size**: an inspection **once per calendar year**, until a full year passes under the rate.

The HFC rule uses the same split, counting from the day a follow-up verification test succeeds. [VERIFY: cfr40_84_106 ((g)(1))] Where an automatic leak detection system watches the appliance continuously and gets an annual audit or calibration, it replaces these inspections for the parts it monitors. [VERIFY: cfr40_82_157 ((g)(4))]

**What may be skipped.** A certified technician inspects every visible and accessible component. The exceptions are components that are insulated, iced over, buried, behind walls or otherwise out of reach; spots that would put the inspector over two meters above a floor or other support; and components that site personnel judge unsafe to inspect. [VERIFY: cfr40_82_157 ((g)(3))]

**Chronically leaking appliances.** If an appliance leaks 125 percent or more of its full charge during one calendar year, the owner owes EPA a report no later than March 1 of the next year, describing the efforts to find and fix the leaks. The threshold is 50 lb or more under 82.157 and 15 lb or more under 84.106. [VERIFY: cfr40_82_157 ((j))] [VERIFY: cfr40_84_106 ((j))] For a chiller with a 400-lb full charge, 400 x 1.25 = 500 lb of leakage in a calendar year makes it a chronic leaker. That can happen: a machine can lose more than its full charge in a year if it is topped off again and again.

**Records.** Leak-repair records (service records, leak inspections, verification tests, plans and extension requests) are kept at least three years. The record of each appliance's full charge, and how it was determined, stays on file until the appliance has been retired for three years. [VERIFY: cfr40_82_157 ((l), (l)(1))] When you do a leak inspection or a verification test, you give the owner documentation of it at the end of the job. [VERIFY: cfr40_82_157 ((l)(3), (l)(5))]

### Practice set: inspections, chronic leakers and records (Q33-Q39)

**Q33.** An office chiller holding 450 lb of R-123 went over the 10 percent rate and was repaired. Under 40 CFR 82.157, how often must it get leak inspections afterward?

A. Every month until the chiller stops needing refrigerant
B. Every three months until four quarters in a row stay under the rate
C. Once per calendar year until a year passes under the rate
D. Not at all, because comfort-cooling chillers are exempt from inspections

### Answer key
**Q33: C** — Correct: comfort-cooling appliances that exceed their rate are inspected yearly until a full year passes below the trigger rate [VERIFY: cfr40_82_157 ((g)(1)(iii))]. Why not the others: A invents a monthly schedule found nowhere in the rule; B is the quarterly schedule for commercial and industrial process appliances of 500 lb or more; D treats comfort cooling as exempt when it is listed in the schedule.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

**Q34.** A process chiller at a chemical plant holds 1,200 lb of R-11, a CFC, and has exceeded its leak rate. How often must leak inspections be done afterward?

A. Once per calendar year until a full year stays under the rate
B. Once every three months until four quarters in a row stay under the rate
C. Once a month for the first year after the repair
D. Once a week until a successful follow-up verification test

### Answer key
**Q34: B** — Correct: industrial process refrigeration with a full charge of 500 lb or more is inspected every three months until four consecutive quarters stay under the rate [VERIFY: cfr40_82_157 ((g)(1)(i))]. Why not the others: A is the annual schedule for smaller commercial and process appliances and for comfort cooling; C invents a monthly schedule; D confuses ongoing inspections with the verification tests that follow a repair.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

**Q35.** A comfort-cooling chiller holds a full charge of 400 lb of R-123. How much leakage in one calendar year would make it a chronically leaking appliance that must be reported to EPA?

A. 120 lb
B. 200 lb
C. 400 lb
D. 500 lb

### Answer key
**Q35: D** — Correct: the report is triggered by losing at least 125 percent of the full charge within one calendar year, and 400 x 1.25 = 500 lb [VERIFY: cfr40_82_157 ((j))]. Why not the others: A applies the 30 percent industrial-process rate to the charge; B is half the charge, a figure the rule does not use; C is 100 percent of the charge, short of the 125 percent threshold.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

**Q36.** During calendar year 2026, a 700-lb R-123 chiller leaked 910 lb of refrigerant, enough to make it a chronic leaker. By when must the owner's report reach EPA?

A. By January 1, 2027
B. Within 30 days of the year's last refrigerant addition
C. By March 1, 2027
D. At the chiller's next annual leak inspection

### Answer key
**Q36: C** — Correct: a chronic-leaker report is due by March 1 of the year after the calendar year in which the leakage occurred [VERIFY: cfr40_82_157 ((j))]. Why not the others: A sets the deadline at the very start of the year, before the stated date; B ties it to a refrigerant addition, which the rule does not use for this report; D links it to the inspection schedule, which is a separate requirement.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

**Q37.** During a required leak inspection of a chiller plant, which part may the technician leave out?

A. The purge unit fittings, since the purge unit vents gas by design
B. A joint that showed no oil stain at last year's inspection
C. The evaporator access flanges, since bolted joints are sealed tight
D. A length of refrigerant line that runs inside a closed wall

### Answer key
**Q37: D** — Correct: the inspection covers every visible and accessible component, and a line hidden behind a wall is one of the out-of-reach locations the rule exempts [VERIFY: cfr40_82_157 ((g)(3))]. Why not the others: A treats the purge unit's fittings as exempt when they are visible, accessible parts of the appliance; B invents an exception based on last year's results; C exempts bolted joints, a common leak point that the rule does not exclude.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

**Q38.** How long must the owner of an R-123 chiller keep the records of its leak inspections and verification tests?

A. One year
B. At least three years
C. Five years
D. Until EPA's next audit of the site

### Answer key
**Q38: B** — Correct: the leak-repair records in 82.157 must be kept at least three years unless the rule says otherwise [VERIFY: cfr40_82_157 ((l))]. Why not the others: A is far shorter than the rule allows; C is a period the rule does not set; D replaces a fixed retention period with an event that may never happen.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

**Q39.** For how long must the owner keep the record of a chiller's full charge and the method used to determine it?

A. Until three years after the chiller is retired
B. Three years from the date the charge was determined
C. Until refrigerant is next added to the chiller
D. Ten years from the date of installation

### Answer key
**Q39: A** — Correct: the full-charge record, including how it was determined, stays on file until three years have passed since the chiller was retired [VERIFY: cfr40_82_157 ((l)(1))]. Why not the others: B applies the general three-year period, which is too short for this record; C would discard the record the very calculation it supports depends on; D invents a period the rule does not use.

<!-- TAG: t3 | OUTLINE: III.2 | TEACH: ch11-inspections-records -->

## Recovering refrigerant from a low-pressure chiller (III.3) {#ch11-recovery}

A chiller can hold hundreds or thousands of pounds of refrigerant, so the order and method of recovery decide whether the job takes hours or days, and whether refrigerant ends up in the cylinder or in the air.

**Liquid first, then vapor.** EPA's Type III topics make two points about recovery: pulling liquid out early makes the job go faster, and vapor still has to be recovered after the liquid is out. [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] Liquid moves many more pounds per minute through a hose than vapor does. Once the liquid is gone, though, the large shells of a chiller are still full of vapor, and at the deep vacuum the rule requires there is still a meaningful amount of refrigerant to pull out. You are not done until the chiller reaches the required evacuation level, including all the liquid. [VERIFY: cfr40_82_156 ((a))]

**Heat the oil before you drain it.** Refrigerant dissolves in compressor oil, and oil can hold a lot of it. EPA requires lowering the pressure before an oil change so most of that refrigerant is recovered rather than lost with the oil. [VERIFY: epa608_service_practices (Changing Refrigerant Oil)] The Type III topics add the practical step: warm the oil to 130 °F before it comes out, so dissolved refrigerant boils out of the oil first. [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] Warm oil holds less refrigerant than cold oil.

**Keep the water moving.** As you pull a chiller's refrigerant down into a deep vacuum, its boiling temperature drops with the pressure. The refrigerant left in the shell keeps boiling and chills the tubes, and the water inside them can freeze. Ice in a tube can split it, and a split tube lets water into the refrigerant circuit. EPA's Type III topics call for circulating the water through the tubes during evacuation, or draining it, to prevent freezing. [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]

**The recovery device's high-pressure cut-out.** A recovery device used on a low-pressure appliance carries a high-pressure cut-out, a safety control that stops the device when the pressure on its discharge side climbs too high, for example because its condenser is not being cooled or the recovery cylinder's valve is shut. EPA lists the cut-out level as a Type III topic. [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] No cached regulation states the setting, so this book prints none; the correct setting is in the recovery-device manufacturer's instructions, and all recovery equipment must be used according to its manufacturer's directions. [VERIFY: cfr40_82_156 ((g))]

**Wait and watch.** Once the chiller is down to the recovery vacuum you need, valve it off and give it several minutes. If the gauge creeps upward, liquid refrigerant is still somewhere in the machine or refrigerant is still coming out of the oil. Resume recovery. [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)]

**Recovery equipment.** Recovery equipment must be certified for the refrigerant and the type of appliance, and a machine certified for low-pressure appliances must be able to reach 25 mm Hg absolute. [VERIFY: cfr40_82_154 ((b)(2))] [VERIFY: cfr40_82_158 (Table 2)] System-dependent equipment, which relies on the appliance's own components, may not be used on an appliance holding more than 15 lb unless it is a pump-out unit permanently attached to that appliance. [VERIFY: cfr40_82_156 ((e))] An owner who services only its own appliances, all fitted with pump-out units, does not have to use certified self-contained recovery equipment on them. [VERIFY: cfr40_82_156 ((f))]

**Where the refrigerant may go.** Clean refrigerant you recover can be charged back into its own chiller, or into other equipment belonging to that owner, with no recycling or reclaiming required. [VERIFY: cfr40_82_156 ((h))] Selling it to a different owner requires reclaim first (Chapter 6).

### Practice set: recovery techniques (Q40-Q51)

**Q40.** A technician starts recovering the charge from a large low-pressure chiller. What should come out first to speed up the job?

A. Vapor from the top of the condenser, to drop the pressure
B. Oil from the compressor sump, to free the dissolved refrigerant
C. Liquid refrigerant, which moves the most pounds per minute
D. Noncondensables, by running the purge unit until it stops

### Answer key
**Q40: C** — Correct: EPA's Type III topics say that pulling liquid early makes recovery faster, because a hose carries far more pounds of liquid than of vapor [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A starts with the slow phase and leaves the bulk of the charge for later; B drains oil before heating it and before lowering the pressure, losing the refrigerant dissolved in it; D runs the purge unit, which removes air during operation and is not a recovery method.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q41.** All the liquid has been recovered from a large low-pressure chiller. Why must the technician keep going and recover vapor?

A. Vapor recovery is a paperwork step with no refrigerant left to gain
B. Leftover vapor would freeze the compressor oil
C. The shells still hold a lot of refrigerant as vapor, and Table 1 must be reached
D. The purge unit cannot be restarted until every trace of vapor is gone

### Answer key
**Q41: C** — Correct: EPA's topics list the need to recover vapor as well as liquid, and the rule requires evacuating the refrigerant to the Table 1 level before the chiller is opened [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] [VERIFY: cfr40_82_156 ((a))]. Why not the others: A ignores the refrigerant left as vapor in the shells; B invents an oil-freezing effect; D ties vapor recovery to the purge unit, which plays no part in it.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q42.** Before draining oil from a low-pressure chiller, to what temperature do EPA's Type III topics say the oil should be heated?

A. 104 °F
B. 130 °F
C. 160 °F
D. 212 °F

### Answer key
**Q42: B** — Correct: EPA's Type III topics say to bring the oil to 130 °F before draining it, so less refrigerant escapes [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A is the temperature at which the pressure classes are rated, not an oil-heating figure; C is a guess above the topic's figure; D is the boiling point of water at sea level, unrelated to the topic.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q43.** Why is the oil in a low-pressure chiller heated before it is drained?

A. Warm oil holds less dissolved refrigerant, so less leaves with the drained oil
B. Hot oil drains faster, which is the sole reason for the step
C. Heating the oil raises the shell pressure high enough for the leak test to begin
D. Heat destroys the refrigerant that is dissolved in the oil

### Answer key
**Q43: A** — Correct: oil can carry a lot of dissolved refrigerant, and heating it drives that refrigerant out before the oil leaves the machine, which is the point of the 130 °F topic [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)] [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]. Why not the others: B gives a convenience as the purpose, missing the refrigerant-release reason; C confuses oil heating with pressurizing the shell; D claims heat destroys refrigerant, when it only drives it out of the oil.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q44.** A technician is evacuating the refrigerant from a low-pressure chiller. What should be done with the water in the chiller's tubes?

A. Leave it standing and drain it once evacuation is finished
B. Close the water valves so the water stays still in the tubes
C. Keep it circulating, or drain it, so it cannot freeze
D. Add antifreeze to the refrigerant side to protect the tubes

### Answer key
**Q44: C** — Correct: EPA's Type III topics call for circulating or removing the water during refrigerant evacuation to prevent freezing [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A leaves still water in tubes that the boiling refrigerant is chilling; B does the same thing by closing the valves; D puts a foreign substance into the refrigerant circuit, contaminating the charge.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q45.** Why can the water in a chiller's tubes freeze while the refrigerant is being recovered?

A. Lower pressure lowers the boiling temperature, so the refrigerant chills the tubes
B. The recovery machine sends cold liquid refrigerant back into the water side of the tubes
C. Nitrogen expanding inside the shell cools the tubes
D. The purge unit draws cold outdoor air across the tubes

### Answer key
**Q45: A** — Correct: as the shell pressure drops, the remaining refrigerant boils at ever lower temperatures and pulls heat from the tubes, which is why EPA's topics call for keeping the water moving during evacuation [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: B has the recovery machine pumping into the water circuit, which it is not connected to; C brings in nitrogen, which is not part of recovery; D gives the purge unit a role in cooling the tubes that it does not have.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q46.** A recovery device used on a low-pressure chiller has a high-pressure cut-out. What does that control do?

A. Opens the chiller's rupture disc if recovery runs too slowly
B. Starts the purge unit when noncondensables build up
C. Switches the device from liquid to vapor recovery on its own
D. Stops the device when its discharge pressure climbs too high

### Answer key
**Q46: D** — Correct: the cut-out is a safety control that shuts the recovery device down on excessive discharge pressure, and EPA lists the cut-out on recovery devices for low-pressure appliances as a Type III topic [VERIFY: epa608_test_topics (Type 3, Recovery Techniques)]. Why not the others: A would deliberately release the charge; B confuses the recovery device with the chiller's purge unit; C describes a change of recovery phase, which the technician controls.

<!-- FACT-CHECK: high-pressure cut-out function described as a shutdown on excessive discharge pressure; setting not printed (GAP) | epa608_test_topics Type 3 "High-pressure cut-out level of recovery devices"; tools/refcache/GAPS.md -->
<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q47.** Where does a technician find the correct high-pressure cut-out setting for a recovery device used on low-pressure appliances?

A. In the recovery-device manufacturer's instructions
B. In Table 1 of 40 CFR 82.156
C. In the chiller's leak-inspection records
D. On the shipping label of the recovery cylinder in use

### Answer key
**Q47: A** — Correct: recovery equipment must be used according to its manufacturer's directions, and no cached regulation sets the cut-out value, so the setting comes from the device's maker [VERIFY: cfr40_82_156 ((g))]. Why not the others: B gives evacuation levels for appliances, not settings for recovery devices; C records leaks found on the chiller, not equipment settings; D identifies the cylinder's contents for shipping.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q48.** A low-pressure chiller has been pulled down to its recovery vacuum, then valved off. After several minutes the pressure has risen. What does this show?

A. Recovery is finished and the chiller may be opened
B. The vacuum gauge is out of calibration and should be replaced
C. Nitrogen has leaked into the chiller from the test rig
D. Liquid refrigerant, or refrigerant in the oil, is still boiling off

### Answer key
**Q48: D** — Correct: EPA's topics call for a short wait once the recovery vacuum is reached, because a pressure rise means liquid refrigerant remains somewhere in the machine or is still leaving the oil [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)]. Why not the others: A opens a chiller that has not held the required level; B blames the gauge for a rise the topic explains by trapped refrigerant; C assumes a nitrogen source that is not connected during recovery.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q49.** Can a technician recover the charge of a 300-lb R-123 chiller using system-dependent recovery equipment?

A. Yes, system-dependent devices are allowed on any low-pressure chiller
B. Not unless the device is a permanently attached pump-out unit on that chiller
C. Yes, as long as the chiller's own compressor still runs
D. Yes, provided the device is certified to reach 25 mm Hg absolute

### Answer key
**Q49: B** — Correct: above 15 lb of charge, system-dependent equipment is off limits except as a pump-out unit fixed permanently to the appliance [VERIFY: cfr40_82_156 ((e))]. Why not the others: A ignores the 15-lb limit; C makes the chiller's compressor the test, which the rule does not do; D swaps in an evacuation level for the attachment condition the rule actually sets.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q50.** A hospital's own maintenance staff service only the hospital's chillers, and every chiller has a pump-out unit. What does 40 CFR 82.156(f) let them skip?

A. Technician certification for the staff doing the chiller work
B. Leak-rate calculations after each refrigerant addition to a chiller
C. Using certified self-contained recovery equipment on those chillers
D. Records of refrigerant added to the chillers

### Answer key
**Q50: C** — Correct: owners servicing or disposing of their own appliances, all fitted with pump-out units, need not use certified self-contained recovery equipment [VERIFY: cfr40_82_156 ((f))]. Why not the others: A stretches the exemption to certification, which still applies to anyone opening a low-pressure appliance; B removes an owner duty under the leak-repair rule that the exemption does not touch; D drops service records that the leak-repair rule still requires.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

**Q51.** R-123 recovered from a chiller during a tube repair is clean. What may the technician do with it?

A. Sell it to another contractor without processing
B. Send it out for destruction, since recovered refrigerant cannot be reused
C. Return it to the chiller only after a certified reclaimer processes it
D. Charge it back into the same chiller, or another one the same owner has

### Answer key
**Q51: D** — Correct: clean recovered refrigerant may be charged back into its own chiller, or into other equipment that owner has, with no recycling or reclaiming [VERIFY: cfr40_82_156 ((h))]. Why not the others: A transfers used refrigerant to a new owner without the reclaim the sales rule requires; B invents a ban on reuse; C adds a reclaim step the rule does not require for the same owner's equipment.

<!-- TAG: t3 | OUTLINE: III.3 | TEACH: ch11-recovery -->

## Evacuation levels and repair types (III.5) {#ch11-evacuation-repairs}

**The required level.** Before opening a low-pressure appliance for service, or disposing of it, pull every bit of refrigerant, liquid and vapor, down to the Table 1 level using certified recovery equipment, and confirm the level on a gauge before you break into the chiller. If the section you are working on can be valved off with its refrigerant held in a system receiver, that section alone may be evacuated. [VERIFY: cfr40_82_156 ((a))]

For low-pressure appliances, Table 1 sets one level: **25 mm Hg absolute**. It is the same for recovery equipment made before November 15, 1993 and for equipment made on or after that date, and it does not change with the size of the charge. [VERIFY: cfr40_82_156 ((a) Table 1)] EPA's topic list still asks about disposal, major and non-major repairs, leaky and non-leaky appliances, the 200-lb split and the 1993 equipment date for low-pressure appliances. Under the current table, the answer for a full evacuation is 25 mm Hg absolute in every one of those cases. [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)] Older study materials may show other values; teach yourself the current table.

**Absolute versus vacuum.** The other rows of Table 1 measure inches of mercury below atmospheric pressure, with 29.9 in Hg taken as a standard atmosphere. The low-pressure row is in millimeters of mercury **absolute**, counted up from a perfect vacuum. A reading of 25 mm Hg absolute is very close to a perfect vacuum, deeper than any other row of the table.

**Major and non-major repairs.** A repair is major when the evaporator, condenser, compressor or an auxiliary heat-exchange coil comes out of the appliance, or when the work uncovers a flow-area opening larger than 4 square inches for longer than 15 minutes. [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")] Anything less is non-major. Retubing a condenser in place, for example, is judged by the opening it leaves and for how long.

**Non-major repairs on low-pressure appliances.** When the work is non-major and the chiller is not going to be opened to the air afterward for evacuation, you do not have to pull it down to 25 mm Hg absolute. Instead you **raise** its internal pressure, but not above 0 psig, before you open it, so that air does not rush in and refrigerant does not rush out. Where the part cannot be isolated, cover the openings. [VERIFY: cfr40_82_156 ((a)(1)(ii))] How you raise the pressure depends on the refrigerant's boiling point at standard atmospheric pressure (29.9 in Hg):

- **Boiling point at or below 85 °F:** you may not use methods that need purging afterward, such as nitrogen. Use heat: controlled hot water or a built-in heating or pressurization device.
- **Boiling point above 85 °F:** use heat to raise the pressure as far as it will go, and only then use nitrogen to finish the job up to atmospheric pressure.

[VERIFY: cfr40_82_156 ((a)(1)(ii))] EPA's service-practice page puts the practical result simply: methods that need later purging, such as nitrogen, are not used on low-pressure appliances except those that contain R-113. [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)] EPA's Type III topics name controlled hot water and a system heating or pressurization device as the allowed ways to pressurize for a non-major repair. [VERIFY: epa608_test_topics (Type 3, Recovery Requirements)]

**Oil changes.** For an oil change, the chiller (or the system receiver the oil has been drained into) must be at no higher than 5 psig, reached by evacuating or pressurizing, before it is opened. [VERIFY: cfr40_82_156 ((a)(1)(iii))]

**Leaky chillers.** If leaks make the Table 1 level impossible to reach, or reaching it would badly contaminate the refrigerant you are recovering (by pulling air in through the leak), valve the leaking section off from the rest wherever possible. The sound sections still go down to Table 1. The leaking section goes as deep as it can without heavily contaminating the recovered refrigerant, and in no case may it be left above 0 psig. [VERIFY: cfr40_82_156 ((a)(2))]

**Disposal.** Chillers are usually dismantled where they stand, and equipment dismantled on site must have its refrigerant recovered under the same evacuation requirements that apply to service before it is taken apart. [VERIFY: epa608_safe_disposal (Disposal of Equipment Dismantled On-site)] For a low-pressure chiller that means 25 mm Hg absolute.

### Practice set: evacuation levels and repair types (Q52-Q64)

**Q52.** A low-pressure chiller needs a new compressor, and the job will use a recovery machine made in 2020. To what level must the refrigerant be evacuated before the chiller is opened?

A. 4 mm Hg absolute
B. 10 mm Hg absolute
C. 15 mm Hg absolute
D. 25 mm Hg absolute

### Answer key
**Q52: D** — Correct: Table 1 sets 25 mm Hg absolute for low-pressure appliances [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A takes the pre-1993 figure for other appliance classes, which is in inches of vacuum, and gives it the wrong unit; B does the same with the post-1993 figure for medium-pressure appliances under 200 lb; C does the same with the figure for medium-pressure appliances of 200 lb or more.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q53.** The same compressor job is done on a low-pressure chiller, but the recovery machine was built in 1991. What evacuation level applies?

A. The same 25 mm Hg absolute
B. 4 in Hg vacuum, the older column for other classes
C. 10 in Hg vacuum, the newer column for other classes
D. Zero psig, since the equipment predates 1993

### Answer key
**Q53: A** — Correct: for low-pressure appliances Table 1 gives 25 mm Hg absolute in both the pre-1993 and the post-1993 equipment columns [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: B applies a figure from the rows for other pressure classes; C applies another of those rows' figures, and from the wrong column besides; D is the limit for non-major repairs and leaking components, not for equipment age.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q54.** Does Table 1 set a different evacuation level for a low-pressure chiller holding 1,500 lb than for one holding 150 lb?

A. Yes, 25 mm Hg absolute below 200 lb and a deeper level at 200 lb or more
B. Yes, the larger chiller needs 15 in Hg vacuum like a medium-pressure appliance
C. Yes, a chiller of 200 lb or more needs to reach only 0 psig
D. No, both chillers use the same 25 mm Hg absolute

### Answer key
**Q54: D** — Correct: the low-pressure row of Table 1 has no 200-lb split; every low-pressure appliance uses 25 mm Hg absolute [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A invents a size split that the low-pressure row does not have; B borrows the medium-pressure figure for 200 lb or more; C turns the non-major-repair limit into a rule based on charge size.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q55.** The low-pressure row of Table 1 is written in "mm Hg absolute." What does that unit measure?

A. Pressure counted up from a perfect vacuum
B. Vacuum counted down from 29.9 in Hg
C. Pressure above the surrounding atmosphere
D. Pressure measured from the chiller's normal operating level

### Answer key
**Q55: A** — Correct: an absolute reading starts from zero pressure, a perfect vacuum, unlike the other Table 1 rows, which count inches of vacuum down from a standard atmosphere of 29.9 in Hg [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: B describes the inches-of-vacuum scale used in the other rows; C describes gauge pressure, such as psig; D invents a reference point no pressure scale uses.

<!-- FACT-CHECK: "absolute" pressure is measured from a perfect vacuum (definition of the unit) | cfr40_82_156 Table 1 heading: other rows in inches of Hg vacuum, low-pressure row "25 mm Hg absolute" -->
<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q56.** Which job on a low-pressure chiller counts as a major repair?

A. Tightening a leaking flange bolt with the shell closed
B. Uncovering a 3-square-inch opening for 40 minutes
C. Removing and replacing the compressor
D. Uncovering a 6-square-inch opening for 10 minutes

### Answer key
**Q56: C** — Correct: removing the compressor, condenser, evaporator or an auxiliary heat-exchange coil is a major repair by definition [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]. Why not the others: A opens nothing; B uncovers less than the more-than-4-square-inch flow area the definition requires, however long it stays open; D is large enough but stays open less than the more-than-15-minute period.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q57.** An R-123 chiller needs a repair that is not major, and no evacuation of the chiller is planned once the repair is finished. How must the chiller be prepared before it is opened?

A. Evacuated to 25 mm Hg absolute
B. Pressurized to no higher than 0 psig
C. Pressurized above atmospheric pressure
D. Evacuated to no higher than 5 psig

### Answer key
**Q57: B** — Correct: for a non-major repair that is not followed by evacuation to the atmosphere, a low-pressure appliance has its pressure raised to 0 psig at most before it is opened [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A is the full Table 1 level, which this exception does not require; C goes above atmospheric pressure, past the 0 psig ceiling the rule sets, which would push refrigerant out of the opening; D is the limit for oil changes, not for non-major repairs.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q58.** A technician must bring an R-11 chiller up to 0 psig for a non-major repair. Which method may **NOT** be used?

A. Warming the shell with controlled hot water
B. Adding nitrogen to bring it up to atmospheric pressure
C. Running the chiller's built-in pressurization device
D. Combining controlled hot water with the built-in device

### Answer key
**Q58: B** — Correct: methods that need later purging, such as nitrogen, are not allowed on low-pressure appliances except those containing R-113, so nitrogen is off the table for an R-11 chiller [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)] [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A is one of the heat methods EPA names for this job; C is the other named method; D simply uses both allowed heat methods together.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q59.** According to EPA's service-practice page, which low-pressure refrigerant is the exception for which nitrogen may be used, after heat, to pressurize the appliance for a non-major repair?

A. R-123
B. R-245fa
C. R-113
D. R-134a

### Answer key
**Q59: C** — Correct: EPA's page says methods needing later purging, such as nitrogen, are not used on low-pressure appliances except those that contain R-113 [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)]. Why not the others: A is a low-pressure refrigerant that EPA's page does not exempt; B is also not named as an exception; D is a medium-pressure refrigerant, so this low-pressure rule never applies to it.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q60.** Under 40 CFR 82.156, what decides whether nitrogen may follow heat when a low-pressure appliance is pressurized for a non-major repair?

A. Whether the appliance's full charge is 200 lb or more
B. Whether its boiling point at standard atmospheric pressure is above 85 °F
C. Whether the recovery machine predates November 15, 1993
D. Whether the appliance serves comfort cooling or a process

### Answer key
**Q60: B** — Correct: the rule splits low-pressure refrigerants by boiling point at standard atmospheric pressure, barring nitrogen for those boiling at or below 85 °F and allowing it after heat for those boiling above 85 °F [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A brings in the 200-lb split from other rows of Table 1; C brings in the equipment date that splits Table 1's columns; D brings in the leak-rate categories, which have nothing to do with pressurizing.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q61.** For an appliance whose refrigerant boils above 85 °F, how far may nitrogen raise the pressure after heat has done what it can?

A. Up to the manufacturer's maximum leak-test pressure
B. Up to atmospheric pressure
C. Up to 5 psig
D. Up to the rupture disc's rating

### Answer key
**Q61: B** — Correct: heat goes as far as it can, and nitrogen may then raise the pressure from that point up to atmospheric pressure [VERIFY: cfr40_82_156 ((a)(1)(ii))]. Why not the others: A mixes a leak-test limit into a rule that stops at atmospheric pressure; C is the oil-change limit; D would invite the very release the rupture disc is there to relieve.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q62.** A technician is changing the oil on a low-pressure chiller. What pressure limit applies to the chiller, or to the system receiver holding the drained oil, before it is opened?

A. No higher than 5 psig
B. No higher than 25 mm Hg absolute
C. At or below 10 psig
D. At or below 15 psig

### Answer key
**Q62: A** — Correct: for an oil change the appliance, or the receiver the oil was drained into, must be evacuated or pressurized to no higher than 5 psig before opening [VERIFY: cfr40_82_156 ((a)(1)(iii))]. Why not the others: B is the full Table 1 level, deeper than the oil-change exception requires; C is a value the oil-change rule does not use; D is also not in the rule.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q63.** A low-pressure chiller has a leak so large that pulling it down to 25 mm Hg absolute would draw in enough air to badly contaminate the recovered refrigerant. What does the rule require?

A. Open it at whatever pressure it is at, since Table 1 cannot be reached anyway
B. Recover the liquid, then vent the remaining vapor through the leak
C. Pressurize the entire chiller with nitrogen first, then push the refrigerant out through the leak
D. Isolate the leak, bring sound parts to Table 1 and the leaking part as low as practical

### Answer key
**Q63: D** — Correct: leaking parts are isolated where possible, non-leaking parts go to Table 1, and leaking parts go as deep as they can without heavy contamination, and not above 0 psig [VERIFY: cfr40_82_156 ((a)(2))]. Why not the others: A drops the 0 psig ceiling the rule keeps; B is a knowing release of refrigerant; C adds a noncondensable and is not the procedure the rule sets.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

**Q64.** A low-pressure chiller is being scrapped and cut apart where it stands. What must happen to its refrigerant before it is dismantled?

A. Recovery to the Table 1 level of 25 mm Hg absolute, as for service
B. Recovery of at least 80 percent of the refrigerant charge before cutting
C. Evacuation to 4 in Hg vacuum
D. Nothing; the scrap yard is responsible for recovery

### Answer key
**Q64: A** — Correct: equipment dismantled on site must have its refrigerant recovered under the servicing requirements, and for a low-pressure appliance that is the Table 1 level of 25 mm Hg absolute [VERIFY: epa608_safe_disposal (Disposal of Equipment Dismantled On-site)] [VERIFY: cfr40_82_156 ((a))]. Why not the others: B is a small-appliance recovery percentage; C is the small-appliance evacuation alternative; D applies the final-processor rule for items that reach the waste stream with their charge intact.

<!-- TAG: t3 | OUTLINE: III.5 | TEACH: ch11-evacuation-repairs -->

## Recharging a low-pressure chiller (III.4) {#ch11-recharging}

After a repair and evacuation, the chiller sits at a deep vacuum with its tubes full of water. How you bring refrigerant back in matters as much as how you took it out.

**Vapor first, then liquid.** EPA's Type III topics call for introducing vapor before liquid, to keep the water in the tubes from freezing. [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)] Liquid refrigerant let into a shell at deep vacuum flashes into vapor, and its temperature plunges to the saturation temperature for that very low pressure, far below the point where water freezes. The tubes next to it chill, the water in them can freeze, and ice can split a tube. Charging vapor first raises the pressure in the shell. Once vapor has raised the pressure enough that the water in the tubes can no longer freeze (the refrigerant's P-T chart and the manufacturer's instructions tell you when), liquid can follow. Most manufacturers also want water flowing through the tubes while you charge; follow their instructions.

**Charge through the evaporator charging valve.** EPA's topics say centrifugal chillers are charged through the evaporator charging valve. [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)] Use the connection the manufacturer provides for charging rather than a purge, relief or service fitting.

**Verification first, when the repair needed an evacuation.** If a leak repair required evacuating the chiller or a part of it, the initial verification test has to be done before any refrigerant is added back. [VERIFY: cfr40_82_157 ((e)(1)(ii))] Charging a chiller and then discovering the repair failed would mean recovering the charge all over again.

**Document what you add.** When you finish adding refrigerant, give the owner or operator a record of the job, including how much refrigerant went in and which type, so the owner can calculate the leak rate. [VERIFY: cfr40_82_157 ((b), (l)(2))]

### Practice set: recharging (Q65-Q71)

**Q65.** A technician is about to recharge an evacuated low-pressure chiller. What should go in first?

A. Refrigerant vapor
B. Liquid refrigerant through the condenser
C. Nitrogen, to break the vacuum
D. Oil, to coat the tubes

### Answer key
**Q65: A** — Correct: EPA's Type III topics call for introducing vapor before liquid when recharging [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: B starts with the liquid that flashes and freezes water in the tubes; C adds a noncondensable that would have to be purged out with refrigerant; D has nothing to do with breaking the vacuum and does not belong in the tubes.

<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

**Q66.** Why is vapor charged before liquid on an evacuated low-pressure chiller?

A. Vapor costs less per pound than liquid refrigerant
B. Liquid would overload the purge unit with refrigerant
C. Liquid flashing at deep vacuum would chill the tubes and freeze the water in them
D. Vapor carries less oil into the machine than liquid

### Answer key
**Q66: C** — Correct: liquid entering a shell at deep vacuum flashes and drops to a very low temperature, and the topic's stated reason for vapor first is to prevent freezing of the water in the tubes [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A gives a cost reason that does not exist; B blames the purge unit, which handles air, not liquid charging; D gives an oil-carryover reason that is not the topic's reason, which is freezing.

<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

**Q67.** Through which connection do EPA's Type III topics say a centrifugal chiller is charged?

A. The purge unit's discharge port
B. The condenser's pressure-relief connection
C. The compressor's suction flange
D. The evaporator charging valve

### Answer key
**Q67: D** — Correct: EPA's topics state that centrifugal chillers are charged through the evaporator charging valve [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A is where the purge unit releases air, not a charging point; B is a relief connection, which must never be used for charging; C is not a charging connection, and opening a compressor flange is a repair, not a charge.

<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

**Q68.** During recharging, when may the technician switch from vapor to liquid?

A. As soon as the vacuum gauge needle starts to move
B. Once the pressure is high enough that the water in the tubes cannot freeze
C. After the entire charge has gone in as vapor
D. When the purge unit starts its first cycle after the chiller restarts

### Answer key
**Q68: B** — Correct: vapor is charged first to keep water in the tubes from freezing, so liquid can follow once vapor has raised the shell pressure enough that the water in the tubes can no longer freeze [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A switches while the shell is still at deep vacuum, where liquid would flash and freeze the water; C charges the whole load as vapor, which is slow and unnecessary; D ties the switch to the purge unit, which has nothing to do with freezing.

<!-- FACT-CHECK: switch to liquid once shell pressure is high enough that the tube water cannot freeze (no temperature figure printed; reasoning from the vapor-first topic) | epa608_test_topics Type 3 Recharging Techniques, vapor-before-liquid topic -->
<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

**Q69.** While a low-pressure chiller is being recharged, what should be happening with the water in its tubes, unless the manufacturer says otherwise?

A. The tubes should be drained and left open to the air
B. The water valves should be shut so the tubes stay full and still
C. The water should be heated above 130 °F before charging starts
D. The water should be circulating through the tubes so it cannot freeze

### Answer key
**Q69: D** — Correct: moving water is much harder to freeze, the same reason EPA's topics give for circulating water during evacuation, and freezing is the hazard the vapor-first charging topic guards against [VERIFY: epa608_test_topics (Type 3, Recharging Techniques)]. Why not the others: A exposes the water side to air for no reason and does nothing for the refrigerant side; B leaves still water next to the coldest part of the shell; C borrows the oil-heating figure, which has nothing to do with chilled water.

<!-- FACT-CHECK: water circulating during charging; hedged in print as "Most manufacturers ... follow their instructions" | epa608_test_topics Type 3 Recovery Techniques "circulate or remove water ... to prevent freezing"; Recharging "vapor before liquid to prevent freezing" -->
<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

**Q70.** A technician adds 60 lb of R-123 to a 600-lb comfort-cooling chiller. Under 40 CFR 82.157, what must the technician give the owner when the job is done?

A. A copy of the technician's certification card, and nothing else
B. A service record showing how much refrigerant was added and which type
C. A leak-rate calculation signed by an EPA employee
D. A retrofit plan for converting the chiller

### Answer key
**Q70: B** — Correct: anyone who adds refrigerant must give the owner or operator documentation of the service, including how much refrigerant, and of what type, went in [VERIFY: cfr40_82_157 ((b), (l)(2))]. Why not the others: A omits the service record the rule requires; C makes EPA sign a calculation that is the owner's duty; D is a document only an owner choosing to retrofit or retire must prepare.

<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

**Q71.** A leak on a 700-lb R-123 chiller was repaired after evacuating the shell. When must the initial verification test be done?

A. Before any refrigerant is charged back in
B. After the full charge has been restored
C. Within 10 days after recharging
D. At the next annual leak inspection

### Answer key
**Q71: A** — Correct: when a repair required evacuating the appliance or part of it, the initial verification test must be done before refrigerant is added [VERIFY: cfr40_82_157 ((e)(1)(ii))]. Why not the others: B charges first and tests later, the reverse of the rule; C borrows the follow-up test window; D pushes the test to an inspection schedule that does not govern verification.

<!-- TAG: t3 | OUTLINE: III.4 | TEACH: ch11-recharging -->

## Equipment-room safety (III.7) {#ch11-equipment-room-safety}

Low-pressure chillers usually sit in enclosed equipment rooms, and a large charge released into a closed room is a serious hazard. EPA's refrigerant-safety page groups the risks as toxicity, flammability, asphyxiation and physical hazards. [VERIFY: snap_refrigerant_safety (opening paragraph)] EPA's Core topics list the exposure risks a technician must know: oxygen deprivation, cardiac effects, frostbite and long-term hazards. [VERIFY: epa608_test_topics (Core, Safety)]

**ASHRAE Standard 15 sensors.** ASHRAE Standard 15 sets safety requirements for equipment rooms. This book names the standard but does not quote it. EPA's Type III topics describe two requirements under it: an oxygen deprivation sensor in the equipment room whatever the refrigerant, and a refrigerant sensor in the equipment room for R-123. [VERIFY: epa608_test_topics (Type 3, Safety)] A large leak can push breathable air out of a closed room, and a person can be overcome without noticing; that is the job of the oxygen sensor. The R-123 refrigerant sensor watches for the refrigerant itself.

**Personal protective equipment.** EPA's Core topics name gloves and goggles for refrigerant work, and self-contained breathing apparatus (SCBA) when conditions are extreme, such as entering a room flooded with refrigerant vapor. [VERIFY: epa608_test_topics (Core, Safety)] Your employer must assess the hazards and supply the PPE the job needs, including eye and face protection and hand protection. [VERIFY: cfr29_1910_132 ((a), (d))] Liquid refrigerant on skin causes frostbite; inhaling high concentrations of vapor can affect the heart.

**Pressurizing safely.** Use nitrogen through a regulator with a relief valve, never oxygen or compressed air (see the leak-testing section). [VERIFY: epa608_test_topics (Core, Safety)] Oxygen in contact with oil under pressure can ignite or explode.

**The rupture disc.** A low-pressure chiller's shell is protected by a rupture disc, a relief device that bursts and vents when the pressure inside rises past its rating, so the vessel itself does not fail. Its rating is set by the chiller's manufacturer; no cached regulation states it, so this book prints none. Keep every pressurizing job, whether hot water, a pressurization device or nitrogen, below that rating and within the manufacturer's limits.

### Practice set: equipment-room safety (Q72-Q80)

**Q72.** According to EPA's Type III topics on ASHRAE Standard 15, which sensor does a chiller equipment room need whatever refrigerant the chiller uses?

A. A refrigerant-specific sensor tuned to R-123
B. An oxygen deprivation sensor
C. A carbon monoxide sensor
D. A smoke detector wired to the purge unit

### Answer key
**Q72: B** — Correct: EPA's Type III safety topics describe an oxygen deprivation sensor in the equipment room for every refrigerant under ASHRAE Standard 15 [VERIFY: epa608_test_topics (Type 3, Safety)]. Why not the others: A is the added sensor the topics tie to R-123 specifically; C watches for a combustion gas, not the refrigerant hazard the topic names; D has nothing to do with the purge unit or the refrigerant.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q73.** Which refrigerant do EPA's Type III topics tie to an equipment-room refrigerant sensor under ASHRAE Standard 15?

A. R-134a
B. R-123
C. R-245fa
D. R-113

### Answer key
**Q73: B** — Correct: the Type III topics list a refrigerant sensor in the equipment room, under ASHRAE Standard 15, when the chiller uses R-123 [VERIFY: epa608_test_topics (Type 3, Safety)]. Why not the others: A is a medium-pressure refrigerant outside the Type III list; C is a low-pressure refrigerant the topic does not name; D is also a low-pressure refrigerant the topic does not name.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q74.** Why does a chiller equipment room need an oxygen deprivation sensor?

A. Refrigerant vapor raises oxygen levels and creates a fire risk
B. The sensor doubles as the chiller's leak-rate calculator
C. The sensor controls when the purge unit runs
D. A large leak can displace breathable air in the room

### Answer key
**Q74: D** — Correct: refrigerant released into a closed room displaces air, and oxygen deprivation is one of the exposure risks EPA lists, which is why the topics call for an oxygen deprivation sensor with all refrigerants [VERIFY: epa608_test_topics (Core, Safety)] [VERIFY: snap_refrigerant_safety (opening paragraph)]. Why not the others: A has the effect backward, since a leak lowers oxygen; B gives a safety sensor a recordkeeping job the owner does by calculation; C confuses a room sensor with the chiller's own controls.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q75.** A technician will connect hoses and drain oil on a low-pressure chiller. Which PPE do EPA's Core safety topics name for routine work like this?

A. A disposable particle dust mask
B. Self-contained breathing apparatus at every hose connection
C. Safety shoes and a hard hat
D. Gloves and goggles

### Answer key
**Q75: D** — Correct: EPA's Core safety topics list gloves and goggles, and SCBA in extreme cases, as personal protective equipment [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A filters particles and does nothing against liquid spray or refrigerant vapor; B is the equipment the topics reserve for extreme cases, not routine hose work; C protects head and feet from falling objects, not hands and eyes from liquid refrigerant.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q76.** A large R-123 release has filled a closed equipment room with vapor. For extreme cases like this, which protection do EPA's Core safety topics name?

A. Self-contained breathing apparatus
B. A disposable dust mask rated for particles
C. Safety glasses
D. A face shield

### Answer key
**Q76: A** — Correct: EPA's Core safety topics name self-contained breathing apparatus for extreme cases, and a room full of refrigerant vapor is one [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B filters particles and supplies no breathable air; C protects only the eyes; D protects the face from splashes, not the lungs from an oxygen-poor atmosphere.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q77.** What is the job of the rupture disc on a low-pressure chiller?

A. To relieve pressure that rises past its rating so the shell does not fail
B. To remove air and other noncondensables from the condenser during normal operation
C. To serve as the connection for charging refrigerant
D. To hold the evaporator in a vacuum while the chiller runs

### Answer key
**Q77: A** — Correct: a rupture disc is a pressure-relief device that bursts when internal pressure passes its rating, protecting the vessel, which is why leak tests stay within the manufacturer's maximum test pressure, a Type III topic [VERIFY: epa608_test_topics (Type 3, Leak Detection)]. Why not the others: B is the purge unit's job; C is the evaporator charging valve's role; D credits a relief device with setting the operating pressure, which the refrigerant's P-T relationship does.

<!-- FACT-CHECK: rupture disc function (bursts above its rating, protects the shell); no rating printed (GAP) | tools/refcache/GAPS.md "Rupture-disc pressure on low-pressure chillers"; KEY-FACTS section 8 -->
<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q78.** Liquid refrigerant spurts from a charging hose onto a technician's bare hand. Which of the exposure risks EPA lists does this create?

A. Oxygen deprivation
B. Frostbite
C. Long-term ozone effects
D. Hearing damage

### Answer key
**Q78: B** — Correct: liquid refrigerant flashing on skin freezes it, and frostbite is one of the exposure risks EPA's Core safety topics name [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A comes from vapor displacing air in a closed space, not from a splash on the hand; C is an environmental effect, not an injury to the technician; D is not a refrigerant exposure risk.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q79.** Why must oxygen never be used to pressurize a chiller for a leak test?

A. Oxygen in contact with oil under pressure can ignite or explode
B. Oxygen reacts with nitrogen left in the shell to form acids
C. Oxygen would trip the room's oxygen deprivation sensor
D. Oxygen cannot be detected by any leak detector

### Answer key
**Q79: A** — Correct: EPA's Core safety topics call for nitrogen and rule out oxygen and compressed air when leak testing, and the reason is the fire and explosion hazard of oxygen with oil under pressure [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B invents a chemical reaction; C names a sensor that responds to low oxygen, not to a gas inside the chiller; D gives a detection problem as the reason, when the real issue is safety.

<!-- FACT-CHECK: oxygen with compressor oil under pressure is an explosion hazard (reason behind the nitrogen-not-oxygen topic) | epa608_test_topics Core Safety, nitrogen-not-oxygen topic -->
<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->

**Q80.** A contractor sends a technician to drain oil from a chiller in a hospital equipment room. Under OSHA's general PPE rule, who must assess the hazards and select the protective equipment the technician uses?

A. The technician, choosing on the day whatever seems right for the task
B. The chiller's manufacturer, through the list in its service manual
C. The technician's employer, through a workplace hazard assessment
D. The certifying program that issued the technician's 608 card

### Answer key
**Q80: C** — Correct: OSHA's general PPE rule makes the employer assess the workplace for hazards and then select PPE that fits and protects each affected worker [VERIFY: cfr29_1910_132 ((d)(1))]. Why not the others: A leaves the choice to the worker, when the rule puts the assessment and selection on the employer; B treats a manual as the decision, when service instructions can inform the employer's choice but do not replace its assessment; D gives a job-site safety duty to the program that only tests and certifies technicians.

<!-- TAG: t3 | OUTLINE: III.7 | TEACH: ch11-equipment-room-safety -->
