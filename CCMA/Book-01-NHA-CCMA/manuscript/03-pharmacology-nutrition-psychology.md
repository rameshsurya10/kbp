<!-- drafting-notes
Chapter 3, domain d1, 30 items: 1C (k14-k24) 18 items, 1D (k25-k28) 6 items, 1E (k29-k34) 6 items.
Drafted 2026-10-29 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New sources this chapter (tools/refcache/_pending/03.json): nci_glossary_pharmacology (NCI glossary API),
psnet_med_admin_errors, medlineplus_grief, medlineplus_vitamins, nimh_ptsd_pub, nimh_adhd_pub, nimh_gad_pub,
nimh_depression_pub, nimh_bipolar, nimh_eating_disorders_pub, niddk_diabetes_diet, niddk_ckd_eating, odphp_sdoh,
ecfr_21cfr101_9, ecfr_21cfr1301_75, nist_metric_to_us, nist_us_to_metric, nist_metric_prefixes, dailymed_about,
fda_nutrition_facts_label (WebFetch excerpts; fda.gov answered curl with 404), medlineplus_adolescent_dev,
medlineplus_school_age_dev, medlineplus_toddler_dev.
Also cited (cached earlier): dea_drug_scheduling, ecfr_21cfr1308_11/12/14/15, fda_otc_drug_facts_label,
fda_medication_errors, fda_medication_guides, fda_drug_disposal_overview, fda_non_flush_trash, fda_take_back,
nih_ods_wyntk_consumer, niddk_celiac_eating, nci_pain_pdq_hp.
No brand names; generic drug names only. No dosing advice. No fictional names; roles only.
Erikson and the defense-mechanism list are taught with hedged wording (no tier-1 page defines them;
NCBI Bookshelf showed a bot check and was not used, per the blocked-pages rule).
-->

# Chapter 3: Pharmacology Basics, Nutrition and Psychology

This chapter finishes the exam's foundational domain. The first and largest part is basic pharmacology: the families drugs belong to, how federal law sorts the drugs with abuse potential, the difference between an effect you expect and one you report, the units and conversions on a label, the forms and routes a medicine comes in, what the body does to a drug once it is inside, and how a practice keeps medicines safe from the shelf to the trash. The second part is nutrition: reading a food label, the diets that go with common diseases, vitamins and supplements, and the warning signs of eating disorders. The last part is psychology: how people grow and change, what common mental-health conditions look like, and how patients cope with stress, disability, illness and loss.

None of this asks you to prescribe, choose a dose or diagnose. The exam expects a CCMA to recognize these terms, prepare and educate as the provider directs, and report what looks wrong. Real practice follows your facility's policy, your state's rules and the provider's order.

## Drug classes and what they treat (1C) {#ch03-drug-classes}

Drugs are grouped into **classes** by what they do in the body or what they treat. Knowing the class tells you the purpose of a drug on a medication list, the effect the provider is hoping for, and the effects worth watching. The exam names the class; it does not ask you to memorize brand names, and this book never uses them.

| Class | What it does (common uses) |
|---|---|
| Analgesic | Relieves pain. Aspirin, acetaminophen and ibuprofen are examples. [VERIFY: nci_glossary_pharmacology (analgesic)] |
| Nonsteroidal anti-inflammatory drug (NSAID) | Reduces pain, redness, swelling and fever; possible side effects include bleeding and trouble with the stomach, kidneys or heart. Ibuprofen and aspirin are examples. [VERIFY: nci_glossary_pharmacology (NSAID)] |
| Acetaminophen (an analgesic) | Eases pain and lowers fever; it does **not** reduce inflammation. [VERIFY: nci_glossary_pharmacology (acetaminophen)] |
| Opioid | Relieves moderate to severe pain by binding to opioid receptors; many opioids are controlled substances. [VERIFY: nci_glossary_pharmacology (opioid)] |
| Diuretic ("water pill") | Makes the kidneys produce more urine, ridding the body of extra fluid and salt; used for high blood pressure and edema. [VERIFY: nci_glossary_pharmacology (diuretic)] |
| Antihypertensives: ACE inhibitor, beta-blocker | Lower blood pressure; a beta-blocker also slows the heart rate. [VERIFY: nci_glossary_pharmacology (beta-blocker; ACE inhibitor)] |
| Anticoagulant ("blood thinner") | Prevents and treats blood clots. [VERIFY: nci_glossary_pharmacology (anticoagulant)] |
| Statin | Lowers blood cholesterol and some other blood fats. [VERIFY: nci_glossary_pharmacology (statin)] |
| Insulin and other diabetes medicines (hypoglycemics) | Lower blood glucose; insulin moves sugar from the blood into cells. Diabetes medicines, including insulin, can cause low blood glucose. [VERIFY: nci_glossary_pharmacology (insulin)] [VERIFY: medlineplus_blood_glucose_test (Low blood glucose levels)] |
| Antibiotic, antiviral, antifungal | Treat infections caused by bacteria, viruses and fungi, in that order. An antibiotic does not treat a viral infection. [VERIFY: nci_glossary_pharmacology (antibiotic; antiviral; antifungal)] |
| Antihistamine | Blocks histamine; used for allergies, coughs and colds. [VERIFY: nci_glossary_pharmacology (antihistamine)] |
| Bronchodilator | Opens the small airways of the lungs; taken by inhalation for asthma and similar disorders. [VERIFY: nci_glossary_pharmacology (bronchodilator)] |
| Antidepressant, anxiolytic | Treat depression; treat anxiety. [VERIFY: nci_glossary_pharmacology (antidepressant; anxiolytic)] |
| Anticonvulsant | Prevents or treats seizures. [VERIFY: nci_glossary_pharmacology (anticonvulsant)] |
| Antiemetic, laxative | Prevents nausea and vomiting; promotes bowel movements. [VERIFY: nci_glossary_pharmacology (antiemetic; laxative)] |
| Corticosteroid | Steroid hormones, natural or made in a lab, with many uses, including hormone replacement and suppressing the immune system. [VERIFY: nci_glossary_pharmacology (corticosteroid)] |

**Prescription versus over-the-counter (OTC).** An OTC medicine can be bought without a prescription; aspirin and acetaminophen, two common pain relievers, are examples. [VERIFY: nci_glossary_pharmacology (over-the-counter)] Every OTC package carries a standard **Drug Facts** label. Its sections, in order of use: active ingredient (the substance that does the work, with its amount per dose), purpose (what the product does), uses, warnings, directions, other information (including how to store it) and inactive ingredients. [VERIFY: fda_otc_drug_facts_label (Active Ingredient; Purpose; Other Information)] Because different OTC products can share similar names but contain different active ingredients, patients are taught to read the label every time. [VERIFY: fda_otc_drug_facts_label (similar brand names with different active ingredients)] When you take a medication history, ask about OTC medicines, vitamins and supplements as well as prescriptions; patients often leave them out.

## Controlled substances and the five schedules (1C) {#ch03-schedules}

The federal Controlled Substances Act sorts drugs with potential for abuse into **five schedules**. The Drug Enforcement Administration (DEA) enforces the law, and the lists themselves are in the Code of Federal Regulations (21 CFR 1308.11-1308.15). Abuse potential falls as the schedule number rises: Schedule I is the highest, Schedule V the lowest. [VERIFY: dea_drug_scheduling (Drug Schedules)]

| Schedule | Federal description | Generic examples |
|---|---|---|
| I | High abuse potential and no currently accepted medical use | heroin, LSD [VERIFY: dea_drug_scheduling (Schedule I)] [VERIFY: ecfr_21cfr1308_11 ((11) Heroin)] |
| II | High potential for abuse; use may lead to severe psychological or physical dependence | oxycodone, fentanyl, methadone, methylphenidate [VERIFY: dea_drug_scheduling (Schedule II)] [VERIFY: ecfr_21cfr1308_12 (Oxycodone; Fentanyl; Methylphenidate)] |
| III | Moderate to low potential for dependence; less than I and II | ketamine, anabolic steroids, testosterone [VERIFY: dea_drug_scheduling (Schedule III)] [VERIFY: ecfr_21cfr1308_13 (Ketamine; Anabolic steroids)] |
| IV | Low abuse potential and a low dependence risk | diazepam, alprazolam, lorazepam, zolpidem [VERIFY: dea_drug_scheduling (Schedule IV)] [VERIFY: ecfr_21cfr1308_14 (Diazepam; Alprazolam; Lorazepam; Zolpidem)] |
| V | Lowest potential; includes preparations with limited amounts of certain narcotics, such as some codeine cough preparations | pregabalin; cough preparations with not more than 200 mg of codeine per 100 mL [VERIFY: dea_drug_scheduling (Schedule V)] [VERIFY: ecfr_21cfr1308_15 (200 milligrams of codeine per 100 milliliters; Pregabalin)] |

Schedules can change when the DEA reschedules a drug, so a current list (or your facility's formulary) is the reference, not memory. Prescription and refill rules for controlled substances are covered with prescriptions in Chapter 8.

**Storage.** A practitioner's office keeps controlled substances locked in a cabinet of substantial construction (the regulation's words are "securely locked, substantially constructed"); that rule covers Schedules I through V. [VERIFY: ecfr_21cfr1301_75 ((a); (b))] Who holds the key, how counts are done and how each dose is logged are set by your facility's policy (the logs are taught in Chapter 7).

## Side effects, adverse effects, indications and contraindications (1C) {#ch03-effects}

Four words come up on every medication label and in many exam stems.

- **Indication:** the sign, symptom or condition that leads to a treatment being recommended. High blood pressure is an indication for a diuretic. [VERIFY: nci_glossary_pharmacology (indication)]
- **Contraindication:** anything, including a symptom or condition, that is a reason a person should not receive a treatment because it may cause harm. A bleeding disorder, for example, is a contraindication to aspirin, which raises the risk of heavy bleeding. [VERIFY: nci_glossary_pharmacology (contraindication)]
- **Side effect:** an effect in addition to, or beyond, the effect the drug was given for. Side effects can be harmful or helpful, and most fade over time. Drowsiness from an antihistamine is a classic example. [VERIFY: nci_glossary_pharmacology (side effect)]
- **Adverse effect (adverse event, adverse reaction):** an unwanted effect, anywhere from mild to life-threatening. [VERIFY: nci_glossary_pharmacology (adverse event)] An allergic reaction such as hives and throat swelling is an adverse reaction that needs immediate action (Chapter 8).

The practical difference for the MA: an expected, mild side effect is something you teach the patient to expect and you document; anything severe, unexpected or new is reported to the provider right away. Adverse events after a medicine can also be reported to the FDA through MedWatch, and medication errors, including mix-ups from look-alike labels, can be reported the same way. [VERIFY: fda_medication_errors (Report medication errors to FDA Medwatch)]

### Practice set: classes, schedules and effects (Q1-Q7)

**Q1.** A patient with swollen ankles from heart failure has just been started on a diuretic by the provider. Which change should the medical assistant teach the patient to expect?

A. Passing urine more often than usual
B. A noticeably slower pulse rate
C. Lower blood glucose before meals
D. Fewer sneezing and itching episodes

### Answer key
**Q1: A** — Correct: a diuretic makes the kidneys produce more urine to clear extra fluid and salt, so more frequent urination is expected. [VERIFY: nci_glossary_pharmacology (diuretic)] Why not the others: B describes a beta-blocker, which slows the heart rate; C describes insulin or another diabetes medicine; D describes an antihistamine.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-drug-classes -->

**Q2.** A patient's medication list includes acetaminophen. Which statement correctly describes this drug?

A. It is an NSAID that reduces swelling and redness in an injured joint
B. It is a Schedule II opioid that needs a locked cabinet
C. It is an anticoagulant that helps keep clots from forming
D. It is an analgesic that lowers pain and fever, not inflammation

### Answer key
**Q2: D** — Correct: acetaminophen is an analgesic that eases pain and lowers fever without reducing inflammation. [VERIFY: nci_glossary_pharmacology (acetaminophen)] Why not the others: A confuses it with an NSAID such as ibuprofen, which does reduce swelling; B confuses it with an opioid, and plain acetaminophen is sold over the counter; C describes a blood thinner.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-drug-classes -->

**Q3.** A patient with asthma uses an inhaled medicine that opens the small airways of the lungs. To which drug class does it belong?

A. Antihistamine
B. Anxiolytic
C. Bronchodilator
D. Antihypertensive

### Answer key
**Q3: C** — Correct: a bronchodilator opens the small airways and is inhaled for asthma and similar breathing disorders. [VERIFY: nci_glossary_pharmacology (bronchodilator)] Why not the others: A blocks histamine for allergies and colds; B treats anxiety; D lowers blood pressure.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-drug-classes -->

**Q4.** Which substance is listed in Schedule I under federal controlled-substance law?

A. Heroin
B. Oxycodone
C. Diazepam
D. Pregabalin

### Answer key
**Q4: A** — Correct: heroin is a Schedule I substance, the schedule for drugs with a high abuse potential and no currently accepted medical use. [VERIFY: ecfr_21cfr1308_11 ((11) Heroin)] Why not the others: B is a Schedule II opioid with an accepted medical use; C is a Schedule IV drug; D is a Schedule V drug.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-schedules -->

**Q5.** A family practice keeps a small stock of a Schedule IV medication. Under federal DEA rules, how must it be stored?

A. On an open shelf in the medication room, sorted by expiration date
B. In the vaccine refrigerator, separate from the vaccine boxes
C. In the provider's desk drawer, inside a labeled envelope
D. Locked in a sturdy, substantially built cabinet

### Answer key
**Q5: D** — Correct: federal rules require a practitioner to keep Schedule II through V substances locked in a cabinet of substantial construction. [VERIFY: ecfr_21cfr1301_75 ((b))] Why not the others: A leaves a controlled drug unsecured; B is a vaccine storage unit with no lock requirement met; C is neither locked nor substantially constructed.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-schedules -->

**Q6.** A patient taking an antihistamine for seasonal allergies says the medicine helps her sneezing but makes her a little sleepy. How is the sleepiness best described?

A. A side effect of the antihistamine
B. A contraindication to the antihistamine
C. An indication for the antihistamine
D. The therapeutic effect of the antihistamine

### Answer key
**Q6: A** — Correct: a side effect is an effect beyond the one the drug was given for, and mild drowsiness from an antihistamine fits. [VERIFY: nci_glossary_pharmacology (side effect)] Why not the others: B is a reason not to give a drug at all; C is the reason the drug is given, here the allergy; D is the intended effect, the relief of sneezing.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-effects -->

**Q7.** During intake, a patient with a known bleeding disorder mentions she wants to start taking aspirin daily. How does her bleeding disorder relate to aspirin?

A. It is a contraindication, a reason the drug may cause her harm
B. It is an indication, a reason the drug would be recommended for her
C. It is a side effect that the drug commonly produces
D. It is an adverse event that has already occurred

### Answer key
**Q7: A** — Correct: a contraindication is a condition that makes a treatment potentially harmful, and a bleeding disorder is one for aspirin, which raises the risk of heavy bleeding. [VERIFY: nci_glossary_pharmacology (contraindication)] Why not the others: B reverses the meaning, since an indication supports giving the drug; C is an effect of a drug, not a condition the patient already has; D is a harmful drug effect that has happened, and she has not taken the drug yet.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-effects -->

## Measurement systems and conversions (1C) {#ch03-measurement}

Medication orders and labels use the **metric system**: grams (g), milligrams (mg) and micrograms (mcg) for weight, liters (L) and milliliters (mL) for volume. Patients at home often think in **household** units (teaspoons, tablespoons, ounces) and in pounds and inches. You need to move between them accurately.

**Metric steps.** The prefix tells the size: kilo- means 1,000 times the base unit, milli- one thousandth, micro- one millionth. [VERIFY: nist_metric_prefixes (kilo; milli; micro)] So:

- 1 kg = 1,000 g
- 1 g = 1,000 mg
- 1 mg = 1,000 mcg
- 1 L = 1,000 mL

To go from a larger unit to a smaller one, multiply by 1,000 (0.5 g x 1000 = 500 mg). To go from smaller to larger, divide by 1,000 (250 mg / 1000 = 0.25 g). Moving the decimal point three places is the same thing. This is also why the book writes a leading zero (0.5 mL) and never a trailing zero (5 mg): a missed decimal point is a tenfold error.

**Household and US customary equivalents.** For labeling, the FDA defines a teaspoon as 5 mL, a tablespoon as 15 mL, a cup as 240 mL and a fluid ounce as 30 mL. [VERIFY: ecfr_21cfr101_9 ((b)(5)(viii))] For body measurements, 1 kg is about 2.2 lb and 1 in is 2.54 cm. [VERIFY: nist_metric_to_us (kilogram 2.20 pound)] [VERIFY: nist_us_to_metric (inch 2.54 centimeter)] To convert pounds to kilograms, divide by 2.2 (154 / 2.2 = 70 kg); to convert kilograms to pounds, multiply by 2.2.

A kitchen spoon is not a measuring device. When a patient will measure a liquid medicine at home, teach the use of the marked cup or oral syringe that comes with it and confirm the patient understands the unit on the device. The dosage formula itself (ordered dose / dose on hand x quantity) is taught with oral and injectable doses in Chapter 7.

## Dosage forms and routes (1C) {#ch03-forms-routes}

The **form** is what the medicine is made into; the **route** is the path it takes into the body. The two go together: a suppository is given rectally (or vaginally), an inhaler by inhalation.

**Common forms.**

- **Solid oral forms:** tablets and **capsules**. A capsule usually has a gelatin shell holding the medicine and is taken by mouth. [VERIFY: nci_glossary_pharmacology (capsule)] Some tablets are made to dissolve under the tongue (sublingual) or in the cheek (buccal).
- **Liquids:** solutions, suspensions (shake before measuring) and syrups.
- **Suppository:** medicine held in a small solid base (glycerin or cocoa butter, for example) that softens and melts at body heat once placed in the rectum, the vagina or the urethra. [VERIFY: nci_glossary_pharmacology (suppository)]
- **Transdermal patch:** releases drug that is absorbed through unbroken skin. [VERIFY: nci_glossary_pharmacology (transdermal)]
- **Topical** creams, ointments and lotions, which act on the surface of the body. [VERIFY: nci_glossary_pharmacology (topical)]
- **Inhaled** forms (metered-dose inhalers, nebulizer solutions), taken in by breathing. [VERIFY: nci_glossary_pharmacology (inhalation)]
- **Injectables:** solutions in vials, ampules and prefilled syringes.

**Routes.** The **enteral** routes use the digestive tract: oral (by mouth) and rectal. Sublingual (under the tongue) and buccal (between cheek and gum) forms are absorbed through the lining of the mouth; some texts group them with the enteral routes. [VERIFY: openrn_skills_15_2_med_admin (Sublingual; Buccal)] The **parenteral** routes go around the digestive tract by injection, using a syringe and needle [VERIFY: openrn_skills_18_2_parenteral_basics (Syringes are used to administer parenteral medications)]. They include intradermal, subcutaneous (beneath the skin), intramuscular (IM, into muscle) and intravenous (IV, into a vein). [VERIFY: nci_glossary_pharmacology (subcutaneous; intramuscular; intravenous)] Other routes include topical, transdermal, inhalation, and drops for the eye, ear and nose. Medical assistants typically give IM, subcutaneous and intradermal injections when the provider orders them and state law allows; IV medication is generally outside MA scope. Technique for each route is in Chapter 7.

## Pharmacokinetics: what the body does to a drug (1C) {#ch03-pharmacokinetics}

**Pharmacokinetics** is the activity of a drug in the body over time. [VERIFY: nci_glossary_pharmacology (pharmacokinetics)] It has four stages, often remembered as **ADME**:

1. **Absorption:** the drug moves from where it was given into the bloodstream. Route matters: an oral tablet must pass through the digestive tract, while an IV dose skips absorption entirely.
2. **Distribution:** the blood carries the drug to the tissues where it acts.
3. **Metabolism:** the body chemically changes the drug, mostly in the liver. [VERIFY: nci_pain_pdq_hp (The liver plays a major role in the metabolism)] Drugs that bypass the gut and liver on the way in (some sublingual and buccal forms, for example) avoid "first-pass" metabolism. [VERIFY: nci_pain_pdq_hp (avoid first-pass hepatic metabolism)]
4. **Excretion:** the body removes the drug and its breakdown products, much of it through the kidneys in urine. Kidney disease can slow excretion so that a drug builds up. [VERIFY: nci_pain_pdq_hp (Renal insufficiency affects the excretion)]

Age, liver and kidney disease, body size and other drugs all change these stages, which is one reason providers adjust doses for older adults and people with organ disease. For the MA, the practical points are to record the patient's age, weight and medical history accurately and to report changes that might matter.

### Practice set: measurement, forms, routes and pharmacokinetics (Q8-Q14)

**Q8.** A parent says the pharmacy label for a child's liquid medicine reads "2 teaspoons," but the dosing syringe in the box is marked only in milliliters. Using the FDA's labeling equivalent, which mark matches the label?

A. 5 mL
B. 10 mL
C. 15 mL
D. 30 mL

### Answer key
**Q8: B** — Correct: one teaspoon equals 5 mL, so 2 x 5 = 10 mL. [VERIFY: ecfr_21cfr101_9 ((b)(5)(viii))] Why not the others: A is a single teaspoon; C is one tablespoon (15 mL), a common teaspoon-tablespoon mix-up; D is two tablespoons, since 2 x 15 = 30.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-measurement -->

**Q9.** A provider orders 0.5 g of an oral medication. The tablets on hand are labeled 250 mg each. After converting the order to milligrams, how many tablets match it?

A. 0.5 tablets
B. 1 tablet
C. 2 tablets
D. 4 tablets

### Answer key
**Q9: C** — Correct: 1 g = 1,000 mg, so 0.5 x 1000 = 500 mg, and 500 / 250 = 2 tablets. [VERIFY: nist_metric_prefixes (milli)] Why not the others: A divides the wrong way, since 250 / 500 = 0.5; B treats 0.5 g as if it were 250 mg; D doubles the count, as if each tablet held 125 mg, since 500 / 125 = 4.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-measurement -->

**Q10.** A patient weighs 176 lb on the office scale. The provider asks for the weight in kilograms. What should the medical assistant record?

A. 40 kg
B. 80 kg
C. 88 kg
D. 387.2 kg

### Answer key
**Q10: B** — Correct: divide pounds by 2.2, so 176 / 2.2 = 80 kg. [VERIFY: nist_metric_to_us (kilogram 2.20 pound)] Why not the others: A divides by 4.4, since 176 / 4.4 = 40; C divides by 2 instead of 2.2, since 176 / 2 = 88; D multiplies instead of dividing, since 176 x 2.2 = 387.2.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-measurement -->

**Q11.** The provider orders a medication in a form that is inserted into the rectum and melts at body temperature. Which dosage form is this?

A. Capsule
B. Transdermal patch
C. Lozenge
D. Suppository

### Answer key
**Q11: D** — Correct: a suppository has a solid base that melts at body heat once placed in the rectum, the vagina or the urethra. [VERIFY: nci_glossary_pharmacology (suppository)] Why not the others: A is a gelatin-shelled form swallowed by mouth; B releases drug through unbroken skin; C dissolves slowly in the mouth.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-forms-routes -->

**Q12.** Which route of administration is parenteral?

A. Intramuscular
B. Sublingual
C. Rectal
D. Enteral feeding tube

### Answer key
**Q12: A** — Correct: parenteral routes go around the digestive tract by injection, and an intramuscular dose is injected into muscle. [VERIFY: nci_glossary_pharmacology (intramuscular)] Why not the others: B is absorbed through the lining under the tongue with no injection; C uses the lower digestive tract; D delivers medicine straight into the digestive tract through a tube.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-forms-routes -->

**Q13.** In what order does the body process a tablet after the patient swallows it?

A. Distribution, absorption, excretion, metabolism
B. Metabolism, absorption, distribution, excretion
C. Absorption, distribution, metabolism, excretion
D. Absorption, metabolism, excretion, distribution

### Answer key
**Q13: C** — Correct: the drug is first absorbed into the blood, then distributed to the tissues, then metabolized (mostly in the liver) and finally excreted. [VERIFY: nci_glossary_pharmacology (pharmacokinetics)] Why not the others: A has the drug reaching tissues before it enters the blood; B has the drug changed before it is absorbed; D removes the drug from the body before it is distributed.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-pharmacokinetics -->

**Q14.** A patient with advanced kidney disease asks why the provider lowered the dose of one of his medicines. Which stage of pharmacokinetics is most directly affected by kidney disease?

A. Absorption from the stomach
B. Distribution to the tissues
C. Metabolism in the liver
D. Excretion in the urine

### Answer key
**Q14: D** — Correct: the kidneys remove many drugs in urine, and kidney disease slows that excretion so a drug can build up. [VERIFY: nci_pain_pdq_hp (Renal insufficiency affects the excretion)] Why not the others: A happens in the digestive tract, not the kidneys; B is the blood carrying the drug to tissues; C is mostly the work of the liver.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-pharmacokinetics -->

## Look-alike and sound-alike drug names (1C) {#ch03-lasa}

Many drug names look or sound alike, and a mix-up between them is a classic, preventable medication error. The FDA defines a preventable medication error to include, for example, a patient receiving the wrong drug because two container labels looked alike, and it reviews proposed drug names before approval to cut down on name confusion. [VERIFY: fda_medication_errors (look-alike container labels; proprietary names)]

One common safeguard is **tall man lettering**: printing part of a name in capitals so the letters that differ from a similar name stand out. Health systems use it in electronic records, product labels and drug references to flag look-alike, sound-alike names. [VERIFY: psnet_med_admin_errors (Tall man lettering)] The FDA keeps a list of established drug names recommended for tall man lettering. [VERIFY: fda_medication_errors (FDA List of Established Drug Names Recommended to Use Tall Man Lettering)]

Habits that prevent look-alike errors at MA level:

- Read the label three times: when you take the medicine from storage, while you prepare it and before you give it.
- Compare the full name, strength and form on the label with the order, not just the first few letters.
- Store look-alike products apart, and ask before giving anything that does not match exactly.
- Spell out names when you take or relay a telephone order, and read it back.

## The rights of medication administration (1C) {#ch03-rights}

Medication errors are often described as a failure of one of the classic **five rights**: right patient, right medication, right dose, right time and right route. Four more rights have been proposed: right **documentation**, right **reason** (action), right **form** and right **response**. [VERIFY: psnet_med_admin_errors (five rights; four additional rights)] AHRQ also points out that the rights are a checklist, not a guarantee; barcode scanning, double checks and clear communication add layers. [VERIFY: psnet_med_admin_errors (do not ensure administration safety as a standalone process)]

| Right | What it means in practice |
|---|---|
| Patient | Two identifiers, matched to the order |
| Medication | Label matches the order; allergies checked |
| Dose | Amount and strength match; calculations checked |
| Route | The ordered route and a form made for it |
| Time | Given when ordered |
| Documentation | Recorded promptly and accurately after it is given |
| Reason | The patient has the condition the drug is for |
| Form | The form (tablet, liquid, patch) matches the order and the route |
| Response | The patient's reaction is watched and reported |

Chapter 7 applies the rights at the bedside, including the patient's right to refuse.

## Storage and disposal (1C) {#ch03-storage-disposal}

**Storage.** Store every medicine the way its labeling says: the "Other information" section of an OTC Drug Facts label, for example, tells how to store the product. [VERIFY: fda_otc_drug_facts_label (Other Information)] Keep medicines in their original labeled containers, check expiration dates, rotate stock so the oldest usable product is used first, and keep controlled substances locked (above). Vaccine refrigerator and freezer ranges are taught in Chapter 7.

**Disposal (teaching patients).** FDA's order of preference for unused or expired medicines at home: [VERIFY: fda_drug_disposal_overview (best option is to find a drug take-back location)]

1. A **drug take-back** location (often a pharmacy or police station) or a prepaid **mail-back** envelope. Before dropping off, scratch out personal information on the bottle label. [VERIFY: fda_take_back (scratch out all personal information)]
2. If neither is available and the drug appears on FDA's **flush list**, flush it. Do not flush medicines that are not on that list. [VERIFY: fda_drug_disposal_overview (don't flush any medicine unless it is on the Flush List)]
3. Otherwise, household trash: leave tablets and capsules whole and mix them with something unappealing (used coffee grounds, cat litter or dirt), seal the mixture in a plastic bag or container, throw it away and scratch out personal information on the empty bottle. [VERIFY: fda_non_flush_trash (Mix medicines; sealed plastic bag)]

In the clinic, sharps, pharmaceutical waste and controlled-substance waste follow your facility's policy and the regulations taught in Chapters 7 and 9.

## Drug references and the FDA's role (1C) {#ch03-drug-info}

The **Food and Drug Administration (FDA)** approves prescription and OTC medicines before they can be sold, regulates their labeling and watches for problems after approval. [VERIFY: nih_ods_wyntk_consumer (Medicines must be approved by FDA before they can be sold)] The **DEA** enforces the controlled-substance schedules (above).

Reliable sources of drug information:

- **Prescribing information (package insert):** the FDA-approved labeling written for health professionals.
- **DailyMed:** a National Library of Medicine database of the labeling that companies submit to the FDA, including prescribing information, patient labeling and carton labels. [VERIFY: dailymed_about (labeling, submitted to the Food and Drug Administration)]
- **Medication Guides:** FDA-approved patient labeling required for certain prescription drugs; the guide is handed to the patient (or the patient's agent) when the drug is dispensed. [VERIFY: fda_medication_guides (dispensed to the patient)]
- **Instructions for Use and patient package inserts:** patient labeling for certain products, such as step-by-step use instructions for complicated devices. [VERIFY: fda_medication_guides (Instructions for Use)]
- **OTC Drug Facts label** (above), the pharmacist, and drug reference books or software your facility subscribes to.

Patient handouts are for patient education; your clinical reference is the prescribing information and the provider.

### Practice set: medication safety, storage and references (Q15-Q18)

**Q15.** A medication list prints the middle letters of one drug's name in capitals while the rest of the name stays lowercase. What is the purpose of this style?

A. To show that the drug is a controlled substance in Schedule II
B. To highlight the letters that differ from a look-alike drug name
C. To mark the drug as a brand-name product rather than a generic one
D. To warn that the drug must be stored in a refrigerator

### Answer key
**Q15: B** — Correct: tall man lettering capitalizes the part of a name that differs from a look-alike, sound-alike name so readers notice it. [VERIFY: psnet_med_admin_errors (Tall man lettering)] Why not the others: A confuses the lettering with controlled-substance scheduling; C mistakes it for a brand marker, which it is not; D confuses it with a storage instruction, which appears on the label itself.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-lasa -->

**Q16.** A medical assistant identified the patient correctly and gave the ordered oral medicine, in the ordered amount, at the ordered time. During a busy afternoon, the dose was never charted. Which right of medication administration was missed?

A. Right route
B. Right dose and strength
C. Right documentation
D. Right time

### Answer key
**Q16: C** — Correct: right documentation is one of the added rights, and a dose that is given but not recorded fails it. [VERIFY: psnet_med_admin_errors (right documentation)] Why not the others: A was met because the medicine was given by mouth as ordered; B was met because the ordered amount was given; D was met because it was given at the ordered time.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-rights -->

**Q17.** A patient asks how to get rid of an expired bottle of prescription tablets at home. A drug take-back site is open at her pharmacy. What should the medical assistant tell her, following FDA guidance?

A. Bring them to the take-back site after scratching out her name on the label
B. Crush the tablets and flush them down the toilet so no one can find them
C. Pour the tablets loose into the kitchen trash with the labeled bottle, so the trash truck takes them away
D. Keep the bottle in a cabinet in case the same illness comes back

### Answer key
**Q17: A** — Correct: FDA calls a take-back location the best option, and personal information is scratched off the label first. [VERIFY: fda_take_back (scratch out all personal information)] Why not the others: B flushes a medicine without checking the flush list, and crushing is not advised; C skips mixing with an unappealing substance and sealing, and leaves her information exposed; D keeps an expired drug that could harm a child or someone else.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-storage-disposal -->

**Q18.** A pharmacist hands a patient a printed Medication Guide with a new prescription. What is it?

A. A sales brochure that the manufacturer writes without any FDA review
B. A copy of the patient's prescription that the pharmacy needs returned
C. A provider's personal instructions that replace the prescription label
D. FDA-approved patient labeling required for certain prescription drugs

### Answer key
**Q18: D** — Correct: a Medication Guide is FDA-approved patient labeling required for certain prescription drugs and given to the patient when the drug is dispensed. [VERIFY: fda_medication_guides (Medication Guides (MGs) are developed by applicants, approved by FDA)] Why not the others: A ignores the FDA approval the guide requires; B confuses the guide with the prescription record; C confuses it with the provider's directions, which the guide does not replace.

<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-drug-info -->

## Nutrients and the Nutrition Facts label (1D) {#ch03-nutrients-labels}

The body needs **macronutrients** for energy and building material (carbohydrates, proteins and fats), **micronutrients** (vitamins and minerals), fiber and water. On food labels, calories are figured with general factors of 4 calories per gram of protein, 4 per gram of carbohydrate and 9 per gram of fat. [VERIFY: ecfr_21cfr101_9 ((c)(1)(i)(B) 4, 4, and 9 calories per gram)] Fat is the most energy-dense of the three.

**Reading the Nutrition Facts label.** [VERIFY: fda_nutrition_facts_label (Serving Size; Calories; %DV)]

- **Serving size and servings per container** come first. Every number on the label is for one serving; eat two servings and you double the calories and nutrients.
- **Calories** measure the energy in one serving. The label uses 2,000 calories a day as a general guide; real needs vary with age, sex, size and activity.
- The label flags added sugars, sodium and saturated fat as nutrients to limit, and lists potassium, iron, calcium, vitamin D and dietary fiber as ones most people should get more of.
- **Percent Daily Value (%DV)** shows how much one serving contributes toward the daily value of a nutrient. Quick guide: 5% DV or less per serving is low; 20% DV or more is high.

The federal *Dietary Guidelines for Americans* set the overall pattern (more vegetables, fruits, whole grains and lean proteins; less saturated fat, sodium and added sugars) and are revised periodically, so teach the current edition your facility uses rather than memorized numbers.

## Diets for diseases and conditions (1D) {#ch03-therapeutic-diets}

The provider or a registered dietitian prescribes a therapeutic diet; the MA reinforces it, gives approved handouts and refers questions back.

- **Diabetes.** Two common planning tools are **carbohydrate counting**, which helps people who take insulin match insulin to the carbs they eat, and the **plate method**: on a 9-inch plate, half nonstarchy vegetables, one quarter high-fiber carbohydrate foods and one quarter protein. [VERIFY: niddk_diabetes_diet (Carbohydrate counting; Plate method)]
- **Chronic kidney disease (CKD).** Damaged kidneys may not clear sodium, potassium and phosphorus well. A high potassium level can lead to heart and muscle trouble; extra phosphorus can weaken bones and harm blood vessels. Some patients also need a moderate protein intake. Amounts are individual and set with a dietitian. [VERIFY: niddk_ckd_eating (Phosphorus; Potassium; Protein)]
- **Celiac disease.** A **gluten-free diet for life**. Gluten is in wheat (including durum, semolina and spelt), barley (including malt, malt extract and malt vinegar), rye and triticale, and hides in many processed foods. [VERIFY: niddk_celiac_eating (What foods and drinks contain gluten)]
- **High blood pressure and heart failure.** A low-sodium diet; fresh foods are naturally lower in sodium and labels show sodium per serving. [VERIFY: medlineplus_low_salt_diet (sodium)]
- **Anticoagulant therapy with warfarin.** Leafy greens such as spinach and kale are not banned; the teaching is to keep the amount eaten steady from day to day and to check with the provider before any big diet change. [VERIFY: medlineplus_warfarin_diet (do not change the amount of these foods)]

## Vitamins and dietary supplements (1D) {#ch03-vitamins}

**Fat-soluble vitamins (A, D, E and K)** are stored in the liver, fatty tissue and muscle and are absorbed best with dietary fat. Because they are stored, large supplement doses can build up to harmful levels. **Water-soluble vitamins (vitamin C and the B vitamins)** are not stored, and extra amounts leave in the urine, so they are needed regularly; vitamin B12 is the exception, since the liver can store it for years. [VERIFY: medlineplus_vitamins (fat-soluble vitamins; water-soluble vitamins; vitamin B12)]

**Dietary supplements** (vitamins, minerals, herbs and other products) are regulated by the FDA differently from medicines: a medicine must be approved before it is sold, a supplement does not need that approval, and the FDA does not determine whether a supplement works before it is marketed. Manufacturers must still follow good manufacturing practices. [VERIFY: nih_ods_wyntk_consumer (Supplements do not require this approval)] Some supplements interact with medicines, so record every supplement in the medication list and tell the provider; a suspected reaction to a supplement can be reported to the FDA. [VERIFY: nih_ods_wyntk_consumer (submit a report directly to FDA)]

## Eating disorders (1D) {#ch03-eating-disorders}

These are serious, potentially fatal illnesses marked by severely disturbed eating behavior; they often occur with depression, anxiety or substance use. [VERIFY: nimh_eating_disorders (Eating disorders are serious and can be life-threatening)]

| Disorder | Key features (NIMH) |
|---|---|
| Anorexia nervosa | Severe restriction of food from fear of weight gain or a distorted self-image; may see themselves as overweight even when dangerously underweight; very high death rate among mental disorders |
| Bulimia nervosa | Repeated binge eating followed by forced vomiting, laxative use or other behaviors to prevent weight gain; weight may be average or above |
| Binge-eating disorder | Repeated loss of control with very large amounts of food, without the purging; often overweight or obese |

[VERIFY: nimh_eating_disorders_pub (Anorexia nervosa; Bulimia nervosa; Binge-eating disorder)]

Signs an MA may notice at intake: unexplained weight change between visits, dental erosion or a sore throat with no infection, comments about body shape, or a parent's concern. Weigh and record the patient privately and accurately, and report concerns to the provider; early treatment improves recovery. [VERIFY: nimh_eating_disorders (Early detection and treatment are important)]

### Practice set: nutrition (Q19-Q24)

**Q19.** A snack label lists 8 g of total fat per serving. A patient says she usually eats 2 servings at once. Using the general factor for fat, how many calories from fat does she eat?

A. 32 calories
B. 72 calories
C. 128 calories
D. 144 calories

### Answer key
**Q19: D** — Correct: 8 x 2 = 16 g of fat, and fat supplies 9 calories per gram, so 16 x 9 = 144 calories. [VERIFY: ecfr_21cfr101_9 ((c)(1)(i)(B) 4, 4, and 9 calories per gram)] Why not the others: A uses the protein factor for one serving, since 8 x 4 = 32; B counts only one serving, since 8 x 9 = 72; C uses 8 calories per gram, since 16 x 8 = 128.

<!-- TAG: d1 | OUTLINE: 1D | TEACH: ch03-nutrients-labels -->

**Q20.** A patient on a low-sodium diet shows you a canned soup label listing sodium at 25% DV per serving. How should the medical assistant explain that number?

A. It is low, because anything under 50% DV per serving counts as low
B. It is high, because 20% DV or more per serving is considered high
C. It cannot be judged until the patient weighs the serving at home
D. It is the share of the can's calories that comes from sodium

### Answer key
**Q20: B** — Correct: on FDA's quick guide, 20% DV or more per serving is high and 5% DV or less is low. [VERIFY: fda_nutrition_facts_label (20% DV or more)] Why not the others: A invents a 50% cut-off; C ignores that %DV is already figured per serving; D confuses %DV with a share of calories.

<!-- TAG: d1 | OUTLINE: 1D | TEACH: ch03-nutrients-labels -->

**Q21.** A patient newly diagnosed with celiac disease asks which ingredient on a cereal label means the product contains gluten. Which one should the medical assistant point out?

A. Rice flour
B. Corn starch
C. Barley malt
D. Potato starch

### Answer key
**Q21: C** — Correct: barley contains gluten, and malt made from it is a common hidden source in cereals. [VERIFY: niddk_celiac_eating (barley, which may be found in malt)] Why not the others: A comes from rice, which is naturally gluten-free; B comes from corn, which does not contain gluten; D comes from potatoes, which contain no gluten.

<!-- TAG: d1 | OUTLINE: 1D | TEACH: ch03-therapeutic-diets -->

**Q22.** A patient with chronic kidney disease asks why the provider referred him to a dietitian to review his potassium intake. Which explanation is accurate?

A. Potassium is a fat-soluble vitamin that builds up in the liver once the kidneys begin to fail
B. Damaged kidneys may not clear potassium, and a high level may trigger heart and muscle trouble
C. Kidney disease makes the body lose potassium quickly, so he should eat as much of it as he can
D. Potassium raises blood glucose, so it is limited for everyone with kidney disease

### Answer key
**Q22: B** — Correct: CKD can make it hard for the kidneys to remove potassium, and excess potassium in the blood may trigger heart and muscle trouble, so the amount is set with a dietitian. [VERIFY: niddk_ckd_eating (Potassium)] Why not the others: A mislabels potassium, a mineral, as a fat-soluble vitamin; C reverses the usual concern, which is buildup, and ignores that the right amount is individual; D invents a glucose effect and a blanket rule.

<!-- TAG: d1 | OUTLINE: 1D | TEACH: ch03-therapeutic-diets -->

**Q23.** A patient says he takes large doses of several vitamin supplements "because the extra just washes out." Which vitamin on his list is most likely to build up in his body?

A. Vitamin C
B. Vitamin D
C. Thiamin (vitamin B1)
D. Folate

### Answer key
**Q23: B** — Correct: vitamin D is fat-soluble, so it is stored in body tissues and large doses can build up to harmful levels. [VERIFY: medlineplus_vitamins (fat-soluble vitamins A, D, E, and K)] Why not the others: A is water-soluble and extra amounts leave in the urine; C is a water-soluble B vitamin; D is also a water-soluble B vitamin.

<!-- TAG: d1 | OUTLINE: 1D | TEACH: ch03-vitamins -->

**Q24.** A parent tells the medical assistant that her 17-year-old, who is at an average weight, often eats very large amounts of food in secret and then makes herself vomit. Which eating disorder do these behaviors match?

A. Anorexia nervosa
B. Binge-eating disorder
C. Avoidant food intake from picky eating
D. Bulimia nervosa

### Answer key
**Q24: D** — Correct: bulimia nervosa is repeated binge eating followed by forced vomiting or similar behaviors, often at an average weight. [VERIFY: nimh_eating_disorders_pub (Bulimia nervosa)] Why not the others: A centers on severe restriction and fear of weight gain, usually with low weight; B involves binges without the purging; C describes limited eating, not binges followed by vomiting.

<!-- TAG: d1 | OUTLINE: 1D | TEACH: ch03-eating-disorders -->

## Developmental stages (1E) {#ch03-development}

People grow in predictable patterns, though every child develops a little differently. Knowing what is typical helps you talk to patients at their level and notice what to report.

- **Toddler (around 18 months):** walks and climbs with help, says about 10 or more words, shows affection and has **separation anxiety**, so keep the parent close during procedures. [VERIFY: medlineplus_toddler_dev (SENSORY AND COGNITIVE MARKERS)]
- **School age (6 to 12 years):** body image begins to develop around age 6; a 6-year-old can typically follow three commands in a row and a 10-year-old about five. Explain procedures simply and let the child help. [VERIFY: medlineplus_school_age_dev (A sense of body image; series of 3 commands)]
- **Adolescence (12 through 18 years):** abstract thinking develops; teens are self-conscious about body changes, start to pull away from their parents to build an identity of their own, and friends become more important. Privacy matters to them. [VERIFY: medlineplus_adolescent_dev (separate from their parents and make their own identity)]
- **Adults and older adults:** work, relationships and family, then retirement, loss and reflection on life.

Psychologist Erik Erikson described eight life stages, each built around a central conflict. Texts word them slightly differently, but the commonly taught pairs are trust versus mistrust (infancy), autonomy versus shame and doubt (toddler), initiative versus guilt (preschool), industry versus inferiority (school age), identity versus role confusion (adolescence), intimacy versus isolation (young adult), generativity versus stagnation (middle adult) and integrity versus despair (older adult). Use the stage as a lens, not a label: a teen working on identity, for example, may want to answer questions without a parent in the room.

<!-- FACT-CHECK: Erikson's eight stage pairs as printed | no tier-1 page in tools/refcache states them; NCBI Bookshelf (StatPearls) showed a bot check and was not used; hedged in print as commonly taught wording, no item keys on a stage name -->

## Signs of common mental health conditions (1E) {#ch03-mental-health}

An MA does not diagnose mental illness, but you are often the first to hear a symptom, and many practices use screening questionnaires at intake (Chapter 5). Recognize the patterns, document what the patient says in the patient's own words, and report to the provider. A patient who talks about suicide or self-harm is reported to the provider immediately and is not left alone.

| Condition | Patterns NIMH describes |
|---|---|
| Generalized anxiety disorder (GAD) | Excessive worry that is hard to control, present most days and lasting 6 months or longer, with symptoms such as restlessness, fatigue, poor concentration, irritability, muscle tension or sleep problems [VERIFY: nimh_gad_pub (at least 6 months)] |
| Depression | Low mood or loss of interest or pleasure, present most of each day on nearly all days and lasting 2 weeks or longer; children and teens may be irritable rather than sad [VERIFY: nimh_depression_pub (at least 2 weeks)] |
| Bipolar disorder | Clear shifts between manic episodes (extremely "up," elated, irritable or energized) and depressive episodes [VERIFY: nimh_bipolar (manic episodes; depressive episodes)] |
| Post-traumatic stress disorder (PTSD) | After a traumatic event: re-experiencing (such as flashbacks), avoidance of reminders, arousal and reactivity symptoms, and changes in thinking and mood, lasting more than 1 month [VERIFY: nimh_ptsd_pub (re-experiencing; avoidance; at least 1 month)] |
| Attention-deficit/hyperactivity disorder (ADHD) | A developmental disorder with persistent inattention, hyperactivity and impulsivity; some people have mostly one type of symptom, some both [VERIFY: nimh_adhd_pub (inattention, hyperactivity, and impulsivity)] |

## Stressors, disability and chronic illness (1E) {#ch03-stressors}

Health is shaped by more than biology. **Social determinants of health** are the conditions of the places where people grow up, live, go to school, work and grow old. Healthy People 2030 sorts them into five domains: economic stability; the social and community context; the neighborhood and built environment; access to and quality of education; and access to and quality of health care. [VERIFY: odphp_sdoh (Economic Stability; Education Access and Quality)] Job loss, unstable housing, food insecurity, lack of transportation, unsafe neighborhoods, discrimination and isolation are all stressors that make it harder to keep appointments, fill prescriptions and follow a diet. Ask about barriers without judgment and connect patients to resources (Chapter 13).

**Disability and chronic illness.** A new disability, a developmental delay or a long-term disease can bring grief for lost abilities, frustration, dependence on others, fear of being a burden, and depression or anxiety. Some people adapt well and want to do as much as they can themselves. Helpful habits:

- Speak to the patient directly, not to the companion or interpreter, and use person-first or the patient's preferred language.
- Ask before you help, and let the patient do what they can.
- Allow extra time, and adjust communication to the patient's hearing, vision and cognition (Chapter 15).
- Notice signs of depression, caregiver strain or neglect, and report them.

## Defense mechanisms (1E) {#ch03-defense-mechanisms}

Defense mechanisms are mostly unconscious ways the mind protects itself from anxiety or painful feelings. Everyone uses them; they become a problem only when they keep a patient from dealing with reality, such as skipping needed care. Psychology texts word the definitions a little differently; these are the working definitions you need for the exam.

- **Denial:** not being able or willing to accept the truth of a situation ("The test must be wrong; I feel fine"). [VERIFY: nci_glossary_pharmacology (denial)]
- **Projection:** attributing one's own unacceptable feelings to someone else ("You're the one who's angry").
- **Displacement:** redirecting feelings from their real source to a safer target, such as snapping at staff after bad news from the provider.
- **Rationalization:** giving a reasonable-sounding excuse for a behavior ("I skip my pills because they're expensive anyway").
- **Regression:** returning to behavior from an earlier stage, such as an older child who begins bed-wetting during a stressful time.
- **Repression:** unconsciously blocking out a painful memory; **suppression** is choosing to push it out of mind.
- **Reaction formation:** acting the opposite of what one feels.
- **Sublimation:** channeling an unacceptable impulse into an acceptable activity, such as turning anger into exercise.

<!-- FACT-CHECK: working definitions of projection, displacement, rationalization, regression, repression, suppression, reaction formation, sublimation | no tier-1 page in tools/refcache defines them (denial cleared from nci_glossary_pharmacology); hedged in print; distractor clauses only, no item keys on them -->

Respond with patience, not argument: acknowledge the feeling, give accurate information at the patient's pace and tell the provider when a defense is getting in the way of care.

## Grief and the end of life (1E) {#ch03-grief}

Grief is the response to a major loss: the death of a loved one, but also an incurable illness, a disability or the loss of independence. One common way to describe it is in five stages: **denial** (numbness, disbelief), **anger** (often aimed at others), **bargaining** (trying to make a deal, such as promising to change if cured), **depression** (sadness, crying) and **acceptance** (coming to terms). The stages do not always come in order, can overlap, and not everyone goes through all of them. [VERIFY: medlineplus_grief (five stages; might not occur in a specific order)] Strong feelings of grief can last a year or longer, and grief that becomes long-term depression needs the provider's attention. [VERIFY: medlineplus_grief (a year or longer)]

At the end of life, hospice and palliative care focus on comfort (Chapter 2), and advance directives guide care (Chapter 16). The MA's role: listen, let the patient and family talk, avoid false reassurance ("Everything will be fine") and clichés, respect cultural and religious practices, and refer questions about prognosis and treatment to the provider.

### Practice set: psychology (Q25-Q30)

**Q25.** During a well visit, the parent of a 15-year-old says her teen has started arguing about family rules and cares more about friends' opinions than hers. What does this behavior most likely reflect?

A. A sign of a developmental delay that needs an urgent referral
B. Separation anxiety typical of the toddler years
C. A normal part of adolescence as the teen forms an identity
D. Regression to the behavior of an earlier stage

### Answer key
**Q25: C** — Correct: adolescents normally start to pull away from their parents to build an identity of their own, and friends become more important. [VERIFY: medlineplus_adolescent_dev (separate from their parents and make their own identity)] Why not the others: A treats a typical adolescent change as a delay; B belongs to toddlers, around 18 months; D is a return to younger behavior, and seeking independence is age-appropriate.

<!-- TAG: d1 | OUTLINE: 1E | TEACH: ch03-development -->

**Q26.** Two months after a serious car crash, a patient tells the medical assistant he has vivid flashbacks of the crash and now refuses to ride in cars. Which condition do these signs most closely match?

A. Post-traumatic stress disorder
B. Attention-deficit/hyperactivity disorder
C. Bipolar disorder
D. Generalized anxiety disorder

### Answer key
**Q26: A** — Correct: flashbacks (re-experiencing) and avoiding reminders of a trauma for more than a month are PTSD symptom groups. [VERIFY: nimh_ptsd_pub (re-experiencing; avoidance; at least 1 month)] Why not the others: B is persistent inattention, hyperactivity and impulsivity, not tied to a trauma; C is shifts between manic and depressive episodes; D is broad, hard-to-control worry about many everyday things.

<!-- TAG: d1 | OUTLINE: 1E | TEACH: ch03-mental-health -->

**Q27.** A patient whose biopsy showed cancer tells the medical assistant, "The lab mixed up my sample. I feel fine, so there's no need to see the specialist." Which defense mechanism is the patient most likely using?

A. Projection
B. Denial
C. Sublimation
D. Displacement

### Answer key
**Q27: B** — Correct: denial is not being able or willing to accept the reality of a situation, here the diagnosis. [VERIFY: nci_glossary_pharmacology (denial)] Why not the others: A assigns one's own feelings to someone else; C channels a feeling into an acceptable activity; D redirects a feeling onto a safer target.

<!-- TAG: d1 | OUTLINE: 1E | TEACH: ch03-defense-mechanisms -->

**Q28.** A patient with a terminal illness says, "If I can just live until my grandson's graduation, I'll accept whatever comes after." Which stage of grief does this statement reflect?

A. Denial
B. Anger
C. Acceptance
D. Bargaining

### Answer key
**Q28: D** — Correct: bargaining is trying to strike a deal, often a promise in exchange for more time or a cure. [VERIFY: medlineplus_grief (Bargaining)] Why not the others: A is disbelief that the illness is real; B shows as blaming others; C is coming to terms with the loss, and the patient is still setting a condition.

<!-- TAG: d1 | OUTLINE: 1E | TEACH: ch03-grief -->

**Q29.** A patient has missed three appointments since losing her job and her car. She says she wants to come but cannot get to the clinic. How are these circumstances best classified?

A. Side effects of a prescribed medicine
B. A defense mechanism called rationalization, used as an excuse
C. Social determinants of health that act as stressors
D. Signs of a developmental delay

### Answer key
**Q29: C** — Correct: job loss and lack of transportation fall within the social determinants of health, such as economic stability and the built environment. [VERIFY: odphp_sdoh (Economic Stability)] Why not the others: A ties the problem to a drug when nothing suggests one; B treats a real barrier as an excuse; D describes a child who is not meeting milestones.

<!-- TAG: d1 | OUTLINE: 1E | TEACH: ch03-stressors -->

**Q30.** At intake, which description from a patient matches the pattern NIMH describes for depression and should be reported to the provider?

A. Constant worry about money, health and work for the past year, with muscle tension and restlessness
B. Low mood and lost interest in her usual activities for 3 weeks, present most of each day on nearly all days
C. Periods of very high energy and little sleep that alternate with very low moods
D. Trouble paying attention and sitting still that teachers have noted since early childhood

### Answer key
**Q30: B** — Correct: low mood or lost interest present most of each day on nearly all days, lasting 2 weeks or longer, is the pattern NIMH describes, and 3 weeks meets it. [VERIFY: nimh_depression_pub (at least 2 weeks)] Why not the others: A matches generalized anxiety disorder; C matches the manic and depressive episodes of bipolar disorder; D matches ADHD.

<!-- TAG: d1 | OUTLINE: 1E | TEACH: ch03-mental-health -->
