<!-- drafting-notes
Chapter 5, domain d3a, 56 items, outline 3A1-3A7 (test-plan knowledge k43-k58).
Drafted 2026-10-28 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New sources this chapter are listed in tools/refcache/_pending/05-intake-vital-signs.json
(MedlinePlus pulse oximetry, measuring blood pressure, temperature measurement, aging and vital
signs, the encyclopedia vital-signs page, head circumference, apnea, hypoventilation, breathing
difficulty, depression screening, mental status testing; NHLBI low blood pressure and waist
circumference; AHRQ 5 A's; OWH
menstrual cycle; NIA falls; NCI pain PDQ; three PMC articles on blood-pressure technique,
attributed tier 2 and cross-checked). CDC STEADI and CDC child BMI pages refused scripted reads:
not used; orthostatic timing/criteria are deferred to facility protocol, child BMI uses the cached
CDC growth-chart thresholds (85th/95th).
Normal ranges differ by source (respirations 12-18 vs 12-20; temperature 97-99 vs 97.7-99.1 F):
they print with "typically" and the source, and no item is keyed on a boundary value.
High-risk rows touched: 10 (adult ranges), 11 (BP categories), 12 (adult BMI), 24 (conversions).
No fictional names. Roles only. No figures in this chapter (PLAN.md section 4).
-->

# Chapter 5: Patient Intake and Vital Signs

Almost every visit starts the same way: you bring the patient back, confirm who they are, find out why they came, and measure the numbers the provider will look at first. Patients see this part of the job more than any other, and it is where many errors begin or get caught. On the CCMA exam, the intake and vitals domain tests whether you can do these steps safely and accurately, convert between units, and recognize when a finding has to reach the provider now rather than later.

Everything below is what the exam expects a CCMA to know. Normal ranges differ from one source to another, so this chapter prints the cited source's numbers as typical values. Your facility's policy, the device manufacturer's instructions and the provider's order govern real practice. The medical assistant measures, records and reports; deciding what a finding means is the provider's job.

## Keeping patients safe in the clinical area (3A1) {#ch05-clinical-safety}

Safety starts when you call the patient's name in the waiting room and lasts until they walk out.

**Falls.** Falls are common among older adults, and the risk climbs with age. [VERIFY: nia_falls_prevention (What causes falls in older adults?)] Risk factors you can spot at intake include weak legs or poor balance, dementia or mild cognitive impairment, a hurried trip to the restroom, unsafe footwear, a blood pressure that drops when the person stands, and medicines that cause dizziness or confusion. The more medicines a person takes, the higher the risk. [VERIFY: nia_falls_prevention (What causes falls in older adults?)] In practice: walk beside an unsteady patient, keep the path to the exam room clear, lock wheelchair brakes and move the footrests aside before a transfer, use the table step and offer an arm, and do not leave a dizzy patient alone on a raised table.

**Allergies at each visit.** Ask about and confirm allergies (medicines, foods, latex, tape) at each visit and update the record, since a new allergy can appear at any time. Latex is in gloves and many other everyday products, and repeated contact with its protein can sensitize a person, so a latex-allergic patient needs latex-free supplies set out before care begins. [VERIFY: medlineplus_latex_allergy (summary)]

**The room itself.** Wipe up spills, keep cords and stools out of walkways, and check equipment before the patient arrives: an intact cuff and tubing, thermometer probe covers stocked, a scale that reads zero. A patient in distress during intake, such as one with chest pain or severe trouble breathing, comes first. Stop the routine and get the provider at once.

## Identifying the patient (3A2) {#ch05-patient-id}

Correct numbers in the wrong chart are as dangerous as no numbers at all. The Joint Commission's patient-safety goals call for at least two patient identifiers whenever care is given, and a patient's room or where they happen to be sitting never counts as one. [VERIFY: joint-commission-2026-hospital-npg (NPG.01.01.01)] Common identifiers are the patient's full name, date of birth and medical record number; some offices also use a phone number or the last four digits of the Social Security number. <!-- FACT-CHECK: identifier examples include an assigned ID such as the medical record number and a telephone number | joint-commission-2026-hospital-npg.txt l.19-21 -->

- **Ask, do not tell.** Have the patient state their name and birth date ("What is your full name, and what is your birth date?") instead of reading the name aloud and waiting for a nod. An anxious or hard-of-hearing patient may agree to someone else's name.
- **Match three ways.** The answers must match the chart, the order and any label you print.
- **Same-name patients** are why one identifier is never enough. If the birth date does not match, stop and resolve it before you record a single value.
- **Children and patients who cannot answer** are identified through a parent, guardian or caregiver, checked against the record or an ID band.

### Practice set: safety and identification (Q1-Q8)

**Q1.** An 82-year-old patient who takes several medicines says he felt lightheaded getting out of his car. He is now seated on the raised exam table waiting for the provider. What should the medical assistant do?

A. Raise the table a little higher and step out to set up the next exam room
B. Stay with the patient, keep him seated safely, and let the provider know
C. Have him stand and walk the hallway to see whether the feeling comes back
D. Note the comment in the chart and leave the room as usual until called

### Answer key
**Q1: B** — Correct: older age, dizziness and taking many medicines all raise the chance of a fall, so a lightheaded patient on a raised table is not left alone. [VERIFY: nia_falls_prevention (What causes falls in older adults?)] Why not the others: A leaves an at-risk patient alone on a higher surface; C tests his balance in the riskiest possible way; D documents the risk but does nothing to prevent the fall.

<!-- TAG: d3a | OUTLINE: 3A1 | TEACH: ch05-clinical-safety -->

**Q2.** A patient arrives in a wheelchair and needs to move onto the exam table. What should the medical assistant do before the patient stands?

A. Ask the patient to push up quickly from the armrests to save time
B. Lock both wheelchair brakes and move the footrests out of the way
C. Roll the chair beside the table and leave the brakes free to adjust
D. Lift the patient under the arms and pivot her onto the table alone

### Answer key
**Q2: B** — Correct: a chair that can roll and footrests underfoot both invite a fall, so the brakes are locked and the footrests moved before the patient rises. Why not the others: A rushes the transfer and skips securing the chair; C leaves the chair free to roll away mid-transfer; D risks injury to both people instead of a planned, assisted transfer.

<!-- FACT-CHECK: locking brakes and clearing footrests before a transfer is fall prevention (no agency page states the step; general safety practice) | nia_falls_prevention.txt l.17 (environmental hazards cause falls) -->
<!-- TAG: d3a | OUTLINE: 3A1 | TEACH: ch05-clinical-safety -->

**Q3.** During intake, a patient scheduled for a wound check says she gets hives from rubber gloves. What is the medical assistant's best action?

A. Put on two pairs of standard gloves so less material touches her skin
B. Make a note to mention it if she has a reaction during the visit
C. Ask her to take an antihistamine before the provider comes in
D. Flag the allergy in the record and set out latex-free supplies

### Answer key
**Q3: D** — Correct: latex is found in gloves and other supplies, so a latex allergy is recorded and latex-free items are in the room before care starts. [VERIFY: medlineplus_latex_allergy (summary)] Why not the others: A still exposes her to latex; B waits for harm instead of preventing it; C is medication advice outside the medical assistant's role.

<!-- TAG: d3a | OUTLINE: 3A1 | TEACH: ch05-clinical-safety -->

**Q4.** While the medical assistant is taking a history, a patient in for a medication refill grips his chest and says it feels like a heavy weight is pressing on it. What should the medical assistant do?

A. Stop the intake and get the provider to the room right away
B. Finish the history quickly so the chart is complete for the provider
C. Ask him to rate the pain and recheck it after the vital signs are done
D. Offer him water and suggest he rest in the waiting room for a while

### Answer key
**Q4: A** — Correct: a patient in distress, such as one with chest pain, comes before the routine, so the medical assistant stops and brings the provider at once. Why not the others: B puts paperwork ahead of a possible emergency; C delays care while symptoms may worsen; D moves a possibly unstable patient out of sight.

<!-- FACT-CHECK: chest heaviness or pressure is a heart attack warning sign needing immediate attention | nhlbi_heart_attack_symptoms.txt l.70 -->
<!-- TAG: d3a | OUTLINE: 3A1 | TEACH: ch05-clinical-safety -->

**Q5.** Which pair of identifiers best confirms a patient's identity before vital signs are recorded?

A. Full name and date of birth stated by the patient
B. Full name and the number of the exam room assigned
C. Appointment time and the name printed on the schedule
D. The patient's nod when the medical assistant reads the name

### Answer key
**Q5: A** — Correct: at least two person-specific identifiers are used, and name plus date of birth, stated by the patient, meets that standard. [VERIFY: joint-commission-2026-hospital-npg (NPG.01.01.01)] Why not the others: B uses a location, which is ruled out as an identifier; C pairs a name with a schedule detail that is not tied to the person; D is one identifier confirmed only by a gesture.

<!-- TAG: d3a | OUTLINE: 3A2 | TEACH: ch05-patient-id -->

**Q6.** How should the medical assistant confirm identity with a patient who has just been called back from the waiting room?

A. "You're the 10:15 appointment, right?"
B. "What is your full name, and what is your birth date?"
C. "Are you the patient born on March 3?"
D. "Your name is on my list, so let's go ahead."

### Answer key
**Q6: B** — Correct: an open request makes the patient supply both identifiers, so a nervous or hard-of-hearing person cannot simply agree with a wrong name. Why not the others: A relies on the schedule instead of the person; C invites a yes to a birth date the patient may not have heard; D confirms nothing at all.

<!-- FACT-CHECK: open-ended identification (patient states identifiers) is the safer method; JC requires two identifiers but does not prescribe the phrasing | joint-commission-2026-hospital-npg.txt l.16-18 -->
<!-- TAG: d3a | OUTLINE: 3A2 | TEACH: ch05-patient-id -->

**Q7.** Two patients with the same first and last name are checked in for afternoon visits. When asked, the patient in the exam room gives a birth date that does not match the chart that is open on the screen. What should the medical assistant do?

A. Record the vital signs in the open chart and fix the mismatch later
B. Use the name alone, since it matches, and continue with the intake
C. Stop and find the correct chart by a second identifier before recording
D. Ask the patient whether the birth date in the chart is close enough

### Answer key
**Q7: C** — Correct: a name match alone does not identify a patient, so the mismatch is resolved with a second identifier before any value goes into a record. [VERIFY: joint-commission-2026-hospital-npg (NPG.01.01.01)] Why not the others: A knowingly puts data into what may be another person's record; B depends on a single identifier that two patients share; D lets the patient approve a wrong identifier.

<!-- TAG: d3a | OUTLINE: 3A2 | TEACH: ch05-patient-id -->

**Q8.** A 3-year-old is brought in by her father for a sick visit. How should the medical assistant identify the child?

A. Ask the child to say her own name and accept whatever answer she gives you
B. Have the father state her full name and birth date, then match the record
C. Use the father's name and birth date, since he is the account holder
D. Skip identification because the father has already signed in at the desk

### Answer key
**Q8: B** — Correct: when a patient cannot reliably answer, a parent or guardian supplies the child's two identifiers, which are matched to the record. [VERIFY: joint-commission-2026-hospital-npg (NPG.01.01.01)] Why not the others: A relies on a toddler's answer; C identifies the parent, not the patient; D treats check-in as a substitute for identification at the point of care.

<!-- TAG: d3a | OUTLINE: 3A2 | TEACH: ch05-patient-id -->

## The intake interview: purpose of the visit and history (3A3) {#ch05-intake-history}

The intake gives the provider a quick, accurate picture before they walk in. Work from the record's templates, but listen as well as type.

**Purpose of the visit and chief complaint.** Ask an open question ("What brings you in today?"). Record the main reason in the patient's own words, in quotation marks when your office does so, then add the basic details: where it is, when it started, how bad it is, what makes it better or worse. Do not turn a description into a diagnosis: "my stomach has hurt for 3 days" is charted as the patient said it, not as "gastritis."

**The parts of the history.** Most records divide the history the same way:

- **Past medical history:** long-term conditions, past serious illnesses, hospital stays, immunizations, pregnancies.
- **Surgical history:** operations and procedures, with approximate dates.
- **Medications and allergies:** prescription and over-the-counter medicines, vitamins and supplements, with dose and how often taken; allergies and the type of reaction.
- **Family history:** health of parents, siblings and children, and conditions that run in families, such as heart disease, diabetes, high blood pressure or cancer.
- **Social history:** tobacco, alcohol and drug use; occupation; living situation; exercise and diet; sexual history when relevant.

Hypertension in a parent or sibling, for example, is one reason a provider may want blood pressure checked more often. [VERIFY: medlineplus_measuring_blood_pressure (Why do I need a blood pressure test?)]

## Screenings and wellness questions (3A3) {#ch05-screenings}

Many offices build short screening questions into every intake. The medical assistant asks them in a neutral, private way, records the answers or scores, and passes positive screens to the provider. A screen is not a diagnosis.

- **Tobacco.** AHRQ's "5 A's" model starts with **Ask**: find out and record tobacco use for each patient at each visit, some offices treating it like a vital sign. The other steps are Advise, Assess, Assist and Arrange (follow-up). [VERIFY: ahrq_tobacco_5as (Ask; Vital Signs sticker)]
- **Alcohol and drug use.** Routine checkups include questions about alcohol, tobacco and drug use. [VERIFY: medlineplus_health_screen_men_65 (Physical exam)] Use the form your office has adopted, and ask without judgment.
- **HIV.** Screening guidance recommends at least one HIV test for teens and adults even without symptoms, and repeat testing for people at higher risk. The exact age range differs between agencies, so follow your facility's protocol. [VERIFY: medlineplus_health_screen_women_40_64 (Infectious disease screening)]
- **Depression and anxiety.** Depression screening is commonly part of routine checkups, recommended for everyone from about age 12. [VERIFY: medlineplus_depression_screening (summary)] The patient answers questions about feelings, thoughts and behaviors, often on a short questionnaire such as the Patient Health Questionnaire-9 (PHQ-9); a geriatric depression scale is another option. [VERIFY: medlineplus_depression_screening (Other names)] Anxiety screens work the same way. A patient who mentions thoughts of self-harm is reported to the provider immediately.
- **Cognitive screening.** Tools such as the Mini-Mental State Examination (MMSE) and the Montreal Cognitive Assessment (MoCA) check thinking ability, including orientation questions about the date, season and place. [VERIFY: medlineplus_mental_status_tests (How the Test is Performed)] Your role is to set up a quiet space and, where your office allows, give the tool exactly as written; the provider interprets it.

## Pain, menstrual status and the LMP (3A3) {#ch05-pain-lmp}

**Pain.** Pain is what the patient says it is. The usual adult tool is a 0 to 10 numeric rating scale, where 0 is no pain and 10 is the worst pain the patient can imagine. [VERIFY: nci_pain_pdq_hp (Assessment)] Adults and children older than about 7 can usually use the number scale; younger children and people with cognitive impairment often do better with a picture scale such as a faces scale. [VERIFY: nci_pain_pdq_hp (pediatric and cognitive impairment assessment)] Record the score as the patient gives it (for example, 6/10) along with where the pain is and what it feels like.

**Menstrual status and LMP.** For patients who menstruate, the intake asks about menstrual status and the **last menstrual period (LMP)**. The LMP is the **first day** of the most recent period, because each cycle runs from the start of one period to the first day of the next. [VERIFY: owh_menstrual_cycle (What is the menstrual cycle?)] A typical cycle is about 28 days, and periods coming every 24 to 38 days are still considered regular. [VERIFY: owh_menstrual_cycle (How long is a typical menstrual cycle?)] The LMP matters because a missed period is the most common early sign of pregnancy, and the provider must consider possible pregnancy before ordering some medicines, imaging or procedures. [VERIFY: medlineplus_pregnancy_test (Why do I need a pregnancy test?)] Also note menopause, irregular cycles and unusually heavy bleeding as the patient reports them.

### Practice set: intake, screenings and pain (Q9-Q20)

**Q9.** A patient says, "I've had a pounding headache behind my eyes since yesterday morning." How should the medical assistant document the chief complaint?

A. In the patient's words, with when it started, as the patient described it
B. As "migraine," since that matches the symptoms the patient describes
C. As "headache," leaving out the timing because the provider will ask again
D. As "sinus infection," because pain behind the eyes suggests one

### Answer key
**Q9: A** — Correct: the chief complaint is recorded as the patient states it, with basic details such as onset, without turning it into a diagnosis. Why not the others: B assigns a diagnosis, which is the provider's role; C drops the onset detail the intake is meant to capture; D also guesses at a diagnosis.

<!-- FACT-CHECK: chief complaint in the patient's own words, no diagnosis by the MA | none (MA scope rule, WRITER-BRIEF.md Clinical accuracy) -->
<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-intake-history -->

**Q10.** During intake, a patient mentions that her mother had breast cancer at age 45. In which part of the history does this belong?

A. Family history
B. Social history
C. Surgical history
D. Past medical history

### Answer key
**Q10: A** — Correct: illnesses in parents, siblings and children are recorded in the family history. Why not the others: B covers habits, work and living situation; C lists the patient's own operations; D covers the patient's own past illnesses.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-intake-history -->

**Q11.** Which pair of details belongs in a patient's social history?

A. A gallbladder removal and a knee replacement
B. Occupation and how much alcohol the patient drinks
C. A sister with diabetes and a father with high blood pressure
D. Childhood asthma and a hospital stay for pneumonia

### Answer key
**Q11: B** — Correct: the social history covers lifestyle and setting, including work and alcohol, tobacco and drug use. Why not the others: A belongs in the surgical history; C belongs in the family history; D belongs in the past medical history.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-intake-history -->

**Q12.** A clinic uses AHRQ's "5 A's" approach to tobacco use. What is the medical assistant's part in the first step during intake?

A. Ask about and record tobacco use status at each visit
B. Arrange a follow-up call for the week after the patient quits
C. Assist the patient by choosing a medicine to help with quitting
D. Advise the patient firmly that the provider will refuse care unless he quits

### Answer key
**Q12: A** — Correct: the first "A" is Ask, which means identifying and documenting tobacco status for each patient at each visit. [VERIFY: ahrq_tobacco_5as (Ask)] Why not the others: B is Arrange, the last step; C is Assist, and choosing a medicine is a provider decision; D distorts Advise into a threat.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-screenings -->

**Q13.** A clinic gives adult patients a short questionnaire about mood, interest in activities and sleep at their yearly visit. Which tool is this most likely to be?

A. Mini-Mental State Examination (MMSE)
B. Montreal Cognitive Assessment (MoCA)
C. Patient Health Questionnaire-9 (PHQ-9)
D. A 0 to 10 numeric pain rating scale

### Answer key
**Q13: C** — Correct: the PHQ-9 is one of the questionnaires used to screen for depression, and it asks about feelings and behaviors. [VERIFY: medlineplus_depression_screening (Other names)] Why not the others: A and B screen thinking ability, not mood; D rates pain intensity.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-screenings -->

**Q14.** A provider asks the medical assistant to set up a Montreal Cognitive Assessment (MoCA) for a 79-year-old patient whose daughter reports forgetfulness. What does this tool screen?

A. Mood and risk of depression
B. Memory, orientation and thinking ability
C. Hearing in both ears across several pitches
D. Alcohol use and risk of dependence

### Answer key
**Q14: B** — Correct: the MoCA, like the MMSE, is a mental status test that checks thinking ability, including orientation. [VERIFY: medlineplus_mental_status_tests (How the Test is Performed)] Why not the others: A describes a depression screen; C describes an audiometry test; D describes an alcohol-use screen.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-screenings -->

**Q15.** A 34-year-old patient with no symptoms asks why the intake form offers an HIV test. Which response is accurate?

A. "The test is offered only to patients who already have symptoms."
B. "Guidance advises at least one HIV test for adults, symptoms or not."
C. "The test is required by law before the provider is allowed to examine you today."
D. "We offer it because your answers suggest you have the infection."

### Answer key
**Q15: B** — Correct: routine HIV screening at least once is recommended for teens and adults regardless of symptoms, with repeat tests for those at higher risk. [VERIFY: medlineplus_health_screen_women_40_64 (Infectious disease screening)] Why not the others: A reverses the point of screening, which is to find infection before symptoms; C invents a legal requirement; D implies a diagnosis the medical assistant cannot make.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-screenings -->

**Q16.** An adult patient rates her back pain as 6 on a 0 to 10 scale but is smiling and chatting. How should the medical assistant document the pain?

A. As 3/10, adjusted down to match how comfortable she appears
B. As "mild," since her behavior does not suggest severe pain
C. As 6/10, with the location and how she describes the pain
D. As "no acute distress," leaving out the number she gave

### Answer key
**Q16: C** — Correct: pain is recorded as the patient rates it on the 0 to 10 scale, along with location and description. [VERIFY: nci_pain_pdq_hp (Assessment)] Why not the others: A replaces her rating with the medical assistant's opinion; B swaps a number for a guess; D omits the patient's own report.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-pain-lmp -->

**Q17.** A 4-year-old with an ear infection needs a pain rating. Which tool is the best fit?

A. A 0 to 10 number scale read aloud to the child
B. A written questionnaire handed to the child to complete
C. The parent's estimate recorded as the child's own score
D. A picture scale of faces the child can point to

### Answer key
**Q17: D** — Correct: young children often cannot use a number scale, so a pictorial faces scale is preferred for them. [VERIFY: nci_pain_pdq_hp (pediatric and cognitive impairment assessment)] Why not the others: A suits adults and children older than about 7; B asks a 4-year-old to read and write; C replaces the child's self-report with someone else's guess.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-pain-lmp -->

**Q18.** A patient says, "My last period started on the 2nd and ended on the 6th." What date should the medical assistant record as the LMP?

A. The 6th, the day bleeding stopped
B. The 4th, the middle of the period
C. Today's date, since it is the visit date
D. The 2nd, the day the period began

### Answer key
**Q18: D** — Correct: the LMP is the first day of the most recent period, because each cycle is measured from the start of one period to the start of the next. [VERIFY: owh_menstrual_cycle (What is the menstrual cycle?)] Why not the others: A uses the last day of bleeding; B averages the dates instead of using the start; C records the visit date, which has nothing to do with the cycle.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-pain-lmp -->

**Q19.** Why does the medical assistant ask about the last menstrual period before a provider orders an x-ray?

A. To estimate the patient's age for the imaging request
B. To find out whether the patient needs a vitamin supplement
C. To help the provider consider whether the patient could be pregnant
D. To decide for the provider whether the x-ray should go ahead as ordered

### Answer key
**Q19: C** — Correct: a missed period is the most common early sign of pregnancy, and the provider weighs possible pregnancy before some imaging and medicines. [VERIFY: medlineplus_pregnancy_test (Why do I need a pregnancy test?)] Why not the others: A confuses the LMP with age; B has no link to the question; D makes a clinical decision that belongs to the provider.

<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-pain-lmp -->

**Q20.** While reviewing medications, a patient lists two prescriptions but does not mention anything else. What should the medical assistant ask next?

A. Whether the patient prefers a brand-name or generic version
B. Whether the patient also takes any over-the-counter products or supplements
C. Whether the prescriptions could be stopped before the visit
D. Whether the patient would like the provider to add a third medicine to the list today

### Answer key
**Q20: B** — Correct: a complete medication list includes over-the-counter products, vitamins and supplements, which patients often leave out. Why not the others: A is a pharmacy and cost question, not part of the history; C suggests stopping medicines, which only the provider can direct; D steers the treatment plan.

<!-- FACT-CHECK: medication list includes OTC products and supplements, which can interact with medicines | medlineplus_food_drug.txt l.89, l.162, l.176 -->
<!-- TAG: d3a | OUTLINE: 3A3 | TEACH: ch05-intake-history -->

## Blood pressure (3A4) {#ch05-blood-pressure}

Blood pressure is the push that circulating blood exerts on artery walls. The **systolic** number is the pressure while the heart contracts and pumps; the **diastolic** number is the pressure while the heart rests between beats. It is written systolic over diastolic in millimeters of mercury, such as 118/76 mm Hg. [VERIFY: medlineplus_blood_pressure (What is blood pressure?)]

**Adult categories.** For adults, MedlinePlus and NHLBI list these categories (children and teens are judged against peers matched for age, sex and height instead):

| Category | Systolic (mm Hg) | | Diastolic (mm Hg) |
|---|---|---|---|
| Normal | under 120 | and | under 80 |
| Elevated | 120-129 | and | under 80 |
| Stage 1 hypertension | 130-139 | or | 80-89 |
| Stage 2 hypertension | 140 and above | or | 90 and above |
| Hypertensive crisis | above 180 | and/or | above 120 |

The table follows MedlinePlus. [VERIFY: medlineplus_blood_pressure (Blood Pressure Category table)] NHLBI likewise calls a consistent 130 systolic or 80 diastolic high. [VERIFY: nhlbi_high_blood_pressure (What the numbers mean)] Professional guidelines are revised from time to time, so use the categories your facility has adopted. A reading in the crisis range needs the provider right away. [VERIFY: medlineplus_blood_pressure (Blood Pressure Category table)] One high reading is not a diagnosis; providers usually look for high readings on two or more separate days. [VERIFY: medlineplus_measuring_blood_pressure (What do the results mean?)] Low blood pressure is usually defined as lower than 90/60 mm Hg, and it matters most when it causes symptoms such as dizziness or fainting. [VERIFY: nhlbi_low_blood_pressure (overview; symptoms)]

**Preparing the patient.** Before the reading: [VERIFY: nhlbi_high_blood_pressure (Getting ready for a blood pressure measurement)]

- no exercise, caffeine or smoking for 30 minutes beforehand; an empty bladder;
- seated for at least 5 minutes, back supported, feet flat, legs uncrossed;
- no talking during the rest or the reading;
- bare upper arm, resting on a support at heart level.

A 2017 systematic review in the *Journal of Hypertension* found that crossed legs, talking, a full bladder, an unsupported back or arm, an arm hanging below heart level and a cuff over clothing all push readings up. [VERIFY: pmc5278896_bp_measurement_inaccuracy (Results 13-20)]

**Cuff size and placement.** The cuff wraps snugly around the bare upper arm with its lower edge just above the bend of the elbow. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)] The cuff must fit the arm: choose by the patient's arm circumference using the markings on the cuff. NHLBI warns that the wrong cuff changes the reading, and the same 2017 review found that a cuff that is **too small** reads **falsely high**, while one that is **too large** reads falsely low. [VERIFY: pmc5278896_bp_measurement_inaccuracy (17. Incorrect choice of cuff size)] [VERIFY: nhlbi_high_blood_pressure (wrong cuff)]

**Methods.**

- **Manual (auscultatory).** Place the stethoscope over the brachial artery at the inner elbow, inflate the cuff, then release air slowly. The pressure at the **first** clear tapping sound is the systolic; the pressure where the sounds **disappear** is the diastolic. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)] These are the Korotkoff sounds; a 2010 clinical journal article on blood pressure methods labels the first sound phase 1 and the disappearance phase 5. [VERIFY: pmc3087253_palpatory_bp (Auscultatory method)]
- **Palpatory.** As the same 2010 article describes it, while feeling the radial pulse, inflate until the pulse disappears; the point where it returns during deflation estimates the systolic pressure. This method gives a systolic value only. [VERIFY: pmc3087253_palpatory_bp (Palpatory method)] Doing it first tells you how high to pump the cuff for the manual reading and protects against an **auscultatory gap**, a stretch below the true systolic where the sounds fade and then come back, which can make you record a systolic that is too low (described in a 2024 review in *Clinical Hypertension*). [VERIFY: pmc10983645_bp_measurement_history (auscultatory gap)] [VERIFY: pmc3087253_palpatory_bp (Auscultatory method)]
- **Electronic (automated).** The device inflates, deflates and reads the pressure itself. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)] Positioning and cuff size matter just as much. If a reading does not fit the patient in front of you, recheck it, manually if needed, before recording.

**Troubleshooting.** No sounds: check that the stethoscope head is turned on and placed over the artery, and that the cuff is not too loose. A reading far from the patient's usual: recheck after a rest, on the correct cuff. Your provider may want both arms checked or a reading standing or lying. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)]

## Orthostatic vital signs (3A4) {#ch05-orthostatics}

Orthostatic (postural) hypotension is a fall in pressure on rising to a standing position, which can bring on dizziness or fainting. It is more common in older adults and is often linked to medicines, especially blood pressure drugs. [VERIFY: medlineplus_aging_vital_signs (BLOOD PRESSURE)] Orthostatic vital signs compare the blood pressure and pulse taken lying down with readings taken after the patient stands; a provider may also ask for standing or lying readings during a routine check. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)] [VERIFY: medlineplus_orthostatic_hypotension (Causes)] The general sequence:

1. The patient rests lying down for the time your protocol sets.
2. Check the pulse and blood pressure (the baseline).
3. The patient gets up and stands, with you beside them.
4. Repeat the blood pressure and pulse at the intervals your protocol lists.

Your facility's protocol defines the rest time, the timing of the standing readings and what counts as a positive result, so follow it rather than a number from memory. Pressure changes matter: MedlinePlus notes that even a 20 mm Hg fall can cause trouble for some people. [VERIFY: medlineplus_orthostatic_hypotension (Causes)] Dizziness or lightheadedness on standing is a finding in its own right. Record each reading with its position and time, plus any symptoms, and report the results to the provider.

**Common errors and safety.** Skipping the rest period, checking too early after standing, using a different arm or cuff between readings, and leaving out the pulse all weaken the result. Stay within arm's reach while the patient stands. If the patient becomes dizzy, help them sit or lie down at once, stay with them and tell the provider; do not keep them standing to finish the series.

### Practice set: blood pressure and orthostatics (Q21-Q30)

**Q21.** An adult's seated blood pressure is 124/76 mm Hg. Using the categories in MedlinePlus, which category does this reading fall into?

A. Elevated
B. Normal
C. High blood pressure, stage 1
D. High blood pressure, stage 2

### Answer key
**Q21: A** — Correct: a systolic of 120 to 129 with a diastolic below 80 is listed as elevated. [VERIFY: medlineplus_blood_pressure (Blood Pressure Category table)] Why not the others: B requires a systolic below 120; C starts at a systolic of 130 or a diastolic of 80; D starts at 140 systolic or 90 diastolic.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

**Q22.** A patient with a large upper arm is measured with a standard adult cuff that barely closes. How is this likely to affect the reading?

A. The reading will tend to be falsely low
B. The reading will be unaffected if it is taken twice
C. The reading will tend to be falsely high
D. Only the pulse shown on the device will be wrong

### Answer key
**Q22: C** — Correct: a cuff that is too small for the arm pushes readings up, so the cuff is chosen by arm size. [VERIFY: pmc5278896_bp_measurement_inaccuracy (17. Incorrect choice of cuff size)] Why not the others: A is the effect of a cuff that is too large; B assumes repetition fixes a sizing error; D ignores that the pressure itself is affected.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

**Q23.** A patient finishes a large coffee in the waiting room and is roomed right away for a blood pressure check. What should the medical assistant do?

A. Take the reading now, then subtract a few points for the caffeine
B. Take the reading immediately on the other arm to cancel out the caffeine
C. Have the patient walk briskly for a few minutes so the caffeine wears off
D. Let the patient rest, and measure about 30 minutes after the coffee, or note it

### Answer key
**Q23: D** — Correct: caffeine within 30 minutes can raise the reading, so the patient waits when possible, or the medical assistant documents the recent caffeine. [VERIFY: nhlbi_high_blood_pressure (Getting ready for a blood pressure measurement)] Why not the others: A alters a measured value by guesswork; B does not change the caffeine effect; C adds exercise, which also raises the reading.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

**Q24.** During a manual blood pressure, the medical assistant hears the first clear tapping sound at 132 mm Hg and the sounds stop completely at 84 mm Hg. How is the reading recorded?

A. 84/132 mm Hg
B. 132/84 mm Hg
C. 132 mm Hg systolic, diastolic not obtained
D. 108 mm Hg, the average of the two sounds

### Answer key
**Q24: B** — Correct: the first sound marks the systolic pressure and the point where sounds disappear marks the diastolic, written systolic over diastolic. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)] Why not the others: A reverses the two numbers; C discards a diastolic that was clearly heard; D averages two separate values into one meaningless number.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

**Q25.** Before a manual reading, the medical assistant feels the radial pulse while inflating the cuff and notes where the pulse disappears. Why is this step done?

A. To estimate the systolic pressure and avoid being misled by an auscultatory gap
B. To measure the diastolic pressure without needing a stethoscope
C. To check whether the cuff is the correct size for the patient's arm
D. To count the respiratory rate without the patient noticing

### Answer key
**Q25: A** — Correct: the palpatory method estimates the systolic pressure, which shows how high to inflate and guards against an auscultatory gap giving a falsely low systolic. [VERIFY: pmc3087253_palpatory_bp (Palpatory method; Auscultatory method)] Why not the others: B is wrong because the standard palpatory method yields a systolic value only; C is decided by arm size and the cuff markings; D describes a different technique.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

**Q26.** A seated patient's blood pressure is being taken while his arm hangs straight down at his side. What should the medical assistant change?

A. Nothing, as long as the cuff is snug and placed correctly
B. Raise the arm above his head to improve blood flow
C. Switch to the other arm without changing its position
D. Rest the arm on a support so the cuff is at heart level

### Answer key
**Q26: D** — Correct: the arm is rested on a support at heart level, because an arm hanging below the heart gives higher readings. [VERIFY: pmc5278896_bp_measurement_inaccuracy (16. Arm lower than heart level)] [VERIFY: nhlbi_high_blood_pressure (Getting ready for a blood pressure measurement)] Why not the others: A overlooks how much the arm's height changes the number; B moves the arm too high, which is also off heart level; C repeats the same positioning error on the other side.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

**Q27.** A provider orders orthostatic vital signs for an older patient who reports dizziness. Which reading serves as the baseline?

A. Blood pressure and pulse taken after the patient has rested lying down
B. A blood pressure taken the moment the patient first stands up
C. A seated reading taken right after the patient walks the hallway
D. The blood pressure recorded at the patient's visit last month

### Answer key
**Q27: A** — Correct: orthostatic vital signs compare a lying measurement, taken after rest, with readings after the patient stands, because the concern is a drop on rising. [VERIFY: medlineplus_orthostatic_hypotension (Causes)] Why not the others: B is a standing reading, the comparison value rather than the baseline; C adds exercise and skips the lying position; D is an old reading taken under unknown conditions.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-orthostatics -->

**Q28.** During orthostatic vital signs, a patient's lying blood pressure is 128/78 mm Hg. After standing it is 104/72 mm Hg, and the patient says he feels lightheaded. What should the medical assistant do?

A. Record only the standing value as the patient's blood pressure today
B. Average the two readings and record the result as a single value
C. Document both readings with positions and the symptom, and tell the provider
D. Have the patient walk the hallway to see whether the lightheadedness passes

### Answer key
**Q28: C** — Correct: a drop in pressure on standing with lightheadedness is what orthostatic vital signs look for, so each reading is charted with its position, the symptom is noted, and the provider is told. [VERIFY: medlineplus_orthostatic_hypotension (Causes)] [VERIFY: medlineplus_aging_vital_signs (BLOOD PRESSURE)] Why not the others: A throws away the lying baseline the provider needs for comparison; B blends two positions into a number that means nothing; D puts a lightheaded patient at risk of a fall.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-orthostatics -->

**Q29.** One minute after standing for orthostatic vital signs, a patient says the room is spinning and grabs the table. What should the medical assistant do?

A. Ask the patient to keep standing so the next timed reading can be taken
B. Take the reading quickly, then let the patient sit down once it is recorded
C. Leave to get the provider while the patient holds on to the table
D. Help the patient sit or lie down, stay with them, and alert the provider

### Answer key
**Q29: D** — Correct: dizziness on standing is itself an important finding and a fall risk, so the patient is helped down, not left alone, and the provider is told. [VERIFY: nia_falls_prevention (What causes falls in older adults?)] Why not the others: A risks a fall to finish the series; B keeps a dizzy patient standing; C leaves the patient alone and at risk of falling.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-orthostatics -->

**Q30.** An adult patient with a headache has a blood pressure of 186/124 mm Hg, confirmed on a second reading. What should the medical assistant do?

A. Notify the provider right away
B. Record it so the provider can review it once the visit wraps up
C. Recheck it at the patient's next routine appointment
D. Tell the patient to go home and lie down until it improves

### Answer key
**Q30: A** — Correct: a systolic higher than 180 with a diastolic higher than 120 falls in the hypertensive crisis range, which needs care right away. [VERIFY: medlineplus_blood_pressure (Blood Pressure Category table)] Why not the others: B delays an urgent finding; C postpones it for weeks; D sends a patient in danger away without care.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->

## Pulse (3A4) {#ch05-pulse}

The pulse is how many times the heart beats in a minute, felt where an artery runs close to the skin. [VERIFY: medlineplus_pulse (How the Test is Performed)]

**Sites.** The wrist (**radial**, below the base of the thumb) is the routine site. Others are the neck (**carotid**), the temple (**temporal**), the groin (**femoral**), the back of the knee (**popliteal**) and the foot, on its top or inner ankle side (**pedal**). [VERIFY: medlineplus_pulse (How the Test is Performed)] Use the index and middle fingers, not the thumb, which has a pulse of its own. Press the carotid gently with the patient sitting or lying, and **never press both carotid arteries at once**: pressure on the neck can slow the heart or cause fainting. [VERIFY: medlineplus_pulse (Note on neck pulse)] For infants and young children, and for any irregular rhythm, providers often want an **apical** pulse, counted with a stethoscope over the apex of the heart for a full minute; follow your facility's procedure.

**Counting.** Count for a full minute, or count 30 seconds and double it. Shorter counts (15 seconds times 4) are usually accurate for a regular pulse; an irregular pulse is counted for a full minute. [VERIFY: medlineplus_pulse (How the Test is Performed)] A resting rate is taken after at least 10 minutes of rest. [VERIFY: medlineplus_pulse (How to Prepare for the Test)]

**Typical resting rates (MedlinePlus):** [VERIFY: medlineplus_pulse (Normal Results)]

| Age | Beats per minute |
|---|---|
| Newborn (0 to 1 month) | 70 to 190 |
| Infant (1 to 11 months) | 80 to 160 |
| 1 to 2 years | 80 to 130 |
| 3 to 4 years | 80 to 120 |
| 5 to 6 years | 75 to 115 |
| 7 to 9 years | 70 to 110 |
| 10 years and older, including adults | 60 to 100 |
| Well-trained athletes | 40 to 60 |

**Rhythm and strength.** Note whether the beat is **regular** or **irregular**, and whether it is **strong**, **weak (thready)** or **bounding** (very forceful). A resting rate that stays above the normal range (tachycardia) or below it (bradycardia), an irregular pulse, a bounding pulse that lasts, or a pulse that is hard to find all get reported. [VERIFY: medlineplus_pulse (What Abnormal Results Mean)]

## Respirations (3A4) {#ch05-respirations}

Count breaths by watching the chest rise and fall; one rise and one fall is one breath. Patients who know they are being watched tend to change their breathing, so many medical assistants keep their fingers on the wrist after the pulse count and count breaths without announcing it. Note rate, depth (shallow or deep), rhythm and effort.

**Typical rates.** For an adult at rest, MedlinePlus gives 12 to 20 breaths per minute in one article and 12 to 18 in another, so a resting adult typically breathes somewhere around 12 to 20 times a minute; use the range on your facility's chart. [VERIFY: medlineplus_breathing_rate (summary)] [VERIFY: medlineplus_vital_signs_ency (normal ranges)] Infants typically breathe 30 to 60 times a minute. [VERIFY: medlineplus_breathing_rate (summary)]

**Terms for abnormal breathing.**

- **Apnea:** breathing has stopped. **Bradypnea:** breathing is slowed. **Dyspnea:** breathing is labored or difficult. [VERIFY: medlineplus_apnea (summary)]
- **Tachypnea:** fast breathing, often shallow. **Hyperventilation:** rapid, deep breathing, which can come from lung disease or from anxiety or panic. [VERIFY: medlineplus_breathing_rate (summary)]
- **Hypoventilation:** breathing too slow or too shallow for the body's needs, so carbon dioxide builds up. [VERIFY: medlineplus_hypoventilation (summary)]

Rapid breathing with a bluish color of the lips or nails (cyanosis), chest pain, the chest wall pulling in with each breath, or labored breathing is an emergency: get the provider right away. [VERIFY: medlineplus_breathing_rate (When to Contact a Medical Professional)]

## Pulse oximetry (3A4) {#ch05-pulse-ox}

A pulse oximeter clips onto a body part, usually a fingertip, and uses light passed through the skin to estimate how saturated the blood is with oxygen (SpO2); it also shows the pulse. [VERIFY: medlineplus_pulse_oximetry_test (What happens during pulse oximetry?)]

**Typical values.** MedlinePlus lists a normal saturation as 95% to 100%. People with lung diseases such as COPD, and people living at high elevation, may run lower, and their provider may accept those values. [VERIFY: medlineplus_pulse_oximetry_test (What do the results mean?)] MedlinePlus advises home users to contact a provider at 92% or lower and to seek care immediately at 88% or lower; in the office, report any low reading to the provider promptly. [VERIFY: medlineplus_pulse_oximetry_test (What do the results mean?)] Readings can differ from the true blood oxygen by a few percentage points. [VERIFY: medlineplus_pulse_oximetry_test (Is there anything else I need to know?)]

**Common errors.** Dark nail polish and artificial nails block the light. Poor circulation, cold skin, tobacco use and darker skin pigmentation can also make the reading less accurate. [VERIFY: medlineplus_pulse_oximetry_test (Will I need to do anything to prepare?)] Remove polish or use another site per facility policy, warm cold hands, keep the hand still, and compare the pulse on the screen with a pulse you count yourself. Do not accept a reading that does not match a patient who is struggling to breathe.

## Temperature (3A4) {#ch05-temperature}

**Typical values.** The average normal body temperature is usually given as 98.6 °F (37 °C), but what is normal shifts with the individual, age, activity and hour. MedlinePlus gives two slightly different spans: roughly 97 to 99 °F (36.1 to 37.2 °C) in one article, and 97.7 to 99.1 °F (36.5 to 37.3 °C) in another. [VERIFY: medlineplus_body_temperature (summary)] [VERIFY: medlineplus_vital_signs_ency (normal ranges)] A reading above 100.4 °F (38 °C) usually signals a fever. [VERIFY: medlineplus_body_temperature (summary)] Temperature tends to be lowest in the early morning and highest in the evening. [VERIFY: medlineplus_body_temperature (summary)] [VERIFY: medlineplus_temperature_measurement (Normal Results)]

**Routes.** Electronic thermometers are preferred; glass thermometers containing mercury are not recommended because they can break. [VERIFY: medlineplus_temperature_measurement (How the Test is Performed)]

- **Oral:** probe under the tongue, lips closed, breathing through the nose, about 3 minutes or until the device signals. [VERIFY: medlineplus_temperature_measurement (How the Test is Performed)]
- **Rectal:** for infants and small children who cannot hold an oral thermometer; the lubricated tip is inserted gently, only 1/2 inch to 1 inch (1 cm to 2.5 cm), never forced. [VERIFY: medlineplus_temperature_measurement (How the Test is Performed)] Rectal readings are considered more accurate for checking fever in a young child. [VERIFY: medlineplus_temperature_measurement (Normal Results)]
- **Axillary (armpit):** arm pressed against the side, about 5 minutes or until the signal. [VERIFY: medlineplus_temperature_measurement (How the Test is Performed)]
- **Tympanic (ear) and temporal (forehead):** quick and easy; ear devices may be less accurate than probe thermometers. Forehead plastic strips measure skin temperature and are the least accurate. [VERIFY: medlineplus_temperature_measurement (How the Test is Performed; Normal Results)]

**How the routes compare (general guidelines).** Compared with oral, rectal and ear readings run about 0.5 °F to 1 °F (0.3 °C to 0.6 °C) **higher**; armpit and forehead readings run about 0.5 °F to 1 °F **lower**. [VERIFY: medlineplus_temperature_measurement (Normal Results)] That is why every temperature is charted with its route.

**Common errors.** Wait 20 to 30 minutes after the patient smokes, eats or drinks something hot or cold before an oral reading, and 1 hour or longer after a hard workout or a hot bath. [VERIFY: medlineplus_temperature_measurement (How to Prepare for the Test)] Other errors are an open mouth or talking during an oral reading, a dry armpit not sealed by the arm, and a probe not placed far enough. Clean the thermometer before and after each use and use a fresh probe cover. [VERIFY: medlineplus_temperature_measurement (How to Prepare for the Test)]

### Practice set: pulse, respirations, oxygen and temperature (Q31-Q38)

**Q31.** The medical assistant counts 22 regular radial beats in 15 seconds. What pulse rate should be recorded?

A. 88 bpm
B. 110 bpm
C. 132 bpm
D. 176 bpm

### Answer key
**Q31: A** — Correct: a 15-second count is multiplied by 4, so 22 x 4 = 88 bpm. [VERIFY: medlineplus_pulse (How the Test is Performed)] Why not the others: B multiplies by 5; C multiplies by 6, the factor for a 10-second count; D multiplies by 8, double the correct factor.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-pulse -->

**Q32.** A patient's radial pulse is hard to feel, so the medical assistant moves to the carotid site. Which technique is correct?

A. Press firmly on the left and right carotids together to compare the beats
B. Have the patient stand so the neck arteries are easier to reach
C. Press gently on one side only while the patient is seated or lying down
D. Use the thumb, because it is more sensitive than the fingertips

### Answer key
**Q32: C** — Correct: neck arteries can be sensitive to pressure, so the carotid is pressed gently on one side with the patient seated or lying. [VERIFY: medlineplus_pulse (Note on neck pulse)] Why not the others: A can reduce blood flow to the head and cause fainting; B removes the protection of sitting or lying; D uses the thumb, whose own pulse can be mistaken for the patient's.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-pulse -->

**Q33.** A patient with a chest cold says it is hard to breathe and she has to work to get air in. Which term describes this?

A. Apnea
B. Bradypnea
C. Dyspnea
D. Hyperventilation

### Answer key
**Q33: C** — Correct: labored or difficult breathing is called dyspnea. [VERIFY: medlineplus_apnea (summary)] Why not the others: A means breathing has stopped; B means breathing is slowed; D means rapid, deep breathing.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-respirations -->

**Q34.** The medical assistant counts 44 breaths per minute in a calm, healthy-looking 3-month-old. How should this be handled?

A. Report it immediately as dangerously fast breathing
B. Recount using an adult range to decide whether it is normal
C. Wake the infant fully and count again for a higher number
D. Record it as falling within the typical range for an infant

### Answer key
**Q34: D** — Correct: a typical infant breathes 30 to 60 times a minute, so 44 in a calm infant is recorded as within that range. [VERIFY: medlineplus_breathing_rate (summary)] Why not the others: A treats a typical infant rate as an emergency; B applies adult values to an infant; C disturbs the infant and changes the rate being measured.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-respirations -->

**Q35.** A pulse oximeter on a patient's index finger gives no steady reading. The patient is wearing dark nail polish and reports no breathing problems. What should the medical assistant do first?

A. Record the most recent number shown even though it keeps changing
B. Report a low oxygen level to the provider as an urgent finding
C. Remove the polish or move the sensor to an approved site, then recheck
D. Press the sensor tighter against the nail to force a reading

### Answer key
**Q35: C** — Correct: dark nail polish can block the oximeter's light, so the polish is removed or another site is used before a reading is trusted. [VERIFY: medlineplus_pulse_oximetry_test (Will I need to do anything to prepare?)] Why not the others: A records an unreliable number; B reports a result that has not been validly measured; D does nothing about the polish blocking the light.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-pulse-ox -->

**Q36.** An adult with no known lung disease has a pulse oximetry reading of 87% on a warm finger with a good signal and is short of breath. What should the medical assistant do?

A. Record it as normal for an adult at rest
B. Have the patient walk the hallway and check it again
C. Hold it for the visit summary after the exam is finished
D. Tell the provider right away

### Answer key
**Q36: D** — Correct: normal saturation is typically 95% to 100%, and a reading this low with shortness of breath needs immediate attention. [VERIFY: medlineplus_pulse_oximetry_test (What do the results mean?)] Why not the others: A is far below the typical range; B adds exertion to a patient who is already short of breath; C delays an urgent finding.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-pulse-ox -->

**Q37.** A patient finished a cup of hot tea just before being roomed. When should the medical assistant take an oral temperature?

A. After waiting about 20 to 30 minutes, or by using another route
B. Right away, since the tea will not change an oral reading
C. Right away, then add 1 °F to correct for the warm tea
D. After waiting at least 2 hours to be fully accurate

### Answer key
**Q37: A** — Correct: a hot or cold drink alters an oral reading, so the oral temperature waits 20 to 30 minutes, or another route is chosen. [VERIFY: medlineplus_temperature_measurement (How to Prepare for the Test)] Why not the others: B ignores the effect of a hot drink; C adjusts a reading by guesswork and in the wrong direction; D waits far longer than needed.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-temperature -->

**Q38.** A patient's axillary temperature is 98.4 °F. Why must the medical assistant document the route along with the number?

A. Axillary readings typically run higher than oral readings
B. The route matters only when the patient has a fever
C. An axillary reading is the same as an oral reading
D. Axillary readings typically run lower than oral readings

### Answer key
**Q38: D** — Correct: armpit readings most often run about 0.5 °F to 1 °F lower than oral readings, so the provider needs the route to interpret the number. [VERIFY: medlineplus_temperature_measurement (Normal Results)] Why not the others: A reverses the direction; B ignores that the route changes every reading; C ignores the usual difference between routes.

<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-temperature -->

## Converting vital-sign measurements (3A5) {#ch05-conversions}

Medical offices switch between US customary and metric units all the time. Write each step down and check that the answer makes sense.

**Temperature.** To convert Fahrenheit to Celsius, subtract 32, then multiply by 5 and divide by 9: °C = (°F - 32) x 5 / 9. To convert Celsius to Fahrenheit, multiply by 9, divide by 5, then add 32: °F = °C x 9 / 5 + 32. Check: (98.6 - 32) x 5 / 9 = 37, and 37 x 9 / 5 + 32 = 98.6. [VERIFY: medlineplus_body_temperature (98.6 °F (37 °C))]

**Weight.** 1 kilogram (kg) is about 2.2 pounds (lb). Pounds to kilograms: divide by 2.2 (154 / 2.2 = 70 kg). Kilograms to pounds: multiply by 2.2 (70 x 2.2 = 154 lb). A kilogram value is always the smaller number.

**Height.** 1 inch = 2.54 centimeters (cm) and 1 foot = 12 inches. Change feet and inches to inches first, then multiply by 2.54. Example: 5 feet 4 inches is 5 x 12 = 60, plus 4 = 64 inches, and 64 x 2.54 = 162.56, or about 162.6 cm. Centimeters to inches: divide by 2.54.

**Rates.** A pulse or breathing count taken for part of a minute is scaled up to a full minute: times 2 for 30 seconds, times 4 for 15 seconds. [VERIFY: medlineplus_pulse (How the Test is Performed)]

<!-- FACT-CHECK: 1 kg = 2.2 lb (rounded) and 1 in = 2.54 cm (exact); arithmetic | high-risk row 24; medlineplus_body_temperature.txt l.4 (98.6 F = 37 C) -->

### Practice set: conversions (Q39-Q43)

**Q39.** A patient's oral temperature is 101.3 °F. What is this in degrees Celsius?

A. 24.3 °C
B. 38.5 °C
C. 56.3 °C
D. 69.3 °C

### Answer key
**Q39: B** — Correct: 101.3 - 32 = 69.3, then 69.3 x 5 = 346.5, and 346.5 / 9 = 38.5 °C. [VERIFY: medlineplus_body_temperature (98.6 °F (37 °C))] Why not the others: A multiplies by 5/9 first and subtracts 32 afterward; C multiplies by 5/9 and never subtracts 32; D subtracts 32 and stops there.

<!-- TAG: d3a | OUTLINE: 3A5 | TEACH: ch05-conversions -->

**Q40.** A child's temperature is recorded as 37.5 °C. What is this in degrees Fahrenheit?

A. 20.8 °F
B. 52.8 °F
C. 67.5 °F
D. 99.5 °F

### Answer key
**Q40: D** — Correct: 37.5 x 9 = 337.5, then 337.5 / 5 = 67.5, and 67.5 + 32 = 99.5 °F. [VERIFY: medlineplus_body_temperature (98.6 °F (37 °C))] Why not the others: A multiplies by 5/9, the Fahrenheit-to-Celsius factor, and stops; B uses that wrong factor and then adds 32; C multiplies by 9/5 but forgets to add 32.

<!-- TAG: d3a | OUTLINE: 3A5 | TEACH: ch05-conversions -->

**Q41.** A provider asks for a child's weight in pounds. The chart lists 35 kg. Using 1 kg = 2.2 lb, what is the weight in pounds?

A. 15.9 lb
B. 37.2 lb
C. 70 lb
D. 77 lb

### Answer key
**Q41: D** — Correct: kilograms are multiplied by 2.2 to get pounds, so 35 x 2.2 = 77 lb. Why not the others: A divides by 2.2, which converts the wrong way; B adds 2.2 instead of multiplying; C doubles the weight instead of using 2.2.

<!-- FACT-CHECK: 1 kg = 2.2 lb | high-risk row 24 (arithmetic) -->
<!-- TAG: d3a | OUTLINE: 3A5 | TEACH: ch05-conversions -->

**Q42.** A patient is 5 feet 5 inches tall. What is the height in centimeters?

A. 139.7 cm
B. 152.4 cm
C. 165.1 cm
D. 167.6 cm

### Answer key
**Q42: C** — Correct: 5 x 12 = 60 inches, plus 5 is 65 inches, and 65 x 2.54 = 165.1 cm. Why not the others: A reads 5 feet 5 inches as 55 inches (55 x 2.54 = 139.7); B converts only the 5 feet (60 x 2.54 = 152.4) and drops the 5 inches; D treats the height as 5.5 feet, or 66 inches.

<!-- FACT-CHECK: 1 in = 2.54 cm; 1 ft = 12 in | high-risk row 24 (arithmetic) -->
<!-- TAG: d3a | OUTLINE: 3A5 | TEACH: ch05-conversions -->

**Q43.** A newborn's discharge paperwork lists a weight of 3.5 kg. Using 1 kg = 2.2 lb, what is the weight in pounds?

A. 1.6 lb
B. 5.7 lb
C. 7 lb
D. 7.7 lb

### Answer key
**Q43: D** — Correct: kilograms are multiplied by 2.2, so 3.5 x 2.2 = 7.7 lb. Why not the others: A divides by 2.2 instead of multiplying; B adds 2.2 to the kilogram value; C doubles the kilograms instead of multiplying by 2.2.

<!-- FACT-CHECK: 1 kg = 2.2 lb | high-risk row 24 (arithmetic) -->
<!-- TAG: d3a | OUTLINE: 3A5 | TEACH: ch05-conversions -->

## Height, weight, BMI and body measurements (3A6) {#ch05-anthropometrics}

Anthropometric measurements are the body's size measurements: height (or length), weight, body mass index, and circumferences.

**Weight.** Use the same calibrated scale from visit to visit, zeroed before use. Ask the patient to remove shoes, heavy outer clothing and items in pockets, and record the weight with its unit. A patient who cannot stand safely is weighed on a wheelchair or chair scale: weigh the empty chair (or use its posted weight) and subtract it from the combined weight. A patient who is unsteady stays within reach on the scale platform.

**Height.** Measure with the patient standing straight, shoes off, heels against the wall or measuring bar, looking straight ahead, with the headpiece lowered to the top of the head. Record in inches or centimeters as your office directs. For a patient who cannot stand, follow your facility's method and note it.

**Body mass index (BMI).** BMI is weight in kilograms divided by height in meters squared (kg/m2). For adults 20 and older, the CDC applies one set of categories to everyone, whatever their age, sex or race: [VERIFY: cdc_bmi_adult_categories (BMI categories for adults)]

| BMI (kg/m2) | Category |
|---|---|
| Under 18.5 | Underweight |
| 18.5 to less than 25 | Healthy weight |
| 25 to less than 30 | Overweight |
| 30 and above | Obesity (subdivided into class 1, 30 up to 35; class 2, 35 up to 40; class 3, 40 and above) |

BMI screens; it does not diagnose, and the provider weighs it with other factors. [VERIFY: cdc_bmi_adult_categories (BMI is a screening measure)] Electronic records usually calculate it automatically from the height and weight you enter, so a wrong unit or a typo produces a wrong BMI.

**Waist circumference.** With the patient standing, place the tape measure around the middle just above the hipbones and read it just after the patient breathes out. NHLBI notes that a waist over 35 inches in a woman, or over 40 inches in a man, is tied to a higher risk of heart disease and type 2 diabetes. [VERIFY: nhlbi_assessing_weight_risk (Measuring waist circumference)] Keep the tape snug and level, not compressing the skin.

## Pediatric measurements and growth charts (3A6) {#ch05-pediatric-growth}

Children are measured at well visits and plotted on growth charts, which show how a child measures up against a reference group of children matched for sex and age.

- **Length, height and weight.** Babies and toddlers are measured lying down, so their charts plot **length**; older children stand for **stature** (height). The CDC's chart set reflects this split, with length-for-age charts for the youngest ages and stature-for-age charts from age 2. [VERIFY: cdc_growth_charts_what_to_know (chart codes)] Infants are weighed undressed on an infant scale, following your facility's procedure.
- **Head circumference.** The tape circles the widest part of the head, passing just over the brows and the tops of the ears and around the back. It is compared with the child's earlier measurements and with normal ranges for age and sex at routine well-baby visits; a head growing much faster or slower than expected is reported. [VERIFY: medlineplus_head_circumference (summary; Information)]
- **Which chart.** The CDC recommends the WHO growth standard charts from birth to 2 years and the CDC growth charts from 2 years on. [VERIFY: cdc_growth_charts_what_to_know (Birth-2 years; 2-19 years)]
- **Percentiles.** A percentile shows the share of children in the reference group that a child equals or exceeds; a 5-year-old at the 25th percentile for weight weighs the same as or more than 25% of 5-year-olds in the reference group. [VERIFY: cdc_growth_charts_what_to_know (What is a percentile?)] One point matters less than the pattern over time; a child who crosses percentile lines is pointed out to the provider. Growth charts support the provider's overall impression and are not a diagnosis on their own. [VERIFY: cdc_growth_charts_about (summary)]
- **BMI-for-age (ages 2 and older).** A child's BMI is plotted against children of the same age and sex. On the CDC charts, the 85th percentile is the threshold for overweight and the 95th percentile is the threshold for obesity, so a BMI from the 85th up to the 95th percentile is classed as overweight. [VERIFY: cdc_growth_charts_what_to_know (extended percentiles; overweight and obesity thresholds)] A very low percentile is also reported to the provider.

Measure carefully and plot exactly. A misplaced decimal point or a weight in the wrong unit can make a healthy child look like they are failing to grow.

### Practice set: anthropometrics and growth (Q44-Q50)

**Q44.** An adult weighs 81 kg and is 1.8 m tall. After calculating the BMI, which CDC adult category does it fall into?

A. Underweight
B. Healthy weight
C. Obesity
D. Overweight

### Answer key
**Q44: D** — Correct: 1.8 squared is 3.24, and 81 divided by 3.24 gives a BMI of 25, which falls in the CDC's 25 to less than 30 overweight category. [VERIFY: cdc_bmi_adult_categories (BMI categories for adults)] Why not the others: A applies only below 18.5; B ends below 25; C starts at 30.

<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-anthropometrics -->

**Q45.** A provider wants a waist circumference recorded for a 50-year-old. How should the medical assistant measure it?

A. Standing, tape just above the hipbones, read after the patient breathes out
B. With the patient lying flat, tape across the widest part of the hips
C. With the patient seated, tape around the lower ribs after a deep breath in
D. Over the patient's clothing at the belt line, with the tape pulled as tight as it will go

### Answer key
**Q45: A** — Correct: waist circumference is measured standing, with the tape around the middle just above the hipbones, read right after the patient exhales. [VERIFY: nhlbi_assessing_weight_risk (Measuring waist circumference)] Why not the others: B measures the hips, not the waist; C uses the wrong site and a held breath; D adds clothing and squeezes the tissue.

<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-anthropometrics -->

**Q46.** A 9-year-old's BMI plots at the 90th percentile for age and sex. Which CDC category is this?

A. Underweight
B. Healthy weight
C. Obesity
D. Overweight

### Answer key
**Q46: D** — Correct: the 85th percentile is the CDC threshold for overweight and the 95th is the threshold for obesity, so the 90th percentile falls in the overweight range. [VERIFY: cdc_growth_charts_what_to_know (extended percentiles; overweight and obesity thresholds)] Why not the others: A describes a very low BMI-for-age, not one above the 85th percentile; B applies to percentiles below the 85th overweight threshold; C starts at the 95th percentile.

<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-pediatric-growth -->

**Q47.** How is an infant's head circumference measured at a well-baby visit?

A. Around the neck, just below the jaw and the ears
B. From the forehead straight back over the top to the nape
C. Around the widest part of the head, over the brows and the ears
D. Across the soft spot from one ear to the other ear

### Answer key
**Q47: C** — Correct: the tape circles the widest part of the head, over the brows and ears and around the back. [VERIFY: medlineplus_head_circumference (summary)] Why not the others: A measures the neck; B measures only an arc over the top; D measures across the top rather than around.

<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-pediatric-growth -->

**Q48.** A 15-month-old's weight and length are being plotted. Which growth charts does the CDC recommend for this child?

A. The CDC charts for ages 2 to 19
B. The adult BMI category table
C. The WHO growth standard charts
D. The extended BMI-for-age charts

### Answer key
**Q48: C** — Correct: CDC guidance is to use the WHO standard charts for US children from birth up to age 2. [VERIFY: cdc_growth_charts_what_to_know (Birth-2 years)] Why not the others: A starts at age 2; B is for adults 20 and older; D is a special tool for children 2 and older with very high BMI.

<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-pediatric-growth -->

**Q49.** A medical assistant is measuring a 9-month-old for the growth chart. Which measurement is plotted for the baby's body size?

A. Standing height, measured against the wall bar
B. Recumbent length, measured with the baby lying down
C. Arm span, measured from fingertip to fingertip
D. Sitting height, measured from the seat to the top of the head

### Answer key
**Q49: B** — Correct: charts for the youngest children plot length, taken lying down, while standing stature is used from age 2. [VERIFY: cdc_growth_charts_what_to_know (chart codes)] Why not the others: A is the method for children who can stand; C and D are not what infant growth charts plot.

<!-- FACT-CHECK: infant length is measured recumbent (charts list length-for-age for 0-36 months and stature-for-age for 2 years and up) | cdc_growth_charts_what_to_know.txt l.69-94 -->
<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-pediatric-growth -->

**Q50.** A patient who cannot stand needs a weight for a medication order. The office has a wheelchair scale. What is the correct approach?

A. Ask the patient's estimate of her weight and record it as measured
B. Copy the weight from last year's visit into today's record
C. Weigh her in the wheelchair and subtract the wheelchair's weight
D. Weigh her in the wheelchair and record the total as her weight

### Answer key
**Q50: C** — Correct: on a wheelchair scale, the weight of the empty chair is subtracted from the combined weight to give the patient's weight. Why not the others: A records a guess as a measurement; B uses an outdated value; D includes the chair in the patient's weight.

<!-- FACT-CHECK: wheelchair scale method (combined minus chair weight) is arithmetic and standard practice; no agency page cached | none (logic) -->
<!-- TAG: d3a | OUTLINE: 3A6 | TEACH: ch05-anthropometrics -->

## Factors that affect vital signs (3A7) {#ch05-vs-factors}

A number is only meaningful if you know the conditions it was taken under. What counts as normal for vital signs depends on age, sex, weight, fitness and general health. [VERIFY: medlineplus_vital_signs_ency (summary)]

- **Age.** Children have faster pulse and breathing rates than adults (see the pulse table). In older adults, the resting pulse stays about the same, but body temperature is harder to regulate, and an infection may not raise the temperature, so fever can be absent even in a real illness. Dizziness on standing from a drop in blood pressure is more common with age. [VERIFY: medlineplus_aging_vital_signs (BODY TEMPERATURE; BLOOD PRESSURE)]
- **Medicines.** Some heart medicines, such as digoxin and the blood pressure drugs called beta-blockers, can slow the pulse. Diuretics (water pills) can lower blood pressure, especially when the patient changes position quickly. [VERIFY: medlineplus_aging_vital_signs (EFFECTS OF MEDICINES ON VITAL SIGNS)]
- **Activity, position and substances.** Exercise, caffeine, alcohol and tobacco, and the patient's position (sitting, lying or standing) all change blood pressure. [VERIFY: medlineplus_measuring_blood_pressure (What is a blood pressure measurement?)]
- **Emotions and the setting.** Anxiety can raise readings. "White coat hypertension" is a reading that runs higher in the office than at home. [VERIFY: nhlbi_high_blood_pressure (white coat hypertension)]
- **Other influences on temperature.** Activity, a hot or humid room, eating, strong emotions, menstruating, certain medicines and heavy clothing can raise temperature. [VERIFY: medlineplus_temperature_measurement (What Abnormal Results Mean)]
- **Fitness.** Well-trained athletes can have a resting pulse of 40 to 60. [VERIFY: medlineplus_pulse (Normal Results)]

## Documenting and reporting abnormal findings (3A7) {#ch05-reporting}

**Document completely.** For each vital sign, record the value, unit, site or route, the patient's position when it matters, the time, and the device or method if it is not the default (for example, "T 100.9 °F tympanic," "BP 142/92 mm Hg left arm, seated," "P 112 bpm irregular, radial"). Record exactly what you measured. Do not round toward normal, and do not leave a value out because it looks odd.

**Recheck before you report an odd number.** If a reading does not fit the patient (an automated cuff showing a very low pressure in a patient who is talking comfortably, an oximeter reading on cold fingers), check your technique and equipment and repeat the measurement, manually if needed. Record both readings if your policy says so.

**Report promptly; do not interpret.** Tell the provider about any value outside the range your facility uses, any change from the patient's usual values, and any symptom the patient reports along with it. Some findings cannot wait for the end of the visit: a blood pressure in the crisis range, a low oxygen saturation with shortness of breath, cyanosis, chest pain, a very fast or very slow or irregular pulse with symptoms, or a patient who is confused or faint. [VERIFY: medlineplus_blood_pressure (Blood Pressure Category table)] [VERIFY: medlineplus_breathing_rate (When to Contact a Medical Professional)] When a patient asks what a number means, give the reading and say the provider will go over it; explaining a diagnosis or a treatment change is outside the medical assistant's role.

### Practice set: factors, documenting and reporting (Q51-Q56)

**Q51.** A patient's resting pulse is 54 bpm. Which item on his medication list is most likely to be related to a slow pulse?

A. A beta-blocker taken for blood pressure
B. An antibiotic for a sinus infection
C. An antihistamine for seasonal allergies
D. A daily calcium supplement for bone health

### Answer key
**Q51: A** — Correct: heart and blood pressure medicines such as beta-blockers can slow the pulse, so the medication list helps the provider interpret the reading. [VERIFY: medlineplus_aging_vital_signs (EFFECTS OF MEDICINES ON VITAL SIGNS)] Why not the others: B is not a medicine the source links to a slow pulse; C is not known for slowing the pulse; D is a supplement with no such effect named in the source.

<!-- TAG: d3a | OUTLINE: 3A7 | TEACH: ch05-vs-factors -->

**Q52.** A 90-year-old resident of an assisted living facility is brought in because she is more confused than usual and coughing. Her temperature is 98.4 °F. What should the medical assistant keep in mind?

A. Older adults may not run a fever with an infection, so the other findings still go to the provider
B. A normal temperature rules out infection, so the cough can wait until the next visit
C. The thermometer must be broken, so the temperature should be left out of the chart
D. Confusion is expected at her age and does not need to be reported

### Answer key
**Q52: A** — Correct: an older person's body may not produce a higher temperature during an infection, so symptoms and other vital signs are reported even without fever. [VERIFY: medlineplus_aging_vital_signs (BODY TEMPERATURE)] Why not the others: B assumes a normal temperature excludes infection; C discards a valid measurement without checking; D dismisses a change from her usual state.

<!-- TAG: d3a | OUTLINE: 3A7 | TEACH: ch05-vs-factors -->

**Q53.** Which entry documents a temperature most completely?

A. "Temp normal"
B. "T 100.9 °F, tympanic, 9:40 a.m."
C. "Fever present, patient feels warm"
D. "T 100.9"

### Answer key
**Q53: B** — Correct: a complete entry gives the value, unit, route and time, since the route changes how the provider reads the number. [VERIFY: medlineplus_temperature_measurement (Normal Results)] Why not the others: A replaces the measurement with a judgment; C records an impression, not a measured value; D leaves out the unit, route and time.

<!-- TAG: d3a | OUTLINE: 3A7 | TEACH: ch05-reporting -->

**Q54.** A seated adult who has not exercised has a regular resting pulse of 128 bpm and says he feels "shaky." What should the medical assistant do?

A. Record it and mention it if the provider asks about the pulse
B. Record it and tell the provider promptly, including the symptom
C. Round the pulse down to 100 bpm because he is probably just nervous
D. Have him climb stairs and recheck to see whether it changes

### Answer key
**Q54: B** — Correct: a resting adult pulse above the typical 60 to 100 range is tachycardia and is reported promptly, together with the symptom he describes. [VERIFY: medlineplus_pulse (Normal Results; What Abnormal Results Mean)] Why not the others: A waits for the provider to discover it; C changes a measured value; D adds exercise, which raises the pulse further.

<!-- TAG: d3a | OUTLINE: 3A7 | TEACH: ch05-reporting -->

**Q55.** After the reading, a patient asks the medical assistant, "Is my blood pressure dangerous? Should I double my pill?" What is the best response?

A. "Yes, double your pill tonight and we'll recheck next week."
B. "No, your reading looks fine, so you can skip your pill today."
C. "Your reading is 158/96. The provider will go over it and your medicine with you."
D. "I can't tell you the number, but the provider will explain it later."

### Answer key
**Q55: C** — Correct: the medical assistant can share the measured value and refer questions about meaning and medicine changes to the provider. Why not the others: A changes a medicine dose, which only the provider can order; B interprets the reading and gives medication advice; D withholds the patient's own measurement for no reason.

<!-- FACT-CHECK: 158/96 is stage 2 per the category table; MA reports, provider interprets and changes treatment (MA scope) | medlineplus_blood_pressure.txt l.104-110 -->
<!-- TAG: d3a | OUTLINE: 3A7 | TEACH: ch05-reporting -->

**Q56.** An automated cuff shows 78/40 mm Hg for a patient who is sitting up, talking comfortably and has no symptoms. What should the medical assistant do next?

A. Record the reading as shown and move on to the next patient
B. Check the cuff size and position, repeat the reading manually, then report
C. Call emergency services right away because the reading is in the shock range
D. Leave the blood pressure out of the chart because the machine is faulty

### Answer key
**Q56: B** — Correct: a reading that does not fit the patient is rechecked, manually if needed, after checking the cuff and position, and the result is reported. [VERIFY: medlineplus_measuring_blood_pressure (What happens during a blood pressure test?)] Why not the others: A records a possibly false value without question; C reacts to a reading that has not been confirmed in a patient with no symptoms; D omits a measurement instead of repeating it.

<!-- TAG: d3a | OUTLINE: 3A7 | TEACH: ch05-reporting -->
