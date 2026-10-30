<!-- drafting-notes
Chapter 14, domain d5 (Administrative Assisting), test-plan tasks 5A-5V, knowledge k170-k192.
48 items, drafted 2026-10-28. Figure F10 (revenue cycle) is placed in the claims section;
the SVG is drawn by the figures agent (figures/src/f10-revenue-cycle.svg).
Coding rule (CONVENTIONS section 3): procedure codes are credited to the AMA at first use;
no CPT code number or descriptor is printed anywhere. Code-set structure is taught from
CMS, CDC/NCHS and the FY 2027 ICD-10-CM Official Guidelines only.
New refcache sources are listed in tools/refcache/_pending/14-administrative-assisting.json.
No fictional names: every item uses roles.
-->

# Chapter 14: Administrative Assisting: Scheduling, Insurance, Coding and Billing

Clinical skills keep a patient safe. Administrative skills keep the practice open. In many offices the medical assistant books the visit, checks the patient in, confirms the insurance, gathers the forms, routes the referral, checks that the codes match the note, sends the claim and follows the money until the account reaches zero. This chapter walks that path in the order a patient moves through it.

Two cautions run through the whole chapter. First, payer rules differ. Medicare, Medicaid and each private plan publish their own requirements, and your office's policies tell you which apply. Second, the MA prepares and checks; the provider decides. You never choose a diagnosis, and you never change what the provider documented to make a claim pay.

## Scheduling and types of appointments (5A, 5B) {#ch14-scheduling}

Most offices schedule in **practice management software**, the program that holds the appointment book, patient demographics, insurance details and billing. It often links to the electronic health record (EHR). Some small or rural offices still keep a paper appointment book, and nearly every office keeps paper files somewhere, such as archived charts in off-site or locked storage. Whichever system you use, the schedule is a legal record: you do not erase a missed visit or a cancellation, you mark it and document it in the patient's record.

**Visit types decide the time slot.** Before you book, find out why the patient is coming, because the reason sets the length of the visit and what the patient must bring.

- **New patient:** someone the practice has not seen before. Book a longer slot, and ask the patient to arrive early with a photo ID, the insurance card, a medication list and any outside records. Registration and history forms take time.
- **Established patient, follow-up or recheck:** usually a shorter slot, sized to the problem.
- **Annual wellness visit or physical:** a longer preventive slot. Ask whether any fasting labs should be drawn first.
- **Sports or school physical:** bring the school or league form, and a parent or guardian for a minor.
- **Specialty visit:** often needs a referral, prior records or imaging results before the patient is seen.
- **Telehealth or virtual visit:** the patient needs a device, a connection and a private place. See the last section of this chapter.
- **Procedure visit:** time for preparation, the procedure and recovery, plus any instructions the patient must follow ahead of time.

The provider's preferences also shape the schedule. One provider may want new patients only in the morning, or want procedures grouped on one afternoon. Follow the template the office has built.

**Scheduling methods.** Offices use several patterns, and many combine them.

- **Time-specified (stream) scheduling:** each patient gets a set time, one after another. Predictable, but one late patient delays everyone after.
- **Wave scheduling:** several patients are booked at the top of the hour and seen in the order they arrive. The provider is rarely idle.
- **Modified wave:** two or three patients at the start of the hour, then single patients spaced through the rest of it.
- **Clustering (grouping):** similar visits are booked together, such as all immunization visits in one block.
- **Double booking:** two patients in one slot. Use it only when the office allows it, for example to fit in a patient with an urgent problem.
- **Open hours:** patients come without appointments and are seen in order of arrival, with urgent cases first.

Leave **buffer time** for same-day sick visits and emergencies, and block time the provider is unavailable (meetings, hospital rounds). A **no-show** or late cancellation is noted in the schedule and in the patient's record, following office policy, because a pattern of missed visits can matter to the patient's care.

### Practice set: scheduling (Q1-Q4)

**Q1.** A woman calls to schedule her first visit with the practice. What should the medical assistant plan for when choosing the time slot?

A. A longer appointment, with a request to arrive early to complete registration forms
B. The shortest slot of the day, because new patients have no history to review
C. A double-booked slot, so the provider can see her during another patient's visit
D. A telehealth slot, because first visits must be completed virtually

### Answer key
**Q1: A** — Correct: a new patient needs extra time for registration, a full history and a first exam, so the MA books a longer slot and asks the patient to arrive early with ID, insurance card and medication list. Why not the others: B gets it backward, since a new patient's history takes the most time to gather; C uses double booking, a pattern reserved for fitting in urgent problems when policy allows; D invents a rule, since first visits can be in person.

<!-- TAG: d5 | OUTLINE: 5A | TEACH: ch14-scheduling -->

**Q2.** An office books three patients at 9:00, then one patient each at 9:20 and 9:40. Which scheduling method is this?

A. Clustering
B. Modified wave
C. Open hours
D. Time-specified scheduling

### Answer key
**Q2: B** — Correct: modified wave scheduling books a small group at the start of the hour and then single patients for the remainder of it. Why not the others: A groups similar types of visits together, which the scenario does not describe; C sees walk-in patients without appointments; D gives every patient a separate set time and never books three together.

<!-- TAG: d5 | OUTLINE: 5A | TEACH: ch14-scheduling -->

**Q3.** A parent calls to book a physical so her 15-year-old can join the school soccer team. What should the medical assistant ask the parent to bring?

A. A referral from the school nurse
B. A signed advance directive
C. The school or league form that the provider must complete
D. A prior authorization form issued by the soccer league's insurance office

### Answer key
**Q3: C** — Correct: a sports or school physical usually ends with the provider completing the school's or league's form, so the family brings it to the visit, and a parent or guardian comes with a minor. Why not the others: A confuses this with a specialist referral, which a routine physical does not need; B is an end-of-life planning document unrelated to a sports physical; D is an insurer's approval, and a sports league issues no such thing.

<!-- TAG: d5 | OUTLINE: 5B | TEACH: ch14-scheduling -->

**Q4.** An established patient asks for an appointment to have a mole removed in the office. What should the medical assistant do before choosing a slot?

A. Book the next 10-minute recheck slot
B. Book it as a telehealth visit
C. Tell the patient to go to an emergency department, where moles are removed the same day
D. Check the procedure template and the time the visit will need

### Answer key
**Q4: D** — Correct: a procedure visit needs time for preparation, the procedure and recovery, and many providers keep procedures in set blocks, so the MA checks the template first. Why not the others: A sizes the visit like a brief recheck, leaving no time for the procedure; B cannot work, because removing a mole requires the patient to be in the office; C sends a non-urgent, scheduled procedure to emergency care.

<!-- TAG: d5 | OUTLINE: 5B | TEACH: ch14-scheduling -->

## Urgency screening, follow-up calls and confirmations (5C, 5Q) {#ch14-urgency-calls}

When a patient calls for an appointment, a few questions sort the call by urgency. Most offices give the MA a written **telephone screening protocol** approved by the providers. The protocol, not your own judgment, decides what counts as an emergency, what needs a same-day visit and what can wait. You gather facts and follow the script. You do not diagnose.

A common way to sort calls:

1. **Emergency now:** symptoms such as chest pain or pressure, trouble breathing, signs of a stroke, heavy bleeding, or a person who cannot be woken. Tell the caller to hang up and call 911 (or stay on the line while a coworker calls), then tell the provider. Do not book an appointment instead.
2. **Urgent, same day:** problems the protocol lists for prompt care, such as a high fever in a young child or a new, worsening symptom. Fit the patient in today, or pass the call straight to the nurse or provider.
3. **Routine:** follow-ups, refills, physicals and stable problems. Book the next suitable slot.

If you are unsure where a call belongs, treat it as the more urgent level and get the provider or nurse involved. Document every screening call: the date and time, what the caller reported, the advice given from the protocol and who you notified.

**Follow-up calls** close the loop. The MA may call to remind a patient of an appointment, to confirm a referral was kept, to reschedule a missed visit or to pass on a message the provider approved. Confirm you are speaking with the patient (or an authorized person) before you share anything, leave only a minimal message on voicemail (your name, the office and a call-back number), and document each attempt and its outcome.

**Appointment confirmations** go out a day or two ahead by phone, text or portal, using the methods the patient agreed to. Confirmations cut no-shows and give the office a chance to fill a canceled slot.

### Practice set: urgency and calls (Q5-Q8)

**Q5.** A caller says her husband suddenly cannot raise his right arm and his speech is slurred. What should the medical assistant do first?

A. Offer the first appointment tomorrow morning
B. Take a message for the provider to return the call after clinic hours
C. Tell her to call 911 now, and then alert the provider
D. Book a same-day appointment for this afternoon

### Answer key
**Q5: C** — Correct: sudden one-sided weakness and slurred speech are emergency stroke signs on telephone protocols, so the caller is told to call 911 at once, and the provider is then informed. Why not the others: A delays emergency care by a day; B delays it for hours and leaves the decision for later; D still asks the patient to travel to an office instead of getting emergency help.

<!-- TAG: d5 | OUTLINE: 5C | TEACH: ch14-urgency-calls -->

**Q6.** A medical assistant cannot tell from the screening protocol whether a caller's symptoms need a same-day visit. What is the best action?

A. Book a routine visit next week and ask the patient to call back if things get worse
B. Route the call to the nurse or provider now, treating it as the more urgent level
C. Tell the patient what the problem most likely is
D. Ask the patient to look up the symptoms online and decide

### Answer key
**Q6: B** — Correct: when a call does not fit the protocol clearly, the MA treats it as the more urgent level and involves the nurse or provider, rather than deciding alone. Why not the others: A assumes the call is routine and could delay needed care; C is diagnosing, which is outside the MA's role; D shifts a clinical decision onto the patient.

<!-- TAG: d5 | OUTLINE: 5C | TEACH: ch14-urgency-calls -->

**Q7.** A medical assistant calls a patient to reschedule a missed visit and reaches voicemail. What should the message contain?

A. The medical assistant's name, the office name and a number to call back
B. The reason for the visit and the test results to be discussed
C. The patient's date of birth so the patient knows the call is real
D. Nothing, because no voicemail may ever be left for a patient

### Answer key
**Q7: A** — Correct: a voicemail is kept to the minimum needed for a call back (who is calling, from where and how to return the call), and the MA notes the attempt in the record. Why not the others: B puts health details on a recording anyone in the home might hear; C exposes an identifier that has no purpose in a voicemail; D is too strict, since a minimal message is a reasonable step.

<!-- TAG: d5 | OUTLINE: 5Q | TEACH: ch14-urgency-calls -->

**Q8.** What is the main reason an office calls or texts patients a day or two before their appointments?

A. To reduce no-shows and allow canceled slots to be refilled
B. To collect the copayment over the phone
C. To complete the patient's medical history before the visit
D. To give the patient lab results ahead of the visit

### Answer key
**Q8: A** — Correct: confirmations remind patients of their visits, which cuts no-shows and gives the office time to offer a freed slot to someone else. Why not the others: B is collected at check-in or check-out, not as the purpose of a reminder; C is part of intake at the visit; D shares results, which the provider releases through approved channels.

<!-- TAG: d5 | OUTLINE: 5Q | TEACH: ch14-urgency-calls -->

## Check-in, check-out and patient flow (5D, 5F) {#ch14-check-in-out}

**Check-in** confirms who the patient is and that the account is ready to bill.

1. Greet the patient and confirm identity with at least two identifiers, such as full name and date of birth, as The Joint Commission's patient-identification goal and your office's policy call for. [VERIFY: joint-commission-2026-hospital-npg (patient identification)] Compare them to the record and to a photo ID.
2. Scan or copy the front and back of the insurance card, and confirm that address, phone, emergency contact and insurance details are current.
3. Gather the papers the patient must read and sign. Common ones are the acknowledgment of the office's privacy notice, the financial policy, consent to treat, the **assignment of benefits** (the patient lets the insurer pay the provider directly) and any release-of-information authorization.
4. Collect the copayment if the office collects at check-in, and give a receipt.
5. Mark the patient as arrived so the clinical team knows the patient is waiting.

Watch privacy at the front desk. A sign-in sheet may be used if it asks only for what is needed, such as a name and arrival time, and never for the reason for the visit. Speak quietly when you confirm details.

**Patient flow** is the path a patient takes from arrival to departure. Electronic tracking boards or paper **flow sheets** show who has arrived, who is roomed, who is waiting for the provider and who is ready to leave. The MA watches the board, keeps patients moving, and tells waiting patients about delays.

The **superbill**, also called an **encounter form** or charge ticket, lists the services the office commonly provides and the diagnoses it commonly sees, with a place to mark what was done and to note the follow-up. In an EHR the same thing happens electronically when the provider closes the note. Before check-out, the MA makes sure every service performed is captured and that each one is linked to a documented diagnosis. A service left off the encounter form is a charge the office never bills.

**Check-out** collects any amount due, books the follow-up the provider ordered, gives the patient printed instructions or referral details, and confirms the patient knows how to reach the office.

### Practice set: check-in and flow (Q9-Q12)

**Q9.** At check-in, how should the medical assistant confirm the identity of an arriving patient?

A. Ask, "Are you here for your 10:30 appointment?"
B. Read the patient's name and diagnosis aloud from the schedule and wait for the patient to nod
C. Have the patient state two identifiers and check them against the record and a photo ID
D. Check only the insurance card, because it already carries the member's full name and ID number

### Answer key
**Q9: C** — Correct: identity is confirmed with at least two identifiers that the patient states, checked against the record and a photo ID. Why not the others: A invites a yes from the wrong person; B announces health information and lets the patient confirm passively; D uses a single document, and an insurance card does not prove who is holding it.

<!-- TAG: d5 | OUTLINE: 5F | TEACH: ch14-check-in-out -->

**Q10.** A patient asks why she must sign an assignment of benefits form. What does the form do?

A. It lets the office share her records with any provider she sees
B. It authorizes her insurer to send payments for covered care directly to the provider
C. It names someone to make medical decisions if she cannot
D. It confirms she has read the office's privacy notice

### Answer key
**Q10: B** — Correct: an assignment of benefits tells the insurer to send the payment for covered services straight to the provider instead of to the patient. Why not the others: A describes a release-of-information authorization; C describes a health care power of attorney; D describes the privacy-notice acknowledgment.

<!-- TAG: d5 | OUTLINE: 5F | TEACH: ch14-check-in-out -->

**Q11.** A provider gave a patient an injection, but the injection was not marked on the encounter form. What happens if the medical assistant does not catch this before check-out?

A. The insurer notices the missing service and adds it to the claim automatically
B. The service is never billed and the office loses that payment
C. The patient's copayment covers the injection
D. The claim is denied for a missing signature

### Answer key
**Q11: B** — Correct: the encounter form is how services reach billing, so a service left off it is never charged, which is why the MA checks that every service performed is captured. Why not the others: A has the insurer guessing at services, which payers do not do; C treats a copayment as payment for every service, when it covers only the cost-sharing for a visit; D names a different error, since the form's problem is a missing service, not a signature.

<!-- TAG: d5 | OUTLINE: 5D | TEACH: ch14-check-in-out -->

**Q12.** The office's electronic tracking board shows a patient has been roomed for 40 minutes with no provider visit. What should the medical assistant do?

A. Move the patient back to the waiting room
B. Mark the patient as checked out
C. Tell the provider or charge staff, and update the patient about the delay
D. Begin the provider's physical examination so the patient does not have to wait any longer

### Answer key
**Q12: C** — Correct: watching the flow board lets the MA spot a stalled patient, alert the team and keep the patient informed. Why not the others: A sends a roomed patient backward and adds to the delay; B closes a visit that has not happened; D is outside the MA's scope, because the examination is the provider's.

<!-- TAG: d5 | OUTLINE: 5D | TEACH: ch14-check-in-out -->

## Insurance basics and verifying eligibility (5E) {#ch14-insurance}

**Who pays.** Most patients have one or more of these:

- **Private (commercial) insurance**, often through an employer.
- **Medicare**, the federal program mainly for older adults and some younger people with disabilities. **Original Medicare** is the traditional fee-for-service program. Medicare Advantage plans are private plans approved by Medicare.
- **Medicaid**, the federal-state program for people with low income. Rules differ by state.
- **TRICARE** for military families, **workers' compensation** for work injuries, and liability coverage after an accident.

**Plan types.** A **health maintenance organization (HMO)** usually pays only for care from its own network, except in an emergency, and many HMOs require the primary care provider's referral before a specialist visit. [VERIFY: healthcaregov_glossary_health_maintenance_organization_hmo (definition); healthcaregov_glossary_referral (definition)] A **preferred provider organization (PPO)** has a network too, but members may go outside it and pay more. [VERIFY: healthcaregov_glossary_preferred_provider_organization_ppo (definition)]

**Cost-sharing terms.** These come up on almost every patient account.

| Term | What the patient pays |
|---|---|
| Premium | The regular charge to keep the coverage, usually monthly, whether or not care is used |
| Deductible | The amount the patient pays for covered care each year before the plan begins paying |
| Copayment | A set dollar amount per covered service, such as a flat fee for an office visit |
| Coinsurance | A percentage of the allowed amount, paid after the deductible is met |
| Out-of-pocket maximum | The most the patient pays for covered care in a plan year, after which the plan pays the full covered cost |

[VERIFY: healthcaregov_glossary_premium (definition); healthcaregov_glossary_deductible (definition); healthcaregov_glossary_co_payment (definition); healthcaregov_glossary_co_insurance (definition); healthcaregov_glossary_out_of_pocket_maximum_limit (definition)]

The **allowed amount**, sometimes called the negotiated rate, is the ceiling a plan sets on its payment for a covered service. [VERIFY: healthcaregov_glossary_allowed_amount (definition)] Coinsurance is figured on the allowed amount, not on the office's full charge. **Balance billing** means billing the patient for the gap between the office's charge and the allowed amount, and a provider in the plan's network may not do this for covered services. [VERIFY: healthcaregov_glossary_balance_billing (definition)] Drug plans keep a **formulary**, the list of drugs they cover, often sorted into cost tiers. [VERIFY: healthcaregov_glossary_formulary (definition)]

**Medical necessity.** Payers cover services that a condition requires for diagnosis or treatment, provided the care is in line with accepted medical practice. [VERIFY: healthcaregov_glossary_medically_necessary (definition)] The diagnosis code on a claim is what shows the payer why each service was necessary.

**More than one plan.** When two plans could pay, **coordination of benefits** decides which pays first (primary) and which pays second (secondary). [VERIFY: healthcaregov_glossary_coordination_of_benefits (definition)] Medicare has its own Medicare Secondary Payer rules for when another plan must pay before Medicare. [VERIFY: cms_cob_overview (paragraph 1)] Ask every patient at every visit whether the coverage has changed, and record each plan in the right order.

**Verifying eligibility** happens before the visit whenever possible: through the payer's web portal, an electronic eligibility check in the practice management software, or a phone call. Confirm that the coverage is active on the date of service, the copay or coinsurance, how much of the deductible remains, whether the provider is in network, and whether the service needs a referral or prior authorization. Document what you found, the date and the reference number if one is given.

**Patients without enough coverage.** Many offices offer payment plans. Federally funded health centers must offer a **sliding fee discount schedule** based on income and family size: patients with income at or below the federal poverty guidelines get a full discount (a nominal fee may still be charged), and patients with income above twice those guidelines get no discount. [VERIFY: ecfr_42cfr51c_303 (f)] Other offices may use their own sliding scales or charity-care programs, and the MA can point patients to Medicaid or other assistance programs. Follow your office's financial policy and ask for the proof of income it requires.

### Practice set: insurance and eligibility (Q13-Q16)

**Q13.** A patient's plan has a $1,500 deductible, and she has paid $400 toward it this year. Which statement describes her deductible?

A. The plan pays all covered costs from now on
B. She owes a fixed copayment for every covered service until the deductible amount is met
C. Her deductible is satisfied because she has paid more than her premium
D. She pays $1,100 more in covered costs before the plan begins sharing costs

### Answer key
**Q13: D** — Correct: until the deductible is met, the patient carries covered costs alone, so she still owes 1,500 - 400 = 1,100 dollars of covered costs first. [VERIFY: healthcaregov_glossary_deductible (definition)] Why not the others: A describes reaching the out-of-pocket maximum, not part of a deductible; B confuses a copayment with the deductible; C mixes up the premium with the deductible, which are separate costs.

<!-- TAG: d5 | OUTLINE: 5E | TEACH: ch14-insurance -->

**Q14.** A patient has met her deductible. The plan allows $200 for the visit and her plan sets a 20% coinsurance rate. What is her share?

A. $20
B. $40
C. $60
D. $80

### Answer key
**Q14: B** — Correct: coinsurance is a percentage of the allowed amount once the deductible is met, so 200 x 0.2 = 40 dollars. [VERIFY: healthcaregov_glossary_co_insurance (worked example)] Why not the others: A takes 10% instead of 20%; C takes 30% instead of 20%; D doubles the correct share, as if the rate were 40%.

<!-- TAG: d5 | OUTLINE: 5E | TEACH: ch14-insurance -->

**Q15.** A patient's HMO card lists a primary care provider at another practice. He asks to book a visit with the cardiologist in your office. What should the medical assistant check first?

A. Whether he has a living will and a health care power of attorney on file
B. Whether his plan requires a referral before a specialist visit
C. Whether he has met his out-of-pocket maximum
D. Whether he would prefer a morning or an afternoon appointment with the cardiologist

### Answer key
**Q15: B** — Correct: many HMOs pay for specialist care only when the primary care provider has referred the patient first, so the MA confirms the referral requirement before booking. [VERIFY: healthcaregov_glossary_referral (definition); healthcaregov_glossary_health_maintenance_organization_hmo (definition)] Why not the others: A is an advance directive question with no effect on whether the plan pays; C affects cost-sharing, not whether the visit is covered at all; D is a scheduling preference that matters only after coverage is settled.

<!-- TAG: d5 | OUTLINE: 5E | TEACH: ch14-insurance -->

**Q16.** A patient who has no insurance asks a federally funded health center about lower fees. On what is the center's sliding fee discount based?

A. The patient's age and the diagnosis being treated at the visit
B. The patient's credit score
C. The number of visits the patient expects to make over the next twelve months
D. The patient's household income and family size

### Answer key
**Q16: D** — Correct: a health center's discount schedule is set by the patient's ability to pay, measured as household income against the federal poverty guidelines, with a full discount at or below them and none above twice them. [VERIFY: ecfr_42cfr51c_303 (f)] Why not the others: A ties the discount to medical facts that do not measure ability to pay; B uses a lending measure that the discount schedule does not consider; C ties the discount to visit volume rather than income.

<!-- TAG: d5 | OUTLINE: 5E | TEACH: ch14-insurance -->

## Prior authorizations and referrals (5H, 5P) {#ch14-authorizations-referrals}

**Prior authorization** (also called preauthorization, precertification or prior approval) is the payer's decision, made before the service, that a service, procedure, drug or piece of equipment is medically necessary. [VERIFY: healthcaregov_glossary_preauthorization (definition)] Plans commonly require it for advanced imaging such as MRI and CT, outpatient surgery, some specialty drugs, durable medical equipment and some therapies. Emergency care is not held up for it. Even an approval does not promise that the plan will pay; the claim must still meet the plan's other rules. [VERIFY: healthcaregov_glossary_preauthorization (definition)]

The MA's usual steps:

1. Check the payer's list or portal to see whether the ordered service needs authorization.
2. Gather what the payer asks for: patient and insurance details, the ordering provider, the diagnosis and procedure codes, the planned date and place of service, and clinical notes supporting the need.
3. Submit the request through the portal, by fax or by phone.
4. Record the authorization number, the approved service and quantity, and the dates it is valid, and give them to the facility doing the service.
5. Follow up on pending requests. If the request is denied, tell the provider, who may ask for a peer-to-peer review or an appeal, and tell the patient before the service, not after.

For prescriptions, the pharmacy or the plan's drug list will flag drugs that need prior authorization. The MA gathers the information and sends the request, and the provider supplies the clinical reasons.

**Referrals** send a patient to another provider: a specialist, physical therapy, a dietitian, behavioral health or home health. Most are now sent **electronically**, through the EHR or a referral portal. A complete referral includes the patient's demographics and insurance, the reason for the referral and the question the provider wants answered, the urgency, pertinent records (recent notes, test results, medication list) and the referring provider's contact details. Share only the information the receiving provider needs.

After sending a referral, the MA tracks it. Confirm the receiving office got it and scheduled the patient, help the patient with the appointment if needed, and make sure the consultation report comes back and reaches the referring provider. An open referral that no one follows up is a gap in care.

### Practice set: authorizations and referrals (Q17-Q20)

**Q17.** A provider orders an outpatient MRI. The patient's plan lists MRI as a service that needs precertification. When should the medical assistant obtain it?

A. After the MRI is done, at the time the claim is sent to the plan
B. Only if the patient asks for it
C. After the plan denies the claim
D. Before the MRI is performed, as part of scheduling it

### Answer key
**Q17: D** — Correct: precertification is the plan's approval decided before the service, so the MA requests it while arranging the MRI and records the approval number. [VERIFY: healthcaregov_glossary_preauthorization (definition)] Why not the others: A seeks approval after the service, when the plan may already refuse to pay; B leaves a payer requirement up to the patient; C waits for the denial that the authorization was meant to prevent.

<!-- TAG: d5 | OUTLINE: 5H | TEACH: ch14-authorizations-referrals -->

**Q18.** A patient's surgery was preauthorized. She asks whether that means her plan will definitely pay for it. What is the best answer?

A. Yes, an approved authorization guarantees the plan will pay the full charge
B. Yes, as long as she pays her premium
C. No, the claim must still meet the plan's other rules
D. No, authorizations matter only for prescriptions

### Answer key
**Q18: C** — Correct: prior authorization confirms medical necessity but is not a promise to pay, because the claim must still meet the plan's other conditions. [VERIFY: healthcaregov_glossary_preauthorization (definition)] Why not the others: A overstates what an authorization does; B adds a condition but keeps the false promise of payment; D wrongly limits authorizations to drugs, when procedures and imaging often need them.

<!-- TAG: d5 | OUTLINE: 5H | TEACH: ch14-authorizations-referrals -->

**Q19.** A medical assistant is preparing an electronic referral to a dermatologist. Which item is essential to include?

A. The patient's complete billing and payment history at the practice
B. The patient's notes from every visit in the past 10 years
C. The referring provider's personal cell phone number
D. The reason for the referral and the question to be answered

### Answer key
**Q19: D** — Correct: the receiving provider needs to know why the patient is being sent and what is being asked, along with demographics, insurance, urgency and pertinent records. Why not the others: A shares financial details the specialist does not need; B sends far more than the minimum the specialist needs; C replaces the office contact line with a private number.

<!-- TAG: d5 | OUTLINE: 5P | TEACH: ch14-authorizations-referrals -->

**Q20.** Three weeks after a referral to physical therapy, no report has come back. What should the medical assistant do?

A. Close the referral, since the patient must have decided not to go to therapy
B. Send the same referral again without checking
C. Wait until the patient's next annual visit to ask
D. Contact the therapy office and the patient to see if the visit happened

### Answer key
**Q20: D** — Correct: tracking a referral means confirming the patient was seen and that the report reaches the referring provider, so the MA follows up with both parties. Why not the others: A assumes the outcome and leaves a gap in care; B duplicates the referral without learning what went wrong; C leaves the gap open for months.

<!-- TAG: d5 | OUTLINE: 5P | TEACH: ch14-authorizations-referrals -->

## Diagnosis and procedure codes (5G, 5I) {#ch14-coding}

Every claim answers two questions: **why** the patient was seen and **what** was done. Diagnosis codes answer the first, procedure codes the second. Under HIPAA, standard code sets are required for electronic claims, and ICD-10 applies to every HIPAA-covered party, not only offices that bill Medicare or Medicaid. [VERIFY: cms_icd10 (ICD-10 transition paragraph)] The MA does not pick diagnoses. Depending on the office, the MA may enter codes the provider selected, check that the codes match the documentation, or flag a mismatch for the provider or the coder.

**ICD-10-CM: diagnosis codes.** ICD-10-CM codes diseases, conditions, symptoms and other reasons for a visit. Its U.S. version is kept up to date by the CDC (through its health statistics center, NCHS). [VERIFY: cdc_nchs_icd10cm (Introduction)] It is updated every year: the annual code files take effect October 1, and smaller mid-year updates can take effect April 1, so use the code set in force on the date of service. [VERIFY: cms_icd10 (2027 ICD-10-CM files, 2026 April 1 files)] Its structure, from the Official Guidelines:

- Two main parts: the **Alphabetic Index**, a list of terms leading to codes, and the **Tabular List**, the codes in chapters by body system or condition. [VERIFY: cms_icd10cm_guidelines_fy2027 (I.A.1)]
- Look the term up in the Index, then always confirm the code in the Tabular List. The Index does not always give the full code. [VERIFY: cms_icd10cm_guidelines_fy2027 (I.B.1)]
- A code has 3 to 7 characters. All categories have 3 characters, and characters may be letters or numbers. [VERIFY: cms_icd10cm_guidelines_fy2027 (I.A.2)]
- Report a code at its full number of characters. A 3-character code is used only when the category has no further subdivision, and a code missing a required character is invalid. [VERIFY: cms_icd10cm_guidelines_fy2027 (I.B.2)]
- Some categories need a **7th character**. When a code is shorter than 6 characters but needs a 7th, the placeholder **X** fills the empty places. [VERIFY: cms_icd10cm_guidelines_fy2027 (I.A.4, I.A.5)]
- Choose the most specific code that the provider's documentation backs up. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.F.3)]

Outpatient rules that come up often (Section IV of the Guidelines):

- **List first** the diagnosis, condition or problem chiefly responsible for the visit, then the coexisting conditions that affect care. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.G)]
- **Uncertain diagnoses are not coded** in the office. If the provider writes "probable," "suspected," "rule out" or "working diagnosis," code the signs, symptoms or test results instead. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.H)] (Hospital inpatient coding differs, which is why this rule surprises people.)
- **Symptom codes** are acceptable when the provider has not confirmed a diagnosis. Many are in the chapter running from R00 to R99. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.D)]
- **Z codes** (Z00-Z99) cover visits for reasons other than illness or injury, such as screenings and routine exams. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.E)]
- **Chronic conditions** under continuing treatment can be reported at every visit where they receive care. Conditions treated in the past that no longer exist are not coded as current. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.I, IV.J)]

**Procedure codes.** The **Healthcare Common Procedure Coding System (HCPCS)** has two levels. [VERIFY: cms_hcpcs_overview (paragraph 1)]

- **Level I** is **Current Procedural Terminology (CPT®) codes, maintained by the American Medical Association**. CPT codes are 5-digit numeric codes for the services and procedures physicians and other clinicians perform, such as office visits, injections, lab tests and minor surgery. The AMA updates them every year. [VERIFY: cms_hcpcs_overview (HCPCS Level I)] The code descriptors are the AMA's copyrighted text, so offices use the current licensed code book or software. This book does not reproduce them.
- **Level II** codes cover supplies, products and services that CPT codes do not, such as ambulance services, durable medical equipment and some drugs. Each is one letter followed by 4 digits, and CMS maintains them. [VERIFY: cms_hcpcs_overview (HCPCS Level II)]
- **Modifiers** are short add-ons to a procedure code that tell the payer something changed about the service, such as which side of the body or that a service was distinct from another one that day. The provider's documentation must support any modifier.

**Linking.** On the claim, each procedure is linked to the diagnosis that justifies it. A test linked to a diagnosis that does not explain the need for it looks medically unnecessary and will often be denied. When the codes do not match the note, the MA asks the provider or coder. The MA never changes a diagnosis to get a claim paid. That is fraud.

### Practice set: coding (Q21-Q24)

**Q21.** A medical assistant has looked up a condition in the ICD-10-CM Alphabetic Index and found a code beside it. What comes next?

A. Report the code exactly as the Index shows it
B. Ask the patient which code applies
C. Confirm the full code in the Tabular List before using it
D. Shorten the code to 3 characters so that it fits the claim form field

### Answer key
**Q21: C** — Correct: the Official Guidelines require checking every Index entry in the Tabular List, because the Index does not always give the full code, including any required 7th character. [VERIFY: cms_icd10cm_guidelines_fy2027 (I.B.1)] Why not the others: A skips the Tabular check the Guidelines require; B hands a coding decision to the patient; D makes the code invalid when the category is subdivided.

<!-- TAG: d5 | OUTLINE: 5G | TEACH: ch14-coding -->

**Q22.** After an office visit, the provider documents "cough and fever, rule out pneumonia" and orders a chest x-ray. How is the diagnosis coded for this outpatient visit?

A. Code the cough and fever
B. Code pneumonia, because the provider suspects it
C. Code pneumonia and add a note that it is unconfirmed
D. Leave the diagnosis blank until the x-ray is read

### Answer key
**Q22: A** — Correct: outpatient rules say not to code a diagnosis documented as "rule out" or "suspected" and to code the signs and symptoms instead. [VERIFY: cms_icd10cm_guidelines_fy2027 (IV.H)] Why not the others: B codes an uncertain diagnosis, which the outpatient rules forbid; C still reports the unconfirmed condition as a diagnosis; D leaves a claim without a reason for the visit, when symptom codes are available.

<!-- TAG: d5 | OUTLINE: 5G | TEACH: ch14-coding -->

**Q23.** Which statement about the two levels of HCPCS is accurate?

A. Level I is the AMA's CPT code set, and Level II is maintained by CMS
B. Level I lists diagnosis codes, and Level II lists the procedure codes that go with them
C. Both levels are maintained and updated each year by the CDC's health statistics center
D. Level II codes are 5 numeric digits, and Level I codes start with a letter

### Answer key
**Q23: A** — Correct: HCPCS Level I is made up of CPT codes from the AMA, while Level II covers supplies, equipment and services outside CPT and is maintained by CMS. [VERIFY: cms_hcpcs_overview (HCPCS Level I, HCPCS Level II)] Why not the others: B puts diagnoses in HCPCS, when diagnoses use ICD-10-CM; C names the CDC, which maintains ICD-10-CM, not either HCPCS level; D swaps the formats, since CPT codes are 5 numbers and Level II codes are one letter plus 4 digits.

<!-- TAG: d5 | OUTLINE: 5G | TEACH: ch14-coding -->

**Q24.** While preparing a claim, a medical assistant sees a urine culture linked to a diagnosis of ankle sprain. The note documents painful urination. What should the medical assistant do?

A. Delete the urine culture from the claim
B. Ask the provider or coder to correct the diagnosis link
C. Send the claim as it is, because the payer will correct the link itself
D. Change the sprain to a urinary infection diagnosis

### Answer key
**Q24: B** — Correct: each procedure must link to the diagnosis that explains why it was done, and when the link is wrong the MA flags it for the provider or coder. Why not the others: A drops a service that was performed; C sends a claim likely to be denied as not medically necessary; D invents a diagnosis the provider never made.

<!-- TAG: d5 | OUTLINE: 5I | TEACH: ch14-coding -->

## Claims and billing (5I, 5L) {#ch14-claims}

Figure F10 shows the **revenue cycle**, the loop from the first phone call to a zero balance. Each step sets up the next. A wrong insurance number at registration or a missing authorization shows up weeks later as a denied claim.

![Figure F10. The revenue cycle: scheduling, registration and eligibility, the encounter and coding, the claim, adjudication and the explanation of benefits, the patient statement, and payment posting and collections.](../figures/src/f10-revenue-cycle.svg "Figure F10"){width=6.5in}

*Figure: original illustration by the author.*

**The claim.** A claim is a request for payment sent to the insurer for covered services. [VERIFY: healthcaregov_glossary_claim (definition)] A provider's office sends professional claims electronically in the HIPAA standard format, or on the paper CMS-1500 form when the payer accepts paper. [VERIFY: cms_cms1500_claim_form (title, HIPAA claim standard)] A claim carries:

- patient and insured demographics, the insurance ID and group numbers, and the patient's relationship to the insured
- dates of service and place of service
- the diagnosis codes, the procedure codes with any modifiers, units and charges, and the link from each procedure to its diagnosis
- the referral or authorization number, if one was needed
- the rendering and billing provider and their identifiers
- signature-on-file and assignment-of-benefits indicators

Many offices send claims through a **clearinghouse**, a business that converts claim data between nonstandard and standard formats and passes claims to payers. [VERIFY: ecfr_45cfr160_103 (health care clearinghouse)] Its edits catch missing or invalid data before the payer sees it. A **clean claim** has no errors and can be processed on the first pass. Before sending, scrub each claim: correct patient spelling and date of birth, active coverage, valid and complete codes, procedures linked to diagnoses, and authorization numbers present.

**Timely filing.** Every payer sets a deadline. For Medicare, the general limit is 1 calendar year (12 months) from the date of service, counted to the close of that period. [VERIFY: ecfr_42cfr424_44 (a)(1)] Private plans set their own limits in their contracts. A late claim can be refused even if the service was covered, and the office usually cannot then bill the patient for it.

**Third-party billing.** Bill the primary plan first. When it pays, bill the secondary plan with the primary payer's payment details attached. Workers' compensation and liability claims go to the responsible carrier, with the claim number and date of injury.

**Billing the patient.** After the insurer pays, the patient owes what the plan assigns to the patient: the deductible, copay or coinsurance, plus non-covered services the patient agreed in writing to pay. The patient **statement** shows the date of service, the service, the charge, what insurance paid, any adjustments and the balance due. Send statements on a regular cycle, and explain balances in plain words when patients call.

### Practice set: claims and billing (Q25-Q28)

**Q25.** A Medicare patient was seen in the office on March 3. Under the Medicare time limit, how long does the office generally have to file the claim?

A. 3 months after the date of service
B. 6 months after the date of service
C. 9 months after the date of service
D. 12 months after the date of service

### Answer key
**Q25: D** — Correct: Medicare's general filing limit closes 12 months (1 calendar year) from the date of service. [VERIFY: ecfr_42cfr424_44 (a)(1)] Why not the others: A allows only a quarter of the Medicare limit; B allows half of it and may be confused with shorter private-plan contract limits; C still falls 3 months short of the limit.

<!-- TAG: d5 | OUTLINE: 5I | TEACH: ch14-claims -->

**Q26.** What does a clearinghouse do for a medical office?

A. It decides whether each service on the claim was medically necessary
B. It pays claims to the office on behalf of the patient's insurance company
C. It edits claims and converts them to the standard format for payers
D. It assigns diagnosis codes from the provider's notes

### Answer key
**Q26: C** — Correct: a clearinghouse turns claim data from nonstandard into standard format, checks it for errors, and forwards it to the payer. [VERIFY: ecfr_45cfr160_103 (health care clearinghouse)] Why not the others: A is the payer's decision, not the clearinghouse's; B confuses the clearinghouse with the insurer, which sends payment; D is coding, done from documentation by the provider and coding staff.

<!-- TAG: d5 | OUTLINE: 5I | TEACH: ch14-claims -->

**Q27.** A patient has two health plans. The primary plan has paid its share of a claim. What should the medical assistant do next?

A. Bill the secondary plan, attaching the primary plan's payment details
B. Bill the patient for the whole remaining balance on the account right away
C. Write off the remaining balance
D. Send the claim to the primary plan again

### Answer key
**Q27: A** — Correct: under coordination of benefits the secondary plan is billed after the primary pays, using the primary payer's payment record. [VERIFY: healthcaregov_glossary_coordination_of_benefits (definition)] Why not the others: B bills the patient before the secondary plan has paid its share; C gives away money the secondary plan may owe; D resubmits a claim the primary plan already processed.

<!-- TAG: d5 | OUTLINE: 5L | TEACH: ch14-claims -->

**Q28.** Which information should appear on a patient's statement?

A. The patient's diagnosis codes along with a copy of the provider's visit notes
B. A list of every other patient seen that day
C. Only the total amount due
D. The service, charge, insurance payments, adjustments and balance due

### Answer key
**Q28: D** — Correct: a statement shows how the balance was reached, from the charge through the insurer's payment and any adjustments to what the patient owes. Why not the others: A puts clinical detail on a billing document, where it is not needed; B discloses other patients' information; C gives the patient no way to understand or check the balance.

<!-- TAG: d5 | OUTLINE: 5L | TEACH: ch14-claims -->

## Government and payer documentation requirements (5J) {#ch14-abn-regulations}

**Documentation supports the claim.** Every service billed must be documented in the record, signed by the provider and dated. If it is not documented, payers treat it as not done. Corrections follow office policy for amending records: the original entry stays readable, and the change is dated and attributed. Offices audit their own charts and claims, comparing a sample of claims with the notes, and the reviewer signs off on each audit. The MA's part is to keep the record complete and to flag gaps.

**The Advance Beneficiary Notice of Noncoverage (ABN)** is form CMS-R-131. Providers give it to patients in Original Medicare (fee-for-service) when they expect Medicare to deny payment for a service. It shifts the possible financial responsibility to the patient. [VERIFY: cms_abn (paragraph 1)] To be valid, the notice is given before the service, is in writing, names the specific service and gives the reason the provider expects Medicare to deny it. A notice handed routinely to every Medicare patient, or one that only says Medicare might not pay, does not count. [VERIFY: ecfr_42cfr411_408 (f)] The patient signs the notice to show they were told and agree to pay if Medicare does not, and the office keeps a copy; the form itself lists the choices the patient marks. Without a valid ABN, the office generally cannot bill the patient for a service Medicare denies as not reasonable and necessary. [VERIFY: ecfr_42cfr411_408 (a), (d)(2)]

**MACRA.** Congress passed MACRA, the Medicare Access and CHIP Reauthorization Act of 2015, which set up Medicare's **Quality Payment Program**. That program changed how Medicare pays clinicians, toward rewarding value over volume, through two tracks: the **Merit-based Incentive Payment System (MIPS)** and bonus payments for advanced **alternative payment models (APMs)**. [VERIFY: cms_macra_overview (What's MACRA)] MIPS scores clinicians in four performance categories: quality, cost, improvement activities and Promoting Interoperability. [VERIFY: ecfr_42cfr414_1380 (Performance categories)]

**Promoting Interoperability** grew out of the earlier EHR incentive ("meaningful use") programs. It rewards the use of certified EHR technology to exchange health data. [VERIFY: cms_promoting_interoperability (Background)] For the MA, this looks like e-prescribing, sending referrals and summaries electronically, and giving patients electronic access to their information through a portal. Under the 21st Century Cures Act, a practice that unreasonably interferes with access to or exchange of electronic health information may be **information blocking**. [VERIFY: hhs_onc_information_blocking (definition paragraph)]

### Practice set: documentation requirements (Q29-Q31)

**Q29.** A provider expects Medicare to deny a screening test for a patient in Original Medicare because the patient was screened too recently. What should happen before the test?

A. Do the test and bill the patient later without telling her
B. Have the patient sign a general waiver saying Medicare may not pay for some services
C. Give her an ABN that names the test and the expected reason for denial
D. Cancel the test without telling the provider

### Answer key
**Q29: C** — Correct: an ABN is given before the service to an Original Medicare patient when a denial is expected, and it must name the service and the reason, so the patient can decide and sign. [VERIFY: cms_abn (paragraph 1); ecfr_42cfr411_408 (f)(1)] Why not the others: A bills the patient without the notice that makes her responsible; B uses a vague notice that does not qualify; D overrides the provider's order and the patient's choice.

<!-- TAG: d5 | OUTLINE: 5J | TEACH: ch14-abn-regulations -->

**Q30.** To save time, an office has every Medicare patient sign an ABN at each check-in for whatever services occur that day. Why is this a problem?

A. ABNs may be given only to Medicare patients who are under 65 and still working
B. ABNs are used only for hospital inpatients
C. Blanket notices that do not name the service and reason are not valid
D. Only the patient's family may sign an ABN

### Answer key
**Q30: C** — Correct: blanket ABNs given to every patient do not count, because a valid notice names the particular service and why denial is expected. [VERIFY: ecfr_42cfr411_408 (f)(2)] Why not the others: A invents an age limit, when ABNs are for Original Medicare patients of any age; B wrongly limits the ABN to inpatients, when physician offices use it; D gets it backward, since the patient signs unless someone is acting for the patient.

<!-- TAG: d5 | OUTLINE: 5J | TEACH: ch14-abn-regulations -->

**Q31.** A provider asks what MIPS measures. Which list matches the four MIPS performance categories?

A. Patient volume, visit length, staff size and revenue
B. Diagnosis codes, procedure codes, modifiers and the units billed on each claim
C. Scheduling, registration, billing and collections
D. Quality, cost, improvement activities and Promoting Interoperability

### Answer key
**Q31: D** — Correct: MIPS, part of the Quality Payment Program created by MACRA, scores clinicians in quality, cost, improvement activities and Promoting Interoperability. [VERIFY: ecfr_42cfr414_1380 (Performance categories)] Why not the others: A lists business volume measures, the opposite of the value-over-volume goal; B lists parts of a claim; C lists steps of the revenue cycle.

<!-- TAG: d5 | OUTLINE: 5J | TEACH: ch14-abn-regulations -->

## Posting payments and managing accounts (5K) {#ch14-charge-reconciliation}

**Charge entry.** Charges from each encounter are entered into the patient's account, usually the same day. At the end of the day, reconcile: compare the schedule, the encounter forms and the charges entered, so that every patient seen has charges and no charge is entered twice.

**Payment posting.** When a payer pays, it sends an **explanation of benefits (EOB)** or electronic **remittance advice** listing, for each service, the charge, the allowed amount, what the plan paid, what the patient owes and any denial reason. Post each payment to the right patient, date of service and service line, then post the matching adjustment.

**Adjustments** change a balance without a payment:

- A **contractual adjustment** removes the difference between the office's charge and the allowed amount for an in-network plan. The office agreed to accept the allowed amount, so the difference is never billed to the patient. [VERIFY: healthcaregov_glossary_balance_billing (definition)]
- A **write-off** removes a balance the office decides not to collect, such as a small balance, a charity-care discount or an account sent to collections. Write-offs follow the office policy and usually need a supervisor's approval.

**Deposits.** Payments arrive as checks, cards, cash and **electronic funds transfers (EFT)** from payers. Many offices deposit checks by scanner or the bank's online system. Match each day's deposit to the day's posted payments, keep cash locked up, and have a second person check and sign off on the day's totals.

**Accounts receivable and aging.** An **aging report** sorts unpaid balances by how long they have been outstanding, commonly in 30-day groups (current, 31 to 60, 61 to 90, more than 90 days), though the groupings are set by the software and office. The older a balance, the less likely it is to be collected, so staff work the oldest accounts and the largest balances first. Insurance balances that are aging point to claims to follow up. Patient balances move through statements, reminder calls and a payment plan if needed, and finally a collection agency according to office policy. Collection calls stay professional and private: talk only to the patient or the person responsible for the bill, at reasonable times.

<!-- FACT-CHECK: aging report 30-day groupings are an industry convention, not a regulated value; hedged in print (commonly, set by the software and office); no item keys on the bucket boundaries | no tier-1 source states bucket widths -->

### Practice set: posting and accounts (Q32-Q34)

**Q32.** An in-network office charges $150 for a visit. The plan's allowed amount is $95. What contractual adjustment should be posted?

A. $55
B. $95
C. $105
D. $150

### Answer key
**Q32: A** — Correct: the contractual adjustment removes the part of the charge above the allowed amount, so 150 - 95 = 55 dollars, which the in-network office may not bill to the patient. [VERIFY: healthcaregov_glossary_balance_billing (definition)] Why not the others: B is the allowed amount itself, which the plan and patient share; C adds 10 dollars to the allowed amount for no reason; D writes off the entire charge.

<!-- TAG: d5 | OUTLINE: 5K | TEACH: ch14-charge-reconciliation -->

**Q33.** At the end of the day, a medical assistant compares the schedule with the charges entered and finds a patient who was seen but has no charges. What is this process called?

A. Coordination of benefits
B. Charge reconciliation
C. Prior authorization
D. Balance billing

### Answer key
**Q33: B** — Correct: reconciling charges means checking that every patient seen has charges entered and none is entered twice, which is how a missed charge is caught. Why not the others: A decides which insurer pays first; C is the payer's approval before a service; D is billing a patient for the gap above the allowed amount.

<!-- TAG: d5 | OUTLINE: 5K | TEACH: ch14-charge-reconciliation -->

**Q34.** An office manager wants to know which patient balances have gone unpaid the longest. Which report shows this?

A. The appointment schedule
B. The aging report
C. The daily deposit slip
D. The superbill

### Answer key
**Q34: B** — Correct: an aging report groups unpaid balances by how long they have been outstanding, so the oldest accounts can be worked first. Why not the others: A shows upcoming visits, not balances; C lists the money deposited on a single day; D records the services from one visit.

<!-- TAG: d5 | OUTLINE: 5K | TEACH: ch14-charge-reconciliation -->

## Denials, rejections and appeals (5M) {#ch14-denials-appeals}

A **rejected** claim never entered the payer's system, usually for a data error caught by the clearinghouse or payer edits: a misspelled name, a wrong ID number, an invalid code. Fix it and send it again as a new claim. A **denied** claim was processed, and the payer refused to pay all or part of it. The EOB or remittance gives a reason code.

Common reasons for denial, and the usual fix:

- **Coverage not active or wrong payer:** recheck eligibility, find the correct primary plan, rebill.
- **Missing authorization or referral:** see whether one was obtained, and if so send the number. If it was not, the provider may request a retro authorization or appeal, depending on the payer.
- **Not medically necessary:** check whether each procedure was linked to the documented diagnosis. Correct a coding error, or appeal with the records.
- **Coding errors:** an invalid or incomplete code, a missing modifier, or a code that does not fit the patient's age or sex. Correct it with the provider or coder and send a corrected claim.
- **Duplicate claim:** confirm the first claim's status before sending anything again.
- **Filed late:** check whether proof of timely filing exists.

An **appeal** asks the payer to review a decision to deny a benefit or payment. [VERIFY: healthcaregov_glossary_appeal (definition)] Write a short letter that names the patient, the claim number and date of service, says why the decision should change, and attaches supporting records. Track each appeal and its deadline. Medicare's first level of appeal, a **redetermination**, generally has a 120-day window that starts when the initial determination notice arrives. [VERIFY: ecfr_42cfr405_942 (a)] Private plans set their own appeal deadlines.

Find the pattern behind denials. If the same denial keeps coming back, fix the step that causes it, such as registration, eligibility checks or authorization tracking.

### Practice set: denials and appeals (Q35-Q37)

**Q35.** A clearinghouse sends back a claim because the patient's insurance ID number has a missing digit. The payer never received it. What is this, and what is the fix?

A. A denial, which must be appealed in writing
B. A write-off, which removes the balance
C. A coordination-of-benefits problem, which goes to the secondary plan
D. A rejection, which is corrected and sent again

### Answer key
**Q35: D** — Correct: a claim stopped for a data error before the payer processed it is a rejection, fixed by correcting the data and resending. Why not the others: A treats it as a processed and denied claim, which needs an appeal only after a payer decision; B gives up money for a simple data error; C has nothing to do with which plan pays first.

<!-- TAG: d5 | OUTLINE: 5M | TEACH: ch14-denials-appeals -->

**Q36.** A Medicare claim was denied, and the provider wants to request a redetermination. Counting from the day the office receives the initial determination, how long does it generally have to file the request?

A. 60 days
B. 120 days
C. 180 days
D. 365 days

### Answer key
**Q36: B** — Correct: Medicare generally allows 120 days, counted from the day the initial determination notice is received, to ask for a redetermination. [VERIFY: ecfr_42cfr405_942 (a)] Why not the others: A is half the time the regulation allows; C adds 60 days the regulation does not give; D is the length of the claim filing limit, not the appeal deadline.

<!-- TAG: d5 | OUTLINE: 5M | TEACH: ch14-denials-appeals -->

**Q37.** Over a month, a practice receives many denials for "coverage not active on date of service." Which change will prevent most of them?

A. Writing off every claim that is denied for this reason at the end of the month
B. Appealing every one of the denials
C. Verifying eligibility before every visit and updating coverage at check-in
D. Billing patients for the full charge at check-in

### Answer key
**Q37: C** — Correct: denials for inactive coverage start at registration, so checking eligibility before each visit and updating the insurance at check-in stops them at the source. Why not the others: A accepts the loss without fixing the cause; B spends effort on appeals that inactive coverage cannot win; D shifts the full cost to patients instead of finding their correct coverage.

<!-- TAG: d5 | OUTLINE: 5M | TEACH: ch14-denials-appeals -->

## Medical records and data entry (5N, 5R) {#ch14-records}

**Sections of the record.** Whether paper or electronic, the medical record usually holds:

- **Administrative:** demographics, insurance, signed forms and consents, privacy acknowledgments, correspondence.
- **Clinical:** history, problem list, medication and allergy lists, vital signs, provider progress notes, orders, results, immunizations.
- **Procedural:** procedure notes, consent forms for procedures, operative and pathology reports.
- **Billing:** encounter forms, claims, payments and statements, sometimes kept in the practice management system.

**Chart review** (sometimes called "scrubbing" the schedule) means looking over tomorrow's patients today: results that have come back, overdue screenings, missing consultation reports, forms that need to be renewed, and insurance or authorization problems. Flag what the provider needs to see.

**Paper files.** Paper charts are filed **alphabetically** (last name, first name, middle initial) or **numerically** by a patient number. Color-coded labels make misfiles stand out. An out guide marks where a removed chart belongs. Inactive and closed charts move to archived storage. How long records are kept is set by state law, payer contracts (including Medicare) and office policy, so follow your office's retention schedule. Destroy records only as that schedule allows, and do so securely (shredding or a certified destruction vendor).

**Protecting records.** HIPAA requires administrative, technical and physical safeguards for health information, and reasonable steps to limit incidental disclosures. [VERIFY: ecfr_45cfr164_530 (c)] Use the minimum necessary information for each task. [VERIFY: ecfr_45cfr164_502 (b)] Log off when you step away, and never share passwords.

**Data entry.** In the EHR, billing module, scheduling system or a spreadsheet, every field has a purpose. Enter data in the right field and in the format the field expects (dates, phone numbers, ID numbers). Use the drop-down lists instead of free text when they exist, and check spelling of names and dates of birth against the ID. A wrong digit in an insurance ID causes a rejected claim. A duplicate patient record splits the patient's history in two, so search before you create a new record. Correct errors through the system's amendment process so that the original stays traceable.

### Practice set: records and data (Q38-Q40)

**Q38.** In which section of the medical record would a patient's signed financial policy and insurance card copy be filed?

A. Administrative
B. Clinical
C. Procedural
D. Laboratory

### Answer key
**Q38: A** — Correct: demographics, insurance information and signed office forms belong in the administrative section of the record. Why not the others: B holds the history, notes, medications and results; C holds procedure notes and reports; D holds test results, not financial forms.

<!-- TAG: d5 | OUTLINE: 5N | TEACH: ch14-records -->

**Q39.** The day before clinic, a medical assistant reviews the next day's charts. Which finding should be flagged for the provider?

A. The patient's preferred pharmacy is listed in the chart and is still open
B. A patient has an established appointment time
C. A consultation report the provider requested has not come back
D. A patient's address matches the insurance card

### Answer key
**Q39: C** — Correct: chart review looks for gaps the provider needs to know about before the visit, such as a missing consultation report, new results or overdue screenings. Why not the others: A is routine information with nothing to act on; B is simply the schedule working as expected; D confirms the demographics are consistent, which is not a problem.

<!-- TAG: d5 | OUTLINE: 5N | TEACH: ch14-records -->

**Q40.** A medical assistant searches for a returning patient in the practice management system and cannot find her right away. What should be done before creating a new record?

A. Create a new record right away to keep the line moving
B. Create a new record now and merge the two later if a duplicate ever turns up
C. Use a different patient's record with a similar name for now
D. Search again with other identifiers, such as date of birth or a former name

### Answer key
**Q40: D** — Correct: a duplicate record splits the patient's history, so the MA searches with other identifiers, such as date of birth or a former last name, before creating anything new. Why not the others: A creates the duplicate the search is meant to prevent; B knowingly creates it and leaves the cleanup for later; C puts one patient's care into another patient's chart.

<!-- TAG: d5 | OUTLINE: 5R | TEACH: ch14-records -->

## Office mail and faxes (5O) {#ch14-mail-fax}

**Incoming mail.** Open and sort mail daily, following office policy. Date-stamp items as they arrive. Route each one to the right person: lab and imaging results and consultation reports to the ordering provider for review before filing, payments and EOBs to the billing staff, insurance correspondence and records requests to the staff who handle them. Mail marked "personal" or "confidential" goes to the addressee unopened. Drug samples and supplies go to the person who logs them. Results are never filed in a chart until the provider has seen and initialed or signed them.

**Outgoing mail.** Check the address, use the office's envelopes, and send records only with the patient's authorization or as otherwise permitted. Certified mail with a return receipt gives proof of delivery for important letters, such as a notice that the practice is ending care.

**Faxes.** Faxing health information is permitted when reasonable safeguards are in place. [VERIFY: ecfr_45cfr164_530 (c)] Use a cover sheet with a confidentiality notice, check the number before sending (programmed numbers for frequent recipients cut errors), send only the minimum necessary, and confirm receipt for sensitive documents. [VERIFY: ecfr_45cfr164_502 (b)] Keep the fax machine where patients and visitors cannot read incoming pages, and clear it often. If a fax goes to the wrong number, tell your supervisor or privacy officer at once, so the office can follow its breach procedure. Many offices now receive faxes electronically into the EHR, and the routing rules are the same.

### Practice set: mail and faxes (Q41-Q42)

**Q41.** A medical assistant opens the mail and finds a lab report for a patient. What should be done with it?

A. File it in the patient's chart right away so that it is not misplaced
B. Call the patient and read the results to her
C. Route it to the ordering provider for review before it is filed
D. Send it to the billing department

### Answer key
**Q41: C** — Correct: results go to the ordering provider, who reviews and signs off before the report is filed in the chart. Why not the others: A files a result no one has reviewed, so an abnormal finding could be missed; B gives results before the provider has reviewed them; D sends a clinical report to the billing staff, who do not act on results.

<!-- TAG: d5 | OUTLINE: 5O | TEACH: ch14-mail-fax -->

**Q42.** A medical assistant must fax a patient's recent office note to a specialist. Which step best protects the patient's information?

A. Fax the patient's entire chart so that the specialist has every page that might help
B. Leave off the cover sheet, because it adds an extra page
C. Send it without confirming the number, because faxes are always secure
D. Use a confidentiality cover sheet, check the number and send only what is needed

### Answer key
**Q42: D** — Correct: faxing health information is acceptable with reasonable safeguards, such as a confidentiality cover sheet, a checked number and only the minimum necessary information. [VERIFY: ecfr_45cfr164_530 (c); ecfr_45cfr164_502 (b)] Why not the others: A sends more than the specialist needs; B drops the notice that tells a wrong recipient what to do; C skips the check that prevents a misdirected fax.

<!-- TAG: d5 | OUTLINE: 5O | TEACH: ch14-mail-fax -->

## Office safety, inventory and equipment logs (5S, 5T) {#ch14-safety-inventory}

**Safety evaluations.** Offices inspect themselves regularly: exits clear and marked, fire extinguishers charged and inspected, eyewash stations working and unblocked, cords and floors free of trip hazards, sharps containers below the fill line, safety data sheets available, and emergency equipment checked. The MA joins these checks and reports a hazard when it is found, using the office's incident or safety reporting system. Report unsafe conditions and near misses too, not only injuries. Patterns of near misses show where an accident is likely to happen next. [VERIFY: ahrq_psnet_reporting_events (incident reporting)]

**Equipment inspection logs.** Each piece of equipment (autoclave, refrigerator, centrifuge, scale, ECG machine, glucometer, AED) has a maintenance and inspection schedule from the manufacturer and the office. Logs record the date, the check done, the result and the initials of the person who did it. Refrigerators that store tests or vaccines get temperature logs, and testing equipment gets quality control and function-check logs. [VERIFY: cdc_ready_set_test_2024 (documentation and logbooks)] Biomedical equipment service companies inspect and calibrate equipment on schedule, and their reports are kept with the logs. A device that fails a check is tagged "out of service," removed from use and reported, and the action is logged. An inspector looks for complete logs with no gaps, so a missed entry is a finding even if the equipment was fine.

**Inventory.** Keep enough clinical and office supplies for daily work without overstocking.

- Keep an inventory list with a reorder point for each item, and check stock on a regular schedule.
- Rotate stock so the oldest usable item is used first, and put new deliveries behind it.
- Check and record expiration dates and lot numbers, and remove expired test kits, reagents and medications. [VERIFY: cdc_ready_set_test_2024 (inventory and expiration dates)]
- When a delivery arrives, compare the packing slip to the order before signing, and store items as the label directs.
- Track controlled substances and drug samples in their own logs, as office policy and law require.

### Practice set: safety and inventory (Q43-Q45)

**Q43.** During a safety walk-through, a medical assistant finds a box stored in front of the eyewash station. What should she do?

A. Leave it, because the eyewash station is rarely used
B. Clear the station and report the hazard through the safety process
C. Wait for the yearly inspection so the inspector can note it in the report
D. Turn the eyewash station off until the box is moved

### Answer key
**Q43: B** — Correct: an eyewash station must be ready for instant use, so the MA removes the obstruction and reports it, because reporting unsafe conditions helps prevent injuries. [VERIFY: osha_29cfr1910_151 (c); ahrq_psnet_reporting_events (incident reporting)] Why not the others: A ignores a hazard that matters only in an emergency, exactly when the station must work; C leaves the hazard in place for months; D disables emergency equipment instead of clearing it.

<!-- TAG: d5 | OUTLINE: 5S | TEACH: ch14-safety-inventory -->

**Q44.** While checking supplies, a medical assistant finds a box of urine test strips past its expiration date. What should be done?

A. Remove and discard the strips, and record the action
B. Use them first so they are not wasted
C. Use them only for patients who are not insured
D. Move them to the back of the shelf

### Answer key
**Q44: A** — Correct: expired test kits and reagents must not be used and are discarded, and the check is documented. [VERIFY: cdc_ready_set_test_2024 (inventory and expiration dates)] Why not the others: B would risk unreliable results to avoid waste; C would give some patients a lower standard of testing; D keeps an expired product in stock where someone will use it.

<!-- TAG: d5 | OUTLINE: 5T | TEACH: ch14-safety-inventory -->

**Q45.** The office refrigerator that stores test kits has no temperature entries on its log for the past four days. What does this mean?

A. A documentation gap that must be reported and corrected
B. Nothing, if the refrigerator was working
C. The test kits must all be returned to the manufacturer for replacement
D. The refrigerator must be replaced

### Answer key
**Q45: A** — Correct: temperature logs show the storage conditions were checked, so missing days are a documentation gap to report and correct, and stored items are checked under office policy. [VERIFY: cdc_ready_set_test_2024 (documentation and logbooks)] Why not the others: B overlooks that unlogged checks cannot be proven; C jumps to a step no one has decided on yet; D assumes the equipment failed when the problem is missing records.

<!-- TAG: d5 | OUTLINE: 5T | TEACH: ch14-safety-inventory -->

## Patient portals and telehealth support (5U, 5V) {#ch14-portals-telehealth}

**Patient portals** are secure websites or apps linked to the EHR. Patients use them to see results, notes and visit summaries, send messages, request refills and appointments, update information and pay bills. Patients have a right to access their health information, including electronic copies where it is kept electronically. [VERIFY: ecfr_45cfr164_524 (c)] The portal is one way an office provides that access, and avoids interfering with it. [VERIFY: hhs_onc_information_blocking (definition paragraph)]

The MA often **activates** portal accounts: confirm the patient's identity, check the email or phone number on file, send the invitation or activation code, and walk the patient through the first login. For a minor or an adult who wants a family member to help, set up **proxy** access only as the office's policy and the patient's authorization allow. Remind patients that the portal is not for emergencies, and tell them how long replies usually take.

**Telehealth** visits use video or, when the payer and provider allow, audio only. Help patients get ready:

- Confirm the patient has a device with a camera and microphone, a stable internet connection, and a quiet, private place for the visit.
- Send the link and instructions ahead, and offer a test call or a practice login.
- On the day, call or message the patient a few minutes early to connect, then check that both sides can see and hear each other.
- Confirm the patient's identity and location at the start, because location can affect what the provider may do.
- Have a backup plan: the patient's phone number, so the visit can continue by phone if video fails, as policy allows.

Common problems and first fixes: no sound (check mute and volume, and that the app may use the microphone), no video (check that the camera is allowed and not covered), a frozen or dropped call (move closer to the router, close other apps, rejoin the link), and a wrong or expired link (send a new one).

**Barriers to access** include no device or internet, limited data plans, low comfort with technology, vision or hearing problems, language barriers, and no private space at home. Offer options: phone visits where allowed, a family member to help, interpreters, captioning, large-print instructions, or an in-person visit instead.

### Practice set: portals and telehealth (Q46-Q48)

**Q46.** A patient asks the medical assistant to set up her portal account at check-in. What should be done first?

A. Give her the provider's login so she can see her chart now
B. Confirm her identity and the contact details on file
C. Create the account with a password the office picks and tell her what it is
D. Tell her portals are only for patients over 65

### Answer key
**Q46: B** — Correct: activation starts with confirming identity and the email or phone number the invitation will go to, so the access reaches the right person. Why not the others: A gives a patient staff access to all records; C has the office pick and know the patient's password; D invents an age limit that does not exist.

<!-- TAG: d5 | OUTLINE: 5U | TEACH: ch14-portals-telehealth -->

**Q47.** At the start of a video visit, the patient can see the provider but cannot hear anything. What should the medical assistant check first?

A. The device volume, mute setting and the app's audio permission
B. The patient's insurance eligibility
C. Whether the patient should be moved to a different provider's schedule
D. The patient's home address

### Answer key
**Q47: A** — Correct: a one-way sound problem is most often volume, mute or audio permission on the patient's device, so those are the first checks. Why not the others: B is a billing check unrelated to sound; C changes the provider when the device setting is the problem; D is not the cause of missing sound.

<!-- TAG: d5 | OUTLINE: 5V | TEACH: ch14-portals-telehealth -->

**Q48.** A patient has trouble seeing small screens and lives where the internet connection is weak. Which option best helps her get care?

A. Offer a phone or in-person visit, with large-print instructions
B. Tell her telehealth is required and that she must arrange faster internet service
C. Cancel her follow-up until she can use video
D. Ask her to borrow a neighbor's computer and log in alone

### Answer key
**Q48: A** — Correct: when vision and connection limits stand in the way of video, the office offers another way to be seen, such as a phone visit if allowed or an office visit, plus instructions she can read. Why not the others: B puts the full burden on the patient and may block her care; C delays care because of a technology barrier; D raises privacy problems and leaves her without help.

<!-- TAG: d5 | OUTLINE: 5V | TEACH: ch14-portals-telehealth -->
