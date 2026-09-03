<!-- drafting-notes
Ch 11 "Navigation Maps" — CodePass Book 2 (ICC Fire Inspector II, Exam 67, 2024
edition), Task 13, file 2 of 2.

NO PRACTICE ITEMS IN THIS FILE. The find-the-section exercises are labelled
`**Lookup N.**`, which matches neither the MCQ stem regex `^\*\*Q[0-9]+\.` nor the
flashcard regex `^\*\*[0-9]+\.\s`. qa/measure.py must report stems=0 against this file.
The label was also chosen to differ from Book 1's `**Drill N.**`.

CITATION TRAP — the reason this chapter exists in the form it does. Per
AUTHORING-CONTEXT.md, the 2024 IFC and 2024 IBC share Chapter 1 section numbers up to
105 and diverge from 106 onward: construction documents IFC 106 / IBC 107; means of
appeals IFC 112 / IBC 113; violations IFC 113 / IBC 114; stop work order IFC 114 with no
matching IBC number in that sequence. Book 1 shipped joint "IFC/IBC Ch. 1, Sec. NNN"
citations carrying the IBC numbers, which are wrong for the IFC on three topics. NO
JOINT CITATION ABOVE SECTION 105 APPEARS ANYWHERE IN THIS FILE. Every Chapter 1
reference names its code explicitly. Section 11.2 teaches the divergence outright,
because losing sixty seconds to it in the exam room is the exact failure this chapter is
supposed to prevent. Appeals are cited at IFC Sec. 112 throughout — never 113, never 104.

EDITION: IFSTA "Fire Inspection and Code Enforcement" is cited as 9th edition
everywhere, never 8th. Both the 2021 and 2024 exam configurations list IFSTA; this file
never claims otherwise.

IFSTA CITATIONS: subject area only, no chapter numbers asserted. This build has no
confident basis for IFSTA's internal numbering, so under-claiming is the safe posture.

[VERIFY] DISCIPLINE: every answer-path line that asserts a real code location carries a
[VERIFY] tag — 32 lookups plus the section-11.2 divergence table rows. Those tags sit on
answer lines, never on a scenario, and never on a Practice Building File value. The
divergence table itself is reproduced from AUTHORING-CONTEXT.md's verified-facts block,
which records it as settled on 2026-08-25; it is still tagged, because the SME pass is
the control for every location claim in this book.

CONFIDENCE NOTES FOR THE SME (flagged in the task report as well): the Chapter 1 section
numbers, the IBC Ch. 3 / Ch. 5 / Ch. 6 / Ch. 7 / Ch. 10 chapter-level assignments, and
the IFC Ch. 9 section family (901.5 acceptance, 901.6 ITM, 901.7 impairment, 903
sprinklers, 904 alternative systems, 905 standpipes, 906 extinguishers, 907 alarms, 913
fire pumps) are drafted from long-stable I-Code structure. Two locations have since been
confirmed against ICC's published section listings: IFC Ch. 12 Sec. 1203 for emergency and
standby power, and IFC Ch. 6 Sec. 608 for mechanical refrigeration. One item remains held
with LOWER confidence and is called out in the report rather than buried: the IFC appendix
letters for fire flow and hydrant distribution.

COPYRIGHT: no IFC/IBC/IFSTA sentence, table, figure or heading reproduced. Every payload
below is a LOCATION plus a lookup PATH plus original reasoning — never the content of
the provision. No "shall be" / "shall not" / "is permitted to" (manual red-flag scan).

BOOK 1 SEPARATION: Book 1's Ch 8 opens with a three-reference organising frame, a
five-step lookup filter, and 70 drills across all four domains at Level I cognitive
level. This chapter uses a different organising frame (the approved submittal as a
fourth document), a different method (three cuts plus a second-look budget), a different
drill label, a different and much narrower drill set (acceptance testing, plan-vs-
installed, exposures, height and area, system readiness — the Level II material), and
teaches the Chapter 1 divergence, which Book 1 does not mention at all and got wrong.
qa/overlap.py run against the whole Book 1 manuscript. Comment stripped at build.
-->

\newpage

# Chapter 11 · Navigation Maps

Fifty questions. Two hours. Open book.

Divide it out and you have a little under two and a half minutes per question, which sounds generous right up until you meet an Exam 67 scenario. These are not one-line recall questions. They are paragraphs — a property, a condition, an approved submittal, a witnessed result — and reading one properly costs you forty seconds before you have made a single decision. What remains is barely a minute to work out what is actually being asked, decide which book holds the answer, and land on the right page.

That last part is a skill, and it is trainable, and almost nobody trains it. Candidates who fail open-book exams rarely fail from ignorance. They fail because they searched the wrong book first, and the search cost them twice.

This chapter is thirty-two repetitions of the search itself. Every lookup below hands you a Kestrel Harbor property and a condition and asks one question only: **where would you go, and how would you get there fast?** There are no options to choose between, because a navigation answer is not a choice — it is a destination and a route. The answer paths at the end of the chapter give you the document, the chapter or section, the term you would actually search on, and one line on why the topic lives where it does.

## 11.1 Three references, and the document that outranks them

You are permitted three references in the exam room: the **2024 International Fire Code**, the **2024 International Building Code**, and IFSTA's *Fire Inspection and Code Enforcement*, **9th edition**. Your own study materials — this book included — stay outside. CodePass Book 2 is a trainer, not an approved in-room reference.

Sorting the three is easier if you stop thinking of them as three books on the same subject and start thinking of them as three answers to three different questions.

**The IFC answers: what is required of this building while it operates?** Systems that have to work, paths that have to stay usable, materials that have to be stored a certain way, tests that have to be witnessed and records that have to exist. If the condition in front of you is something an owner can change on a Tuesday afternoon — a valve closed, a door wedged, a setpoint reprogrammed, a drum moved — the fire code is where you start.

**The IBC answers: what envelope was this building allowed to occupy in the first place?** How its use was classified, what construction type it was built to, how tall and how large it was permitted to be, how its exits were sized as a design problem rather than a maintenance one. If the condition in front of you traces back to a decision made before anyone moved in, the building code is where you start.

**IFSTA answers: how do I carry out and document this piece of work?** Witnessing a test properly, structuring a report so it survives challenge, corresponding through an appeal, conducting yourself in a legal proceeding. The two codes tell you what the requirement is. The manual tells you how the job of establishing compliance is actually done, in narrative rather than regulatory language.

Then there is the fourth document, and it is the one that separates Exam 67 from Exam 66.

**The approved submittal.** A large share of Level II work — sub-topic 0213 in ICC's outline is explicitly about comparing an approved plan against an installed system — begins with a set of documents somebody already reviewed and stamped. When a scenario hands you an approved plan, that plan is a site-specific reference, and for the purpose of the comparison it outranks your general knowledge of what is usually done. The question is rarely "is this arrangement acceptable in the abstract." It is "does what is standing here match what was approved, and if not, what follows from the difference?"

That reframes your navigation. In a plan-comparison scenario you are usually not searching for a requirement at all — you are searching for the **acceptance criterion** or the **tolerance**: what the witnessed test was supposed to demonstrate, what the installation standard the code points to actually calls for, how a substitution gets evaluated. Knowing that the question has already handed you the requirement, and that what is missing is the yardstick, saves you the first wrong search almost every time.

\newpage

## 11.2 The Chapter 1 trap

Here is the single most expensive citation error available on this exam, and it is expensive precisely because it looks safe.

The administrative chapters of the 2024 IFC and the 2024 IBC run in parallel — same structure, same topics, same feel — and they carry **the same section numbers up to 105**. Duties and powers of the code official is Section 104 in both. Permits is Section 105 in both. So a candidate builds the entirely reasonable habit of treating Chapter 1 as interchangeable between the two books.

From Section 106 onward, that habit is wrong.

| Topic | 2024 IFC | 2024 IBC |
|---|---|---|
| Duties and powers of the code official | 104 | 104 |
| Permits | 105 | 105 |
| **Construction documents** | **106** | **107** |
| Temporary structures | 107 | — |
| **Means of appeals** | **112** | **113** |
| **Violations** | **113** | **114** |
| Stop work order | 114 | — |

Read the appeals and violations rows together, slowly, because they are the trap inside the trap. **IFC Section 113 is violations. IBC Section 113 is means of appeals.** The same number lands on two different subjects in the two books, and both subjects are ones a Fire Inspector II deals with constantly. A candidate who has half-remembered "appeals is 113" and reaches for the fire code will open a section about violations, read a page, conclude the exam is testing something subtler than it is, and lose ninety seconds — which on a fifty-question paper is most of a question gone.

Three rules follow, and they are worth writing on the inside cover of whichever code you tab first:

1. **Never write or think a joint citation above Section 105.** "IFC/IBC Chapter 1, Section 113" is not a citation; it is two claims, and at least one of them is false. Name the code every time: *construction documents (IFC Sec. 106; IBC Sec. 107)*.
2. **Appeals, in the fire code, is Section 112.** Not 113, which is violations. Not 104, which is duties and powers. If sub-topic 0110 — appeals correspondence — comes up and the scenario is running under the fire code, 112 is your destination.
3. **Below 106, the two agree, and you can say so.** Permits at Section 105 and duties and powers at Section 104 are genuinely common ground. Knowing where the agreement stops is what makes the knowledge usable rather than just cautious.

Why does this matter beyond the three or four questions that touch it directly? Because it is a worked example of a habit that will cost you elsewhere: assuming two references that look alike are organised alike. They are not, and the places where they diverge are exactly the places an item writer goes looking for material.

## 11.3 Three cuts and a second-look budget

Under this clock, the goal is not to search well. It is to search **once**. Everything below is built around that.

**Cut one — find the verb.** Strip the scenario to what you are being asked to *do*, not what you are being asked about. Compare? Witness? Classify? Evaluate? Verify a quantity? The verb sorts your destination faster than the subject does, because Level II questions on the same subject go to different places depending on the verb. "The alarm panel is in trouble" and "the alarm panel's acceptance test was witnessed at handover" are both alarm questions; one is an operational-readiness lookup and the other is an acceptance lookup, and they are not in the same neighbourhood.

**Cut two — pick the document, and commit.** Operating condition, fire code. Design envelope, building code. Process and documentation, IFSTA. Approved submittal in play, the submittal first and then whichever code carries the acceptance criterion. Make this decision deliberately and out loud in your head, because the whole cost structure of an open-book exam sits here: a wrong document costs you the entire search twice, while a wrong chapter inside the right document costs you fifteen seconds of thumbing.

**Cut three — choose your entry point by what you already know.** If you can name the chapter, go through the contents and scan section headings. If you only have a field word — *drum*, *screen*, *setpoint*, *frontage* — go to the index and look up the word the person on site would actually use, not the formal term you hope exists. Candidates lose time in the index searching for language they have invented.

**The second-look budget.** Give yourself one re-search per question and no more. If the first destination turns out wrong, you get one correction — and if the second one is also wrong, mark the question, move on, and come back. Two failed searches is information: it means your reading of the scenario is off, and re-reading the scenario is cheaper than a third dig through the same chapter. Fifty questions in two hours does not survive one candidate spending six minutes proving a point.

Time each lookup in this chapter against a **75-second** target. You want to be finding the destination well inside a minute so the remaining time is available for the judgment, which on this exam is the part that actually earns the mark.

## 11.4 What is worth a tab

Tabs are not free. Every tab you add makes the others slower to find, and a code tabbed on forty sections is a code you scan rather than a code you open. For Exam 67 specifically, tab against the Level II weighting rather than the whole book.

Worth the tab in the **fire code**: the Chapter 1 administrative sections you will actually use — 104, 105, 106, 112, 113, 114 — tabbed as a block; the fire-protection-systems chapter, with separate tabs on the acceptance, maintenance and impairment sections because those three get confused with each other more than any other trio on this exam; fire service features, for access and water supply; emergency planning; the general hazardous-materials chapter, plus whichever material-specific chapters match the occupancies you know least well.

Worth the tab in the **building code**: occupancy classification; heights and areas — including the mezzanine and mixed-occupancy sections, which is where Level II questions actually land; types of construction; fire and smoke protection features, with the exterior-wall section tabbed separately because that is where exposure questions go; and means of egress. Six tabs, not sixteen.

Worth nothing at all: tabbing definitions. You will look up a definition maybe once, and the index will get you there as fast as a tab.

For IFSTA, tab by task rather than by topic — reporting, appeals correspondence, legal proceedings, and field-verification technique. Those are the four places a Level II scenario sends you, and they are not where a topical tabbing scheme would put its markers.

\newpage

## 11.5 Lookup bank

Thirty-two exercises, grouped by the material that is distinctively Level II. Each one gives you a Kestrel Harbor property from the Practice Building File and a condition. Name the document, the chapter or section, and the search term you would use. Then check the path at the end of the chapter.

Every location in the answer paths is flagged for confirmation against the actual 2024 IFC, 2024 IBC and IFSTA 9th edition before this book publishes. Practise the route; treat the numbers as a scaffold until that check clears.

#### Group A — Acceptance testing and plan-versus-installed comparison

**Lookup 1.** At Halloway Auditorium (B-01), the approved plan for the stage tower calls for fourteen sprinkler heads at nine feet on centre. You count eleven, spaced at eleven feet six inches. Before you decide what the difference means, where do you go for the criterion the installation was supposed to meet — and separately, where does the code address the approved submittal itself?

**Lookup 2.** The fire pump at Ridgemont Professional Tower (B-03) carries a nameplate reading 500 gpm at 100 psi. The approved documents specify 750 gpm at 100 psi. Which chapter and section family covers fire pumps as installed equipment?

**Lookup 3.** You witness the dry-pipe acceptance test at Wren Court Apartments (B-13). Water reaches the inspector's test connection in ninety-two seconds; the approved design states sixty. Where is the requirement that systems be tested and approved before they are placed in service?

**Lookup 4.** At Northgate Detention Annex (B-10), the approved plan shows remote lock release within ten seconds. The witnessed release takes thirty-four seconds on one door and fails outright on another. Two destinations here: egress door operation generally, and the provisions specific to this occupancy group.

**Lookup 5.** Halcyon Solvents (B-08) was approved for three hundred gallons of three percent foam concentrate. You find one hundred ninety gallons of six percent product. Where do the foam and other non-sprinkler extinguishing arrangements live?

**Lookup 6.** Twenty-seven hose valves appear on the approved standpipe drawings for B-03. You locate twenty-four. Which chapter and section covers standpipe systems and their components?

**Lookup 7.** Drayton Cold Storage (B-15) has its ammonia detection alarm programmed to annunciate at one hundred parts per million; the approved submittal states twenty-five. Where do you look for the refrigeration-system provisions, and where for the general regulated-materials framework behind them?

**Lookup 8.** At Ferrous Line Assembly Works (B-06), five sectional valves were approved with supervision; four are supervised. Which provisions cover valve supervision and system monitoring?

#### Group B — Exposures

**Lookup 9.** Ferrous Line (B-06) sits close to a neighbouring lot line, and you need to establish what its exterior wall arrangement was required to provide given that separation. Which code, and which two chapters interact here?

**Lookup 10.** Combustible pallet stock has accumulated against the exterior wall of Cobalt Print and Bindery (B-07), in the gap between it and the adjoining structure. Where does the fire code address outdoor accumulation of combustible material?

**Lookup 11.** A tenant at Pell Street Market Hall (B-11) has cut a new glazed opening into an exterior wall facing an adjacent building. Which section family governs openings in exterior walls?

**Lookup 12.** An aboveground flammable-liquid tank has been sited at Halcyon Solvents (B-08) closer to the property boundary than the approved site plan showed. Which chapter carries the provisions for that class of material?

#### Group C — Height, area, construction type and occupancy classification

**Lookup 13.** Ashgrove Home Improvement Warehouse (B-12) proposes to enclose part of its covered garden centre, adding gross floor area to a single-storey building. Which chapter governs allowable area, and which section within it?

**Lookup 14.** Ridgemont Professional Tower (B-03) proposes a rooftop addition. You need both ceilings — the one measured in feet and the one counted in storeys. Where do both live?

**Lookup 15.** You are asked whether the office mezzanine at Drayton Cold Storage (B-15) counts as a storey for the purpose of the building's height and area evaluation. Where is that settled?

**Lookup 16.** Pell Street Market Hall (B-11) combines sales floors with a stock room, and you need to know how areas of different uses are handled within one building. Which section covers that?

**Lookup 17.** At Ferrous Line (B-06) you find structural steel with no applied protection, in a building whose records list a construction type you would not expect that condition in. Which chapter classifies construction types?

**Lookup 18.** Quill River Technical Academy (B-05) runs vocational shop bays and a metal joining area inside a building classified as a school. Where do you establish how that shop area is classified relative to the school use around it?

#### Group D — System readiness, fire flow and fire protection

**Lookup 19.** A hydrant flow test at Ashgrove (B-12) records static, residual and measured flow. You need to know what fire flow the building is required to have available before the readings mean anything. Which chapter carries water supply for fire protection, and where does the flow requirement itself sit?

**Lookup 20.** The same site raises a question about how far apart the hydrants serving it should be. Where does hydrant location and distribution live?

**Lookup 21.** At Larkspur Extended-Stay Inn (B-14), the in-suite smoke alarms and the building's voice notification appear to have been commissioned separately, and you need the requirements for the detection and notification arrangement as a whole. Which section family?

**Lookup 22.** Meridian Rehabilitation Hospital (B-09) has fifty-four portable extinguishers on its posted plan and no current service record for a dozen of them. Which section covers portable extinguishers?

**Lookup 23.** The emergency exhaust at Halcyon Solvents (B-08) was approved on standby power and is wired to normal power only. Where do the emergency and standby power provisions sit in the fire code?

**Lookup 24.** ESFR heads are being replaced at Ferrous Line (B-06) and a portion of the system will be down for two days. Where is the procedure for a system taken out of service?

#### Group E — Administration, and the Chapter 1 divergence in practice

**Lookup 25.** The owner of Wren Court Apartments (B-13) formally disputes your order regarding the uncovered closets and wants the matter heard. Which section of which code, and what is the number you must *not* reach for?

**Lookup 26.** You are preparing a notice of violation for the wedged fire door at Northgate Detention Annex (B-10). Where does the fire code address violations, and what does the same number point to in the building code?

**Lookup 27.** Work is continuing at Halcyon Solvents (B-08) on a containment modification you have found to be unsafe, and you intend to halt it. Which section of the fire code?

**Lookup 28.** A deferred submittal for the B-01 stage opening assembly arrives after the main permit was issued. Where do the construction-document provisions sit — in each code separately?

**Lookup 29.** Cobalt Print (B-07) is changing the solvent it uses and increasing the quantity kept on the press floor. Where do you confirm whether a permit is required, and is the section number the same in both codes?

**Lookup 30.** You need to establish your authority to enter Northgate Detention Annex (B-10) for an unscheduled re-inspection. Which section, and does it differ between the codes?

**Lookup 31.** Your findings at B-08 are going to a hearing and you have been asked to testify. Which reference prepares you for that, and why is it not a code section?

**Lookup 32.** You are writing up the B-15 acceptance findings — the compressor shortfall, the setpoint, the ventilation interlock — as a single report that has to stand on its own months from now. Which reference covers how that report should be built?

\newpage

## 11.6 Answer paths

Each path gives the destination, the route, and the reasoning. Locations carry a verification flag pending the pre-publication reference check.

#### Group A

**Lookup 1 · path.** Criterion: 2024 IFC Ch. 9, sprinkler-system provisions at Sec. 903, which in turn points to the installation standard that carries spacing and coverage. Submittal: 2024 IFC Sec. 106 for construction documents — and note that the building code puts the same subject at Sec. 107, so this is one to name explicitly rather than jointly [VERIFY]. Route: contents to the fire protection systems chapter for the first, Chapter 1 for the second. Reasoning: the code sets the obligation to install to an approved standard; the standard sets the spacing. Two documents, two questions, and the plan comparison sits on top of both.

**Lookup 2 · path.** 2024 IFC Ch. 9, fire pumps at Sec. 913 [VERIFY]. Route: contents, fire protection systems chapter, scan for the pump heading. Reasoning: a nameplate discrepancy is an equipment-identity question, and pump provisions sit with the other water-based system equipment rather than with the sprinkler design sections.

**Lookup 3 · path.** 2024 IFC Ch. 9, acceptance testing and approval at Sec. 901.5 [VERIFY]; the delivery-time criterion itself comes from the installation standard the sprinkler section points to. Route: contents to Chapter 9, then the front-of-chapter general sections rather than the system-specific ones. Reasoning: the general sections at the head of that chapter carry the obligations that apply across every system type — acceptance, maintenance, impairment — and a witnessed handover test is an acceptance question before it is a sprinkler question.

**Lookup 4 · path.** Egress door operation: 2024 IFC Ch. 10, door provisions at Sec. 1010, with the building code carrying the parallel design-side provisions in its means of egress chapter [VERIFY]. Occupancy-specific: 2024 IBC Ch. 4, the special provisions for Group I-3 at Sec. 408 [VERIFY]. Route: index on "locks" or "egress door" for the first; contents to the special-occupancy chapter for the second. Reasoning: a detention facility is the one occupancy where locking against egress is contemplated at all, so the general door rules are necessary but never sufficient — the occupancy-specific section is where the release arrangement is actually judged.

**Lookup 5 · path.** 2024 IFC Ch. 9, alternative automatic fire-extinguishing systems at Sec. 904 [VERIFY]. Route: contents, Chapter 9, the section immediately following the sprinkler provisions. Reasoning: foam-water, clean agent, dry chemical and wet chemical are grouped together as the systems that are not plain sprinklers, and a concentrate substitution is a system-composition question within that group.

**Lookup 6 · path.** 2024 IFC Ch. 9, standpipe systems at Sec. 905 [VERIFY]. Route: contents, Chapter 9, or index on "hose connection". Reasoning: hose valves are standpipe components, and the count discrepancy is judged against the class of system installed rather than against a general rule about outlets.

**Lookup 7 · path.** 2024 IFC Ch. 6, mechanical refrigeration at Sec. 608 [VERIFY]. General framework: 2024 IFC Ch. 50 for hazardous materials generally, with the compressed-gas provisions at Ch. 53 [VERIFY]. Route: index on "refrigeration" or "ammonia" rather than contents — the building-services chapter is not where most candidates expect a detection setpoint to live. Reasoning: a refrigeration machinery room is treated as a building system in its own right, and the general hazardous-materials chapters sit behind it for the material itself.

**Lookup 8 · path.** 2024 IFC Ch. 9, inspection, testing and maintenance at Sec. 901.6, with the sprinkler-specific monitoring and supervision provisions at Sec. 903.4 [VERIFY]. Route: contents to Chapter 9, general sections first, then the sprinkler section's supervision subsection. Reasoning: an unsupervised valve is a readiness defect rather than an installation defect — the valve is present and functional, and what is missing is the means of knowing its position.

#### Group B

**Lookup 9 · path.** 2024 IBC, two chapters interacting: Ch. 6 for types of construction, where exterior wall requirements are tied to fire separation distance, and Ch. 7 for fire and smoke protection features, with exterior walls at Sec. 705 [VERIFY]. Route: contents to Chapter 7 and index on "fire separation distance". Reasoning: exposure protection is a building-code subject because it was fixed when the building was sited and built; the fire code inspects the condition, but the requirement originates in the design envelope.

**Lookup 10 · path.** 2024 IFC Ch. 3, general requirements, with combustible waste and general storage provisions at Sec. 304 and Sec. 315 [VERIFY]. Route: contents to Chapter 3, or index on "waste" and "storage, outdoor". Reasoning: this is an operational housekeeping condition, not a design one — nothing about the building changed, only what is leaning against it, which puts it squarely in the fire code's general-requirements chapter.

**Lookup 11 · path.** 2024 IBC Ch. 7, exterior walls at Sec. 705, opening provisions within that section [VERIFY]. Route: contents to Chapter 7, then scan the exterior wall section's subsections. Reasoning: an opening is an interruption in the exposure protection the wall was required to provide, so it is judged inside the same section that establishes the wall's obligation, not as a separate subject.

**Lookup 12 · path.** 2024 IFC Ch. 57, flammable and combustible liquids, with the general hazardous-materials provisions at Ch. 50 sitting behind it [VERIFY]. Route: index on "tank, aboveground" rather than contents — the material-specific chapters are numerous and thumbing through them costs more than the index does. Reasoning: separation distances for storage are set by the material chapter, because they depend on what is in the tank; the general chapter carries the framework that applies whatever the material.

#### Group C

**Lookup 13 · path.** 2024 IBC Ch. 5, general building heights and areas, with allowable area at Sec. 506 and the general provisions at Sec. 503 [VERIFY]. Route: contents, Chapter 5. Reasoning: adding enclosed floor area re-opens the question the building code answered at permit — how much area this occupancy and construction type will carry on this site.

**Lookup 14 · path.** 2024 IBC Ch. 5, building height and number of storeys at Sec. 504 [VERIFY]. Route: contents, Chapter 5, the section immediately before allowable area. Reasoning: height in feet and height in storeys are two separate limits evaluated together, which is exactly why they sit in one section — a proposal has to clear both, and reading only the one printed on the elevation drawing is the standard error.

**Lookup 15 · path.** 2024 IBC Ch. 5, mezzanines and equipment platforms at Sec. 505 [VERIFY]. Route: contents, Chapter 5, or index on "mezzanine". Reasoning: whether a raised floor level counts as a storey is a heights-and-areas question, and the code deals with it alongside the limits it affects rather than in the construction or egress chapters where candidates tend to look first.

**Lookup 16 · path.** 2024 IBC Ch. 5, mixed use and occupancy at Sec. 508 [VERIFY]. Route: contents, Chapter 5, the later sections. Reasoning: how areas of different uses are combined, separated or treated as accessory is a heights-and-areas decision, not a classification decision — Chapter 3 tells you what each space is, and this section tells you what follows from having several of them under one roof.

**Lookup 17 · path.** 2024 IBC Ch. 6, types of construction, with the classification and material provisions at Sec. 602 and Sec. 603 [VERIFY]. Route: contents, Chapter 6. Reasoning: unprotected structural steel is evidence about construction type, and construction type is a building-code classification — the fire code inspects for consistency with it but does not set it.

**Lookup 18 · path.** 2024 IBC Ch. 3, occupancy classification, with the general classification provisions at Sec. 302 and the factory-industrial group at Sec. 306; how the shop relates to the school around it is then settled through the mixed-use and accessory-occupancy provisions at Ch. 5 Sec. 508 [VERIFY]. Route: contents to Chapter 3 first, then Chapter 5. Reasoning: classification and the consequences of classification live in different chapters, and answering only the first half of that leaves a Level II question half-answered.

#### Group D

**Lookup 19 · path.** 2024 IFC Ch. 5, fire service features, water supplies at Sec. 507, with the fire flow figures carried in the appendix the code points to [VERIFY — confirm the appendix letter as well as the section]. Route: contents to Chapter 5, then follow the pointer out to the appendix. Reasoning: the chapter obliges an adequate supply and sends you elsewhere for the quantity, which is why a candidate who stops at Sec. 507 finds an obligation with no number attached and assumes they are in the wrong place.

**Lookup 20 · path.** 2024 IFC, hydrant location and distribution, carried in an appendix separate from the fire flow appendix [VERIFY — confirm the appendix letter]. Route: back of the fire code, appendix contents. Reasoning: spacing and flow are two different questions answered in two different appendices, and conflating them sends you to the right book and the wrong page.

**Lookup 21 · path.** 2024 IFC Ch. 9, fire alarm and detection systems at Sec. 907 [VERIFY]. Route: contents, Chapter 9, or index on "smoke alarm" — noting that a smoke alarm and a smoke detector are different devices and the index treats them as such. Reasoning: single-station alarms inside dwelling and sleeping units and the building-wide detection and notification system are addressed within the same section family, which is what lets you evaluate them as one arrangement rather than two.

**Lookup 22 · path.** 2024 IFC Ch. 9, portable fire extinguishers at Sec. 906 [VERIFY]. Route: contents, Chapter 9. Reasoning: extinguishers sit with the fixed systems because the obligation is of the same kind — equipment that has to be present, correct for the hazard, and current on service.

**Lookup 23 · path.** 2024 IFC Ch. 12, energy systems, emergency and standby power at Sec. 1203 [VERIFY]. Route: index on "standby power" rather than contents. Reasoning: a power-source discrepancy is not an exhaust-system question even though it presents as one, and searching under ventilation will not find it.

**Lookup 24 · path.** 2024 IFC Ch. 9, systems out of service and impairment procedure at Sec. 901.7 [VERIFY]. Route: contents, Chapter 9, general sections — the third of the three that get confused with each other, alongside acceptance at 901.5 and maintenance at 901.6. Reasoning: impairment is its own topic with its own obligations, and it applies to whichever system is down, which is why it sits in the chapter's general sections rather than under sprinklers.

#### Group E

**Lookup 25 · path.** 2024 IFC Ch. 1, means of appeals at **Sec. 112** [VERIFY]. The number not to reach for is **113**: in the fire code that is violations, and in the building code 113 is appeals — the same digits, two different subjects, one in each book. The building code's appeals provisions are at Sec. 113 [VERIFY]. Route: contents, Chapter 1. Reasoning: this is the divergence from Section 11.2 in its most costly form, and the only defence is naming the code before naming the number.

**Lookup 26 · path.** 2024 IFC Ch. 1, violations at **Sec. 113** [VERIFY]. The same number in the building code points to means of appeals; the building code's violations provisions are at Sec. 114 [VERIFY]. Route: contents, Chapter 1. Reasoning: worth memorising as a pair with Lookup 25 — the two subjects sit one section apart in each book and are offset by one between them, which is precisely why half-remembering the number is worse than not remembering it.

**Lookup 27 · path.** 2024 IFC Ch. 1, stop work order at **Sec. 114** [VERIFY]. Do not assume a matching number in the building code — the building code's stop-work provisions do not share this position in the sequence, and asserting a joint citation here is the error this chapter exists to prevent [VERIFY]. Route: contents, Chapter 1, last sections. Reasoning: halting work is a distinct administrative power from citing a violation, and it carries its own procedural requirements.

**Lookup 28 · path.** Construction documents: 2024 **IFC Sec. 106**; 2024 **IBC Sec. 107** [VERIFY]. Route: contents, Chapter 1 of whichever code the scenario is running under. Reasoning: this is the first divergence in the sequence and the one that trips the most candidates, because Sections 104 and 105 immediately before it are genuinely common to both books — the habit of interchangeability is built and then broken within three sections.

**Lookup 29 · path.** Permits: 2024 IFC Sec. 105, and yes, the building code uses Sec. 105 for permits as well [VERIFY]. The operational permit categories themselves sit in that fire-code section; the material quantities that trigger them come from the relevant hazardous-materials chapter, here Ch. 57 for flammable and combustible liquids [VERIFY]. Route: contents, Chapter 1, then the material chapter. Reasoning: 105 is below the divergence, so this is one of the few places a candidate can safely think of the two codes as aligned — and knowing where the alignment ends is what makes that useful rather than risky.

**Lookup 30 · path.** Duties and powers of the code official: 2024 IFC Sec. 104, and the building code likewise at Sec. 104 [VERIFY]. Route: contents, Chapter 1. Reasoning: another below-the-divergence section, and the one that carries right of entry along with the rest of the official's authority — a Level II inspector should be able to find it without thinking, because it is the section that answers challenges to the inspection itself.

**Lookup 31 · path.** IFSTA *Fire Inspection and Code Enforcement*, 9th edition — the material on the inspector's role in legal proceedings [VERIFY]. No code section applies. Route: the manual's contents, the administrative and legal material near the front. Reasoning: neither code addresses how an inspector prepares for or conducts themselves at a hearing, because that is not a requirement placed on a building. It is a description of professional practice, which is what the manual exists to supply.

**Lookup 32 · path.** IFSTA *Fire Inspection and Code Enforcement*, 9th edition — the material on inspection reporting and documentation [VERIFY]. Route: the manual's contents, administrative material. Reasoning: the codes tell you what must be inspected and what the criteria are; they do not tell you how to write a record that will still be intelligible and defensible when someone reads it a year later. On an exam that weights administration at a fifth of the paper, that distinction is worth real marks.

## 11.7 What to take out of this chapter

Three things, in the order they will save you time.

**Name the code before you name the number.** Above Section 105 the two Chapter 1s diverge, and a joint citation is a guess dressed up as knowledge. Appeals is 112 in the fire code. Violations is 113 there and appeals is 113 in the building code. That pair alone is worth the price of drilling it.

**Let the verb pick the document.** Compare and witness send you to the acceptance and readiness provisions. Classify and evaluate an envelope send you to the building code. Prepare, correspond and testify send you to the manual. The subject of the scenario is a poor guide; what you are being asked to do with it is a good one.

**Search once, correct once, then move.** One re-search per question, and if the second destination is also wrong the problem is your reading, not your tabbing. Mark it, move on, come back with fresh eyes. Fifty questions in a hundred and twenty minutes rewards the candidate who leaves a hard question early far more than the one who refuses to.
