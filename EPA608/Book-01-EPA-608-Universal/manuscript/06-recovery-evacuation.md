<!-- drafting-notes
Chapter 6, section core, 25 items, outline C.6 only (every heading carries C.6). Drafted 2026-11-12 per WRITER-BRIEF.md.
Sources (all tier 1, cached): 40 CFR 82.152 definitions (recover, recycle, reclaim, self-contained, system-dependent, major repair, pressure classes);
82.154(a), (b), (d) (venting, certified equipment, sale of used refrigerant); 82.156(a), (a)(1)-(3), (e), (g), (h) and Table 1;
82.158(a), (c), (d)(7) and Table 2; 82.164(a) reclaimer duties; 84.104(a) (sale of recovered HFC); Appendix A (AHRI 700-2016 basis);
Appendix B3 4.6 (clearing trapped refrigerant); EPA pages epa608_recover_recycle_reclaim, epa608_reclamation, epa608_recovery_equipment_cert,
epa608_service_practices, epa608_qa_certified; EPA Test Topics (topic statements only: mixing, speed factors, liquid first, chilling the
recovery vessel and heating the appliance, waiting for a pressure rise, dehydration evacuation).
No dehydration micron target is printed: no cached tier-1 text sets one (the Appendix B/C micron figures are equipment-test conditions,
not a service rule). Machine recovery rates in the Q17 stem are stated in the stem as a data-sheet example, not as a rule.
Figure F5 (f05-recovery-setup.svg) is drawn and placed in the recovery-equipment section.
Calculation items: Q17 (recovery time). Roles only; no fictional names. No leak-repair items (leak repair is Ch9 and Ch11).
-->

# Chapter 6: Recover, Recycle, Reclaim and Evacuation

Every refrigerant rule in Section 608 comes down to one habit: refrigerant leaves a system through a hose into a container, never into the air. This chapter covers that habit from start to finish. You will learn the three words the exam uses for handling used refrigerant (recover, recycle and reclaim) and where each kind of used refrigerant is allowed to go. You will also learn how certified recovery equipment is set up and kept clean between refrigerants, what makes a recovery job fast or slow, how far a system must be pulled down before you open it, and why you pull a deep vacuum on a system before you charge it.

Everything here is what the Core section expects a technician to know. The rules come from 40 CFR Part 82, Subpart F, and for HFCs also from 40 CFR Part 84, Subpart C. Check the current regulation and your certifying program for changes, and follow the equipment manufacturer's instructions on the job.

## The three Rs: recover, recycle, reclaim (C.6) {#ch06-three-rs}

The exam treats these three words as legal terms, and each one is defined in 40 CFR 82.152. They are not interchangeable.

**Recover.** Recovering simply means getting the refrigerant out of the appliance and into a cylinder or other container outside it, no matter what shape the refrigerant is in. No test and no cleaning are required. Wet, dirty or acidic refrigerant pumped into a recovery cylinder still counts as recovered. [VERIFY: cfr40_82_152 ("Recover")]

**Recycle.** To recycle refrigerant is to pull it out of an appliance and clean it so it can be used again in equipment that belongs to the same owner. The cleaning stops short of the full reclaim standard. Typical recycling runs the refrigerant through an oil separator and through filter-driers with replaceable cores, once or several times, to cut down moisture, acid and particles. [VERIFY: cfr40_82_152 ("Recycle")] The definition leaves out motor vehicle air conditioners (MVACs), which have their own rules under Subpart B.

**Reclaim.** To reclaim refrigerant is to reprocess recovered refrigerant until it meets every purity specification in Appendix A to Subpart F that applies to that refrigerant, and then to prove it with the laboratory analysis that Appendix A prescribes. [VERIFY: cfr40_82_152 ("Reclaim")] Appendix A is built on AHRI Standard 700-2016 (titled *Specifications for Refrigerants*). That is the standard the exam names for reclaimed refrigerant. [VERIFY: cfr40_82F_appendix_A (heading; Section 1 Purpose)] Its stated job is to judge refrigerant from any source, whether fresh from the factory, reclaimed or repackaged, before it goes into equipment.

A simple way to keep them apart:

| Word | What happens to the refrigerant | Proof of purity |
|---|---|---|
| Recover | Removed and stored in a container | None needed |
| Recycle | Removed and cleaned (oil separation, filter-driers) | None; it is not tested to the reclaim standard |
| Reclaim | Reprocessed to the Appendix A specifications | Laboratory analysis by the Appendix A methods |

Recovery is the step you take on almost every job. Recycling usually happens in the field with a recovery-recycling machine. Reclaiming happens at a certified reclaimer's plant with laboratory equipment.

## Where recovered refrigerant may go (C.6) {#ch06-where-it-goes}

Once refrigerant is in your cylinder, ownership decides where it can go next.

**Back into the same owner's equipment.** You may charge recovered refrigerant back into the system it came out of, or into a different system belonging to that same owner, with no recycling or reclaiming needed. The one exception is an MVAC or MVAC-like appliance. [VERIFY: cfr40_82_156 ((h))] EPA's reclamation page says the same thing in plain terms: recovered or recycled refrigerant may go back into systems of the same owner without being reclaimed. [VERIFY: epa608_reclamation (Refrigerant Reclamation Requirements)] So after you swap a failed condenser fan motor and the refrigerant is clean, the refrigerant you recovered from that unit can go back into it.

**To a new owner only after reclaim.** Used CFC or HCFC refrigerant, and any used non-exempt substitute, can be sold for refrigerant use only after a certified reclaimer (one certified under 40 CFR 82.164) has reclaimed it. The regulation lists a few narrow exceptions: refrigerant that stays inside an appliance sold with a fully assembled circuit, MVAC refrigerant recycled under Subpart B, and transfers inside one corporate family (a parent and its subsidiaries) or inside one federal agency. [VERIFY: cfr40_82_154 ((d))] A refrigerant cylinder from customer A therefore cannot be charged into customer B's system or sold to another contractor until it has been reclaimed. EPA's questions-and-answers page for certified technicians puts it bluntly: you cannot sell used refrigerant you recovered from customers' appliances until a certified reclaimer has reclaimed it. [VERIFY: epa608_qa_certified (Can I sell used refrigerant)]

**HFCs under the AIM Act.** 40 CFR 84.104(a) adds a parallel rule for HFCs (the "regulated substances" of the AIM Act). Recovered HFC refrigerant for stationary equipment may go to a new owner only if a certified reclaimer has reprocessed it to Appendix A and verified it, or if it is transferred solely so that it can be reclaimed or destroyed. [VERIFY: cfr40_84_104 ((a)(1), (a)(2))] Shipping a full recovery cylinder of R-410A to a reclaimer is allowed for that reason.

**How it gets to a reclaimer.** Contractors usually return recovered refrigerant to a consolidator (a refrigerant maker, a supplier or wholesaler, or a company in the refrigerant recovery business), which packages it for reclamation. Some send it straight to a certified reclaimer. [VERIFY: epa608_reclamation (Where to Return Used Refrigerant)] Depending on the refrigerant type and how contaminated it is, reclaimers and some distributors may pay for it. [VERIFY: epa608_qa_certified (Can I sell used refrigerant)] That is one practical reason to keep each refrigerant clean and separate.

**What a certified reclaimer must do.** A reclaimer that sells reclaimed refrigerant to new owners must reprocess it to the Appendix A specifications and check every batch with the Appendix A analysis. It may lose at most 1.5 percent of the refrigerant while reclaiming it, must dispose of process wastes lawfully, and must keep batch records and report to EPA. [VERIFY: cfr40_82_164 ((a)(1)-(5))] The owner or a responsible officer certifies to EPA that the business will meet those requirements. [VERIFY: cfr40_82_164 ((b))]

**Records when you recover for disposal.** Since January 1, 2018, a technician who recovers refrigerant for disposal from an appliance whose full charge is above 5 lb but below 50 lb keeps records for three years. For each disposed appliance you note your company's name, where the appliance was, the recovery date and the refrigerant type. You also total, by refrigerant, what you recovered from disposed appliances each month, and you log how much of each refrigerant you sent for reclamation or destruction, who received it and the date it went out. [VERIFY: cfr40_82_156 ((a)(3))] A residential split system headed for scrap is the classic example. [VERIFY: epa608_qa_certified (records am I required to keep)]

**Recovered does not mean "free to vent."** Once refrigerant has been recovered, knowingly releasing it is still a violation of the venting prohibition. [VERIFY: cfr40_82_154 ((a)(3))] Emptying a recovery cylinder to the air at the shop is the same violation as cutting a line on the roof.

## Certified recovery equipment (C.6) {#ch06-recovery-equipment}

Figure F5 shows a typical recovery setup; the section on recovery speed below explains why the liquid comes out first.

![Figure F5. A recovery setup: the system, a certified recovery machine and a recovery cylinder on a scale, recovering liquid first (solid hose) and then vapor (dashed hose).](../figures/src/f05-recovery-setup.svg "Figure F5"){width=6.5in}

*Figure: original illustration by the author.*

**It must be certified.** Whenever you service, repair or dispose of equipment that holds a CFC, an HCFC or a non-exempt substitute, the recovery or recycling machine you use must be certified under 40 CFR 82.158 for that refrigerant and that kind of appliance. [VERIFY: cfr40_82_154 ((b)(2))] No one may make or import recovery equipment unless it is certified. [VERIFY: cfr40_82_158 ((a))] Machines built or brought into the country from November 15, 1993 onward must be certified by a testing organization approved by EPA. [VERIFY: cfr40_82_158 ((d)(1)-(3))] Equipment made before that date counts as certified if it can reach the evacuation levels in Table 2 of 82.158. [VERIFY: cfr40_82_158 ((c))] EPA's approved testers are AHRI and UL, and a machine they certify wears a label stating that it meets EPA's minimum requirements for the kind of appliance it is built to serve. [VERIFY: epa608_recovery_equipment_cert (testing organizations: AHRI and UL)]

**What certification requires of the machine.** Among other things, every hose on a certified machine must end in low-loss fittings, which limit the refrigerant lost each time a hose is coupled or uncoupled. [VERIFY: cfr40_82_158 ((d)(7))] If the machine purges noncondensables, that purge may lose no more than 3 percent of the refrigerant the machine recycles, as measured in the certification test. [VERIFY: cfr40_82_158 ((d)(6))] Altering a certified design in ways that affect its performance voids the certification until the altered design passes testing again. [VERIFY: cfr40_82_158 ((b))]

**Use it the way the manufacturer says.** All recovery and recycling equipment must be used according to the manufacturer's directions, unless those directions conflict with Subpart F. [VERIFY: cfr40_82_156 ((g))] The rated evacuation level is only reached when the machine is set up and run as its instructions describe.

**Two kinds of recovery equipment.** A self-contained machine carries its own compressor and pulls refrigerant out without help from the appliance. A system-dependent device relies on parts of the appliance, such as its compressor, to push the refrigerant out. [VERIFY: cfr40_82_152 ("Self-contained recovery equipment"; "System-dependent recovery equipment")] You may not use a system-dependent device on an appliance holding more than 15 lb of refrigerant unless the device is a pump-out unit permanently fixed to that appliance. [VERIFY: cfr40_82_156 ((e))] Chapter 8 covers passive recovery on small appliances in detail.

## Keep refrigerants separate (C.6) {#ch06-no-mixing}

EPA's test topics list the need to avoid mixing refrigerants as a Core subject. [VERIFY: epa608_test_topics (Core, Recovery Techniques)] The reason is the reclaim standard. Appendix A sets purity limits refrigerant by refrigerant, including limits on "other volatile impurities" such as other refrigerants. [VERIFY: cfr40_82F_appendix_A (4.1.4; 5.2.3.1)] A cylinder holding two refrigerants is not either one of them. It cannot simply be cleaned to one refrigerant's specification and resold, so a reclaimer may refuse it or treat it as a far more expensive job. In a running system, a mixture also has a pressure-temperature behavior that matches no chart, which makes charging and diagnosis guesswork.

Three habits prevent mixing:

1. **One refrigerant per recovery cylinder.** Label every cylinder with what is in it. Never top off a cylinder of one refrigerant with another, even when there is room.
2. **Clear the machine and hoses between refrigerants.** A recovery machine holds a little refrigerant inside after a job, which the test standards call trapped refrigerant. When a machine is rated for several refrigerants, its maker has to supply a clearing method and instructions with it. [VERIFY: cfr40_82F_appendix_B3 (3.10; 4.6)] Follow that procedure, and change the filter-drier if the instructions call for it, before you move from an R-22 job to an R-410A job.
3. **Use dedicated or cleared hoses and gauges.** Residue in a manifold and hoses is enough to contaminate a small charge.

EPA's Type II topics also cover ways to limit cross-contamination when one recovery machine moves on to a different refrigerant, so expect this idea in more than one section of the exam. [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]

## What makes recovery fast or slow (C.6) {#ch06-recovery-speed}

EPA's Core topics name the main speed factors: the ambient temperature, the size of the recovery or recycling equipment, and the length and diameter of the hoses. [VERIFY: epa608_test_topics (Core, Recovery Techniques)] The Type II and Type III topics add that recovering liquid at the start speeds up the job, and the Type II topics add chilling the recovery vessel and heating the appliance or vessel you are emptying. [VERIFY: epa608_test_topics (Type 2 and Type 3, Recovery Techniques)] All of these make sense once you see recovery as moving mass through a hose.

- **Liquid first.** A pound of liquid takes up far less space than a pound of vapor, so a liquid line moves many more pounds per minute than a vapor line. Recovering liquid at the start removes most of the charge quickly; what is left boils off as vapor and comes out more slowly. Many machines have a separate liquid rate and vapor rate on their data sheets for this reason.
- **Pressure difference.** Refrigerant flows from higher pressure to lower pressure. Warming the appliance or vessel you are emptying raises its pressure, and chilling the recovery cylinder lowers the pressure inside it, so both widen the difference that pushes refrigerant across. On a cold day an outdoor unit sits at a lower pressure, which is why recovery from it takes longer.
- **Hoses.** Every foot of hose and every narrow passage resists flow. Short hoses with a large inside diameter are faster than long, skinny ones. Removing restrictions in the path, such as valve cores in access fittings when your tools allow it, also helps.
- **Machine size.** A larger recovery machine moves refrigerant faster than a smaller one.

**Wait for a pressure rise.** When the system reaches the required recovery vacuum, isolate it and wait a few minutes. If the pressure climbs, refrigerant is still boiling out, either liquid trapped somewhere in the system or refrigerant dissolved in the oil. Resume recovery and check again. [VERIFY: epa608_test_topics (Type 2 and Type 3, Recovery Techniques)]

**A worked time estimate.** Rates differ from machine to machine, so always use the numbers on your machine's data sheet. Suppose a data sheet gives 4 lb per minute for liquid and 0.5 lb per minute for vapor, and 20 lb of a 24-lb charge can be pushed out as liquid. The liquid takes 20 / 4 = 5 minutes. The remaining 4 lb as vapor takes 4 / 0.5 = 8 minutes. That is 13 minutes in all, against 24 / 0.5 = 48 minutes if the whole charge came out as vapor.

## Evacuation levels before you open a system (C.6) {#ch06-evacuation-levels}

Before you open an appliance (other than a small appliance, an MVAC or an MVAC-like appliance) for service, or dispose of it, you must evacuate the refrigerant, including all of the liquid, to the level in Table 1 of 40 CFR 82.156, using certified recovery or recycling equipment. You may evacuate the whole appliance or only the part you will work on, if its refrigerant can be isolated in a system receiver. Before you open it, you must verify that the required level has been reached. [VERIFY: cfr40_82_156 ((a))]

Table 1 reads in inches of mercury (in Hg) of vacuum, counted down from a standard atmosphere of 29.9 in Hg, except for low-pressure appliances, which use millimeters of mercury absolute. The required level depends on the appliance's pressure class, on whether its full charge is under or at least 200 lb, and on whether your recovery equipment was built before November 15, 1993 or from that date on. The book's layout of Table 1 follows. [VERIFY: cfr40_82_156 ((a) Table 1)]

| Appliance (or isolated component) | Recovery equipment made before Nov 15, 1993 | Recovery equipment made on or after Nov 15, 1993 |
|---|---|---|
| Very high-pressure, any charge | 0 in Hg | 0 in Hg |
| High-pressure, under 200 lb | 0 in Hg | 0 in Hg |
| High-pressure, 200 lb or more | 4 in Hg | 10 in Hg |
| Medium-pressure, under 200 lb | 4 in Hg | 10 in Hg |
| Medium-pressure, 200 lb or more | 4 in Hg | 15 in Hg |
| Low-pressure, any charge | 25 mm Hg absolute | 25 mm Hg absolute |

The pressure class comes from the refrigerant. 40 CFR 82.152 lists R-12, R-134a and R-500 among its medium-pressure examples, R-22, R-410A and R-407C among its high-pressure examples, and R-11, R-123 and R-245fa among its low-pressure examples. [VERIFY: cfr40_82_152 ("Medium-pressure appliance"; "High-pressure appliance"; "Low-pressure appliance")] A "major" repair is one that removes the compressor, condenser, evaporator or an auxiliary heat-exchange coil, or that uncovers over 4 square inches of flow area for longer than 15 minutes. [VERIFY: cfr40_82_152 ("Major maintenance, service, or repair")]

**When Table 1 does not apply.** The regulation allows three departures:

- **Repairs that are not major**, when the appliance will not be evacuated to the atmosphere afterward: bring a medium-pressure, high-pressure or very high-pressure appliance down to 0 psig or lower before you open it, or raise a low-pressure appliance to 0 psig at most. [VERIFY: cfr40_82_156 ((a)(1)(i)-(ii))] "Evacuated to the atmosphere" is the regulation's own phrase; EPA's service-practices page states the same condition as a technician who will not be evacuating the equipment to the environment once the repair is complete. [VERIFY: epa608_service_practices (Repairs that are Not Major and Are Not Followed by Evacuation)]
- **Oil changes:** bring the appliance to 5 psig or lower (by evacuating or pressurizing) before opening it, or first move the oil into a system receiver and bring that receiver to 5 psig or lower. [VERIFY: cfr40_82_156 ((a)(1)(iii))] Oil holds dissolved refrigerant, which is why the rule lowers the pressure before the oil comes out. [VERIFY: epa608_service_practices (Changing Refrigerant Oil)]
- **Leaks that make Table 1 unreachable**, or that would badly contaminate the refrigerant being recovered: isolate the leaking parts from the non-leaking parts wherever possible, take the non-leaking parts to Table 1, and take the leaking parts to the lowest level you can reach without substantially contaminating the refrigerant. That level may not be above 0 psig. [VERIFY: cfr40_82_156 ((a)(2))]

Small appliances follow their own recovery percentages (Chapter 8). Type II and Type III apply Table 1 in depth (Chapters 10 and 11).

## Dehydration: evacuating before you charge (C.6) {#ch06-dehydration}

Recovery evacuation and dehydration evacuation use the same word for two different jobs. Recovery evacuation removes refrigerant before you open a system, and it is done with certified recovery equipment so the refrigerant ends up in a cylinder. Dehydration evacuation happens at the end of service, after the system is closed up: you pull a deep vacuum to get rid of the air and moisture that got in while the system was open. EPA lists this end-of-service evacuation as a Core topic. [VERIFY: epa608_test_topics (Core, Dehydration Evacuation)]

**Why air and moisture must come out.** Air is a noncondensable gas: it does not condense in the condenser, so it takes up space there and raises head pressure. Moisture can freeze at the metering device, and together with refrigerant and oil it can form acids that damage the compressor and the oil. Recycling equipment exists partly to strip out moisture and acid, which shows how harmful they are in a system. [VERIFY: cfr40_82_152 ("Recycle")]

**Use the right machine for each job.** A vacuum pump discharges whatever it pulls straight to the open air. Connect it only after the refrigerant has been recovered to the required level, never to remove refrigerant. Pumping refrigerant out through a vacuum pump is a knowing release, and recovery must be done with certified recovery equipment. [VERIFY: cfr40_82_154 ((a)(1); (b)(2))]

**How deep and how long.** The Section 608 rules do not set a dehydration vacuum level. Pull the vacuum to the level and hold time the equipment manufacturer specifies, and measure it with a gauge that reads deep vacuum accurately. A vacuum that will not hold, with the pressure creeping back up after the pump is valved off, points to a leak or to moisture still boiling off inside.

### Practice set: the three Rs and where refrigerant goes (Q1-Q9)

**Q1.** A technician connects a recovery machine to a walk-in cooler and pumps the refrigerant into a recovery cylinder. Nothing is filtered or tested along the way. Which term describes what the technician did?

A. Reclaimed the refrigerant
B. Recovered the refrigerant
C. Recycled the refrigerant
D. Retrofitted the walk-in cooler

### Answer key
**Q1: B** — Correct: recovering means taking refrigerant out of an appliance, whatever its condition, and holding it in an outside container, with no test or cleaning required [VERIFY: cfr40_82_152 ("Recover")]. Why not the others: A requires reprocessing to the Appendix A specifications and laboratory verification, which did not happen; C requires cleaning the refrigerant for reuse, and nothing was filtered; D describes converting equipment to a different refrigerant, not removing a charge.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-three-rs -->

**Q2.** A technician removes the charge from a rooftop unit, runs it through the oil separator and replaceable-core filter-driers on a recovery-recycling machine, and charges it into a second rooftop unit owned by the same building owner. No laboratory analysis is done. Which term fits this handling?

A. Reclaiming, because it was cleaned before reuse
B. Recovering, because it moved to another unit
C. Venting, because it left its original unit
D. Recycling, because it was cleaned in the field

### Answer key
**Q2: D** — Correct: recycling is pulling refrigerant out and cleaning it in the field, typically with oil separation and filter-driers, for reuse in the same owner's equipment, short of the reclaim standard and its laboratory proof [VERIFY: cfr40_82_152 ("Recycle")]. Why not the others: A ignores that reclaim requires the Appendix A specifications plus the prescribed laboratory analysis; B names only the first step and misses the cleaning the technician performed; C confuses moving refrigerant between closed systems with a release to the atmosphere.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-three-rs -->

**Q3.** What separates reclaimed refrigerant from recycled refrigerant?

A. It meets the Appendix A specifications, proven by laboratory analysis
B. It has been passed through field filter-driers on a recycling machine twice
C. It may go back solely into equipment of the owner it came from
D. It has been kept in a gray recovery cylinder with a yellow top ever since

### Answer key
**Q3: A** — Correct: reclaiming means reprocessing to every applicable Appendix A specification and verifying it with the Appendix A analytical method [VERIFY: cfr40_82_152 ("Reclaim")]. Why not the others: B describes field recycling, which never meets the reclaim standard however many passes it takes; C states the limit on recycled refrigerant, while reclaimed refrigerant may be sold to new owners; D names a cylinder color, which says nothing about the purity of what is inside.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-three-rs -->

**Q4.** The purity limits that reclaimed refrigerant must meet are in Appendix A of Subpart F. Which industry standard is that appendix built on?

A. ASHRAE's mechanical refrigeration safety standard
B. AHRI's test protocol for recovery machines
C. AHRI's Specifications for Refrigerants standard
D. ASHRAE's refrigerant safety classification standard

### Answer key
**Q4: C** — Correct: Appendix A states that it rests on AHRI Standard 700-2016, the standard titled Specifications for Refrigerants [VERIFY: cfr40_82F_appendix_A (heading)]. Why not the others: A is ASHRAE Standard 15, which covers system safety rather than refrigerant purity; B is the AHRI 740 test protocol behind the Appendix B recovery-equipment standards; D is ASHRAE Standard 34, which classifies refrigerants instead of setting purity limits.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-three-rs -->

**Q5.** A technician recovers the R-410A charge from a building owner's split system to replace a leaking evaporator coil. The refrigerant is clean. After the repair, which statement about charging the recovered refrigerant back into the same system is correct?

A. It must first be reprocessed by a certified reclaimer
B. It may go back in without being recycled or reclaimed
C. It must first be cleaned through recycling filter-driers
D. It must be sent for destruction and replaced with new

### Answer key
**Q5: B** — Correct: refrigerant can go back into the appliance it came from, or into another appliance of the same owner, with no recycling or reclaiming (MVACs excepted) [VERIFY: cfr40_82_156 ((h))]. Why not the others: A applies the reclaim condition that governs sales to a new owner, not a return to the same system; C adds a cleaning step the rule does not require for the same owner's equipment; D invents a ban on reuse, when the rule expressly permits it.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-where-it-goes -->

**Q6.** A contractor has three recovery cylinders of used R-22 collected from several customers' systems. Another contractor offers to buy them. Under 40 CFR 82.154(d), when may the R-22 be sold for use as a refrigerant?

A. Once it has been recycled on a field machine
B. Once the buyer shows a Type II or Universal card
C. Once each cylinder carries DOT hazard labels
D. Once an EPA-certified reclaimer has reclaimed it

### Answer key
**Q6: D** — Correct: used class I or class II refrigerant may be sold for refrigerant use only after a reclaimer certified under 82.164 has reclaimed it, apart from narrow exceptions that do not fit here [VERIFY: cfr40_82_154 ((d))]. Why not the others: A treats field recycling as reclaim, which it is not; B confuses the sales restriction on who may buy refrigerant with the rule on used refrigerant; C deals with shipping labels, which do not make used refrigerant fit for sale.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-where-it-goes -->

**Q7.** A technician fills a recovery cylinder with R-410A, an HFC, recovered from several customers' systems and ships it to a refrigerant recovery company that will forward it to a certified reclaimer. Which statement about this transfer is correct under 40 CFR 84.104(a)?

A. It is prohibited, since recovered HFCs may not change owners
B. It is allowed, since the transfer is solely for reclamation
C. It is allowed once the R-410A is first run through a recycler
D. It is allowed if the R-410A came from a single appliance

### Answer key
**Q7: B** — Correct: recovered HFC refrigerant may go to a new owner if it has been reclaimed and verified, or if the transfer is solely so that it can be reclaimed or destroyed [VERIFY: cfr40_84_104 ((a)(2))]. Why not the others: A overstates the rule, which allows transfers for reclamation or destruction; C makes field recycling a condition, which the rule does not contain and which would not make the HFC saleable anyway; D invents a single-source limit that appears nowhere in the rule.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-where-it-goes -->

**Q8.** Under 40 CFR 82.164, what is the largest share of the refrigerant that a certified reclaimer may lose while reclaiming it for resale?

A. 1.5 percent
B. 3 percent
C. 5 percent
D. 10 percent

### Answer key
**Q8: A** — Correct: a certified reclaimer may let at most 1.5 percent of the refrigerant escape while reclaiming it [VERIFY: cfr40_82_164 ((a)(3))]. Why not the others: B is the noncondensables-purge limit for certified recovery-recycling equipment under 82.158, not a reclaimer limit; C is not a figure in the reclaimer rule; D is the comfort-cooling leak-rate threshold from the leak-repair rules, a different subject entirely.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-where-it-goes -->

**Q9.** A homeowner's split-system heat pump with a 12-lb full charge is being scrapped, and a technician pulls the refrigerant out before it goes. For how long must the technician keep the disposal recovery records?

A. 1 year
B. 2 years
C. 3 years
D. 5 years

### Answer key
**Q9: C** — Correct: technicians who recover refrigerant for disposal from appliances whose full charge is above 5 lb and below 50 lb keep those records for three years [VERIFY: cfr40_82_156 ((a)(3))]. Why not the others: A is only a third of the three-year period the rule sets; B stops a full year short of the rule; D is two years longer than the period the rule sets for these records.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-where-it-goes -->

### Practice set: recovery equipment and keeping refrigerants separate (Q10-Q15)

**Q10.** A shop manager is buying a used recovery machine and wants to confirm it is certified for the work the shop does. What should the manager look for on the machine?

A. A wholesaler's sticker listing the refrigerants it handles
B. An EPA regional office stamp with an inspection date
C. A technician's Section 608 card number on the panel
D. An AHRI or UL certification label for its appliance type

### Answer key
**Q10: D** — Correct: EPA approved AHRI and UL to certify recovery and recycling equipment, and certified equipment carries a label saying it meets EPA's minimum requirements for its category of appliance [VERIFY: epa608_recovery_equipment_cert (testing organizations: AHRI and UL)]. Why not the others: A is a seller's marking with no testing behind it; B describes an EPA inspection of machines that the rule does not provide for, since approved testing organizations do the certifying; C ties the machine to a person's credential, which certifies the technician, not the equipment.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-equipment -->

**Q11.** Which feature does 40 CFR 82.158 require on the hoses of certified recovery and recycling equipment?

A. Low-loss fittings at each hose end
B. A moisture sight glass at each end
C. A different color for each refrigerant
D. A relief valve on each hose

### Answer key
**Q11: A** — Correct: certified recovery and recycling equipment must have low-loss fittings on all hoses, which limit the refrigerant lost when hoses are connected and disconnected [VERIFY: cfr40_82_158 ((d)(7))]. Why not the others: B confuses a moisture indicator, one way a machine may signal a filter change, with a hose requirement; C names a shop habit that the certification rule does not require; D puts a relief device on each hose, which the rule does not call for.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-equipment -->

**Q12.** A technician plans to empty a 40-lb packaged unit with a system-dependent recovery device that relies on the unit's own compressor. The device is not permanently attached to the unit. May the technician use it?

A. Yes, provided the unit's compressor still operates
B. No, because the unit holds more than 15 lb of refrigerant
C. Yes, if the refrigerant goes back into the same unit afterward
D. No, because system-dependent devices are limited to small appliances

### Answer key
**Q12: B** — Correct: a system-dependent device is barred from any appliance whose full charge exceeds 15 lb, unless it is a pump-out unit permanently fixed to that appliance [VERIFY: cfr40_82_156 ((e))]. Why not the others: A treats a working compressor as an exception, but the limit depends on the charge size; C borrows the rule that lets refrigerant return to the same appliance without reclaim, which says nothing about which recovery device may be used; D overstates the limit, since the cut-off is a full charge above 15 lb rather than the small-appliance class, so a larger appliance holding 15 lb or less may still use one.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-equipment -->

**Q13.** Why does the exam stress keeping two refrigerants out of the same recovery cylinder?

A. A mixture voids the recovery machine's certification for the refrigerants it is rated for
B. A mixture becomes flammable, even if both started as class A1
C. A mixture meets no single refrigerant's purity limits, so it is hard to reclaim
D. A mixed cylinder counts as a release under the venting prohibition, even when sealed

### Answer key
**Q13: C** — Correct: Appendix A sets purity limits for each refrigerant, including limits on other refrigerants as impurities, so a mixed cylinder cannot just be reprocessed to one refrigerant's specification and resold [VERIFY: cfr40_82F_appendix_A (4.1.4)]. Why not the others: A confuses the refrigerant with the machine, whose certification is lost only when its design is altered in ways that affect performance; B invents a fire hazard, when the problem the exam stresses is purity; D misreads the venting prohibition, which covers refrigerant released to the environment, not refrigerant held in a closed cylinder.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-no-mixing -->

**Q14.** A technician finishes recovering R-22 and must next recover R-410A with the same multi-refrigerant recovery machine. What is the right step before the second job?

A. Start the R-410A job at once, since machines hold no refrigerant after a job
B. Clear the machine by its maker's procedure and use an R-410A cylinder
C. Run the machine with its hoses open to air until it empties
D. Recover into the R-22 cylinder, since both go to a reclaimer

### Answer key
**Q14: B** — Correct: a machine rated for more than one refrigerant comes with the manufacturer's method for clearing the refrigerant trapped inside it, and each refrigerant goes into its own cylinder [VERIFY: cfr40_82F_appendix_B3 (3.10; 4.6)]. Why not the others: A ignores the trapped refrigerant that every machine holds after a job; C releases refrigerant to the air, which the venting prohibition forbids; D mixes two refrigerants in one cylinder, which spoils both for reclaim.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-no-mixing -->

**Q15.** A technician has a recovery cylinder half full of R-404A and now needs to recover R-134a from a different job. The cylinder has room for the R-134a charge. What should the technician do?

A. Use a separate, labeled recovery cylinder for the R-134a
B. Add it, since the total stays under the fill limit
C. Add it, since both are HFCs going to one reclaimer
D. Vent the R-404A so the cylinder can hold the R-134a

### Answer key
**Q15: A** — Correct: avoiding mixed refrigerants is a Core recovery practice, so each refrigerant goes into its own labeled cylinder [VERIFY: epa608_test_topics (Core, Recovery Techniques)]. Why not the others: B treats the fill limit as the only concern and still mixes two refrigerants; C assumes two different HFCs can be combined, but each must meet its own purity specification; D releases recovered refrigerant, a violation of the venting prohibition.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-no-mixing -->

### Practice set: recovery speed and evacuation (Q16-Q25)

**Q16.** Why does starting a recovery job by removing liquid shorten the job?

A. Liquid carries the noncondensables, so removing it cleans the system
B. Liquid is colder, so it keeps the recovery machine's motor cool
C. Removing liquid lowers the oil level, which raises the vapor rate
D. Liquid is denser, so more pounds move through the hose per minute

### Answer key
**Q16: D** — Correct: EPA's topics state that recovering liquid at the start speeds the process, because liquid is much denser than vapor and moves more pounds through the same hose each minute [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A confuses noncondensable gases, which collect as vapor in the high side, with the liquid charge; B names a side effect that has nothing to do with how fast the charge leaves; C invents a link between the oil level and the vapor recovery rate.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-speed -->

**Q17.** A recovery machine's data sheet lists 3 lb per minute for liquid and 1 lb per minute for vapor. A system holds 30 lb, and 24 lb of it can be removed as liquid before the rest must come out as vapor. Using those rates, how long will the recovery take?

A. 8 minutes
B. 10 minutes
C. 14 minutes
D. 30 minutes

### Answer key
**Q17: C** — Correct: the liquid takes 24 / 3 = 8 minutes, the vapor left is 30 - 24 = 6 lb and takes 6 / 1 = 6 minutes, so 8 + 6 = 14 minutes; the stem gives the rates, and recovering liquid first is the EPA-listed way to speed the job [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A counts only the liquid time and forgets the 6 lb of vapor; B runs the whole charge at the liquid rate, 30 / 3 = 10, though vapor moves more slowly; D runs the whole charge at the vapor rate, 30 / 1 = 30, as if no liquid were recovered first.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-speed -->

**Q18.** A technician wants to speed up recovery from a rooftop unit. Which change helps?

A. Adding hose length so the machine sits farther away
B. Using short hoses with a larger inside diameter
C. Warming the recovery cylinder with a heat blanket
D. Recovering the vapor first and the liquid last

### Answer key
**Q18: B** — Correct: hose length and diameter are among the factors EPA lists as affecting recovery speed, and shorter, wider hoses resist flow less [VERIFY: epa608_test_topics (Core, Recovery Techniques)]. Why not the others: A adds resistance, which slows the flow; C raises the pressure in the cylinder, which narrows the pressure difference that drives recovery; D reverses the liquid-first practice and leaves the fastest part of the job for last.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-speed -->

**Q19.** On a cold morning, recovery from an outdoor condensing unit is running slowly. Which pair of steps widens the pressure difference that moves refrigerant into the recovery cylinder?

A. Warm the recovery cylinder and cool the condensing unit
B. Chill both the recovery cylinder and the condensing unit
C. Warm both the recovery cylinder and the condensing unit
D. Chill the recovery cylinder and warm the condensing unit

### Answer key
**Q19: D** — Correct: EPA lists chilling the recovery vessel and heating the appliance being emptied as ways to speed recovery, because the first lowers the receiving pressure and the second raises the sending pressure [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A does the reverse of both steps and shrinks the pressure difference; B lowers the unit's pressure as well as the cylinder's, so the gain from chilling the cylinder is lost; C raises the cylinder's pressure as well as the unit's, so the gain from warming the unit is lost.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-speed -->

**Q20.** A technician reaches the required recovery vacuum on a system, isolates it and waits. Over a few minutes the pressure climbs. What does the rise most likely mean?

A. The hose fittings on the machine are starting to leak
B. The system has reached its required level and can now be opened
C. Refrigerant is still boiling out of trapped liquid or the oil
D. Air is leaking in through the cylinder's relief valve

### Answer key
**Q20: C** — Correct: EPA's topics teach waiting a few minutes after reaching the recovery vacuum, because a pressure rise shows refrigerant is still in the system as liquid or in the oil [VERIFY: epa608_test_topics (Type 2, Recovery Techniques)]. Why not the others: A blames hose fittings, which are isolated from the system once it is valved off; B ignores the rise, when the regulation requires the level to be verified before opening; D points to the cylinder, which is not connected to the isolated system.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-recovery-speed -->

**Q21.** A technician will replace the compressor on an R-134a chiller with a full charge of 300 lb, using recovery equipment made in 2021. R-134a is a medium-pressure refrigerant. To what level must the chiller be evacuated before it is opened?

A. 4 in Hg vacuum
B. 10 in Hg vacuum
C. 15 in Hg vacuum
D. 25 in Hg vacuum

### Answer key
**Q21: C** — Correct: Table 1 requires 15 in Hg vacuum for a medium-pressure appliance with 200 lb or more when the recovery equipment was made on or after November 15, 1993 [VERIFY: cfr40_82_156 ((a) Table 1)]. Why not the others: A is the level when the recovery equipment was made before November 15, 1993; B is the level for a medium-pressure appliance under 200 lb, or a high-pressure one of 200 lb or more; D borrows the number from the low-pressure level, which is 25 mm Hg absolute, not inches of vacuum.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-evacuation-levels -->

**Q22.** A technician will replace a leaking service valve core on an R-410A (high-pressure) system. The repair is not major, and no evacuation to the atmosphere will follow it, so the regulation's exception for repairs that are not major applies. To what pressure must the system be brought before it is opened?

A. No higher than 0 psig
B. No higher than 5 psig
C. No higher than 10 psig
D. No higher than 15 psig

### Answer key
**Q22: A** — Correct: for a repair that is not major and is not followed by evacuation to the atmosphere, a high-pressure system must be brought down to 0 psig or lower before it is opened [VERIFY: cfr40_82_156 ((a)(1)(i))]. Why not the others: B is the limit for oil changes, a separate exception; C is above any level the rule allows for opening this system; D is even further above the allowed level and would release more refrigerant.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-evacuation-levels -->

**Q23.** Leaks in part of an appliance make it impossible to reach the Table 1 level without pulling in air and contaminating the refrigerant. The leaking components can be isolated from the sound ones. Which approach does the regulation require?

A. Isolate the leaking parts and open them at whatever pressure they still hold
B. Vent the leaking parts, then take the sound parts down to the Table 1 level
C. Take every part down to Table 1, even if air ruins the recovered refrigerant
D. Take the sound parts to Table 1 and the leaking parts to 0 psig or lower

### Answer key
**Q23: D** — Correct: the technician isolates leaking from non-leaking components where possible, evacuates the non-leaking ones to Table 1, and takes the leaking ones to the lowest level reachable without substantial contamination, never above 0 psig [VERIFY: cfr40_82_156 ((a)(2))]. Why not the others: A isolates correctly but skips evacuating the leaking parts, which the leak exception still requires down to 0 psig at most; B releases refrigerant, which the venting prohibition forbids; C ignores the exception, which exists so recovered refrigerant is not badly contaminated.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-evacuation-levels -->

**Q24.** A technician has replaced a filter-drier, closed the system and pressure-tested it. Why should the system be evacuated before it is charged?

A. To remove air and moisture that got in while it was open
B. To recover the last of the old refrigerant for the venting rule
C. To cool the compressor windings before the charge goes in
D. To draw fresh oil from the sump into the evaporator

### Answer key
**Q24: A** — Correct: EPA lists evacuating a system at the end of service to remove air and moisture as a Core topic [VERIFY: epa608_test_topics (Core, Dehydration Evacuation)]. Why not the others: B describes recovery evacuation, which happens before the system is opened, not after it is closed; C invents a cooling purpose a vacuum does not serve; D describes moving oil, which a vacuum is not meant to do.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-dehydration -->

**Q25.** A technician arrives at a job with only a vacuum pump and needs to open a refrigerated display case that still holds its charge. What is the correct course?

A. Pull the charge out with the pump, then dehydrate as usual
B. Use the pump if the case holds less than 15 lb of refrigerant
C. Recover all of the charge with certified recovery equipment first
D. Use the pump if its exhaust is piped outdoors, away from people

### Answer key
**Q25: C** — Correct: refrigerant must be removed with recovery equipment certified under 82.158, and pumping it through a vacuum pump that exhausts to the air is a knowing release [VERIFY: cfr40_82_154 ((a)(1); (b)(2))]. Why not the others: A vents the charge through the pump exhaust; B confuses the 15-lb limit on system-dependent recovery equipment with permission to use a vacuum pump; D still releases the refrigerant, just outdoors instead of indoors.

<!-- TAG: core | OUTLINE: C.6 | TEACH: ch06-dehydration -->
