<!-- drafting-notes
Ch 5 "Domain 03 — Occupancies" — CodePass Book 1 (ICC Fire Inspector I, Exam 66, 2024
edition), Task 7. Covers all three of Domain 03's sub-topics per EXAM66-BOK-2024.txt
Section 3: 0301 Occupancy Classification (5%), 0302 Number of Occupants (5%, includes
occupant-load CALCULATION), 0303 Inspection for Occupancy Group (7%) — the full 17% of
the exam this domain represents.

COPYRIGHT: no IFC/IBC/IFSTA text, table, or figure reproduced anywhere in this file.
Occupancy group letters (A/B/E/F/H/I/M/R/S/U) are treated the same way Chapter 3 treated
construction-type numbers (Type I-V) — bare classification labels with original one-line
functional descriptions, not reproduced code text, consistent with established practice
in this book. Occupant-load CALCULATION method (divide floor area by a factor, round up)
is taught as an original-words explanation of a general idea/formula, never citing a real
code occupant-load-factor table value — every one of the 28 calculation items in this
file (25 in the drill bank + 3 in the teaching section's worked concept) states its own
INVENTED per-person area factor directly in the stem, so the math is fully self-contained
and never implies a real published number. No "shall be" / "shall not" / "is permitted
to" or other reproduced code phrasing anywhere below (manual red-flag scan; no local
2024 IFC/IBC/IFSTA corpus available for an automated 5-/6-gram diff, consistent with how
Chapters 3-4 were handled). Location claims (which 2024 IFC/IBC chapter a concept lives
in) are bare chapter-level descriptions only, [VERIFY]-tagged throughout.

MCQ bank: 95 items, weighted per the task brief toward 0303 (7% of the exam) and split
across 0301/0302 — 0301 Occupancy Classification 28, 0302 Number of Occupants 28 (3
conceptual + 25 CALCULATION items using the AREA ÷ FACTOR = RAW → ROUNDED occupants
format), 0303 Inspection for Occupancy Group 39 (28+28+39 = 95). Every calculation item's
arithmetic was generated and independently verified by script (area/factor pairs chosen
so roughly half produce a fractional raw quotient, exercising the round-up rule; distractor
values include the floor/truncated result, a round-to-nearest result, and a wrong-factor
result, so each item tests the specific rounding-up rule rather than mere division).
[VERIFY] sits only on each keyed answer's rationale line, never on a distractor line, per
CONVENTIONS [VERIFY] discipline rule 2. Answer-letter sequence was generated and validated
BEFORE drafting (constrained backtracking generator, seed 42, same generator/config
pattern as Chapters 3-4) for a near-even split across the full 95-item file, no
same-letter run longer than 2, and no repeated 4-question letter window anywhere in the
file; content was then written to fit the pre-set key position per question. All four
options in every item are formatted as a single parallel-structure clause per item (group-
classification items use one shared "Group X, applied to ... uses" template across all
four options; calculation items use a plain "N occupants" template across all four
options); "why the distractors are wrong" lives only in the answer-key rationale line, not
baked into option formatting. Comment stripped at build.
-->

\newpage

# Chapter 5 · Domain 03 — Occupancies

Domain 03 is worth 17% of Exam 66, split across three sub-topics that build on each other in a strict logical order. First you classify what a building legally *is* (Occupancy Classification). Then you count how many people it may legally hold (Number of Occupants) — a calculation skill, not a lookup skill, and the one place in this book where you'll show your work. Finally you inspect that occupancy against its own specific fire-safety expectations (Inspection for Occupancy Group) — confirming the classification on file still matches the building in front of you today. Inspection for Occupancy Group carries the heaviest weight of the three (7% of the whole exam), because a stale or wrong classification quietly invalidates every other fire-safety judgment made about that building. Read this chapter as one continuous skill: classify, count, then verify — in that order, every time.

## 5.1 Occupancy Classification (0301)

**what it is.** The system that sorts a building or space into a group based on what it's actually used for and the fire and life-safety risk that use presents — assembly, business, educational, factory/industrial, hazardous, institutional, mercantile, residential, storage, and utility/miscellaneous uses each sit under their own group letter, because a nightclub, a warehouse, and an apartment building don't share the same risk profile even if they're built from identical materials. When a single building or floor combines more than one of these uses, the classification approach also has to account for whether the uses are physically divided by a rated separation (each portion can generally be evaluated under its own use's requirements) or share undivided space (the whole area is generally evaluated under the combined, more restrictive requirements of the uses present). A small, genuinely incidental space that supports a building's primary use — a break room behind a retail floor, a supply closet behind a classroom — is generally folded into the primary classification rather than classified on its own, but only as long as it stays incidental and limited in extent; a secondary activity that grows into a regular, independent operation stops qualifying as merely incidental.

**where it lives.** The classification framework — the group letters, their functional scope, and how mixed-occupancy buildings are evaluated — sits in the classification chapter of the 2024 IBC [VERIFY]. IFSTA supplies the field-verification mindset: reading a building's actual, current activity rather than assuming a classification fixed at some earlier point in time remains accurate forever [VERIFY].

**on the test.** Expect two question patterns: a described use asking which group fits it, and a described building condition (mixed uses, a use that's changed over time, a secondary activity that's outgrown "incidental") asking how the classification approach should respond. The second pattern is the harder one — it tests judgment about *when* to reconsider a classification, not just definitions.

**memory hook.** **Classification asks one question, always: what is this building actually being used for, right now?**

## 5.2 Number of Occupants (0302)

**what it is.** Occupant load is the maximum number of people a space is planned for from a life-safety standpoint — and it's calculated, not estimated. The method has two steps. First, divide the space's floor area by an occupant-load factor: a number expressing how much floor area one occupant is assumed to need for that specific use (a densely packed assembly floor needs far less area per person than a warehouse aisle). Second, if that division produces a fraction of a person, round UP to the next whole person, every time, no matter how small the fraction — a partial person on paper still represents a real person the space has to accommodate for egress planning, so rounding down would understate the space's true load. Two related ideas matter for reading a floor plan correctly: the difference between gross floor area (the full area measured to the inside face of exterior walls, including columns and non-fixed partitions) and net floor area (the actually-occupied portion, often excluding fixed features and support spaces) — using the wrong one for a given calculation changes the result even with an identical factor — and how to handle a floor that mixes uses: calculate each distinct-use area separately with its own applicable factor, then add the individual results together for a total, rather than applying one blended factor across dissimilar uses.

**where it lives.** The occupant-load calculation method and its factor tables sit in the 2024 IBC's occupant-load provisions [VERIFY]. This book never states a real occupant-load-factor table value as fact — every calculation example and drill item below invents and states its own factor directly in the stem, so you can check the math without needing the actual code table open.

**on the test.** Expect a stated floor area and a stated (invented) factor, and a straightforward division-and-round-up calculation — the trap is rounding down, rounding to the nearest whole number instead of always up, or applying the wrong area figure (gross vs. net) to the calculation. Worked example: a room with a floor area of 1,800 sq ft and an invented factor of 15 sq ft per person works out to 1,800 ÷ 15 = 120 → 120 occupants (no rounding needed, since the division comes out even); a room with a floor area of 900 sq ft and an invented factor of 7 sq ft per person works out to 900 ÷ 7 = 128.57 → 129 occupants (rounded up from a fractional result).

**memory hook.** **Divide, then always round toward more people, never fewer.**

## 5.3 Inspection for Occupancy Group (0303)

**what it is.** The field-verification skill that closes the loop on the first two sub-topics — confirming that a building's actual, current activity still matches the occupancy group(s) on record, and that the specific fire-safety expectations tied to that classification are actually being met, not just documented. This sub-topic is where an inspector catches the things a paper file alone can't show: a tenant space quietly operating under a different use than its permit reflects, a posted occupant-load figure that no longer matches the room's current furniture layout or a headcount that exceeds it, a mixed-use space whose uses have grown together without the separation their combination now calls for, or a classified space whose stored materials or process activity have crept past what its classification was originally based on. In every one of these patterns, the inspector's job is the same: recognize that the record and the field condition have diverged, and treat that divergence as something to verify and resolve — never something to assume away because "the paperwork already says it's fine."

**where it lives.** This sub-topic draws on the 2024 IBC's classification chapter for what a given group's fire-safety expectations are [VERIFY], combined with the 2024 IFC's existing-building and change-of-use provisions for how an already-occupied building's actual use is verified against its record over time [VERIFY]. IFSTA supplies the field-verification technique — recognizing a change in use, a stale posted figure, an unaddressed mix of uses, or a hazard level that's outgrown its classification [VERIFY].

**on the test.** Expect the largest concentration of scenario questions in this domain — a described field condition (a new activity, a missing or outdated sign, an undivided mixed use, a growing hazard) that has drifted from what's on record, asking what that condition represents or what the correct next step is. The correct answer almost always treats the drift as something to verify and formally address, never as something automatically covered by an existing record.

**memory hook.** **The classification on file is a snapshot — inspection confirms today's picture still matches it.**

\newpage

## 5.4 Domain 03 Drill Bank

The 95 questions below cover all three Domain 03 sub-topics — Occupancy Classification, Number of Occupants (including 25 occupant-load calculation items), and Inspection for Occupancy Group — weighted toward Inspection for Occupancy Group the same way the real exam weights it. For every calculation item, do the division yourself before looking at the options; the answer key shows the full worked arithmetic in the form AREA ÷ FACTOR = RAW → ROUNDED occupants so you can check your own work line by line. Every non-calculation rationale in the answer key gives you a lookup path, never a copied answer.

#### Occupancy Classification (0301)

**Q1.** Meridian Conference Center's largest room is used exclusively for civic banquets, community meetings, and similar gatherings where people assemble for a shared social purpose. Which occupancy group classification best fits this use?

A. Group B, applied to business and professional office or service uses.
B. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
C. Group M, applied to mercantile uses involving the display and sale of goods.
D. Group S, applied to storage uses for goods, materials, or vehicles.

**Q2.** Cedar Grove Medical Office provides only routine outpatient visits during business hours, with no overnight stays and no procedures requiring on-site recovery. Which occupancy group classification best fits this use?

A. Group I, applied to institutional uses involving supervised or restrained care.
B. Group B, applied to business and professional office or service uses.
C. Group M, applied to mercantile uses involving the display and sale of goods.
D. Group F, applied to factory and industrial uses involving fabrication or processing.

**Q3.** Redstone Manufacturing's floor is dedicated entirely to assembling furniture components from raw material through a series of fabrication stations. Which occupancy group classification best fits this use?

A. Group S, applied to storage uses for goods, materials, or vehicles.
B. Group B, applied to business and professional office or service uses.
C. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
D. Group F, applied to factory and industrial uses involving fabrication or processing.

**Q4.** Union Station Retail Plaza's anchor tenant operates a clothing store where customers browse racks and purchase items at a checkout counter. Which occupancy group classification best fits this use?

A. Group B, applied to business and professional office or service uses.
B. Group M, applied to mercantile uses involving the display and sale of goods.
C. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
D. Group S, applied to storage uses for goods, materials, or vehicles.

**Q5.** Briarwood Apartments consists entirely of individual dwelling units where tenants live and sleep on a permanent basis. Which occupancy group classification best fits this use?

A. Group I, applied to institutional uses involving supervised or restrained care.
B. Group B, applied to business and professional office or service uses.
C. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
D. Group R, applied to residential uses where people sleep on a regular basis.

**Q6.** Sterling Hazmat Depot stores bulk quantities of a reactive chemical well beyond the amount that keeps a use classified as ordinary storage. Which occupancy group classification best fits this use?

A. Group S, applied to storage uses for goods, materials, or vehicles.
B. Group F, applied to factory and industrial uses involving fabrication or processing.
C. Group H, applied to hazardous uses involving materials that pose an elevated fire or reactivity risk.
D. Group U, applied to utility and miscellaneous uses accessory to a primary building function.

**Q7.** Ridgemont Charter Academy's wing consists entirely of classrooms where school-age children receive daily instruction under staff supervision. Which occupancy group classification best fits this use?

A. Group I, applied to institutional uses involving supervised or restrained care.
B. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
C. Group B, applied to business and professional office or service uses.
D. Group E, applied to educational uses that provide school-age instruction and supervision.

**Q8.** Willowbrook Assisted Living houses residents in a locked memory-care unit who require continuous staff supervision and are not free to leave unassisted. Which occupancy group classification best fits this use?

A. Group R, applied to residential uses where people sleep on a regular basis.
B. Group B, applied to business and professional office or service uses.
C. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
D. Group I, applied to institutional uses involving supervised or restrained care.

**Q9.** Underhill Self-Storage consists entirely of individually leased units where tenants keep personal belongings, with no retail activity anywhere on-site. Which occupancy group classification best fits this use?

A. Group S, applied to storage uses for goods, materials, or vehicles.
B. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
C. Group M, applied to mercantile uses involving the display and sale of goods.
D. Group F, applied to factory and industrial uses involving fabrication or processing.

**Q10.** Zephyr Wind Turbine Depot's small equipment building holds unoccupied electrical switchgear that supports the site's turbines, with no regular staff presence inside. Which occupancy group classification best fits this use?

A. Group S, applied to storage uses for goods, materials, or vehicles.
B. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
C. Group F, applied to factory and industrial uses involving fabrication or processing.
D. Group H, applied to hazardous uses involving materials that pose an elevated fire or reactivity risk.

**Q11.** Oakdale Community Theater's main house is used for ticketed live performances where the public gathers to watch on a stage below. Which occupancy group classification best fits this use?

A. Group E, applied to educational uses that provide school-age instruction and supervision.
B. Group M, applied to mercantile uses involving the display and sale of goods.
C. Group B, applied to business and professional office or service uses.
D. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.

**Q12.** Falcon Crest Office Park's tenant suite is used entirely for insurance-agency office work, with desks, private offices, and a small reception area. Which occupancy group classification best fits this use?

A. Group M, applied to mercantile uses involving the display and sale of goods.
B. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
C. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
D. Group B, applied to business and professional office or service uses.

**Q13.** Ironside Machine Shop's floor is used entirely for metal fabrication — cutting, welding, and machining raw stock into finished parts. Which occupancy group classification best fits this use?

A. Group H, applied to hazardous uses involving materials that pose an elevated fire or reactivity risk.
B. Group S, applied to storage uses for goods, materials, or vehicles.
C. Group F, applied to factory and industrial uses involving fabrication or processing.
D. Group U, applied to utility and miscellaneous uses accessory to a primary building function.

**Q14.** Northgate Auto Dealership's showroom displays new vehicles for customers to browse and purchase from sales staff on the floor. Which occupancy group classification best fits this use?

A. Group S, applied to storage uses for goods, materials, or vehicles.
B. Group B, applied to business and professional office or service uses.
C. Group F, applied to factory and industrial uses involving fabrication or processing.
D. Group M, applied to mercantile uses involving the display and sale of goods.

**Q15.** Maplewood Senior Living's independent-living wing consists of self-contained apartments for seniors who require no staff assistance and come and go freely. Which occupancy group classification best fits this use?

A. Group R, applied to residential uses where people sleep on a regular basis.
B. Group I, applied to institutional uses involving supervised or restrained care.
C. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
D. Group U, applied to utility and miscellaneous uses accessory to a primary building function.

**Q16.** Quarryview Concrete Plant stores a highly reactive process additive in a quantity well beyond what keeps that portion of the plant classified as ordinary industrial use. Which occupancy group classification best fits this use?

A. Group H, applied to hazardous uses involving materials that pose an elevated fire or reactivity risk.
B. Group F, applied to factory and industrial uses involving fabrication or processing.
C. Group S, applied to storage uses for goods, materials, or vehicles.
D. Group U, applied to utility and miscellaneous uses accessory to a primary building function.

**Q17.** Chestnut Ridge Preschool's building is used entirely for daily instruction and supervised play for children below elementary age. Which occupancy group classification best fits this use?

A. Group I, applied to institutional uses involving supervised or restrained care.
B. Group R, applied to residential uses where people sleep on a regular basis.
C. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.
D. Group E, applied to educational uses that provide school-age instruction and supervision.

**Q18.** Ashford Rehabilitation Center's secured unit houses patients under continuous clinical supervision who cannot leave the floor without staff escort. Which occupancy group classification best fits this use?

A. Group R, applied to residential uses where people sleep on a regular basis.
B. Group B, applied to business and professional office or service uses.
C. Group I, applied to institutional uses involving supervised or restrained care.
D. Group E, applied to educational uses that provide school-age instruction and supervision.

**Q19.** Deerfield Grain Elevator's silo complex is used entirely for bulk grain storage, with no retail, office, or production activity anywhere on-site. Which occupancy group classification best fits this use?

A. Group S, applied to storage uses for goods, materials, or vehicles.
B. Group F, applied to factory and industrial uses involving fabrication or processing.
C. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
D. Group H, applied to hazardous uses involving materials that pose an elevated fire or reactivity risk.

**Q20.** Pinnacle Rock Climbing Gym's main floor is used for recreational climbing where members and drop-in visitors gather throughout the day. Which occupancy group classification best fits this use?

A. Group B, applied to business and professional office or service uses.
B. Group U, applied to utility and miscellaneous uses accessory to a primary building function.
C. Group E, applied to educational uses that provide school-age instruction and supervision.
D. Group A, applied to assembly uses where people gather for civic, social, recreational, or worship purposes.

**Q21.** Kingsley Event Hall's banquet room and its attached business office share one continuous, undivided space with no fire-rated barrier between them, and both areas operate at the same time. How should this mixed-use space generally be treated for classification purposes?

A. As two separately classified spaces, each regulated solely under its own use's requirements, regardless of the lack of separation.
B. As a single space regulated under the combined, more restrictive requirements of the uses present, since no separation divides them.
C. As whichever single use occupies the larger share of the floor area, with the smaller use disregarded as immaterial, regardless of how the space is otherwise used day to day.
D. As an accessory space automatically absorbed into the office's classification, regardless of the banquet room's size or function.

**Q22.** Palisade Tech Campus's manufacturing floor and its administrative office wing are divided by a fire-rated barrier built to the rating each use's classification calls for. How should this mixed-use building generally be treated for classification purposes?

A. The entire building must still be regulated under the single more restrictive combined use, regardless of the rated separation present.
B. Each portion can generally be regulated under its own applicable occupancy requirements, since the rated separation divides them.
C. The rated separation matters strictly for construction-type purposes and has no bearing on occupancy classification.
D. The larger of the two portions alone determines the classification that applies to the whole building.

**Q23.** Thornfield Antique Mall consists almost entirely of dealer booths for browsing and selling collectibles, with one small back corner used only for staff breaks and supply storage that supports running the booths. How is that small back-corner space generally treated for classification purposes?

A. As a separately classified storage use requiring its own independent occupancy designation, regardless of its size.
B. As a separately classified business use requiring its own independent occupancy designation, regardless of its size.
C. As an accessory space folded into the mall's primary classification, since it's incidental to and limited in extent compared to the main use.
D. As irrelevant to classification altogether, since employee-restricted spaces typically fall outside a classification review in the situations an inspector would routinely encounter.

**Q24.** Hillcrest Funeral Home's chapel space, historically used and classified for public memorial gatherings, has since been fully renovated and is now used exclusively as climate-controlled document storage. What's the correct approach to its classification?

A. Re-evaluate the space's classification against its current actual use rather than assuming the historical designation still applies.
B. Assume the original assembly classification remains accurate indefinitely, since the space was built for that purpose.
C. Treat the renovation as irrelevant to classification unless the exterior of the building also changed.
D. Wait for a complaint to arrive before considering whether the classification still matches the current use.

**Q25.** Beacon Hill Firehouse Museum operates today purely as a public historical exhibit space with self-guided tours, though the building originally housed active fire apparatus decades ago. What determines its current classification?

A. The building's original historical purpose, since that use established the classification permanently.
B. The building's current actual use as a public exhibit space, not its original historical purpose.
C. Whichever classification requires the least amount of ongoing inspection, since the building is a museum.
D. The classification is fixed at construction and cannot be revisited once a certificate of occupancy has issued.

**Q26.** Overlook Winery's working fermentation and process area, which involves ongoing production activity, is directly adjoined without separation to its public tasting room. What does this combination call for?

A. Treating the production area automatically as incidental accessory space, regardless of how central it is to the operation.
B. Ignoring the production area for classification purposes as long as visitors aren't allowed to enter it directly without regard to the property's overall history.
C. Considering whether the production area is a distinct use needing its own classification, since it's a regular functional part of the operation rather than merely incidental.
D. Classifying the entire building solely on the tasting room's use, since that's the sole publicly accessible portion.

**Q27.** Crestview Skating Rink hosts paid public skating with general admission for most of the year, with a local school occasionally using the space for a single gym class session a few times a season. What determines its classification?

A. The school's occasional use, since any instructional activity automatically governs classification whenever it occurs.
B. Whichever use generates less revenue for the facility, since that use is considered the accessory one.
C. The rink's primary, ongoing public-skating use, not the infrequent alternate use by the school group.
D. Both uses simultaneously and permanently, regardless of how infrequently one of them actually occurs.

**Q28.** Hawthorne Bank Branch's teller lobby now also hosts a fully staffed walk-in kiosk that sells notary and financial-document services as a regular, ongoing operation rather than an occasional courtesy counter. What does this growth in the kiosk's role call for?

A. No reconsideration needed, since any activity located inside a bank lobby is automatically accessory to the bank's use.
B. Reclassifying the entire branch as a storage use, since documents are involved in both operations under most circumstances an inspector would encounter.
C. Ignoring the kiosk's growth altogether as long as it remains physically located within the original lobby footprint.
D. Reconsidering whether the kiosk activity is still properly treated as incidental, since a regular ongoing operation is less likely to qualify as accessory space.

#### Number of Occupants (0302)

**Q29.** Two inspectors independently calculate the occupant load for the exact same retail sales floor, using the exact same occupant-load factor, but arrive at two different results. What's the most likely explanation?

A. One of them used a factor expressed in square feet and the other used a factor expressed in square meters.
B. Occupant-load calculations are inherently approximate and are expected to vary between different inspectors.
C. One of them rounded the result down instead of up, which fully explains any possible difference.
D. They measured two different floor-area figures for the room — one used gross area, the other used net area.

**Q30.** A single open floor combines a small assembly seating nook with a larger general office area, and each portion calls for a different occupant-load factor suited to its own use. What's the sound method for finding the floor's total occupant load?

A. Apply a single blended factor, averaged between the two uses, across the entire floor at once.
B. Apply the larger area's factor across the entire floor by default, since it covers most of the square footage.
C. Calculate each portion's occupant load separately with its own applicable factor, then add the individual results together.
D. Apply the smaller area's factor across the entire floor by default, since assembly uses are treated as the most restrictive.

**Q31.** A small meeting room's occupant-load calculation produces a raw quotient of 24.1 — noticeably closer to 24 than to 25. What's the sound occupant load to use for that room, and why?

A. 24 occupants, because any fraction below 0.5 is simply dropped from the calculation once the underlying condition is confirmed.
B. 24.1 occupants, because occupant load is reported as a precise decimal rather than a whole number.
C. 25 occupants, because any fractional result rounds up to the next whole person regardless of how small the fraction is.
D. 24 occupants, because the result should round to whichever whole number it's numerically closest to.

**Q32.** Juniper Creek RV Resort's clubhouse common room has a floor area of 1,800 sq ft. Using this book's invented occupant-load factor of 15 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 121 occupants.
B. 118 occupants.
C. 90 occupants.
D. 120 occupants.

**Q33.** Timberline Ski Lodge's main lodge dining hall has a floor area of 4,500 sq ft. Using this book's invented occupant-load factor of 15 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 301 occupants.
B. 298 occupants.
C. 300 occupants.
D. 225 occupants.

**Q34.** Adobe Ridge Community Church's sanctuary and worship hall has a floor area of 12,000 sq ft. Using this book's invented occupant-load factor of 50 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 240 occupants.
B. 200 occupants.
C. 241 occupants.
D. 238 occupants.

**Q35.** Juniper Hollow Animal Shelter's public adoption lobby has a floor area of 3,200 sq ft. Using this book's invented occupant-load factor of 20 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 160 occupants.
B. 158 occupants.
C. 128 occupants.
D. 161 occupants.

**Q36.** Silver Creek Brewery's taproom seating nook has a floor area of 900 sq ft. Using this book's invented occupant-load factor of 7 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 128 occupants.
B. 130 occupants.
C. 129 occupants.
D. 75 occupants.

**Q37.** Driftwood Marina Store's retail sales floor has a floor area of 2,750 sq ft. Using this book's invented occupant-load factor of 25 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 108 occupants.
B. 110 occupants.
C. 111 occupants.
D. 92 occupants.

**Q38.** Copperfield Textile Warehouse's bulk storage area has a floor area of 18,000 sq ft. Using this book's invented occupant-load factor of 100 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 181 occupants.
B. 180 occupants.
C. 178 occupants.
D. 164 occupants.

**Q39.** Marlow Street Laundromat's self-service floor has a floor area of 640 sq ft. Using this book's invented occupant-load factor of 6 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 59 occupants.
B. 106 occupants.
C. 105 occupants.
D. 107 occupants.

**Q40.** Wrenfield Office Park's open-plan office suite has a floor area of 5,400 sq ft. Using this book's invented occupant-load factor of 30 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 180 occupants.
B. 181 occupants.
C. 178 occupants.
D. 155 occupants.

**Q41.** Estuary Seafood Market's retail sales floor has a floor area of 1,250 sq ft. Using this book's invented occupant-load factor of 11 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 114 occupants.
B. 112 occupants.
C. 115 occupants.
D. 113 occupants.

**Q42.** Stonebridge Surgical Center's outpatient waiting area has a floor area of 8,800 sq ft. Using this book's invented occupant-load factor of 40 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 196 occupants.
B. 221 occupants.
C. 220 occupants.
D. 218 occupants.

**Q43.** Norwood Cinema Six's smallest screening room has a floor area of 375 sq ft. Using this book's invented occupant-load factor of 4 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 94 occupants.
B. 92 occupants.
C. 93 occupants.
D. 42 occupants.

**Q44.** Union Station Retail Plaza's anchor department store floor has a floor area of 22,000 sq ft. Using this book's invented occupant-load factor of 150 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 147 occupants.
B. 145 occupants.
C. 148 occupants.
D. 146 occupants.

**Q45.** Vantage Point Observation Tower's observation deck floor has a floor area of 1,600 sq ft. Using this book's invented occupant-load factor of 13 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 89 occupants.
B. 122 occupants.
C. 123 occupants.
D. 124 occupants.

**Q46.** Hawthorne Bank Branch's lobby floor has a floor area of 960 sq ft. Using this book's invented occupant-load factor of 8 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 120 occupants.
B. 118 occupants.
C. 74 occupants.
D. 121 occupants.

**Q47.** Falcon Crest Office Park's training room has a floor area of 3,900 sq ft. Using this book's invented occupant-load factor of 18 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 216 occupants.
B. 170 occupants.
C. 218 occupants.
D. 217 occupants.

**Q48.** Westfield Farmers Market Hall's indoor vendor hall has a floor area of 14,500 sq ft. Using this book's invented occupant-load factor of 75 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 193 occupants.
B. 192 occupants.
C. 194 occupants.
D. 171 occupants.

**Q49.** Crestview Skating Rink's spectator seating area has a floor area of 2,100 sq ft. Using this book's invented occupant-load factor of 17 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 96 occupants.
B. 122 occupants.
C. 124 occupants.
D. 123 occupants.

**Q50.** Overlook Winery's private tasting alcove has a floor area of 760 sq ft. Using this book's invented occupant-load factor of 9 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 85 occupants.
B. 84 occupants.
C. 86 occupants.
D. 83 occupants.

**Q51.** Kettleman Business Center's conference and training room has a floor area of 6,300 sq ft. Using this book's invented occupant-load factor of 35 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 180 occupants.
B. 158 occupants.
C. 178 occupants.
D. 181 occupants.

**Q52.** Glenridge Print Shop's production floor has a floor area of 1,980 sq ft. Using this book's invented occupant-load factor of 22 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 88 occupants.
B. 90 occupants.
C. 91 occupants.
D. 74 occupants.

**Q53.** Palisade Tech Campus's cafeteria dining area has a floor area of 5,000 sq ft. Using this book's invented occupant-load factor of 28 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 179 occupants.
B. 177 occupants.
C. 152 occupants.
D. 178 occupants.

**Q54.** Foxhollow Veterinary Clinic's small exam room wing has a floor area of 450 sq ft. Using this book's invented occupant-load factor of 5 sq ft per person for that room's use, what is the room's calculated occupant load?

A. 88 occupants.
B. 90 occupants.
C. 45 occupants.
D. 91 occupants.

**Q55.** Ironwood Distribution Center's warehouse pick area has a floor area of 9,600 sq ft. Using this book's invented occupant-load factor of 45 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 214 occupants.
B. 192 occupants.
C. 213 occupants.
D. 212 occupants.

**Q56.** Lonestar Trucking Terminal's dispatch floor has a floor area of 17,250 sq ft. Using this book's invented occupant-load factor of 90 sq ft per person for that area's use, what is the area's calculated occupant load?

A. 173 occupants.
B. 190 occupants.
C. 193 occupants.
D. 192 occupants.

#### Inspection for Occupancy Group (0303)

**Q57.** A leased unit inside Redcliff Processing Plant, permitted and classified for warehouse storage use, is now observed operating as a full-service restaurant with a working kitchen and dine-in seating, with no updated classification on file. What does this represent?

A. The change is acceptable without any further review, since the building's overall address and ownership haven't changed.
B. The tenant's actual use has shifted to a different occupancy group than what's on record, and needs a documented re-evaluation before it continues unaddressed.
C. The change is a matter for a separate mechanical inspection of the new equipment, not a classification review.
D. The change is a construction-type issue rather than an occupancy-classification issue.

**Q58.** A storage bay at Northpoint Distribution Hub, classified and permitted strictly for palletized goods storage, now regularly hosts a public indoor trampoline and recreation business with paying customers. What does this represent?

A. The change is irrelevant as long as the trampoline equipment itself carries a valid manufacturer warranty.
B. The change needs review as a food-code matter if the recreation business also serves food on-site, not as an occupancy-classification issue.
C. A storage-classified space now hosting a public recreation business represents an unaddressed shift to an assembly-type use.
D. The change is acceptable automatically, since recreation activities are inherently lower-risk than storage.

**Q59.** A portion of Brookhaven Manufacturing's factory floor, classified for industrial fabrication use, has been informally converted into a licensed daycare serving employees' children during shifts, without any change reflected on the permit record. What does this represent?

A. The daycare use is acceptable without review since it serves solely the facility's own employees.
B. The daycare use becomes relevant primarily if it operates more than a set number of hours per week, once the underlying condition is confirmed.
C. The daycare use is a fire-protection-system issue rather than an occupancy-classification issue.
D. An unrecorded conversion to a daycare use inside an industrial-classified space needs to be verified and formally addressed.

**Q60.** An accessory office suite at Thornbury Meatpacking Plant has quietly expanded into a full walk-in retail counter selling packaged product directly to the public, well beyond what the office space was originally classified to support. What does this represent?

A. An accessory office space that has grown into a standalone public retail operation calls for reconsidering its classification.
B. The expansion is acceptable automatically, since the retail counter is physically located inside the original office footprint.
C. The expansion is a concern here mainly if the retail counter generates more revenue than the meatpacking operation itself.
D. The expansion is an egress-capacity issue rather than an occupancy-classification issue.

**Q61.** A section of Cascade Freight Warehouse, permitted as storage, is now used as a working auto-repair shop with lifts, welding, and customer drop-off, with no updated permitting on file. What does this represent?

A. The shift becomes a concern chiefly if the repair shop also stores flammable liquids on-site, a baseline assumption for a space configured this way.
B. The shift is acceptable as long as the repair work is performed by the property owner personally.
C. A storage-classified space now operating as an auto-repair shop represents an unaddressed shift to a different, higher-hazard use.
D. The shift is a plan-review issue that closed once the original building permit was finaled.

**Q62.** A modular trailer at Elk Run Construction Yard, originally permitted as a temporary field office, has been in continuous use for over a year as employee sleeping quarters during extended assignments. What does this represent?

A. The change is acceptable without review as long as the trailer remains classified as temporary on paper.
B. A temporary office trailer now used for overnight sleeping represents a shift toward a residential-type use that needs review.
C. The change becomes a concern strictly once the trailer has been on-site for a specific number of years.
D. The change is a fire-flow issue rather than an occupancy-classification issue under the department's standard review approach.

**Q63.** The clubhouse at Cottonwood RV Park, permitted for small resident gatherings, now regularly hosts large public wedding receptions with outside caterers and paid tickets, drawing crowds well beyond its original intended use. What does this represent?

A. The shift is acceptable automatically, since weddings are considered social gatherings similar to resident events.
B. The shift becomes a concern chiefly if alcohol is served at the events, absent some other condition that would change the analysis.
C. A clubhouse now regularly hosting large public events represents a shift in use and occupant character that needs review.
D. The shift is a parking-capacity issue rather than an occupancy-classification issue.

**Q64.** A wing at Pinecrest Rehabilitation Center originally classified for ambulatory outpatient therapy has begun housing several non-ambulatory residents overnight who require staff assistance to evacuate. What does this represent?

A. The shift is acceptable without review as long as staff are present on-site around the clock.
B. Housing non-ambulatory overnight residents in a space classified for ambulatory outpatient use represents a shift that needs review.
C. The shift becomes a concern mainly if the number of residents exceeds the wing's furniture capacity.
D. The shift is an emergency-lighting issue rather than an occupancy-classification issue.

**Q65.** A fenced storage yard at Ridgeway Auto Salvage, permitted for vehicle storage, now also operates as a public self-serve parts store with regular walk-in customers browsing among the stored vehicles. What does this represent?

A. The shift is acceptable automatically, since the vehicles being sold were already stored on the property.
B. The shift becomes a concern chiefly if the yard also begins selling new, rather than salvaged, parts, independent of any other detail noted during the visit.
C. A storage yard now regularly open to walk-in public customers represents a shift toward a mercantile-type use that needs review.
D. The shift is a hazardous-materials-storage issue rather than an occupancy-classification issue.

**Q66.** A production and bottling area at Boulder Ridge Brewery, originally classified strictly for industrial processing, has been opened to the public for regular guided walking tours with tasting stops throughout the working floor. What does this represent?

A. The shift is acceptable automatically, since the tours occur on the same property as the taproom, which is already open to the public.
B. The shift becomes a concern primarily if the tours are offered more than once a day.
C. The shift is a ventilation-system issue rather than an occupancy-classification issue.
D. Regularly opening an industrial processing floor to public tours represents a shift that needs review, since the occupant character has changed.

**Q67.** An administrative trailer at Cliffside Fuel Depot has begun hosting weekly public safety-training classes for outside community groups, drawing attendees unrelated to depot operations. What does this represent?

A. The shift is acceptable automatically, since the classes are about safety and therefore serve a beneficial purpose.
B. The shift becomes a concern mainly if attendance exceeds a certain number of people at any single class.
C. Regularly hosting outside public classes in a space classified for administrative use represents a shift that needs review.
D. The shift is a signage issue rather than an occupancy-classification issue under most circumstances an inspector would encounter.

**Q68.** A room at Aspen Grove Charter School originally classified and used only for equipment storage now serves as a regular after-hours instructional classroom for a community tutoring program. What does this represent?

A. The shift is acceptable automatically, since the room is located inside a building already classified for educational use.
B. A storage-classified room now regularly used as an instructional classroom represents a shift that needs review.
C. The shift becomes a concern chiefly if the tutoring program charges tuition.
D. The shift is a lighting-level issue rather than an occupancy-classification issue.

**Q69.** A back-of-house staging area at Sawmill Furniture Outlet, classified for accessory storage, now regularly hosts furnished-room showcase events open to the public with scheduled admission times. What does this represent?

A. The shift is acceptable automatically, since the furniture on display is the same inventory already stored there.
B. A storage-classified staging area now regularly opened to the public for scheduled events represents a shift that needs review.
C. The shift becomes a concern primarily if the events are held on weekends rather than weekdays, absent some other condition that would change the analysis.
D. The shift is a construction-type issue rather than an occupancy-classification issue.

**Q70.** An inspector at Riverside Nightclub counts patrons well above the number posted on the room's occupant-load sign near the main entrance. What does this represent?

A. The counted number of patrons exceeds the posted occupant load for that room.
B. The posted sign is merely advisory and doesn't reflect an actual limit once the venue is operating.
C. The count becomes a concern mainly if it also exceeds the fire alarm system's rated capacity.
D. The count is acceptable as long as additional staff are on duty that night.

**Q71.** Cliffside Banquet Hall's main room has no occupant-load sign posted anywhere, despite the space regularly hosting large gatherings. What does this represent?

A. A missing sign is acceptable as long as staff know the number from memory as a general matter of inspection practice.
B. A room that regularly hosts large gatherings is missing its required posted occupant-load figure.
C. A missing sign becomes a concern chiefly if the room also lacks an alternate means of egress.
D. A missing sign is a maintenance-schedule issue unrelated to occupancy verification.

**Q72.** An inspector finds an occupant-load sign posted in a conference room at Union Hill Chemical Supply, but the number on the sign reflects an outdated furniture layout that was removed and replaced with denser seating. What does this represent?

A. The posted figure remains valid indefinitely regardless of any furniture changes made afterward.
B. The posted occupant-load figure no longer reflects the room's current furniture layout and needs updating.
C. The posted figure needs updating mainly if the room's floor area itself physically changed, as a general matter of inspection practice.
D. The posted figure is a cosmetic detail with no bearing on the room's actual occupancy verification.

**Q73.** A training room at Granville Paper Mill has a posted occupant-load sign for its use as a classroom, but the room is now regularly set up and used for standing-room assemblies instead, a configuration the posted number was never calculated for. What does this represent?

A. The posted occupant-load figure doesn't reflect the room's current standing-room configuration and use.
B. The posted figure applies equally to any configuration the room might be arranged in.
C. The posted figure becomes a concern primarily if the room's exits were also physically relocated.
D. The posted figure is irrelevant once the initial sign was approved at installation.

**Q74.** An upper-level event space at Blackstone Parking Garage hosts a car-show reception well beyond the number posted on its occupant-load sign, based on the inspector's headcount at the door. What does this represent?

A. The event's headcount exceeds the room's posted occupant load.
B. The headcount becomes a concern chiefly if the event also runs past a certain time of night.
C. The headcount is acceptable since it's a one-time event rather than a recurring use.
D. The headcount is a parking-availability issue rather than an occupant-load issue.

**Q75.** An open house event at Copperfield Textile Warehouse draws far more visitors than the space's posted occupant-load sign allows, though the event organizer insists a headcount wasn't taken. What does this represent?

A. The absence of a headcount means no occupant-load issue can exist by definition as a baseline assumption for a space configured this way.
B. The absence of a headcount becomes a concern mainly if a complaint was filed about the event.
C. The absence of a headcount is acceptable as long as the sign itself remains posted and visible.
D. Without a headcount, whether the event exceeded the posted occupant load can't be confirmed either way, and needs to be established.

**Q76.** Trailhead Outfitters Store's seasonal sale event uses a posted occupant-load sign borrowed from a different room in the building, with a number that doesn't correspond to the sale floor's actual calculated load. What does this represent?

A. A borrowed sign is acceptable as long as some number is posted somewhere in the room.
B. A posted sign borrowed from a different room doesn't reflect the sale floor's own calculated occupant load.
C. A borrowed sign becomes a concern primarily if the two rooms are also different construction types.
D. A borrowed sign is a signage-color issue rather than an occupant-load issue under most circumstances an inspector would encounter.

**Q77.** Meadowbrook Storage Yard's small office trailer, used occasionally for community meetings, has never had an occupant-load figure calculated or posted for that use at all. What does this represent?

A. A space regularly used for gatherings but never assigned a calculated, posted occupant-load figure needs one established.
B. A calculation becomes necessary mainly once the trailer is used for meetings more than once a month.
C. A calculation is unnecessary as long as the trailer's exterior door remains unlocked during meetings.
D. A calculation is a permitting issue rather than an occupancy-inspection issue.

**Q78.** Harbor Point Hotel's ground floor combines guest-registration lobby space with an increasingly large, independently branded coffee shop open to walk-in public traffic unrelated to hotel guests, with no separation between the two areas. What does this represent?

A. The coffee shop is automatically accessory to the hotel's use regardless of how independent or public-facing it becomes.
B. The coffee shop becomes a classification concern chiefly if it operates under a different ownership entity.
C. An increasingly independent public business sharing undivided space with the lobby calls for reconsidering how the combined area is classified.
D. The coffee shop is a menu-labeling issue rather than an occupancy-classification issue.

**Q79.** Summit Ridge High School's gymnasium, connected without separation to the school's classroom wing, now regularly hosts large public sporting events with outside ticket sales on weeknights. What does this represent?

A. A gymnasium regularly hosting large public events without separation from the classroom wing calls for reconsidering the combined space's classification.
B. The events are automatically covered under the school's existing educational classification regardless of scale or public access.
C. The events become a classification concern mainly if admission is charged in cash rather than online.
D. The events are a scheduling issue for the school district rather than an occupancy-classification issue.

**Q80.** Cobalt Data Center's server floor, classified for a low-occupancy technical use, is directly connected without separation to a growing customer-facing showroom used to demonstrate equipment to visiting clients. What does this represent?

A. The showroom is automatically covered under the server floor's existing classification as long as it remains in the same building.
B. The showroom becomes a classification concern primarily once it exceeds the server floor in total square footage.
C. The showroom is a data-security issue rather than an occupancy-classification issue.
D. A growing public-facing showroom sharing undivided space with a low-occupancy technical floor calls for reconsidering the combined area's classification.

**Q81.** Maplewood Senior Living's independent-living apartment wing shares an undivided common corridor with a newly added memory-care unit housing residents who require staff-assisted evacuation. What does this represent?

A. The combination is automatically acceptable as long as both areas are within the same overall residential building.
B. The combination becomes a classification concern chiefly if the memory-care unit is on a different floor.
C. The combination is a staffing-ratio issue rather than an occupancy-classification issue.
D. Combining independent-living apartments with a staff-assisted memory-care unit in undivided shared space calls for reconsidering the classification approach.

**Q82.** Oakridge Recycling Center's small administrative office has grown to include a regularly staffed public drop-off payment counter serving walk-in customers throughout the day, in space originally treated as purely accessory to the sorting operation. What does this represent?

A. The counter is automatically accessory to the sorting operation regardless of how much public traffic it draws.
B. The counter becomes a classification concern mainly if it accepts cash rather than card payments.
C. A regularly staffed public payment counter growing out of an accessory office space calls for reconsidering whether it's still properly treated as incidental.
D. The counter is a customer-service-quality issue rather than an occupancy-classification issue based on how the department typically documents similar findings.

**Q83.** Longview Storage Facility's small on-site management office has expanded to include a public event-rental showroom that regularly hosts open houses for prospective renters, drawing crowds unrelated to routine storage-unit business. What does this represent?

A. The showroom is automatically accessory to the storage operation regardless of how large its public draw becomes.
B. A public event-rental showroom growing out of a small management office calls for reconsidering whether it's still properly treated as incidental.
C. The showroom becomes a classification concern primarily if the open houses serve refreshments.
D. The showroom is a leasing-contract issue rather than an occupancy-classification issue.

**Q84.** A storage room at Havenwood Chemical Plant, classified under its current occupancy group based on quantities present at the time of its last review, now holds significantly larger quantities of a reactive material than that classification anticipated. What does this represent?

A. The increase is acceptable automatically as long as the material itself hasn't changed since the last review.
B. The increase becomes a concern chiefly if the room's ventilation system was also modified, as a general matter of inspection practice.
C. A significant increase in the quantity of a reactive material held may exceed what the room's current classification anticipated, and needs to be re-evaluated.
D. The increase is a labeling issue rather than an occupancy-classification issue.

**Q85.** A process area at Sterling Hazmat Depot, classified under its current occupancy group, has added a new, more hazardous material to its operations that wasn't part of the inventory considered at the time of classification. What does this represent?

A. The addition is acceptable automatically as long as the overall stored quantity by weight stays the same.
B. The addition becomes a concern mainly if the new material is also flammable rather than merely reactive.
C. Adding a more hazardous material not considered at the time of classification needs to be checked against the current classification's basis.
D. The addition is a permit-fee issue rather than an occupancy-classification issue absent some other condition that would change the analysis.

**Q86.** Quarryview Concrete Plant's maintenance shop, classified as an ordinary industrial use, has begun performing on-site fueling of mobile equipment directly from a newly installed bulk fuel tank, an activity not present when the space was last classified. What does this represent?

A. The new fueling activity is acceptable automatically as long as it occurs outdoors adjacent to the shop.
B. Adding on-site bulk fueling from a new tank introduces a hazard not present at the time of the shop's classification, and needs review.
C. The new fueling activity becomes a concern primarily if the tank exceeds a certain physical height, independent of any other detail noted during the visit.
D. The new fueling activity is a stormwater-runoff issue rather than an occupancy-classification issue.

**Q87.** Ironside Machine Shop has begun a new process line involving open-flame torch cutting in an area that was classified as ordinary fabrication without that hazard present. What does this represent?

A. The new process is acceptable automatically as long as it's performed by an experienced operator.
B. The new process becomes a concern chiefly if it also requires new electrical wiring to be installed, based on how the department typically documents similar findings.
C. Introducing open-flame torch cutting into a space classified without that hazard present needs to be checked against the classification's basis.
D. The new process is a noise-complaint issue rather than an occupancy-classification issue.

**Q88.** A portion of Granite Peak Warehouse, classified for ordinary storage, has begun stacking a specific commodity to pile heights and configurations well beyond what the space's current classification basis accounted for. What does this represent?

A. Storing a commodity at pile heights beyond what the classification basis accounted for needs to be checked against the current classification.
B. The new storage configuration is acceptable automatically as long as the aisles remain the same width as before.
C. The new storage configuration becomes a concern mainly if the commodity itself is also flammable, as the inspector would normally treat a similar condition elsewhere.
D. The new storage configuration is a racking-structural issue rather than an occupancy-classification issue.

**Q89.** Redstone Manufacturing's paint-mixing room, classified based on the hazard level of the materials present at its last review, now uses a higher-hazard solvent in significantly larger volume than what that classification anticipated. What does this represent?

A. The shift is acceptable automatically as long as the room's physical dimensions haven't changed.
B. The shift becomes a concern primarily if the solvent is also stored in a different type of container than before.
C. The shift is a worker-training issue rather than an occupancy-classification issue as a matter of routine inspection practice.
D. A shift to a higher-hazard solvent in significantly larger volume than what the classification anticipated needs to be re-evaluated.

**Q90.** An inspector finds the certificate of occupancy for a Wrenfield Office Park tenant space lists one occupancy classification, while the current signage and layout suggest a noticeably different actual use. What's the correct next step?

A. Assume the certificate of occupancy remains accurate indefinitely once originally issued.
B. Assume the current signage is a temporary marketing display with no bearing on actual use.
C. Verify the space's actual current use directly rather than relying on the certificate of occupancy alone.
D. Close the inspection without resolving the discrepancy either way under the department's standard review approach.

**Q91.** Cascade Fitness Center's certificate of occupancy predates a major renovation that added a full commercial kitchen and dine-in café area, and no updated classification review has occurred since. What's the correct approach?

A. Assume the original certificate automatically extends to cover any later renovation, regardless of scope.
B. Verify whether the added kitchen and café use calls for an updated classification, rather than assuming the original certificate still covers it.
C. Treat the renovation as relevant chiefly if it also changed the building's exterior appearance.
D. Wait until the next scheduled multi-year inspection cycle to address the discrepancy absent some other condition that would change the analysis.

**Q92.** Fairview Bowling Center's file shows an occupancy classification from decades ago, and the inspector has no record of any classification review since, despite several tenant changes over the years. What's the correct approach?

A. Assume the decades-old classification remains accurate simply because no complaint has ever been filed.
B. Assume each tenant change automatically updates the classification without any inspection needed.
C. Treat the age of the file as irrelevant to whether a review is warranted independent of any other detail noted during the visit.
D. Verify the space's current actual use against the classification on file, since an old, unreviewed record doesn't confirm the current use matches it.

**Q93.** Elmwood Daycare's enrollment and age range of children served has grown well beyond what its original classification review anticipated, though no one has requested a new inspection. What's the correct approach?

A. Assume the original classification review remains valid indefinitely absent a formal complaint.
B. Assume enrollment growth is irrelevant to classification as long as the facility's floor area is unchanged.
C. Verify whether the current enrollment and age range still fit within the basis of the existing classification.
D. Wait for the licensing agency to independently flag the discrepancy before taking any action.

**Q94.** Briarwood Apartments' leasing office reports that several ground-floor units have been informally converted into short-term nightly rentals, a use pattern the building's original residential classification wasn't reviewed against. What's the correct approach?

A. Assume nightly rentals are automatically covered under any residential classification without further review.
B. Verify whether the short-term rental pattern calls for a fresh look at the building's classification basis.
C. Assume the leasing office's report is unreliable and disregard it without any follow-up.
D. Treat the rental pattern as relevant primarily if it affects more than half the building's units.

**Q95.** Cedar Grove Medical Office's file shows a classification based on routine outpatient visits only, but the inspector observes the office now performs same-day minor procedures requiring brief recovery time on-site for sedated patients. What's the correct approach?

A. Verify whether performing same-day procedures with on-site sedation recovery still fits the classification basis on file.
B. Assume any activity performed by licensed medical staff automatically fits the existing classification.
C. Assume the recovery time is too brief to have any bearing on the classification question.
D. Treat the discrepancy as relevant mainly if the office also adds overnight patient beds on its own, apart from any other factor present.

### Answer key

**Q1: B** — assembly use where people gather for civic/social purposes; 2024 IBC classification chapter [VERIFY].

**Q2: B** — routine outpatient office use; 2024 IBC classification chapter [VERIFY].

**Q3: D** — industrial fabrication use; 2024 IBC classification chapter [VERIFY].

**Q4: B** — mercantile retail-sales use; 2024 IBC classification chapter [VERIFY].

**Q5: D** — residential use with regular sleeping occupants; 2024 IBC classification chapter [VERIFY].

**Q6: C** — hazardous use from reactive-material quantity beyond ordinary storage; 2024 IBC classification chapter [VERIFY].

**Q7: D** — educational use for school-age instruction; 2024 IBC classification chapter [VERIFY].

**Q8: D** — institutional use with supervised/restrained care; 2024 IBC classification chapter [VERIFY].

**Q9: A** — storage use for personal belongings; 2024 IBC classification chapter [VERIFY].

**Q10: B** — utility/miscellaneous accessory use; 2024 IBC classification chapter [VERIFY].

**Q11: D** — assembly use for ticketed public performances; 2024 IBC classification chapter [VERIFY].

**Q12: D** — business/professional office use; 2024 IBC classification chapter [VERIFY].

**Q13: C** — industrial fabrication use; 2024 IBC classification chapter [VERIFY].

**Q14: D** — mercantile display-and-sale use; 2024 IBC classification chapter [VERIFY].

**Q15: A** — residential use, independent-living; 2024 IBC classification chapter [VERIFY].

**Q16: A** — hazardous use from reactive-additive quantity; 2024 IBC classification chapter [VERIFY].

**Q17: D** — educational use, preschool instruction; 2024 IBC classification chapter [VERIFY].

**Q18: C** — institutional use, secured clinical supervision; 2024 IBC classification chapter [VERIFY].

**Q19: A** — storage use, bulk grain; 2024 IBC classification chapter [VERIFY].

**Q20: D** — assembly use, recreational gathering; 2024 IBC classification chapter [VERIFY].

**Q21: B** — non-separated mixed occupancy regulated under the combined, more restrictive requirements; 2024 IBC classification chapter, mixed-occupancy provisions [VERIFY].

**Q22: B** — separated mixed occupancy, each portion under its own applicable requirements; 2024 IBC classification chapter, mixed-occupancy provisions [VERIFY].

**Q23: C** — incidental accessory space folded into the primary classification; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q24: A** — re-evaluating classification against current actual use after a use change; IFSTA field-verification practice [VERIFY].

**Q25: B** — classification follows current actual use, not historical/original purpose; IFSTA field-verification practice [VERIFY].

**Q26: C** — a regular functional production area needing its own classification consideration, not merely incidental; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q27: C** — classification reflecting the primary, ongoing use over an infrequent alternate use; IFSTA field-verification practice [VERIFY].

**Q28: D** — reconsidering incidental status once a secondary activity becomes a regular ongoing operation; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q29: D** — CALCULATION-CONCEPT: two different results from an identical factor point to two different floor-area figures (gross vs. net) being used; 2024 IBC occupant-load provisions [VERIFY].

**Q30: C** — combining dissimilar-use areas by calculating each separately with its own factor, then summing; 2024 IBC occupant-load provisions [VERIFY].

**Q31: C** — the rounding-up rule applies to any fractional result regardless of size; 2024 IBC occupant-load provisions [VERIFY].

**Q32: D** — CALCULATION: 1,800 sq ft ÷ 15 = 120 → 120 occupants; 2024 IBC occupant-load provisions [VERIFY] (invented factor and values, not a cited code table figure).

**Q33: C** — CALCULATION: 4,500 sq ft ÷ 15 = 300 → 300 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q34: A** — CALCULATION: 12,000 sq ft ÷ 50 = 240 → 240 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q35: A** — CALCULATION: 3,200 sq ft ÷ 20 = 160 → 160 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q36: C** — CALCULATION: 900 sq ft ÷ 7 = 128.57 → 129 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q37: B** — CALCULATION: 2,750 sq ft ÷ 25 = 110 → 110 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q38: B** — CALCULATION: 18,000 sq ft ÷ 100 = 180 → 180 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q39: D** — CALCULATION: 640 sq ft ÷ 6 = 106.67 → 107 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q40: A** — CALCULATION: 5,400 sq ft ÷ 30 = 180 → 180 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q41: A** — CALCULATION: 1,250 sq ft ÷ 11 = 113.64 → 114 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q42: C** — CALCULATION: 8,800 sq ft ÷ 40 = 220 → 220 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q43: A** — CALCULATION: 375 sq ft ÷ 4 = 93.75 → 94 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q44: A** — CALCULATION: 22,000 sq ft ÷ 150 = 146.67 → 147 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q45: D** — CALCULATION: 1,600 sq ft ÷ 13 = 123.08 → 124 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q46: A** — CALCULATION: 960 sq ft ÷ 8 = 120 → 120 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q47: D** — CALCULATION: 3,900 sq ft ÷ 18 = 216.67 → 217 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q48: C** — CALCULATION: 14,500 sq ft ÷ 75 = 193.33 → 194 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q49: C** — CALCULATION: 2,100 sq ft ÷ 17 = 123.53 → 124 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q50: A** — CALCULATION: 760 sq ft ÷ 9 = 84.44 → 85 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q51: A** — CALCULATION: 6,300 sq ft ÷ 35 = 180 → 180 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q52: B** — CALCULATION: 1,980 sq ft ÷ 22 = 90 → 90 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q53: A** — CALCULATION: 5,000 sq ft ÷ 28 = 178.57 → 179 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q54: B** — CALCULATION: 450 sq ft ÷ 5 = 90 → 90 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q55: A** — CALCULATION: 9,600 sq ft ÷ 45 = 213.33 → 214 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q56: D** — CALCULATION: 17,250 sq ft ÷ 90 = 191.67 → 192 occupants; 2024 IBC occupant-load provisions [VERIFY].

**Q57: B** — undocumented shift from storage to restaurant use; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q58: C** — undocumented shift from storage to assembly-type recreation use; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q59: D** — unrecorded conversion to a daycare use inside industrial-classified space; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q60: A** — accessory office grown into a standalone retail operation; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q61: C** — undocumented shift from storage to a higher-hazard repair-shop use; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q62: B** — shift from temporary office to overnight sleeping quarters; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q63: C** — clubhouse shift to large public-event use; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q64: B** — shift to housing non-ambulatory overnight residents; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q65: C** — storage yard shift to public mercantile use; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q66: D** — industrial floor opened to regular public tours; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q67: C** — administrative space hosting regular outside public classes; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q68: B** — storage room shift to regular instructional classroom use; 2024 IFC existing-building/change-of-use provisions [VERIFY].

**Q69: B** — accessory staging area opened for scheduled public events; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q70: A** — headcount exceeding the posted occupant-load figure; 2024 IFC posted occupant-load provisions [VERIFY].

**Q71: B** — missing required posted occupant-load figure; 2024 IFC posted occupant-load provisions [VERIFY].

**Q72: B** — posted figure outdated relative to current furniture layout; 2024 IFC posted occupant-load provisions [VERIFY].

**Q73: A** — posted figure not reflecting current standing-room configuration; 2024 IFC posted occupant-load provisions [VERIFY].

**Q74: A** — headcount exceeding the posted occupant-load figure; 2024 IFC posted occupant-load provisions [VERIFY].

**Q75: D** — unconfirmed headcount needing establishment before concluding either way; 2024 IFC posted occupant-load provisions [VERIFY].

**Q76: B** — posted sign borrowed from a different room, not reflecting the actual space; 2024 IFC posted occupant-load provisions [VERIFY].

**Q77: A** — gathering space never assigned a calculated, posted occupant-load figure; 2024 IFC posted occupant-load provisions [VERIFY].

**Q78: C** — growing independent public use sharing undivided space with the lobby; 2024 IBC classification chapter, mixed-occupancy provisions [VERIFY].

**Q79: A** — gymnasium hosting large public events without separation from classrooms; 2024 IBC classification chapter, mixed-occupancy provisions [VERIFY].

**Q80: D** — growing public showroom sharing undivided space with a technical floor; 2024 IBC classification chapter, mixed-occupancy provisions [VERIFY].

**Q81: D** — independent-living and staff-assisted memory-care sharing undivided space; 2024 IBC classification chapter, mixed-occupancy provisions [VERIFY].

**Q82: C** — public payment counter outgrowing incidental-accessory status; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q83: B** — public event-rental showroom outgrowing incidental-accessory status; 2024 IBC classification chapter, accessory-use provisions [VERIFY].

**Q84: C** — reactive-material quantity increase exceeding the classification's basis; 2024 IFC hazardous conditions/classification cross-reference [VERIFY].

**Q85: C** — new higher-hazard material not considered at classification; 2024 IFC hazardous conditions/classification cross-reference [VERIFY].

**Q86: B** — new on-site bulk fueling hazard not present at classification; 2024 IFC hazardous conditions/classification cross-reference [VERIFY].

**Q87: C** — new open-flame process hazard not present at classification; 2024 IFC hazardous conditions/classification cross-reference [VERIFY].

**Q88: A** — pile-height/configuration exceeding the classification's storage basis; 2024 IFC hazardous conditions/classification cross-reference [VERIFY].

**Q89: D** — higher-hazard solvent in larger volume than the classification anticipated; 2024 IFC hazardous conditions/classification cross-reference [VERIFY].

**Q90: C** — verifying actual current use rather than relying on the certificate of occupancy alone; IFSTA field-verification practice [VERIFY].

**Q91: B** — verifying whether a post-certificate renovation calls for an updated classification; IFSTA field-verification practice [VERIFY].

**Q92: D** — verifying current use against an old, unreviewed classification record; IFSTA field-verification practice [VERIFY].

**Q93: C** — verifying enrollment/age-range growth against the classification's basis; IFSTA field-verification practice [VERIFY].

**Q94: B** — verifying whether a short-term-rental pattern calls for classification review; IFSTA field-verification practice [VERIFY].

**Q95: A** — verifying whether new same-day sedation procedures fit the classification basis; IFSTA field-verification practice [VERIFY].

\newpage
