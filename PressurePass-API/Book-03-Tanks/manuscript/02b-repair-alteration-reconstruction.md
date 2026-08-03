<!-- drafting-notes
Ch 2b: Repairs, Alterations & Reconstruction — replaces Book 2's PCC-2 chapter; API 653
handles repair, alteration, reconstruction, and rerating entirely within its own provisions,
so there is NO ASME PCC-2 and NO ASME B16.5 anywhere in this book. Teaches, in fully original
words: the repair/alteration/reconstruction three-way category boundary; the four-party
authorization chain (repair organization, engineer, Authorized Aboveground Storage Tank
Inspector, owner/operator); rerating (changing a tank's officially recognized operating
parameters, most notably maximum fill height) and its engineer-then-inspector-then-owner/
operator authority-chain sequence; repair methods (patch plate incl. lap-welded patch, weld
buildup, full replacement) matched to damage extent; hot tapping and its minimum-spacing
requirement; post-repair verification (leak/tightness test and/or examination) and the
documentation trail tied to the tank's history file; and the added conditions attached to
unidentified material and to repair-material toughness at the tank's design metal
temperature. Per PP653-DRAFTING-CONVENTIONS.md, each of these real-code claims carries an
inline [VERIFY] plus a SME-PUNCHLIST.md row — this chapter adds six new rows (21-26). No API
653 text is quoted or closely paraphrased anywhere — no "shall be"/"shall not" language, no
reproduced provisions. All scenarios are invented. 30 drill Qs, correct-answer spread: A x8,
B x8, C x7, D x7 (26.7%/26.7%/23.3%/23.3%) — sequence (programmatically verified):
C,D,B,A,B,D,A,C,A,A,C,B,C,C,B,D,A,B,A,C,A,D,D,B,B,D,C,A,B,D — max same-letter run 2; no
repeated 4-letter window anywhere (checked exhaustively). Keyed-longest by a >10%-margin
metric (stripped of [VERIFY] tags): 9/30 = 30.0% (mean key length 78.9 chars vs. mean
distractor 71.8 chars) — two borderline items (Q18, Q28) had a distractor lengthened slightly
to pull them back under the cap after the first self-check flagged 11/30 = 36.7%. Em-dash/
parenthetical asymmetry: 0 keyed-only violations (this chapter uses no em-dashes in any
option line). Absolutes: 0 keyed occurrences vs. 13 distractor occurrences (distractors wrong
on substance). 0 [VERIFY] tags on any distractor line — confirmed by script. Comment stripped
at build.
-->

\newpage

# Chapter 2b · Repairs, Alterations & Reconstruction

Chapter 2 gave you the code's cast of roles and the three ways a tank gets inspected. This
chapter covers what happens once an inspection turns up something that needs fixing: how API
653 distinguishes a repair from an alteration from a full reconstruction, who authorizes each
one, how a tank's operating parameters get formally rerated, and the specific methods and
safeguards the code attaches to that work. API 653 handles all of this internally — there is
no separate repair-methods code standing beside it for this book's scope.

## 2b.1 Repair vs. Alteration — the Core Distinction

**what it is.** A **repair** restores a tank component to a condition suitable for continued
safe operation within its existing design basis — putting back what was lost or damaged
without changing what the component was designed to do. An **alteration** is a physical
change that moves a tank outside its original design envelope, addressed alongside repair
work in API 653's own repair-and-alteration provisions [VERIFY].

**why it matters.** This distinction determines how much engineering scrutiny a piece of
work needs before it can go forward. A like-for-like repair generally proceeds under the
existing design basis; an alteration generally cannot proceed without confirming the change
is engineered to remain safe under the new configuration.

**on the test.** A scenario describing new plate matched to the original thickness and
material, replacing damaged material, is a repair. A scenario describing a new nozzle added
at a location affecting the shell's design basis, or a reconfiguration of the tank's rated
capacity, is reaching toward an alteration.

**memory hook.** **Repair puts the tank back where it was. Alteration moves the goalposts —
and moving goalposts needs engineering sign-off first.**

## 2b.2 Reconstruction — a Third, Larger Category

**what it is.** **Reconstruction** means dismantling a tank, or a major portion of its shell,
and re-erecting it — often at a new location — a distinct category from a routine repair or
alteration, with its own re-derivation of the rebuilt shell's minimum required thickness
[VERIFY]. A reconstructed tank's design values are recalculated fresh rather than simply
carried forward from the tank's prior service history.

**why it matters.** The scope of work involved in taking a tank apart and rebuilding it is
large enough that the code treats it as its own category, not an oversized repair.

**on the test.** A scenario describing a tank dismantled and moved, then re-erected, is
describing reconstruction — not a repair or an alteration performed in place.

**memory hook.** **Reconstruction takes the tank apart and starts its design math over.**

## 2b.3 Who Authorizes What

**the repair organization.** Performs the physical repair, alteration, or reconstruction work
under its own quality and procedure program — the hands doing the cutting, fitting, and
welding on the tank.

**the engineer.** Provides the engineering evaluation whenever work under consideration could
affect the tank's design basis — an alteration by definition, or a repair whose suitability
depends on engineering judgment rather than a straightforward like-for-like restoration.

**the Authorized Aboveground Storage Tank Inspector.** Reviews and confirms that completed
work meets the applicable code requirements before the tank is returned to service — the
sign-off role this book has already established as distinct from physically performing the
work.

**the owner/operator.** Retains overall program responsibility, tying the whole chain
together, just as it does for the inspection program itself.

**on the test.** Match the party to the action: cutting and welding is the repair
organization; judging whether a change is safe is the engineer; confirming the finished work
meets code is the Authorized Aboveground Storage Tank Inspector.

**memory hook.** **Four parties, four jobs: the repair organization does the work, the
engineer judges the design impact, the inspector confirms the code was met, the owner/operator
answers for the whole program.**

\newpage

## 2b.4 Rerating — Changing a Tank's Operating Parameters

**what it is.** **Rerating** means changing a tank's officially recognized operating
parameters — most notably the maximum permitted fill height for a given shell course — from
what its current documentation states [VERIFY]. Before a tank is rerated, an engineering
evaluation must confirm that the tank, in its current actual condition, is genuinely fit to
operate at the new parameters being assigned.

**the authority chain.** The engineer performs the calculation justifying the proposed new
parameters against the tank's current actual condition; the Authorized Aboveground Storage
Tank Inspector confirms that the physical condition found in the field actually supports
operating at the new parameters; the owner/operator formally accepts responsibility for
operating the tank at the new parameters going forward — in that sequence [VERIFY].

**on the test.** A scenario that compresses a rerate into "the owner/operator approved a
higher fill height" is skipping the roles that actually justify and confirm the change.

**memory hook.** **Rerating isn't one signature — it's the engineer's math, the inspector's
confirmation, and the owner/operator's acceptance, in that order.**

## 2b.5 Repair Methods — Matching the Method to the Damage

**what it is.** API 653's repair provisions address a range of methods for returning a
damaged component to serviceable condition — a patch plate sized and welded to cover a
localized area (including a lap-welded patch method with its own thickness and sizing
limits), weld buildup restoring lost thickness directly, and full replacement of a component
such as a shell plate or bottom plate, among others [VERIFY]. Which method applies follows
from the type, extent, and location of the damage found, not from a single default choice.

**why it matters.** A method suited to a small, localized area is not automatically suited
to widespread deterioration across an entire plate, and treating every finding with the same
default method ignores that distinction.

**on the test.** A scenario contrasting a small localized area against damage spread across
an entire plate is testing whether you recognize that the repair method follows from the
damage's extent, not a one-size-fits-all default.

**memory hook.** **The repair method follows the damage — not the other way around.**

## 2b.6 Hot Tapping — Adding a Connection Without Draining the Tank

**what it is.** **Hot tapping** is installing a new connection into a tank shell or an
existing nozzle while the tank remains in service, using specific procedures API 653's repair
provisions address directly, including a required minimum spacing between the new connection
and any existing nozzle already in place [VERIFY].

**why it matters.** Hot tapping avoids the cost and downtime of draining a tank just to add a
connection, but the tank remaining full while new metal is cut and welded introduces its own
risks that a controlled procedure is built to manage.

**on the test.** A scenario describing a new connection being added to a tank shell while the
tank remains full and in service is describing hot tapping, not a routine out-of-service
repair.

**memory hook.** **Hot tapping adds a connection without ever draining the tank.**

\newpage

## 2b.7 Confirming the Repair Holds — Testing After the Work

**what it is.** Once repair, alteration, or reconstruction work is complete, a
hydrostatic or comparable leak/tightness test, examination methods appropriate to the work
performed, or both together, confirm that the affected boundary actually holds — rather than
simply trusting that the procedure was followed correctly on paper [VERIFY]. Which
verification method or combination applies depends on the specific work performed.

**why it matters.** A completed weld can look sound and still leak, or still contain a flaw
invisible without directed examination — testing and inspection close that gap directly.

**on the test.** A scenario weighing whether a completed patch or weld buildup needs a
leak/tightness test, an examination method, or both is testing whether you recognize that
the applicable verification follows from the specific work performed, not a single blanket
rule.

**memory hook.** **The paperwork isn't proof the repair holds — the test and the examination
are.**

## 2b.8 The Documentation Trail

**what belongs in the record.** Repair, alteration, and reconstruction work should add the
scope of work performed, the materials used, the examination and test results, and
confirmation of code compliance to that specific tank's ongoing history file — including
nameplate updates where the work affects information the nameplate carries [VERIFY].

**why it stays with the tank.** A future inspection or suitability-for-continued-service
determination depends on knowing the tank's full repair and alteration history to correctly
judge its current condition — a repair record that isn't tied to the tank's own file is
effectively invisible to the next inspector who needs it.

**on the test.** A scenario describing an inspector who cannot find a tank's repair history
is testing whether you recognize the documentation gap as the actual defect being described.

**memory hook.** **A repair no one can find in the tank's file might as well not have
happened.**

## 2b.9 Unidentified Materials in a Repair

**what it is.** Using material without documented certification or traceable origin — an
**unidentified material** — in a repair or alteration is a topic API 653 addresses directly
as tested content [VERIFY]. Because an unidentified material's actual properties, such as
its strength and toughness, are not confirmed the way a certified material's are, the code
attaches added conditions to using it rather than treating it identically to material with
known, documented properties.

**why it matters.** A repair built on material whose real properties are unknown can quietly
undermine the very condition the repair was meant to restore, which is why this practice
carries its own added scrutiny.

**on the test.** A scenario describing a patch cut from material with no material
certification on file is testing whether you recognize unidentified material as a
conditioned practice, not a routine default choice.

**memory hook.** **Unverified material only goes into a repair under added conditions — never
as the default choice.**

## 2b.10 Toughness Requirements for Repair Material

**what it is.** Repair and alteration material must have toughness appropriate to the tank's
design metal temperature — the same underlying concern about resisting brittle fracture that
this book's impact-testing calculation station addresses for new construction, applied here
to material selected for a repair [VERIFY].

**why it matters.** A repair performed with material that lacks adequate toughness at the
tank's actual design metal temperature can reintroduce the very brittle-fracture risk the
original design was built to avoid, even if the repair otherwise looks sound.

**on the test.** A scenario describing replacement material selected without regard to the
tank's design metal temperature is testing whether you recognize the toughness gap that
scenario is quietly describing.

**memory hook.** **A repair patch has to survive the cold day, not just the average one.**

\newpage

## Chapter 2b Drill

**Q1.** How does this chapter distinguish a "repair" from an "alteration," conceptually?
A. A repair is said to increase a tank's rated fill height regardless of scope
B. A repair and an alteration are said to be treated identically under the code
C. A repair restores the tank component within its original design basis, unchanged
D. A repair is said to require a full re-fabrication of the entire tank shell

**Q2.** What generally qualifies a physical change to a tank as an "alteration" rather than a "repair," per this chapter?
A. Using a different coating color on the newly repaired area
B. Performing the same work faster than it was originally scheduled to run
C. The work being performed by a different crew than the original erector's own
D. The change moves the tank outside its own original design envelope

**Q3.** A corroded section of shell plate is replaced with a like-for-like plate matching the original material and thickness — no change to rated conditions. Per this chapter's distinction, is this a repair or an alteration?
A. An alteration, since any welding is said to automatically alter original condition
B. A repair, since it restores original condition and changes no rated parameter
C. Neither, since like-for-like plate replacement is said to count as routine maintenance
D. An alteration, since the replacement plate came from a different heat number

**Q4.** What distinguishes "reconstruction" from a routine repair, according to this chapter?
A. Reconstruction involves dismantling and re-erecting a tank, with rebuilt shell values recalculated fresh
B. Reconstruction is said to require no engineering evaluation of any kind
C. Reconstruction is said to apply only to tanks smaller than a stated diameter
D. Reconstruction is a term this chapter uses interchangeably with "alteration"

**Q5.** A scenario describes a tank dismantled, moved to a new location, and re-erected. What does this chapter say the tank's rebuilt design values are based on?
A. Values simply carried forward unchanged from the tank's prior service history
B. Values recalculated fresh, rather than carried forward from prior service history
C. Values that reconstruction is said to exempt from any recalculation at all
D. Values fixed permanently at whatever they were at original construction

**Q6.** Why does this chapter say the code treats reconstruction as its own category rather than an oversized repair?
A. Because reconstruction is limited to tanks that have never previously been inspected
B. Because reconstruction is said to require no engineer involvement whatsoever
C. Because reconstruction and alteration are treated as fully identical categories
D. Because the scope of dismantling and rebuilding a tank is large enough to warrant its own category

**Q7.** What is the repair organization's role in this chapter's authorization concept?
A. Performing the physical repair, alteration, or reconstruction work on the tank
B. Retaining overall program responsibility across the entire facility
C. Reviewing completed work to confirm it meets code before return to service
D. Approving the engineering basis for a rerate before that rerate takes effect

**Q8.** When is an engineer's evaluation called for, per this chapter's authorization concept?
A. Mainly after the Authorized Aboveground Storage Tank Inspector has already signed off
B. Mainly for repairs performed specifically on carbon steel tank shells
C. Whenever the work under consideration could affect the tank's design basis
D. Mainly when the repair organization itself happens to request it voluntarily

**Q9.** What is the Authorized Aboveground Storage Tank Inspector's role in this chapter's authorization concept?
A. Reviewing completed work to confirm it meets code before return to service
B. Setting the facility's overall corrosion-allowance policy for every tank
C. Performing the physical cutting and welding work on the tank shell itself
D. Approving purchase orders for replacement material used on the tank

**Q10.** According to this chapter's memory hook, how many distinct parties does the repair/alteration authorization chain involve, and what does each one do?
A. Four parties: the repair organization builds it, the engineer judges it, the inspector confirms it, the owner/operator answers for it
B. Two parties: the owner/operator decides, and the repair organization executes
C. Three parties, with the engineer and inspector performing an identical role
D. One party: the Authorized Aboveground Storage Tank Inspector, acting alone throughout

**Q11.** What does "rerating" a tank generally mean, per this chapter?
A. Renaming the tank within the facility's own equipment numbering system
B. Adding a redundant support to physically increase the tank's mechanical rating
C. Changing the tank's officially recognized operating parameters, such as maximum fill height
D. Replacing the entire tank shell with new plate of a higher design class

**Q12.** What must be confirmed before a tank is rerated, per this chapter?
A. That the rerate request originated from the repair organization itself
B. That the tank's current actual condition is genuinely fit to operate at the new parameters
C. That the tank has rarely previously undergone any repair of any kind
D. That the tank's original design basis was understated at the time of fabrication

**Q13.** According to this chapter's rerating authority chain, which role performs the calculation justifying proposed new operating parameters against the tank's current actual condition?
A. The Authorized Aboveground Storage Tank Inspector, acting alone
B. The owner/operator
C. The engineer
D. The repair organization's front-office staff

**Q14.** After the engineer's calculation, which role confirms that the physical condition found in the field actually supports the new operating parameters?
A. The repair organization
B. The original tank fabricator
C. The Authorized Aboveground Storage Tank Inspector
D. A regional government inspector

**Q15.** A scenario compresses a rerate into "the owner/operator approved a higher fill height," with no mention of an engineering calculation or a field confirmation. What is this chapter's caution about that framing?
A. It correctly reflects the complete rerating authority chain
B. It skips the roles that actually justify and confirm the change
C. It applies to temperature-related rerates, not fill-height rerates
D. It is irrelevant, since rerating is not distinguished from a routine repair

**Q16.** What does this chapter say determines which repair method applies to a given finding?
A. Whichever method the repair organization used most recently at that facility
B. A single default method applied identically regardless of the damage
C. The calendar date on which the damage was first discovered
D. The type, extent, and location of the damage found

**Q17.** Why does this chapter caution against applying the same default repair method to every finding?
A. Because a method suited to a small, localized area isn't automatically suited to widespread damage
B. Because API 653 recognizes only one repair method for shell plates
C. Because repair methods are said to be interchangeable regardless of damage extent
D. Because localized and widespread damage are said to require identical documentation only

**Q18.** A scenario contrasts a small localized thinned area against corrosion spread across an entire plate. What is this scenario testing?
A. Whether the tank qualifies for reconstruction instead of repair
B. Whether the repair method follows the damage's extent rather than a fixed default
C. Whether hot tapping is the appropriate method for either situation
D. Whether the owner/operator alone selects the method without any further review

**Q19.** What is hot tapping, as this chapter describes it?
A. Installing a new connection into a tank shell or nozzle while the tank remains in service
B. Draining a tank fully before installing any new nozzle connection
C. A synonym this chapter uses interchangeably with reconstruction
D. A method reserved exclusively for repairing a tank's roof

**Q20.** What does this chapter say hot tapping requires regarding an existing nozzle already in place?
A. Removal of the existing nozzle before the new connection may be installed
B. No spacing requirement at all, provided both connections serve the same service
C. A required minimum spacing between the new connection and the existing nozzle
D. Relocation of the existing nozzle to a different shell course entirely

**Q21.** Why does this chapter say hot tapping introduces its own risks, despite avoiding the need to drain the tank?
A. Because the tank remaining full while new metal is cut and welded carries inherent risk
B. Because hot tapping is said to eliminate the need for any welding procedure
C. Because hot tapping is said to be prohibited outright under API 653
D. Because hot tapping is said to apply only to tanks storing non-flammable product

**Q22.** Why does a hydrostatic or comparable leak/tightness test get applied after tank repair or alteration work is completed, per this chapter?
A. To replace the need for any documentation covering the repair once closed out
B. To measure the tank's remaining corrosion allowance at that location
C. To determine the original heat number of the replacement material used
D. To confirm the affected boundary actually holds, rather than trusting the procedure alone

**Q23.** According to this chapter, does the same verification method apply to every completed repair regardless of the work performed?
A. Yes, a single fixed test method is said to apply in every case
B. Yes, but only for repairs performed specifically on a tank's bottom
C. No, verification is said to be optional whenever the owner/operator prefers to skip it
D. No, the applicable verification follows from the specific work performed

**Q24.** What should a tank's repair, alteration, or reconstruction documentation generally include?
A. A bare summary statement that the work was "completed successfully," with nothing more
B. The scope of work, materials used, test/examination results, and code-compliance confirmation
C. The repair organization's internal invoice number alone, with nothing else recorded
D. The date the work order was issued, and nothing further

**Q25.** Why does this chapter emphasize that repair documentation should stay tied to the tank's own history file?
A. Documentation filed separately is said to be destroyed by law after a fixed period
B. A future evaluation depends on the tank's full repair history to judge its condition
C. Repair documentation is said to have no bearing on any future inspection decision
D. Only rerating documentation is said to need retention; repair records apparently do not

**Q26.** What is an "unidentified material," as this chapter uses the term in a repair context?
A. A material whose properties are confirmed but whose supplier is no longer in business
B. A synonym this chapter uses interchangeably with "reconstruction material"
C. A material reserved exclusively for use in hot-tap connections
D. Material without documented certification or traceable origin

**Q27.** Why does this chapter say using unidentified material in a repair carries added scrutiny?
A. Because unidentified material is said to always outperform certified material in service
B. Because the code is said to prohibit unidentified material from ever being discussed on the exam
C. Its actual strength and toughness properties are not confirmed the way certified material's are
D. Because unidentified material is said to be interchangeable with hot-tap connections specifically

**Q28.** A scenario describes a patch cut from plate with no material certification on file. What is this scenario testing?
A. Whether unidentified material is a conditioned practice rather than a routine default choice
B. Whether the patch automatically qualifies as an alteration rather than a repair
C. Whether the owner/operator alone may waive the certification requirement informally, without review
D. Whether the patch is exempt from any documentation requirement whatsoever

**Q29.** What must repair and alteration material have, appropriate to the tank's design metal temperature, per this chapter?
A. A coating rated for the tank's stored product specifically
B. Adequate toughness to resist brittle fracture
C. A thickness identical to the tank's thickest existing shell course
D. A weld procedure qualified only under postweld heat treatment

**Q30.** Why does this chapter caution against selecting repair material without regard to the tank's design metal temperature?
A. Because design metal temperature is said to apply only to new-construction material
B. Because material selection is said to have no bearing on brittle fracture risk
C. Because repair material is said to be exempt from any toughness requirement by definition
D. It can reintroduce the brittle-fracture risk the original design was built to avoid

### Answer key

**Q1: C** — A repair restores the tank component within its original design basis, unchanged.
**Q2: D** — An alteration moves the tank outside its own original design envelope.
**Q3: B** — Like-for-like restoration within the existing design basis is a repair, not an alteration.
**Q4: A** — Reconstruction involves dismantling and re-erecting a tank, with rebuilt shell values recalculated fresh.
**Q5: B** — A reconstructed tank's design values are recalculated fresh rather than carried forward from prior service.
**Q6: D** — The scope of dismantling and rebuilding a tank is large enough that the code treats it as its own category.
**Q7: A** — The repair organization performs the physical work under its own program.
**Q8: C** — An engineer's evaluation is called for whenever the work could affect the tank's design basis.
**Q9: A** — The Authorized Aboveground Storage Tank Inspector reviews and confirms completed work meets code before return to service.
**Q10: A** — Four parties: the repair organization does the work, the engineer judges design impact, the inspector confirms code compliance, the owner/operator answers for the program.
**Q11: C** — Rerating changes a tank's officially recognized operating parameters, such as maximum fill height.
**Q12: B** — An engineering evaluation must confirm the tank's current condition genuinely supports the new parameters.
**Q13: C** — The engineer performs the calculation justifying the proposed new parameters against the tank's current condition.
**Q14: C** — The Authorized Aboveground Storage Tank Inspector confirms the field condition actually supports the new parameters.
**Q15: B** — Compressing a rerate into a single generic approval skips the engineering justification and field confirmation the authority chain requires.
**Q16: D** — The applicable repair method follows from the type, extent, and location of the damage found.
**Q17: A** — A method suited to a small, localized area is not automatically suited to widespread deterioration.
**Q18: B** — The scenario tests whether a candidate recognizes the repair method follows the damage's extent, not a fixed default.
**Q19: A** — Hot tapping installs a new connection into a tank shell or nozzle while the tank remains in service.
**Q20: C** — Hot tapping requires a minimum spacing between the new connection and any existing nozzle already in place.
**Q21: A** — The tank remaining full while new metal is cut and welded carries its own inherent risk.
**Q22: D** — A hydrostatic or comparable test confirms the affected boundary actually holds, rather than trusting the procedure alone.
**Q23: D** — The applicable verification method follows from the specific work performed, not a single fixed rule.
**Q24: B** — Documentation should add scope of work, materials, test/examination results, and code-compliance confirmation.
**Q25: B** — A future evaluation depends on the tank's full repair history being on file to judge its condition.
**Q26: D** — Unidentified material is material without documented certification or traceable origin.
**Q27: C** — An unidentified material's actual strength and toughness properties are not confirmed the way certified material's are.
**Q28: A** — The scenario tests whether unidentified material is recognized as a conditioned practice, not a routine default.
**Q29: B** — Repair and alteration material must have toughness adequate to resist brittle fracture at the design metal temperature.
**Q30: D** — Selecting material without regard to design metal temperature can reintroduce the original brittle-fracture risk.

\newpage
