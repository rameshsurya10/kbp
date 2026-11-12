# Chapter 3: Section 608 Rules: Venting, Sales, Certification, Reclaim and Records

<!-- drafting-notes: Chapter 3, core section, 40 items, outline code C.3 only. Drafted 2026-11-12 from the cached regulation text in tools/refcache (40 CFR 82.152, 82.154, 82.155, 82.156, 82.157, 82.158, 82.161, 82.164, 82.166, Appendix A; 40 CFR 84.104, 84.106, 84.112) and the EPA Section 608 pages. Leak repair is only an overview here (two programs named); Chapter 9 teaches it in depth. Evacuation levels belong to Chapters 6 and 10; small-appliance recovery percentages to Chapter 8. Ledger: sme/03-section-608-rules.md. -->

Most of the Core test is about refrigerant itself: what it does to the ozone layer, how it moves through a system, how you get it out safely. This chapter covers the other part, the rulebook. Section 608 of the Clean Air Act gave EPA the power to write the regulations in 40 CFR Part 82, Subpart F, and those rules decide who may open a system, who may buy refrigerant, what recovery machine you may use, where recovered refrigerant may go and what paperwork follows it. Since January 1, 2026 a second set of rules under the AIM Act (40 CFR Part 84, Subpart C) adds requirements for HFC refrigerants, and you will see where the two overlap.

Read every rule here as "what the exam expects a technician to know". Regulations change, so check the current text of 40 CFR Part 82 and Part 84 and confirm details with your certifying program before you rely on a number in the field.

## What the rules cover (C.3) {#ch03-covered-equipment}

The regulation calls almost every piece of refrigeration or air-conditioning equipment an **appliance**: any device used for household or commercial purposes whose refrigerant is a class I or class II substance or one of their substitutes. Air conditioners, refrigerators, freezers, chillers and even motor vehicle air conditioners fit that definition. [VERIFY: cfr40_82_152 ("Appliance")] "Refrigerant" is defined just as broadly: it includes blends and mixtures, and it covers both the ozone-depleting substances and the substitutes that replaced them, as long as the substance is used to move heat and provide cooling. [VERIFY: cfr40_82_152 ("Refrigerant")]

In plain terms, class I substances are the CFCs (R-11, R-12 and their relatives) and class II substances are the HCFCs such as HCFC-22 (R-22) and HCFC-123. [VERIFY: ods_phaseout_class_i (introduction)] [VERIFY: ods_phaseout_class_ii (introduction)] The substitutes include HFCs such as HFC-134a and blends such as R-410A, which do not deplete ozone but still add to global warming. [VERIFY: snap_ten_questions (HFC-134a answer)] [VERIFY: ods_home_ac_r22 (replacement refrigerants)]

Older study material describes the rules as covering "CFC and HCFC equipment". That was true when the program started. Today the main servicing rules reach further: since January 1, 2018 the technician certification, safe-disposal and evacuation sections apply to appliances that hold a class I or class II refrigerant **or a substitute that is not exempt**, which brings HFC systems under the same practices. [VERIFY: cfr40_82_161 (introductory text)] [VERIFY: cfr40_82_156 (introductory text)] [VERIFY: cfr40_82_155 (introductory text)]

One family of appliances is handled differently. Motor vehicle air conditioners (MVACs) sit inside the appliance definition, but their servicing is governed by Section 609 of the Clean Air Act (40 CFR Part 82, Subpart B). Section 608 still reaches the MVAC jobs that Section 609 does not cover, such as disposing of a vehicle's air conditioner and buying refrigerant for MVAC use. [VERIFY: epa608_608_vs_609 (overview)]

The AIM Act rules in 40 CFR Part 84, Subpart C exist to maximize reclaiming, cut releases of HFCs from equipment and protect technicians and consumers. [VERIFY: cfr40_84_100 (purpose)] You will meet two of them in this chapter: the reclaim rules (84.104 and 84.112) and the HFC leak-repair program (84.106).

### Practice set: what the rules cover (Q1-Q2)

**Q1.** A technician is asked to repair the air conditioner in a company's delivery van. Which set of federal rules governs that servicing work?

A. The Section 609 rules for motor vehicle air conditioners, found in 40 CFR Part 82, Subpart B
B. The Section 608 Type II rules, because the van's system runs at high pressure
C. The Section 608 Type I rules, because the van's system holds a small charge
D. No federal rules, because vehicle air conditioners fall outside the appliance definition

### Answer key
**Q1: A** — Correct: motor vehicle air conditioners are appliances under the definition, but their servicing is governed by Section 609 and Subpart B, not by the Section 608 servicing rules [VERIFY: epa608_608_vs_609 (overview)]. Why not the others: B applies a stationary-equipment certification type to a vehicle system that Section 609 governs; C treats the van's system as a small appliance, which must be factory-sealed stationary equipment; D is wrong because the appliance definition expressly includes motor vehicle air conditioners.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-covered-equipment -->

**Q2.** Since January 1, 2018, the technician certification requirement in 40 CFR 82.161 applies to people who work on appliances containing which refrigerants?

A. CFC refrigerants alone, since they have the highest ozone depletion potential
B. CFC and HCFC refrigerants, but not the substitutes that replaced them
C. HFCs and substitutes with a GWP above 53, under the AIM Act rules
D. Any class I or class II refrigerant, or a substitute that is not exempt

### Answer key
**Q2: D** — Correct: from January 1, 2018 the certification rule reaches work on appliances that hold a CFC or HCFC refrigerant, or a substitute that is not exempt [VERIFY: cfr40_82_161 (introductory text)]. Why not the others: A drops the HCFCs and the substitutes that the rule covers; B describes the scope before January 1, 2018, when substitutes were not yet covered; C borrows the GWP-above-53 test from the AIM Act leak-repair rule, which has nothing to do with technician certification.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-covered-equipment -->

## Pressure classes and appliance types (C.3) {#ch03-pressure-classes}

Many Section 608 requirements change with the pressure class of the appliance, and the certification types follow the same lines. The class depends on the refrigerant, not on the equipment, and it is set by one measurement: the refrigerant's liquid phase saturation pressure at 104 °F, stated in **psia** (absolute). [VERIFY: cfr40_82_152 ("Low-pressure appliance")]

| Class | Saturation pressure at 104 °F | Examples the regulation names |
|---|---|---|
| Low-pressure | below 45 psia | R-123, R-11, R-245fa, R-113 |
| Medium-pressure | 45 to 170 psia | R-12, R-134a, R-500, R-114, R-124 |
| High-pressure | 170 to 355 psia | R-410A, R-22, R-502, R-407C, R-407A |
| Very high-pressure | above 355 psia, or a critical temperature below 104 °F | R-23, R-13, R-508B, R-508A, R-503 |

The class limits and examples above are read from the definitions in 40 CFR 82.152. [VERIFY: cfr40_82_152 ("Medium-pressure appliance", "High-pressure appliance", "Very high-pressure appliance")]

Because the limits are absolute pressures, a reading from a gauge must be converted before you compare it. A gauge reads zero at atmospheric pressure, so you add 14.7 to a psig value to get psia. A refrigerant whose published saturation pressure at 104 °F is 100 psig sits at 100 + 14.7 = 114.7 psia, which is in the medium-pressure band. Forgetting the conversion near a boundary puts the refrigerant in the wrong class.

Two more appliance types have their own definitions:

- A **small appliance** is built, charged and hermetically sealed at the factory and holds no more than 5 lb of refrigerant. The regulation's examples include household and commercial refrigerators and freezers, vending machines, water coolers, dehumidifiers, ice makers that fit under a counter, packaged terminal heat pumps, and room and window air conditioners. [VERIFY: cfr40_82_152 ("Small appliance")] A system charged in the field, such as a split-system air conditioner, is not a small appliance even when its charge is under 5 lb, because it was not charged and sealed at the factory.
- An **MVAC-like appliance** is an open-drive, vapor-compression system holding 20 lb or less of refrigerant that cools the operator or passenger compartment of an off-road vehicle or piece of equipment, such as a farm tractor cab. [VERIFY: cfr40_82_152 ("MVAC-like appliance")]

### Practice set: pressure classes and appliance types (Q3-Q7)

**Q3.** A refrigerant has a liquid phase saturation pressure of 300 psia at 104 °F. Under 40 CFR 82.152, an appliance using it belongs to which class?

A. Low-pressure
B. Medium-pressure
C. High-pressure
D. Very high-pressure

### Answer key
**Q3: C** — Correct: the high-pressure class runs from 170 to 355 psia (liquid phase saturation pressure at 104 °F) [VERIFY: cfr40_82_152 ("High-pressure appliance")]. Why not the others: A needs a value below 45 psia; B covers only 45 to 170 psia; D starts above 355 psia or at a critical temperature below 104 °F.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-pressure-classes -->

**Q4.** Which refrigerant does the Section 608 regulation name as an example of a refrigerant used in low-pressure appliances?

A. R-123
B. R-134a
C. R-502
D. R-503

### Answer key
**Q4: A** — Correct: R-123 is one of the regulation's examples of a low-pressure refrigerant, along with R-11, R-113 and R-245fa [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: B is a medium-pressure example; C is a high-pressure example; D is a very high-pressure example.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-pressure-classes -->

**Q5.** A manufacturer's data sheet lists a new refrigerant's saturation pressure at 104 °F as 160 psig. Which pressure class does an appliance using it fall into?

A. High-pressure because the absolute value is 174.7 psia
B. Medium-pressure because the absolute value is 160 psia
C. Medium-pressure because the absolute value is 145.3 psia
D. Very high-pressure because any value above 150 psig is very high

### Answer key
**Q5: A** — Correct: the class limits are in psia, so convert first, 160 + 14.7 = 174.7 psia, which is inside the 170 to 355 psia high-pressure band [VERIFY: cfr40_82_152 ("High-pressure appliance")]. Why not the others: B reads the gauge value as if it were absolute and skips the conversion; C subtracts atmospheric pressure instead of adding it; D invents a 150 psig cutoff, while the very high class starts above 355 psia.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-pressure-classes -->

**Q6.** A refrigerant's saturation pressure at 104 °F is listed as 25 psig. Which pressure class does an appliance using it fall into?

A. Medium-pressure because a positive gauge reading rules out the low class
B. Medium-pressure because the absolute value is 54.9 psia
C. Low-pressure because the absolute value is 39.7 psia
D. High-pressure because the absolute value is 170 psia

### Answer key
**Q6: C** — Correct: 25 + 14.7 = 39.7 psia, which is below the 45 psia limit, so the appliance is low-pressure [VERIFY: cfr40_82_152 ("Low-pressure appliance")]. Why not the others: A judges the class by the gauge sign, but the low class is defined in absolute pressure and can sit above 0 psig; B adds 29.9, the atmosphere in inches of mercury, to a reading in psig, mixing units; D gives a value with no basis, since 25 psig converts to far less than the 170 psia floor of the high class.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-pressure-classes -->

**Q7.** Which of these units meets the Section 608 definition of a small appliance?

A. A vending machine factory-built, charged and sealed with 3 lb of refrigerant
B. A residential split-system air conditioner charged on site with 4 lb of refrigerant
C. A walk-in cooler built on site with a remote condensing unit holding 12 lb of refrigerant
D. A reach-in display case built and sealed at the factory with 7 lb of refrigerant

### Answer key
**Q7: A** — Correct: a small appliance is built, charged and sealed at the factory and holds no more than 5 lb, and vending machines are a named example [VERIFY: cfr40_82_152 ("Small appliance")]. Why not the others: B is charged on site, so it fails the factory-charged test even with a small charge; C is site-built and holds more than 5 lb; D is factory-sealed but holds more than the 5 lb limit.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-pressure-classes -->

## The venting prohibition (C.3) {#ch03-venting-prohibition}

The center of the whole program is a single prohibition: nobody who maintains, services, repairs or disposes of an appliance may **knowingly** vent or otherwise release its refrigerant into the environment. [VERIFY: cfr40_82_154 ((a)(1))] The rule covers the ozone-depleting refrigerants and the non-exempt substitutes, so releasing R-410A on purpose is as illegal as releasing R-22. It also does not stop once the refrigerant is in a cylinder: deliberately releasing class I, class II or non-exempt substitute refrigerant **after** you have recovered it is itself a violation of the venting prohibition. [VERIFY: cfr40_82_154 ((a)(3))]

EPA describes three kinds of release that the prohibition does not reach. [VERIFY: epa608_venting (Types of Releases)]

1. **De minimis releases.** Small amounts that escape while you make a good-faith effort to recover, recycle or dispose of refrigerant, such as the puff when you connect or disconnect a hose.
2. **Releases during normal operation.** Refrigerant lost while the equipment is simply running, as opposed to while someone services it: leaks and the refrigerant that leaves with noncondensables from a mechanical purge unit. Leaks are not a free pass, though. Larger appliances must be repaired once they leak faster than the allowed rate (see the last section of this chapter).
3. **Exempt substitutes.** Refrigerants that EPA has decided do not threaten the environment when released.

"De minimis" has conditions attached. A small release counts as de minimis only when the person was following the required service and evacuation practices, using recovery or recycling equipment that meets the certification standards, holding the right technician certification and following the reclaim rules. [VERIFY: cfr40_82_154 ((a)(2)(i))] A release during sloppy work with uncertified equipment does not qualify, however small it is. The rule sets no ounce or pound size for a de minimis release.

The exempt list is specific about both the substance and the end use. Carbon dioxide, nitrogen and water are exempt in any application. Ammonia is exempt only in commercial or industrial process refrigeration and in absorption units. Hydrocarbons such as propane (R-290), isobutane (R-600a) and R-441A are exempt only in the end uses the regulation lists, for example stand-alone retail food cases, household refrigerators and freezers, vending machines and certain self-contained room air conditioners. [VERIFY: cfr40_82_154 ((a)(1)(i)-(x))] An HFC or an A2L refrigerant such as R-454B is not on the list, so the venting prohibition applies to it in full.

### Practice set: the venting prohibition (Q8-Q12)

**Q8.** Which release of refrigerant during service is permitted under the Section 608 venting prohibition?

A. Letting the last vapor out of a nearly empty system because recovering it would take too long
B. Releasing the contents of a recovery cylinder at the shop after learning the refrigerant is contaminated
C. Blowing R-22 vapor through a repaired system to flush it before charging with fresh refrigerant
D. The puff lost when a hose is disconnected during recovery done by the required practices

### Answer key
**Q8: D** — Correct: small releases that happen during a good-faith recovery done with the required practices, such as when hoses are connected or disconnected, are de minimis and not prohibited [VERIFY: epa608_venting (Types of Releases)]. Why not the others: A is a knowing release made to save time, which is exactly what the rule prohibits; B is a knowing release after recovery, which the rule names as a violation; C uses refrigerant as a flushing agent and releases it on purpose.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-venting-prohibition -->

**Q9.** Under 40 CFR 82.154, which refrigerant and end use is exempt from the venting prohibition?

A. HFC-134a in a household refrigerator that is being scrapped
B. R-454B in a residential heat pump that is being repaired
C. HCFC-22 in a packaged rooftop unit that is being retired
D. Carbon dioxide used as the refrigerant in any application type

### Answer key
**Q9: D** — Correct: carbon dioxide is exempt from the venting prohibition in any application [VERIFY: cfr40_82_154 ((a)(1)(i))]. Why not the others: A names an HFC, which is a non-exempt substitute; B names an A2L refrigerant blend, which is not on the exempt list for any end use; C names an HCFC, an ozone-depleting refrigerant that may never be vented.

<!-- FACT-CHECK: R-454B is an A2L blend and HFC-134a an HFC, neither on the exempt list | snap_residential_ac_heat_pumps (R-454B row); cfr40_82_154 (a)(1) list -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-venting-prohibition -->

**Q10.** A technician recovers R-410A from a rooftop unit into a recovery cylinder. Back at the shop, he opens the cylinder valve and lets the refrigerant escape because he has no room to store it. Which statement is correct?

A. It is legal, because the release happened after the service job at the rooftop unit was finished
B. It is a violation, since knowingly releasing recovered refrigerant is prohibited
C. It is legal, because R-410A contains no chlorine and does not deplete ozone
D. It is legal, as long as the cylinder held less than 1 lb of refrigerant

### Answer key
**Q10: B** — Correct: knowingly releasing a class I, class II or non-exempt substitute refrigerant after it has been recovered is itself a violation of the venting prohibition [VERIFY: cfr40_82_154 ((a)(3))]. Why not the others: A ignores the rule that covers releases after recovery; C confuses zero ozone depletion with exemption, while R-410A is a non-exempt substitute; D invents a 1 lb allowance that the rule does not contain.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-venting-prohibition -->

**Q11.** A small amount of refrigerant escapes while a technician disconnects her hoses at the end of a recovery job. When does that release count as de minimis?

A. When the amount released is under one ounce, whatever practices she was using
B. When the refrigerant is an HFC, because HFC releases are de minimis by definition
C. When the building owner signs a form accepting responsibility for the release
D. When she followed the required practices and used certified recovery equipment

### Answer key
**Q11: D** — Correct: a release is de minimis only when the person was following the required practices, using certified recovery equipment and meeting the certification and reclaim rules [VERIFY: cfr40_82_154 ((a)(2)(i))]. Why not the others: A invents a size limit, and the rule ties de minimis to practices, not to an amount; B treats HFCs as automatically exempt, but they are non-exempt substitutes; C relies on an owner's signature, which cannot make a release legal.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-venting-prohibition -->

**Q12.** During normal operation, a low-pressure chiller's purge unit discharges noncondensables along with a small amount of refrigerant. How does the venting prohibition treat this release?

A. As prohibited venting, because a low-pressure chiller may not release any refrigerant
B. As a de minimis release, because it happens during a good-faith recovery attempt
C. As exempt, because low-pressure refrigerants are on the list of exempt substitutes
D. As a release from normal operation, which is not one of the prohibited releases

### Answer key
**Q12: D** — Correct: refrigerant emitted during normal operation, including releases from mechanical purging and leaks, is not one of the releases the prohibition covers [VERIFY: epa608_venting (Types of Releases)]. Why not the others: A ignores the normal-operation category that EPA describes; B puts a running chiller's purge into the good-faith recovery category, which is about service work; C wrongly treats low-pressure refrigerants as exempt substitutes, which they are not.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-venting-prohibition -->

## Technician certification (C.3) {#ch03-technician-certification}

Anyone who could reasonably be expected to break into the refrigerant circuit during service, repair, maintenance or disposal work must pass a certification test from a certifying program that EPA has approved. [VERIFY: cfr40_82_161 ((a)(1))] EPA's own description of that work includes connecting and removing hoses and gauges to read system pressures, adding or removing refrigerant, and any other work that opens a small appliance or MVAC-like appliance (other than disposal). [VERIFY: epa608_tech_cert_requirements (Requirements)] Installers, contractor employees, in-house service staff and owners or operators who do this work all count as technicians. [VERIFY: cfr40_82_152 ("Technician")]

The certification type follows the equipment: [VERIFY: cfr40_82_161 ((a)(1)(i)-(vii))]

- **Type I:** maintaining, servicing or repairing small appliances.
- **Type II:** maintaining, servicing, repairing or disposing of medium-, high- and very high-pressure appliances, other than small appliances, MVACs and MVAC-like appliances.
- **Type III:** maintaining, servicing, repairing or disposing of low-pressure appliances.
- **Universal:** all of the above.
- **MVAC-like appliances:** either Type II under Section 608 or Section 609 (MVAC) certification.
- **MVACs serviced for pay:** Section 609 certification.
- **No certification required:** people whose work is scrapping small appliances, MVACs or MVAC-like appliances. The scrap yard that takes the last step with a household refrigerator does not need a 608 card, though it has its own duties (see "Safe disposal" below).

**Apprentices** do not need their own certificate while a certified technician closely and continually supervises their work on anything that could release refrigerant. The supervising technician and the apprentice share responsibility for following the rules. [VERIFY: cfr40_82_161 ((a)(2))]

**Keeping your proof.** A certified technician keeps a copy of the certificate at work and holds on to it for three years after leaving technician work. [VERIFY: cfr40_82_161 ((a)(4))] The credential itself does not expire. [VERIFY: epa608_tech_cert_requirements (Requirements)] EPA may ask a technician to show at the place of business that he or she can recover or recycle refrigerant properly, and failing to do so, or breaking the rules, can lead to suspension or revocation of the certificate. [VERIFY: cfr40_82_161 ((a)(3))]

### Practice set: technician certification (Q13-Q17)

**Q13.** A technician will service packaged rooftop units that use R-410A. None of the units are small appliances. What is the minimum Section 608 certification he needs?

A. Type I, because rooftop units are single packaged systems
B. Type III, because rooftop units are installed outdoors
C. Type II, because R-410A puts these units in the high-pressure appliance class
D. Section 609, because packaged units are treated like vehicle systems

### Answer key
**Q13: C** — Correct: Type II covers medium-, high- and very high-pressure appliances other than small appliances and vehicle systems, and R-410A is a high-pressure refrigerant [VERIFY: cfr40_82_161 ((a)(1)(ii))]. Why not the others: A is limited to factory-sealed small appliances; B covers low-pressure appliances, not equipment by location; D covers motor vehicle air conditioners, not stationary rooftop units.

<!-- FACT-CHECK: R-410A is a high-pressure refrigerant | cfr40_82_152 "High-pressure appliance" examples -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-technician-certification -->

**Q14.** A newly hired apprentice wants to help recover refrigerant from a walk-in freezer before he has taken any certification test. Under 40 CFR 82.161, which statement is correct?

A. He may work alone during his first 90 days, while his test is scheduled
B. He may, if a certified technician closely and continually supervises him
C. He must pass the Type I test before touching any appliance, even under supervision
D. He needs no supervision as long as his task is connecting and disconnecting gauges

### Answer key
**Q14: B** — Correct: an apprentice is exempt from certification while a certified technician closely and continually supervises the work [VERIFY: cfr40_82_161 ((a)(2))]. Why not the others: A invents an unsupervised grace period the rule does not give; C ignores the apprentice exemption; D is wrong because connecting and disconnecting gauges is technician work that still needs supervision.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-technician-certification -->

**Q15.** A Universal-certified technician wants to stay in compliance with the record rule for her certificate. What does the regulation require?

A. Renewing the certificate on a three-year cycle by retaking the Core test
B. Mailing a copy of the certificate to EPA each year she works in the trade
C. Keeping a copy at her place of business for three years after she has left the trade
D. Keeping a copy for three years after the date she passed the test, then discarding it

### Answer key
**Q15: C** — Correct: a certified technician keeps a copy of the certificate where he or she works, and keeps it until three years have passed since leaving technician work [VERIFY: cfr40_82_161 ((a)(4))]. Why not the others: A adds a renewal, but Section 608 credentials do not expire; B invents an annual filing the rule does not require; D starts the three years at the test date instead of at the end of the technician's working career.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-technician-certification -->

**Q16.** Under 40 CFR 82.161, which of these workers is **NOT** required to hold Section 608 technician certification?

A. A building engineer who connects gauges to the facility's chiller to check its pressures
B. A contractor who recovers refrigerant from a rooftop unit before the unit is scrapped
C. A technician who adds refrigerant to a window air conditioner during a repair
D. A scrap-yard worker taking the last step in disposing of a household refrigerator

### Answer key
**Q16: D** — Correct: the rule exempts from certification anyone whose work is disposing of small appliances, MVACs or MVAC-like appliances, and a household refrigerator is a small appliance [VERIFY: cfr40_82_161 ((a)(1)(vii))]. Why not the others: A connects gauges, which is technician work even for in-house staff; B disposes of a Type II appliance, which needs certification; C services a small appliance, which needs Type I.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-technician-certification -->

**Q17.** A technician services the cab air conditioner on a farm tractor, an open-drive system holding 3 lb of refrigerant. Which certification satisfies the Section 608 rule for this work?

A. Type I, because the system holds less than 5 lb of refrigerant
B. Either Type II under Section 608 or certification under the Section 609 MVAC program
C. Type III, because farm equipment runs at low system pressures
D. No certification, because off-road vehicles are outside the appliance definition

### Answer key
**Q17: B** — Correct: technicians who service MVAC-like appliances may hold either Type II certification or certification under Section 609 [VERIFY: cfr40_82_161 ((a)(1)(v))]. Why not the others: A treats an open-drive vehicle system as a small appliance, which must be factory-sealed stationary equipment; C confuses the vehicle with a low-pressure appliance; D is wrong because MVAC-like appliances are covered and need certification.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-technician-certification -->

## Certified recovery and recycling equipment (C.3) {#ch03-equipment-certification}

You may not remove refrigerant with just any pump. Recovery and recycling equipment must be certified, and the rules start with the manufacturer: nobody may make or import recovery or recycling equipment for servicing or disposing of appliances unless it is certified, and altering a certified design in a way that affects its performance makes it uncertified until it is retested. [VERIFY: cfr40_82_158 ((a), (b))] Certification is done by an equipment testing organization that EPA has approved; EPA has approved AHRI and UL for this work. [VERIFY: epa608_recovery_equipment_cert (Testing Organizations section)] [VERIFY: cfr40_82_160 ((a), (c))]

What the certification requires:

- The machine must reach the evacuation levels set for its type of appliance under the test conditions in the appendices to Subpart F (the AHRI 740-based procedures, with a separate procedure for flammable refrigerants for equipment made on or after January 1, 2017). [VERIFY: cfr40_82_158 ((d)(1)-(3))]
- Every hose must have **low-loss fittings**, so little refrigerant escapes when you connect and disconnect. [VERIFY: cfr40_82_158 ((d)(7))]
- If the machine has a noncondensables purge, it may release no more than 3 percent of the refrigerant being recycled through that purge under the test conditions. [VERIFY: cfr40_82_158 ((d)(6))]
- Each certified unit carries a permanent label stating which organization certified it and for what category of appliance, with its date of manufacture and serial number. [VERIFY: cfr40_82_158 ((h))] That label is how you tell a certified machine from an uncertified one.
- Machines made or imported **before November 15, 1993** for appliances other than small appliances, MVACs and MVAC-like appliances are treated as certified if they can reach the evacuation level the rule sets for older equipment, checked with a properly calibrated pressure gauge. [VERIFY: cfr40_82_158 ((c))]
- At least every three years, the manufacturer or importer must have an approved testing organization retest the equipment or inspect the factory. [VERIFY: cfr40_82_158 ((i))]

Technicians and shops no longer have to file a statement with EPA saying they own certified recovery equipment. [VERIFY: epa608_recovery_equipment_cert (Certification by Owners)] You must still use the equipment by the manufacturer's directions unless they conflict with the regulation. [VERIFY: cfr40_82_156 ((g))]

**Self-contained versus system-dependent.** Self-contained recovery equipment has its own means of pulling refrigerant out of the appliance and does not need the appliance's components to do it. System-dependent equipment relies on the appliance, for example its own compressor or the pressure already in the system. [VERIFY: cfr40_82_152 ("Self-contained recovery equipment", "System-dependent recovery equipment")] On any appliance whose full charge is over 15 lb, system-dependent recovery is off limits; the one exception is a pump-out unit fixed permanently to that appliance. [VERIFY: cfr40_82_156 ((e))] An owner who services or disposes of nothing but his own appliances fitted with pump-out units does not have to use certified self-contained recovery machines. [VERIFY: cfr40_82_156 ((f))]

### Practice set: certified recovery and recycling equipment (Q18-Q22)

**Q18.** A contractor buys a new recovery machine in 2026 for use on commercial air-conditioning systems. What must be true of the machine?

A. The contractor must register the machine with EPA before its first use
B. It must be certified by an approved testing organization and labeled
C. The technician who uses it must test its performance once a year and log the results
D. The refrigerant manufacturer must approve it for each refrigerant it will handle

### Answer key
**Q18: B** — Correct: recovery equipment needs certification from a testing organization EPA has approved, shown on a permanent label [VERIFY: cfr40_82_158 ((a), (h))]. Why not the others: A describes an owner registration that EPA no longer requires; C shifts the periodic retest from the manufacturer to the user; D names an approval the regulation does not require.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-equipment-certification -->

**Q19.** Which fitting requirement does 40 CFR 82.158 place on certified recovery and recycling equipment?

A. Low-loss fittings on all of the machine's hoses
B. Quick-connect couplers on the liquid hose, with standard fittings elsewhere
C. Ball valves on the vapor hose, with no fitting rule for the liquid hose
D. Schrader valve cores removed from each service port the machine uses

### Answer key
**Q19: A** — Correct: certified recovery and recycling equipment must have low-loss fittings on all hoses [VERIFY: cfr40_82_158 ((d)(7))]. Why not the others: B limits the requirement to one hose and names a fitting the rule does not specify; C exempts the liquid hose, which the rule does not do; D describes a service technique, not an equipment certification requirement.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-equipment-certification -->

**Q20.** A technician wants to use system-dependent recovery on a packaged rooftop unit with a full charge of 40 lb. The unit has no permanently attached pump-out unit. May he do so?

A. Yes, as long as the unit's compressor is still running throughout the recovery
B. Yes, if he recovers into a container that is rated for the refrigerant in the rooftop unit
C. No, because system-dependent recovery is barred on appliances holding more than 15 lb
D. Yes, if the recovery equipment he uses was made before November 15, 1993

### Answer key
**Q20: C** — Correct: above a 15 lb full charge, system-dependent recovery is barred unless the equipment is a pump-out unit fixed to the appliance [VERIFY: cfr40_82_156 ((e))]. Why not the others: A ties the limit to the compressor, but the limit is the 15 lb charge; B is about the container, which does not change the charge limit; D brings in the 1993 equipment date, which has nothing to do with this limit.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-equipment-certification -->

**Q21.** What does the regulation call recovery equipment that can remove refrigerant from an appliance without any help from the appliance's own components?

A. Self-contained recovery equipment
B. System-dependent recovery equipment
C. Passive recovery equipment
D. A permanently attached pump-out unit

### Answer key
**Q21: A** — Correct: self-contained recovery equipment removes refrigerant without the assistance of components in the appliance [VERIFY: cfr40_82_152 ("Self-contained recovery equipment")]. Why not the others: B is the opposite type, which needs the appliance's components; C is another name for a system-dependent method; D is a unit fixed to the appliance, not a description of how the equipment works.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-equipment-certification -->

**Q22.** A shop still uses a recovery machine built in 1991 on high-pressure appliances. How does 40 CFR 82.158 treat that machine?

A. As certified if it reaches the older-equipment evacuation level on a properly calibrated gauge
B. As banned, because equipment built before 2017 lost its certification that year
C. As certified if the shop has a testing organization retest it on a three-year cycle
D. As usable on small appliances alone, because older machines cannot handle larger charges

### Answer key
**Q22: A** — Correct: equipment made or imported before November 15, 1993 is considered certified if it can reach the required evacuation level when checked with a properly calibrated pressure gauge [VERIFY: cfr40_82_158 ((c))]. Why not the others: B invents a 2017 cutoff for older equipment, while 2017 only changed the test standard for new equipment; C moves the manufacturer's three-year retest duty onto the shop; D invents a restriction to small appliances.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-equipment-certification -->

## Reclaim, recycling and the resale rule (C.3) {#ch03-reclaim-standard}

The three R words have exact meanings in the regulation, and the resale rules depend on them. [VERIFY: cfr40_82_152 ("Recover", "Recycle", "Reclaim")]

- **Recover:** take refrigerant out of an appliance in whatever condition it is in and store it in an outside container, with no testing or processing required.
- **Recycle:** take refrigerant out of an appliance (other than an MVAC) and clean it so the **same owner** can put it back to use, without reaching full reclaim purity. Shop recycling usually means oil separation and passes through replaceable-core filter-driers. [VERIFY: epa608_recover_recycle_reclaim (definitions)]
- **Reclaim:** reprocess recovered refrigerant to every specification in Appendix A to Subpart F that applies to it, and prove it by laboratory analysis. Appendix A is based on **AHRI Standard 700-2016**, Specifications for Refrigerants. [VERIFY: cfr40_82F_appendix_A (Section 1)]

**Who may reclaim.** A business that reclaims refrigerant and sells it to new owners must be certified by EPA. It must reprocess the refrigerant to Appendix A, verify **each batch** by the prescribed analysis, lose at most 1.5 percent of the refrigerant while reclaiming it, dispose of its wastes lawfully and keep batch records. [VERIFY: cfr40_82_164 ((a)(1)-(5))] Reclaimers also report to EPA once a year, by February 1, the quantities they received, reclaimed and discarded. [VERIFY: cfr40_82_164 ((d)(3))]

**The resale rule.** Used refrigerant (class I, class II or a non-exempt substitute) has to be reclaimed by a certified reclaimer before it can change hands and be charged into someone else's equipment. A few exceptions exist, such as refrigerant inside an appliance sold with its refrigerant circuit fully assembled, or transfers between a parent company and its subsidiaries. [VERIFY: cfr40_82_154 ((d))] The AIM Act rule says the same for HFCs: recovered HFC refrigerant goes to a new owner only after reclamation to Appendix A by a certified reclaimer, or only for the purpose of being reclaimed or destroyed. [VERIFY: cfr40_84_104 ((a))]

**Same owner, no reclaim needed.** Refrigerant you recover may go back into the appliance it came from, or into another appliance belonging to the same owner, without being recycled or reclaimed (MVACs and MVAC-like appliances excepted). [VERIFY: cfr40_82_156 ((h))] The restriction is about changing ownership, not about reuse.

**Reclaimed HFCs since 2026.** As of January 1, 2026, refrigerant may not be sold or reported as "reclaimed" if the HFC part of it contains more than **15 percent virgin** HFC by weight, and certified reclaimers must label each container they fill to say so. [VERIFY: cfr40_84_112 ((a), (c))] For example, a batch whose HFC content weighs 1,000 lb may contain at most 1,000 x 0.15 = 150 lb of virgin HFC. Starting January 1, 2029, HFC-containing automatic commercial ice makers, refrigerated transport and supermarket systems must be serviced and repaired with reclaimed refrigerant meeting those rules. [VERIFY: cfr40_84_112 ((e))]

### Practice set: reclaim, recycling and the resale rule (Q23-Q27)

**Q23.** Reclaimed refrigerant must meet the purity specifications of Appendix A (40 CFR Part 82, Subpart F). Which industry standard is Appendix A based on?

A. The ASHRAE safety standard for refrigeration systems
B. AHRI Standard 700-2016, Specifications for Refrigerants
C. The ASHRAE standard for refrigerant designation and safety classes
D. AHRI Standard 740, the test procedure for recovery equipment

### Answer key
**Q23: B** — Correct: Appendix A, Specifications for Refrigerants, is based on AHRI Standard 700-2016 [VERIFY: cfr40_82F_appendix_A (Section 1)]. Why not the others: A is a safety code for refrigeration systems, not a purity standard; C assigns refrigerant designations and safety classes; D is the basis for testing recovery and recycling equipment.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-reclaim-standard -->

**Q24.** A contractor has several cylinders of R-22 recovered from customers' equipment and wants to sell the refrigerant to another contractor. What must happen first?

A. It must be recycled through filter-driers on the contractor's own machine
B. The contractor must report each cylinder's weight to EPA before the sale takes place
C. It must be reclaimed to the Appendix A specifications by a certified reclaimer
D. Each cylinder must be labeled with the refrigerant type and the date it was recovered

### Answer key
**Q24: C** — Correct: a new owner may receive used refrigerant once a certified reclaimer has reclaimed it, not before [VERIFY: cfr40_82_154 ((d)(1))]. Why not the others: A describes recycling, which only allows reuse by the same owner; B invents a reporting step that the rule does not contain; D is labeling, which does not make used refrigerant saleable.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-reclaim-standard -->

**Q25.** As of January 1, 2026, a certified reclaimer is filling cylinders from a batch whose HFC content weighs 800 lb. What is the most virgin HFC that batch may contain if its contents are sold as reclaimed?

A. 40 lb
B. 80 lb
C. 120 lb
D. 200 lb

### Answer key
**Q25: C** — Correct: from January 1, 2026 reclaimed HFC refrigerant may hold at most 15 percent virgin HFC by weight, and 800 x 0.15 = 120 lb [VERIFY: cfr40_84_112 ((a))]. Why not the others: A uses 5 percent, a figure that is not in the rule; B uses 10 percent, which is not in the rule either; D uses 25 percent, more than the rule allows.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-reclaim-standard -->

**Q26.** A certified reclaimer processes 2,000 lb of used refrigerant in a month. What is the most refrigerant that 40 CFR 82.164 allows it to release during that reclamation?

A. 30 lb
B. 40 lb
C. 60 lb
D. 100 lb

### Answer key
**Q26: A** — Correct: a certified reclaimer may lose at most 1.5 percent of the refrigerant it processes, and 2,000 x 0.015 = 30 lb [VERIFY: cfr40_82_164 ((a)(3))]. Why not the others: B uses 2 percent, a figure the rule does not set for reclaimers; C uses 3 percent, the purge limit for certified recovery and recycling equipment; D uses 5 percent, which is not in the rule.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-reclaim-standard -->

**Q27.** A technician recovers refrigerant from a restaurant's walk-in cooler during a repair. The same restaurant owner has a second walk-in cooler that needs a charge. May the technician put the recovered refrigerant into the second cooler without having it reclaimed?

A. No, because recovered refrigerant must be reclaimed before it goes into any other appliance
B. Yes, if a sample of the refrigerant first passes an acid test at the shop
C. Yes, because the same owner's other equipment may receive it without reclaim
D. Yes, provided that both coolers hold less than 50 lb of refrigerant each

### Answer key
**Q27: C** — Correct: recovered refrigerant may go back into the appliance it came from, or into a different appliance belonging to that same owner, with no recycling or reclaim step [VERIFY: cfr40_82_156 ((h))]. Why not the others: A ignores the same-owner allowance and borrows the reclaim condition that 82.154(d) sets for selling used refrigerant, which does not apply because returning it to the same owner's equipment is not a sale; B adds a test condition the rule does not contain; D invents a charge-size condition.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-reclaim-standard -->

## The sales restriction (C.3) {#ch03-sales-restriction}

Refrigerant is not sold over the counter to anyone who asks. A refrigerant that is all or partly a CFC or HCFC, or (from **January 1, 2018**) a non-exempt substitute, may be sold or distributed only when the sale fits one of the allowed cases. [VERIFY: cfr40_82_154 ((c)(1))] The main allowed buyers are:

- a technician certified as Type I, Type II, Type III or Universal;
- an employer that gives the seller proof that it employs at least one such certified technician;
- a person certified under Section 609 (or that person's employer, with proof), but only for refrigerant acceptable for use in MVACs;
- a buyer who will resell only to certified persons or to appliance manufacturers (for example, a wholesaler), and appliance manufacturers themselves. [VERIFY: cfr40_82_154 ((c)(1)(i)-(vi))]

Two more cases are outside the restriction. Refrigerant sealed inside an appliance whose refrigerant circuit is fully assembled may be sold, so a store can sell a factory-charged window air conditioner to anyone. [VERIFY: cfr40_82_154 ((c)(1)(vii))] And a non-exempt substitute intended for MVACs may go to buyers without certification in a container that holds **2 lb or less**, has a unique fitting and, for cans made or imported from January 1, 2018 onward, a valve that seals itself. [VERIFY: cfr40_82_154 ((c)(1)(ix))] That small-can exception covers MVAC refrigerant only; it never covers R-22 or any refrigerant meant for stationary equipment.

Section 609 certification does not open the door to stationary refrigerant. A technician whose sole card is a 609 card cannot purchase refrigerant meant for stationary systems, in any container size. [VERIFY: epa608_sales_restriction (Requirements to Purchase Refrigerant)]

**Seller records.** Anyone who sells covered refrigerant keeps invoices showing the buyer's name, the date of sale and the quantity, plus any proof a buyer gave of employing a certified technician, and keeps those records for three years. [VERIFY: cfr40_82_154 ((c)(3)(i))]

### Practice set: the sales restriction (Q28-Q32)

**Q28.** Which buyer may legally purchase a 25 lb cylinder of R-410A for use in stationary equipment?

A. A homeowner who owns a gauge set and plans to top off the charge in his own heat pump
B. An employer that shows the wholesaler proof it employs at least one certified technician
C. A technician with Section 609 certification alone who is buying refrigerant for a rooftop unit job
D. Anyone, because R-410A contains no chlorine and is not an ozone-depleting substance

### Answer key
**Q28: B** — Correct: an employer may buy if it gives the seller proof that it employs at least one certified Type I, II, III or Universal technician [VERIFY: cfr40_82_154 ((c)(1)(ii))]. Why not the others: A is an uncertified buyer, and owning gauges is not certification; C is wrong because a Section 609 card does not allow buying refrigerant intended for stationary equipment; D ignores that non-exempt substitutes have been covered since January 1, 2018.

<!-- FACT-CHECK: R-410A is a non-exempt substitute (a non-ozone-depleting replacement refrigerant, not on the 82.154(a)(1) exempt list) | cfr40_82_154 (a)(1); ods_home_ac_r22 -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-sales-restriction -->

**Q29.** Which container of refrigerant may be sold to a buyer who holds no technician certification?

A. A full-size cylinder of HFC refrigerant that the buyer plans to use on the cars in his family
B. A cylinder of R-22 for topping off a homeowner's older central air conditioner in the summer
C. A 2 lb can of MVAC refrigerant made in 2020, with a standard fitting and no self-sealing valve
D. A can of MVAC refrigerant holding 2 lb or less, with a unique fitting and a self-sealing valve

### Answer key
**Q29: D** — Correct: uncertified buyers may purchase an MVAC substitute in a can of 2 lb or less that has a unique fitting and a self-sealing valve [VERIFY: cfr40_82_154 ((c)(1)(ix))]. Why not the others: A is a full-size cylinder, far above the 2 lb small-can limit; B is an HCFC sold for stationary use, which needs a certified buyer; C meets the 2 lb size limit but fails the other two conditions, since the exception needs a unique fitting and, for a can made on or after January 1, 2018, a self-sealing valve.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-sales-restriction -->

**Q30.** A refrigerant wholesaler sells R-454B to certified technicians. What records does the sales restriction require the wholesaler to keep?

A. Invoices with the buyer's name, the sale date and the quantity, kept for three years
B. The serial number from each buyer's certification card, kept on file for one year after the sale
C. A monthly report to EPA listing each buyer, filed by the 15th of the next month
D. Records of CFC and HCFC sales alone, since HFC sales fall outside the restriction

### Answer key
**Q30: A** — Correct: sellers keep invoices showing the purchaser's name, the date of sale and the quantity purchased, and the same paragraph, 82.154(c)(3)(i), ends by requiring that all of these records be kept for three years [VERIFY: cfr40_82_154 ((c)(3)(i))]. Why not the others: B names a record and a period the rule does not set; C invents a monthly EPA report; D ignores that non-exempt substitutes such as R-454B have been covered since January 1, 2018.

<!-- FACT-CHECK: R-454B is a non-exempt substitute covered by the sales restriction | snap_residential_ac_heat_pumps; cfr40_82_154 (a)(1), (c)(1) -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-sales-restriction -->

**Q31.** In what year did the sales restriction begin to cover non-exempt substitute refrigerants such as HFCs?

A. 1993
B. 2010
C. 2018
D. 2026

### Answer key
**Q31: C** — Correct: the sales restriction has covered non-exempt substitutes starting January 1, 2018 [VERIFY: cfr40_82_154 ((c)(1))]. Why not the others: A is the year of the November 15 equipment date that splits the evacuation tables; B is the year HCFC-22 production stopped except for servicing equipment made before 2010 [VERIFY: ods_phaseout_class_ii (2010 milestone)]; D is the year the AIM Act leak-repair and reclaim rules took effect.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-sales-restriction -->

**Q32.** A homeowner with no certification buys a factory-charged window air conditioner at a home-improvement store. How does the sales restriction apply?

A. The store must see a Section 608 certification card before it completes the sale
B. The sale is allowed, since refrigerant inside a fully assembled appliance is outside the restriction
C. The homeowner must hold Type I certification, because a window unit is a small appliance
D. The sale is allowed if the unit runs on a hydrocarbon refrigerant such as propane, and not otherwise

### Answer key
**Q32: B** — Correct: refrigerant sealed inside an appliance whose refrigerant circuit is fully assembled falls outside the sales restriction [VERIFY: cfr40_82_154 ((c)(1)(vii))]. Why not the others: A applies the restriction to a charged appliance it does not cover; C confuses buying an appliance with servicing it; D invents a hydrocarbon-only condition.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-sales-restriction -->

## Safe disposal and the final processor (C.3) {#ch03-safe-disposal}

**Disposal** in this regulation is broad. It includes dumping an appliance on land or in water, taking it apart to discard or reuse its parts, recycling it for scrap, and vandalism that would release its refrigerant. [VERIFY: cfr40_82_152 ("Disposal")] Starting January 1, 2018, the safe-disposal section reaches appliances holding a CFC, an HCFC or a substitute that is not exempt. [VERIFY: cfr40_82_155 (introductory text)]

Small appliances, MVACs and MVAC-like appliances usually reach a scrap yard or landfill whole, so the rule puts a duty on the **final processor**, the business that takes the last step in disposal, such as a scrap recycler or landfill operator. [VERIFY: cfr40_82_155 ((b))] The final processor must do one of two things:

1. recover any refrigerant left in the appliance itself, following the evacuation requirements; or
2. verify, through a signed statement or a contract, that the refrigerant was recovered earlier. A signed statement must say who recovered the refrigerant (that person's **name and address**) and when the recovery took place (the **date**). [VERIFY: cfr40_82_155 ((b)(1)-(2))]

The final processor must also tell its suppliers, through signs, letters or a similar method, that refrigerant must be recovered before delivery. It may not accept a statement it knows, or has reason to know, is false. [VERIFY: cfr40_82_155 ((b)(2)(i)-(ii))]

If all of the refrigerant has truly leaked out, the final processor gets a signed statement saying so. "Leaked out" means lost through system failure, an accident or another unavoidable event. Refrigerant lost because someone cut the lines or acted negligently does not count. [VERIFY: cfr40_82_155 ((b)(2)(iii))] The final processor keeps the signed statements and contracts on site for three years. [VERIFY: cfr40_82_155 ((c))]

Design rules support safe disposal too: every appliance sold (other than small appliances and those using only exempt refrigerants) must have a servicing aperture, and every small appliance sold must have a process stub, so refrigerant can be removed at service and at disposal. [VERIFY: cfr40_82_154 ((e))]

### Practice set: safe disposal and the final processor (Q33-Q35)

**Q33.** A scrap metal recycler accepts used household refrigerators and freezers. Under 40 CFR 82.155, what must the recycler do with each load?

A. Accept the appliances without any paperwork as long as the hauler holds a valid state business license
B. Recover leftover refrigerant itself, or get a signed statement or contract showing it was recovered
C. Hold Type II certification and evacuate each appliance to the Table 1 levels before crushing
D. Send each appliance to a certified reclaimer before it is crushed or shredded

### Answer key
**Q33: B** — Correct: the final processor either recovers whatever refrigerant is left or confirms, through a signed statement or contract, that recovery happened before delivery [VERIFY: cfr40_82_155 ((b))]. Why not the others: A accepts appliances without the required verification; C applies a certification and Table 1 levels that the rule does not require of people disposing of small appliances; D invents a duty to send whole appliances to a reclaimer.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-safe-disposal -->

**Q34.** A supplier gives a scrap yard a signed statement that the refrigerant was recovered from a load of window air conditioners. What information must that statement include?

A. The serial number of the recovery machine used and its certification label text
B. The total pounds recovered and the recovering technician's certification number
C. The signature of the appliances' previous owner, with no other details
D. The recovering person's name and address, and the date the recovery was done

### Answer key
**Q34: D** — Correct: a signed statement must identify the recovering person by name and address and give the date that recovery took place [VERIFY: cfr40_82_155 ((b)(2))]. Why not the others: A names equipment details the rule does not require; B names amounts and a card number the rule does not list; C leaves out the recovering person and the date.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-safe-disposal -->

**Q35.** A hauler delivers freezers to a landfill and offers a statement that the refrigerant "leaked out" because the lines were cut while the units were removed from a building. May the landfill accept that statement as a leaked-out statement?

A. Yes, because any signed statement from the supplier satisfies the final processor's duty
B. Yes, as long as the statement is signed by a certified technician
C. Yes, if the load contains fewer than ten appliances
D. No, because loss from deliberately cut lines does not count as leaking out

### Answer key
**Q35: D** — Correct: "leaked out" covers losses from system failures, accidents or other unavoidable events, and excludes refrigerant lost on purpose, for example by cutting the lines [VERIFY: cfr40_82_155 ((b)(2)(iii))]. Why not the others: A ignores the limit on what counts as leaked out and the bar on accepting a statement the processor has reason to know is false; B is wrong because a technician's signature cannot turn a deliberate release into a leak; C invents a load-size exception.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-safe-disposal -->

## Records and the two leak-repair programs (C.3) {#ch03-records-leak-overview}

Records appear throughout Subpart F, and three years is the usual retention period. [VERIFY: cfr40_82_166 ((m))] The records a technician deals with most often are these:

- **Disposal records for mid-size appliances.** As of January 1, 2018, a technician who evacuates an appliance with a full charge of **more than 5 lb and less than 50 lb** for disposal keeps records for three years: the company name, the appliance location, the date of recovery and the type of refrigerant for each appliance; the monthly total recovered by refrigerant type; and the amounts sent for reclamation or destruction, to whom and when. [VERIFY: cfr40_82_156 ((a)(3))] EPA notes that these are usually field-installed systems such as residential split systems, and that the rule covers HFCs as well as ozone-depleting refrigerants. [VERIFY: epa608_recordkeeping (Technicians)]
- **Service records for larger appliances.** When someone other than the owner services an appliance covered by the leak-repair rules, that person gives the owner a record of the work, including the amount and type of refrigerant added. [VERIFY: cfr40_82_157 ((l)(2))]
- **Leak inspection records.** A technician who performs a leak inspection gives the owner documentation of the date, the methods used, where each leak was found and a statement that all visible and accessible parts were inspected. [VERIFY: cfr40_82_157 ((l)(3))]

**Two leak-repair programs.** Leak repair is the owner's or operator's responsibility, with technicians doing the inspections and repairs. Two rule sets now exist, and the refrigerant decides which one applies.

| | Section 608 program: 40 CFR 82.157 | AIM Act program: 40 CFR 84.106 |
|---|---|---|
| Refrigerant | Class I or class II (CFC or HCFC), or a blend containing one | An HFC, or a substitute with a GWP above 53 |
| Full charge covered | 50 lb or more | 15 lb or more |
| In effect | As of January 1, 2019 (substitute-only appliances removed as of April 10, 2020) | As of January 1, 2026 |
| Not covered | Appliances holding only substitutes | Appliances holding only an ozone-depleting refrigerant; residential and light commercial air conditioning and heat pumps |

The applicability rows are read from the cached text of both sections. [VERIFY: cfr40_82_157 ((a))] [VERIFY: cfr40_84_106 ((a)(1)-(4))]

The allowed leak rates are the same in both programs: **20 percent** for commercial refrigeration (the retail food and cold storage sectors), **30 percent** for industrial process refrigeration and **10 percent** for comfort cooling and other covered appliances (84.106 also puts refrigerated transport at 10 percent). [VERIFY: cfr40_82_157 ((c)(2))] [VERIFY: cfr40_84_106 ((c)(2))] The owner or operator calculates the leak rate each time refrigerant is added, using the documentation the technician leaves, except right after a retrofit, a new installation or a seasonal variance. [VERIFY: cfr40_82_157 ((b))] If the rate is over the limit, the leaks must be found and repaired within **30 days** of the refrigerant addition (120 days when the repair calls for an industrial process shutdown), and a certified technician must do the leak inspection. [VERIFY: cfr40_82_157 ((d), (d)(1))] [VERIFY: cfr40_84_106 ((d))]

A leak rate is a percentage of the full charge. If the owner's calculation shows an appliance with a 200 lb full charge losing refrigerant at 30 lb a year, the rate is 30 / 200 x 100 = 15 percent. Owners whose appliance leaks 125 percent or more of its full charge in a calendar year must send EPA a report by March 1 of the following year. [VERIFY: cfr40_82_157 ((j))] Chapter 9 covers the verification tests, extensions, inspection schedules and retrofit plans in detail.

### Practice set: records and the two leak-repair programs (Q36-Q40)

**Q36.** A technician recovers the refrigerant from a residential split system holding 20 lb of R-410A before the system is scrapped. What does 40 CFR 82.156 require her company to record?

A. Company name, location, date and refrigerant type, plus monthly totals and transfers, for three years
B. Nothing, because disposal records are required for appliances with a full charge of 50 lb or more
C. Records just for CFC or HCFC systems, since disposal of HFC systems is exempt from this record-keeping rule
D. The recovered amount, kept for one year and then discarded

### Answer key
**Q36: A** — Correct: technicians who evacuate appliances holding more than 5 lb and less than 50 lb for disposal keep these records for three years [VERIFY: cfr40_82_156 ((a)(3))]. Why not the others: B confuses this rule with the 50 lb leak-repair threshold; C is wrong because the record rule applies to substitutes such as HFCs too; D shortens the period and leaves out most of the required items.

<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-records-leak-overview -->

**Q37.** An office building's comfort-cooling chiller has a full charge of 600 lb of HCFC-123 and no other refrigerant. Which leak-repair rule and allowed leak rate apply?

A. 40 CFR 84.106, with the 10 percent rate for comfort cooling
B. 40 CFR 82.157, with the 10 percent rate for comfort cooling
C. 40 CFR 82.157, with the 20 percent rate for commercial refrigeration
D. 40 CFR 84.106, with the 30 percent rate for industrial process refrigeration

### Answer key
**Q37: B** — Correct: HCFC-123 is a class II refrigerant and the charge is over 50 lb, so 82.157 applies, at the 10 percent rate for comfort cooling [VERIFY: cfr40_82_157 ((a), (c)(2)(iii))]. Why not the others: A is wrong because 84.106 excludes appliances holding only an ozone-depleting refrigerant; C uses the rate for retail food and cold storage, not a building chiller; D uses the wrong rule and the rate for industrial process refrigeration.

<!-- FACT-CHECK: HCFC-123 is a class II (HCFC) ozone-depleting refrigerant | ods_phaseout_class_ii (Class II list, HCFC-123 fact sheet link) -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-records-leak-overview -->

**Q38.** In 2026, a supermarket's refrigeration rack has a full charge of 400 lb of HFC-134a, an HFC. After refrigerant is added, the owner's leak-rate calculation shows the rack losing 100 lb per year. What is the leak rate, and what does it mean under 40 CFR 84.106?

A. 20 percent — equal to the commercial refrigeration rate — so no repair is required
B. 25 percent — under the 30 percent rate that applies to this rack
C. 25 percent — over the 20 percent commercial refrigeration rate — so the leaks need repair
D. 33.3 percent — over the 30 percent industrial process refrigeration rate for the rack

### Answer key
**Q38: C** — Correct: 100 / 400 x 100 = 25 percent, and an HFC supermarket rack of 15 lb or more is commercial refrigeration under 84.106 with a 20 percent allowed rate, so it must be repaired [VERIFY: cfr40_84_106 ((a), (c)(2)(i))]. Why not the others: A divides the loss by the charge plus the loss (100 / 500 x 100 = 20), which understates the rate; B applies the 30 percent industrial process rate to a supermarket system; D divides the loss by the charge minus the loss (100 / 300 x 100 = 33.3) and uses the industrial process rate.

<!-- FACT-CHECK: HFC-134a is an HFC (regulated substance under the AIM Act); supermarket = retail food = commercial refrigeration | snap_ten_questions; cfr40_82_152 "Commercial refrigeration" -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-records-leak-overview -->

**Q39.** A cold-storage warehouse system has a full charge of 900 lb of HCFC-22. After a refrigerant addition, the owner finds the leak rate is over the allowed rate under 40 CFR 82.157. No industrial process shutdown is needed. Within how many days of the refrigerant addition must the leaks be identified and repaired?

A. 14 days
B. 30 days
C. 60 days
D. 120 days

### Answer key
**Q39: B** — Correct: leaks must be identified and repaired within 30 days of the refrigerant addition, or 120 days only when an industrial process shutdown is required [VERIFY: cfr40_82_157 ((d))]. Why not the others: A is not a deadline in the rule; C doubles the real window and is not in the rule; D applies only when an industrial process shutdown is needed.

<!-- FACT-CHECK: HCFC-22 is a class II refrigerant; cold storage warehouse = commercial refrigeration | ods_phaseout_class_ii; cfr40_82_152 "Commercial refrigeration" -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-records-leak-overview -->

**Q40.** A rooftop unit cooling an office has a full charge of 75 lb of HCFC-22. A technician adds refrigerant during a service call. Under 40 CFR 82.157, who must calculate the leak rate?

A. The technician, before he leaves the site, using readings from his own gauges
B. The refrigerant wholesaler, using the technician's purchase invoices
C. EPA's regional office, using the annual report the owner files
D. The owner or operator, using the documentation the technician provides

### Answer key
**Q40: D** — Correct: the owner or operator calculates the leak rate each time anyone adds refrigerant, using the documentation the technician must provide [VERIFY: cfr40_82_157 ((b))]. Why not the others: A puts the owner's duty on the technician, whose job is to document the refrigerant added; B gives a duty to a seller, who has no role in leak-rate calculations; C gives the calculation to EPA, which receives only certain reports.

<!-- FACT-CHECK: HCFC-22 is class II and a 75 lb charge is over the 50 lb threshold of 82.157 | ods_phaseout_class_ii; cfr40_82_157 (a) -->
<!-- TAG: core | OUTLINE: C.3 | TEACH: ch03-records-leak-overview -->

