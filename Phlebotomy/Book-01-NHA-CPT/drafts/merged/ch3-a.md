<!-- drafting-notes
Chapter 3, Task 6, PART A (Q1-Q55, tagged d1). Part B (drafts/ch3-b.md, Q56-Q109)
continues the chapter with HIPAA, scope of practice and ethics, QC logs, CPR and
first aid, and incident reporting; it closes the .sec-d1 wrapper opened here.
Every fact carries a VERIFY tag naming a file in tools/refcache/ (fetched
2026-10-08). Written fresh; PTCB part-03 3.6 framings avoided (no CFR-number,
enactment-year, retention-years, working-days-ladder or EXCEPT items; no
three-quarters rule; no full-container item skeleton). No person names.
-->

::: {.sec-d1}

# Chapter 3: Safety and Compliance

Safety and Compliance is Domain 1 of the CPT exam, and it carries 26 of the 100 scored items, the second-largest share after routine collections. Most of those items ask what a phlebotomist does when something could spread infection or put a worker at risk: which gloves, which mask, which container, what happens after a needlestick. The first half of this chapter covers infection control and the federal bloodborne pathogens rules. The second half covers patient privacy, professional conduct, quality control, emergencies and incident reports.

A note on sources. Federal rules here come from the Occupational Safety and Health Administration (OSHA) and infection-control practice from the Centers for Disease Control and Prevention (CDC). Your employer's written procedures apply these rules to your workplace, and on the job those procedures are what you follow.

## How infections spread: the chain of infection

CDC describes the spread of an infection as a chain. An infectious agent lives in a reservoir, leaves it by a portal of exit, travels by some mode of transmission, gets in through a portal of entry, and infects a susceptible host. [VERIFY: CDC Principles of Epidemiology, Lesson 1 Section 10 (cdc_chain_of_infection.txt)] Figure F9 draws the six links as a loop and gives a phlebotomy example of each.

- **Infectious agent.** The organism itself. For a phlebotomist the agents of most concern are the bloodborne ones, such as hepatitis B virus (HBV) and the human immunodeficiency virus (HIV). [VERIFY: OSHA 29 CFR 1910.1030(b), Bloodborne Pathogens (osha_29cfr1910_1030.txt)]
- **Reservoir.** The place where the agent normally lives and multiplies. People, animals and the environment can all be reservoirs, and a person can carry an agent with no symptoms at all; chronic carriers of hepatitis B are one example. [VERIFY: CDC Principles of Epidemiology L1 S10, Reservoir (cdc_chain_of_infection.txt)]
- **Portal of exit.** The way out of the reservoir. Influenza and tuberculosis leave by the respiratory tract; hepatitis B can leave through breaks in the skin or by way of a needle. [VERIFY: CDC Principles of Epidemiology L1 S10, Portal of exit (cdc_chain_of_infection.txt)]
- **Mode of transmission.** How the agent travels. Direct routes include touch and droplet spray over a short distance; indirect routes include particles suspended in air, contaminated objects, and vectors such as mosquitoes. [VERIFY: CDC Principles of Epidemiology L1 S10, Modes of transmission (cdc_chain_of_infection.txt)] In health care, contaminated hands of staff are an important carrier from one patient to the next. [VERIFY: CDC Isolation Precautions 2007 I.B.3.a.ii (cdc_isolation_precautions_2007.txt)]
- **Portal of entry.** The way into the new host. Bloodborne agents get in through blood, broken skin and mucous membranes. [VERIFY: CDC Principles of Epidemiology L1 S10, Portal of entry (cdc_chain_of_infection.txt)]
- **Susceptible host.** A person who cannot fight the agent off. Intact skin and mucous membranes are natural defenses, and a vaccine adds specific protection by producing antibodies against one agent. [VERIFY: CDC Principles of Epidemiology L1 S10, Host (cdc_chain_of_infection.txt)]

Infection control works by cutting the chain. Control measures are usually aimed at whichever link is easiest to break in the setting at hand: cleaning removes a reservoir, hand hygiene interrupts transmission, gloves and face protection guard the portals of entry, and vaccination makes the host resistant. [VERIFY: CDC Principles of Epidemiology L1 S10, Implications for public health (cdc_chain_of_infection.txt)] Remove one link and the agent cannot complete its trip.

![Figure F9. The six links of the chain of infection, with a way to break each one at the draw station](../figures/src/f09-chain-of-infection.svg "Figure F9"){width=6.2in}

*Figure: original illustration by the author.*

## Standard Precautions

**Standard Precautions** are CDC's baseline practices for the care of every patient in every setting, whether or not the patient is known or suspected to have an infection. [VERIFY: CDC Core Infection Prevention and Control Practices, 5 (cdc_core_ipc_practices.txt)] They are built on a risk assessment: you choose your protection by what the task could expose you to, not by what you think the patient has. [VERIFY: CDC Standard Precautions (cdc_standard_precautions.txt)] They include:

- hand hygiene;
- cleaning and disinfecting the environment;
- safe injection and needle practices;
- PPE chosen for the task at hand;
- respiratory hygiene and cough etiquette;
- reprocessing reusable equipment between patients or whenever it is soiled.

[VERIFY: CDC Core Infection Prevention and Control Practices, 5a-5f (cdc_core_ipc_practices.txt)]

Respiratory hygiene starts at the front desk. A patient who arrives coughing should be offered tissues and a mask, given a way to clean their hands, and seated away from other people when space allows. [VERIFY: CDC Core Infection Prevention and Control Practices, 5e (cdc_core_ipc_practices.txt)]

You will also see the older term **Universal Precautions**, which OSHA's standard still uses: human blood and certain body fluids are handled as though known to carry HIV, HBV or another bloodborne pathogen. [VERIFY: OSHA 29 CFR 1910.1030(b), Universal Precautions (osha_29cfr1910_1030.txt)] Standard Precautions apply the same idea more widely.

### Hand hygiene

Hand hygiene means cleaning the hands with soap and water, or with an alcohol-based hand sanitizer (ABHS) such as a foam or gel. [VERIFY: CDC Hand Hygiene for Healthcare Workers, Why it matters (cdc_hand_hygiene_hcp_expanded.txt)] CDC lists these moments for it:

- immediately before you touch a patient;
- before an aseptic task;
- before moving from a soiled body site to a clean one on the same patient;
- after touching a patient or the patient's surroundings;
- after contact with blood, body fluids or contaminated surfaces;
- immediately after taking off gloves.

[VERIFY: CDC Hand Hygiene for Healthcare Workers, Know when to clean your hands (cdc_hand_hygiene_hcp_expanded.txt)]

**Sanitizer or sink?** When your hands are not visibly soiled, CDC prefers the sanitizer in most clinical situations: it kills germs on the hands better than soap, it is quicker between patients, and it is gentler on the skin. Switch to soap and water when you can see dirt or blood on your hands, before you eat, after a restroom break, and while caring for patients during outbreaks of *C. difficile* or norovirus. [VERIFY: CDC Hand Hygiene for Healthcare Workers, ABHS versus soap and water (cdc_hand_hygiene_hcp_expanded.txt)] *C. difficile* forms spores, and washing is used to remove them from the hands mechanically. [VERIFY: CDC Isolation Precautions 2007 I.C.1.a (cdc_isolation_precautions_2007.txt)] CDC recommends a sanitizer with at least 60% alcohol. [VERIFY: CDC Hand Hygiene for Healthcare Workers, Table 1 note (cdc_hand_hygiene_hcp.txt)]

**Using sanitizer.** Apply enough product, spread it over every surface of both hands, and keep rubbing until the hands feel dry, about 20 seconds. The thumbs, the fingertips and the spaces between the fingers are the areas most often missed. [VERIFY: CDC Hand Hygiene for Healthcare Workers, How to use ABHS (cdc_hand_hygiene_hcp_expanded.txt)]

**Washing with soap and water.**

1. Wet your hands and apply the amount of soap the product calls for.
2. Rub hard for at least 15 seconds, covering every surface of the hands and fingers. Some organizations say 20 seconds; CDC accepts either.
3. Rinse, then dry with a disposable towel.
4. Turn the faucet off with the towel. Use water that is not hot, which dries the skin.

[VERIFY: CDC Hand Hygiene for Healthcare Workers, How to wash hands with soap and water (cdc_hand_hygiene_hcp_expanded.txt)]

**Gloves do not replace hand hygiene.** Clean your hands before putting gloves on and again every time you take them off, because hands pick up contamination from soiled gloves. [VERIFY: CDC Hand Hygiene for Healthcare Workers, gloves (cdc_hand_hygiene_hcp_expanded.txt)] One pair of gloves serves one patient, and disposable gloves are never washed for reuse. [VERIFY: CDC Core Infection Prevention and Control Practices, 5d (cdc_core_ipc_practices.txt) + OSHA 29 CFR 1910.1030(d)(3)(ix)(B)]

OSHA adds two rules of its own. After removing gloves or other PPE, workers wash their hands immediately or as soon as feasible; where no sink is available, the employer supplies an antiseptic hand cleanser or towelettes, and the worker washes with soap and running water as soon as a sink can be reached. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(iv)-(v) (osha_29cfr1910_1030.txt)]

## Personal protective equipment

PPE is clothing or equipment worn as a barrier against a hazard; an ordinary uniform does not count. [VERIFY: OSHA 29 CFR 1910.1030(b), Personal Protective Equipment (osha_29cfr1910_1030.txt)] Under OSHA's standard the employer must supply it at no cost to the worker, in sizes that fit, with alternatives such as powderless or hypoallergenic gloves for staff who react to the usual ones. [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(i), (iii) (osha_29cfr1910_1030.txt)] CDC ranks PPE as a backup to engineering and administrative controls, which work better. [VERIFY: CDC Core Infection Prevention and Control Practices, 5d (cdc_core_ipc_practices.txt)]

What the standard requires, item by item:

- **Gloves** whenever your hands could reasonably be expected to touch blood, OPIM, non-intact skin or mucous membranes, when handling contaminated items, and when performing vascular access procedures such as venipuncture. [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix) (osha_29cfr1910_1030.txt)] A disposable glove that tears, is punctured or is contaminated is replaced as soon as feasible. [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix)(A) (osha_29cfr1910_1030.txt)]
- **Face protection**, meaning a mask worn with goggles or glasses that have solid side shields, or a face shield that reaches the chin, whenever blood could splash, spray or spatter toward the eyes, nose or mouth. [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(x) (osha_29cfr1910_1030.txt)]
- **Gowns, lab coats or similar outer garments** for exposure situations, chosen by the task. [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(xi) (osha_29cfr1910_1030.txt)]

A garment that blood soaks through comes off immediately or as soon as feasible. All PPE comes off before you leave the work area and goes into the container or area designated for it. [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(vi)-(viii) (osha_29cfr1910_1030.txt)]

### Putting PPE on and taking it off

The order matters because the outside of used PPE is the dirtiest surface you will touch. CDC publishes one sequence for putting PPE on (donning) and two acceptable ones for taking it off (doffing); Figure F10 follows its first example. [VERIFY: CDC Sequence for Putting On and Removing PPE, CS250672-E (cdc_ppe_sequence.txt)]

**Donning, in order:**

1. **Gown.** It covers the body from neck to knees and the arms to the wrists, and it ties at the back of the neck and the waist.
2. **Mask or respirator.** Secure the ties or bands, shape the flexible strip over the bridge of the nose, and make it snug under the chin. A respirator also gets a fit check.
3. **Goggles or face shield.** Adjust to fit over the face and eyes.
4. **Gloves.** Pull the cuffs up over the cuffs of the gown.

[VERIFY: CDC Sequence for Putting On PPE, steps 1-4 (cdc_ppe_sequence.txt)]

While you work, keep gloved hands away from your face, touch as few surfaces as you can, and change gloves that tear or become heavily soiled. [VERIFY: CDC Sequence for Putting On PPE, safe work practices (cdc_ppe_sequence.txt)]

**Doffing, in order (CDC example 1):**

1. **Gloves.** Their outside is contaminated. Pinch the palm of one glove with the other gloved hand and peel it off; hold it in the gloved hand; slide bare fingers under the wrist of the second glove and peel it off over the first.
2. **Goggles or face shield.** Lift off from the back by the headband or earpieces, without touching the front.
3. **Gown.** Untie it, pull it away from the neck and shoulders touching only the inside, turn it inside out, and roll it into a bundle for disposal.
4. **Mask or respirator.** Do not touch the front. Take hold of the bottom ties or bands, then the top ones, and lift it away.
5. **Hand hygiene**, immediately.

[VERIFY: CDC How to Safely Remove PPE, Example 1 (cdc_ppe_sequence.txt)]

Everything except a respirator comes off before you leave the patient's room. A respirator comes off after you are out of the room and the door is closed. If your hands become contaminated at any step, clean them before going on. CDC's second example removes the gown and gloves together in one motion, peeling the gloves off as the gown is rolled inside out; follow whichever method your facility teaches. [VERIFY: CDC How to Safely Remove PPE, Examples 1 and 2 (cdc_ppe_sequence.txt)]

![Figure F10. Donning and doffing order for gown, mask or respirator, eye protection and gloves](../figures/src/f10-ppe-sequence.svg "Figure F10"){width=6.2in}

*Figure: original illustration by the author.*

## Transmission-Based Precautions

Some infections need more than Standard Precautions. CDC's **Transmission-Based Precautions** are a second tier, used together with Standard Precautions, never in place of them, for patients known or suspected to carry certain agents. [VERIFY: CDC Transmission-Based Precautions, At a glance (cdc_transmission_based_precautions.txt)] They start on suspicion, based on how the patient presents (diarrhea, a fever with rash, a respiratory infection), and are adjusted once test results arrive. [VERIFY: CDC Core Infection Prevention and Control Practices, 6 (cdc_core_ipc_practices.txt)] A sign on the door tells you which tier is in force. There are three types.

| Precaution | How the agent travels | Common examples | What you wear and do |
|---|---|---|---|
| Contact | Touch, directly or through hands and objects | Agents with a raised risk of contact spread, such as *C. difficile* during an outbreak | Gown and gloves for any contact with the patient or the room; put them on at entry and discard them before leaving; use dedicated equipment or disinfect shared items |
| Droplet | Large droplets from coughing, sneezing or talking, over a short distance | Influenza, pertussis (whooping cough) | A mask, put on as you enter; the patient wears a mask if moved |
| Airborne | Tiny particles that stay infectious in the air over distance | Tuberculosis, measles, chickenpox | A fit-tested N95 or higher respirator; the patient stays in an airborne infection isolation room |

[VERIFY: CDC Transmission-Based Precautions (cdc_transmission_based_precautions.txt) + CDC Isolation Precautions 2007 I.B.3.a-c (cdc_isolation_precautions_2007.txt)]

**Contact Precautions.** Patients are placed in a single room where one is available. Wear a gown and gloves for every interaction that may involve touching the patient or the patient's surroundings; put them on when you enter and take them off before you leave. Equipment should be disposable or dedicated to that patient; anything that must be shared, such as a blood pressure cuff, is cleaned and disinfected before it is used on anyone else. [VERIFY: CDC Transmission-Based Precautions, Contact (cdc_transmission_based_precautions.txt)]

**Droplet Precautions.** Droplets are relatively large and travel only a short way from the patient before falling, so they reach the nose, eyes or mouth of someone nearby. [VERIFY: CDC Isolation Precautions 2007 I.B.3.b (cdc_isolation_precautions_2007.txt)] Put a mask on when you enter the room or patient space. A patient who has to leave the room wears a mask and follows cough etiquette. [VERIFY: CDC Transmission-Based Precautions, Droplet (cdc_transmission_based_precautions.txt)] Because droplets do not stay infectious over long distances, these rooms do not need special air handling. [VERIFY: CDC Isolation Precautions 2007 I.B.3.b (cdc_isolation_precautions_2007.txt)]

**Airborne Precautions.** Airborne particles are small enough to hang in the air and drift on currents, so a person can be infected without ever being face to face with the patient. That is why these patients need an **airborne infection isolation room (AIIR)**, whose special air handling and ventilation contain the agent and remove it safely. [VERIFY: CDC Isolation Precautions 2007 I.B.3.c (cdc_isolation_precautions_2007.txt)] Staff wear a fit-tested, NIOSH-approved N95 or higher respirator. A patient who must be moved outside the room wears a surgical mask if possible. When a patient has measles, chickenpox or disseminated shingles, staff who are not immune should stay out of the room if immune staff can do the work. [VERIFY: CDC Transmission-Based Precautions, Airborne (cdc_transmission_based_precautions.txt)]

## OSHA's Bloodborne Pathogens Standard

The federal rule that protects phlebotomists from blood exposure is OSHA's **Bloodborne Pathogens Standard**. It covers every worker whose job duties can reasonably be expected to bring contact with blood or with other potentially infectious materials (OPIM). [VERIFY: OSHA 29 CFR 1910.1030(a)-(b), Occupational Exposure (osha_29cfr1910_1030.txt)] OPIM includes certain body fluids, such as cerebrospinal, pleural and amniotic fluid, any body fluid visibly contaminated with blood, and any fluid that cannot be told apart from others. [VERIFY: OSHA 29 CFR 1910.1030(b), Other Potentially Infectious Materials (osha_29cfr1910_1030.txt)]

### The exposure control plan

Every employer with exposed workers must put in writing an **exposure control plan** whose purpose is to remove or reduce exposure. It names the job classifications and tasks that carry exposure, explains how the standard's requirements are carried out, and sets out how exposure incidents are evaluated. Employees must be able to get a copy. [VERIFY: OSHA 29 CFR 1910.1030(c)(1)(i)-(iii) (osha_29cfr1910_1030.txt)] The plan is reviewed and updated at least once a year, and sooner when tasks, procedures or positions change. Each review must reflect new technology that reduces exposure, record which safer medical devices were considered and put into use, and record that input was asked for from the front-line staff who handle sharps. [VERIFY: OSHA 29 CFR 1910.1030(c)(1)(iv)-(v) (osha_29cfr1910_1030.txt)]

### Controls first, then PPE

The standard ranks its protections. **Engineering controls** and **work practice controls** come first; PPE is added only for the exposure that remains after them. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(i) (osha_29cfr1910_1030.txt)]

- An **engineering control** removes or isolates the hazard itself. Examples are sharps disposal containers, self-sheathing needles, needleless systems, and other devices with built-in sharps injury protection. [VERIFY: OSHA 29 CFR 1910.1030(b), Engineering controls (osha_29cfr1910_1030.txt)] They must be checked and maintained or replaced on a regular schedule. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(ii)]
- A **work practice control** lowers the risk by changing how a person does the task, such as a rule against recapping needles with two hands. [VERIFY: OSHA 29 CFR 1910.1030(b), Work Practice Controls (osha_29cfr1910_1030.txt)]

The work practices that matter most at the draw station:

- **Used needles are not bent, recapped, removed, sheared or broken.** The rare exception is a specific procedure for which the employer can show no alternative; even then the recapping or removal is done with a mechanical device or a one-handed technique. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(vii) (osha_29cfr1910_1030.txt)]
- **No eating, drinking, smoking, applying cosmetics or lip balm, or handling contact lenses** where exposure is reasonably likely. Food and drink are not kept in refrigerators, freezers, shelves or counters where blood or OPIM is present. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(ix)-(x) (osha_29cfr1910_1030.txt)]
- **Procedures are done in a way that keeps splashing, spraying and droplets to a minimum**, and no one pipettes blood by mouth. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xi)-(xii) (osha_29cfr1910_1030.txt)]
- **Specimens travel in leakproof containers.** If the outside of the primary container is contaminated, it goes inside a second leakproof, labeled container; if the specimen could puncture the primary container, the second one must also resist punctures. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xiii) (osha_29cfr1910_1030.txt)]

### The hepatitis B vaccine

The employer must offer the hepatitis B vaccination series to every worker with occupational exposure, at no cost and at a reasonable time and place. It is offered after the worker has had bloodborne pathogens training and within 10 working days of starting the assignment, unless the worker has already completed the series, has tested immune, or has a medical reason not to receive it. [VERIFY: OSHA 29 CFR 1910.1030(f)(1)-(f)(2)(i) (osha_29cfr1910_1030.txt)] The employer cannot require an antibody screening test before giving the vaccine. [VERIFY: OSHA 29 CFR 1910.1030(f)(2)(ii)] A worker who turns the vaccine down signs a declination statement, and if that worker later changes their mind while still covered, the employer must provide it then. [VERIFY: OSHA 29 CFR 1910.1030(f)(2)(iii)-(iv) (osha_29cfr1910_1030.txt) + OSHA Fact Sheet, Hepatitis B Vaccination (osha_factsheet_hbv_vaccine.txt)] The vaccine is made from yeast cultures, not from human blood, so it cannot give the worker hepatitis B. [VERIFY: OSHA Fact Sheet, Hepatitis B Vaccination Protection (osha_factsheet_hbv_vaccine.txt)]

### Training, labels and records

Exposed workers receive training paid for by the employer and held during working hours: when first assigned, at least once a year after that, and again whenever a new task or procedure changes their exposure. It must be given in language and at a level the workers understand. [VERIFY: OSHA 29 CFR 1910.1030(g)(2)(i)-(vi) (osha_29cfr1910_1030.txt)]

Warning labels go on containers of regulated waste, on refrigerators and freezers that hold blood or OPIM, and on containers used to store, transport or ship them. The labels are fluorescent orange or orange-red, with the biohazard symbol and lettering in a contrasting color, and red bags or red containers may be used in place of a label. [VERIFY: OSHA 29 CFR 1910.1030(g)(1)(i)(A)-(E) (osha_29cfr1910_1030.txt)] Inside a facility that handles all specimens under Universal Precautions, specimen containers need no biohazard label while they stay in the building, as long as they are recognizable as specimens; once they leave, the label is required. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xiii)(A) (osha_29cfr1910_1030.txt)]

The employer keeps a confidential medical record for each exposed worker and a record of every training session. [VERIFY: OSHA 29 CFR 1910.1030(h)(1)-(2) (osha_29cfr1910_1030.txt)] Employers who must keep an injury and illness log also keep a **sharps injury log**, described in the next section.

## The Needlestick Safety and Prevention Act

Congress passed the **Needlestick Safety and Prevention Act** (Public Law 106-430), signed November 6, 2000, because sharps injuries stayed common even after the original standard took effect. Its findings cite a CDC estimate that, depending on the device and the procedure, 62 to 88 percent of sharps injuries could potentially be prevented with safer medical devices. [VERIFY: Pub. L. 106-430 §2(8) (publ_106_430_needlestick_act.txt)] The Act did not create a separate rulebook. It directed OSHA to revise the Bloodborne Pathogens Standard in four ways: [VERIFY: Pub. L. 106-430 §3 (publ_106_430_needlestick_act.txt)]

1. **New definitions.** Safer medical devices became examples of engineering controls. A *sharp with engineered sharps injury protection* is a needle or other sharp, including one used to withdraw body fluids or access a vein, with a built-in safety feature that effectively reduces the risk of an exposure incident. A *needleless system* is a device that avoids needles, for example for collecting fluids once venous access is established.
2. **A stronger plan review.** Each yearly update of the exposure control plan must reflect new technology and document that safer devices were considered and adopted.
3. **A sharps injury log.** Covered employers record every percutaneous injury from a contaminated sharp, kept so the injured worker stays confidential. Each entry records at least the kind and brand of device, the department or work area, and how the injury happened.
4. **Front-line input.** Employers must ask non-managerial staff who give direct patient care, and who are exposed to sharps injuries, to help identify, evaluate and choose engineering and work practice controls, and must document that they asked.

For a phlebotomist, the practical result is a needle or lancet with a safety feature, and the expectation that you activate it the moment the device leaves the patient's skin.

## Sharps and biohazard waste

**Sharps containers.** Contaminated sharps go into a container immediately or as soon as feasible. The container must close, resist punctures, be leakproof on its sides and bottom, and be labeled or color-coded. [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(1) (osha_29cfr1910_1030.txt)] While in use it must be:

- easy to reach and as close as feasible to where the sharps are used;
- kept upright the whole time;
- replaced routinely and never allowed to overfill.

[VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(2) (osha_29cfr1910_1030.txt)]

How full is full? Sharps containers carry a **fill line** marked by the manufacturer. Close the container and replace it when the contents reach that line, following your facility's procedure, and never push the contents down to make more room. [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(2)(iii), no overfilling (osha_29cfr1910_1030.txt)]
<!-- FACT-CHECK: replace at the manufacturer's marked fill line (SME-care fact 19; no bare fraction stated) | container labeling + facility procedure; OSHA text says only "not be allowed to overfill" -->

A full container is closed immediately before it is moved, so nothing spills or pokes out, and goes into a second closable, labeled container if it could leak. Reusable sharps containers are never opened, emptied or cleaned by hand. [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(3)-(4) (osha_29cfr1910_1030.txt)]

**The whole assembly goes in.** Because the standard forbids removing a contaminated needle except under the narrow exception above, the needle is not unscrewed from its holder after a draw. Activate the safety feature and discard the needle with the holder attached. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(vii) (osha_29cfr1910_1030.txt)]
<!-- FACT-CHECK: single-use tube holder discarded with the needle attached | OSHA (d)(2)(vii) bars needle removal; holder single-use per manufacturer labeling and facility procedure -->

**Other regulated waste.** Regulated waste includes liquid or semi-liquid blood, items that would release blood if squeezed, items caked with dried blood that could flake off, and contaminated sharps. [VERIFY: OSHA 29 CFR 1910.1030(b), Regulated Waste (osha_29cfr1910_1030.txt)] It goes in containers that close, hold their contents without leaking, are labeled or red, and are closed before removal. Final disposal follows federal, state and local regulations. [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(B)-(C) (osha_29cfr1910_1030.txt)]

**Broken glass.** Contaminated broken glass is never picked up with the hands, even gloved ones. Use a mechanical method such as a brush and dustpan, tongs or forceps. [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(ii)(D) (osha_29cfr1910_1030.txt)]

## When an exposure happens

OSHA defines an **exposure incident** as blood or OPIM reaching the eye, mouth, another mucous membrane or non-intact skin, or piercing the skin (parenteral contact, as in a needlestick, cut or bite), in the course of the job. [VERIFY: OSHA 29 CFR 1910.1030(b), Exposure Incident + Parenteral (osha_29cfr1910_1030.txt)] Blood on intact skin is a reason to wash, but it is not an exposure incident.

**First aid, right away.** CDC's steps after a needlestick, a cut from a sharp, or a splash of a patient's blood or body fluid:

1. Wash a needlestick or cut with soap and water.
2. For a splash to the nose, mouth or skin, flush the area with water.
3. Irrigate the eyes with clean water, saline or a sterile irrigating solution.
4. Report the incident to your supervisor or the person responsible for exposures.
5. Get a medical evaluation from a qualified health care professional at once, and begin any recommended post-exposure treatment as soon as possible.

[VERIFY: CDC Best Practices for Occupational Exposure to Blood (cdc_occupational_exposure_blood.txt)]

OSHA's standard points the same way. When blood or OPIM reaches your skin, the employer must see that you wash it with soap and water right away or at the first feasible moment; a mucous membrane that is hit is flushed with water on the same timetable. [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(vi) (osha_29cfr1910_1030.txt)]

**Why report at once.** Prompt reporting lets the employer arrange a medical evaluation quickly, and early treatment can matter. [VERIFY: OSHA Fact Sheet, Bloodborne Pathogen Exposure Incidents (osha_factsheet_exposure_incidents.txt)] After a report, the employer must immediately make available a **confidential** medical evaluation and follow-up, at no cost to the worker, that includes:

- documenting the route of exposure and the circumstances;
- identifying the source individual, and testing that person's blood for HBV and HIV infectivity once consent is obtained, where the law requires it;
- testing the exposed worker's blood with the worker's consent (if the worker agrees to a blood draw but not yet to HIV testing, the sample is kept for at least 90 days);
- post-exposure prophylaxis when medically indicated, following U.S. Public Health Service recommendations;
- counseling, and evaluation of any illness the worker reports.

[VERIFY: OSHA 29 CFR 1910.1030(f)(1)(ii), (f)(3) (osha_29cfr1910_1030.txt)]

The worker receives the evaluating professional's written opinion within 15 days. It states only whether the hepatitis B vaccine was indicated and received, and that the worker was told the results and about any condition needing follow-up; every other finding stays confidential. [VERIFY: OSHA 29 CFR 1910.1030(f)(5) (osha_29cfr1910_1030.txt)] The incident-reporting section later in this chapter covers the paperwork.

### Cleaning up a blood spill

OSHA requires contaminated work surfaces to be decontaminated with a suitable disinfectant immediately or as soon as feasible after a spill of blood or OPIM. [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(ii)(A) (osha_29cfr1910_1030.txt)] CDC's approach for a patient-care area:

- Wear gloves and any other PPE the task calls for.
- For a small spill, clean the area and then disinfect it.
- For a spill with a large amount of blood, first remove the visible material with absorbent material such as disposable paper towels, and discard it into a leakproof, labeled container; then disinfect the surface. Large amounts of blood can keep even a strong disinfectant from working, which is why the bulk comes off first.
- Use an EPA-registered disinfectant exactly as its label directs, including the dilution and how long the surface must stay wet (the contact time).

[VERIFY: CDC Environmental Infection Control Guidelines, E.3 Spills of Blood and Body Substances (cdc_env_services_spills.txt) + CDC Core Infection Prevention and Control Practices, 5b (cdc_core_ipc_practices.txt)]

If the spill includes broken glass, pick it up with a brush and dustpan or tongs first, as described above.

## Practice items

### Practice set: the chain of infection (Q1-Q6)

**Q1.** A patient's blood carries hepatitis B virus, which lives and multiplies in the patient's body. In the chain of infection, what role does this patient play?

A. Portal of entry
B. Mode of transmission
C. Susceptible host
D. Reservoir

### Answer key
**Q1: D** — Correct: the reservoir is the place where an infectious agent normally lives and multiplies, and people are one of the main reservoirs; chronic hepatitis B carriers can harbor the virus for long periods [VERIFY: CDC Principles of Epidemiology L1 S10, Reservoir]. Why not the others: A is the route by which the agent gets into a new host, not the place it lives; B is how the agent travels between people, such as on hands or a needle; C is the person who could be infected next, whereas this patient is already infected.

<!-- TAG: d1 -->

**Q2.** A phlebotomist has a small scratch on one knuckle and puts on gloves before a draw. Which link in the chain of infection are the gloves protecting?

A. The reservoir, by destroying organisms in the patient's blood
B. The portal of exit, by keeping blood inside the patient's vein
C. The portal of entry, by covering broken skin on the worker's hand
D. The infectious agent, by inactivating any virus that touches the glove

### Answer key
**Q2: C** — Correct: broken skin is a portal of entry for bloodborne agents, and gloves and face protection guard the portals of entry [VERIFY: CDC Principles of Epidemiology L1 S10, Portal of entry + Implications]. Why not the others: A credits the glove with killing organisms in the patient, which a glove does not do; B is wrong because the needle deliberately opens a portal of exit, and the glove does nothing to close it; D is wrong because a glove is a physical barrier, not something that inactivates viruses.

<!-- TAG: d1 -->

**Q3.** Which action breaks the chain of infection at the susceptible host link?

A. Dropping a used needle into a sharps container right after the draw
B. Completing the hepatitis B vaccine series that the employer offers
C. Disinfecting the draw-station counter at the end of every shift
D. Giving a coughing patient a mask to wear in the waiting room

### Answer key
**Q3: B** — Correct: vaccination makes the host resistant by producing antibodies against a specific agent, which strengthens the host link [VERIFY: CDC Principles of Epidemiology L1 S10, Host + Implications]. Why not the others: A removes a sharp that could transmit the agent, which works on the mode of transmission; C cleans an environmental reservoir; D contains the coughing patient's secretions at the portal of exit.

<!-- TAG: d1 -->

**Q4.** A phlebotomist touches a soiled bed rail and then, without cleaning their hands, palpates the next patient's arm. By which mode could an organism spread in this case?

A. Indirect contact, carried by hands from an object to a person
B. Airborne spread, carried on particles suspended in the room air
C. Droplet spread, sprayed a short way by a cough or a sneeze
D. Vector spread, carried by an insect such as a mosquito or tick

### Answer key
**Q4: A** — Correct: indirect contact moves an agent through an intermediate object or person, and the contaminated hands of staff are an important route in health care [VERIFY: CDC Isolation Precautions 2007 I.B.3.a.ii]. Why not the others: B needs fine particles that stay suspended in the air, and nothing in the scenario became airborne; C needs droplets from a patient's respiratory tract, but here the hands carried the organism; D needs a living carrier such as a mosquito, and none is involved.

<!-- TAG: d1 -->

**Q5.** A trainee asks why infection-control programs do not try to remove every link in the chain of infection at once. Which explanation is accurate?

A. Infection spreads only when at least three links are removed together
B. Only the portal of entry can be blocked in a health care setting
C. Breaking any one link stops the agent from reaching a new host
D. The reservoir link matters only for agents that spread through air

### Answer key
**Q5: C** — Correct: transmission needs every step from reservoir to susceptible host, so control measures are aimed at whichever link is most open to intervention [VERIFY: CDC Principles of Epidemiology L1 S10, chain + Implications for public health]. Why not the others: A reverses the logic, since removing even one link is enough to stop spread; B ignores the other links that health care routinely breaks, such as reservoirs by cleaning and hosts by vaccination; D is false, since bloodborne and contact-spread agents also have reservoirs.

<!-- TAG: d1 -->

**Q6.** Through which portal of exit relevant to phlebotomy can hepatitis B virus leave an infected patient?

A. Air breathed out during quiet, normal breathing
B. Tears that collect along the edge of the eyelid
C. Blood that escapes through a puncture in the skin
D. Unbroken skin covering the outer surface of the forearm

### Answer key
**Q6: C** — Correct: CDC gives hepatitis B as an example of an agent that exits through cuts or needles in the skin [VERIFY: CDC Principles of Epidemiology L1 S10, Portal of exit]. Why not the others: A is the respiratory route used by agents such as influenza and tuberculosis, not hepatitis B; B is not a route the source gives for hepatitis B; D is wrong because intact skin is a barrier, and the virus leaves where the skin is broken.

<!-- TAG: d1 -->

### Practice set: Standard Precautions and hand hygiene (Q7-Q15)

**Q7.** To which patients do Standard Precautions apply?

A. Every patient regardless of their known infection status
B. Only patients with a confirmed bloodborne infection
C. Patients whose chart shows a current isolation order
D. Patients who report a fever or a cough at check-in

### Answer key
**Q7: A** — Correct: Standard Precautions are the baseline for all patient care in every setting, whether or not the patient is known or suspected to be infected [VERIFY: CDC Core Infection Prevention and Control Practices, 5]. Why not the others: B limits them to known infections, but many infected patients have no diagnosis; C describes Transmission-Based Precautions, which are added on top; D confuses them with the extra steps taken for respiratory symptoms.

<!-- TAG: d1 -->

**Q8.** At an outpatient draw station, a patient in the waiting area is coughing over and over. Which Standard Precautions measure applies?

A. Draw the specimen in the waiting area so the patient walks less
B. Offer the patient a mask and tissues and seat them apart from others
C. Ask the patient to come back once the cough has completely cleared
D. Put on sterile gloves before speaking with or approaching the patient

### Answer key
**Q8: B** — Correct: respiratory hygiene and cough etiquette call for giving symptomatic patients tissues and masks and separating them from others when space allows [VERIFY: CDC Core Infection Prevention and Control Practices, 5e]. Why not the others: A keeps the coughing patient among other people and does nothing to contain the secretions; C turns a patient away instead of containing the cough at the point of entry; D misplaces the risk, since talking to a patient needs no gloves and the concern is the cough.

<!-- TAG: d1 -->

**Q9.** After a routine draw and glove removal, a phlebotomist's hands have no visible soil on them. Which method of hand hygiene does CDC generally prefer here?

A. Scrubbing with antimicrobial soap for two full minutes
B. Rubbing in an alcohol-based hand sanitizer until dry
C. Rinsing the hands under hot running water without soap
D. Wiping both hands carefully with a dry paper towel

### Answer key
**Q9: B** — Correct: unless the hands are visibly soiled, CDC prefers alcohol-based hand sanitizer in most clinical situations, because it kills germs on the hands better than soap and is easier to use between patients [VERIFY: CDC Hand Hygiene for Healthcare Workers, ABHS versus soap and water]. Why not the others: A is a surgical-style scrub that routine care does not call for; C skips the soap, and CDC advises against hot water because it dries the skin; D removes nothing reliably and is not a hand hygiene method.

<!-- TAG: d1 -->

**Q10.** A tube leaks, and after removing gloves the phlebotomist sees blood on the back of one hand. What should be done?

A. Wash the hands with soap and running water
B. Rub in hand sanitizer and let it dry completely
C. Put a fresh glove on over the soiled area of skin
D. Wipe the spot with an alcohol prep pad

### Answer key
**Q10: A** — Correct: visibly soiled hands are washed with soap and water, and OSHA requires skin that contacts blood to be washed with soap and water immediately or as soon as feasible [VERIFY: CDC Hand Hygiene for Healthcare Workers, When to wash + OSHA 29 CFR 1910.1030(d)(2)(vi)]. Why not the others: B is the method for hands that are not visibly soiled; C traps the blood against the skin instead of removing it; D is a skin antiseptic for the puncture site, not a way to clean blood off the hands.

<!-- TAG: d1 -->

**Q11.** Which technique for alcohol-based hand sanitizer is correct?

A. Rub the palms together briefly, then dry them on a towel
B. Cover every hand surface and rub until the hands feel dry
C. Apply it only to the fingertips that touched the patient
D. Rub for ten seconds, then rinse the product off with water

### Answer key
**Q11: B** — Correct: CDC says to cover all surfaces and rub until the hands feel dry, which takes about 20 seconds, paying attention to the thumbs, fingertips and spaces between the fingers [VERIFY: CDC Hand Hygiene for Healthcare Workers, How to use ABHS]. Why not the others: A stops before the product has done its work and wipes it away; C leaves most of both hands untreated; D rinses away a product that is meant to dry on the skin.

<!-- TAG: d1 -->

**Q12.** A phlebotomist removes their gloves after a draw and is about to see the next patient. Which statement is correct?

A. Hand hygiene is still needed right after the gloves come off
B. Hand hygiene can be skipped because gloves were worn the whole time
C. The same gloves may go back on if no blood was visible on them
D. The gloves can be washed and dried for use on the next patient

### Answer key
**Q12: A** — Correct: gloves do not replace hand hygiene; hands are cleaned immediately after glove removal because soiled gloves can contaminate them [VERIFY: CDC Hand Hygiene for Healthcare Workers, gloves]. Why not the others: B treats gloves as a substitute for hand hygiene, which CDC says they are not; C reuses gloves, but one pair serves one patient; D is prohibited, since disposable gloves are never washed for reuse [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix)(B)].

<!-- TAG: d1 -->

**Q13.** A phlebotomist is drawing blood on a unit that has an outbreak of *C. difficile*. Which hand hygiene method does CDC call for with these patients?

A. Washing with soap and water
B. Alcohol-based hand rub alone
C. An extra pair of gloves instead
D. Antiseptic wipes with no rinse

### Answer key
**Q13: A** — Correct: CDC lists caring for patients during *C. difficile* outbreaks as a time to use soap and water, which removes the spores mechanically [VERIFY: CDC Hand Hygiene for Healthcare Workers, When to wash + CDC Isolation Precautions 2007 I.C.1.a]. Why not the others: B is the usual choice, but this is the named exception where washing is preferred; C replaces hand hygiene with gloves, which CDC rejects; D does not wash the spores away.

<!-- TAG: d1 -->

**Q14.** CDC names specific moments for hand hygiene. Which moment below is on its list?

A. At the start of each shift and again after lunch
B. Immediately before touching a patient
C. After charting, if no gloves were worn
D. Before a draw, if the patient looks ill

### Answer key
**Q14: B** — Correct: CDC lists immediately before touching a patient among its moments for hand hygiene, along with after patient contact and right after glove removal [VERIFY: CDC Hand Hygiene for Healthcare Workers, Know when to clean your hands]. Why not the others: A ties hand hygiene to the clock instead of to patient contact; C makes it depend on whether gloves were worn, but glove use never removes the need; D bases it on how ill the patient looks, when Standard Precautions apply to every patient.

<!-- TAG: d1 -->

**Q15.** A phlebotomist collects specimens at a mobile health fair with no running water. After removing gloves, what does the OSHA standard expect?

A. Wait until back at the main lab to clean the hands
B. Rinse the hands with bottled drinking water only
C. Put on a second pair of gloves for the rest of the day
D. Use antiseptic cleanser now and soap and water later

### Answer key
**Q15: D** — Correct: where a sink is not feasible, the employer provides an antiseptic hand cleanser or towelettes, and a soap-and-water wash follows once a sink can be reached [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(iv)]. Why not the others: A delays hand hygiene that the standard requires immediately or as soon as feasible; B uses water with no soap or antiseptic; C covers contaminated hands instead of cleaning them.

<!-- TAG: d1 -->

### Practice set: personal protective equipment (Q16-Q22)

**Q16.** A phlebotomist is putting on full PPE before entering an isolation room. Which item goes on first?

A. Gloves
B. Face shield
C. Mask
D. Gown

### Answer key
**Q16: D** — Correct: CDC's donning order is gown, then mask or respirator, then goggles or face shield, then gloves [VERIFY: CDC Sequence for Putting On PPE, steps 1-4]. Why not the others: A goes on last, so the glove cuffs can be pulled over the gown sleeves; B is third, after the mask; C is second, after the gown.

<!-- TAG: d1 -->

**Q17.** In CDC's first example for taking off PPE, which item is removed last, just before hand hygiene?

A. The mask or respirator, by its ties or bands
B. The gloves, peeled off so they end inside out
C. The goggles, lifted away from the face by the headband
D. The gown, rolled into an inside-out bundle

### Answer key
**Q17: A** — Correct: in CDC's example 1 the order is gloves, goggles or face shield, gown, then mask or respirator, followed by hand hygiene [VERIFY: CDC How to Safely Remove PPE, Example 1]. Why not the others: B comes off first, because the outside of the gloves is the most contaminated; C is second; D is third, before the mask.

<!-- TAG: d1 -->

**Q18.** A phlebotomist wearing an N95 respirator finishes a draw in an airborne infection isolation room. When does the respirator come off?

A. Inside the room, before the gloves are taken off
B. Just inside the door, before the gown is removed
C. At the bedside, as soon as the draw is finished
D. After leaving the room and closing the door

### Answer key
**Q18: D** — Correct: all PPE except a respirator is removed before leaving the room, and the respirator is removed after leaving and closing the door [VERIFY: CDC How to Safely Remove PPE, Examples 1 and 2]. Why not the others: A, B and C all remove the respirator while still breathing the room's air, which the respirator is there to filter.

<!-- TAG: d1 -->

**Q19.** When putting gloves on over an isolation gown, where should the glove cuffs sit?

A. Tucked under the gown's sleeves, against the skin
B. Rolled down to the palm so the fit stays loose
C. Pulled up over the cuffs of the gown sleeves
D. Folded back on themselves above the wrist bone

### Answer key
**Q19: C** — Correct: CDC's donning sequence has the gloves extend to cover the wrist of the isolation gown [VERIFY: CDC Sequence for Putting On PPE, step 4]. Why not the others: A leaves the gown cuff exposed over the glove, so blood can run onto the sleeve and wrist; B leaves the wrist uncovered; D shortens the glove and leaves a gap at the wrist.

<!-- TAG: d1 -->

**Q20.** Which describes safe removal of an isolation gown?

A. Pull it off over the head by grabbing the front panel
B. Shake it out to check for blood before discarding it
C. Fold it with the soiled outer side facing outward
D. Touch only the inside and roll it up inside out

### Answer key
**Q20: D** — Correct: the front and sleeves of a used gown are contaminated, so it is pulled away touching only the inside, turned inside out and rolled into a bundle for disposal [VERIFY: CDC How to Safely Remove PPE, Example 1, step 3]. Why not the others: A grabs the most contaminated part of the gown; B spreads contamination into the air and onto the worker; C keeps the soiled surface on the outside, where it touches hands and bins.

<!-- TAG: d1 -->

**Q21.** Partway through a draw, a phlebotomist notices a tear in one glove. What should be done?

A. Finish all of the remaining draws, then change both gloves
B. Cover the tear with tape as soon as it is noticed
C. Wash the torn glove with soap and carry on as before
D. Replace the glove as soon as it is safe to do so

### Answer key
**Q21: D** — Correct: a disposable glove that is torn, punctured or no longer works as a barrier is replaced as soon as feasible [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix)(A)]. Why not the others: A keeps working in a failed barrier through several more patients; B patches a failed barrier instead of replacing it; C is prohibited, since disposable gloves are not washed or decontaminated for reuse [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix)(B)].

<!-- TAG: d1 -->

**Q22.** A phlebotomist will uncap specimen tubes at a bench where splashes of blood toward the face can reasonably be expected. What face protection does the OSHA standard call for?

A. Gloves only, because splashes rarely reach the face
B. A cloth face covering worn over the work uniform
C. A mask plus goggles, or a chin-length face shield
D. Ordinary prescription glasses that have no side shields

### Answer key
**Q22: C** — Correct: when splashes, spray or spatter of blood could reach the eyes, nose or mouth, the standard requires masks combined with eye protection such as goggles, or chin-length face shields [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(x)]. Why not the others: A ignores the face when the task makes face contamination foreseeable; B is not protective equipment and does not shield the eyes; D lacks the solid side shields the standard names for glasses used as eye protection.

<!-- TAG: d1 -->

### Practice set: Transmission-Based Precautions (Q23-Q30)

**Q23.** A patient with suspected tuberculosis is in an airborne infection isolation room. What respiratory protection does the phlebotomist wear?

A. A surgical mask tied at the crown and at the neck
B. A face shield with no mask worn under it
C. A cloth face covering brought from home
D. A fit-tested N95 or higher-level respirator

### Answer key
**Q23: D** — Correct: under Airborne Precautions, staff wear an N95 or better respirator that is NIOSH-approved and has been fit-tested [VERIFY: CDC Transmission-Based Precautions, Airborne]. Why not the others: A is the mask for Droplet Precautions or for a patient being moved, not a respirator; B shields against splashes but does not filter the air; C is not PPE and does not filter airborne particles.

<!-- TAG: d1 -->

**Q24.** A door sign shows Droplet Precautions for a patient with influenza. What does the phlebotomist add as they enter the room?

A. A fit-tested respirator, with the door left open
B. A mask, put on upon entering the room
C. A gown and gloves, with no face protection
D. Nothing beyond Standard Precautions

### Answer key
**Q24: B** — Correct: under Droplet Precautions, staff put on a mask upon entering the patient room or space; influenza spreads by the droplet route [VERIFY: CDC Transmission-Based Precautions, Droplet + CDC Isolation Precautions 2007 I.B.3.b]. Why not the others: A is the airborne-level response, and droplet rooms need no special ventilation; C is the Contact Precautions set and leaves the nose and mouth unprotected; D ignores the posted precaution, which adds to Standard Precautions.

<!-- TAG: d1 -->

**Q25.** A patient is on Contact Precautions. What PPE does the phlebotomist wear for a draw in the room?

A. A gown and gloves, put on at entry
B. A fit-tested respirator and nothing else
C. Gloves only, put on at the bedside
D. A face shield worn in place of gloves

### Answer key
**Q25: A** — Correct: Contact Precautions call for a gown and gloves for every interaction that may involve the patient or the patient's surroundings, put on when entering the room [VERIFY: CDC Transmission-Based Precautions, Contact]. Why not the others: B protects the airway, which is not the route for contact spread, and leaves the hands and clothing bare; C leaves out the gown and waits until the bedside, when the room itself is already a source; D drops the gloves, the main barrier for contact spread.

<!-- TAG: d1 -->

**Q26.** A reusable item from a phlebotomy tray was used in the room of a patient on Contact Precautions. What must happen before it is used for another patient?

A. It is cleaned and disinfected first
B. It is wiped with dry gauze and returned
C. It is left in the hallway for an hour
D. It stays in the tray until shift change

### Answer key
**Q26: A** — Correct: equipment for Contact Precautions patients should be disposable or dedicated, and an item that must be shared is cleaned and disinfected before use on another patient [VERIFY: CDC Transmission-Based Precautions, Contact]. Why not the others: B removes no organisms; C relies on time instead of disinfection; D carries a contaminated item around the facility and to the next patient.

<!-- TAG: d1 -->

**Q27.** A patient with measles needs a blood draw. The assigned phlebotomist has no evidence of measles immunity, and an immune colleague is available. What is the appropriate step?

A. Enter wearing a surgical mask and a gown
B. Enter once the patient has put on a mask
C. Have the immune colleague do the draw
D. Postpone the draw until the rash fades

### Answer key
**Q27: C** — Correct: CDC advises keeping susceptible staff out of the rooms of patients with measles, chickenpox or disseminated zoster when immune staff are available [VERIFY: CDC Transmission-Based Precautions, Airborne]. Why not the others: A sends a susceptible worker in with a mask that does not filter airborne particles; B relies on the patient's mask while the susceptible worker still enters; D delays a needed specimen for a reason the guidance does not give.

<!-- TAG: d1 -->

**Q28.** Why is a patient with tuberculosis placed in an airborne infection isolation room rather than an ordinary private room?

A. So staff can skip gloves while giving care
B. Because the droplets fall within a few feet
C. So that visitors can enter with no PPE at all
D. Because its air handling contains particles

### Answer key
**Q28: D** — Correct: airborne agents ride on fine particles that stay infective over time and distance, so they need special air handling and ventilation to contain them and remove them safely [VERIFY: CDC Isolation Precautions 2007 I.B.3.c]. Why not the others: A is false, since Standard Precautions, including gloves for blood, still apply; B describes droplet spread, which is the reason droplet rooms do not need special air handling; C is false, since the room protects the rest of the building, not people who walk into it unprotected.

<!-- TAG: d1 -->

**Q29.** Which statement about Transmission-Based Precautions is accurate?

A. They replace Standard Precautions for isolated patients
B. They begin only after a lab confirms the infection
C. They are added on top of Standard Precautions
D. They apply only in hospital intensive care units

### Answer key
**Q29: C** — Correct: Transmission-Based Precautions are a second tier used in addition to Standard Precautions [VERIFY: CDC Transmission-Based Precautions, At a glance]. Why not the others: A drops the baseline protections, which never stop; B waits too long, since they start when an infection is suspected and are adjusted once results return [VERIFY: CDC Core Infection Prevention and Control Practices, 6]; D is wrong because they are used across settings, including outpatient clinics and long-term care.

<!-- TAG: d1 -->

**Q30.** A patient on Droplet Precautions must be taken to another department for a test. What is done during transport?

A. The patient wears a mask
B. The escort wears a respirator
C. The hallway is cleared first
D. The patient wears gloves

### Answer key
**Q30: A** — Correct: when a patient on Droplet Precautions has to leave the room, the patient wears a mask and follows cough etiquette [VERIFY: CDC Transmission-Based Precautions, Droplet]. Why not the others: B is airborne-level protection, and it protects only the escort, not the people passed in the hallway; C does nothing about the droplets the patient produces; D does not contain respiratory droplets.

<!-- TAG: d1 -->

### Practice set: the Bloodborne Pathogens Standard and the Needlestick Act (Q31-Q41)

**Q31.** Which statement about a facility's exposure control plan is accurate?

A. It is a spoken briefing given to new hires on their first day
B. It is a written plan reviewed and updated at least once a year
C. It is kept confidential from the employees whom it covers
D. It is required only in research labs that grow HIV or HBV

### Answer key
**Q31: B** — Correct: employers with exposed workers must have a written exposure control plan, review and update it at least annually, and make it accessible to employees [VERIFY: OSHA 29 CFR 1910.1030(c)(1)(i)-(iv)]. Why not the others: A is not a written plan and is never reviewed; C contradicts the rule that employees can get a copy; D confuses the plan with extra rules for HIV and HBV research labs, while the plan itself applies to every employer with occupational exposure.

<!-- TAG: d1 -->

**Q32.** A facility switches to needles with a shield that locks over the tip right after use. Under the OSHA standard, what type of control is this?

A. A work practice control
B. Personal protective equipment
C. An engineering control
D. A housekeeping measure

### Answer key
**Q32: C** — Correct: engineering controls isolate or remove the hazard, and they include sharps with built-in injury protection [VERIFY: OSHA 29 CFR 1910.1030(b), Engineering controls + Sharps with engineered sharps injury protections]. Why not the others: A changes how a worker performs a task, not the device itself; B is gear worn on the body, such as gloves or a face shield; D concerns cleaning and decontaminating the worksite.

<!-- TAG: d1 -->

**Q33.** Under the OSHA standard, which item below counts as a work practice control?

A. A sharps container mounted at the draw station
B. Never recapping a used needle with two hands
C. A needle with a shield that locks over its tip
D. A face shield worn when splashes are likely

### Answer key
**Q33: B** — Correct: a work practice control changes the way a task is done, and OSHA's own example is prohibiting two-handed recapping [VERIFY: OSHA 29 CFR 1910.1030(b), Work Practice Controls]. Why not the others: A and C are engineering controls, which act on the hazard through equipment; D is personal protective equipment.

<!-- TAG: d1 -->

**Q34.** OSHA allows a contaminated needle to be recapped only in rare cases where the employer shows no alternative is feasible. How must the recapping be done then?

A. With both hands, holding the cap steady at eye level
B. With a one-handed technique or a mechanical device
C. After first wiping the needle with an alcohol pad
D. Only while wearing two pairs of gloves on each hand

### Answer key
**Q34: B** — Correct: when recapping is allowed at all, it must be done with a mechanical device or a one-handed technique [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(vii)(A)-(B)]. Why not the others: A brings the free hand toward the needle point, which the rule exists to prevent; C does nothing to protect the hand; D relies on gloves, which a needle can pierce.

<!-- TAG: d1 -->

**Q35.** A newly hired phlebotomist asks about the hepatitis B vaccine. Which statement is accurate?

A. The employee pays for it and claims the cost back later
B. It is offered only after a positive antibody screening
C. The full series must be finished before the first day
D. The employer makes it available at no cost to the worker

### Answer key
**Q35: D** — Correct: the employer must make the hepatitis B vaccine series available to exposed workers at no cost, after training and within 10 working days of initial assignment [VERIFY: OSHA 29 CFR 1910.1030(f)(1)(ii)(A), (f)(2)(i)]. Why not the others: A shifts a cost the standard places on the employer; B is barred, since prescreening cannot be a condition of vaccination [VERIFY: OSHA 29 CFR 1910.1030(f)(2)(ii)]; C misstates the timing, which runs from initial assignment.

<!-- TAG: d1 -->

**Q36.** A phlebotomist turns down the hepatitis B vaccine when it is first offered, then asks for it eight months later while still in the same job. What does the standard require?

A. The employer must make the vaccine available at that time
B. The worker gave up eligibility by declining the first offer
C. The worker must now pay, because the first offer was refused
D. The worker must first pass an antibody test to qualify

### Answer key
**Q36: A** — Correct: a worker who declines and later accepts while still covered by the standard must be given the vaccine at that time, and the declination form itself says so [VERIFY: OSHA 29 CFR 1910.1030(f)(2)(iii) + OSHA Fact Sheet, Hepatitis B Vaccination]. Why not the others: B contradicts that rule; C is wrong, since the vaccine stays free while the worker is covered; D adds a prescreening condition the standard forbids.

<!-- TAG: d1 -->

**Q37.** Under the OSHA standard, when must a hospital phlebotomist wear gloves?

A. Only when the patient's chart lists HIV or hepatitis B virus
B. During vascular access procedures such as venipuncture
C. Only when the phlebotomist has an open cut on a hand
D. Whenever the patient asks to see gloves being worn

### Answer key
**Q37: B** — Correct: gloves are required when performing vascular access procedures, as well as whenever hand contact with blood or OPIM can reasonably be expected [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix)]. Why not the others: A bases protection on a known diagnosis, while the standard treats all blood as potentially infectious; C makes gloves conditional, a narrower rule that the standard keeps only for some volunteer blood donation centers [VERIFY: OSHA 29 CFR 1910.1030(d)(3)(ix)(D)]; D leaves a safety requirement to the patient's preference.

<!-- TAG: d1 -->

**Q38.** During a quiet hour, a phlebotomist wants to drink coffee at the specimen-processing bench. What does the standard say?

A. Drinking is prohibited in that work area
B. It is allowed if the cup has a tight-fitting lid
C. It is allowed once gloves are removed
D. It is allowed as long as no specimens are open

### Answer key
**Q38: A** — Correct: eating and drinking are prohibited in work areas where occupational exposure is reasonably likely [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(ix)]. Why not the others: B, C and D all describe exceptions that the standard never makes, since a processing bench handles blood all shift, whether or not a tube is open at the moment.

<!-- TAG: d1 -->

**Q39.** A staff member puts a lunch bag into the refrigerator that holds blood specimens waiting for pickup. What is the problem?

A. Lunch must be kept in a freezer, never in a refrigerator
B. The lunch bag needs a biohazard label of its own
C. The refrigerator must be set colder to hold food
D. Food is not to be kept where blood specimens are stored

### Answer key
**Q39: D** — Correct: food and drink must not be kept in refrigerators, freezers or on counters where blood or OPIM is present [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(x)]. Why not the others: A is wrong, since freezers that hold blood are covered by the same rule; B labels the food instead of removing it; C changes the temperature but leaves food beside specimens, which is what the rule forbids.

<!-- TAG: d1 -->

**Q40.** What did the Needlestick Safety and Prevention Act add to OSHA's Bloodborne Pathogens Standard?

A. Yearly review of safer devices with input from front-line staff
B. A ban on every hollow-bore needle used in hospitals
C. A rule that every patient be tested for HIV before each blood draw
D. A rule that workers buy their own safety devices

### Answer key
**Q40: A** — Correct: the Act required exposure control plan reviews to document annual consideration and adoption of safer medical devices, and required employers to seek input from non-managerial patient-care staff [VERIFY: Pub. L. 106-430 §3(4), (6)]. Why not the others: B overstates the Act, which promotes safer devices rather than banning needles; C is not in the Act; D contradicts the standard, which puts the cost of protection on the employer.

<!-- TAG: d1 -->

**Q41.** After a needlestick, an entry is made in the facility's sharps injury log. Which detail must the entry include?

A. The injured worker's home address
B. The source patient's diagnosis
C. The kind and brand of device involved
D. The supervisor's performance rating

### Answer key
**Q41: C** — Correct: each log entry records at least the type and brand of device, the department or work area, and an explanation of how the injury happened [VERIFY: Pub. L. 106-430 §3(5) + OSHA 29 CFR 1910.1030(h)(5)]. Why not the others: A is not required, and the log must protect the injured worker's confidentiality; B is private medical information that the log does not collect; D is an unrelated personnel matter that the log does not record.

<!-- TAG: d1 -->

### Practice set: sharps and biohazard waste (Q42-Q48)

**Q42.** Where should the sharps container be during a bedside draw?

A. On the supply cart parked in the hallway outside
B. Within easy reach, close to where the needle is used
C. On the floor next to the bed, tipped toward the worker
D. Behind the patient's head, out of the patient's view

### Answer key
**Q42: B** — Correct: during use, sharps containers must be easily accessible and as close as feasible to where sharps are used [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(2)(i)]. Why not the others: A forces the worker to carry an exposed needle out of the room; C tilts the container, which must stay upright throughout use; D puts the container where the worker must reach across the patient with a used needle.

<!-- TAG: d1 -->

**Q43.** A phlebotomist is deciding when a bedside sharps container is ready to be closed and replaced. What marks that point?

A. The fill line printed on the container by its maker
B. The moment no more needles fit through the opening
C. The end of each shift, no matter how full it is
D. The point at which it becomes too heavy to lift

### Answer key
**Q43: A** — Correct: containers are replaced routinely and must not be allowed to overfill; the manufacturer's marked fill line shows when to close and replace one under the facility's procedure [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(2)(iii)]. Why not the others: B waits until the container is overfilled, when the next sharp can stick out or catch a hand; C ignores how full it is, so a busy container could overfill before shift change; D uses weight, which has no link to the safe fill level.

<!-- FACT-CHECK: fill line marked by the container's manufacturer; no bare fraction stated (SME-care fact 19) | container labeling + facility procedure -->

<!-- TAG: d1 -->

**Q44.** After a venipuncture with a single-use tube holder, how is the needle discarded?

A. Safety feature engaged, still attached to its holder
B. Unscrewed from the holder by hand so the holder can be reused
C. Bent first, so that it cannot be used a second time
D. Recapped with two hands, then dropped into the bin

### Answer key
**Q44: A** — Correct: contaminated needles are not removed, bent or recapped except under a narrow exception, so the safety feature is activated and the needle goes into the sharps container with its holder [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(vii)]. Why not the others: B removes a contaminated needle by hand, which the standard bars; C bends it, which is also prohibited; D uses two-handed recapping, the work practice the standard singles out.

<!-- FACT-CHECK: single-use holder discarded with the needle attached | OSHA (d)(2)(vii); holder single-use per manufacturer and facility -->

<!-- TAG: d1 -->

**Q45.** A clinic is choosing new sharps containers. Which set of features does the OSHA standard require?

A. Clear plastic walls, a wide-open lid and a foot-operated pedal
B. Cardboard walls lined with a red bag and a fold-down lid
C. Thin glass walls so the fill level is easy to see at a glance
D. Closable, puncture resistant, leakproof and labeled

### Answer key
**Q45: D** — Correct: containers for contaminated sharps must be closable, puncture resistant, leakproof on the sides and bottom, and labeled or color-coded [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)(1)]. Why not the others: A gives a lid that cannot be closed for removal and says nothing about puncture resistance; B uses walls a needle can pierce; C uses a material that can break and leave sharps loose.

<!-- TAG: d1 -->

**Q46.** Which marking meets the OSHA labeling rule for a container of regulated waste?

A. A plain white label that reads "used supplies" in black
B. A green bag printed with the facility's own logo
C. A red bag or a fluorescent orange-red biohazard label
D. A handwritten note taped to the lid by the user

### Answer key
**Q46: C** — Correct: warning labels are fluorescent orange or orange-red with the biohazard legend in a contrasting color, and red bags or red containers may be used in place of labels [VERIFY: OSHA 29 CFR 1910.1030(g)(1)(i)(B)-(E)]. Why not the others: A lacks the required color and biohazard legend; B is neither red nor labeled; D lacks the required legend and can come loose, while labels must be fixed so they are not lost.

<!-- TAG: d1 -->

**Q47.** A glass specimen tube breaks on the floor and blood spills around the pieces. How are the fragments picked up?

A. By hand, while wearing two pairs of gloves
B. With a brush and dustpan, tongs or forceps
C. With a damp paper towel held in a gloved hand
D. By sweeping them under the counter for later

### Answer key
**Q47: B** — Correct: contaminated broken glass must not be picked up directly with the hands; it is cleaned up by mechanical means such as a brush and dustpan, tongs or forceps [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(ii)(D)]. Why not the others: A still uses the hands, and glass cuts through gloves; C presses the hand onto the shards through a thin towel; D leaves contaminated sharps where someone will meet them later.

<!-- TAG: d1 -->

**Q48.** Before a specimen is sent to an outside lab, the phlebotomist notices blood smeared on the outside of the tube. What does the standard require?

A. Wipe it with a dry towel and send it as it is
B. Peel off the label so that the smeared blood does not spread
C. Pour the specimen into a clean tube and relabel
D. Place it inside a second leakproof and labeled container

### Answer key
**Q48: D** — Correct: if the outside of a primary specimen container is contaminated, it goes inside a second container that prevents leakage and is labeled or color-coded [VERIFY: OSHA 29 CFR 1910.1030(d)(2)(xiii)(B)]. Why not the others: A sends a still-contaminated container on its way; B destroys the identification on the specimen; C opens the tube and creates a new splash and labeling risk.

<!-- TAG: d1 -->

### Practice set: exposures and spills (Q49-Q55)

**Q49.** While activating the safety device, a phlebotomist is stuck by the used needle. What is the first thing to do?

A. Finish labeling the tubes, then report the injury
B. Wash the puncture site with soap and water
C. Pour bleach over the puncture to kill any virus
D. Wait to see whether the site turns red or swells

### Answer key
**Q49: B** — Correct: CDC's first step after a needlestick or cut is to wash the site with soap and water, followed by reporting and prompt medical evaluation [VERIFY: CDC Best Practices for Occupational Exposure to Blood]. Why not the others: A puts paperwork ahead of first aid and delays the report; C uses a harsh surface disinfectant on skin, which is not among CDC's steps; D waits for signs of infection, when evaluation and any treatment should start as soon as possible.

<!-- TAG: d1 -->

**Q50.** Blood splashes into a phlebotomist's eye while a tube is being uncapped. What should be done right away?

A. Rub the eye gently to clear it, then finish the draw
B. Cover the eye with a gauze pad and watch for any redness
C. Irrigate the eye with clean water, saline or sterile irrigant
D. Rinse the eye with the alcohol from a prep pad

### Answer key
**Q50: C** — Correct: CDC's step for an eye splash is irrigation with clean water, saline or a sterile irrigant, followed by reporting and medical evaluation [VERIFY: CDC Best Practices for Occupational Exposure to Blood]. Why not the others: A delays first aid and rubs the blood across the eye; B leaves the blood in the eye; D puts an irritant into the eye instead of flushing it.

<!-- TAG: d1 -->

**Q51.** After washing a needlestick wound with soap and water, what should the phlebotomist do next?

A. Wait until the end of the shift to mention it
B. Report it only if symptoms appear later on
C. Report it right away and get a medical evaluation
D. Keep it private to avoid a mark on the record

### Answer key
**Q51: C** — Correct: the exposure is reported to the supervisor and a medical evaluation is sought immediately; early reporting lets the employer arrange evaluation and any treatment quickly [VERIFY: CDC Best Practices for Occupational Exposure to Blood + OSHA Fact Sheet, Exposure Incidents]. Why not the others: A delays an evaluation that should start at once; B waits for symptoms, by which time preventive treatment may come too late; D blocks the follow-up the employer must provide, and the evaluation is confidential anyway.

<!-- TAG: d1 -->

**Q52.** Which describes the medical evaluation an employer must offer after an exposure incident?

A. It is optional, and the employee covers its cost
B. It is confidential and free to the employee
C. It waits until the source patient's results return
D. It is carried out by the worker's direct supervisor

### Answer key
**Q52: B** — Correct: after a report, the employer must immediately make available a confidential medical evaluation and follow-up at no cost to the employee [VERIFY: OSHA 29 CFR 1910.1030(f)(1)(ii)(A), (f)(3)]. Why not the others: A puts the cost on the worker, which the standard forbids; C delays an evaluation that must be made available immediately; D is wrong, since it is done by or under a licensed physician or other licensed health care professional [VERIFY: OSHA 29 CFR 1910.1030(f)(1)(ii)(C)].

<!-- TAG: d1 -->

**Q53.** Which event is an exposure incident under the OSHA standard?

A. Blood landing on intact skin of the forearm
B. Touching a capped, clean tube with bare hands
C. Blood splashing into the mouth during processing
D. Drawing blood from a patient known to have hepatitis B virus

### Answer key
**Q53: C** — Correct: an exposure incident is contact of blood or OPIM with the eye, mouth, another mucous membrane or non-intact skin, or a parenteral contact such as a needlestick [VERIFY: OSHA 29 CFR 1910.1030(b), Exposure Incident]. Why not the others: A involves intact skin, which is washed but is not an exposure incident; B involves no blood or OPIM at all; D describes a routine task, and the diagnosis alone creates no exposure without contact.

<!-- TAG: d1 -->

**Q54.** In an outpatient draw room, a large amount of blood spills from a broken tube onto the floor. The glass has been removed with a dustpan. After putting on gloves, what is the correct order of cleanup?

A. Spray disinfectant onto the pooled blood, then leave it
B. Spread the blood thin with alcohol and let it air dry
C. Absorb the visible blood first, then disinfect the area
D. Cover it with a towel and leave it for housekeeping

### Answer key
**Q54: C** — Correct: for spills with a large amount of blood, the visible material is removed first with absorbent material, and then the surface is disinfected, because heavy blood can keep a disinfectant from working [VERIFY: CDC Environmental Infection Control Guidelines, E.3 (cdc_env_services_spills.txt)]. Why not the others: A leaves the bulk of the blood in place, which can protect organisms from the disinfectant; B spreads the contamination and uses alcohol in place of a registered disinfectant; D leaves a known spill undecontaminated, while OSHA requires decontamination immediately or as soon as feasible [VERIFY: OSHA 29 CFR 1910.1030(d)(4)(ii)(A)].

<!-- TAG: d1 -->

**Q55.** What determines how long an EPA-registered disinfectant must stay wet on a surface after a blood spill?

A. The phlebotomist's own sense of when the surface looks clean
B. One standard minute that applies to every product
C. The time the surface takes to air dry on its own
D. The instructions on the product manufacturer's label

### Answer key
**Q55: D** — Correct: EPA-registered disinfectants are used according to the manufacturer's instructions, including the use dilution and contact time [VERIFY: CDC Environmental Infection Control Guidelines, E.3 + CDC Core Infection Prevention and Control Practices, 5b]. Why not the others: A substitutes appearance for a tested contact time; B assumes a single time for all products, when each label sets its own; C lets evaporation decide, which may cut the contact time short.

<!-- TAG: d1 -->
