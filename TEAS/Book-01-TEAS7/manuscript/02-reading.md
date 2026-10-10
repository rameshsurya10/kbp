<!-- drafting-notes
Chapter 2 (Reading), Task 4. Replaces the Task 1 scaffolding stub in full. 105
items: Key Ideas and Details 40 (Q1-Q40), Craft and Structure 25 (Q41-Q65),
Integration of Knowledge and Ideas 40 (Q66-Q105), matching EXAM-FACTS.md
section 1's 15/9/15 exam ratio scaled up for practice volume. Every passage,
table, and scenario below is an original composition written for this book;
none reproduces or closely paraphrases a published source, per
CONVENTIONS.md section 6. The answer-key letter sequence was planned before
drafting to satisfy CONVENTIONS.md section 11 (balance, run<=2, no repeated
4-window); re-measured with qa/measure.py after drafting, not just planned.
The ::: {.sec-reading} div opens before the chapter heading and stays open
across all 105 items' stems/options, closing only after Q105's final option
-- before its own "### Answer key" heading -- mirroring the Task 1 stub's
documented pattern, now extended across the whole chapter instead of one
sample item. Every other item's own "### Answer key" heading and key line
stay inside the div in the source; relocate_answer_keys() lifts all of them
out by matching the heading text itself, not by div position, so this is
safe (verified against generate_book.py's relocate_answer_keys(), which
scans line-by-line for "^#{2,4}\s+Answer key\s*$" regardless of surrounding
fenced-div context). "### Passage N" / "### Chart N" headings before each
set double as relocate_answer_keys()'s grouping markers, so the end-of-
chapter answers section is organized by passage automatically. Comment
stripped at build.

Task 12 retag (ATI outline R.2.1 / R.1.5, controller ruling): the six
fact-vs-opinion items (Q68, Q73, Q76, Q81, Q85, Q89) are now reading-cs and
the twelve single chart/table lookups (Q90-92, Q94, Q95, Q97, Q98, Q100-103,
Q105) are now reading-kid; inference, argument, paired-passage and
multi-step chart items (Q93, Q96, Q99, Q104) stay reading-iki. Items keep
their positions and numbers. Tag counts are now KID 52, C&S 31, IKI 22
(was 40/25/40; these are internal design numbers, not exam counts). The
fact-vs-opinion teaching moved to a "Fact versus opinion" subsection under
Craft and Structure.
-->

\newpage

::: {.sec-reading}
# Chapter 2: Reading

This chapter covers all three Reading sub-domains on the ATI TEAS, Version 7: Key Ideas and Details, Craft and Structure, and Integration of Knowledge and Ideas. Every passage, table, and scenario in this chapter, including every workplace memo, health-literacy notice, narrative, and persuasive argument, was written specifically for this book. Read each passage in full before looking at the questions that follow it, and answer strictly from what the passage states or reasonably implies, not from outside knowledge.

::: {.callout}
**Reading tip.** Skim a passage's first and last sentences before reading the questions attached to it — they usually preview the passage's main idea. For a question about a specific detail, go back and reread the relevant sentence rather than relying on memory; the exam rewards accuracy over speed.
:::

## Key Ideas and Details

Key Ideas and Details questions ask you to identify a passage's main idea, locate specific supporting details, draw a reasonable inference from what the passage states, and follow the order in which events or steps occur. A main-idea question asks what the whole passage is about, not what one sentence says. A detail question has one correct answer stated directly in the text — find it rather than guess. An inference question asks what the passage implies without stating it outright; the correct answer must still be supported by the text, not invented. A sequence question asks what happened first, last, or in what order — reread the passage's actual order rather than relying on the order the question lists the events. A chart or table question asks you to find one value in a schedule, label, or directory: read the row and column labels carefully before answering, since the exam expects an exact reading, not an estimate. The single-table lookups at the end of this chapter (Charts 20–23) belong to this sub-domain.

### Passage 1 — Hand-hygiene policy

All clinical staff at Riverbend Medical Center must follow the hand-hygiene policy posted outside every patient room. Staff wash their hands with soap and water for at least twenty seconds before entering a room, apply alcohol-based hand sanitizer immediately after touching any equipment inside the room, and wash again with soap and water before leaving if they have touched a wound dressing or bodily fluid. The policy was updated last spring after an infection-control audit found that sanitizer alone was not removing all residue from gloved hands that had touched adhesive bandages. Supervisors now check hand-hygiene compliance twice each shift by observing staff for thirty seconds without announcing the check in advance.

**Q1.** What is the main idea of this notice?

A. Riverbend Medical Center recently failed an infection-control audit.
B. Alcohol-based sanitizer is more effective than soap and water.
C. Staff follow an updated hygiene sequence.
D. Supervisors announce hand-hygiene checks before observing staff.

### Answer key
**Q1: C** — The notice describes a specific, updated sequence of hand-hygiene steps staff must follow for every room, which is the point of the whole passage. Wrong paths: A overstates a single finding from an audit as if the hospital failed it outright, which the passage does not say; B compares sanitizer and soap-and-water effectiveness, a comparison the passage never makes; D directly contradicts the passage, which states checks are unannounced.

<!-- TAG: reading-kid -->

**Q2.** According to the notice, when must staff wash with soap and water again before leaving a room?

A. Whenever they enter the room
B. Twice during every shift
C. Only if a supervisor specifically requests it during a scheduled shift check
D. If they touched a wound dressing or bodily fluid

### Answer key
**Q2: D** — The passage states staff wash again before leaving "if they have touched a wound dressing or bodily fluid," a specific, stated condition. Wrong paths: A describes the entry step, not the exit step the question asks about; B describes how often supervisors check compliance, not when staff must rewash; C invents a condition the passage never states.

<!-- TAG: reading-kid -->

**Q3.** Why was the hand-hygiene policy updated last spring?

A. Staff complained that sanitizer dried out their skin.
B. An audit found sanitizer left residue on hands.
C. A new hospital wing opened.
D. The hospital hired new supervisors.

### Answer key
**Q3: B** — The passage states the update followed an audit finding that sanitizer alone left residue on gloved hands after touching adhesive bandages. Wrong paths: A invents a complaint the passage never mentions; C introduces an unrelated event not in the passage; D reverses cause and effect — the passage never says new supervisors caused the update.

<!-- TAG: reading-kid -->

**Q4.** What can be inferred about why supervisors check compliance without warning staff in advance?

A. Unannounced checks reveal normal behavior.
B. Staff asked for surprise checks.
C. Announced checks take too much time.
D. The policy requires two supervisors per shift.

### Answer key
**Q4: A** — Since the passage emphasizes the check happens "without announcing... in advance," the reasonable inference is that this reveals staff's normal behavior rather than behavior performed only for an observer. Wrong paths: B invents a request the passage never mentions; C introduces a reason (time) the passage never gives; D misreads the "twice each shift" detail as a staffing count.

<!-- TAG: reading-kid -->

**Q5.** Based on the notice, what is the correct order of actions for a staff member entering, working in, and leaving a room where they touched a wound dressing?

A. Sanitize, wash before entering, wash before leaving
B. Wash on entry, sanitize, wash on exit
C. Wash before leaving, sanitize, wash before entering
D. Sanitize twice, skip washing

### Answer key
**Q5: B** — The passage lists the steps in this exact order: wash before entering, sanitize after touching equipment, then wash again before leaving if a dressing or fluid was touched. Wrong paths: A reverses the first two steps; C reverses the entire sequence; D omits the required entry and exit washes the passage clearly states.

<!-- TAG: reading-kid -->

### Passage 2 — Community garden

The Maple Street Community Garden opened nine years ago on a vacant lot donated by a retired teacher. In its first season, twelve families grew vegetables in raised beds built by neighborhood volunteers. The garden now includes forty plots, a shared toolshed, and a rain-collection barrel that supplies water during dry weeks. Each plot holder agrees to keep weeds under control and to donate at least one bag of produce per month to the food pantry two blocks away. Last year, plot holders donated over six hundred pounds of vegetables, more than double the amount donated the year the garden opened.

**Q6.** How many plots does the garden currently include?

A. Twelve
B. Nine
C. Two
D. Forty

### Answer key
**Q6: D** — The passage states the garden "now includes forty plots." Wrong paths: A is the number of families in the first season, not the current plot count; B is the garden's age in years; C is the distance in blocks to the food pantry.

<!-- TAG: reading-kid -->

**Q7.** What can be inferred about produce donations from the founding year to last year?

A. Donations decreased every year.
B. Donations stayed exactly the same.
C. Donations more than doubled over time.
D. No donations were made in the founding year.

### Answer key
**Q7: C** — The passage states last year's total was "more than double the amount donated the year the garden opened," directly supporting this inference. Wrong paths: A and B contradict the stated increase; D contradicts the comparison, which requires a founding-year total to double from.

<!-- TAG: reading-kid -->

**Q8.** What is the main idea of this passage?

A. The garden has grown and gives more to the pantry.
B. A retired teacher still manages the garden today.
C. The garden struggles to find enough water during dry weeks.
D. Most plot holders no longer donate produce.

### Answer key
**Q8: A** — The passage traces the garden's growth in plots and its rising donations, which is its overall point. Wrong paths: B assumes the teacher still manages the garden, which the passage never states past the donation; C misreads the rain barrel as evidence of a struggle rather than a solution; D contradicts the passage's stated donation increase.

<!-- TAG: reading-kid -->

**Q9.** Which detail supports the idea that the community relies on the garden as a food resource?

A. Every plot holder donates monthly to the pantry.
B. The garden has a toolshed.
C. The original garden lot was donated years ago by a retired local schoolteacher.
D. The garden opened nine years ago.

### Answer key
**Q9: A** — The monthly food-pantry donation directly ties the garden to feeding the wider community, unlike the other details. Wrong paths: B describes a storage structure unrelated to food access; C explains the land's origin, not its role in feeding people; D is a date, not evidence of food reliance.

<!-- TAG: reading-kid -->

**Q10.** Based on the passage, what change occurred between the garden's first season and now regarding its plot count and water supply?

A. The number of plots decreased while the water supply increased.
B. Both the number of plots and the water supply decreased.
C. Plots grew to forty, and a rain barrel now supplies water.
D. Neither the number of plots nor the water supply changed.

### Answer key
**Q10: C** — The passage states the plot count grew to forty and that a rain barrel now supplies water during dry weeks, a detail absent from the founding description. Wrong paths: A and B both claim a decrease the passage never states; D contradicts both stated changes.

<!-- TAG: reading-kid -->

### Passage 3 — Loading-dock schedule

Effective the first Monday of next month, the loading dock at Hartwell Distribution will switch from a first-come, first-served truck schedule to a reserved time-slot system. Drivers will book a thirty-minute unloading window online at least one day in advance. Any truck arriving more than fifteen minutes after its booked window forfeits that slot and must wait for the next open one, which may not be available for several hours. Dock supervisors say the change follows months of complaints about trucks idling for up to three hours during the current first-come, first-served system. Drivers who arrive without a reservation will still be accommodated, but only after every reserved truck for that hour has been unloaded.

**Q11.** Under the new system, how far in advance must a driver book an unloading window?

A. Thirty minutes
B. At least one day
C. Three hours
D. Fifteen minutes

### Answer key
**Q11: B** — The passage states drivers book their window "at least one day in advance." Wrong paths: A is the length of the unloading window itself, not the booking lead time; C is the old system's maximum idling time; D is the grace period before a slot is forfeited.

<!-- TAG: reading-kid -->

**Q12.** What happens to a truck that arrives more than fifteen minutes late for its reserved window?

A. It is unloaded immediately.
B. It receives priority over every reserved truck scheduled that hour.
C. It is turned away for the day.
D. It forfeits the slot and waits for the next open one.

### Answer key
**Q12: D** — The passage states a truck arriving more than fifteen minutes late "forfeits that slot and must wait for the next open one." Wrong paths: A and B both contradict the stated penalty; C overstates the consequence, since the passage only describes a wait, not a full-day turnaway.

<!-- TAG: reading-kid -->

**Q13.** What can be inferred about the reason Hartwell Distribution made this change?

A. Trucks were arriving too early.
B. Drivers had repeatedly requested longer, more flexible unloading windows each week.
C. The dock was closing permanently.
D. Long idling times under the old system had become a persistent problem.

### Answer key
**Q13: D** — The passage links the change to "months of complaints about trucks idling for up to three hours," directly supporting this inference. Wrong paths: A misreads the concern as early arrival rather than idling; B invents a request the passage never mentions; C is unsupported and contradicted by the dock continuing to operate under a new system.

<!-- TAG: reading-kid -->

**Q14.** What is the main idea of this notice?

A. Reserved trucks will now wait longer than unreserved ones.
B. The dock is reducing its hours of operation.
C. Reserved slots replace first-come service to cut idling.
D. Drivers no longer need to schedule unloading at all.

### Answer key
**Q14: C** — The passage's overall point is the switch to a reserved system, made specifically to address idling complaints. Wrong paths: A reverses the actual priority, since reserved trucks are unloaded first; B introduces hours of operation, a topic the passage never addresses; D directly contradicts the new booking requirement.

<!-- TAG: reading-kid -->

**Q15.** According to the notice, what happens first when an unreserved truck arrives during a busy hour?

A. It waits until every reserved truck for that hour has been unloaded.
B. It is unloaded before any reserved truck.
C. It is sent to a different dock.
D. It automatically receives the next day's first slot.

### Answer key
**Q15: A** — The passage states unreserved drivers are accommodated "only after every reserved truck for that hour has been unloaded." Wrong paths: B reverses the stated priority; C and D both invent outcomes the passage never describes.

<!-- TAG: reading-kid -->

### Passage 4 — Lighthouse keeping

Before automated lights, lighthouse keepers lived beside the tower they tended, often with their families, in some of the most remote locations along the coast. A keeper's daily duties included cleaning the lens, trimming the wick, and winding the mechanism that rotated the light through the night. Keepers also kept a logbook recording weather conditions, passing ships, and any repairs made to the equipment. Many stations required two keepers so that one could always be on watch while the other slept or handled supplies. By the mid-twentieth century, most lighthouses had been converted to electric, automated lights, and the resident keeper's job gradually disappeared.

**Q16.** According to the passage, why did many lighthouse stations require two keepers?

A. To reduce the cost of supplies
B. One watched while the other rested
C. Because the government required it by law
D. To compete for the fastest rotation speed

### Answer key
**Q16: B** — The passage states two keepers allowed "one could always be on watch while the other slept or handled supplies." Wrong paths: A invents a cost-saving motive the passage never states; C invents a legal requirement not mentioned; D invents a competition the passage never describes.

<!-- TAG: reading-kid -->

**Q17.** What did a keeper record in the logbook?

A. Only the number of visitors
B. All three: weather, ships, and repairs
C. Only equipment repairs
D. Only passing ships

### Answer key
**Q17: B** — The passage lists all three items directly: weather conditions, passing ships, and repairs. Wrong paths: A introduces visitors, which the passage never mentions; C and D each narrow the list to only one of the three stated items.

<!-- TAG: reading-kid -->

**Q18.** What can be inferred about why the resident keeper's job disappeared by the mid-twentieth century?

A. Lighthouses were torn down.
B. Ships no longer needed lighthouses.
C. Keepers retired without replacement.
D. Lights became fully automated.

### Answer key
**Q18: D** — The passage directly links automation to the job's disappearance, supporting this as the reasonable inference rather than the other, unsupported explanations. Wrong paths: A invents demolition the passage never mentions; B invents a claim about ships that contradicts the passage's focus on automation, not obsolescence; C invents a retirement pattern the passage never describes.

<!-- TAG: reading-kid -->

**Q19.** What is the main idea of this passage?

A. Lighthouse keepers mainly repaired ships.
B. Lighthouses were always automated.
C. The job eventually became automated.
D. Two keepers competed for the same job.

### Answer key
**Q19: C** — The passage describes the keeper's daily duties, living arrangement, and eventual replacement by automation, which together form its main idea. Wrong paths: A misreads "repairs made to the equipment" as ship repairs, which the passage never says; B directly contradicts the passage's own description of the pre-automation era; D misreads two keepers sharing duties as competing for one job.

<!-- TAG: reading-kid -->

**Q20.** Based on the passage, which came first: the requirement for two keepers at many stations, or the conversion to automated electric lights?

A. The conversion to automated lights came first.
B. Two keepers came before automated lights.
C. Both happened at the same time.
D. The passage does not mention keepers at all.

### Answer key
**Q20: B** — The passage describes the two-keeper system as part of the earlier, staffed era, before the mid-twentieth-century conversion to automation. Wrong paths: A reverses the actual order; C contradicts the passage's clear sequence; D is false, since keepers are the passage's main subject.

<!-- TAG: reading-kid -->

### Passage 5 — Antibiotic instructions

Take the prescribed antibiotic twice a day, once in the morning and once in the evening, until the full ten-day course is finished, even if symptoms improve after a few days. Take each dose with food to reduce stomach upset. Do not skip doses or double up if a dose is missed; instead, take the missed dose as soon as it is remembered unless it is almost time for the next one. Contact the clinic if a rash, severe diarrhea, or difficulty breathing develops. Schedule a follow-up appointment for ten days after the last dose to confirm the infection has cleared.

**Q21.** What is the main idea of these instructions?

A. Finish the course, watch for warning signs, attend follow-up.
B. Stop the antibiotic once symptoms improve.
C. Take two doses at once if one is missed.
D. No follow-up appointment is needed after finishing the antibiotic.

### Answer key
**Q21: A** — The instructions as a whole cover finishing the course, watching for warning signs, and scheduling follow-up care. Wrong paths: B directly contradicts the instruction to finish the full course regardless of early improvement; C directly contradicts the instruction never to double a dose; D contradicts the stated follow-up requirement.

<!-- TAG: reading-kid -->

**Q22.** What should a patient do if a dose is missed?

A. Take it once remembered.
B. Double the next dose.
C. Stop taking the antibiotic.
D. Wait until the next day.

### Answer key
**Q22: A** — The instructions state exactly this: take the missed dose as soon as remembered unless the next dose is almost due. Wrong paths: B directly contradicts the instruction not to double up; C contradicts the instruction to finish the full course; D invents a waiting period the instructions never state.

<!-- TAG: reading-kid -->

**Q23.** Which symptom should prompt a patient to contact the clinic?

A. Mild tiredness
B. Improved appetite
C. A slightly upset stomach
D. Difficulty breathing

### Answer key
**Q23: D** — Difficulty breathing is one of the three symptoms the instructions specifically name as a reason to contact the clinic. Wrong paths: A and B are not mentioned as warning signs at all; C is addressed separately by the instruction to take doses with food, not listed as a contact-the-clinic symptom.

<!-- TAG: reading-kid -->

**Q24.** What can be inferred about why the instructions say to finish all ten days even if symptoms improve?

A. The medication becomes more effective over time.
B. Symptoms always return after five days.
C. Stopping early could let it persist or return.
D. The pharmacy requires all pills to be used.

### Answer key
**Q24: C** — The instruction to finish the full course despite early improvement reasonably implies that stopping early risks an incompletely treated infection. Wrong paths: A invents a claim about increasing effectiveness the passage never makes; B invents a specific, universal timeline not supported by the text; D invents a pharmacy policy unrelated to the medical reasoning implied.

<!-- TAG: reading-kid -->

**Q25.** According to the instructions, what should happen ten days after the last dose?

A. A new prescription should begin.
B. The patient should stop monitoring for a rash.
C. A follow-up check confirms it cleared.
D. The patient should double the original dose.

### Answer key
**Q25: C** — The instructions state a follow-up appointment should occur ten days after the last dose to confirm the infection has cleared. Wrong paths: A invents a new prescription not mentioned; B invents a change to warning-sign monitoring the instructions never state; D contradicts the earlier instruction never to double a dose.

<!-- TAG: reading-kid -->

### Passage 6 — Flexible-work policy

Employees who wish to work from home may request a flexible arrangement through their supervisor at least two weeks before the desired start date. Requests are evaluated based on job duties, team coverage needs, and the employee's performance history. Approved arrangements are reviewed every six months, and either the employee or the supervisor may end the arrangement with two weeks' notice. Employees working from home must be reachable during core hours, from ten in the morning until three in the afternoon, and must attend any meeting flagged as mandatory, whether in person or by video.

**Q26.** How far in advance must an employee submit a flexible-work request?

A. One week
B. At least two weeks
C. Six months, at each scheduled review
D. One month

### Answer key
**Q26: B** — The passage states requests must be made "at least two weeks before the desired start date." Wrong paths: A shortens the stated lead time; C is the review interval for approved arrangements, not the request lead time; D invents a figure the passage never states.

<!-- TAG: reading-kid -->

**Q27.** During what hours must an employee working from home be reachable?

A. All day, with no breaks
B. Only during mandatory meetings
C. Nine in the morning until five in the evening
D. Ten in the morning until three in the afternoon

### Answer key
**Q27: D** — The passage states core hours run "from ten in the morning until three in the afternoon." Wrong paths: A overstates the requirement beyond what the passage says; B narrows reachability to only meetings, contradicting the broader core-hours requirement; C invents different hours not stated in the passage.

<!-- TAG: reading-kid -->

**Q28.** What can be inferred about why arrangements are reviewed every six months?

A. It lets the arrangement adjust as needs change.
B. It is required by a law mentioned in the passage.
C. It replaces the two-week notice requirement.
D. It only applies to new employees.

### Answer key
**Q28: A** — Since requests are evaluated on job duties and coverage needs, a periodic review reasonably allows those same factors to be reconsidered as circumstances change. Wrong paths: B invents a law the passage never mentions; C misreads the review as replacing, rather than existing alongside, the separate notice requirement; D invents a restriction to new employees the passage never states.

<!-- TAG: reading-kid -->

**Q29.** What is the main idea of this policy?

A. Working from home is available to all employees automatically.
B. Supervisors alone decide when meetings are mandatory.
C. Core hours apply only to in-person employees.
D. Arrangements follow a set request-and-review process.

### Answer key
**Q29: D** — The passage describes a full process: request, evaluation, periodic review, and notice to end, which together form its main idea. Wrong paths: A contradicts the passage's evaluation step, which shows approval is not automatic; B invents a claim about who flags meetings, which the passage never addresses; C misapplies core hours, which the passage specifically ties to remote employees.

<!-- TAG: reading-kid -->

**Q30.** Based on the passage, what is the correct order of events for someone requesting a flexible arrangement?

A. Submit the request early, get evaluated, then begin, subject to review.
B. Begin working from home immediately, then submit a request.
C. The six-month review happens before the request is submitted.
D. The two weeks' notice applies only to ending the arrangement, never to starting one.

### Answer key
**Q30: A** — This matches the passage's stated order: request, evaluation, approval, and later review. Wrong paths: B reverses the actual order, since approval comes before the arrangement begins; C reverses the review and the request, which cannot happen before an arrangement exists; D contradicts the passage, which also requires two weeks' notice before the arrangement starts.

<!-- TAG: reading-kid -->

### Passage 7 — Ice-storm shift

Maria had worked the overnight shift for six years, but the ice storm that hit the city that January was unlike anything she remembered. By the time she reached the hospital, three inches of ice coated the parking lot, and half her usual team had called in stuck. She spent the first hour helping triage patients who had slipped on their own front steps, then spent the next several hours rotating between two units that were normally staffed separately. Around four in the morning, a supply truck finally made it through, delivering IV bags that had nearly run out. Maria did not sit down until her replacement arrived at seven, nearly twelve hours after she had walked in the door.

**Q31.** What can be inferred about the hospital's staffing that night?

A. The hospital had more staff than usual because of the storm.
B. Maria worked her normal, unchanged shift.
C. The storm cut staff, so Maria covered extra duties.
D. Maria was the only nurse in the entire hospital.

### Answer key
**Q31: C** — Since half her usual team "called in stuck" and Maria ended up "rotating between two units that were normally staffed separately," the passage supports this inference directly. Wrong paths: A contradicts the stated staff shortage; B contradicts the extended, unusual demands described; D overstates the situation beyond what the passage supports.

<!-- TAG: reading-kid -->

**Q32.** What arrived at the hospital around four in the morning?

A. A replacement nurse
B. A supply truck with IV bags
C. An ambulance
D. A weather report for the region

### Answer key
**Q32: B** — The passage states a supply truck "finally made it through, delivering IV bags" around four in the morning. Wrong paths: A confuses this with the seven o'clock replacement arrival; C and D both invent events the passage never describes.

<!-- TAG: reading-kid -->

**Q33.** What is the main idea of this passage?

A. Maria worked a long, hard shift.
B. Maria called in sick during the storm.
C. The hospital closed during the storm.
D. Maria's replacement arrived early.

### Answer key
**Q33: A** — The passage's details, the storm's severity, the staff shortage, and the extended hours, all build toward this main idea. Wrong paths: B directly contradicts Maria's presence throughout the shift; C is never stated or implied, since the hospital clearly continued operating; D contradicts the stated nearly-twelve-hour length of the shift.

<!-- TAG: reading-kid -->

**Q34.** According to the passage, what did Maria do immediately after reaching the hospital, before the supply truck arrived?

A. She went home to wait out the storm.
B. She began triaging fall patients.
C. She left with her replacement.
D. She ran out of IV bags and stopped working.

### Answer key
**Q34: B** — The passage states this was the first task she handled, "the first hour helping triage patients who had slipped on their own front steps." Wrong paths: A directly contradicts her staying for nearly twelve hours; C describes an event that happens at the very end of the shift, not before the truck; D invents an outcome the passage never describes, since the truck arrived before supplies fully ran out.

<!-- TAG: reading-kid -->

**Q35.** What can be inferred about how long Maria worked that night, based on the passage?

A. About three hours after her shift began
B. About one hour
C. Nearly twelve hours
D. Exactly six years

### Answer key
**Q35: C** — The passage states she did not sit down "until her replacement arrived at seven, nearly twelve hours after she had walked in the door." Wrong paths: A and B both understate the stated length; D confuses her years of overnight-shift experience with the length of this one shift.

<!-- TAG: reading-kid -->

### Passage 8 — Water-quality testing

A city's water utility tests its supply at multiple points: at the treatment plant before water enters the distribution system, at several points along the pipe network, and at customer taps in different neighborhoods. Samples are tested for bacteria weekly and for a broader panel of chemicals, including lead and copper, at least once per quarter. If any sample exceeds a safety threshold, the utility must retest within twenty-four hours and notify affected customers within thirty days, or sooner if the risk is immediate. Results from all testing points are published in an annual water-quality report available to any resident who requests one.

**Q36.** How often are customer-tap samples tested for a broader chemical panel, including lead and copper?

A. Weekly
B. Daily
C. Once a year only, at the annual review
D. At least once per quarter

### Answer key
**Q36: D** — The passage states the broader chemical panel, including lead and copper, is tested "at least once per quarter." Wrong paths: A is the frequency for bacteria testing, not the chemical panel; B invents a frequency the passage never states; C confuses the annual report with the quarterly testing schedule.

<!-- TAG: reading-kid -->

**Q37.** What must the utility do if a sample exceeds a safety threshold?

A. Shut down the entire system immediately.
B. Retest quickly; notify within thirty days.
C. Wait for the annual report to disclose the result.
D. Only notify the state government, not customers.

### Answer key
**Q37: B** — The passage states this exact two-part response: retest within twenty-four hours, notify within thirty days, or sooner for immediate risk. Wrong paths: A invents a shutdown response the passage never describes; C directly contradicts the thirty-day (or sooner) notification requirement; D invents a government-only notice that contradicts the stated customer notification.

<!-- TAG: reading-kid -->

**Q38.** What is the main idea of this passage?

A. The utility only tests water once a year.
B. Lead and copper are never tested.
C. It tests water safety at many points.
D. Customers must test their own water.

### Answer key
**Q38: C** — The passage describes the utility's ongoing testing locations, schedule, and notification process, which together form its main idea. Wrong paths: A contradicts the weekly and quarterly testing described; B directly contradicts the stated quarterly lead-and-copper testing; D contradicts the passage, which describes the utility, not customers, doing the testing.

<!-- TAG: reading-kid -->

**Q39.** What can be inferred about why the utility tests at customer taps, not just at the treatment plant?

A. Contamination can occur later, in the pipe network.
B. Customer taps are cheaper to test.
C. The treatment plant does not produce reliable results.
D. Testing at taps replaces testing at the plant entirely.

### Answer key
**Q39: A** — Testing at multiple points along the delivery path, not just at the source, reasonably implies the concern is contamination that could occur anywhere along the way. Wrong paths: B invents a cost comparison the passage never makes; C invents a reliability problem the passage never states; D contradicts the passage, which describes testing at all points, not a replacement of one with another.

<!-- TAG: reading-kid -->

**Q40.** Based on the passage, what is the correct order of steps after a sample exceeds a safety threshold?

A. Notify customers, then retest within thirty days.
B. Publish the annual report, then retest.
C. Notify the customers only after a full year has passed.
D. Always retest within a day, then notify within thirty days.

### Answer key
**Q40: D** — This matches the passage's stated order exactly: retest first, within twenty-four hours, then notify within thirty days or sooner. Wrong paths: A reverses the order and the timeframe; B invents an annual-report step that is unrelated to the immediate response process; C contradicts the stated thirty-day (or sooner) window.

<!-- TAG: reading-kid -->

## Craft and Structure

Craft and Structure questions ask what an author is trying to accomplish, whose viewpoint a passage reflects, how a passage is organized, and what a word or phrase means given its surrounding context. An author's-purpose question asks why the passage was written: to inform, to persuade, to explain, or to reflect. A point-of-view question asks whose perspective the passage takes. A text-structure question asks how the passage is built: as a sequence, a cause-and-effect explanation, a comparison, or a problem followed by a response. A word-in-context question is answered from the sentence around the word, not from an outside dictionary definition — substitute each option into the sentence and see which one keeps the same meaning.

### Fact versus opinion

A fact-versus-opinion question asks which statement could be checked and which one expresses the author's view. A fact is a statement that can be checked and confirmed, such as a measurement, a date, a price, or a reported result. An opinion expresses a belief, prediction, or judgment, and it is often signaled by words like "believe," "should," "best," or "likely." A claim the author asserts with no evidence, such as an unsupported cost estimate, is treated the same way as an opinion: the reader cannot confirm it from the passage. The fact-versus-opinion items in this chapter sit with the argument passages later on (Q68, Q73, Q76, Q81, Q85, and Q89), but they test this Craft and Structure skill.

### Passage 9 — Break-room hours memo

Some employees have asked why the break room now closes at nine each night instead of staying open around the clock. The honest answer is simple: unsupervised access after hours led to repeated problems, from unwashed dishes piling up to the refrigerator being left open overnight, spoiling shared food for everyone. Closing the room at nine, while inconvenient for the handful of people working late, protects a shared space the rest of the staff depends on every single day. I understand the frustration, but the alternative, an unmonitored room deteriorating week after week, serves no one.

**Q41.** What is the primary purpose of this passage?

A. To announce a new refrigerator brand
B. To advertise extended break-room hours
C. To apologize for previous break-room damage
D. To explain and justify a change in break-room hours

### Answer key
**Q41: D** — The passage directly explains why the hours changed and defends the decision against employee frustration, which is its clear purpose. Wrong paths: A invents a topic never mentioned; B contradicts the passage, which describes reduced hours, not extended ones; C misreads the passage's explanation as an apology, when it instead defends the decision.

<!-- TAG: reading-cs -->

**Q42.** Whose point of view is expressed in this passage?

A. An anonymous employee who dislikes the change
B. A customer unaffected by the policy
C. A manager or supervisor defending the new policy
D. A late-night employee protesting the closure

### Answer key
**Q42: C** — The writer defends a policy decision and directly addresses employee frustration, a voice consistent with someone responsible for the policy. Wrong paths: A and D both describe someone opposed to the change, which contradicts the passage's defensive tone; B invents a customer perspective irrelevant to an internal break-room policy.

<!-- TAG: reading-cs -->

**Q43.** How is this passage primarily organized?

A. As a numbered list of instructions
B. As a problem followed by the decision made to address it
C. As a comparison between two unrelated policies
D. As a timeline of historical events

### Answer key
**Q43: B** — The passage opens with the problems that occurred, then presents the closing-hours decision as the response to those problems. Wrong paths: A misreads the prose paragraph as a numbered list, which it is not; C invents a second, unrelated policy the passage never compares; D misreads the passage as a historical timeline rather than a single decision's justification.

<!-- TAG: reading-cs -->

**Q44.** As used in the passage, what does "deteriorating" most nearly mean?

A. Improving
B. Expanding
C. Remaining unchanged
D. Gradually getting worse

### Answer key
**Q44: D** — In context, "an unmonitored room deteriorating week after week" describes ongoing decline, matching "gradually getting worse." Wrong paths: A is nearly the opposite meaning; B describes growth, not decline; C contradicts "week after week," which signals ongoing change, not stability.

<!-- TAG: reading-cs -->

**Q45.** As used in the passage, what does "unsupervised" most nearly mean?

A. Locked
B. With no one watching it at all
C. Newly built
D. Frequently cleaned by staff each night

### Answer key
**Q45: B** — "Unsupervised access after hours" fits the meaning of access with no one monitoring it. Wrong paths: A describes a different physical state, being locked, not unmonitored; C and D both invent unrelated meanings not supported by the sentence.

<!-- TAG: reading-cs -->

### Passage 10 — Why bread dough rises

When a baker mixes yeast into dough, the yeast begins consuming the sugars naturally present in the flour. As it feeds, the yeast releases carbon dioxide gas, and tiny bubbles form throughout the dough. Because gluten, a stretchy protein network formed when flour is kneaded, traps these bubbles rather than letting them escape, the dough expands instead of staying flat. A warm room speeds this process along, since yeast is more active at warmer temperatures, while a cold refrigerator slows it down, which is why some bakers let dough rise overnight in the refrigerator for a milder flavor rather than a faster rise.

**Q46.** How is this passage primarily organized?

A. As a cause-and-effect explanation of how dough rises
B. As a set of numbered baking instructions
C. As a comparison of two unrelated recipes
D. As a narrative about a specific baker

### Answer key
**Q46: A** — Each sentence explains what causes the next event: yeast feeds, gas forms, gluten traps it, and the dough expands, which is a cause-and-effect structure. Wrong paths: B misreads the explanatory prose as a numbered instruction list, which it is not; C invents a second recipe the passage never mentions; D misreads the general explanation as a story about one specific baker.

<!-- TAG: reading-cs -->

**Q47.** What is the primary purpose of this passage?

A. To persuade readers to avoid baking bread
B. To advertise a brand of yeast
C. To explain the process that causes bread dough to rise
D. To criticize bakers who refrigerate dough

### Answer key
**Q47: C** — The passage's clear purpose is explaining the biological and chemical steps behind dough rising. Wrong paths: A contradicts the informative, non-persuasive tone; B invents a brand the passage never mentions; D contradicts the passage, which presents refrigeration neutrally, as a flavor tradeoff, not a criticism.

<!-- TAG: reading-cs -->

**Q48.** As used in the passage, what does "traps" most nearly mean?

A. Holds in place
B. Releases
C. Destroys
D. Measures the exact quantity

### Answer key
**Q48: A** — Gluten "traps these bubbles rather than letting them escape," matching the meaning of holding something in place. Wrong paths: B is the opposite of the intended meaning; C and D both invent meanings unrelated to the sentence's contrast between trapping and escaping.

<!-- TAG: reading-cs -->

**Q49.** As used in the passage, what does "expands" most nearly mean?

A. Shrinks down completely
B. Cools
C. Hardens
D. Grows larger

### Answer key
**Q49: D** — "The dough expands instead of staying flat" matches the meaning of growing larger, in contrast with staying flat. Wrong paths: A is the opposite meaning; B and C both invent unrelated properties the sentence does not describe.

<!-- TAG: reading-cs -->

**Q50.** From what point of view is this passage written?

A. A first-person account of one baker's personal disaster
B. A neutral, informative explanation not tied to a specific narrator
C. A frustrated customer's complaint
D. A persuasive appeal to buy a specific product

### Answer key
**Q50: B** — The passage explains a general process without a first-person narrator, a complaint, or a sales pitch, consistent with a neutral, informative voice. Wrong paths: A invents a personal story and a disaster the passage never describes; C invents a complaint absent from the text; D invents a persuasive, sales-driven purpose the passage does not have.

<!-- TAG: reading-cs -->

### Passage 11 — Union Avenue bike lane

The city council should approve the proposed bike lane on Union Avenue without further delay. Commuters already use that stretch of road on bicycles every morning, weaving between parked cars because there is no dedicated space for them. A protected lane would keep cyclists safer, and it would likely encourage more residents to bike instead of drive, easing the congestion that clogs Union Avenue every rush hour. Critics argue the lane would eliminate some street parking, and that is true, but a handful of parking spaces is a small price for a safer, less congested street.

**Q51.** What is the primary purpose of this passage?

A. To describe the history of Union Avenue
B. To report neutral statistics about traffic
C. To persuade the city council to approve the bike lane
D. To argue against any changes to Union Avenue

### Answer key
**Q51: C** — The passage opens with a direct call for the council to approve the lane and builds a case in its favor, making persuasion its clear purpose. Wrong paths: A invents a historical focus the passage never has; B contradicts the passage's clearly opinionated, non-neutral tone; D contradicts the passage's support for a specific change.

<!-- TAG: reading-cs -->

**Q52.** What is the author's point of view toward the proposed bike lane?

A. Strongly opposed
B. Strongly in favor
C. Entirely neutral
D. Undecided

### Answer key
**Q52: B** — The author directly urges approval and defends the proposal against its main objection, showing strong support. Wrong paths: A is the opposite of the author's stated position; C and D both contradict the passage's clearly one-sided argument.

<!-- TAG: reading-cs -->

**Q53.** How does the author address the objection about lost parking spaces?

A. By granting the point briefly
B. By denying that any parking would be lost
C. By ignoring the objection entirely
D. By proposing to add more parking elsewhere

### Answer key
**Q53: A** — The passage states, "Critics argue the lane would eliminate some street parking, and that is true," then argues the safety benefit is worth it. Wrong paths: B contradicts the author's direct acknowledgment that the claim is true; C contradicts the fact that the objection is directly addressed; D invents a proposal the passage never makes.

<!-- TAG: reading-cs -->

**Q54.** As used in the passage, what does "congestion" most nearly mean?

A. Illness
B. Construction
C. Heavy traffic that moves slowly
D. A type of paved road surface used downtown

### Answer key
**Q54: C** — "The congestion that clogs Union Avenue every rush hour" fits the meaning of heavy, slow-moving traffic. Wrong paths: A confuses this with an unrelated medical meaning of the word; B and D both invent meanings unrelated to the sentence's traffic context.

<!-- TAG: reading-cs -->

**Q55.** As used in the passage, what does "protected" most nearly mean, as it describes the proposed lane?

A. Temporary
B. Narrow
C. Marked no differently from a normal traffic lane
D. Separated from traffic

### Answer key
**Q55: D** — A "protected lane" that "would keep cyclists safer" implies physical separation from vehicle traffic, matching this meaning. Wrong paths: A, B, and C all describe properties the passage never assigns to the word "protected."

<!-- TAG: reading-cs -->

### Passage 12 — Appliance return policy

To return a defective appliance purchased from Hartline Hardware, first locate the original receipt or look up the purchase using the phone number on file. Next, bring the appliance, along with any accessories it came with, to the customer service counter within thirty days of purchase. A staff member will inspect the item for signs of misuse, since damage caused by the customer is not covered. If the appliance passes inspection, the customer may choose a full refund or a direct exchange for the same model. Items returned after thirty days may still qualify for a store credit at the manager's discretion, but not a cash refund.

**Q56.** How is this passage primarily organized?

A. As a sequence of steps in the return process
B. As a comparison of two different stores
C. As a persuasive argument for shopping at Hartline
D. As a narrative about one customer's experience

### Answer key
**Q56: A** — The passage moves through the return process step by step: locate the receipt, bring the item in, inspection, then refund or exchange. Wrong paths: B invents a second store the passage never mentions; C misreads the neutral policy explanation as a sales pitch; D invents a specific customer story the passage never tells.

<!-- TAG: reading-cs -->

**Q57.** As used in the passage, what does "discretion" most nearly mean?

A. Personal judgment
B. A written rule with no exceptions
C. A type of receipt
D. A refund amount

### Answer key
**Q57: A** — "At the manager's discretion" fits the meaning of a decision left to personal judgment, matching the passage's description of a case-by-case store credit. Wrong paths: B is nearly the opposite meaning, since discretion implies flexibility, not a fixed rule; C and D both invent unrelated meanings.

<!-- TAG: reading-cs -->

**Q58.** What is the primary purpose of this passage?

A. To persuade customers to buy more appliances
B. To explain the store's return policy
C. To criticize customers who misuse appliances
D. To announce a change in store hours

### Answer key
**Q58: B** — The passage's clear purpose is laying out the return process and its conditions in a neutral, informative way. Wrong paths: A invents a sales-focused purpose the passage does not have; C overstates the passage's neutral mention of misuse into an accusation; D invents a store-hours topic unrelated to the passage.

<!-- TAG: reading-cs -->

**Q59.** As used in the passage, what does "misuse" most nearly mean?

A. Careful handling
B. Original packaging
C. Improper use causing damage
D. A discount applied at checkout

### Answer key
**Q59: C** — "Signs of misuse, since damage caused by the customer is not covered" fits the meaning of improper use causing damage. Wrong paths: A is nearly the opposite meaning; B and D both invent unrelated meanings not supported by the sentence.

<!-- TAG: reading-cs -->

**Q60.** According to the passage's structure, what determines whether a customer receives a cash refund versus only a store credit?

A. Whether the return happens within thirty days of purchase
B. The brand of the appliance
C. Whether the customer has a receipt at all
D. The day of the week the item is returned

### Answer key
**Q60: A** — The passage structures this as a clear condition: returns within thirty days can qualify for a cash refund, while later returns qualify only for store credit at the manager's discretion. Wrong paths: B and D both invent factors the passage never mentions; C misreads the receipt as the deciding factor, when the passage instead offers a phone-lookup alternative and ties the refund type to timing.

<!-- TAG: reading-cs -->

### Passage 13 — Night-shift reflection

I did not expect to love the night shift, not after fifteen years of waking before dawn for the day shift instead. But there is a stillness in the hospital hallway at two in the morning that I have grown to depend on, a kind of quiet that lets me actually think between rounds instead of simply reacting to whatever comes next. My colleagues on days always ask how I stand the schedule, and I never have a tidy answer beyond this: the hospital at night is a different building entirely, and I like the version I get to work in.

**Q61.** From what point of view is this passage written?

A. Third-person, describing someone else's schedule
B. First-person, describing the narrator's own experience
C. Second-person, giving the reader instructions
D. An anonymous survey of several nurses

### Answer key
**Q61: B** — The passage uses "I" throughout to describe the narrator's own shift and feelings, a clear first-person point of view. Wrong paths: A and C both describe points of view the passage does not use; D invents a survey format the single, personal voice contradicts.

<!-- TAG: reading-cs -->

**Q62.** What is the primary purpose of this passage?

A. To warn readers against working night shifts
B. To provide statistics on shift-work schedules
C. To announce a new hospital policy
D. To reflect on preferring the night shift

### Answer key
**Q62: D** — The passage is a personal reflection on why the narrator has come to prefer the night shift, which is its clear purpose. Wrong paths: A contradicts the narrator's positive feelings about the schedule; B invents statistics never mentioned; C invents a policy announcement absent from the personal, reflective text.

<!-- TAG: reading-cs -->

**Q63.** As used in the passage, what does "stillness" most nearly mean?

A. Speed
B. Noise
C. Danger during rounds
D. Quiet, calm

### Answer key
**Q63: D** — "A stillness... a kind of quiet that lets me actually think" directly supports this meaning. Wrong paths: A and B are both opposite in meaning to stillness; C invents a meaning unrelated to the calm the passage describes.

<!-- TAG: reading-cs -->

**Q64.** As used in the passage, what does "reacting" most nearly mean here?

A. Responding in the moment
B. Sleeping through a shift
C. Recording data in a logbook
D. Training a new colleague

### Answer key
**Q64: A** — "Simply reacting to whatever comes next" contrasts with being able to "actually think," matching this meaning of responding moment to moment. Wrong paths: B, C, and D each invent an unrelated activity the sentence does not describe.

<!-- TAG: reading-cs -->

**Q65.** How does the passage primarily develop its point?

A. By listing statistics about night-shift pay
B. By comparing two unrelated hospitals
C. Through a past-versus-present contrast
D. By quoting a supervisor's policy memo

### Answer key
**Q65: C** — The passage opens with "I did not expect to love the night shift" and moves to why she now depends on its quiet, a clear before-and-after contrast. Wrong paths: A and D both invent content types the passage does not include; B invents a second hospital the passage never mentions.

<!-- TAG: reading-cs -->

## Integration of Knowledge and Ideas

Integration of Knowledge and Ideas questions ask you to evaluate an argument's claim and evidence, compare two related passages, and use information from a table, schedule, or other graphic to solve a problem, such as a calculation, a comparison with a stated rule, or a trip that combines two parts of a directory. For an argument question, separate the author's main claim from the evidence offered for it, and consider what the argument leaves unsupported. For paired passages, first identify what each passage says on its own, then compare them directly. For a graphic, read the row and column labels carefully before answering, since the exam expects an exact reading, not an estimate. Fact-versus-opinion questions, which appear among the argument passages below, are a Craft and Structure skill; see "Fact versus opinion" in that section.

### Passage set 14 — Two views on remote work

**Passage 1.** Remote work benefits both employees and employers. Employees save hours each week that would otherwise go to commuting, and many report lower stress levels once they no longer sit in traffic twice a day. Employers benefit too: several companies that shifted to remote or hybrid schedules report lower office lease costs and, in some surveyed cases, higher employee retention. The technology needed to support remote teams, from video conferencing to shared document platforms, is now mature and widely available, removing what used to be the biggest practical barrier.

**Passage 2.** Remote work sounds appealing, but it quietly erodes the collaboration that makes a team more than a collection of individuals. Hallway conversations that used to spark new ideas simply do not happen over a scheduled video call. New employees, especially, struggle to learn a company's unwritten culture without the informal mentoring that happens naturally in a shared office. I believe companies that went fully remote will eventually regret how much informal knowledge-sharing they lost, even if the cost savings look good on a quarterly report.

**Q66.** What topic do both passages address?

A. Office lease costs specifically
B. New-employee training programs only
C. The effects of remote work on employees and companies
D. The history of video-conferencing technology

### Answer key
**Q66: C** — Both passages discuss how remote work affects employees, teams, and companies, one favorably and one critically. Wrong paths: A and B each narrow the shared topic to one detail mentioned in only one passage; D invents a historical focus neither passage takes.

<!-- TAG: reading-iki -->

**Q67.** How do the two passages differ in their overall view of remote work?

A. Both passages argue remote work should be banned.
B. Passage 1 favors it; Passage 2 disagrees.
C. Both passages are entirely neutral.
D. Passage 1 opposes remote work; Passage 2 supports it.

### Answer key
**Q67: B** — Passage 1 lists benefits to employees and employers, while Passage 2 argues remote work erodes collaboration and culture, an accurate contrast. Wrong paths: A contradicts Passage 1's favorable view; C contradicts both passages' clearly opinionated tone; D reverses which passage takes which position.

<!-- TAG: reading-iki -->

**Q68.** Which sentence from the passages is an opinion rather than a stated fact?

A. "Employees save hours each week that would otherwise go to commuting."
B. "I believe companies that went fully remote will eventually regret how much informal knowledge-sharing they lost."
C. "The technology needed to support remote teams... is now mature and widely available."
D. "New employees... struggle to learn a company's unwritten culture."

### Answer key
**Q68: B** — This sentence is explicitly marked as a personal belief ("I believe") and predicts a future outcome, which is the hallmark of an opinion. Wrong paths: A, C, and D are each presented as a stated observation or description, not flagged as a personal prediction or judgment.

<!-- TAG: reading-cs -->

**Q69.** Compared with Passage 2, how does Passage 1 primarily support its claims?

A. Passage 1 relies only on the author's personal feelings, with no other support.
B. Passage 1 uses no supporting details at all.
C. Passage 1 and Passage 2 use identical supporting evidence.
D. Passage 1 cites reported outcomes, such as lower lease costs and retention, while Passage 2 relies more on the author's personal prediction and reasoning.

### Answer key
**Q69: D** — Passage 1 references companies' reported cost and retention outcomes, while Passage 2 leans on the author's own stated belief and reasoning about culture loss. Wrong paths: A and B both understate Passage 1's cited outcomes; C ignores the clear difference in how each passage supports its claims.

<!-- TAG: reading-iki -->

### Passage set 15 — Two views on studying methods

**Passage 1.** Spaced repetition, reviewing material in gradually increasing intervals over days or weeks, consistently outperforms cramming in controlled studies of memory retention. Because each review session happens just as the information starts to fade from memory, the brain has to work slightly harder to retrieve it, and that effort appears to strengthen the memory more than passive rereading does.

**Passage 2.** Cramming, concentrating all studying into the day or two before a test, remains common because it works well enough for short-term recall. A student who crams can often perform adequately on a single test the next morning, even though the same material is usually forgotten within a few weeks. For students juggling work and family alongside school, a single intense session can feel more realistic than spreading review across many separate days.

**Q70.** What do both passages discuss?

A. Two different approaches to studying for a test
B. The history of standardized testing
C. A specific TEAS exam question
D. The cost of tutoring services

### Answer key
**Q70: A** — Both passages compare spaced repetition and cramming as study approaches, which is their shared topic. Wrong paths: B, C, and D each invent a topic neither passage actually addresses.

<!-- TAG: reading-iki -->

**Q71.** According to the passages, what is the main tradeoff between the two studying approaches described?

A. Cramming always produces better long-term memory than spaced repetition.
B. Spaced repetition is faster but less accurate.
C. Spaced repetition aids long retention; cramming suits short-term needs.
D. Neither approach affects memory retention.

### Answer key
**Q71: C** — This matches the tradeoff both passages describe: better long-term retention from spaced repetition, versus the practicality of cramming under time pressure. Wrong paths: A directly contradicts Passage 1's stated findings; B invents a speed-versus-accuracy tradeoff neither passage describes; D contradicts both passages, which each address retention directly.

<!-- TAG: reading-iki -->

**Q72.** Based on both passages, which approach would likely serve a student better if the goal is to remember material for a final exam weeks away, not just a quiz tomorrow?

A. Cramming, because it is faster
B. Neither, since both are equally effective for that goal
C. It cannot be determined from either passage
D. Spaced repetition, for better long-term retention

### Answer key
**Q72: D** — Passage 1 states spaced repetition "consistently outperforms cramming" for retention, directly supporting this conclusion for a goal weeks away. Wrong paths: A confuses speed with the stated goal of long-term retention; B contradicts the passages' clear distinction between the two approaches; C ignores information both passages directly provide.

<!-- TAG: reading-iki -->

**Q73.** Which statement is presented as a fact supported by evidence, rather than as the author's personal opinion?

A. Cramming is the better choice for most students.
B. A single intense study session feels more realistic for busy students.
C. Spaced repetition consistently outperforms cramming in controlled studies of memory retention.
D. Spreading review across many days is too difficult for working students.

### Answer key
**Q73: C** — This statement directly cites "controlled studies," grounding it as an evidence-based claim rather than a personal judgment. Wrong paths: A and D both state a broad, unsupported judgment about what is best or too difficult; B is explicitly framed around a subjective feeling, not a documented finding.

<!-- TAG: reading-cs -->

### Passage set 16 — Two views on a low-carbohydrate diet

**Passage 1.** A new diet trend claims that eliminating all carbohydrates for thirty days resets metabolism and produces permanent weight loss. Supporters point to rapid initial weight loss, often five to ten pounds in the first two weeks, as proof the approach works.

**Passage 2.** Much of the rapid weight loss reported in the first two weeks of a very low-carbohydrate diet is water weight, not fat loss, because the body releases stored water when carbohydrate stores are depleted. Nutrition researchers caution that short-term studies showing early weight loss do not demonstrate a permanent metabolic reset, and that most of the diet's early results reverse once carbohydrates are reintroduced.

**Q74.** How does Passage 2 respond to the claim made in Passage 1?

A. It challenges the claim: the loss is mostly water weight.
B. It fully agrees with the claim in Passage 1.
C. It does not address the claim in Passage 1 at all.
D. It repeats Passage 1's claim without adding any new information.

### Answer key
**Q74: A** — Passage 2 directly counters Passage 1's claim by explaining the water-weight mechanism and questioning the permanence of the results. Wrong paths: B and D both contradict Passage 2's clearly skeptical, corrective response; C contradicts the passage, which directly addresses the earlier claim.

<!-- TAG: reading-iki -->

**Q75.** What is the main difference in how the two passages are written?

A. Passage 1 is written in the first person; Passage 2 is written as a list.
B. Both passages present the identical viewpoint on the diet trend.
C. Passage 1 cites researchers; Passage 2 does not.
D. Passage 1 reports the claim; Passage 2 responds more skeptically.

### Answer key
**Q75: D** — Passage 1 reports what the diet's supporters claim, while Passage 2 responds with a more cautious, evidence-based explanation, an accurate structural contrast. Wrong paths: A misdescribes both passages' actual form, neither of which matches this description; B contradicts the clear disagreement between the two; C reverses which passage cites researchers.

<!-- TAG: reading-iki -->

**Q76.** Which statement from the passages is best described as a claim supporters make, rather than an established, researcher-confirmed fact?

A. "The body releases stored water when carbohydrate stores are depleted."
B. "Nutrition researchers caution that short-term studies... do not demonstrate a permanent metabolic reset."
C. "Eliminating all carbohydrates for thirty days resets metabolism and produces permanent weight loss."
D. "Most of the diet's early results reverse once carbohydrates are reintroduced."

### Answer key
**Q76: C** — This is explicitly attributed to the diet's supporters as their claim, not to any confirming research. Wrong paths: A, B, and D are each attributed to a physiological mechanism or to researchers' cautionary findings, not to supporters' unverified claim.

<!-- TAG: reading-cs -->

**Q77.** Based on both passages, what would a reader be most justified in concluding?

A. The rapid early weight loss proves the diet permanently changes metabolism.
B. The rapid early loss is not strong evidence of lasting change.
C. Carbohydrates have no effect on body water at all.
D. Researchers agree completely with the diet's supporters.

### Answer key
**Q77: B** — Combining both passages, the early weight loss is explained as largely water weight, and researchers caution against treating it as proof of a permanent change, supporting this careful conclusion. Wrong paths: A overstates the claim beyond what Passage 2 supports; C directly contradicts Passage 2's explanation of water-weight loss; D contradicts Passage 2's clearly skeptical stance toward supporters' claim.

<!-- TAG: reading-iki -->

### Passage 17 — Proposal to extend hospital visiting hours

The hospital should extend visiting hours to allow family members in patient rooms until midnight instead of the current nine o'clock cutoff. Patients recovering from surgery report lower anxiety when a family member can stay later into the evening, and a later cutoff would accommodate family members who work until five or six and currently cannot visit at all on a weekday. Extending the cutoff by three hours would cost the hospital nothing beyond a small increase in evening staff workload, since security is already on-site around the clock.

**Q78.** What is the main claim of this passage?

A. The hospital should eliminate visiting hours entirely.
B. The hospital should extend visiting hours from nine o'clock to midnight.
C. Family members should not be allowed to visit at all.
D. Security staffing needs to be reduced.

### Answer key
**Q78: B** — The passage opens by stating this exact proposal directly, making it the main claim. Wrong paths: A and C both contradict the passage's support for family visits, not their elimination; D invents a claim about security staffing the passage never makes.

<!-- TAG: reading-iki -->

**Q79.** Which piece of evidence does the author use to support the claim?

A. Lower anxiety with later family visits.
B. A survey of every hospital in the state.
C. A comparison with hospitals in another country.
D. A cost estimate from the finance department.

### Answer key
**Q79: A** — The passage cites this specific claim about patient anxiety as support for extending hours. Wrong paths: B, C, and D each invent a source of evidence the passage never mentions.

<!-- TAG: reading-iki -->

**Q80.** What is a weakness in the author's reasoning?

A. The author provides no reason at all for the proposed change.
B. The author never mentions family members who work weekday jobs.
C. The author argues against extending visiting hours.
D. The cost claim is asserted without supporting evidence.

### Answer key
**Q80: D** — The passage states this cost claim directly but offers no data or source to support it, which is a genuine weakness in the argument. Wrong paths: A contradicts the reasons the passage does provide; B contradicts the passage, which specifically mentions family members who "work until five or six"; C contradicts the passage's clear support for the extension.

<!-- TAG: reading-iki -->

**Q81.** Which statement from the passage is the author's opinion, or a claim the author asserts without cited evidence, rather than an independently verifiable fact?

A. "Family members who work until five or six cannot currently visit on a weekday."
B. "The current cutoff is nine o'clock."
C. "Extending the cutoff would cost nothing beyond a small staffing increase."
D. "Security is already on-site around the clock."

### Answer key
**Q81: C** — This cost claim is asserted directly by the author with no supporting data, cost analysis, or cited source. Wrong paths: A states a checkable fact about the current situation, not an unsupported claim; B and D are both straightforward, checkable statements of current fact.

<!-- TAG: reading-cs -->

### Passage 18 — Argument against removing vending-machine snacks

Removing sugary snacks from school vending machines will not meaningfully improve student health, and the district should abandon the proposal. Students who want sugary snacks will simply bring them from home or buy them at the corner store on the walk to school, so the vending machines are not the actual source of the problem. Meanwhile, the vending machine revenue funds the marching band's instrument budget, and no alternative funding source has been proposed. Removing the snacks addresses a symptom while ignoring where the real spending happens.

**Q82.** What is the main claim of this passage?

A. The district should not remove sugary snacks from vending machines.
B. The district should remove all vending machines immediately.
C. Sugary snacks improve student health.
D. The marching band should be eliminated.

### Answer key
**Q82: A** — The passage directly states the district "should abandon the proposal" to remove the snacks, making this the main claim. Wrong paths: B contradicts the passage, which argues against removing anything; C overstates the passage's neutral stance on health into a positive claim it never makes; D contradicts the passage's concern for protecting the band's funding.

<!-- TAG: reading-iki -->

**Q83.** What evidence does the author give for the claim that removing the snacks "will not meaningfully improve student health"?

A. A medical study on sugar consumption
B. A survey of parents
C. Snacks are available elsewhere
D. A statement from the school nurse

### Answer key
**Q83: C** — The passage supports its claim with the reasoning that students would simply get snacks elsewhere, making the vending machines an ineffective target. Wrong paths: A, B, and D each invent a specific outside source the passage never cites.

<!-- TAG: reading-iki -->

**Q84.** What is a potential weakness in this argument?

A. The passage never mentions the marching band.
B. The passage provides no reasoning at all.
C. The passage strongly supports removing the snacks.
D. It ignores partial deterrence.

### Answer key
**Q84: D** — Even if students could get snacks elsewhere, the passage never considers whether reduced convenience alone might still lower consumption somewhat, a real gap in its reasoning. Wrong paths: A contradicts the passage, which specifically mentions band funding; B contradicts the clear reasoning the passage does provide; C directly contradicts the passage's opposition to removal.

<!-- TAG: reading-iki -->

**Q85.** Which statement is a verifiable fact rather than the author's opinion or prediction?

A. "Removing sugary snacks... will not meaningfully improve student health."
B. "The vending machine revenue funds the marching band's instrument budget."
C. "Removing the snacks addresses a symptom while ignoring where the real spending happens."
D. "Students who want sugary snacks will simply bring them from home."

### Answer key
**Q85: B** — This statement describes where funding currently goes, a checkable claim stated plainly, without hedging language. Wrong paths: A is a prediction about a future health outcome; C is the author's own judgment about where the "real" problem lies; D predicts student behavior rather than stating a confirmed fact.

<!-- TAG: reading-cs -->

### Passage 19 — Proposal for a new bus route

The transit authority should add a direct bus route between the east-side apartments and the community college, rather than requiring the current two-transfer trip that takes nearly ninety minutes each way. Several students at the college have said the current commute is the main reason they consider dropping evening classes. A direct route would likely cut the trip to under thirty minutes, based on the distance and the speed of existing routes covering similar ground.

**Q86.** What is the main claim of this passage?

A. The transit authority should eliminate the current bus routes.
B. The transit authority should add a direct route between the apartments and the college.
C. Students should walk to the college instead.
D. The current commute takes under thirty minutes already.

### Answer key
**Q86: B** — The passage opens with this exact proposal, making it the main claim. Wrong paths: A contradicts the passage, which proposes adding a route, not eliminating existing ones; C invents a walking proposal never mentioned; D contradicts the passage, which states the current commute takes nearly ninety minutes.

<!-- TAG: reading-iki -->

**Q87.** What evidence supports the claim that the current commute is a problem for students?

A. Students cited commute concerns.
B. A citywide traffic study.
C. A statement from the bus drivers' union.
D. A cost comparison between two bus companies.

### Answer key
**Q87: A** — The passage cites this student report directly as evidence that the commute is a real problem. Wrong paths: B, C, and D each invent a source of evidence the passage never mentions.

<!-- TAG: reading-iki -->

**Q88.** What is a weakness in the passage's estimate of the new trip time?

A. It is based on a formal timed test of the exact proposed route.
B. It relies on similar routes, not a direct measurement.
C. It provides no estimate at all.
D. It contradicts the current ninety-minute commute time.

### Answer key
**Q88: B** — The passage states the estimate is "based on the distance and the speed of existing routes covering similar ground," which is an approximation, not a direct test of the actual proposed route. Wrong paths: A contradicts the passage, which never describes an actual timed test; C contradicts the passage, which does give a specific estimate; D misreads the two figures, which describe different routes, not a contradiction.

<!-- TAG: reading-iki -->

**Q89.** Which statement from the passage is an estimate or prediction rather than a directly reported fact?

A. "A direct route would likely take under thirty minutes."
B. "The current two-transfer trip... takes nearly ninety minutes each way."
C. The passage names the exact bus route number involved.
D. The passage states the college's total enrollment.

### Answer key
**Q89: A** — This statement is explicitly framed with "likely," signaling a prediction based on other routes rather than a direct measurement. Wrong paths: B is stated as a direct, specific figure for the current trip, not a prediction; C and D each describe details the passage never actually provides.

<!-- TAG: reading-cs -->

### Chart 20 — Clinic hours schedule

The schedule below shows Riverside Family Clinic's hours.

| Day | Walk-In Hours | Appointment Hours | Lab Services |
|---|---|---|---|
| Monday | 8:00 a.m.-10:00 a.m. | 10:00 a.m.-5:00 p.m. | 8:00 a.m.-3:00 p.m. |
| Tuesday | Closed | 9:00 a.m.-6:00 p.m. | 9:00 a.m.-3:00 p.m. |
| Wednesday | 8:00 a.m.-10:00 a.m. | 10:00 a.m.-5:00 p.m. | 8:00 a.m.-3:00 p.m. |
| Thursday | Closed | 9:00 a.m.-6:00 p.m. | 9:00 a.m.-3:00 p.m. |
| Friday | 8:00 a.m.-12:00 p.m. | 12:00 p.m.-4:00 p.m. | 8:00 a.m.-1:00 p.m. |
| Saturday | 9:00 a.m.-12:00 p.m. | Closed | Closed |

**Q90.** On which days are walk-in hours closed while appointment hours run from nine in the morning until six in the evening?

A. Monday and Wednesday
B. Friday and Saturday
C. Saturday only
D. Only Tuesday and Thursday

### Answer key
**Q90: D** — The chart shows Tuesday and Thursday both have "Closed" walk-in hours and 9:00 a.m.-6:00 p.m. appointment hours. Wrong paths: A names the two days that have walk-in hours open, not closed; B and C both misread the chart's actual closed days.

<!-- TAG: reading-kid -->

**Q91.** What are the lab services hours on Friday?

A. 8:00 a.m.-3:00 p.m.
B. 9:00 a.m.-3:00 p.m.
C. Closed
D. 8:00 a.m.-1:00 p.m.

### Answer key
**Q91: D** — The chart lists Friday's lab services as 8:00 a.m.-1:00 p.m. Wrong paths: A is Monday and Wednesday's lab hours; B is Tuesday and Thursday's lab hours; C is Saturday's lab status, not Friday's.

<!-- TAG: reading-kid -->

**Q92.** According to the schedule, on which day are appointment hours and lab services both closed?

A. Monday
B. Saturday
C. Wednesday
D. Friday

### Answer key
**Q92: B** — The chart lists Saturday's appointment hours and lab services both as "Closed." Wrong paths: A, C, and D each list active hours for both appointments and lab services on the chart.

<!-- TAG: reading-kid -->

**Q93.** A patient can only come in the afternoon after two o'clock. Based on the schedule, which day should this patient avoid for a lab test, since lab services end at one o'clock or earlier?

A. Monday
B. Tuesday
C. Friday
D. Wednesday

### Answer key
**Q93: C** — Friday's lab services end at 1:00 p.m., the only day in the chart ending at or before one o'clock, making it the day to avoid for a two-o'clock lab visit. Wrong paths: A and D both show lab services ending at 3:00 p.m., after two o'clock; B shows lab services ending at 3:00 p.m. as well.

<!-- TAG: reading-iki -->

### Chart 21 — Nutrition facts label

The label below appears on a packaged snack bar.

| Nutrient | Amount | % Daily Value |
|---|---|---|
| Calories | 190 | - |
| Total Fat | 7 g | 9% |
| Saturated Fat | 1.5 g | 8% |
| Sodium | 95 mg | 4% |
| Total Carbohydrate | 29 g | 11% |
| Dietary Fiber | 4 g | 14% |
| Sugars | 9 g | - |
| Protein | 4 g | - |

**Q94.** According to the label, how many grams of dietary fiber are in one bar?

A. 1.5 g
B. 9 g
C. 4 g
D. 29 g

### Answer key
**Q94: C** — The label lists Dietary Fiber as 4 g. Wrong paths: A is the saturated fat amount; B is the sugars amount; D is the total carbohydrate amount.

<!-- TAG: reading-kid -->
<!-- OUTLIER-OK: table-lookup -->

**Q95.** According to the label, what percentage of the daily value for sodium does one bar provide?

A. 4%
B. 8%
C. 9%
D. 14%

### Answer key
**Q95: A** — The label lists sodium's percent daily value as 4%. Wrong paths: B is saturated fat's percent daily value; C is total fat's percent daily value; D is dietary fiber's percent daily value.

<!-- TAG: reading-kid -->

**Q96.** A patient has been told to limit saturated fat to no more than 20 grams per day. Based on the label, about how many bars would come closest to that limit in saturated fat alone?

A. About 2 bars total
B. 4 bars
C. 8 bars
D. About 13 bars

### Answer key
**Q96: D** — Each bar has 1.5 g of saturated fat, and dividing the 20 g limit by that amount comes out closest to about thirteen bars, the option nearest that limit. Wrong paths: A, B, and C each fall well short of the 20 g limit at 1.5 g of saturated fat per bar.

<!-- TAG: reading-iki -->

**Q97.** Based on the label, which statement is accurate about this bar's carbohydrate and protein content?

A. It contains substantially more total carbohydrate than protein.
B. It contains more protein than carbohydrate.
C. It contains equal amounts of carbohydrate and protein.
D. It contains no protein at all.

### Answer key
**Q97: A** — The label lists 29 g of total carbohydrate against 4 g of protein, a substantial difference favoring carbohydrate. Wrong paths: B reverses the actual comparison; C contradicts the clearly unequal amounts listed; D contradicts the listed 4 g of protein.

<!-- TAG: reading-kid -->

### Chart 22 — Hospital floor directory

The directory below is posted near the main entrance of Riverside Medical Center. Elevator Bank A serves Floors 1-3 and 6. Elevator Bank B serves Floors 1 and 3-5.

| Floor | Departments | Elevator Bank |
|---|---|---|
| 1 | Main Entrance, Registration, Pharmacy, Cafeteria | A, B |
| 2 | Radiology, Laboratory, Outpatient Surgery | A |
| 3 | Cardiology, Pulmonology | A, B |
| 4 | Maternity, Pediatrics | B |
| 5 | Oncology, Infusion Center | B |
| 6 | Administrative Offices (not open to visitors) | A |

**Q98.** According to the directory, which department is located on Floor 4?

A. Radiology
B. Maternity and Pediatrics only
C. Oncology
D. Cardiology and Pulmonology

### Answer key
**Q98: B** — The directory lists Maternity and Pediatrics on Floor 4. Wrong paths: A is on Floor 2; C is on Floor 5; D is on Floor 3.

<!-- TAG: reading-kid -->

**Q99.** A visitor on Floor 2 needs to reach the Infusion Center. Based on the directory and legend, which is true?

A. Elevator Bank A serves Floor 5, so the visitor can ride Bank A the whole way.
B. The Infusion Center is on Floor 2, so no elevator is needed.
C. Elevator Bank B does not serve Floor 2, so the visitor must use Bank A to reach it.
D. Elevator Bank A does not serve Floor 5, so the visitor must transfer to Elevator Bank B to complete the trip.

### Answer key
**Q99: D** — Bank A serves Floors 1-3 and 6, not Floor 5, so a visitor starting on Floor 2 (served only by Bank A) must transfer to Bank B, which serves Floor 5, to reach the Infusion Center. Wrong paths: A contradicts the legend, which does not list Floor 5 under Bank A; B contradicts the directory, which lists the Infusion Center on Floor 5, not Floor 2; C correctly notes Bank B skips Floor 2 but wrongly implies Bank A alone completes the whole trip.

<!-- TAG: reading-iki -->

**Q100.** According to the directory, which floor houses Administrative Offices not open to visitors?

A. Floor 1
B. Floor 6
C. Floor 3
D. Floor 5

### Answer key
**Q100: B** — The directory lists Administrative Offices, not open to visitors, on Floor 6. Wrong paths: A, C, and D each list different departments open to patients and visitors.

<!-- TAG: reading-kid -->
<!-- OUTLIER-OK: table-lookup -->

**Q101.** Which elevator bank should a visitor use to travel directly between Floor 1 and Floor 6 without transferring?

A. Bank B, since it also happens to serve Floor 6
B. Either bank, since both serve Floor 6
C. Bank A serves both floors directly
D. Neither bank serves Floor 6

### Answer key
**Q101: C** — The legend lists Bank A as serving Floors 1-3 and 6, covering both floors directly, while Bank B's range (1 and 3-5) skips Floor 6 entirely. Wrong paths: A and B both incorrectly include Bank B for Floor 6; D contradicts the legend, which does list Bank A for Floor 6.

<!-- TAG: reading-kid -->

### Chart 23 — Children's medication dosing chart

The chart below appears on a children's fever-reducer label.

| Weight | Dose | Maximum in 24 Hours |
|---|---|---|
| 24-35 lb | 5 mL | 4 doses |
| 36-47 lb | 7.5 mL | 4 doses |
| 48-59 lb | 10 mL | 4 doses |
| 60-71 lb | 12.5 mL | 4 doses |

Label note: Doses may be repeated every four to six hours. Do not exceed the maximum number of doses in twenty-four hours. Consult a doctor for a child under 24 lb.

**Q102.** According to the chart, what is the correct dose for a child weighing 50 pounds?

A. 5 mL
B. 7.5 mL
C. 12.5 mL
D. 10 mL

### Answer key
**Q102: D** — Fifty pounds falls within the 48-59 lb range, which lists a 10 mL dose. Wrong paths: A is the dose for the 24-35 lb range; B is the dose for the 36-47 lb range; C is the dose for the 60-71 lb range.

<!-- TAG: reading-kid -->

**Q103.** According to the label, how often may a dose be repeated?

A. Every four to six hours
B. Every hour
C. Once every twenty-four hours only
D. Every fifteen minutes

### Answer key
**Q103: A** — The label note states doses "may be repeated every four to six hours." Wrong paths: B and D both state intervals far shorter than what the label allows; C misreads the twenty-four-hour maximum-dose limit as a single-dose rule.

<!-- TAG: reading-kid -->

**Q104.** A child weighs 20 pounds. Based on the label, what should a caregiver do?

A. Give the 24-35 lb dose, since it is the closest listed weight.
B. Give half of the 24-35 lb dose.
C. Consult a doctor, since the chart starts at 24 lb.
D. Give the maximum allowed dose for safety.

### Answer key
**Q104: C** — The label note directly states to consult a doctor for a child under 24 lb, which applies here. Wrong paths: A and B both invent a workaround the label never suggests; D contradicts the label's caution for children below the listed weight range.

<!-- TAG: reading-iki -->

**Q105.** According to the chart, what is the maximum number of doses allowed in twenty-four hours, regardless of the child's weight within the listed ranges?

A. 4 doses
B. 6 doses
C. 2 doses
D. It varies by weight range

### Answer key
**Q105: A** — The chart lists "4 doses" as the maximum in 24 hours for every listed weight range. Wrong paths: B and C both state figures the chart never lists; D contradicts the chart, which lists the same maximum of 4 doses across every weight range shown.

<!-- TAG: reading-kid -->

:::
