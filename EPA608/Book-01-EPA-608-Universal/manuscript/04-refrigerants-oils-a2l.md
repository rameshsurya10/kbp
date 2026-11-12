<!-- drafting-notes
Chapter 4, section core, 40 items, outline C.4 only (8 teaching headings, all C.4). Drafted 2026-11-12 per WRITER-BRIEF.md.
Sources (all cached tier-1): oz_ods, ods_phaseout_class_ii, ods_home_ac_r22 (refrigerant families, HCFC-22 servicing); snap_residential_ac_heat_pumps,
snap_household_refrigerators (SNAP tables: GWP, ODP, ASHRAE designations, Class 3 retrofit ban); snap_program_overview, snap_blend_compositions,
snap_ten_questions, snap_unacceptable_refrigerants, snap_r22a_safety_qa, snap_refrigerant_safety (SNAP listings, retrofits, hazards, LFL/UFL);
cfr40_82_152 (substitute, retrofit), cfr40_82_156 ((a)(1)(iii) oil changes), epa608_service_practices (refrigerant in oil), cfr40_82F_appendix_A
(zeotropic/azeotropic lists), cfr40_82F_appendix_C (compressor-maker-approved oil), epa608_test_topics (oil pairings, fractionation, drop-ins);
cfr40_82_157 (a) and cfr40_84_106 (a) (which leak-repair program a refrigerant class falls under); hfc_frequent_questions, hfc_tt_restrictions_by_sector
(GWP definition, 700 limit, repair of existing R-410A systems, R-22 to R-410A swap, "mildly flammable").
Cut or hedged for lack of a cached tier-1 source: the meaning of each ASHRAE 34 letter and number (taught as the standard's widely published scheme,
named only, never keyed); "charge blends as liquid" and temperature glide (taught as manufacturer guidance, never keyed); mineral oil as the CFC
pairing (not stated in the cache; not printed); any exposure limit or LFL value (none printed).
Figure F2 (f02-safety-class-grid.svg) is drawn and placed in the safety-class section (class names only, no example refrigerants).
Calculation item: Q4 (GWP x mass). Leak-repair applicability items: Q6 and Q39 (refrigerant class and full charge in the stem). Roles only; no fictional names.
-->

# Chapter 4: Refrigerants, Oils, Blends and the New A2L/A3 Refrigerants

Every rule in Section 608 starts with one question: what is in the system? The answer tells you whether the refrigerant can damage the ozone layer, how hard it pushes on the climate, which oil it needs, whether it can burn, and which leak-repair program the owner falls under. This chapter teaches you to read a refrigerant the way the exam expects: by its family, its SNAP listing, its oil, its blend behavior and its safety class.

The chapter also covers the refrigerants that are taking over new equipment. Mildly flammable A2L refrigerants such as R-32 and R-454B are now going into new residential systems, and hydrocarbons such as propane and isobutane appear in new self-contained equipment. The certifying organizations report that the revised Section 608 question bank adds general A2L and A3 knowledge; confirm the details with your testing program.

## Refrigerant families and what the names tell you (C.4) {#ch04-refrigerant-families}

The letters in front of a refrigerant number describe the atoms in the molecule, and the atoms decide most of what the law cares about.

- **CFC (chlorofluorocarbon):** chlorine, fluorine and carbon. CFCs are so stable low in the atmosphere that they drift up to the stratosphere, where strong ultraviolet light breaks them apart and frees chlorine that attacks ozone. R-12 and R-11 are CFCs. [VERIFY: ods_phaseout_class_ii (glossary: chlorofluorocarbon)]
- **HCFC (hydrochlorofluorocarbon):** hydrogen, chlorine, fluorine and carbon. The chlorine means HCFCs still deplete ozone, but far less than CFCs; they were brought in as stopgap replacements for CFCs and they are greenhouse gases as well. R-22 is HCFC-22. [VERIFY: oz_ods (glossary: hydrochlorofluorocarbons)]
- **HFC (hydrofluorocarbon):** hydrogen, fluorine and carbon only. With no chlorine, an HFC has an ozone depletion potential of zero, but HFCs are strong greenhouse gases. R-134a, R-410A and R-32 are HFCs or HFC blends. [VERIFY: snap_blend_compositions (glossary: HFCs)]
- **Other substitutes:** the Section 608 definition of a substitute names hydrofluoroolefins (HFOs), hydrofluoroethers, perfluorocarbons, hydrocarbons, ammonia, carbon dioxide and blends of these. [VERIFY: cfr40_82_152 (Substitute)]

Under the Clean Air Act, CFCs belong to the class I ozone-depleting substances and HCFCs to class II. [VERIFY: oz_ods (Class I ODS; Class II ODS)]

**Ozone depletion potential (ODP)** compares the ozone damage of a chemical with the damage done by the same mass of CFC-11, which is set at 1.0. Other CFCs and the HCFCs fall between 0.01 and 1.0, and HFCs score zero because they carry no chlorine. [VERIFY: snap_residential_ac_heat_pumps (glossary: ODP)]

**Global warming potential (GWP)** compares the climate effect of a kilogram of a gas with a kilogram of carbon dioxide, which has a GWP of 1. A kilogram of a gas with a GWP of 700 warms the climate 700 times as much as a kilogram of carbon dioxide. To find the carbon dioxide equivalent of a release, multiply the mass by the GWP: 2 kg of a gas with a GWP of 470 equals 2 x 470 = 940 kg of carbon dioxide. [VERIFY: hfc_frequent_questions (What are HFCs?)]

**A blend carries the character of its parts.** A blend that contains HCFC-22 is still an ozone-depleting refrigerant. EPA names R-414B, R-409A, R-408A, R-402A and R-401A among the common blends with HCFC-22 in them. [VERIFY: ods_phaseout_class_ii (Common refrigerant blends that contain HCFC-22)]

**Why the family matters for leak repair.** Two programs now cover leak repair, and the refrigerant decides which one applies (Chapter 9 teaches the leak rates and deadlines):

- 40 CFR 82.157 covers appliances whose full charge is 50 lb or more of a CFC or HCFC (class I or class II) refrigerant, or of a blend that contains one. It does not cover appliances that hold only substitute refrigerants. [VERIFY: cfr40_82_157 ((a))]
- 40 CFR 84.106 covers appliances whose full charge is 15 lb or more of a refrigerant containing an HFC, or a substitute with a GWP above 53, starting January 1, 2026. It leaves out appliances charged solely with an ozone-depleting refrigerant and the residential and light commercial air conditioning and heat pump subsector. [VERIFY: cfr40_84_106 ((a)(1)-(4))]

**R-22 today.** New HCFC-22 can no longer be produced or imported. Existing R-22 equipment may still be serviced, but since 2020 that work has relied on R-22 that was recycled, reclaimed or made before the cutoff. [VERIFY: ods_home_ac_r22 (Using HCFC-22)]

### Practice set: refrigerant families (Q1-Q6)

**Q1.** You read "HCFC-22" on the nameplate of a rooftop unit. Which atoms make up this refrigerant's molecule?

A. Hydrogen, chlorine, fluorine and carbon
B. Chlorine, fluorine and carbon, with no hydrogen in the molecule
C. Hydrogen, fluorine and carbon, with no chlorine in the molecule
D. Hydrogen and carbon, as in propane and isobutane

### Answer key
**Q1: A** — Correct: the "HC" plus "FC" in the name marks a molecule built from hydrogen, chlorine, fluorine and carbon [VERIFY: oz_ods (glossary: hydrochlorofluorocarbons)]. Why not the others: B describes a CFC such as R-12, which has no hydrogen; C describes an HFC, whose missing chlorine is why its ODP is zero; D describes a hydrocarbon refrigerant with no halogen atoms.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-refrigerant-families -->

**Q2.** Ozone depletion potential is a ratio. Which substance is the reference point, with its ODP set at 1.0?

A. CFC-11
B. Carbon dioxide
C. HCFC-22
D. HFC-134a

### Answer key
**Q2: A** — Correct: ODP compares a chemical's ozone impact with the same mass of CFC-11, defined as 1.0 [VERIFY: snap_residential_ac_heat_pumps (glossary: ODP)]. Why not the others: B is the reference for global warming potential, not for ozone depletion; C is an HCFC, which depletes far less ozone than the CFC used as the yardstick; D is an HFC with an ODP of zero.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-refrigerant-families -->

**Q3.** Why does EPA give HFC refrigerants an ozone depletion potential of zero?

A. They break down completely inside the compressor before they can escape
B. They are too heavy to rise, so they stay in the lower atmosphere
C. Their molecules contain no chlorine to release in the stratosphere
D. They are installed in factory-sealed systems that cannot leak

### Answer key
**Q3: C** — Correct: HFCs hold only hydrogen, fluorine and carbon, and EPA ties their zero ODP to the absence of chlorine [VERIFY: snap_residential_ac_heat_pumps (glossary: ODP)]. Why not the others: A contradicts the purpose of a refrigerant, which is meant to stay stable in the circuit; B is not EPA's reason, and CFC molecules do drift up to the stratosphere; D is false because HFCs fill field-built systems that can and do leak.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-refrigerant-families -->

**Q4.** During a repair, 3 kg of R-32 escapes from a heat pump. EPA's SNAP table lists R-32 with a GWP of 675. The release has the same climate effect as how much carbon dioxide?

A. 1,350 kg
B. 1,410 kg
C. 1,430 kg
D. 2,025 kg

### Answer key
**Q4: D** — Correct: GWP is the kilogram-for-kilogram multiplier against carbon dioxide, so 3 x 675 = 2,025 kg [VERIFY: hfc_frequent_questions (What are HFCs?)], using the listed R-32 value [VERIFY: snap_residential_ac_heat_pumps (HFC-32: GWP 675)]. Why not the others: A uses 2 kg instead of the 3 kg that escaped (2 x 675 = 1,350); B uses the GWP of R-454B instead of R-32 (3 x 470 = 1,410); C is the listed GWP of HFC-134a, not a carbon dioxide equivalent for this release.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-refrigerant-families -->

**Q5.** A cold-storage unit runs on R-408A, a blend that contains HCFC-22. How does that HCFC content affect the way the blend is treated?

A. Mixing with other components cancels the HCFC, so the blend counts as an HFC substitute
B. The blend still contains an ozone-depleting HCFC, so it is treated as an ozone-depleting refrigerant
C. Blends that are less than half HCFC are exempt, so this blend falls outside the rules
D. A SNAP listing turns the blend into an exempt substitute that falls outside Section 608

### Answer key
**Q5: B** — Correct: EPA lists R-408A among the blends that contain HCFC-22, and 82.157 reaches blends that contain any CFC or HCFC [VERIFY: ods_phaseout_class_ii (Common refrigerant blends that contain HCFC-22)]. Why not the others: A has it backward, because the HCFC molecules are still present in the mix; C invents a 50 percent cutoff that appears nowhere in the rule; D confuses a SNAP listing, which judges a substitute's risk, with the short list of exempt substitutes.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-refrigerant-families -->

**Q6.** A supermarket rack system holds a full charge of 40 lb of R-404A, an HFC blend with a listed GWP of 3,920. As of 2026, which leak-repair program covers this appliance?

A. 40 CFR 84.106, since it holds 15 lb or more of an HFC blend
B. 40 CFR 82.157, because it holds more than 15 lb of a refrigerant of any kind
C. 40 CFR 82.157, because commercial refrigeration systems of 50 lb or less are covered
D. Neither program, because the zero ODP of R-404A takes it out of leak repair entirely

### Answer key
**Q6: A** — Correct: from January 1, 2026, 84.106 reaches appliances whose full charge is at least 15 lb of a refrigerant containing an HFC, and a 40-lb supermarket system on R-404A fits [VERIFY: cfr40_84_106 ((a)(1), (a)(4))]. Why not the others: B misstates 82.157, which starts at 50 lb and covers only class I or class II refrigerants and blends containing them; C reverses the 82.157 threshold, which applies at 50 lb and above and never to substitute-only systems; D is wrong because zero ODP keeps R-404A out of 82.157 but not out of the HFC program.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-refrigerant-families -->

## What the SNAP program decides (C.4) {#ch04-snap-listings}

The Significant New Alternatives Policy (SNAP) program carries out Section 612 of the Clean Air Act. EPA uses it to review substitutes for ozone-depleting refrigerants and to publish, for each end-use, which substitutes are acceptable and which are not. [VERIFY: snap_r22a_safety_qa (question 3)]

**What EPA looks at.** A SNAP review weighs flammability, toxicity, ODP, GWP, worker and consumer safety, local air quality and effects on ecosystems. [VERIFY: snap_program_overview (characteristics reviewed)]

**What SNAP does not tell you.** A SNAP listing is not a performance rating. EPA says plainly that its review does not decide whether a substitute will cool well or whether it will get along with the parts of a given system. [VERIFY: snap_ten_questions (question 1)]

**The four listing types** (in the book's own words):

| Listing | What it means for you |
|---|---|
| Acceptable | You may use the substitute in place of the ozone-depleting refrigerant in that end-use without added restrictions. |
| Acceptable subject to use conditions | Use is legal only when every condition in the rule is met; break a condition and the use is unacceptable. |
| Acceptable subject to narrowed use limits | Use is legal only in the specific applications the listing names within the end-use. |
| Unacceptable | Using the product as a substitute in that end-use is illegal. |

[VERIFY: snap_blend_compositions (glossary: acceptable; use conditions; narrowed use limits)] [VERIFY: snap_residential_ac_heat_pumps (glossary: unacceptable)]

**Every listing is narrow.** A SNAP decision covers one product, replacing one ozone-depleting refrigerant, in one end-use. A substitute that EPA accepts in place of a CFC may still be unacceptable in place of an HCFC. [VERIFY: snap_ten_questions (question 1)] The listing tables also mark whether a substitute is listed for new equipment, for retrofits, or both; R-32 and R-454B, for example, are listed for new residential and light commercial systems only. [VERIFY: snap_residential_ac_heat_pumps (Retrofit/New column: HFC-32, R-454B)]

**The rules bind everyone.** There is no do-it-yourself exemption: a technician or a homeowner who uses a substitute EPA has found unacceptable, or who ignores its use conditions, has broken the Clean Air Act. [VERIFY: snap_ten_questions (question 1)]

**Products still under review.** A refrigerant maker must notify SNAP at least 90 days before marketing a new refrigerant. The law does not stop sales once those 90 days pass, so a product can be on the market while EPA is still reviewing it, and EPA may later find it unacceptable. Anyone who stocked up on it is then left holding refrigerant nobody can legally use. [VERIFY: snap_ten_questions (question 9)]

**Examples of unacceptable substitutes.** R-176 is unacceptable as a CFC-12 substitute in every end-use because it contains CFC-12. R-403B and R-405A are unacceptable because they contain a perfluorocarbon with an extremely high GWP and a very long lifetime. [VERIFY: snap_unacceptable_refrigerants (R-176; R-403B; R-405A)]

### Practice set: SNAP listings (Q7-Q11)

**Q7.** A substitute appears on EPA's SNAP list as acceptable for your end-use. Which question does that listing **NOT** answer?

A. Whether EPA has looked at the substitute's ozone and climate effects
B. Whether the substitute may legally replace the old refrigerant there
C. Whether EPA weighed the substitute's toxicity and its flammability
D. Whether the substitute will perform well with the system's parts

### Answer key
**Q7: D** — Correct: EPA states that a SNAP review does not decide adequate performance or compatibility with a system's components [VERIFY: snap_ten_questions (question 1)]. Why not the others: A is answered, since ODP and GWP are both part of the review; B is answered, since a listing is EPA's decision on legal use in that end-use; C is answered, since toxicity and flammability are also reviewed.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-snap-listings -->

**Q8.** A substitute is listed as "acceptable subject to use conditions" for the equipment you are installing. What does that listing mean on the job?

A. You may use it after EPA signs off on each individual installation
B. You may use it freely, because the conditions are only recommendations
C. You may use it legally only when every listed condition is met
D. You may use it to retrofit old systems but not in new equipment

### Answer key
**Q8: C** — Correct: under this listing type the use is legal only when the conditions are fully met [VERIFY: snap_blend_compositions (glossary: acceptable subject to use conditions)]. Why not the others: A invents a job-by-job approval, while EPA writes the conditions into the rule itself; B treats binding conditions as advice, when breaking one makes the use unacceptable; D mixes up use conditions with the separate new-or-retrofit part of each listing.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-snap-listings -->

**Q9.** A homeowner says he will charge his own system with a refrigerant that EPA lists as unacceptable for that use, since "the rules are only for contractors." What is accurate?

A. SNAP has no do-it-yourself exemption, so his use would violate the Clean Air Act
B. SNAP restrictions bind only certified technicians, so his own unit falls outside them
C. A SNAP listing is guidance, so either of you may use the refrigerant if it works
D. The company that sold him the refrigerant carries the legal responsibility for its use

### Answer key
**Q9: A** — Correct: EPA states there is no do-it-yourself exemption from SNAP and that both technicians and do-it-yourselfers who use unacceptable substitutes violate the Clean Air Act [VERIFY: snap_ten_questions (question 1)]. Why not the others: B limits the rule to certified technicians, which EPA rejects; C treats an unacceptable listing as advice, when it makes the use illegal; D shifts all liability to the seller, while the person who uses the substitute is also in violation.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-snap-listings -->

**Q10.** A supplier offers a new refrigerant at a low price. Its 90-day SNAP notice period has passed, but EPA has not finished its review. What risk does EPA point out?

A. Selling it was illegal from the first day, so any stock on hand must be destroyed
B. It became acceptable automatically when 90 days passed without an EPA decision
C. EPA may later list it unacceptable, stranding any stock you bought
D. It may be used in systems under 15 lb until the review is finished

### Answer key
**Q10: C** — Correct: the law does not bar sale after the 90-day notice, but EPA may later find the product unacceptable and buyers can be left with refrigerant no one may legally use [VERIFY: snap_ten_questions (question 9)]. Why not the others: A ignores that sale and use are not prohibited once the 90 days pass; B treats the end of the notice period as an approval, which it is not; D invents a charge-size limit that has no place in the SNAP process.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-snap-listings -->

**Q11.** EPA lists R-176 as an unacceptable CFC-12 substitute in every end-use, for both retrofit and new equipment. What reason does EPA give?

A. It is a flammable blend with no adequate risk assessment
B. It contains CFC-12 itself
C. Its global warming potential is above 700
D. It contains a long-lived, very high-GWP perfluorocarbon

### Answer key
**Q11: B** — Correct: EPA's reason for R-176 is simply that it contains CFC-12 [VERIFY: snap_unacceptable_refrigerants (R-176)]. Why not the others: A is EPA's reason for the hydrocarbon blends sold as CFC-12 replacements; C borrows the Technology Transitions limit for new air conditioning, which is not a SNAP reason here; D is the reason EPA gives for R-403B and R-405A.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-snap-listings -->

## No drop-ins: retrofits and replacements (C.4) {#ch04-no-drop-ins}

There is no such thing as a true drop-in replacement. A substitute refrigerant has its own pressures, its own oil needs and its own effect on seals and driers, so moving an appliance to a new refrigerant is a conversion job, not a cylinder swap.

**What a retrofit includes.** Section 608 defines retrofitting as switching an appliance to a different refrigerant, and it says that making the system compatible can mean new O-rings, valves, driers, filters, gaskets or lubricant, or other components. [VERIFY: cfr40_82_152 (Retrofit)]

**Who tells you how.** EPA does not publish retrofit procedures, because equipment designs vary too much. The best source on how a substitute will behave in a given system is the manufacturer of that system and its components. Ask too whether the new refrigerant will void a warranty. [VERIFY: snap_ten_questions (question 3)]

**R-22 systems.** EPA does not require homeowners to replace or convert working R-22 equipment. A conversion is allowed only to a substitute listed as acceptable for that use, and because alternatives do not run well without component changes, a technician who repairs a leak in an R-22 system will most often recharge it with R-22. [VERIFY: ods_home_ac_r22 (Servicing Existing Units)]

**Why you cannot mix and match.** An R-410A condensing unit cannot simply be paired with an existing R-22 indoor coil. The R-22 coil is not suited to R-410A's pressures, and R-410A is not a SNAP-listed retrofit for R-22 systems, so the whole system has to be replaced, and a new system must then meet the current GWP limit. [VERIFY: hfc_frequent_questions (Can I replace a broken R-22 outdoor condensing unit with an R-410A condensing unit?)]

**Materials matter too.** EPA cites lab results on HCFC-22: it is a poor match for the XH-5 and XH-7 desiccants, and it can attack hoses and O-rings made of NBR or HNBR rubber. If a blend you are considering has HCFC-22 as a major component, ask about those parts before you buy. [VERIFY: snap_ten_questions (question 3)]

### Practice set: no drop-ins (Q12-Q16)

**Q12.** Under the Section 608 definition, which of these changes can be part of retrofitting an appliance to a new refrigerant?

A. A new charge only, with every seal, drier and valve left as it was built
B. The compressor only, since it is the one part the new refrigerant reaches
C. Only the parts named in an EPA-published retrofit procedure for that model
D. Changes such as new lubricant, seals, driers or valves

### Answer key
**Q12: D** — Correct: the definition of retrofitting names lubricant, gasket, filter, drier, valve, O-ring and component changes as part of making the system compatible, and its list is not limited to those parts [VERIFY: cfr40_82_152 (Retrofit)]. Why not the others: A ignores that a retrofit is a conversion for compatibility, not just a new charge; B overlooks the seals, driers and valves the refrigerant flows through; C relies on EPA procedures that EPA says it does not issue.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-no-drop-ins -->

**Q13.** A building owner asks where to find step-by-step instructions for converting an older system to a substitute refrigerant. According to EPA, what is the best source?

A. EPA's published retrofit procedure for that type of equipment
B. The SNAP listing, which spells out the conversion steps
C. The manufacturer of the system and of its components
D. The refrigerant's safety data sheet, which sets oil and charge

### Answer key
**Q13: C** — Correct: EPA does not issue retrofit procedures and names the system and component manufacturer as the best source of information [VERIFY: snap_ten_questions (question 3)]. Why not the others: A points to a document EPA says it does not publish; B treats a risk listing as a how-to guide, when SNAP does not judge performance or compatibility; D confuses a hazard document with system design guidance.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-no-drop-ins -->

**Q14.** You repair a small leak in a homeowner's R-22 split system. According to EPA, what will a technician most often charge it with afterward?

A. R-22, since substitutes run poorly without component changes
B. R-410A, since EPA requires a conversion once an R-22 system is opened
C. A hydrocarbon product sold as an R-22 replacement, since it needs no changes
D. Nothing, since R-22 may no longer be used to service any existing equipment

### Answer key
**Q14: A** — Correct: EPA notes that alternatives do not work well without component changes, so technicians most often recharge R-22 after a leak repair [VERIFY: ods_home_ac_r22 (Servicing Existing Units)]. Why not the others: B invents a conversion mandate that EPA says does not exist, and R-410A is not a listed R-22 retrofit; C is barred, since EPA has found no flammable hydrocarbon acceptable for existing R-22 air conditioners; D ignores that R-22 recycled, reclaimed or made before the 2020 cutoff may still service existing equipment.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-no-drop-ins -->

**Q15.** The outdoor unit of an R-22 split system has failed. The owner wants an R-410A condensing unit connected to the existing R-22 indoor coil. What is the problem?

A. None of substance, since R-410A is a listed retrofit and only the oil must change
B. The coil would work, but a technician may not buy R-410A for this job
C. The swap is allowed once the lines are flushed and the drier is replaced
D. R-410A pressures do not suit the R-22 coil, and it is not a listed R-22 retrofit

### Answer key
**Q15: D** — Correct: EPA says the R-22 coil is not compatible with R-410A because of the pressure difference and that R-410A is not a SNAP-acceptable retrofit for R-22, so the whole system must be replaced [VERIFY: hfc_frequent_questions (broken R-22 outdoor condensing unit)]. Why not the others: A claims a SNAP listing that EPA says does not exist; B blames the sales restriction, which lets a certified technician buy R-410A; C treats flushing as a cure, when it changes neither the coil's pressure suitability nor the listing.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-no-drop-ins -->

**Q16.** You are looking at a substitute blend whose major component is HCFC-22. Based on EPA's lab data, which parts should you ask about before buying it?

A. The drier desiccant only, since HCFC-22 leaves rubber parts alone
B. Certain drier desiccants and NBR or HNBR hoses and O-rings
C. The hoses and O-rings only, since HCFC-22 leaves desiccants alone
D. The compressor oil only, since HCFC-22 leaves desiccants and rubber alone

### Answer key
**Q16: B** — Correct: EPA's caution covers two XH desiccants and NBR or HNBR rubber parts such as hoses and O-rings [VERIFY: snap_ten_questions (question 3)]. Why not the others: A drops the rubber hoses and O-rings that EPA says HCFC-22 can damage; C drops the XH-5 and XH-7 desiccants that EPA's lab data flag; D names the oil, which is not in this caution, and clears the desiccants and rubber parts that are.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-no-drop-ins -->

## Oils and lubricant compatibility (C.4) {#ch04-oils}

Compressor oil travels around the circuit with the refrigerant, so the two have to suit each other. Many substitute refrigerants do not work with the oils used in CFC and HCFC systems, and the older CFC and HCFC refrigerants do not work with many of the newer oils. EPA's test topics name two pairings to know: **ester oils with HFC-134a** and **alkylbenzene oils with HCFCs**. [VERIFY: epa608_test_topics (Substitute Refrigerants and oils)]

That is why a change of refrigerant so often means a change of oil, and why the Section 608 definition of retrofitting lists lubricants among the parts that may change. [VERIFY: cfr40_82_152 (Retrofit)] The right oil is the one the compressor manufacturer approves; even EPA's test procedure for small-appliance recovery equipment allows only a compressor oil approved by the compressor's maker. [VERIFY: cfr40_82F_appendix_C (I. Test Stand)] Never top off a compressor with whatever oil is left in the truck.

**Refrigerant hides in oil.** Refrigerant dissolves into compressor oil, often in large amounts, so EPA treats an oil change as a refrigerant-handling job. [VERIFY: epa608_service_practices (Changing Refrigerant Oil)] Before you open an appliance (other than a small appliance or motor vehicle AC) to change its oil, you either evacuate or pressurize it to no higher than 5 psig, or you drain the oil to a system receiver and bring that receiver to no higher than 5 psig. [VERIFY: cfr40_82_156 ((a)(1)(iii))] Compare that with the 0 psig limit that applies when you open a medium-pressure, high-pressure or very high-pressure appliance for a non-major repair. [VERIFY: cfr40_82_156 ((a)(1)(i))]

### Practice set: oils (Q17-Q21)

**Q17.** Which lubricant family does EPA's test-topic list pair with HFC-134a?

A. Alkylbenzene oil
B. Mineral oil
C. Silicone oil
D. Ester oil

### Answer key
**Q17: D** — Correct: EPA's test topics name esters as the lubricant for HFC-134a [VERIFY: epa608_test_topics (Substitute Refrigerants and oils)]. Why not the others: A is the pairing EPA names for HCFCs, not for HFC-134a; B is not the lubricant EPA names for HFC-134a; C is not a compressor lubricant family on EPA's list at all.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-oils -->

**Q18.** A technician tops off the oil in an HCFC-22 compressor with ester oil left over from an HFC job, reasoning that "oil is oil." Which principle is he ignoring?

A. Older CFC and HCFC refrigerants are not compatible with many newer oils
B. Oil may be added only by the compressor manufacturer, never in the field
C. Ester oil is limited to low-pressure chillers and cannot go in other systems
D. Any oil works as long as the amount added matches the nameplate quantity

### Answer key
**Q18: A** — Correct: EPA's test topics warn that the older CFC and HCFC refrigerants do not suit many of the newer oils, and the compressor maker's approved oil is the one to use [VERIFY: epa608_test_topics (Substitute Refrigerants and oils)]. Why not the others: B invents a ban on field oil service, which EPA's rules regulate rather than forbid; C invents a limit on where ester oil may go; D treats quantity as the only concern and ignores the refrigerant-oil match.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-oils -->

**Q19.** Why does converting a system from an HCFC to an HFC substitute so often involve the compressor oil?

A. HFCs eat into copper, so fresh oil is needed to coat and protect the tubing
B. The old oil holds chlorine that would raise the new refrigerant's ODP
C. Substitute refrigerants do not work with many oils used in CFC and HCFC systems
D. EPA requires a full oil change on each appliance before a recharge

### Answer key
**Q19: C** — Correct: EPA's test topics name the incompatibility of substitutes with many CFC and HCFC lubricants, and the retrofit definition lists lubricant changes [VERIFY: epa608_test_topics (Substitute Refrigerants and oils)]. Why not the others: A invents a copper-attack problem that has nothing to do with oil choice; B treats ODP as a property of the oil, when it belongs to the refrigerant molecule; D invents a blanket oil-change rule, while EPA regulates only the pressure before an oil change.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-oils -->

**Q20.** You need to open a medium-pressure appliance only to change its oil. What is the highest pressure the appliance may be at when you open it?

A. 5 psig
B. 10 psig
C. 15 psig
D. 25 psig

### Answer key
**Q20: A** — Correct: for an oil change the appliance is evacuated or pressurized to no higher than 5 psig before opening, or the oil is drained to a receiver brought to that level [VERIFY: cfr40_82_156 ((a)(1)(iii))]. Why not the others: B is twice the limit and leaves more refrigerant dissolved in the oil; C is three times the limit; D is five times the limit.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-oils -->

**Q21.** Why does EPA set a pressure limit before refrigerant oil is removed from an appliance?

A. Oil under pressure can ignite on contact with air as it leaves the system
B. The oil can hold a lot of dissolved refrigerant that has to be recovered first
C. The limit keeps moisture in the room air from being absorbed by the oil
D. Draining oil under pressure would void the compressor manufacturer's warranty

### Answer key
**Q21: B** — Correct: EPA explains that oil may carry a great deal of refrigerant in solution and that lowering the pressure first makes sure most of it is recovered [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]. Why not the others: A invents an ignition hazard as the reason for the rule; C names a moisture concern that is not the purpose EPA gives; D turns a refrigerant-release rule into a warranty question.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-oils -->

## Blends and fractionation (C.4) {#ch04-blends-fractionation}

Many modern refrigerants are blends of two or more single refrigerants. EPA's SNAP program keeps a table of the percentage makeup of each blend it lists, and the safety data sheet and the refrigerant's supplier are other places to find what is in a blend. [VERIFY: snap_blend_compositions (Percentage Composition of Substitute Refrigerant Blends)] [VERIFY: hfc_frequent_questions (How do I determine if a refrigerant contains a substitute for a regulated substance with a GWP greater than 53)]

**Zeotropic and azeotropic.** Appendix A to Subpart F, the reclaimed-refrigerant standard, sorts blends into groups. It lists R-404A, R-407C, R-410A and the HCFC-22 blends such as R-401A among the zeotropic blends, and R-500, R-502 and R-507A among the azeotropic blends. [VERIFY: cfr40_82F_appendix_A (2.1.4; 2.1.6)] The supplier's data for a given blend tells you how it behaves; as a general rule, an azeotropic blend acts much like a single refrigerant, while the parts of a zeotropic blend can separate.

<!-- FACT-CHECK: azeotropic blends behave much like one refrigerant; zeotropic blend parts can separate | no cached definition; Appendix A lists the groups only (cfr40_82F_appendix_A 2.1.4, 2.1.6); hedged as general description, never keyed -->

**Fractionation.** The parts of a blend can escape through a leak at different rates. After a leak, what is left in the system no longer has the makeup the blend was designed with, and simply adding more of the original blend does not put the mix back where it was. [VERIFY: epa608_test_topics (Fractionation problem)] Flammability makes this a safety issue as well: when a blend contains a flammable part, EPA requires fractionation testing before listing it, to show that a change in makeup cannot turn the blend flammable. [VERIFY: snap_ten_questions (question 7)]

**Charging a blend.** Because the parts of a zeotropic blend can separate, follow the refrigerant manufacturer's instructions for how to withdraw it from the cylinder and charge it; for these blends the instructions commonly call for liquid rather than vapor. When a blend system has leaked badly, the equipment or refrigerant manufacturer may call for recovering the charge and recharging with fresh refrigerant instead of topping off.

<!-- FACT-CHECK: zeotropic blends commonly charged as liquid; recover and recharge after a large blend leak | no cached tier-1 text; printed only as manufacturer instructions, never keyed -->

### Practice set: blends (Q22-Q26)

**Q22.** Which statement describes fractionation?

A. Dividing a recovered charge between two cylinders to keep each under the fill limit
B. A refrigerant breaking down into acids when it is exposed to an open flame
C. Oil separating from refrigerant inside the recovery machine during recovery
D. The parts of a blend leaking at different rates, changing the mix left behind

### Answer key
**Q22: D** — Correct: EPA's test topics describe fractionation as the different components of a blend leaking at different rates [VERIFY: epa608_test_topics (Fractionation problem)]. Why not the others: A describes splitting a recovery job, which has nothing to do with blend makeup; B describes the decomposition of refrigerant at high temperature; C describes oil separation, a recycling step.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-blends-fractionation -->

**Q23.** An R-407C system has lost part of its charge through a slow leak. Why might topping it off with R-407C still leave it running poorly?

A. R-407C may not legally be topped off after a leak and must be fully replaced
B. The remaining charge may no longer match the blend's original makeup
C. Air drawn in through the leak turns the remaining R-407C into R-22
D. Nothing changes, because fractionation affects single refrigerants, not blends

### Answer key
**Q23: B** — Correct: R-407C is a zeotropic blend, and its parts can leak at different rates, so the charge left behind can differ from the design mix [VERIFY: epa608_test_topics (Fractionation problem)] [VERIFY: cfr40_82F_appendix_A (2.1.4)]. Why not the others: A invents a legal ban on topping off; C invents a chemical change, since air is a noncondensable contaminant and does not convert one refrigerant into another; D reverses the idea, because fractionation is a problem of blends.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-blends-fractionation -->

**Q24.** Appendix A to Subpart F sorts refrigerants into groups. Which of these does it list as an azeotropic blend?

A. R-404A
B. R-410A
C. R-507A
D. R-407C

### Answer key
**Q24: C** — Correct: Appendix A lists R-507A with R-500 and R-502 among the azeotropic blends [VERIFY: cfr40_82F_appendix_A (2.1.6)]. Why not the others: A is on Appendix A's zeotropic list; B is also on the zeotropic list; D is likewise listed as zeotropic.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-blends-fractionation -->

**Q25.** Before listing a blend that has one flammable component, EPA requires fractionation testing. What is that testing meant to show?

A. That the blend will not break down the compressor oil over time
B. That a change in the blend's makeup cannot turn it flammable
C. That the blend performs well in motor vehicle air conditioning
D. That the blend's GWP stays below the limit for its end-use

### Answer key
**Q25: B** — Correct: EPA requires fractionation testing of a blend with a flammable component so that its composition cannot shift and become flammable [VERIFY: snap_ten_questions (question 7)]. Why not the others: A names oil compatibility, which SNAP review does not judge; C names a performance question, which SNAP also does not answer; D confuses this safety test with GWP limits set under a different program.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-blends-fractionation -->

**Q26.** A service manager wants to know the percentage makeup of a SNAP-listed blend before stocking it. Which EPA resource shows that information?

A. The appliance's leak-repair records kept by the owner
B. The technician's Section 608 certification wallet card
C. The Technology Transitions table of GWP limits by subsector
D. EPA's SNAP table of refrigerant blend compositions

### Answer key
**Q26: D** — Correct: EPA's SNAP program publishes a table giving the percentage composition of the blends it lists [VERIFY: snap_blend_compositions (Percentage Composition of Substitute Refrigerant Blends)]. Why not the others: A holds leak and service history, not refrigerant makeup; B shows the technician's certification, not refrigerant data; C lists GWP limits for equipment, not what each blend contains.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-blends-fractionation -->

## Safety classes: A1, A2L, A3 and the rest (C.4) {#ch04-safety-classes}

Figure F2 sets out the safety-class names as a grid; the paragraphs below explain the letter and the number.

![Figure F2. Refrigerant safety-class names: the toxicity letter (A lower, B higher) by the flammability number (1, 2L, 2, 3), giving the classes A1 through B3 (class names only).](../figures/src/f02-safety-class-grid.svg "Figure F2"){width=6.5in}

*Figure: original illustration by the author.*

**Four kinds of risk.** EPA groups refrigerant hazards into toxicity, flammability, asphyxiation and physical hazards, and it notes that system design and engineering controls are what keep those risks in check. [VERIFY: snap_refrigerant_safety (opening paragraph)]

**Who classifies.** Safety classifications come from ASHRAE Standard 34, and EPA's SNAP tables print each refrigerant's ASHRAE designation. [VERIFY: snap_refrigerant_safety (Toxicity and Flammability of Refrigerants)] As the standard is widely summarized, the letter is the toxicity group (A lower, B higher) and the number or number-letter is the flammability group (1 no flame propagation, 2L lower flammability, 2 flammable, 3 higher flammability). This book names the standard only; check the current edition and the safety data sheet for any specific refrigerant.

<!-- FACT-CHECK: ASHRAE 34 letter = toxicity (A lower, B higher), number = flammability (1, 2L, 2, 3) | ASHRAE 34 named only; EPA shows the table as an image (snap_refrigerant_safety figure alt text); hedged, never keyed -->

**Examples from EPA's SNAP tables** (designation and GWP as EPA lists them; all have an ODP of zero):

| Refrigerant | Designation | GWP | Where EPA lists it |
|---|---|---|---|
| HFC-134a | A1 | 1,430 | Residential AC |
| R-410A | A1 | 2,090 | Residential AC |
| R-404A | A1 | 3,920 | Residential AC |
| HFC-32 (R-32) | A2L | 675 | Residential AC, new equipment |
| R-454B | A2L | 470 | Residential AC, new equipment |
| R-454A | A2L | 240 | Residential AC, new equipment |
| R-454C | A2L | 150 | Residential AC, new equipment |
| HFC-152a | A2 | 124 | Household refrigerators |
| R-290 (propane) | A3 | 3 | Room AC and household refrigerators |
| R-600a (isobutane) | A3 | 3 | Household refrigerators |
| Ammonia (absorption) | B2 | 0 | Residential AC, household refrigerators |

[VERIFY: snap_residential_ac_heat_pumps (table)] [VERIFY: snap_household_refrigerators (table: HFC-152a, R-290, R-600a, ammonia absorption)]

**A2L in plain words.** EPA describes HFC-32 and R-454B as mildly flammable and says SNAP and industry standards forbid putting flammable or mildly flammable refrigerants into systems that were not designed for them. [VERIFY: hfc_frequent_questions (Can I replace a broken R-410A outdoor condensing unit with one that uses a lower GWP refrigerant?)] An A3 refrigerant is a different matter: the hydrocarbon products sold as "R-22a" are highly flammable. [VERIFY: snap_r22a_safety_qa (question 1)]

**Flammability limits.** A flammable gas burns only within a band of concentrations in air. The LFL (lower flammability limit) is the bottom of that band and the UFL (upper flammability limit) is the top, and they guide ventilation and safe handling. Safety data sheets, SNAP risk screens and manufacturers publish this information. [VERIFY: snap_refrigerant_safety (Toxicity and Flammability of Refrigerants)]

### Practice set: safety classes (Q27-Q32)

**Q27.** In EPA's SNAP table for residential and light commercial air conditioning, which safety designation is shown for R-454B?

A. A1
B. A2L
C. A3
D. B2

### Answer key
**Q27: B** — Correct: EPA's table lists R-454B as A2L, acceptable with use conditions in new equipment [VERIFY: snap_residential_ac_heat_pumps (R-454B)]. Why not the others: A is the designation the table gives R-410A and HFC-134a; C is the designation of propane (R-290); D is the designation given for ammonia absorption systems.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-safety-classes -->

**Q28.** Which of these refrigerants does EPA's SNAP table list with an A3 designation?

A. R-410A
B. R-290 (propane)
C. R-454B
D. HFC-134a

### Answer key
**Q28: B** — Correct: EPA lists R-290 (propane) as A3 [VERIFY: snap_residential_ac_heat_pumps (R-290)]. Why not the others: A is listed as A1, the nonflammable group; C is listed as A2L, the mildly flammable group; D is listed as A1, like R-410A.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-safety-classes -->

**Q29.** Using the GWP values in EPA's SNAP residential air conditioning table, which of these A2L refrigerants has the highest GWP?

A. R-454C
B. R-454A
C. R-454B
D. HFC-32

### Answer key
**Q29: D** — Correct: EPA lists HFC-32 at a GWP of 675, the highest of the four [VERIFY: snap_residential_ac_heat_pumps (HFC-32; R-454A; R-454B; R-454C)]. Why not the others: A is listed at 150, the lowest of the four; B is listed at 240; C is listed at 470.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-safety-classes -->

**Q30.** A homeowner asks whether the HFC-32 (R-32) in her new heat pump can burn. Which answer matches how EPA describes HFC-32?

A. It is nonflammable, just like the R-410A it replaces
B. It is highly flammable, like the propane blends sold as R-22a
C. It is mildly flammable and belongs only in equipment built for it
D. It burns when mixed with compressor oil but not by itself

### Answer key
**Q30: C** — Correct: EPA calls HFC-32 mildly flammable and says such refrigerants may not go into systems not designed for them [VERIFY: hfc_frequent_questions (broken R-410A outdoor condensing unit)]. Why not the others: A ignores its A2L designation, which marks it as mildly flammable; B overstates the hazard by lumping it with the highly flammable hydrocarbon products; D invents an oil condition that EPA does not describe.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-safety-classes -->

**Q31.** EPA names four kinds of risk that refrigerants can pose in refrigeration and air conditioning equipment. Which list matches EPA's?

A. Toxicity, corrosion, noise and radiation
B. Flammability, explosion, ozone and smog
C. Toxicity, flammability, asphyxiation and physical hazards
D. Asphyxiation, frostbite, hearing loss and burns

### Answer key
**Q31: C** — Correct: EPA lists toxicity, flammability, asphyxiation and physical hazards [VERIFY: snap_refrigerant_safety (opening paragraph)]. Why not the others: A adds noise and radiation, which are not on EPA's list; B swaps in ozone and smog, which are environmental effects rather than equipment hazards; D replaces toxicity and flammability with injuries that are not EPA's four categories.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-safety-classes -->

**Q32.** The safety data sheet for a refrigerant gives a lower and an upper flammability limit. What do those two numbers define?

A. The range of concentrations in air in which the refrigerant can burn
B. The lowest and highest system pressures that are safe for charging
C. The smallest and largest charge allowed in an occupied room
D. The temperatures at which the refrigerant boils and condenses

### Answer key
**Q32: A** — Correct: EPA explains that these two limits bracket the concentrations in air at which the gas will burn [VERIFY: snap_refrigerant_safety (Toxicity and Flammability of Refrigerants)]. Why not the others: B confuses flammability with operating pressure; C confuses the limits with charge-size rules set elsewhere; D describes saturation temperatures, which say nothing about burning.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-safety-classes -->

## Handling flammable refrigerants on the job (C.4) {#ch04-flammable-handling}

**Only in equipment designed for them.** Flammable and mildly flammable refrigerants go only into equipment built and listed for them. [VERIFY: hfc_frequent_questions (broken R-410A outdoor condensing unit)] When EPA accepts a hydrocarbon for room air conditioners or for household or commercial refrigeration, the listing covers only new equipment designed for that refrigerant. [VERIFY: snap_r22a_safety_qa (question 9)]

**No hydrocarbon retrofits of R-22 air conditioners.** SNAP Rule 21 made every refrigerant in flammability Class 3 (the "3" in A3), including propane (R-290), isobutane (R-600a), propylene (R-1270), R-441A and the products sold as "22a," unacceptable, as of January 3, 2017, for converting existing residential and light commercial split air conditioners and heat pumps. [VERIFY: snap_residential_ac_heat_pumps (footnote 1)] EPA has found no flammable hydrocarbon acceptable for existing air conditioners designed for HCFC-22, and propane in a home air conditioner creates a fire or explosion hazard for the household and the technician. [VERIFY: snap_r22a_safety_qa (question 7)] [VERIFY: ods_home_ac_r22 (Propane and Home Air-Conditioning)]

**What R-22a is.** The products sold as R-22a are hydrocarbon blends built mainly from propane and butane. They are highly flammable, colorless and heavier than air, so a leak can pool in a low space and burn or explode if it reaches an ignition source. [VERIFY: snap_r22a_safety_qa (questions 1-2)] If a customer suspects R-22a or another hydrocarbon was put into an air conditioner, EPA recommends calling the local fire department for guidance. Recovery equipment designed and approved for flammable refrigerants is available. [VERIFY: snap_r22a_safety_qa (question 5)]

**Use conditions and local rules.** Where EPA accepts a flammable refrigerant, the listing usually comes with use conditions on the amount of refrigerant, the design and testing of the equipment, and warning labels. [VERIFY: snap_r22a_safety_qa (question 9)] State governments, fire marshals, building code bodies and other local authorities may add their own limits on flammable refrigerants, so check them before you buy, sell or use one. [VERIFY: snap_ten_questions (question 7)] Follow the equipment manufacturer's instructions for every A2L or A3 job.

### Practice set: flammable refrigerants (Q33-Q36)

**Q33.** A customer asks you to convert his working R-22 central air system, an outdoor condensing unit with an indoor coil, to propane to save money. What does EPA's SNAP program say about that?

A. Propane is acceptable for this retrofit if the system holds under 5 lb of charge
B. Propane is acceptable once an A3 warning label is fixed to the outdoor unit
C. Class 3 (A3) refrigerants may not be used to retrofit this kind of split system
D. Propane is acceptable as long as the old refrigerant is recovered first

### Answer key
**Q33: C** — Correct: SNAP Rule 21 lists all flammability Class 3 refrigerants (the A3 refrigerants in EPA's tables), propane included, as unacceptable for retrofitting residential and light commercial split air conditioners and heat pumps [VERIFY: snap_residential_ac_heat_pumps (footnote 1)]. Why not the others: A borrows the small-appliance charge size, which does not make a prohibited retrofit legal; B treats a label as a cure for a banned use; D confuses the required recovery of R-22 with permission to retrofit.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-flammable-handling -->

**Q34.** A homeowner suspects that an earlier contractor charged her air conditioner with a hydrocarbon product sold as "R-22a." What does EPA recommend she do?

A. Keep running the system until the charge leaks out on its own
B. Release the charge outdoors, since hydrocarbons are exempt from venting
C. Add HCFC-22 to dilute the hydrocarbon until it is no longer flammable
D. Call the local fire department for guidance

### Answer key
**Q34: D** — Correct: EPA recommends contacting the local fire department if R-22a or another hydrocarbon may be in an air conditioner [VERIFY: snap_r22a_safety_qa (question 5)]. Why not the others: A leaves a flammable leak running inside the home; B overstates the venting exemption, which covers only certain hydrocarbons in certain end-uses, not home air conditioning; C mixes refrigerants and leaves a flammable charge in a system never designed for one.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-flammable-handling -->

**Q35.** Why is an R-22a leak in a basement or crawl space especially dangerous?

A. It is highly flammable and heavier than air, so it can pool low near ignition sources
B. It is lighter than air and races up into the living space before anyone notices it
C. It reacts with damp concrete and masonry to give off a toxic gas
D. It chills the surrounding soil enough to crack the foundation

### Answer key
**Q35: A** — Correct: EPA describes R-22a as a highly flammable gas that is heavier than air and that can burn or explode where it collects near an ignition source [VERIFY: snap_r22a_safety_qa (questions 1-2)]. Why not the others: B reverses its density, since EPA says it is heavier than air; C invents a reaction with concrete; D invents a structural hazard that EPA does not describe.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-flammable-handling -->

**Q36.** EPA lists some hydrocarbons, such as R-600a, as acceptable with use conditions in new household refrigerators. What do such use conditions typically cover?

A. The retail price at which the refrigerant may be sold to homeowners and shops
B. Limits on charge amount, equipment design and testing, and warning labels
C. Permission to charge it into older refrigerators that were built for other refrigerants
D. A rule that only the original manufacturer may open or service the sealed system

### Answer key
**Q36: B** — Correct: EPA says its rules for flammable refrigerants set requirements for the amount of refrigerant, equipment design and testing, and warning labels [VERIFY: snap_r22a_safety_qa (question 9)]. Why not the others: A names a pricing matter that SNAP does not regulate; C contradicts EPA, whose hydrocarbon listings cover only new equipment designed for them; D invents a service restriction that is not part of the listing.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-flammable-handling -->

## Why new equipment is moving to lower-GWP refrigerants (C.4) {#ch04-low-gwp-transition}

HFCs leave the ozone layer alone, but a kilogram of a typical HFC can warm the climate several hundred or even several thousand times as much as a kilogram of carbon dioxide. [VERIFY: hfc_frequent_questions (What are HFCs?)] The AIM Act (American Innovation and Manufacturing Act), which became law on December 27, 2020, lets EPA phase down HFCs and move sectors to lower-GWP substitutes through its Technology Transitions program. [VERIFY: hfc_tt_final_rule_fact_sheet_2026 (AIM Act enacted)]

**The limits that drive A2L adoption** (as EPA's restrictions-by-sector page lists them, read November 2026):

- New residential and light commercial air conditioning and heat pump **systems** (split systems, mini-splits): GWP limit **700** starting January 1, 2025, with no installation deadline for systems whose specified components were all made or imported before January 1, 2025. [VERIFY: hfc_tt_restrictions_by_sector (Restricted Systems, row a)]
- New self-contained residential and light commercial AC and heat pump **products** (window units, portable room AC): GWP limit 700 for manufacture and import from January 1, 2025. [VERIFY: hfc_tt_restrictions_by_sector (Restricted Products, row a)]
- New household refrigerators and freezers: GWP limit **150** from January 1, 2025. [VERIFY: hfc_tt_restrictions_by_sector (Restricted Products, row c)]

Compare those limits with the SNAP table: R-410A (2,090) is above 700, while R-32 (675) and R-454B (470) fall below it; for household refrigerators, R-600a and R-290 (3 each) fall well below 150. [VERIFY: snap_residential_ac_heat_pumps (table)] EPA revised some Technology Transitions dates in May 2026; check EPA's current restrictions-by-sector page before you rely on a date.

**Existing equipment keeps running.** Owners may keep repairing existing HFC systems for their useful life, including replacing a major component such as a condensing unit or compressor. A homeowner whose R-410A condensing unit fails may replace it with a similar R-410A unit. Replacing both the condensing unit and the indoor coil together counts as installing a new system, which must meet the GWP limit. [VERIFY: hfc_frequent_questions (My R-410A unitary air conditioner condensing unit broke)] [VERIFY: hfc_frequent_questions (Can I repair my existing residential air conditioning)]

### Practice set: the move to lower-GWP refrigerants (Q37-Q40)

**Q37.** Under EPA's Technology Transitions restrictions, what GWP limit applies to new residential and light commercial air conditioning and heat pump systems?

A. 150
B. 300
C. 675
D. 700

### Answer key
**Q37: D** — Correct: EPA's restrictions-by-sector table sets a GWP limit of 700 for these systems [VERIFY: hfc_tt_restrictions_by_sector (Restricted Systems, row a)]. Why not the others: A is the limit for new household refrigerators and freezers; B is a limit the rule applies to certain other refrigeration systems, not to residential air conditioning; C is the listed GWP of R-32, which sits just under the limit.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-low-gwp-transition -->

**Q38.** A contractor is choosing the refrigerant for a new residential split system that must meet EPA's Technology Transitions GWP limit for new systems. Based on EPA's SNAP GWP values, which choice is below the limit?

A. R-410A
B. R-404A
C. R-454B
D. HFC-134a

### Answer key
**Q38: C** — Correct: EPA lists R-454B at a GWP of 470, below the 700 limit [VERIFY: snap_residential_ac_heat_pumps (R-454B)]. Why not the others: A is listed at 2,090, nearly three times the limit; B is listed at 3,920; D is listed at 1,430, about twice the limit.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-low-gwp-transition -->

**Q39.** A hospital's comfort-cooling chiller holds a full charge of 300 lb of HCFC-22. Which leak-repair rule covers it?

A. 40 CFR 84.106, because appliances of 15 lb or more of any refrigerant now fall under it
B. 40 CFR 82.157, because it holds 50 lb or more of a class II refrigerant
C. Neither rule, because comfort cooling is outside both leak-repair programs
D. 40 CFR 84.106, because HCFC-22 has a GWP above the 53 cutoff in that rule

### Answer key
**Q39: B** — Correct: 82.157 reaches appliances whose full charge is at least 50 lb of a CFC or HCFC, and HCFC-22 is a class II HCFC [VERIFY: cfr40_82_157 ((a))]. Why not the others: A ignores that 84.106 excludes appliances holding only an ozone-depleting refrigerant [VERIFY: cfr40_84_106 ((a)(3)(i))]; C is wrong because comfort cooling has its own leak-rate threshold in both programs; D applies a GWP test that does not matter here, because the ozone-depleting-only exclusion keeps this chiller out of 84.106.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-low-gwp-transition -->

**Q40.** In 2026, a homeowner's R-410A condensing unit fails. The indoor coil is in good shape. What does EPA's guidance allow?

A. Repairing the system with a similar R-410A condensing unit
B. Nothing short of a complete new system, since R-410A parts may no longer be installed
C. Fitting an R-454B condensing unit to the existing R-410A indoor coil
D. Converting the whole system to propane with a retrofit kit

### Answer key
**Q40: A** — Correct: EPA says a homeowner may replace a faulty condensing unit with a similar R-410A component and keep repairing the system through its useful life [VERIFY: hfc_frequent_questions (My R-410A unitary air conditioner condensing unit broke)]. Why not the others: B overstates the rule, which limits whole new systems and still lets R-410A components be sold and installed to service existing R-410A systems; C puts a mildly flammable refrigerant into a system not designed for it, which SNAP and industry standards forbid; D is a Class 3 retrofit of a split system, which SNAP lists as unacceptable.

<!-- TAG: core | OUTLINE: C.4 | TEACH: ch04-low-gwp-transition -->
