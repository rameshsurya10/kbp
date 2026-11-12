# Chapter 5: The Refrigeration Cycle, Pressure-Temperature, Gauges and Leak Detection

<!-- drafting-notes: core, 30 items, outline C.5 only (six teaching sections, all C.5). Figures F3 (cycle) and F4 (manifold gauges) are drawn and placed at the end of the cycle and manifold-gauge sections. Leak-repair items name the refrigerant class and full charge so only one rule fits (40 CFR 82.157 = CFC/HCFC, 50 lb and up; 40 CFR 84.106 = HFC or substitute with GWP above 53, 15 lb and up, from January 1, 2026). General refrigeration physics (what each component does, superheat, subcooling, gauge construction) has no tier-1 text in the cache: those statements carry FACT-CHECK comments and sit in the SME ledger for the recommended technician review. -->

Every service call starts the same way: you connect a set of gauges, read two pressures and decide what the system is telling you. To do that you need a clear picture of where the refrigerant is a liquid, where it is a vapor, which parts run at high pressure and which at low pressure, and why the numbers on your gauges move with temperature. This chapter builds that picture, then turns to finding leaks: the tools that locate them, the safe way to pressure-test a system, and how an owner measures whether a system is leaking too fast under the federal leak-repair rules.

## How the refrigeration cycle moves heat (C.5) {#ch05-refrigeration-cycle}

An air conditioner or refrigerator does not make cold. It picks heat up in one place and carries it somewhere else, using a closed loop of refrigerant to shuttle that heat between the two halves of the system. [VERIFY: hfc_frequent_questions (What are the main parts of a system?)] Nearly all the stationary equipment you will service does this with a vapor-compression cycle, whether the job is cooling a room, a display case or a warehouse. [VERIFY: snap_refrigeration_ac (End-uses, intro paragraph)] The regulation's own list of parts in a refrigerant circuit names the compressor, the condenser, the evaporator and the receiver, plus the piping and fittings that join them. [VERIFY: cfr40_82_152 ("Component")]

Follow one pound of refrigerant around the loop:

1. **Evaporator.** Cold, low-pressure liquid enters the evaporator coil. Air (or water) passing over the coil is warmer than the refrigerant, so heat flows into it and the liquid boils into vapor. Boiling soaks up a large amount of heat without raising the refrigerant's temperature. **This is where the cooling happens.**
2. **Compressor.** The compressor draws in the low-pressure vapor and squeezes it. Its pressure and its temperature both climb, and it stays a vapor. The compressor also adds its own heat of compression.
3. **Condenser.** The hot, high-pressure vapor is now warmer than the outdoor air (or the cooling water), so heat flows out of it. As it gives up heat, the vapor condenses back into a liquid, still at high pressure. The condenser rejects both the heat picked up in the evaporator and the heat added by the compressor.
4. **Metering device.** The high-pressure liquid passes through a restriction: an expansion valve, a capillary tube or a fixed orifice. Its pressure falls sharply. A small part of the liquid flashes into vapor, and that flashing chills the remaining liquid to the low temperature the evaporator needs. The cold mixture enters the evaporator and the loop repeats.

<!-- FACT-CHECK: evaporator boils low-pressure liquid and absorbs heat (cooling occurs there); compressor raises pressure and temperature of vapor and adds heat of compression; condenser rejects heat and condenses vapor to liquid; metering device drops pressure and part of the liquid flashes | no tier-1 cache text states the component functions (epa608_test_topics Core "Refrigeration" names the topic only); general refrigeration physics, SME pass -->

Why the compressor must make the vapor hot: heat moves on its own only from something warmer to something cooler. If the vapor in the condenser were cooler than the outdoor air, it could not shed heat to that air, and nothing would condense. <!-- FACT-CHECK: heat flows from warmer to cooler, so condenser vapor must be hotter than the outdoor air | no tier-1 cache text; general physics, SME pass -->

Figure F3 shows the whole loop, with the high side and low side that the next section explains.

![Figure F3. The refrigeration cycle: compressor, condenser, metering device and evaporator, with the high side above the dashed line, the low side below it, and the state of the refrigerant in each line.](../figures/src/f03-refrigeration-cycle.svg "Figure F3"){width=6.5in}

*Figure: original illustration by the author.*

## Refrigerant states and pressures around the loop (C.5) {#ch05-states-and-pressures}

The compressor and the metering device split every system into two halves. The **high side** runs from the compressor outlet, through the condenser, to the inlet of the metering device. The **low side** runs from the metering device outlet, through the evaporator, back to the compressor inlet. EPA's test topics expect you to know which components sit where and whether the refrigerant in each is a liquid or a vapor. [VERIFY: epa608_test_topics (Core, Refrigeration; Type 2, Refrigeration)]

| Point in the loop | Side | What the refrigerant is doing |
|---|---|---|
| Discharge line (compressor to condenser) | High | Hot vapor, well above its boiling point |
| Condenser | High | Vapor giving up heat and turning to liquid |
| Receiver and liquid line | High | Liquid, a little cooler than its condensing temperature |
| Metering device outlet | Low | Cold liquid with some flash vapor |
| Evaporator | Low | Liquid boiling into vapor as it absorbs heat |
| Suction line and accumulator (evaporator to compressor) | Low | Vapor, a little warmer than its boiling point |

Two words describe how far refrigerant sits from its boiling point. **Superheat** is the number of degrees a vapor is warmer than the saturation temperature for its pressure; you measure it in the suction line. **Subcooling** is the number of degrees a liquid is cooler than the saturation temperature for its pressure; you measure it in the liquid line.

A **receiver** is a storage tank on the high side that holds liquid leaving the condenser. An **accumulator** sits on the low side just ahead of the compressor and traps any liquid that leaves the evaporator unboiled. Liquids do not compress, so a slug of liquid reaching the compressor can damage it; the accumulator lets that liquid boil off before the vapor goes on.

<!-- FACT-CHECK: high side = compressor outlet to metering device inlet, low side = metering device outlet to compressor inlet; states in the table; superheat and subcooling definitions; receiver stores high-side liquid, accumulator traps liquid ahead of the compressor because liquid does not compress | epa608_test_topics Type 2 "Refrigeration" names receiver/evaporator/accumulator and their refrigerant states as a topic; the functions are general physics, SME pass -->

## Pressure, temperature and the P-T chart (C.5) {#ch05-pressure-temperature}

Wherever liquid and vapor of one refrigerant share a space (a cylinder, an evaporator, a condenser), the pressure is fixed by the temperature. Warm the container and the pressure rises; cool it and the pressure falls. Each refrigerant has its own curve, printed as a pressure-temperature (P-T) chart. The same link explains why raising the pressure on a liquid raises its boiling point, which is how the condenser can condense refrigerant on a hot day.

<!-- FACT-CHECK: saturated liquid-vapor mixture has a pressure set by temperature; each refrigerant has its own P-T curve; higher pressure raises the boiling point | no tier-1 cache text states the physics; general thermodynamics, SME pass -->

Two practical results follow:

- **Identifying a refrigerant.** Let a cylinder or an idle system settle to a steady, known temperature, read its pressure, and compare that reading with P-T chart values for that temperature. A match points to the refrigerant. EPA lists this use of pressure and temperature as a test topic. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]
- **Spotting noncondensables.** Air or nitrogen trapped in a system does not condense, so it adds its own pressure on top of the refrigerant's. A pressure noticeably higher than the chart value for the temperature is the classic sign. The same test topic names detecting noncondensables this way. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]

<!-- FACT-CHECK: noncondensables add their own pressure, so the reading is higher than the P-T chart value | epa608_test_topics Type 1 names "detect noncondensables" by pressure and temperature; the direction (higher) is general physics, SME pass -->

### Gauge pressure and absolute pressure

Your gauges read **psig**, pounds per square inch above the surrounding air, so a gauge open to the air at sea level reads 0 psig. **Absolute pressure (psia)** counts from a perfect vacuum. EPA's test topics remind you to add 14.7 to a gauge reading to get the absolute value, because many P-T tables are printed in psia. [VERIFY: epa608_test_topics (Type 2, Refrigeration)] A reading of 60 psig is 60 + 14.7 = 74.7 psia; going the other way, 100 psia is 100 - 14.7 = 85.3 psig.

Below atmospheric pressure, the low-side gauge reads **inches of mercury (in Hg) of vacuum**. The regulation treats 29.9 in Hg as standard atmospheric pressure [VERIFY: cfr40_82_156 ((a)(1)(ii))], and its Table 1 evacuation levels are stated as inches of Hg vacuum measured from that 29.9 in Hg reference. [VERIFY: cfr40_82_156 ((a) Table 1 heading)] Low-pressure appliances are the exception: their level in Table 1 is written in mm Hg absolute. [VERIFY: cfr40_82_156 ((a) Table 1)]

### The pressure classes are defined in psia

The Section 608 pressure classes use the refrigerant's liquid saturation pressure at 104 °F, stated in psia [VERIFY: cfr40_82_152 ("Low-pressure appliance", "Medium-pressure appliance", "High-pressure appliance", "Very high-pressure appliance")]:

| Class | Saturation pressure at 104 °F | Examples named in the definition |
|---|---|---|
| Low-pressure | below 45 psia | R-123, R-11, R-245fa, R-113 |
| Medium-pressure | 45 to 170 psia | R-134a, R-12, R-500, R-124, R-114 |
| High-pressure | 170 to 355 psia | R-410A, R-22, R-502, R-407C, R-407A |
| Very high-pressure | above 355 psia, or a critical temperature below 104 °F | R-23, R-13, R-508B, R-503, R-508A |

If your reading is in psig, convert it before you compare it with these limits. A refrigerant that reads 160 psig at 104 °F is at 174.7 psia, which puts it in the high-pressure class even though the gauge number is below 170.

## Manifold gauges: reading and connecting (C.5) {#ch05-manifold-gauges}

A manifold gauge set has two gauges, a manifold body with two hand valves, and (on the common three-hose set) three hoses.

- The **low-side gauge** is a **compound gauge**: its dial reads positive pressure in psig and, below zero, vacuum in in Hg. It connects to the suction (low-side) service port.
- The **high-side gauge** reads pressure only, over a much higher range, and has no vacuum scale. It connects to the discharge or liquid-line (high-side) service port.
- The **center hose** is the utility hose. It goes to whatever you are working with: a recovery machine, a vacuum pump or a refrigerant cylinder.

Most manifold sets follow a common color convention: the low-side gauge and hose are blue, the high-side gauge and hose are red, and the center utility hose is yellow. Confirm the markings on your own set, because the colors are a manufacturing convention, not a rule. Never connect the compound gauge to the high side. High-side pressure, especially on a high-pressure refrigerant such as R-410A, can run past the compound gauge's scale and damage it. A gauge that does not read 0 psig while open to the air needs to be re-zeroed or recalibrated before you trust it.

<!-- FACT-CHECK: compound gauge reads psig and in Hg vacuum on the low side; high-side gauge has a higher range and no vacuum scale; center hose is the utility hose; blue low / red high / yellow center color convention (hedged in print as a manufacturer convention); high-side pressure can exceed and damage a compound gauge; re-zero a gauge that does not read 0 psig open to air | epa608_test_topics Core "Refrigeration" names gauge color codes, ranges and proper use as a topic only; no tier-1 cache text states the colors or ranges, SME pass -->

Figure F4 shows a three-hose set and where each hose goes.

![Figure F4. A manifold gauge set: the compound low-side gauge, the high-side gauge, two hand valves and three hoses (low side, center utility, high side), with the common colors named in words.](../figures/src/f04-manifold-gauges.svg "Figure F4"){width=6.5in}

*Figure: original illustration by the author.*

### What the rules say about gauges and hoses

Attaching and detaching hoses and gauges is on the regulation's list of activities that can breach the refrigerant circuit, along with adding or removing refrigerant, so that work requires Section 608 certification. [VERIFY: cfr40_82_152 ("Technician")] [VERIFY: epa608_tech_cert_requirements (Certification)] Painting the cabinet, rewiring an external electrical circuit or tightening nuts and bolts is not that kind of work. [VERIFY: cfr40_82_152 ("Technician")] Connecting gauges is still not "opening an appliance": hooking up hoses and gauges to read pressures, charge or recover is excluded from that definition, so it does not trigger the evacuation requirements that apply before an appliance is opened. [VERIFY: cfr40_82_152 ("Opening an appliance")]

A **low-loss fitting** is a hose or connection fitting that seals itself, or can be shut by hand, as you take it off, so very little refrigerant escapes when hoses come off an appliance, a recovery machine or each other. [VERIFY: cfr40_82_152 ("Low-loss fitting")] Certified recovery and recycling equipment must have them on every hose. [VERIFY: cfr40_82_158 ((d)(7))]

## Finding leaks: methods and tools (C.5) {#ch05-leak-detection-methods}

A leak costs the owner refrigerant, hurts the system's performance and releases a gas that harms the ozone layer, the climate or both. EPA's test topics stress leak-testing a system before you charge or recharge it, and the signs that point to a leak: an oily film at a joint or fitting (refrigerant carries oil with it as it escapes, which is why traces of oil are a leak sign on hermetic systems), and excessive superheat, because a short charge boils off early in the evaporator. [VERIFY: epa608_test_topics (Type 2, Leak Detection)]

<!-- FACT-CHECK: oil escapes with refrigerant at a leak; a short charge raises superheat | epa608_test_topics Type 2 "Leak Detection" lists excessive superheat and traces of oil for hermetics as leak signs; the reasons are general physics, SME pass -->

### Two kinds of method: "is it leaking?" and "where?"

The regulation describes a leak inspection as a search for the **location** of leaks. Methods that can find the spot include ultrasonic testing, gas-imaging cameras, bubble testing where it suits the job, and an electronic leak detection device run and maintained the way its manufacturer directs. [VERIFY: cfr40_82_152 ("Leak inspection")] Other checks only tell you that refrigerant is being lost: a pressure or vacuum test that decays over time, the sight glass, the liquid level in the receiver, a pressure reading or a charging chart. The regulation says those checks must be paired with a method that finds the leak's location. [VERIFY: cfr40_82_152 ("Leak inspection")]

How the common tools work:

- **Electronic leak detector:** draws in air near a joint and alarms when it senses refrigerant.
- **Bubble solution:** brushed or sprayed on a pressurized joint; escaping gas blows bubbles.
- **Ultrasonic detector:** listens for the high-pitched sound of gas escaping through a small opening.
- **Standing pressure test:** pressurize the system with nitrogen, isolate it and watch for a pressure drop. A drop tells you there is a leak, not where it is.
- **Standing vacuum test:** pull a vacuum, isolate the system and watch for a rise. A rise means a leak or moisture still boiling off, again without a location.

<!-- FACT-CHECK: how electronic, bubble, ultrasonic, standing pressure and standing vacuum tests work | cfr40_82_152 "Leak inspection" names the methods and classes pressure/vacuum decay as whether-not-where; the operating descriptions are general practice, SME pass -->

### Pressurizing with nitrogen, safely

When you need pressure in a system to test it, use dry nitrogen. Never use oxygen or compressed air, and always run the nitrogen through a pressure regulator with a relief valve in the setup. [VERIFY: epa608_test_topics (Core, Safety)] Oxygen in contact with compressor oil under pressure can ignite violently, and shop air brings in moisture and oxygen. A full nitrogen cylinder holds far more pressure than any refrigeration system is built for, which is why the regulator and relief valve are not optional.

<!-- FACT-CHECK: oxygen with oil under pressure can explode; compressed air adds moisture and oxygen; a nitrogen cylinder's pressure exceeds system ratings | epa608_test_topics Core "Safety" states the practice (nitrogen, regulator, relief valve) but not the reasons; reasons are general safety knowledge, SME pass -->

An electronic detector cannot sense nitrogen, so technicians sometimes add a trace of refrigerant to the nitrogen charge. EPA's test topics rank the choices: nitrogen by itself is best; nitrogen with a trace of R-22 is the next choice; pressurizing with pure refrigerant ranks below both. [VERIFY: epa608_test_topics (Type 2, Leak Detection)]

### Who inspects, and what gets looked at

On an appliance covered by the leak-repair rules, the leak inspection is done by a certified technician, who chooses the method that suits the appliance. [VERIFY: cfr40_82_157 ((g)(2))] Every visible and accessible component gets inspected. The exceptions are parts you cannot reach (insulated, iced over, buried, inside a wall), parts a person could reach only by being raised over two meters above whatever surface supports them, and parts the site staff judge unsafe to inspect. [VERIFY: cfr40_82_157 ((g)(3))]

### Automatic leak detection

An automatic leak detection system watches an appliance continuously. Under 40 CFR 82.157, an owner whose system is monitored this way, with the system audited or calibrated every year, does not need the scheduled quarterly or annual inspections for the monitored parts. [VERIFY: cfr40_82_157 ((g)(4))] A system that senses refrigerant in the air must be used only indoors, have its sensors or intakes near the compressor, evaporator, condenser and other likely leak points, detect 10 parts per million (ppm) of the refrigerant's vapor, and alert the owner when the concentration reaches 100 ppm. [VERIFY: cfr40_82_157 ((g)(4)(i))] A system that watches the appliance's conditions instead must alert the owner once the loss reaches 50 lb or one-tenth of the full charge, whichever amount is smaller. [VERIFY: cfr40_82_157 ((g)(4)(ii))]

The AIM Act rules go further for large HFC systems: an owner must install and use automatic leak detection on any commercial refrigeration or industrial process refrigeration appliance holding 1,500 lb or more of HFC refrigerant (or a substitute whose GWP exceeds 53). [VERIFY: cfr40_84_108 ((a))] The air-sensing performance figures there are the same 10 ppm detection and 100 ppm alert. [VERIFY: cfr40_84_108 ((f))]

## Leak rate and which rule applies (C.5) {#ch05-leak-rate}

The **leak rate** measures how quickly an appliance loses refrigerant from one charge to the next. It is stated as the share of the full charge, in percent, that would escape in 12 months if the present loss kept going. [VERIFY: cfr40_82_152 ("Leak rate")] The regulation allows two ways to calculate it, and a facility must use the same one for all its covered appliances. [VERIFY: cfr40_82_152 ("Leak rate")]

- **Annualizing method:** divide the pounds added to return the system to full charge by the pounds in the full charge; divide the number of days since refrigerant was last added (or 365, whichever is smaller) by 365; divide the first result by the second; multiply by 100. [VERIFY: cfr40_82_152 ("Leak rate" (1))]
- **Rolling average method:** total the pounds added during the past 365 days (or during the shorter span since a follow-up verification test last confirmed every identified leak was fixed), divide by the full charge, and multiply by 100. [VERIFY: cfr40_82_152 ("Leak rate" (2))]

Worked example (annualizing): a 250 lb system needed 10 lb, and the last addition was 73 days earlier. 10 / 250 = 0.04 of the charge; 73 / 365 = 0.2 of a year; 0.04 / 0.2 = 0.2, and 0.2 x 100 = 20 percent per year.

Who does what: whoever adds or removes refrigerant gives the owner or operator documentation at the end of the service, and the **owner or operator** works out the leak rate after each addition of refrigerant (except right after a retrofit, the installation of a new appliance, or a seasonal variance). [VERIFY: cfr40_82_157 ((b))] [VERIFY: cfr40_84_106 ((b))]

### Two leak-repair rules

Which threshold applies depends on the refrigerant and the full charge, so always check both before you answer a leak-rate question.

- **40 CFR 82.157** (Section 608): as of April 10, 2020, appliances holding **50 lb or more** of CFC or HCFC refrigerant (class I or class II), or of a blend that contains one. It does not cover appliances that contain only substitute refrigerants. [VERIFY: cfr40_82_157 ((a))]
- **40 CFR 84.106** (AIM Act): from **January 1, 2026**, appliances holding **15 lb or more** of refrigerant that is an HFC or a substitute whose GWP exceeds 53. It leaves out appliances whose sole refrigerant is ozone-depleting, which remain under 82.157, and it also leaves out home and light-commercial air conditioners and heat pumps. [VERIFY: cfr40_84_106 ((a)(1)-(4))]

Both rules use the same three rates: **20 percent** for commercial refrigeration, **30 percent** for industrial process refrigeration, and **10 percent** for comfort cooling and other covered appliances (84.106 also names refrigerated transport in that 10 percent group). [VERIFY: cfr40_82_157 ((c)(2))] [VERIFY: cfr40_84_106 ((c)(2))] Commercial refrigeration means retail food and cold storage (supermarkets, convenience stores, restaurants); comfort cooling means air conditioning for occupied buildings, chillers included; industrial process refrigeration covers equipment tied to industrial processes, and the definition names ice rinks. [VERIFY: cfr40_82_152 ("Commercial refrigeration", "Comfort cooling", "Industrial process refrigeration")]

When an appliance goes over its rate, the owner must have the leaks found and repaired within 30 days of the refrigerant addition (or 120 days when the repair requires shutting down an industrial process), and the leak inspection that locates them must be done by a certified technician. [VERIFY: cfr40_82_157 ((d), (d)(1))] [VERIFY: cfr40_84_106 ((d), (d)(1))] Chapter 9 covers verification tests, extensions, inspections and records in detail.

These are the rules as written in the regulation text cached for this book. Check the current version of 40 CFR Parts 82 and 84 before you rely on them on the job.

### Practice set: the cycle, states and pressures (Q1-Q8)

**Q1.** A technician is explaining to a building owner where the air-conditioning system actually takes heat out of the occupied space. At which component does the refrigerant absorb that heat?

A. The condenser, as hot vapor gives up heat to the outdoor air
B. The evaporator, as low-pressure liquid refrigerant boils into vapor
C. The compressor, as it raises the pressure of the incoming vapor
D. The metering device, as liquid refrigerant passes through its narrow restriction

### Answer key
**Q1: B** — Correct: cooling happens where the low-pressure liquid boils and takes in heat from the air crossing the coil, and that is the evaporator. Why not the others: A describes the condenser, where heat leaves the system rather than enters it; C describes the compressor, which adds heat of compression instead of removing heat from the room; D describes the metering device, which creates the pressure drop but is not where the room's heat is picked up.

<!-- FACT-CHECK: heat is absorbed in the evaporator as low-pressure liquid boils | no tier-1 cache text; general refrigeration physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-refrigeration-cycle -->

**Q2.** Vapor leaving the evaporator of a rooftop unit is drawn into the compressor. What does the compressor do to that refrigerant?

A. Turns the vapor into a high-pressure liquid
B. Lowers its pressure so it can absorb more heat
C. Removes heat so the vapor condenses before the discharge line
D. Raises its pressure and temperature while it stays a vapor

### Answer key
**Q2: D** — Correct: the compressor squeezes low-pressure vapor into high-pressure vapor, and its temperature climbs with the pressure while it remains a vapor. Why not the others: A is the condenser's job, where the vapor turns to liquid; B is backward, since lowering pressure happens at the metering device; C again describes the condenser, which removes the heat after the discharge line.

<!-- FACT-CHECK: compressor raises pressure and temperature of the vapor, which stays a vapor | no tier-1 cache text; general refrigeration physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-refrigeration-cycle -->

**Q3.** On an air-cooled condensing unit, why must the refrigerant leaving the compressor be hotter than the outdoor air?

A. So heat can flow from the hot vapor into the cooler outdoor air
B. So the refrigerant boils as it moves through the condenser coil
C. So the metering device is fed with vapor instead of liquid refrigerant
D. So the oil returns to the compressor crankcase more quickly

### Answer key
**Q3: A** — Correct: heat moves on its own only from warmer to cooler, so the condenser vapor must be hotter than the outdoor air to give its heat away. Why not the others: B confuses the condenser with the evaporator, where boiling happens; C is wrong because the metering device should receive liquid, not vapor; D links compressor temperature to oil return, which is not why the vapor is made hot.

<!-- FACT-CHECK: heat flows from warmer to cooler, so condenser vapor must be hotter than ambient air | no tier-1 cache text; general physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-refrigeration-cycle -->

**Q4.** High-pressure liquid refrigerant reaches the metering device on a walk-in cooler. What happens to it as it passes through?

A. Its pressure rises so it can condense in the evaporator
B. It is filtered of moisture and sent back to the receiver
C. Its pressure falls and some of it flashes, chilling the rest
D. It is compressed into a superheated vapor for the evaporator

### Answer key
**Q4: C** — Correct: the metering device is a restriction that drops the pressure, and the flash vapor it creates cools the rest of the liquid to evaporator temperature. Why not the others: A reverses the pressure change, and condensing happens in the condenser; B describes a filter-drier and a path back to the receiver that does not exist; D describes the compressor, which works on vapor, not on liquid at the metering device.

<!-- FACT-CHECK: metering device drops pressure and part of the liquid flashes, cooling the rest | no tier-1 cache text; general refrigeration physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-refrigeration-cycle -->

**Q5.** The heat a split system picks up in its evaporator, plus the heat added during compression, has to leave the system somewhere. Where?

A. At the accumulator on the suction line
B. At the metering device, as the pressure drops
C. At the condenser, as vapor turns back to liquid
D. At the evaporator outlet, as the vapor superheats

### Answer key
**Q5: C** — Correct: the condenser rejects both the heat absorbed in the evaporator and the heat of compression as the vapor condenses into liquid. Why not the others: A names the accumulator, which only traps liquid ahead of the compressor; B names the metering device, where pressure falls but heat is not rejected to the outdoors; D names the evaporator outlet, which is still on the heat-absorbing low side.

<!-- FACT-CHECK: condenser rejects evaporator heat plus heat of compression | no tier-1 cache text; general refrigeration physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-refrigeration-cycle -->

**Q6.** A technician is labeling a training diagram of a heat pump in cooling mode. Which group of components sits entirely on the low side?

A. Evaporator, suction line and accumulator
B. Condenser, receiver and the liquid line
C. Discharge line, condenser and receiver
D. Receiver, liquid line and the evaporator coil

### Answer key
**Q6: A** — Correct: the low side runs from the metering device outlet through the evaporator and suction line, and the accumulator sits on that line just ahead of the compressor. Why not the others: B lists three high-side parts between the condenser and the metering device; C lists the discharge line, condenser and receiver, all on the high side; D mixes the high-side receiver and liquid line with the low-side evaporator.

<!-- FACT-CHECK: low side = metering device outlet to compressor inlet; accumulator on the suction line | epa608_test_topics Type 2 "Refrigeration" names the components as a topic; side assignments are general physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-states-and-pressures -->

**Q7.** A technician finds a very hot copper line running from the compressor outlet to the condenser. In what state is the refrigerant inside that line?

A. Low-pressure vapor
B. High-pressure liquid
C. Low-pressure mix of liquid and vapor
D. High-pressure vapor

### Answer key
**Q7: D** — Correct: the discharge line carries vapor that the compressor has just pressurized and heated, so it is hot, high-pressure vapor. Why not the others: A describes the suction line returning from the evaporator; B describes the liquid line after the condenser; C describes the refrigerant just after the metering device on the low side.

<!-- FACT-CHECK: discharge line carries hot high-pressure vapor | no tier-1 cache text; general refrigeration physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-states-and-pressures -->

**Q8.** A heat pump has an accumulator piped in just ahead of the compressor. What is its job?

A. To store extra liquid refrigerant for the condenser
B. To remove air and other noncondensables from the system
C. To drop the pressure of the liquid before the evaporator
D. To keep liquid refrigerant from reaching the compressor

### Answer key
**Q8: D** — Correct: the accumulator traps liquid that leaves the evaporator unboiled so it cannot reach the compressor, which can be damaged because liquid does not compress. Why not the others: A describes a receiver, which stores liquid on the high side; B describes a purge or recovery function, not an accumulator; C describes the metering device.

<!-- FACT-CHECK: accumulator protects the compressor from liquid; receiver stores high-side liquid | no tier-1 cache text; general refrigeration physics, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-states-and-pressures -->

### Practice set: pressure-temperature and gauges (Q9-Q20)

**Q9.** A recovery cylinder with an unreadable label has sat overnight in a shop held at 75 °F. It is believed to hold a single-component refrigerant. What is the accepted way to identify the refrigerant?

A. Compare its pressure with P-T chart values for 75 °F
B. Weigh the cylinder and compare the weight with the tare
C. Release a small amount and judge it by its odor
D. Read the color of the cylinder's body and top

### Answer key
**Q9: A** — Correct: with liquid and vapor present at a steady, known temperature, the pressure matches that refrigerant's P-T value, so comparing the two identifies it; EPA names this use of pressure and temperature as a test topic [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: B tells you how much is inside, not what it is; C releases refrigerant on purpose, which the venting prohibition forbids [VERIFY: epa608_venting (Venting prohibition)], and odor identifies nothing; D fails because recovery cylinders share one color scheme whatever they hold [VERIFY: epa608_test_topics (Core, Safety)].

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-pressure-temperature -->

**Q10.** A system charged with R-134a has been off for hours and sits at a steady temperature. Its pressure reads well above the P-T chart value for that temperature. What does this most likely indicate?

A. Air or another noncondensable gas is mixed in
B. The system is short of refrigerant
C. The refrigerant has fractionated into its components
D. The liquid is subcooled inside the condenser

### Answer key
**Q10: A** — Correct: a noncondensable gas adds its own pressure, so an idle system reading above the P-T value for its temperature points to air or another noncondensable; EPA lists detecting noncondensables by pressure and temperature as a test topic [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: B would not raise the pressure, since any remaining liquid still follows the chart and an all-vapor charge reads lower; C cannot apply because R-134a is a single compound, not a blend; D describes a normal running condition in the liquid line, not a reason for a high standing pressure.

<!-- FACT-CHECK: noncondensables raise pressure above the P-T value; R-134a is a single-component refrigerant | epa608_test_topics Type 1 names noncondensable detection; direction and single-component status are general knowledge, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-pressure-temperature -->

**Q11.** A technician's low-side gauge reads 68 psig. What is the absolute pressure?

A. 53.3 psia
B. 68 psia
C. 82.7 psia
D. 97.4 psia

### Answer key
**Q11: C** — Correct: absolute pressure is gauge pressure plus 14.7, so 68 + 14.7 = 82.7 psia [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A subtracts 14.7 instead of adding it; B forgets the conversion and only relabels the gauge number; D adds 14.7 twice.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-pressure-temperature -->

**Q12.** A P-T table printed in absolute pressure lists 140.7 psia for a refrigerant at the temperature a system is sitting at. What should a correctly zeroed manifold gauge read?

A. 110.8 psig
B. 126 psig
C. 140.7 psig
D. 155.4 psig

### Answer key
**Q12: B** — Correct: the gauge reads 14.7 less than absolute pressure, so 140.7 - 14.7 = 126 psig [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A subtracts 29.9, the atmospheric pressure in inches of mercury, from a value in psi; C reads the absolute value straight off the table as if it were a gauge value; D adds 14.7 when converting in the absolute-to-gauge direction.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-pressure-temperature -->

**Q13.** At 104 °F, a refrigerant's liquid saturation pressure reads 160 psig on a calibrated gauge. Under the Section 608 definitions, which class of appliance uses that refrigerant?

A. Low-pressure
B. Medium-pressure
C. High-pressure
D. Very high-pressure

### Answer key
**Q13: C** — Correct: the classes are defined in psia, and 160 + 14.7 = 174.7 psia, which is above the 170 psia floor and so falls in the 170 to 355 psia high-pressure range [VERIFY: cfr40_82_152 ("High-pressure appliance")]. Why not the others: A needs a saturation pressure below 45 psia; B is the class you get by comparing the raw 160 psig with the 170 psia limit without converting; D needs more than 355 psia or a critical temperature below 104 °F.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-pressure-temperature -->

**Q14.** The Table 1 evacuation levels for high- and medium-pressure appliances are given in inches of mercury of vacuum. What reference does the regulation measure those inches from?

A. Absolute zero pressure, a perfect vacuum
B. The appliance's saturation pressure at 104 °F
C. The local barometer reading on the day of service
D. Standard atmospheric pressure of 29.9 in Hg

### Answer key
**Q14: D** — Correct: Table 1 states its vacuum levels as inches of Hg measured from standard atmospheric pressure of 29.9 in Hg [VERIFY: cfr40_82_156 ((a) Table 1 heading)]. Why not the others: A describes an absolute scale, which Table 1 uses only for low-pressure appliances in mm Hg absolute; B confuses the pressure-class definition with the evacuation table; C would make the required level change with the weather, which the fixed reference avoids.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-pressure-temperature -->

**Q15.** Which gauge on a standard manifold set reads both vacuum in inches of mercury and positive pressure in psig?

A. The low-side compound gauge
B. The high-side pressure gauge
C. The recovery cylinder's relief-valve gauge
D. Neither manifold gauge, since vacuum needs a separate meter

### Answer key
**Q15: A** — Correct: the low-side compound gauge reads pressure in psig above zero and vacuum in inches of mercury below it. Why not the others: B has a higher pressure range and no vacuum scale; C is not part of a manifold set, and a relief valve has no gauge of its own; D is wrong because the compound gauge already reads vacuum, even though deep evacuation is often checked with a separate meter.

<!-- FACT-CHECK: compound gauge reads both psig and in Hg vacuum; high-side gauge has no vacuum scale | no tier-1 cache text; general practice, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-manifold-gauges -->

**Q16.** On a manifold set that follows the common color convention, which hose normally goes to the low-side (suction) service port?

A. Red
B. Blue
C. Yellow
D. Green

### Answer key
**Q16: B** — Correct: in the common manufacturing convention the low-side gauge and hose are blue; this is industry practice, not an EPA rule, so confirm the markings on your own set. Why not the others: A is the high-side color; C is the center utility hose that goes to the recovery machine, vacuum pump or cylinder; D is not one of the three colors of the common convention.

<!-- FACT-CHECK: blue low side, red high side, yellow center hose; hedged in print as a manufacturing convention | no tier-1 cache text (epa608_test_topics Core "Refrigeration" names gauge color codes as a topic only); SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-manifold-gauges -->

**Q17.** Why should the compound gauge not be connected to the liquid line of an operating R-410A system?

A. The gauge would read in psia instead of psig
B. Liquid refrigerant would freeze solid inside the gauge tube
C. Its pressure can exceed the gauge's range and damage it
D. The yellow hose could then no longer be used for recovery

### Answer key
**Q17: C** — Correct: high-side pressure on a high-pressure refrigerant can run past the compound gauge's scale and damage it, which is why that gauge stays on the low side. Why not the others: A is wrong because a manifold gauge reads psig wherever it is connected; B invents a freezing effect, when the real risk is overpressure; D mixes up the gauges with the center hose, which is unaffected.

<!-- FACT-CHECK: high-side pressure can exceed and damage a compound gauge | no tier-1 cache text; general practice, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-manifold-gauges -->

**Q18.** What is a low-loss fitting on a refrigerant hose designed to do?

A. Filter moisture out of the refrigerant as it passes through the hose
B. Let the technician vent hose refrigerant safely to the air
C. Limit the hose pressure to the gauge's rated range
D. Seal as the hose comes off so little refrigerant escapes

### Answer key
**Q18: D** — Correct: a low-loss fitting seals, by itself or by hand, as it is disconnected so little refrigerant is released [VERIFY: cfr40_82_152 ("Low-loss fitting")]. Why not the others: A describes a filter-drier; B describes deliberate venting, which the fitting exists to prevent; C describes a pressure regulator or relief device.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-manifold-gauges -->

**Q19.** Under the Section 608 rules, which task counts as work that can breach the refrigerant circuit, so the person doing it needs certification?

A. Painting the cabinet of the outdoor unit
B. Rewiring an external electrical circuit
C. Attaching gauge hoses to the service ports
D. Tightening the nuts and bolts on the unit's mounting rails

### Answer key
**Q19: C** — Correct: attaching and detaching hoses and gauges is listed as an activity expected to breach the refrigerant circuit, so it needs certification [VERIFY: cfr40_82_152 ("Technician")]. Why not the others: A, painting the appliance, is named in the definition as work that does not breach the circuit; B, rewiring an external circuit, is named as not breaching it; D, tightening nuts and bolts, is named as not breaching it.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-manifold-gauges -->

**Q20.** A technician connects hoses and gauges to a chiller only to read its operating pressures. Must the chiller first be evacuated to its Table 1 level, as is required before an appliance is opened?

A. Yes, since any hookup that reaches the refrigerant opens the appliance
B. No, since a hookup to read pressures is not opening the appliance
C. Yes, but only down to 0 psig rather than the full Table 1 level
D. Only if the gauges show that the chiller already holds a vacuum

### Answer key
**Q20: B** — Correct: the definition of opening an appliance leaves out hooking hoses and gauges on and off just to read pressures [VERIFY: cfr40_82_152 ("Opening an appliance")], and the Table 1 evacuation is required before an appliance is opened or disposed of [VERIFY: cfr40_82_156 ((a))], so a gauge hookup alone does not trigger it. Why not the others: A treats the gauge hookup as opening, which the definition expressly excludes; C borrows the 0 psig level allowed for some repairs that are not major, and those repairs still open the appliance; D invents a vacuum condition that appears nowhere in the definition.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-manifold-gauges -->

### Practice set: finding leaks and leak rates (Q21-Q30)

**Q21.** During a leak inspection, a technician notices that the liquid level in a supermarket rack's receiver has dropped. Under the regulation's description of a leak inspection, what else must the technician do?

A. Nothing more, since the falling receiver level documents the leak
B. Add refrigerant until the receiver returns to its normal level
C. Locate the leak with a bubble, ultrasonic or electronic test
D. Recheck the receiver level after 30 days to confirm the loss

### Answer key
**Q21: C** — Correct: a falling receiver level shows that refrigerant is being lost but not where, and the regulation requires such checks to be paired with a method that locates the leak [VERIFY: cfr40_82_152 ("Leak inspection")]. Why not the others: A stops at a whether-it-leaks check, which is not enough on its own; B tops off the charge without finding the leak; D waits instead of locating the leak.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-detection-methods -->

**Q22.** Before charging a repaired system, a technician wants to pressure-test it for leaks. Which gas and setup are correct?

A. Dry nitrogen fed through a regulator, with a relief valve
B. Compressed shop air, since a filter makes it dry enough
C. Oxygen, because it shows leaks faster with soap solution
D. Dry nitrogen straight from the cylinder at full cylinder pressure

### Answer key
**Q22: A** — Correct: nitrogen is the test gas, not oxygen and not compressed air, and it goes through a pressure regulator and a relief valve [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B uses compressed air, which brings in moisture and oxygen; C uses oxygen, which can ignite with compressor oil under pressure; D skips the regulator, and a full nitrogen cylinder holds far more pressure than the system is built for.

<!-- FACT-CHECK: reasons against compressed air and oxygen; cylinder pressure exceeds system rating | epa608_test_topics Core "Safety" states the practice only; reasons are general safety knowledge, SME pass -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-detection-methods -->

**Q23.** Which ranking of leak-test gases, best first, matches EPA's test topics?

A. Nitrogen alone, then nitrogen with a trace of R-22, then pure refrigerant
B. Pure refrigerant first, then nitrogen with a trace of R-22, then nitrogen alone
C. Nitrogen with a trace of R-22 first, then pure refrigerant, then nitrogen alone
D. Nitrogen alone, then pure refrigerant, then nitrogen with a trace of R-22

### Answer key
**Q23: A** — Correct: EPA's test topics put nitrogen alone first, nitrogen with a trace of R-22 second, and pure refrigerant below both [VERIFY: epa608_test_topics (Type 2, Leak Detection)]. Why not the others: B turns the ranking upside down; C puts the trace mixture ahead of nitrogen alone and drops nitrogen to last; D keeps nitrogen alone first but ranks pure refrigerant ahead of the trace mixture, which the test topics place second.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-detection-methods -->

**Q24.** A technician is walking the piping of a hermetic system that keeps losing charge. Which sign most often points to the spot where it is leaking?

A. Frost forming on the suction line near the compressor
B. A condenser fan running faster than normal
C. A suction pressure that matches the P-T chart
D. An oily film around a brazed joint or fitting

### Answer key
**Q24: D** — Correct: escaping refrigerant carries oil with it, so an oily film at a joint marks the leak; EPA lists traces of oil as a leak sign on hermetic systems [VERIFY: epa608_test_topics (Type 2, Leak Detection)]. Why not the others: A, frost on the suction line, is a running condition that does not mark a leak's location; B, condenser fan speed, has nothing to do with where refrigerant escapes; C, a pressure matching the chart, is a normal reading.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-detection-methods -->

**Q25.** A cold storage warehouse uses an automatic leak detection system that samples the machine-room air around a commercial refrigeration system holding a full charge of 1,200 lb of R-22. To replace scheduled inspections under 40 CFR 82.157, what must that system be able to do?

A. Detect 10 ppm and alert the owner at 50 ppm
B. Detect 10 ppm and alert the owner at 100 ppm
C. Detect 20 ppm and alert the owner at 100 ppm
D. Detect 40 ppm and alert the owner at 400 ppm

### Answer key
**Q25: B** — Correct: a system that senses refrigerant in the air must detect 10 ppm and alert the owner at 100 ppm [VERIFY: cfr40_82_157 ((g)(4)(i))]. Why not the others: A sets the alert at half the required concentration level; C doubles the required detection level; D sets both figures four times too high.

<!-- FACT-CHECK: cold storage warehouse is commercial refrigeration; 1,200 lb of R-22 (an HCFC) is covered by 82.157 at 50 lb and up | cfr40_82_152 "Commercial refrigeration"; cfr40_82_157 (a) -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-detection-methods -->

**Q26.** A supermarket refrigeration rack has a full charge of 400 lb of R-134a, an HFC. A technician adds 40 lb to bring it back to full charge; refrigerant was last added 146 days earlier, after January 1, 2026. Using the annualizing method (pounds added divided by the full charge, divided by the fraction of a year since the last addition, times 100), what is the leak rate, and how does it compare with the applicable rate?

A. 10 percent and below the 20 percent commercial refrigeration rate
B. 25 percent and above the 20 percent commercial rate
C. 25 percent and above the 10 percent comfort cooling rate
D. 25 percent and below the 30 percent industrial process rate

### Answer key
**Q26: B** — Correct: 40 / 400 = 0.1; 146 / 365 = 0.4; 0.1 / 0.4 = 0.25, and 0.25 x 100 = 25 percent [VERIFY: cfr40_82_152 ("Leak rate" (1))], which is above the 20 percent rate for commercial refrigeration that 40 CFR 84.106 applies to an HFC appliance of 15 lb or more [VERIFY: cfr40_84_106 ((a), (c)(2))]. Why not the others: A stops at the pounds-added fraction and never adjusts it for the 146 days; C measures the result against the comfort cooling rate, which belongs to air conditioning for occupied buildings, not a supermarket rack; D uses the industrial process rate for a supermarket, which is commercial refrigeration.

<!-- FACT-CHECK: a supermarket rack is commercial refrigeration | cfr40_82_152 "Commercial refrigeration" (84.102 carries the same sector terms) -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-rate -->

**Q27.** An ice rink's refrigeration system has a full charge of 600 lb of R-22, an HCFC. Over the past 365 days the owner added 90 lb in March and 60 lb in August, and no follow-up verification test during that year confirmed the leaks fixed, so the full 365 days count. Using the rolling average method (pounds added over the past 365 days, divided by the full charge, times 100), what is the leak rate?

A. 10 percent
B. 15 percent
C. 25 percent
D. 30 percent

### Answer key
**Q27: C** — Correct: 90 + 60 = 150 lb added over the past year, and 150 / 600 x 100 = 25 percent [VERIFY: cfr40_82_152 ("Leak rate" (2))]. Why not the others: A counts only the August addition; B counts only the March addition; D is the 30 percent industrial process rate itself, not the calculated leak rate.

<!-- FACT-CHECK: an ice rink is industrial process refrigeration; 600 lb of R-22 (an HCFC) is covered by 82.157 | cfr40_82_152 "Industrial process refrigeration"; cfr40_82_157 (a) -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-rate -->

**Q28.** An office building's packaged rooftop unit has a full charge of 40 lb of R-22, an HCFC, and it is leaking. Which leak-repair rule sets a threshold leak rate for this unit?

A. 40 CFR 82.157, at the 10 percent comfort cooling rate
B. Neither, because R-22 is an HCFC and the charge is under 50 lb
C. 40 CFR 84.106, at the 10 percent comfort cooling rate
D. 40 CFR 84.106, at the 20 percent commercial refrigeration rate

### Answer key
**Q28: B** — Correct: 40 CFR 82.157 covers class I and II refrigerants only at 50 lb or more [VERIFY: cfr40_82_157 ((a))], and 40 CFR 84.106 does not cover an appliance whose only refrigerant is ozone-depleting [VERIFY: cfr40_84_106 ((a)(3))], so a 40 lb R-22 unit falls under neither threshold. Why not the others: A ignores the 50 lb minimum in 40 CFR 82.157; C applies the HFC rule to an HCFC-only appliance; D also misreads the HFC rule and treats an office unit as commercial refrigeration.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-rate -->

**Q29.** A restaurant's walk-in cooler has a full charge of 25 lb of R-134a, an HFC with a GWP well above 53. In 2026, which rule and leak rate apply to it?

A. 40 CFR 82.157, 20 percent commercial rate
B. 40 CFR 82.157, 10 percent rate for other appliances
C. 40 CFR 84.106, 10 percent comfort cooling rate
D. 40 CFR 84.106, 20 percent commercial rate

### Answer key
**Q29: D** — Correct: 40 CFR 84.106 covers HFC appliances with 15 lb or more from January 1, 2026 [VERIFY: cfr40_84_106 ((a))], and a restaurant walk-in is retail food equipment, which takes the 20 percent commercial refrigeration rate [VERIFY: cfr40_84_106 ((c)(2))]. Why not the others: A applies 40 CFR 82.157, which does not cover appliances holding only substitutes; B makes the same rule error and also uses the wrong rate; C uses the right rule but treats a food cooler as comfort cooling.

<!-- FACT-CHECK: restaurant walk-in is commercial refrigeration (retail food) | cfr40_82_152 "Commercial refrigeration" -->
<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-rate -->

**Q30.** A technician adds 12 lb of R-22 to an office chiller with a full charge of 250 lb, which is covered by 40 CFR 82.157. What does the rule require at the end of that service call?

A. The technician files a leak-rate report with EPA within 30 days
B. The owner gets documentation and calculates the leak rate
C. The technician calculates the leak rate and keeps the record personally
D. Nothing, since only additions over 50 lb trigger a calculation

### Answer key
**Q30: B** — Correct: whoever adds refrigerant gives the owner or operator documentation, and the owner or operator calculates the leak rate each time refrigerant is added [VERIFY: cfr40_82_157 ((b))]. Why not the others: A invents a technician report to EPA after every addition; C puts the calculation on the technician, when the rule assigns it to the owner or operator; D invents a 50 lb addition trigger, when the 50 lb figure is the full-charge size that brings the appliance under the rule.

<!-- TAG: core | OUTLINE: C.5 | TEACH: ch05-leak-rate -->
