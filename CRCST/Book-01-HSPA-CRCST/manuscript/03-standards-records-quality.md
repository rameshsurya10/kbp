<!-- drafting-notes
Chapter 3, section s1, 45 items, outline 1.III.A-B, 1.IV.A-C, 1.V.A-B. Figures: none.
Drafted 2026-11-03 per WRITER-BRIEF.md. Every VERIFY names a file in tools/refcache/.
New sources (tools/refcache/_pending/03-standards-records-quality.json): eCFR 42 CFR 482.21, 482.24, 488.5;
29 CFR 1904.29, 1904.33; 21 CFR 860.3; AHRQ workflow toolkit pages (Lean, Six Sigma, root cause analysis);
CMS QAPI PDSA template and Five Elements. Also cites va_vha_directive_1116 and osha_etool_csupply_chemicals
(cached by other chapter writers). AAMI and AORN are named only; no value is keyed on them.
Calculation items: tray audit percent, fill rate percent, OSHA 300 Log retention year, training record year.
No fictional names; roles only.
-->

# Chapter 3: Regulations, Standards, Records and Quality

Sterile processing runs on rules that come from many directions. Some are federal law, some are consensus standards written by professional bodies, and some are your own department's policies. On top of the rules sits a paper trail: load records, test results, training files and incident reports that prove the work was done right, and that let the department trace a problem back to its source when something goes wrong. The last piece is quality, meaning how a department measures its own performance and gets better at it.

This chapter sorts out who makes which rules, what records a central service department keeps and why, and how quality programs work. The material below is what a central service technician is expected to know for the exam. In daily practice, the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern what you do.

## Federal and state regulations (1.III.A) {#ch03-regulations}

**Regulation, standard, guideline, policy.** A *regulation* is a rule an agency issues under a law, and it carries legal force. A *standard* is a document written by experts, usually through a consensus process, that describes good practice. A *guideline* is an evidence-based recommendation, such as the ones published by the CDC. A *policy* is your own facility's written rule, and it often adopts parts of the other three. Knowing which is which tells you what you must do and what you should do.

**FDA: the devices and the instructions.** The Food and Drug Administration (FDA) regulates medical devices, which includes surgical instruments, sterilizers, chemical and biological indicators, washer-disinfectors and sterilization wraps. FDA sorts devices into three classes by risk. Class I devices are held only to general controls, such as rules against adulteration and misbranding. [VERIFY: ecfr_21cfr860_3 (Class I definition)] Class II devices add special controls such as performance standards. [VERIFY: ecfr_21cfr860_3 (Class II definition)] A steam sterilizer, for example, is a Class II device. [VERIFY: ecfr_21cfr880_6880 ((b) Classification)] Class III devices are the highest-risk group and must win premarket approval from FDA before they reach the market. [VERIFY: ecfr_21cfr860_3 (Class III definition)]

The device manufacturer, not the hospital, is responsible for labeling that tells users how to prepare a reusable device for its next use. [VERIFY: fda_reprocessing_guidance_pdf (Scope (manufacturers responsible for labeling))] FDA's reprocessing guidance asks manufacturers to make those instructions meet six criteria, among them that the instructions be comprehensive, technically feasible and understandable. [VERIFY: fda_reprocessing_guidance_pdf (VI. Six criteria for reprocessing instructions)] That is why the IFU is the starting point for every cleaning, packaging and sterilizing decision you make.

**FDA and EPA: who regulates which chemical.** The two agencies split chemical germicides by where they are used. FDA clears liquid chemical sterilants and high-level disinfectants meant for critical and semicritical devices, while the Environmental Protection Agency (EPA) registers disinfectants used on noncritical environmental surfaces such as countertops and carts. [VERIFY: cdc_ds_regulatory_framework (EPA and FDA)] Under the federal pesticide law, every EPA-registered product label states that using the product in a way the label does not allow breaks federal law. [VERIFY: cdc_ds_regulatory_framework (EPA and FDA (FIFRA labeling))] Diluting a surface disinfectant more than the label says, or cutting its contact time short, is a misuse of the product, not a shortcut.

**FDA recalls.** When a marketed device violates the laws FDA enforces, the firm removes or corrects it in a *recall*. FDA classes recalls by health hazard. Class I is the most serious: use of the product is reasonably likely to cause serious harm or death. [VERIFY: ecfr_21cfr7_3 ((m)(1) Class I)] Class II covers products that may cause temporary or medically reversible problems, or where serious harm is remote. [VERIFY: ecfr_21cfr7_3 ((m)(2) Class II)] Class III covers products unlikely to cause any adverse health effect. [VERIFY: ecfr_21cfr7_3 ((m)(3) Class III)] When a recall notice arrives, the department finds and pulls the affected items as its recall policy directs.

**FDA reporting.** A hospital is a *user facility* under FDA's medical device reporting rule. When the facility learns that a device may have caused or helped cause a patient's death, it must report to FDA, and to the manufacturer if known, within 10 work days of learning of it. [VERIFY: ecfr_21cfr803_30 ((a)(1) Reports of death)] A serious injury goes to the manufacturer within the same 10 work days, or to FDA if the manufacturer is unknown. [VERIFY: ecfr_21cfr803_30 ((a)(2) Reports of serious injury)] As a technician you do not file these reports yourself. You report a device problem through your facility's internal process so the people responsible can file on time. [VERIFY: fda_reprocessing_reporting (User Facilities)]

**Single-use devices.** A device labeled for single use was not designed to be reprocessed. If a hospital chooses to reprocess one anyway, FDA regards that hospital as the device's manufacturer and holds it to the same rules as the original maker. [VERIFY: cdc_ds_summary_recommendations (20.a Reuse of single-use devices)] Unless your facility has that program in place, a single-use item goes in the trash after use, not to the decontamination sink.

**Unique device identifiers.** FDA's UDI rule gives devices a unique code on their labels. A device meant for repeated use, and reprocessed before each use, must also carry the UDI as a permanent mark on the device itself, because the label and package are gone after the first use. [VERIFY: ecfr_21cfr801_45 ((a) In general)] Direct marks help departments track an instrument through every cycle.

**CMS: the conditions of participation.** The Centers for Medicare and Medicaid Services (CMS) sets the *conditions of participation* a hospital must meet to take part in Medicare. Several touch central service directly. The hospital's infection prevention and control program must show that it follows nationally recognized infection prevention guidelines. [VERIFY: ecfr_42cfr482_42 (482.42 introductory text)] Surgical services must follow acceptable standards of practice. [VERIFY: ecfr_42cfr482_51 (482.51 introductory text)] And every hospital must run a quality program, covered later in this chapter. Many hospitals show that they meet these conditions through a CMS-approved accrediting organization, whose standards must meet or exceed the Medicare requirements. [VERIFY: ecfr_42cfr488_5 ((a) Information submitted with application)] Accrediting organizations agree to resurvey each facility unannounced, within 36 months of the facility's last accreditation date. [VERIFY: ecfr_42cfr488_5 ((a)(4)(i) survey frequency)] Because surveys are unannounced, the department keeps its records survey-ready every day.

**OSHA: protecting the worker.** The Occupational Safety and Health Administration (OSHA) protects employees rather than patients. Its standards that reach into sterile processing include bloodborne pathogens, 29 CFR 1910.1030, [VERIFY: osha_29cfr1910_1030 (title)] the hazard communication standard at 29 CFR 1910.1200, [VERIFY: osha_29cfr1910_1200 (title)] and ethylene oxide, 29 CFR 1910.1047. [VERIFY: ecfr_29cfr1910_1047 (title)] OSHA also sets the injury and illness recordkeeping rules described later in this chapter.

**CDC and the states.** The CDC does not enforce rules on hospitals. Its role is to inform health care workers about the evidence and recommend practices. [VERIFY: cdc_ds_regulatory_framework (CDC)] States, by contrast, can and do pass their own laws and health department rules, and some go further than federal rules. Your department's policy tells you which state requirements apply where you work.

### Practice set: who regulates what (Q1-Q8)

**Q1.** A new liquid high-level disinfectant will be used on semicritical endoscopes in the department. Which federal agency clears this type of product for that use?

A. Occupational Safety and Health Administration (OSHA)
B. Food and Drug Administration (FDA)
C. Centers for Disease Control and Prevention (CDC)
D. Environmental Protection Agency (EPA)

### Answer key
**Q1: B** — Correct: FDA clears liquid chemical sterilants and high-level disinfectants used on critical and semicritical devices. [VERIFY: cdc_ds_regulatory_framework (EPA and FDA)] Why not the others: A protects the workers who handle the chemical but does not clear the product; C advises on disinfection practice and does not clear or register products; D registers disinfectants for noncritical environmental surfaces, not chemicals for semicritical devices.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q2.** To make a surface disinfectant last longer, a technician suggests mixing it at half the concentration printed on its EPA label. What is the best response?

A. Half strength is fine if the contact time is doubled to make up for it.
B. That is misuse, because the label's dilution is a federal requirement.
C. The change is allowed once the infection preventionist signs off on it.
D. A weaker mix is acceptable for surfaces that are not visibly dirty from blood or body fluids.

### Answer key
**Q2: B** — Correct: the EPA label's directions are legally binding, so a weaker dilution than the label states is misuse, not a savings. [VERIFY: cdc_ds_regulatory_framework (EPA and FDA (FIFRA labeling))] Why not the others: A invents a trade-off the label does not allow, since contact time and dilution are both label conditions; C assumes a facility approval can override a federal label requirement, which it cannot; D ignores that the label sets the use-dilution regardless of how clean the surface looks.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q3.** Under FDA's device classification system, which class of medical device generally requires premarket approval before it can be sold?

A. Class III
B. Any class with a sterile label
C. Class I
D. Class II

### Answer key
**Q3: A** — Correct: Class III is the highest-risk group, for which FDA requires premarket approval. [VERIFY: ecfr_21cfr860_3 (Class III definition)] Why not the others: B mixes up sterile labeling with risk class, which is what decides premarket approval; C is held only to general controls such as the rules on adulteration and misbranding; D adds special controls such as performance standards, not premarket approval.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q4.** An FDA recall notice says there is a reasonable probability that using the affected device will cause serious harm or death. Which recall class does this describe?

A. Class I
B. Class III
C. Market withdrawal
D. Class II

### Answer key
**Q4: A** — Correct: Class I is the recall class for a product reasonably likely to cause serious harm to health or death. [VERIFY: ecfr_21cfr7_3 ((m)(1))] Why not the others: B covers a product that is unlikely to cause any adverse health effect; C is removal for a minor or no violation, not a classed recall for serious harm; D covers temporary or medically reversible harm, or a remote chance of serious harm.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q5.** A hospital learns that a reprocessed device may have contributed to a patient's death. Under FDA's user facility reporting rule, what is the longest the facility may take to report it?

A. 3 work days
B. 5 work days
C. 10 work days
D. 15 work days

### Answer key
**Q5: C** — Correct: a user facility reports a device-related death to FDA, and to the manufacturer if known, within 10 work days of learning of it. [VERIFY: ecfr_21cfr803_30 ((a)(1))] Why not the others: A falls short of the rule's limit, so it misstates the requirement; B is half of the actual deadline in the rule; D is longer than the rule allows.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q6.** A hospital decides to reprocess a device that its maker labeled for single use only. How does FDA view the hospital in this situation?

A. As a distributor, so just the labeling rules apply to the reprocessed device
B. As its manufacturer, held to the original maker's requirements
C. As exempt from FDA rules, because the device was already cleared once
D. As an ordinary user, because reprocessing is a routine hospital service

### Answer key
**Q6: B** — Correct: FDA considers a hospital reprocessing a single-use device to be that device's manufacturer. [VERIFY: cdc_ds_summary_recommendations (20.a)] Why not the others: A understates the obligation, since FDA applies full manufacturer requirements; C assumes the original clearance covers a reprocessed single-use device, which FDA does not accept; D misses that reprocessing a single-use device shifts manufacturer duties to the hospital.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q7.** Why must a reusable surgical instrument that is reprocessed before each use carry its unique device identifier as a permanent mark on the instrument itself?

A. The mark shows the instrument has passed its last sterilization cycle.
B. Direct marking is required just for instruments used on implant cases.
C. The label and package are discarded after first use.
D. The mark replaces the need to record instruments on the count sheet.

### Answer key
**Q7: C** — Correct: the UDI rule requires direct marking on devices meant for repeated use and reprocessed before each use. [VERIFY: ecfr_21cfr801_45 ((a))] Why not the others: A describes a sterilization indicator, not an identification code; B narrows the rule, which reaches any device reused and reprocessed before each use; D confuses device identification with tray contents, which still have to be listed.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->

**Q8.** Which federal agency sets the conditions a hospital must meet to take part in Medicare, including a hospital-wide infection prevention program?

A. Occupational Safety and Health Administration (OSHA)
B. Food and Drug Administration (FDA)
C. Environmental Protection Agency (EPA)
D. Centers for Medicare and Medicaid Services (CMS)

### Answer key
**Q8: D** — Correct: CMS sets the conditions of participation, and the infection prevention program must follow nationally recognized guidelines. [VERIFY: ecfr_42cfr482_42 (482.42)] Why not the others: A covers worker safety on the job, not Medicare conditions; B regulates devices and their labeling, not hospital participation in Medicare; C registers surface disinfectants and has no Medicare role.

<!-- TAG: s1 | OUTLINE: 1.III.A | TEACH: ch03-regulations -->


## Industry standards and guidelines (1.III.B) {#ch03-standards}

**Who writes the standards.** Many standards are published as American National Standards, which is why their titles carry the initials of the American National Standards Institute (ANSI). [VERIFY: cdc_env_guideline_full_pdf (Abbreviations)] For sterile processing, the main standards come from the Association for the Advancement of Medical Instrumentation (AAMI), and their titles carry both names, such as ANSI/AAMI ST79, AAMI's broad standard on steam sterilization and on assuring sterility in hospitals and other care settings. [VERIFY: fda_reprocessing_guidance_pdf (footnote 13)] ANSI/AAMI ST58 covers chemical sterilization and high-level disinfection. [VERIFY: osha_etool_csupply_chemicals (references)] The Association of periOperative Registered Nurses (AORN) publishes guidelines for perioperative practice, the work of the operating room team. [VERIFY: cdc_ds_sterilizing_practices (positive spore tests)] These documents are sold, not free, so your department keeps its own current copies.

**Voluntary until adopted.** A consensus standard is not a law by itself. It becomes binding on you when something adopts it: your facility's policy, an accrediting organization's survey standards, or a regulation that points to it. CMS's requirement that hospitals follow nationally recognized infection prevention guidelines is one route by which standards gain force. FDA also lists consensus standards it recognizes, and it points manufacturers to the current FDA-recognized versions when they validate reprocessing instructions. [VERIFY: fda_reprocessing_guidance_pdf (IV (FDA-recognized standards))]

**Guidance is not law either.** An FDA guidance document states the agency's current thinking. It does not create legally enforceable duties on its own. [VERIFY: fda_reprocessing_guidance_pdf (Introduction (guidance not binding))] The CDC's sterilization guideline grades each recommendation. Category IA and IB items are strongly recommended on the strength of the evidence, Category II items are suggested, and Category IC marks a recommendation that is required by state or federal regulation. [VERIFY: cdc_ds_summary_recommendations (B. Rankings, Category IC)]

**When instructions disagree.** The IFU is the starting point, but two IFUs can conflict, for example the instrument maker's directions and the sterilizer maker's directions for the same device. The CDC advises comparing the two and settling any conflict by contacting both manufacturers, not by picking the easier one. [VERIFY: cdc_ds_summary_recommendations (19.b)] A technician who spots such a conflict reports it to the lead tech or supervisor, who takes it to the manufacturers.

**Keeping policies current.** Policies and procedures for sterilization should be reviewed on a regular schedule. [VERIFY: cdc_ds_summary_recommendations (19.h)] Staff should also review written reprocessing instructions regularly against the literature and the manufacturers' instructions. [VERIFY: cdc_ds_summary_recommendations (19.a)] A procedure that still names a discontinued product or an old cycle is a quality problem waiting to happen.

### Practice set: standards and guidelines (Q9-Q13)

**Q9.** A new technician asks how an AAMI standard differs from an OSHA regulation. Which answer is most accurate?

A. The standard applies to device manufacturers and not to hospital departments.
B. The standard is federal law, and the OSHA rule is merely a suggestion.
C. They are the same, because both are published by federal agencies.
D. A standard is voluntary until a policy, accreditor or rule adopts it.

### Answer key
**Q9: D** — Correct: a consensus standard gains force when something adopts it, such as facility policy or an accrediting organization. [VERIFY: ecfr_42cfr482_42 (482.42)] Why not the others: A ignores that departments routinely adopt AAMI standards into their own policies; B reverses the two, since OSHA regulations carry legal force and the standard does not by itself; C is wrong about the source, since AAMI is a professional organization, not an agency.

<!-- TAG: s1 | OUTLINE: 1.III.B | TEACH: ch03-standards -->

**Q10.** A department's steam sterilization policy cites ST79 as its main reference. Which organization publishes this standard?

A. AORN
B. CDC
C. AAMI
D. FDA

### Answer key
**Q10: C** — Correct: ANSI/AAMI ST79 is AAMI's comprehensive guide to steam sterilization in health care facilities. [VERIFY: fda_reprocessing_guidance_pdf (footnote 13)] Why not the others: A publishes perioperative practice guidelines, not the ST series of standards; B publishes the disinfection and sterilization guideline, not ST79; D recognizes consensus standards but does not write ST79.

<!-- TAG: s1 | OUTLINE: 1.III.B | TEACH: ch03-standards -->

**Q11.** In the CDC's disinfection and sterilization guideline, what does a Category IC rating on a recommendation tell you?

A. It is strongly backed by well-designed studies.
B. It is required by a state or federal regulation.
C. It is an unresolved issue with no recommendation.
D. It is suggested and backed by limited studies.

### Answer key
**Q11: B** — Correct: Category IC marks a recommendation required by state or federal regulation. [VERIFY: cdc_ds_summary_recommendations (B. Rankings)] Why not the others: A describes Category IA; C describes the "no recommendation" ranking; D describes Category II.

<!-- TAG: s1 | OUTLINE: 1.III.B | TEACH: ch03-standards -->

**Q12.** The IFU for a lumened instrument and the IFU for the sterilizer give conflicting directions for the same device. What should the department do?

A. Contact both manufacturers and settle the conflict before processing the device.
B. Follow the sterilizer IFU, because the sterilizer IFU outranks the device IFU.
C. Process the device on the last cycle used and note the conflict in the log.
D. Follow whichever IFU gives the shorter cycle so the device is available sooner.

### Answer key
**Q12: A** — Correct: the CDC advises resolving conflicting instructions by communicating with both manufacturers. [VERIFY: cdc_ds_summary_recommendations (19.b)] Why not the others: B invents a fixed ranking that neither manufacturer nor the CDC states; C keeps using an unresolved process and only documents the risk; D chooses for convenience instead of resolving the conflict.

<!-- TAG: s1 | OUTLINE: 1.III.B | TEACH: ch03-standards -->

**Q13.** A coworker says an FDA guidance document on reprocessing is "the law." Which statement best corrects this?

A. FDA guidance binds hospitals but not the companies that make the devices.
B. It gives FDA's current thinking and creates no legal duty by itself.
C. FDA guidance becomes enforceable once a state adopts it into its own law.
D. FDA guidance has no value because it is not a regulation.

### Answer key
**Q13: B** — Correct: FDA states that its guidance documents do not establish legally enforceable responsibilities. [VERIFY: fda_reprocessing_guidance_pdf (Introduction)] Why not the others: A reverses the audience, since this guidance is written mainly for manufacturers; C invents a state-adoption step that the guidance does not describe; D dismisses the guidance, which still shapes the IFU the department must follow.

<!-- TAG: s1 | OUTLINE: 1.III.B | TEACH: ch03-standards -->


## Keeping records: what, where and how long (1.IV.A) {#ch03-record-retention}

**The policy and procedure manual.** Every department keeps its approved policies and procedures in one known place, on paper or in an electronic system, and every technician should know where it is. When you are unsure how a task is done, the current approved procedure is what you follow, not a coworker's memory or an old printout taped to a wall.

**Sterilization load records.** For every sterilization cycle, the CDC recommends writing down which sterilizer and cycle ran, the load's identification number, what was in the load, the time and temperature of exposure, who ran it (name or initials), and what the mechanical, chemical and biological monitors showed. [VERIFY: cdc_ds_summary_recommendations (19.e)] The CDC's quality control list for sterilized items adds a maintenance contract that keeps service records, a system for monitoring the process, air-removal tests on prevacuum steam sterilizers, a visual check of packaging materials, and the ability to trace what went into each load. [VERIFY: cdc_ds_summary_recommendations (19.d)]

**Other quality test results.** Records cover more than sterilizers. When a liquid high-level disinfectant is reused, its minimum effective concentration is checked each day of use (or more often) with the matching test strip, and the result is documented. [VERIFY: cdc_ds_summary_recommendations (endoscope HLD testing)] Endoscope reprocessing keeps a log for each procedure that records the patient, the procedure, the date, the endoscopist, the reprocessing system used, and the endoscope's serial number or another identifier. [VERIFY: cdc_ds_summary_recommendations (endoscope procedure log)] Follow the test frequency in the product's IFU and your department's policy.

**How long to keep them.** Sterilization records are kept for a period that satisfies the applicable standards, the legal time limits for lawsuits (statutes of limitations), and any state or federal rule. The CDC guideline gives 3 years as an example. [VERIFY: cdc_ds_summary_recommendations (19.f)] Because state law and legal time limits vary, the department's written retention schedule sets the actual period, and you follow it rather than a number you remember.

**Writing and correcting entries.** A record is only useful if it can be trusted. Write entries legibly and completely, date them, and sign or initial them as policy requires. CMS sets the same expectations for patient medical record entries, which must be readable and complete, with the date, the time and an authentication. [VERIFY: ecfr_42cfr482_24 ((c)(1) Content of record)] When an entry is wrong, never erase it, white it out or write over it. Draw a line through the error so it stays readable, write the correct information, and initial and date the change as your policy directs. OSHA's injury log rule uses the same approach for a changed case: strike through the old entry and write in the new information. [VERIFY: ecfr_29cfr1904_33 ((b)(1) updating the 300 Log)] Electronic records are fine when the system can produce the required forms when they are needed. [VERIFY: ecfr_29cfr1904_29 ((b)(5) computer records)]

**Auditing the records.** Records are checked, not just stored. The CDC recommends infection control rounds in high-risk reprocessing areas, such as central processing, at regular intervals (annually is its example), with every deviation from policy documented and a corrective action agreed. [VERIFY: cdc_ds_summary_recommendations (19.c)] Such rounds look at operator competence, the load records with their chemical and biological indicator results, sterilizer maintenance, wrapping and the numbering of loads. [VERIFY: cdc_ds_sterilizing_practices (infection control rounds)]

### Practice set: keeping records (Q14-Q20)

**Q14.** A technician finishes a steam sterilization load record. Which entry is part of the recommended record for each cycle?

A. The name of the surgeon who requested each tray
B. The names of the patients the items will be used on
C. The load number and the load contents
D. The purchase price of each instrument in the load

### Answer key
**Q14: C** — Correct: each cycle's record includes the load number and contents, with the sterilizer, cycle, parameters, operator and monitoring results. [VERIFY: cdc_ds_summary_recommendations (19.e)] Why not the others: A is not one of the recommended load record elements; B cannot be known when the load is run, and patient links come later through traceability; D belongs to inventory and finance records, not the load record.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->

**Q15.** How long should a department keep its sterilization records (mechanical, chemical and biological)?

A. As long as its retention schedule requires, based on standards and law
B. Until the items in the load have been used on a patient
C. For as long as the sterilizer that ran the load stays in service
D. Until the biological indicator for that load has read negative and been filed

### Answer key
**Q15: A** — Correct: the CDC ties retention to standards (3 years as its example), legal time limits and state or federal rules. [VERIFY: cdc_ds_summary_recommendations (19.f)] Why not the others: B ends retention just when the record may be needed most; C ties retention to equipment life rather than the retention schedule; D confuses the release decision with how long the record is kept.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->

**Q16.** A technician notices she wrote the wrong exposure time on a paper sterilizer log. What is the proper way to correct it?

A. Line through it once, write the correct value, then initial and date it.
B. Scribble over the error until it cannot be read, then write the new value.
C. Tear out the page and copy the entries onto a fresh sheet.
D. Cover the error with correction fluid and write the right value neatly on top.

### Answer key
**Q16: A** — Correct: a lined-out error stays readable next to the correction, the same approach OSHA uses for changed log entries. [VERIFY: ecfr_29cfr1904_33 ((b)(1))] Why not the others: B makes the original unreadable, so no one can see what was changed; C destroys the original record and breaks its continuity; D hides the original entry, which makes the record look altered.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->

**Q17.** An endoscope reprocessing log is kept for each procedure. Which detail in it lets the department connect a specific endoscope to a specific patient?

A. The number of brushes used during cleaning
B. The endoscope's serial number or other identifier
C. The room temperature of the reprocessing area during the cycle
D. The brand of detergent used during the manual cleaning step

### Answer key
**Q17: B** — Correct: the procedure log records the scope's serial number or other identifier along with the patient and procedure. [VERIFY: cdc_ds_summary_recommendations (endoscope procedure log)] Why not the others: A records supplies, not which scope reached which patient; C is an environmental reading with no link to a patient; D describes a chemical, not the device used on the patient.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->

**Q18.** A reusable high-level disinfectant is tested with its matching test strip to confirm minimum effective concentration. Per the CDC guideline, how often is the solution checked, and what happens to the result?

A. Once a week, with the result reported verbally
B. When the solution looks cloudy, with no record kept
C. Once when the solution is first poured, with the result posted
D. Each day of use or more often, with the result documented

### Answer key
**Q18: D** — Correct: the solution is checked each day of use (or more often) and the result recorded. [VERIFY: cdc_ds_summary_recommendations (endoscope HLD testing)] Why not the others: A is less frequent than the guideline and leaves no record; B relies on appearance and skips documentation; C checks only at the start and misses the drop in concentration during reuse.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->

**Q19.** During infection control rounds in central processing, the team finds that two load records are missing indicator results. What should happen next?

A. Fill in the missing results from memory so the records look complete.
B. Document the deviation and agree on a corrective action.
C. Nothing, because rounds are meant to observe and not to change practice.
D. Discard the two records so they do not affect the audit score.

### Answer key
**Q19: B** — Correct: the CDC recommends documenting every deviation from policy during rounds and identifying corrective actions. [VERIFY: cdc_ds_summary_recommendations (19.c)] Why not the others: A falsifies a record, which destroys its value as evidence; C misreads the purpose of rounds, which is to find and correct problems; D destroys records and conceals the gap rather than correcting it.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->

**Q20.** A technician on the night shift is unsure how a newly purchased device is supposed to be assembled. Where should she look first?

A. The current approved procedure and the device IFU
B. The way a coworker on another shift remembers doing it
C. An online video posted by another hospital's staff
D. A printed procedure taped to the wall from several years ago

### Answer key
**Q20: A** — Correct: the approved procedure and the IFU are the working references, and policies are reviewed on a regular schedule to stay current. [VERIFY: cdc_ds_summary_recommendations (19.h)] Why not the others: B relies on memory instead of a controlled document; C is not the department's approved procedure or the maker's instructions; D may be outdated, since only the current approved version should be followed.

<!-- TAG: s1 | OUTLINE: 1.IV.A | TEACH: ch03-record-retention -->


## Types of records (1.IV.B) {#ch03-record-types}

**Injury and incident reports.** Most employers must log work-related injuries and illnesses on OSHA forms or equivalents: the OSHA 300 injury and illness log, the 300-A summary of the year, and the OSHA 301 incident report for each case. [VERIFY: ecfr_29cfr1904_29 ((a) Basic requirement)] Each recordable case goes on the 300 Log and a 301 report within 7 calendar days of the employer learning of it. [VERIFY: ecfr_29cfr1904_29 ((b)(3) timing)] The log, its summary and the 301 reports are kept for 5 years after the end of the calendar year they cover. [VERIFY: ecfr_29cfr1904_33 ((a) Basic requirement)] A needlestick or cut from a sharp contaminated with another person's blood is a *privacy concern case*, so the employee's name is left off the log. [VERIFY: ecfr_29cfr1904_29 ((b)(7)(v) privacy cases)] Your part is simple: report every injury or exposure to your supervisor right away and complete the facility's incident report, even if it seems minor.

**The sharps injury log.** Under the bloodborne pathogens standard, an employer that keeps the OSHA injury log must also keep a sharps injury log for injuries from contaminated sharps, kept so that the injured worker's identity stays confidential. [VERIFY: osha_29cfr1910_1030 ((h)(5) Sharps injury log)] Each entry names what kind and brand of device caused the injury, the department or area where it occurred, and how it occurred. [VERIFY: osha_29cfr1910_1030 ((h)(5)(i)(A)-(C))] That information shows which devices and tasks keep hurting people. The sharps log is kept for the same period as the OSHA 300 Log. [VERIFY: osha_29cfr1910_1030 ((h)(5)(iii))]

**Orientation, education and training records.** Every new technician completes orientation, and the department documents it. Bloodborne pathogens training is a good model of what a training record holds: the dates of the sessions, the contents or a summary of them, the names and qualifications of the trainers, and the names and job titles of everyone who attended. [VERIFY: osha_29cfr1910_1030 ((h)(2)(i) Training records)] Those training records are kept for 3 years from the date of the training. [VERIFY: osha_29cfr1910_1030 ((h)(2)(ii))] The training itself is repeated every year, within one year of the previous session. [VERIFY: osha_29cfr1910_1030 ((g)(2) annual training)]

**Employee medical records.** For each employee with occupational exposure, the employer keeps a medical record that includes hepatitis B vaccination status and the results of any post-exposure follow-up. [VERIFY: osha_29cfr1910_1030 ((h)(1)(ii)(B))] These records are confidential [VERIFY: osha_29cfr1910_1030 ((h)(1)(iii)(A))] and the employer holds them through the whole period of employment and for 30 years afterward. [VERIFY: osha_29cfr1910_1030 ((h)(1)(iv))] They are not filed with the department's training binder.

**Competency records.** Training and competency are not the same thing. Training tells you how; competency proves you can. The CDC advises hands-on training for anyone who reprocesses critical and semicritical devices, supervision until competency has been documented task by task, and competency testing when employment begins and regularly after that, with annual testing as its example. [VERIFY: cdc_ds_summary_recommendations (19.a)] [VERIFY: cdc_ds_summary_recommendations (19.a)] Your department's education records show which tasks you are signed off to do alone.

**Equipment records.** Preventive maintenance on sterilizers is done by qualified personnel following the manufacturer's instructions, [VERIFY: cdc_ds_summary_recommendations (19.i)] and the service records, with dates of maintenance and repairs, are kept with the department's quality records.

### Practice set: types of records (Q21-Q27)

**Q21.** An employer learns on Monday that a technician suffered a recordable work injury. Within how many calendar days must the case be entered on the OSHA 300 Log?

A. 3 calendar days
B. 7 calendar days
C. 10 calendar days
D. 14 calendar days

### Answer key
**Q21: B** — Correct: each recordable case goes on the 300 Log and 301 report within seven calendar days. [VERIFY: ecfr_29cfr1904_29 ((b)(3))] Why not the others: A is stricter than the rule and misstates the deadline; C borrows the 10-work-day figure from FDA device reporting; D doubles the actual time allowed.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->

**Q22.** An OSHA 300 Log covers injuries from calendar year 2026. OSHA requires the log to be kept for five years following the end of the year it covers. Through the end of which year must it be kept?

A. 2028
B. 2029
C. 2030
D. 2031

### Answer key
**Q22: D** — Correct: the five years start after 2026 ends, so 2026 + 5 = 2031. [VERIFY: ecfr_29cfr1904_33 ((a))] Why not the others: A keeps the log only two years past the year it covers; B stops two years short of the full five-year period; C counts the five years starting with 2026 itself instead of after it ends.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->

**Q23.** A technician is stuck by a contaminated scalpel blade while sorting a tray. Besides the incident report, the employer adds the injury to its sharps injury log. What must that entry include?

A. The surgeon's name and the patient's diagnosis from the case
B. The technician's full name, home address, and hepatitis B titer
C. The device type and brand, the work area, and how it happened
D. Just the date, because the details belong in the employee's medical record

### Answer key
**Q23: C** — Correct: the sharps injury log records the device type and brand, the department or area, and an explanation of the incident. [VERIFY: osha_29cfr1910_1030 ((h)(5)(i))] Why not the others: A records patient and surgeon details the log does not call for; B exposes private details the log must protect for confidentiality; D omits the device and cause details the log exists to capture.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->

**Q24.** The educator files a record of the department's annual bloodborne pathogens training. Which detail is one that OSHA requires in that record?

A. The names and qualifications of the trainers
B. Each attendee's score on the CRCST exam
C. The brand of gloves handed out during the session
D. Each attendee's hepatitis B vaccination dates

### Answer key
**Q24: A** — Correct: training records hold the session dates, the content, the trainers' names and qualifications, and attendees' names and job titles. [VERIFY: osha_29cfr1910_1030 ((h)(2)(i))] Why not the others: B has nothing to do with the bloodborne pathogens training record; C is a supply detail the standard does not require; D belongs in the confidential employee medical record, not the training record.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->

**Q25.** Bloodborne pathogens training was held in March 2027. OSHA requires the training record to be kept for 3 years from the training date. Until at least when must it be kept?

A. March 2028
B. March 2029
C. March 2030
D. March 2032

### Answer key
**Q25: C** — Correct: training records are kept 3 years from the date of training, so 2027 + 3 = 2030. [VERIFY: osha_29cfr1910_1030 ((h)(2)(ii))] Why not the others: A keeps the record for only one year; B keeps it for two years, one short of the requirement; D applies the five-year OSHA 300 Log period to a training record.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->

**Q26.** A technician's hepatitis B vaccination dates are part of her employee medical record kept under the bloodborne pathogens standard. How is that record handled?

A. It is filed in the department's training binder for anyone to review.
B. It is posted with the annual injury summary so staff know who is protected.
C. It is kept confidential for at least her years of employment plus 30 years.
D. It is kept for 3 years and then destroyed with old training records.

### Answer key
**Q26: C** — Correct: exposure-related medical records are confidential and kept for as long as she is employed, plus 30 more years. [VERIFY: osha_29cfr1910_1030 ((h)(1)(iv))] Why not the others: A breaks the confidentiality the standard requires; B discloses private health information without consent; D applies the training-record period to a medical record.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->

**Q27.** A new technician has completed classroom training on wrapping and has just begun hands-on practice. Per the CDC's quality control recommendations, when may she wrap sets without supervision?

A. After her competency for that task has been documented
B. Once she has watched an experienced tech wrap one set
C. After her first full week on the job, whatever her progress
D. As soon as she signs the training attendance sheet

### Answer key
**Q27: A** — Correct: the CDC advises supervision until competency is documented, one task at a time. [VERIFY: cdc_ds_summary_recommendations (19.a)] Why not the others: B counts observation as competency without any check of her own work; C uses time on the job instead of demonstrated competency; D treats attendance as proof of skill, which it is not.

<!-- TAG: s1 | OUTLINE: 1.IV.B | TEACH: ch03-record-types -->


## Why records are kept (1.IV.C) {#ch03-why-records}

**Standards and regulations require them.** Many of the records above exist because a regulation or standard calls for them, and surveyors ask to see them. CMS requires each hospital to keep evidence of its quality program for CMS review. [VERIFY: ecfr_42cfr482_21 (482.21 introductory text)] A test that was done but never written down cannot be shown to a surveyor.

**Traceability.** Records connect an item to the load it was processed in and, through the load, to the patient it was used on. That link matters most when something fails. When a biological indicator turns positive in a method other than steam, everything processed in that sterilizer since the last negative biological indicator is treated as nonsterile and retrieved if possible. [VERIFY: cdc_ds_summary_recommendations (positive biological indicator)] Without load numbers and contents lists, no one could say which trays to pull. For an implant that had to be flash sterilized, the CDC calls recordkeeping essential: the load identification, the patient's name or hospital identifier, and the biological indicator result. [VERIFY: cdc_ds_flash_sterilization (Uses)] Those records let infection prevention staff trace indicator results to the patients who received the item and track surgical site infections. [VERIFY: cdc_ds_flash_sterilization (Uses)]

**Legal documents.** Department records are legal documents. A lawsuit can be filed long after a surgery, which is why the retention period takes statutes of limitations into account. Patient medical records themselves must be kept at least 5 years under the CMS hospital rules, [VERIFY: ecfr_42cfr482_24 ((b)(1))] and an accurate, unaltered load record is the department's evidence that its part of the care met the standard.

**Spotting trends.** Records are also data. A run of repairs on one sterilizer, written up with dates in the maintenance file, tells the department that the equipment is becoming unreliable. The CDC lists biological monitoring records and maintenance records noting repairs with dates as what an assessment of the sterilization process relies on. [VERIFY: cdc_ds_flash_sterilization (Uses)] The quality programs in the next sections turn that data into improvements.

### Practice set: why records matter (Q28-Q32)

**Q28.** A department had to sterilize an orthopedic screw by immediate-use steam sterilization. Why does the CDC call recording the load, the patient's identifier and the biological indicator result essential?

A. So the screw can be returned to stock if the surgeon does not use it
B. So the department can bill the patient for the extra sterilization cycle
C. So the sterilizer can skip its next scheduled biological test
D. So indicator results can be traced to the implant's patient

### Answer key
**Q28: D** — Correct: the record links the load and biological indicator result to the patient for tracking infections. [VERIFY: cdc_ds_flash_sterilization (Uses)] Why not the others: A ignores that the purpose is patient tracing, not inventory; B confuses traceability with charging; C gives the record a role that has nothing to do with test scheduling.

<!-- TAG: s1 | OUTLINE: 1.IV.C | TEACH: ch03-why-records -->

**Q29.** A biological indicator from a low-temperature sterilizer reads positive. Which records let the department find every item that must be treated as nonsterile?

A. Load records back to the last negative indicator
B. The OSHA 300 Log for the current calendar year
C. The purchase orders for the instruments in storage
D. Employee training records for the sterilizer operators

### Answer key
**Q29: A** — Correct: items processed since the last negative biological indicator are treated as nonsterile, and load records show which ones. [VERIFY: cdc_ds_summary_recommendations (positive biological indicator)] Why not the others: B records worker injuries, not sterilizer loads; C shows what was bought, not what was processed in which cycle; D show who was trained, not which items were in which load.

<!-- TAG: s1 | OUTLINE: 1.IV.C | TEACH: ch03-why-records -->

**Q30.** A patient files a lawsuit two years after surgery, claiming an instrument was not sterile. Why does the department's original load record matter?

A. It has no value because the instrument has already been used.
B. It is legal evidence of how the load was processed.
C. It is useful just for scheduling the sterilizer's preventive maintenance.
D. It can be rewritten now to add details that were left out.

### Answer key
**Q30: B** — Correct: records serve as legal evidence, which is why retention accounts for statutes of limitations. [VERIFY: cdc_ds_summary_recommendations (19.f)] Why not the others: A ignores that the record proves how the item was processed; C narrows the record to one internal use and ignores its legal role; D describes altering a record after the fact, which destroys its credibility.

<!-- TAG: s1 | OUTLINE: 1.IV.C | TEACH: ch03-why-records -->

**Q31.** A state surveyor visiting the hospital asks the department to show its quality data. Why does CMS expect this to be available?

A. Hospitals must keep quality program evidence for CMS review.
B. Quality data must be produced just after a patient files a complaint.
C. Surveyors need the data to set the department's budget.
D. Surveyors may see just the records the department decides to share with them.

### Answer key
**Q31: A** — Correct: CMS requires the hospital to maintain and demonstrate evidence of its quality program for review. [VERIFY: ecfr_42cfr482_21 (482.21)] Why not the others: B ties the duty to complaints when it applies at all times; C gives surveyors a financial role they do not have; D assumes the department can withhold evidence the conditions require.

<!-- TAG: s1 | OUTLINE: 1.IV.C | TEACH: ch03-why-records -->

**Q32.** The maintenance file shows the same sterilizer needed door gasket repairs four times in six months. How should the department use this record?

A. As a reason to stop recording repairs so the file looks better
B. As proof that the sterilizer is well maintained, so no action is needed
C. As paperwork for the vendor, not for the department's quality review
D. As trend data showing the sterilizer needs follow-up

### Answer key
**Q32: D** — Correct: dated maintenance and repair records are part of how a department assesses the reliability of its sterilization process. [VERIFY: cdc_ds_flash_sterilization (Uses)] Why not the others: A hides the trend instead of acting on it; B reads repeated failures as good care instead of a warning sign; C ignores the record's value as quality data.

<!-- TAG: s1 | OUTLINE: 1.IV.C | TEACH: ch03-why-records -->


## Measuring quality: benchmarks (1.V.A) {#ch03-benchmarks}

**Quality indicators.** CMS requires each hospital's quality program to keep measuring, analyzing and following quality indicators, adverse events among them, along with how care and operations are working. [VERIFY: ecfr_42cfr482_21 ((a)(2))] Hospitals focus that work on areas that carry high risk or high volume, or that tend to have problems. [VERIFY: ecfr_42cfr482_21 ((c)(1)(i))] Sterile processing fits all three. A *benchmark* is a reference point you compare your results with, such as a target your facility sets or the results of similar departments. CMS quality guidance describes reviewing performance indicator findings against the benchmarks or targets the facility has set. [VERIFY: cms_qapi_five_elements (Element 3)]

**Common central service measures.** One federal health system's sterile processing directive, VHA Directive 1116, gives a practical list of what a quality program watches, including verifying instrument assembly and packaging, validating case cart assembly and avoiding immediate-use steam sterilization events. [VERIFY: va_vha_directive_1116 (6.a(2)(l))] Typical measures include:

- **Tray audits.** A second person checks finished trays against the count sheet for the right instruments, function, cleanliness and assembly. Departments commonly express the result as the percent of trays that were error-free: error-free trays divided by trays audited, times 100.
- **Immediate-use steam sterilization (IUSS) rates.** IUSS, once called flash sterilization, is meant for items that cannot be wrapped, sterilized and put on the shelf ahead of time. The CDC says it should not be used for convenience, in place of buying enough instrument sets, or to save time. [VERIFY: cdc_ds_flash_sterilization (Uses)] It is not recommended for implants. [VERIFY: cdc_ds_flash_sterilization (Uses)] A rising IUSS count points to a problem upstream, such as too few sets or slow turnaround. The VA directive, for example, has its surgery service report IUSS measures once a month to the committees that look for root causes. [VERIFY: va_vha_directive_1116 (7.a(3))]
- **Instrument set turnaround time.** The time from when soiled instruments reach decontamination to when the set is sterile and ready again. Long turnaround leads to delays and to pressure for IUSS.
- **Case cart accuracy.** The share of case carts that match the surgeon's pick list, with every item present and correct. A missing item found after the case starts delays surgery.
- **Inventory fill rate.** The share of requested items or lines filled completely when ordered. It is the number of lines filled complete divided by the lines requested, times 100.

**Failures as indicators.** The CDC lists sterilization failures that led to an instrument recall as something to monitor, and asks whether the cause calls for more staff training or for equipment maintenance. [VERIFY: cdc_ds_performance_indicators (Performance indicators)] A benchmark only helps if someone acts on the gap it reveals.

### Practice set: quality measures (Q33-Q39)

**Q33.** A tray audit checks 50 finished trays. Three trays have at least one error, and one of those three has two errors, for four errors in all. What percent of trays were error-free?

A. 88%
B. 92%
C. 94%
D. 97%

### Answer key
**Q33: C** — Correct: 47 of 50 trays were error-free, so 47 / 50 = 0.94, and 47 / 50 x 100 = 94 percent. [VERIFY: cms_qapi_five_elements (Element 3)] Why not the others: A subtracts six trays by doubling the three trays with errors; B counts four errors as four failed trays instead of three; D subtracts the three failed trays from 100 as if each were one percent.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->

**Q34.** A clinic's supply order lists 80 line items. Seventy-six lines are filled completely, two are partly filled and two are not filled. What is the fill rate, counting only lines filled completely?

A. 90%
B. 95%
C. 96%
D. 97.5%

### Answer key
**Q34: B** — Correct: 76 complete lines out of 80, so 76 / 80 = 0.95, and 76 / 80 x 100 = 95 percent. [VERIFY: ecfr_42cfr482_21 ((a)(2))] Why not the others: A treats the four short lines as eight; C subtracts the four short lines from 100 as if each were one percent; D counts the two partly filled lines as filled.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->

**Q35.** The OR has used immediate-use steam sterilization three times this week for the same set because only one copy exists. What does the CDC guideline say about this practice?

A. IUSS is the preferred method whenever a set is needed quickly.
B. IUSS should be used more often to shorten turnaround time.
C. IUSS is acceptable for any set as long as a chemical indicator is used.
D. IUSS should not substitute for buying enough instrument sets.

### Answer key
**Q35: D** — Correct: the CDC says flash sterilization should not substitute for purchasing more sets or be used for convenience. [VERIFY: cdc_ds_flash_sterilization (Uses)] Why not the others: A reverses the guideline, which prefers the wrapped method; B uses IUSS to save time, which the guideline says not to do; C ignores the reasons the guideline gives against routine IUSS.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->

**Q36.** A department tracks how many of its IUSS cycles involve implantable devices. Why is this a useful quality measure?

A. The count shows how fast the sterilizer heats up between cycles.
B. Implant cycles are exempt from tracking, so the count checks that rule.
C. IUSS of implants is the CDC's preferred practice, so a higher count is better.
D. Each case is one the CDC advises against, flagging a planning gap.

### Answer key
**Q36: D** — Correct: the CDC does not recommend flash sterilization for implantable devices because of the risk of serious infection. [VERIFY: cdc_ds_flash_sterilization (Uses)] Why not the others: A confuses a practice measure with an equipment performance reading; B misstates implant handling, which calls for more records, not fewer; C reverses the guideline's position on implants.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->

**Q37.** The department wants a benchmark for how long it takes to return a set to service. Which measure fits best?

A. Time from soiled receipt in decontamination to sterile and ready
B. Number of instruments in the set compared with the count sheet
C. Length of the surgical case in which the set is used
D. Time a set spends on the sterile storage shelf before it is used

### Answer key
**Q37: A** — Correct: turnaround time runs from soiled receipt to ready-for-use, and the quality program tracks it as an indicator. [VERIFY: ecfr_42cfr482_21 ((a)(2))] Why not the others: B measures tray accuracy, not time; C is an operating room measure outside the department's process; D measures storage time, not how fast the department reprocesses the set.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->

**Q38.** Which measure is a direct check of case cart accuracy?

A. The time the cart spends in the elevator on the way to the OR
B. The average weight of a loaded case cart
C. The number of carts washed in the cart washer each shift
D. The share of carts that match the pick list exactly

### Answer key
**Q38: D** — Correct: case cart accuracy compares each cart against its pick list, a check quality programs validate. [VERIFY: va_vha_directive_1116 (6.a(2)(l))] Why not the others: A measures transport, not cart contents; B has no link to whether the right items were picked; C measures cleaning volume, not whether carts were filled correctly.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->

**Q39.** A sterilization failure leads to an instrument recall. According to the CDC's performance indicators, what should the department ask next?

A. Whether the recall can be skipped if no patient has complained
B. How to remove the failed load from the records
C. Whether more staff training or equipment maintenance is needed
D. Which technician should be disciplined for the failure

### Answer key
**Q39: C** — Correct: the CDC pairs monitoring failures that lead to recall with assessing training and maintenance needs. [VERIFY: cdc_ds_performance_indicators (Performance indicators)] Why not the others: A ignores that recalled items are retrieved whether or not anyone complained; B hides the failure instead of learning from it; D looks for blame instead of the training or equipment cause.

<!-- TAG: s1 | OUTLINE: 1.V.A | TEACH: ch03-benchmarks -->


## Quality improvement programs (1.V.B) {#ch03-qi-programs}

**Quality assurance and quality improvement.** *Quality assurance* checks work against a standard and catches what falls short, such as a tray audit or a chemical indicator check. *Quality improvement* changes the process so the problem stops happening. *Total quality management* and *continuous quality improvement* describe organization-wide, never-finished versions of that idea. The CMS hospital rule asks for exactly that kind of program: ongoing, hospital-wide and data-driven. [VERIFY: ecfr_42cfr482_21 (482.21 introductory text)] Its improvement activities must track errors and adverse events, analyze their causes and put preventive actions in place. [VERIFY: ecfr_42cfr482_21 ((c)(2))] The VA directive likewise builds its quality system on managing processes, continuous improvement and using data to make decisions. [VERIFY: va_vha_directive_1116 (6.a(1))]

**Plan-Do-Study-Act (PDSA).** PDSA is a cycle for testing a change. *Plan* the change and predict what will happen. *Do* the test on a small scale, such as one shift or one tray type, and record what happens. [VERIFY: cms_qapi_pdsa_template (Do)] *Study* the results against the prediction. *Act* on what you learned: adapt the change and run another cycle, adopt it and expand it more widely, or abandon it and try a different approach. [VERIFY: cms_qapi_pdsa_template (Act)] Most projects take several cycles.

**Lean.** Lean streamlines a process by finding and removing steps that add no value, called *waste*. [VERIFY: ahrq_workflow_lean (Description)] It names seven wastes: defects, waiting, motion, inventory, overproduction, overprocessing, and transport and handling. [VERIFY: ahrq_workflow_lean (Description)] In a central service department, a technician walking across the room for every peel pouch is motion waste, and trays sitting at the sterilizer while the operator does other work is waiting.

**Six Sigma.** Six Sigma is an organization-wide method for cutting errors that relies on statistics and on project leaders trained to levels called green belts and black belts. [VERIFY: ahrq_workflow_six_sigma (Description)] Its main aim is to reduce variation in a process. [VERIFY: ahrq_workflow_six_sigma (Uses)] Projects follow five steps, known as DMAIC: Define the project, Measure the current state, Analyze to find causes, Improve by piloting and putting solutions in place, and Control to keep the gains. [VERIFY: ahrq_workflow_six_sigma (How do I use this tool?)] The two are sometimes combined as "Lean Six Sigma."

**Root cause analysis.** When something goes wrong, a *root cause analysis* asks why it happened, so the team can prevent it from happening again. [VERIFY: ahrq_workflow_root_cause (Description)] A team of people who know the process maps it, looks for where it failed, redesigns it and pilots the change with a small group before using it everywhere. [VERIFY: ahrq_workflow_root_cause (How do I use this tool?)] The question is "what in the process let this happen," not "whose fault is it."

**Your role.** Quality programs depend on front-line staff. CMS guidance describes a culture in which staff feel comfortable identifying and reporting quality problems and chances to improve. [VERIFY: cms_qapi_five_elements (Element 2)] You report problems you see, collect the data your department asks for, follow changed procedures as written and take part in improvement projects when invited.

### Practice set: improving quality (Q40-Q45)

**Q40.** A team testing a new tray-wrapping step tries it on one shift for two weeks before deciding whether to use it everywhere. Which phase of the PDSA cycle is this small-scale trial?

A. Plan
B. Act
C. Study
D. Do

### Answer key
**Q40: D** — Correct: the Do step carries out the planned change on a small scale and records what happens. [VERIFY: cms_qapi_pdsa_template (Do)] Why not the others: A sets out the change and the prediction, before any trial runs; B decides to adapt, adopt or abandon after the results are studied; C compares results with the prediction after the trial.

<!-- TAG: s1 | OUTLINE: 1.V.B | TEACH: ch03-qi-programs -->

**Q41.** After a PDSA test, the data show a new labeling method cut labeling errors in half on the trial shift. Which "Act" choice fits?

A. Abandon the change and return to the old method.
B. Skip the Study step, since the result looks good.
C. Adopt it and consider expanding it to other shifts.
D. Stop collecting data, since the problem is now solved.

### Answer key
**Q41: C** — Correct: when a test works, the Act step can adopt the change and expand it more widely. [VERIFY: cms_qapi_pdsa_template (Act)] Why not the others: A throws out a change that met its aim; B leaves out analysis that the cycle requires before acting; D ends the measurement that shows whether the gain holds.

<!-- TAG: s1 | OUTLINE: 1.V.B | TEACH: ch03-qi-programs -->

**Q42.** In a Lean review, observers note that technicians walk across the prep room several times an hour to get peel pouches. Which type of waste is this?

A. Defects
B. Inventory
C. Overproduction
D. Motion

### Answer key
**Q42: D** — Correct: unnecessary movement of people is motion, one of Lean's seven wastes. [VERIFY: ahrq_workflow_lean (Description)] Why not the others: A means errors that need rework, such as a tray missing an instrument; B means excess stock on hand, not the walking needed to reach it; C means making more than is needed, such as assembling extra sets no one ordered.

<!-- TAG: s1 | OUTLINE: 1.V.B | TEACH: ch03-qi-programs -->

**Q43.** A Six Sigma team has put a fix in place and now sets up monitoring so the improvement lasts. Which DMAIC step is this?

A. Analyze
B. Define
C. Measure
D. Control

### Answer key
**Q43: D** — Correct: Control is the last step, in which the team maintains the gains. [VERIFY: ahrq_workflow_six_sigma (How do I use this tool?)] Why not the others: A looks for the causes of the problem before any fix; B sets the project and its goal at the start; C records the current state before changes are made.

<!-- TAG: s1 | OUTLINE: 1.V.B | TEACH: ch03-qi-programs -->

**Q44.** A wet pack problem keeps recurring after a particular sterilizer load type. What is the main goal of a root cause analysis of this problem?

A. Prove that the sterilizer manufacturer is at fault
B. Find why it happens so the process can be fixed
C. Identify which technician to discipline for the wet packs
D. Document the wet packs so the problem is on record

### Answer key
**Q44: B** — Correct: root cause analysis determines why a problem occurred so it can be prevented from happening again. [VERIFY: ahrq_workflow_root_cause (Description)] Why not the others: A starts with a conclusion instead of investigating causes; C turns the review into blame instead of process repair; D records the problem without trying to fix it.

<!-- TAG: s1 | OUTLINE: 1.V.B | TEACH: ch03-qi-programs -->

**Q45.** Which description best fits the CMS requirement for a hospital's quality program?

A. A program run by outside consultants alone
B. A yearly inspection limited to the surgical department
C. Ongoing, hospital-wide and driven by data
D. A review held after a patient is harmed

### Answer key
**Q45: C** — Correct: CMS wants a quality program that never stops, covers every department and rests on data. [VERIFY: ecfr_42cfr482_21 (482.21)] Why not the others: A excludes the hospital departments the rule says must take part; B is one-time and limited, while the rule is ongoing and hospital-wide; D waits for harm instead of tracking indicators continuously.

<!-- TAG: s1 | OUTLINE: 1.V.B | TEACH: ch03-qi-programs -->

