<!-- drafting-notes
Chapter 9, domain d3c, 60 items, outline 3C1-3C9 (test-plan knowledge k92-k110).
Drafted 2026-10-28/29 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New sources this chapter (tools/refcache/_pending/09.json): medlineplus_cellulitis, medlineplus_sterile_technique (both plain scripted fetches).
Blocked-pages rule: four CDC pages (steam sterilization, sterilizing practices, environmental cleaning procedures,
NNDSS case surveillance) refused scripted fetches; they were not used. Autoclave temperatures and times, spore-test
frequency, cleaning order and state reportable lists are therefore taught hedged ("per the manufacturer", "per your
facility", "check your state health department") and no item is keyed on them. See sme/09-infection-control-safety.md.
High-risk rows 17 (OSHA BBP values), 18 (PPE order) and 19 (hand hygiene) are cleared in the sme ledger.
Figures F4 and F5 are placed with the lines from figures/SOURCES.md. No fictional names; roles only.
Logs (k110) are taught inside the cleaning and sterilization sections.
-->

# Chapter 9: Infection Control and Safety

A patient who sits on your exam table is trusting that the room, the instruments and the hands touching them will not make anyone sick. Infection control is how a medical assistant keeps that trust, and it protects you as well, because blood, used needles and strong cleaning chemicals are part of every working day. Exam questions in this area test the reason behind each rule as much as the rule itself. This chapter starts with how germs move from person to person, then works through precautions, protective equipment, hand hygiene, cleaning, sterilization, chemical safety, waste and the steps to take after an exposure.

Everything below is what the exam expects a CCMA to know. Your facility's exposure control plan, its written procedures, each product's instructions and your state's rules govern real practice.

## Microorganisms and the chain of infection (3C1) {#ch09-chain-of-infection}

**Kinds of germs.** Microorganisms are living things too small to see without a microscope. The groups that cause human disease are bacteria, viruses, fungi and parasites. [VERIFY: medlineplus_germs_hygiene (What are germs?)] They turn up in air, water and soil, on our skin and inside our bodies.

**Pathogens and nonpathogens.** A *pathogen* is a microorganism capable of causing disease. A *nonpathogen* lives on or in a person without causing illness, and some of these residents even help keep us healthy. [VERIFY: medlineplus_germs_hygiene (Many germs live in and on our bodies without causing harm)] Location changes the picture. Bacteria that are harmless on unbroken skin can start an infection once a cut, crack or ulcer lets them into the tissue underneath. [VERIFY: medlineplus_cellulitis (Causes)] That is why the skin is prepped before an injection and why broken skin is treated as an entry route in the rules later in this chapter.

**What helps germs grow.** Moisture favors bacterial growth, which is one reason reprocessed equipment is dried thoroughly before storage. [VERIFY: cdc_ds_rational_approach_spaulding (forced-air drying removes the wet environment)] Leftover organic material such as blood or tissue shelters microorganisms and keeps germicides from reaching them, so visible soil always comes off first. [VERIFY: cdc_ds_cleaning (Cleaning)] Some bacteria, including the cause of *C. difficile* infection, can form spores, a dormant coated form that survives on surfaces for months. [VERIFY: cdc_hand_hygiene_hcp_expanded (C. difficile spores live on surfaces for months)]

**Six links.** Public health teaching pictures disease spread as a chain with six links, and Figure F4 lays them out in order. [VERIFY: cdc_chain_of_infection (Section 10: Chain of Infection)]

1. **Infectious agent:** the germ that causes the disease.
2. **Reservoir:** the habitat where the germ normally survives and reproduces, which may be a person, an animal or something in the environment such as soil or water. A person can serve as a reservoir with no symptoms at all. Such a *carrier* can spread the germ, and because carriers do not realize they are infected they rarely take steps to protect others. [VERIFY: cdc_chain_of_infection (carrier is a person with inapparent infection)]
3. **Portal of exit:** the route the germ uses to get out, usually from wherever the germ lives in the body. Flu viruses leave in respiratory secretions, many intestinal germs leave in stool, and hepatitis B can leave in blood through a cut or a needle. [VERIFY: cdc_chain_of_infection (Portal of exit)]
4. **Mode of transmission:** the route the germ takes to its next host (see below).
5. **Portal of entry:** how the germ gets inside its next host, often matching the way it left the old one, such as respiratory to respiratory, or stool to mouth on unwashed hands. [VERIFY: cdc_chain_of_infection (Portal of entry)]
6. **Susceptible host:** someone who can become infected. Young or old age, chronic illness, immune-suppressing medicines and a lack of immunity all increase a person's risk. [VERIFY: cdc_chain_of_infection (Host)]

**Ways germs travel.** *Direct* transmission moves the germ straight from its reservoir to a new host:

- **Direct contact:** skin on skin, kissing or sexual contact, or touching contaminated soil.
- **Droplet spread:** the heavy spray from a cough, sneeze or conversation, which lands within a few feet. Whooping cough (pertussis) and meningococcal disease move this way. [VERIFY: cdc_chain_of_infection (Droplet spread)]

*Indirect* transmission relies on something in between:

- **Airborne:** very small dried particles, called droplet nuclei, or dust that hang in the air for a long time and can drift some distance. Measles has reached children who entered a provider's waiting room after the sick child had already gone. [VERIFY: cdc_chain_of_infection (Airborne)]
- **Vehicle:** food, water, blood products or a *fomite*, meaning any contaminated object, such as bedding, an instrument or a blood pressure cuff passed from patient to patient. [VERIFY: cdc_chain_of_infection (Vehicles ... fomites)]
- **Vector:** a living creature that carries the germ, such as a mosquito, tick or flea. [VERIFY: cdc_chain_of_infection (Vectors)]

**Breaking the chain.** Interrupt any single link and the germ cannot reach its next host. [VERIFY: cdc_chain_of_infection (Implications for public health)] Treatment works against the agent. Cleaning and disinfecting deal with reservoirs and vehicles. Isolation, hand hygiene and masks block transmission. Gloves, gowns and masks cover the ways out and in, and vaccines make the host resistant. [VERIFY: cdc_chain_of_infection (Vaccinations promote development of specific antibodies)] Almost every rule in the rest of this chapter is one of these chain breakers.

![Figure F4. The six links of the chain of infection, each with one way to break it (adapted from CDC teaching).](../figures/src/f04-chain-of-infection.svg "Figure F4"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: germs and how they spread (Q1-Q6)

**Q1.** A patient with influenza coughs, and the virus leaves her body in the spray from her airway. In the chain of infection, her respiratory tract is serving as which link?

A. Reservoir
B. Mode of transmission
C. Portal of exit
D. Susceptible host

### Answer key
**Q1: C** — Correct: the portal of exit is the route out of the host, and flu viruses leave through respiratory secretions. [VERIFY: cdc_chain_of_infection (Portal of exit)] Why not the others: A is the infected person in whom the virus lives and multiplies, not the way out; B is the cough spray carrying the virus onward; D is whoever might catch it next.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-chain-of-infection -->

**Q2.** A blood pressure cuff used on a patient with a skin infection is placed on the next patient without being cleaned, and the second patient later develops the same infection. Which mode of transmission does this describe?

A. Indirect transmission by a fomite
B. Droplet spread over a short distance
C. Transmission by an insect vector
D. Airborne spread by droplet nuclei

### Answer key
**Q2: A** — Correct: an object that ferries a germ from one person to another is a fomite, which makes this indirect transmission by a vehicle. [VERIFY: cdc_chain_of_infection (Vehicles ... fomites)] Why not the others: B needs a cough, sneeze or speech spray; C requires an insect or other animal to carry the germ; D needs tiny particles floating in the air, not a shared cuff.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-chain-of-infection -->

**Q3.** Giving a patient a recommended vaccine interrupts the chain of infection at which link?

A. The infectious agent itself
B. Susceptible host
C. Portal of exit
D. Reservoir

### Answer key
**Q3: B** — Correct: a vaccine builds specific immunity, so the person stops being a susceptible host. [VERIFY: cdc_chain_of_infection (Vaccinations promote development of specific antibodies)] Why not the others: A is attacked by treating the infection, for example with an antibiotic; C is covered with barriers such as a mask on the sick person; D is handled by treating carriers or decontaminating the source.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-chain-of-infection -->

**Q4.** A child with measles left the waiting room an hour ago, yet another unvaccinated child who arrived later becomes infected. Which mode of transmission best explains this?

A. Airborne particles that stayed suspended in the room
B. Droplets that fell within a few feet of the sick child
C. Direct skin-to-skin contact between the two children
D. A vehicle such as contaminated food or water

### Answer key
**Q4: A** — Correct: droplet nuclei are tiny enough to stay airborne long after the source has gone, which is how measles reached a child who came in later. [VERIFY: cdc_chain_of_infection (Airborne)] Why not the others: B drop to the floor within a few feet and do not linger after the source leaves; C requires the children to touch; D requires shared food or water, which the scenario never mentions.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-chain-of-infection -->

**Q5.** A patient asks why the bacteria that normally live on her skin never bothered her until she scraped her leg, which is now infected. Which explanation is accurate?

A. The scrape killed her protective skin bacteria and let viruses take their place
B. Skin bacteria change into a different, more harmful species once they touch the blood
C. Many skin bacteria do no harm on intact skin but can infect tissue through a break
D. Skin bacteria cause infection whenever body temperature rises above normal

### Answer key
**Q5: C** — Correct: everyday skin bacteria are usually harmless, but a break in the skin lets them reach the tissue below and cause infection. [VERIFY: medlineplus_cellulitis (Causes)] Why not the others: A mixes up bacteria and viruses and invents a swap; B describes a change bacteria do not make; D treats fever as the cause of infection when it is a result of one.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-chain-of-infection -->

**Q6.** A coworker feels completely well, but testing shows she harbors a pathogen she could pass to others. Which term describes her?

A. Vector
B. Fomite
C. Carrier
D. Vehicle of infection

### Answer key
**Q6: C** — Correct: a carrier is infected without obvious illness and can still spread the germ, often because she does not know to protect others. [VERIFY: cdc_chain_of_infection (carrier is a person with inapparent infection)] Why not the others: A is a living creature such as an insect, not an infected person; B is a contaminated object; D is a nonliving carrier such as food, water or blood products.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-chain-of-infection -->

## Recognizing infection and protecting the community (3C2) {#ch09-infectious-disease}

**Signs and symptoms.** You will not diagnose infections, but you are often the first person to see them, and you report what you find. At a wound or a patch of skin, look for spreading redness, warmth, swelling, tenderness or pain, and pus or other drainage. Signs that involve the whole body include fever with chills and sweats, fatigue, aching muscles and swollen glands close to the affected area. [VERIFY: medlineplus_cellulitis (Symptoms)] [VERIFY: medlineplus_cellulitis (Exams and Tests)] Chart exactly what you observe (where, how large, what color, what kind of drainage, the temperature) and tell the provider before the patient goes home.

**Screening at the front door.** CDC's core practices ask clinics to identify possibly contagious patients at their first contact with staff. Keep tissues, masks and hand sanitizer at the entrance, post cough-etiquette signs, and move a patient with respiratory symptoms away from others as soon as space permits. [VERIFY: cdc_core_ipc_practices (5e. Minimizing Potential Exposures)] A patient who may need transmission-based precautions waits in a single exam room rather than the lobby. [VERIFY: cdc_core_ipc_practices (6. Transmission-Based Precautions)] When respiratory viruses are spreading widely in the community, a facility may ask everyone to wear a mask on entry. [VERIFY: cdc_core_ipc_practices (higher levels of community respiratory virus transmission)]

**When you are the one who is sick.** Staff with fever, cough, vomiting, diarrhea or a draining skin sore are encouraged to stay home and to let a supervisor or occupational health know, following the facility's sick-leave policy. Health care workers are also expected to be vaccinated, or to show proof of immunity, against the vaccine-preventable diseases that CDC and its immunization advisory committee recommend. [VERIFY: cdc_core_ipc_practices (8. Occupational Health)]

**Reportable diseases.** Certain diseases are serious enough that the health department needs to know about every case so it can trace the source and stop spread. Which diseases must be reported, by whom and how fast is set by state and local law, so the list differs from state to state; check your state health department's current list and follow your office's reporting procedure. In most clinics the provider or a designated staff member files the report. Your part is to know reporting exists, keep the chart complete and route results as your office directs.

**Describing how much disease is present.** Epidemiologists use a few standard terms: [VERIFY: cdc_epi_lesson1_s11 (Level of disease)]

- **Endemic:** the usual, steady amount of a disease in a given area.
- **Sporadic:** cases that show up rarely and without a pattern.
- **Epidemic:** a rise, often sudden, in cases beyond the usual number for that population. **Outbreak** has the same meaning but is often used for a smaller area.
- **Pandemic:** an epidemic that has crossed into several countries or continents and affects large numbers of people.

**Controlling epidemics and pandemics.** An epidemic needs enough susceptible people and a germ that moves easily between them. [VERIFY: cdc_epi_lesson1_s11 (Epidemics occur when an agent and susceptible hosts are present)] The tools against it target the same chain links: case reporting so health departments can find sources, vaccination, isolation and masking, hand hygiene, and cleaning. In a public health emergency, follow the current CDC and health department guidance your facility adopts, because that guidance is revised as more is learned.

### Practice set: recognizing infection and protecting the community (Q7-Q11)

**Q7.** While removing a dressing, the medical assistant sees that the skin around a patient's wound is red, warm, swollen and tender, with cloudy drainage. What should the medical assistant do?

A. Document the findings and report them to the provider before the patient leaves
B. Reassure the patient that these changes are a normal part of wound healing
C. Apply antibiotic ointment from the supply cabinet and put on a fresh, larger dressing
D. Tell the patient the wound has cellulitis and schedule a follow-up visit

### Answer key
**Q7: A** — Correct: redness, warmth, swelling, tenderness and drainage point to infection, so the medical assistant charts them and alerts the provider. [VERIFY: medlineplus_cellulitis (Exams and Tests)] Why not the others: B brushes aside findings the provider needs to see; C treats the wound without an order; D names a diagnosis, which is beyond the medical assistant's role.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-infectious-disease -->

**Q8.** A town normally sees a few cases of a stomach illness each month, but 40 people at a single school fall ill in one week. Which term best fits this local rise in cases?

A. Endemic level
B. Sporadic cases
C. Pandemic
D. Outbreak

### Answer key
**Q8: D** — Correct: a jump in cases above the expected number is an epidemic, and when it is confined to a limited area such as one school it is usually called an outbreak. [VERIFY: cdc_epi_lesson1_s11 (Outbreak carries the same definition of epidemic)] Why not the others: A is the town's usual few cases a month; B describes rare cases with no pattern; C requires spread across several countries or continents.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-infectious-disease -->

**Q9.** Over several years, a clinic records only an occasional case of a certain disease, with long, unpredictable gaps between cases. Which term describes this pattern?

A. Endemic disease
B. Pandemic
C. Epidemic
D. Sporadic cases

### Answer key
**Q9: D** — Correct: sporadic describes a disease that shows up infrequently and irregularly. [VERIFY: cdc_epi_lesson1_s11 (Sporadic)] Why not the others: A is the usual, steady level of a disease in an area; B is an epidemic that has spread across countries or continents; C is a rise in cases above the expected number.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-infectious-disease -->

**Q10.** During respiratory virus season, a patient checks in at the front desk with a fever and a frequent cough. What should the medical assistant do first?

A. Offer a mask and room the patient away from others as soon as possible
B. Seat the patient near the entrance of the waiting room for fresh air
C. Ask the patient to wait in the waiting room until a provider is free
D. Have the patient remove any mask so staff can assess skin and lip color more easily

### Answer key
**Q10: A** — Correct: a patient with respiratory symptoms gets a mask and tissues and is separated from others as soon as space allows, ideally in an exam room. [VERIFY: cdc_core_ipc_practices (5e. Minimizing Potential Exposures)] Why not the others: B leaves a coughing patient in shared space; C lengthens everyone's exposure in the lobby; D removes the source control that limits spread.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-infectious-disease -->

**Q11.** A medical assistant wakes up with a fever and has vomited twice. What is the appropriate action?

A. Stay home and report the illness to the supervisor as the sick-leave policy directs
B. Come to work wearing a mask and two pairs of gloves for the whole shift
C. Work at the front desk without mentioning the symptoms to anyone
D. Take a fever reducer at home so her temperature is normal by the time the shift starts

### Answer key
**Q11: A** — Correct: workers with signs of an acute infectious illness such as fever or vomiting are encouraged to stay home and report it so they do not infect patients or coworkers. [VERIFY: cdc_core_ipc_practices (8. Occupational Health)] Why not the others: B still brings a contagious worker into the building; C hides a risk from the people who manage employee health; D hides the fever without making her any less contagious.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-infectious-disease -->

## Standard, universal and transmission-based precautions (3C1) {#ch09-precautions}

**Universal precautions** came first, in the 1980s, after HIV and hepatitis B made health care workers' risk from blood clear. OSHA's bloodborne pathogens rule still defines the idea: every worker handles human blood, and certain body fluids, on the assumption that they carry HIV, hepatitis B or another bloodborne germ. [VERIFY: osha_29cfr1910_1030 (b) Universal Precautions] When one body fluid cannot be told apart from another, they are all treated as possibly infectious. [VERIFY: osha_29cfr1910_1030 (d)(1)]

**Standard precautions** are CDC's wider approach from its 2007 isolation guideline. They merge universal precautions with an older system called body substance isolation, and they assume that blood, any body fluid, secretions and excretions (sweat excepted), broken skin and mucous membranes may all carry germs. [VERIFY: cdc_isolation_precautions_2007 (III.A. Standard Precautions)] You use them with every patient at every encounter, diagnosis or not. [VERIFY: cdc_standard_precautions (used for all patient care)] Universal precautions mainly guarded workers against bloodborne disease; standard precautions add practices that guard patients from germs carried on staff hands and shared equipment. [VERIFY: cdc_isolation_precautions_2007 (these new elements of Standard Precautions focus on protection of patients)]

What standard precautions include: [VERIFY: cdc_core_ipc_practices (5. Standard Precautions)]

- Hand hygiene.
- Protective equipment matched to the exposure you expect. Drawing blood may call for gloves alone, while a task that could splash also needs eye and face protection. [VERIFY: cdc_isolation_precautions_2007 (performing venipuncture ... only gloves may be needed)]
- Respiratory hygiene and cough etiquette for anyone with respiratory symptoms.
- Safe injection practices: a fresh needle and fresh syringe each time a vial is entered, needles and syringes used on one patient only, and single-dose vials kept to one patient. [VERIFY: cdc_core_ipc_practices (5c. Injection and Medication Safety)]
- Cleaning and disinfecting the care environment, and reprocessing reusable equipment before the next patient.
- Careful handling of sharps and of soiled linen.

**Transmission-based precautions** form a second layer, added on top of standard precautions for patients who have, or may have, certain germs. [VERIFY: cdc_transmission_based_precautions (second tier of basic infection control)] There are three kinds:

| Type | Used for | What changes in an outpatient clinic |
|---|---|---|
| Contact | Germs passed by touching the patient or nearby surfaces, such as drug-resistant skin bacteria | Room the patient quickly; staff wear a gown plus gloves for every touch of the patient or the room; use a dedicated or disinfected cuff and other equipment; disinfect the room before the next patient uses it |
| Droplet | Germs in large respiratory droplets from coughing, sneezing or talking | Patient wears a mask; room the patient quickly; staff mask on entering the room |
| Airborne | Germs that float in the air, such as tuberculosis, measles, chickenpox and widespread shingles | Patient wears a mask; use an airborne infection isolation room when one exists, otherwise a single room with its door shut; staff wear a fit-tested N95 or a higher-level respirator |

[VERIFY: cdc_transmission_based_precautions (Contact Precautions; Droplet Precautions; Airborne Precautions)] For measles and chickenpox, a coworker who is not immune should not go into the room if an immune colleague can do the task. [VERIFY: cdc_transmission_based_precautions (Restrict susceptible healthcare personnel)] Hang the precaution sign your facility uses on the door so anyone who enters knows what to put on.

### Practice set: standard, universal and transmission-based precautions (Q12-Q17)

**Q12.** Standard precautions are used for which patients?

A. Patients whose charts list HIV or hepatitis B
B. Each patient at each visit, whatever the diagnosis
C. Patients already placed on contact, droplet or airborne precautions
D. Patients who report fever, rash or cough at check-in

### Answer key
**Q12: B** — Correct: standard precautions are used in the care of all patients, whether or not an infection is known or suspected. [VERIFY: cdc_isolation_precautions_2007 (III.A. Standard Precautions)] Why not the others: A protects only against known infections and misses undiagnosed carriers; C mistakes standard precautions for the second layer added on top; D waits for symptoms, yet many infectious patients have none.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-precautions -->

**Q13.** Under standard precautions, which body substance is the one exception that is not treated as potentially infectious?

A. Sweat
B. Saliva
C. Urine
D. Wound drainage

### Answer key
**Q13: A** — Correct: standard precautions treat blood, body fluids, secretions and excretions as possible germ sources and name sweat as the exception. [VERIFY: cdc_isolation_precautions_2007 (III.A. Standard Precautions)] Why not the others: B is a secretion; C is an excretion; D is a fluid from broken skin, so standard precautions cover all three.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-precautions -->

**Q14.** A patient on contact precautions for a drug-resistant wound infection needs vital signs. Which approach is correct?

A. Wear a fit-tested N95 respirator and leave the gloves off
B. Wear a gown and gloves, and use a dedicated or disinfected blood pressure cuff
C. Wear a surgical mask and goggles, and borrow the shared cuff hanging in the hallway
D. Wear gloves, then keep them on to take vitals on the next patient

### Answer key
**Q14: B** — Correct: contact precautions mean a gown and gloves for any touch of the patient or the room, plus equipment that is dedicated to the patient or disinfected between uses. [VERIFY: cdc_transmission_based_precautions (Contact Precautions)] Why not the others: A guards the airway, which is not this germ's route, and leaves the hands bare; C skips the gown and gloves and shares an unclean cuff; D carries the germ straight to the next patient.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-precautions -->

**Q15.** A patient with a weeks-long cough, night sweats and weight loss is suspected of having tuberculosis. The clinic has no airborne infection isolation room. What should the medical assistant do?

A. Seat the patient in the waiting room with a box of tissues
B. Mask the patient and place him in a single room with the door shut
C. Put on a gown and gloves and leave the exam room door open for airflow
D. Send the patient home to return when an isolation room is available

### Answer key
**Q15: B** — Correct: tuberculosis is airborne, and without an isolation room the patient is masked and kept in a single room with the door shut until transfer or discharge. [VERIFY: cdc_transmission_based_precautions (Airborne Precautions)] Why not the others: A leaves an airborne germ in shared air; C uses contact precautions and lets the room air escape; D sends away a possibly contagious patient without evaluation.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-precautions -->

**Q16.** How do universal precautions differ from standard precautions?

A. Universal precautions focused on blood and certain fluids, and standard precautions cover nearly all body substances
B. Universal precautions are used in hospitals, while standard precautions are used in outpatient clinics
C. Universal precautions replaced standard precautions when CDC updated its isolation guideline
D. Universal precautions are used for airborne diseases, while standard precautions are used for diseases spread by contact

### Answer key
**Q16: A** — Correct: universal precautions treated blood and certain fluids as infectious for bloodborne germs, and standard precautions widened that to nearly every body substance, broken skin and mucous membranes. [VERIFY: cdc_isolation_precautions_2007 (Standard Precautions combine the major features of Universal Precautions)] Why not the others: B invents a split by setting, since standard precautions apply in every setting; C reverses the history, because standard precautions grew out of universal precautions; D confuses both with transmission-based precautions.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-precautions -->

**Q17.** A child is suspected of having pertussis (whooping cough), which spreads by respiratory droplets. Which precautions apply when the medical assistant rooms the child?

A. An N95 respirator for staff and an airborne infection isolation room
B. A gown and gloves for staff, with no mask needed for anyone
C. Standard precautions alone, since children are rarely contagious
D. A mask on the child, prompt rooming, and a mask for staff entering the room

### Answer key
**Q17: D** — Correct: droplet precautions put a mask on the patient as source control, room the patient promptly and have staff mask when they enter. [VERIFY: cdc_transmission_based_precautions (Droplet Precautions)] Why not the others: A describes airborne precautions, more than droplet spread calls for; B describes contact precautions and leaves the airway open; C ignores the droplet risk from a coughing child.

<!-- TAG: d3c | OUTLINE: 3C1 | TEACH: ch09-precautions -->

## The OSHA bloodborne pathogens standard (3C2) {#ch09-bbp-standard}

The federal Occupational Safety and Health Administration (OSHA) writes rules that protect workers. Its Bloodborne Pathogens Standard (found at 29 CFR 1910.1030) covers any employee who, in the normal course of the job, may reasonably expect to touch blood or other potentially infectious materials. [VERIFY: osha_29cfr1910_1030 (a) Scope] Hepatitis B, hepatitis C and HIV are the three bloodborne viruses health care workers hear about most. [VERIFY: cdc_niosh_bloodborne_risk (At a glance)]

**Other potentially infectious materials (OPIM).** Besides blood, OSHA lists semen and vaginal secretions; cerebrospinal, joint (synovial), pleural, pericardial, peritoneal and amniotic fluids; saliva during dental work; any fluid with visible blood in it; and any fluid you cannot identify. Unfixed human tissue and organs are included too. [VERIFY: osha_29cfr1910_1030 (b) Other Potentially Infectious Materials] Urine, tears and sweat are not on the list unless blood can be seen in them, though standard precautions still call for gloves when you handle them.

**The exposure control plan.** An employer whose staff face this exposure needs a written plan. It lists which job titles and duties carry exposure (judged as if no PPE were worn), explains how each part of the rule is put into practice, and sets out how an exposure incident is investigated. [VERIFY: osha_29cfr1910_1030 (c)(1)(ii) and (c)(2)] Staff must have access to a copy. The plan gets a review and update no less than once a year, and earlier whenever new tasks, new procedures, new exposed positions or safer devices come along. [VERIFY: osha_29cfr1910_1030 (c)(1)(iv)]

**Controls, from strongest to weakest:**

- **Engineering controls** take the hazard away or wall it off: sharps containers, self-sheathing needles, needles with built-in injury protection and needleless systems. [VERIFY: osha_29cfr1910_1030 (b) Engineering controls] The employer inspects these on a set schedule and maintains or replaces them so they keep working. [VERIFY: osha_29cfr1910_1030 (d)(2)(ii)]
- **Work practice controls** change the way a task is performed; the ban on two-handed needle recapping is the classic example. [VERIFY: osha_29cfr1910_1030 (b) Work Practice Controls]
- **Personal protective equipment**, such as masks, gloves, gowns, face shields, eye protection and resuscitation masks, comes from the employer and costs the worker nothing. [VERIFY: osha_29cfr1910_1030 (d)(3)(i)]

**Rules for the work area.** Where exposure is reasonably likely, staff may not eat, drink, smoke, put on cosmetics or lip balm, or handle contact lenses. [VERIFY: osha_29cfr1910_1030 (d)(2)(ix)] No food or drink goes in a refrigerator, freezer, cabinet, shelf or countertop that holds blood or OPIM. [VERIFY: osha_29cfr1910_1030 (d)(2)(x)] Pipetting or suctioning blood by mouth is banned. [VERIFY: osha_29cfr1910_1030 (d)(2)(xii)] Used needles are not bent, recapped or taken off the syringe. When a specific procedure truly requires it, the step must use a mechanical device or a one-hand method, and shearing or snapping a used needle is never allowed. [VERIFY: osha_29cfr1910_1030 (d)(2)(vii)] After blood or OPIM touches your skin, wash with soap and water at once; if it reaches a mucous membrane, flush with water. [VERIFY: osha_29cfr1910_1030 (d)(2)(vi)]

**Hepatitis B vaccine.** Each employee with occupational exposure must be offered the hepatitis B vaccine series free of charge, after training and no later than 10 working days after first being assigned to the job, unless the worker already completed the doses, antibody testing shows immunity, or the vaccine is medically contraindicated for that person. [VERIFY: osha_29cfr1910_1030 (f)(2)(i)] A worker who declines signs OSHA's declination statement and may still accept the vaccine later while still covered by the rule. [VERIFY: osha_29cfr1910_1030 (f)(2)(iii)-(iv)]

**Training and records.** Training happens when a worker is first assigned exposure tasks, then yearly (within twelve months of the previous session), and again whenever tasks change. [VERIFY: osha_29cfr1910_1030 (g)(2)(ii)] An employee's exposure medical records stay confidential and are kept for as long as the person works there plus another 30 years. [VERIFY: osha_29cfr1910_1030 (h)(1)(iv)]

### Practice set: the OSHA bloodborne pathogens standard (Q18-Q22)

**Q18.** Under the OSHA Bloodborne Pathogens Standard, how often must a medical office review and update its written exposure control plan?

A. Whenever an OSHA inspector asks to see a copy during a visit
B. After each exposure incident, with no other set schedule
C. Every five years, at the time the office's business license comes up for renewal
D. At least annually and whenever exposure-related tasks or positions change

### Answer key
**Q18: D** — Correct: OSHA requires a fresh review at least yearly, plus any time duties, procedures or exposed positions change. [VERIFY: osha_29cfr1910_1030 (c)(1)(iv)] Why not the others: A links the review to an inspector's visit instead of a calendar; B skips the yearly review the rule requires; C stretches the interval to five times the required length.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-bbp-standard -->

**Q19.** A newly hired medical assistant will draw blood as part of her job. Within how many working days of her initial assignment must the employer offer her the hepatitis B vaccine series?

A. 5 days
B. 10 days
C. 15 days
D. 30 days

### Answer key
**Q19: B** — Correct: OSHA requires the series to be offered free of charge, after training, no later than 10 working days after the worker is first assigned. [VERIFY: osha_29cfr1910_1030 (f)(2)(i)] Why not the others: A is half the period the rule actually sets; C and D let a newly exposed worker go unprotected for longer than the rule permits.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-bbp-standard -->

**Q20.** Which is an example of an engineering control under the OSHA Bloodborne Pathogens Standard?

A. A written policy that forbids two-handed recapping of needles
B. Disposable gloves worn while performing a fingerstick
C. A needle whose built-in shield slides over it after use
D. Yearly training on how bloodborne pathogens are spread

### Answer key
**Q20: C** — Correct: engineering controls remove or isolate the hazard, and self-sheathing needles and other sharps with built-in injury protection are OSHA's own examples. [VERIFY: osha_29cfr1910_1030 (b) Engineering controls] Why not the others: A alters how the task is performed, making it a work practice control; B is personal protective equipment; D is required training, not a device.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-bbp-standard -->

**Q21.** A medical assistant wants to keep her lunch in the laboratory refrigerator, which also holds patient blood specimens. What is the correct response?

A. This is not permitted, because food cannot be stored where blood or OPIM are kept
B. This is permitted as long as the lunch is sealed inside a zip-top plastic bag first
C. This is permitted if the lunch sits on a separate shelf from the tubes
D. This is permitted if the lunch is labeled with the employee's name

### Answer key
**Q21: A** — Correct: OSHA forbids keeping food or drink in any refrigerator that holds blood or other potentially infectious materials. [VERIFY: osha_29cfr1910_1030 (d)(2)(x)] Why not the others: B, C and D each try to keep the lunch apart inside that same refrigerator, but the rule bars food from it regardless of bag, shelf or label.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-bbp-standard -->

**Q22.** Which of these is listed by OSHA as an "other potentially infectious material"?

A. Cerebrospinal fluid
B. Tears with no visible blood
C. Sweat from a patient's forehead
D. Urine with no visible blood

### Answer key
**Q22: A** — Correct: cerebrospinal fluid is one of the body fluids OSHA names in its definition of other potentially infectious material. [VERIFY: osha_29cfr1910_1030 (b) Other Potentially Infectious Materials] Why not the others: B, C and D are not on OSHA's list unless blood can be seen in them, although standard precautions still guide their handling.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-bbp-standard -->

## Personal protective equipment: choosing, donning and doffing (3C3) {#ch09-ppe}

**Match the PPE to the task.** Choose equipment for the contact you expect, not for the diagnosis on the chart. [VERIFY: cdc_core_ipc_practices (5d. Risk Assessment with Appropriate Use of Personal Protective Equipment)]

- **Gloves:** any time your hands may meet blood or other infectious material, mucous membranes, broken skin, possibly soiled skin or soiled equipment.
- **Gown:** when blood, body fluids, secretions or excretions could reach your skin or clothes.
- **Mask plus eye protection, or a face shield:** for any task that could splash or spray fluid toward the eyes, nose or mouth. OSHA's examples of eye protection are goggles, glasses with solid side pieces, or a full face shield down to the chin. [VERIFY: osha_29cfr1910_1030 (d)(3)(x)]
- **Respirator (fit-tested N95 or better):** for airborne precautions.

Gloves and gowns belong to one patient and one task. Take them off when the task ends or when they get soiled, never carry them to a second patient, and never wash gloves so you can wear them again. [VERIFY: cdc_core_ipc_practices (5d. Do not wash gloves for the purpose of reuse)] Change gloves if they tear or get heavily soiled, and when you move from a soiled area of a patient's body to a clean area. [VERIFY: cdc_hand_hygiene_hcp_expanded (When to change gloves and clean hands)] PPE is the last line of defense; it works best on top of the engineering controls and work practice controls described earlier.

**Donning.** Figure F5 shows CDC's order for putting PPE on and its two example orders for taking it off. To put it on: [VERIFY: cdc_ppe_sequence (Sequence for putting on PPE)]

1. **Gown first.** Make sure it wraps your torso from the neck down to the knees and your arms to the ends of the wrists, then fasten it behind the neck and at the waist.
2. **Mask or respirator.** Fasten its ties or elastic, press the flexible strip to the bridge of the nose, and fit it snugly below the chin. Fit-check a respirator.
3. **Goggles or face shield,** adjusted over the eyes and face.
4. **Gloves last,** with the glove cuffs over the sleeves of the gown.

**Doffing.** Assume the outside of everything you are wearing is dirty. CDC shows more than one safe order. Its first example: [VERIFY: cdc_ppe_sequence (How to safely remove PPE, Example 1)]

1. **Gloves.** Grip one glove at the palm using the opposite gloved hand, peel the glove away and keep it balled in the gloved hand. Then hook two bare fingers inside the cuff of the remaining glove and peel it down over the first, so your skin meets only glove interiors.
2. **Eye protection.** Lift goggles or a face shield away by the band or earpieces at the back of the head, not by the front.
3. **Gown.** Untie it, ease it forward off your shoulders handling only its inner surface, and fold it in on itself into a bundle with the dirty side hidden.
4. **Mask or respirator.** Take hold of the lower ties or elastic first, then the upper ones, and lift it off without touching the front.
5. **Hand hygiene** immediately.

In CDC's second example, the gown and gloves come off together, with the gloves peeled away inside the rolled gown, then eye protection, then the mask, then hand hygiene. [VERIFY: cdc_ppe_sequence (Example 2)] Either order is acceptable; use the one your facility trains. Everything comes off before you step out of the patient's room except a respirator, which you remove once you are outside with the door shut. If your hands get soiled partway through, clean them before the next step. [VERIFY: cdc_ppe_sequence (Remove the respirator after leaving the patient room)]

![Figure F5. The CDC order for putting on PPE, and CDC's two example orders for taking it off.](../figures/src/f05-ppe-don-doff.svg "Figure F5"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: personal protective equipment (Q23-Q28)

**Q23.** Following CDC's donning sequence, which item of PPE does the medical assistant put on first?

A. Gloves
B. Goggles
C. Mask
D. Gown

### Answer key
**Q23: D** — Correct: CDC's donning order begins with the gown and finishes with gloves, with the mask second and eye protection third. [VERIFY: cdc_ppe_sequence (Sequence for putting on PPE)] Why not the others: A goes on at the end so the cuffs can cover the sleeves; B is step three; C is step two, after the gown is tied.

<!-- TAG: d3c | OUTLINE: 3C3 | TEACH: ch09-ppe -->

**Q24.** Using the first doffing example in CDC's guidance, which item does the medical assistant remove first after caring for a patient?

A. Gown
B. Gloves
C. Mask
D. Goggles

### Answer key
**Q24: B** — Correct: in CDC's first example the gloves, which are the dirtiest item, come off first, followed by eye protection, then the gown, then the mask. [VERIFY: cdc_ppe_sequence (How to safely remove PPE, Example 1)] Why not the others: A is third in this example; C is last; D comes off second, once the hands are free of the soiled gloves.

<!-- TAG: d3c | OUTLINE: 3C3 | TEACH: ch09-ppe -->

**Q25.** A medical assistant wore an N95 respirator, gown, gloves and face shield while caring for a patient under airborne precautions. When should the respirator be removed?

A. First, before the gloves, while still standing at the bedside
B. In the room, right after the gown and before the gloves
C. Once she is outside the room and the door is shut
D. At any point, as long as her hands look clean at the time

### Answer key
**Q25: C** — Correct: every other item comes off inside the room, but the respirator stays on until the worker is outside with the door shut. [VERIFY: cdc_ppe_sequence (Remove the respirator after leaving the patient room)] Why not the others: A and B take away airway protection while she is still breathing the room's air; D ignores both the order and the contaminated front of the respirator.

<!-- TAG: d3c | OUTLINE: 3C3 | TEACH: ch09-ppe -->

**Q26.** Which technique for removing contaminated gloves keeps the bare hands clean?

A. Pull both gloves off at once by tugging on the fingertips of each
B. Rub alcohol sanitizer over the gloves, then peel them off by the cuffs
C. Pinch one glove's palm and peel it off, then hook bare fingers inside the second cuff
D. Use the bare hand to pull the outside of the second glove after removing the first

### Answer key
**Q26: C** — Correct: the gloved hand peels the first glove off by its palm and holds it, then bare fingers slip inside the second cuff so they touch only the glove's inner surface. [VERIFY: cdc_ppe_sequence (How to safely remove PPE, Example 1)] Why not the others: A snaps soiled outer surfaces against the skin; B treats sanitizer as if it made the glove's outside clean; D has the bare hand grab the dirty outside of a glove.

<!-- TAG: d3c | OUTLINE: 3C3 | TEACH: ch09-ppe -->

**Q27.** A medical assistant is helping a provider irrigate a draining wound, and fluid is likely to spray. Which PPE fits this task?

A. Gloves alone, since the wound is on the patient's lower leg
B. Gloves and a gown, since only the hands and clothing are at risk
C. A fit-tested N95 respirator and gloves, since the fluid could be inhaled
D. Gloves, a gown, and a mask with goggles or a face shield

### Answer key
**Q27: D** — Correct: gloves cover the hands, a gown covers skin and clothes, and a mask with eye protection or a face shield covers the eyes, nose and mouth against splashes. [VERIFY: cdc_core_ipc_practices (5d. Use protective eyewear and a mask, or a face shield)] Why not the others: A leaves clothing and face open to spray; B still leaves the eyes, nose and mouth uncovered; C picks a respirator meant for airborne germs and skips the eye and body protection a splash calls for.

<!-- TAG: d3c | OUTLINE: 3C3 | TEACH: ch09-ppe -->

**Q28.** Partway through a procedure, the medical assistant notices a tear in one of her gloves. What should she do?

A. Cover the tear with a strip of tape and finish the task
B. Remove the gloves, perform hand hygiene and put on a new pair
C. Pull a second glove over the torn one without stopping
D. Finish the procedure, then wash her hands more thoroughly than usual

### Answer key
**Q28: B** — Correct: a damaged glove is replaced, with hand hygiene between taking off the old pair and putting on the new one. [VERIFY: cdc_hand_hygiene_hcp_expanded (When to change gloves and clean hands)] Why not the others: A keeps a broken barrier in use; C seals whatever came through the tear under a new layer; D keeps working with exposed skin.

<!-- TAG: d3c | OUTLINE: 3C3 | TEACH: ch09-ppe -->

## Hand hygiene (3C4) {#ch09-hand-hygiene}

No single habit breaks more chains of infection than clean hands. In health care, hand hygiene can mean washing with soap and water, using an alcohol-based hand sanitizer (ABHS) rub, or the surgical hand antisepsis done before sterile procedures. [VERIFY: cdc_hand_hygiene_hcp (Why it matters)]

**The moments that call for it.** CDC lists these: [VERIFY: cdc_hand_hygiene_hcp_expanded (Know when to clean your hands)]

| Before | After |
|---|---|
| Touching a patient | Touching a patient or anything in the patient's space |
| An aseptic task, such as handling an invasive device | Contact with blood, body fluids or a soiled surface |
| Moving on from a soiled area of a patient's body to a clean area | Taking off gloves |

Wearing gloves never replaces this. Clean your hands right before you glove up and again every time the gloves come off. [VERIFY: cdc_hand_hygiene_hcp_expanded (Gloves are not a substitute for hand hygiene)]

**Sanitizer or soap?** When hands are not visibly dirty, CDC favors alcohol-based sanitizer for most patient-care moments. Sanitizer kills more germs on hands than soap does, takes less time between tasks, is gentler on skin and leads people to clean their hands more often. [VERIFY: cdc_hand_hygiene_hcp_expanded (When to use an alcohol-based hand sanitizer)] Soap and water is the better choice: [VERIFY: cdc_hand_hygiene_hcp_expanded (When to wash with soap and water)]

- if dirt, blood or other soil is visible on your hands;
- before you eat, and after you use the restroom;
- while you care for a patient who has, or may have, an infection during a *C. difficile* or norovirus outbreak.

Alcohol does not reliably get *C. difficile* spores off the hands. For routine care of these patients CDC still prefers sanitizer, and the larger safeguard is wearing gloves and a gown and removing them carefully. During an outbreak, CDC encourages a soap-and-water wash after care. [VERIFY: cdc_hand_hygiene_hcp_expanded (Follow specific recommendations when treating a patient with confirmed or suspected C. difficile infection)]

**Using sanitizer.** CDC recommends a product that is at least 60% alcohol. [VERIFY: cdc_hand_hygiene_hcp (CDC recommends that ABHS contain at least 60% alcohol)] Use enough product to coat both hands front and back, then work it in until no wetness remains; CDC says that typically takes about 20 seconds. Give extra attention to thumbs, fingertips and the gaps between fingers, the spots most often missed. [VERIFY: cdc_hand_hygiene_hcp_expanded (Know how to use alcohol-based hand sanitizer)]

**The soap-and-water method:** [VERIFY: cdc_hand_hygiene_hcp_expanded (Know how to wash hands with soap and water)]

1. Run water over your hands, not hot water, since hot water dries the skin.
2. Apply the amount of soap the label calls for.
3. Scrub briskly for 15 seconds or longer so the lather reaches all parts of the hands and each finger. CDC notes that some organizations say 20 seconds and accepts either; cleaning at the right moments matters more than the count.
4. Rinse, then dry with a paper towel.
5. Shut the faucet off with the towel.

**Supplies and safety.** Do not pour new soap into a dispenser that still has some left in it; topping off has been tied to bacterial outbreaks. [VERIFY: cdc_hand_hygiene_hcp_expanded (Refilling soap dispensers)] Alcohol sanitizer is a flammable liquid and is stored and mounted according to fire codes. [VERIFY: cdc_hand_hygiene_hcp (ABHS ... is considered a flammable liquid)]

### Practice set: hand hygiene (Q29-Q33)

**Q29.** In which situation should the medical assistant clean her hands with soap and water instead of alcohol sanitizer?

A. Just before touching a patient to take a blood pressure
B. After removing clean gloves that showed no visible soil
C. After blood splashed onto the back of one hand
D. Between two patients who share a semiprivate room

### Answer key
**Q29: C** — Correct: soap and water is the choice when hands are visibly soiled, as they are after a blood splash. [VERIFY: cdc_hand_hygiene_hcp_expanded (When to wash with soap and water)] Why not the others: A, B and D are routine moments with no visible soil, where CDC favors alcohol sanitizer.

<!-- TAG: d3c | OUTLINE: 3C4 | TEACH: ch09-hand-hygiene -->

**Q30.** CDC recommends that alcohol-based hand sanitizer used in health care contain at least what concentration of alcohol?

A. 40%
B. 60%
C. 80%
D. 95%

### Answer key
**Q30: B** — Correct: CDC recommends sanitizer that is at least 60% alcohol. [VERIFY: cdc_hand_hygiene_hcp (CDC recommends that ABHS contain at least 60% alcohol)] Why not the others: A is weaker than the recommended floor; C is a stronger product but not the minimum CDC gives; D is the most alcohol the fire code allows in a hand rub, not the minimum.

<!-- TAG: d3c | OUTLINE: 3C4 | TEACH: ch09-hand-hygiene -->

**Q31.** After applying alcohol-based sanitizer, a medical assistant should rub all surfaces of her hands until they are dry. About how long does CDC say this typically takes?

A. 5 seconds
B. 10 seconds
C. 20 seconds
D. 45 seconds

### Answer key
**Q31: C** — Correct: CDC says to continue rubbing until no wetness remains, which should take roughly 20 seconds. [VERIFY: cdc_hand_hygiene_hcp_expanded (This should take around 20 seconds)] Why not the others: A and B stop before an adequate amount can cover and dry on every surface; D is more than twice the time CDC describes.

<!-- TAG: d3c | OUTLINE: 3C4 | TEACH: ch09-hand-hygiene -->

**Q32.** During a clinic outbreak of *C. difficile*, a medical assistant finishes caring for a patient with suspected infection. Which approach matches CDC guidance?

A. Use alcohol sanitizer alone, which removes the spores from her hands
B. Skip hand hygiene, because she wore gloves the entire time
C. Remove her gown and gloves carefully, then wash with soap and water
D. Clean her hands with a disinfectant wipe meant for surfaces

### Answer key
**Q32: C** — Correct: careful glove and gown use protects the hands, and in an outbreak CDC encourages soap and water after care because alcohol does not reliably clear the spores. [VERIFY: cdc_hand_hygiene_hcp_expanded (As an additional precaution during outbreaks of C. difficile)] Why not the others: A overstates what alcohol does to spores; B forgets that gloves never replace hand hygiene; D puts a surface product on skin, which it can injure.

<!-- TAG: d3c | OUTLINE: 3C4 | TEACH: ch09-hand-hygiene -->

**Q33.** A medical assistant has just removed her gloves after giving an injection. What should she do next?

A. Go straight to the next patient, since the gloves kept her hands clean
B. Clean her hands right away
C. Wait to clean her hands until the end of the clinic session
D. Put on a fresh pair of gloves without cleaning her hands first

### Answer key
**Q33: B** — Correct: hands are cleaned right after gloves come off, because gloves can leak and hands can pick up germs during removal. [VERIFY: cdc_hand_hygiene_hcp_expanded (Always clean your hands after removing gloves)] Why not the others: A assumes gloves make hand cleaning unnecessary; C spreads germs to everything touched in between; D traps any contamination under the new pair.

<!-- TAG: d3c | OUTLINE: 3C4 | TEACH: ch09-hand-hygiene -->

## Cleaning, sanitization and disinfection (3C5) {#ch09-cleaning-disinfection}

**Three different jobs.** These words do not mean the same thing: [VERIFY: cdc_ds_definitions (Definition of Terms)]

- **Cleaning** takes off visible soil, organic (blood, tissue) and inorganic, usually with water and a detergent or an enzyme cleaner. Many medical assisting programs call this step *sanitization*: scrubbing an item until the germs on it drop to a level that is safe to handle. It always comes first, because soil left behind blocks disinfectants and sterilizers from the germs underneath. [VERIFY: cdc_ds_cleaning (Cleaning)]
- **Disinfection** destroys many or all disease-causing organisms on *nonliving objects*, except bacterial spores. [VERIFY: cdc_ds_definitions (Disinfection describes a process)]
- **Sterilization** destroys every form of microbial life, spores included (next section).

Two more pairs of terms: an *antiseptic* is meant for skin and living tissue, while a *disinfectant* is meant only for objects and surfaces because it can harm tissue. [VERIFY: cdc_ds_definitions (Antiseptics are germicides applied to living tissue)] OSHA's word *decontamination* means treating an item until bloodborne germs on it can no longer spread and it is safe to handle, reuse or throw away. [VERIFY: osha_29cfr1910_1030 (b) Decontamination]

**Cleaning instruments.** Rinse or soak used instruments promptly so blood cannot dry on them; dried soil is harder to remove and weakens every later step. [VERIFY: cdc_ds_cleaning (presoaked or rinsed to prevent drying of blood)] Hand cleaning depends on friction (brushing) and on forcing fluid through channels. In a washer, open hinged instruments fully, take instruments apart as far as possible and avoid stacking them. [VERIFY: cdc_ds_cleaning (hinged instruments should be opened fully)] An *ultrasonic cleaner* shakes debris loose with sound waves in a liquid bath. It is a cleaning step, not a disinfecting one, so instruments still go on to disinfection or sterilization. Enzyme cleaners digest protein soil such as blood but do not disinfect either. [VERIFY: cdc_ds_cleaning (Ultrasonic cleaning removes soil by cavitation)]

**How much processing an item needs (the Spaulding classification).** CDC sorts reusable items by what they contact: [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items; Semicritical Items; Noncritical Items)]

| Category | Contacts | Minimum processing | Clinic examples |
|---|---|---|---|
| Critical | Sterile tissue or the bloodstream | Sterilization | Surgical instruments |
| Semicritical | Mucous membranes or broken skin | High-level disinfection | Some scopes, respiratory therapy equipment |
| Noncritical | Unbroken skin only | Low- or intermediate-level disinfection | Blood pressure cuffs, crutches |

High-level disinfection kills everything except small numbers of bacterial spores. Intermediate-level products can typically also kill mycobacteria, the group that includes the tuberculosis germ. Low-level products kill most ordinary bacteria and some viruses and fungi. [VERIFY: cdc_ds_definitions (high-level disinfectants ... Low-level disinfectants)]

**Using a disinfectant correctly.** Choose an EPA-registered product that works on the germs you expect, and follow its label for dilution, contact time, compatible surfaces, storage and disposal. [VERIFY: cdc_core_ipc_practices (5b. Environmental Cleaning and Disinfection)] *Contact time* is the period the surface must stay visibly wet with the product for it to kill the germs on its label. Spraying and immediately wiping dry cuts that short.

**Which surfaces, and how often.** Surfaces close to the patient and surfaces many hands touch, such as the exam table, counters, door handles and equipment controls, are cleaned and disinfected more often than walls or floors. [VERIFY: cdc_core_ipc_practices (5b. Clean and disinfect surfaces in close proximity to the patient)] Keep clean and dirty equipment apart, and reprocess shared devices such as glucose meters, blood pressure cuffs and oximeter probes before the next patient. [VERIFY: cdc_core_ipc_practices (5f. Reprocessing of Reusable Medical Equipment)] Many facilities also teach a working order for room cleaning, such as moving from cleaner areas to dirtier ones and from higher surfaces down to the floor with fresh cloths; follow the written procedure your facility uses.

**Work surfaces and spills.** OSHA requires an appropriate disinfectant on contaminated work surfaces when a procedure is finished, as soon as possible after any blood or OPIM spill, and at the end of the shift if the surface may have been soiled since it was last cleaned. [VERIFY: osha_29cfr1910_1030 (d)(4)(ii)(A)] For a blood spill, put on gloves and any other PPE the job needs, soak up most of the blood with absorbent material, then clean and disinfect. Small spills can be handled with an intermediate-level or EPA-registered germicide; where household bleach is used to flood a larger spill, CDC describes a 1:10 dilution. [VERIFY: cdc_env_services_spills (3. Cleaning Strategies for Spills of Blood and Body Substances)] Getting the bulk of the blood up first matters because even strong bleach may fail to inactivate virus inside a large pool of blood. [VERIFY: cdc_env_services_spills (even strong chlorine solutions ... may fail)]

**Logs.** Most offices keep cleaning schedules and checklists for rooms and equipment, along with maintenance and service records for devices. Record what was done, when and by whom on the forms your facility uses.

### Practice set: cleaning, sanitization and disinfection (Q34-Q39)

**Q34.** A reusable vaginal speculum touches mucous membranes during a pelvic exam. Using the Spaulding classification, how is it categorized and what is the minimum processing it needs?

A. Noncritical; low-level disinfection between patients
B. Critical; cleaning alone before the next use
C. Noncritical; sanitizing with soap and water only
D. Semicritical; at least high-level disinfection

### Answer key
**Q34: D** — Correct: an item that contacts mucous membranes or broken skin is semicritical and needs high-level disinfection at a minimum. [VERIFY: cdc_ds_rational_approach_spaulding (Semicritical Items)] Why not the others: A is the category and process for items that touch unbroken skin; B uses the term for sterile-tissue items but pairs it with cleaning, which is never enough for them; C handles a mucous-membrane item like a countertop.

<!-- TAG: d3c | OUTLINE: 3C5 | TEACH: ch09-cleaning-disinfection -->

**Q35.** Why must used instruments be cleaned before they are disinfected or sterilized?

A. Cleaning by itself sterilizes the instruments, so the later disinfection step is simply a backup check
B. Disinfectants and sterilizers dissolve blood but cannot kill germs under it
C. Soil left on the instruments shields germs and blocks the disinfecting or sterilizing agent
D. Cleaning matters only for instruments that will not be disinfected afterward

### Answer key
**Q35: C** — Correct: organic and inorganic material left on instruments interferes with disinfection and sterilization, so thorough cleaning has to come first. [VERIFY: cdc_ds_cleaning (Cleaning)] Why not the others: A confuses removing soil with killing all life; B pairs a false claim about dissolving blood with a half-truth; D reverses the rule, since cleaning is a required first step before disinfection.

<!-- TAG: d3c | OUTLINE: 3C5 | TEACH: ch09-cleaning-disinfection -->

**Q36.** A medical assistant is turning over an exam room between patients. Which surfaces does CDC say need cleaning and disinfection on the most frequent schedule?

A. Walls and window blinds well away from the exam table
B. The floor beneath the waiting room chairs
C. Frequently touched surfaces close to the patient, such as the table and counter
D. Storage shelves inside closed supply cabinets

### Answer key
**Q36: C** — Correct: surfaces near the patient and surfaces touched often are cleaned and disinfected more frequently than other surfaces in the care area. [VERIFY: cdc_core_ipc_practices (5b. Clean and disinfect surfaces in close proximity to the patient)] Why not the others: A and D are low-touch surfaces cleaned on a routine schedule; B is a floor outside the care area, not a high-touch patient-zone surface.

<!-- TAG: d3c | OUTLINE: 3C5 | TEACH: ch09-cleaning-disinfection -->

**Q37.** A tube breaks and blood pools on the lab counter. The medical assistant puts on gloves. What is her next step?

A. Spray disinfectant directly into the pool of blood and wipe the counter dry right away
B. Soak up most of the blood with absorbent material, then clean and disinfect the area
C. Wipe the blood up with a dry paper towel and leave the counter to air-dry
D. Cover the blood with paper towels and leave it for the cleaning crew at night

### Answer key
**Q37: B** — Correct: most of the blood is taken up with absorbent material first, then the area is cleaned and disinfected, because disinfectant can fail inside a large amount of blood. [VERIFY: cdc_env_services_spills (most of the organic matter of the spill has been removed)] Why not the others: A puts disinfectant into the pool and cuts its contact time short; C removes blood but never disinfects; D delays the prompt decontamination OSHA requires after a spill.

<!-- TAG: d3c | OUTLINE: 3C5 | TEACH: ch09-cleaning-disinfection -->

**Q38.** A disinfectant label says the surface must stay wet for 3 minutes. A medical assistant sprays the exam table and immediately wipes it dry. What is the problem?

A. The product did not stay on long enough to kill the organisms on its label
B. The product should have been diluted further before it was sprayed
C. The table should have been rinsed with hot water before spraying
D. The table should have been sprayed twice and left to drip onto the floor

### Answer key
**Q38: A** — Correct: a disinfectant must be used as its label directs, including its contact time, so wiping the surface dry at once stops the kill early. [VERIFY: cdc_core_ipc_practices (5b. Follow manufacturers' instructions ... contact time)] Why not the others: B changes the label's dilution, which can weaken the product; C adds a step that does nothing for contact time; D wastes product and creates a slip hazard without following the label.

<!-- TAG: d3c | OUTLINE: 3C5 | TEACH: ch09-cleaning-disinfection -->

**Q39.** What is the role of an ultrasonic cleaner in instrument reprocessing?

A. It sterilizes instruments, so they can go straight onto the tray
B. It provides high-level disinfection for instruments that touch mucous membranes
C. It replaces the autoclave for instruments that are wrapped in pouches
D. It loosens debris with sound waves as a cleaning step before further processing

### Answer key
**Q39: D** — Correct: an ultrasonic cleaner removes soil through sound-wave action in a liquid bath but does not reliably kill germs, so instruments are still disinfected or sterilized afterward. [VERIFY: cdc_ds_cleaning (Ultrasonic cleaning removes soil by cavitation)] Why not the others: A, B and C each give the cleaner a germ-killing role it does not have.

<!-- TAG: d3c | OUTLINE: 3C5 | TEACH: ch09-cleaning-disinfection -->

## Sterilization and the autoclave (3C6) {#ch09-sterilization}

**What sterilization does.** Sterilization destroys or removes every form of microbial life, bacterial spores included, by physical or chemical means. Health care facilities mainly use steam under pressure, dry heat, liquid chemical sterilants, ethylene oxide gas and hydrogen peroxide gas plasma. [VERIFY: cdc_ds_definitions (Sterilization describes a process)] Disinfection stops short of spores. A few disinfectants can sterilize, but only after very long exposure (on the order of hours); with a short soak, such as 20 minutes in 2% glutaraldehyde, the same chemical gives high-level disinfection instead. [VERIFY: cdc_ds_definitions (Unlike sterilization, disinfection is not sporicidal)] The label's exposure time decides which job the chemical is doing.

**The autoclave.** A steam sterilizer, or autoclave, uses steam under pressure. Critical items that tolerate heat are sterilized with steam where possible; heat-sensitive items go through a low-temperature method such as ethylene oxide or hydrogen peroxide gas plasma, or a liquid chemical sterilant when nothing else suits. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items)] Cycle settings depend on the machine, the load and the wrapping. CDC's methods table points to the manufacturer's recommendations for steam exposure and gives steam processing times that range from about 3 to 30 minutes, so the settings for your autoclave come from its manual and the instrument makers' instructions, never from memory. [VERIFY: cdc_ds_methods_table1 (steam sterilization processing time from 3-30 minutes)] For reference, a common steam setting is pressurized steam at about 121 °C (about 250 °F); your machine's manual still decides. [VERIFY: statpearls_lab_test_overview (pressurized steam at 121 °C)]

**Preparing a load.**

1. Clean every instrument first; soil left on it shields germs from steam. [VERIFY: cdc_ds_cleaning (Cleaning)]
2. Open hinged instruments and take apart those with removable parts, so steam can reach every surface. [VERIFY: cdc_ds_cleaning (hinged instruments should be opened fully)]
3. Dry the items and package them (in sterilization wrap, a pouch or a container) so they are protected from recontamination once processed. [VERIFY: cdc_ds_rational_approach_spaulding (items should be dried and stored (e.g., packaged))]
4. Load the chamber without crowding, following the manufacturer's loading diagram, and run the cycle the manual specifies.

**Checking that it worked.** Facilities check each cycle with the sterilizer's own readings (time, temperature, pressure) and with indicators. Chemical indicators, such as tape or strips that change color, show that a pack went through a cycle; biological indicators, which use highly resistant bacterial spores, test whether the cycle actually killed. Run indicator tests on the schedule your facility's policy and the sterilizer manufacturer set, and report any failed test at once.

**Storage, logs and maintenance.** Store sterile packs in a clean, dry place. A pack that is torn, wet or opened is no longer trusted as sterile and goes back for reprocessing, following your facility's procedure. Keep a sterilization log for each cycle (date, load contents, cycle readings and indicator results, operator), and clean and service the autoclave on the schedule in its manual, logging each service. These records let the office trace a problem load and prove the equipment is maintained.

### Practice set: sterilization and the autoclave (Q40-Q45)

**Q40.** What does sterilization accomplish that disinfection does not?

A. It removes visible blood and tissue from the surface of instruments
B. It destroys bacterial spores along with all other forms of microbial life
C. It makes an item safe to use on intact skin between patients
D. It reduces germs on the hands to a safe level before a procedure

### Answer key
**Q40: B** — Correct: sterilization destroys all microbial life, while disinfection kills many or all pathogens except bacterial spores. [VERIFY: cdc_ds_definitions (Sterilization describes a process)] Why not the others: A describes cleaning; C is what low-level disinfection achieves for noncritical items; D describes hand hygiene with an antiseptic, not processing of equipment.

<!-- TAG: d3c | OUTLINE: 3C6 | TEACH: ch09-sterilization -->

**Q41.** A reusable surgical instrument that enters sterile tissue is damaged by high heat. How should it be sterilized?

A. In the autoclave on its longest steam cycle
B. With a low-temperature method such as ethylene oxide or hydrogen peroxide gas plasma
C. By wiping it with a low-level disinfectant between patients
D. By soaking it briefly in 70% alcohol before each use

### Answer key
**Q41: B** — Correct: critical items that cannot tolerate heat are sterilized with a low-temperature method such as ethylene oxide or hydrogen peroxide gas plasma, or with a liquid chemical sterilant. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items)] Why not the others: A exposes a heat-sensitive item to the heat that damages it; C and D are disinfection steps that cannot sterilize an item that enters sterile tissue.

<!-- TAG: d3c | OUTLINE: 3C6 | TEACH: ch09-sterilization -->

**Q42.** A new medical assistant asks how to choose the time and temperature for an autoclave cycle. What is the best answer?

A. Follow the sterilizer and instrument manufacturers' instructions for the load
B. Use whatever cycle the previous load used, since all loads are alike
C. Pick the shortest cycle available to protect the instruments from heat
D. Run the cycle until the chemical tape changes color, then stop the machine

### Answer key
**Q42: A** — Correct: CDC's guidance points to the manufacturer's recommendations for steam exposure, because cycle needs vary with the item, the wrap and the machine. [VERIFY: cdc_ds_methods_table1 (Manufacturer's recommendations)] Why not the others: B assumes every load needs the same cycle; C risks a cycle too short to sterilize; D treats a chemical indicator as a cycle timer, which it is not.

<!-- TAG: d3c | OUTLINE: 3C6 | TEACH: ch09-sterilization -->

**Q43.** An instrument is soaked for 20 minutes in 2% glutaraldehyde. What level of processing has it received?

A. Low-level disinfection
B. Sterilization
C. High-level disinfection
D. Cleaning only

### Answer key
**Q43: C** — Correct: a short exposure such as 20 minutes in 2% glutaraldehyde kills all microorganisms except large numbers of spores, which is high-level disinfection; sterilizing with that chemical takes hours. [VERIFY: cdc_ds_definitions (20 minutes for 2% glutaraldehyde)] Why not the others: A understates a soak that kills far more than ordinary bacteria; B needs a far longer exposure to kill spores; D describes soil removal, not germ killing.

<!-- TAG: d3c | OUTLINE: 3C6 | TEACH: ch09-sterilization -->

**Q44.** How should hemostats and scissors be prepared before they are processed in the autoclave?

A. Closed and locked, so they take up less space in the pouch
B. Wrapped while still wet from rinsing, so steam penetrates faster
C. Stacked tightly in one pouch to fit more instruments in each load
D. Cleaned and left open, so the sterilant reaches every surface

### Answer key
**Q44: D** — Correct: instruments are cleaned first, and hinged instruments are opened fully so the processing agent contacts every surface. [VERIFY: cdc_ds_cleaning (hinged instruments should be opened fully)] Why not the others: A hides the hinge surfaces; B packages moisture, while items should be dried before storage to protect them; C keeps steam from circulating around each item.

<!-- TAG: d3c | OUTLINE: 3C6 | TEACH: ch09-sterilization -->

**Q45.** Which reusable item must be sterile, not just disinfected, before use on the next patient?

A. A blood pressure cuff
B. A pair of crutches
C. A stethoscope head
D. Scissors used to excise a skin lesion

### Answer key
**Q45: D** — Correct: instruments that enter sterile tissue are critical items and must be sterile. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items)] Why not the others: A, B and C touch only intact skin, so they are noncritical items that need low- or intermediate-level disinfection.

<!-- TAG: d3c | OUTLINE: 3C6 | TEACH: ch09-sterilization -->

## Medical and surgical asepsis (3C7) {#ch09-asepsis}

*Asepsis* means keeping germs away from places where they could cause infection. It has two levels. [VERIFY: openrn_skills_4_3_aseptic_technique (aseptic technique ... sterile technique)]

**Medical asepsis (clean technique)** cuts down the number of germs and keeps them from passing between people and objects. Much of your day is medical asepsis: hand hygiene, clean exam gloves, disinfecting surfaces and noncritical equipment, keeping clean and dirty items apart, and covering coughs. It is enough for anything that touches only unbroken skin. [VERIFY: cdc_ds_rational_approach_spaulding (Noncritical Items)]

**Surgical asepsis (sterile technique)** aims to keep an item or area free of every germ. It applies whenever something will enter sterile tissue or the bloodstream: minor surgery, sterile instrument sets, sterile dressing changes and catheter care. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items)] [VERIFY: medlineplus_sterile_technique (Sterile means free from germs)] Core habits of sterile technique: [VERIFY: medlineplus_sterile_technique (Sterile Technique; Getting Your Supplies Ready; Putting on Your Gloves)]

- Begin with clean hands and a clean, dry work surface. With bare hands, touch only the outer wrapper of sterile supplies.
- Open a sterile pack with its inside facing away from you, and keep your hands off the inner surface.
- Count the outer inch around the edge of an opened sterile pad or kit as unsterile. [VERIFY: medlineplus_sterile_technique (1-inch (2.5 centimeters) border)]
- Keep supplies close enough that you will not knock or brush them, and turn away from the field to cough or sneeze.
- With sterile gloves on, touch sterile items and nothing else. If a sterile glove touches anything that is not sterile, take the gloves off, clean your hands and start over with a new sterile pair.

Before surgery, the team performs surgical hand antisepsis (rings off, nails cleaned, hands and forearms scrubbed for the time the product's maker recommends) before pulling on sterile gloves. [VERIFY: cdc_hand_hygiene_hcp_expanded (Follow hand hygiene recommendations for surgery)] Setting up and keeping a full sterile field for a procedure is covered with minor surgery in Chapter 6.

### Practice set: medical and surgical asepsis (Q46-Q48)

**Q46.** Which task calls for surgical asepsis rather than medical asepsis?

A. Opening instruments onto a sterile field and gloving for a minor skin excision
B. Wiping down a blood pressure cuff with a disinfectant wipe between patients
C. Cleaning the hands with alcohol sanitizer before taking a patient's pulse
D. Putting on clean exam gloves to collect a throat swab

### Answer key
**Q46: A** — Correct: instruments that enter sterile tissue must be sterile and handled with sterile technique, which is surgical asepsis. [VERIFY: cdc_ds_rational_approach_spaulding (Critical Items)] Why not the others: B disinfects an item that touches only intact skin; C is routine hand hygiene; D uses clean gloves for a task that never enters sterile tissue, so all three are medical asepsis.

<!-- TAG: d3c | OUTLINE: 3C7 | TEACH: ch09-asepsis -->

**Q47.** A medical assistant opens a sterile dressing kit. How wide a border around the inside of the opened kit is treated as not sterile?

A. 0.25 inch
B. 0.5 inch
C. 0.75 inch
D. 1 inch

### Answer key
**Q47: D** — Correct: everything inside the opened kit is sterile except the outer 1-inch border around its edge. [VERIFY: medlineplus_sterile_technique (1-inch (2.5 centimeters) border)] Why not the others: A, B and C draw the border narrower than the inch treated as unsterile, so items set in that strip would wrongly count as sterile.

<!-- TAG: d3c | OUTLINE: 3C7 | TEACH: ch09-asepsis -->

**Q48.** While assisting with a sterile procedure, the medical assistant's sterile-gloved hand brushes the edge of a nonsterile supply cart. What should she do?

A. Continue, since the contact lasted less than a second
B. Remove the gloves, clean her hands and put on a new sterile pair
C. Wipe the glove with an alcohol pad and continue the procedure
D. Keep that hand away from the field and use only the other one

### Answer key
**Q48: B** — Correct: once a sterile glove touches anything nonsterile it is contaminated, so the gloves come off, hands are cleaned and a new sterile pair goes on. [VERIFY: medlineplus_sterile_technique (If you do touch something else, remove the gloves)] Why not the others: A ignores that contact of any length breaks sterility; C disinfects at best and cannot restore sterility; D keeps a contaminated glove beside the sterile field.

<!-- TAG: d3c | OUTLINE: 3C7 | TEACH: ch09-asepsis -->

## Chemical safety: Safety Data Sheets and labels (3C2) {#ch09-chemical-safety}

Disinfectants, sterilants, cleaners and lab reagents can burn skin and eyes, irritate the lungs or catch fire. OSHA's Hazard Communication Standard, 29 CFR 1910.1200, gives workers a right to know about the chemicals they handle.

**Safety Data Sheets (SDS).** Chemical makers supply an SDS for each hazardous product. Your employer keeps a current SDS for every hazardous chemical on site, and staff must be able to reach it in their own work area on every shift; electronic copies are acceptable if nothing gets in the way of access. [VERIFY: osha_29cfr1910_1200 (g)(8)] Every SDS follows the same 16 numbered sections in the same order. The ones you will use most: [VERIFY: osha_29cfr1910_1200 (g)(2)]

| Section | What it tells you |
|---|---|
| 1, Identification | The product name and who makes it |
| 2, Hazard(s) identification | What harm the product can do |
| 4, First-aid measures | What to do after a splash, inhalation or swallowing |
| 7, Handling and storage | How to use and store it safely |
| 8, Exposure controls/personal protection | Which PPE to wear |
| 13, Disposal considerations | How to throw it away |

**Labels.** The label on a shipped container gives the product identifier, a signal word, hazard statements, pictograms, precautionary statements, and the manufacturer's or importer's name, U.S. address and phone number. [VERIFY: osha_29cfr1910_1200 (f)(1)] Of the two signal words, **"Danger"** flags the more serious hazards and **"Warning"** flags the less serious ones. [VERIFY: osha_29cfr1910_1200 (c) Signal word] If you pour a chemical into a secondary container such as a spray bottle, label that container as well, following your facility's hazard communication program.

**Working safely with chemicals.** Read the label and SDS before first use. Wear the PPE the SDS lists, mix to the label's dilution, and do not combine products unless the label says to. Some germicides once used in health care were dropped from CDC's list partly because they irritate and are toxic, a reminder that strong disinfectants are hazards in their own right. [VERIFY: cdc_ds_rational_approach_spaulding (formaldehyde-alcohol has been deleted ... because it is irritating and toxic)] Alcohol products are flammable. [VERIFY: cdc_hand_hygiene_hcp (considered a flammable liquid)] Where a worker's eyes or body could be hit by an injurious corrosive material, OSHA requires quick-flush equipment for the eyes and body right in that work area. [VERIFY: osha_29cfr1910_151 (c)] Learn where the eyewash station is before you need it.

### Practice set: chemical safety (Q49-Q51)

**Q49.** A coworker splashes concentrated instrument disinfectant on her forearm. In which part of the product's Safety Data Sheet will the medical assistant find what to do?

A. The identification section
B. The handling and storage section
C. The disposal considerations section
D. The first-aid measures section

### Answer key
**Q49: D** — Correct: the first-aid measures section, Section 4 of every SDS, gives the steps after skin or eye contact, inhalation or swallowing. [VERIFY: osha_29cfr1910_1200 (g)(2)] Why not the others: A names the product and its maker; B covers safe use and storage; C explains how to discard the chemical, not how to care for an exposed person.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-chemical-safety -->

**Q50.** One cleaning product's label carries the signal word "Danger" and another's carries "Warning." What does the difference mean?

A. "Warning" marks the more severe hazard of the two products
B. "Danger" marks a more severe hazard than "Warning"
C. Both words mean the same thing and are chosen by the brand
D. "Danger" is reserved for products that can catch fire

### Answer key
**Q50: B** — Correct: under OSHA's Hazard Communication Standard, "danger" flags the more serious hazards and "warning" the less serious ones. [VERIFY: osha_29cfr1910_1200 (c) Signal word] Why not the others: A reverses the two words; C ignores that the standard defines a level for each word; D ties "Danger" to one hazard type rather than to severity.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-chemical-safety -->

**Q51.** Where should a medical office keep the Safety Data Sheets for the chemicals its staff use?

A. In the office manager's locked desk, available on request
B. With the manufacturer, to be requested after an accident happens
C. In the storage closet with the extra supplies, out of the work area
D. Where employees can reach them in their work area during every shift

### Answer key
**Q51: D** — Correct: SDSs are kept in the workplace and must be readily reachable by employees in their work areas on each shift, on paper or electronically. [VERIFY: osha_29cfr1910_1200 (g)(8)] Why not the others: A puts a lock and a request between workers and the information; B leaves the office without SDSs exactly when they are needed; C keeps them away from where the chemicals are used.

<!-- TAG: d3c | OUTLINE: 3C2 | TEACH: ch09-chemical-safety -->

## Biohazard and sharps disposal (3C8) {#ch09-biohazard-disposal}

**What counts as regulated (biohazardous) waste.** OSHA's definition covers: blood or OPIM in liquid or semi-liquid form; items that would give off liquid blood or OPIM if compressed; items caked with dried blood or OPIM that could shed it while being handled; contaminated sharps; and lab or pathology waste that contains blood or OPIM. [VERIFY: osha_29cfr1910_1030 (b) Regulated Waste] A bandage with a small dry spot of blood usually falls outside that definition, while a gauze pad soaked enough to drip falls inside it. Exam table paper, unused wrappers and gloves with no visible blood normally go in the ordinary trash. Facility policy and your state's medical waste rules have the final word, so follow them.

**Bags and labels.** Regulated waste goes into containers that can be closed, are built to hold their contents without leaking while being handled or moved, and are labeled or color-coded. [VERIFY: osha_29cfr1910_1030 (d)(4)(iii)(B)(1)] OSHA's biohazard label carries the biohazard symbol on a fluorescent orange or orange-red background with contrasting lettering, and a red bag or red container can stand in for the label. [VERIFY: osha_29cfr1910_1030 (g)(1)(i)] The label also goes on any fridge or freezer storing blood or OPIM. [VERIFY: osha_29cfr1910_1030 (g)(1)(i)(A)] Soiled laundry is bagged where it was used, and it is not sorted or rinsed there. [VERIFY: osha_29cfr1910_1030 (d)(4)(iv)(A)(1)]

**Sharps containers.** Used needles, lancets, scalpel blades and broken glass go into a sharps container right away. OSHA requires that the container: [VERIFY: osha_29cfr1910_1030 (d)(4)(iii)(A)]

- can be shut,
- cannot be punctured,
- holds liquid without leaking at the sides or bottom, and
- has a biohazard label or the color code.

During use, keep the container upright and as near as practical to where sharps are used, swap it out on a routine basis, and do not let it get overfull. Shut it right before moving it so nothing can fall or poke out. [VERIFY: osha_29cfr1910_1030 (d)(4)(iii)(A)(2)-(3)] Most containers carry a marked fill line; when contents reach it, close the container and replace it. Do not press the contents down, shake the box to make room or reach inside, and put nothing but sharps in it. [VERIFY: cdc_niosh_bloodborne_risk (Prohibit placement of non-sharps waste in a sharps container)] A wall-mounted container belongs where the worker can see the opening, with nothing standing between the point of use and the container. [VERIFY: niosh_97_111_sharps_containers (General location and placement)]

**At the point of use.** Engage the safety feature of a safety-engineered needle as soon as you finish, then drop the whole device into the sharps container without recapping it or unscrewing the needle. [VERIFY: osha_29cfr1910_1030 (d)(2)(vii)] Licensed waste haulers take medical waste away under state rules that differ from place to place; the medical assistant's job is to sort, contain and label it correctly where it is created.

### Practice set: biohazard and sharps disposal (Q52-Q55)

**Q52.** Which container meets OSHA's requirements for discarding contaminated needles?

A. A sturdy cardboard box marked "Sharps" in black marker and taped shut when full
B. An empty plastic water bottle with its cap screwed on
C. A closable, puncture-resistant, leakproof container with a biohazard label
D. A red plastic biohazard bag tied shut at the top

### Answer key
**Q52: C** — Correct: OSHA requires sharps containers that can be closed, resist puncture, do not leak at the sides or bottom, and carry a label or color code. [VERIFY: osha_29cfr1910_1030 (d)(4)(iii)(A)] Why not the others: A can be pierced and soaks through; B lacks the biohazard label and is not built for sharps; D is a bag that needles can pierce.

<!-- TAG: d3c | OUTLINE: 3C8 | TEACH: ch09-biohazard-disposal -->

**Q53.** The sharps container in an exam room has reached its fill line. What should the medical assistant do?

A. Press down on the contents with a gloved hand to make room
B. Close and seal the container and replace it with an empty one
C. Pour the contents into a larger container to finish filling it
D. Keep using it until a needle starts to stick out of the top

### Answer key
**Q53: B** — Correct: sharps containers are swapped out routinely, are not allowed to overfill, and are closed just before removal so nothing spills or protrudes. [VERIFY: osha_29cfr1910_1030 (d)(4)(iii)(A)(2)-(3)] Why not the others: A brings a hand close to used needles; C handles the sharps a second time and invites a stick; D overfills the container, which the rule forbids.

<!-- TAG: d3c | OUTLINE: 3C8 | TEACH: ch09-biohazard-disposal -->

**Q54.** Which item belongs in a red biohazard bag as regulated waste?

A. Exam table paper with no blood or body fluid on it
B. Gloves worn to take a blood pressure on intact skin, with no visible blood
C. A gauze pad soaked enough with blood to drip if it were squeezed
D. The paper wrapper from a sterile syringe that was never opened

### Answer key
**Q54: C** — Correct: an item that would give off liquid blood if compressed meets OSHA's regulated-waste definition. [VERIFY: osha_29cfr1910_1030 (b) Regulated Waste] Why not the others: A, B and D carry no blood or OPIM, so under facility policy they normally go in ordinary trash, and bagging them as biohazard only adds cost.

<!-- TAG: d3c | OUTLINE: 3C8 | TEACH: ch09-biohazard-disposal -->

**Q55.** A medical assistant has just given an injection with a safety-engineered needle. What is the correct next step?

A. Recap the needle with both hands, then discard it in the regular trash
B. Unscrew the needle from the syringe by hand and discard the two separately
C. Carry the uncapped syringe down the hall to the supply room's sharps container
D. Activate the safety device and drop the whole unit into the nearby sharps container

### Answer key
**Q55: D** — Correct: engaging the safety feature immediately and dropping the device intact into a nearby sharps container is the safe sequence. [VERIFY: osha_29cfr1910_1030 (d)(2)(vii)] Why not the others: A uses two-handed recapping, which OSHA bans, and the wrong waste stream; B takes the needle off by hand, which is also prohibited; C walks an exposed sharp past other people.

<!-- TAG: d3c | OUTLINE: 3C8 | TEACH: ch09-biohazard-disposal -->

## After an exposure: needle safety and post-exposure steps (3C9) {#ch09-post-exposure}

**What counts as an exposure incident.** OSHA's term means that, while you were doing your job, blood or OPIM landed in your eyes or mouth, on another mucous membrane or on broken skin, or got through the skin (*parenteral* contact, such as a needlestick, cut or bite), as a result of doing your job. [VERIFY: osha_29cfr1910_1030 (b) Exposure Incident] Blood on unbroken skin that you wash off promptly is not an exposure incident, though it still calls for hand hygiene.

**Preventing sticks.** Choose safety-engineered devices and engage the safety feature right after use, keep a sharps container within arm's reach, never recap with two hands, and never pass an uncapped needle to another person. Using equipment that has no sharp at all removes the hazard entirely. [VERIFY: cdc_niosh_bloodborne_risk (Exposure protection)] Poor disposal causes many sharps injuries, so watch container fill levels. [VERIFY: cdc_niosh_bloodborne_risk (Sharps disposal)]

**Immediate first aid.** What CDC advises after a stick, cut or splash: [VERIFY: cdc_occupational_exposure_blood (What should you do if you have had an occupational exposure?)]

| Type of exposure | Immediate action |
|---|---|
| Needlestick or cut | Soap-and-water wash of the wound |
| Splash to nose, mouth or skin | Rinse well with water |
| Splash to the eyes | Irrigate with saline, a sterile eye-irrigating solution or clean water, at the eyewash station if one is close |

Then tell your supervisor, or whoever manages exposures in your office, without delay, and get a medical evaluation right away; any treatment the clinician recommends works best when it is started promptly. Do not finish the clinic session first. Reporting early lets the employer begin evaluation and follow-up quickly. [VERIFY: osha_factsheet_exposure_incidents (Reporting an Exposure Incident)] For the eyewash station, know its location, keep the path to it clear, and keep flushing for the full time your facility's procedure and the station's instructions call for.

**What the employer must provide.** Once an exposure is reported, the employer must promptly offer the worker a medical evaluation and follow-up, kept confidential and free of charge, that includes: [VERIFY: osha_29cfr1910_1030 (f)(3)]

- a written record of how the exposure happened and by what route;
- identifying the source patient unless that is not feasible or state or local law forbids it, and testing the source's blood for hepatitis B and HIV as soon as feasible once consent is obtained as the law requires; the exposed worker learns the results and is told about the laws on disclosing the source's identity and status;
- testing the worker's own blood with consent; a worker may allow the blood draw but put off HIV testing, and the sample is then held for 90 days in case the worker later agrees; [VERIFY: osha_factsheet_exposure_incidents (preserved for at least 90 days)]
- post-exposure preventive treatment when medically indicated, plus counseling and evaluation of any illness that follows.

The medical assistant does not quiz the source patient about HIV status as a shortcut; the employer's process handles source testing and consent.

**The sharps injury log.** An employer required to keep an OSHA injury log must also log each sharps injury. Each entry records the device's type and make, the unit or work location, and an account of how the injury came about, and it is kept in a way that protects the injured worker's identity. [VERIFY: osha_29cfr1910_1030 (h)(5)] The employer also looks into how the incident happened to find ways to prevent a repeat. [VERIFY: osha_factsheet_exposure_incidents (timely evaluation of the circumstances)]

### Practice set: after an exposure (Q56-Q60)

**Q56.** A medical assistant sticks her finger with a used needle after a patient's injection. What should she do first?

A. Squeeze the site to make it bleed and soak it in undiluted bleach
B. Finish rooming her other patients, then report the stick at the end of the day
C. Clean the site with soap and water, then report the incident right away
D. Ask the patient directly about HIV and hepatitis status and note the answers

### Answer key
**Q56: C** — Correct: a needlestick is washed with soap and water and reported to the supervisor at once so evaluation and any treatment can begin promptly. [VERIFY: cdc_occupational_exposure_blood (Wash the site of the needlestick or cut with soap and water)] Why not the others: A uses harsh steps that are not part of CDC's first aid and can damage tissue; B delays reporting that needs to happen right away; D bypasses the employer's confidential, consent-based source testing.

<!-- TAG: d3c | OUTLINE: 3C9 | TEACH: ch09-post-exposure -->

**Q57.** While a specimen is being processed, blood splashes into a medical assistant's eyes. What should she do?

A. Go to the eyewash station, irrigate her eyes with clean water, then report the exposure
B. Rub her eyes gently with a clean paper towel to remove the blood
C. Put in lubricating eye drops from the supply cabinet and keep working
D. Wait a few minutes to see whether redness, tearing or irritation develops before doing anything

### Answer key
**Q57: A** — Correct: eyes splashed with blood are flushed with saline, sterile irrigating solution or clean water, and the supervisor is told about it. [VERIFY: cdc_occupational_exposure_blood (Irrigate eyes with clean water, saline, or sterile irrigants)] Why not the others: B smears blood across the eye instead of flushing it out; C skips both irrigation and reporting; D delays first aid that is needed immediately.

<!-- TAG: d3c | OUTLINE: 3C9 | TEACH: ch09-post-exposure -->

**Q58.** After a medical assistant reports a needlestick exposure, what must her employer provide under the OSHA Bloodborne Pathogens Standard?

A. A referral for testing that the employee pays for with her own insurance
B. Evaluation, but only if she was wearing gloves when the stick occurred
C. A written summary of her test results shared with her coworkers
D. Free medical evaluation and follow-up, kept confidential

### Answer key
**Q58: D** — Correct: the employer must promptly offer a medical evaluation and follow-up that is confidential and free to the worker. [VERIFY: osha_29cfr1910_1030 (f)(3)] Why not the others: A moves the cost to the worker; B adds a condition the rule does not contain; C breaks the confidentiality the rule requires.

<!-- TAG: d3c | OUTLINE: 3C9 | TEACH: ch09-post-exposure -->

**Q59.** Which information must be recorded in an employer's sharps injury log?

A. Device type and make, where in the facility it happened, and how it occurred
B. The injured employee's full medical history and vaccination record
C. The source patient's diagnosis and the medicines the patient takes
D. The injured employee's home address, phone number and the names of any witnesses

### Answer key
**Q59: A** — Correct: each log entry gives the device's type and make, the unit or work location, and how the injury came about, while protecting the worker's identity. [VERIFY: osha_29cfr1910_1030 (h)(5)] Why not the others: B belongs, if anywhere, in the confidential medical record; C is the patient's protected health information; D adds personal details the log is designed to shield.

<!-- TAG: d3c | OUTLINE: 3C9 | TEACH: ch09-post-exposure -->

**Q60.** After a needlestick, an employee agrees to have blood drawn for baseline testing but does not yet consent to HIV testing. For at least how long must the sample be preserved?

A. 90 days
B. 120 days
C. 180 days
D. 365 days

### Answer key
**Q60: A** — Correct: when the worker holds back consent for HIV testing, OSHA has the employer hold the baseline sample no less than 90 days so testing remains possible if the worker changes course. [VERIFY: osha_factsheet_exposure_incidents (preserved for at least 90 days)] Why not the others: B, C and D overshoot the 90-day minimum OSHA states, although a facility may choose to keep samples longer.

<!-- TAG: d3c | OUTLINE: 3C9 | TEACH: ch09-post-exposure -->
