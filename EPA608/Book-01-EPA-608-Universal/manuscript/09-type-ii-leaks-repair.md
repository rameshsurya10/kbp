# Chapter 9: Type II: Leak Detection and Leak Repair Rules

<!-- drafting-notes: t2, 70 items. Outline II.1 (leak signs, leak test before charging, test gases, locating leaks), II.2 (leak-repair rules: coverage, rates, calculation, deadlines, verification, extensions, retrofit/retirement plans, follow-up inspections, automatic leak detection, chronic leakers, records) and II.5 (P-T and psig/psia where leak signs need it). Every leak-repair item names the refrigerant (or its class) and the full charge so only one rule fits: 40 CFR 82.157 = class I or II (CFC/HCFC) refrigerant, 50 lb and up; 40 CFR 84.106 = HFC or a substitute with GWP above 53, 15 lb and up, from January 1, 2026, excluding ODS-only appliances and residential/light-commercial AC and heat pumps. Ch5 already teaches the leak-rate formulas, the ppm figures for air-sampling leak detection and the basic rule split; this chapter re-angles those topics and goes deeper into deadlines, verification, extensions, plans, inspections and records. No GAP value (GAPS.md) is printed or keyed. -->

Type II covers the equipment most of you work on every week: rooftop units, split systems, supermarket racks, walk-in coolers, process chillers and the many other appliances that run on a medium-, high- or very high-pressure refrigerant. This chapter takes the leak side of that work. First comes the shop skill: reading the signs that a system is losing charge, connecting those signs to pressure and temperature, and leak-testing safely before you put refrigerant back in. Then comes the rule side: which federal leak-repair program covers an appliance, what leak rate triggers action, who calculates it, how fast the leaks must be fixed and proven fixed, when extra time is allowed, and what records the owner keeps. The owner or operator carries most of these duties, but almost every one of them depends on work a certified technician does and documents, so the exam expects you to know them.

## Signs that a high-pressure system is leaking (II.1, II.5) {#ch09-leak-signs}

A system rarely announces a leak with a hiss. More often you notice a pattern on the gauges or a stain on the piping. EPA's Type II test topics name two signs in particular: **excessive superheat**, and **traces of oil** at joints and fittings on hermetic systems. [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]

**Why superheat climbs.** In a correctly charged system, liquid refrigerant boils across most of the evaporator coil, and the vapor leaving the coil is only a few degrees warmer than its boiling point. When charge has leaked out, less liquid feeds the coil. It boils away partway through, and the vapor then spends the rest of the coil picking up heat with nothing left to boil. It leaves the evaporator much warmer than its saturation temperature: high superheat. The suction pressure usually reads low as well, because there is less refrigerant to boil.

<!-- FACT-CHECK: with too little charge the liquid finishes boiling partway through the coil, so suction vapor leaves with high superheat and suction pressure tends to read low | epa608_test_topics Type 2 "Leak Detection" lists excessive superheat as a leak sign; the mechanism is basic refrigeration physics, left for the SME pass -->

**Why oil shows up.** Compressor oil circulates through the whole system along with the refrigerant. Where refrigerant escapes through a cracked flare, a loose fitting or a rubbed-through tube, some oil comes out with it, and the refrigerant evaporates while the oil stays behind as a damp, dirty film. On a hermetic system you cannot look at a shaft seal, so that film at a joint is often the best clue to where the charge went.

<!-- FACT-CHECK: oil travels with refrigerant and is left behind at the leak point as a film that collects dirt | epa608_test_topics Type 2 "Leak Detection" lists traces of oil for hermetics; the explanation is general practice, SME pass -->

### Reading pressure against temperature

Pressure and temperature are tied together wherever liquid and vapor of one refrigerant sit together. That link gives you two leak-related checks.

- **Know what is in the system.** Start with the nameplate. If the label is missing or you doubt it, let the system sit idle until it settles at a steady, known temperature, read the pressure, and compare that reading with the pressure-temperature (P-T) chart values for the refrigerants it might hold. EPA lists identifying the refrigerant in an appliance as a Type II topic. [VERIFY: epa608_test_topics (Type 2 High-Pressure, Refrigeration)]
- **Watch for air.** A leak on the low side can pull air in. Air never turns to liquid in the condenser, so its pressure stacks onto the refrigerant's, so a standing pressure that sits clearly above the chart value for the measured temperature points to noncondensables.

<!-- FACT-CHECK: identify by standing pressure at a steady known temperature vs the P-T chart; air drawn in at a low-side leak raises pressure above the chart value | epa608_test_topics Type 2 "Refrigeration" names refrigerant identification as a topic; the method details and the noncondensable direction are general physics, SME pass -->

**Gauge or absolute?** Your manifold reads psig, pressure above the surrounding air. Many P-T tables are printed in psia, pressure above a perfect vacuum. EPA's Type II topics point out that converting a gauge reading to absolute pressure means adding 14.7. [VERIFY: epa608_test_topics (Type 2 High-Pressure, Refrigeration)] A reading of 96 psig is 96 + 14.7 = 110.7 psia. Going the other way, subtract: a chart value of 125.4 psia is 125.4 - 14.7 = 110.7 psig. Mix the two scales and every comparison you make is off by almost 15 psi.

## Leak-test before you charge (II.1) {#ch09-leak-test-before-charging}

The test topics make a simple rule of practice: **leak-test a system before you charge or recharge it.** [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)] If you put refrigerant into a system with an open leak, the new charge follows the old one out, the customer pays twice, and you have released refrigerant you could have kept in. Knowingly letting refrigerant escape during service is exactly what the federal venting prohibition forbids. [VERIFY: cfr40_82_154 ((a)(1))]

### Choosing the test gas

To find a leak in an empty or repaired system, you pressurize it with something. EPA's Type II topics rank the choices: **nitrogen by itself is the preferred gas**; nitrogen carrying a trace quantity of R-22 is the next choice; pressurizing with straight refrigerant comes last. [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)] The trace gas exists for one reason: an electronic leak detector reacts to refrigerant, not to nitrogen, so a small amount of refrigerant mixed in lets the detector find the escaping gas.

<!-- FACT-CHECK: electronic detectors sense refrigerant but not nitrogen, which is why a trace gas is added | epa608_test_topics Type 2 ranks the gases but gives no reason; the reason is general practice, SME pass -->

Two gases never go into a refrigeration system for a pressure test: **oxygen** and **compressed air**. The Core test topics call for nitrogen in their place. [VERIFY: epa608_test_topics (Core section, Safety)] Pressurized oxygen meeting compressor oil is a fire and explosion hazard, and shop air carries both oxygen and moisture into the circuit.

<!-- FACT-CHECK: oxygen plus oil under pressure can ignite or explode; shop air brings oxygen and moisture | epa608_test_topics Core "Safety" states nitrogen rather than oxygen or compressed air but not the reasons; SME pass; general safety knowledge -->

### Controlling the pressure

The pressure inside a full nitrogen cylinder is many times what a refrigeration circuit is designed to see. That is why the nitrogen always passes through a **pressure regulator**, with a **relief valve** in the setup to protect the system if the regulator fails or is set wrong. [VERIFY: epa608_test_topics (Core section, Safety)] Set the regulator no higher than the test pressure the equipment manufacturer allows for that system.

<!-- FACT-CHECK: nitrogen cylinder pressure exceeds system design pressure; test no higher than the manufacturer's allowed test pressure | epa608_test_topics Core "Safety" names the regulator and relief valve; the cylinder-pressure comparison and manufacturer limit are general practice, SME pass (no psig figure printed) -->

When the test is done, plain nitrogen can be released: nitrogen is on the regulation's list of substances exempt from the venting prohibition. [VERIFY: cfr40_82_154 ((a)(1)(ii))] Refrigerant is a different matter, so recover the system's charge before you open it and before the nitrogen goes in.

## Locating leaks during a leak inspection (II.1, II.2) {#ch09-leak-inspection-methods}

The regulation defines a **leak inspection** as an examination that finds **where** refrigerant is escaping. Ultrasonic testers, gas-imaging cameras, bubble solution where it suits the job, and a properly maintained electronic detector are all methods that can pinpoint the spot. [VERIFY: cfr40_82_152 (definitions, "Leak inspection")] Other checks only answer "is it leaking at all?": a standing pressure or vacuum test that decays, a look at the sight glass or the receiver level, a pressure reading, a charging chart. Those checks are allowed, but they have to be backed up by a method that finds the location. [VERIFY: cfr40_82_152 (definitions, "Leak inspection")]

A **standing pressure test** is the classic example of the second kind. You pressurize the system with nitrogen, isolate it, note the temperature, and come back hours later. If the pressure has fallen while the temperature held steady, gas is getting out somewhere, but the gauge cannot tell you whether it is a flare nut on the roof or a coil in the ceiling. Your next step is a locating method.

<!-- FACT-CHECK: standing pressure test procedure; pressure drop at steady temperature shows a leak but not its location | cfr40_82_152 "Leak inspection" classes pressure decay tests as whether-not-where; procedure details are general practice, SME pass -->

When a leak inspection is required under either federal leak-repair rule, a **certified technician** does it and chooses the methods that suit the appliance. [VERIFY: cfr40_82_157 (para. (d)(1), (g)(2))] [VERIFY: cfr40_84_106 (para. (d)(1), (g)(2))] The technician inspects every component that can be seen and reached. Three kinds of components are excused:

1. Components you cannot get at: wrapped in insulation, buried under ice on the outside of the equipment, underground, behind walls or otherwise out of reach.
2. Components that could be reached only by raising a person **more than two meters** above whatever surface supports them.
3. Components the site's own personnel judge unsafe to inspect.

[VERIFY: cfr40_82_157 (para. (g)(3))] [VERIFY: cfr40_84_106 (para. (g)(3))]

At the end of the inspection, the technician hands the owner or operator documentation that covers the inspection date, the methods used, a list of where each leak was found, and a signed statement that each part that could be seen and reached was checked. The owner keeps that record. [VERIFY: cfr40_82_157 (para. (l)(3))]

## Which leak-repair rule covers the appliance (II.2) {#ch09-which-rule}

Two federal programs now set leak-repair duties for stationary equipment, and the exam can ask about either. Before you answer any leak-repair question, sort the appliance by **what refrigerant it holds** and **how much**.

| | 40 CFR 82.157 (Clean Air Act section 608) | 40 CFR 84.106 (AIM Act) |
|---|---|---|
| Refrigerant | Class I or class II (CFCs and HCFCs such as R-12 and R-22), or a blend containing one | An HFC, or a substitute with a GWP above 53 |
| Full charge | 50 lb or more | 15 lb or more |
| In force | Current form as of April 10, 2020 | From January 1, 2026 |
| Left out | Appliances holding substitute refrigerants alone | Appliances charged with nothing but an ozone-depleting refrigerant; residential and light commercial air conditioners and heat pumps |

[VERIFY: cfr40_82_157 (para. (a))] [VERIFY: cfr40_84_106 (para. (a)(1)-(4))]

A few points decide most exam questions:

- **R-22 and R-12 stay with 82.157.** An appliance holding only an ozone-depleting refrigerant is outside 84.106, so an R-22 unit under 50 lb falls under neither program's leak-rate trigger. [VERIFY: cfr40_84_106 (para. (a)(3)(i))]
- **HFCs moved to 84.106.** Since the 2020 change, 82.157 does not reach appliances that hold substitute refrigerants alone, such as R-134a. From January 1, 2026, those appliances are covered by 84.106 once the full charge reaches 15 lb. [VERIFY: cfr40_82_157 (para. (a))] [VERIFY: cfr40_84_106 (para. (a)(4))]
- **The GWP line is 53.** A substitute whose GWP is 53 or lower is not covered by the AIM Act leak-repair rule at all. [VERIFY: cfr40_84_106 (para. (a)(2))] [VERIFY: hfc_err_fact_sheet_leak_repair_2026 (Summary of Leak Repair Requirements)]
- **Home and light-commercial comfort equipment is out of 84.106.** EPA's fact sheet describes that subsector as equipment that cools individual rooms, detached houses and small commercial buildings; chillers are a separate subsector and are covered. [VERIFY: hfc_err_fact_sheet_leak_repair_2026 (footnote 3)]
- **Each circuit counts alone.** In a system with several circuits, each independent circuit is its own appliance, so you compare each circuit's charge with the threshold, not the building's total. [VERIFY: cfr40_82_152 (definitions, "Appliance")]
- **The duties land on the owner or operator** unless the text says otherwise. [VERIFY: cfr40_82_157 (para. (a))]

## Leak-rate thresholds by appliance type (II.2) {#ch09-leak-rate-thresholds}

Both programs use the same three trigger rates. What changes between them is which appliances they reach, not the percentages.

| Appliance type | Trigger rate |
|---|---|
| Commercial refrigeration | 20 percent |
| Industrial process refrigeration | 30 percent |
| Comfort cooling, and any other covered appliance (84.106 also names refrigerated transport here) | 10 percent |

[VERIFY: cfr40_82_157 (para. (c)(2))] [VERIFY: cfr40_84_106 (para. (c)(2))]

Sorting the appliance into the right row is half the work:

- **Commercial refrigeration** serves retail food and cold storage: supermarket racks and cases, convenience store and restaurant coolers, and warehouses that keep meat, produce and dairy cold. [VERIFY: cfr40_82_152 (definitions, "Commercial refrigeration")]
- **Industrial process refrigeration** is complex, customized equipment tied directly to a process, such as chemical, pharmaceutical, petrochemical or manufacturing work. The definition adds industrial ice machines, equipment used directly in generating electricity, and ice rinks. If one appliance serves a process and something else, it counts as industrial process refrigeration when half or more of its operating capacity goes to the process. [VERIFY: cfr40_82_152 (definitions, "Industrial process refrigeration")]
- **Comfort cooling** is air conditioning that controls heat or humidity in occupied buildings, homes, offices and commercial buildings included. Chillers, commercial split systems and packaged rooftop units used that way are all comfort cooling. [VERIFY: cfr40_82_152 (definitions, "Comfort cooling")]

A rate counts only when the appliance goes **over** it. A calculated 10 percent on an office chiller sits at the comfort cooling trigger without exceeding it; 10.5 percent is over.

**Pending change, not law.** In May 2026, EPA proposed taking transport refrigeration units on trucks and in intermodal containers out of the 84.106 leak-repair program. As of the regulation text cached for this book, that exemption is only a proposal. [VERIFY: hfc_regulatory_actions_err (Excluding Road and Intermodal Transport Refrigeration Units)]

## Calculating the leak rate (II.2) {#ch09-leak-rate-calculation}

The **leak rate** is the share of the full charge, in percent, that an appliance would lose over 12 months if it kept leaking at its current pace. [VERIFY: cfr40_82_152 (definitions, "Leak rate")] It starts with the **full charge**, the amount the appliance needs for normal operation, which the owner may set from the manufacturer's figure, a calculation from component sizes and piping, actual measurements of refrigerant added or removed, or the midpoint of an established range. [VERIFY: cfr40_82_152 (definitions, "Full charge")]

**Who and when.** The person who puts refrigerant in or takes it out hands paperwork to the owner or operator when the job wraps up. The owner or operator then calculates a leak rate **after each refrigerant addition**, except for an addition made right after a retrofit, right after a new appliance is installed, or one that qualifies as a seasonal variance. [VERIFY: cfr40_82_157 (para. (b))] [VERIFY: cfr40_84_106 (para. (b))] A seasonal variance is refrigerant pulled out because the season changed and later put back in an amount no greater than what was removed, with both steps inside one 12-month span. [VERIFY: cfr40_82_152 (definitions, "Seasonal variance")]

**Two methods.** The regulation allows two calculations, and a facility must use one of them for all its covered appliances, not mix them. [VERIFY: cfr40_82_152 (definitions, "Leak rate")]

- **Annualizing method.** Take the pounds it took to restore the full charge and divide by the full-charge weight. Divide the days since refrigerant was last added, or 365 if that is shorter, by 365. Divide the first answer by the second, and multiply by 100. [VERIFY: cfr40_82_152 (definitions, "Leak rate" (1))]
- **Rolling average method.** Add up the pounds put in over the past 365 days, or over the shorter period back to the last follow-up verification test that confirmed all known leaks repaired. Divide that total by the full-charge weight, then multiply by 100. [VERIFY: cfr40_82_152 (definitions, "Leak rate" (2))]

Worked example with the annualizing method: a comfort cooling chiller holds a full charge of 600 lb of R-22, and the technician adds 45 lb. Refrigerant was last added 219 days ago. Then 45 / 600 = 0.075; 219 / 365 = 0.6; 0.075 / 0.6 = 0.125; and 0.125 x 100 = 12.5 percent, which is over the 10 percent comfort cooling rate in 82.157.

**The 2026 start-up rule for HFC appliances.** The first time an owner calculates a leak rate under 84.106 after January 1, 2026, the annualizing method uses 365 days as the time since the last addition, and the rolling average method counts only the pounds added since January 1, 2026. [VERIFY: cfr40_84_106 (para. (b)(1), (b)(2))] Additions made before the program started do not count against the appliance.

**Purged refrigerant.** Refrigerant that a purge system sends to destruction, with a verified efficiency of 98 percent or better, is left out of the annual leak rate. [VERIFY: cfr40_82_157 (para. (k))] [VERIFY: cfr40_84_106 (para. (k))]

## Repair deadlines and verification tests (II.2) {#ch09-repair-and-verification}

Once a calculation shows an appliance over its trigger rate, the clock starts on the day the refrigerant was added. The owner or operator has **30 days** to find and fix the leaks, or **120 days** when the repair requires an industrial process shutdown (a period when the process or the facility temporarily stops producing). [VERIFY: cfr40_82_157 (para. (d))] [VERIFY: cfr40_84_106 (para. (d))] [VERIFY: cfr40_82_152 (definitions, "Industrial process shutdown")] A certified technician first does a leak inspection to locate the leaks. Under 84.106 the text also says outright that the repairs themselves must be done by a certified technician. [VERIFY: cfr40_84_106 (para. (c)(1))]

**What counts as repaired.** The goal is to bring the leak rate **below** the trigger rate, not to zero, and the calculation at the next refrigerant addition confirms it. Under 82.157 the leaks are presumed fixed once a full 12 months pass after the repair with no refrigerant added, or when the required leak inspections find no leaks. [VERIFY: cfr40_82_157 (para. (d)(2))] Under 84.106 the 12 months run from the successful follow-up verification test, and a clean result from a required automatic leak detection system also counts. [VERIFY: cfr40_84_106 (para. (d)(2))]

**Two verification tests.** Each repaired leak is checked twice: an initial verification test, then a follow-up one. [VERIFY: cfr40_82_157 (para. (e))]

- The **initial verification test** falls inside the 30-day (or 120-day) window. If the repair did not require opening or evacuating the appliance, test after the repair work and before adding any refrigerant. If the repair needed the appliance or a section of it evacuated, test before any refrigerant goes back in. A failed test is not the end: you may repair and retest as many times as the window allows. [VERIFY: cfr40_82_157 (para. (e)(1))]
- The **follow-up verification test** comes no later than **10 days** after the initial test passes, or, when the appliance was evacuated for the repair, no later than 10 days after it is back to normal operating characteristics and conditions. [VERIFY: cfr40_82_157 (para. (e)(2))] [VERIFY: cfr40_84_106 (para. (e)(2))] Bubbles, electronic or ultrasonic detectors, pressure or vacuum tests, dye with a black light and handheld gas detectors are among the methods the regulation lists for it. [VERIFY: cfr40_82_152 (definitions, "Follow-up verification test")]

**Mothballing pauses the clock.** To mothball an appliance is to evacuate it (or the isolated leaking section) to at least atmospheric pressure and shut it down for the time being. While it sits mothballed, the repair, verification and extension deadlines stop running; they start again the day refrigerant is added back. [VERIFY: cfr40_82_152 (definitions, "Mothball")] [VERIFY: cfr40_82_157 (para. (d)(3))]

## Extensions to the repair deadline (II.2) {#ch09-repair-extensions}

Extensions are another Type II test topic. [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak repair requirements)] An owner or operator may take longer than 30 days (or 120) when at least one of these conditions applies:

- The appliance sits where radiological contamination exists, or shutting it down would directly cause it. The extra time is whatever a safe working environment requires.
- Other federal, state or local rules (84.106 adds Tribal rules) make the normal deadline impossible to meet.
- Parts that must be replaced cannot be obtained within the normal window. The extra time runs up to 30 days after the parts arrive, capped at **180 days** from the date the appliance went over its rate, or **270 days** when an industrial process shutdown is involved.

[VERIFY: cfr40_82_157 (para. (f)(1))] [VERIFY: cfr40_84_106 (para. (f)(1))]

An extension does not cover everything on the system. Leaks the technician identifies as major contributors to the excess loss, and that do not need the extra time, still have to be repaired and verified inside the original window. The owner documents every repair effort and why the deadline could not be met, and sends EPA the extension request within the same 30 days (or 120). [VERIFY: cfr40_82_157 (para. (f)(2)-(4))] EPA does not have to answer for the request to take effect; it stands unless EPA objects. [VERIFY: cfr40_82_157 (para. (f))] Under 84.106, the request goes in electronically and carries the signature of an authorized company official. [VERIFY: cfr40_84_106 (para. (f), (f)(4))]

## Retrofit or retirement plans (II.2) {#ch09-retrofit-retirement}

Repair is not the only path. An owner or operator has **30 days** to write a **retrofit or retirement plan** in any of these situations:

- The owner decides to retrofit (convert to another refrigerant) or retire the appliance instead of repairing it.
- The owner takes no action at all to find or fix the leaks.
- The appliance is still leaking above its rate after the required repairs and verification tests.

[VERIFY: cfr40_82_157 (para. (h)(1))] [VERIFY: cfr40_84_106 (para. (h)(1))]

The plan identifies the appliance and where it is, the refrigerant type and full charge now and (for a retrofit) after conversion, the conversion procedure, what happens to the recovered refrigerant and to a retired appliance, and a schedule. An authorized company official signs and dates it, and it stays at the appliance's site, on paper or electronically, ready for EPA to inspect on request. Any retrofit under the plan includes repairing every identified leak. [VERIFY: cfr40_82_157 (para. (h)(2)-(4))]

**The one-year schedule.** Unless extra time is granted, everything the plan calls for has to be complete no later than one year after the date on the plan. Under 82.157 the period may not stretch beyond 13 months after the plan first became required; under 84.106 the cap is 12 months from when it was finalized. [VERIFY: cfr40_82_157 (para. (h)(5)(i))] [VERIFY: cfr40_84_106 (para. (h)(5)(i))]

**Getting out of the plan.** If, no more than **180 days** after the plan is dated, the owner can show the appliance has dropped back under its trigger rate, and commits in writing to fix every leak found so far inside a year from the plan date, the owner may ask EPA for relief from retrofitting or retiring. EPA has 60 days to say no; otherwise the request stands approved. [VERIFY: cfr40_82_157 (para. (h)(5)(ii))]

**More than a year.** A request for more time on the one-year schedule goes to EPA no later than **seven months** after the owner learns the appliance went over its rate. Industrial process refrigeration owners can qualify when other laws make one year impossible, or when the new or retrofitted equipment is custom-built and the supplier quotes delivery more than 30 weeks out (the equipment then goes in within 120 days of delivery). [VERIFY: cfr40_82_157 (para. (i), (i)(2))] [VERIFY: cfr40_84_106 (para. (i), (i)(1))] Under 82.157, an owner who retires a leaking appliance and replaces it with one using a refrigerant exempted under 82.154(a) automatically gets 18 months. [VERIFY: cfr40_82_157 (para. (i)(1))]

## Follow-up leak inspections and automatic leak detection (II.2) {#ch09-follow-up-inspections}

An appliance that went over its rate is not finished with inspections when the repair passes. The owner or operator must have it leak-inspected on a schedule until the leak-rate calculations show it has stayed under its rate:

| Appliance | Inspection frequency | Until |
|---|---|---|
| Commercial refrigeration or industrial process refrigeration, 500 lb or more | Every three months | Four quarters in a row under the rate |
| Commercial refrigeration or industrial process refrigeration, from the rule's minimum (50 lb under 82.157, 15 lb under 84.106) up to 500 lb | Once a year | One year under the rate |
| Comfort cooling and all other covered appliances | Once a year | One year under the rate |

[VERIFY: cfr40_82_157 (para. (g)(1))] [VERIFY: cfr40_84_106 (para. (g)(1))] Under 84.106 the schedule starts on the day a follow-up verification test passes. [VERIFY: cfr40_84_106 (para. (g)(1)(i)-(iii))]

**Automatic leak detection as a substitute.** When an automatic leak detection setup keeps constant watch on part or all of an appliance, and it gets an audit or calibration each year, the parts it watches skip the quarterly or annual inspection visits. Anything the system does not watch is still inspected on schedule. [VERIFY: cfr40_82_157 (para. (g)(4), (g)(4)(iii))] A system under 82.157 that tracks the appliance's own conditions, rather than sampling the air, must alert the owner once the loss hits 50 lb or one-tenth of the full charge, taking the smaller of the two. [VERIFY: cfr40_82_157 (para. (g)(4)(ii))]

**When automatic leak detection is required.** The AIM Act rules make it mandatory, not optional, in two categories, commercial refrigeration and industrial process refrigeration, once an appliance's full charge reaches **1,500 lb or more** and its refrigerant contains an HFC (or a substitute whose GWP is over 53). [VERIFY: cfr40_84_108 ((a))] The deadline depends on when the appliance was installed: one installed on or after January 1, 2026 needs the system at installation or within 30 days of it, and one installed on or after January 1, 2017 but before January 1, 2026 needs it by January 1, 2027. [VERIFY: cfr40_84_108 ((b)(1), (b)(2))]

## Chronic leakers, purged refrigerant and records (II.2) {#ch09-chronic-leakers-records}

**Chronic leakers.** If an appliance loses refrigerant equal to **125 percent or more** of its full charge between January and December of one year, the owner or operator reports it to EPA by **March 1** of the following year, describing the efforts to find and fix the leaks. Under 82.157 the report applies to appliances with 50 lb or more of refrigerant; under 84.106 to appliances with 15 lb or more. [VERIFY: cfr40_82_157 (para. (j))] [VERIFY: cfr40_84_106 (para. (j))] Leak repair recordkeeping is itself a listed Type II topic. [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak repair requirements)]

**How long records are kept.** Records under either program are kept **at least three years**, on paper or electronically, unless a provision says otherwise. [VERIFY: cfr40_82_157 (para. (l))] [VERIFY: cfr40_84_106 (para. (l))] The full-charge record (owner, address, full charge and how it was determined, any range and its midpoint, and later revisions) is the exception: it stays on file until the appliance has been retired for three years. [VERIFY: cfr40_82_157 (para. (l)(1))] For HFC appliances of 15 lb or more, owners had to determine the full charge by January 1, 2026, or at installation for appliances installed after that date. [VERIFY: cfr40_84_106 (para. (l)(1))]

**What the technician hands over.** When someone other than the owner services a covered appliance, that person gives the owner a service record: which appliance and where, the date, the parts worked on, the type of work on each part, the name of the person doing it, and how much refrigerant of what type went in (or came out at disposal). The full charge and the leak rate with its method are the owner's entries, not the outside technician's. [VERIFY: cfr40_82_157 (para. (l)(2))] Technicians who perform leak inspections or verification tests also give the owner documentation of that work; for verification tests that means the appliance's location, the test dates, the repaired leaks tested, the types of test and the results. [VERIFY: cfr40_82_157 (para. (l)(3), (l)(5))]

This chapter teaches the two programs from the regulation text cached when the book was written. Both have changed in recent years, so check the current text of 40 CFR 82.157 and 84.106 before you rely on a deadline or threshold on the job, and confirm with your certifying program which version its test reflects.

### Practice set: leak signs, leak testing and leak inspections (Q1-Q20)

**Q1.** A technician is checking a rooftop unit that the owner says "isn't keeping up." Which reading most strongly suggests the unit has lost part of its refrigerant charge?

A. Superheat at the evaporator outlet running well above normal
B. A suction line that is cool and sweating near the compressor
C. Condenser discharge air several degrees warmer than outdoor air
D. A compressor oil level that holds steady in its sight glass

### Answer key
**Q1: A** — Correct: with charge missing, the liquid is used up partway through the evaporator, so the suction vapor leaves far above its saturation temperature, and EPA's test topics list excessive superheat as a sign of leakage [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: B describes a normally cool suction line on a working system; C is normal, since condenser air must leave warmer than the outdoor air; D is a healthy oil level, not evidence of a leak.

<!-- FACT-CHECK: cool sweating suction line, warm condenser discharge air and a steady oil level are normal running conditions | SME pass; general refrigeration practice -->
<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-signs -->

**Q2.** While tracing a leak on a hermetic condensing unit, a technician finds a damp, dirty film around one flare nut. Why does that film point to the leak?

A. Hermetic compressors push oil out through a relief port when charge runs low
B. Oil travels with refrigerant and stays behind where it escapes
C. Moisture in the air condenses on any fitting colder than the room
D. Leak-detection solution dries into an oily residue after it is sprayed

### Answer key
**Q2: B** — Correct: compressor oil circulates with the refrigerant, so escaping refrigerant carries oil out and leaves it as a film at the leak, which is why EPA names traces of oil as a leak sign on hermetic systems [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: A invents an oil relief port that releases oil as the charge drops; C describes condensation, which is water on a cold surface rather than an oily film at one joint; D blames the test solution, which does not leave an oily stain.

<!-- FACT-CHECK: oil circulates with refrigerant and stays at the leak point as a film | SME pass; general refrigeration practice -->
<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-signs -->

**Q3.** Why does a system that has leaked part of its charge usually show high superheat?

A. The reduced liquid supply boils away early in the coil, and the vapor keeps warming
B. The compressor slows down when the charge is low, which heats the suction vapor
C. Air drawn in at the leak raises the evaporator's boiling temperature
D. The metering device closes when it senses less refrigerant passing through

### Answer key
**Q3: A** — Correct: with less liquid feeding the evaporator, the refrigerant finishes boiling partway through the coil and the vapor picks up heat for the rest of it, which is the superheat sign EPA lists [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: B invents a compressor that changes speed with charge; C describes noncondensables, which show up as high pressure against the P-T chart rather than as the cause of superheat; D has the metering device closing, which is not what a short charge does.

<!-- FACT-CHECK: missing charge runs out partway through the coil, raising superheat | SME pass; general refrigeration physics -->
<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-signs -->

**Q4.** A technician reads 118 psig on the high side of a system and wants to compare it with a P-T table printed in psia. What absolute pressure should be looked up?

A. 103.3 psia
B. 132.7 psia
C. 147.9 psia
D. 236 psia

### Answer key
**Q4: B** — Correct: absolute pressure is gauge pressure plus 14.7, so 118 + 14.7 = 132.7 psia [VERIFY: epa608_test_topics (Type 2 High-Pressure, Refrigeration)]. Why not the others: A subtracts 14.7 instead of adding it; C adds 29.9, the standard atmosphere in inches of mercury, as if it were psi; D doubles the gauge reading, which has nothing to do with converting to absolute pressure.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch09-leak-signs -->

**Q5.** A technician finds an idle system with a missing nameplate. It has been off long enough to settle at a steady 75 °F. How can the technician identify the refrigerant before working on it?

A. Compare the standing pressure with each candidate's P-T value at 75 °F
B. Compare the running suction pressure with the condenser's rated maximum pressure
C. Check the color of the oil drained from the compressor crankcase
D. Weigh the charge and compare it with the size of the condensing unit

### Answer key
**Q5: A** — Correct: once liquid and vapor sit at a steady, known temperature, its pressure lines up with the chart value for that refrigerant, and EPA lists identifying the refrigerant in an appliance as a Type II topic [VERIFY: epa608_test_topics (Type 2 High-Pressure, Refrigeration)]. Why not the others: B uses a running pressure and a rating, neither of which identifies the gas; C relies on oil color, which tells you about the oil's condition and not the refrigerant; D uses charge weight, which depends on system size, not on which refrigerant it is.

<!-- FACT-CHECK: standing pressure at a steady known temperature identifies the refrigerant by P-T chart | SME pass; general refrigeration physics -->
<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch09-leak-signs -->

**Q6.** After a low-side leak is repaired, a system sits idle at a steady temperature. Its standing pressure is clearly higher than the P-T chart value for its refrigerant at that temperature. What is the most likely cause?

A. The system is still short of refrigerant after the repair
B. Moisture has frozen in the metering device
C. The gauge is reading in psia instead of psig
D. Air or other noncondensables entered through the leak

### Answer key
**Q6: D** — Correct: air stays a gas at these conditions and stacks its pressure onto the refrigerant's, and a standing pressure above the chart value points to noncondensables; P-T relationships are a Type II topic [VERIFY: epa608_test_topics (Type 2 High-Pressure, Refrigeration)]. Why not the others: A, a short charge, does not raise pressure above the chart while liquid is still present; B, frozen moisture, is a running restriction and would not raise a standing pressure; C is backward, because an ordinary manifold reads psig.

<!-- FACT-CHECK: noncondensables raise standing pressure above the P-T value; short charge with liquid present still follows the chart | SME pass; general refrigeration physics -->
<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch09-leak-signs -->

**Q7.** A P-T table printed in psia shows 85.6 psia for a refrigerant at the temperature a technician has measured. What should the technician's gauge read if the system holds only that refrigerant?

A. 70.9 psig
B. 85.6 psig
C. 100.3 psig
D. 115.5 psig

### Answer key
**Q7: A** — Correct: gauge pressure is absolute pressure minus 14.7, so 85.6 - 14.7 = 70.9 psig [VERIFY: epa608_test_topics (Type 2 High-Pressure, Refrigeration)]. Why not the others: B treats psia and psig as the same scale; C adds 14.7 when it should be subtracted; D adds 29.9, the standard atmosphere in inches of mercury, as if it were psi.

<!-- TAG: t2 | OUTLINE: II.5 | TEACH: ch09-leak-signs -->

**Q8.** EPA's Type II test topics name two clues that a high-pressure system is leaking. Which pair is it?

A. Low superheat and frost on the condenser coil
B. High subcooling and a sight glass that stays full
C. Excessive purging and rising evaporator pressure at rest
D. Too much superheat, plus oil traces on hermetic units

### Answer key
**Q8: D** — Correct: the Type II topics name high superheat, and oil traces on hermetic systems, as the leak signs [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: A names low superheat, the opposite of what a short charge produces; B names high subcooling and a full sight glass, which point away from a loss of charge; C describes excessive purging, the Type III sign that air is leaking into a low-pressure chiller.

<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-signs -->

**Q9.** A technician has just brazed a new section into the liquid line of an empty condensing unit. What should happen before the system is charged?

A. Pressurize the system with nitrogen and leak-test the repair
B. Charge it fully, then check the new joints with an electronic detector
C. Start the compressor and listen at the joints for escaping gas
D. Pull a vacuum and charge at once, since new braze joints rarely leak

### Answer key
**Q9: A** — Correct: EPA's Type II topics say to leak-test a system before it gets any charge, and nitrogen is the preferred test gas [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: B charges first, so a bad joint would release the new refrigerant; C runs the compressor on an empty, untested system; D skips the leak test on the assumption that new joints are tight.

<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-test-before-charging -->

**Q10.** A technician wants to use an electronic leak detector, which cannot sense plain nitrogen. Under EPA's ranking of leak-test gases, what is the next choice after nitrogen alone?

A. Compressed shop air with a trace of R-22
B. Pure R-22 vapor at normal system pressure
C. Nitrogen carrying a trace amount of R-22
D. Oxygen carrying a trace amount of R-22

### Answer key
**Q10: C** — Correct: the Type II topics rank nitrogen alone first and nitrogen with a trace quantity of R-22 next, ahead of pressurizing with refrigerant alone [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: A uses compressed air, which brings moisture and oxygen into the system; B uses pure refrigerant, which ranks below the nitrogen mixture; D uses oxygen, which can ignite with compressor oil under pressure.

<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-test-before-charging -->

**Q11.** Why must oxygen never be used to pressurize a refrigeration system for a leak test?

A. Oxygen is a regulated refrigerant that may not be released
B. Pressurized oxygen meeting the compressor oil may burn or explode
C. Electronic leak detectors give false alarms whenever oxygen is in the system
D. Oxygen condenses into a liquid at normal leak-test pressures

### Answer key
**Q11: B** — Correct: EPA's safety topics name nitrogen, not oxygen or compressed air, as the gas to use [VERIFY: epa608_test_topics (Core section, Safety)], because pressurized oxygen and oil are a fire and explosion hazard. Why not the others: A misclassifies oxygen as a regulated refrigerant; C invents a detector problem as the reason, when the hazard is fire and explosion; D claims oxygen liquefies at test pressure, which is not why it is forbidden.

<!-- FACT-CHECK: pressurized oxygen with compressor oil is a fire and explosion hazard | epa608_test_topics Core "Safety" states the practice only; reason is basic safety knowledge, left for the SME pass -->
<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-test-before-charging -->

**Q12.** A technician connects a nitrogen cylinder to a split system for a pressure test. Why must the nitrogen go through a pressure regulator and be protected by a relief valve?

A. The regulator adds the trace refrigerant an electronic detector needs
B. The regulator measures how fast the system is losing pressure
C. Nitrogen becomes flammable once it is above cylinder pressure
D. The cylinder's pressure is far above what the system is designed for

### Answer key
**Q12: D** — Correct: cylinder pressure is far above any system's design pressure, so EPA's safety topics require a pressure regulator and relief valve when using nitrogen [VERIFY: epa608_test_topics (Core section, Safety)]. Why not the others: A confuses the regulator with a trace-gas charge; B gives the regulator a measuring job it does not do; C is false, since nitrogen does not burn.

<!-- FACT-CHECK: a nitrogen cylinder's pressure exceeds system design pressure; nitrogen is not flammable | SME pass; general safety knowledge -->
<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-test-before-charging -->

**Q13.** According to EPA's Type II test topics, at what point should a high-pressure system be leak-tested?

A. After charging, by comparing running pressures with the P-T chart
B. At the next scheduled annual leak inspection, whatever the service done
C. Before the system is charged or recharged with refrigerant
D. Once the owner's leak-rate calculation shows a rate above the trigger

### Answer key
**Q13: C** — Correct: the Type II topics put the leak test ahead of any charge or recharge [VERIFY: epa608_test_topics (Type 2 High-Pressure, Leak Detection)]. Why not the others: A tests after charging, when any leak would already be releasing the new charge; B postpones the test to a schedule that applies only after a leak-rate exceedance; D ties testing to the leak-repair trigger, which is a separate requirement.

<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-test-before-charging -->

**Q14.** A technician recovered the refrigerant from a system, then pressure-tested it with plain nitrogen and found no leaks. May the nitrogen be released to the air?

A. No, it has to be pumped into a recovery cylinder first
B. Yes, nitrogen is exempt from the venting prohibition
C. No, it has to be shipped to a certified reclaimer
D. Yes, but EPA must be notified within 30 days

### Answer key
**Q14: B** — Correct: the regulation names "nitrogen in any application" in its own list of substances exempt from the venting prohibition, beside carbon dioxide and water [VERIFY: cfr40_82_154 ((a)(1)(ii))], so releasing test nitrogen breaks no rule. Why not the others: A treats nitrogen as if it were refrigerant that must be recovered; C sends nitrogen to a reclaimer, which processes refrigerant, not test gas; D invents a notice to EPA that no rule requires for releasing nitrogen.

<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-test-before-charging -->

**Q15.** A 300 lb R-22 office chiller has gone over its leak rate. Under 40 CFR 82.157, who must carry out the leak inspection that locates the leaks?

A. A certified technician, using methods the technician judges suitable
B. Any member of the owner's maintenance staff, certified or not
C. An EPA inspector, before any repair work begins
D. A field representative from the chiller's manufacturer

### Answer key
**Q15: A** — Correct: under 40 CFR 82.157, the leak inspection is a certified technician's job, and that technician picks methods that fit the appliance [VERIFY: cfr40_82_157 (para. (d)(1), (g)(2))]. Why not the others: B drops the certification requirement; C gives EPA a field role the rule does not assign; D names the manufacturer, which the rule does not require.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-inspection-methods -->

**Q16.** During a required leak inspection, which check, on its own, satisfies the regulation's description of a leak inspection?

A. Comparing operating pressures with the manufacturer's charging chart
B. Watching the sight glass for bubbles while the unit runs
C. Running an ultrasonic tester along every accessible joint
D. Holding a standing vacuum and watching for the gauge to rise

### Answer key
**Q16: C** — Correct: a leak inspection has to find where the leaks are, and ultrasonic testing is one of the locating methods the definition names [VERIFY: cfr40_82_152 (definitions, "Leak inspection")]. Why not the others: A compares pressures with a charging chart, which shows a loss but not where it is; B watches the sight glass, another check that cannot point to the leak; D holds a standing vacuum, a decay test that shows whether the system leaks but not the location.

<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-inspection-methods -->

**Q17.** A technician is doing the annual inspection of a 320 lb R-22 comfort cooling system under 40 CFR 82.157. One coil is mounted 4 meters above the roof deck and could be reached only from a lift. Must that coil be inspected?

A. Yes, because every component of the appliance has to be inspected
B. Yes, unless the owner signs a waiver at the end of the inspection
C. No, because coils are left out of required leak inspections
D. No, because it would mean raising a person more than two meters

### Answer key
**Q17: D** — Correct: a component a person could reach only by being lifted over two meters above the surface they stand on is excused from the inspection [VERIFY: cfr40_82_157 (para. (g)(3)(ii))]. Why not the others: A ignores the listed exceptions; B invents an owner waiver; C excludes coils as a class, when the exception depends on access, not on the type of component.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-inspection-methods -->

**Q18.** During a required leak inspection of a 700 lb R-22 process chiller, which component is excused from inspection?

A. The compressor, sitting in an open machine room
B. A rooftop condenser coil reached directly from the roof deck
C. A service valve at waist height in a mechanical room
D. A valve that site personnel have judged unsafe to inspect

### Answer key
**Q18: D** — Correct: components that are unsafe to inspect, as determined by site personnel, are one of the three listed exceptions [VERIFY: cfr40_82_157 (para. (g)(3)(iii))]. Why not the others: A is a compressor in an open machine room, plainly visible and within reach; B is a coil reached from the roof deck, so it is accessible; C is a valve at waist height, which is easy to inspect.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-inspection-methods -->

**Q19.** A technician finishes a required leak inspection on a supermarket's 450 lb R-22 system. Under 40 CFR 82.157, what documentation goes to the owner?

A. A copy of the technician's certification card for the owner to send to EPA
B. The date, methods, leak locations and a certification of what was inspected
C. The leak-rate calculation for the appliance, signed by the technician
D. A statement that the system was evacuated to the required level before repair

### Answer key
**Q19: B** — Correct: the inspection record covers the date, the methods used, the location of each leak found and a statement certifying that each part that could be seen and reached was checked, and the technician hands that to the owner [VERIFY: cfr40_82_157 (para. (l)(3))]. Why not the others: A sends a certification card to EPA, which nothing in the rule requires; C makes the technician responsible for the leak-rate calculation, which belongs to the owner; D describes an evacuation statement, not a leak inspection record.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-inspection-methods -->

**Q20.** A technician pressurizes a repaired system with nitrogen, isolates it, and returns six hours later. The temperature has not changed, but the pressure has dropped. What does that tell the technician?

A. The system is tight, since some drop is normal as nitrogen settles
B. A leak exists, but its location still has to be found
C. The leak is at the joint the technician repaired that day
D. The nitrogen has absorbed into the compressor oil, so there is no leak

### Answer key
**Q20: B** — Correct: a pressure drop at a steady temperature shows that gas is escaping, but a decay test only tells you whether there is a leak, so it must be followed by a method that locates it [VERIFY: cfr40_82_152 (definitions, "Leak inspection")]. Why not the others: A explains away a real loss of pressure; C assumes the location, which a pressure gauge cannot show; D invents an absorption effect to dismiss the drop.

<!-- FACT-CHECK: pressure drop at steady temperature indicates a leak | general practice, SME pass -->
<!-- TAG: t2 | OUTLINE: II.1 | TEACH: ch09-leak-inspection-methods -->

### Practice set: which rule, which rate, and the leak-rate calculation (Q21-Q43)

**Q21.** An office building's comfort cooling chiller holds a full charge of 300 lb of R-22, an HCFC. Which rule and trigger rate apply to it?

A. 40 CFR 84.106, at the 10 percent rate
B. 40 CFR 82.157, at the 20 percent rate
C. 40 CFR 82.157, at the 10 percent rate
D. Neither rule, since R-22 is being phased out

### Answer key
**Q21: C** — Correct: 40 CFR 82.157 reaches any appliance holding at least 50 lb of a CFC or HCFC (class I or II) refrigerant [VERIFY: cfr40_82_157 (para. (a))], and comfort cooling takes the 10 percent rate [VERIFY: cfr40_82_157 (para. (c)(2))]. Why not the others: A applies the AIM Act rule, which does not reach an appliance charged with nothing but an ozone-depleting refrigerant; B uses the commercial refrigeration rate for an office chiller; D assumes the phaseout ends leak-repair duties for equipment still in service.

<!-- FACT-CHECK: R-22 is HCFC-22, a class II substance | epa608_test_topics glossary "(HCFC)-22 (also called R-22)"; ods_phaseout_class_ii -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q22.** A split-system heat pump serving a single-family home holds 18 lb of R-410A, an HFC blend. In 2026, which leak-repair rule sets a trigger rate for it?

A. 40 CFR 82.157, at the 10 percent rate
B. Neither rule sets a rate for this heat pump
C. 40 CFR 84.106, with comfort cooling's 10 percent trigger
D. 40 CFR 84.106, at the 20 percent rate

### Answer key
**Q22: B** — Correct: 40 CFR 84.106 does not apply to the residential and light commercial air conditioning and heat pump subsector [VERIFY: cfr40_84_106 (para. (a)(3)(ii))], and 40 CFR 82.157 does not reach appliances holding only substitute refrigerants [VERIFY: cfr40_82_157 (para. (a))]. Why not the others: A applies the CFC/HCFC rule to an HFC appliance; C ignores the residential exclusion; D ignores the exclusion and also uses the commercial refrigeration rate.

<!-- FACT-CHECK: R-410A is a blend of two HFCs (HFC-32 and HFC-125, 50/50) | snap_blend_compositions R-410A row; SME pass -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q23.** A 200 lb R-134a chiller cools an office building. In what year did the leak-repair requirements of 40 CFR 84.106 begin to apply to it?

A. 2018
B. 2020
C. 2024
D. 2026

### Answer key
**Q23: D** — Correct: 40 CFR 84.106 states that its requirements apply as of January 1, 2026 [VERIFY: cfr40_84_106 (para. (a)(4))]. Why not the others: A is the year the sales restriction reached non-exempt substitutes; B is the year 82.157 was narrowed to class I and class II refrigerants (April 10, 2020); C is the year the rule that created 84.106 was published (October 11, 2024), not the date its requirements began to apply.

<!-- FACT-CHECK: January 1, 2018 sales-restriction date for non-exempt substitutes; ER&R final rule published October 11, 2024 | cfr40_82_154 (c)(1); hfc_err_fact_sheet_leak_repair_2026 (introduction) -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q24.** Under 40 CFR 84.106, an appliance that holds a substitute refrigerant (not an HFC and not ozone-depleting) is covered by the leak-repair rule only if the substitute's GWP is above what value?

A. 15
B. 30
C. 50
D. 53

### Answer key
**Q24: D** — Correct: the rule reaches a substitute only when its GWP is over 53 [VERIFY: cfr40_84_106 (para. (a)(2))]. Why not the others: A borrows the 15 lb charge threshold; B borrows the 30 percent industrial process rate; C borrows the 50 lb threshold from 40 CFR 82.157.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q25.** A small grocery's refrigeration system has two independent circuits, each holding 35 lb of R-22. How does 40 CFR 82.157 treat them?

A. As one 70 lb appliance at the 20 percent commercial rate
B. As two appliances, each below the rule's 50 lb threshold
C. As one appliance at the 10 percent rate because the total exceeds 50 lb
D. As covered by 40 CFR 84.106 because each circuit is under 50 lb

### Answer key
**Q25: B** — Correct: each independent circuit is a separate appliance [VERIFY: cfr40_82_152 (definitions, "Appliance")], and 40 CFR 82.157 applies at a full charge of 50 lb or more [VERIFY: cfr40_82_157 (para. (a))], so neither 35 lb circuit is covered. Why not the others: A adds the circuits together; C adds them and then picks the wrong rate for grocery equipment; D sends an R-22-only appliance to the AIM Act rule, which leaves it out.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q26.** A chemical plant's process cooling appliance holds 60 lb of R-12 (CFC-12). Which rule and trigger rate apply?

A. 40 CFR 84.106, at the 30 percent rate
B. 40 CFR 82.157, at the 20 percent rate
C. 40 CFR 84.106, with comfort cooling's 10 percent trigger
D. 40 CFR 82.157, at the 30 percent rate

### Answer key
**Q26: D** — Correct: a CFC appliance of 50 lb or more is that falls under 40 CFR 82.157 [VERIFY: cfr40_82_157 (para. (a))], and industrial process refrigeration takes the 30 percent rate [VERIFY: cfr40_82_157 (para. (c)(2))]. Why not the others: A sends a CFC-only appliance to the AIM Act rule, which leaves it out; B uses the commercial refrigeration rate for process cooling; C makes both mistakes, the wrong rule and the comfort cooling rate.

<!-- FACT-CHECK: R-12 is CFC-12, a class I substance | epa608_test_topics glossary "(CFC)-12 (also called R-12)" -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q27.** Unless a provision says otherwise, on whom do the requirements of 40 CFR 82.157 fall?

A. The technician who last serviced the appliance
B. The wholesaler that sold the refrigerant
C. The manufacturer of the appliance
D. The owner or operator of the appliance

### Answer key
**Q27: D** — Correct: the section's duties fall on the appliance's owner or operator wherever the text does not name someone else [VERIFY: cfr40_82_157 (para. (a))]. Why not the others: A puts the duties on the technician, whose role is inspection, repair and documentation; B names the seller, whom this section does not address; C names the manufacturer, which the leak-repair section does not regulate.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q28.** A cold storage warehouse system holds 900 lb of a substitute refrigerant that contains no HFC and no ozone-depleting substance; its GWP is 1. Which leak-repair requirements apply?

A. 40 CFR 84.106, at the 20 percent rate
B. 40 CFR 82.157, at the 20 percent rate
C. Neither rule's leak-repair requirements
D. 40 CFR 84.106, with comfort cooling's 10 percent trigger

### Answer key
**Q28: C** — Correct: 40 CFR 82.157 does not apply to appliances holding substitute refrigerants alone [VERIFY: cfr40_82_157 (para. (a))], and 40 CFR 84.106 covers a substitute only when its GWP is over 53 [VERIFY: cfr40_84_106 (para. (a)(2))]. Why not the others: A ignores the GWP limit of the AIM Act rule; B applies the CFC/HCFC rule to a substitute; D ignores the GWP limit and also uses the comfort cooling rate for cold storage.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-which-rule -->

**Q29.** A supermarket's display-case rack holds 150 lb of R-22. What trigger rate applies under 40 CFR 82.157?

A. 10 percent
B. 20 percent
C. 30 percent
D. 50 percent

### Answer key
**Q29: B** — Correct: supermarket equipment is commercial refrigeration [VERIFY: cfr40_82_152 (definitions, "Commercial refrigeration")], which carries the 20 percent rate [VERIFY: cfr40_82_157 (para. (c)(2))]. Why not the others: A is the comfort cooling rate; C is the industrial process rate; D confuses the 50 lb charge threshold with a leak rate.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q30.** An ice rink's refrigeration system holds 400 lb of R-22. What trigger rate applies under 40 CFR 82.157?

A. 10 percent
B. 20 percent
C. 30 percent
D. 50 percent

### Answer key
**Q30: C** — Correct: the definition of industrial process refrigeration includes ice rinks [VERIFY: cfr40_82_152 (definitions, "Industrial process refrigeration")], and that category carries the 30 percent rate [VERIFY: cfr40_82_157 (para. (c)(2))]. Why not the others: A treats the rink as comfort cooling; B treats it as commercial refrigeration; D confuses the 50 lb charge threshold with a leak rate.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q31.** An office tower's chiller holds 500 lb of R-134a, an HFC. In 2026, which rule and trigger rate apply?

A. 40 CFR 82.157, at the 20 percent rate
B. 40 CFR 82.157, at the 10 percent rate
C. 40 CFR 84.106, at the 10 percent rate
D. 40 CFR 84.106, at the 30 percent industrial process rate

### Answer key
**Q31: C** — Correct: an HFC appliance of 15 lb or more falls under 40 CFR 84.106 from January 1, 2026 [VERIFY: cfr40_84_106 (para. (a))], and a chiller cooling an occupied building is comfort cooling at 10 percent [VERIFY: cfr40_84_106 (para. (c)(2))]. Why not the others: A applies 40 CFR 82.157, which no longer covers appliances holding only substitutes, and uses the commercial rate as well; B picks the right rate under the wrong rule, since 40 CFR 82.157 no longer reaches this chiller; D uses the industrial process rate for building comfort cooling.

<!-- FACT-CHECK: R-134a is an HFC | epa608_test_topics glossary "(HFC)-134a (also called R-134a)" -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q32.** At a food plant, one 800 lb R-22 appliance spends 60 percent of its operating capacity chilling a production process and 40 percent cooling the plant's offices. How is it classified for leak repair?

A. As industrial process refrigeration, at the 30 percent rate
B. As comfort cooling, at the 10 percent rate, because it cools offices
C. As commercial refrigeration, at the 20 percent rate, because it serves food
D. As two appliances, each with its own rate for its share of the load

### Answer key
**Q32: A** — Correct: an appliance used for both purposes counts as industrial process refrigeration when at least half its operating capacity serves the process [VERIFY: cfr40_82_152 (definitions, "Industrial process refrigeration")], and that category carries the 30 percent rate [VERIFY: cfr40_82_157 (para. (c)(2))]. Why not the others: B lets the smaller office load decide; C calls a production process commercial refrigeration, which covers retail food and cold storage; D splits one appliance, which the definition does not do.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q33.** Which of these appliances belongs in the commercial refrigeration category?

A. A chiller that cools a hospital's patient floors
B. A system that makes the ice for a hockey rink
C. A chiller tied directly to a power plant's generating process
D. A warehouse system that keeps produce and dairy cold

### Answer key
**Q33: D** — Correct: commercial refrigeration covers retail food and cold storage, including equipment that stores meat, produce and dairy [VERIFY: cfr40_82_152 (definitions, "Commercial refrigeration")]. Why not the others: A is comfort cooling for an occupied building; B is industrial process refrigeration, since that definition names ice rinks; C is industrial process refrigeration too, since the definition names equipment used directly in generating electricity.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q34.** A hospital's packaged rooftop units cool its patient wings, and each holds 60 lb of R-22. What trigger rate applies to each unit under 40 CFR 82.157?

A. 20 percent, because a hospital is a commercial building
B. 10 percent, because they are comfort cooling appliances
C. 30 percent, because hospital work is a critical process
D. No rate, because packaged rooftop units are left out of the rule

### Answer key
**Q34: B** — Correct: comfort cooling includes packaged rooftop units that cool occupied buildings [VERIFY: cfr40_82_152 (definitions, "Comfort cooling")], and comfort cooling carries the 10 percent rate [VERIFY: cfr40_82_157 (para. (c)(2))]. Why not the others: A confuses a commercial building with the commercial refrigeration category; C treats patient care as industrial process refrigeration; D is wrong because rooftop units are named in the comfort cooling definition.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q35.** In 2026, which of these appliances is subject to a leak-repair trigger rate?

A. A convenience store walk-in holding 45 lb of R-22
B. A restaurant reach-in cooler holding 12 lb of R-134a
C. A single-family home's split system holding 30 lb of R-410A, an HFC blend
D. A restaurant walk-in freezer holding 18 lb of R-404A, an HFC blend

### Answer key
**Q35: D** — Correct: an HFC appliance with 15 lb or more is covered by 40 CFR 84.106 from January 1, 2026 [VERIFY: cfr40_84_106 (para. (a))], and a restaurant freezer takes the 20 percent commercial refrigeration rate [VERIFY: cfr40_84_106 (para. (c)(2))]. Why not the others: A is an R-22 appliance under the 50 lb threshold in 40 CFR 82.157; B is under the 15 lb threshold in 40 CFR 84.106; C is residential air conditioning, which 40 CFR 84.106 excludes.

<!-- FACT-CHECK: R-404A is a blend of HFCs (HFC-125, HFC-143a, HFC-134a) | snap_blend_compositions R-404A row; SME pass -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q36.** As 40 CFR 84.106 is currently written, which trigger rate does it list for refrigerated transport appliances?

A. 10 percent
B. 20 percent
C. 30 percent
D. 50 percent

### Answer key
**Q36: A** — Correct: 40 CFR 84.106 groups refrigerated transport appliances with comfort cooling and other appliances at the 10 percent rate [VERIFY: cfr40_84_106 (para. (c)(2)(iii))]; a May 2026 proposal would exempt road and intermodal units, but it is not final. Why not the others: B is the commercial refrigeration rate; C is the industrial process rate; D confuses the 50 lb charge threshold of 40 CFR 82.157 with a leak rate.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->

**Q37.** An office chiller that falls under 40 CFR 82.157 has a full charge of 500 lb of R-22. A technician adds 40 lb to restore the full charge; refrigerant was last added 146 days earlier. Using the annualizing method, what is the leak rate?

A. 8 percent
B. 20 percent
C. 21.7 percent
D. 50 percent

### Answer key
**Q37: B** — Correct: 40 / 500 = 0.08; 146 / 365 = 0.4; 0.08 / 0.4 = 0.2; and 0.2 x 100 = 20 percent [VERIFY: cfr40_82_152 (definitions, "Leak rate" (1))], which is over the 10 percent comfort cooling rate. Why not the others: A stops after the first step and never adjusts for the 146 days; C divides by the 460 lb left in the system instead of the full charge, since 40 / 460 = 0.087; D divides by the time fraction twice.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

**Q38.** A supermarket rack holds a full charge of 400 lb of R-404A, an HFC blend, and the owner uses the rolling average method. The owner added 40 lb in October 2025 and 60 lb in March 2026. The March addition is the first calculation under 40 CFR 84.106. What leak rate results?

A. 10 percent
B. 12.5 percent
C. 15 percent
D. 25 percent

### Answer key
**Q38: C** — Correct: for the first rolling-average calculation after January 1, 2026, only the pounds added since that date count [VERIFY: cfr40_84_106 (para. (b)(2))], so 60 / 400 x 100 = 15 percent. Why not the others: A uses the 2025 addition, which falls before the program started; B averages the two additions to 50 lb and then works 50 / 400 x 100 = 12.5, mixing in the 2025 pounds; D adds both additions, 100 / 400 x 100 = 25, counting the 2025 pounds the rule tells you to leave out.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

**Q39.** A cold storage system holds 200 lb of R-134a. Refrigerant was last added in August 2025, and in February 2026 the owner makes the first annualizing calculation under 40 CFR 84.106. What figure goes in for the days since the last addition?

A. The actual number of days back to the previous summer's addition
B. The number of days elapsed since the AIM Act program's start date
C. 365 days, as the rule directs for that first calculation
D. The length of the ordinary repair period after an exceedance

### Answer key
**Q39: C** — Correct: for the first annualizing calculation after January 1, 2026, the owner substitutes 365 days as the time since the last addition [VERIFY: cfr40_84_106 (para. (b)(1))]. Why not the others: A uses the real gap, which the start-up rule replaces; B counts from the program start date, which the rule does not use for this step; D borrows the repair deadline, which is not part of the calculation.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

**Q40.** The owner of a 300 lb R-22 chiller that falls under 40 CFR 82.157 does **NOT** have to calculate a leak rate after a refrigerant addition in which case?

A. The addition is smaller than 5 lb
B. The addition is made right after the chiller was retrofitted
C. The technician who added it works for the building owner
D. The addition is made by a different contractor than the usual one

### Answer key
**Q40: B** — Correct: an addition made immediately following a retrofit is one of the exceptions, along with a new installation and a seasonal variance [VERIFY: cfr40_82_157 (para. (b))]. Why not the others: A invents a minimum addition size; C and D make the duty depend on who adds the refrigerant, which the rule does not do.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

**Q41.** A facility has three appliances that fall under 40 CFR 82.157. May the owner use the annualizing method on one and the rolling average method on the other two?

A. Yes, choosing whichever method gives each appliance the lower leak rate
B. Yes, as long as EPA is notified of the choice in advance
C. Yes, when the appliances fall into different appliance categories
D. No, the facility uses one method for all of its covered appliances

### Answer key
**Q41: D** — Correct: the definition of leak rate requires the same method for all appliances subject to leak repair at an operating facility [VERIFY: cfr40_82_152 (definitions, "Leak rate")]. Why not the others: A lets the owner pick the method that hides a leak; B invents a notification that makes mixing allowed; C makes the method depend on appliance type, which the definition does not do.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

**Q42.** When an owner calculates an annual leak rate under 40 CFR 82.157, purged refrigerant may be left out of the calculation if it is handled in which way?

A. Destroyed at a verifiable efficiency of 90 percent or better
B. Destroyed at a verifiable efficiency of 98 percent or better
C. Sent to a certified reclaimer to be cleaned to the purity standard and resold
D. Released through a purge unit that meets ASHRAE Standard 15

### Answer key
**Q42: B** — Correct: purged refrigerant that is destroyed, with the efficiency verified at 98 percent or better, is left out of the leak rate [VERIFY: cfr40_82_157 (para. (k))]. Why not the others: A sets the efficiency bar lower than the rule's 98 percent; C describes reclamation, which the exclusion does not cover; D describes releasing refrigerant, which counts as loss rather than destruction.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

**Q43.** A comfort cooling chiller that falls under 40 CFR 82.157 holds a full charge of 250 lb of R-22. Within the past 365 days the owner added 20 lb in February; a follow-up verification test in April showed every identified leak repaired; then 15 lb went in during September and 12 lb in November. Using the rolling average method at the November addition, what is the leak rate?

A. 4.8 percent
B. 8 percent
C. 10.8 percent
D. 18.8 percent

### Answer key
**Q43: C** — Correct: the rolling average counts pounds back to the last follow-up verification test that passed, when that is less than a year ago [VERIFY: cfr40_82_152 (definitions, "Leak rate" (2))], so 15 + 12 = 27 lb and 27 / 250 x 100 = 10.8 percent, just over the 10 percent comfort cooling rate. Why not the others: A counts only the November addition; B counts only the February addition, which came before the verification test; D counts all three additions, ignoring the reset after the April test.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-calculation -->

### Practice set: repairs, extensions, plans, inspections and records (Q44-Q70)

**Q44.** A supermarket's 350 lb R-22 rack is found leaking at 28 percent when refrigerant is added on a Monday. No industrial process shutdown is involved. Under 40 CFR 82.157, how long does the owner have to identify and repair the leaks?

A. 30 days
B. 60 days
C. 90 days
D. 120 days

### Answer key
**Q44: A** — Correct: leaks must be found and fixed inside 30 days, counted from the day refrigerant goes into an appliance that is over its rate [VERIFY: cfr40_82_157 (para. (d))]. Why not the others: B doubles the 30-day repair period; C triples it; D is the period allowed only when an industrial process shutdown is required.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q45.** A pharmaceutical plant's 900 lb R-134a process chiller exceeds its leak rate in 2026, and repairing it requires shutting down the production process. How long does 40 CFR 84.106 allow for the repair?

A. 60 days
B. 120 days
C. 180 days
D. 270 days

### Answer key
**Q45: B** — Correct: the repair period is 120 days when an industrial process shutdown is required [VERIFY: cfr40_84_106 (para. (d))]. Why not the others: A doubles the ordinary 30-day period instead of using the shutdown period; C is the outer limit of a parts-delay extension without a shutdown; D is the outer limit of a parts-delay extension with a shutdown, not the base repair period.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q46.** To replace a leaking coil on a 220 lb R-22 comfort cooling system, a technician evacuated part of the system. Under 40 CFR 82.157, when is the initial verification test done?

A. Before any refrigerant goes back into the appliance
B. Within 10 days after the appliance returns to normal operation
C. At the next scheduled annual leak inspection
D. After recharging, using an electronic detector on the new joints

### Answer key
**Q46: A** — Correct: for repairs that required evacuating the appliance or a portion of it, the initial verification test is performed before adding any refrigerant [VERIFY: cfr40_82_157 (para. (e)(1)(ii))]. Why not the others: B describes the follow-up verification test; C waits for a later inspection schedule instead of verifying the repair; D adds refrigerant before verifying, the order the rule reverses.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q47.** A technician completed a successful initial verification test on a repaired 260 lb R-22 cold storage system that did not need to be evacuated. Under 40 CFR 82.157, within how many days must the follow-up verification test be done?

A. 5 days
B. 7 days
C. 10 days
D. 30 days

### Answer key
**Q47: C** — Correct: the follow-up verification test is due no later than 10 days after the initial test passes [VERIFY: cfr40_82_157 (para. (e)(2))]. Why not the others: A cuts the 10-day window in half; B shortens it to a week, a period the rule does not use; D borrows the 30-day repair period.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q48.** Leaks on a 180 lb R-22 restaurant refrigeration system were repaired under 40 CFR 82.157. When are those leaks presumed to be repaired?

A. When 30 days pass after the repair without a service call
B. When 90 days pass after the repair with no drop in suction pressure
C. When no refrigerant is added for 12 months, or required inspections find no leaks
D. As soon as the initial verification test passes, with no further checks

### Answer key
**Q48: C** — Correct: the leaks are presumed repaired once 12 months pass after the repair with no refrigerant added, or when the required inspections turn up no leaks [VERIFY: cfr40_82_157 (para. (d)(2))]. Why not the others: A uses the 30-day repair period as if it proved the repair; B invents a 90-day pressure test; D skips the follow-up test and the 12-month presumption.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q49.** A 400 lb R-134a office chiller is over its leak rate in 2026. Before the repair deadline, the owner has the leaking section evacuated to atmospheric pressure and shuts the chiller down until next year's budget. What happens to the repair deadline?

A. It pauses, and starts again the day refrigerant is added back
B. It keeps running, so the owner misses the deadline
C. It ends, because shutting the chiller down counts as retiring it
D. It is replaced by a 10-day deadline to request an extension

### Answer key
**Q49: A** — Correct: evacuating to at least atmospheric pressure and temporarily shutting down is mothballing [VERIFY: cfr40_84_102 ("Mothball")], and the deadlines are suspended while mothballed and resume the day refrigerant is added [VERIFY: cfr40_84_106 (para. (d)(3))]. Why not the others: B ignores the suspension; C treats a temporary shutdown as retirement; D invents a 10-day extension deadline.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q50.** The owner of a 500 lb R-22 cold storage system asks what the repairs must achieve under 40 CFR 82.157. What is the standard?

A. Get the leak rate under the applicable rate, as the next calculation will confirm
B. Hold a standing vacuum for 24 hours without any rise on the gauge
C. Bring the leak rate down to 0 percent before the system returns to service
D. Obtain an EPA inspector's sign-off before refrigerant is added

### Answer key
**Q50: A** — Correct: leaks must be repaired so the leak rate falls below the applicable rate, confirmed by the calculation at the next refrigerant addition [VERIFY: cfr40_82_157 (para. (d)(2))]. Why not the others: B sets a vacuum standard the rule does not contain; C demands zero leakage, which the rule does not require; D invents an EPA sign-off.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q51.** A grocery's rack holding 250 lb of R-404A, an HFC blend, is over its leak rate in 2026. The owner wants an uncertified maintenance worker to make the repairs. What does 40 CFR 84.106 say?

A. Anyone the owner supervises may repair it
B. The worker may repair it if a certified technician signs the records later
C. The appliance's manufacturer has to make the repairs
D. The repairs have to be done by a certified technician

### Answer key
**Q51: D** — Correct: under 40 CFR 84.106 the repair work itself is a job for a certified technician [VERIFY: cfr40_84_106 (para. (c)(1))]. Why not the others: A drops the certification requirement; B lets an after-the-fact signature stand in for certification; C names the manufacturer, which the rule does not require.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-and-verification -->

**Q52.** A 600 lb R-22 supermarket rack is over its rate, and a needed compressor part cannot be delivered within 30 days. No industrial process shutdown is involved. Under a parts-availability extension in 40 CFR 82.157, what is the latest the repair may run from the date the appliance exceeded its rate?

A. 180 days
B. 270 days
C. 365 days
D. 540 days

### Answer key
**Q52: A** — Correct: additional time runs up to 30 days after the parts arrive, not to exceed 180 days from the date the appliance exceeded its rate [VERIFY: cfr40_82_157 (para. (f)(1)(iii))]. Why not the others: B is the limit that applies only with an industrial process shutdown; C borrows the one-year retrofit schedule; D is roughly the 18-month retirement allowance, which is a different provision.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-extensions -->

**Q53.** Which situation lets the owner of a 300 lb R-22 cold storage system take longer than 30 days on the leak repairs under 40 CFR 82.157?

A. Replacement components cannot be obtained within the 30 days
B. The repair cost is more than the owner budgeted for the year
C. The owner's usual contractor is booked for the next six weeks
D. Refrigerant prices have risen since the leak was found

### Answer key
**Q53: A** — Correct: parts that are not available within the repair period are one of the listed grounds for extra time, along with radiological contamination and conflicting federal, state or local rules [VERIFY: cfr40_82_157 (para. (f)(1))]. Why not the others: B is a budget problem, which is not one of the listed conditions; C is a contractor's scheduling problem, also missing from the list; D is a price change, which the rule does not treat as grounds for more time.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-extensions -->

**Q54.** A 600 lb R-22 supermarket system is over its rate. A compressor valve is on backorder, but the technician has also found two leaking flare fittings that can be fixed today and that account for much of the loss. Under 40 CFR 82.157, what happens to those flare leaks?

A. They wait and are repaired with the valve when it arrives
B. They are repaired and verified within the original 30-day period
C. They may be repaired any time within 180 days of the exceedance
D. They are left alone unless the leak rate stays over the trigger

### Answer key
**Q54: B** — Correct: leaks the technician flags as major contributors to the excess loss, and that can be fixed without waiting, have to be repaired, and the repair verified, inside the first 30 days [VERIFY: cfr40_82_157 (para. (f)(2))]. Why not the others: A lets the backorder delay repairs that can be done now; C applies the parts-delay limit to leaks that need no parts; D leaves known leaks unrepaired.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-extensions -->

**Q55.** The owner of a 700 lb R-22 process chiller needs more time to repair leaks and qualifies for an extension under 40 CFR 82.157. When is the request sent, and when is it approved? No industrial process shutdown is involved.

A. Within 10 days of the exceedance, and work stops until EPA approves it in writing
B. Within 120 days of the exceedance, once the repairs are finished
C. Within 30 days of the exceedance, and it takes effect after written EPA approval
D. Within 30 days of the exceedance, and it is approved unless EPA says otherwise

### Answer key
**Q55: D** — Correct: the request goes to EPA within 30 days of the appliance exceeding its rate (120 days with an industrial process shutdown), and it stands as approved unless EPA objects [VERIFY: cfr40_82_157 (para. (f), (f)(4))]. Why not the others: A uses a 10-day period and halts the work; B uses the shutdown period, which does not apply here, and files after the repairs are done; C requires written approval that the rule does not call for.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-extensions -->

**Q56.** A 500 lb R-22 chiller serves a facility where shutting the chiller down would directly lead to radiological contamination. How does 40 CFR 82.157 treat its repair deadline?

A. Extra time is allowed, as much as safe repair work at the site requires
B. The chiller is exempt from leak repair for as long as it operates
C. The 30-day deadline still applies, with no exceptions
D. The owner must retire the chiller within one year instead of repairing it

### Answer key
**Q56: A** — Correct: radiological contamination is a listed ground for extra time, and the rule allows as much as it takes to do the repair work where people can work safely [VERIFY: cfr40_82_157 (para. (f)(1)(i))]. Why not the others: B turns an extension into a permanent exemption; C ignores the listed exception; D forces retirement, which the rule does not require in this case.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-repair-extensions -->

**Q57.** A grocery rack holding 300 lb of R-404A, an HFC blend, and covered by 40 CFR 84.106 is still leaking above its rate after the required repairs and both verification tests. What must the owner do next?

A. Keep adding refrigerant and recalculate the leak rate each month
B. Apply to EPA for a waiver from the leak-repair requirements
C. File a chronic-leaker report with EPA within 30 days
D. Write a retrofit or retirement plan inside 30 days

### Answer key
**Q57: D** — Correct: an appliance that continues to leak above its rate after the required repairs and verification tests means a retrofit or retirement plan is due inside 30 days [VERIFY: cfr40_84_106 (para. (h)(1)(iii))]. Why not the others: A keeps topping off a leaking system; B invents a waiver; C confuses this trigger with the chronic-leaker report, which is due by March 1 for leaks of 125 percent or more in a year.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-retrofit-retirement -->

**Q58.** The owner of a 400 lb R-22 comfort cooling chiller that falls under 40 CFR 82.157 signs a retirement plan. Unless more time is granted, how long does the owner have to finish the work under the plan, counted from the plan's date?

A. 6 months
B. 9 months
C. 12 months
D. 18 months

### Answer key
**Q58: C** — Correct: unless more time is granted, the plan's work has to be complete one year after the date on the plan [VERIFY: cfr40_82_157 (para. (h)(5)(i))]. Why not the others: A confuses the plan schedule with the 180-day window for seeking relief; B confuses it with the ninth-month deadline for asking to extend an extension; D is the automatic 18 months that applies only when the replacement uses an exempt substitute.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-retrofit-retirement -->

**Q59.** Where must a signed retrofit or retirement plan for a 350 lb R-22 appliance be kept under 40 CFR 82.157?

A. Mailed to EPA within 30 days of being signed
B. Kept by the technician who performed the leak inspection
C. At the appliance's site, on paper or electronically, available to EPA
D. Filed with the state environmental agency where the appliance operates

### Answer key
**Q59: C** — Correct: the plan carries a date and an authorized company official's signature, and it is kept where the appliance is, on paper or electronically, so EPA can inspect it on request [VERIFY: cfr40_82_157 (para. (h)(3))]. Why not the others: A requires mailing the plan, when the rule requires it to be available on request; B hands the owner's record to the technician; D invents a state filing.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-retrofit-retirement -->

**Q60.** After writing a retrofit plan for a 600 lb R-22 cold storage system, the owner finds the leak rate is now below the trigger. Under 40 CFR 82.157, within how many days of the plan's date must the owner establish this to ask EPA for relief from the plan?

A. 90 days
B. 180 days
C. 270 days
D. 365 days

### Answer key
**Q60: B** — Correct: relief from retrofitting or retiring is available when the owner shows, no more than 180 days after the plan is dated, that the appliance is back under its rate, and commits in writing to fixing every leak found within a year [VERIFY: cfr40_82_157 (para. (h)(5)(ii))]. Why not the others: A halves the window; C borrows the 270-day shutdown limit from the repair extensions; D uses the full one-year plan schedule.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-retrofit-retirement -->

**Q61.** Which owner may ask EPA for more than one year to complete a retrofit or retirement under 40 CFR 82.157?

A. An office owner who would rather wait for lower equipment prices
B. A supermarket owner waiting to see how refrigerant prices change
C. A process plant whose custom-built replacement has a quoted delivery over 30 weeks
D. A comfort cooling owner who has not yet chosen a contractor

### Answer key
**Q61: C** — Correct: industrial process refrigeration owners may request more time when the new or retrofitted equipment is custom-built and the supplier quotes delivery of more than 30 weeks, with the request sent within seven months of discovering the exceedance [VERIFY: cfr40_82_157 (para. (i), (i)(2)(ii))]. Why not the others: A is a preference to wait for prices, not a listed ground; B is a wait on refrigerant costs, also not listed; D is a contractor choice still unmade, which the rule does not recognize.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-retrofit-retirement -->

**Q62.** A cold storage warehouse system holds 650 lb of R-22 and exceeded its leak rate under 40 CFR 82.157. After the repairs, how often must it be leak-inspected?

A. Every three months, until four quarters in a row stay under the rate
B. Once each calendar year, until one full year of calculations stays under the rate
C. Every month, for the twelve months after the repair
D. Not at all, once both verification tests have passed

### Answer key
**Q62: A** — Correct: commercial refrigeration and industrial process appliances holding 500 lb or more get an inspection each quarter until four straight quarters show no exceedance [VERIFY: cfr40_82_157 (para. (g)(1)(i))]. Why not the others: B is the schedule for smaller commercial and process appliances and for comfort cooling; C invents a monthly schedule; D ends inspections that the rule requires after an exceedance.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-follow-up-inspections -->

**Q63.** A supermarket rack holding 120 lb of R-404A, an HFC blend, exceeded its leak rate in 2026 and was repaired under 40 CFR 84.106. How often must it be leak-inspected afterward?

A. Every three months, until four quarters in a row stay under the rate
B. Every month, until the owner's next leak-rate calculation comes back under
C. Once a year after the follow-up test, until a year stays under the rate
D. Not at all, because it holds less than 500 lb

### Answer key
**Q63: C** — Correct: commercial refrigeration appliances with 15 lb or more but less than 500 lb get one inspection a year, counted from the follow-up test that passed, until a full year shows no exceedance [VERIFY: cfr40_84_106 (para. (g)(1)(ii))]. Why not the others: A is the schedule for 500 lb and up; B invents a monthly schedule; D treats 500 lb as a floor for inspections instead of the dividing line between schedules.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-follow-up-inspections -->

**Q64.** The owner of a 900 lb R-22 cold storage system has an automatic leak detection system that monitors the whole appliance and is calibrated every year. How does that affect the scheduled leak inspections under 40 CFR 82.157?

A. Quarterly inspections continue, and the monitoring is an added layer
B. The monitored parts no longer need the quarterly or annual inspection visits
C. The system also replaces the initial and follow-up verification tests
D. Inspections stop only after EPA approves the system in writing

### Answer key
**Q64: B** — Correct: parts of an appliance under continuous watch by an automatic leak detection system, audited or calibrated once a year, skip the quarterly or annual inspection visits [VERIFY: cfr40_82_157 (para. (g)(4))]. Why not the others: A ignores the relief the rule grants; C extends that relief to verification tests, which the paragraph does not cover; D invents an EPA approval step.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-follow-up-inspections -->

**Q65.** R-404A and R-134a are HFC refrigerants; R-22 is an HCFC. Which appliance must have an automatic leak detection system under 40 CFR 84.108?

A. A cold storage warehouse system installed in 2026 with 1,800 lb of R-404A
B. An office tower chiller installed in 2026 with 1,800 lb of R-134a
C. A supermarket rack installed in 2026 with 900 lb of R-404A
D. A cold storage warehouse system installed in 2008 with 1,800 lb of R-22 alone

### Answer key
**Q65: A** — Correct: automatic leak detection is mandatory in commercial refrigeration and industrial process refrigeration once the full charge reaches 1,500 lb and the refrigerant contains an HFC (or a substitute with a GWP over 53) [VERIFY: cfr40_84_108 ((a))], and cold storage is commercial refrigeration; because this system was installed in 2026, it needs the system at installation or within 30 days of it [VERIFY: cfr40_84_108 ((b)(1))]. Why not the others: B is comfort cooling, which the requirement does not list; C is under the 1,500 lb threshold; D holds only R-22, an ozone-depleting refrigerant, which the AIM Act requirement does not reach.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-follow-up-inspections -->

**Q66.** A supermarket rack that falls under 40 CFR 82.157 has a full charge of 200 lb of R-22. During calendar year 2026 the owner added 260 lb to it. What leak percentage did the rack lose, and what does the rule require?

A. 76.9 percent; no report is required
B. 130 percent; a report to EPA is due within 30 days of the last addition
C. 130 percent; the technician reports it to EPA at the next service call
D. 130 percent; the owner reports to EPA by March 1, 2027

### Answer key
**Q66: D** — Correct: 260 / 200 x 100 = 130 percent of the full charge, and the owner of an appliance holding 50 lb or more that loses 125 percent or more of its full charge within one year (January to December) reports to EPA no later than March 1 of the year after [VERIFY: cfr40_82_157 (para. (j))]. Why not the others: A divides the full charge by the pounds added, upside down; B invents a 30-day reporting deadline; C moves the owner's report to the technician.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-chronic-leakers-records -->

**Q67.** The owner of a 400 lb R-22 process chiller determined its full charge under 40 CFR 82.157. How long is that full-charge record kept?

A. One year after the full charge was determined
B. Three years after the date the full charge was determined
C. Until the day the appliance is retired
D. Until the appliance has been retired for three years

### Answer key
**Q67: D** — Correct: the full-charge information stays on file until the appliance has been retired for three years [VERIFY: cfr40_82_157 (para. (l)(1))]. Why not the others: A invents a one-year term; B applies the general three-year term to a record with its own longer rule; C stops at retirement, three years too early.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-chronic-leakers-records -->

**Q68.** A contractor's technician performs the follow-up verification test on a repaired 300 lb R-22 cold storage system. Under 40 CFR 82.157, what must the technician give the owner?

A. Nothing, because recordkeeping is the owner's job alone
B. Documentation of the dates, the leaks tested, the test types and the results
C. A report sent to EPA within 10 days of the test
D. A copy of the technician's certification card for the owner's file

### Answer key
**Q68: B** — Correct: technicians who conduct verification tests give the owner documentation that includes the appliance's location, the test dates, the repaired leaks tested, the types of test and the results [VERIFY: cfr40_82_157 (para. (l)(5))]. Why not the others: A ignores the technician's documentation duty; C invents a report to EPA; D substitutes a certification card for the test record.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-chronic-leakers-records -->

**Q69.** An outside contractor adds refrigerant to a 250 lb R-22 office chiller that falls under 40 CFR 82.157 and gives the owner a service record. Which entry is the owner's to record rather than one the contractor must supply?

A. How much refrigerant was added, and which type
B. The date the service was performed
C. The leak rate and how it was calculated
D. The name of the person who actually performed the service

### Answer key
**Q69: C** — Correct: a person other than the owner who services the appliance provides the service record except for the full charge and the leak rate with its method, which the owner records [VERIFY: cfr40_82_157 (para. (l)(2))]. Why not the others: A, the amount and type of refrigerant, is on the contractor's list; B, the service date, is also on that list; D, the name of the person doing the work, is likewise required from the contractor.

<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-chronic-leakers-records -->

**Q70.** A cold storage warehouse has had a 250 lb R-134a system in service since 2019. Under 40 CFR 84.106, the owner had to determine and record its full charge by January 1 of which year?

A. 2018
B. 2019
C. 2026
D. 2029

### Answer key
**Q70: C** — Correct: owners had to determine the full charge of HFC appliances with 15 lb or more by January 1, 2026, or when the appliance went in, for anything installed later [VERIFY: cfr40_84_106 (para. (l)(1))]. Why not the others: A is when the sales restriction reached non-exempt substitutes; B is when 40 CFR 82.157 took effect, a rule that no longer covers HFC-only appliances; D is the date set for servicing certain systems with reclaimed refrigerant.

<!-- FACT-CHECK: January 1, 2029 reclaimed-refrigerant servicing date | cfr40_84_112 (e) -->
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-chronic-leakers-records -->
