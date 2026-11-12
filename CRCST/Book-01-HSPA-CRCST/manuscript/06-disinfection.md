<!-- drafting-notes
Chapter 6, section s2, 30 items, outline 2.VI (A-H). Figure F4 (Spaulding) marked with a FIGURE comment for the figure task.
Drafted 2026-11-03 per WRITER-BRIEF.md. Every VERIFY names a file already in tools/refcache/ (no new sources were needed).
Sources: CDC/HICPAC Guideline for Disinfection and Sterilization (rational approach, definitions, glossary, Table 1,
chemical disinfectants, efficacy factors, regulatory framework, healthcare equipment, summary of recommendations);
OSHA 3258-08N glutaraldehyde best practices; 29 CFR 1910.1200, 1910.133, 1910.151; EPA selected registered disinfectants.
The 10 air-changes-per-hour value is printed only as OSHA's guide reports it (ANSI/AAMI origin) and no item keys on it.
Logbook extras beyond CDC's list (technician, solution lot, exposure time and temperature) are hedged to department policy.
Calculation items: Q11 (bleach dilution), Q13 (C to F), Q22 (test frequency). Roles only; no fictional names.
-->

# Chapter 6: Disinfection and the Spaulding Classification

Not every reusable device needs to come out of a sterilizer. A blood pressure cuff, a laryngoscope blade and a bone drill all return to the department dirty, yet each one faces a different level of risk on its next patient. Disinfection is the set of processes that handles the devices in the middle and lower tiers of that risk, and the Spaulding classification is how a department decides which tier a device belongs in.

This chapter covers how devices are classified, what the main chemical families can and cannot kill, how to use a disinfectant so its label claim holds, how to protect yourself while you do it, and how to test, document, dry, store and move what you have disinfected. What follows is the knowledge the exam expects of a central service technician. In real practice the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern each step.

## Spaulding's three levels of risk (2.VI.B) {#ch06-spaulding}

**Where the scheme comes from.** Decades ago Earle Spaulding proposed sorting patient-care items by the infection risk they carry, and the CDC/HICPAC *Guideline for Disinfection and Sterilization in Healthcare Facilities* (2008, last updated June 2024) still builds its advice on his three categories. [VERIFY: cdc_ds_guideline_full_pdf (Last update: June 2024)] The deciding question is what the device will touch when it is used on the next patient. Intended use, not the device's material or price, sets the category. [VERIFY: cdc_ds_definitions (primarily on the basis of the items' intended use)]

**Critical items** go into the bloodstream or into sterile tissue, or have blood flowing through them. Any microbe on them could cause an infection, so they must be sterile. Implants, surgical instruments, urinary and cardiac catheters, and ultrasound probes that go into sterile body cavities all belong here. Steam is the first choice when the item can take heat; heat-sensitive critical items go to hydrogen peroxide gas plasma, ethylene oxide or, when neither suits, a liquid chemical sterilant. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items)]

**Semicritical items** touch mucous membranes or skin that is not intact. Laryngoscope blades, anesthesia and respiratory therapy equipment, some endoscopes, cystoscopes and esophageal manometry probes are examples. Intact mucous membranes generally resist common bacterial spores but not other organisms, so the floor for these items is high-level disinfection, and a small number of spores may survive without creating risk. Sterilizing a semicritical item that tolerates it is acceptable; it simply exceeds the minimum. [VERIFY: cdc_ds_rational_approach_spaulding (Semicritical Items)]

**Noncritical items** touch only intact skin, which is a good barrier against most microbes. CDC splits them into patient-care items, such as blood pressure cuffs, bedpans, computers and crutches, and environmental surfaces, such as bed rails, bedside tables, patient furniture and floors. Low-level disinfection is usually enough, and many noncritical items are disinfected right where they are used instead of being sent to central processing. [VERIFY: cdc_ds_rational_approach_spaulding (Noncritical Items)]

Figure F4 sums up the three Spaulding classes side by side.

![Figure F4. The Spaulding classification: what each class of item touches, the minimum process it needs and typical examples.](../figures/src/f04-spaulding.svg "Figure F4"){width=6.5in}

*Figure: original illustration by the author.*

**Gray zones the exam likes.** Laparoscopes and arthroscopes enter sterile tissue, so sterilization between patients is preferred; in the United States some still receive only high-level disinfection, and newer models that tolerate steam make sterilization the better choice. [VERIFY: cdc_ds_rational_approach_spaulding (Laparoscopes and arthroscopes)] Reusable accessories passed through an endoscope that cut through the mucosa, such as biopsy forceps, are cleaned (ultrasonic cleaning is CDC's example) and then sterilized between patients, even though the scope itself is semicritical. [VERIFY: cdc_ds_summary_recommendations (7, accessories that break the mucosal barrier)] A probe cover or sheath never lowers a device's category, because covers can fail. [VERIFY: cdc_ds_summary_recommendations (10.b, probe covers can fail)] The technician follows the category the IFU and the department's written policy assign; questions about where a new device belongs go to the lead tech or the infection preventionist.

**The kill ladder.** Each process removes a different share of microbial life:

- **Sterilization** leaves no living microbe of any kind, spores included. [VERIFY: cdc_ds_definitions (Sterilization describes a process)]
- **High-level disinfection** kills everything on the device except, possibly, a heavy load of bacterial spores. The same chemicals used for a much longer soak, typically 3–12 hours, become chemical sterilants. [VERIFY: cdc_ds_definitions (3–12 hours; chemical sterilants)]
- **Intermediate-level disinfection** kills vegetative bacteria including the tuberculosis bacillus, most viruses and most fungi, but not spores. [VERIFY: cdc_ds_glossary (Intermediate-level disinfectant)]
- **Low-level disinfection** kills most vegetative bacteria plus some viruses and some fungi within a practical contact time of 10 minutes or less, but not the tuberculosis bacillus and not spores. [VERIFY: cdc_ds_definitions (≤10 minutes)] [VERIFY: cdc_ds_glossary (Low-level disinfectant: except tubercle bacilli)]

Cleaning, by contrast, removes visible soil and does not by itself make a device safe for the next patient; it is the step that lets every level above it work. [VERIFY: cdc_ds_definitions (Cleaning is the removal of visible soil)]

### Practice set: Spaulding's three levels (Q1-Q6)

**Q1.** An ultrasound probe arrives in decontamination with an IFU stating that it is used inside a sterile body cavity during surgery. Under the Spaulding scheme, what is the minimum level of processing it needs?

A. High-level disinfection, because a probe cover will be used in the case
B. Sterilization, because it will contact sterile tissue during use
C. Intermediate-level disinfection, because the probe has no lumen
D. Low-level disinfection, because it touches the patient only briefly

### Answer key
**Q1: B** — Correct: a device that enters a sterile body cavity is a critical item, and critical items must be sterile. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items: ultrasound probes used in sterile body cavities)] Why not the others: A relies on a probe cover, which never lowers the category because covers can fail; C uses an intermediate level meant for some noncritical uses and ignores contact with sterile tissue; D treats a critical item as if it touched intact skin.

<!-- TAG: s2 | OUTLINE: 2.VI.B | TEACH: ch06-spaulding -->

**Q2.** A laryngoscope blade is classified as a semicritical item. Which feature of its use places it in that category?

A. It enters the vascular system during intubation
B. It touches only the intact skin of the face
C. It is made of metal that tolerates steam
D. It contacts mucous membranes during use

### Answer key
**Q2: D** — Correct: semicritical items are those that touch mucous membranes or nonintact skin, and a laryngoscope blade contacts the mucosa of the mouth and airway. [VERIFY: cdc_ds_rational_approach_spaulding (Semicritical Items: laryngoscope blades)] Why not the others: A describes a critical item, which a laryngoscope blade is not; B describes a noncritical item; C names a material property, and Spaulding classifies by intended use, not by what the device is made of.

<!-- TAG: s2 | OUTLINE: 2.VI.B | TEACH: ch06-spaulding -->

**Q3.** A nursing unit asks how its reusable crutches should be processed between patients. Under the Spaulding scheme, what level fits?

A. Low-level disinfection, since they touch only intact skin
B. High-level disinfection, since many patients handle them
C. Sterilization, since they are reusable patient-care equipment
D. No processing at all, since intact skin blocks most microbes

### Answer key
**Q3: A** — Correct: crutches are a noncritical patient-care item, and low-level disinfection is the usual process for items that touch only intact skin. [VERIFY: cdc_ds_rational_approach_spaulding (Noncritical Items: crutches)] Why not the others: B confuses how many people handle an item with what tissue it contacts; C applies the critical-item process to a noncritical item; D skips disinfection entirely, although intact skin lowers the risk it does not remove the need to disinfect between patients.

<!-- TAG: s2 | OUTLINE: 2.VI.B | TEACH: ch06-spaulding -->

**Q4.** Which statement best describes what a high-level disinfectant achieves when it is used exactly as labeled?

A. It kills vegetative bacteria and enveloped viruses but not mycobacteria
B. It destroys all microbial life, with heavy spore loads included
C. It kills every microbe except, possibly, a heavy load of bacterial spores
D. It removes visible soil so that the device is safe for staff to handle

### Answer key
**Q4: C** — Correct: high-level disinfection kills all microorganisms apart from possibly high numbers of spores, which is why it is the floor for semicritical items. [VERIFY: cdc_ds_definitions (high-level disinfectants)] Why not the others: A describes a low-level disinfectant, which does not reliably kill mycobacteria; B describes sterilization, which high-level disinfection does not reach; D describes cleaning and decontamination, not disinfection.

<!-- TAG: s2 | OUTLINE: 2.VI.B | TEACH: ch06-spaulding -->

**Q5.** A flexible endoscope is a semicritical item. The reusable biopsy forceps passed through its channel cut through the lining of the gut. How should the forceps be processed between patients?

A. High-level disinfection in the same soak as the endoscope it came with
B. Low-level disinfection, because the forceps are smaller than the scope
C. Thorough cleaning, such as ultrasonic cleaning, followed by sterilization
D. Intermediate-level disinfection followed by an alcohol rinse and air drying

### Answer key
**Q5: C** — Correct: accessories that break the mucosal barrier are cleaned, with ultrasonic cleaning as CDC's example, and then sterilized between patients. [VERIFY: cdc_ds_summary_recommendations (7, accessories that break the mucosal barrier)] Why not the others: A gives the forceps the scope's semicritical process even though the forceps enter tissue; B classifies by size instead of by the tissue contacted; D uses a level below even the semicritical minimum.

<!-- TAG: s2 | OUTLINE: 2.VI.B | TEACH: ch06-spaulding -->

**Q6.** A department's laparoscopes enter sterile tissue, and the newer models' IFUs allow steam. Which process does CDC guidance prefer for them between patients?

A. Sterilization, since the scopes enter sterile tissue
B. High-level disinfection, since all scopes are semicritical
C. Low-level disinfection, since the scopes contain lenses
D. Intermediate-level disinfection with a longer soak time

### Answer key
**Q6: A** — Correct: laparoscopes and arthroscopes enter sterile tissue, so sterilization is preferred, and models that tolerate steam make it the better choice. [VERIFY: cdc_ds_rational_approach_spaulding (Laparoscopes and arthroscopes)] Why not the others: B treats every scope as semicritical, but category follows the tissue contacted; C ties the process to the lenses instead of to patient contact; D uses a level that falls short of high-level disinfection, let alone sterilization.

<!-- TAG: s2 | OUTLINE: 2.VI.B | TEACH: ch06-spaulding -->

## Disinfectant families and what each can kill (2.VI.C) {#ch06-chemical-types}

**Who regulates what.** The Food and Drug Administration (FDA) clears the high-level disinfectants and chemical sterilants that are used on critical and semicritical devices. The Environmental Protection Agency (EPA) registers disinfectants for environmental surfaces and noncritical items under the federal pesticide law known as FIFRA. [VERIFY: cdc_ds_regulatory_framework (EPA and FDA)] Every EPA-registered label carries a registration number, which is the reliable way to identify the product when brand names differ. [VERIFY: epa_selected_registered_disinfectants (registration number)] Federal law requires users to follow the label directions; choosing a different dilution or contact time is off-label use, and the user carries the liability. [VERIFY: cdc_ds_efficacy_factors (Duration of Exposure: FIFRA)]

**Aldehydes.**

- *Glutaraldehyde* is a high-level disinfectant and, with long exposure, a chemical sterilant. As supplied it is acidic and generally not sporicidal; it must be activated (made alkaline, pH 7.5–8.5) before use, and an activated solution typically lasts at least 14 days, while some newer formulations reach a use life of 28–30 days. [VERIFY: cdc_ds_chemical_disinfectants (Glutaraldehyde: activated; 14 days; 28–30 days)] It keeps working when organic matter is present, and it does not corrode metal, lensed instruments, rubber or plastic, but it is too toxic and costly for wiping noncritical surfaces. [VERIFY: cdc_ds_chemical_disinfectants (Glutaraldehyde Uses: noncorrosive; too toxic and expensive)]
- *Ortho-phthalaldehyde (OPA)*, typically 0.55%, needs no activation, has a barely noticeable odor, stays stable across a wide pH range and does not require exposure monitoring. Its drawback is that it turns proteins gray, unprotected skin included, so stained hands mean a handling or PPE problem that calls for retraining. [VERIFY: cdc_ds_chemical_disinfectants (OPA: stains proteins gray)]
- *Formaldehyde* has limited use in health care because of its irritating fumes and its status as a suspected carcinogen; OSHA regulates worker exposure under 29 CFR 1910.1048. [VERIFY: cdc_ds_chemical_disinfectants (Formaldehyde: suspected human carcinogen)] [VERIFY: ecfr_29cfr1910_1048 (scope)]

**Halogens.**

- *Chlorine compounds.* Household bleach is 5.25%–6.15% sodium hypochlorite, roughly 52,500 to 61,500 ppm of available chlorine. [VERIFY: cdc_ds_chemical_disinfectants (52,500–61,500 ppm available chlorine)] Hypochlorites are broad-spectrum, fast, inexpensive, unaffected by hard water and leave no toxic residue. Their drawbacks are corrosion of metals at high concentrations (above 500 ppm), loss of activity in organic matter, bleaching of fabrics, and poisonous chlorine gas given off if they are combined with ammonia or an acid. [VERIFY: cdc_ds_chemical_disinfectants (Chlorine: >500 ppm; ammonia or acid)] A 1:100 dilution of household bleach provides about 525–615 ppm available chlorine. [VERIFY: cdc_ds_summary_recommendations (1:100 dilution ... 525-615 ppm)]
- *Iodophors* combine iodine with a carrier and are used as antiseptics and disinfectants. No high-level disinfectant or sterilant cleared by FDA relies on an iodophor as its main active ingredient. [VERIFY: cdc_ds_chemical_disinfectants (Iodophors: FDA has not cleared)]

**Quaternary ammonium compounds ("quats")** are good cleaners and, as hospital disinfectants, generally kill bacteria, fungi and enveloped (lipid) viruses. They do not kill spores, and they usually fail against the tuberculosis bacillus or nonenveloped viruses. Hard water weakens them, and cotton or gauze cloths soak up the active ingredient, so less reaches the surface. [VERIFY: cdc_ds_chemical_disinfectants (Quaternary Ammonium Compounds)] They are low-level disinfectants for noncritical items. [VERIFY: cdc_ds_methods_table1 (Low-level: Quaternary ammonium germicidal detergent solution)]

**Phenolics** are EPA-registered for environmental surfaces and noncritical devices; FDA has not cleared them for high-level disinfection. They should not be used on an occupied infant bassinet or incubator, and surfaces terminally cleaned with them are rinsed with water and dried before reuse. [VERIFY: cdc_ds_chemical_disinfectants (Phenolics: Uses)]

**Alcohols.** Ethyl or isopropyl alcohol at 70–90% serves as an intermediate- or low-level disinfectant. [VERIFY: cdc_ds_methods_table1 (Ethyl or isopropyl alcohol (70-90%))] Alcohol does not kill spores and cannot penetrate protein-rich material, so it is never used to sterilize instruments. [VERIFY: cdc_ds_chemical_disinfectants (Alcohol Uses: lack sporicidal action)]

**Oxidizers.** Hydrogen peroxide at 7.5% is a high-level disinfectant and sterilant that can corrode copper, zinc and brass. [VERIFY: cdc_ds_methods_table1 (Hydrogen peroxide 7.5%)] Peracetic acid stays effective in organic matter, leaves no residue and kills spores even at low temperatures. [VERIFY: cdc_ds_chemical_disinfectants (Peracetic Acid: no residue)] Combinations of hydrogen peroxide with peracetic acid are also FDA-cleared high-level disinfectants. [VERIFY: cdc_ds_summary_recommendations (7.m formulations)]

**Heat instead of chemicals.** Wet pasteurization in a washer-disinfector, typically a 30-minute cycle at 70 °C (158 °F) after detergent cleaning, is a recognized alternative to chemical high-level disinfection for respiratory therapy and anesthesia equipment. [VERIFY: cdc_ds_methods_table1 (Wet pasteurization at 70°C for 30 minutes; note 6)]

### Practice set: disinfectant families (Q7-Q11)

**Q7.** A technician wipes noncritical carts with a quaternary ammonium disinfectant. Which practice is most likely to weaken the product before it reaches the surface?

A. Rinsing the surface with water after the label's full contact time
B. Using the solution at room temperature instead of a heated sink
C. Wiping with nonwoven wipers pulled from a closed dispensing bucket
D. Applying it with cotton cloths that soak up the active ingredient

### Answer key
**Q7: D** — Correct: cotton and gauze absorb the active ingredient of quats, and hard water forms precipitates, so less disinfectant reaches the surface. [VERIFY: cdc_ds_chemical_disinfectants (Quaternary Ammonium Compounds: cotton and gauze pads)] Why not the others: A happens after the contact time is complete, so it does not weaken the kill; B describes ordinary use, since surface quats are labeled for room-temperature use; C is the setup CDC describes as releasing more of the active ingredient, not less.

<!-- TAG: s2 | OUTLINE: 2.VI.C | TEACH: ch06-chemical-types -->

**Q8.** A technician is about to fill a spray bottle with diluted bleach. The bottle still holds a little ammonia-based glass cleaner. What is the main hazard?

A. The ammonia will make the bleach ineffective against enveloped viruses
B. Mixing chlorine with ammonia can release a toxic gas
C. The mixture will stain skin and instrument surfaces gray
D. The ammonia will raise the solution above its use-dilution

### Answer key
**Q8: B** — Correct: hypochlorites give off poisonous chlorine gas when combined with ammonia or an acid, so containers are never mixed or reused across chemicals. [VERIFY: cdc_ds_chemical_disinfectants (Chlorine: toxic chlorine gas when mixed with ammonia or acid)] Why not the others: A invents an effect and misses the inhalation hazard; C describes OPA, which stains proteins gray; D confuses a chemical reaction with a dilution error.

<!-- TAG: s2 | OUTLINE: 2.VI.C | TEACH: ch06-chemical-types -->

**Q9.** Which federal agency clears the liquid high-level disinfectant a department uses on semicritical devices such as endoscopes?

A. Food and Drug Administration
B. Environmental Protection Agency
C. Occupational Safety and Health Administration
D. Centers for Disease Control and Prevention

### Answer key
**Q9: A** — Correct: FDA clears the germicides, high-level disinfectants and sterilants alike, that are used on critical and semicritical devices. [VERIFY: cdc_ds_regulatory_framework (FDA regulates liquid chemical sterilants)] Why not the others: B registers disinfectants for environmental surfaces and noncritical items, not those for semicritical devices; C protects workers from chemical exposure but does not clear germicides; D publishes guidance and does not clear products.

<!-- TAG: s2 | OUTLINE: 2.VI.C | TEACH: ch06-chemical-types -->

**Q10.** After changing the high-level disinfectant in a soaking basin, a technician notices gray stains on her forearms. Which chemical is the likely cause, and what does the stain signal?

A. Glutaraldehyde, signaling that the solution still needs activation
B. Hydrogen peroxide, signaling that the solution is past its use life
C. Peracetic acid, signaling that the solution is too warm
D. Ortho-phthalaldehyde, signaling a handling or PPE problem

### Answer key
**Q10: D** — Correct: OPA stains proteins, including unprotected skin, gray, and staining shows a handling or protective-equipment gap that calls for retraining. [VERIFY: cdc_ds_chemical_disinfectants (OPA: skin staining would indicate improper handling)] Why not the others: A ties the stain to activation, which concerns glutaraldehyde's sporicidal action, not skin color; B links the stain to use life, which a test strip and the label date track; C names a chemical whose concerns include corrosion, not gray staining.

<!-- TAG: s2 | OUTLINE: 2.VI.C | TEACH: ch06-chemical-types -->

**Q11.** Household bleach that is 5.25% sodium hypochlorite provides about 52,500 ppm available chlorine. About how much available chlorine does a 1:100 dilution of that bleach provide?

A. 175 ppm
B. 263 ppm
C. 525 ppm
D. 1,050 ppm

### Answer key
**Q11: C** — Correct: 52,500 / 100 = 525 ppm, which matches CDC's figure for a 1:100 dilution. [VERIFY: cdc_ds_summary_recommendations (1:100 dilution ... 525-615 ppm)] Why not the others: A is 52,500 / 300 = 175, a 1:300 dilution; B is 52,500 / 200 = 262.5, a 1:200 dilution rounded; D is 52,500 / 50 = 1,050, a 1:50 dilution.

<!-- TAG: s2 | OUTLINE: 2.VI.C | TEACH: ch06-chemical-types -->

## Using a disinfectant so the label claim holds (2.VI.D) {#ch06-usage}

A disinfectant's label claim is a promise that holds only under the conditions printed on it. Five conditions matter most.

**Clean first.** Blood, serum, pus, stool and lubricant react with the germicide and use it up, and they shelter microbes from contact; chlorine and iodine products are especially sensitive. [VERIFY: cdc_ds_efficacy_factors (Organic and Inorganic Matter)] Fewer microbes left after cleaning also widens the margin of safety. Multi-part devices are taken apart, because only surfaces the solution touches are disinfected. [VERIFY: cdc_ds_efficacy_factors (Number and Location of Microorganisms)]

**Concentration.** Mix and use the product at the dilution its label gives. Activity also shifts with pH and water hardness: hard water slows some disinfectants by forming precipitates. [VERIFY: cdc_ds_efficacy_factors (Physical and Chemical Factors)]

**Contact time.** Use the time on the FDA-cleared label for a high-level disinfectant, not a shorter time a coworker remembers. [VERIFY: cdc_ds_summary_recommendations (7.o: follow the FDA-cleared label claim)] Times differ by product. CDC's examples: 0.55% OPA needs 12 minutes at 20 °C (68 °F), while a combination of hydrogen peroxide (7.35%) and peracetic acid (0.23%) needs 15 minutes at that same temperature. [VERIFY: cdc_ds_summary_recommendations (7.q: 12 minutes at 20ºC; 15 minutes at 20ºC)] FDA-cleared labels for glutaraldehyde above 2% range from 20 to 90 minutes at 25 °C (77 °F), depending on the product. [VERIFY: cdc_ds_summary_recommendations (7.o: 20-90 minutes)] Stretch a soak past the labeled time only cautiously, because long exposure can damage delicate devices such as flexible endoscopes. [VERIFY: cdc_ds_summary_recommendations (7.n)] For low-level surface products, most EPA-registered disinfectants carry a 10-minute label claim. [VERIFY: cdc_ds_rational_approach_spaulding (10-minute label claim)]

**Temperature.** Most disinfectants work faster as they warm, but overheating can degrade them. [VERIFY: cdc_ds_efficacy_factors (temperature)] The labeled temperature is part of the claim: CDC's table lists high-level disinfection times at 20 °C or warmer, and a heated product such as 2.5% glutaraldehyde can reach a 5-minute claim at 35 °C (95 °F), typically in an automated endoscope reprocessor that holds the temperature. [VERIFY: cdc_ds_methods_table1 (12-30 m at ≥20°C; note 2: 5 minutes at 35°C)]

**Full contact.** Immerse the device completely and fill every lumen and channel. Air pockets block the solution, and anything floating on the surface is not disinfected. [VERIFY: cdc_ds_efficacy_factors (Air pockets; items that float)] Tubing must be filled without trapped bubbles. [VERIFY: cdc_ds_methods_table1 (note 3: avoid entrapment of air bubbles)]

**Rinse after high-level disinfection.** Residual chemical can injure the next patient; disinfectant-induced colitis is CDC's example. Rinse the device and flush every channel with sterile, filtered or tap water. [VERIFY: cdc_ds_summary_recommendations (7.t)] For devices that will touch the upper respiratory tract, follow the water rinse with an alcohol rinse, then purge channels with forced air. [VERIFY: cdc_ds_summary_recommendations (10.c; 7.u)] Sterile water avoids organisms that tap water can carry, such as nontuberculous mycobacteria, *Legionella* and *Pseudomonas*. [VERIFY: cdc_ds_rational_approach_spaulding (Rinsing endoscopes)] One study behind CDC's OPA guidance supports at least 250 mL of rinse water per channel. [VERIFY: cdc_ds_chemical_disinfectants (OPA: at least 250 mL of water per channel)]

### Practice set: using disinfectants correctly (Q12-Q16)

**Q12.** A high-level disinfectant's FDA-cleared label calls for 12 minutes at 20 °C. A coworker suggests an 8-minute soak because the scope "came out of cleaning spotless." What should the technician do?

A. Shorten it to 8 minutes, since cleaning already lowered the bioburden
B. Keep the full labeled time at the labeled temperature
C. Shorten it to 8 minutes and add a second alcohol rinse afterward
D. Extend it to 60 minutes so the soak adds a wide safety margin

### Answer key
**Q12: B** — Correct: the FDA-cleared label claim, here 12 minutes at 20 °C, is the exposure to use. [VERIFY: cdc_ds_summary_recommendations (7.o; 7.q: 12 minutes at 20ºC)] Why not the others: A treats good cleaning as permission to cut the labeled time, which the label does not allow; C swaps an alcohol rinse, a drying aid, for missing contact time; D overextends the soak, which can damage delicate devices.

<!-- TAG: s2 | OUTLINE: 2.VI.D | TEACH: ch06-usage -->

**Q13.** A disinfectant label requires a solution temperature of at least 20 °C, but the department's sink thermometer reads only in degrees Fahrenheit. What is the minimum reading the technician should see?

A. 59 °F
B. 68 °F
C. 77 °F
D. 86 °F

### Answer key
**Q13: B** — Correct: 20 x 9 / 5 + 32 = 68 °F, the Fahrenheit equivalent of the labeled 20 °C. [VERIFY: cdc_ds_methods_table1 (≥20°C)] Why not the others: A is 15 °C, five degrees Celsius below the labeled minimum; C is 25 °C, which is above the minimum but is not the threshold the question asks for; D is 30 °C, ten degrees above the minimum.

<!-- TAG: s2 | OUTLINE: 2.VI.D | TEACH: ch06-usage -->

**Q14.** During a manual high-level disinfection soak, a technician sees bubbles escaping from a channel port of a flexible endoscope. Why does this matter?

A. The bubbles show that the solution is actively killing spores
B. The bubbles show that the solution is above its labeled temperature
C. The bubbles show that the solution concentration is too high
D. Trapped air keeps the solution from touching the channel walls

### Answer key
**Q14: D** — Correct: air pockets block contact, so every channel must be filled with solution and no bubbles left in place. [VERIFY: cdc_ds_efficacy_factors (Air pockets interfere with the disinfection process)] Why not the others: A misreads air as a sign of kill, and high-level disinfection is not relied on to kill spores; B links bubbles to temperature, which a thermometer measures; C links bubbles to strength, which a test strip measures.

<!-- TAG: s2 | OUTLINE: 2.VI.D | TEACH: ch06-usage -->

**Q15.** A bronchoscope, which contacts the upper respiratory tract, has finished its high-level disinfection soak. Which next steps match CDC guidance?

A. No rinse, so that leftover disinfectant keeps working during storage
B. Alcohol rinse first, then tap water, then air drying on a towel
C. Water rinse of the scope and all channels, then alcohol, then forced air
D. A saline flush through each channel, then a second soak in fresh disinfectant

### Answer key
**Q15: C** — Correct: after high-level disinfection the device is rinsed with water, followed for upper-airway devices by an alcohol rinse, and channels are purged with forced air. [VERIFY: cdc_ds_summary_recommendations (10.c; 7.t; 7.u)] Why not the others: A leaves residue that can injure the patient; B reverses the order and ends wet with tap water; D adds a saline step and a repeat soak that no guidance calls for, and never removes the chemical.

<!-- TAG: s2 | OUTLINE: 2.VI.D | TEACH: ch06-usage -->

**Q16.** A hinged device arrives with dried blood still in its box lock. A coworker says to "just soak it longer" in the high-level disinfectant instead of cleaning it again. Why is that unsafe?

A. Leftover soil shields microbes and reacts with the germicide
B. Detergent residue will raise the disinfectant's concentration too far
C. Soaking longer will activate the disinfectant past its use life
D. A longer soak changes the device from semicritical to critical

### Answer key
**Q16: A** — Correct: organic matter such as blood combines with the germicide, leaving less available, and protects microbes from contact, so cleaning must come first. [VERIFY: cdc_ds_efficacy_factors (Organic and Inorganic Matter)] Why not the others: B gets the effect backward, since soil weakens rather than strengthens the solution; C confuses activation, a preparation step, with soak length; D mixes up process time with Spaulding category, which depends on intended use.

<!-- TAG: s2 | OUTLINE: 2.VI.D | TEACH: ch06-usage -->

## Safety when working with disinfectants (2.VI.A) {#ch06-safety}

High-level disinfectants are hazardous chemicals. OSHA's hazard communication standard requires the employer to keep a safety data sheet (SDS) for each one and to make it readily accessible during every work shift; read it, and the product label, before you mix or pour. [VERIFY: osha_29cfr1910_1200 ((g)(8) readily accessible during each work shift)]

**Personal protective equipment.** OSHA's best-practice guide for glutaraldehyde lists butyl rubber and nitrile among the most impervious glove materials. It does not recommend latex exam gloves, and it advises against PVC and neoprene, which can hold or absorb the chemical. Elbow-length gloves or sleeves protect the forearms, and gowns or aprons of chemical-resistant material cover clothing. [VERIFY: osha_glutaraldehyde_best_practices (Skin Protection)] Wherever solution could reach the eyes, wear splashproof goggles or safety glasses with a full face shield. [VERIFY: osha_glutaraldehyde_best_practices (Eye Protection)] [VERIFY: ecfr_29cfr1910_133 ((a)(1) liquid chemicals)]

**Eyewash and skin contact.** Where corrosive materials are used, OSHA requires a way to drench or flush the eyes and body right in the work area. [VERIFY: osha_29cfr1910_151 ((c) quick drenching or flushing)] The glutaraldehyde guide calls for eyewash that can keep flushing for 15 minutes or longer, recommends placing it within 10 seconds' travel, and advises washing splashed skin thoroughly, using soap and water, for 15 minutes or longer. [VERIFY: osha_glutaraldehyde_best_practices (Eye Protection: 15 minutes; 10 second travel time)] [VERIFY: osha_glutaraldehyde_best_practices (Skin Protection: at least 15 minutes)] After flushing, report the exposure the way your department's policy directs.

**Ventilation and vapor control.** Use high-level disinfectants only in designated areas with working ventilation, and confirm the ventilation is running before you pour. Keep soaking basins covered with tight-fitting lids, pour slowly to limit splashing, and keep automated washer doors shut except during loading. [VERIFY: osha_glutaraldehyde_best_practices (Use and Handling Procedures)] OSHA's guide reports an ANSI/AAMI recommendation of at least 10 air exchanges per hour for glutaraldehyde rooms, and local exhaust such as a fume hood adds protection; your facility's engineering staff confirm the actual design. [VERIFY: osha_glutaraldehyde_best_practices (General Room Ventilation: 10 air exchanges per hour)] CDC also advises keeping vapor below the ACGIH and OSHA exposure limits. [VERIFY: cdc_ds_summary_recommendations (7.z)] Do not trust your nose: some formulations mask the odor and people differ in what they can smell, so no odor does not prove the air is safe. [VERIFY: osha_glutaraldehyde_best_practices (NOTE: odor threshold; cannot always rely on odor detection)] Never eat, drink or apply cosmetics where these chemicals are stored or used. [VERIFY: osha_glutaraldehyde_best_practices (Do not store food, eat, drink)]

**Spills.** Keep a spill kit (absorbent pads or pillows, a neutralizer, bags and PPE) ready where the chemical is used. Clean up drips and small splashes right away. For a larger spill, close the doors, warn others, leave the area and call the trained spill response team. [VERIFY: osha_glutaraldehyde_best_practices (General Procedures; Large Spills)] Neutralizers such as glycine or sodium bisulfite lower glutaraldehyde's hazard during cleanup and before disposal. [VERIFY: osha_glutaraldehyde_best_practices (Neutralizing Chemicals)]

**Disposal.** Dispose of spent and expired solution according to local, state and federal rules. Where sewer disposal is restricted, the solution may need to be neutralized first, following the product's instructions. [VERIFY: cdc_ds_chemical_disinfectants (OPA must be disposed in accordance with local and state regulations; glycine)]

### Practice set: disinfectant safety (Q17-Q20)

**Q17.** A technician is about to change the glutaraldehyde in a manual soaking basin. Which gloves does OSHA's best-practice guide place among the most protective for this task?

A. Nitrile gloves
B. Latex examination gloves
C. Polyvinyl chloride (PVC) gloves
D. Neoprene gloves

### Answer key
**Q17: A** — Correct: butyl rubber and nitrile are among the materials most impervious to glutaraldehyde. [VERIFY: osha_glutaraldehyde_best_practices (Skin Protection: butyl rubber, nitrile)] Why not the others: B is not recommended because latex may not protect adequately; C can retain or absorb the chemical, so the guide says not to use it; D falls in the same group as PVC and should not be used.

<!-- TAG: s2 | OUTLINE: 2.VI.A | TEACH: ch06-safety -->

**Q18.** While pouring a high-level disinfectant, a technician gets a splash in one eye. What is her first step?

A. Finish the pour first, then report the splash to the lead tech
B. Flush the eye at the eyewash for at least 15 minutes, then report it
C. Blot the eye with a clean dry towel and keep working with care
D. Rinse the eye quickly at the sink and put her goggles back on

### Answer key
**Q18: B** — Correct: chemical in the eye calls for immediate flushing at the eyewash for at least 15 minutes, then a report per policy. [VERIFY: osha_glutaraldehyde_best_practices (Eye Protection: for at least 15 minutes)] Why not the others: A delays flushing, which must start at once; C blots instead of flushing and leaves chemical in the eye; D replaces a full 15-minute flush with a quick rinse and skips the report.

<!-- TAG: s2 | OUTLINE: 2.VI.A | TEACH: ch06-safety -->

**Q19.** A technician says the glutaraldehyde room must be safe today because she cannot smell anything. What is wrong with her reasoning?

A. Glutaraldehyde has no odor at any concentration used in health care
B. An odor appears only after the solution drops below its minimum effective concentration
C. Smell is the standard OSHA test, so her reasoning is actually sound
D. Masking scents and differences between people make odor unreliable

### Answer key
**Q19: D** — Correct: some formulations contain a scent that masks the odor and people vary in what they detect, so the absence of odor does not show exposure is controlled. [VERIFY: osha_glutaraldehyde_best_practices (NOTE: lack of an odor does not necessarily mean)] Why not the others: A is false, since glutaraldehyde has a detectable odor at low levels; B ties odor to solution strength, which a test strip measures; C treats smell as a test, which the guide warns against.

<!-- TAG: s2 | OUTLINE: 2.VI.A | TEACH: ch06-safety -->

**Q20.** A container of glutaraldehyde tips over and spreads well beyond a small splash. The technician has not been trained in spill response. What should she do?

A. Mop it up quickly with paper towels and discard them in the regular trash
B. Dilute it with hot water from the sink so the vapor disperses faster
C. Close the doors, alert others, leave and call the spill response team
D. Prop open the door to sterile storage so more air reaches the room

### Answer key
**Q20: C** — Correct: a spill larger than drips or splashes is handled by trained, equipped responders after the area is closed off and others are warned. [VERIFY: osha_glutaraldehyde_best_practices (Large Spills; General Procedures)] Why not the others: A has an untrained worker clean a large spill and sends chemical waste to regular trash; B adds heat and spreads the chemical, raising vapor; D carries vapor into a clean area instead of containing it.

<!-- TAG: s2 | OUTLINE: 2.VI.A | TEACH: ch06-safety -->

## Testing the solution and acting on a failure (2.VI.E, 2.VI.F) {#ch06-mec-testing}

**Why reusable solutions weaken.** A reusable high-level disinfectant loses strength with repeated use and with dilution, because water carried in on wet devices adds volume. [VERIFY: cdc_ds_chemical_disinfectants (instruments are not thoroughly dried and water is carried in)] The *minimum effective concentration (MEC)* is the lowest concentration of the germicide that still delivers its labeled kill. [VERIFY: cdc_ds_glossary (Minimum effective concentration (MEC))] For glutaraldehyde products above 2%, data point to an MEC of about 1.0%–1.5%. [VERIFY: cdc_ds_chemical_disinfectants (1.0%–1.5% glutaraldehyde is the minimum effective concentration)]

**How often to test.** Test the solution with the product's own chemical test strip or monitor each day of use, or more often. [VERIFY: cdc_ds_summary_recommendations (7.aa: each day of use (or more frequently))] CDC ties frequency to use: a solution used daily is tested daily, one used weekly is tested before each use, and one used 30 times a day is tested at every 10th use. [VERIFY: cdc_ds_chemical_disinfectants (used 30 times per day, test each 10th use)] Your department's policy and the IFU set the exact schedule.

**Caring for the strips.** Test strips deteriorate. Date the bottle when you open it and use it only for the period printed on the bottle (120 days is CDC's example). If the strip maker calls for a quality-control check of the strips, do it. [VERIFY: cdc_ds_chemical_disinfectants (dated when opened ... e.g., 120 days)]

**Temperature.** The label's contact time holds only at its labeled temperature, so check and record the solution temperature before each soak. [VERIFY: cdc_ds_methods_table1 (exposure time 12-30 m at ≥20°C)] Automated reprocessors used for heated claims must be able to hold the solution at the right temperature. [VERIFY: cdc_ds_rational_approach_spaulding (FDA-cleared capability to maintain the solution at the appropriate temperature)]

**Corrective actions.**

- **Strip fails (concentration below MEC):** discard the solution. Do not top it off with concentrate. Prepare fresh solution per the IFU, test it, and record both the failure and the new result. [VERIFY: cdc_ds_summary_recommendations (7.aa: Discard the solution ... less than the minimum effective concentration)]
- **Use life reached:** discard the solution on its reuse-life date even if the strip still passes, because strips never extend use life. OPA's reuse life of 14 days is CDC's example. [VERIFY: cdc_ds_summary_recommendations (7.aa: 14 days for ortho-phthalaldehyde)] [VERIFY: cdc_ds_chemical_disinfectants (should not be used to extend the use life)]
- **Temperature out of range:** do not start or count the soak. Bring the solution to its labeled temperature as the IFU directs, or stop and tell the lead tech, and document what happened.
- **Devices already processed:** whether items soaked since the last passing test must be reprocessed is a department-policy decision; report the failure promptly so the lead or infection preventionist can make it.

<!-- FACT-CHECK: temperature corrective action (do not start; bring to labeled temperature; report and document) and reprocessing items after a failed test are taught as department-policy steps | cdc_ds_methods_table1 (12-30 m at ≥20°C); cdc_ds_summary_recommendations 7.aa (document results) -->

### Practice set: testing and corrective action (Q21-Q25)

**Q21.** On day 9 of a glutaraldehyde solution's 14-day use life, its test strip does not change to the pass color. What should the technician do?

A. Keep using it, because the use-life date has not yet been reached
B. Add fresh concentrate to bring it back up, then keep using it
C. Retest with new strips from the bottle until one shows a pass
D. Discard the solution, replace it and document the failed result

### Answer key
**Q21: D** — Correct: a solution below its minimum effective concentration is discarded, and every test result is documented. [VERIFY: cdc_ds_summary_recommendations (7.aa: Discard the solution ... document the results)] Why not the others: A trusts the calendar over a failed concentration test; B tops off a failed solution, which no label allows; C hunts for a pass instead of acting on the failure.

<!-- TAG: s2 | OUTLINE: 2.VI.F | TEACH: ch06-mec-testing -->

**Q22.** A department uses a reusable high-level disinfectant about 30 times a day and, following CDC's example, tests it at every 10th use. How many MEC tests should be logged each day?

A. 3 tests
B. 5 tests
C. 6 tests
D. 10 tests

### Answer key
**Q22: A** — Correct: 30 / 10 = 3 tests a day, one at each 10th use. [VERIFY: cdc_ds_chemical_disinfectants (used 30 times per day, test each 10th use)] Why not the others: B is 30 / 6 = 5, testing every 6th use; C is 30 / 5 = 6, testing every 5th use; D is 30 / 3 = 10, testing every 3rd use.

<!-- TAG: s2 | OUTLINE: 2.VI.E | TEACH: ch06-mec-testing -->

**Q23.** A technician opens a new bottle of high-level disinfectant test strips. Which practice follows CDC guidance?

A. Store the open bottle beside the soaking basin so the strips stay warm
B. Date the bottle when opened and use it within the period on the bottle
C. Use the strips until the bottle is empty, whatever the date on it
D. Count a passing strip as permission to extend the solution's use life

### Answer key
**Q23: B** — Correct: strips deteriorate, so the bottle is dated when opened and used only for the period on the bottle, such as 120 days. [VERIFY: cdc_ds_chemical_disinfectants (dated when opened ... e.g., 120 days)] Why not the others: A exposes the strips to heat and vapor, with no basis in the guidance; C ignores the open-bottle dating that keeps strips accurate; D uses strips to stretch use life, which CDC says they must not do.

<!-- TAG: s2 | OUTLINE: 2.VI.E | TEACH: ch06-mec-testing -->

**Q24.** A manual high-level disinfectant's label claim is 12 minutes at 20 °C. Before the soak, the technician measures the solution at 17 °C. What is the correct response?

A. Hold the soak until the solution reaches the labeled temperature, and document it
B. Start now, since the label temperature applies only to automated reprocessors
C. Start the soak and add 3 minutes for each degree below the label
D. Switch to a low-level disinfectant that is labeled for room temperature

### Answer key
**Q24: A** — Correct: the labeled contact time holds only at the labeled temperature, 20 °C here, so the soak waits until the solution is in range per the IFU, and the event is recorded. [VERIFY: cdc_ds_methods_table1 (exposure time 12-30 m at ≥20°C)] Why not the others: B wrongly limits the temperature requirement to machines; C invents a time-for-temperature trade the label does not give; D drops a semicritical device below its high-level minimum.

<!-- TAG: s2 | OUTLINE: 2.VI.F | TEACH: ch06-mec-testing -->

**Q25.** An OPA solution reaches the end of its 14-day reuse life, yet its test strip still shows a pass. What should the technician do?

A. Keep it one more day, then retest before making a decision
B. Keep using it, since the strip proves enough active ingredient remains
C. Discard it, because a passing strip cannot extend the reuse life
D. Add water to restore its original volume and keep using it

### Answer key
**Q25: C** — Correct: the solution is not used beyond the manufacturer's reuse life, 14 days for OPA in CDC's example, and strips do not extend it. [VERIFY: cdc_ds_summary_recommendations (7.aa: 14 days for ortho-phthalaldehyde)] Why not the others: A keeps an expired solution in service for another day; B lets a strip override the reuse-life limit; D dilutes the solution, which lowers its concentration.

<!-- TAG: s2 | OUTLINE: 2.VI.F | TEACH: ch06-mec-testing -->

## Records after disinfection (2.VI.G) {#ch06-documentation}

Records let the department trace a device back to every patient it reached and prove each step was done. For endoscopes, CDC recommends a log for each procedure that records the patient's name and, when there is one, the medical record number, the procedure, the date, the endoscopist, the reprocessing system used (when more than one could be), and the scope's serial number or other identifier. [VERIFY: cdc_ds_summary_recommendations (7.y)] Test-strip results are documented as well. [VERIFY: cdc_ds_summary_recommendations (7.aa: document the results)]

Many departments' logs also capture the technician who processed the device, the exposure time and solution temperature, and the lot number of the disinfectant. Record whatever your department's form and policy require, completely and at the time you do the work.

<!-- FACT-CHECK: logbook fields beyond CDC 7.y (technician, exposure time, solution temperature, lot number) are printed as department-policy items, not as a CDC list | cdc_ds_summary_recommendations 7.y; HEDGED -->

### Practice set: records (Q26-Q27)

**Q26.** Which set of entries matches the endoscope procedure log CDC recommends?

A. The patient's diagnosis, insurance plan and planned discharge date
B. The technician's shift hours and the room's measured air exchange rate
C. The date and the brand name of the disinfectant, with nothing more
D. Patient name and record number, procedure, date, endoscopist, scope identifier

### Answer key
**Q26: D** — Correct: CDC's log records the patient and record number, the procedure, the date, the endoscopist, the reprocessing system when more than one exists, and the scope's serial number or identifier. [VERIFY: cdc_ds_summary_recommendations (7.y)] Why not the others: A lists billing and clinical details that do not trace a device; B records staffing and room data instead of the patient and the scope; C omits the patient and the scope, so nothing can be traced.

<!-- TAG: s2 | OUTLINE: 2.VI.G | TEACH: ch06-documentation -->

**Q27.** Why does a reprocessing log link each scope's serial number to the patient and the procedure it was used for?

A. To work out the department's monthly chemical spending
B. To trace which patients a scope reached if a problem appears later
C. To decide when the scope is next due for steam sterilization
D. To replace the daily concentration testing of the solution

### Answer key
**Q27: B** — Correct: linking the scope identifier to each patient and procedure lets the department find every patient a scope reached if a reprocessing failure or infection is later found. [VERIFY: cdc_ds_summary_recommendations (7.y)] Why not the others: A is a budgeting task that the log is not designed for; C is set by the device's Spaulding category and its IFU, not by the log; D confuses a device record with the solution's MEC record, which is kept separately.

<!-- TAG: s2 | OUTLINE: 2.VI.G | TEACH: ch06-documentation -->

## Drying, storage and transport after disinfection (2.VI.H) {#ch06-handling}

**Drying.** Water left on or in a disinfected device supports microbial growth. Forced-air drying sharply cuts contamination of stored endoscopes, likely because it removes the wet environment, and after rinsing devices are dried and stored so they are protected from recontamination. [VERIFY: cdc_ds_rational_approach_spaulding (Forced-air drying markedly reduces)] For endoscopes, flush the channels with alcohol, purge them with forced air, and hang the scope vertically to finish drying. [VERIFY: cdc_ds_summary_recommendations (7.u; 7.v)]

**Storage.** Store disinfected devices so they are protected from damage and contamination, for example packaged, or hung in a cabinet as the IFU directs. [VERIFY: cdc_ds_summary_recommendations (7.w)] The water bottle and connecting tube used for flushing during a procedure are sterilized or high-level disinfected at least once a day and refilled with sterile water. [VERIFY: cdc_ds_summary_recommendations (7.x: at least once daily)]

**Preventing cross-contamination.** Keep disinfected devices apart from soiled ones, carry them in closed, clean containers, and label them as clean under your department's system. Some devices are never mixed at any stage: CDC's table, for example, says oral and rectal thermometers are kept separate throughout handling and processing. [VERIFY: cdc_ds_methods_table1 (note 8: Do not mix rectal and oral thermometers)]

**Handling the solutions themselves.** Carry glutaraldehyde in a closed container whose lid fits tightly, keep unused solution tightly covered in a cool, secured, labeled area, and dispose of outdated solution properly. [VERIFY: osha_glutaraldehyde_best_practices (Transportation and Storage of Glutaraldehyde)] Mark each in-use container with its activation or opening date and its discard date, and never use it past either the manufacturer's expiration date or its reuse life. [VERIFY: cdc_ds_summary_recommendations (7.aa: beyond the reuse-life recommended by the manufacturer)]

### Practice set: handling and storage (Q28-Q30)

**Q28.** After the alcohol rinse, why are a flexible endoscope's channels purged with forced air before storage?

A. To warm the scope to the temperature needed for storage
B. To push leftover disinfectant out into the storage cabinet
C. To remove moisture in which waterborne microbes could grow
D. To replace the water rinse that follows the disinfectant soak

### Answer key
**Q28: C** — Correct: forced air removes the moisture that favors bacterial growth and lowers the chance of contamination by waterborne organisms. [VERIFY: cdc_ds_summary_recommendations (7.u)] Why not the others: A invents a storage temperature step that the guidance does not include; B assumes disinfectant is still present, but the water rinse already removed it; D swaps drying for rinsing, and the water rinse is still required.

<!-- TAG: s2 | OUTLINE: 2.VI.H | TEACH: ch06-handling -->

**Q29.** A clinic sends a batch of reusable oral and rectal thermometers to be disinfected. What does CDC's Table 1 say about handling them?

A. Process them together when both receive the same alcohol soak
B. Combine them after disinfection so they store in one container
C. Mix them during transport only, then separate them for storage
D. Keep them separate at every stage of handling and processing

### Answer key
**Q29: D** — Correct: CDC's table notes that oral and rectal thermometers stay apart through every step of handling and processing. [VERIFY: cdc_ds_methods_table1 (note 8: Do not mix rectal and oral thermometers)] Why not the others: A mixes them during processing; B mixes them in storage; C mixes them in transport, and the guidance allows mixing at no stage.

<!-- TAG: s2 | OUTLINE: 2.VI.H | TEACH: ch06-handling -->

**Q30.** A technician needs to move fresh glutaraldehyde solution from the storage area to the disinfection room. How should it be carried?

A. In a closed container with a tight-fitting lid
B. In an open basin so the vapor can vent on the way
C. In an empty labeled bottle that once held detergent
D. In the soaking tray itself, covered with a towel

### Answer key
**Q30: A** — Correct: OSHA's guide calls for a closed container with a tight lid whenever glutaraldehyde is moved, so it cannot spill on the way. [VERIFY: osha_glutaraldehyde_best_practices (Transport glutaraldehyde solution only in closed containers)] Why not the others: B releases vapor into the halls and invites spills; C reuses a container labeled for a different chemical, which defeats hazard labeling; D covers the tray with a towel that neither seals it nor stops a spill.

<!-- TAG: s2 | OUTLINE: 2.VI.H | TEACH: ch06-handling -->
