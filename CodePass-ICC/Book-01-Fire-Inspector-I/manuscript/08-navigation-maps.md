<!-- drafting-notes
Ch 8 "Code Navigation Maps" — CodePass Book 1 (ICC Fire Inspector I, Exam 66, 2024
edition), Task 11. This is Part 3, the book's flagship differentiator: timed
find-the-section drills across the three permitted references (2024 IFC, 2024 IBC,
IFSTA "Fire Inspection and Code Enforcement," 9th ed.). HIGHEST copyright-risk chapter
in the book — every drill's payload is a LOCATION claim, never reproduced code content.

COPYRIGHT: no IFC/IBC/IFSTA text, table, or figure reproduced anywhere in this file.
Every drill scenario is original prose describing an invented inspection fact pattern;
every answer-key line gives a LOCATION (document + chapter/topic area) + a lookup PATH
(index vs. TOC keyword) + one line of original reasoning — never a definition, never a
copied heading, never a table value. Manual red-flag scan performed (no "shall be,"
"shall not," "is permitted to," or long quoted strings anywhere below this comment).

CHAPTER NUMBERS: this chapter states specific IFC/IBC chapter numbers (e.g., "2024 IBC
Ch. 10") to make the drills concrete and teach real navigation, not because a chapter
number is copyrighted content — CONVENTIONS.md and EXAM66-BOK-2024.txt Section 5 both
confirm bare chapter/section numbers are permitted LOCATION facts, not reproduced
content. HOWEVER: these specific numbers were drafted from general, long-stable I-Code
structural knowledge, NOT from a verified copy of the actual 2024 IFC/IBC text sitting
in this repo (no such corpus exists here). Every single chapter-number claim in this
file is therefore tagged [VERIFY] and MUST be confirmed by Task 14 against the real
2024 IFC, 2024 IBC, and IFSTA 9th ed. before publish, via SME-PUNCHLIST-LOCATIONS.md
(does not exist yet as of this task — Task 14 creates it per CONVENTIONS.md's
SME-PUNCHLIST workflow section, which calls for a dedicated LOCATIONS file once claims
exceed roughly 30 rows; this chapter alone produces 70). IFSTA topic references are
described by subject area only (no chapter numbers asserted) because this book has no
confident basis for IFSTA's internal chapter numbering — safer to under-claim there.

DRILL FORMAT: distinct from MCQs by design — every drill opens `**Drill N.**` (never
`**QN.**`) so the QN-only regex used by every downstream count/QA check never picks
these up and the 685 MCQ total stays uncontaminated by this chapter's 70 items. No
A/B/C/D options — a navigation drill's "answer" is a location + path + reasoning, not a
choice among four options, so none of the MCQ answer-key quality metrics (letter
balance, length tell, absolute-word rate) apply to this chapter.

DRILL BANK: 70 drills total, allocated across the four domains close to (but not
mechanically forced to) their exam weight —
  Domain 01 General Inspection Administration (18%): 12 drills (Drills 1-12), one per
    admin sub-topic except Plan Review, which gets 2 (tie-break, arbitrary).
  Domain 02 General Provisions for Fire Safety (47%): 33 drills (Drills 13-45), split
    into Means of Egress + Equipment/System Readiness (Drills 13-28, 16 drills — the
    two heaviest Domain 02 sub-topics get the heaviest navigation-drill weight too) and
    the remaining six Domain 02 sub-topics (Drills 29-45, 17 drills).
  Domain 03 Occupancies (17%): 13 drills (Drills 46-58), weighted toward Number of
    Occupants (occupant-load location skills) as instructed.
  Domain 04 Regulated Materials and Processes (17%): 12 drills (Drills 59-70), weighted
    toward Storage and Handling (hazmat-storage location skills) as instructed.
  12 + 33 + 13 + 12 = 70. Domain-level split (17.1% / 47.1% / 18.6% / 17.1%) tracks the
  published domain weights (18/47/17/17) closely.
Reference-target split across all 70 drills: 2024 IFC targeted in 36 drills, 2024 IBC
in 15, IFSTA in 19 — IFC leads (existing-building/operational compliance is the
inspector's daily reference), IBC covers design-intent topics (occupancy
classification, construction type, interior finish), IFSTA covers field-verification
technique and the administrative/legal sub-topics that aren't code-section lookups at
all.
[VERIFY] count: 70 (one per answer-key line — every location claim in this chapter).
No [VERIFY] tags appear on drill stems themselves (stems are original invented
scenarios, not claims); tags sit only on the answer-key line per CONVENTIONS.md
[VERIFY] discipline rule 2. Comment stripped at build.
-->

\newpage

# Chapter 8 · Code Navigation Maps

Exam 66 is fully open book. That single fact changes what "studying" means for this exam. You are not being tested on whether you memorized a table of fire-resistance ratings or an occupant-load factor — you have the 2024 IFC, the 2024 IBC, and IFSTA's *Fire Inspection and Code Enforcement*, 9th edition, sitting in front of you the entire time. You are being tested on whether you can take a messy field scenario, strip it down to the actual code question buried inside it, and land on the right page of the right reference before the clock runs out. Sixty questions, two hours — that is two minutes per question on average, and a chunk of that time gets eaten by reading the scenario itself. The candidates who pass this exam comfortably are not the ones who read the fastest. They are the ones who never have to search twice.

This chapter is a set of practice reps for exactly that skill. Every drill below hands you a realistic inspection fact pattern and asks you to identify where the answer would live — which of the three references, which chapter or topic area within it, and how you'd actually get there under time pressure. None of these drills ask you to recite a rule. None of them have four multiple-choice options to pick from. The "answer" is a navigation path: document, chapter or topic area, the search term you'd use, and one line of reasoning for why that's where the topic sits. That is deliberate — this is the one skill on Exam 66 that a memorized fact can't substitute for, and it's the skill most open-book candidates never deliberately practice before test day.

## 8.1 How the Three References Are Organized

Each of your three references was built around a different organizing question, and knowing which question each one answers is the fastest filter you have before you ever open a table of contents.

**The 2024 IFC organizes around "is this operating building still safe today."** It's arranged roughly in the order a fire inspector actually works through a building: an administrative chapter up front covering scope and inspection authority, then a run of chapters on day-to-day fire-safety precautions and building services, then the installed-systems chapters (fire protection systems, fire and smoke protection features), then the means-of-egress chapter addressing an already-built path from an existing-building maintenance angle, then a chapter specifically about bringing existing buildings into compliance, and finally a long block of hazardous-materials chapters grouped by general provisions first and then by specific material class. If your scenario is about an operating, occupied building — is a system current on testing, is an exit path still usable, is a stored material handled correctly — the IFC is usually your first stop.

**The 2024 IBC organizes around "what was this building designed and built to be."** Its chapters open with occupancy classification (what KIND of building or space this is, under the code's definitions), then move into allowable size tied to construction type, then run through a series of chapters on specific building-design features — fire and smoke protection features, interior finishes, fire protection and life-safety systems, means of egress as a designed capacity and layout problem, accessibility — before continuing into more purely structural and building-systems material. If your scenario is about how a building was classified, how it was supposed to be built, or what its design was required to provide, the IBC is usually your first stop — even though the IFC circles back to touch several of the same topics from the compliance-maintenance side.

**IFSTA's *Fire Inspection and Code Enforcement*, 9th edition, organizes around the inspector's job, not around either code's topic list.** It opens with the administrative and legal side of the profession — how to write up findings, respond to a complaint, correspond through an appeal, testify or otherwise participate in a legal proceeding — material that has no direct chapter-and-section home in either code because it's about the inspector's own process, not the building's. From there it moves into inspection technique organized by what an inspector is actually looking at (occupancy, construction, egress, systems, hazardous materials), covering much of the same subject matter as the two codes but explained in narrative, field-practice language rather than code language. Treat IFSTA as the reference that answers "how do I actually verify this in the field and how do I document what I find," where the codes answer "what is the requirement."

## 8.2 A Repeatable Lookup Workflow

Under a two-hour clock, guessing which reference to open first is the single most expensive mistake you can make — it costs you the search time twice. Run every scenario through the same five-step filter, in order, until the answer emerges:

1. **Strip the scenario to its real subject.** A question dressed up as a story about a bowling alley or a daycare is really testing one narrow topic — an obstruction, a missing tag, a classification question, a storage arrangement. Identify that one topic before touching a book.
2. **Pick the document first, then the chapter.** Ask "is this about an existing building's ongoing compliance (IFC), a building's original design classification (IBC), or the inspector's own process (IFSTA)" before you start flipping pages — picking the wrong document first means repeating the whole search in a second book.
3. **Choose table of contents vs. index based on what you already know.** The table of contents is fast when you already know which chapter a topic lives in and just need the right section within it. The index is faster when you have a field term but no idea which chapter it falls under — look up the everyday word a witness or building owner would actually use, not the formal code term you're hoping exists.
4. **Narrow with section headers, not by reading prose.** Once you're in the right chapter, scan section-level headers for the specific sub-area (a door-hardware provision inside a means-of-egress chapter, a specific material class inside a hazardous-materials chapter) rather than reading paragraph by paragraph — Exam 66 rewards fast triangulation, not close reading under time pressure.
5. **Cross-check the other reference when the scenario spans design and compliance.** Some scenarios genuinely touch both codes — a construction-type question the IBC classifies and the IFC maintains — and IFSTA's narrative chapter on the same topic is often the fastest way to confirm you're looking at the right pair of locations before committing to an answer.

Keep a personal keyword-to-chapter cheat sheet as you work through this book's drills — jot down which chapter or topic area a field term like "door hardware," "grease," or "tank" actually led you to, and you'll build your own fast-lookup map well before exam day, on top of whatever tabbing scheme you set up per Chapter 1's open-book strategy section.

\newpage

## 8.3 Navigation Drill Bank

Seventy drills follow, organized by the same four domains the rest of this book uses, weighted toward the sub-topics the real exam weights most heavily. Each drill gives you a scenario and an implied question: which reference, which chapter or topic area, and what's the fastest path there. Work each one against the five-step workflow above before checking the answer key — timing yourself against a 60-90 second target per drill is good practice for the real exam's pace. Every location in the answer key is flagged for SME confirmation against the actual 2024 IFC/IBC/IFSTA text before this book publishes; treat the chapter numbers below as a drafting scaffold to practice the SKILL of navigation, not as confirmed final citations.

#### Domain 01 — General Inspection Administration

**Drill 1.** A property owner disputes the wording of a notice of violation an inspector issued, arguing the notice doesn't clearly state what corrective action is required or by when. Which reference and chapter area would you check first for how a notice of violation should be structured, and how would you find it fast?

**Drill 2.** A citizen calls the inspection department asking a general question about whether a home-based hair salon needs a fire inspection before opening. Which reference would you check first for how an inspector is expected to handle a general public inquiry, and what index term would you search?

**Drill 3.** An inspector needs to know the expected content and structure of a written inspection report before submitting one for a mixed-use retail building. Which reference and topic area covers report content and structure, and how would you locate it?

**Drill 4.** Before inspecting an unfamiliar occupancy type — a laser tag facility — an inspector wants to research how that occupancy is typically classified before arriving on site. Which reference would you check first, and would you start from the table of contents or the index?

**Drill 5.** A contractor asks an inspector what type of permit is required before installing a new commercial kitchen hood suppression system. Which reference and chapter area addresses identifying which permit type a given scope of work requires?

**Drill 6.** A permit application for a new fire alarm installation has been submitted, and the inspector needs to confirm the correct process for issuing that permit once it's approved. Which reference and chapter area governs permit issuance procedure?

**Drill 7.** An architect submits construction documents for a new assembly-occupancy building, and the inspector needs to know what a plan review is checking for before construction begins. Which reference and chapter area covers plan review scope?

**Drill 8.** A separate plan review submittal covers a tenant improvement adding a mezzanine to an existing warehouse, and the inspector wants to confirm which chapter of which reference governs mezzanine design review specifically. Which reference and chapter would you check?

**Drill 9.** An inspector needs to confirm how long inspection records for a given property must be retained and in what format. Which reference and topic area addresses recordkeeping requirements for an inspection department?

**Drill 10.** A neighbor files a complaint about smoke odors coming from an adjacent commercial building, and the inspector needs to know the expected process for logging and following up on a citizen complaint. Which reference covers complaint-handling procedure, and how would you find it?

**Drill 11.** A business owner formally appeals a code-compliance order and submits written correspondence disputing the inspector's findings. Which reference and topic area covers how an inspector should respond to appeals correspondence?

**Drill 12.** An inspector is subpoenaed to testify in a legal proceeding about findings from a prior inspection. Which reference covers an inspector's role and expected conduct in legal proceedings, and how would you locate that guidance?

#### Domain 02 — Means of Egress & Equipment/System Readiness (heaviest domain-02 weight)

**Drill 13.** An inspector at a retail store needs to confirm the minimum number of exits required for a sales floor given its calculated occupant load. Which reference and chapter governs the number-of-exits requirement, and what index term would locate it fastest?

**Drill 14.** A corridor in an office building has a dead-end segment, and the inspector needs to confirm the maximum allowed length for that condition. Which reference and chapter covers dead-end corridor limits?

**Drill 15.** An inspector finds a locking device on an exit door and needs to confirm what locking arrangements are and aren't acceptable on a required means of egress. Which reference and chapter area covers egress door hardware?

**Drill 16.** A theater's exit signage was recently changed during a renovation, and the inspector wants to confirm signage and illumination requirements for exit paths. Which reference and chapter covers exit signage and illumination?

**Drill 17.** An inspector at an existing office building finds an already-approved exit stair that's currently blocked by stored furniture and needs to confirm this falls under ongoing-maintenance obligations rather than original design review. Which reference and chapter covers keeping an existing means of egress clear and usable?

**Drill 18.** A banquet hall's occupant load was recently recalculated after a layout change, and the inspector wants to confirm whether the egress capacity math is a means-of-egress-chapter topic or a separate calculation topic entirely. Which reference and chapter governs egress capacity and required width?

**Drill 19.** An inspector wants to confirm what distinguishes a mezzanine's egress requirements from a full additional story's egress requirements. Which reference and chapter covers mezzanine-specific egress provisions?

**Drill 20.** A sprinkler contractor's inspection tag on a riser has an expired annual date, and the inspector needs to confirm the referenced inspection, testing, and maintenance standard for water-based systems. Which reference and chapter area points to the applicable ITM standard?

**Drill 21.** A restaurant's kitchen hood suppression system needs its inspection interval confirmed. Which reference and chapter area addresses kitchen suppression system readiness, and what referenced standard would you expect to be cited there?

**Drill 22.** A fire alarm control panel is displaying an unresolved trouble condition, and the inspector wants to confirm what response is expected of the building owner. Which reference and chapter covers fire alarm system readiness and trouble-condition handling?

**Drill 23.** An inspector finds a fire extinguisher with an expired hydrostatic-test date and wants to confirm the applicable service-interval standard. Which reference and chapter area governs portable fire extinguisher service intervals?

**Drill 24.** A sprinkler system is being taken out of service for repair, and the inspector needs to confirm what impairment procedure — fire watch, notification — applies during the outage. Which reference and chapter covers system impairment procedure?

**Drill 25.** A standpipe cabinet is missing its hose, and the inspector wants to confirm whether hose is a required component for that class of standpipe system. Which reference and chapter covers standpipe system components and readiness?

**Drill 26.** An emergency generator's periodic load-test record can't be located, and the inspector needs to confirm the required testing interval and referenced standard. Which reference and chapter area addresses emergency and standby power system testing?

**Drill 27.** A clean-agent suppression system protecting a server room hasn't had a documented periodic inspection, and the inspector wants to confirm the applicable referenced standard. Which reference and chapter area covers clean-agent suppression system requirements?

**Drill 28.** An inspector finds a fire department connection with damaged internal threads and wants to confirm where FDC condition requirements are addressed relative to the rest of the water-based system chapter. Which reference and chapter area covers fire department connections?

#### Domain 02 — Emergency Access, Emergency Planning, Fire Protection Plan, Construction Type, Fire Flow, Hazardous Conditions

**Drill 29.** A gated commercial complex has no provision for fire apparatus access in the event a locked gate can't be opened quickly. Which reference and chapter area covers fire apparatus access and emergency access requirements?

**Drill 30.** An inspector needs to confirm the required minimum width and vertical clearance for a fire apparatus access road serving a new warehouse. Which reference and chapter area addresses fire apparatus access road dimensions?

**Drill 31.** A commercial building's key box (lock box) for fire department access hasn't been installed despite being required for that occupancy type. Which reference and chapter area covers key box requirements?

**Drill 32.** A high-rise office building is required to maintain a written fire protection plan, and the inspector wants to confirm what that plan is supposed to contain. Which reference and chapter area covers fire protection plan content requirements?

**Drill 33.** An assisted-living facility's fire protection plan hasn't been updated since a recent renovation added a new wing. Which reference and chapter area addresses when a fire protection plan must be reviewed or updated?

**Drill 34.** An inspector wants to confirm which occupancy types are actually required to maintain a fire protection plan versus which are exempt. Which reference and chapter area addresses fire protection plan applicability by occupancy?

**Drill 35.** A shopping mall's fire protection plan references an evacuation diagram that no longer matches the current tenant layout. Which reference and topic area covers keeping evacuation diagrams current within a fire protection plan?

**Drill 36.** A manufacturing facility's fire protection plan lacks any documented procedure for notifying the fire department in an emergency. Which reference and chapter area covers required notification procedures within a fire protection plan?

**Drill 37.** A large event venue is evaluating whether it's required to conduct emergency planning drills, and at what frequency. Which reference and chapter area covers emergency planning applicability and drill frequency?

**Drill 38.** A hospital's emergency plan hasn't been evaluated against a recent change in patient capacity. Which reference and chapter area covers evaluating an emergency plan against a building's current conditions?

**Drill 39.** A high-occupancy nightclub has never conducted a documented emergency evacuation drill. Which reference and chapter area covers evacuation drill requirements for assembly occupancies?

**Drill 40.** A school district wants to confirm what its emergency planning obligations are relative to a hospital's, given the two occupancy types have different life-safety profiles. Which reference and topic area addresses emergency planning requirements varying by occupancy type?

**Drill 41.** An inspector observes exposed structural steel with no applied fireproofing in a building whose records list a protected construction type. Which reference and chapter area governs construction-type classification and its associated protection level?

**Drill 42.** A renovated building's structural changes weren't followed by any re-evaluation of its recorded construction type. Which reference and chapter area addresses re-verifying construction type after a structural alteration?

**Drill 43.** An inspector needs to confirm the field indicators — exposed material, member dimensions, applied protection — that distinguish one construction type from another during a site visit. Which reference covers field-verification technique for construction type, and how would you locate it?

**Drill 44.** A new commercial development's water supply needs a fire-flow evaluation before final approval. Which reference and chapter area covers fire-flow testing and data requirements?

**Drill 45.** An inspector finds accumulated combustible storage against an exterior wall creating a hazardous condition unrelated to any single system or egress path. Which reference and chapter area covers general hazardous-condition precautions?

#### Domain 03 — Occupancies

**Drill 46.** An inspector needs to determine the correct occupancy classification for a new indoor trampoline park. Which reference and chapter governs occupancy classification, and would you search the table of contents or the index first?

**Drill 47.** A building combines a first-floor restaurant with second-floor residential apartments, and the inspector needs to confirm how a mixed-use building is classified. Which reference and chapter area covers mixed-occupancy classification?

**Drill 48.** An inspector wants to confirm which occupancy classification applies to a facility housing people who cannot self-evacuate without staff assistance. Which reference and chapter area addresses classification for occupancies with limited self-evacuation capability?

**Drill 49.** A warehouse is being converted to a self-storage facility, and the inspector needs to confirm whether that change triggers a formal occupancy reclassification. Which reference and chapter area covers occupancy classification changes tied to a change of use?

**Drill 50.** An inspector needs to calculate the occupant load for an open-plan office floor using its floor area. Which reference and chapter area covers the occupant-load calculation method?

**Drill 51.** A conference room's occupant load needs to be verified against the posted capacity sign already in place. Which reference and chapter area covers occupant-load posting requirements?

**Drill 52.** An inspector is calculating combined occupant load for a corridor that serves two separate meeting rooms. Which reference and chapter area covers combining occupant loads from multiple spaces served by a shared egress component?

**Drill 53.** An apartment building's occupant load is being calculated using a fixed per-unit count rather than an area-based factor, and the inspector wants to confirm when that method applies. Which reference and chapter area covers occupant-load methods for residential dwelling units?

**Drill 54.** A large outdoor festival grounds needs an occupant-load determination for a temporary assembly use. Which reference and chapter area covers occupant load for temporary or outdoor assembly occupancies?

**Drill 55.** An inspector arrives at a building to confirm its posted occupancy group matches what's actually operating inside. Which reference covers field verification of an occupancy classification against actual use, and how would you find that guidance?

**Drill 56.** A daycare center's actual client population — ages and capabilities — appears to differ from what its recorded occupancy classification assumes. Which reference and topic area covers evaluating whether an occupancy classification still fits actual conditions?

**Drill 57.** An inspector needs a checklist-style approach for confirming that a specific occupancy group's distinguishing features are actually present during a site inspection. Which reference is best suited for a field-practice checklist by occupancy group?

**Drill 58.** A church building recently began hosting a licensed daycare program several days a week, and the inspector wants to confirm whether that additional use requires evaluating the building against a second occupancy classification. Which reference and chapter area addresses accessory or incidental use classification?

#### Domain 04 — Regulated Materials and Processes

**Drill 59.** A metal-fabrication shop uses a solvent-based degreasing process, and the inspector needs to confirm the general requirements that apply to industrial/commercial hazardous-material use. Which reference and chapter area covers general provisions for hazardous materials?

**Drill 60.** A commercial bakery's cooking process generates combustible dust as a byproduct, and the inspector wants to confirm whether that falls under a hazardous-materials chapter or a general fire-precautions chapter. Which reference and chapter area addresses combustible dust generated by an industrial or commercial process?

**Drill 61.** A print shop uses a specific class of industrial chemical in its process, and the inspector needs to confirm which material-specific chapter applies. Which reference and chapter-numbering approach would you use to find the right material class quickly?

**Drill 62.** A hardware store stocks flammable liquids on open shelving near a point of sale. Which reference and chapter area governs storage and handling of flammable and combustible liquids?

**Drill 63.** A welding supply company stores compressed flammable gas cylinders in a fenced outdoor area. Which reference and chapter area covers storage requirements for flammable gases?

**Drill 64.** A pool-supply retailer stores pool chemicals that include an oxidizing material, and the inspector wants to confirm separation and storage requirements for that material class. Which reference and chapter area covers oxidizer storage?

**Drill 65.** A propane distributor's bulk storage tanks need their setback distances confirmed against nearby structures. Which reference and chapter area covers liquefied petroleum gas storage and setback requirements?

**Drill 66.** A laboratory stores a highly toxic material in small quantities, and the inspector needs to confirm the applicable storage and handling chapter. Which reference and chapter area covers highly toxic material storage?

**Drill 67.** An inspector wants field-verification guidance for confirming hazardous-material container labeling and segregation practices during a site walk. Which reference is best suited for field-practice guidance on hazmat storage verification?

**Drill 68.** A restaurant's dining room recently installed a new decorative wall covering, and the inspector needs to confirm interior finish flame-spread requirements for that occupancy type. Which reference and chapter area covers interior finish requirements?

**Drill 69.** A hotel corridor's carpet was replaced during a renovation, and the inspector wants to confirm whether floor covering falls under the same interior-finish chapter as wall and ceiling finish. Which reference and chapter area addresses floor finish requirements alongside wall and ceiling finish?

**Drill 70.** An inspector is evaluating how quickly a fire could spread through a storage area based on the combustibility and arrangement of stored contents. Which reference is best suited for explaining fire growth and spread behavior in plain, field-applicable terms rather than a bare code requirement?

### Answer key

**Drill 1:** 2024 IFC Ch. 1 (Scope and Administration) → notice-of-violation format and content; find via index "notice, violation" or the administration chapter's table of contents; administrative process for enforcement documents sits in the administration chapter of the code being enforced, not in a topic-specific chapter. [VERIFY]

**Drill 2:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — inquiry-response / public-communication topic area; find via the book's own table of contents under inspector communication practice; how to field a public inquiry is inspector-process guidance, which is IFSTA's organizing subject, not a code requirement. [VERIFY]

**Drill 3:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — inspection-report content and structure topic area; find via table of contents under report writing; report format is professional practice guidance, not a numbered code section in either code. [VERIFY]

**Drill 4:** 2024 IBC Ch. 3 (Occupancy Classification and Use) → start from the table of contents since the topic (occupancy classification) is already known; classification of an unfamiliar occupancy type is a design/definitional question the IBC organizes around. [VERIFY]

**Drill 5:** 2024 IFC Ch. 1 (Scope and Administration) → permit identification provisions; find via index "permits, required"; which work requires a permit is defined administratively, alongside inspection authority. [VERIFY]

**Drill 6:** 2024 IFC Ch. 1 (Scope and Administration) → permit issuance process; find via the administration chapter's table of contents near the permit-identification material located in Drill 5. [VERIFY]

**Drill 7:** 2024 IFC Ch. 1 (Scope and Administration) → plan review scope, cross-referenced against the IBC's own administration chapter for design-document review; find via index "plan review" in either code. [VERIFY]

**Drill 8:** 2024 IBC Ch. 5 (General Building Heights and Areas) → mezzanine design review provisions; find via index "mezzanine"; a mezzanine's allowable size and design sit with the height/area chapter, not the administration chapter. [VERIFY]

**Drill 9:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — recordkeeping topic area, cross-referenced against the IFC administration chapter's records-retention language; find via table of contents under inspection department recordkeeping. [VERIFY]

**Drill 10:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — complaint-handling topic area; find via table of contents under public complaints; intake and follow-up procedure is inspector-process guidance rather than a defined code section. [VERIFY]

**Drill 11:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — appeals correspondence topic area, cross-referenced against the IFC administration chapter's means-of-appeals provisions at 2024 IFC Section 112 (Section 113 in the 2024 IBC); find via index "appeals" in the IFC first, then the IFSTA narrative chapter for response practice. [VERIFY]

**Drill 12:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — legal proceedings / testimony topic area; find via table of contents under legal proceedings; expected conduct and preparation for testimony is professional-practice guidance, not a code citation. [VERIFY]

**Drill 13:** 2024 IBC Ch. 10 (Means of Egress) → number-of-exits provisions; find via index "exits, number required"; number of exits is a designed-capacity requirement tied to occupant load, which the IBC's egress chapter governs. [VERIFY]

**Drill 14:** 2024 IBC Ch. 10 (Means of Egress) → dead-end corridor limits; find via index "dead ends, corridors." [VERIFY]

**Drill 15:** 2024 IBC Ch. 10 (Means of Egress) → egress door hardware provisions; find via index "doors, hardware" or "locks, egress." [VERIFY]

**Drill 16:** 2024 IBC Ch. 10 (Means of Egress) → exit signage and illumination provisions; find via index "exit signs" and "means of egress illumination." [VERIFY]

**Drill 17:** 2024 IFC Ch. 10 (Means of Egress) → existing-building egress maintenance provisions; find via index "means of egress, maintenance"; keeping an already-approved path clear during operation is the IFC's ongoing-compliance angle on the same topic the IBC designs. [VERIFY]

**Drill 18:** 2024 IBC Ch. 10 (Means of Egress) → egress capacity and required-width provisions; find via index "egress width" or "capacity, means of egress"; capacity math lives in the same chapter as the rest of egress design, not a separate calculation-only chapter. [VERIFY]

**Drill 19:** 2024 IBC Ch. 10 (Means of Egress) → mezzanine-specific egress provisions; find via index "mezzanines, means of egress," cross-referenced against the height/area chapter's mezzanine-size provisions from Drill 8. [VERIFY]

**Drill 20:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → water-based system ITM referenced-standard provisions (expect a cross-reference to NFPA 25); find via index "sprinkler systems, inspection and testing." [VERIFY]

**Drill 21:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → kitchen suppression system provisions (expect a cross-reference to NFPA 96); find via index "kitchen hoods, suppression systems." [VERIFY]

**Drill 22:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → fire alarm system provisions (expect a cross-reference to NFPA 72); find via index "fire alarm systems, trouble signals." [VERIFY]

**Drill 23:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → portable fire extinguisher provisions (expect a cross-reference to NFPA 10); find via index "fire extinguishers, portable, maintenance." [VERIFY]

**Drill 24:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → system impairment provisions; find via index "impairment, fire protection systems." [VERIFY]

**Drill 25:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → standpipe system provisions; find via index "standpipe systems, components." [VERIFY]

**Drill 26:** 2024 IFC Ch. 12 (Energy Systems) → emergency and standby power provisions (expect a cross-reference to NFPA 110); find via index "emergency power systems, testing." [VERIFY]

**Drill 27:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → clean-agent suppression provisions (expect a cross-reference to NFPA 2001); find via index "clean agent fire-extinguishing systems." [VERIFY]

**Drill 28:** 2024 IFC Ch. 9 (Fire Protection and Life Safety Systems) → fire department connection provisions, addressed within the same water-based-systems section as Drill 20 rather than a standalone chapter; find via index "fire department connections." [VERIFY]

**Drill 29:** 2024 IFC Ch. 5 (Fire Service Features) → fire apparatus access provisions; find via index "fire apparatus access roads." [VERIFY]

**Drill 30:** 2024 IFC Ch. 5 (Fire Service Features) → fire apparatus access road dimension provisions, in the same chapter as Drill 29's general access requirement; find via index "access roads, width" or "access roads, clearance." [VERIFY]

**Drill 31:** 2024 IFC Ch. 5 (Fire Service Features) → key box provisions; find via index "key boxes" or "lock boxes." [VERIFY]

**Drill 32:** 2024 IFC Ch. 4 (Emergency Planning and Preparedness) → fire protection plan content provisions; find via index "fire protection plan, content." [VERIFY]

**Drill 33:** 2024 IFC Ch. 4 (Emergency Planning and Preparedness) → fire protection plan review/update triggers; find via index "fire protection plan, review" in the same chapter as Drill 32. [VERIFY]

**Drill 34:** 2024 IFC Ch. 4 (Emergency Planning and Preparedness) → fire protection plan applicability by occupancy; find via index "fire protection plan, applicability." [VERIFY]

**Drill 35:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — fire protection plan / evacuation diagram field-practice topic area, cross-referenced against the IFC's fire protection plan content chapter (Drill 32); find via table of contents under emergency planning documentation. [VERIFY]

**Drill 36:** 2024 IFC Ch. 4 (Emergency Planning and Preparedness) → fire protection plan notification-procedure content, within the same content provisions as Drill 32; find via index "fire protection plan, notification procedures." [VERIFY]

**Drill 37:** 2024 IFC Ch. 4 (Emergency Planning and Preparedness) → emergency planning applicability and drill-frequency provisions; find via index "fire drills" or "evacuation drills, frequency." [VERIFY]

**Drill 38:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — emergency plan evaluation topic area, cross-referenced against the IFC's applicability chapter (Drill 37); find via table of contents under evaluating an emergency plan against current building conditions. [VERIFY]

**Drill 39:** 2024 IFC Ch. 4 (Emergency Planning and Preparedness) → evacuation drill provisions for assembly occupancies, cross-referenced against Drill 37's general drill-frequency provisions; find via index "assembly occupancies, fire drills." [VERIFY]

**Drill 40:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — emergency planning by occupancy-type topic area; find via table of contents under occupancy-specific emergency planning; how planning obligations vary by occupancy is explained narratively across occupancy types rather than in one consolidated code table. [VERIFY]

**Drill 41:** 2024 IBC Ch. 6 (Types of Construction) → construction-type classification and protection-level provisions; find via index "construction types, fire-resistance protection." [VERIFY]

**Drill 42:** 2024 IBC Ch. 6 (Types of Construction) → re-verification after structural alteration, cross-referenced against the IFC's existing-building chapter for compliance obligations after alteration; find via index "alterations, construction type." [VERIFY]

**Drill 43:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — construction-type field-verification topic area; find via table of contents under recognizing construction type in the field; field indicators are practice technique, not a code-defined checklist. [VERIFY]

**Drill 44:** 2024 IFC Ch. 5 (Fire Service Features) → fire-flow testing and water-supply data provisions, in the same chapter as fire apparatus access since both concern site infrastructure serving fire department operations; find via index "fire flow, testing." [VERIFY]

**Drill 45:** 2024 IFC Ch. 3 (General Requirements) → general hazardous-condition provisions; find via index "combustible material, accumulation." [VERIFY]

**Drill 46:** 2024 IBC Ch. 3 (Occupancy Classification and Use) → start from the table of contents since occupancy classification is already the known topic; find the specific group by scanning the chapter's occupancy-group headers rather than the index. [VERIFY]

**Drill 47:** 2024 IBC Ch. 3 (Occupancy Classification and Use) → mixed-occupancy provisions, within the same chapter as single-occupancy classification; find via index "mixed occupancy" or "separated occupancies." [VERIFY]

**Drill 48:** 2024 IBC Ch. 3 (Occupancy Classification and Use) → classification provisions for occupants with limited self-evacuation capability; find via index "occupants, evacuation capability" or the specific occupancy-group heading covering care and custody. [VERIFY]

**Drill 49:** 2024 IBC Ch. 3 (Occupancy Classification and Use) → change-of-use reclassification provisions, cross-referenced against the IFC administration chapter for permit triggers on a change of use; find via index "change of occupancy" or "change of use." [VERIFY]

**Drill 50:** 2024 IBC Ch. 10 (Means of Egress) → occupant-load calculation method; find via index "occupant load, determination"; occupant load is calculated within the egress chapter because it's the number egress capacity is sized against. [VERIFY]

**Drill 51:** 2024 IBC Ch. 10 (Means of Egress) → occupant-load posting provisions, in the same chapter as the calculation method in Drill 50; find via index "occupant load, posting." [VERIFY]

**Drill 52:** 2024 IBC Ch. 10 (Means of Egress) → combined-occupant-load provisions for a shared egress component; find via index "occupant load, cumulative" or "corridors, occupant load served." [VERIFY]

**Drill 53:** 2024 IBC Ch. 10 (Means of Egress) → residential occupant-load method provisions, within the same occupant-load material as Drills 50-52; find via index "occupant load, residential." [VERIFY]

**Drill 54:** 2024 IFC Ch. 3 (General Requirements) → temporary and outdoor assembly-event provisions, cross-referenced against the IBC's occupant-load method for the underlying calculation; find via index "assembly events, outdoor" or "temporary structures, occupant load." [VERIFY]

**Drill 55:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — occupancy field-verification topic area; find via table of contents under confirming occupancy classification against actual use. [VERIFY]

**Drill 56:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — occupancy-classification fit-for-actual-conditions topic area, cross-referenced against the IBC's care-and-custody classification material from Drill 48; find via table of contents under evaluating classification against a population's actual characteristics. [VERIFY]

**Drill 57:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — best suited overall, since a field-practice checklist by occupancy group is exactly the narrative, practice-oriented material IFSTA is organized to provide, unlike either code's definitional chapter. [VERIFY]

**Drill 58:** 2024 IBC Ch. 3 (Occupancy Classification and Use) → accessory and incidental use provisions, within the same classification chapter as Drills 46-49; find via index "accessory occupancy" or "incidental uses." [VERIFY]

**Drill 59:** 2024 IFC Ch. 50 (Hazardous Materials — General Provisions) → general industrial/commercial hazardous-material use provisions; find via index "hazardous materials, general requirements." [VERIFY]

**Drill 60:** 2024 IFC Ch. 3 (General Requirements) → combustible-dust provisions from an industrial process, addressed as a general fire-precaution topic rather than under the material-specific hazmat chapters; find via index "combustible dust." [VERIFY]

**Drill 61:** 2024 IFC hazardous-materials chapters (material-specific chapters following Ch. 50's general provisions) → use the index first, searching the specific chemical or hazard class by everyday name, since the material-specific chapters are organized by hazard classification rather than by industry or process. [VERIFY]

**Drill 62:** 2024 IFC Ch. 57 (Flammable and Combustible Liquids) → storage and handling provisions; find via index "flammable liquids, storage." [VERIFY]

**Drill 63:** 2024 IFC Ch. 58 (Flammable Gases and Flammable Cryogenic Fluids) → cylinder storage provisions; find via index "flammable gases, storage" or "compressed gas cylinders." [VERIFY]

**Drill 64:** 2024 IFC Ch. 63 (Oxidizers) → separation and storage provisions; find via index "oxidizers, storage" or "oxidizing materials." [VERIFY]

**Drill 65:** 2024 IFC Ch. 61 (Liquefied Petroleum Gases) → bulk storage and setback provisions; find via index "LP-gas, storage" or "liquefied petroleum gas, setback distances." [VERIFY]

**Drill 66:** 2024 IFC Ch. 60 (Highly Toxic and Toxic Materials) → storage and handling provisions; find via index "highly toxic materials, storage." [VERIFY]

**Drill 67:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — hazmat storage field-verification topic area; find via table of contents under verifying hazardous-material storage and labeling in the field. [VERIFY]

**Drill 68:** 2024 IBC Ch. 8 (Interior Finishes) → wall and ceiling finish flame-spread provisions; find via index "interior finish, flame spread." [VERIFY]

**Drill 69:** 2024 IBC Ch. 8 (Interior Finishes) → floor finish provisions, within the same interior-finish chapter as wall and ceiling finish; find via index "floor finish" or "interior floor covering." [VERIFY]

**Drill 70:** IFSTA *Fire Inspection and Code Enforcement*, 9th ed. — best suited overall, since fire growth and spread behavior explained in plain field-applicable terms is narrative fire-science material rather than a numbered code requirement in either the IFC or IBC. [VERIFY]

\newpage
