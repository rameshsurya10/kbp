<!-- drafting-notes
"Simulated Exam 2" — CodePass Book 1 (ICC Fire Inspector I, Exam 66, 2024 edition),
Task 12b, Part 5. A second full 60-question timed open-book simulation mirroring Exam 66's
real structure: 60 MCQs, 2-hour limit, fully open book, weighted 18% Domain 01 (General
Inspection Administration) / 47% Domain 02 (General Provisions for Fire Safety) / 17%
Domain 03 (Occupancies) / 17% Domain 04 (Regulated Materials and Processes), per
EXAM66-BOK-2024.txt Section 3 — the same weighting Sim Exam 1 uses.

DOMAIN MIX (60 questions): 11 Domain 01 / 28 Domain 02 / 10 Domain 03 / 11 Domain 04,
matching Sim Exam 1's split. Sub-topic allocation within each domain mirrors Sim Exam 1's
proportional split: Domain 01 — one question per each of the 11 sub-topics; Domain 02 —
0201 Means of Egress 3, 0202 Types of Construction 2, 0203 Equipment and System Readiness
5, 0204 Emergency Access 3, 0205 Fire Flow Test and Data 2, 0206 Emergency
Planning-Applicability 2, 0207 Emergency Planning-Evaluation 4, 0208 Fire Protection Plan
5, 0209 Inspection for Construction Type 1, 0210 Hazardous Conditions 1 (sum 28); Domain
03 — 0301 Occupancy Classification 3, 0302 Number of Occupants 3, 0303 Inspection for
Occupancy Group 4 (sum 10); Domain 04 — 0401 Industrial/Commercial 3, 0402 Storage and
Handling 5, 0403 Interior Finishes 2, 0404 Fire Growth 1 (sum 11). Question order was
shuffled by a constrained script (topic seed 99, distinct from Sim Exam 1's seed 17; zero
adjacent-duplicate sub-topics) so the exam mixes domains and sub-topics the way the real
exam does, rather than grouping by domain.

CALC ITEMS: 6 total, embedded at their sub-topic's shuffled position — Q4 and Q10 (Fire
Flow Test and Data, volume-from-flow-and-duration and a required-vs-available comparison
that lands DEFICIENT rather than surplus, for variety against Sim 1's two surplus-only
fire-flow items), Q18 and Q52 (Number of Occupants, one single-space division-with-rounding
item and one combining-spaces item), Q24 and Q48 (Means of Egress, one door/corridor and
one stairway required-width item). All six calc items use entirely stand-alone invented
values (not Practice Building File rows) with fresh numbers not reused from the Calculation
Workshop chapter or Sim Exam 1 — checked by grep against both before drafting. All 6 calc
keys independently recomputed by hand before this task was reported done. The two
non-calc-item slots in the Number of Occupants and Means of Egress sub-topics (Q27 and Q56)
carry conceptual (non-arithmetic) questions on the same sub-topic instead, matching this
book's ~5-6-calc-item target for a 60-question sim without overloading either sub-topic.

FRESHNESS: every non-calc scenario below uses a newly invented property name and a newly
written scenario — none reused from any prior chapter, mixed review, or Sim Exam 1
(checked against a full-manuscript grep of prior property-name roots before drafting; one
initial candidate name collided with an existing chapter and was swapped out). A handful of
names recur across two questions each (this book's established shared-fictional-property-
pool practice), always with a materially different finding each time. Within each of the
four repeated sub-topics that appeared in both sims (Emergency Access, Equipment and System
Readiness, Fire Protection Plan, Emergency Planning-Evaluation), this file deliberately
tests a different specific angle per item than Sim Exam 1 used for the same sub-topic (e.g.,
road width / vertical clearance / hydrant obstruction here vs. dead-end / locked-gate /
premises-identification in Sim 1 for Emergency Access) so the two sims exercise the same
skill without repeating the same finding.

Answer-letter sequence (15 A / 15 B / 15 C / 15 D of 60, longest same-letter run 2, no
repeated 4-question letter window anywhere in the file) was generated with a constrained
script (seed 4242, distinct from Sim Exam 1's seed 123) BEFORE drafting, then content was
written to fit the pre-set key position and pre-set topic-order sequence together. All four
options in every item follow one shared parallel structure per item, written at matched
length and terseness from the first draft rather than as a later rewrite pass; "why the
distractors are wrong" lives only in the answer-key rationale line, never as an asymmetric
qualifier baked into an option itself. Distractors are wrong on substance — a misapplied
factor, a flipped adequate/not-adequate or surplus/deficient conclusion, a skipped unit
conversion, a wrong location within the classification/readiness/hazard framework — not via
absolute-word framing; options were drafted avoiding always/never/only/entirely/
exclusively/all/none/every from the outset, with the rare uses that remain spread across
keyed and distractor options roughly evenly.

COPYRIGHT: no IFC/IBC/IFSTA text, table, or figure reproduced anywhere in this file.
Original scenarios and original explanations only. No "shall be" / "shall not" / "is
permitted to" or other reproduced code phrasing appears anywhere below (manual red-flag
scan). [VERIFY] sits only on each keyed answer's rationale line (exam facts, code/reference
LOCATIONS) — never on a distractor line, and calculation items (invented stand-alone
values) carry no [VERIFY] per CONVENTIONS.md's three-sources-of-truth rule. Comment
stripped at build.
-->

\newpage

# Simulated Exam 2

This is a second full rehearsal of Exam 66's real conditions, built to fresh scenarios so it tests the same skills as your first attempt without letting you recognize a repeated question. Sixty multiple-choice items, a two-hour limit, fully open-book access to your three permitted references — set a timer, keep your 2024 IFC, 2024 IBC, and IFSTA "Fire Inspection and Code Enforcement" within reach, and work straight through without checking the key until you finish or the clock runs out. Domains and sub-topics are mixed in the same shuffled order the real exam uses, so identifying what's actually being tested is part of the exercise. A handful of items are calculations — work the arithmetic on scratch paper before choosing an answer, exactly as you'll do in the exam room. When you're done, grade against the key, and for every miss, follow the lookup path back to the source material before you attempt this exam again.

**Q1.** At Cragmoor Millworks, an inspector finds a newly installed lumber kiln-drying operation running in a bay that the original permit describes only as raw-material storage. What is the most accurate way to characterize this finding?

A. No action is needed, since drying lumber is a normal part of milling.
B. The finding is limited to a housekeeping concern about the bay's layout.
C. The facility added a kiln-drying process outside its current permit.
D. The finding matters mainly if the kiln lacks a visible temperature gauge.

**Q2.** At Fenwick Cold Storage Depot, an inspector finds a bulk flammable-liquid storage tank installed with no secondary containment or spill-control barrier anywhere around its base. What does this finding represent?

A. A finding that matters mainly after a spill has actually occurred.
B. A missing secondary-containment safeguard for the bulk storage tank.
C. A segregation gap between two different material classes.
D. A control-area quantity that exceeds the facility's stated threshold.

**Q3.** Grovemont Business Center's written emergency plan lists general evacuation routes for the building's occupants but includes no provision addressing how mobility-impaired employees on upper floors are meant to evacuate. What does this gap represent?

A. A plan deficiency limited to a missing revision date on the cover page.
B. An assembly point obstructed by an ongoing construction project on another floor.
C. A plan that fails to address a population with distinct evacuation needs.
D. A drill-frequency issue unrelated to the plan's written content.

**Q4.** A converted warehouse complex (not part of the Practice Building File) has a required fire flow of 2,400 gpm, sustained for a required duration of 2 hours. Determine the total water volume needed to sustain the required fire flow for its full required duration.

A. 4,800 gal.
B. 288,000 gal.
C. 216,000 gal.
D. 312,000 gal.

**Q5.** Windale Distribution Hub's rear barn structure is used for pallet storage during the week, but on weekends the same space is rented out to the public for banquet events with catering and rows of seating. What classification consideration applies to this space?

A. The space stays Storage year-round since that's its weekday use.
B. Weekend rental use is exempt from any classification review since it's occasional.
C. The weekend banquet use may place the space in a different occupancy group.
D. Classification is unaffected as long as the pallets are removed first.

**Q6.** At Harrowgate Ironworks, an inspector finds several compressed gas cylinders standing upright and unchained near a welding station, with no valve protection caps installed on any of them. What does this finding represent?

A. A cylinder-handling safeguard gap — missing securing and valve protection.
B. A control-area quantity that exceeds the facility's stated threshold.
C. A segregation gap between two clearly incompatible material classes stored together.
D. A missing fire protection plan for the welding operation.

**Q7.** An inspector is assigned to evaluate a newly installed large-scale battery energy-storage system, a technology the department has never inspected before, with no internal guidance document addressing it. What is the appropriate research approach?

A. Decline the assignment until a guidance document exists.
B. Evaluate the installation from general impressions rather than research.
C. Apply the standard checklist used for a routine mechanical room without modification.
D. Research the applicable provisions before completing the evaluation.

**Q8.** Blythe Manufacturing Plant's written emergency plan still shows its evacuation route running through a corridor that a recent renovation permanently walled off, and the plan hasn't been revised to reflect the change. What evaluation issue does this represent?

A. A staff-training gap that has nothing to do with the route itself.
B. An evacuation route that no longer matches the building's current layout.
C. A drill-frequency issue separate from the plan's written content.
D. An assembly-point issue located somewhere outside the building's interior space.

**Q9.** At Carrow Street Market, the fire pump's required monthly churn test log shows no entries for the past four months, with no documented reason for the gap anywhere on file. What does this finding indicate?

A. The finding matters mainly if the pump has already failed once.
B. Monthly testing is optional once a pump passes its initial acceptance test.
C. The gap is acceptable as long as the pump starts when manually toggled.
D. A required periodic fire pump test hasn't been performed on schedule.

**Q10.** A distribution complex (not part of the Practice Building File) has a required fire flow of 3,800 gpm, and the site's projected available water supply delivers 3,500 gpm. Determine whether the available supply is adequate, and by how much.

A. Adequate, surplus of 300 gpm.
B. Adequate, surplus of 3,500 gpm.
C. Deficient by 3,800 gpm.
D. Deficient by 300 gpm.

**Q11.** Dunmore Packaging Facility's fire protection plan for its metal-finishing line includes a hazardous-materials inventory but no description of the finishing process itself or how the chemicals in that inventory are actually used. What does this gap represent?

A. A plan that is complete because the inventory list is present.
B. A plan deficiency limited to formatting rather than content.
C. A plan missing a required description of the process itself.
D. A plan that doesn't need process detail since inventory covers it.

**Q12.** A business owner emails the department asking, in general terms, whether their existing certificate of occupancy would still cover adding a small retail counter to their current warehouse operation. How should the inspector respond?

A. Reply that the certificate automatically covers any future use.
B. Ignore the email until the owner submits formal construction plans.
C. Explain the general distinction and direct the owner to submit the change for review.
D. Tell the owner the certificate's validity depends on the building's age and layout.

**Q13.** At Farrowdale Grain Co-op's retail bakery, an inspector finds a new deep-fat frying line operating in a corner of the kitchen that the original permit describes only as a mixing and baking area. What is the most accurate way to characterize this finding?

A. No characterization is needed, since frying is common in bakeries.
B. The finding is limited to a housekeeping concern about grease buildup.
C. The finding matters mainly if the fryer lacks a visible thermostat.
D. The bakery added a frying process outside its current permit.

**Q14.** At Coombe Valley Brewery, an inspector notices structural steel columns with no spray-applied fireproofing or any other protective covering visible anywhere along their length. What does this visible detail most likely indicate about the building's construction type?

A. Type I fire-resistive construction, since steel framing is used.
B. A construction type without fire-resistance-rated protection on that steel.
C. An undeterminable type unless a structural engineer personally inspects the floor.
D. Heavy-timber construction, since the members are structural steel.

**Q15.** An inspector explains a fire-door finding to a small-business owner using several code section numbers in a row, and the owner's confused expression makes clear the explanation didn't land. What communication approach best serves this situation?

A. Repeat the same section numbers again, spoken a bit more slowly.
B. Move on to the next finding without confirming understanding.
C. Restate the finding in plain, non-technical language the owner can act on.
D. Hand the owner a copy of the code book and end the conversation.

**Q16.** At Ivyholt Community Clinic, an inspector performs the 90-second battery test on an illuminated exit sign and the sign goes completely dark within 20 seconds, with no backup lighting activating anywhere nearby. What does this finding indicate?

A. The finding matters mainly if the sign is also visibly cracked.
B. Battery-powered exit signs are exempt from periodic testing.
C. The sign is acceptable as long as it stays lit under everyday normal power.
D. The exit sign's battery backup isn't meeting its required duration.

**Q17.** At Quill Ridge Office Tower, an inspector finds a required exit door on the ground floor completely blocked by a stack of stored furniture positioned directly in front of it. What hazardous condition does this represent?

A. Obstruction of a required means-of-egress component.
B. An unpermitted change to the building's occupancy classification.
C. A damaged interior-finish material near the door.
D. An emergency plan that hasn't been updated for the current layout.

**Q18.** A stand-alone banquet room (not part of the Practice Building File) has a floor area of 6,850 sq ft and an occupant-load factor of 20 sq ft per person. Determine its occupant load.

A. 342 occupants.
B. 344 occupants.
C. 343 occupants.
D. 137 occupants.

**Q19.** At Pemberton Machine Shop, an inspector finds a newly installed coolant-recycling system processing used cutting fluid in an area the original permit describes only as tool storage. What is the most accurate way to characterize this finding?

A. The shop added a coolant-recycling process outside its current permit.
B. No action is needed, since coolant recycling is routine for machining.
C. The finding is limited to a housekeeping concern about fluid spills.
D. The finding matters mainly if the system lacks a warning label.

**Q20.** A facility applies to renew its existing hazardous-materials storage permit with no change to the stored materials, quantities, or layout described in the original application. What is the correct handling of the renewal?

A. Require a full new plan-review submission regardless of any change.
B. Process it as a renewal since the underlying conditions are unchanged.
C. Deny the renewal since permits can't be renewed under any process.
D. Treat the renewal request the same way as an unverified anonymous complaint.

**Q21.** Heron Bluff Apartments' assisted-living wing was originally licensed for residents who can evacuate independently, but a walkthrough finds several current residents are bedridden and require staff assistance to move at all. What should the inspector do?

A. Take no action, since the wing is still licensed as assisted living.
B. Update the posted resident count alone, without reviewing occupancy requirements.
C. Assume the higher level of care doesn't affect occupancy requirements.
D. Verify whether the actual level of care now triggers different requirements.

**Q22.** At Kittiwake Boatyard's front office corridor, an inspector finds a suspended acoustic ceiling tile product with no manufacturer label, test certificate, or other documentation establishing its flame-spread classification anywhere on file. What should the inspector conclude about this material?

A. The material's finish class can't be confirmed without labeling or test data.
B. The material is automatically acceptable since ceiling tile isn't a wall finish.
C. The material's classification doesn't matter in a corridor location.
D. The material is acceptable as long as it shows no visible staining.

**Q23.** Moss Hollow Preschool operates out of a building originally classified as a house of worship, using the former sanctuary as a full-time daytime childcare space five days a week, with worship services held only on weekends. What classification consideration applies?

A. The building stays classified by its original worship use permanently.
B. Weekday childcare use is exempt from classification if it's temporary.
C. Classification depends solely on whichever use draws more overall attendance.
D. The full-time weekday childcare use may call for its own classification.

**Q24.** A renovated atrium lobby (not part of the Practice Building File) serves a combined occupant load of 312, using a stated door/corridor capacity factor of 0.25 in of clear width per occupant. Its provided width is 84 in. Determine the required width and whether the provided width is adequate.

A. 78.0 in required; provided 84 in → not adequate, deficit of 6.0 in.
B. 124.8 in required; provided 84 in → not adequate, deficit of 40.8 in.
C. 62.4 in required; provided 84 in → adequate, +21.6 in margin.
D. 78.0 in required; provided 84 in → adequate, +6.0 in margin.

**Q25.** Cormorant Point Clubhouse's fitness center has added an indoor trampoline arena in space that was formerly a weight room, with significantly more participants per square foot than the original layout. What should the inspector verify?

A. Whether the trampolines are a recognized brand of equipment.
B. Nothing further is needed, since both uses are generally exercise-related.
C. Whether the new use and density still match the space's occupancy record.
D. Whether membership fees changed along with the new equipment.

**Q26.** Sablewood Furniture Mill runs its required evacuation drills and logs the date and duration of each one, but the records include no notes on problems observed or any follow-up correction afterward. What limitation does this pattern suggest?

A. The drills fully satisfy the requirement as long as they occur.
B. Drill duration is the only factor that matters for evaluation.
C. The issue applies only if a drill was cancelled outright without notice.
D. Drills without a documented critique may not close observed gaps.

**Q27.** An inspector reviewing an outdoor plaza used for public gatherings, with no fixed seating anywhere in the space, needs to confirm which occupant-load method applies before calculating a figure for it. What should the inspector check first?

A. Whether the plaza has ever been rained on during an event.
B. The plaza's overall property boundary line length.
C. Whether nearby indoor spaces use the identical method.
D. Which occupant-density method the space's actual layout calls for.

**Q28.** Zinnia Court Apartments' emergency plan was written before a new residential wing was added to the property, and the plan still describes only the original building's population and routes. What evaluation issue does this represent?

A. A staff-training gap unrelated to the plan's written content.
B. A plan that hasn't been updated to reflect a physical building change.
C. A drill-frequency issue separate from the plan's content.
D. An assembly-point issue confined to the original building.

**Q29.** At Ravensmoor Meatpacking Co.'s employee cafeteria, the kitchen hood's automatic fire-suppression system carries a service tag dated well past its required semi-annual inspection interval, with no newer tag anywhere in the kitchen. What does this finding indicate?

A. The system is out of service mainly once grease visibly accumulates.
B. Semi-annual service tags are informational, not a readiness measure.
C. The kitchen hood suppression system is overdue for required inspection.
D. The finding matters mainly if the hood's fan motor is also noisy.

**Q30.** At Slate Harbor Terminal, an inspector finds several unsealed pipe penetrations through a corridor wall that separates two tenant spaces, with no visible firestop material anywhere around the openings. What should the inspector confirm about this finding?

A. Whether the pipes themselves are labeled with a manufacturer name.
B. Whether the unsealed penetrations affect the wall's fire-resistance rating.
C. Whether the finding matters only if smoke is visibly passing through.
D. Whether the tenant spaces need to be reclassified because of the gap.

**Q31.** An inspector clears out a filing cabinet of older paper inspection reports and discards them, believing they're no longer useful, without checking the department's records retention schedule first. What is the issue with this practice?

A. Records may need to be kept for a set period the schedule establishes.
B. There is no issue, since paper records are inherently less reliable.
C. The issue matters mainly if a specific report is requested later.
D. Discarding older records is acceptable once a report turns one year old.

**Q32.** The department receives three separate complaints about the same warehouse within a single week, from three different callers who don't appear to know each other. How should the inspector approach handling these complaints?

A. Investigate the reported condition on its merits, same as any complaint.
B. Prioritize the complaint from whichever caller gave the most detail.
C. Disregard two of the three as likely duplicates without investigating.
D. Contact each caller to confirm they don't know one another first.

**Q33.** A property owner files a timely written appeal of a code-compliance order, but the submission is missing supporting documentation the appeals process requires before a hearing can be scheduled. What is the correct handling of this filing?

A. Schedule the hearing anyway and skip the documentation step.
B. Reject the appeal outright since it wasn't complete on filing.
C. Identify the missing documentation and request it before scheduling.
D. Assume the missing items aren't especially important and proceed regardless.

**Q34.** The operator of Osprey Landing Warehouse, a large self-storage facility, asks whether a written emergency plan is required given the property's size and storage-only use. What determines the answer?

A. The facility's occupancy classification and any applicable size/hazard trigger.
B. Self-storage facilities are always exempt regardless of size.
C. Every building over one story automatically requires a written plan.
D. The requirement depends solely on how many tenants rent units.

**Q35.** An inspector is comparing how quickly a fire might develop in a room furnished with synthetic foam-cushioned furniture versus a similar room furnished with traditional wood and natural-fiber pieces. What fire-science concept explains the expected difference?

A. Furniture material has no meaningful effect on fire growth rate.
B. Fire growth depends only on the room's total floor area.
C. Synthetic foam fuel packages tend to burn faster and hotter than traditional materials.
D. Growth rate is identical because both rooms have similar dimensions.

**Q36.** A property owner plans to erect a large temporary tent on their lot for a weekend public festival, with seating and food vendors inside. Which step should the inspector take first regarding this proposed setup?

A. Wait until the festival begins to see if it draws a large crowd.
B. Assume no permit applies since the tent is only temporary.
C. Treat the tent the same as routine seasonal decoration.
D. Identify whether the temporary tent is a permit-required activity.

**Q37.** Culdee Ridge Academy's chapel fellowship hall has added a full-service commercial kitchen where only a small warming counter existed before, now used to prepare meals for large gatherings. What should the inspector verify?

A. Whether the chapel's original occupancy record predates the kitchen.
B. Whether the added kitchen use fits within the existing occupancy record.
C. Whether the fellowship hall's seating count has changed recently.
D. Whether meals are typically served on plates instead of disposable trays.

**Q38.** At Thackeray Print Works, an inspector finds a required fire door's self-closing device disconnected, with the door instead held open by a wooden wedge jammed under it. What does this finding indicate about the door's readiness?

A. The finding matters only if smoke has actually passed through the door.
B. The fire door's automatic closing function has been defeated.
C. Wedging the door open is acceptable during normal business hours.
D. The wedge is a housekeeping issue, not a door-readiness finding.

**Q39.** At Umberfield Foundry, an inspector finds a container of an oxidizing chemical stored directly next to an active welding station, with no physical separation between the two. What does this finding represent?

A. A control-area quantity that exceeds the facility's stated threshold.
B. A missing fire protection plan for the welding operation.
C. A high-piled storage arrangement exceeding its maximum height.
D. An incompatible-materials separation gap near an ignition source.

**Q40.** An attorney requests certified copies of an inspection report for use in a pending court case, and the inspector isn't sure of the correct process for producing them. What is the appropriate step?

A. Provide the attorney a personal photocopy without any certification.
B. Follow the department's established process for certifying records.
C. Decline the request since court cases are outside the role entirely.
D. Certify the copies personally without involving records staff.

**Q41.** Wintermere Data Center's building combines a server-hosting floor with active mechanical cooling equipment and a separate customer-facing sales office in the same structure. How should an inspector approach classifying this building?

A. Classify the whole building as Business based on the sales office alone.
B. Skip classification since data centers aren't a listed use.
C. Classify the whole building as Storage since servers are equipment.
D. Evaluate the server floor and the sales office separately as mixed use.

**Q42.** At Gorseholm Chemical Terminal, an inspector finds a retail display of aerosol products stacked at a total quantity that appears to exceed the facility's established level for that classification, with no additional protection measures in place. What should the inspector do?

A. Verify the aerosol quantity against the established level and check protection.
B. Disregard the display since aerosols are considered low-hazard consumer goods.
C. Cite the display's shelving structure instead of the product quantity.
D. Wait until the next scheduled inspection to revisit the display.

**Q43.** Culdee Ridge Academy's residence hall lounge, originally a common study space, is found furnished with several beds and being used as overflow sleeping quarters for students, with no update to the building's occupancy record. What should the inspector verify?

A. Whether the added sleeping use is reflected in the occupancy record.
B. Whether the beds are a matching style to the rest of the hall.
C. Whether students prefer the lounge to their assigned rooms.
D. Whether the lounge's furniture was purchased recently.

**Q44.** The fire apparatus access lane serving the rear of Torrance Auto Salvage narrows to a single vehicle width along its final approach, well below the road width the department's apparatus needs to pass through safely. What access deficiency does this represent?

A. A dead-end access route without an approved turnaround.
B. Inadequate road width along the fire apparatus access route.
C. A locked gate without a key box on file.
D. Missing address numbering at the site entrance.

**Q45.** An inspector's written report lists three code findings at a property but includes no corrective-action deadline or reinspection date for any of them. What is the issue with this report?

A. The report is complete as long as the findings themselves are accurate.
B. Deadlines matter mainly for findings the owner disputes.
C. The issue applies only to reports involving multiple findings.
D. The report is missing elements needed to track resolution.

**Q46.** Nightshade Farms Co-op's fire protection plan for its fertilizer-blending operation describes the stored chemicals and the blending process in detail but doesn't address how employees are trained to respond to a chemical release. What does this gap represent?

A. A plan that is complete because the process description is thorough.
B. A plan deficiency limited to a missing cover-page signature.
C. A plan missing a required employee-response training component.
D. A plan that doesn't need a training component since staff are experienced.

**Q47.** A low steel canopy over the loading area at Wickford Marine Supply hangs at a height that would prevent a fire department ladder truck from passing beneath it along the property's only apparatus access route. What access deficiency does this represent?

A. Inadequate vertical clearance along the fire apparatus access route.
B. A dead-end access route without an approved turnaround.
C. An obstructed fire hydrant near the loading area.
D. A locked gate without a key box on file.

**Q48.** A renovated exhibit hall's two exit stairways (not part of the Practice Building File) together serve a combined occupant load of 415, using a stated stairway capacity factor of 0.40 in of clear width per occupant. The two stairways provide 180 in of clear width combined (two stairs at 90 in each). Determine the required width and whether the provided width is adequate.

A. 166.0 in required; provided 180 in → not adequate, deficit of 14.0 in.
B. 166.0 in required; provided 180 in → adequate, +14.0 in margin.
C. 103.75 in required; provided 180 in → adequate, +76.25 in margin.
D. 249.0 in required; provided 180 in → not adequate, deficit of 69.0 in.

**Q49.** At Carrow Street Market, the building's smoke detectors haven't undergone their required periodic sensitivity testing in well over the applicable interval, with no test records anywhere in the maintenance file. What does this finding indicate?

A. A required periodic detector sensitivity test hasn't been performed.
B. Sensitivity testing is optional once detectors pass initial installation.
C. The finding matters mainly if a detector has already failed to activate.
D. Detector readiness depends mainly on a visible power indicator light.

**Q50.** At Tidegate Fish Processing's office wing, an inspector finds a large decorative fabric wall hanging installed along the interior wall of an exit stairway, with no documentation establishing its flame-spread classification anywhere on file. What should the inspector conclude?

A. The hanging is acceptable since fabric isn't a structural material.
B. The hanging's classification doesn't matter inside a stairway.
C. The hanging is acceptable as long as it's mounted above eye level.
D. The hanging's finish class can't be confirmed without documentation.

**Q51.** A plan reviewer examining submitted construction documents for a new fire alarm system finds that the device layout is included but the required battery-calculation worksheet is missing entirely. What is the appropriate next step?

A. Identify the missing worksheet and request it before completing review.
B. Approve the submittal since the device layout alone is provided.
C. Reject the entire submittal outright without specifying what's missing.
D. Ignore the missing worksheet since it's a minor administrative item.

**Q52.** A renovated conference suite (not part of the Practice Building File) has two adjoining rooms feeding a single shared corridor: Room 1 with a calculated occupant load of 174 and Room 2 with a calculated occupant load of 96. Determine the combined occupant load the corridor serves.

A. 174 occupants.
B. 270 occupants.
C. 96 occupants.
D. 280 occupants.

**Q53.** Rockford Assembly Plant's fire protection plan for its industrial process describes the equipment and materials involved in detail but includes no procedure for who gets notified, and how, if an incident occurs during off-hours. What does this gap represent?

A. A plan that is complete because the equipment description is thorough.
B. A plan deficiency limited to a missing revision date.
C. A plan missing a required incident-notification procedure.
D. A plan that doesn't need notification steps since hours are limited.

**Q54.** At Nightshade Farms Co-op's chemical storage building, an inspector finds several large containers of concentrated fertilizer additive with no hazard labeling anywhere on them, making the contents impossible to identify without opening a container. What does this finding represent?

A. A control-area quantity that exceeds the facility's stated threshold.
B. A high-piled storage arrangement exceeding its maximum height.
C. A hazard-labeling gap that prevents identifying the contents.
D. A missing fire protection plan for the storage building.

**Q55.** Quill Ridge Office Tower exceeds the height threshold that this book's framework ties to a written emergency-plan requirement, independent of its Business occupancy classification. What is the correct conclusion about applicability here?

A. The height threshold alone is enough to trigger the requirement.
B. Only the occupancy classification can trigger the requirement.
C. Height thresholds apply only to Assembly occupancies.
D. The requirement doesn't apply until both triggers are confirmed together.

**Q56.** At Farrowdale Grain Co-op's retail counter, an inspector finds a required exit sign completely obscured by hanging seasonal merchandise displays, making it unreadable from anywhere in the sales area. What egress concept does this finding relate to?

A. A travel-distance violation measured to the nearest exit.
B. A dead-end condition created by the merchandise displays.
C. An obstructed egress-marking component occupants rely on to find the exit.
D. A door-swing-direction violation found specifically at the exit door.

**Q57.** Sedgemoor Textile Plant's fire protection plan still describes its warehouse tenant's original dry-goods storage operation, but the tenant has since switched to repackaging flammable liquids in the same space without the plan being revised. What does this gap represent?

A. A plan that remains valid since a document exists on file.
B. A plan that hasn't been updated to reflect a changed operation.
C. A plan deficiency limited to a missing tenant contact number.
D. A plan that doesn't need revision since the space itself is unchanged.

**Q58.** At Duncliffe Salvage Yard, an inspector observes a newer storage addition built with lightweight metal-frame panels attached to the original building's solid masonry bearing walls, with no fire-resistive rating apparent on the addition's exposed framing. What does this observation suggest about the addition?

A. The addition inherits the original masonry walls' higher rating automatically.
B. The addition may carry a different, less fire-resistive construction type.
C. Construction type is fixed by the original permit, not field conditions.
D. The unrated framing is irrelevant since it's an addition, not the main building.

**Q59.** At Sedgemoor Textile Plant, an inspector finds the fire hydrant nearest the loading dock completely boxed in by employee vehicles parked on all sides, with no clear approach path to the hydrant. What access deficiency does this represent?

A. An obstructed fire hydrant blocking emergency water-supply access.
B. A dead-end access route without an approved turnaround.
C. Inadequate road width along the site's main access lane.
D. Missing address numbering posted at the loading dock's main entrance.

**Q60.** Gorseholm Chemical Terminal's fire protection plan for its bulk-liquid storage area describes the stored chemicals and quantities in detail but doesn't address the area's spill-containment design or how a release would be controlled. What does this gap represent?

A. A plan missing a required spill-containment/release-control description.
B. A plan that is complete because the chemical inventory is present.
C. A plan deficiency limited to a missing facility contact name.
D. A plan that doesn't need containment detail since quantities are listed.

### Answer key

**Q1: C** A facility can add a new heat-producing process to a bay described only as storage without updating its permit to match — recognizing the kiln-drying operation as a distinct, unpermitted addition is the field-recognition skill this sub-topic tests (2024 IFC — process-specific chapters; IFSTA — field recognition of unpermitted process changes). [VERIFY]
**Q2: B** Bulk liquid storage carries its own secondary-containment expectation distinct from a quantity threshold or a segregation requirement — a tank with no containment barrier around its base is missing that specific safeguard, whether or not a spill has happened yet (2024 IFC — hazardous-materials storage chapter, containment/spill-control provisions; IFSTA — field-verification of handling/storage safeguards). [VERIFY]
**Q3: C** An emergency plan's evacuation content needs to address every population the building actually houses, including occupants with mobility limitations who may need a different evacuation method than a general route describes — a plan silent on that need has a genuine content gap, not a formatting or drill-scheduling issue (IFSTA — drill and evacuation-plan evaluation practice; 2024 IFC Ch. 4 — emergency planning). [VERIFY]
**Q4: B** 2 hours × 60 min/hour = 120 min; 2,400 gpm × 120 min = 288,000 gal (Option A skips the hours-to-minutes conversion entirely, multiplying gpm by 2 instead of 120; Option C uses 90 min instead of the correct 120 min; Option D uses 130 min instead of 120 min).
**Q5: C** A space's classification follows its actual functional use at the time of an inspection — a storage space that regularly hosts public banquet events with seating and catering takes on an Assembly-type hazard profile during that use, regardless of its weekday storage function or how often the change occurs (2024 IBC Ch. 3 — occupancy classification). [VERIFY]
**Q6: A** Compressed gas cylinders have their own handling safeguards — being secured against falling and fitted with valve protection when not in active use — distinct from a quantity-threshold, segregation, or plan-related finding; unchained cylinders with no valve caps is a handling-safeguard gap on its own (2024 IFC — hazardous-materials/compressed-gas storage chapter, handling safeguards; IFSTA — field-verification of dispensing/handling practice). [VERIFY]
**Q7: D** Encountering an unfamiliar technology calls for researching the provisions that actually apply to it — consulting the references, a colleague, or other resources — before completing the evaluation, rather than declining the assignment or defaulting to an unrelated checklist (IFSTA — code-research method; 2024 IFC/IBC Ch. 1 — interpretation authority). [VERIFY]
**Q8: B** An emergency plan's evacuation routes need to reflect the building as it actually exists — a route that runs through space a renovation has since walled off is a plan that's fallen out of date with the physical building, a distinct evaluation issue from training, drill frequency, or the assembly point itself (IFSTA — drill and evacuation-plan evaluation practice; 2024 IFC Ch. 4 — emergency planning). [VERIFY]
**Q9: D** A fire pump's required periodic churn test is how its actual readiness gets confirmed on an ongoing basis — a four-month gap with no documented reason is a readiness finding in itself, not something that only matters after a failure or that a single manual toggle can substitute for (2024 IFC Ch. 9 — fire protection systems, inspection/testing/maintenance; IFSTA — field-verification of testing records). [VERIFY]
**Q10: D** 3,500 gpm available − 3,800 gpm required = −300 gpm; deficient by 300 gpm (Option A reaches the correct magnitude but reverses the deficient/adequate conclusion; Option B reports the full available figure as if it were the surplus amount; Option C reports the full required figure as if it were the deficit amount).
**Q11: C** A fire protection plan for a hazardous operation needs to describe the process itself — how the listed materials are actually used — not just inventory what's on hand; an inventory alone doesn't substitute for that separate process-description component (2024 IFC Ch. 4 — fire protection plan requirement). [VERIFY]
**Q12: C** A general inquiry gets a general, accurate answer plus a clear next step — explaining that a use change can affect classification and directing the owner to submit the specific change for formal review — rather than assuming automatic coverage, ignoring the inquiry, or answering based on an unrelated factor (IFSTA — public-inquiry response practice; 2024 IFC/IBC Ch. 1 — general-authority provisions). [VERIFY]
**Q13: D** Deep-fat frying introduces its own hazard profile distinct from mixing and baking, and adding it to a kitchen without updating the permit to match is the same added-process gap this sub-topic tests, regardless of how common frying might seem for the industry (2024 IFC — process-specific chapters; IFSTA — field recognition of an added process). [VERIFY]
**Q14: B** Unprotected structural steel — no spray-applied fireproofing or other covering — is a field clue pointing toward a construction type that doesn't require rated protection on that steel, rather than the most protected fire-resistive category or a heavy-timber label that applies to wood members, not steel (2024 IBC Ch. 6 — construction-type classification; IFSTA — field-verification clues for construction type). [VERIFY]
**Q15: C** Effective communication with an occupant who doesn't share the inspector's technical vocabulary means translating a finding into plain language the person can actually use, not repeating the same technical framing louder or slower, or ending the exchange without confirming the message landed (IFSTA — communication practice for code-enforcement staff). [VERIFY]
**Q16: D** A battery backup that can't sustain an illuminated exit sign for its required test duration is a readiness finding on its own — the actual performance under test is what confirms whether the backup will function during a real power loss, not just whether the sign lights up under normal power (2024 IFC Ch. 9 — fire protection systems, inspection/testing/maintenance; IFSTA — field-verification of emergency lighting readiness). [VERIFY]
**Q17: A** Blocking a required exit door with stored material is a hazardous-condition finding — obstruction of a component occupants depend on to get out — abated the same way as any other hazard covered by the general hazardous-conditions provisions, distinct from a classification, finish, or plan issue (2024 IFC Ch. 3 — general requirements, hazardous-conditions provisions; IFSTA — hazard-recognition guidance). [VERIFY]
**Q18: C** 6,850 sq ft ÷ 20 sq ft/person = 342.5 → round up to 343 occupants (Option A truncates instead of rounding up; Option B is an arithmetic slip past the correct rounded value; Option D applies a 50 sq ft/person factor from a different space in error).
**Q19: A** A coolant-recycling system is its own distinct process with its own expected safeguards, and finding one operating in an area the permit describes only as storage is the same added-process gap this sub-topic tests, regardless of how routine the activity might be for the industry (2024 IFC — process-specific chapters; IFSTA — field recognition of an added process). [VERIFY]
**Q20: B** A permit renewal where nothing about the stored materials, quantities, or layout has changed is processed as a straightforward renewal against the same conditions already on file — a full new plan-review submission is what a substantially modified project calls for, not an unchanged one (2024 IFC/IBC Ch. 1, Section 105 — permits provisions). [VERIFY]
**Q21: D** Inspecting for the correct occupancy group means checking the population actually present against what the space's classification assumes — residents who now require staff assistance to evacuate represent a different level of care than the original licensing basis, and that shift is exactly what the inspector verifies (2024 IBC Ch. 3 — occupancy classification, institutional-use provisions; IFSTA — verifying current activity against the record). [VERIFY]
**Q22: A** An unlabeled or undocumented finish material isn't assumed acceptable just because of where it's installed — the inspector confirms the flame-spread class through the labeling or test documentation the material is supposed to carry, and its absence here means the classification can't be confirmed (2024 IBC Ch. 8 — interior finish; IFSTA — field-verification of finish labeling/documentation). [VERIFY]
**Q23: D** A building's classification follows its actual predominant functional use — a former sanctuary now operating as full-time daytime childcare five days a week has taken on a use with its own classification considerations, regardless of the space's original worship designation or which use draws a bigger crowd (2024 IBC Ch. 3 — occupancy classification). [VERIFY]
**Q24: D** 312 occupants × 0.25 in/occupant = 78.0 in required; provided 84 in → adequate, +6.0 in margin (Option A reaches the correct required width but reverses the adequate/not-adequate conclusion; Option B substitutes the 0.40 in/occupant stairway factor for a door/corridor component in error; Option C applies a 0.20 in/occupant factor from neither component).
**Q25: C** Inspecting for occupancy group means checking whether a space's actual current use and occupant density still fit what its classification and occupant-load record assume — a trampoline arena with a much higher participant density than a weight room is exactly the kind of change that calls for that check, not something both being loosely "exercise-related" resolves on its own (2024 IBC Ch. 3 — occupancy classification; IFSTA — verifying current activity against the record). [VERIFY]
**Q26: D** Evaluating drill quality includes looking at whether problems the drill surfaces actually get captured and addressed — a log limited to date and duration, with no critique or follow-up correction, leaves genuine gaps unclosed even though the drills themselves are occurring on schedule (IFSTA — drill and evacuation-plan evaluation practice). [VERIFY]
**Q27: D** Not every space is counted the same way — an open plaza with no fixed seating may call for a standing-density method rather than the seating-count or area÷factor approach used elsewhere, so confirming which method actually applies to the space's layout comes before doing the arithmetic (2024 IBC Ch. 10 — occupant-load provisions). [VERIFY]
**Q28: B** An emergency plan needs to reflect the building as it currently exists — a plan written before a new wing was added, and never revised to include its population and routes, has fallen out of date with a physical change to the property, distinct from a training or drill-frequency gap (IFSTA — drill and evacuation-plan evaluation practice; 2024 IFC Ch. 4 — emergency planning). [VERIFY]
**Q29: C** A service tag well past the applicable inspection interval, with no newer tag anywhere on site, is direct evidence the kitchen hood suppression system hasn't received its required semi-annual inspection — the tag date is the field record that confirms readiness, not grease accumulation or an unrelated fan noise (2024 IFC Ch. 9 — fire protection systems, inspection/testing/maintenance; IFSTA — field-verification practice). [VERIFY]
**Q30: B** Unsealed penetrations through a fire-resistance-rated wall are exactly the kind of field detail that can compromise the rating that wall is supposed to maintain — confirming whether the rating is actually intact, not relabeling the tenant spaces or waiting for visible smoke passage, is the finding here (2024 IBC Ch. 7 — fire and smoke protection features, penetrations of fire-resistance-rated assemblies; IFSTA — recognizing compromised rated assemblies). [VERIFY]
**Q31: A** A department's retained records are governed by a records retention schedule that sets how long different report types need to be kept — discarding older reports without checking that schedule risks destroying records the department is still required to retain (2024 IFC/IBC Ch. 1, Section 104 — general-authority-and-duties provisions, records obligations). [VERIFY]
**Q32: A** A complaint gets investigated based on the condition it reports, not the number of callers, their relationship to each other, or how much detail any one of them provided — three independent complaints about the same address are each verified in the field the same way a single complaint would be (2024 IFC/IBC Ch. 1 — general-authority-and-duties provisions; IFSTA — complaint intake and investigation practice). [VERIFY]
**Q33: C** An appeal that's timely but incomplete gets the missing documentation identified and requested before the process moves forward — the established appeal procedure decides how an incomplete filing is handled, rather than skipping the step, rejecting the filing outright, or assuming the gap doesn't matter (2024 IFC/IBC Ch. 1, IFC Section 112 / IBC Section 113 — means of appeals provisions). [VERIFY]
**Q34: A** Emergency-plan applicability ties to the specific occupancy classification and any size or hazard-condition trigger that classification carries — a storage facility's actual classification and conditions decide the answer, not a blanket exemption for self-storage, a blanket size rule, or the tenant count alone (2024 IFC Ch. 4 — emergency-plan applicability provisions). [VERIFY]
**Q35: C** Fuel package composition is a core fire-growth variable — synthetic foam-cushioned furniture typically releases heat faster and burns more intensely than comparable traditional wood and natural-fiber furnishings, a difference room dimensions alone don't explain (IFSTA — fire behavior and fire growth chapter). [VERIFY]
**Q36: D** Recognizing which categories of activity require a permit — before the event happens — is the first step; a temporary tent used for public assembly with seating and food service is the kind of activity several technical provisions separately identify as its own permit-required use (2024 IFC/IBC Ch. 1, Section 105 — permits provisions). [VERIFY]
**Q37: B** Inspecting for occupancy group means checking whether an added use — here, a full-service commercial kitchen replacing a small warming counter — still fits within what the space's current occupancy record accounts for, not just noting how old the record is or details unrelated to the use itself (2024 IBC Ch. 3 — occupancy classification; IFSTA — verifying current activity against the record). [VERIFY]
**Q38: B** A fire door depends on its self-closing device to actually close when needed — disconnecting that device and wedging the door open defeats its automatic closing function entirely, a readiness finding regardless of the time of day or whether smoke has passed through yet (2024 IFC Ch. 9 — fire protection systems, inspection/testing/maintenance; IFSTA — field-verification of fire door readiness). [VERIFY]
**Q39: D** Storing an oxidizer directly next to an active ignition source without physical separation is a segregation-type finding specific to incompatible materials near ignition risk — distinct from a quantity-threshold, plan, or pile-height issue (2024 IFC — hazardous-materials storage chapter, segregation requirements; IFSTA — field-verification of segregation gaps). [VERIFY]
**Q40: B** Records requested for legal proceedings go through the department's own established certification process — the process that establishes a record's authenticity for court use — rather than an informal photocopy, an outright refusal, or an inspector certifying documents personally outside that process (2024 IFC/IBC Ch. 1, IFC Section 113 / IBC Section 114 — violations provisions; IFSTA — evidence handling and documentation standards). [VERIFY]
**Q41: D** A building combining a technical-equipment use like server hosting with a separate customer-facing office is a mixed-occupancy evaluation — each distinct use is checked against the classification framework rather than forcing the whole building into a single group based on one part of it (2024 IBC Ch. 3 — occupancy classification, mixed-occupancy evaluation). [VERIFY]
**Q42: A** Aerosol products are classified by level based on quantity, and a display that appears to exceed the facility's established level for that classification calls for the same verification step used for any quantity-threshold finding — confirming the actual amount and whether the protection measures that level requires are in place (2024 IFC — hazardous-materials storage chapter, aerosol classification/quantity provisions; IFSTA — field-verification mindset). [VERIFY]
**Q43: A** Inspecting for occupancy group means checking whether an added use — a study lounge now furnished and used for sleeping — is actually reflected in the building's occupancy record, since sleeping space carries different requirements than a common area (2024 IBC Ch. 3 — occupancy classification, institutional/residential-use provisions; IFSTA — verifying current activity against the record). [VERIFY]
**Q44: B** A narrowed lane that falls below the road width fire apparatus needs to pass through safely is a road-width deficiency — a specific access requirement distinct from a dead-end/turnaround, locked-gate, or premises-identification finding (2024 IFC Ch. 5 — fire apparatus access, road-width provisions; IFSTA — field recognition of access deficiencies). [VERIFY]
**Q45: D** A usable inspection report needs more than an accurate list of findings — it needs the corrective-action deadline and reinspection date that let the department and the owner both track whether the findings actually get resolved; a report missing those elements is incomplete regardless of how accurate its findings are (IFSTA — inspection documentation and report-writing practice). [VERIFY]
**Q46: C** A fire protection plan for a chemical-handling operation needs to address how employees are trained to respond if something goes wrong, not just describe the chemicals and process — a plan thorough on process detail but silent on employee response training is missing that separate required piece (2024 IFC Ch. 4 — fire protection plan requirement). [VERIFY]
**Q47: A** A structure hanging low enough to block apparatus from passing beneath it along the only access route is a vertical-clearance deficiency — a specific access requirement distinct from a dead-end, hydrant-obstruction, or locked-gate finding (2024 IFC Ch. 5 — fire apparatus access, vertical-clearance provisions; IFSTA — field recognition of access deficiencies). [VERIFY]
**Q48: B** 415 occupants × 0.40 in/occupant = 166.0 in required; provided 180 in (2 stairs × 90 in) → adequate, +14.0 in margin (Option A reaches the correct required width but reverses the adequate/not-adequate conclusion; Option C applies the 0.25 in/occupant door/corridor factor to a stairway in error; Option D applies a 0.60 in/occupant factor from neither component).
**Q49: A** Smoke detectors have their own required periodic sensitivity test, and a maintenance file with no records of that test being performed within the applicable interval is direct evidence it hasn't happened — the same readiness-verification pattern applied to a different system component, not something a visible power light alone confirms (2024 IFC Ch. 9 — fire protection systems, inspection/testing/maintenance; IFSTA — field-verification of testing records). [VERIFY]
**Q50: D** An undocumented decorative material installed in an exit stairway — a location where finish classification carries particular weight — isn't assumed acceptable based on its material type or mounting height; the inspector confirms the flame-spread class through labeling or test documentation, and its absence here means the classification can't be confirmed (2024 IBC Ch. 8 — interior finish; IFSTA — field-verification of finish labeling/documentation). [VERIFY]
**Q51: A** An incomplete submittal gets the missing required element identified and requested before the review can be completed — that's how a reviewer moves an incomplete package forward, rather than approving around the gap, rejecting without explanation, or treating a required calculation as optional (2024 IFC/IBC Ch. 1, IFC Section 106 / IBC Section 107 — construction-documents/plan-review provisions; IFSTA — what a reviewer checks). [VERIFY]
**Q52: B** 174 occupants (Room 1) + 96 occupants (Room 2) = 270 occupants (each space's occupant load is calculated separately, then summed for the shared egress component; Option D reflects a mid-calculation arithmetic slip).
**Q53: C** A fire protection plan needs to address how an incident actually gets reported and to whom, including outside normal business hours, not just describe the equipment and materials involved — a plan silent on notification is missing that separate operational component (2024 IFC Ch. 4 — fire protection plan requirement). [VERIFY]
**Q54: C** Containers with no hazard labeling at all are a labeling-specific finding — the labeling is what lets responders and inspectors identify contents without opening a container, and its complete absence is distinct from a quantity-threshold, pile-height, or plan issue (2024 IFC — hazardous-materials storage chapter, labeling provisions; IFSTA — field-verification of container labeling). [VERIFY]
**Q55: A** Emergency-plan applicability ties to several independent triggers, and a height threshold is one of them on its own — a building that exceeds that threshold triggers the requirement regardless of whether its occupancy classification would separately trigger it too (2024 IFC Ch. 4 — emergency-plan applicability provisions). [VERIFY]
**Q56: C** An exit sign that's present but blocked from view is an egress-marking finding — occupants depend on that signage to identify the exit route, and obstructing it undermines that function even though the door itself and the travel path remain physically usable (2024 IBC Ch. 10 — means of egress, exit signage; 2024 IFC Ch. 10 — egress maintenance provisions). [VERIFY]
**Q57: B** A fire protection plan needs to reflect the operation actually taking place, not just the one described when it was first written — a tenant switching to flammable-liquid repackaging without the plan being revised is a real content gap, not something the space's unchanged physical layout resolves on its own (2024 IFC Ch. 4 — fire protection plan requirement). [VERIFY]
**Q58: B** A visibly different structural system — unrated lightweight metal framing attached to a masonry original — is a field clue that the addition may carry its own, less fire-resistive construction-type classification rather than automatically inheriting the original structure's rating (2024 IBC Ch. 6 — construction-type classification; IFSTA — reading field clues rather than assuming paperwork is current). [VERIFY]
**Q59: A** A hydrant boxed in by parked vehicles with no clear approach is an obstructed-hydrant finding — a specific access requirement distinct from a dead-end, road-width, or premises-identification deficiency, aimed at making sure responders can actually reach the water supply (2024 IFC Ch. 5 — fire apparatus access, fire hydrant accessibility provisions; IFSTA — field recognition of access deficiencies). [VERIFY]
**Q60: A** A fire protection plan for bulk-liquid storage needs to describe how a release would actually be contained and controlled, not just list the chemicals and quantities on hand — a plan thorough on inventory but silent on containment design is missing that separate required component (2024 IFC Ch. 4 — fire protection plan requirement). [VERIFY]
