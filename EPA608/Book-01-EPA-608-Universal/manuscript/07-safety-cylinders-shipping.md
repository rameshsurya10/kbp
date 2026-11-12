<!-- drafting-notes
Chapter 7, section core, 25 items, outline C.7 only (every heading carries C.7). Drafted 2026-11-12 per WRITER-BRIEF.md.
Sources (all tier 1, cached): EPA Test Topics (Core, Safety; Core, Shipping: topic statements only, never a regulatory number);
EPA SNAP Refrigerant Safety page and Questions and Answers About R-22a Safety; 29 CFR 1910.101, 1910.132, 1910.133, 1910.138 (OSHA);
49 CFR 172.400, 173.301, 173.304a (DOT); 40 CFR 82.154(a)(1)(ii) (nitrogen exempt from the venting prohibition); 40 CFR 84.104(a)
(recovered HFC moved for reclamation); 40 CFR 84.116 (disposable cylinders, from January 1, 2028); Appendix B3 6.2.2 and Appendix B4
Section 1 to Subpart F.
The 80 percent fill figure is taught as EPA's test-topic guidance, never as a regulation (GAPS.md): no cached rule states 80 percent.
DOT writes fill limits as filling densities and requires outage so a cylinder is not liquid full at 131 F; both are cited to 49 CFR.
No exposure-limit numbers are printed (NIOSH pages 403, GAPS.md). No nitrogen cylinder pressure or test pressure is printed: the
principle is "the manufacturer's maximum test pressure". The reason oxygen and compressed air are excluded is given in general terms only
(FACT-CHECK row, hedged). Figure F6 (f06-recovery-cylinder.svg) is drawn and placed in the cylinder section; its fill line is labeled only as do-not-overfill against the cylinder's rated capacity (no percentage printed).
Calculation items: Q18 (80 percent of a liquid-full capacity) and Q20 (scale reading minus empty weight). Roles only; no fictional names.
No leak-repair items (leak repair is Ch9 and Ch11). Decomposition products in a flame are Type I (Ch8) and are only pointed to here.
-->

# Chapter 7: Safety, Cylinders and Shipping

Most of this book is about keeping refrigerant out of the atmosphere. This chapter is about keeping it from hurting you. Refrigerant that escapes in a closed room can push out the air you breathe. Liquid that sprays on skin freezes it. A cylinder filled to the brim can burst on a hot truck bed, and a nitrogen cylinder hooked straight to a system can blow it apart. The Core section of the exam asks about each of these, and about the cylinders and labels you use to move refrigerant from the job to a reclaimer.

The material comes from three places: EPA's own Section 608 and refrigerant safety pages, the OSHA rules on protective equipment and compressed gases (29 CFR Part 1910), and the Department of Transportation (DOT) hazardous materials rules for cylinders (49 CFR Parts 172 and 173). Treat it as what the exam expects a technician to know. Check the current regulations, follow the equipment and cylinder manufacturers' instructions, and follow your employer's safety procedures on the job.

## Exposure risks: what refrigerant does to a body (C.7) {#ch07-exposure-risks}

EPA's Core topics name four ways refrigerant exposure can harm a technician: oxygen deprivation, effects on the heart, frostbite and long-term hazards. [VERIFY: epa608_test_topics (Core, Safety)] EPA's refrigerant safety page groups the risks a little differently: toxicity, flammability, asphyxiation and physical hazards. [VERIFY: snap_refrigerant_safety (opening paragraph)] Both lists point at the same jobs.

**Oxygen deprivation (asphyxiation).** A large release in a closed space, such as a basement mechanical room or a walk-in box with the door shut, fills the space with refrigerant vapor and leaves less room for air. You cannot rely on your nose to warn you, and the first sign may be dizziness or confusion. Get out, ventilate, and go back in only with the right protection. This is also why the Type II and Type III sections ask about equipment-room sensors that warn of oxygen deprivation under ASHRAE Standard 15 (Chapters 10 and 11). [VERIFY: epa608_test_topics (Type 2, Safety; Type 3, Safety)]

**Effects on the heart.** Breathing high concentrations of refrigerant vapor can affect the heart, which is why EPA lists cardiac effects separately from suffocation. [VERIFY: epa608_test_topics (Core, Safety)] Never deliberately inhale refrigerant. EPA's refrigerant safety page recounts that an early public demonstration in which a chemist breathed R-12 would be a clear safety violation today. [VERIFY: snap_refrigerant_safety (Refrigerant History)]

**Frostbite.** Liquid refrigerant boils as soon as it reaches atmospheric pressure, and it takes the heat it needs to boil from whatever it touches. A spray of liquid on bare skin or into an eye freezes tissue in seconds. The usual moments are disconnecting a hose that still holds liquid, opening a valve too fast, or cracking a fitting under pressure. [VERIFY: epa608_test_topics (Core, Safety)]

**Short exposures and long ones.** EPA separates acute exposure, a single high dose such as a rupture or the moment you open a compressor or pull a gasket with refrigerant trapped behind it, from chronic exposure, the repeated low doses of someone who works in machinery rooms for years. Chronic risk is controlled by keeping concentrations down: equipment built to leak less, leaks repaired promptly, and leak detectors or monitoring systems that warn people when the concentration climbs. [VERIFY: snap_refrigerant_safety (Acute versus Chronic Risks)] EPA's point about any chemical is that the dose makes the poison, so the goal is always to keep your exposure as low as you can. [VERIFY: snap_refrigerant_safety (Toxicity; Toxicity and Flammability of Refrigerants)]

**Where to look up a refrigerant's hazards.** Toxicity and flammability data for a refrigerant are published in its safety data sheet (SDS), by the chemical manufacturer and in EPA's SNAP risk screens. [VERIFY: snap_refrigerant_safety (Toxicity and Flammability of Refrigerants)] Read the SDS for any refrigerant you have not handled before.

**Flammable refrigerants.** Some newer refrigerants are mildly flammable (class A2L) and some are highly flammable hydrocarbons (class A3); Chapter 4 explains the classes. A flammable refrigerant can burn or explode when enough of it collects in one space and meets an ignition source. EPA gives that warning about products sold as "R-22a," a propane-and-butane blend that some sellers marketed for R-22 air conditioners. [VERIFY: snap_r22a_safety_qa (Q1; Q2)] EPA lists those products as unacceptable for retrofitting residential and light commercial split AC and heat pumps, and if you suspect one is in a system, EPA recommends asking the local fire department for guidance. [VERIFY: snap_r22a_safety_qa (Q4; Q5)] Recovery equipment for flammable refrigerants is tested for safety as well as performance under its own standard, Appendix B4 to Subpart F, so use a machine rated for the refrigerant in front of you. [VERIFY: cfr40_82F_appendix_B4 (Section 1, Purpose)] Chapter 8 covers the toxic products refrigerants can form when they meet a flame or a hot surface.

## Personal protective equipment (C.7) {#ch07-ppe}

The Core topics name the basic kit: gloves and goggles for routine work, and a self-contained breathing apparatus (SCBA) only in extreme cases, such as entering a space where a large release has displaced the air. [VERIFY: epa608_test_topics (Core, Safety)]

OSHA's general rule puts the duty on the employer. The employer must assess the workplace for hazards that call for protective equipment, pick the equipment that protects against them, tell each affected worker what was chosen, and make sure it fits. [VERIFY: cfr29_1910_132 ((d)(1))] The employer must train each worker on when protective equipment is needed, what is needed, how to put it on, adjust it and take it off, its limits, and its care. [VERIFY: cfr29_1910_132 ((f)(1))] With a few exceptions, such as ordinary steel-toe boots and everyday prescription safety glasses that may be worn off the job, the employer provides the equipment at no cost to the worker. [VERIFY: cfr29_1910_132 ((h)(1)-(h)(2))] Protective equipment that is defective or damaged may not be used. [VERIFY: cfr29_1910_132 ((e))]

**Eyes.** OSHA requires eye or face protection whenever a worker is exposed to hazards such as liquid chemicals or chemical gases and vapors, and eyewear with side shields wherever bits of material could fly into the eyes. [VERIFY: cfr29_1910_133 ((a)(1)-(a)(2))] If you wear prescription glasses, your protection must either include the prescription or fit over your glasses without pushing them out of position. [VERIFY: cfr29_1910_133 ((a)(3))] Ordinary glasses are not safety eyewear.

**Hands.** OSHA requires hand protection whenever a task exposes the hands to hazards like chemical burns, cuts and harmful temperature extremes, chosen for the task and the hazard. [VERIFY: cfr29_1910_138 ((a)-(b))] For refrigerant work that means gloves that keep liquid off your skin and insulate against the cold of boiling refrigerant.

**Brazing.** When you braze a repair, the eye protection changes: OSHA's shade table gives filter-lens shades for torch brazing, so tinted goggles or a shield replace clear goggles for that step. [VERIFY: cfr29_1910_133 ((a)(5))]

## Recovery cylinders and disposable cylinders (C.7) {#ch07-cylinder-types}

Figure F6 shows the parts of a recovery cylinder that this section and the next one discuss.

![Figure F6. A recovery cylinder: gray body and yellow top named in words, liquid valve with its dip tube, vapor valve, pressure relief device, and a fill line marked do not overfill (follow the cylinder's rated capacity).](../figures/src/f06-recovery-cylinder.svg "Figure F6"){width=6.5in}

*Figure: original illustration by the author.*

You will handle two kinds of refrigerant cylinder, and the exam expects you to keep them straight. [VERIFY: epa608_test_topics (Core, Safety)]

**Recovery (reusable) cylinders.** A recovery cylinder is refillable. It must be a DOT-approved cylinder, and it is painted with a gray body and a yellow top so that anyone can tell at a glance it holds used refrigerant. [VERIFY: epa608_test_topics (Core, Safety)] Many have two valves, one drawing from the liquid and one from the vapor, and a pressure relief device.

<!-- FACT-CHECK: recovery cylinders usually have separate liquid and vapor valves and a relief device | general equipment description, no cached tier-1 text; relief devices on compressed gas cylinders: cfr29_1910_101 (c), cfr49_173_301 (f)(1); never keyed beyond the relief valve --> DOT's rules for shipping compressed gases require each filled cylinder to be built to a DOT (or UN) specification and requalified and marked as DOT prescribes. [VERIFY: cfr49_173_301 ((a)(1))] No one may fill a cylinder that is overdue for its periodic requalification and then offer it for transportation. [VERIFY: cfr49_173_301 ((a)(6))] A cylinder may be filled only by its owner or with the owner's consent before it is shipped. [VERIFY: cfr49_173_301 ((e))]

**Look before you fill.** DOT requires whoever fills a cylinder to inspect the outside first. A cylinder with a crack or leak, a bulge, a bad valve, a leaking or defective relief device, signs of abuse, fire or heat damage, or harmful rust or corrosion must not be filled or shipped. [VERIFY: cfr49_173_301 ((a)(2))] OSHA adds that employers must make sure the compressed gas cylinders they control are in safe condition as far as a visual inspection can tell, and that compressed gas cylinders carry pressure relief devices. [VERIFY: cfr29_1910_101 ((a); (c))] A recovery cylinder that fails that look goes out of service.

**Disposable cylinders.** The cylinder that new refrigerant comes in from the supplier is usually a disposable (single-use) cylinder. Never refill one, with recovered refrigerant or anything else. [VERIFY: epa608_test_topics (Core, Safety)] It is not built to be refilled, and putting recovered refrigerant into it also hides used refrigerant in a container that looks like new product.

**Emptying a disposable HFC cylinder for disposal.** Under the AIM Act rules, as of January 1, 2028, a disposable cylinder that still holds an HFC (or another regulated substance), was used to service, repair or install equipment, and will not be used again must be sent for removal of the leftover refrigerant (the "heel") before it is thrown away. It goes to a certified reclaimer, a fire suppressant recycler for fire-suppression cylinders, or a final processor or refrigerant supplier that can remove the heel. [VERIFY: cfr40_84_116 ((a); (b))] Whoever receives it must remove all of the contents before discarding the cylinder. [VERIFY: cfr40_84_116 ((d))]

There is a shortcut for technicians. A certified technician may pull the heel down to 15 in Hg of vacuum and then discard the cylinder directly to a final processor, for example a scrap yard or a landfill operator, by handing over a signed statement. The statement certifies the 15 in Hg evacuation and gives the technician's name and address and the date the cylinder was evacuated. [VERIFY: cfr40_84_116 ((e)(1)-(e)(4))] The final processor keeps that statement for three years. [VERIFY: cfr40_84_116 ((f))] Small cans of 2 lb or less that qualify for the small-can exemption in 82.154 are outside these cylinder rules. [VERIFY: cfr40_84_116 ((g))] Because the rule starts in 2028, the exam bank may not ask about it yet; it is current law as of the cached regulation text, so check for changes.

## Filling a recovery cylinder: the 80 percent guideline (C.7) {#ch07-eighty-percent}

EPA's Core topics include the danger of filling a cylinder more than 80 percent full. [VERIFY: epa608_test_topics (Core, Safety)] On the exam, the answer is that a recovery cylinder is filled to no more than 80 percent of its capacity, which leaves the top 20 percent for vapor. Treat 80 percent as that guideline, not as a number written in a regulation.

**Why the space matters.** Liquid refrigerant expands as it warms. In a partly filled cylinder the expanding liquid squeezes the vapor space, and the pressure follows the temperature in the normal way. Once the liquid fills the cylinder completely, there is nothing left to squeeze. Any further warming pushes on the steel itself, and the pressure climbs very quickly, enough to open the relief device or burst the cylinder. A cylinder that was safe at 80 percent full on a cool morning can become liquid-full in the afternoon sun on a truck.

**What the regulations say.** The 80 percent figure is EPA's test-topic guidance, not a number written into the Section 608 rules. DOT states its own limits differently. For a liquefied gas, DOT sets a maximum filling density, defined as the weight of gas in the cylinder as a percentage of the weight of water the cylinder would hold at 60 °F. [VERIFY: cfr49_173_304a ((a)(2), Note 1)] DOT also requires a cylinder to keep enough empty space (outage) that it does not become completely full of liquid at 131 °F. [VERIFY: cfr49_173_301 ((a)(8))] The recovery-equipment test standard in Appendix B3 fills its storage cylinder to no more than 80 percent by volume during testing, the same margin you keep in the field. [VERIFY: cfr40_82F_appendix_B3 (6.2.2)]

**Fill by weight.** You cannot see the liquid level inside a steel cylinder, so you control the fill with a scale. DOT's rule for liquefied gases is to fill by weight and to check the weight on an accurate scale after the cylinder is disconnected from the filling line. [VERIFY: cfr49_173_304a ((c))] Many recovery machines also accept a float switch or overfill sensor in the cylinder that shuts the machine off; use it when your equipment has one, and still watch the scale.

Two pieces of arithmetic cover most field cases:

- **The 80 percent figure.** Find how much of this refrigerant the cylinder would hold if it were completely full of liquid (the cylinder or refrigerant supplier's data gives it), and take 80 percent of it. A cylinder that would hold 30 lb of liquid refrigerant when full gets 30 x 0.8 = 24 lb at most.
- **What is in it now.** Subtract the cylinder's empty weight (its tare weight, usually marked on the cylinder; weigh it empty if you are not sure) from the scale reading. If an empty cylinder weighs 20 lb and the scale reads 38 lb, it holds 18 lb, and with a 24-lb limit you have 6 lb of room left.

<!-- FACT-CHECK: the empty (tare) weight is marked on the cylinder; float switch or overfill sensor on recovery machines | no cached tier-1 text states either; taught as general practice, hedged to "when your equipment has one"; never keyed -->

## Nitrogen for pressure and leak testing (C.7) {#ch07-nitrogen}

When you need to pressurize a system to look for a leak, use dry nitrogen, never oxygen and never compressed air. Always put a pressure regulator and a relief valve between the nitrogen cylinder and the system. [VERIFY: epa608_test_topics (Core, Safety)]

**Why not oxygen or air.** Oxygen strongly supports burning, and a refrigeration system holds oil. Pressurized oxygen and oil together are a fire and explosion risk, so oxygen has no place in a refrigerant circuit. Shop compressed air carries oxygen and moisture, and moisture is exactly what a dehydration evacuation is meant to remove (Chapter 6). Nitrogen is dry and inert.

<!-- FACT-CHECK: oxygen with oil can ignite violently; compressed air carries oxygen and moisture | EPA Test Topics (Core, Safety) names the rule only; the reason is given in general terms, hedged, never keyed beyond "use nitrogen, not oxygen or compressed air" -->

**Why the regulator and the relief valve.** A full nitrogen cylinder holds a pressure far higher than any refrigeration system is built to withstand. The regulator steps that pressure down to the test pressure you set. The relief valve, installed between the regulator and the system, opens if the regulator fails or is set wrong, so the system is not overpressurized. Never connect a nitrogen cylinder straight to a system, and never set a test pressure above the maximum the equipment manufacturer allows (for low-pressure chillers, Chapter 11 covers the limits on test pressure).

**Releasing the nitrogen afterward.** Nitrogen is one of the substances exempt from the venting prohibition, so the nitrogen you used for a test may be released when the test is over. [VERIFY: cfr40_82_154 ((a)(1)(ii))] That exemption covers nitrogen. It does not cover refrigerant, so a system that still holds refrigerant is recovered first. The leak-test gas mixtures that contain a trace of refrigerant are a Type II topic (Chapter 9).

**Cylinder handling.** Keep cylinders upright and secured so they cannot fall, and keep the valve protection cap on whenever the regulator is off. DOT requires cylinder valves to be protected during transport, by a cap, a crate or a recessed valve design, because a broken valve turns a high-pressure cylinder into a projectile. [VERIFY: cfr49_173_301 ((h))]

## Shipping and labeling refrigerant cylinders (C.7) {#ch07-shipping-labels}

Recovered refrigerant usually leaves the shop for a reclaimer or a consolidator. Shipping recovered HFC refrigerant to a new owner is allowed when the transfer is made only so that it can be reclaimed or destroyed. [VERIFY: cfr40_84_104 ((a)(2))] Every cylinder that goes out needs two kinds of label: one that identifies the refrigerant inside, and the DOT hazard classification label. [VERIFY: epa608_test_topics (Core, Shipping)]

**The refrigerant label.** Write what is in the cylinder: the refrigerant number (for example, R-410A), and that it is recovered refrigerant. A reclaimer cannot process an unidentified or mixed cylinder as a single refrigerant (Chapter 6), and a mislabeled cylinder can end up charged into the wrong system.

**The DOT label.** Anyone who offers a hazardous material for transportation in a non-bulk package, such as a refrigerant cylinder, must label it with the labels DOT specifies for that material. [VERIFY: cfr49_172_400 ((a)(1))]

<!-- FACT-CHECK: a service-size refrigerant cylinder ships as a non-bulk package | 49 CFR 171.8 package definitions not cached; printed as an example, hedged by "check ... your supplier"; never keyed -->
 The label follows the hazard class. Division 2.1 takes the FLAMMABLE GAS label, Division 2.2 takes the NON-FLAMMABLE GAS label, and Division 2.3 takes the POISON GAS label. [VERIFY: cfr49_172_400 ((b), Table 1)] DOT's hazardous materials table assigns each material its class, so check the refrigerant's SDS or your supplier for the class. Flammable refrigerants and nonflammable ones do not take the same label.

**Before the cylinder leaves.** Check that the cylinder is a DOT-specification cylinder that is not overdue for requalification, that it passes the outside inspection, that it is not filled past the limit, that the valves are closed and the cap is on, and that both labels are in place. [VERIFY: cfr49_173_301 ((a)(2); (a)(6); (h))] Your reclaimer or consolidator may have its own paperwork; follow it.

### Practice set: exposure risks and protective equipment (Q1-Q9)

**Q1.** A relief device on a large refrigeration system opens inside a small basement mechanical room with the door closed, and much of the charge escapes. What is the most immediate danger to a technician who walks in without protection?

A. Frostbite from the air in the room, which has dropped well below freezing
B. Too little oxygen to breathe, because refrigerant vapor has displaced the air
C. Eye damage from ultraviolet light let through by ozone loss inside the room
D. An electric shock, because the refrigerant vapor conducts current from the wiring

### Answer key
**Q1: B** — Correct: oxygen deprivation is the first exposure risk EPA lists, and a large release in a closed room crowds out breathable air [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A confuses skin contact with liquid refrigerant, which causes frostbite, with the room air temperature; C applies the stratospheric ozone problem to the air in one room, where it does not apply; D invents an electrical property that the release does not create.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-exposure-risks -->

**Q2.** An apprentice asks which harms from breathing a high concentration of refrigerant vapor appear in EPA's Core list of exposure risks. Which pair is on that list?

A. Oxygen deprivation and carbon monoxide poisoning
B. Effects on the heart and oxygen deprivation
C. Effects on the heart and radiation sickness
D. Hearing loss and ultraviolet damage to the eyes

### Answer key
**Q2: B** — Correct: EPA's Core safety topics list cardiac effects and oxygen deprivation, along with frostbite and long-term hazards [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A pairs a listed risk with carbon monoxide poisoning, a combustion hazard that is not on EPA's list for refrigerant vapor; C pairs a listed risk with radiation sickness, which no refrigerant causes; D names a noise hazard and the ultraviolet effect of ozone depletion, neither of which is a harm from breathing vapor.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-exposure-risks -->

**Q3.** While a technician disconnects a hose from a liquid line, a burst of liquid refrigerant sprays across the back of his bare hand. Which injury is he most at risk of?

A. Frostbite, because the liquid boils on the skin and pulls heat out of it
B. A heat burn, because liquid refrigerant leaves the line at a high temperature
C. An acid burn, because refrigerant turns into acid as soon as it touches skin
D. An electric burn, because the spray carries a static charge from the hose

### Answer key
**Q3: A** — Correct: frostbite is a listed exposure risk, and liquid refrigerant reaching atmospheric pressure boils by drawing heat from whatever it touches [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B reverses the effect, since boiling refrigerant cools rather than heats; C overstates acid formation, which comes from contamination inside a system, not from a spray on skin; D invents a static hazard that is not the injury liquid refrigerant causes.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-exposure-risks -->

**Q4.** A service manager wants to lower the long-term exposure of technicians who spend part of every shift in a building's machinery room. Which approach matches EPA's guidance on chronic refrigerant exposure?

A. Tell technicians to leave the room whenever they notice the smell of refrigerant
B. Issue gloves and goggles to every technician before each visit to the room
C. Repair leaks promptly and use leak detectors or monitors to warn of rising levels
D. Exhaust the refrigerant from leaking units outdoors so the room stays clear of vapor

### Answer key
**Q4: C** — Correct: EPA says chronic exposure is controlled by keeping concentrations low, through equipment that leaks less, prompt leak repair, and leak detectors or monitoring systems that warn of rising levels [VERIFY: snap_refrigerant_safety (Acute versus Chronic Risks)]. Why not the others: A waits for the technician to notice vapor instead of lowering the concentration that EPA says to control; B protects skin and eyes from liquid contact but does nothing about the vapor concentration a technician breathes over time; D is a knowing release that the venting prohibition forbids.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-exposure-risks -->

**Q5.** A homeowner says a previous contractor "topped off" the R-22 central air conditioner with a propane-and-butane blend sold as R-22a. Which statement is accurate?

A. The blend becomes an approved drop-in substitute as soon as the unit is relabeled for it
B. The blend is a concern only when the system's full charge is 50 lb or more
C. The blend can burn or explode where enough collects near an ignition source
D. The blend is prohibited only because it depletes the ozone layer faster than R-22

### Answer key
**Q5: C** — Correct: EPA warns that R-22a is flammable and can burn or explode when enough is concentrated in one space and meets an ignition source, and it lists such products as unacceptable for retrofitting residential split AC [VERIFY: snap_r22a_safety_qa (Q2; Q4)]. Why not the others: A ignores that EPA has found no flammable hydrocarbon acceptable in existing R-22 air conditioners; B borrows a leak-repair charge threshold that has nothing to do with flammability; D gives the wrong reason, since the hazard EPA describes is fire and explosion.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-exposure-risks -->

**Q6.** When does EPA's Core topic list call for a self-contained breathing apparatus (SCBA) rather than the usual gloves and goggles?

A. In extreme cases, such as entering a space where a large release has displaced the air
B. On any job where the technician connects a manifold gauge set to a system that is running
C. When recovering refrigerant from a small appliance into a passive recovery bag or container
D. When the technician works outdoors on a rooftop unit on a hot, windless afternoon

### Answer key
**Q6: A** — Correct: EPA lists gloves and goggles as the basic protective equipment and an SCBA for extreme cases [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: B treats routine gauge work, which calls for gloves and goggles, as an extreme case; C names a low-release job that does not call for a breathing apparatus; D describes an open-air job where vapor does not build up to the levels that make an SCBA necessary.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-ppe -->

**Q7.** Under OSHA's general rule for personal protective equipment, who must assess the workplace for hazards and select the protective equipment workers will use?

A. Each worker, for the equipment that worker chooses to bring
B. The manufacturer of the refrigeration equipment being serviced
C. The certifying program that issued the technician's credential
D. The employer, who also trains workers to use the equipment

### Answer key
**Q7: D** — Correct: OSHA makes the employer assess the workplace, select the equipment, communicate the choice and ensure fit [VERIFY: cfr29_1910_132 ((d)(1))], and train each affected worker in its use [VERIFY: cfr29_1910_132 ((f)(1))]. Why not the others: A ignores that even worker-owned equipment remains the employer's responsibility to approve; B names a party that has no OSHA duty toward the service company's workers; C confuses the EPA certification exam with workplace safety rules.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-ppe -->

**Q8.** A technician who wears prescription glasses is about to recover liquid refrigerant. What does OSHA's eye-protection rule require of the eyewear?

A. Nothing more, because prescription glasses already shield the eyes from a spray
B. Tinted brazing goggles, because they block both light and liquid splashes
C. A full face shield worn in place of the prescription glasses during the job
D. Protection that includes the prescription or fits over the glasses undisturbed

### Answer key
**Q8: D** — Correct: a worker with prescription lenses must wear eye protection that incorporates the prescription or that fits over the glasses without disturbing either lens [VERIFY: cfr29_1910_133 ((a)(3))]. Why not the others: A treats ordinary glasses as safety eyewear, which the rule does not; B chooses a filter lens meant for brazing light rather than for a liquid hazard; C takes away the glasses the worker needs to see.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-ppe -->

**Q9.** At the start of a recovery job, a technician finds that one of her insulated gloves has split along a seam. What should she do?

A. Replace the glove before handling hoses, since damaged protective equipment may not be used
B. Finish this job with the glove, then replace it before the next recovery job begins
C. Keep the glove in use if the split is on the back of the hand, away from the fittings
D. Tape the split seam closed so that it keeps liquid out, then carry on with the job

### Answer key
**Q9: A** — Correct: OSHA does not allow defective or damaged protective equipment to be used [VERIFY: cfr29_1910_132 ((e))]. Why not the others: B puts off the replacement, so the damaged glove is still used for this job; C still uses the damaged glove and assumes she can predict where liquid will strike; D keeps damaged equipment in use with a field patch.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-ppe -->

### Practice set: cylinders and filling (Q10-Q20)

**Q10.** How is a refillable recovery cylinder marked so it can be told apart from a cylinder of new refrigerant?

A. A green body with a white top band
B. A solid yellow body and top
C. A gray body with a yellow top
D. A gray body with a red top

### Answer key
**Q10: C** — Correct: EPA's Core topics name the gray-and-yellow color code for reusable recovery cylinders [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A is not the recovery-cylinder code; B leaves out the gray body; D swaps the yellow top for a red one.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q11.** A technician runs out of recovery cylinders on a job and has an empty disposable cylinder from the new refrigerant used last week. What should he do?

A. Fill it with recovered refrigerant, stopping at no more than 80 percent of its capacity
B. Use it for recovered refrigerant once it has been pulled into a deep vacuum
C. Use it for recovered refrigerant of the same type it held when it was new
D. Leave it empty and get a refillable recovery cylinder for the recovered refrigerant

### Answer key
**Q11: D** — Correct: disposable cylinders are never refilled; recovered refrigerant goes into a reusable recovery cylinder [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A applies the fill limit for recovery cylinders to a cylinder that may not be refilled at all; B treats evacuation as if it made a single-use cylinder refillable; C assumes matching the refrigerant type makes refilling acceptable.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q12.** A technician is about to fill a refillable cylinder with recovered refrigerant that will later be shipped to a reclaimer. Which check does the DOT cylinder rule call for?

A. That the cylinder is painted to match the color of the refrigerant being recovered
B. That the cylinder is a DOT-specification cylinder not overdue for requalification
C. That the cylinder has been pressure tested with oxygen since its last trip out
D. That the cylinder was bought new within the last twelve months from a supplier

### Answer key
**Q12: B** — Correct: a filled cylinder offered for transport must be a DOT (or UN) specification cylinder, requalified as DOT prescribes [VERIFY: cfr49_173_301 ((a)(1))], and no one may fill a cylinder overdue for requalification and then ship it [VERIFY: cfr49_173_301 ((a)(6))]. Why not the others: A invents a color-per-refrigerant scheme in place of the gray-and-yellow recovery code; C uses oxygen, a gas that is never used to pressurize refrigerant equipment; D replaces the requalification schedule with an age limit that the rule does not set.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q13.** While setting up, you see that a recovery cylinder has a bulge near its base and scorch marks from a past fire. What is the right call?

A. Fill it only halfway so the damaged area carries less pressure
B. Take it out of service, since it may not be filled and shipped
C. Fill it as usual, as long as its requalification date is current
D. Fill it if it holds a nitrogen pressure test without dropping

### Answer key
**Q13: B** — Correct: DOT bars filling and shipping a cylinder that is bulged or shows fire or heat damage, among other defects [VERIFY: cfr49_173_301 ((a)(2))]. Why not the others: A still fills a cylinder the rule says may not be filled; C relies on the requalification date, but a bulged or fire-damaged cylinder is barred even when its date is current; D treats a field pressure check as clearance, but the bar applies whatever such a check shows, and repair and requalification follow DOT's own procedures [VERIFY: cfr49_173_301 ((a)(2))].

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q14.** Under 40 CFR 84.116, starting on what date must a used disposable cylinder that still holds an HFC heel, and will not be used again, be sent for heel removal before it is discarded?

A. January 1, 2018
B. January 1, 2025
C. January 1, 2026
D. January 1, 2028

### Answer key
**Q14: D** — Correct: the disposable-cylinder requirements in 84.116 apply as of January 1, 2028 [VERIFY: cfr40_84_116 ((a))]. Why not the others: A is the date non-exempt substitutes came under the 608 sales restriction [VERIFY: cfr40_82_154 ((c)(1))]; B is the compliance date of the 700-GWP limit for new residential and light commercial AC systems [VERIFY: hfc_tt_final_rule_fact_sheet_2026 (residential and light commercial AC)]; C is the date the 84.106 leak-repair rules for HFC appliances took effect [VERIFY: cfr40_84_106 ((a))].

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q15.** A certified technician wants to discard a used disposable HFC cylinder directly to a scrap metal recycler under 84.116 instead of sending it to a reclaimer. To what level must she evacuate the heel first?

A. 15 in Hg vacuum
B. 20 in Hg vacuum
C. 25 in Hg vacuum
D. 29 in Hg vacuum

### Answer key
**Q15: A** — Correct: the technician route requires the heel to be pulled down to 15 in Hg of vacuum before the cylinder is discarded [VERIFY: cfr40_84_116 ((e)(2))]. Why not the others: B is a level the rule does not use, deeper than the 15 in Hg it names; C borrows the number 25 from the low-pressure Table 1 level, which is in mm Hg absolute rather than inches of vacuum; D is close to a full vacuum, far deeper than the rule requires.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q16.** The same technician has evacuated the heel to the required level. What must she give the scrap metal recycler with the cylinder?

A. Nothing, since a cylinder evacuated by a certified technician has no paperwork
B. A copy of her wallet card, which the recycler keeps on file for as long as it operates
C. A signed statement certifying the evacuation, with her name, address and the date
D. A reclaimer's analysis report showing the heel met the Appendix A specifications

### Answer key
**Q16: C** — Correct: the technician provides a signed certification statement that the heel was evacuated to 15 in Hg, giving her name and address and the evacuation date [VERIFY: cfr40_84_116 ((e)(3)-(e)(4))], and the final processor keeps it for three years [VERIFY: cfr40_84_116 ((f))]. Why not the others: A drops the statement the rule requires; B substitutes a certification card for the evacuation statement; D asks for a purity analysis, which applies to reclaimed refrigerant, not to an emptied cylinder.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q17.** Which of these used containers is **NOT** covered by the 84.116 heel-removal requirements for disposable cylinders?

A. A small can holding 2 lb or less that qualifies for the 82.154 small-can exemption
B. A disposable 25-lb cylinder of R-410A emptied while charging a newly installed split system
C. A disposable 30-lb cylinder of R-134a emptied while servicing a reach-in cooler
D. A disposable cylinder of an HFC blend emptied during the repair of a supermarket rack

### Answer key
**Q17: A** — Correct: small cans of 2 lb or less that qualify for the exemption in 82.154 are not subject to the heel-removal requirements [VERIFY: cfr40_84_116 ((g))]. Why not the others: B is a disposable HFC cylinder used to install equipment and headed for disposal, which the rule covers; C is a disposable HFC cylinder used in servicing, also covered; D is a disposable cylinder of an HFC blend used in a repair, also covered.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-cylinder-types -->

**Q18.** A recovery cylinder would hold 50 lb of R-410A if it were filled completely with liquid at the present temperature. Applying the 80 percent guideline, what is the most R-410A it should receive?

A. 30 lb
B. 35 lb
C. 38 lb
D. 40 lb

### Answer key
**Q18: D** — Correct: EPA's test-topic guidance is to fill a recovery cylinder to no more than 80 percent, so 50 x 0.8 = 40 lb [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A stops at 60 percent, wasting a fifth of the usable capacity; B stops at 70 percent, a figure that is not the guideline; C is 76 percent, close to the limit but not what the 80 percent figure gives.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-eighty-percent -->

**Q19.** Why must a recovery cylinder never be filled with liquid much beyond 80 percent of its capacity?

A. The recovery machine needs the space to collect noncondensables for purging
B. Reclaimers will only weigh and accept cylinders that are filled to exactly 80 percent
C. Warming liquid expands, and a liquid-full cylinder can reach a dangerous pressure
D. The top 20 percent of the cylinder is reserved for the oil that separates out

### Answer key
**Q19: C** — Correct: EPA lists the risk of filling cylinders past 80 percent as a safety topic [VERIFY: epa608_test_topics (Core, Safety)], and DOT requires enough outage that a cylinder never becomes completely full of liquid at 131 °F [VERIFY: cfr49_173_301 ((a)(8))]. Why not the others: A names a recovery-machine function that is not why the cylinder keeps vapor space; B invents an acceptance rule for reclaimers; D confuses oil handling with the expansion space a cylinder needs.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-eighty-percent -->

**Q20.** A recovery cylinder is marked with an empty weight of 18 lb, and it may hold at most 40 lb of the refrigerant being recovered (net weight, not counting the cylinder). Partway through the job, the scale under the cylinder reads 46 lb. How much more refrigerant can go into the cylinder?

A. 6 lb
B. 12 lb
C. 22 lb
D. 28 lb

### Answer key
**Q20: B** — Correct: the cylinder holds 46 - 18 = 28 lb, so 40 - 28 = 12 lb of room remains, and DOT expects liquefied gas filling to be controlled by weight on an accurate scale [VERIFY: cfr49_173_304a ((c))]. Why not the others: A treats the 40-lb net figure as a gross weight and subtracts it from the scale reading; C subtracts the empty weight from the limit and ignores what is already inside; D is the refrigerant already in the cylinder, not the room left.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-eighty-percent -->

### Practice set: nitrogen, shipping and labels (Q21-Q25)

**Q21.** A technician has repaired a leak on a condensing unit and wants to pressurize it for a standing pressure test. Which gas setup is correct?

A. Oxygen from the brazing rig, since it is clean, dry and already on the truck
B. Compressed shop air, since it is cheap and the test is a short one
C. Dry nitrogen through a pressure regulator with a relief valve on the line
D. Acetylene from the brazing rig, since its odor makes any leak easy to find

### Answer key
**Q21: C** — Correct: leak testing uses nitrogen, not oxygen or compressed air, with a pressure regulator and relief valve [VERIFY: epa608_test_topics (Core, Safety)]. Why not the others: A puts oxygen into a circuit that holds oil, which EPA's topic list rules out; B adds oxygen and moisture through shop air, also ruled out; D pumps a flammable fuel gas into the system.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-nitrogen -->

**Q22.** What is the job of the relief valve in a nitrogen pressure-testing setup?

A. To open if the regulator fails, so the system is not overpressurized
B. To hold back moisture that the nitrogen picks up from inside the cylinder
C. To let the gauge read absolute pressure rather than gauge pressure
D. To mix a trace of refrigerant into the nitrogen for leak detection

### Answer key
**Q22: A** — Correct: EPA's topics pair a relief valve with the regulator on nitrogen [VERIFY: epa608_test_topics (Core, Safety)]; the regulator lowers cylinder pressure, and the relief valve protects the system if the regulator fails or is set too high. Why not the others: B describes a filter-drier function, not a relief valve; C confuses a safety device with how a gauge is scaled; D describes a test-gas mixture, which no relief valve creates.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-nitrogen -->

**Q23.** After a standing pressure test on a newly installed system that has never held refrigerant, the technician is ready to release the nitrogen alone. Which statement is correct?

A. It must be recovered into a recovery cylinder, like any gas taken from a system
B. It must go to a certified reclaimer, since it has been inside refrigerant piping
C. It may be released only after the amount is logged in the appliance's service records
D. It may be released, because nitrogen is exempt from the venting prohibition

### Answer key
**Q23: D** — Correct: nitrogen in any application is listed as exempt from the venting prohibition [VERIFY: cfr40_82_154 ((a)(1)(ii))]. Why not the others: A treats nitrogen as if it were a regulated refrigerant; B sends an exempt test gas for reclamation, which applies to refrigerant; C invents a recordkeeping step that the rule does not attach to releasing an exempt gas.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-nitrogen -->

**Q24.** A full recovery cylinder of R-410A is going to a reclaimer. Which labels does EPA's Core topic list expect on it?

A. The technician's certification number and the date the job was done
B. A label identifying the refrigerant and the DOT hazard class label
C. The equipment owner's name and the street address of the appliance site
D. The leak rate of the system and the date it was last inspected

### Answer key
**Q24: B** — Correct: EPA's shipping topic names the refrigerant identification and the DOT classification tag as the required cylinder labels [VERIFY: epa608_test_topics (Core, Shipping)]. Why not the others: A lists job details that do not identify the contents or the hazard; C belongs in disposal or service records, not on the cylinder label; D is leak-repair record information, not a shipping label.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-shipping-labels -->

**Q25.** A refrigerant's safety data sheet lists it in DOT hazard Division 2.2. Which label name does DOT's labeling table assign to that division?

A. FLAMMABLE GAS
B. POISON INHALATION HAZARD
C. NON-FLAMMABLE GAS
D. CORROSIVE

### Answer key
**Q25: C** — Correct: DOT's label table pairs Division 2.2 with the NON-FLAMMABLE GAS label [VERIFY: cfr49_172_400 ((b), Table 1)]. Why not the others: A is the label for Division 2.1; B is the label for materials poisonous by inhalation in Division 6.1, not for Division 2.2; D is the label for Class 8 materials, not for a compressed gas.

<!-- TAG: core | OUTLINE: C.7 | TEACH: ch07-shipping-labels -->
