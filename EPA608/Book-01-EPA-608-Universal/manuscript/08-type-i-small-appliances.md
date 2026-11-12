<!-- drafting-notes
Chapter 8, section t1, 80 items, outline I.1-I.4. Drafted 2026-11-12 per WRITER-BRIEF.md.
Sources (all tier 1, cached): 40 CFR 82.152 definitions (small appliance, full charge, MVAC-like appliance, technician, opening an appliance, self-contained and system-dependent recovery equipment); 82.154(a), (c)(1), (e); 82.155(a)-(c); 82.156(b), (e), (g); 82.157(a); 84.106(a); 82.158(e); 82.161(a); Appendix C and Appendix D to Subpart F; EPA pages epa608_service_practices, epa608_safe_disposal, epa608_venting, epa608_recovery_equipment_cert, epa608_tech_cert_requirements; SNAP household refrigerators and refrigerant safety pages; 29 CFR 1910.133 and 1910.138. EPA Test Topics (Type 1) is cited only for the practices it names (P-T identification, passive recovery, both access valves, run a working compressor, remove solderless fittings, HFC-134a for CFC-12, decomposition products), never for a number.
Not printed (no tier-1 text in the cache): the names of specific decomposition products (the chapter sends readers to the safety data sheet instead), any P-T chart values, and any exposure limit. The psig-to-psia items use numbers given in the stem.
Leak-repair items (Q18, Q19) name the refrigerant class and full charge so only one rule fits (82.157: class I/II, 50 lb and up; 84.106: HFC or substitute with GWP above 53, 15 lb and up, from January 1, 2026).
Figure F7 (f07-small-appliance-passive-recovery.svg) is drawn and placed in the passive-recovery section.
Calculation items: Q24, Q25, Q26, Q27, Q35, Q65. Roles only; no fictional names.
-->

# Chapter 8: Type I: Small Appliances

Most of the refrigerant equipment in the country is small: kitchen refrigerators, chest freezers, window units, dehumidifiers, water coolers and vending machines. Each holds a few ounces to a few pounds of refrigerant in a circuit that was sealed at the factory and was never meant to be opened in the field. Type I certification covers exactly this equipment, and its rules are built around that sealed design.

This chapter teaches what the Type I section expects you to know. You will learn the legal definition of a small appliance and who may work on one, how much refrigerant you must recover before you open or scrap one, and what the last business in the disposal chain must collect. It then covers the field techniques the rules assume you know: passive recovery, access valves, using pressure and temperature to tell what is in a system, the refrigerants you will meet, and the special hazard of refrigerant that meets a flame. The rules come from 40 CFR Part 82, Subpart F. Check the current regulation and your certifying program for changes, and follow the equipment manufacturer's instructions on the job.

## What counts as a small appliance (I.1) {#ch08-small-appliance-definition}

Everything in Type I depends on one definition in 40 CFR 82.152. A unit is a small appliance only when two things are both true:

1. **It was finished at the factory.** The factory built it completely, put the refrigerant in and sealed the circuit hermetically. Nothing about the refrigerant circuit was assembled or charged in the field.
2. **Its charge is small.** It holds 5 lb of refrigerant or less. [VERIFY: cfr40_82_152 ("Small appliance")]

Nameplates on small equipment often give the charge in ounces. There are 16 ounces in a pound, so the limit works out to 5 x 16 = 80 oz. A dehumidifier labeled 14 oz or a refrigerator labeled 4.5 oz is far inside it.

The definition gives a list of examples and says plainly that the list is not complete. It names refrigerators and freezers built for home, commercial or consumer use; refrigeration equipment for medical or industrial research; room air conditioners, a group it says covers window units, portable units and packaged terminal air heat pumps; drinking water coolers; vending machines; dehumidifiers; and ice makers that fit under a counter. [VERIFY: cfr40_82_152 ("Small appliance")] Any other factory-sealed unit at 5 lb or less also qualifies. Where the unit is used does not matter: a factory-sealed reach-in cooler in a convenience store is as much a small appliance as the refrigerator in a kitchen.

**What falls outside the definition.**

- **A charge above 5 lb.** A large factory-sealed unit holding 7 lb is not a small appliance, however much it looks like one. It is serviced under the certification type that matches its pressure class (Type II for medium- and high-pressure refrigerants such as R-134a or R-410A). [VERIFY: cfr40_82_161 ((a)(1)(ii))]
- **A circuit finished in the field.** A split air conditioner whose line set is brazed and charged at the house was not sealed at the factory, so it is not a small appliance even when its charge is modest. A walk-in cooler with a field-installed condensing unit is the same.
- **MVAC-like appliances.** An off-road vehicle air conditioner with an open-drive compressor and a charge of 20 lb or less, such as the cab unit on a farm tractor or a bulldozer, is an MVAC-like appliance, not a small appliance. [VERIFY: cfr40_82_152 ("MVAC-like appliance")] An open-drive compressor has a shaft seal, so its circuit is not hermetically sealed. Technicians who service MVAC-like appliances hold Type II certification or certification under Subpart B (the Section 609 motor-vehicle program). [VERIFY: cfr40_82_161 ((a)(1)(v))]
- **MVACs.** Car and truck air conditioning belongs to Section 609 and Subpart B, not to Type I. [VERIFY: cfr40_82_161 ((a)(1)(vi))]

**Full charge.** The regulation defines the full charge as the amount of refrigerant the appliance needs to run under its normal operating conditions. The first of the four methods it lists for finding it is the equipment manufacturer's own figure. [VERIFY: cfr40_82_152 ("Full charge")] On a small appliance that figure is printed on the nameplate, which is why the nameplate is the first thing you read. What you recover from a unit that has been leaking tells you what was left, not what the full charge was.

## Type I certification and the rules that come with it (I.1) {#ch08-type-i-scope}

**Who needs Type I.** Anyone who maintains, services or repairs small appliances needs Type I certification. A Universal certificate covers small appliances too. [VERIFY: cfr40_82_161 ((a)(1)(i), (a)(1)(iv))] The rule reaches these jobs when the appliance contains a CFC or HCFC refrigerant or, since January 1, 2018, a non-exempt substitute such as an HFC. [VERIFY: cfr40_82_161 (introductory text)]

**What counts as technician work.** The regulation's definition of a technician turns on whether the work could reasonably be expected to break into the refrigerant circuit. Its examples include hooking hoses and gauges on or off, putting refrigerant in or taking it out, installing or pulling out components, and cutting a refrigerant line. Painting the cabinet, rewiring an external electrical circuit, replacing pipe insulation and tightening nuts and bolts are not technician work. [VERIFY: cfr40_82_152 ("Technician")] Replacing a power cord or cleaning a condenser coil on a window unit, for example, needs no certificate; putting gauges on it does.

**Disposal is different.** People whose job is disposing of small appliances, MVACs or MVAC-like appliances need no certification. [VERIFY: cfr40_82_161 ((a)(1)(vii))] A worker at an appliance recycler who recovers refrigerant from refrigerators on their way to the shredder needs no 608 card, but the recovery equipment that worker uses must perform to the same standards as equipment used for service. [VERIFY: epa608_safe_disposal (Disposal of Equipment that Enters the Waste Stream)]

**Apprentices.** An apprentice who has not yet passed a test may do Type I work only while a certified technician closely and continually supervises it. The supervising technician and the apprentice share responsibility for following the rules. [VERIFY: cfr40_82_161 ((a)(2))]

**The Type I test.** Programs that offer only Type I certification may give the test on site or in a mail-in format. The passing score is 70 percent on the closed-book tests and 84 percent on a mail-in Type I test. [VERIFY: cfr40_82F_appendix_D ((a); (e))] A mail-in Type I result does not count toward Universal certification, so if you plan to go Universal, take Type I as a closed-book, proctored test. [VERIFY: cfr40_82F_appendix_D ((a))]

**Buying refrigerant.** A distributor may sell CFC or HCFC refrigerant, and non-exempt substitute refrigerant, to a buyer who holds any of the four certificates (Type I, II, III or Universal), or to a business that employs such a technician and shows proof. [VERIFY: cfr40_82_154 ((c)(1))] The sales rule checks for a certificate; the type of work you do is governed by the certification rules above.

**No venting.** The venting prohibition applies to small appliances like any other appliance: you may not knowingly release refrigerant while you service or dispose of one. [VERIFY: cfr40_82_154 ((a)(1))]

**Exempt hydrocarbons.** A few refrigerants are exempt from the venting prohibition, and from the rest of Subpart F, in named end-uses. Three of them matter most in small appliances: propane (R-290), isobutane (R-600a) and R-441A, each in household refrigerators and freezers and in several other listed end-uses such as stand-alone retail food cases and vending machines. [VERIFY: cfr40_82_154 ((a)(1)(viii)-(x))] Exempt does not mean harmless: these are flammable refrigerants, and the safety section of this chapter applies to them in full.

**Leak repair does not reach small appliances.** Federal leak-repair duties apply under two programs, and each starts well above 5 lb. 40 CFR 82.157 covers appliances with a full charge of 50 lb or more of a class I or class II refrigerant (a CFC or HCFC). [VERIFY: cfr40_82_157 ((a))] 40 CFR 84.106 covers appliances with a full charge of 15 lb or more of an HFC, or of a substitute with a GWP above 53, and it applies as of January 1, 2026. [VERIFY: cfr40_84_106 ((a))] A small appliance holds 5 lb or less, so neither program's leak-rate calculations apply to it. The venting prohibition and the recovery rules still do.

## Required recovery levels (I.2) {#ch08-recovery-levels}

Before you open a small appliance, and before you dispose of one, you must recover its refrigerant with recovery equipment certified under 40 CFR 82.158. [VERIFY: cfr40_82_156 ((b))] How much you must recover depends on two things, and neither of them is the age of the appliance:

- **When your recovery equipment was manufactured**, before November 15, 1993, or on or after that date.
- **Whether the appliance's compressor works.**

| Your recovery equipment was manufactured | Compressor works | Compressor does not work |
|---|---|---|
| Before November 15, 1993 | 80 percent | 80 percent |
| On or after November 15, 1993 | 90 percent | 80 percent |

[VERIFY: cfr40_82_156 ((b)(1); (b)(2))]

**The vacuum alternative.** Instead of meeting a percentage, you may pull the appliance down to a vacuum of 4 inches of mercury. This option works whatever the equipment date and whatever the compressor's condition. [VERIFY: cfr40_82_156 ((b)(3))]

**Why the compressor matters.** A running compressor pushes refrigerant out of the low side, through the condenser, and toward your recovery connection, and it helps drive refrigerant out of its own oil. When it is dead, more refrigerant stays behind in the oil and in parts of the circuit, so the rule accepts a lower percentage.

<!-- FACT-CHECK: a running compressor moves refrigerant toward the recovery connection and helps drive it out of the oil; a dead one leaves more behind | no cached tier-1 text gives the reason (82.156(b) gives only the percentages); refrigeration practice, SME pass -->

**Why the equipment date matters.** Recovery equipment for small appliances is certified by testing it on a test stand. Equipment certified under 82.158(e) must show it can recover 90 percent of the test stand's refrigerant with the stand's compressor running and 80 percent with it stopped, under Appendix C. [VERIFY: cfr40_82_158 ((e))] Appendix C runs those tests with a high-side case compressor and a low-side case compressor, each working and not working. [VERIFY: cfr40_82F_appendix_C (four compressor scenarios)] Equipment made or imported before November 15, 1993 is treated as certified if it can recover 80 percent whether or not the compressor runs, or can pull a four-inch vacuum checked with a properly calibrated gauge. [VERIFY: cfr40_82_158 ((e)(1))] That is why an older machine is held only to 80 percent. A common mistake is to read the date as the appliance's build date; the rule keys on the recovery equipment.

**Use the equipment as directed.** The required level is reached only when the recovery equipment is used according to its manufacturer's directions, unless those directions conflict with the rule. [VERIFY: cfr40_82_156 ((g))]

**Working the numbers.** Small-appliance charges are usually listed in ounces, so do the math in ounces.

- A 12 oz charge, a working compressor and a 2016 recovery machine: 12 x 0.9 = 10.8 oz is the least you may recover.
- A 1.25 lb charge is 1.25 x 16 = 20 oz. With a dead compressor, 20 x 0.8 = 16 oz.
- To check a job, divide what you recovered by the full charge. Recovering 21 oz of a 28 oz charge gives 21 / 28 x 100 = 75 percent, which falls short of even the 80 percent level.

**Table 1 is for other appliances.** The evacuation table in 82.156(a), with its inches-of-mercury levels by pressure class and the 200-lb split, covers appliances other than small appliances, MVACs or MVAC-like units. A small appliance follows the percentages above or the 4-inch vacuum, never Table 1. [VERIFY: cfr40_82_156 ((a); (b))]

## Disposal: the last business in the chain (I.2) {#ch08-disposal}

Refrigerators, freezers and window units usually reach a scrap yard or landfill with their refrigerant still inside. The rules handle that with two duties.

**Recovering for disposal.** Anyone who recovers refrigerant from a small appliance before it is disposed of must reach the same levels as for service (the percentages or the 4-inch vacuum), using equipment that meets the small-appliance equipment standards. [VERIFY: cfr40_82_155 ((a))] Equipment used only to evacuate small appliances before disposal may also be certified if a properly calibrated gauge shows it can reach a four-inch vacuum. [VERIFY: cfr40_82_158 ((e)(5))] Since January 1, 2018, these disposal rules cover appliances with any CFC, HCFC or non-exempt substitute refrigerant. [VERIFY: cfr40_82_155 (introductory text)]

**The final processor's duty.** The final processor is whoever takes the last step in disposal, such as a scrap recycler or a landfill operator. It must do one of two things for each small appliance it accepts: recover any refrigerant left in it, or confirm through a signed statement or contract showing the refrigerant was already recovered. [VERIFY: cfr40_82_155 ((b))]

- **A signed statement** must identify who recovered the refrigerant, with that person's name and address, and state when the recovery was done. [VERIFY: cfr40_82_155 ((b)(2))]
- **A contract** between the final processor and a supplier says the supplier will recover the refrigerant before delivery, or will verify that it was recovered before the supplier received the appliances. [VERIFY: cfr40_82_155 ((b)(2))] EPA describes the contract route as meant for regular commercial suppliers; it is not appropriate for infrequent suppliers such as individuals and peddlers. [VERIFY: epa608_safe_disposal (Disposal of Equipment that Enters the Waste Stream)]
- **No stickers.** EPA does not require or accept a sticker on the appliance as proof of recovery. [VERIFY: epa608_safe_disposal (Disposal of Equipment that Enters the Waste Stream)]
- **False paperwork.** Accepting a statement or contract that the final processor knew, or had reason to know, was false is a violation. [VERIFY: cfr40_82_155 ((b)(2)(i))]
- **Telling suppliers.** The final processor must let suppliers know that refrigerant has to be recovered before delivery. Signs, letters to suppliers or another equivalent method all work. [VERIFY: cfr40_82_155 ((b)(2)(ii))]
- **Empty units.** If all the refrigerant leaked out before delivery, the final processor obtains a signed statement saying so. "Leaked out" means escaped through a system failure, an accident or another unavoidable event; refrigerant lost through negligence or on purpose, for example by snipping a line, does not count. [VERIFY: cfr40_82_155 ((b)(2)(iii))]
- **Records.** The final processor keeps copies of the signed statements and contracts on site, on paper or electronically, for three years. [VERIFY: cfr40_82_155 ((c))]

EPA has dropped its old requirement that disposal businesses file a statement with their EPA Regional Office about owning and using certified recovery equipment. [VERIFY: epa608_safe_disposal (Disposal of Equipment that Enters the Waste Stream)]

## Recovery equipment: self-contained and system-dependent (I.3) {#ch08-passive-recovery}

The regulation sorts recovery equipment by where the pumping power comes from.

- **Self-contained** equipment has its own means of pulling refrigerant out. It can empty an appliance without help from any part of that appliance. [VERIFY: cfr40_82_152 ("Self-contained recovery equipment")] A self-contained machine works whether or not the appliance's compressor runs.
- **System-dependent** equipment needs help from components inside the appliance to get the refrigerant out. [VERIFY: cfr40_82_152 ("System-dependent recovery equipment")] Technicians and EPA's test topics call it **passive** recovery. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]

System-dependent equipment is not allowed on an appliance whose full charge is over 15 lb, unless the device stays permanently attached to that appliance as its pump-out unit. [VERIFY: cfr40_82_156 ((e))] Every small appliance holds 5 lb or less, so passive recovery is always an option on Type I work. Like any recovery equipment used on small appliances, a passive device must be certified under 82.158(e). [VERIFY: cfr40_82_158 ((e))]

Figure F7 shows a passive recovery setup with both access valves in place.

![Figure F7. Passive recovery from a small appliance: high-side and low-side access valves, hoses joined at a tee, and a non-pressurized recovery container.](../figures/src/f07-small-appliance-passive-recovery.svg "Figure F7"){width=6.5in}

*Figure: original illustration by the author.*

**When the compressor works.** Run it. During passive recovery the appliance's own compressor is the pump that moves refrigerant out of the system and toward your container, and EPA lists operating a working compressor as an expected step. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)] Leaving a good compressor off throws away the help it gives and makes the 90 percent level hard to reach.

**When the compressor does not work.** You have lost the pump, so you have to help the refrigerant out another way. EPA's Type I topics list these methods: [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]

- **Access on both sides.** Install an access valve on the high side and another on the low side. With the compressor stopped, the metering device (usually a capillary tube) sits between the two halves of the circuit as a restriction, and refrigerant is trapped on both sides of it. A single low-side valve leaves the high side's refrigerant behind. <!-- FACT-CHECK: with the compressor stopped the capillary tube restricts flow, so refrigerant stays on both sides and one valve leaves the other side's charge | epa608_test_topics Type 1 names the two-valve practice only; the reason is refrigeration practice, SME pass -->
- **Free the refrigerant from the oil.** Refrigerant dissolves in compressor oil. Warming the compressor and then striking its shell sharply, for example with a rubber mallet, helps boil that refrigerant out so it can reach your hoses. Use a heat source with no flame (see the safety section). <!-- FACT-CHECK: refrigerant dissolves in compressor oil; heat and a sharp strike help release it | epa608_test_topics Type 1 names heat and striking the compressor; the oil-solubility reason is refrigeration practice, SME pass -->
- **A vacuum pump with a non-pressurized container.** A vacuum pump may be used to help draw the refrigerant into a recovery container that is not pressurized. Follow the device maker's setup exactly, so the refrigerant ends up in the container, never in the room.

## Access valves, hoses and releases (I.3) {#ch08-access-valves}

**Process stubs.** A small appliance is sealed, and it rarely has service valves the way a split system does. Instead, the rules require every small appliance sold (other than one charged only with an exempt refrigerant) to carry a process stub, a short length of tubing provided so refrigerant can be removed at service and at disposal. [VERIFY: cfr40_82_154 ((e))]

**Getting in without cutting a line.** To reach the refrigerant you install an access valve on the process stub or on a refrigerant line. The quick field choice is a solderless piercing valve (often called a line-tap or saddle valve): it clamps around the tubing and a needle pierces the wall, so you can connect a hose without cutting anything. Cutting a charged line would release refrigerant, which the venting prohibition forbids. <!-- FACT-CHECK: solderless piercing (line-tap, saddle) valves clamp on and pierce the tubing for temporary access | no cached tier-1 text describes the fitting; trade practice, SME pass -->

**Take solderless fittings off when you finish.** A clamp-on fitting is meant for temporary access. Left on the line, it becomes a likely leak point over the years, so EPA expects you to remove solderless access fittings at the end of the service job. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)] If the appliance will need access again, follow the manufacturer's instructions for a permanent fitting.

**Hoses are technician work, but they do not "open" the appliance.** Hooking up or removing hoses and gauges to read pressures, add refrigerant or recover it is not treated as "opening an appliance" under the definitions. [VERIFY: cfr40_82_152 ("Opening an appliance")] They are still technician work that needs certification, because they could release refrigerant. [VERIFY: cfr40_82_152 ("Technician")]

**De minimis releases.** The small puff of refrigerant lost when you connect or disconnect a hose during a good-faith recovery is a de minimis release, which the venting prohibition does not reach. [VERIFY: epa608_venting (Types of Releases)] It counts as de minimis only when you are following the required practices, including using certified recovery equipment and holding the required certification. [VERIFY: cfr40_82_154 ((a)(2))]

**Recovered refrigerant stays recovered.** Once refrigerant is in your container, knowingly releasing it breaks the venting prohibition. [VERIFY: cfr40_82_154 ((a)(3))] Emptying a recovery bag outdoors at the shop is the same violation as cutting a line on the job.

## Pressure and temperature: what is in the system (I.3) {#ch08-pressure-temperature}

EPA expects a Type I technician to use pressure and temperature to identify a refrigerant and to spot noncondensable gases. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)] The method rests on one property of a pure refrigerant: when liquid and vapor share a closed space, the pressure is set by the temperature alone. A pressure-temperature (P-T) chart lists that pressure for each refrigerant across a range of temperatures.

**Take a standing reading.** Turn the appliance off and let it sit until the whole circuit, inside and out, reaches the room's temperature. Then read the pressure and measure the temperature. Three conditions make the reading meaningful: the unit is off, its temperature is uniform, and some liquid refrigerant is still inside.

**Identify the refrigerant.** Start with the nameplate. Then look up the chart pressure for that refrigerant at the measured temperature. If the standing pressure matches, the nameplate refrigerant is very likely what is in the system. If the nameplate is missing or unreadable, compare the reading with the chart values for the refrigerants that type of appliance commonly uses; the one that matches is the likely candidate. A match narrows the choice but does not prove it: some refrigerants read almost the same pressure at room temperature, so treat the nameplate as the primary record. The method also fails on a system that was topped off with a second refrigerant: a mixture does not follow any single refrigerant's chart line, so its reading identifies nothing. <!-- FACT-CHECK: a mixture of two refrigerants does not follow either pure refrigerant's P-T chart line | no cached tier-1 text; general refrigeration practice, SME pass --> <!-- FACT-CHECK: some refrigerants have nearly equal saturation pressures at room temperature, so a P-T match narrows but does not prove identity | no cached tier-1 text; general refrigeration practice, SME pass -->

**Spot noncondensables.** Air and other noncondensable gases never turn to liquid at system conditions. In a closed circuit they add their own pressure on top of the refrigerant's, so a standing pressure clearly **above** the chart value for the nameplate refrigerant points to noncondensables (or to a different refrigerant than the nameplate shows). A reading clearly **below** the chart value means the P-T relationship has broken down for another reason: usually there is no liquid left, because most of the charge has leaked out.

<!-- FACT-CHECK: standing pressure of a pure refrigerant with liquid present equals the chart value at that temperature; above it points to noncondensables, below it to no liquid left | epa608_test_topics Type 1 names the P-T topic only; the physics is general, SME pass -->

**Gauge and absolute pressure.** Most field charts list gauge pressure (psig), which reads zero at atmospheric pressure. Some references list absolute pressure (psia), measured from a perfect vacuum. Add 14.7 to convert gauge to absolute, and subtract 14.7 to go the other way. [VERIFY: epa608_test_topics (Type 2, Refrigeration)] A reading of 35 psig is 35 + 14.7 = 49.7 psia.

## Refrigerants you will meet in small appliances (I.3) {#ch08-small-appliance-refrigerants}

**CFC-12 (R-12).** Older household refrigerators, freezers and water coolers used CFC-12, a class I refrigerant. EPA's topics treat R-12 as the model CFC, and CFCs carry the highest ozone depletion potential of the refrigerant families. [VERIFY: epa608_test_topics (Core, Environmental Impacts)] Production and import of class I substances ended on January 1, 1996, apart from limited exemptions, so CFC-12 work today means servicing old units from existing supplies. [VERIFY: ods_phaseout_class_i (phaseout schedule)]

**HFC-134a (R-134a).** HFC-134a is the substitute EPA's Type I topics name for CFC-12. [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)] It contains no chlorine, so its ozone depletion potential is zero. [VERIFY: epa608_test_topics (glossary, Hydrofluorocarbon)] EPA's SNAP list for household refrigerators and freezers shows HFC-134a with a GWP of 1,430 and safety class A1, first listed March 18, 1994, and, starting January 1, 2021, unacceptable in newly built household refrigerators and freezers. [VERIFY: snap_household_refrigerators (HFC-134a row)] Millions of existing units still run on it, and you will keep servicing them.

**Hydrocarbons: R-600a and R-290.** Newer household refrigerators and freezers commonly use isobutane (R-600a) or propane (R-290). The SNAP list shows each with a GWP of 3 and safety class A3, acceptable in new equipment subject to use conditions. [VERIFY: snap_household_refrigerators (R-600a and R-290 rows)] An A3 refrigerant is in the higher-flammability class under ASHRAE Standard 34. These two refrigerants are exempt from the venting prohibition in the end-uses the rule names, as explained earlier, but they are flammable, so ignition sources are the main hazard when you work on them. Recovery equipment for flammable refrigerants is tested under its own appendix (B4). [VERIFY: cfr40_82_158 ((e)(4))]

**One refrigerant per system.** Recharge an appliance only with the refrigerant on its nameplate, unless the manufacturer and the rules allow a change. A mixed charge cannot be identified on a P-T chart, and it contaminates your recovery container.

## Safety on small-appliance jobs (I.4) {#ch08-decomposition-safety}

**Refrigerant that meets a flame.** EPA's Type I safety topic is what happens to refrigerant at high temperature. [VERIFY: epa608_test_topics (Type 1, Safety)] Refrigerants that are stable inside a system can break down when they hit an open flame, a brazing torch, a glowing electric heating element or another very hot surface. The breakdown products are toxic, and some are corrosive. Treat any refrigerant that has passed through a flame as a poison, not as the stable gas it was inside the system.

<!-- FACT-CHECK: refrigerant at an open flame or hot surface breaks down into toxic, partly corrosive products | epa608_test_topics Type 1 Safety names the topic only; no cached tier-1 text names the products; specific products are left to the SDS (snap_refrigerant_safety) -->

**Where to find the specifics.** The hazards of each refrigerant, including what it forms when it decomposes, are listed in its safety data sheet (SDS); EPA points to safety data sheets as a source of toxicity and flammability information for all refrigerants. [VERIFY: snap_refrigerant_safety (Toxicity and Flammability of Refrigerants)] Read the SDS for the refrigerant in front of you.

**Practices that follow.**

- Recover the refrigerant before you braze or use any torch on a refrigerant line. A torch on a charged line both heats refrigerant past its breakdown point and risks a release.
- When you warm a dead compressor for passive recovery, use a heat source with no flame.
- Ventilate the work area, and keep refrigerant vapor away from pilot lights, burners and space heaters in a kitchen or utility room.

**Other hazards.** EPA groups refrigerant risks into toxicity, flammability, asphyxiation and physical hazards. [VERIFY: snap_refrigerant_safety (opening paragraph)] Refrigerant vapor can push breathable air out of a small closed room, so a large release in a closet or basement can starve you of oxygen. [VERIFY: epa608_test_topics (Core, Safety)] With R-600a and R-290, flammability comes first: no sparks, flames or hot surfaces near the work. Liquid refrigerant flashing to vapor is cold enough to cause frostbite. [VERIFY: epa608_test_topics (Core, Safety)]

**Protective equipment.** Your employer must make sure you use eye or face protection when you are exposed to hazards such as liquid chemicals or chemical gases and vapors, and hand protection against hazards such as chemical and thermal burns. [VERIFY: cfr29_1910_133 ((a)(1))] [VERIFY: cfr29_1910_138 ((a))] Safety glasses or goggles and suitable gloves belong on every hose connection.

### Practice set: small appliances and Type I certification (Q1-Q19)

**Q1.** A kitchen refrigerator was built, charged and sealed at the factory, and its nameplate lists 6 oz of HFC-134a. Under Section 608, how is it classified?

A. As an MVAC-like appliance under the Section 609 program
B. As a small appliance, serviced under Type I
C. As a low-pressure appliance, serviced under Type III
D. As a medium-pressure appliance, serviced under Type II

### Answer key
**Q1: B** — Correct: a factory-built, factory-charged, hermetically sealed unit holding 5 lb or less is a small appliance, and 6 oz is far below that limit [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: A describes off-road vehicle air conditioners with open-drive compressors, not a sealed kitchen unit; C treats R-134a as a low-pressure refrigerant and ignores that the unit is a small appliance; D uses the pressure class of R-134a, but Type II excludes small appliances and this unit meets the small-appliance definition.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q2.** What is the largest refrigerant charge an appliance may hold and still meet the definition of a small appliance?

A. 5 lb
B. 10 lb
C. 15 lb
D. 20 lb

### Answer key
**Q2: A** — Correct: the definition caps a small appliance at 5 lb of refrigerant, along with factory manufacture, charging and hermetic sealing [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: B is not a threshold anywhere in the definition; C is the full-charge limit above which system-dependent recovery equipment is barred, not the small-appliance limit; D is the upper charge in the MVAC-like appliance definition.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q3.** A cooling unit holds 3 lb of refrigerant. Which fact about it, on its own, keeps it from being a small appliance?

A. Its line set was brazed and charged at the job site
B. Its compressor is sealed inside a welded steel shell
C. It cools specimens in a hospital research laboratory
D. It serves a convenience store instead of a home

### Answer key
**Q3: A** — Correct: a small appliance must be fully manufactured, charged and hermetically sealed at the factory, so a circuit finished in the field fails the definition [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: B describes the hermetic sealing the definition requires, not a reason to exclude the unit; C ignores that medical and industrial research refrigeration is a named example in the definition; D ignores that the definition names refrigerators and freezers built for commercial use.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q4.** Which of these units fits the Section 608 definition of a small appliance?

A. A split system with 4 lb whose line set was charged on site
B. A walk-in cooler with a field-installed condensing unit and 12 lb
C. A tractor cab air conditioner with an open-drive compressor and 3 lb
D. A packaged terminal heat pump sealed at the factory with 2.5 lb

### Answer key
**Q4: D** — Correct: packaged terminal air heat pumps are named as room air conditioners in the definition, and this one is factory sealed with less than 5 lb [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: A was charged in the field, so it was not sealed at the factory; B fails both tests: the circuit was finished in the field and the charge is over 5 lb; C is an MVAC-like appliance, and its open-drive compressor is not hermetically sealed.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q5.** A bulldozer's cab air conditioner has an open-drive compressor and a 4 lb charge. How is this unit classified for service?

A. As an MVAC-like appliance, under Type II or Section 609
B. As a small appliance, because its charge is under 5 lb
C. As exempt equipment, since vehicle systems fall outside Section 608
D. As a low-pressure appliance that requires Type III

### Answer key
**Q5: A** — Correct: an off-road vehicle unit with an open-drive compressor and 20 lb or less is MVAC-like, and its technicians hold Type II or Subpart B certification [VERIFY: cfr40_82_161 ((a)(1)(v))] [VERIFY: cfr40_82_152 ("MVAC-like appliance")]. Why not the others: B looks only at the charge and misses that an open-drive compressor is not a factory-sealed hermetic circuit; C overlooks that MVAC-like appliances are covered and need Type II or Subpart B certification; D has no basis, since the pressure class plays no part in the MVAC-like definition.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q6.** A technician needs the full charge of a dehumidifier before deciding how much refrigerant must be recovered. Which source gives the full charge?

A. The weight recovered from the unit on a previous visit
B. The standing pressure read with the unit switched off
C. The horsepower stamped on the compressor's label
D. The equipment manufacturer's stated charge for the unit

### Answer key
**Q6: D** — Correct: the definition of full charge lists the equipment manufacturer's determination as its first method [VERIFY: cfr40_82_152 ("Full charge")]. Why not the others: A measures what was left after any leaks, not what the unit needs to run; B reflects temperature, not the quantity of refrigerant in the circuit; C describes the motor and says nothing about how much refrigerant the circuit holds.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q7.** Which of these is **NOT** one of the examples the regulation lists in its definition of a small appliance?

A. A dehumidifier in a home basement
B. A vending machine in a school hallway
C. A rooftop packaged unit serving an office
D. A drinking water cooler in a factory

### Answer key
**Q7: C** — Correct: the definition lists household and commercial refrigerators and freezers, research refrigeration, room air conditioners, dehumidifiers, vending machines, drinking water coolers and ice makers under a counter, and a rooftop unit is none of these [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: A is a named example in the definition; B is a named example in the definition; D is a named example in the definition.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q8.** A factory-sealed window air conditioner holds 7 lb of R-410A, a high-pressure refrigerant. Which certification does servicing it require?

A. Type II, because the charge exceeds the small-appliance limit
B. Type I, because window units are named in the definition
C. Type III, because the unit is sealed at the factory
D. None, because sealed units are outside the rules

### Answer key
**Q8: A** — Correct: a 7 lb charge is over the 5 lb limit, so the unit is not a small appliance, and high-pressure appliances other than small appliances need Type II [VERIFY: cfr40_82_161 ((a)(1)(ii))]. Why not the others: B forgets that every small appliance must also hold 5 lb or less; C confuses factory sealing with the low-pressure class that Type III covers; D ignores that factory-sealed appliances are covered, whatever their size.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q9.** How should you read the list of examples in the regulation's definition of a small appliance?

A. As a sample; other qualifying factory-sealed units also count
B. As excluding room and window air conditioners from Type I
C. As a complete list; a product not named there cannot qualify
D. As covering household units, not commercial ones

### Answer key
**Q9: A** — Correct: the definition introduces its examples with 'including, but not limited to', so any unit meeting the factory-sealed, 5 lb test qualifies [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: B ignores that room, window and portable air conditioners are named examples; C reads a non-exclusive list as a closed one; D ignores that the definition names commercial refrigerators and freezers.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q10.** A shop is paid to recover the refrigerant from a customer's passenger car air conditioner, which holds 1.5 lb. Which certification must the technician doing that work hold?

A. Type I, because the charge is under the 5 lb limit
B. Type I, because the system is sealed at the factory
C. None, because car systems fall outside every EPA rule
D. Certification under Subpart B, the Section 609 program

### Answer key
**Q10: D** — Correct: people who service or repair MVACs for pay must be certified under Subpart B, the motor vehicle program, not under the small-appliance type [VERIFY: cfr40_82_161 ((a)(1)(vi))]. Why not the others: A judges the unit by charge size alone, but a car air conditioner is an MVAC and falls under its own certification rule; B treats a car system as a factory-sealed small appliance, though MVACs have their own category and rule; C ignores that MVAC service for pay requires Subpart B certification.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-small-appliance-definition -->

**Q11.** A technician will repair the sealed systems of household refrigerators: attaching gauges, recovering refrigerant and recharging. What is the minimum certification needed?

A. Section 609 MVAC certification
B. Type III
C. Type II
D. Type I

### Answer key
**Q11: D** — Correct: anyone who maintains, services or repairs small appliances needs Type I certification, and household refrigerators are small appliances [VERIFY: cfr40_82_161 ((a)(1)(i))]. Why not the others: A covers motor vehicle air conditioning, not household refrigerators; B covers low-pressure appliances such as centrifugal chillers; C covers medium-, high- and very high-pressure appliances other than small appliances.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q12.** Which task on an operating window air conditioner is technician work that requires Section 608 certification?

A. Cleaning the dust off the condenser coil
B. Attaching gauge hoses to read the pressures
C. Tightening the cabinet's loose mounting screws
D. Replacing a damaged power cord

### Answer key
**Q12: B** — Correct: attaching and detaching hoses and gauges is listed as an activity that could break into the refrigerant circuit [VERIFY: cfr40_82_152 ("Technician")]. Why not the others: A does not touch the refrigerant circuit's integrity; C is the kind of nut-and-bolt work the definition says is not technician work; D is electrical work outside the refrigerant circuit, like the rewiring the definition excludes.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q13.** A worker at an appliance recycler recovers refrigerant from refrigerators headed for the shredder. Which requirement applies to this work?

A. No requirements, because scrap appliances are outside Section 608
B. Type II certification, because disposal is a high-pressure task
C. Certified recovery equipment, but no technician certificate
D. Type I certification, because the units are small appliances

### Answer key
**Q13: C** — Correct: people who dispose of small appliances need no certification [VERIFY: cfr40_82_161 ((a)(1)(vii))], but recovery for disposal must reach the small-appliance levels with equipment that meets the 82.158(e) standards [VERIFY: cfr40_82_155 ((a))]. Why not the others: A ignores the recovery-level and equipment rules that apply to disposal; B invents a link between disposal and the Type II category; D ignores that the people who scrap small appliances need no certification.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q14.** An apprentice who has not yet passed any Section 608 test wants to recover refrigerant from a vending machine. Under what condition may the apprentice do the work?

A. The apprentice has first registered as a trainee with an EPA regional office
B. A certified technician closely and continually supervises the work
C. The vending machine holds less than 1 lb of refrigerant
D. The apprentice uses a self-contained recovery machine

### Answer key
**Q14: B** — Correct: apprentices are exempt from certification only while a certified technician closely and continually supervises them [VERIFY: cfr40_82_161 ((a)(2))]. Why not the others: A invents a registration step that the rule does not contain; C invents a charge cutoff, since small appliances of any size need certified work; D confuses the type of equipment with the certification exemption.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q15.** A technician passed a mail-in Type I test and later passed closed-book Type II and Type III tests. Does she now hold Universal certification?

A. Yes, because passing scores on separate tests may be combined
B. No, because Universal must be passed in a single sitting
C. No, because a mail-in Type I result cannot count toward Universal
D. Yes, because her mail-in score met the 84 percent level

### Answer key
**Q15: C** — Correct: Appendix D bars mail-in Type I results from counting toward Universal certification [VERIFY: cfr40_82F_appendix_D ((a))]. Why not the others: A applies the combining rule while ignoring the bar on mail-in Type I results; B ignores that Universal may be earned by combining separate passing scores; D treats the mail-in passing score as if it unlocked Universal.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q16.** A certifying program offers Type I by mail. What score must a technician earn to pass that mail-in Type I test?

A. 70 percent
B. 84 percent
C. 90 percent
D. 95 percent

### Answer key
**Q16: B** — Correct: the passing score for a mail-in Type I test is 84 percent [VERIFY: cfr40_82F_appendix_D ((e))]. Why not the others: A is the pass mark on the closed-book Type I, II, III and Universal tests; C is a small-appliance recovery level, not a test score; D appears nowhere in the certification rules.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q17.** An office drinking water cooler holds 10 oz of HFC-134a, an HFC with a GWP of 1,430, and it keeps losing refrigerant. Do the HFC leak-repair requirements of 40 CFR 84.106 apply to it?

A. Yes, because the GWP of the refrigerant is above 53
B. No, because that rule covers appliances with 15 lb or more
C. No, because HFC appliances fall under 40 CFR 82.157 instead
D. Yes, because a drinking water cooler counts as commercial refrigeration

### Answer key
**Q17: B** — Correct: 84.106 applies to appliances with a full charge of 15 lb or more of an HFC or a substitute with GWP above 53, and 10 oz is far below that [VERIFY: cfr40_84_106 ((a))]. Why not the others: A applies only the GWP test and skips the 15 lb full-charge threshold; C ignores that 82.157 now covers class I and class II refrigerants, not HFC-only appliances; D treats the appliance type as the coverage test, but the type only sets the leak rate for an appliance the charge threshold already brings in.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q18.** An old chest freezer holds 8 oz of CFC-12, a class I refrigerant. What is the smallest full charge of a class I or class II refrigerant at which the 40 CFR 82.157 leak-repair rules apply to an appliance?

A. 5 lb
B. 15 lb
C. 20 lb
D. 50 lb

### Answer key
**Q18: D** — Correct: 82.157 reaches only appliances holding at least 50 lb of a class I or class II refrigerant, so the 8 oz freezer is far outside it [VERIFY: cfr40_82_157 ((a))]. Why not the others: A is the small-appliance limit, not a leak-repair threshold; B is the 84.106 threshold for HFC and high-GWP substitute appliances, not for CFCs; C is the charge limit in the MVAC-like appliance definition.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

**Q19.** A household refrigerator uses isobutane (R-600a). Which statement about this refrigerant in this appliance is accurate?

A. It is exempt from the venting prohibition here, but it is flammable
B. It is an A1 refrigerant that needs no special handling
C. A distributor may sell it solely to buyers holding a Type I certificate
D. It is an HFC, so the 90 percent recovery level applies

### Answer key
**Q19: A** — Correct: isobutane in household refrigerators is an exempt substitute, and SNAP lists R-600a in safety class A3, the higher-flammability class [VERIFY: snap_household_refrigerators (R-600a row)] [VERIFY: cfr40_82_154 ((a)(1)(ix))]. Why not the others: B ignores the A3 flammability class SNAP lists for it; C applies the sales restriction to an exempt substitute it does not cover; D misnames a hydrocarbon as an HFC.

<!-- TAG: t1 | OUTLINE: I.1 | TEACH: ch08-type-i-scope -->

### Practice set: recovery levels and disposal (Q20-Q43)

**Q20.** You are recovering refrigerant from a working dehumidifier with a recovery machine built in 2018. If you do not evacuate to 4 in Hg vacuum, what share of the charge must you recover?

A. 70 percent
B. 75 percent
C. 80 percent
D. 90 percent

### Answer key
**Q20: D** — Correct: equipment made on or after November 15, 1993 must recover 90 percent when the appliance compressor works [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A is not a level in the small-appliance rule; B is not a level in the small-appliance rule; C applies to older equipment or a dead compressor, and neither is the case here.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q21.** A wine cooler's compressor has burned out. You use a recovery machine made in 2021. If you do not evacuate to 4 in Hg vacuum, what share of the charge must you recover?

A. 70 percent
B. 80 percent
C. 90 percent
D. 100 percent

### Answer key
**Q21: B** — Correct: with equipment made on or after November 15, 1993 and a compressor that does not function, the level is 80 percent [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A is lower than any level in the rule; C applies only when the appliance compressor works; D is the whole charge, more than the rule requires.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q22.** A shop still uses a recovery unit manufactured in 1991. The vending machine being serviced has a working compressor. What share of the charge must be recovered if the 4 in Hg option is not used?

A. 80 percent
B. 85 percent
C. 90 percent
D. 95 percent

### Answer key
**Q22: A** — Correct: recovery equipment made before November 15, 1993 must recover 80 percent, whatever the compressor's condition [VERIFY: cfr40_82_156 ((b)(1))]. Why not the others: B is not a level in the small-appliance rule; C is the working-compressor level for equipment made on or after November 15, 1993; D is not a level in the small-appliance rule.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q23.** Instead of meeting a recovery percentage, a technician may evacuate a small appliance to what level?

A. 4 in Hg vacuum
B. 10 in Hg vacuum
C. 15 in Hg vacuum
D. 25 in Hg vacuum

### Answer key
**Q23: A** — Correct: the third option in the small-appliance rule is evacuating to four inches of mercury vacuum [VERIFY: cfr40_82_156 ((b)(3))]. Why not the others: B is a Table 1 level for other appliance classes, not the small-appliance option; C is a Table 1 level for large medium-pressure appliances; D is not a level in the rule, and low-pressure appliances use 25 mm Hg absolute.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q24.** A refrigerator's nameplate lists a 12 oz charge. The compressor runs and the recovery machine was built in 2016. What is the least you must recover to meet the percentage requirement?

A. 9.6 oz
B. 10.2 oz
C. 10.8 oz
D. 12 oz

### Answer key
**Q24: C** — Correct: the 90 percent level applies, and 12 x 0.9 = 10.8 oz [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A is 80 percent, the level for a dead compressor or older equipment; B is 85 percent, a figure not found in the rule; D is the full charge, more than the rule requires.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q25.** A freezer holds 1.5 lb of refrigerant and its compressor will not start. The recovery machine was built in 2012. At 16 oz per pound, what is the least you must recover to meet the percentage requirement?

A. 16.8 oz
B. 19.2 oz
C. 21.6 oz
D. 24 oz

### Answer key
**Q25: B** — Correct: the charge is 1.5 x 16 = 24 oz, and with a dead compressor the level is 80 percent, so 24 x 0.8 = 19.2 oz [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A is 70 percent, below the required level; C is 90 percent, the level that applies only when the compressor works; D is the full charge, more than the rule requires.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q26.** A technician recovers 15 oz from a water cooler with an 18 oz charge. The compressor runs, and the recovery machine was made in 2010. Did the technician meet the percentage requirement?

A. Yes; 83.3 percent exceeds the 80 percent for these units
B. No; a small appliance must be recovered to 100 percent
C. Yes; any amount is fine once the gauge reads zero
D. No; 83.3 percent falls short of the required 90 percent

### Answer key
**Q26: D** — Correct: 15 / 18 x 100 = 83.3 percent, and a working compressor with post-1993 equipment calls for 90 percent [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A applies the dead-compressor level to a unit whose compressor works; B overstates the rule, which sets percentages below the full charge; C borrows a non-major repair step that the small-appliance rule does not use.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q27.** A technician recovers 13 oz from a freezer with a 16 oz charge. The compressor is seized, and the recovery machine was made in 2005. Did the technician meet the percentage requirement?

A. Yes; a seized compressor waives the recovery requirement
B. No; the unit must first be pulled to 10 in Hg vacuum
C. Yes; 81.25 percent meets the 80 percent requirement
D. No; 81.25 percent misses the 90 percent requirement

### Answer key
**Q27: C** — Correct: 13 / 16 x 100 = 81.25 percent, and a compressor that does not work calls for 80 percent [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A invents a waiver, since the rule lowers the level to 80 percent instead of removing it; B applies a Table 1 level that covers other appliances, not small ones; D applies the working-compressor level to a seized compressor.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q28.** The small-appliance recovery rule mentions November 15, 1993. What does that date refer to?

A. The date technicians first had to pass Type I
B. When the recovery equipment was manufactured
C. The date CFC production and import ended
D. The date the small appliance itself was built

### Answer key
**Q28: B** — Correct: the rule splits the levels by whether the recovery equipment was manufactured before or on or after that date [VERIFY: cfr40_82_156 ((b)(1); (b)(2))]. Why not the others: A ties the date to certification instead of to recovery equipment; C names a phaseout milestone instead, and class I production ended on January 1, 1996; D confuses the appliance's age with the recovery equipment's age.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q29.** A refrigerator built in 1988 is being repaired with a recovery machine built in 2020, and its compressor runs. Which recovery level applies if the 4 in Hg option is not used?

A. 70 percent, because older refrigerators hold CFC refrigerant
B. 80 percent, because the refrigerator predates November 15, 1993
C. 90 percent, because of the recovery machine's build date
D. 100 percent, because older refrigerators have no process stub

### Answer key
**Q29: C** — Correct: the level depends on the recovery equipment's date and the compressor, so 2020 equipment and a working compressor mean 90 percent [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A ties the level to the refrigerant type and uses a figure that is not in the rule; B keys on the appliance's age, which the rule does not use; D invents a rule, since the levels stay at 80 or 90 percent.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q30.** Which recovery device may lawfully be used on a small appliance?

A. One certified to the 90 and 80 percent small-appliance levels
B. A device certified only for motor vehicle air conditioners
C. Any vacuum pump, as long as its exhaust line is piped to the outdoors
D. Any device, as long as it fills a disposable cylinder

### Answer key
**Q30: A** — Correct: equipment used on small appliances must be certified to those two levels under Appendix C [VERIFY: cfr40_82_158 ((e))]. Why not the others: B uses MVAC equipment standards in place of the small-appliance certification; C describes venting, and a vacuum pump that discharges to the air is not recovery equipment; D ignores the certification rule and misuses a cylinder that must never be refilled.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q31.** A shop owns a recovery unit made in 1992. When is it treated as certified for small-appliance work?

A. When it can reach 25 mm Hg absolute on a low-pressure test stand
B. When it can recover 80 percent or reach a four-inch vacuum
C. Only after a testing organization retests it every year
D. Never, because all recovery units made before 1993 are banned

### Answer key
**Q31: B** — Correct: equipment made before November 15, 1993 counts as certified if it recovers 80 percent with or without a working compressor, or reaches a four-inch vacuum on a calibrated gauge [VERIFY: cfr40_82_158 ((e)(1))]. Why not the others: A borrows the low-pressure appliance level, which has nothing to do with small appliances; C invents an annual retest for older equipment; D ignores that older equipment meeting the stated levels is considered certified.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q32.** What must a technician do with the recovery equipment so the required small-appliance recovery level is actually reached?

A. Recover into a non-pressurized bag on every job
B. Operate it according to its manufacturer's directions
C. Run it for a fixed 30 minutes on each appliance
D. Weigh the appliance's empty cabinet before starting

### Answer key
**Q32: B** — Correct: recovery equipment must be used according to the manufacturer's directions unless they conflict with the rule [VERIFY: cfr40_82_156 ((g))]. Why not the others: A turns one passive method into a universal requirement; C invents a fixed run time the rule does not contain; D measures the cabinet, not the refrigerant recovered.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q33.** A technician uses a recovery machine made in 2015. Which condition allows the technician to stop at 80 percent rather than 90 percent?

A. The appliance is going to scrap instead of being repaired
B. The refrigerant in the unit is an HCFC
C. The appliance's compressor does not run
D. The appliance holds less than 1 lb of charge

### Answer key
**Q33: C** — Correct: with equipment made on or after November 15, 1993, the 80 percent level applies when the appliance compressor is not functioning [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A ignores that disposal uses the same levels as service; B ties the level to refrigerant type, which the rule does not use; D invents a charge size exception that the rule does not have.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q34.** Before opening a sealed household freezer to replace its filter-drier, what must the technician do first?

A. Recover only if the charge is more than 1 lb
B. Bring the circuit to 0 psig and open the line
C. Evacuate to the Table 1 level for medium-pressure appliances
D. Recover to the small-appliance levels with certified equipment

### Answer key
**Q34: D** — Correct: before opening a small appliance, refrigerant must be recovered to the small-appliance levels using equipment certified under 82.158 [VERIFY: cfr40_82_156 ((b))]. Why not the others: A invents a minimum charge, since the recovery rule applies to every small appliance; B borrows a non-major repair step for larger appliances and skips the required recovery; C applies Table 1, which covers appliances other than small appliances.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q35.** A vending machine holds 2 lb of refrigerant, its compressor runs, and the recovery machine was built in 2019. At 16 oz per pound, what is the least you must recover to meet the percentage requirement?

A. 25.6 oz
B. 27.2 oz
C. 28.8 oz
D. 32 oz

### Answer key
**Q35: C** — Correct: the charge is 2 x 16 = 32 oz, and with a working compressor and post-1993 equipment, 32 x 0.9 = 28.8 oz [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A is 80 percent, the level for a dead compressor or older equipment; B is 85 percent, a figure not found in the rule; D is the full charge, more than the rule requires.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q36.** A scrap yard accepts a refrigerator along with a signed statement that its refrigerant was recovered. What must that statement include?

A. The appliance serial number and a recovery sticker
B. The recovering person's name and address and the recovery date
C. The pounds of refrigerant recovered and its brand name
D. The technician's certificate number and the card's expiration date

### Answer key
**Q36: B** — Correct: a signed statement must name the person who did the recovery, give that person's address and state the recovery date [VERIFY: cfr40_82_155 ((b)(2))]. Why not the others: A relies on a sticker, which EPA does not accept as proof; C lists details the statement rule does not require; D assumes a card expires, though 608 credentials do not, and asks for items the rule does not list.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

**Q37.** How long must a final processor keep the signed statements and contracts it obtains for small appliances?

A. 2 years
B. 3 years
C. 5 years
D. 7 years

### Answer key
**Q37: B** — Correct: the final processor keeps copies on site, on paper or electronically, for three years [VERIFY: cfr40_82_155 ((c))]. Why not the others: A is shorter than the retention period in the rule; C is longer than the rule requires; D is not a period in the disposal rule.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

**Q38.** A peddler delivers ten window air conditioners to a scrap yard, each with a sticker reading "refrigerant removed." What does EPA say about that sticker?

A. It is not accepted; the yard needs a signed statement
B. It is unnecessary, since window units need no verification
C. It is accepted for any load of fewer than 20 units
D. It is accepted if it is dated and initialed

### Answer key
**Q38: A** — Correct: EPA will not take a sticker as proof of recovery, so the final disposer must still get a signed statement [VERIFY: epa608_safe_disposal (Disposal of Equipment that Enters the Waste Stream)]. Why not the others: B ignores the final processor's duty to verify recovery for small appliances; C invents a load-size exception; D treats a sticker as proof, which EPA does not allow.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

**Q39.** A scrap recycler wants to use the contract option instead of collecting signed statements for each delivery. Which supplier is that option meant for?

A. Any supplier who signs a one-page form at the gate
B. A peddler who brings a truckload once a year
C. A homeowner dropping off one old freezer
D. A regular commercial supplier that delivers often

### Answer key
**Q39: D** — Correct: EPA says the contract option is for regular commercial suppliers and not for infrequent ones [VERIFY: epa608_safe_disposal (Disposal of Equipment that Enters the Waste Stream)]. Why not the others: A turns the contract option into a per-visit form, which it is not; B describes an infrequent supplier, which EPA names as unsuitable for contracts; C describes an infrequent individual supplier, for whom EPA says contracts are not appropriate.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

**Q40.** A freezer arrives at a landfill with no refrigerant left because someone cut its refrigerant line to empty it. May the landfill accept a statement that the refrigerant "leaked out"?

A. No; appliances without refrigerant can never be accepted
B. Yes; any empty appliance qualifies for a leaked-out statement
C. No; a deliberately cut line does not count as leaking out
D. Yes, if the person who cut the line signs within 30 days

### Answer key
**Q40: C** — Correct: "leaked out" covers system failures, accidents and other unavoidable events, not deliberate acts like snipping refrigerant lines [VERIFY: cfr40_82_155 ((b)(2)(iii))]. Why not the others: A ignores that genuinely leaked-out units may be accepted with a signed statement; B ignores the rule's exclusion of negligent and deliberate releases; D invents a signing window that fixes nothing.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

**Q41.** A technician recovers from a dehumidifier with a working compressor, using a 2017 recovery machine. The calibrated gauge reaches 4 in Hg vacuum, but the recovered weight is only 85 percent of the nameplate charge. Has the recovery requirement been met?

A. No, because a working compressor always requires 90 percent
B. No, because the vacuum option applies only to pre-1993 machines
C. Yes, but only when the dehumidifier is headed for disposal
D. Yes, because reaching 4 in Hg vacuum satisfies the rule by itself

### Answer key
**Q41: D** — Correct: the rule lists evacuation to four inches of mercury vacuum as its own option, alongside the percentages, whatever the equipment date or compressor condition [VERIFY: cfr40_82_156 ((b)(3))]. Why not the others: A treats the 90 percent level as the only route, but the vacuum is a separate way to comply; B ties the vacuum option to the equipment date, which only the percentages depend on; C limits the vacuum option to disposal, though the rule applies it before opening an appliance as well.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-recovery-levels -->

**Q42.** A technician recovers refrigerant from a window air conditioner that is going to scrap. The compressor runs, and the recovery machine was built in 2019. Which recovery level applies?

A. The service level for small appliances, here 90 percent
B. The Table 1 level for high-pressure appliances
C. Enough to bring the unit down to 0 psig
D. Whatever comes out, because the unit is headed for scrap

### Answer key
**Q42: A** — Correct: recovery for disposal must reach the 82.156(b) levels, and post-1993 equipment with a working compressor means 90 percent [VERIFY: cfr40_82_155 ((a))]. Why not the others: B applies Table 1, which does not cover small appliances; C borrows a non-major repair step for other appliances; D ignores that disposal triggers the same recovery levels as service.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

**Q43.** A recovery device will be used only to evacuate small appliances before they are scrapped. Besides meeting the 90 and 80 percent test, how else may it be certified?

A. By reaching a four-inch vacuum on a calibrated gauge
B. By registering it with the EPA Regional Office
C. By recovering 70 percent of a test charge
D. By reaching 25 mm Hg absolute on any test

### Answer key
**Q43: A** — Correct: equipment used to evacuate small appliances before disposal may also be certified if it can reach a four-inch vacuum on a properly calibrated gauge [VERIFY: cfr40_82_158 ((e)(5))]. Why not the others: B describes a registration EPA no longer requires; C states a level that appears nowhere in the rule; D borrows the low-pressure appliance evacuation level.

<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-disposal -->

### Practice set: recovery techniques, access valves and refrigerant identification (Q44-Q73)

**Q44.** Which description fits system-dependent ("passive") recovery equipment?

A. It is legal only when built into the appliance to serve as its pump-out unit
B. It needs components inside the appliance to remove the refrigerant
C. It cleans recovered refrigerant to the reclaim standard
D. It has its own compressor and works without the appliance

### Answer key
**Q44: B** — Correct: system-dependent equipment requires the help of components contained in the appliance [VERIFY: cfr40_82_152 ("System-dependent recovery equipment")]. Why not the others: A confuses the pump-out exception for charges above 15 lb with the definition; C describes reclaiming, which happens at a certified reclaimer; D describes self-contained recovery equipment.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q45.** A technician who carries a passive recovery device for refrigerators is asked to recover a 25 lb charge from a packaged unit that has no pump-out unit. May the passive device be used?

A. No, since 25 lb is over the 15 lb passive limit
B. Yes, as long as the unit's compressor is running
C. No, because passive devices are limited to 5 lb charges
D. Yes, because passive devices work on a charge of any size

### Answer key
**Q45: A** — Correct: system-dependent equipment is barred on appliances holding over 15 lb unless it is a permanently attached pump-out unit, and this packaged unit has none [VERIFY: cfr40_82_156 ((e))]. Why not the others: B confuses the run-the-compressor technique with the charge limit; C puts the limit at the small-appliance size instead of 15 lb; D ignores the 15 lb ceiling the rule sets for system-dependent equipment.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q46.** You are using a passive recovery device on an under-counter ice maker whose compressor still runs. What should you do with the compressor?

A. Cut its power and strike its shell
B. Heat it with a torch before you start
C. Run it during the recovery
D. Keep it off so that it cannot overheat

### Answer key
**Q46: C** — Correct: EPA lists operating a working compressor as a step in system-dependent recovery, because it pushes refrigerant toward the container [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A applies the dead-compressor technique to a compressor that works; B adds a flame hazard and is not the step for a working compressor; D throws away the pumping help that passive recovery depends on.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q47.** Why should you install access valves on both the high side and the low side when recovering from a small appliance whose compressor will not run?

A. A second valve is required on any repair, even with a working compressor
B. The second valve lets noncondensables escape to the room
C. Refrigerant is trapped on both sides of the metering device
D. Two valves double the vacuum that the device can pull

### Answer key
**Q47: C** — Correct: EPA lists installing both valves on units with inoperative compressors, since a stopped system holds refrigerant on each side of the capillary restriction [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A turns an inoperative-compressor practice into a blanket rule; B describes a release, which the venting prohibition forbids; D invents a link between valve count and vacuum depth.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q48.** During passive recovery from a refrigerator with a dead compressor, what helps release refrigerant held in the compressor's oil?

A. Draining the oil through the process stub into a pan
B. Warming the compressor and striking its shell sharply
C. Packing the compressor in ice to condense the refrigerant
D. Charging nitrogen into the system to push refrigerant out

### Answer key
**Q48: B** — Correct: EPA lists heating and sharply striking the compressor as a method for inoperative compressors [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A releases refrigerant-laden oil to the open air; C cools the oil, which keeps more refrigerant dissolved in it; D adds a noncondensable that contaminates the recovered refrigerant.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q49.** For a small appliance with an inoperative compressor, EPA's topics describe using a vacuum pump together with what kind of container?

A. A nitrogen cylinder with its regulator removed
B. A disposable refrigerant cylinder
C. The appliance's own suction accumulator
D. A non-pressurized recovery container

### Answer key
**Q49: D** — Correct: EPA lists using a vacuum pump with a non-pressurized recovery container as a passive method [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A is a high-pressure gas cylinder, not a recovery container; B must never be refilled with recovered refrigerant; C is part of the system being emptied, not a container outside it.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q50.** A technician has only a self-contained recovery machine, and the small appliance's compressor is dead. Can the technician still recover the refrigerant?

A. No; a dead compressor must be replaced before any recovery
B. Yes, but only after venting the high side to relieve pressure
C. No; a self-contained machine needs the appliance compressor running
D. Yes; the machine does not depend on the appliance's compressor

### Answer key
**Q50: D** — Correct: self-contained equipment removes refrigerant without the help of components contained in the appliance [VERIFY: cfr40_82_152 ("Self-contained recovery equipment")]. Why not the others: A invents a repair-first step, since recovery comes before opening the system; B adds a release that the venting prohibition forbids; C describes system-dependent equipment, not self-contained.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q51.** Under Appendix C, recovery devices for small appliances are tested under which compressor conditions?

A. Working compressors alone, since passive devices need one running
B. A single high-side compressor tested at 4 in Hg vacuum
C. Working and nonworking compressors, high-side and low-side
D. Nonworking compressors alone, as the harder of the two cases

### Answer key
**Q51: C** — Correct: Appendix C tests a high-side case and a low-side case compressor, each in working and nonworking condition [VERIFY: cfr40_82F_appendix_C (four compressor scenarios)]. Why not the others: A leaves out the nonworking tests that set the 80 percent level; B drops the low-side stand and confuses the vacuum option with the test; D leaves out the working tests that set the 90 percent level.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q52.** A technician wants to use a system-dependent device on a vending machine holding 2.5 lb of refrigerant, and the compressor runs. Is that allowed?

A. No; system-dependent devices are only for permanently attached pump-out units
B. Yes, but only when the refrigerant in it is a CFC
C. No; vending machines must be emptied with self-contained machines
D. Yes; the charge is well under the limit for system-dependent equipment

### Answer key
**Q52: D** — Correct: system-dependent equipment is barred only on appliances with more than 15 lb, and 2.5 lb is far below that [VERIFY: cfr40_82_156 ((e))]. Why not the others: A confuses the exception for large appliances with a general ban; B invents a refrigerant condition the rule does not contain; C invents an equipment rule for one kind of small appliance.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q53.** A technician recovers from a dead-compressor refrigerator through a single access valve on the low side only. What is the likely result?

A. The compressor restarts once the low side is in vacuum
B. Air is drawn in through the high side and mixes in
C. Recovery runs faster because the hose run to the container is shorter
D. High-side refrigerant stays behind and the level may be missed

### Answer key
**Q53: D** — Correct: EPA expects both high- and low-side valves on units with inoperative compressors, because a single low-side valve cannot draw out the high side [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A invents a restart, since a dead compressor stays dead; B invents a leak path, since the high side is still sealed; C ignores the refrigerant left behind the metering device.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q54.** Which recovery equipment used on small appliances must be certified under 40 CFR 82.158(e)?

A. Only self-contained machines, since passive devices are exempt
B. Only equipment built on or after January 1, 2017
C. Every type used on small appliances, passive or self-contained
D. No equipment, since certification starts at a 50 lb charge

### Answer key
**Q54: C** — Correct: all equipment used to service or scrap small appliances must be certified to the 90 and 80 percent levels [VERIFY: cfr40_82_158 ((e))]. Why not the others: A invents an exemption for system-dependent equipment; B confuses one certification-appendix date with the scope of the rule; D borrows the leak-repair threshold for a rule that has none.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-passive-recovery -->

**Q55.** What must every small appliance sold (other than one charged only with an exempt refrigerant) be equipped with?

A. A process stub for removing refrigerant at service and disposal
B. A label that states the refrigerant's global warming potential
C. A sight glass for reading the level of liquid refrigerant
D. A permanent service valve on both the high and low sides

### Answer key
**Q55: A** — Correct: no one may sell a small appliance without a process stub that eases refrigerant removal at servicing and disposal [VERIFY: cfr40_82_154 ((e))]. Why not the others: B names a label the rule does not call for; C names a component the rule does not mention; D describes split-system service valves, which the rule does not require on small appliances.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q56.** A sealed-system repair on a refrigerator is finished, and a solderless piercing-type access fitting is still clamped on the line. What should the technician do?

A. Wrap it tightly in tape so it stays put
B. Paint it so it will not corrode
C. Remove it, since such fittings tend to leak over time
D. Leave it in place so the next service call goes faster

### Answer key
**Q56: C** — Correct: EPA lists removing solderless access fittings at the end of service [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A covers the fitting without removing the leak risk; B addresses corrosion, not the leak risk of a temporary fitting; D keeps a temporary fitting that becomes a leak point.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q57.** A technician connects hoses to a water cooler only to read the pressures. Under the definitions, what is that act?

A. Opening the appliance, but only on CFC units
B. Neither opening the appliance nor technician work
C. Technician work, but not opening the appliance
D. Opening the appliance, so recovery must come first

### Answer key
**Q57: C** — Correct: connecting hoses and gauges is not opening an appliance, yet the technician definition lists it as an activity that needs certification [VERIFY: cfr40_82_152 ("Technician")] [VERIFY: cfr40_82_152 ("Opening an appliance")]. Why not the others: A invents a refrigerant condition the definitions do not have; B ignores that attaching hoses and gauges is listed as technician work; D ignores that hose connections are excluded from opening an appliance.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q58.** A small amount of refrigerant escapes when a technician disconnects a hose after recovering with certified equipment and following the required practices. How is that release treated?

A. As a de minimis release, not a venting violation
B. As allowed if the loss stays under 1 oz of refrigerant
C. As a violation that must be reported to EPA in 30 days
D. As allowed for HFCs but not for CFCs or HCFCs

### Answer key
**Q58: A** — Correct: releases during good-faith recovery are de minimis when the required practices, equipment and certification rules are observed, and EPA names hose connections as an example [VERIFY: epa608_venting (Types of Releases)] [VERIFY: cfr40_82_154 ((a)(2))]. Why not the others: B invents a weight limit the rule does not set; C invents a reporting duty for a permitted release; D invents a refrigerant condition for the de minimis rule.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q59.** After recovering a freezer's charge into a recovery bag, a technician empties the bag outdoors behind the shop. How does the rule treat this?

A. As a de minimis release made during recovery
B. As permitted, since the refrigerant left the appliance first
C. As a breach of the venting prohibition
D. As permitted for small appliances, which are exempt

### Answer key
**Q59: C** — Correct: knowingly letting go of refrigerant after recovering it breaks the venting prohibition [VERIFY: cfr40_82_154 ((a)(3))]. Why not the others: A misapplies de minimis, which covers small losses during good-faith recovery, not dumping a container; B ignores that recovered refrigerant may not be knowingly released; D invents an exemption, since small appliances are covered by the prohibition.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q60.** Which fitting lets a technician reach the refrigerant in a sealed small appliance without cutting a refrigerant line?

A. A piercing access valve clamped onto the tubing
B. A sight glass brazed into the liquid line
C. A Schrader core removal tool on the cabinet
D. A flare union installed after cutting the line

### Answer key
**Q60: A** — Correct: EPA's topics assume access valves on small appliances, and a clamp-on piercing valve reaches the refrigerant through the tubing wall [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: B shows the refrigerant but gives no hose connection; C needs a service port that sealed small appliances usually lack; D requires cutting a charged line, which would release refrigerant.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q61.** Why does a technician usually have to install an access valve before recovering from a household refrigerator?

A. The rule calls for a new valve at each visit to the unit
B. It ships sealed, with a process stub but no service valves
C. Its refrigerant must be recovered through the condensate drain
D. Its factory service valves are removed when the unit is installed

### Answer key
**Q61: B** — Correct: small appliances are sold with a process stub for refrigerant removal, so an access valve is added to reach the refrigerant [VERIFY: cfr40_82_154 ((e))]. Why not the others: A invents a rule, since the valve is a means of access, not a requirement; C confuses the condensate drain with the refrigerant circuit; D invents a removal step, since such units do not ship with service valves.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-access-valves -->

**Q62.** A refrigerator has been off overnight in a 75 °F shop. To identify the refrigerant inside, what should the standing pressure be compared with?

A. The P-T chart pressure for each candidate refrigerant at 75 °F
B. The suction pressure that was recorded while the unit was running
C. The pressure of the cylinder you plan to charge with
D. The maximum design pressure printed on the nameplate

### Answer key
**Q62: A** — Correct: EPA expects technicians to use pressure and temperature to identify refrigerants, matching a standing reading to chart values at the measured temperature [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: B is a running pressure, which does not follow the saturation chart; C measures a different container at a different temperature; D is a strength rating, not a saturation pressure.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q63.** A water cooler has sat unplugged at a steady room temperature. Its standing pressure is clearly higher than the chart value for the nameplate refrigerant at that temperature. What is the most likely cause?

A. Air or another noncondensable gas in the system
B. Moisture frozen at the metering device
C. A partly restricted capillary tube
D. A refrigerant undercharge with no liquid left

### Answer key
**Q63: A** — Correct: EPA expects technicians to detect noncondensables with pressure and temperature, and noncondensables add pressure above the refrigerant's saturation value [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: B is a running problem that does not raise an equalized standing pressure; C affects running pressures, not an equalized standing pressure; D would read below the chart value, not above it.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q64.** For a standing pressure reading to match the P-T chart, which conditions must hold?

A. Gauge on the high side alone, with the unit running
B. Unit off, temperature uniform, some liquid still inside
C. Compressor running for ten minutes before the reading is taken
D. System pulled into a deep vacuum before the reading

### Answer key
**Q64: B** — Correct: the P-T method relies on a pure refrigerant with liquid present at one temperature, so the unit must be off and equalized [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A reads a running high-side pressure, not a standing one; C gives running pressures that do not follow the saturation chart; D removes the refrigerant whose pressure you meant to read.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q65.** A small appliance's standing pressure reads 28 psig, and the P-T table you are using lists absolute pressures. What is the reading in psia?

A. 13.3 psia
B. 28 psia
C. 42.7 psia
D. 56 psia

### Answer key
**Q65: C** — Correct: gauge pressure plus 14.7 gives absolute pressure, so 28 + 14.7 = 42.7 psia [VERIFY: epa608_test_topics (Type 2, Refrigeration)]. Why not the others: A subtracts 14.7 instead of adding it; B leaves out the atmospheric pressure that a gauge reads as zero; D doubles the reading instead of adding 14.7.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q66.** A freezer has sat off at room temperature, and its standing pressure is far below the chart value for its nameplate refrigerant at that temperature. What does this most likely mean?

A. The appliance has been charged with too much refrigerant
B. The gauge is reading in absolute instead of gauge units
C. Noncondensable gas has collected in the condenser
D. Little or no liquid is left, so much of the charge escaped

### Answer key
**Q66: D** — Correct: the chart value holds only while liquid is present, so a reading well below it points to a circuit with vapor only [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A would still read the saturation pressure, since extra liquid does not change it; B would show a reading higher, not lower, than a psig chart; C would push the reading above the chart value.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q67.** A freezer was once topped off with a second refrigerant that differs from the one on its nameplate. Why will a standing-pressure check no longer identify what is inside?

A. The check needs the unit running, and a mixed charge stops it
B. A mixed charge will not reliably match any one refrigerant's chart value
C. Gauges cannot register pressure in a circuit holding two refrigerants
D. Charts list absolute pressures, which a mixed charge cannot produce

### Answer key
**Q67: B** — Correct: the P-T method rests on a single pure refrigerant whose pressure is set by temperature, and a mixture follows no one refrigerant's chart line [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A reverses the method, which needs the unit off and equalized; C confuses reading the pressure, which a gauge does normally, with interpreting it; D mixes up the psig-psia conversion, which has nothing to do with how many refrigerants are present.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q68.** A dehumidifier's nameplate is unreadable. With the unit off and equalized at 70 °F, its standing pressure sits right on the chart value for R-410A at that temperature. What is the most reasonable conclusion?

A. It most likely holds R-410A with no significant noncondensables
B. Nothing, because standing pressure shows only how much charge is left
C. It holds R-410A mixed with air or another noncondensable gas
D. It most likely holds R-12, the refrigerant of older sealed units

### Answer key
**Q68: A** — Correct: a standing pressure on one refrigerant's chart value points to that refrigerant, and a reading on the line rather than above it shows no excess pressure from noncondensables [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: B forgets that with liquid present the pressure is set by temperature, not by the amount of charge; C would read above the chart value, not on it; D ignores the reading, which matched the R-410A chart value rather than R-12's.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-pressure-temperature -->

**Q69.** Which refrigerant do EPA's Type I topics name as the likely substitute for CFC-12 in small appliances?

A. R-404A
B. HCFC-123 (R-123)
C. HFC-134a
D. R-410A

### Answer key
**Q69: C** — Correct: EPA lists HFC-134a (R-134a) as the likely substitute for CFC-12 (R-12) [VERIFY: epa608_test_topics (Type 1, Recovery Techniques)]. Why not the others: A is a high-pressure commercial refrigeration blend, not the CFC-12 replacement named; B is a low-pressure chiller refrigerant; D is a high-pressure air-conditioning blend.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-small-appliance-refrigerants -->

**Q70.** How does EPA's SNAP list treat HFC-134a in new household refrigerators and freezers?

A. Acceptable in new equipment with no restrictions
B. Acceptable only as a retrofit for CFC-12 after 2030
C. Unacceptable in new equipment since its 1994 listing
D. Unacceptable in new units starting January 1, 2021

### Answer key
**Q70: D** — Correct: the SNAP table shows HFC-134a as unacceptable for newly built household refrigerators and freezers starting January 1, 2021 [VERIFY: snap_household_refrigerators (HFC-134a row)]. Why not the others: A ignores the 2021 change on the SNAP list; B invents a date and limit that the SNAP table does not show; C confuses the original 1994 listing date with the date it became unacceptable.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-small-appliance-refrigerants -->

**Q71.** Many new household refrigerators use isobutane (R-600a) or propane (R-290). Which ASHRAE safety class does EPA's SNAP list show for both?

A. A1
B. A2L
C. B1
D. A3

### Answer key
**Q71: D** — Correct: both are listed in safety class A3, the higher-flammability class [VERIFY: snap_household_refrigerators (R-600a and R-290 rows)]. Why not the others: A is the class SNAP lists for HFC-134a, a nonflammable refrigerant; B is the lower-flammability class of refrigerants such as R-32; C is a higher-toxicity class that SNAP does not assign to either.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-small-appliance-refrigerants -->

**Q72.** Why does HFC-134a have an ozone depletion potential of zero?

A. Its GWP is higher than 1,000
B. Its molecule contains no chlorine
C. It is in safety class A1
D. It breaks down before it leaves the system

### Answer key
**Q72: B** — Correct: HFCs contain no chlorine or bromine, so they do not deplete ozone and have an ODP of 0 [VERIFY: epa608_test_topics (glossary, Hydrofluorocarbon)]. Why not the others: A confuses global warming potential with ozone depletion; C describes toxicity and flammability, not ozone depletion; D invents a property, since HFCs are stable and simply lack chlorine.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-small-appliance-refrigerants -->

**Q73.** What is one environmental reason makers of household refrigerators moved from HFC-134a to isobutane?

A. Isobutane needs no recovery under any rule
B. Isobutane's GWP is 3, versus 1,430 for HFC-134a
C. HFC-134a has an ozone depletion potential of 1
D. Isobutane has a lower flammability class than HFC-134a

### Answer key
**Q73: B** — Correct: SNAP lists a GWP of 3 for R-600a and 1,430 for HFC-134a [VERIFY: snap_household_refrigerators (HFC-134a and R-600a rows)]. Why not the others: A overstates its venting exemption, which applies only in named end-uses; C gives an HFC the ODP of a CFC, while HFC-134a's ODP is 0; D reverses the classes, since isobutane is A3 and HFC-134a is A1.

<!-- TAG: t1 | OUTLINE: I.3 | TEACH: ch08-small-appliance-refrigerants -->

### Practice set: safety (Q74-Q80)

**Q74.** What can happen to refrigerant that is exposed to an open flame or a glowing heating element?

A. It converts into an HFC with zero ODP
B. It becomes a nonflammable inert gas
C. It can break down into toxic products
D. It turns into harmless water vapor

### Answer key
**Q74: C** — Correct: EPA lists refrigerant decomposition products at high temperatures as a Type I safety topic [VERIFY: epa608_test_topics (Type 1, Safety)]. Why not the others: A invents a chemical change that heat does not cause; B assumes heat makes refrigerant safer, which it does not; D ignores the toxic breakdown products the topic warns about.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->

**Q75.** A technician must braze a new filter-drier into a household freezer. What must happen before the torch touches the line?

A. The freezer is left charged to keep air out of the tubing
B. Nitrogen is added to the refrigerant charge inside
C. The refrigerant is recovered from the freezer
D. The charge is released through the process stub

### Answer key
**Q75: C** — Correct: the refrigerant must be recovered before a small appliance is opened, and recovering it also keeps it away from the flame, where it could decompose [VERIFY: epa608_test_topics (Type 1, Safety)] [VERIFY: cfr40_82_156 ((b))]. Why not the others: A puts refrigerant in the flame's path and opens a charged circuit; B mixes a noncondensable into the charge and still leaves refrigerant at the flame; D is a knowing release that the venting prohibition forbids.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->

**Q76.** Where should a technician look up the hazardous decomposition products of the refrigerant in a particular appliance?

A. In the Section 608 recordkeeping rules
B. On the recovery machine's certification label
C. On the appliance's electrical wiring diagram
D. In that refrigerant's safety data sheet

### Answer key
**Q76: D** — Correct: EPA points to safety data sheets as a source of toxicity and flammability information for refrigerants [VERIFY: snap_refrigerant_safety (Toxicity and Flammability of Refrigerants)]. Why not the others: A covers records, not chemical hazards; B states equipment certification, not refrigerant hazards; C covers the circuits, not chemical hazards.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->

**Q77.** During passive recovery, a technician wants to warm a dead compressor to free refrigerant from its oil. Why should a torch not be used?

A. Heat drives refrigerant deeper into the oil
B. Its flame can decompose escaping refrigerant
C. A torch cannot warm the shell at all
D. Warming the compressor is banned during recovery

### Answer key
**Q77: B** — Correct: refrigerant at high temperatures breaks down into hazardous products, so a flameless heat source is the safe choice [VERIFY: epa608_test_topics (Type 1, Safety)]. Why not the others: A reverses the effect, since warming releases refrigerant from oil; C ignores that a torch heats quickly, which is not the problem; D ignores that EPA lists heating the compressor as a passive method.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->

**Q78.** You are recovering R-290 (propane) from a stand-alone retail freezer. Which hazard should drive your precautions?

A. No hazard, since propane is exempt from venting rules
B. Ozone depletion, since propane contains chlorine
C. High toxicity, since it is a class B refrigerant
D. Flammability, so keep ignition sources away

### Answer key
**Q78: D** — Correct: SNAP lists R-290 in safety class A3, the higher-flammability class, and EPA names flammability as a refrigerant risk [VERIFY: snap_refrigerant_safety (opening paragraph)] [VERIFY: snap_household_refrigerators (R-290 row)]. Why not the others: A confuses a venting exemption with an absence of fire risk; B gives a hydrocarbon a chlorine atom it does not have; C assigns a toxicity class SNAP does not give propane.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->

**Q79.** A large refrigerant release fills a small, closed utility closet where a technician is working. What is the most immediate danger to the technician?

A. Static shock from the refrigerant hoses
B. Ozone depletion inside the closed room
C. A rise in the closet's air temperature
D. Refrigerant vapor pushing out breathable air

### Answer key
**Q79: D** — Correct: EPA lists oxygen deprivation among the exposure risks of refrigerant [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A is not one of the refrigerant risks EPA lists; B is a stratospheric effect, not a hazard in the room; C has the effect backward, since escaping refrigerant cools the space.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->

**Q80.** A technician will connect hoses where liquid refrigerant could spray. Under OSHA's rules, what must the employer ensure the technician uses?

A. Eye or face protection such as goggles
B. A hard hat rated for overhead work
C. Hearing protection such as earplugs
D. Steel-toe boots for the job site

### Answer key
**Q80: A** — Correct: employers must ensure eye or face protection when employees face hazards from liquid chemicals or chemical gases or vapors [VERIFY: cfr29_1910_133 ((a)(1))]. Why not the others: B addresses falling objects, not liquid refrigerant; C addresses noise, not liquid or vapor exposure; D addresses crushed feet, not liquid refrigerant.

<!-- TAG: t1 | OUTLINE: I.4 | TEACH: ch08-decomposition-safety -->
