<!-- drafting-notes
Ch 8 "Domain 03 — Occupancies" — CodePass Book 2 (ICC Fire Inspector II, Exam 67, 2024
edition), Task 11. Covers 0301 Occupancy Classification (4%), 0302 Number of Occupants
(8%), 0303 Inspection (10%) — the full 22% Domain 03 carries on Exam 67.

ITEM SPLIT: 77 items — 14 classification (Q1-Q14), 28 occupant load (Q15-Q42), 35
occupancy-type inspection (Q43-Q77). Every item is an evaluation of a described field
condition at a named Practice Building File property; none is answerable by looking up a
definition or a group letter.

COPYRIGHT: no IFC/IBC/IFSTA sentence, table, or figure is reproduced or closely
paraphrased. Group letters and construction-type labels are used as bare classification
labels only. Every occupant-load density in this chapter is the Practice Building File's
invented value and is presented that way in the stem; no real occupant-load table value is
stated as fact anywhere. Citations are LOCATION + TOPIC in original words, [VERIFY] on the
keyed answer-key line only.

ARITHMETIC: all 28 occupant-load items draw their area and density from
19-practice-building-file.md VALUES-INDEX Index B. No new area and no new density was
invented for this chapter. Each keyed answer-key line shows AREA / FACTOR = RAW -> ROUNDED.
Twenty-two of the 28 use a division that leaves a remainder; fifteen of those land in the
.05-to-.25 band where a hurried candidate truncates. Every stated round-up was checked
against math.ceil in Python, separately from qa/calc_check.py (which verifies the quotient
only, not the rounding step).

ANSWER LETTERS: sequence generated under constraint before drafting (19 A / 19 B / 19 C /
20 D, no run past 2, no repeated four-letter window), then content written to fit.
Comment stripped at build.
-->

\newpage

# Chapter 8 · Domain 03 — Occupancies

Twenty-two per cent of Exam 67 sits in this domain, and almost none of it rewards recall. A Fire Inspector I candidate is asked which group a described use falls into. You are asked something harder: whether the group letter already sitting in the file still describes the building you are standing in, whether the number screwed to the wall beside the door still describes the room behind it, and whether the fire-safety arrangements that particular kind of occupancy depends on are actually doing their job today.

Those three questions are the domain's three sub-topics, and they run in order. Classification sets the frame. The head count follows from the frame. The inspection tests whether the frame and the count are still honest. Get the frame wrong and every judgment downstream of it inherits the error — which is exactly why the exam spends more of this domain on inspection than on either of the other two.

Work this chapter with the Practice Building File open beside you. Every scenario below happens at one of Kestrel Harbor's fifteen properties, and every area and density figure quoted in an item comes from that file's VALUES-INDEX. Nothing here is a real code table value.

## 8.1 Occupancy Classification (0301)

**what it is.** Classification is the judgment that a building's group letter matches the activity actually happening inside it. At this level the interesting cases are never the clean ones. They are the drifted ones: a rented meeting room at an office tower that has quietly become a standing booking business; a shop bay in a school that has spread into the storeroom next door; a hotel suite leased by the year; a business annex at a blending plant where drums have started to appear. In each case the paperwork is not forged and nobody set out to break anything — the use simply moved and the record did not move with it. Your task is to notice the gap and to say plainly which portion of the building the existing letter no longer describes.

Two structural ideas carry most of the weight in drifted cases. The first is separation: where two dissimilar uses share undivided floor space, the arrangement has to be evaluated against the demands of both, whereas a rated division between them lets each portion stand on its own footing. The second is proportion: a supporting space stays folded into the main use only while it stays genuinely subordinate in size and in independence. A break room behind a sales floor is subordinate. A sixty-seat café with a cooking line, operating on its own hours, is not — it is a second use wearing the first one's classification.

**where it lives.** Group definitions and the treatment of buildings holding more than one use sit in the classification chapter of the 2024 IBC, Chapter 3. Special provisions attached to particular occupancies — stages, institutional groups, hazardous production — sit in 2024 IBC Chapter 4. Where an already-occupied building's activity has changed since the certificate was issued, the existing-building provisions of 2024 IFC Chapter 11 are the fire-code side of that conversation. IFSTA *Fire Inspection and Code Enforcement*, 9th edition, supplies the field habit: classify what you observe, then compare it with the record, in that order and never the reverse.

**on the test.** Exam 67 gives you a use that has moved and a record that has not, then asks what the condition represents or what the inspector does about it. The trap answer is nearly always the one that lets the record settle the question — "the certificate says B, therefore it is B." The record is evidence, not a verdict. The second trap is the opposite overcorrection: declaring a whole building reclassified when only one identifiable portion has drifted.

**memory hook.** **The letter on the certificate describes a day that has already passed. Classify the day you are standing in.**

**Q1.** Tidewater Banquet Pavilion's owner has moved the movable tables out of the main banquet hall and now books that room three nights a week for standing cocktail receptions, while the classification on file and the capacity posted at the door both still describe the seated banquet arrangement. What is the inspector's most defensible conclusion?

A. The certificate on file settles the matter until the owner applies to have it changed, so the room needs no evaluation at this inspection and the figure posted at the door can stay exactly where it is.
B. Because chairs and tables are furnishings rather than construction, moving them out can never bear on how the room is classified or counted.
C. The room should be treated as storage on the nights the tables are absent, since the arrangement the file describes is not physically present.
D. The room is still an assembly use, but the standing arrangement changes its density basis, so the count and the assembly sub-classification both need re-evaluation.

**Q2.** At Ridgemont Professional Tower the building manager markets the ground-floor conference centre to outside civic groups four evenings a week and describes it in correspondence as an amenity incidental to the office tenancy above. Considering how the space is actually used, how should the inspector treat it?

A. As incidental to the office use, because the conference centre occupies a small fraction of the tower's total gross area.
B. As an assembly use in its own right, since it operates independently, draws an outside public, and carries a head count of its own.
C. As a business use, because every occupant reaches it through the office tower's lobby and shares that lobby's exits.
D. As unclassified space, because the room has no permanent tenant of its own and is booked on a night-by-night basis.

**Q3.** A shop teacher at Quill River Technical Academy has begun running cutting and joining work in the storeroom adjoining the metal joining area because the benches inside the area are fully booked, and the storeroom is shown on the record drawings as academic support space. What does this condition represent?

A. A housekeeping matter, since the same students and the same instructor supervise the work in both of the rooms.
B. An acceptable overflow arrangement, because the storeroom shares a wall with the area already classified for that work and the same instructor supervises both sides of that wall throughout the period.
C. An expansion of the factory-classified activity into space the record classifies otherwise, which the inspector should document and refer for reclassification.
D. A change of construction type, because the storeroom was drawn as support space rather than as a shop bay.

**Q4.** Halcyon Solvents Blending Facility has begun staging filled product drums along the corridor of its control and office annex when the process area runs short of floor space, and the annex is classified in the record as a business area separated from the process. What should the inspector conclude?

A. The staging is acceptable while it remains temporary, because the drums are moved back into the process area at the end of each shift.
B. Process material has migrated into space classified as business, which undermines the separation the record relies on and calls for evaluation.
C. The corridor is exempt from the question because a corridor is circulation space rather than an occupied room.
D. The annex classification still holds, since the drums are finished product rather than raw material awaiting blending.

**Q5.** Ashgrove Home Improvement Warehouse has enclosed its covered garden centre with permanent walls over the winter and now uses the enclosed volume for palletized stock rather than for plant sales, while the record still shows the space as an open-sided garden centre attached to the mercantile floor. How should the inspector handle this?

A. Treat the change as complete and correct, because enclosing an open space always improves the protection available to it.
B. Treat it as a mercantile matter, since the enclosed area sits inside the footprint of a building already classified mercantile and the stock inside it is the same stock the sales floor sells.
C. Ignore the change until the following spring, when the operator has said the walls will come down and plant sales will resume.
D. Treat it as a use change from open sales area to enclosed storage, and evaluate the enclosed volume against the demands that storage arrangement now creates.

**Q6.** During a routine visit to Drayton Cold Storage Terminal, the inspector finds the office mezzanine set up with forty stacking chairs facing a screen and learns the operator now runs weekly safety meetings there for dock crews from three neighbouring terminals. What is the correct reading of this condition?

A. The mezzanine keeps its office classification, because the chairs are stacked and stored against the wall between meetings.
B. A recurring gathering of this size is an assembly-type activity inside a storage building, and it needs to be evaluated as its own use rather than absorbed into the office count.
C. The meetings are exempt from evaluation because the attendees are employees of the terminal's business partners rather than members of the public, and a private meeting of invited workers is not a public gathering.
D. The mezzanine should be reclassified as storage, since it sits above the dock and is reached from the storage side of the building.

**Q7.** A ground-floor dwelling unit at Wren Court Apartments has been converted by its lessee into a weekday day programme serving fourteen adults who need staff assistance to move, and the building's record classification remains residential throughout. What should the inspector do with this finding?

A. Accept the arrangement, because the unit itself was not altered and its walls, doors, and finishes are exactly as built.
B. Accept it on the basis that the participants go home each evening, so no one sleeps in the unit overnight.
C. Require the lessee to reduce attendance to below the community room's posted figure, after which the residential classification will fit the unit again and no further evaluation of the arrangement will be needed.
D. Document that a care activity with assisted occupants now operates inside a residential classification, and refer the unit for evaluation against institutional expectations.

**Q8.** Larkspur Extended-Stay Inn has begun renting eleven of its guest suites on twelve-month leases to long-term residents who cook in the suites daily, while the remaining seventy-three suites continue on nightly and weekly transient bookings under the record's hotel classification. What is the inspector's most defensible position?

A. The whole building must be reclassified, because any change in tenancy terms carries the entire property with it.
B. The eleven leased suites should be evaluated as a residential dwelling arrangement rather than as transient rooms, and the record updated to show the mix.
C. The classification on record still describes the building, since a mixture of stay lengths is a normal feature of extended-stay operation.
D. The eleven suites should be evaluated as a business use, because a twelve-month lease is a commercial contract rather than a lodging booking.

**Q9.** Meridian Rehabilitation Hospital has closed one of its upper-level nursing units and reopened the wing as an outpatient therapy suite where no patient stays overnight and every visitor arrives and leaves under their own power the same day. How should the inspector treat that wing?

A. As institutional space regardless, because the wing sits inside a hospital and is reached through the hospital's own corridors.
B. As unclassified space until the operator submits a formal change request, since the wing's future use has not been settled.
C. As a use that no longer matches the institutional basis on record for that wing, warranting evaluation of the wing on the terms its present activity creates.
D. As institutional space for one more year, because the beds have been left in storage on the same floor in case the unit reopens and the wing's licence has not yet been surrendered.

**Q10.** Northgate Detention Annex opens its programme and visitation room to the public on Saturday mornings for county community meetings, with the housing groups locked down and members of the public entering through the visitor lobby under staff escort. What does this weekend arrangement create?

A. Nothing worth noting, because staff escort every visitor and the housing groups stay secured throughout the meeting.
B. A change of construction type, since public attendance was not contemplated when the annex was built.
C. A reduction in the annex's classification demands, because the restrained population is confined away from the room in use and the number of people inside the building on a Saturday is far lower than on a weekday.
D. An assembly-type activity with unrestrained occupants inside a detention classification, which the inspector should evaluate rather than assume the detention record already covers.

**Q11.** A vendor at Pell Street Market Hall has converted two adjoining stalls on the upper sales gallery into a sixty-seat café with its own cooking line and evening hours that run past the market's closing time, and the gallery remains classified in the record as mercantile sales area. What is the correct evaluation?

A. The café is an assembly-type use with a cooking operation running on independent hours, which has outgrown any claim to be incidental to the sales floor.
B. The café is a matter for the health authority rather than the fire inspector, since the issue arises from cooking rather than from occupancy.
C. The café stays inside the mercantile classification, because prepared food is merchandise like any other item the market sells.
D. The café should be classified as a business use, because seating customers and taking payment is a service transaction.

**Q12.** Sparrow Lane Elementary Annex rents its combined cafeteria-and-assembly room to community groups on weekday evenings after the students have gone, and the annex's record classification is educational for the building as a whole. How should the inspector treat the evening use?

A. As fully covered by the educational classification, because the same room serves the same district under the same roof at every hour.
B. As an assembly activity that the evening booking makes independent of the school programme, which should be evaluated on its own terms.
C. As a business use during evening hours, because the district collects a rental fee from each group that books the room.
D. As outside the inspector's scope, because the district owns the building and rents it to organisations it has already approved.

**Q13.** Cobalt Print and Bindery has converted part of its front office into a walk-in copy and stationery shop with a street entrance, display racks, and a counter serving retail customers, while the record classifies the whole property as a factory and industrial use. What should the inspector conclude?

A. The factory classification carries the shop, because printing is the underlying activity on both sides of the wall.
B. The shop is incidental to the plant, because the front office was always intended to receive customers who came to collect print work.
C. A retail sales area serving the walking public now operates inside a factory classification, and that portion should be evaluated as a mercantile use.
D. The property should be reclassified as mercantile in its entirety, since a street entrance now makes retail the building's public face.

**Q14.** The operator of Ferrous Line Assembly Works has told the inspector that finishing volumes will roughly triple next quarter and that solvent and coating stock kept beside the spray booth will rise well past the 220 gal ceiling the jurisdiction has on record for that area, where 165 gal was counted at the last inspection. What is the right response?

A. Wait for the following year's inspection to see whether the projected increase actually materialises before raising the question.
B. Treat the increase as a housekeeping question, since the material will be kept in the same listed cabinets already installed beside the booth and the booth's own suppression arrangement is unchanged.
C. Advise the operator that crossing the recorded ceiling for that area is the trigger to evaluate whether the factory classification still fits the finishing operation.
D. Advise the operator that the plant will automatically become a hazardous occupancy the day the first drum above the ceiling is delivered.

\newpage

## 8.2 Number of Occupants (0302)

**what it is.** A head count is arithmetic with a rule attached, and the rule is where candidates lose the mark. Divide the space's floor area by the per-person density that applies to how the space is used, then carry any remainder upward to the next whole person. Not to the nearest person. Upward, every time, from any remainder at all. A quotient of 8.05 is nine people. A quotient of 473.25 is four hundred and seventy-four. A quotient of 200.15 is two hundred and one. The fraction is a person who is physically present and who has to get out of the room, so the arithmetic is not permitted to round them away.

Where a floor holds more than one kind of use, each portion is divided by its own density and the whole-person results are added afterwards. Doing it the other way round — adding areas first, or blending densities — produces a number that will be wrong in one direction or the other and will not be defensible when someone asks how you got it. Fixed seating is counted seat by seat rather than by area, because the count is already physically determined; no density applies and nothing needs rounding.

At Level II you are usually not asked to produce a figure from nothing. You are asked to test one: a number posted beside a door, a number written on an event permit, a number a manager quotes from memory. Recompute it from the area and density on record, compare, and say which figure stands. The most common defect you will find is a posted number that is exactly one person short of the true load, which is the signature of somebody who divided correctly and then dropped the remainder.

**where it lives.** The occupant-load method and the density tables it depends on sit in the means-of-egress chapter of the 2024 IBC, Chapter 10. The fire-code side — posting a capacity in assembly spaces, and holding an existing building to the load its egress can actually serve — sits in 2024 IFC Chapter 10. This book never repeats a real density value. Every figure quoted below is the Practice Building File's own invention, and the stem always tells you which one to use.

**on the test.** Expect a stated area, a stated density, and a figure somebody has already written down. Three distractors are waiting for you: the truncated quotient, the result of the wrong density, and a total assembled by leaving one space out. Work the division on paper, push the remainder up, and only then look at the options.

**memory hook.** **Any remainder buys a whole person. There is no such thing as four-fifths of an evacuee.**

**Q15.** The house manager at Halloway Auditorium and Civic Theatre tells the inspector that the standing lobby is good for 310 people during intermission, and the record for that property gives the lobby 1,861 sq ft counted at the file's standing-use density of 6 sq ft per person. What load should the inspector calculate for the lobby?

A. 311 occupants.
B. 310 occupants.
C. 85 occupants.
D. 4,100 occupants.

**Q16.** A wedding planner asks the fire prevention bureau to confirm the whole-building figure for Tidewater Banquet Pavilion, whose record gives the main hall 361 occupants, the standing terrace lounge 215, and the production kitchen 10. Which total should the inspector confirm for the property?

A. 585 occupants.
B. 2,200 occupants.
C. 371 occupants.
D. 586 occupants.

**Q17.** Halloway Auditorium's technical director wants to know how many crew and performers the stage and backstage working area can hold during a load-in, and the record gives that area 2,400 sq ft counted at the file's working-platform density of 22 sq ft per person. What figure applies?

A. 110 occupants.
B. 109 occupants.
C. 100 occupants.
D. 1,119 occupants.

**Q18.** A plan reviewer at Ridgemont Professional Tower has written 680 on the transmittal for the combined tenant office area, working from the record's 74,815 sq ft of office space and the file's office density of 110 sq ft per person. What should the inspector determine the office-area load to be?

A. 680 occupants.
B. 1,559 occupants.
C. 394 occupants.
D. 681 occupants.

**Q19.** Ridgemont Professional Tower's ground-floor conference centre measures 3,320 sq ft on the record and is counted at the file's loose-seating density of 22 sq ft per person, and the building manager has been quoting 150 to groups enquiring about evening bookings. What load applies to the conference centre?

A. 150 occupants.
B. 151 occupants.
C. 139 occupants.
D. 4,378 occupants.

**Q20.** The district office asks the inspector to certify a whole-building figure for Sparrow Lane Elementary Annex, whose record gives the classroom area 611 occupants, the combined cafeteria-and-assembly room 155, and the media centre and reading room 49. What total should the inspector certify?

A. 813 occupants.
B. 766 occupants.
C. 815 occupants.
D. 1,184 occupants.

**Q21.** A principal at Sparrow Lane Elementary Annex disputes the classroom-area figure on the annex's record, pointing out that 14,646 sq ft divided by the file's classroom density of 24 sq ft per person does not come out evenly. What is the correct classroom-area load?

A. 610 occupants.
B. 666 occupants.
C. 611 occupants.
D. 2,441 occupants.

**Q22.** Quill River Technical Academy's academic classroom wing covers 11,358 sq ft on the record and is counted at the file's classroom density of 24 sq ft per person, and an assistant principal has been using 473 when planning fire drill staging in the parking lot. What load should the inspector use?

A. 473 occupants.
B. 474 occupants.
C. 517 occupants.
D. 1,893 occupants.

**Q23.** Sparrow Lane Elementary Annex's media centre and reading room is recorded at 2,308 sq ft and counted at the file's reading-room density of 48 sq ft per person, and the librarian has posted a hand-lettered sign in the doorway reading "Maximum 48." What figure should replace it?

A. 49 occupants.
B. 48 occupants.
C. 42 occupants.
D. 385 occupants.

**Q24.** Ferrous Line Assembly Works runs a shift-change head count against a production-floor figure of 250 taken from a spreadsheet, while the record gives that floor 43,770 sq ft counted at the file's industrial density of 175 sq ft per person. What load should the inspector calculate?

A. 250 occupants.
B. 398 occupants.
C. 1,990 occupants.
D. 251 occupants.

**Q25.** The metal joining area at Quill River Technical Academy covers 2,660 sq ft on the record and is counted at the file's industrial density of 175 sq ft per person, and the shop instructor schedules fifteen students per period on the strength of that division. What load applies to the area?

A. 15 occupants.
B. 16 occupants.
C. 121 occupants.
D. 11 occupants.

**Q26.** Cobalt Print and Bindery's press and bindery floor is recorded at 14,190 sq ft and counted at the file's industrial density of 175 sq ft per person, and the plant manager quotes 81 whenever an insurer asks how many people work the floor. What should the inspector determine?

A. 82 occupants.
B. 81 occupants.
C. 129 occupants.
D. 64 occupants.

**Q27.** Meridian Rehabilitation Hospital's emergency plan states a whole-building figure the inspector must check against the record, which gives the patient care area 201 occupants, the therapy gym and dining hall 300, and the administration suite 36. What total should appear in the plan?

A. 537 occupants.
B. 535 occupants.
C. 501 occupants.
D. 237 occupants.

**Q28.** Halcyon Solvents Blending Facility's process safety file lists 50 people for the blending and drumming area, while the property record gives that area 11,290 sq ft counted at the file's hazardous-process density of 225 sq ft per person. What load should the inspector calculate for the process area?

A. 50 occupants.
B. 103 occupants.
C. 65 occupants.
D. 51 occupants.

**Q29.** Meridian Rehabilitation Hospital's patient care area spans 52,039 sq ft across levels two through four and is counted at the file's inpatient density of 260 sq ft per person, and a nursing supervisor has written 200 on the defend-in-place worksheet. What figure should the worksheet carry?

A. 200 occupants.
B. 201 occupants.
C. 298 occupants.
D. 124 occupants.

**Q30.** An event promoter renting the main banquet hall at Tidewater Banquet Pavilion has printed 360 tickets, citing the record's 7,931 sq ft of hall area and the file's loose-seating density of 22 sq ft per person. What load should the inspector hold the promoter to?

A. 360 occupants.
B. 361 occupants.
C. 331 occupants.
D. 1,322 occupants.

**Q31.** The shared stock room at Pell Street Market Hall covers 3,381 sq ft on the record and is counted at the file's ordinary storage density of 420 sq ft per person, and the market's operations manager has rounded the result down to eight for the staffing roster. What is the correct load?

A. 9 occupants.
B. 8 occupants.
C. 20 occupants.
D. 14 occupants.

**Q32.** Meridian Rehabilitation Hospital's administration suite is recorded at 3,861 sq ft and counted at the file's office density of 110 sq ft per person, and the hospital's safety officer has been reporting the suite at 35 in quarterly returns to the bureau. What figure should the returns carry?

A. 35 occupants.
B. 176 occupants.
C. 36 occupants.
D. 23 occupants.

**Q33.** Northgate Detention Annex records 20,943 sq ft of housing-unit area counted at the file's detention-housing density of 130 sq ft per person, and the jail administrator has built the annex's lock-release drill schedule around a housing population of 161. What load should the drill schedule assume?

A. 161 occupants.
B. 1,560 occupants.
C. 162 occupants.
D. 94 occupants.

**Q34.** A corporate risk manager asks the bureau for the certified whole-building figure at Ashgrove Home Improvement Warehouse, whose record gives the warehouse-format sales floor 1,060 occupants, the covered garden centre 97, and the receiving and back-stock area 21. What total applies?

A. 1,176 occupants.
B. 1,157 occupants.
C. 1,081 occupants.
D. 1,178 occupants.

**Q35.** Pell Street Market Hall's ground sales floor measures 12,174 sq ft on the record and is counted at the file's retail sales density of 32 sq ft per person, and a vendor association newsletter has published the floor's capacity as 380. What figure should the bureau publish instead?

A. 381 occupants.
B. 380 occupants.
C. 554 occupants.
D. 2,029 occupants.

**Q36.** The covered garden centre at Ashgrove Home Improvement Warehouse is recorded at 6,300 sq ft and counted at the file's warehouse-retail density of 65 sq ft per person, and a seasonal manager has posted 96 at the entrance from the plant yard. What load should be posted?

A. 97 occupants.
B. 96 occupants.
C. 132 occupants.
D. 58 occupants.

**Q37.** Ashgrove Home Improvement Warehouse's receiving and back-stock area covers 8,463 sq ft behind the demising wall and is counted at the file's ordinary storage density of 420 sq ft per person, and the receiving supervisor works from a figure of 20. What should the inspector determine?

A. 20 occupants.
B. 21 occupants.
C. 49 occupants.
D. 385 occupants.

**Q38.** Wren Court Apartments records 38,228 sq ft across its forty-six dwelling units, counted at the file's dwelling density of 190 sq ft per person, and the property manager has entered 201 on the annual return filed with the bureau. What figure belongs on the return?

A. 202 occupants.
B. 201 occupants.
C. 348 occupants.
D. 1,738 occupants.

**Q39.** A logistics contractor bidding on night work at Drayton Cold Storage Terminal asks for the terminal's whole-building figure, and the record gives the refrigerated storage hall 121 occupants, the dry goods staging dock 30, and the office mezzanine 16. What total should the contractor be given?

A. 167 occupants.
B. 166 occupants.
C. 151 occupants.
D. 121 occupants.

**Q40.** Larkspur Extended-Stay Inn's eighty-four guest suites total 30,894 sq ft on the record and are counted at the file's dwelling density of 190 sq ft per person, and the night auditor's evacuation card shows 162 for the suite floors. What figure should the card show?

A. 162 occupants.
B. 163 occupants.
C. 281 occupants.
D. 1,405 occupants.

**Q41.** Drayton Cold Storage Terminal's refrigerated storage hall covers 57,648 sq ft and is counted at the file's cold-storage density of 480 sq ft per person, and the terminal's rescue pre-plan lists 120 people for the hall. What load should the pre-plan list?

A. 120 occupants.
B. 304 occupants.
C. 1,201 occupants.
D. 121 occupants.

**Q42.** Halloway Auditorium's box office prints a whole-building figure on its licence application, and the property record gives 812 orchestra seats, 244 balcony seats, 311 occupants in the standing lobby, and 110 in the stage and backstage area. What total should the application carry?

A. 1,475 occupants.
B. 1,367 occupants.
C. 1,477 occupants.
D. 1,056 occupants.

\newpage

## 8.3 Inspection for Occupancy Type (0303)

**what it is.** The largest slice of this domain, and the one that separates the two certification levels most sharply. An occupancy group is not a label for its own sake; it is shorthand for a specific bundle of fire-safety expectations that follow from how the people inside behave. A theatre concentrates a crowd in the dark in front of a combustible stage. A rehabilitation hospital holds people who cannot leave without help, so the building is designed to move them sideways into a protected compartment rather than out of the door. A detention annex holds people who cannot leave at all without a lock releasing first. A cold-storage terminal keeps very few people in a very large, very cold, very tall volume where a dry system's air has to be got out of the pipe before water arrives. Inspect the same defect in four of those buildings and it carries four different weights.

That is the reasoning the exam wants from you. Not "is this device installed" but "does this condition, in this occupancy, defeat the arrangement this occupancy depends on." A wedge under a smoke-barrier door in an office corridor is untidy. The same wedge in a detention annex removes the compartment that the whole non-evacuation strategy is built on. A detector two feet out of position in a warehouse is a spacing question. The same displacement in a sleeping corridor is a delay in waking people who are asleep.

You will also be comparing what was approved with what was built. Seven of the fifteen Kestrel Harbor properties carry a documented set of differences between the submittal and the field, and those differences are the raw material for most of the items below. Read them as evidence, not as accusations: the question is always what the difference does to the protection scheme, and whether the scheme still performs the job the occupancy assigned it.

**where it lives.** Occupancy-specific fire-safety expectations run through several places at once, which is why this sub-topic is worth practising with the books open. Fire protection systems and their occupancy triggers sit in 2024 IFC Chapter 9. Emergency planning, drills, and crowd management sit in 2024 IFC Chapter 4. Existing buildings and changed conditions sit in 2024 IFC Chapter 11. Special provisions tied to particular occupancies — stages and platforms, institutional groups, hazardous production areas — sit in 2024 IBC Chapter 4, with the group definitions themselves in 2024 IBC Chapter 3. High-piled storage has its own chapter, 2024 IFC Chapter 32. Refrigeration systems sit in 2024 IFC Chapter 6, spray finishing in Chapter 24. IFSTA *Fire Inspection and Code Enforcement*, 9th edition, is where the occupancy-by-occupancy inspection routine is laid out.

**on the test.** A described condition inside a named occupancy, and a question about what it means or what to do. The winning answer usually names the specific protection the occupancy relies on and says how the condition degrades it. Losing answers either treat the condition generically, dismiss it because a device is physically present, or leap to an enforcement action the finding does not yet support.

**memory hook.** **Ask what this building's people cannot do for themselves, then check whatever was installed to do it for them.**

**Q43.** At Halloway Auditorium and Civic Theatre the approved submittal called for a ninety-minute labelled assembly at the stage-to-lobby opening, and the inspector's field measurement of the installed label reads forty-five minutes. What does this difference mean for the theatre?

A. Nothing, provided the stage tower's sprinkler coverage is in service, because water and rated construction serve the same purpose.
B. Nothing yet, because a labelled assembly of any rating is evidence that a listed product was installed at the opening.
C. The barrier between the stage hazard and the lobby full of people performs for half the planned duration, which is a substantive shortfall in an assembly of this type.
D. The opening should be sealed permanently, because a labelled assembly that fails to match its submittal can never be brought back into compliance once the installation has been closed out.

**Q44.** Halloway Auditorium's approved plan showed thirty-eight voice evacuation speakers at orchestra level, and the inspector counts thirty-four, with the four rear-balcony positions never roughed in. Why does this shortfall matter more here than it would in a small office suite?

A. Because the missing devices sit where a seated crowd is furthest from an exit and least able to hear instructions over its own noise.
B. Because a theatre's speaker circuits carry higher voltage than an office system's and therefore need more devices to balance the load.
C. Because the count on the plan is a contractual quantity and any shortfall in a delivered quantity is a violation regardless of location.
D. Because rear-balcony seats are always the last row to be evacuated in any assembly building, whatever the notification arrangement.

**Q45.** On a sold-out night at Halloway Auditorium the standing lobby is packed at intermission, and the house manager tells the inspector the lobby carries no posted figure because it is circulation space that people merely pass through. How should the inspector respond?

A. Accept the explanation, since a lobby only ever serves as a route between the street and the seats.
B. Accept it on condition that ushers keep the crowd moving during every intermission of every performance.
C. Point out that the record counts the lobby as an occupied standing area with a load of its own, so it is not merely a route and the figure belongs on the wall.
D. Require the lobby to be closed at intermission, because standing occupants in an assembly building cannot be counted at all and the house should hold its audience in the seats until the doors open.

**Q46.** At Tidewater Banquet Pavilion the inspector finds a jumper wire installed across the wet-chemical hood system's fuel shutoff terminals, and the kitchen manager explains that nuisance shutdowns during service were costing the venue money. What is the significance of this finding?

A. The suppression system may still discharge, but the fuel to the appliances underneath it will keep flowing, so the arrangement can never complete the job it was installed to do.
B. The finding is a maintenance record issue, since the jumper can be removed at any time and the system tested afterwards.
C. The finding is acceptable while a K-rated extinguisher remains on the cooking line, because manual attack covers the same hazard.
D. The finding affects the kitchen alone and has no bearing on the banquet hall, which is separated from the cooking line by the service wall and served by its own sprinkler coverage throughout.

**Q47.** Tidewater Banquet Pavilion's owner asks why the bureau keeps raising the panel arrangement, pointing out that the conventional zoned system works, is monitored, and has manual stations at both exit discharges, in a building whose record load is 586 occupants. What is the inspector's soundest answer?

A. That a crowd of this size in a rented assembly venue is unfamiliar with the building, and a zoned bell tells them something is wrong without telling them what to do or where to go.
B. That conventional panels are obsolete products and can never be accepted in any occupancy once an addressable equivalent exists on the market, whatever the size of the crowd the building holds.
C. That the number of manual stations is the real deficiency, and adding stations at each service door would resolve the bureau's concern.
D. That monitored systems are only recognised in buildings with a standpipe, and the pavilion has no riser installed.

**Q48.** During an inspection at Ridgemont Professional Tower the inspector opens the elevator lobby devices on all nine levels and finds nine devices installed as planned, but two of them are heat detectors where the approved plan showed smoke detectors. What is the inspector's conclusion?

A. The installation matches the plan, because the planned device count of nine was delivered in full.
B. The substitution is acceptable, because a heat detector is a listed initiating device like any other.
C. The substitution is acceptable on those two levels only, provided the tower's sprinkler coverage extends into both lobbies.
D. Two lobbies are now watched by devices that respond to a later stage of fire, which weakens the recall arrangement those lobbies depend on.

**Q49.** An unsealed conduit penetration is found at level six of Ridgemont Professional Tower, in a stair the approved documents describe as a continuous two-hour enclosure serving nine storeys and a below-grade plant level. How should the inspector characterise the finding?

A. As a breach in the enclosure that the tower's evacuation strategy depends on, since the shaft must stay clean of smoke for every occupant descending from above.
B. As a cosmetic defect, because a single conduit sleeve is small in relation to the shaft's total wall area.
C. As acceptable, since the level-six penetration sits well above the ground-floor discharge where most occupants leave the stair, and the shaft below that level remains intact and unbreached.
D. As a matter for the electrical inspector rather than the fire inspector, because the penetration was created to route conduit.

**Q50.** Ridgemont Professional Tower's fire command centre holds a tenant directory that shows nine floors of office tenancy and makes no mention of the ground-floor conference centre, which regularly hosts outside groups in the evening. What does the inspector do with this?

A. Nothing, because a tenant directory is an operational document rather than an installed fire protection component.
B. Nothing, because responding crews will see the conference centre from the lobby as soon as they arrive.
C. Flag the omission, because the arriving officer's first picture of the building will not show the one space likely to hold a crowd of strangers after hours.
D. Require the conference centre to be closed until the directory is reprinted, since command information that omits an occupied space is an immediate hazard to any crew entering the building.

**Q51.** Two weeks after a summer painting programme at Sparrow Lane Elementary Annex, the inspector finds plastic bags still taped over eleven corridor smoke detectors on the upper level, and the maintenance lead says the crew intended to remove them before term started. What is the correct evaluation?

A. The condition is acceptable while the school is unoccupied, because no students are present during the summer break.
B. Eleven corridor devices are out of service in a building whose notification arrangement depends on early corridor detection, and the condition needs correcting before the building is occupied.
C. The condition is a contractor performance matter, and the district should recover the cost of removing the bags from the painting contractor before the building is handed back to staff for the coming term.
D. The condition is acceptable because the annex is fully sprinklered and waterflow will bring in the same alarm signal.

**Q52.** The K-rated extinguisher listed for the serving kitchen at Sparrow Lane Elementary Annex is found in a locked custodial closet across the corridor, and the kitchen supervisor explains that students were pulling the pin during lunch periods. What should the inspector conclude?

A. The relocation is acceptable, because the unit is still on the same floor and inside the same fire area.
B. The unit is no longer where the hazard it was selected for actually sits, so the relocation defeats its purpose and a different tamper solution is needed.
C. The relocation is acceptable if custodial staff are trained to fetch the unit when the warming line is in use.
D. The unit should be removed from the annex entirely, because a school kitchen served by hood suppression never needs a portable unit as well.

**Q53.** A department head at Quill River Technical Academy asks why the shop bays were given heat detection while the academic corridors got smoke detection, and suggests the school was short-changed on the cheaper devices. What is the inspector's explanation?

A. Heat detection was selected because grinding dust and welding fume in the bays would trip smoke devices almost every shift, which is a match to the space rather than a downgrade.
B. Heat detection was selected because the shop bays sit on the ground level, and ground-level spaces below an occupied floor are covered by heat devices in every occupancy regardless of what happens inside them.
C. The department head is right that the bays were short-changed, and smoke detection should replace the heat devices at the school's expense.
D. Detection type in shop bays is chosen by the installing contractor and is not a matter the inspector evaluates.

**Q54.** Inside the fenced cylinder cage at Quill River Technical Academy the inspector counts fifteen cylinders against the twenty on record, but finds the oxygen and the fuel-gas cylinders standing intermixed with no separation between them. How should the finding be reported?

A. As compliant, since the count sits comfortably below the ceiling recorded for the cage.
B. As compliant, since the cage is outdoors, and outdoor storage in the open air is exempt from the arrangement requirements that apply to the same cylinders kept inside a building.
C. As a minor housekeeping note, since the cylinders are all secured upright against the cage frame.
D. As a defect in arrangement rather than quantity, because an oxidiser and a fuel gas stored together create a hazard the total count does not reveal.

**Q55.** At Ferrous Line Assembly Works the spray booth's manual actuator, shown on the approved plan on the egress path outside the booth, is found mounted inside the booth behind the workpiece rack. Why is this location a defect rather than a preference?

A. Because manual actuators are always required to be duplicated, and only one device was installed.
B. Because the booth interior is a wet location and the actuator's listing does not extend to wet locations.
C. Because the plan's dimension string was not followed at the booth, and any deviation from a dimensioned approved plan is a defect in its own right.
D. Because the person most likely to need it is retreating from the booth, and the device now sits behind the fire they are retreating from.

**Q56.** Four of the five sectional valves at Ferrous Line Assembly Works carry tamper switches, and the unmonitored one is the valve serving the finishing bay where the spray booth and the solvent cabinets are located. What is the inspector's assessment?

A. The installation substantially matches the plan, because four of five devices were delivered and wired.
B. The gap is acceptable, because a closed valve would be discovered at the next quarterly inspection in any case.
C. The unsupervised valve controls water to the highest-hazard part of the plant, so the one missing switch sits exactly where supervision matters most.
D. The gap should be resolved by removing the other four tamper switches, so that all five sectional valves are inspected on the same manual schedule by the plant's own staff.

**Q57.** The approved layout at Ferrous Line Assembly Works showed ninety-six early-suppression heads on a ten-foot-by-ten-foot grid over the high bay, and the field count is eighty-eight heads with two bays measuring eleven feet by ten. What should the inspector determine?

A. The layout is acceptable, because eighty-eight heads still exceed the number needed to wet the floor area below.
B. Both the reduced count and the widened spacing depart from the approved design, and neither can be accepted without the designer demonstrating the array still performs.
C. The layout is acceptable in the two affected bays only, provided nothing combustible is stored directly beneath them.
D. The spacing is the real issue here, because head count on a suppression array is a purchasing decision rather than a design parameter, and the two affected bays can be re-spaced on their own.

**Q58.** At Cobalt Print and Bindery the mechanical exhaust serving the solvent room, described in the record as running continuously, is found switched off at a local disconnect, and the press supervisor says it was turned off overnight because of noise complaints from a neighbour. What is the finding?

A. Acceptable, because the solvent room door was closed throughout the period the fan was off.
B. Acceptable, because the room's sprinkler branch has its own sectional valve and remains in service throughout the hours the fan is switched off.
C. A noise complaint matter to be resolved between the operator and the neighbouring property.
D. A defeated safeguard, because the arrangement that keeps vapour from accumulating in the solvent room only works while the fan runs.

**Q59.** The bonding clamp at Cobalt Print and Bindery's press-side solvent dispensing station is found painted over along with the drum cradle it attaches to, following a shop repaint. What should the inspector conclude about the dispensing arrangement?

A. It is unaffected, because the clamp is still physically attached to the cradle at the point the plan shows.
B. It is unaffected, because dispensing at this station is done by hand from a small container rather than by pump.
C. It is compromised, because paint between the clamp and the metal interrupts the path the bonding arrangement depends on.
D. It is compromised if the operator can be shown to have dispensed solvent at some point since the repaint.

**Q60.** Halcyon Solvents Blending Facility's foam concentrate tank gauge reads 190 gal, the approved submittal specified 300 gal, and the product on hand is a six per cent concentrate where the design was based on a three per cent product. How should the inspector describe this?

A. As two compounding shortfalls, since less concentrate is present than planned and the product on hand is proportioned differently from the design.
B. As a wash, because a six per cent product is twice as concentrated and the smaller volume therefore balances out.
C. As a quantity shortfall alone, because concentrate percentage is a procurement preference rather than a design input.
D. As acceptable, because the deluge arrangement will still discharge foam solution over the blending pad when it operates, and some foam is better than none.

**Q61.** Twelve vapour sensors are installed in the process area at Halcyon Solvents Blending Facility as the plan required, but nine of them are mounted at five feet above the floor where the approved drawings showed eighteen inches. What is the inspector's judgment?

A. The installation matches the plan, because the required number of sensors is present and functional.
B. The mounting height defeats the detection scheme, because the vapours these sensors were selected to find collect near the floor and never at chest height.
C. The mounting height is preferable to the plan, because sensors at five feet are easier for technicians to reach and calibrate, which makes the whole system more likely to be maintained.
D. The mounting height is acceptable if the operator increases the calibration frequency to compensate for the raised position.

**Q62.** The kerbed secondary containment at Halcyon Solvents Blending Facility measures out to a working volume of 2,400 gal against the 3,600 gal the approved submittal called for, and the operator says the difference was absorbed by a floor slope revision during construction. What follows from this?

A. Nothing, because containment volume is a design assumption rather than a field-verifiable dimension.
B. Nothing, because the recorded flammable liquid quantity of 2,850 gal has never all been in the open at one time and most of it sits in closed drums.
C. The revision should simply be recorded on the as-built drawings and the file closed.
D. Two-thirds of the planned containment is present, so a release the arrangement was sized for could leave the kerbed area entirely.

**Q63.** At Halcyon Solvents Blending Facility the emergency exhaust serving the process area is found wired to normal building power, where the approved submittal placed it on the standby generator. Why does the power source matter so much in this occupancy?

A. Because the event most likely to demand emergency exhaust is also an event likely to take normal power down with it.
B. Because generator-fed circuits are inherently more reliable than utility circuits under all operating conditions.
C. Because the fan motor's inrush current cannot be supported by the building's normal service panel.
D. Because the vapour detection system and the exhaust fan must always share a single electrical panel to remain interlocked.

**Q64.** A cross-corridor smoke barrier door on level three of Meridian Rehabilitation Hospital is found blocked open by a parked therapy hoist and a linen trolley, and the charge nurse explains that the corridor is too narrow to store them elsewhere during the day shift. What is the significance?

A. Limited, because the hospital is fully sprinklered and the barrier is a secondary line of defence.
B. Limited, because staff would move the equipment within seconds of an alarm sounding on the unit.
C. Serious, because patients here are moved sideways into an adjoining compartment rather than out of the building, and a barrier that cannot close removes the only place they can be taken.
D. Serious, but only during visiting hours, when corridor traffic makes the obstruction harder to clear quickly and the unit has more people on the floor than it does overnight.

**Q65.** A newly appointed safety officer at Meridian Rehabilitation Hospital proposes replacing the private-mode staff notification with general audible alarms throughout the patient care levels, arguing that everyone in a building should hear an alarm. How should the inspector respond?

A. Agree, because occupant notification in every occupancy is improved by making the signal audible to all.
B. Agree in part, and suggest general alarms on the patient levels with private-mode signalling retained on level one.
C. Explain that a building relying on staff-assisted relocation is notified this way on purpose, because a general alarm can move patients who cannot safely move themselves.
D. Explain that the change would be acceptable only if the hospital also removed its coded overhead paging arrangement, since two competing signals would confuse the staff who have to act on them.

**Q66.** A renovation of four patient rooms at Meridian Rehabilitation Hospital has left standard-response sprinklers in place of the quick-response heads installed throughout the rest of the sleeping areas, and the contractor says the standard heads were what the supply house had in stock. What is the finding?

A. Acceptable, because both head types are listed sprinklers and both will operate on the same water supply.
B. A defect, because the sleeping-area design in this occupancy depends on faster operation over occupants who cannot get themselves out.
C. Acceptable if the four rooms are used for daytime therapy rather than overnight stays until the replacement quick-response heads arrive on site.
D. A procurement matter between the hospital and its contractor rather than a condition the inspector records.

**Q67.** During a witnessed test at Northgate Detention Annex the remote lock release takes thirty-four seconds against the ten seconds the approved documents specified, and one of the six housing groups does not release at all. How should the inspector record the result?

A. As a partial pass, because five of six housing groups released within the test window.
B. As a pass with an observation, because thirty-four seconds is still a short interval in absolute terms.
C. As a failure, because occupants here depend entirely on the release and one group was left with no path out at all.
D. As inconclusive, because the test cannot show how quickly staff would reach the groups by hand.

**Q68.** Housing Unit B at Northgate Detention Annex contains twelve standard pendent sprinklers among the institutional tamper-resistant heads shown on the approved plan, and the maintenance supervisor reports the twelve were fitted after a leak repair last winter. What does this mean?

A. Nothing, because the total head count of one hundred and forty-eight still matches the approved plan exactly and every one of those heads is connected to the same supervised system.
B. Nothing, because a pendent head discharges the same volume of water as the institutional head it replaced.
C. It is a records problem, resolved by noting the substitution on the annex's as-built drawings.
D. Twelve heads in an occupant-accessible area can now be reached, damaged, or used as an anchor point, which is precisely what the specified head type existed to prevent.

**Q69.** Three of the four smoke barrier openings at Northgate Detention Annex are held by alarm-released magnetic hold-opens as approved, and the fourth is held open by a mechanical wedge kicked under the leaf. What should the inspector conclude?

A. The arrangement substantially complies, because three of four openings will close on alarm as designed.
B. One compartment boundary will stay open in a fire at a building where occupants cannot leave their own housing group unaided, which defeats the compartmentation the annex relies on.
C. The wedge is acceptable while staff are posted in the corridor, since a staff member can remove it on hearing an alarm and the annex is staffed around the clock in every part of the building.
D. The finding belongs to the door hardware inspection rather than to the occupancy inspection.

**Q70.** At Pell Street Market Hall a vendor has stacked boxed merchandise waist-high on the landing of the open stair connecting the ground sales floor to the upper sales gallery, and the market operator describes it as overflow that clears every Friday. What is the correct assessment?

A. Acceptable, because the stair is an open stair rather than an enclosed exit stair.
B. Acceptable, because the stock clears every Friday and the landing is unobstructed on the days when the market draws its heaviest weekend crowds.
C. A housekeeping note, since the boxes are stacked neatly and stand well clear of the handrail.
D. A defect, because the landing is the route the upper gallery's 220 occupants use to reach the ground floor, and every inch the stock takes is width they lose.

**Q71.** One rack bay at Ashgrove Home Improvement Warehouse has been restocked to within six inches of the sprinkler deflectors, while the height recorded for the property at the last inspection was 19 ft 4 in against a ceiling of 22 ft. How should the inspector treat the bay?

A. As compliant, because the recorded height for the property as a whole remains below the ceiling.
B. As compliant, because the early-suppression heads over the rack were selected for storage of exactly this kind and at exactly this commodity height.
C. As a matter for the store's own audit process rather than for the bureau's inspection record.
D. As a defect in that bay, because water needs room to develop its pattern below the deflector and one overfilled bay defeats that locally.

**Q72.** A roofing contractor at Ashgrove Home Improvement Warehouse has bolted three smoke and heat vent panels shut over the storage array to stop a persistent leak, and the store manager was unaware the panels had been altered. What is the significance of this condition?

A. The venting arrangement over the array no longer performs as designed, and the alteration was made without any evaluation at all of what it removed.
B. The condition is acceptable, because the vents serve the roof rather than the sales floor beneath it.
C. The condition is acceptable while the sprinkler system over the array remains in service and fully supervised.
D. The condition is a contractual dispute between the store and its roofing contractor rather than an inspection finding the bureau needs to record.

**Q73.** At Wren Court Apartments the approved plan showed four residential sprinklers in each of forty-six dwelling units, and the field count is one hundred and seventy-six heads, with two units having no head in the walk-in closet. What is the inspector's finding?

A. The installation is acceptable, because a closet is a small space and the corridor head outside the unit door will control anything that starts there.
B. Two dwelling units contain an unprotected concealed space in a building where residents sleep, so the shortfall is not made good by the coverage elsewhere.
C. The installation is acceptable, because both affected units retain their single-station smoke alarms and the corridor detection outside.
D. The shortfall should be recorded but no action taken, because eight heads out of one hundred and eighty-four is a small proportion of the total.

**Q74.** At Larkspur Extended-Stay Inn the inspector opens six single-station smoke alarms in long-stay suites and finds four with the batteries removed, and the front desk explains that cooking smoke had been setting them off. What should the inspector conclude?

A. The condition is acceptable, because corridor smoke detection and the building's voice notification will reach the suites in any case and wake anyone inside them.
B. The condition is acceptable if the inn logs the removals and replaces the batteries during the next housekeeping cycle.
C. The condition should be referred to the guests concerned, since they removed the batteries and the inn did not.
D. Four sleeping rooms have lost the device that wakes the person inside them, and the underlying nuisance problem needs solving rather than tolerating.

**Q75.** At Drayton Cold Storage Terminal the eight ammonia sensors in the machinery room are found programmed to alarm at 100 ppm, where the approved submittal set the alarm point at 25 ppm. What does the difference mean in practice?

A. Nothing, because eight sensors are installed as planned and all eight respond when tested with gas.
B. Nothing, because a higher setpoint reduces unwanted alarms and therefore improves the credibility of the ones that do occur, which makes staff respond faster.
C. The setpoint is a commissioning preference and can be left as programmed if the operator documents the reason.
D. The alarm now arrives at a leak four times larger than the design contemplated, which shortens every response the arrangement was meant to enable.

**Q76.** The emergency ventilation serving Drayton Cold Storage Terminal's ammonia machinery room is found to run only from a local manual switch beside the door, where the approved documents showed it starting automatically on detector alarm. Why does the inspector treat this as substantive?

A. Because manual switches are never accepted for any mechanical equipment associated with a detection system.
B. Because the switch is inside the machinery room and every control device is required to be mounted outside the room it serves.
C. Because the ventilation now starts only if a person walks into the room that is filling with ammonia and operates the switch by hand.
D. Because the local switch draws from a different circuit than the one shown on the approved electrical drawings.

**Q77.** Drayton Cold Storage Terminal's posted plan lists thirty extinguishers all rated 4-A:60-B:C, and the inspector's field survey finds thirty units present, of which seven carry a 2-A:10-B:C rating. What should the inspector record?

A. Full compliance, because the posted count of thirty units was matched exactly in the field.
B. Full compliance, because every unit found was in date, fully charged, correctly mounted on its bracket, and clearly signed at its position.
C. A rating shortfall at seven positions, because the capability at those points is lower than the plan established for the hazard there.
D. A posting error, correctable by revising the posted plan to show the ratings actually installed.

\newpage

### Answer key

**Q1: D** — Taking the tables out does not move the hall out of assembly, but it changes the basis on which the room is counted and the character of the gathering, so the count and the sub-classification both need re-examination; a certificate records an arrangement that has since been replaced and cannot settle a question about the present one; 2024 IBC Ch. 3 -> occupancy classification, 2024 IFC Sec. 102.3 -> change of use or occupancy [VERIFY].

**Q2: B** — A room booked by outside groups on its own schedule, drawing its own crowd and carrying its own head count, is functioning as an independent assembly use; what makes a space incidental is subordination of function, not the fraction of gross area it happens to occupy; 2024 IBC Ch. 3 -> buildings containing more than one use [VERIFY].

**Q3: C** — The observed activity sets the classification, and cutting and joining work has spread into space the record shows as academic support; adjacency to a classified area does not extend that classification through the wall, and the inspector documents and refers the drift; 2024 IBC Ch. 3 -> occupancy classification [VERIFY].

**Q4: B** — Finished product is still process material, and staging it in the annex corridor places hazardous-process contents inside the portion the record treats as a separated business area, which is the very separation the classification rests on; corridors are not exempt because people pass through them; 2024 IBC Ch. 3 and Ch. 4 -> classification and special provisions for hazardous production [VERIFY].

**Q5: D** — Enclosing an open sales area and filling it with palletized stock changes what the volume is, and it should be evaluated against the storage arrangement now present rather than absorbed into the mercantile record simply because the new walls stand inside the same footprint; 2024 IFC Sec. 102.3 -> change of use or occupancy [VERIFY].

**Q6: B** — A recurring forty-person meeting drawn from three companies is an assembly-type activity, and stacking the chairs between sessions does not undo that; the mezzanine's office head count was never built to describe a room used this way; 2024 IBC Ch. 3 -> occupancy classification [VERIFY].

**Q7: D** — Fourteen adults who need staff assistance to move are occupants whose escape depends on other people, which is the distinguishing feature of institutional care; unaltered walls and a daytime-only schedule do not change what the room is being used for; 2024 IBC Ch. 3 -> occupancy classification [VERIFY].

**Q8: B** — Eleven suites on annual leases with daily cooking are functioning as dwellings rather than transient rooms, so that portion is evaluated on its own terms and the record updated to show a mixed property; neither sweeping the whole building into one letter nor leaving the record untouched is defensible; 2024 IBC Ch. 3 -> residential group distinctions [VERIFY].

**Q9: C** — Outpatient therapy with no overnight stay and visitors who come and go under their own power is not the activity that wing's institutional basis was built on; beds left in storage on the floor preserve an option, not a classification; 2024 IFC Sec. 102.3 -> change of use or occupancy [VERIFY].

**Q10: D** — Members of the public who can leave freely, inside a building whose whole arrangement assumes occupants who cannot, is a combination the detention record does not describe; staff escort is a management measure rather than an answer to the classification question; 2024 IBC Ch. 4 -> special provisions for detention occupancies [VERIFY].

**Q11: A** — A sixty-seat café with a cooking line and hours of its own has stopped being subordinate to the sales floor; selling prepared food does not fold an independently operating use back into the mercantile classification, and the fire inspector's interest here is occupancy, not food safety; 2024 IBC Ch. 3 -> classification and incidental uses [VERIFY].

**Q12: B** — The evening booking detaches the room from the school programme entirely — different occupants, different hours, no connection to instruction — so its assembly character governs during those hours; a shared roof and a common owner do not merge two uses into one; 2024 IBC Ch. 3 -> occupancy classification [VERIFY].

**Q13: C** — A retail area with a street entrance, display racks, and walk-in customers is a mercantile use operating inside a factory classification, and that portion should be evaluated as such; neither the shared underlying trade nor the new street frontage justifies moving the whole property to a single different letter; 2024 IBC Ch. 3 -> classification of buildings with more than one use [VERIFY].

**Q14: C** — Crossing the quantity ceiling recorded for the finishing area is what triggers an evaluation of whether the factory classification still fits; the evaluation is prompted by the projected increase rather than deferred a year, and no classification changes itself automatically on a delivery date; 2024 IFC Ch. 50 -> hazardous materials general provisions, with 2024 IBC Ch. 3 -> classification [VERIFY].

**Q15: A** — 1,861 / 6 = 310.17, and any remainder buys a whole person, so the lobby load is 311 (Practice Building File). The manager's 310 is the truncated quotient; 85 applies the loose-seating density to a standing area, and 4,100 divides the property's whole 24,600 sq ft gross area by the standing density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q16: D** — The three space loads are added after each has been rounded: 361 + 215 + 10 = 586 (Practice Building File). 585 truncates the banquet hall, 2,200 runs the property's 13,200 sq ft gross area through the standing density, and 371 omits the terrace lounge; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q17: A** — 2,400 / 22 = 109.09, which rounds up to 110 (Practice Building File). 109 is the truncation, 100 applies the classroom density to a working platform, and 1,119 runs the property's 24,600 sq ft gross area through the stage density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q18: D** — 74,815 / 110 = 680.14, so the office-area load is 681 (Practice Building File). The reviewer's 680 dropped a remainder of about a seventh of a person; 394 comes from the dwelling density and 1,559 from the reading-room density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q19: B** — 3,320 / 22 = 150.91, which rounds up to 151 (Practice Building File). The manager's 150 truncates; 139 applies the classroom density, and 4,378 divides the tower's 96,300 sq ft gross area by the loose-seating density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q20: C** — Each space is rounded first and the whole-person results are then summed: 611 + 155 + 49 = 815 (Practice Building File). 813 truncates two of the three, 766 omits the media centre, and 1,184 runs the annex's 28,400 sq ft gross area through the classroom density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q21: C** — 14,646 / 24 = 610.25, so the classroom-area load is 611 (Practice Building File). A quarter of a person is still a person for egress purposes; 666 uses the loose-seating density and 2,441 the standing density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q22: B** — 11,358 / 24 = 473.25, which rounds up to 474 (Practice Building File). The assistant principal's 473 discards the quarter; 517 uses the loose-seating density and 1,893 the standing density on classroom space; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q23: A** — 2,308 / 48 = 48.08, so the correct posting is 49 (Practice Building File). The librarian's sign shows the truncated quotient, 42 uses the shop density, and 385 uses the standing density; 2024 IFC Ch. 10 -> posted capacity and means of egress in existing buildings [VERIFY].

**Q24: D** — 43,770 / 175 = 250.11, which rounds up to 251 (Practice Building File). The spreadsheet figure of 250 truncates a remainder of roughly a ninth of a person; 398 uses the office density and 1,990 the loose-seating density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q25: B** — 2,660 / 175 = 15.20, so the metal joining area's load is 16 (Practice Building File). Scheduling fifteen students works only if the fifth of a person is thrown away; 121 uses the loose-seating density and 11 the inpatient density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q26: A** — 14,190 / 175 = 81.09, which rounds up to 82 (Practice Building File). The manager's 81 is the truncated quotient; 129 and 64 come from applying the office and hazardous-process densities to a press floor; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q27: A** — The three rounded loads are added: 201 + 300 + 36 = 537 (Practice Building File). 535 truncates the patient care and administration quotients, 501 omits administration, and 237 leaves out the therapy gym and dining hall; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q28: D** — 11,290 / 225 = 50.18, so the process-area load is 51 (Practice Building File). The safety file's 50 drops the remainder; 103 and 65 come from the office and industrial densities applied to a hazardous process; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q29: B** — 52,039 / 260 = 200.15, which rounds up to 201 (Practice Building File). The worksheet's 200 truncates; 298 and 124 come from the industrial and ordinary-storage densities; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q30: B** — 7,931 / 22 = 360.50, and an exact half rounds upward like any other remainder, so the hall's load is 361 (Practice Building File). The promoter's 360 assumes rounding to nearest, which does not apply here; 331 uses the classroom density and 1,322 the standing density; 2024 IFC Ch. 10 -> posted capacity in assembly spaces [VERIFY].

**Q31: A** — 3,381 / 420 = 8.05, so the stock room's load is 9 (Practice Building File). This is the smallest remainder in the dataset and the easiest to discard, which is exactly why it is asked; 20 and 14 come from the industrial and inpatient densities; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q32: C** — 3,861 / 110 = 35.10, which rounds up to 36 (Practice Building File). The quarterly returns carry the truncated figure; 176 comes from the loose-seating density and 23 from the industrial density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q33: C** — 20,943 / 130 = 161.10, so the housing load is 162 (Practice Building File). A drill schedule built on 161 is one person short before it starts; 1,560 runs the annex's 34,320 sq ft gross area through the loose-seating density, and 94 uses the hazardous-process density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q34: D** — Rounding each space first and adding afterwards gives 1,060 + 97 + 21 = 1,178 (Practice Building File). 1,176 truncates the garden centre and the back-stock area, 1,157 omits back stock, and 1,081 leaves out the garden centre; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q35: A** — 12,174 / 32 = 380.44, which rounds up to 381 (Practice Building File). The newsletter published the truncated quotient; 554 applies the loose-seating density to a sales floor and 2,029 the standing density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q36: A** — 6,300 / 65 = 96.92, so the garden centre's posting should read 97 (Practice Building File). The seasonal manager's 96 truncates a remainder that is nearly a whole person; 132 and 58 come from the reading-room and office densities; 2024 IFC Ch. 10 -> posted capacity and means of egress [VERIFY].

**Q37: B** — 8,463 / 420 = 20.15, which rounds up to 21 (Practice Building File). The supervisor's 20 drops the remainder; 49 uses the industrial density and 385 the loose-seating density on ordinary back stock; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q38: A** — 38,228 / 190 = 201.20, so the annual return should read 202 (Practice Building File). The manager entered the truncated quotient; 348 uses the office density and 1,738 the loose-seating density on dwelling units; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q39: A** — The three rounded space loads are added: 121 + 30 + 16 = 167 (Practice Building File). 166 comes from truncating the refrigerated hall, 151 from omitting the office mezzanine, and 121 from quoting the hall alone; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q40: B** — 30,894 / 190 = 162.60, which rounds up to 163 (Practice Building File). Six-tenths of a person is a person on an evacuation card; 281 uses the office density and 1,405 the loose-seating density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q41: D** — 57,648 / 480 = 120.10, so the pre-plan should list 121 (Practice Building File). A rescue pre-plan built on the truncated 120 understates the hall by a person; 304 uses the dwelling density and 1,201 the reading-room density; 2024 IBC Ch. 10 -> occupant-load determination [VERIFY].

**Q42: C** — Fixed seats are counted seat by seat and the calculated spaces are added to them: 812 + 244 + 311 + 110 = 1,477 (Practice Building File). 1,475 truncates both calculated spaces, 1,367 omits the stage area, and 1,056 counts the seats alone; 2024 IBC Ch. 10 -> occupant-load determination for fixed seating [VERIFY].

**Q43: C** — The opening between a stage hazard and a lobby holding a crowd is a duration problem, and half the planned duration is a substantive loss whatever else is installed; sprinkler coverage and rated construction do different jobs and do not substitute for one another; 2024 IBC Ch. 4 -> special provisions for stages and platforms [VERIFY].

**Q44: A** — The missing devices sit over the seats furthest from an exit, in a room where the audience generates enough noise to mask a distant announcement; a shortfall matters according to where it falls, not merely as a delivered quantity; 2024 IFC Ch. 9 -> occupant notification in assembly occupancies [VERIFY].

**Q45: C** — The record counts the lobby as an occupied standing area with a load of its own, so calling it circulation misdescribes it; the answer is to post the figure and manage the crowd against it, not to close the space or rely on ushers alone; 2024 IFC Ch. 10 -> posted capacity in assembly occupancies [VERIFY].

**Q46: A** — A discharge that leaves fuel flowing to the appliances underneath the hood does not end the fire it was installed to end, so the jumper defeats the system's core function rather than merely its paperwork; a portable unit is a manual backstop, not an equivalent; 2024 IFC Ch. 9 -> commercial cooking system protection [VERIFY].

**Q47: A** — A rented venue fills with people who have never been in the building before, and a zoned bell tells them something is wrong without telling them what to do; that gap, not the age of the panel or the number of stations, is the bureau's concern; 2024 IFC Ch. 9 -> occupant notification in assembly occupancies [VERIFY].

**Q48: D** — Two lobbies are now watched by devices that respond to heat rather than to the smoke that reaches a lobby first, so those lobbies detect a later stage of fire than the recall scheme assumed; a delivered count is not the same as a delivered design; 2024 IFC Ch. 9 -> detection for elevator recall [VERIFY].

**Q49: A** — Occupants descending from eight storeys above depend on the shaft staying clear of smoke, and an unsealed penetration lets smoke into it; the size of the opening relative to the wall, and the level it sits on, do not change what it does; 2024 IBC Ch. 7 -> shaft enclosure continuity [VERIFY].

**Q50: C** — The first picture an arriving officer forms of the building comes from the command centre, and the one space likely to hold a crowd of strangers after hours is missing from it; that is an operational defect worth flagging, though not grounds to close the room; 2024 IFC Ch. 5 -> fire command centre information [VERIFY].

**Q51: B** — Eleven corridor devices are out of service in a building whose notification scheme depends on early corridor detection, so the bags come off before the building is reoccupied; sprinkler waterflow reports a later event and does not stand in for detection; 2024 IFC Ch. 9 -> impairment of detection systems [VERIFY].

**Q52: B** — A portable unit is selected for a specific hazard and only works where that hazard is, so moving it across the corridor into a locked closet defeats its purpose; the tampering problem is real and needs a solution that keeps the unit at the cooking line; 2024 IFC Ch. 9 -> portable fire extinguisher placement [VERIFY].

**Q53: A** — Heat detection was chosen because grinding dust and welding fume would trigger constant unwanted alarms from smoke devices, and a stream of false signals trains people to ignore the system; the selection matches the environment rather than downgrading it; 2024 IFC Ch. 9 -> detector selection for the environment [VERIFY].

**Q54: D** — The count is comfortably within the recorded ceiling, so quantity is not the defect; storing an oxidiser intermixed with a fuel gas is an arrangement defect that a total count will never reveal, and being outdoors does not resolve it; 2024 IFC Ch. 53 -> compressed gas storage arrangement [VERIFY].

**Q55: D** — The person who needs the actuator is backing out of the booth, and the device now sits behind the fire they are backing away from, which makes the location a functional defect rather than a drafting preference; 2024 IFC Ch. 24 -> spray finishing operations [VERIFY].

**Q56: C** — The one valve without supervision controls water to the spray booth and solvent cabinets, the highest-hazard part of the plant, so the gap falls exactly where a closed valve would cost the most; removing the other switches would make the position worse, not simpler; 2024 IFC Ch. 9 -> control valve supervision [VERIFY].

**Q57: B** — Both the reduced head count and the widened spacing depart from an approved suppression design whose performance depends on the array as a whole, and neither is the inspector's to accept without the designer showing the revised array still performs; 2024 IFC Ch. 9 -> automatic sprinkler system design and approval [VERIFY].

**Q58: D** — The arrangement that keeps vapour from accumulating in the solvent room works only while the fan runs, so switching it off at night removes the safeguard during the hours nobody is present to notice; the noise complaint is real but is a separate problem; 2024 IFC Ch. 57 -> flammable liquid dispensing and ventilation [VERIFY].

**Q59: C** — Paint between the clamp and the metal interrupts the conductive path the bonding arrangement depends on, so the connection is now decorative; whether solvent has been dispensed since the repaint changes nothing about the present condition; 2024 IFC Ch. 57 -> bonding and grounding at transfer points [VERIFY].

**Q60: A** — Two shortfalls compound here: less concentrate is on hand than the design called for, and the product is proportioned differently from the one the system was designed around, so the equipment will not produce the solution the design assumed; 2024 IFC Ch. 9 -> foam-water system design and acceptance [VERIFY].

**Q61: B** — The vapours these sensors were selected to find collect low, and sensors at chest height sit above the layer that matters, so the detection scheme is defeated even though the count matches the plan; calibrating more often does not move a sensor into the right air; 2024 IFC Ch. 57 -> vapour detection in flammable liquid areas [VERIFY].

**Q62: D** — Two-thirds of the planned containment is present, so a release the arrangement was sized to hold could leave the kerbed area and reach floor drains or the truck apron; a slope revision that changes a safety volume is a design change, not a drafting note; 2024 IFC Ch. 57 -> secondary containment [VERIFY].

**Q63: A** — The event most likely to demand emergency exhaust is the event most likely to take normal power with it, which is why the submittal put the fan on standby; the general reliability of generators is not the reason, and the interlock is unrelated to which panel feeds what; 2024 IFC Ch. 50 -> emergency and standby power for hazardous material areas [VERIFY].

**Q64: C** — This building moves patients sideways into an adjoining compartment instead of out of the door, so a barrier door that cannot close removes the destination the strategy depends on; sprinklers do not create a compartment, and staff intentions do not close a blocked door; 2024 IBC Ch. 4 -> special provisions for institutional care occupancies [VERIFY].

**Q65: C** — Private-mode notification is deliberate here: staff conduct a relocation, and a general alarm can start patients moving who cannot safely move themselves; the arrangement is a design choice matched to the occupancy, not an oversight to be corrected; 2024 IFC Ch. 9 -> notification in institutional occupancies [VERIFY].

**Q66: B** — Sleeping-area protection in this occupancy is built on faster operation over people who cannot get themselves out, so substituting standard-response heads changes the performance the design depends on; supply-house stock is not a design input; 2024 IFC Ch. 9 -> sprinkler selection in sleeping areas [VERIFY].

**Q67: C** — Occupants here depend entirely on the release, and one housing group was left with no path out at all, which is a failed acceptance test however favourably the other five are read; the elapsed time alone would already be a failure against the specified interval; 2024 IBC Ch. 4 -> special provisions for detention occupancies [VERIFY].

**Q68: D** — The specified head type exists because occupants in these areas can reach a sprinkler, and twelve standard pendent heads restore exactly the vulnerability it was chosen to remove; matching the total count and matching the discharge do not address that; 2024 IBC Ch. 4 -> special provisions for detention occupancies [VERIFY].

**Q69: B** — Occupants here cannot leave their housing group unaided, so a compartment boundary that stays open in a fire removes the protection the whole non-evacuation strategy rests on; a wedge relies on somebody remembering to kick it out at the worst possible moment; 2024 IFC Ch. 9 -> smoke barrier door closing arrangements [VERIFY].

**Q70: D** — The landing is the route by which the upper gallery's 220 occupants reach the ground floor, and merchandise stacked on it narrows that route; whether the stair is open or enclosed, and how tidily the boxes are stacked, does not change what the landing is for; 2024 IFC Ch. 10 -> obstruction of egress components [VERIFY].

**Q71: D** — Water needs clear space below the deflector to develop its pattern, so one bay stocked to within six inches defeats the protection locally regardless of the property-wide average; an average height is not a substitute for the condition in the bay in front of you; 2024 IFC Ch. 32 -> high-piled storage clearances [VERIFY].

**Q72: A** — Bolting the panels shut removes the venting the array's protection scheme was designed alongside, and it was done by a contractor with nobody evaluating what the change took away; sprinklers and vents are complementary, not interchangeable; 2024 IFC Ch. 32 -> smoke and heat removal for high-piled storage [VERIFY].

**Q73: B** — Two dwelling units now contain an unprotected concealed space in a building where people sleep, and coverage elsewhere does not reach into a closed closet; the approved design of 4 x 46 = 184 heads is the benchmark, and a proportion argument does not answer for the two rooms concerned; 2024 IFC Ch. 9 -> residential sprinkler coverage [VERIFY].

**Q74: D** — Four sleeping rooms have lost the device whose entire job is to wake the person inside them, and the nuisance alarms that prompted the removals are a problem to solve rather than to tolerate; corridor detection reaches the corridor, not the sleeper; 2024 IFC Ch. 9 -> single-station smoke alarms in sleeping units [VERIFY].

**Q75: D** — The alarm now arrives at a leak several times larger than the design contemplated, which cuts into every response the arrangement was meant to enable; a working sensor set to the wrong point is a functioning device delivering a late signal; 2024 IFC Ch. 6 -> refrigeration system detection and alarm [VERIFY].

**Q76: C** — As installed, the ventilation starts only if somebody walks into a room filling with ammonia and operates a switch by hand, which is the opposite of what an automatic interlock exists to avoid; the circuit and the switch's position are secondary to that; 2024 IFC Ch. 6 -> refrigeration machinery room ventilation [VERIFY].

**Q77: C** — Seven positions now carry less capability than the plan established for the hazard at those points, so the shortfall is one of rating rather than of count; revising the posted plan downward records the deficiency instead of correcting it; 2024 IFC Ch. 9 -> portable fire extinguisher selection and rating [VERIFY].
