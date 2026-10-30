<!-- drafting-notes
Chapter 8, domain d3b, 28 items, outline 3B11 and 3B15-3B21 (test-plan knowledge k81-k91).
Drafted 2026-10-28 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New sources this chapter (tools/refcache/_pending/08.json): ecfr_21cfr1306_05, ecfr_21cfr1306_11,
ecfr_21cfr1306_21, medlineplus_cpr_adult, healthit_clinical_decision_support, medicare_dme_coverage,
healthit_understanding_certified_health_it, cms_1997_documentation_guidelines.
Blocked-pages rule (2026-10-28): fda.gov and telehealth.hhs.gov pages that refused scripted
fetches are NOT cached or cited; compounding and the telehealth workflow/location points are
hedged in print as general practice / facility policy (see sme ledger HEDGED rows).
High-risk row 15 (controlled-substance refills) is touched and cleared in sme/08-emergencies-orders-ehr.md.
The two CDC hypoglycemia pages disagree on the "severe" cut-off (54 vs 55 mg/dL): not printed, not keyed.
CPR numbers come from MedlinePlus's summary of the 2025 AHA guidelines and are attributed in print.
No fictional names. Roles only. No figures.
-->

# Chapter 8: Emergencies, Prescriptions, Records and Telehealth

This chapter collects the parts of general patient care that happen outside the routine exam: the patient who collapses in the hallway, the refill request waiting in the message queue, the order the provider wants entered before the patient leaves, and the visit that happens over a video link. The CCMA exam tests each of them from the medical assistant's point of view. You recognize what is happening, get the right help, act within your training, and record it accurately.

Everything below is what the exam expects a CCMA to know. In real practice your facility's emergency plan and standing orders, your state's rules and the provider's directions decide what you may do. First aid and CPR are skills you learn in a hands-on course; this chapter teaches the decisions the exam asks about, not the technique itself.

## Recognizing urgent and emergency situations (3B11) {#ch08-recognize-emergencies}

An emergency in a medical office rarely announces itself. It shows up as a patient who is suddenly confused, sweaty, wheezing or on the floor. Your first job is the same every time:

1. **Stay with the patient and call for help.** Use your facility's alert (overhead page, panic button or phone code) so the provider and the trained team come to you.
2. **Decide whether 911 is needed** under your facility's plan. Many clinics expect the medical assistant to call 911 as soon as a life-threatening sign appears rather than waiting for a provider to decide.
3. **Keep the patient safe** from falls and injury, and give only the first aid you are trained and permitted to give.
4. **Observe and record** what you saw, the time it started, vital signs and every action taken, then hand that information to the responders.

The sections that follow cover the conditions the test plan names.

**Low blood sugar (hypoglycemia).** CDC considers a blood sugar below 70 mg/dL low. [VERIFY: cdc_low_blood_sugar (Key points)] Watch for a racing pulse, trembling hands, sweating, a nervous or cranky mood, confusion, lightheadedness and sudden hunger. [VERIFY: cdc_low_blood_sugar (Symptoms)] People with type 1 diabetes have lows most often, and a low can follow too much insulin, a skipped meal or extra activity. When the patient is alert and can swallow safely, CDC's 15-15 rule applies: give roughly 15 grams of a quick sugar source (half a cup of fruit juice or non-diet soda, or glucose tablets), wait 15 minutes, check again, and repeat while the number stays below 70 mg/dL. [VERIFY: cdc_low_blood_sugar_treatment (The 15-15 rule)] Foods high in fat or fiber, such as chocolate, slow how fast the sugar is absorbed, so they are poor first choices. [VERIFY: cdc_low_blood_sugar_treatment (Foods to treat low blood sugar)] In the office, the medical assistant gives the sugar source only under the facility's protocol or the provider's direction and tells the provider right away. A patient who is unconscious or cannot swallow gets nothing by mouth; call for help and 911, because glucagon by injection is the treatment for a severe low. [VERIFY: cdc_low_blood_sugar_treatment (Treating severely low blood sugar)]

**High blood sugar with ketones (diabetic ketoacidosis, DKA).** DKA builds when the body lacks insulin and starts burning fat, producing acids called ketones. It tends to begin with heavy thirst and many trips to the bathroom. Untreated, it progresses to rapid, deep breaths, dryness of the skin and mouth, facial flushing, a sweet or fruity breath odor, headache, muscle aches, tiredness, nausea or vomiting, and belly pain. [VERIFY: cdc_diabetic_ketoacidosis (Signs and symptoms)] DKA is life-threatening and is treated in the hospital, so a patient with these signs is reported to the provider immediately and 911 is called per protocol. [VERIFY: cdc_diabetic_ketoacidosis (Testing; Treatment)] The exam often pairs the two diabetic emergencies: shaky, sweaty and hungry points toward a low; thirsty, fruity breath and deep breathing points toward DKA.

**Heat illness.** NIOSH lists several heat-related illnesses. [VERIFY: cdc_niosh_heat_illnesses (Types)]

- **Heat stroke** is the most dangerous form. Temperature control breaks down, the patient may stop sweating, and NIOSH notes a body temperature that may reach 106 °F or more in as little as 10 to 15 minutes. [VERIFY: cdc_niosh_heat_illnesses (Heat stroke)] Signs include confusion or slurred speech, loss of consciousness, hot dry skin or heavy sweating, and seizures. Call 911, stay with the person, move them somewhere cool, remove outer clothing and cool them fast with cold water, wet cloths or ice at the head, neck, armpits and groin. [VERIFY: cdc_niosh_heat_illnesses (Heat stroke first aid)]
- **Heat exhaustion** comes from losing too much water and salt through sweating. The patient may be thirsty, weak, dizzy or irritable, with a headache, nausea, heavy sweating, a raised temperature and reduced urine. The person is moved out of the heat, given fluids and cooled, and is seen for medical evaluation. [VERIFY: cdc_niosh_heat_illnesses (Heat exhaustion)]
- **Heat syncope and heat cramps** are milder: a brief faint or dizziness after standing too long or rising quickly, and painful muscle cramps from salt loss. Salt tablets are avoided. [VERIFY: cdc_niosh_heat_illnesses (Heat syncope; Heat cramps)]

The key difference the exam tests is the brain: **confusion or altered mental status points to heat stroke**, a 911 emergency.

**Allergic reactions and anaphylaxis.** A mild reaction may be a few hives or local itching. Anaphylaxis is a severe, whole-body reaction that often begins within seconds or minutes of exposure to a medicine, food or insect sting. Signs include hives, a swollen tongue, face or eyes, wheezing or high-pitched breathing, chest tightness, trouble swallowing, dizziness, vomiting and loss of consciousness; a very hoarse or whispered voice warns of throat swelling. [VERIFY: medlineplus_anaphylaxis (Symptoms; Treatment)] Call 911, keep the patient calm, and have the epinephrine your facility stocks ready for the provider or for use under a standing order; epinephrine should be used right away when it is available. Nothing is given by mouth to a patient who is struggling to breathe, and no pillow goes under the head. If breathing allows, keep the patient on their back with the legs lifted roughly 12 inches to help prevent shock. [VERIFY: medlineplus_anaphylaxis (Treatment; Do not)] Chapter 7 covers the allergy history and observation period after injections.

**Choking.** First ask whether the person is choking and whether they can talk. A person who is coughing hard and can talk is encouraged to keep coughing, because a strong cough can clear the object. When the person cannot talk or is struggling to breathe, give 5 firm blows between the shoulder blades, then 5 abdominal thrusts, and repeat the pair until the blockage clears or the person stops responding. A pregnant or obese person gets chest thrusts in place of abdominal thrusts. [VERIFY: medlineplus_choking_adult (First Aid)] Do not reach in to grab an object you cannot see while the person is awake. If the person becomes unresponsive, call 911, lower them to a firm surface and start CPR, looking in the mouth for the object before giving breaths. [VERIFY: medlineplus_choking_adult (If the person faints or loses consciousness)] Anyone who has choked should be examined afterward.

**Fainting (syncope).** Fainting is a short loss of consciousness from reduced blood flow to the brain. Warning signs are weakness, sweating, nausea, tunnel vision or sounds fading. [VERIFY: medlineplus_fainting (Considerations)] Check airway and breathing first. Then keep the person on their back, open any tight collar, and lift the legs so the feet sit roughly 12 inches above the heart; roll them onto one side if they vomit. They stay down for 10 to 15 minutes. [VERIFY: medlineplus_fainting (Home Care)] Call 911 if the person is still not alert after two minutes or so, was hurt in a fall, has chest pain or an irregular heartbeat, or has diabetes, among other red flags. [VERIFY: medlineplus_fainting (When to Contact a Medical Professional)] Patients who feel faint should sit or lie down at once; most office fainting injuries come from the fall.

**Seizures.** Stay calm and stay with the person. Ease them to the floor, clear away hard objects, put something soft under the head, remove eyeglasses, loosen anything around the neck and turn them onto one side so the airway stays clear. **Time the seizure.** [VERIFY: cdc_seizure_first_aid (Extra steps for generalized seizures)] Do not hold the person down, put anything in the mouth or offer food or water until they are fully alert. [VERIFY: cdc_seizure_first_aid (What to avoid)] Call 911 if the seizure goes on for more than 5 minutes, a second one follows, the person has trouble breathing or waking, is injured, is pregnant, has diabetes, or has never had a seizure before. [VERIFY: cdc_seizure_first_aid (When to call for help)]

**Chest pain and stroke signs.** Chest pain or pressure, pain spreading to the arm, jaw or back, and sudden shortness of breath can mean a heart attack; sudden weakness or numbness on one side, trouble speaking and a sudden severe headache can mean a stroke. Both are 911 calls, not "wait for the provider" situations. [VERIFY: nhlbi_heart_attack_symptoms (When to call 9-1-1)] [VERIFY: nhlbi_stroke (stroke is a medical emergency, call 9-1-1)]

### Practice set: recognizing emergencies (Q1-Q8)

**Q1.** A patient with type 1 diabetes in the waiting room is shaky, sweaty and irritable and says she skipped lunch. She is awake and can swallow, and her fingerstick reading taken under the office protocol is 62 mg/dL. What should the medical assistant do?

A. Have her lie down in a quiet room and wait to see whether the symptoms pass on their own
B. Give about 15 grams of fast-acting sugar per protocol, tell the provider and recheck in 15 minutes
C. Give her a chocolate bar with nuts from the vending machine so the sugar lasts longer
D. Ask her to reschedule today's visit and eat a full meal at home before returning

### Answer key
**Q1: B** — Correct: a reading under 70 mg/dL is low, and an alert patient who can swallow gets about 15 grams of fast-acting carbohydrate with a recheck after 15 minutes, given under the facility's protocol with the provider informed. [VERIFY: cdc_low_blood_sugar_treatment (The 15-15 rule)] Why not the others: A delays treatment of a low that can get worse quickly; C picks a high-fat food that slows sugar absorption; D sends a symptomatic patient away untreated.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q2.** A patient with diabetes says that for two days he has been drinking water constantly and going to the bathroom far more than usual. He is breathing fast and deeply, has been vomiting, and his breath has a fruity smell. Which emergency do these signs suggest?

A. Low blood sugar caused by taking too much insulin
B. Heat cramps caused by heavy sweating and loss of body salt
C. Diabetic ketoacidosis caused by too little insulin
D. Fainting caused by standing up too quickly

### Answer key
**Q2: C** — Correct: thirst and frequent urination followed by fast, deep breathing, vomiting and fruity breath are the CDC sign pattern for diabetic ketoacidosis, which is reported at once. [VERIFY: cdc_diabetic_ketoacidosis (Signs and symptoms)] Why not the others: A presents with shakiness, sweating and hunger rather than fruity breath; B causes painful muscle cramps without breathing changes; D is a brief loss of consciousness, not days of thirst.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q3.** On a hot afternoon, coworkers bring in a landscaper who is confused, slurring his words and has very hot skin. The provider has been paged. What should the medical assistant do next?

A. Make sure 911 is called, move him to a cool area and cool him with cold wet cloths while staying with him
B. Give him salt tablets with a glass of water to replace the sodium he has lost through sweating
C. Seat him in the waiting room with a cup of ice water until the provider is free to examine him
D. Have him walk slowly around the cool lobby so his body can adjust gradually to the change in temperature

### Answer key
**Q3: A** — Correct: confusion and slurred speech with hot skin signal heat stroke, so 911 is called, someone stays with him, and he is moved to a cool place and cooled quickly. [VERIFY: cdc_niosh_heat_illnesses (Heat stroke first aid)] Why not the others: B uses salt tablets, which NIOSH advises against; C leaves a heat-stroke patient unwatched and uncooled; D adds exertion instead of rapid cooling.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q4.** Two patients come in after working outdoors in the heat. Which finding most clearly points to heat stroke rather than heat exhaustion?

A. Heavy sweating and a raised temperature
B. Thirst and decreased urine output
C. Confusion and slurred speech
D. Headache with nausea and dizziness

### Answer key
**Q4: C** — Correct: an altered mental state, such as confusion or slurred speech, is listed for heat stroke and marks the emergency. [VERIFY: cdc_niosh_heat_illnesses (Heat stroke symptoms)] Why not the others: A can appear in both conditions, so it cannot tell them apart; B is listed for heat exhaustion; D is also listed for heat exhaustion.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q5.** Several minutes after an injection, a patient says her throat feels tight. She has hives on her neck, is wheezing and speaks in a hoarse whisper. The medical assistant has called for the provider. Which action is appropriate?

A. Have 911 called and get the facility's epinephrine ready for use as ordered, staying with her
B. Give her an oral antihistamine tablet with water to slow the reaction down
C. Place a pillow under her head and ask her to rest until the itching eases
D. Leave her alone briefly to finish documenting the injection in the record

### Answer key
**Q5: A** — Correct: throat tightness, hives, wheezing and a hoarse voice signal anaphylaxis, which needs 911 and prompt epinephrine, with someone staying beside the patient. [VERIFY: medlineplus_anaphylaxis (Treatment)] Why not the others: B gives something by mouth to a patient who is struggling to breathe; C uses a pillow, which can block a narrowing airway; D leaves a patient in a life-threatening reaction unattended.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q6.** An adult patient eating a snack in the lobby clutches his throat. He cannot speak, and his cough is weak and silent. Help has been called. What should the medical assistant do?

A. Encourage him to keep coughing and wait for the object to come up
B. Alternate 5 blows between the shoulder blades with 5 abdominal thrusts
C. Reach into his mouth and try to pull the object out with two fingers
D. Lower him to the floor and begin chest compressions right away

### Answer key
**Q6: B** — Correct: an awake adult with an airway blockage who cannot talk or cough well gets 5 blows between the shoulder blades and then 5 abdominal thrusts, repeated until the blockage clears or he stops responding. [VERIFY: medlineplus_choking_adult (First Aid)] Why not the others: A is for a person coughing forcefully who can still talk; C risks pushing the object deeper in an awake patient; D is for a choking patient who has become unresponsive.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q7.** A patient standing at the scale says she feels hot and sick and that her vision is "closing in." She slumps to the floor but is breathing. After calling for help, what should the medical assistant do?

A. Help her stand and walk slowly to the exam room so she can lie on the table
B. Sit her upright in a chair and have her drink a full glass of water right away
C. Place a pillow under her head and keep her legs flat on the floor to rest
D. Keep her lying down, loosen tight clothing and raise her feet about 12 inches

### Answer key
**Q7: D** — Correct: after a faint, a breathing patient stays on her back with the legs lifted so the feet are roughly 12 inches up, and anything tight at the neck is loosened. [VERIFY: medlineplus_fainting (Home Care)] Why not the others: A puts her upright too soon and risks a second fall; B gives fluids before she is fully alert and keeps her upright; C leaves the legs flat instead of raised to return blood to the brain.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

**Q8.** A patient in an exam room falls from the chair and begins jerking all over. The medical assistant calls for help. Which action is correct?

A. Hold the patient's arms and legs still so he does not get hurt
B. Put a padded tongue blade between his teeth to protect his tongue from injury
C. Clear the area, turn him onto his side and note the time it began
D. Offer him water to drink right after the movements end

### Answer key
**Q8: C** — Correct: during a seizure the space is cleared, the person is turned onto one side to keep the airway open, and the seizure is timed so the team knows when it has gone on longer than 5 minutes. [VERIFY: cdc_seizure_first_aid (Extra steps for generalized seizures)] Why not the others: A restrains the movements, which can injure the patient or the helper; B places a tongue blade between the teeth, risking injury to teeth or jaw; D gives fluid before he is fully alert, which risks choking.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-recognize-emergencies -->

## Emergency action plans, the crash cart and CPR/AED (3B11) {#ch08-emergency-plan-cpr}

**The emergency action plan.** Every office has a written plan that says who calls 911, who brings the crash cart and the automated external defibrillator (AED), who meets the ambulance at the door, and who keeps notes. Learn your role before an emergency, know where the AED, oxygen and emergency kit are kept, and practice in drills. The plan also covers fire, weather and evacuation.

**The crash cart or emergency kit.** Offices stock emergency supplies such as epinephrine and other emergency injectables, airway and oxygen equipment, a blood pressure cuff, a glucose source and an AED. Medical assistants are often assigned to check the cart on the schedule the facility sets: confirm every item on the checklist is present, replace anything used, pull and replace expired medications and supplies, check that the AED passes its self-test and has charged batteries and unexpired pads, and sign the check log. An emergency is the wrong time to discover an empty slot or an expired vial. Which drugs the cart holds and who may give them is set by the provider and facility policy.

**CPR and the AED.** Per MedlinePlus's summary of the American Heart Association's 2025 guidelines, the adult sequence a trained rescuer follows is: [VERIFY: medlineplus_cpr_adult (First Aid; references 2025 AHA guidelines)]

1. **Check responsiveness.** Tap the person and shout. Look for no breathing or only gasping.
2. **Call for help.** Send someone to call 911 and bring the AED; if you are alone, call 911 yourself, and get the AED if you know where one is close by.
3. **Compress.** With the patient on their back on something firm, push hard and fast in the center of the chest, about 2 inches deep in this summary (your BLS course gives the exact depth range), at 100 to 120 compressions a minute, letting the chest come all the way back up. [VERIFY: medlineplus_cpr_adult (First Aid steps 4 and 8)]
4. **Breathe if trained.** Give 30 compressions and then 2 breaths, keeping pauses under 10 seconds. [VERIFY: medlineplus_cpr_adult (First Aid steps 4-8)]
5. **Use the AED as soon as it arrives.** Turn it on and follow its voice prompts exactly. It checks the rhythm and delivers a shock only when one is needed. [VERIFY: medlineplus_cpr_adult (Considerations, AED)]
6. **Continue** until the person recovers or responders take over. With two rescuers, switch compressors about every 2 minutes to avoid fatigue. [VERIFY: medlineplus_cpr_adult (First Aid)]

Brain damage can begin about 4 minutes after blood flow stops, which is why the call for help and the first compressions come before anything else. [VERIFY: medlineplus_cpr_adult (Considerations)] Many employers expect medical assistants to keep a basic life support (BLS) certification current. The hands-on skill comes from that class, not from a book.

### Practice set: emergency plans and CPR (Q9-Q11)

**Q9.** In a supply room, the medical assistant finds a coworker lying on the floor. She does not respond when tapped and shouted at, and she is only gasping. Another staff member is in the hallway. What should the medical assistant do next?

A. Run to the front desk to find the provider and ask what to do before touching her
B. Send the other staff member to call 911 and bring the AED, then begin chest compressions
C. Raise the coworker's legs about 12 inches and wait a few minutes for her to wake up
D. Check her blood sugar with the office meter first before deciding whether she needs CPR at all

### Answer key
**Q9: B** — Correct: an unresponsive person with only gasping breaths needs a call to 911, the AED and immediate chest compressions, and a second person can make the call and fetch the AED. [VERIFY: medlineplus_cpr_adult (First Aid steps 1-4)] Why not the others: A leaves her alone and delays CPR; C treats a simple faint, but gasping without response calls for CPR; D spends minutes on a test while blood flow to the brain has stopped.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-emergency-plan-cpr -->

**Q10.** Two staff members are doing CPR on an adult while they wait for responders. Per MedlinePlus's summary of the American Heart Association's 2025 guidelines, about how often should they trade the compressor role?

A. Every 1 minute
B. Every 2 minutes
C. Every 4 minutes
D. Every 6 minutes

### Answer key
**Q10: B** — Correct: with two or more rescuers, the summary advises changing compressors roughly every 2 minutes (about five rounds of compressions and breaths) so tiring does not weaken the compressions. [VERIFY: medlineplus_cpr_adult (First Aid, two or more rescuers)] Why not the others: A swaps twice as often as the summary advises, adding pauses; C doubles the interval, so the compressor tires and pushes too shallowly; D is longer still, so compression quality falls off.

<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-emergency-plan-cpr -->

**Q11.** A medical assistant is assigned the monthly crash cart check. Which finding requires action before the assistant signs the check log?

A. A vial of epinephrine is past the expiration date printed on the label
B. The cart is parked in its usual spot near the procedure room door
C. The AED's self-test indicator shows that it is ready for use
D. The checklist taped to the cart matches the facility's current approved version

### Answer key
**Q11: A** — Correct: an expired emergency drug must be pulled and replaced and the replacement recorded, because the cart has to be complete and in date before the log is signed. Why not the others: B is the expected storage location; C shows the AED passed its self-test; D confirms the correct list is in use.

<!-- FACT-CHECK: crash cart checks (expiration dates, restock, AED self-test, log) are facility-policy tasks taught without a numeric value | test plan k82 lists crash cart and emergency injectables; medlineplus_cpr_adult.txt (AED checks rhythm, follow instructions) -->
<!-- TAG: d3b | OUTLINE: 3B11 | TEACH: ch08-emergency-plan-cpr -->

## Prescriptions, refills and specialty pharmacies (3B15) {#ch08-prescriptions}

Only a licensed prescriber decides what to prescribe. The medical assistant's part is to prepare prescriptions and refill requests accurately, route them to the prescriber, and send what the prescriber has authorized by the method the law and the office allow.

**What a prescription must contain.** Federal DEA rules list what a controlled-substance prescription must show, and the same elements make a sound prescription for any drug: [VERIFY: ecfr_21cfr1306_05 (a)]

- the date it was issued and the prescriber's signature (dated and signed on the day it is issued),
- the patient's full name and address,
- the drug, its strength and dosage form, and how much is prescribed,
- the directions for use, and
- the prescriber's name, address and DEA registration number.

A prescription may be **prepared by an agent** (such as a medical assistant) for the prescriber's signature, but the prescriber stays responsible for making sure it meets the law. [VERIFY: ecfr_21cfr1306_05 (f)] A printed or faxed computer-generated paper prescription for a controlled drug must be signed by hand. [VERIFY: ecfr_21cfr1306_05 (d)]

**How prescriptions travel.** Electronic prescribing (e-prescribing) sends the prescription from the EHR straight to the pharmacy. Its preset fields help make sure every required element is filled in, and the prescription is stored in the patient's record. [VERIFY: healthit_understanding_certified_health_it (Electronic Prescribing)] Controlled substances may be e-prescribed only through an application that meets DEA's electronic-prescription rules. [VERIFY: ecfr_21cfr1306_05 (e)] The rules by schedule:

- **Schedule II** (for example, many opioid pain medicines): needs a signed written or a qualifying electronic prescription. A paper Schedule II prescription may be faxed ahead, but in general the pharmacy must see the original signed paper before dispensing; an oral order is allowed only from the prescriber in a defined emergency. [VERIFY: ecfr_21cfr1306_11 (a), (d)] **Refills are prohibited**; the prescriber writes a new prescription each time. [VERIFY: ecfr_21cfr1306_12 (a)]
- **Schedules III, IV and V:** may be a signed paper prescription, a fax of one, a qualifying electronic prescription, or an oral prescription from the practitioner that the pharmacist writes down. [VERIFY: ecfr_21cfr1306_21 (a)] For Schedules III and IV, a prescription cannot be filled or refilled more than **6 months** after it was issued or refilled more than **5 times**; after that, a new prescription is needed. [VERIFY: ecfr_21cfr1306_22 (a)]

The DEA rules list paper, fax, compliant electronic and (for III-V) oral prescriptions; an ordinary email is not on that list, so follow your office's policy for any email request. State laws can add stricter rules, which is another reason the office's written procedure governs.

**Handling a refill request.** When a patient or pharmacy asks for a refill, the medical assistant pulls the chart and checks the date of the last visit, any labs or monitoring the drug requires, the current medication list, allergies, and how many refills remain. The assistant prepares the request with that information and routes it to the prescriber. The prescriber approves or denies it; the assistant never authorizes a refill on their own. Once approved, the assistant sends it as the prescriber directs, documents the action, and tells the patient. A refill due for a medication that needs a visit or lab work is flagged so the patient can be scheduled.

**Specialty pharmacies and dosage forms.** Some patients need more than a retail pharmacy stocks.

- A **compounding pharmacy** prepares a medication customized for one patient by mixing or changing a drug's ingredients, for example a liquid form for a child who cannot swallow a tablet, or a version without an ingredient the patient reacts to. Which products may be compounded, and how, is governed by federal and state pharmacy rules; the pharmacist, not the medical assistant, decides whether a request can be filled.
- A **nuclear pharmacy** prepares radioactive drugs used in imaging studies and some treatments.
- Other specialty pharmacies handle high-cost or hard-to-handle drugs that need special storage, delivery or patient training.

Prescriptions name the dosage form the provider wants, and the medical assistant should recognize the common ones: liquids such as solutions, suspensions and elixirs (a sweetened liquid that contains alcohol), and topical forms such as ointments, creams and balms. Chapter 3 covers dosage forms in detail.

### Practice set: prescriptions and refills (Q12-Q16)

**Q12.** A medical assistant prepares a paper prescription for a Schedule IV medication for the provider to sign. It shows the date, the patient's full name and address, the drug with its strength and dosage form, the amount prescribed, the directions, and the provider's name and address. Which required element is missing?

A. The patient's date of birth
B. The patient's insurance member number
C. The name of the pharmacist who will dispense the drug
D. The provider's DEA registration number

### Answer key
**Q12: D** — Correct: a controlled-substance prescription must carry the practitioner's name, address and DEA registration number along with the other listed elements. [VERIFY: ecfr_21cfr1306_05 (a)] Why not the others: A is not one of the federally listed elements, which ask for the full name and address; B is a billing detail, not a prescription element; C is recorded by the pharmacy when it fills the order.

<!-- TAG: d3b | OUTLINE: 3B15 | TEACH: ch08-prescriptions -->

**Q13.** A patient calls asking for a refill of a Schedule II pain medication that the provider prescribed last month. How should the medical assistant handle the request?

A. Phone the pharmacy and authorize one refill on the existing prescription
B. Tell the patient that a Schedule II drug may be refilled one time within 30 days of the first fill
C. Fax the pharmacy a copy of last month's prescription marked as a refill
D. Route the request to the provider, who must issue a new prescription if one is appropriate

### Answer key
**Q13: D** — Correct: refills of Schedule II prescriptions are prohibited, so only the prescriber can decide whether to issue a new prescription. [VERIFY: ecfr_21cfr1306_12 (a)] Why not the others: A has the medical assistant authorizing a refill the law does not allow; B states a refill rule that does not exist for Schedule II; C tries to reuse an old prescription as a refill.

<!-- TAG: d3b | OUTLINE: 3B15 | TEACH: ch08-prescriptions -->

**Q14.** Under federal DEA rules, what is the most times a Schedule III or IV prescription that authorizes refills may be refilled?

A. 3 times
B. 5 times
C. 6 times
D. 12 times

### Answer key
**Q14: B** — Correct: a Schedule III or IV prescription may be refilled no more than 5 times and not beyond 6 months from the date it was issued. [VERIFY: ecfr_21cfr1306_22 (a)] Why not the others: A sets a lower limit than the regulation does; C confuses the 6-month time limit with the refill count; D allows twice as many refills as the rule permits.

<!-- TAG: d3b | OUTLINE: 3B15 | TEACH: ch08-prescriptions -->

**Q15.** A pharmacy sends an electronic refill request for a patient's blood pressure medication. What should the medical assistant do first?

A. Check the chart for the last visit, labs, allergies and refills left, then route it to the provider
B. Approve the request in the EHR because the patient has taken the same medicine for several years
C. Deny the request and ask the pharmacy to have the patient book a new office visit before any refill is sent
D. Call the patient to ask whether the medicine is working and approve it if the answer is yes

### Answer key
**Q15: A** — Correct: the medical assistant gathers the chart details the prescriber needs and routes the request, and the prescriber decides. Why not the others: B has the assistant authorizing a refill, which only the prescriber may do; C makes a clinical decision that belongs to the prescriber; D also lets the assistant approve based on the patient's opinion.

<!-- FACT-CHECK: MA prepares and routes; prescriber is responsible for the prescription | ecfr_21cfr1306_05.txt (f) prepared by agent for signature, prescribing practitioner responsible; ecfr_21cfr1306_04.txt (a) responsibility upon the prescribing practitioner -->
<!-- TAG: d3b | OUTLINE: 3B15 | TEACH: ch08-prescriptions -->

**Q16.** A provider orders a medication for a 3-year-old that is made only as an adult tablet, and asks that it be prepared as a flavored liquid at a child's dose. Where should the prescription be sent?

A. A nuclear pharmacy, which prepares radioactive drugs for imaging studies
B. The drug manufacturer, which reformulates products on request for patients
C. A compounding pharmacy, which alters a drug's form for an individual patient
D. Any retail pharmacy, since every pharmacy must stock each drug in both liquid and tablet forms

### Answer key
**Q16: C** — Correct: a compounding pharmacy customizes a medication for one patient by mixing or changing its ingredients, such as preparing a liquid for a child. Why not the others: A handles radioactive drugs, not pediatric liquids; B does not prepare individual patient prescriptions; D has no duty to stock or make every form.

<!-- TAG: d3b | OUTLINE: 3B15 | TEACH: ch08-prescriptions -->

## Prior authorization and durable medical equipment (3B16) {#ch08-prior-auth-dme}

**Prior authorization** (also called preauthorization, prior approval or precertification) is the health plan's decision that a service, treatment plan, prescription drug or piece of durable medical equipment is medically necessary. A plan may require it before the patient receives the item, except in an emergency, and approval is not a promise that the plan will pay. [VERIFY: healthcare_gov_preauthorization (definition)] The medical assistant's tasks are to recognize when it is needed (the plan's list, a pharmacy rejection, an e-prescribing benefit alert), gather the documentation the plan asks for (diagnosis, notes, prior treatments tried), submit the request on the plan's form or portal, track it to a decision, and record the approval number and dates in the chart. If the plan denies the request, the provider decides whether to appeal or change the order. Chapter 14 covers precertification for procedures and referrals.

**Durable medical equipment (DME)** is equipment that withstands repeated use, serves a medical purpose, is generally normally of use only to a person who is ill or hurt, is used in the home, and, under Medicare's definition, should have a working life of 3 years or more. [VERIFY: medicare_dme_coverage (Description)] Examples include canes, crutches, walkers, wheelchairs, hospital beds, CPAP machines and oxygen equipment; Medicare also lists glucose monitors and their testing supplies. [VERIFY: medicare_dme_coverage (Coverage details)] Medicare Part B covers medically necessary DME when the provider orders it for use in the home, and it pays only when the item comes from a Medicare-enrolled supplier. [VERIFY: medicare_dme_coverage (Who's eligible; Provider requirements)]

To order DME, the medical assistant typically:

1. Confirms the provider's signed order and that the notes support the medical need.
2. Checks the patient's coverage and whether prior authorization is required.
3. Sends the order and supporting records to a supplier enrolled with the patient's plan (for Medicare, an enrolled supplier that accepts assignment keeps the patient's costs predictable). [VERIFY: medicare_dme_coverage (Provider requirements)]
4. Tells the patient who will deliver the item and documents each step.

### Practice set: prior authorization and DME (Q17-Q18)

**Q17.** A patient's health plan rejects a new prescription at the pharmacy with the message "prior authorization required." Which statement about prior authorization is accurate?

A. Once the plan grants prior authorization, it is required to pay the full cost of the drug
B. The pharmacist completes and submits the request on the prescriber's behalf
C. It is the plan's decision that the drug is medically necessary for this patient
D. It applies only to surgical procedures and never to prescription medications

### Answer key
**Q17: C** — Correct: prior authorization is the plan's decision that a service, drug or piece of equipment is medically necessary, and it is not a promise to pay. [VERIFY: healthcare_gov_preauthorization (definition)] Why not the others: A treats approval as a promise of payment, which it is not; B shifts the prescriber's office task to the pharmacy; D ignores that drugs and DME can need prior authorization too.

<!-- TAG: d3b | OUTLINE: 3B16 | TEACH: ch08-prior-auth-dme -->

**Q18.** Which of the following provider orders is for durable medical equipment?

A. A box of single-use exam gloves for a home caregiver
B. A 10-day supply of an oral antibiotic for a sinus infection
C. Six weeks of outpatient physical therapy visits after a knee replacement surgery
D. A hospital bed for a patient recovering at home after a stroke

### Answer key
**Q18: D** — Correct: a hospital bed is reusable, medical, used in the home and expected to last years, which fits Medicare's DME definition and its list of covered items. [VERIFY: medicare_dme_coverage (Description; Coverage details)] Why not the others: A is a disposable supply, not durable equipment; B is a medication; C is a therapy service, not equipment.

<!-- TAG: d3b | OUTLINE: 3B16 | TEACH: ch08-prior-auth-dme -->

## Documenting patient care (3B17) {#ch08-documentation}

The medical record is the legal account of the patient's care, the communication tool for everyone who treats the patient, and the support for every claim the office files. CMS's general principles of documentation say the record should be complete and legible, and each encounter should include: [VERIFY: cms_1997_documentation_guidelines (II. General principles)]

- the reason for the visit and the relevant history, exam findings and prior test results,
- the assessment, clinical impression or diagnosis,
- the plan of care, and
- the date and the legible identity of the person documenting.

The record should also show the patient's progress, response to treatment and any change in the plan, and the codes billed must be supported by what is written. [VERIFY: cms_1997_documentation_guidelines (II. General principles, items 6-7)]

A complete record includes demographics and insurance, consent and privacy forms, the problem list, the medication and allergy lists, histories, vital signs, visit notes, orders, results, immunizations, correspondence and referrals. [VERIFY: healthit_understanding_certified_health_it (Demographics; Problem List; Medication List; Medication Allergy List)]

**Charting rules for the medical assistant.**

- **Document only what you did, saw or heard, right after you do it.** Never document for someone else, and never chart a task before it is done.
- **Be objective.** Record measurable findings (a blood pressure, a temperature) and the patient's own words in quotation marks ("My chest feels tight") rather than opinions such as "patient is anxious."
- **Be specific and complete.** Include the time, what was done, which side or site, how the patient tolerated it, and what you reported and to whom.
- **Use approved abbreviations only** (see Chapter 2 for the "Do Not Use" list).
- **Correct errors the approved way.** In an EHR, use the system's correction or amendment function so the original entry stays in the audit trail; on paper, follow the facility's method so the original remains readable. Never delete, erase or write over an entry.
- **Sign every entry** with your own login or signature. Never share passwords.

### Practice set: documentation (Q19-Q21)

**Q19.** A medical assistant reviews a visit note before it is closed. It lists the chief complaint, history, vital signs, the provider's assessment and the plan. Which element from CMS's general documentation principles is missing?

A. The patient's preferred pharmacy and phone number
B. The date and the identity of the person documenting
C. The amount of the patient's copayment for the visit
D. Contact details for the person the patient lists for emergencies

### Answer key
**Q19: B** — Correct: every encounter note should include the date and the legible identity of the person documenting, along with the reason, findings, assessment and plan. [VERIFY: cms_1997_documentation_guidelines (II. General principles, item 2)] Why not the others: A belongs in the demographics, not the encounter elements; C is a billing detail; D is registration information.

<!-- TAG: d3b | OUTLINE: 3B17 | TEACH: ch08-documentation -->

**Q20.** During intake, a patient says, "I've had this pounding headache since I woke up." Which entry is the best documentation?

A. Pt. appears to be exaggerating the amount of headache pain felt today
B. Pt. has a migraine that started this morning
C. Pt. states, "I've had this pounding headache since I woke up."
D. Pt. seems upset and anxious about a headache

### Answer key
**Q20: C** — Correct: the patient's own words in quotation marks record the complaint objectively without the assistant's opinion or a diagnosis. Why not the others: A records a personal judgment about the patient; B states a diagnosis, which is outside the medical assistant's role; D documents an impression instead of what the patient said.

<!-- FACT-CHECK: objective charting, patient's words in quotes, no MA diagnosis | MA scope rule (WRITER-BRIEF clinical accuracy: MA documents and reports, never diagnoses); cms_1997_documentation_guidelines.txt (II. reason for encounter and relevant history) -->
<!-- TAG: d3b | OUTLINE: 3B17 | TEACH: ch08-documentation -->

**Q21.** A medical assistant notices that she entered a patient's weight in the wrong patient's chart an hour ago. What should she do?

A. Delete the entry from the chart so that no trace of the mistake remains in either patient's record
B. Leave it alone because the provider has already seen the visit note
C. Ask a coworker to log in and remove the entry under their own name
D. Use the EHR's correction function per policy so the original stays in the audit trail

### Answer key
**Q21: D** — Correct: errors are corrected through the approved correction or amendment process, which keeps the original entry visible in the record's history. Why not the others: A erases the original, which the record must not do; B leaves wrong information in a patient's chart; C has a coworker document under a login for work they did not do.

<!-- FACT-CHECK: corrections keep the original entry; never delete; never use another user's login | facility policy rule taught without a numeric value; hedged "per policy" in the stem -->
<!-- TAG: d3b | OUTLINE: 3B17 | TEACH: ch08-documentation -->

## Working in the EHR: basic functions, updates and alerts (3B18, 3B19) {#ch08-ehr}

An electronic medical record (EMR) is the digital chart used inside one practice; an electronic health record (EHR) is built to share information with other providers, labs, pharmacies and the patient. Exam questions use the terms loosely, so focus on the functions.

**Basic functions (3B18).** Medical assistants log in with their own credentials and use the EHR to:

- register patients and update **demographics** and insurance,
- schedule and check in visits, and record intake data such as vital signs and the chief complaint,
- review and update the **problem list** (current health problems, injuries and chronic conditions, with when they began and ended), [VERIFY: healthit_understanding_certified_health_it (Problem List)]
- reconcile the **medication list**, including over-the-counter drugs, vitamins and supplements, [VERIFY: healthit_understanding_certified_health_it (Medication List)]
- confirm the **allergy list** at every visit, [VERIFY: healthit_understanding_certified_health_it (Medication Allergy List)]
- send and answer secure messages, route tasks, scan outside documents into the correct chart, and print visit summaries and patient education.

Log out or lock the screen whenever you step away, and open only the records your job requires (Chapter 16 covers HIPAA).

**Updates, alerts and reporting (3B19).** EHRs change as the practice's needs change, and medical assistants often carry out those updates.

- **Clinical decision support (CDS)** gives timely, patient-specific information inside the workflow: alerts and reminders, condition-specific order sets, documentation templates and reference material. [VERIFY: healthit_clinical_decision_support (How CDS tools support care decisions)] A "health maintenance" alert that a patient is due for a screening or vaccine is acted on according to the office's standing orders, or brought to the provider. Alerts are not dismissed without reading them.
- **Quality measures** are tools that quantify care processes, outcomes and patient experience against goals such as safe, effective, timely and patient-centered care. [VERIFY: cms_quality_measures (definition)] The medical assistant supports them by entering data in the structured fields the measure reads (for example, a screening result in its field rather than only in free text).
- **Population health reporting** uses the EHR to list groups of patients, such as everyone with diabetes who is overdue for a test, so staff can contact and schedule them.
- **Telemedicine** functions add virtual-visit scheduling and links, and a place to record that the visit happened by telehealth, following your office's documentation and billing rules.
- CMS's **Promoting Interoperability** program (for hospitals) and the matching performance category for clinicians in the Merit-based Incentive Payment System reward use of certified EHR technology and the exchange of health data. [VERIFY: cms_promoting_interoperability (About)]

### Practice set: EHR functions and updates (Q22-Q25)

**Q22.** Before an injection, the medical assistant needs to confirm whether the patient has reacted badly to any medicine in the past. Where in the EHR should this be checked and updated?

A. The active problem list summary
B. The medication allergy list
C. The demographics screen
D. The immunization history record

### Answer key
**Q22: B** — Correct: the medication allergy list holds the patient's known drug allergies and is reviewed before anything new is given. [VERIFY: healthit_understanding_certified_health_it (Medication Allergy List)] Why not the others: A lists health problems and conditions; C holds name, address and contact data; D records vaccines given, not drug reactions.

<!-- TAG: d3b | OUTLINE: 3B18 | TEACH: ch08-ehr -->

**Q23.** While reconciling a patient's medication list, the medical assistant learns that the patient takes a daily over-the-counter pain reliever and a fish-oil supplement. What should the assistant do?

A. Add both items to the medication list so the provider sees everything the patient takes
B. Leave them off because the list is meant for prescription drugs only
C. Tell the patient to stop both products until the provider approves them
D. Record them in the allergy list so the pharmacy is alerted to them

### Answer key
**Q23: A** — Correct: a complete medication list includes over-the-counter drugs, vitamins and supplements, which supports safe prescribing. [VERIFY: healthit_understanding_certified_health_it (Medication List)] Why not the others: B leaves out products that can interact with prescribed drugs; C gives medical advice outside the assistant's role; D puts medicines in the wrong list.

<!-- TAG: d3b | OUTLINE: 3B18 | TEACH: ch08-ehr -->

**Q24.** At check-in, an EHR alert shows that a patient is overdue for a recommended screening. The office has a standing order for that screening. What should the medical assistant do?

A. Close the alert because the patient came in for a different reason today
B. Order the screening under the provider's name without checking the standing order
C. Tell the patient that the screening is optional and let the patient decide alone
D. Act on the alert under the standing order and make sure the provider is aware

### Answer key
**Q24: D** — Correct: CDS reminders exist so due care is not missed, and the assistant acts within the office's standing order and keeps the provider informed. [VERIFY: healthit_clinical_decision_support (alerts and reminders)] Why not the others: A dismisses an alert without acting on it; B places an order without confirming the standing order allows it; C gives the patient advice in place of the provider's plan.

<!-- TAG: d3b | OUTLINE: 3B19 | TEACH: ch08-ehr -->

**Q25.** A practice wants to improve its rate of a diabetes quality measure. Which task best supports that goal?

A. Running an EHR report of patients with diabetes overdue for the measured test and calling them
B. Typing the test results into free-text notes instead of the result fields
C. Asking patients with diabetes to visit an urgent care center for their testing
D. Removing patients who miss their appointments from the practice's list of patients with diabetes

### Answer key
**Q25: A** — Correct: a population health report finds the patients who are due, outreach brings them in, and quality measures quantify that care process. [VERIFY: cms_quality_measures (definition)] Why not the others: B hides results from the structured fields a measure reads; C sends routine care outside the practice that is being measured; D changes the list instead of improving care.

<!-- TAG: d3b | OUTLINE: 3B19 | TEACH: ch08-ehr -->

## Computerized provider order entry (3B20) {#ch08-cpoe}

**Computerized provider (or physician) order entry (CPOE)** lets clinicians place medication, laboratory and imaging orders electronically and send them straight to the pharmacy, lab or radiology department. [VERIFY: healthit_understanding_certified_health_it (CPOE - Medications; Laboratory; Diagnostic Imaging)] Its main benefits:

- It removes errors from poor handwriting and from re-copying orders by hand. [VERIFY: healthit_understanding_certified_health_it (CPOE - Medications)]
- It runs **drug-drug and drug-allergy checks** while the order is entered and can flag dose, age and kidney-function problems, so a warning appears before a mistake reaches the patient. [VERIFY: healthit_understanding_certified_health_it (Drug-drug, Drug-allergy Interaction Checks)]
- Order details go into the patient's record and are ready for follow-up visits.

Who may enter orders depends on facility policy, state rules and payer program rules. When a medical assistant enters an order, it is one the provider has given, it goes into the correct patient's chart (two identifiers), and the provider authorizes it. A CPOE warning is never overridden by the assistant; it goes to the provider.

### Practice set: CPOE (Q26)

**Q26.** A medical assistant is entering a provider's medication order through CPOE when the system displays a drug-allergy warning for the patient. What should the medical assistant do?

A. Override the warning so the order reaches the pharmacy without delay
B. Change the order to a similar drug that does not trigger an allergy warning in the system
C. Stop and bring the warning to the provider before the order is completed
D. Cancel the order and tell the patient the medicine cannot be prescribed

### Answer key
**Q26: C** — Correct: CPOE checks drug-allergy interactions at the time of ordering so the prescriber can act on them, and the warning goes to the provider. [VERIFY: healthit_understanding_certified_health_it (Drug-drug, Drug-allergy Interaction Checks)] Why not the others: A ignores a safety check the assistant cannot clear; B makes a prescribing decision; D makes a clinical decision and tells the patient before the provider has decided.

<!-- TAG: d3b | OUTLINE: 3B20 | TEACH: ch08-cpoe -->

## Telehealth visits and screenings (3B21) {#ch08-telehealth}

**Telehealth** delivers care at a distance. A visit can be **synchronous** (a live video or phone call, or secure text messages answered in real time) or **asynchronous**, also called store and forward (messages, images or data sent and reviewed later). **Remote patient monitoring** sends readings such as blood pressure or blood sugar from devices at home to the practice. [VERIFY: hhs_telehealth_getting_started (Understanding telehealth technology options)]

**Which patients and problems fit.** MedlinePlus lists wellness visits, prescriptions, skin care, nutrition counseling, mental health counseling and some urgent problems such as sinus infections, urinary tract infections and common rashes among the care that can happen by telehealth. [VERIFY: medlineplus_telehealth (What types of care can I get using telehealth)] Medicare adds office visits, psychotherapy and consultations. [VERIFY: medicare_telehealth (services that generally occur in-person)] Telehealth is a poor fit when the provider needs to examine the patient in person or needs a lab test done in the office. [VERIFY: medlineplus_telehealth (problems with telehealth)] A patient describing emergency signs, such as crushing chest pain, stroke signs or severe trouble breathing, needs 911, not a scheduled video visit.

**Screening and preparing the patient.** Following the office's telehealth workflow, the medical assistant screens at scheduling whether the reason for the visit suits telehealth, whether the patient has a device, a connection and a private space, and whether the patient needs help such as a caregiver on the call or support for hearing or vision loss. Before the visit, staff send joining instructions, collect forms, and help the patient test the technology. An audio-only call is an option when video is not possible. [VERIFY: hhs_telehealth_getting_started (Synchronous care: audio only calls)] The patient's informed consent is obtained before the telehealth appointment, and the platform used must meet HIPAA requirements. [VERIFY: hhs_telehealth_getting_started (HIPAA safeguards; informed consent)]

**Modifications during the visit.** The medical assistant's virtual intake mirrors an in-person one with a few changes:

- **Verify identity** with two identifiers, just as in the office, and confirm the reason for the visit.
- **Know where the patient is.** Many practices' telehealth emergency plans have staff confirm the patient's current location and an emergency contact at the start of the visit, so help can be sent to the right place; follow your office's plan.
- **Collect intake data remotely**: symptoms, history, medication and allergy review, and readings the patient can take with home devices such as a blood pressure cuff or glucose meter. [VERIFY: hhs_telehealth_types (remote patient monitoring tools)]
- **Protect privacy**: you work from a private location, and the patient is asked to find a quiet, private place. [VERIFY: hhs_telehealth_getting_started (private locations)]
- **Document** that the visit took place by telehealth, following your office's documentation and billing rules.

### Practice set: telehealth (Q27-Q28)

**Q27.** A patient is scheduled for a first video visit with the provider next week. Under HHS telehealth guidance, what should be obtained from the patient before the appointment?

A. The patient's informed consent to receive care by telehealth
B. A referral to telehealth from a second, unrelated provider
C. A signed waiver of the patient's HIPAA privacy protections
D. Proof that the patient has a home blood pressure cuff

### Answer key
**Q27: A** — Correct: HHS advises providers to get the patient's informed consent before a telehealth appointment. [VERIFY: hhs_telehealth_getting_started (informed consent prior to a telehealth appointment)] Why not the others: B adds a referral that telehealth does not require; C is wrong because telehealth must keep HIPAA safeguards in place; D makes a home device a condition that most visit types do not need.

<!-- TAG: d3b | OUTLINE: 3B21 | TEACH: ch08-telehealth -->

**Q28.** Four patients call asking for a telehealth appointment today. Which request is the best fit for a telehealth visit?

A. A patient who has new crushing chest pain spreading to the left arm
B. A patient who needs a throat swab for a rapid in-office strep test
C. A patient with sudden weakness on one side of the face and slurred speech
D. A patient who wants the provider to look at a common rash on her arm

### Answer key
**Q28: D** — Correct: skin care and common rashes are among the problems MedlinePlus lists as suited to telehealth. [VERIFY: medlineplus_telehealth (What types of care can I get using telehealth)] Why not the others: A describes heart-attack warning signs that need 911; B needs a lab test done in the office; C describes stroke signs that need 911.

<!-- TAG: d3b | OUTLINE: 3B21 | TEACH: ch08-telehealth -->
