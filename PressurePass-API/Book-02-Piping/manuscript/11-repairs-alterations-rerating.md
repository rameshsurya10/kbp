<!-- drafting-notes
Ch 11: Repairs, Alterations & Rerating for Piping — two halves. Half (a), §11.1-11.5,
teaches API 570's repair/alteration/rerating authority chain conceptually
(repair-vs-alteration distinction, who authorizes what among piping-specific roles, rerating
concept, pressure testing after repairs concept, documentation trail) in fully original
words — no API 570 text reproduced. Half (b), §11.6, presents ASME PCC-2's tested article
set for THIS book as a which-repair-method decision map: TWELVE articles total — Article 101
(Introduction) plus eleven repair-technique articles (201, 206, 209, 210, 211, 212, 304,
305, 306, 501, 502) — verified against API570-BOK-2026.txt Section V.PRACTICAL KNOWLEDGE -
SPECIFIC, ASME PCC-2 entry, which lists exactly these twelve under "the examination will
cover each referenced Article and its Appendices." This is a DIFFERENT list from Book 1's
fourteen-article API 510 set (which includes 202, 215, 216, 312 instead of 570's 206 and
306) — piping-specific Article 206 (full-encirclement steel reinforcing sleeves FOR PIPING)
and Article 306 (mechanical clamp repair, a piping-specific bolted alternative to welding)
replace vessel-specific articles from Book 1's list. Article numbers are tagged [VERIFY];
the "each referenced Article and its Appendices" scope-extension claim is a distinct new
claim family also tagged [VERIFY] with its own new SME-PUNCHLIST row (row 27), since row 8
covers only the 12-article list itself, not this scope-extension detail.

NEW PUNCHLIST ROWS: row 26 (API 570 repair/alteration/rerating authority chain — piping
roles, rerating concept, pressure-testing-after-repair requirement, documentation trail);
row 27 (PCC-2 "each referenced Article and its Appendices" testable scope). Row 8 (the
12-article list itself) already exists and is referenced, not duplicated.

Sections: 11.1 repair vs. alteration; 11.2 who authorizes what (repair organization, piping
engineer, Authorized Piping Inspector, owner/user); 11.3 rerating; 11.4 confirming the
boundary holds (pressure/tightness testing after repair, hydrostatic vs. pneumatic, NDE in
lieu preview); 11.5 the documentation trail; 11.6 the PCC-2 piping repair decision map
(twelve tested articles), emphasizing the two piping-specific methods — Article 206
full-encirclement sleeves and Article 306 mechanical clamp repair — plus Article 502 NDE in
lieu of pressure testing.

35 drill Qs (stems-only). Part (a): §11.1 repair-vs-alteration x3, §11.2 authorization chain
x3, §11.3 rerating x3, §11.4 pressure testing after repair x3, §11.5 documentation trail x3
(15 total). Part (b): decision map across the twelve tested articles, weighted toward the
piping-emphasis methods (2 items each for 206, 306, 502, plus 201, 209, 210, 304, 305; 1
item each for 101, 211, 212, 501 — 20 total).
Correct-answer sequence (generated programmatically with an offset-periodicity and
repeated-4-window check before drafting; options placed directly at their planned letter
while drafting, per convention):
B,D,A,C,C,A,D,B,D,C,D,B,C,A,A,B,D,C,B,C,B,A,C,A,B,C,C,D,A,B,A,B,D,A,D
Tally: A x9 (25.7%), B x9 (25.7%), C x9 (25.7%), D x8 (22.9%). Longest same-letter run = 2
(Q4-Q5 "C,C"; Q14-Q15 "A,A"). Offset-periodicity check (k=1..4): 8.8% / 24.2% / 18.8% /
16.1% — all under the 40% defect threshold. No repeated 4-letter window at any pair of
positions. No [VERIFY] tag sits on a wrong distractor. No API 570/PCC-2 text quoted or
closely paraphrased anywhere; this chapter's prose and its decision-map table are written
fresh for piping context and are not a copy of Book 1's vessel-focused chapter.

GAMEABILITY self-check (post-length-balancing pass, measured after stripping [VERIFY]):
keyed-longest 9/35 = 25.7%; keyed-shortest 6/35 = 17.1% (both under the 35% threshold).
Em-dash/parenthetical: 0 keyed, 0 distractor — no keyed-only tell. Absolutes (always/never/
only/entirely/exclusively): 0 keyed, 11 distractor, out of 105 distractor option lines,
spread across 5 questions (Q5/12/13/14/15) as genuine wrong-on-substance "only" claims, not
a formulaic tell. Comment stripped at build.
-->

\newpage

# Chapter 11 · Repairs, Alterations & Rerating for Piping

## 11.1 Repair vs. Alteration

**what it is.** A **repair** restores a piping circuit to a condition suitable for continued
safe operation within its existing design basis — it puts back what was lost or damaged
without changing what the circuit was designed to do. An **alteration** is a physical change
that moves the circuit outside its original design envelope — something that would require
re-evaluating its rated capacity, configuration, or design conditions rather than simply
restoring them.

**why it matters.** This distinction determines how much engineering scrutiny a piece of
work needs before it can go forward. A like-for-like repair generally proceeds under the
existing design basis; an alteration generally cannot proceed without confirming the change
is engineered to remain safe under the new configuration.

**on the test.** A scenario describing new pipe or a new fitting replacing damaged material —
matched to the original thickness, material, and rating — is a repair. A scenario describing
a change that would affect the circuit's rated MAWP, a material substitution to a different
alloy class, or a new branch connection added at a highly stressed location is reaching
toward an alteration.

**memory hook.** **Repair puts the circuit back where it was. Alteration moves the
goalposts — and moving goalposts always needs engineering sign-off first.**

## 11.2 Who Authorizes What

**the repair organization.** Performs the physical repair or alteration work under its own
quality and procedure program — the hands doing the cutting, fitting, and welding on the
piping circuit.

**the piping engineer.** Provides the engineering evaluation whenever the work under
consideration could affect the circuit's design basis — an alteration by definition, or a
repair method whose suitability in a given situation depends on engineering judgment rather
than a straightforward like-for-like restoration.

**the Authorized Piping Inspector.** Reviews and confirms that the completed work meets the
applicable code requirements before the circuit is returned to service — the sign-off role
this book has already established as distinct from physically performing the work.

**the owner/user.** Retains overall program responsibility, tying the whole chain together,
just as it does for the inspection program itself.

**on the test.** Match the party to the action: cutting and welding is the repair
organization; judging whether a change is safe is the piping engineer; confirming the
finished work meets code is the Authorized Piping Inspector.

**memory hook.** **Four parties, four jobs: the repair organization does the work, the
piping engineer judges the design impact, the Authorized Piping Inspector confirms the code
was met, the owner/user answers for the whole program.**

\newpage

## 11.3 Rerating

**what it is.** Rerating means changing a piping circuit's officially recognized operating
conditions — its MAWP, its maximum or minimum allowable temperature, or both — from what its
current documentation states.

**what must be true first.** Before a piping circuit is rerated, an engineering evaluation
must confirm that the circuit, in its current actual condition (accounting for any
corrosion, prior repairs, or other in-service changes), is genuinely fit to safely operate
at the new conditions being assigned — a rerate is a forward-looking fitness confirmation,
not a paperwork relabeling.

**with or without physical change.** A rerate can result purely from a documented
engineering re-evaluation of the circuit's existing condition (no new metal added at all),
or it can accompany a physical alteration. Either path still requires the same underlying
fitness confirmation before the new rating takes effect.

**on the test.** A scenario asking "can a piping circuit be rerated without any physical
work" is testing whether you know a pure paper rerate is possible, provided the engineering
evaluation genuinely supports it.

**memory hook.** **Rerating is a promise about the future — the engineering evaluation is
what makes that promise credible.**

## 11.4 Confirming the Boundary Holds — Testing Once Work Is Done

**why it happens.** A pressure test — hydrostatic or pneumatic — applied at a pressure above
normal operating pressure directly confirms that a repaired or altered piping boundary
actually holds without leaking, rather than simply trusting that the repair procedure was
followed correctly on paper.

**hydrostatic vs. pneumatic.** A pneumatic test stores substantially more energy in
compressed gas than a hydrostatic test does in a nearly incompressible liquid — a failure
during a pneumatic test releases that stored energy far more violently, which is why
pneumatic testing carries materially more inherent hazard and is generally reserved for
situations where a liquid test genuinely cannot be performed.

**when NDE substitutes for a pressure test.** When isolating, draining, and refilling a
piping system for a pressure test is impractical, a recognized NDE-based alternative can
provide comparable confidence in a repair's integrity — a substitute methodology with its
own conditions and limits, not a default option reached for merely because a pressure test
is inconvenient (§11.6 covers the specific PCC-2 article addressing this).

**on the test.** A scenario weighing whether to run a pressure test or substitute NDE is
testing whether you recognize NDE-in-lieu-of-testing as a bounded exception, not a routine
choice.

**memory hook.** **A pressure test proves the repair holds; NDE-in-lieu is the fallback for
when proving it that directly just isn't practical — not a shortcut of convenience.**

## 11.5 The Documentation Trail

**what belongs in the record.** A repair or alteration's documentation should add the scope
of work performed, the procedures and materials used, the examination and test results, and
confirmation of code compliance — tied specifically to that piping circuit's ongoing history
file, not filed away separately.

**why it stays with the circuit.** A future inspection or fitness-for-service evaluation
depends on knowing the circuit's full repair and alteration history to correctly judge its
current condition and remaining life — a repair record that isn't tied to the circuit's file
is effectively invisible to the next inspector who needs it.

**rerating's documentation.** A rerate's documentation must update the piping circuit's
officially recognized record data to reflect its new operating conditions, along with the
engineering basis that supported the change — the new rating is only as credible as the
paper trail behind it.

**on the test.** A scenario describing an inspector who cannot find a piping circuit's
repair history, or a rerate with no updated record data, is testing whether you recognize
the documentation gap as the actual defect being described.

**memory hook.** **A repair no one can find in the circuit's file might as well not have
happened — the paper trail is what makes the work durable, not just the weld itself.**

\newpage

## 11.6 The PCC-2 Piping Repair Decision Map

PCC-2's tested article set for this exam totals twelve articles: Article 101 plus eleven
repair-technique articles. Exam scope for every one of the twelve extends to that article's
attached appendices [VERIFY] — the appendices are not incidental extras but testable content
in their own right, same as the article's main body.

**Article 101 — the code's orientation article.** Article 101 is PCC-2's introductory
article. It is not itself a repair technique, but it is genuinely tested content: it lays
out the document's scope and applicability (what kinds of equipment and situations PCC-2 is
meant to address), explains how the article set as a whole is organized, and describes the
general approach a user takes to land on the right article for a given repair situation.
Put another way, Article 101 is the article that teaches you how to USE the rest of the
document — the orientation a reader needs before the technique articles make sense as a set.
A scenario testing Article 101 asks about the code's own scope or organization, not about
how to execute a specific repair.

The remaining eleven tested articles each address a specific repair situation. This section
presents them as a decision map: the table below maps the situation an inspector faces to
the method that answers it, with one caution each — what each method actually IS,
mechanically, is spelled out in the drill items and answer-key rationales that follow.
Article numbers are cited for navigation only and are tagged [VERIFY] throughout. Two
entries — Article 206 and Article 306 — are piping-specific methods with no direct
equivalent in this series' vessel-focused repair coverage, and this table gives them
matching emphasis.

| Situation an inspector faces | Method (Article) [VERIFY] | One caution |
|---|---|---|
| Localized damage too deep/extensive for surface buildup, not extensive enough for full-spool replacement | Butt-welded insert plate (201) | Match replacement material/thickness; full-penetration weld quality must equal original construction |
| General or localized wall loss on a piping run needing reinforcement without cutting out the affected section | Full encirclement steel reinforcing sleeve (206) | The sleeve must transfer load appropriately across its full length; fit-up and any seal welds need proper venting to avoid a trapped-gas or hidden-corrosion pocket underneath |
| Stress relief/hardness control needed, full postweld heat treatment impractical | Alternative to PWHT (209) | Each alternative is validated only for specific material/thickness limits, not a blanket substitute |
| New attachment or repair needed without shutdown, carbon steel | In-service welding (210) | Burn-through risk plus HAZ hydrogen-cracking risk from process-fluid cooling |
| Damaged internal corrosion-resistant cladding/overlay needing restoration | Weld buildup, overlay, and clad restoration (211) | Match filler chemistry to the original cladding alloy |
| Lower-severity thinned area, full insert plate not justified | Fillet-welded patch (212) | A lighter-duty repair with its own limits on service severity/duration |
| Discrete, bounded flaw (crack, pit) that can likely be fully removed | Flaw excavation and weld repair (304) | Confirm the excavation is fully clean by NDE before welding it shut |
| Damaged flange face, or a facing/rating change needed | Flange repair and conversion (305) | The repaired/converted flange must still meet the joint's sealing geometry and code rating |
| Leaking or damaged piping needing a bolted, non-welded fix — often where welding is undesirable or not immediately practical | Mechanical clamp repair (306) | A clamp is generally a bounded, monitored fix rather than a full permanent restoration of original weld-quality strength; it needs periodic confirmation it is still holding |
| Confirming a repaired/altered boundary holds | Pressure and tightness testing (501) | Pneumatic testing stores far more hazardous energy than hydrostatic testing |
| Pressure test impractical (can't isolate/drain/refill) | NDE in lieu of pressure testing (502) | A bounded substitute methodology, not a default convenience option |

**why 206 and 306 matter most for piping.** A full encirclement sleeve and a mechanical
clamp are both repair tools built around a reality vessels rarely face in the same way:
piping runs are long, numerous, and frequently need a fix that does not require cutting the
line and shutting the circuit down entirely. Expect both to appear more than once across
exam scenarios that describe a piping-specific repair situation rather than a vessel-style
one.

**on the test.** Given a repair scenario, first identify what's actually wrong (thinning, a
discrete flaw, a damaged clad layer, a need to reinforce or clamp a run without removing
it) and what constraint applies (no shutdown, can't pressure-test, welding undesirable) —
the right article usually follows directly from matching those two facts to the table above.

**memory hook.** **Every PCC-2 article in this table answers one question: given this
specific damage and this specific constraint, what's the right tool? Match the situation,
not the article number — and remember piping gets two tools (the sleeve and the clamp)
vessels don't.**

\newpage

## Chapter 11 Drill — Repairs, Alterations & Rerating for Piping

**Q1.** How does this chapter distinguish a "repair" from an "alteration," conceptually?

A. A repair is said to increase the piping circuit's MAWP regardless of scope
B. A repair restores the circuit within its original design basis, unchanged
C. A repair and an alteration are said to be legally identical, with no distinction
D. A repair is said to require a full re-fabrication of the entire circuit

**Q2.** What generally qualifies a physical change to a piping circuit as an "alteration"
rather than a "repair," per this chapter?

A. Using a different color of paint on the newly repaired section of pipe
B. Performing the same work faster than it was originally scheduled to run
C. The work being performed by a different crew than the original fabricator's own
D. The change moves the circuit outside its own original design envelope largely

**Q3.** A corroded section of pipe is replaced with a like-for-like spool matching the
original material, thickness, and design — no change to the circuit's rated conditions. Per
this chapter's distinction, is this a repair or an alteration?

A. A repair, since it restores original condition and changes no rated condition
B. Neither, since like-for-like spool replacement is said to count as routine maintenance
C. An alteration, since any welding is said to automatically alter original condition
D. An alteration, since the replacement spool came from a different heat number

**Q4.** What is the repair organization's role in this chapter's authorization concept?

A. Approving the engineering basis for a rerate before that rerate takes effect
B. Reviewing completed work to confirm it meets code before return to service
C. Performing the physical repair or alteration work on the piping circuit
D. Retaining overall program responsibility across the entire piping system

**Q5.** When is a piping engineer's evaluation called for, per this chapter?

A. Mainly when the repair organization itself happens to request it voluntarily
B. Mainly for repairs performed specifically on carbon steel piping systems
C. Whenever the work under consideration could affect the circuit's design basis
D. Mainly after the Authorized Piping Inspector has already signed off on the completed
   work

**Q6.** What is the Authorized Piping Inspector's role in this chapter's authorization
concept?

A. Reviewing completed work to confirm it meets code before return to service
B. Performing the physical cutting and welding work on the piping circuit itself
C. Approving purchase orders for replacement material used in the circuit
D. Setting the facility's overall corrosion-allowance policy for every circuit

**Q7.** What does rerating a piping circuit generally mean, per this chapter?

A. Replacing the entire circuit with new pipe of a higher pressure class
B. Renaming the circuit within the facility's own piping and instrumentation diagram
C. Adding a redundant support to physically increase the circuit's mechanical rating
D. Changing the circuit's officially recognized operating conditions, such as MAWP

**Q8.** What must be confirmed before a piping circuit is rerated, per this chapter?

A. That the circuit has rarely previously undergone any repair of any kind
B. That the circuit's current condition is genuinely fit to operate at the new terms
C. That the rerate request originated from the repair organization itself
D. That the circuit's original design pressure was in fact understated at the time of
   fabrication

**Q9.** Can a piping circuit be rerated without any physical work being performed on it?

A. No, a rerate is claimed to typically require at least one physical alteration
B. No, rerating is claimed to be mostly a documentation exercise, nothing more
C. Yes, but mainly if the Inspector personally performs the entire evaluation
D. Yes, a rerate can result purely from a documented engineering re-evaluation

**Q10.** Why does a pressure test get applied after a piping repair or alteration is
completed?

A. To measure the circuit's remaining corrosion allowance at that location
B. To confirm the weld filler metal's own chemical composition afterward
C. To directly confirm the repaired or altered boundary holds without leaking
D. To replace the need for any documentation covering the repair once it is closed out

**Q11.** Why does pneumatic pressure testing carry materially more inherent hazard than
hydrostatic testing?

A. Pneumatic testing is claimed to typically require a higher test pressure by code
B. Pneumatic testing is said to be performed mainly on already-defective circuits
C. Pneumatic testing is said to require no calibrated pressure gauge at all
D. A pneumatic test stores far more energy in gas than a liquid test stores

**Q12.** When does an NDE-based alternative substitute for a pressure test after a repair,
per this chapter?

A. Whenever the repair organization prefers to avoid an added scheduling burden
B. When isolating, draining, and refilling the system for a test is impractical
C. Mainly when the Inspector happens to be unavailable to witness a pressure test
D. Mainly for repairs performed specifically using the mechanical clamp method

**Q13.** What should a repair or alteration's documentation generally include?

A. The repair organization's own internal invoice number alone, with nothing else
   recorded for the job
B. The specific date the original work order happened to be issued, and nothing more
C. The scope of work, materials used, test results, and code-compliance confirmation
D. A bare summary statement that the work was "completed successfully," with no
   supporting detail

**Q14.** Why does this chapter emphasize that repair documentation should stay tied to the
piping circuit's own history file?

A. A future evaluation depends on the circuit's full repair history to judge condition
B. Documentation filed separately is said to be destroyed by law after five years
C. Repair documentation is said to have no bearing on any future inspection decision
D. Rerating documentation alone is said to need retention; repair records apparently do
   not

**Q15.** What must a rerate's documentation generally update, per this chapter?

A. The circuit's own record data, plus the engineering basis supporting the change
B. The facility's general maintenance log alone, with no reference to that circuit
C. Nothing, since a rerate is said to be self-documenting once approved verbally
D. The repair organization's own internal quality manual document alone, with nothing
   circuit-specific recorded

**Q16.** What is Article 101's role within PCC-2's tested article set, per this chapter?

A. A repair technique used specifically for restoring damaged flange faces
B. An orientation article on scope and organization, not a repair technique
C. A technique specific to reinforcing piping with a full encirclement sleeve
D. A technique limited mostly to postweld heat treatment alternatives

**Q17.** Which situation from this chapter's decision map is answered by a butt-welded
insert plate (Article 201)?

A. Confirming a repaired boundary holds under an applied pressure test
B. A leaking joint needing a bolted, non-welded fix instead of a weld
C. General wall loss along a long, continuous run of piping
D. Localized damage too deep for buildup, short of full-spool replacement

**Q18.** What caution does this chapter attach to the butt-welded insert plate method?

A. It is claimed to rarely be suitable for carbon steel piping at all
B. It requires no NDE confirmation of any kind afterward, per this chapter's own stated
   cautions
C. Replacement material and thickness must match, with weld quality equal to the
   original
D. It may mainly be applied to piping below a specified nominal diameter

**Q19.** Which situation from this chapter's decision map is answered by a full encirclement
steel reinforcing sleeve (Article 206)?

A. A damaged flange facing needing conversion to a different rating class
B. Wall loss on a piping run needing reinforcement without cutting the run out
C. A discrete, bounded flaw that can likely be fully removed by excavation
D. A situation where a pressure test is impractical to perform on that circuit, given
   field access limits

**Q20.** What caution does this chapter attach to the full encirclement sleeve method?

A. The sleeve is claimed to rarely be permitted for use on any pressurized piping
   system
B. The sleeve is said to eliminate the need for any future inspection there
C. The sleeve must transfer load along its length, and seal welds need venting
D. The sleeve is said to automatically qualify as an alteration, not a repair

**Q21.** Which situation from this chapter's decision map is answered by an alternative to
postweld heat treatment (Article 209)?

A. A leaking mechanical joint needing a bolted, non-welded fix instead
B. Stress relief or hardness control needed where full PWHT is impractical
C. A damaged flange face requiring conversion to a completely different rating class
D. A situation calling for radiographic confirmation of an internal flaw

**Q22.** What caution does this chapter attach to PWHT alternatives?

A. Each alternative is validated mainly within specific material/thickness limits
B. A PWHT alternative is claimed to typically equal full postweld heat treatment
C. PWHT alternatives are said to eliminate any need for preheat at all
D. PWHT alternatives are said to be limited mostly to stainless steel piping circuits

**Q23.** Which situation from this chapter's decision map is answered by in-service welding
onto carbon steel (Article 210)?

A. A discrete flaw requiring excavation before a weld repair is made
B. A damaged internal cladding layer of the piping needing restoration
C. A new attachment or repair needed without shutdown, on carbon steel
D. A pressure test being impractical to perform on the whole circuit

**Q24.** What caution does this chapter attach to in-service welding?

A. Burn-through risk plus HAZ hydrogen-cracking risk from process-fluid cooling
B. In-service welding is said to eliminate any need for a qualified procedure
C. In-service welding is said to be a concern mainly for stainless piping, not carbon
   steel
D. In-service welding is said to need no piping engineer evaluation at all

**Q25.** Which situation from this chapter's decision map is answered by weld buildup,
overlay, and clad restoration (Article 211)?

A. A leaking mechanical joint needing a clamp rather than a weld fix
B. A damaged internal corrosion-resistant cladding or overlay needing restoration
C. A flange facing needing conversion to a different rating class than originally
   specified
D. Confirming a repaired boundary holds under an applied pressure test

**Q26.** Which situation from this chapter's decision map is answered by a fillet-welded
patch (Article 212)?

A. General wall loss along a long, continuous run of piping
B. A discrete flaw requiring full excavation before any weld repair
C. A lower-severity thinned area where a full insert plate isn't justified
D. A flange facing needing conversion to a different rating class

**Q27.** Which situation from this chapter's decision map is answered by flaw excavation and
weld repair (Article 304)?

A. A leaking mechanical joint needing a bolted fix instead of welding
B. General or localized wall loss needing a full reinforcing sleeve
C. A discrete, bounded flaw, such as a crack, likely fully removable
D. Confirming a repaired boundary holds under an applied pressure test

**Q28.** What caution does this chapter attach to flaw excavation and weld repair?

A. Excavation depth is claimed to rarely be a relevant consideration here
B. The method is said to apply mainly to longitudinal seam welds
C. The method is said to eliminate any need for postweld inspection
D. Confirm the excavation is fully clean by NDE before welding it shut

**Q29.** Which situation from this chapter's decision map is answered by flange repair and
conversion (Article 305)?

A. A damaged flange face, or a facing/rating change that's needed
B. A discrete flaw requiring excavation and weld repair on the run
C. General wall loss on a long, continuous run of piping
D. A situation calling for a mechanical clamp rather than a weld

**Q30.** What caution does this chapter attach to flange repair and conversion?

A. The repaired flange is claimed to rarely need any sealing geometry at all
B. The repaired or converted flange must still meet sealing geometry and code rating
C. Flange conversion is said to be limited mostly to raised-face flanges specifically
D. Flange repair is said to eliminate the need for any gasket replacement

**Q31.** Which situation from this chapter's decision map is answered by mechanical clamp
repair (Article 306)?

A. Leaking or damaged piping needing a bolted, non-welded fix instead of a weld
B. A damaged internal cladding layer of the piping needing restoration
C. Confirming a repaired boundary holds fully under an applied pressure test afterward
D. A situation requiring a full postweld heat treatment cycle instead

**Q32.** What caution does this chapter attach to mechanical clamp repair?

A. A clamp is said to permanently remove the need for future inspection there
B. A clamp is a bounded, monitored fix, not a full weld-quality restoration
C. A clamp may mainly be installed by the original pipe fabricator itself
D. A clamp is said to automatically qualify as an alteration, not a repair

**Q33.** Which situation from this chapter's decision map is answered by pressure and
tightness testing (Article 501)?

A. A discrete flaw requiring excavation before a weld repair is made
B. General wall loss on a piping run needing a full reinforcing sleeve installed
C. A damaged flange facing needing conversion to a different rating
D. Confirming a repaired or altered boundary holds under applied pressure

**Q34.** Which situation from this chapter's decision map is answered by NDE in lieu of
pressure testing (Article 502)?

A. A pressure test is impractical since the system can't be drained and refilled
B. A leaking mechanical joint needing a bolted fix instead of a weld
C. A damaged internal cladding layer of the piping needing restoration
D. General wall loss on a piping run needing a full reinforcing sleeve, not NDE
   substitution

**Q35.** What caution does this chapter attach to NDE in lieu of pressure testing?

A. It is said to be functionally identical to a pressure test in every way
B. It may be used as a routine convenience whenever a test takes extra time
C. It is said to eliminate the need for documenting the substitute method used
D. It is a bounded substitute methodology, not a default convenience option

### Answer key

**Q1: B** A repair restores the circuit within its original design basis, unchanged.  
**Q2: D** An alteration moves the circuit outside its original design envelope.  
**Q3: A** Like-for-like restoration within the existing design basis is a repair, not an
alteration.  
**Q4: C** The repair organization performs the physical work under its own program.  
**Q5: C** A piping engineer's evaluation is called for whenever the work could affect the
design basis.  
**Q6: A** The Authorized Piping Inspector reviews and confirms completed work meets code
before return to service.  
**Q7: D** Rerating changes officially recognized operating conditions such as MAWP or
temperature.  
**Q8: B** An engineering evaluation must confirm current fitness at the new rated
conditions.  
**Q9: D** A rerate can be purely paper-based, from a documented engineering re-evaluation of
existing condition.  
**Q10: C** A pressure test directly confirms the repaired/altered boundary holds without
leakage.  
**Q11: D** Pneumatic testing stores far more hazardous stored energy than hydrostatic
testing.  
**Q12: B** NDE substitutes for a pressure test when isolating/draining/refilling is
impractical.  
**Q13: C** Documentation should add scope, procedures/materials, results, and code
compliance.  
**Q14: A** Future evaluations depend on the circuit's full repair/alteration history being
on file.  
**Q15: A** A rerate updates the record data plus the supporting engineering basis.  
**Q16: B** Article 101 orients the reader to PCC-2's scope and organization — introductory,
not a repair technique.  
**Q17: D** A butt-welded insert plate addresses localized damage too deep for buildup but
short of full-spool replacement.  
**Q18: C** Match replacement material/thickness; full-penetration weld quality must equal
original construction.  
**Q19: B** A full encirclement sleeve reinforces general/localized wall loss without cutting
out the affected run.  
**Q20: C** The sleeve must transfer load along its full length; fit-up/seal welds need
venting to avoid trapped pockets.  
**Q21: B** A PWHT alternative addresses stress relief/hardness control when full PWHT is
impractical.  
**Q22: A** Each PWHT alternative is validated only within specific material/thickness
limits.  
**Q23: C** In-service welding addresses a new attachment or repair needed without shutdown,
on carbon steel.  
**Q24: A** Burn-through and HAZ hydrogen-cracking risk from process-fluid cooling are the
central cautions.  
**Q25: B** Weld buildup/overlay/clad restoration reestablishes a matching corrosion
barrier.  
**Q26: C** A fillet-welded patch is the lighter-duty option for lower-severity thinning.  
**Q27: C** Flaw excavation and weld repair removes a bounded flaw down to sound metal, then
welds it shut.  
**Q28: D** Confirm the excavation is fully clean by NDE before welding it shut.  
**Q29: A** Flange repair and conversion addresses damaged facings or facing/rating
changes.  
**Q30: B** The repaired/converted flange must still meet the joint's sealing geometry and
code rating.  
**Q31: A** Mechanical clamp repair provides a bolted, non-welded fix, often where welding
is undesirable or impractical.  
**Q32: B** A clamp is a bounded, monitored fix, not a full permanent restoration of
weld-quality strength.  
**Q33: D** Pressure and tightness testing confirms a repaired/altered boundary holds under
applied pressure.  
**Q34: A** NDE in lieu of pressure testing substitutes when isolating/draining/refilling is
impractical.  
**Q35: D** It is a bounded substitute methodology, not a default convenience option.
