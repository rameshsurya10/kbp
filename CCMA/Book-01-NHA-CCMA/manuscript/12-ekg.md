<!-- drafting-notes
Chapter 12, domain d3f, 24 items, outline 3F1-3F7 (test-plan knowledge k147-k157).
Drafted 2026-10-28 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New sources this chapter (listed in tools/refcache/_pending/12-ekg.json): nhlbi_heart_tests,
medlineplus_cardiac_event_monitors, and eight PMC articles (third-party authors; used only for
procedure and tracing detail no agency page states, each cross-checked against a second source).
High-risk row 21 (electrode landmarks, paper speed, calibration) is cleared in sme/12-ekg.md.
Figures F8 (electrode placement) and F9 (waveform) are placed here; the SVGs are drawn by the
figure task (figures/src/f08-ekg-electrode-placement.svg, figures/src/f09-ekg-waveform.svg).
No fictional names. Roles only. Interval numbers are taught with "typically" and are not keyed.
-->

# Chapter 12: EKG and Cardiovascular Testing

An electrocardiogram (called an EKG or ECG) traces the heart's electrical signals so the provider can judge rate, rhythm and signs of damage. On the CCMA exam, this is the smallest domain, but its questions are practical: how to get the patient ready, where each electrode goes, how to spot and fix a bad tracing, what to do when a rhythm looks dangerous, and how to coach a patient through a Holter, event monitor or stress test. The medical assistant records the tracing and reports what looks wrong. Interpreting it is the provider's job.

Everything below is what the exam expects a CCMA to know. Your facility's policy, the device manufacturer's instructions and the provider's order govern real practice.

## Preparing the patient for an EKG (3F1) {#ch12-patient-prep}

A clean tracing starts before a single electrode goes on. Most bad recordings come from a patient who is cold, tense, moving or poorly prepped, not from a broken machine.

**Before the test.** Identify the patient with two identifiers and confirm the order. Ask about current medicines and pass the list to the provider, because some drugs change the tracing. [VERIFY: medlineplus_ekg (How to Prepare for the Test)] A patient who has just exercised or swallowed cold water should wait before the recording, since both can produce a false result. [VERIFY: medlineplus_ekg (How to Prepare for the Test)] Explain that the test is painless and that no current passes into the body; the patches may feel cool at first. [VERIFY: medlineplus_ekg (How the Test will Feel)]

**Comfort and stillness.** Keep the room and the patient warm. Shivering and any other movement distort the waves, so the patient needs to be relaxed, still and quiet while the machine records. [VERIFY: medlineplus_ekg (How the Test is Performed)] The provider or machine prompt may ask the patient to hold a breath for a few seconds.

**Positioning and draping.** The patient lies on the exam table, usually flat on the back. Clothing comes off from the waist up, and the electrodes also go on the arms and legs, so stockings or pant legs must allow access to the lower legs. Give a gown that opens in front, and drape the patient so only the sites you are working on are exposed. Close the door or curtain first. <!-- FACT-CHECK: patient lies down, removes clothing waist up, women given a gown; electrodes on chest, arms and legs | nhlbi_heart_tests.txt (Echocardiography and Electrocardiogram paragraphs); medlineplus_ekg.txt (How the Test is Performed) -->

**Skin prep.** Electrodes need firm contact with dry, clean skin. Clean each site (alcohol is common) and let it dry; lotion, oil and sweat keep the gel from making contact. Clip or shave hair where it would lift a patch. [VERIFY: medlineplus_cardiac_event_monitors (How the Test is Performed)] [VERIFY: medlineplus_ekg (shave or clip hair so patches stick)]

**Patient characteristics.** Adjust for the person in front of you:

- **Children** normally have faster resting rates than adults. A rate that would be fast for an adult can be ordinary for a toddler, so record what you see and let the provider judge it. [VERIFY: pmc1123332_abc_pediatric_ecg (normal pediatric rate falls with age)]
- **Body build and lung disease** change the size of the waves. Obesity, emphysema or fluid around the heart can make the complexes small; a thick heart wall can make them large. Small waves on such a patient are not a machine fault. [VERIFY: pmc1122339_abc_ecg_leads_rate (amplitude and tissue between electrode and heart)]
- **Tremor, pain or anxiety** produce muscle artifact. Support the limbs, help the patient get comfortable and give calm, simple instructions.
- **Skin sensitivity:** ask about allergies to tape or adhesive before placing patches, and report a rash or irritation at the sites. [VERIFY: medlineplus_holter (How to Prepare for the Test)]

### Practice set: patient preparation (Q1-Q4)

**Q1.** A patient arrives a few minutes late for a resting EKG after hurrying up three flights of stairs, and he is finishing a large cup of ice water. What should the medical assistant do?

A. Record the EKG right away so the patient's elevated heart rate is captured on the tracing
B. Ask the patient to walk in the hallway for several minutes so his heart rate settles evenly
C. Let the patient sit and rest quietly for a while before recording the tracing
D. Reschedule the test for another day because exercise has already ruined the results

### Answer key
**Q1: C** — Correct: exercise or cold water just before the test can produce a false result, so the patient rests until he is calm before the recording. [VERIFY: medlineplus_ekg (How to Prepare for the Test)] Why not the others: A records the very effect the preparation is meant to avoid; B adds more activity instead of rest; D is unnecessary because a short rest solves the problem.

<!-- TAG: d3f | OUTLINE: 3F1 | TEACH: ch12-patient-prep -->

**Q2.** The medical assistant is placing chest electrodes on a man with thick chest hair, and two patches keep lifting at the edges. What is the best next step?

A. Press each patch harder and hold it in place with extra tape across the top
B. Move those two electrodes to a nearby spot on the chest that has less hair
C. Add a second electrode on top of each loose one to improve the contact
D. Clip or shave the hair at those sites, then clean, dry and reapply

### Answer key
**Q2: D** — Correct: hair keeps the gel off the skin, so the sites are clipped or shaved, cleaned and dried, and fresh electrodes go on. [VERIFY: medlineplus_ekg (shave or clip hair so patches stick)] Why not the others: A leaves hair under the gel, so contact stays poor; B moves the electrode off its landmark and changes the lead; C stacks patches without fixing the skin contact.

<!-- TAG: d3f | OUTLINE: 3F1 | TEACH: ch12-patient-prep -->

**Q3.** The exam room is chilly, and an older patient is visibly shivering on the table while the medical assistant connects the lead wires. What should the medical assistant do before recording?

A. Cover the patient with a blanket and wait until the shivering stops
B. Record now and write "patient shivering" on the tracing for the provider
C. Raise the head of the table so the patient feels less exposed to the air
D. Ask the patient to hold her breath for the whole recording to stay still

### Answer key
**Q3: A** — Correct: shivering is movement, and any movement distorts the tracing, so the patient is warmed and relaxed before the recording starts. [VERIFY: medlineplus_ekg (How the Test is Performed)] Why not the others: B knowingly records a distorted tracing; C changes the position without stopping the tremor; D asks for an unsafe breath hold and does not stop shivering.

<!-- TAG: d3f | OUTLINE: 3F1 | TEACH: ch12-patient-prep -->

**Q4.** A female patient is scheduled for a 12-lead EKG. Which preparation protects her privacy and still gives access to every electrode site?

A. Have her keep her shirt on and slide the chest electrodes underneath it from the waist
B. Ask her to remove all clothing and lie uncovered so the sites are easy to reach
C. Leave the door slightly open so a chaperone in the hallway can see in if needed
D. Give her a front-opening gown and drape all but the sites in use

### Answer key
**Q4: D** — Correct: clothing comes off from the waist up, a front-opening gown and drape cover her, and only the sites being worked on are exposed. <!-- FACT-CHECK: clothing off waist up, gown provided | nhlbi_heart_tests.txt (Echocardiography paragraph) --> Why not the others: A hides the landmarks, so chest electrodes may be misplaced; B exposes far more than the test needs; C breaks privacy instead of protecting it.

<!-- TAG: d3f | OUTLINE: 3F1 | TEACH: ch12-patient-prep -->

## Leads and electrode placement (3F2) {#ch12-leads-placement}

Two words get mixed up on the exam. An **electrode** is the sticky patch on the skin. A **lead** is a view of the heart's electrical activity that the machine builds from one or more electrodes. A standard 12-lead EKG uses **10 electrodes**: four on the limbs and six on the chest. [VERIFY: pmc8346990_biosignal_artifacts (12-lead ECG: 4 limb and 6 thorax electrodes)] [VERIFY: medlineplus_stress_test (How the Test is Performed)]

**Limb electrodes.** One goes on each arm and each leg, and each wire is labeled for its limb: RA (right arm), LA (left arm), RL (right leg) and LL (left leg). The right leg electrode serves as the reference, or ground. [VERIFY: pmc8346990_biosignal_artifacts (right foot as reference electrode)] The machine combines the limb electrodes into six **limb leads**: leads I, II and III plus the three leads named aVR, aVL and aVF. Together they look at the heart from the front, as if on an upright sheet of glass. [VERIFY: pmc1122339_abc_ecg_leads_rate (six limb leads)] Swapping two limb wires does not hurt the patient, but it produces a misleading tracing, so match each label to its limb every time.

**Chest (precordial) electrodes.** The six chest electrodes create leads V1 through V6, which look across the chest as if on a level slice through the body. Find the landmarks by feel, counting down the spaces between the ribs (the intercostal spaces) from the top of the sternum:

| Electrode | Location |
|---|---|
| V1 | 4th intercostal space, just right of the sternum |
| V2 | 4th intercostal space, just left of the sternum |
| V3 | Midway between V2 and V4 |
| V4 | 5th intercostal space, on the midclavicular line |
| V5 | Anterior axillary line, level with V4 |
| V6 | Midaxillary line, level with V4 |

[VERIFY: pmc1122339_abc_ecg_leads_rate (position of the six chest electrodes)] [VERIFY: pmc8245052_prone_supine_ecg (V1 and V2 fourth space, V4 and V6 fifth space)]

Place V4 before V3, because V3 sits halfway between V2 and V4. V5 and V6 follow V4's level straight around the side of the chest. Electrodes placed a space too high or too low change the shape of the waves, so measure by the ribs every time instead of guessing from body shape.

![Figure F8. Electrode placement for a 12-lead EKG: chest electrodes V1 to V6 with their rib-space and line landmarks, and the four limb electrodes RA, LA, RL and LL.](../figures/src/f08-ekg-electrode-placement.svg "Figure F8"){width=6.5in}

*Figure: original illustration by the author.*

As Figure F8 shows, the chest electrodes curve from the sternum around to the side, and V4 through V6 stay on one horizontal line.

**Which leads see which wall.** You will not interpret, but the exam may ask which leads look at which part of the heart: II, III and aVF view the bottom (inferior) wall; V1 to V4 view the front (anterior) wall; the side (lateral) wall is seen by leads I and aVL and by V5 and V6. [VERIFY: pmc1122339_abc_ecg_leads_rate (anatomical relationships of the leads)] Lead II usually shows the P wave well, so it is the most common lead for a longer rhythm strip. [VERIFY: pmc1122339_abc_ecg_leads_rate (rhythm strip)]

### Practice set: leads and electrodes (Q5-Q8)

**Q5.** Where does the medical assistant place the V1 electrode for a 12-lead EKG?

A. Fifth intercostal space on the left midclavicular line
B. Fourth intercostal space just to the right of the sternum
C. Fourth intercostal space just to the left side of the sternum
D. Fifth intercostal space on the left midaxillary line

### Answer key
**Q5: B** — Correct: V1 sits in the fourth intercostal space at the right edge of the sternum. [VERIFY: pmc1122339_abc_ecg_leads_rate (V1 position)] Why not the others: A is the V4 position; C is the V2 position; D is the V6 position.

<!-- TAG: d3f | OUTLINE: 3F2 | TEACH: ch12-leads-placement -->

**Q6.** While placing chest electrodes, the medical assistant has finished V1 and V2. Which landmark should guide the placement of V4?

A. Fourth intercostal space at the left edge of the sternum
B. Midway between the V2 electrode and the left armpit
C. Anterior axillary line at the level of the V2 electrode
D. Fifth intercostal space on the left midclavicular line

### Answer key
**Q6: D** — Correct: V4 goes in the fifth intercostal space on the midclavicular line, and V3, V5 and V6 are then placed in relation to it. [VERIFY: pmc1122339_abc_ecg_leads_rate (V4 position)] Why not the others: A is where V2 already sits; B is not a standard landmark for any chest electrode; C mixes V5's line with the wrong rib space.

<!-- TAG: d3f | OUTLINE: 3F2 | TEACH: ch12-leads-placement -->

**Q7.** A new medical assistant asks how many electrodes are attached to the patient for a standard 12-lead EKG. What is the correct number?

A. 6 electrodes
B. 10 electrodes
C. 12 electrodes
D. 14 electrodes

### Answer key
**Q7: B** — Correct: 4 limb electrodes + 6 chest electrodes = 10 electrodes, and the machine builds 12 leads from them. [VERIFY: pmc8346990_biosignal_artifacts (4 limb and 6 thorax electrodes, total of 10)] Why not the others: A counts only the chest electrodes; C confuses the number of leads with the number of electrodes; D adds patches that a standard 12-lead does not use.

<!-- TAG: d3f | OUTLINE: 3F2 | TEACH: ch12-leads-placement -->

**Q8.** Which limb electrode serves as the reference (ground) electrode in a standard 12-lead EKG?

A. Right arm electrode
B. Left arm electrode
C. Right leg electrode
D. Left leg electrode

### Answer key
**Q8: C** — Correct: the right leg electrode acts as the reference, or ground, electrode. [VERIFY: pmc8346990_biosignal_artifacts (right foot as reference electrode)] Why not the others: A is a recording electrode on the right arm that helps build the limb leads; B is a recording electrode on the left arm that helps build the limb leads; D is a recording electrode on the left leg that helps build the limb leads.

<!-- TAG: d3f | OUTLINE: 3F2 | TEACH: ch12-leads-placement -->

## Performing the EKG and fixing artifacts (3F3) {#ch12-performing}

**Supplies.** Have these ready before the patient undresses: the EKG machine with charged battery or power, clean lead wires, a sealed package of electrodes, EKG paper loaded in the machine, alcohol pads or skin-prep wipes, gauze, a razor or clippers, a gown and drape, and tape if the facility uses it.

**Steps at a glance.**

1. Wash hands, identify the patient with two identifiers, and explain the test.
2. Enter the patient's identifying information into the machine.
3. Position, gown and drape the patient; prep the skin.
4. Apply the 10 electrodes and attach each labeled lead wire to its matching electrode, letting the wires lie without tension or loops.
5. Ask the patient to lie still, breathe normally and not talk.
6. Check the tracing on the screen, fix any artifact, then record.
7. Check that the printed or saved tracing is readable and labeled, remove the electrodes, wipe off any gel and help the patient dress.

**Artifacts** are marks on the tracing that do not come from the heart. They can hide real changes or imitate a dangerous rhythm, so the medical assistant's main job during the recording is to recognize them and remove the cause. [VERIFY: pmc13198073_ecg_artifacts_mimics (motion, tremors, poor contact, interference)]

| Artifact | What it looks like | Usual cause | Fix |
|---|---|---|---|
| Muscle (somatic) tremor | Irregular, jagged fuzz over the waves | Shivering, tensing, talking, tremor, moving | Warm and relax the patient, support the limbs, ask for stillness and quiet |
| Wandering baseline | The whole line drifts slowly up and down | Breathing, loose patches, lotion or sweat under the gel | Re-clean and dry the skin, replace loose electrodes, check that wires are not pulling |
| Electrical (AC) interference | Even, regular thick fuzz along the line | Nearby electrical devices or power cords (60-cycle current in the US) | Move or unplug nearby devices, keep wires untangled and away from cords |
| Interrupted baseline | Sudden gaps, spikes or a flat line in one or more leads | A detached electrode or a broken lead wire | Reattach the electrode or replace the damaged wire |

[VERIFY: pmc8346990_biosignal_artifacts (power line interference 60 Hz in the USA; baseline wander from breathing and electrode-skin changes; myopotentials)] [VERIFY: pmc12929211_ecg_procedure_quality (poor contact, dried gel, broken lead wires, electromagnetic interference)]

A good habit: when only one or a few leads look bad, look first at the electrodes and wires that build those leads. When every lead looks bad at once, look at the patient (movement, cold) or the room (electrical devices).

### Practice set: performing the EKG and artifacts (Q9-Q12)

**Q9.** During a resting EKG, the tracing shows irregular, jagged fuzz over all the waves. The patient is chatting about her weekend and clenching her hands. What should the medical assistant do?

A. Turn up the machine's speed setting so the fuzz is spread out and easier to read
B. Ask her to relax her hands at her sides, stay quiet and breathe normally, then record again
C. Replace every electrode with a new one from a different package
D. Move the chest electrodes one rib space lower so they are farther from the muscles

### Answer key
**Q9: B** — Correct: talking and tensing create muscle artifact, so the patient relaxes, stays still and quiet, and the tracing is repeated. [VERIFY: pmc8346990_biosignal_artifacts (myopotentials from muscle activity)] Why not the others: A changes the paper speed and distorts every measurement instead of removing the cause; C replaces patches that are not the problem; D moves electrodes off their landmarks and changes the leads.

<!-- TAG: d3f | OUTLINE: 3F3 | TEACH: ch12-performing -->

**Q10.** The baseline of a tracing slowly drifts up and down. The patient applied body lotion after showering this morning. What is the most likely fix?

A. Unplug the fan and the phone charger near the exam table
B. Ask the patient to hold her breath for the entire recording time
C. Clean the lotion off the sites, dry them and apply new electrodes
D. Switch the patient to a sitting position so she breathes more slowly

### Answer key
**Q10: C** — Correct: lotion under the gel weakens the electrode-skin contact, which lets the baseline wander, so the sites are cleaned, dried and given fresh electrodes. [VERIFY: pmc8346990_biosignal_artifacts (baseline wander and the electrode-skin interface)] [VERIFY: medlineplus_cardiac_event_monitors (keep skin free of oils and creams)] Why not the others: A treats electrical interference, which looks like even fuzz instead of a drifting line; B asks for an unsafe, unrealistic breath hold; D changes position without fixing the contact problem.

<!-- TAG: d3f | OUTLINE: 3F3 | TEACH: ch12-performing -->

**Q11.** A tracing shows a steady, evenly spaced thick fuzz along the baseline in every lead. The patient is lying still and relaxed. A space heater and a phone charger are plugged in beside the table. What should the medical assistant do first?

A. Ask the patient to stop moving and breathe more slowly
B. Unplug the nearby devices and keep the wires away from their cords
C. Replace the right leg electrode with a new one
D. Print the tracing as it is and mark it "artifact present" for the provider

### Answer key
**Q11: B** — Correct: even, regular fuzz in a still patient points to electrical interference from nearby devices, so those are turned off and the wires are kept away from cords. [VERIFY: pmc8346990_biosignal_artifacts (power line interference)] Why not the others: A treats muscle artifact in a patient who is already still; C replaces a patch without removing the interference source; D sends an unreadable tracing instead of fixing it.

<!-- TAG: d3f | OUTLINE: 3F3 | TEACH: ch12-performing -->

**Q12.** On the screen, the lead II tracing keeps dropping to a flat line and then returning, while the other leads look clean. What should the medical assistant check?

A. Whether the patient is cold, because shivering causes a flat line in a single lead
B. The electrodes and wires that build lead II, for a loose patch or bad wire
C. Whether a cell phone in the room is causing the flat line in that lead
D. The paper supply, because a low roll makes one lead drop out

### Answer key
**Q12: B** — Correct: an intermittent flat line in one lead suggests a detached electrode or broken wire in the electrodes that build that lead. [VERIFY: pmc12929211_ecg_procedure_quality (poor contact or displacement interrupts the signal, broken lead wires)] Why not the others: A describes muscle artifact, which adds fuzz rather than a flat line; C produces regular fuzz instead of dropouts; D does not cause one lead to vanish from the screen.

<!-- TAG: d3f | OUTLINE: 3F3 | TEACH: ch12-performing -->

## Waveforms, intervals and the EKG paper (3F4) {#ch12-waveforms}

**The paper grid.** EKG paper is printed in small boxes 1 mm wide, grouped into large boxes of five small boxes each. At the standard speed of 25 mm per second, one small box equals 0.04 second and one large box equals 0.2 second, so five large boxes make one second. [VERIFY: pmc1122339_abc_ecg_leads_rate (paper speed and box durations)] Up and down, the boxes measure voltage: at the standard setting, 1 mV moves the line up 10 mm, so each small box is 0.1 mV. [VERIFY: pmc1122339_abc_ecg_leads_rate (calibration, 1 mV = 1 cm)]

**One heartbeat on paper.** A normal beat draws a set of waves:

- **P wave:** the small first bump; the atria depolarize (the electrical signal spreads through the upper chambers). [VERIFY: pmc12781007_ecg_interpretation (P waves represent atrial depolarization)]
- **QRS complex:** the tall, narrow spike; the ventricles depolarize. [VERIFY: pmc12781007_ecg_interpretation (QRS reflects ventricular depolarization)]
- **T wave:** the rounded bump after the QRS; the ventricles repolarize (recover) before the next beat. [VERIFY: pmc12781007_ecg_interpretation (ST segment and T wave, ventricular repolarization)]

The parts between and across the waves have names too:

- **PR interval:** measured from where the P wave begins to where the QRS begins. In adults it is typically about 0.12 to 0.2 second (120 to 200 milliseconds). [VERIFY: pmc12781007_ecg_interpretation (normal PR interval in adults)]
- **QRS duration:** typically no more than about 0.12 second in adults. [VERIFY: pmc12781007_ecg_interpretation (normal QRS duration)]
- **ST segment:** the stretch from the end of the QRS to the start of the T wave; the provider checks whether it sits above or below the baseline.
- **QT interval:** measured from where the QRS begins until the T wave ends; it changes with heart rate, so the provider uses a corrected value. [VERIFY: pmc12781007_ecg_interpretation (QT interval measured QRS start to T end)]

Normal values differ a little from source to source and by age, and the provider judges them. Your job is to know what each part represents and to report a tracing that looks different from the usual pattern.

![Figure F9. One normal beat on EKG grid paper, labeling the P wave, QRS complex, T wave, PR interval, ST segment and QT interval, with small and large boxes marked.](../figures/src/f09-ekg-waveform.svg "Figure F9"){width=6.5in}

*Figure: original illustration by the author.*

Figure F9 labels each part of one beat on the grid.

**Estimating the heart rate.** When the rhythm is regular, count the large boxes between two R waves (the peaks of two QRS complexes) and divide 300 by that number. When the rhythm is irregular, count the QRS complexes in a 10-second strip (50 large boxes) and multiply by 6. [VERIFY: pmc1122339_abc_ecg_leads_rate (rate from large squares into 300; irregular rhythm count in 10 seconds x 6)] A resting adult rate is typically about 60 to 100 beats per minute. [VERIFY: medlineplus_ekg (Normal Results)]

### Practice set: waveforms and the paper (Q13-Q15)

**Q13.** A patient watching the monitor asks what the small rounded bump just before each tall spike means. Which event does that wave show?

A. The ventricles recovering after they contract
B. The ventricles depolarizing as they start to contract
C. The pause while the signal travels to the lower chambers
D. The atria depolarizing as the signal spreads through them

### Answer key
**Q13: D** — Correct: the P wave comes before the QRS complex and represents atrial depolarization. [VERIFY: pmc12781007_ecg_interpretation (P waves represent atrial depolarization)] Why not the others: A is the T wave, which follows the spike; B is the QRS complex, the tall spike itself; C describes the flat stretch inside the PR interval, not a wave.

<!-- TAG: d3f | OUTLINE: 3F4 | TEACH: ch12-waveforms -->

**Q14.** The EKG machine runs at the standard paper speed. How much time does one large box represent?

A. 0.08 second
B. 0.12 second
C. 0.2 second
D. 0.4 second

### Answer key
**Q14: C** — Correct: each small box is 0.04 second, and a large box holds five small boxes, so 5 x 0.04 = 0.2 second. [VERIFY: pmc1122339_abc_ecg_leads_rate (large square 0.2 s at 25 mm/s)] Why not the others: A is two small boxes; B is three small boxes; D is two large boxes.

<!-- TAG: d3f | OUTLINE: 3F4 | TEACH: ch12-waveforms -->

**Q15.** On a regular rhythm strip recorded at standard speed, there are 5 large boxes between one R wave and the next. What is the estimated heart rate?

A. 60 bpm
B. 75 bpm
C. 100 bpm
D. 150 bpm

### Answer key
**Q15: A** — Correct: for a regular rhythm, divide 300 by the number of large boxes between R waves, so 300 / 5 = 60 bpm. [VERIFY: pmc1122339_abc_ecg_leads_rate (count large squares between R waves, divide into 300)] Why not the others: B would need 4 large boxes; C would need 3 large boxes; D would need 2 large boxes.

<!-- TAG: d3f | OUTLINE: 3F4 | TEACH: ch12-waveforms -->

## Abnormal and emergent rhythms versus artifact (3F4) {#ch12-emergent-rhythms}

An arrhythmia (also called a dysrhythmia) is a heartbeat that is too slow, too fast or irregular. The medical assistant does not diagnose rhythms, but the exam expects you to recognize the dangerous ones and act fast.

| Rhythm | What the exam expects you to recognize |
|---|---|
| Bradycardia | Resting adult rate typically below 60 bpm; can be normal in some fit young people |
| Tachycardia | Resting adult rate typically above 100 bpm |
| Atrial fibrillation | No clear P waves, a wavy baseline, and QRS complexes at irregular spacing |
| Ventricular tachycardia | Fast, regular, wide complexes from the ventricles; can turn into ventricular fibrillation |
| Ventricular fibrillation | Chaotic, quivering line with no recognizable complexes; the heart is not pumping |

[VERIFY: nhlbi_arrhythmias (bradycardia, tachycardia, ventricular tachycardia, ventricular fibrillation)] [VERIFY: pmc1122515_abc_atrial_arrhythmias (atrial fibrillation: absent P waves, f waves, irregular ventricular complexes)]

Ventricular fibrillation leads to cardiac arrest, and death can follow within minutes without treatment. [VERIFY: nhlbi_arrhythmias (Ventricular fibrillation)] Ventricular tachycardia that lasts more than a few seconds can lead to it. These are the emergent rhythms.

**Look at the patient before the paper.** Artifact can look exactly like a dangerous rhythm, and a recording has been misread as an arrhythmia because of signal interference. [VERIFY: pmc13198073_ecg_artifacts_mimics (artifact mistaken for atrial fibrillation)] So the first move is always the same: check the patient.

- **Patient alert, talking, normal color:** the chaotic line is almost certainly artifact. Reassure the patient, find the cause (movement, loose electrode, interference), fix it and record again.
- **Patient unresponsive, not breathing normally:** this is an emergency. Summon help, trigger your facility's emergency response, start CPR and use the AED as your facility's policy and your training direct (Chapter 8 covers the steps).
- **Patient awake but the tracing shows a new rhythm that looks abnormal** (very fast, very slow, irregular), or the patient reports chest pain, palpitations, dizziness or shortness of breath: stay with the patient and tell the provider right away. Do not remove the electrodes or send the patient out before the provider sees the tracing.

### Practice set: abnormal rhythms and artifact (Q16-Q17)

**Q16.** Halfway through a resting EKG, the screen suddenly shows a chaotic, wavy line in every lead. The patient is sitting up on one elbow and asking how much longer the test will take. What should the medical assistant do first?

A. Treat it as likely movement artifact: settle the patient and check the electrodes
B. Call for the emergency response team and bring the AED to the room
C. Print the tracing immediately and take it to the provider as a fatal rhythm
D. Disconnect the machine and tell the patient the whole test must be repeated another day

### Answer key
**Q16: A** — Correct: a patient who is awake and talking is not in ventricular fibrillation, so the chaotic line is artifact from movement, and the fix is to settle the patient and check the electrodes. [VERIFY: pmc13198073_ecg_artifacts_mimics (artifacts can mimic arrhythmia)] Why not the others: B treats the paper instead of the patient, who is clearly responsive; C reports artifact as a rhythm; D abandons a test that only needs the patient to lie still.

<!-- TAG: d3f | OUTLINE: 3F4 | TEACH: ch12-emergent-rhythms -->

**Q17.** During an EKG, a patient suddenly slumps over and does not respond. The monitor shows a chaotic quivering line with no recognizable complexes. What should the medical assistant do?

A. Check every electrode and lead wire for a loose connection, then record the tracing again
B. Print the tracing and place it in the provider's inbox for review at the end of the day
C. Ask the patient to lie still and breathe normally so the artifact clears from the screen
D. Call for help, activate emergency response, and start CPR and the AED per policy

### Answer key
**Q17: D** — Correct: an unresponsive patient with a quivering, chaotic tracing fits ventricular fibrillation, which leads to cardiac arrest within minutes, so the MA calls for help and starts CPR and the AED per policy. [VERIFY: nhlbi_arrhythmias (Ventricular fibrillation)] Why not the others: A treats a real emergency as an equipment problem; B delays care for a life-threatening rhythm; C speaks to a patient who cannot respond.

<!-- TAG: d3f | OUTLINE: 3F4 | TEACH: ch12-emergent-rhythms -->

## Ambulatory monitoring and stress testing (3F5) {#ch12-ambulatory}

Some rhythm problems come and go, or appear only with effort, so a 10-second resting EKG misses them. Portable monitors record the heart over days or weeks during normal life. [VERIFY: nhlbi_heart_tests (Holter and event monitors)]

**Holter monitor.** A small battery recorder, wired to chest electrodes, records the heart continuously, typically for 24 to 48 hours. [VERIFY: medlineplus_holter (worn for 24 to 48 hours)] The medical assistant preps the skin, places the electrodes firmly and teaches the patient to:

- Shower or bathe before the monitor goes on, because the device must stay dry while worn. [VERIFY: medlineplus_holter (shower before; do not let the monitor get wet)]
- Keep a diary of activities and symptoms with the times, so the provider can match each symptom to the recording. [VERIFY: medlineplus_holter (keep a diary)]
- Carry on with normal activities.
- Stay away from electric blankets, magnets, metal detectors and high-voltage areas. [VERIFY: medlineplus_holter (avoid electric blankets, high-voltage areas, magnets, metal detectors)]
- Know how to reattach a patch that loosens and whom to call if the monitor stops early. [VERIFY: medlineplus_holter (How to Prepare for the Test)]

**Event monitor.** Used when symptoms happen less often than daily; worn for weeks, up to about 30 days. [VERIFY: medlineplus_cardiac_event_monitors (up to 30 days)] The patient presses a button when symptoms start. A loop-memory monitor records constantly without saving, then keeps the tracing from just before, during and after the button press; some types start recording on their own when they detect an abnormal rhythm. [VERIFY: medlineplus_cardiac_event_monitors (Loop memory monitor)] The patient keeps a symptom diary and sends recordings as the monitoring service instructs. A wireless patch recorder may be worn on the chest for about 14 days. [VERIFY: medlineplus_cardiac_event_monitors (Patch recorders)]

**Exercise stress test.** The patient walks on a treadmill or pedals a stationary bike while an EKG and blood pressure are monitored; the workload rises every few minutes. [VERIFY: medlineplus_stress_test (How the Test is Performed)] A patient who cannot exercise may receive a medicine that makes the heart work harder instead. [VERIFY: nhlbi_heart_tests (Stress test)] Preparation the MA teaches, per the provider's instructions:

- Wear comfortable shoes and loose clothing.
- Typically, nothing to eat, no smoking and no caffeine or alcohol for at least 3 hours before, and often no caffeine (coffee, tea, sodas, chocolate) for 24 hours. [VERIFY: medlineplus_stress_test (How to Prepare for the Test)]
- Ask the provider which regular medicines to take that day; never stop a medicine without the provider's direction. [VERIFY: medlineplus_stress_test (How to Prepare for the Test)]

**Signs of distress during testing.** Watch the patient, not just the screen. Chest pain or discomfort, dizziness, palpitations, shortness of breath, a worrying rise or fall in blood pressure, rapid or labored breathing, pale or sweaty skin, or leg pain that stops the patient are reasons to alert the provider at once; the test stops when such signs appear or the patient is too tired to go on. [VERIFY: medlineplus_stress_test (test continues until; symptoms)] After exercise, the patient is monitored until heart rate and blood pressure return toward baseline, typically 10 to 15 minutes. [VERIFY: medlineplus_stress_test (monitored for 10 to 15 minutes)]

### Practice set: ambulatory monitoring and stress tests (Q18-Q20)

**Q18.** The medical assistant has just applied a Holter monitor. Which instruction belongs in the patient teaching?

A. Write down your activities and any symptoms, with the times, while wearing it
B. Take a shower each morning as usual, because the recorder is sealed against water
C. Rest in bed as much as possible so the recording is not disturbed by activity
D. Use an electric blanket at night to keep the electrodes warm and attached

### Answer key
**Q18: A** — Correct: the diary lets the provider match each symptom and activity to the recording. [VERIFY: medlineplus_holter (keep a diary)] Why not the others: B gets a monitor wet that must stay dry; C defeats the purpose of recording normal daily activity; D adds a device the patient is told to avoid.

<!-- TAG: d3f | OUTLINE: 3F5 | TEACH: ch12-ambulatory -->

**Q19.** A patient's palpitations happen only a few times a month. The provider orders a cardiac event monitor. Which explanation should the medical assistant give?

A. The device records every heartbeat for exactly one day and is then returned to the office
B. The device is worn only during office visits so the provider can watch the recording live
C. Press the button when symptoms start so it saves the tracing around that moment
D. Leave the device switched off at home and turn it on only after the symptoms have gone away

### Answer key
**Q19: C** — Correct: an event monitor is worn for weeks, and pressing the button saves the tracing from shortly before, during and after the symptoms. [VERIFY: medlineplus_cardiac_event_monitors (Loop memory monitor)] Why not the others: A describes a short continuous recording that would likely miss rare symptoms; B ignores that the monitor is worn during daily life at home; D records only after the symptoms have ended.

<!-- TAG: d3f | OUTLINE: 3F5 | TEACH: ch12-ambulatory -->

**Q20.** During a treadmill stress test, the patient says his chest feels tight and he is dizzy, and he looks pale and sweaty. What should the medical assistant do?

A. Encourage him to keep walking until he reaches his target heart rate
B. Lower the treadmill incline and keep the test running without telling anyone
C. Alert the provider at once, because these are signs of distress
D. Record the symptoms in the chart after the test is finished and the patient leaves

### Answer key
**Q20: C** — Correct: chest pain, dizziness and pale, sweaty skin are reasons to stop and get the provider at once. [VERIFY: medlineplus_stress_test (test continues until chest pain or concerning blood pressure change)] Why not the others: A pushes a patient who is showing warning signs; B changes the workload without informing the provider; D delays reporting until after a possible emergency.

<!-- TAG: d3f | OUTLINE: 3F5 | TEACH: ch12-ambulatory -->

## Transmitting and reporting results (3F6) {#ch12-transmit}

After the recording, the provider reviews the tracing. [VERIFY: medlineplus_ekg (How the Test is Performed)] Before it leaves your hands:

- **Check the identification.** The tracing must carry the right patient's name and a second identifier, the date and time, and any facility-required details (for example, the ordering provider). If the machine still shows the previous patient's information, correct it before the tracing is saved or sent. A mislabeled EKG can lead to wrong care for two patients.
- **Note anything that affects reading.** Record conditions such as a patient who could not lie flat, a known tremor, or a lead placed in a different spot because of a dressing or amputation, as your facility's policy directs.
- **Send it the approved way.** Transmit the tracing to the electronic health record or file the paper copy in the chart, and route it to the provider for review. If the tracing showed a rhythm that looked abnormal, tell the provider directly, in person or by phone, rather than relying on the inbox alone.
- **Stay in your lane with the patient.** If the patient asks whether the EKG is normal, explain that the provider reviews the results and will discuss them. Do not read the tracing to the patient.

<!-- FACT-CHECK: provider reviews results; data transmission failures listed as a procedural problem | medlineplus_ekg.txt (How the Test is Performed); pmc12929211_ecg_procedure_quality.txt (data transmission failures) -->

### Practice set: transmitting results (Q21-Q22)

**Q21.** While the medical assistant removes the electrodes, the patient asks, "So, does my heart look normal?" What is the best response?

A. "The provider reviews every EKG and will go over your results with you."
B. "It looked fine to me, so you have nothing to worry about today."
C. "I saw a few odd beats, so you may need to see a heart specialist."
D. "I am not allowed to say anything, so please do not ask me about it."

### Answer key
**Q21: A** — Correct: the provider reviews the tracing and discusses results, so the MA explains that process without interpreting. [VERIFY: medlineplus_ekg (provider reviews the test results)] Why not the others: B interprets the tracing, which is beyond the MA's scope; C both interprets and alarms the patient; D shuts the patient down instead of explaining what happens next.

<!-- TAG: d3f | OUTLINE: 3F6 | TEACH: ch12-transmit -->

**Q22.** After printing a 12-lead EKG, the medical assistant notices that the tracing header shows the name of the patient tested before this one. What should the medical assistant do?

A. Cross out the name on the printout and write the correct name in ink
B. Transmit the tracing as it is and send a note to the provider about the name
C. Save the tracing to the previous patient's record, since that is the name it shows
D. Correct the patient identifiers, then save or repeat the tracing before sending

### Answer key
**Q22: D** — Correct: the tracing must carry the right patient's identifiers before it is saved or transmitted, so the information is corrected and the tracing is saved or repeated. <!-- FACT-CHECK: identification on tracing before transmission; data transmission failures | pmc12929211_ecg_procedure_quality.txt (data information asymmetry, transmission failures) --> Why not the others: A leaves the electronic record mislabeled; B sends a mislabeled tracing into the record; C files one patient's heart tracing in another patient's chart.

<!-- TAG: d3f | OUTLINE: 3F6 | TEACH: ch12-transmit -->

## Calibration, supplies and equipment care (3F7) {#ch12-equipment}

**Calibration (standardization).** At the standard setting, 1 mV of signal moves the line up 10 mm, which is two large boxes. [VERIFY: pmc1122339_abc_ecg_leads_rate (calibration, 1 mV = 1 cm)] Most machines print a small rectangular calibration mark at the start of the tracing; at standard settings, it stands 10 mm tall. If the mark is a different height, the voltage of every wave is scaled differently, so note the setting for the provider or correct it as the manufacturer's instructions direct. Standard paper speed is 25 mm per second; some countries use 50 mm per second as their standard instead, which stretches every wave, so check the speed before the tracing is saved. [VERIFY: pmc1122339_abc_ecg_leads_rate (standard paper speed 25 mm/s; some countries use 50 mm/s)]

**Keeping the equipment ready.** Equipment problems cause artifact and delays. [VERIFY: pmc12929211_ecg_procedure_quality (aging, broken or tangled lead wires; low battery; dried conductive gel; daily inspection)]

- Store electrodes sealed in their package, and check the expiration date. Electrodes with dried gel make poor contact; discard them.
- Inspect lead wires for cracks, breaks and loose clips, and keep them untangled when stored.
- Keep the battery charged or the machine plugged in between patients, and keep paper stocked.
- Clean the machine and lead wires between patients as the manufacturer and your infection-control policy direct.
- Follow your facility's maintenance schedule and log; tag and remove from use any machine that fails its check.

### Practice set: calibration and equipment (Q23-Q24)

**Q23.** At standard calibration, how tall should the calibration mark at the start of an EKG tracing be?

A. 5 mm
B. 10 mm
C. 20 mm
D. 25 mm

### Answer key
**Q23: B** — Correct: standard calibration makes 1 mV move the line 10 mm, so the mark stands 10 mm (two large boxes) tall. [VERIFY: pmc1122339_abc_ecg_leads_rate (1 mV moves the stylus 1 cm)] Why not the others: A is half-standard height; C is double-standard height; D confuses the paper speed in millimeters per second with the calibration height.

<!-- TAG: d3f | OUTLINE: 3F7 | TEACH: ch12-equipment -->

**Q24.** While setting up for an EKG, the medical assistant finds an open package of electrodes in the drawer. The gel on the patches is dry and stiff. What should the medical assistant do?

A. Discard them and use new ones from a sealed, unexpired package
B. Moisten the dry gel with water so the patches will stick to the skin
C. Use the dry electrodes on the limbs only, where contact matters less
D. Use them as they are and add tape over each patch to improve contact

### Answer key
**Q24: A** — Correct: dried gel makes poor contact and causes artifact, so the electrodes are discarded and replaced from a sealed, unexpired package. [VERIFY: pmc12929211_ecg_procedure_quality (dried conductive gel causes poor contact)] Why not the others: B improvises with water instead of using a working electrode; C wrongly assumes limb electrodes need less contact; D tapes over the problem without restoring gel contact.

<!-- TAG: d3f | OUTLINE: 3F7 | TEACH: ch12-equipment -->
