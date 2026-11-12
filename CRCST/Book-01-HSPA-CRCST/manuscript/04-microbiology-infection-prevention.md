<!-- drafting-notes
Chapter 4, section s2, 42 items, outline 2.I (2.I.A-2.I.F); figure F2 (chain of infection, placement comment only).
Drafted 2026-11-03 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New source this chapter (tools/refcache/_pending/04-microbiology-infection-prevention.json): cdc_cjd_infection_control (CDC CJD infection-control page, dated Jan. 21, 2026).
CJD reprocessing temperatures, soak times and chemical strengths are NOT printed: the chapter teaches the principles and defers to the facility's written prion protocol.
Eyewash reach distance and flush time come only from OSHA's glutaraldehyde best-practices guide (osha.gov) and are printed hedged.
Calculation items: Q18, Q19 (OSHA record retention) and Q32 (bleach dilution, CDC values). No fictional names; roles only.
-->

# Chapter 4: Microbiology, Infection Prevention and Decon Safety

Everything that comes back to the decontamination area arrives carrying whatever it touched: blood, tissue, body fluids and the organisms in them. The technician at the sink is the first person who has to treat every one of those items as a hazard, and the last line of defense before a dirty instrument becomes a danger to the next patient. This chapter covers the microbiology behind that job and the safety rules that let you do it without getting hurt.

What follows is the exam knowledge a central service technician needs. Your department's exposure control plan, its written policies, each manufacturer's instructions for use (IFU) and the standards your facility follows govern real practice.

## Microorganisms and how hard they are to kill (2.I.B) {#ch04-microbes}

**The organisms you deal with.** Microorganisms are organisms you can only see under magnification. In sterile processing, the ones that matter are bacteria, viruses, fungi and protozoa such as coccidia. Bacteria come in two forms. A *vegetative* bacterium is the active, growing cell. Some bacteria can also form a *spore* (endospore), a dormant shell with a tough coat that survives conditions that kill the growing cell. That is why OSHA's definition of "sterilize" means destroying all microbial life, specifically including the resistant bacterial endospores. [VERIFY: osha_29cfr1910_1030 ((b) Sterilize)]

**A ladder of resistance.** Microbes differ a great deal in how well they stand up to germicides and sterilizing processes. CDC ranks them, from hardest to kill to easiest: [VERIFY: cdc_ds_efficacy_factors (Innate Resistance of Microorganisms)] [VERIFY: cdc_ds_resistance (Figure 1)]

| Rank | Group | Example organisms |
|---|---|---|
| 1 (hardest) | Prions | the agent of Creutzfeldt-Jakob disease (CJD) |
| 2 | Bacterial spores | spores of *Bacillus* and *Clostridium* species |
| 3 | Coccidia | *Cryptosporidium* |
| 4 | Mycobacteria | *Mycobacterium tuberculosis* |
| 5 | Nonlipid or small viruses | poliovirus, coxsackievirus |
| 6 | Fungi | *Aspergillus*, *Candida* |
| 7 | Vegetative bacteria | *Staphylococcus*, *Pseudomonas* |
| 8 (easiest) | Lipid or medium-size viruses | herpes viruses, HIV |

The structure of the organism explains most of the ranking. A spore's coat and cortex keep chemicals out, mycobacteria have a waxy cell wall, and gram-negative bacteria have an outer membrane that slows uptake. [VERIFY: cdc_ds_efficacy_factors (Innate Resistance of Microorganisms)] HIV and the herpes viruses, wrapped in a fragile lipid envelope, sit at the bottom, which surprises many new technicians.

**Why the toughest organism sets the rules.** A process has to be strong enough for the most resistant population that could be on the item. If spores might be present, the time and conditions must be enough to destroy spores, and everything easier to kill is destroyed along the way. [VERIFY: cdc_ds_efficacy_factors (most resistant microbial subpopulation)] That principle is why sterilization is judged by spore kill and why prions, which sit above spores, need special handling.

## The chain of infection in sterile processing (2.I.B) {#ch04-chain}

Public health teaching describes infection as a chain of linked steps. An agent leaves the place where it lives, travels by some route, gets into a new person and causes infection if that person cannot fight it off. [VERIFY: cdc_chain_of_infection (Section 10: Chain of Infection)] Break any link and the chain fails. Six links are commonly taught:

1. **Infectious agent:** the organism that causes disease, such as a bacterium, virus or fungus.
2. **Reservoir:** the natural home in which the agent survives and grows in number. Living hosts, both human and animal, can serve, and so can soil, water and other parts of the surroundings. [VERIFY: cdc_chain_of_infection (Reservoir)] In a department, standing water in a sink or a wet, poorly dried device can act as one.
3. **Portal of exit:** how the agent leaves its host, such as blood leaving through a wound or organisms leaving the respiratory tract. [VERIFY: cdc_chain_of_infection (Portal of exit)]
4. **Mode of transmission:** how the agent gets from one place to the next. *Direct* routes are contact and droplet spray over a few feet. *Indirect* routes are airborne particles, vectors such as insects, and *vehicles*: food, water, blood products and *fomites*, the inanimate objects that carry organisms. CDC's own fomite examples include bedding and surgical scalpels. [VERIFY: cdc_chain_of_infection (Modes of transmission)] Airborne *droplet nuclei* are dried particles smaller than 5 microns that can stay in the air for long periods. [VERIFY: cdc_chain_of_infection (Airborne transmission)]
5. **Portal of entry:** where the agent gets into the next host, such as a needlestick, a cut, or the moist linings of the eyes, nose and mouth. [VERIFY: cdc_chain_of_infection (Portal of entry)]
6. **Susceptible host:** a person who cannot resist the agent. Immunity, including the specific immunity a vaccine produces, lowers susceptibility. [VERIFY: cdc_chain_of_infection (Host)]

Figure F2 shows the six links as a loop, with one way sterile processing breaks each link.

![Figure F2. The six links of the chain of infection, each paired with a sterile processing practice that breaks it.](../figures/src/f02-chain-of-infection.svg "Figure F2"){width=6.5in}

*Figure: original illustration by the author.*

**Where sterile processing breaks the chain.** Most of the department's work attacks the agent and the vehicle at once: a reusable instrument used on one patient is a fomite until it is cleaned and then disinfected or sterilized. PPE and covered cuts protect your own portals of entry, the same way a mask and gloves protect a clinician and patient from each other. [VERIFY: cdc_chain_of_infection (protect portals of entry)] Prompt cleaning and thorough drying remove reservoirs. Hepatitis B vaccination, offered to workers with occupational exposure, lowers the chance that you are a susceptible host.

## Bioburden, biofilm and cross-contamination (2.I.B) {#ch04-biofilm}

**Bioburden.** Bioburden is the number of organisms on an item. The more organisms present, the longer a germicide must work to kill the whole population. CDC cites Spaulding's demonstration that under identical conditions 10 spores took 30 minutes to kill while 100,000 spores took 3 hours. [VERIFY: cdc_ds_efficacy_factors (Number and Location of Microorganisms)] Careful cleaning cuts the load, which widens the margin of safety and shortens the exposure needed. Clumped cells, crevices, hinges and lumens all make the job harder, which is why multipart devices are taken apart.

**Organic and inorganic soil.** Blood, serum, pus and lubricants interfere with germicides in two ways: they react with the chemical and use it up, and they shield organisms as a physical barrier. Chlorine and iodine products are especially prone to the first problem. Salt crystals can also enclose organisms and protect them during sterilization. [VERIFY: cdc_ds_efficacy_factors (Organic and Inorganic Matter)]

**Dried soil.** CDC advises cleaning devices promptly after use, at the point of use when possible, because soil that dries or bakes on is harder to remove and makes the later disinfection or sterilization less effective or even ineffective. [VERIFY: cdc_ds_summary_recommendations (clean as soon as practical after use)]

**Biofilm.** A biofilm is a mass of microorganisms and the material they secrete, stuck tightly to a surface and hard to remove. [VERIFY: cdc_ds_glossary (Biofilm)] Organisms inside a biofilm can resist antimicrobials as much as 1,000 times better than the same organisms floating free. [VERIFY: cdc_ds_efficacy_factors (Biofilms)] Biofilms have been found in endoscopes, catheters, dialysis systems and water lines, and CDC notes that no product is EPA-registered or FDA-cleared specifically to remove them. Heat can penetrate biofilm, blood and tissue better than liquid chemicals can. [VERIFY: cdc_ds_other_sterilization_methods (Heat can penetrate barriers, such as biofilm)] The practical defense is prevention: keep soil moist until cleaning, clean and flush lumens promptly as the IFU directs, and dry items fully.

**Cross-contamination.** Cross-contamination is the transfer of organisms from a dirty item or area to a clean one. Hands, gloves, carts, tools, aerosols and splashes all carry it. The department fights it with layout and habits: a physical barrier separates decontamination from clean areas, airflow is designed to keep contaminants inside decontamination, and work moves in one direction from dirty to clean. [VERIFY: cdc_ds_sterilizing_practices (Physical Facilities)] Habits matter as much as walls. Soiled gloves never touch phones, keyboards, door handles or clean supplies, and PPE stays in the decontamination area.

## Prions and Creutzfeldt-Jakob disease (2.I.B) {#ch04-prions}

**What prions are.** Prions are transmissible agents made of an abnormally folded form of a normal cell protein. They cause neurodegenerative diseases, including Creutzfeldt-Jakob disease (CJD) in humans, and they are extremely resistant to standard sterilization and disinfection. [VERIFY: cdc_ds_glossary (Prions)]

**Standard processing works for everything else.** CDC says the usual cleaning, disinfection and sterilization methods are enough for devices soiled by patients carrying bloodborne or emerging pathogens; prions are the one exception. [VERIFY: cdc_ds_summary_recommendations (9.a, with the exception of prions)] A tray from a patient with hepatitis B or HIV gets the same validated process as any other tray.

**Why CJD gets special handling.** CJD has been spread through medical care, including by contaminated neurosurgical instruments, although CDC reports no such instrument transmission since decontamination procedures improved in 1976. [VERIFY: cdc_cjd_infection_control (What to know)] CDC groups tissues by infectivity:

- **High-infectivity tissue:** the eyes, the brain and the spinal cord.
- **Low-infectivity tissue:** placenta, spleen, lymph nodes, lungs, liver, kidneys and cerebrospinal fluid. [VERIFY: cdc_cjd_infection_control (High- and low-infectivity tissue examples)]

Key points a technician is expected to know:

- Instruments should be kept moist during the procedure (immersed in water or a disinfectant solution), not left to air-dry. [VERIFY: cdc_cjd_infection_control (Do not let instruments air dry)]
- When a neurosurgery patient has not yet been diagnosed, CDC says to handle the instruments the same way as for a suspect or confirmed case until a different diagnosis is made. [VERIFY: cdc_cjd_infection_control (Reprocessing instruments used in patients without known CJD)]
- The special protocols combine a chemical soak and an extended steam cycle, followed by washer cleaning and routine sterilization. Disposable items that touched potentially infected tissue are incinerated. [VERIFY: cdc_cjd_infection_control (Chemical and autoclave sterilization; Incinerate all disposable instruments)]

The protocol your facility uses is a written policy chosen with infection prevention, and some chemicals in it can damage instruments. Your job is to recognize a CJD alert, keep the set separate, notify the lead or supervisor, and follow the written protocol and the device IFU step by step. You never improvise a prion cycle and never decide on your own that a set is routine.

### Practice set: microbes, the chain of infection and prions (Q1-Q13)

**Q1.** According to CDC's ranking, which group is the most resistant to chemical germicides and sterilization processes?

A. Bacterial endospores
B. Mycobacteria such as the TB organism
C. Prions
D. Small nonlipid viruses

### Answer key
**Q1: C** — Correct: CDC places prions at the top of its resistance ranking, one step above spores. [VERIFY: cdc_ds_resistance (Figure 1)] Why not the others: A is second on the list, the hardest group after prions; B ranks below both spores and coccidia; D ranks fifth, just below the mycobacteria.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-microbes -->

**Q2.** A new technician asks whether HIV on a used instrument is harder to kill than the organism that causes tuberculosis. Based on CDC's resistance ranking, which answer is accurate?

A. HIV is harder to kill, because viruses have no cell wall for a germicide to attack.
B. They rank the same, because both are treated as dangerous bloodborne threats.
C. HIV is easier to kill; lipid viruses sit near the bottom of the ranking.
D. HIV is harder to kill, because it is far smaller than any bacterium.

### Answer key
**Q2: C** — Correct: lipid or medium-size viruses such as HIV are among the easiest organisms to inactivate, while mycobacteria rank much higher. [VERIFY: cdc_ds_efficacy_factors (Innate Resistance of Microorganisms)] Why not the others: A gets it backward, since the lipid envelope makes HIV fragile and the waxy wall of mycobacteria is what resists; B confuses how a germ spreads with how hard it is to kill; D uses size, which is not what the ranking turns on; mycobacteria rank higher because of their waxy wall.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-microbes -->

**Q3.** Sterilization processes are judged by whether they kill bacterial spores rather than vegetative bacteria such as *Staphylococcus*. Why?

A. The most resistant organisms likely present set the conditions a process needs.
B. Vegetative bacteria are not able to cause infection in surgical patients.
C. Spores are the most common organisms found on used surgical instruments.
D. Vegetative bacteria are removed by cleaning, so they do not reach the sterilizer.

### Answer key
**Q3: A** — Correct: the most resistant population present controls the time and conditions needed, and a process that kills spores also kills everything ranked below them. [VERIFY: cdc_ds_efficacy_factors (most resistant microbial subpopulation)] Why not the others: B is false, since vegetative bacteria still cause infection and are simply easier to kill; C confuses resistance with how common an organism is; D assumes cleaning removes every vegetative cell, when cleaning lowers the load but does not destroy all of it.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-microbes -->

**Q4.** In the chain of infection, a contaminated reusable instrument that could carry organisms from one patient to the next is acting as part of which link?

A. Portal of entry, as the doorway into the next patient
B. Reservoir, as the natural home where the agent multiplies
C. Portal of exit, as the way out of the source person
D. Mode of transmission, as an inanimate vehicle

### Answer key
**Q4: D** — Correct: an object that carries organisms between people is a fomite, a vehicle within the mode-of-transmission link, and CDC names surgical scalpels among its fomites. [VERIFY: cdc_chain_of_infection (Vehicles)] Why not the others: A describes the patient's own route in, such as a surgical wound; B is the place an agent normally lives and grows, which a sterilized instrument is not; C is the route out of the source person, such as blood leaving a wound.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-chain -->

**Q5.** A technician has a fresh paper cut on one finger before a shift at the decontamination sink. Covering the cut with a bandage and wearing intact gloves interrupts the chain of infection mainly at which link?

A. Reservoir
B. Portal of exit
C. Infectious agent
D. Portal of entry

### Answer key
**Q5: D** — Correct: a cut is a way into the body, and a barrier over it blocks that portal of entry, the same job CDC assigns to gloves and masks worn in care. [VERIFY: cdc_chain_of_infection (protect portals of entry)] Why not the others: A names the place organisms live and grow, which the bandage does not change; B is the route out of an infected source, not into the worker; C is the organism itself, which a bandage does not destroy.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-chain -->

**Q6.** Water left standing overnight in a sink trap, where bacteria grow and multiply, best fits which link of the chain of infection?

A. Portal of entry
B. Reservoir
C. Susceptible host
D. Portal of exit

### Answer key
**Q6: B** — Correct: the reservoir is the agent's natural home, where it survives and increases, and environmental water qualifies. [VERIFY: cdc_chain_of_infection (Environmental reservoirs)] Why not the others: A is the doorway into a new person's body; C is the person who cannot resist the agent; D is how the agent gets out of an infected host.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-chain -->

### Practice set: bioburden, biofilm and cross-contamination (Q7-Q10)

**Q7.** While cleaning a lumened device, a technician notices a slick film lining the channel that does not rinse away with a plain water flush. What is it most likely, and why does it matter?

A. Biofilm; microbes inside it resist germicides far better than free-floating cells.
B. Detergent residue; it becomes harmless once the item is dried, inspected and packaged.
C. Mineral scale; it changes how the device looks but not how it is processed.
D. Lubricant film; it helps the sterilant spread evenly through the channel.

### Answer key
**Q7: A** — Correct: a tightly attached film that resists removal is biofilm, and organisms in it can tolerate antimicrobials up to 1,000 times better than free-floating cells. [VERIFY: cdc_ds_efficacy_factors (Biofilms)] Why not the others: B assumes residue is harmless, yet any film that resists flushing can shield organisms from the process; C ignores that inorganic deposits can protect organisms during sterilization; D gets the effect backward, since lubricants are organic soil that interferes with germicides.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-biofilm -->

**Q8.** Why does thorough cleaning before disinfection or sterilization add to the margin of safety?

A. Cleaning replaces the need for an indicator inside each package.
B. Cleaning raises the temperature the sterilizer can reach in the chamber.
C. Fewer organisms on the item means the process can kill the whole load faster.
D. Cleaning converts bacterial spores into vegetative cells that are easier to kill.

### Answer key
**Q8: C** — Correct: the larger the microbial load, the longer a germicide needs, so cutting the load through cleaning widens the margin of safety and shortens the exposure needed. [VERIFY: cdc_ds_efficacy_factors (Number and Location of Microorganisms)] Why not the others: A confuses cleaning with monitoring, which still has to be done; B has no basis, because cleaning does not change sterilizer temperature; D invents a conversion, since cleaning removes spores rather than changing them.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-biofilm -->

**Q9.** A tray from a late case sat in the OR overnight with no point-of-use treatment, and the blood on it has dried. What is the main processing concern?

A. Dried blood can no longer carry organisms, so the tray is safer to handle.
B. Dried soil resists removal and can leave the later steps less effective.
C. Dried soil changes how the instruments look but not how well they are processed.
D. Drying lowers the bioburden, because organisms die as the blood dries out.

### Answer key
**Q9: B** — Correct: CDC explains that dried or baked soil is harder to remove and makes disinfection or sterilization less effective or ineffective. [VERIFY: cdc_ds_summary_recommendations (clean as soon as practical after use)] Why not the others: A assumes drying kills organisms, and the tray is still handled as contaminated; C treats a safety problem as cosmetic; D is unsupported, since dried soil also shields organisms that survive in it.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-biofilm -->

**Q10.** A technician at the decontamination sink, still wearing soiled gloves, walks over to answer the department phone. What risk does this create?

A. Cross-contamination of a clean surface others touch with bare hands
B. An exposure incident that must be written up under the OSHA standard
C. Biofilm forming on the glove surface during the walk to the phone
D. Loss of the decontamination room's negative air pressure

### Answer key
**Q10: A** — Correct: carrying soil from a dirty area to a clean, shared surface is cross-contamination, which the dirty-to-clean layout and glove habits are meant to stop. [VERIFY: cdc_ds_sterilizing_practices (Physical Facilities)] Why not the others: B requires contact with eyes, mouth, mucous membranes, non-intact skin or a puncture, none of which happened; C misdescribes biofilm, which builds up on surfaces over time; D confuses room airflow with what a person touches.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-biofilm -->

**Q11.** Instruments from a brain biopsy arrive in decontamination with a note that CJD has not been ruled out for the patient. What should the technician do?

A. Process them as a routine set, since CJD is rare.
B. Let them air-dry first so the dried soil is easier to brush off later.
C. Run them through a standard steam cycle twice in a row.
D. Handle them as suspect CJD under the facility's written protocol.

### Answer key
**Q11: D** — Correct: CDC advises reprocessing neurosurgical instruments as suspect CJD until another diagnosis rules it out, and the facility's written prion protocol directs each step. [VERIFY: cdc_cjd_infection_control (Reprocessing instruments used in patients without known CJD)] Why not the others: A ignores the alert and brain tissue's high infectivity; B is the opposite of CDC's advice to keep these instruments moist; C invents a cycle, since a repeated routine cycle is not the special protocol.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-prions -->

**Q12.** Contact with which tissue places an instrument in CDC's high-infectivity group for CJD?

A. Cerebrospinal fluid
B. Kidney
C. Eye
D. Lymph node

### Answer key
**Q12: C** — Correct: CDC lists brain, spinal cord and eyes as high-infectivity tissue. [VERIFY: cdc_cjd_infection_control (High- and low-infectivity tissue examples)] Why not the others: A is on CDC's low-infectivity list even though it bathes the brain; B is a low-infectivity organ; D is also a low-infectivity tissue.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-prions -->

**Q13.** A tray arrives from a case on a patient with confirmed hepatitis B. According to CDC, how should the instruments be processed?

A. With the same validated cleaning and sterilization used for other instruments
B. Under the facility's prion protocol, since hepatitis B is carried in blood
C. By discarding them, since bloodborne viruses survive routine steam sterilization
D. By soaking them in undiluted bleach before any other cleaning step

### Answer key
**Q13: A** — Correct: CDC states that standard procedures are adequate for instruments contaminated by patients with bloodborne pathogens, with prions as the only exception. [VERIFY: cdc_ds_summary_recommendations (9.a, with the exception of prions)] Why not the others: B applies the prion protocol to a virus that does not need it; C is false, since routine sterilization destroys bloodborne viruses; D adds a corrosive step that the IFU and policy do not call for.

<!-- TAG: s2 | OUTLINE: 2.I.B | TEACH: ch04-prions -->

## The OSHA bloodborne pathogens standard (2.I.A) {#ch04-bbp}

**What it covers.** The federal rule for bloodborne pathogens, 29 CFR 1910.1030, reaches any worker whose job could expose them to blood or to other potentially infectious materials (OPIM). [VERIFY: osha_29cfr1910_1030 ((a) Scope and Application)] Bloodborne pathogens are disease-causing organisms carried in human blood, such as the hepatitis B virus (HBV) and HIV, the human immunodeficiency virus. [VERIFY: osha_29cfr1910_1030 ((b) Bloodborne Pathogens)] Hepatitis C virus (HCV) is another. [VERIFY: osha_factsheet_exposure_incidents (HBV, HCV, HIV)] Decontamination technicians are squarely inside the standard.

**What counts as OPIM.** Besides blood itself, OPIM covers fluid from joints (synovial), from around the brain and spine (cerebrospinal), from the chest (pleural), around the heart (pericardial), from the abdomen (peritoneal) and around a fetus (amniotic); semen and vaginal secretions; dental-procedure saliva; a fluid of any kind once blood shows in it; and any fluid whose type can't be determined. Human tissues and organs that have not been fixed are included too. [VERIFY: osha_29cfr1910_1030 ((b) Other Potentially Infectious Materials)] Sweat, tears and urine are left off unless they visibly contain blood.

**Universal and standard precautions.** Under universal precautions, all human blood and the listed fluids are treated as if they were known to be infectious. [VERIFY: osha_29cfr1910_1030 ((b) Universal Precautions)] CDC's standard precautions apply the same mind-set to all patient care, including the proper handling, cleaning and disinfection of patient-care equipment and instruments. [VERIFY: cdc_standard_precautions (Recommendation details)]

**The exposure control plan.** Each employer with exposed workers keeps a written exposure control plan that employees can see. OSHA wants it looked over and brought up to date at least once a year, and again whenever job tasks, procedures or positions change. [VERIFY: osha_29cfr1910_1030 ((c)(1)(iv) reviewed and updated at least annually)]

**Controls come before PPE.** The standard relies on engineering controls (devices that isolate or remove the hazard, such as sharps containers and safer sharps) and work practice controls (changes in how a task is done). PPE is added where exposure remains after those controls. [VERIFY: osha_29cfr1910_1030 ((d)(2)(i) Engineering and work practice controls)] For decontamination, two work-practice rules stand out:

- Never set up reusable-sharps handling so that someone has to put a hand into the container holding them. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(E) reach by hand)] Use a basket or tray you can lift out, or tongs or forceps.
- Where exposure is reasonably likely, there is no eating, drinking, smoking, putting on makeup or lip balm, or handling of contact lenses. [VERIFY: osha_29cfr1910_1030 ((d)(2)(ix) Eating, drinking)] After gloves or other PPE come off, hands are washed right away or as soon as feasible. [VERIFY: osha_29cfr1910_1030 ((d)(2)(v) wash their hands)]

**Labels.** Containers of regulated waste and containers used to store or transport blood or OPIM carry the biohazard warning label. The label is fluorescent orange or orange-red, its lettering and symbol printed in a contrasting color. Red bags and red containers are an accepted substitute. [VERIFY: osha_29cfr1910_1030 ((g)(1)(i) Labels)]

**Training and records.** Exposed workers are trained at no cost, during working hours, when first assigned to tasks with exposure and at least annually after that. [VERIFY: osha_29cfr1910_1030 ((g)(2) Information and Training)] The standard sets two retention periods that the exam likes to pair:

- **Training records:** kept for 3 years from the date of the training. [VERIFY: osha_29cfr1910_1030 ((h)(2)(ii) maintained for 3 years)]
- **Medical records:** kept through the worker's whole tenure and then 30 years beyond it. [VERIFY: osha_29cfr1910_1030 ((h)(1)(iv) duration of employment plus 30 years)]

Worked example: a training session held in 2025 is kept until at least 2025 + 3 = 2028. A worker employed for 12 years has a medical record kept at least 12 + 30 = 42 years from the hire date.

## Exposure incidents and hepatitis B vaccination (2.I.A) {#ch04-exposure}

**What an exposure incident is.** An exposure incident happens when blood or OPIM, during your work, reaches your eye, mouth or another mucous membrane, gets onto broken skin, or enters through a puncture. [VERIFY: osha_29cfr1910_1030 ((b) Exposure Incident)] *Parenteral* means piercing the skin or mucous membranes, as with a needlestick, cut, bite or abrasion. [VERIFY: osha_29cfr1910_1030 ((b) Parenteral)] Blood on intact skin or on the outside of your PPE is not an exposure incident; blood splashed into an unprotected eye is.

**What to do right away.** NIOSH lists the first steps: clean a needlestick, cut or puncture with soap and water; rinse splashes on the nose, mouth or skin with plain water; flush the eyes with saline, clean water or a sterile irrigant; and tell your supervisor. [VERIFY: cdc_niosh_bloodborne_risk (Wash needlestick or sharp punctures)] Report immediately, because early reporting lets the employer start medical evaluation without delay. [VERIFY: osha_factsheet_exposure_incidents (Reporting an Exposure Incident)]

**What the employer does.** After a report, the employer arranges, right away and free of charge, a confidential medical evaluation with follow-up care. [VERIFY: osha_29cfr1910_1030 ((f)(3) Post-exposure Evaluation and Follow-up)] The worker receives the evaluating clinician's written opinion no later than 15 days after the evaluation is complete. [VERIFY: osha_factsheet_exposure_incidents (Written Opinion, within 15 days)] Percutaneous injuries from contaminated sharps are entered in a sharps injury log that protects the worker's identity. [VERIFY: osha_29cfr1910_1030 ((h)(5) Sharps injury log)]

**Hepatitis B vaccination.** Every worker with occupational exposure is offered the hepatitis B vaccine free of charge, within 10 working days after first starting the exposed job, once the required training is done. Exceptions are a worker who has already completed the series, is shown to be immune, or cannot take the vaccine for medical reasons. [VERIFY: osha_29cfr1910_1030 ((f)(2)(i) within 10 working days)] A worker who says no signs the declination statement in the standard's Appendix A. A worker who says no but changes their mind while still covered by the standard is offered the vaccine at that point. [VERIFY: osha_29cfr1910_1030 ((f)(2)(iii)-(iv) declines)]

### Practice set: OSHA rules, exposures and vaccination (Q14-Q23)

**Q14.** Under the OSHA bloodborne pathogens standard, which fluid counts as other potentially infectious material even when no blood is visible in it?

A. Sweat
B. Tears
C. Synovial fluid
D. Urine

### Answer key
**Q14: C** — Correct: synovial fluid, the fluid inside joints, is named in the standard's OPIM definition whether or not blood is visible. [VERIFY: osha_29cfr1910_1030 ((b) Other Potentially Infectious Materials)] Why not the others: A appears in the definition only when visibly bloody; B is likewise covered only when blood is visible; D is not listed unless blood is visible in it.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-bbp -->

**Q15.** How often does OSHA require the written exposure control plan to be looked over and brought up to date?

A. Every year at minimum, plus when tasks or positions change
B. Only when an OSHA inspector asks to see the plan
C. Every five years, on the plan's anniversary date
D. Once, when the plan is first written and approved

### Answer key
**Q15: A** — Correct: the plan gets a fresh review at least once a year, plus an update whenever new or changed tasks, procedures or positions affect exposure. [VERIFY: osha_29cfr1910_1030 ((c)(1)(iv) reviewed and updated at least annually)] Why not the others: B ties the review to inspections, which the standard does not do; C stretches the interval far past the annual rule; D treats a living plan as a one-time document.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-bbp -->

**Q16.** A basin holding used reusable sharps sits in the decontamination sink. What does the OSHA standard require about retrieving them?

A. Sharps must be handled so no one reaches into the basin by hand.
B. Workers may reach in by hand if they wear two pairs of exam gloves.
C. Workers may reach in by hand once the basin has been fully drained.
D. Each sharp is recapped or sheathed before it goes into the basin.

### Answer key
**Q16: A** — Correct: OSHA forbids storing or processing contaminated reusable sharps in a way that forces a worker's hand into their container. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(E) reach by hand)] Why not the others: B trusts thin gloves that a sharp can still pierce; C removes the water but not the hidden sharps; D adds handling of each sharp, which raises rather than lowers the risk of a stick.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-bbp -->

**Q17.** Instead of attaching a biohazard label, what else does the OSHA standard accept on a regulated-waste container?

A. A plain bag marked with the department's name
B. A red bag or red container
C. A clear bag, so the contents can be seen
D. A yellow bag with a handwritten warning note

### Answer key
**Q17: B** — Correct: the standard lets a red bag or red container take the place of the biohazard label. [VERIFY: osha_29cfr1910_1030 ((g)(1)(i)(E) Red bags or red containers)] Why not the others: A carries no hazard warning at all; C is not a substitute the standard names; D uses a color and a handwritten note the standard does not accept in place of the label.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-bbp -->

**Q18.** A technician completed the department's annual bloodborne pathogens training in 2026. Under the OSHA standard, the record of that session must be kept until at least which year?

A. 2027
B. 2029
C. 2031
D. 2056

### Answer key
**Q18: B** — Correct: training records are kept for 3 years from the training date, so 2026 + 3 = 2029. [VERIFY: osha_29cfr1910_1030 ((h)(2)(ii) maintained for 3 years)] Why not the others: A keeps the record only until the next annual session; C applies a five-year period the standard does not set; D borrows the 30-year rule that belongs to medical records.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-bbp -->

**Q19.** A technician worked in decontamination for 8 years and then left the hospital. Counting from her first day of work, for at least how many years must the employer keep her bloodborne pathogens medical record?

A. 30 years
B. 33 years
C. 38 years
D. 41 years

### Answer key
**Q19: C** — Correct: the medical record is held for the length of employment plus 30 more years, so 8 + 30 = 38 years from her first day. [VERIFY: osha_29cfr1910_1030 ((h)(1)(iv) duration of employment plus 30 years)] Why not the others: A counts the 30 years but leaves out her 8 years of employment; B adds the 3-year training-record period instead of her employment; D adds the 3-year training period on top of the correct answer.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-bbp -->

**Q20.** Which of these events counts as an exposure incident for OSHA purposes?

A. Blood on a gloved hand while scrubbing a tray
B. A splash of blood-tinged water into an unprotected eye
C. Blood soaking into the outside of a fluid-resistant gown
D. Blood on the intact skin of the forearm, washed off at once

### Answer key
**Q20: B** — Correct: an eye splash qualifies, because the OSHA definition includes on-the-job contact of blood or OPIM with eyes, mouth, mucous membranes or broken skin, or through a puncture. [VERIFY: osha_29cfr1910_1030 ((b) Exposure Incident)] Why not the others: A is blood on PPE that did its job; C is also contact with the barrier, not the body; D is contact with intact skin, which the definition does not include.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-exposure -->

**Q21.** A technician is newly assigned to decontamination. Under the OSHA standard, how soon must the hepatitis B vaccine be offered to her?

A. 10 working days
B. 15 working days
C. 30 working days
D. 45 working days

### Answer key
**Q21: A** — Correct: the free vaccine must be offered no later than 10 working days into the exposed job, after training. [VERIFY: osha_29cfr1910_1030 ((f)(2)(i) within 10 working days)] Why not the others: B mixes in the 15-day deadline for the written opinion after an exposure; C allows a delay the standard does not; D is longer still.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-exposure -->

**Q22.** A newly hired decontamination technician declines the hepatitis B vaccine and signs the declination. Six months later she changes her mind. What does the OSHA standard require?

A. She pays for the vaccine herself, because she declined the first offer.
B. She waits until her next annual training before she can request it.
C. The employer offers her the vaccine when she asks for it.
D. She is no longer eligible, because her declination is on file.

### Answer key
**Q22: C** — Correct: a covered worker who first says no and later says yes is offered the vaccine then, at no cost. [VERIFY: osha_29cfr1910_1030 ((f)(2)(iii)-(iv) declines)] Why not the others: A forgets that the employer covers the vaccine's cost; B invents a waiting period; D treats the signed declination as permanent, which it is not.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-exposure -->

**Q23.** While scrubbing a tray, a technician is stuck through her glove by a contaminated reusable sharp. What should she do first?

A. Clean the puncture with soap and water and notify the supervisor at once.
B. Finish cleaning the tray and report the injury at the end of the shift.
C. Squeeze the wound hard and pour disinfectant over the skin.
D. Swap in new gloves and carry on if the skin looks unbroken.

### Answer key
**Q23: A** — Correct: NIOSH lists washing a needlestick or puncture with soap and water and reporting the incident to a supervisor, and early reporting starts the medical evaluation. [VERIFY: cdc_niosh_bloodborne_risk (Wash needlestick or sharp punctures)] Why not the others: B delays the report and the evaluation that depends on it; C replaces the listed first aid with steps NIOSH does not list; D skips both first aid and reporting after a known stick.

<!-- TAG: s2 | OUTLINE: 2.I.A | TEACH: ch04-exposure -->

## Personal protective equipment for decontamination (2.I.F) {#ch04-ppe}

**Who provides it.** Wherever a job carries occupational exposure, the employer supplies PPE free of charge. PPE counts as appropriate only if it keeps blood or OPIM from passing through to your clothes, skin, eyes or mouth under normal use. [VERIFY: osha_29cfr1910_1030 ((d)(3)(i) Provision)] Ordinary uniforms and scrubs are not PPE.

**What to wear in decontamination.** CDC describes the decontamination set: rubber or plastic gloves of the household-cleaning kind for handling and cleaning contaminated items, and a face mask, eye protection such as goggles or a full-length face shield, and an appropriate gown whenever blood or contaminated fluids may splash, as during manual cleaning. [VERIFY: cdc_ds_sterilizing_practices (household-cleaning-type rubber or plastic gloves)] FDA's reprocessing guidance gives the same kind of gear as examples of what reprocessing staff may wear: eye goggles and full-length face shields, sturdy utility gloves, and fluid-resistant coverings with sleeves. [VERIFY: fda_reprocessing_guidance_pdf (heavy-duty utility gloves)] OSHA adds the detail for the face: a mask plus eye protection (goggles, or glasses fitted with solid side shields), or else a face shield long enough to reach the chin, whenever splashes, spray or spatter can reach the eyes, nose or mouth. Caps or hoods and shoe covers or boots are worn when gross contamination is reasonably anticipated. [VERIFY: osha_29cfr1910_1030 ((d)(3)(x)-(xii) Masks, Eye Protection, and Face Shields)] Ordinary eyeglasses with open sides do not meet that description. Check the SDS for any chemical you use, because Section 8 names the glove material and eye protection that chemical needs.

**Putting PPE on.** CDC's donning order is: [VERIFY: cdc_ppe_sequence (Sequence for putting on PPE)]

1. Gown, wrapped fully around you, reaching your knees and covering your arms down to the wrists, tied at the waist and at the back of the neck.
2. Mask or respirator, fitted at the nose bridge and snug below the chin.
3. Goggles or face shield.
4. Gloves, pulled over the cuffs of the gown.

**Taking PPE off.** CDC gives two acceptable removal sequences. In the first, gloves come off first, then goggles or face shield, then gown, then the mask or respirator. In the second, gown and gloves come off together, rolled inside out, then goggles or face shield, then the mask or respirator. In both, the mask or respirator comes off last, handled only by its ties or elastic, and hand hygiene follows immediately after all PPE is off, or between steps if hands become contaminated. [VERIFY: cdc_ppe_sequence (How to safely remove PPE, Examples 1 and 2)] Reusable goggles or face shields go to the designated receptacle for reprocessing; single-use items go in the waste container.

**When to change and how to dispose.** OSHA's rules on frequency are short and strict: [VERIFY: osha_29cfr1910_1030 ((d)(3)(vi)-(ix) PPE removal and gloves)]

- If blood or OPIM soaks through a garment, take it off right away, or as soon as you safely can.
- Take off all PPE before you step out of the work area, and drop it in the container or spot set aside for laundering, decontamination or disposal.
- Change disposable gloves promptly once they are soiled, torn or punctured. They are not washed for reuse.
- Utility gloves can be decontaminated and worn again only while intact. Gloves that crack, peel, tear, get punctured or otherwise break down are thrown away.

When hands are visibly soiled, use soap and water instead of alcohol hand rub. [VERIFY: cdc_hand_hygiene_hcp_expanded (When to wash with soap and water)]

### Practice set: PPE (Q24-Q29)

**Q24.** A technician is about to brush instruments by hand under water at the decontamination sink. Which PPE set fits CDC's description for this task?

A. Thin exam gloves, a bouffant cap and the scrubs already being worn
B. Sterile surgical gloves, a cover jacket and prescription eyeglasses
C. A gown and exam gloves, skipping face protection because brushing is underwater
D. Household-type rubber or plastic gloves, a fluid-resistant gown, mask and eye protection

### Answer key
**Q24: D** — Correct: CDC describes rubber or plastic gloves of the household-cleaning kind, plus a mask, eye protection and a suitable gown when manual cleaning may splash. [VERIFY: cdc_ds_sterilizing_practices (household-cleaning-type rubber or plastic gloves)] Why not the others: A leaves the body and face unprotected and treats scrubs as PPE; B uses sterile gloves meant for a sterile field and eyeglasses without side protection; C skips face protection even though brushing and rinsing can still splash.

<!-- TAG: s2 | OUTLINE: 2.I.F | TEACH: ch04-ppe -->

**Q25.** Following CDC's donning sequence, which item goes on last?

A. Gown
B. Mask or respirator
C. Gloves
D. Goggles or face shield

### Answer key
**Q25: C** — Correct: gloves go on last so their cuffs cover the gown's sleeve ends. [VERIFY: cdc_ppe_sequence (Sequence for putting on PPE)] Why not the others: A goes on first, before the face protection; B is second, after the gown; D is third, right before the gloves.

<!-- TAG: s2 | OUTLINE: 2.I.F | TEACH: ch04-ppe -->

**Q26.** In both of CDC's example removal sequences, which item comes off last, just before hand hygiene?

A. Gloves
B. Gown
C. Goggles or face shield
D. Mask or respirator

### Answer key
**Q26: D** — Correct: in both CDC examples the mask or respirator comes off last, handled by its ties or elastic, never by the front panel. [VERIFY: cdc_ppe_sequence (How to safely remove PPE, Examples 1 and 2)] Why not the others: A comes off first in one example and together with the gown in the other; B comes off before the face protection in both examples; C comes off before the mask or respirator in both examples.

<!-- TAG: s2 | OUTLINE: 2.I.F | TEACH: ch04-ppe -->

**Q27.** Midway through a shift, blood-tinged fluid soaks through the sleeve of a technician's gown. What does the OSHA standard require?

A. Finish the current tray, then change at the next scheduled break.
B. Put a second gown on over the wet one and keep working.
C. Remove the garment immediately or as soon as feasible.
D. Blot the sleeve dry and continue if the scrubs underneath look clean.

### Answer key
**Q27: C** — Correct: once blood or OPIM soaks through, the garment comes off right away or as soon as feasible under OSHA's rule. [VERIFY: osha_29cfr1910_1030 ((d)(3)(vi)-(ix) PPE removal and gloves)] Why not the others: A delays removal for convenience; B leaves the soaked garment against the body; D relies on a visual check while the barrier has already failed.

<!-- TAG: s2 | OUTLINE: 2.I.F | TEACH: ch04-ppe -->

**Q28.** A technician's reusable utility gloves show fine cracks across the palm. What should be done with them?

A. Decontaminate them and keep using them until an actual tear appears.
B. Discard them; cracking means the barrier is compromised.
C. Wear a pair of thin exam gloves over them for the rest of the shift.
D. Wash them with detergent and return them to the clean glove bin.

### Answer key
**Q28: B** — Correct: utility gloves go back into use only while intact, and gloves that crack, peel, tear or are punctured are thrown out. [VERIFY: osha_29cfr1910_1030 ((d)(3)(vi)-(ix) PPE removal and gloves)] Why not the others: A waits for a tear when cracking already ends the gloves' use; C layers a thin glove over a failed barrier; D returns damaged gloves to service.

<!-- TAG: s2 | OUTLINE: 2.I.F | TEACH: ch04-ppe -->

**Q29.** Which face protection meets the OSHA standard when splashes of blood at the sink are reasonably anticipated?

A. A surgical mask worn without any eye protection
B. Ordinary prescription eyeglasses with open sides and no shields
C. A face mask paired with a bouffant cap and hood
D. A mask plus goggles, or a face shield reaching the chin

### Answer key
**Q29: D** — Correct: OSHA pairs a mask with eye protection (goggles, or glasses with solid side pieces) or calls for a full face shield extending down to the chin when splashes to the face can be anticipated. [VERIFY: osha_29cfr1910_1030 ((d)(3)(x)-(xii) Masks, Eye Protection, and Face Shields)] Why not the others: A leaves the eyes exposed; B lacks the solid side shields and leaves the nose and mouth bare; C covers the hair, not the eyes.

<!-- TAG: s2 | OUTLINE: 2.I.F | TEACH: ch04-ppe -->

## Hazards in the decontamination area (2.I.C) {#ch04-area-hazards}

Decontamination combines hidden sharps, hot water, wet floors and strong chemicals in one room. The hazards below are the ones the exam returns to most.

**Sharps.** Trays often come back with blades, needles, pins or broken glass still in them. Never reach blindly into a basin or sink; look first and use instruments to lift sharps. Broken glass that may be contaminated is cleared with tools, such as tongs, forceps, or a brush with a dustpan, and never with the hands. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(D) Broken glassware)] Disposable sharps go into a container that closes, resists puncture, does not leak through its sides or bottom, and carries the biohazard label or color. In use, the container stays upright, is placed near where sharps turn up, and is swapped out routinely so it does not overfill. [VERIFY: osha_29cfr1910_1030 ((d)(4)(iii)(A) Contaminated Sharps Discarding and Containment)]

**Spills and wet floors.** Running water and spray keep decontamination floors wet. Report leaks, mark wet areas and clean them up as your department's policy directs. A spill of blood or OPIM is cleaned up promptly by staff wearing gloves and other PPE, picking up any sharps with forceps. The area is then disinfected with an EPA-registered tuberculocidal product, a product with an HIV or HBV label claim, or a freshly diluted bleach (sodium hypochlorite) solution. [VERIFY: cdc_ds_summary_recommendations (5.n site decontamination of spills)] For bleach, CDC gives these dilutions: [VERIFY: cdc_ds_summary_recommendations (5.n.1 1:100 and 1:10 dilutions)]

- A small spill (under 10 mL) on a nonporous surface: a 1:100 dilution.
- A large spill (over 10 mL): first apply bleach diluted 1:10, before cleaning, then finish with a 1:100 solution for terminal disinfection.

Household bleach at 5.25% sodium hypochlorite contains 52,500 ppm available chlorine, so dividing by the dilution gives the strength of the mix. A 1:100 dilution provides 52,500 / 100 = 525 ppm. [VERIFY: cdc_ds_chemical_disinfectants (52,500-61,500 ppm available chlorine)] Products that are 6.15% bleach run proportionally stronger. Your department's spill policy and the product label set the dilution you actually mix.

**Chemicals.** Detergents, enzymatic cleaners and disinfectants can burn skin and eyes. Every hazardous chemical comes with a safety data sheet (SDS) in a standard 16-section format. [VERIFY: osha_3514_sds_brief (16-section format)] Two sections matter most at the sink: Section 4 (first-aid measures) and Section 8 (exposure controls and personal protection, including the type of glove material). Section 2 summarizes the chemical's hazards, and Section 11 describes its health effects. [VERIFY: osha_3514_sds_brief (Section 4; Section 8)] For a high-level disinfectant such as glutaraldehyde, OSHA's guide calls for eye protection rated against splashes, either splash-proof goggles or safety glasses worn with a full face shield, wherever the solution could reach the eyes. [VERIFY: osha_glutaraldehyde_best_practices (Eye Protection)]

**Eyewash and shower stations.** OSHA's first-aid rule requires a place to drench or flush the eyes and body, inside the work area and ready at once, wherever someone could be splashed with a corrosive material. [VERIFY: osha_29cfr1910_151 ((c))] OSHA's glutaraldehyde best-practices guide adds detail for that chemical: emergency eyewash on hand that can flush for a minimum of 15 minutes, and stations placed so a worker can reach one within 10 seconds. [VERIFY: osha_glutaraldehyde_best_practices (Eye Protection, at least 15 minutes, 10 second travel time)] Know where the nearest station is before you need it, keep the path clear, and follow your department's policy and the chemical's SDS for flushing and reporting.

### Practice set: decontamination hazards (Q30-Q34)

**Q30.** A technician is splashed in the eye with a glutaraldehyde-based high-level disinfectant. OSHA's best-practices guide for this chemical gives what minimum flushing time?

A. 10 minutes
B. 15 minutes
C. 20 minutes
D. 30 minutes

### Answer key
**Q30: B** — Correct: OSHA's glutaraldehyde guide calls for eyewash that can deliver a minimum flush of 15 minutes, with the SDS and department policy governing the rest of the response. [VERIFY: osha_glutaraldehyde_best_practices (Eye Protection, at least 15 minutes, 10 second travel time)] Why not the others: A stops short of the guide's minimum flush; C overstates the minimum the guide gives; D doubles the minimum the guide gives.

<!-- TAG: s2 | OUTLINE: 2.I.C | TEACH: ch04-area-hazards -->

**Q31.** A glass medication vial contaminated with blood breaks on the decontamination floor. How should the broken glass be picked up?

A. By hand, wearing two pairs of exam gloves
B. With bare hands after spraying the area with disinfectant
C. With a damp towel folded over the gloved hand to protect the fingers
D. Using tools such as tongs or a brush with a dustpan

### Answer key
**Q31: D** — Correct: OSHA bars picking up contaminated broken glass by hand and points to tools: tongs, forceps, or a brush with a dustpan. [VERIFY: osha_29cfr1910_1030 ((d)(4)(ii)(D) Broken glassware)] Why not the others: A still puts fingers on the glass, and exam gloves do not stop cuts; B adds bare skin to the risk; C keeps the hand on the glass with only cloth in between.

<!-- TAG: s2 | OUTLINE: 2.I.C | TEACH: ch04-area-hazards -->

**Q32.** The department's spill policy says the first application on a large blood spill uses household bleach diluted 1:10. The bottle holds 5.25% sodium hypochlorite, which CDC equates to 52,500 ppm available chlorine. About how much available chlorine does the 1:10 solution provide?

A. 2,625 ppm
B. 5,250 ppm
C. 6,150 ppm
D. 10,500 ppm

### Answer key
**Q32: B** — Correct: a 1:10 dilution divides the strength by 10, so 52,500 / 10 = 5,250 ppm, matching CDC's figure for 1:10 household bleach. [VERIFY: cdc_ds_chemical_disinfectants (52,500-61,500 ppm available chlorine)] Why not the others: A divides by 20, as if the ratio were 1:20; C is CDC's value for stronger 6.15% bleach, not the 5.25% bottle in the stem; D divides by 5, as if the ratio were 1:5.

<!-- TAG: s2 | OUTLINE: 2.I.C | TEACH: ch04-area-hazards -->

**Q33.** A technician needs to know which glove material protects against a new enzymatic detergent. Where on the safety data sheet will she find it?

A. Section 2: Hazard(s) identification
B. Section 4: First-aid measures
C. Section 8: Exposure controls/personal protection
D. Section 11: Toxicological information

### Answer key
**Q33: C** — Correct: Section 8 lists exposure limits, engineering controls and PPE, including the type of glove material. [VERIFY: osha_3514_sds_brief (Section 4; Section 8)] Why not the others: A summarizes the hazards and warnings but does not specify glove material; B tells responders what to do after an exposure; D describes health effects and routes of exposure, not protective gear.

<!-- TAG: s2 | OUTLINE: 2.I.C | TEACH: ch04-area-hazards -->

**Q34.** Blood leaks from a case cart onto the decontamination floor. After the visible blood is cleaned up, which product does CDC name as acceptable for disinfecting the area?

A. An EPA-registered tuberculocidal product or fresh bleach solution
B. Hot tap water followed by thorough air drying
C. A neutral-pH instrument detergent used by itself
D. Alcohol-based hand sanitizer spread with paper towels

### Answer key
**Q34: A** — Correct: CDC names an EPA-registered tuberculocidal agent, a product with an HIV or HBV claim, or freshly diluted hypochlorite for blood-spill sites. [VERIFY: cdc_ds_summary_recommendations (5.n site decontamination of spills)] Why not the others: B cleans without disinfecting; C is a cleaning chemistry for instruments, not a registered surface disinfectant; D is a skin antiseptic, not a surface disinfectant for spills.

<!-- TAG: s2 | OUTLINE: 2.I.C | TEACH: ch04-area-hazards -->

## Operating decontamination equipment (2.I.D) {#ch04-equipment}

**Why machines help.** Washer-disinfectors, ultrasonic cleaners, cart washers and similar machines are often automated. CDC notes they can speed up work, clean better and cut down how much blood and body fluid workers contact. Delicate, intricate or heat- and moisture-sensitive items may still need careful hand cleaning. [VERIFY: cdc_ds_sterilizing_practices (mechanical cleaning machines)]

**Run it by the book.** Every machine comes with an operator manual, and every device you load has its own IFU. The two together tell you which cycle, which chemistry, how to load and connect the items, and what routine care the operator owns. CDC's recommendations repeatedly tie correct results to following the manufacturer's instructions, for example connecting every channel of an endoscope to an automated reprocessor exactly as its manufacturer directs, and comparing the device and equipment instructions to resolve any conflict. [VERIFY: cdc_ds_summary_recommendations (AER manufacturer's instructions)] CDC also calls for hands-on training under the institution's policy, with supervision until each task's competency is on record. [VERIFY: cdc_ds_summary_recommendations (hands-on training; competency)] If you have not been trained on a machine, or the manual and the IFU do not answer your question, ask the lead before you run it. Setting up, testing and troubleshooting each machine is covered in Chapter 5.

**Equipment going out for service.** Equipment that blood or OPIM may have soiled is checked before servicing or shipping and decontaminated as necessary. If part of it cannot be decontaminated, a readily observable biohazard label must state which portions remain contaminated, and the employer tells affected employees, the service representative or the manufacturer before handling, servicing or shipping. [VERIFY: osha_29cfr1910_1030 ((d)(2)(xiv) examined prior to servicing or shipping)] Engineering controls, from sharps containers to splash guards, get routine scheduled checks, with repair or replacement as needed. [VERIFY: osha_29cfr1910_1030 ((d)(2)(ii) examined and maintained)]

### Practice set: decontamination equipment (Q35-Q37)

**Q35.** A washer-disinfector must go out for repair, but one internal section cannot be decontaminated. What does the OSHA standard require before it is shipped?

A. Ship it unlabeled, since the repair vendor manages its own safety.
B. Cut out the contaminated section and discard it before shipping.
C. Wrap the whole unit in plastic and mark the crate as fragile.
D. Label which parts remain contaminated and tell the servicer.

### Answer key
**Q35: D** — Correct: a readily observable label states which portions remain contaminated, and the servicing representative or manufacturer is told before handling or shipping. [VERIFY: osha_29cfr1910_1030 ((d)(2)(xiv) examined prior to servicing or shipping)] Why not the others: A ships a known hazard without warning anyone; B damages the equipment and is not what the standard asks for; C protects the crate but warns no one about the contamination.

<!-- TAG: s2 | OUTLINE: 2.I.D | TEACH: ch04-equipment -->

**Q36.** The department installs a new ultrasonic cleaner, and a technician is unsure which cycle to use for a delicate instrument set. What is the best source for the answer?

A. A coworker who ran a different model at another hospital
B. The operator manual and the instruments' IFU
C. Whichever setting finishes the load the fastest
D. The settings that were used on the cleaner it replaced

### Answer key
**Q36: B** — Correct: the equipment manufacturer's instructions and the device IFU define the correct cycle, and CDC ties results to following manufacturer instructions and documented training. [VERIFY: cdc_ds_summary_recommendations (AER manufacturer's instructions)] Why not the others: A trusts a different machine and another facility's habits; C chooses speed over the validated process; D assumes a new machine behaves like the old one.

<!-- TAG: s2 | OUTLINE: 2.I.D | TEACH: ch04-equipment -->

**Q37.** Which benefit of automated mechanical cleaning equipment does CDC describe?

A. It can reduce how much blood and body fluid workers contact.
B. It makes inspection after cleaning unnecessary.
C. It sterilizes instruments as part of the wash cycle.
D. It lets heat-sensitive items skip review of their IFU.

### Answer key
**Q37: A** — Correct: CDC credits automated cleaning equipment with faster work, better cleaning and less worker contact with blood and body fluids. [VERIFY: cdc_ds_sterilizing_practices (mechanical cleaning machines)] Why not the others: B drops a required check, since cleaned items are still inspected; C confuses cleaning or disinfection with sterilization; D ignores that delicate and heat-sensitive items may need hand cleaning per their IFU.

<!-- TAG: s2 | OUTLINE: 2.I.D | TEACH: ch04-equipment -->

## Moving soiled items into decontamination (2.I.E) {#ch04-transport}

**It starts at the point of use.** FDA describes reprocessing as three steps in order: point-of-use processing, thorough cleaning, then disinfection or sterilization. Point-of-use processing means prompt initial cleaning steps, measures that keep soil from drying in and on the device, or both. [VERIFY: fda_reprocessing_guidance_pdf (Overview of Reprocessing)] In the OR that usually means wiping off gross soil and keeping instruments moist as the IFU and policy direct. [VERIFY: fda_reprocessing_how (prevent drying of blood, tissue)]

**Containing what you carry.** The bloodborne pathogens standard sets the pattern for anything that carries blood or OPIM. The container closes, keeps fluids in, and carries the biohazard label or color before it moves. A container that gets soiled on the outside is placed inside another one that closes, holds in fluid and is labeled, and anything sharp enough to pierce a container rides in a puncture-resistant one. [VERIFY: osha_29cfr1910_1030 ((d)(4)(iii)(B) Other Regulated Waste Containment)] Reusable sharps travel in containers that resist puncture, carry the label or color, and do not leak from the sides or bottom. [VERIFY: osha_29cfr1910_1030 ((d)(2)(viii) reusable sharps containers)] Open baskets, uncovered carts and paper bags do not meet that pattern.

**Receiving soiled items.** CDC advises that every used item sent to central processing be considered contaminated unless it was decontaminated where it was used, handled with gloves, with forceps or tongs for sharps when needed. [VERIFY: cdc_ds_sterilizing_practices (considered contaminated)] A tray that looks clean is still treated as soiled.

**Inspecting and reporting.** Items that arrive without gross soil removed can be hard to clean because secretions have dried. [VERIFY: cdc_ds_sterilizing_practices (without removing gross soil)] When trays arrive with dried blood, sharps left loose on top, or open, leaking containers, the technician still processes them safely and documents and reports the problem to the supervisor as policy directs, so the point-of-use team can correct it. You do not refuse the work or send a soiled tray back into a clean area.

<!-- FACT-CHECK: reporting inadequate point-of-use care is a department-policy step; the printed text hedges it ("as policy directs") | cdc_ds_sterilizing_practices (without removing gross soil may be difficult to clean) -->

### Practice set: transport and receipt of soiled items (Q38-Q42)

**Q38.** Soiled instruments are sent from the OR to decontamination. Which container setup matches the bloodborne pathogens standard's containment approach?

A. An open wire basket draped with a cloth towel
B. An uncovered case cart with the soiled trays stacked on top
C. A paper sack labeled with the operating room number
D. A closed, leakproof container labeled as biohazardous

### Answer key
**Q38: D** — Correct: the standard calls for a closed container that holds in fluids and carries the biohazard label or color during transport. [VERIFY: osha_29cfr1910_1030 ((d)(4)(iii)(B) Other Regulated Waste Containment)] Why not the others: A is open, so fluids and sharps can escape; B is uncovered and unlabeled; C cannot contain fluids and carries no hazard warning.

<!-- TAG: s2 | OUTLINE: 2.I.E | TEACH: ch04-transport -->

**Q39.** Before a closed bin of soiled instruments leaves the OR, staff notice blood smeared on its outside surface. Under the standard's containment approach, what should happen before it is moved?

A. Give it a quick wipe with a dry towel and move it.
B. Place it inside a second closable, leakproof, labeled container.
C. Open it to check whether the contents are leaking.
D. Move it quickly so the blood does not have time to dry.

### Answer key
**Q39: B** — Correct: when the outside is soiled, the container goes inside another one that closes, holds in fluid and is labeled. [VERIFY: osha_29cfr1910_1030 ((d)(4)(iii)(B) Other Regulated Waste Containment)] Why not the others: A leaves contamination on a surface that others will touch in transit; C opens a sealed load outside the decontamination area; D speeds the trip but leaves the outside contaminated.

<!-- TAG: s2 | OUTLINE: 2.I.E | TEACH: ch04-transport -->

**Q40.** A tray from a completed case arrives in decontamination looking clean, with a note saying the instruments were opened but not used. How should the technician treat it?

A. Send it straight to assembly, since nothing was used on the patient.
B. Handle it without gloves, because no soil is visible on it.
C. Return it to sterile storage after a quick visual check.
D. Treat it as contaminated and process it like any returned tray.

### Answer key
**Q40: D** — Correct: CDC advises treating every item sent to central processing as contaminated unless it was decontaminated where it was used, and handling it with gloves. [VERIFY: cdc_ds_sterilizing_practices (considered contaminated)] Why not the others: A skips decontamination on the strength of a note; B drops gloves on an item that must be treated as contaminated; C returns an opened item to sterile stock, which breaks the process.

<!-- TAG: s2 | OUTLINE: 2.I.E | TEACH: ch04-transport -->

**Q41.** What is the main purpose of point-of-use treatment in the OR, such as wiping off gross soil and keeping instruments moist?

A. To sterilize the instruments before they are transported
B. To replace cleaning in the decontamination area
C. To keep soil from drying on devices so later cleaning works
D. To reduce the number of instruments that must be sent for processing

### Answer key
**Q41: C** — Correct: FDA describes point-of-use processing as prompt initial cleaning and measures that keep soil from drying in and on the device, to help the cleaning that follows. [VERIFY: fda_reprocessing_guidance_pdf (Overview of Reprocessing)] Why not the others: A overstates it, since no sterilization happens at the point of use; B is wrong, because thorough cleaning still follows; D confuses soil management with inventory.

<!-- TAG: s2 | OUTLINE: 2.I.E | TEACH: ch04-transport -->

**Q42.** Trays from one surgical service keep arriving with dried blood and sharps left loose on top. What is the technician's best action?

A. Return the trays to the OR unprocessed, with a complaint attached.
B. Process them safely and report the pattern to the supervisor per policy.
C. Say nothing, since point-of-use care is the OR team's responsibility.
D. Refuse to process trays from that service until the OR fixes the problem.

### Answer key
**Q42: B** — Correct: the technician processes the trays safely, then documents and reports the problem through the supervisor so the point-of-use team can correct it, since trays sent without gross soil removed are hard to clean. [VERIFY: cdc_ds_sterilizing_practices (without removing gross soil)] Why not the others: A sends soiled, hazardous trays back toward clean areas; C lets a known safety problem continue; D stops patient care instead of fixing the cause.

<!-- TAG: s2 | OUTLINE: 2.I.E | TEACH: ch04-transport -->
