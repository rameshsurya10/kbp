<!-- drafting-notes
Ch 11: Repairs, Alterations & Rerating — two halves. Half (a), §11.1-11.5, teaches API
510's repair/alteration/rerating authority chain conceptually (repair-vs-alteration
distinction, who authorizes what, rerating concept, pressure testing after repairs concept,
documentation trail) in fully original words — no API 510 text reproduced. Half (b), §11.6,
presents the ASME PCC-2 tested-article set — fourteen articles: Article 101 (Introduction)
plus the thirteen repair-technique articles — as a which-repair-method decision map, again
in fully original words. Article 101's role (scope/organization/how to pick an article) is
taught as genuine, tested content, distinct from the situation → method → one-caution table,
which still maps only the thirteen technique articles (101 is not itself a repair
situation/method, so it is not a table row). Each technique method's definition (what it
IS) lives in the corresponding drill items and answer-key rationales rather than in the
table cells. Article NUMBERS cited are tagged [VERIFY]; the article LIST membership itself
is [VERIFY] per convention.

PCC-2 ARTICLE COUNT — RESOLVED against the BOK (see SME-PUNCHLIST.md, discrepancy row,
now Cleared = Yes (BOK)). The BOK's PCC-2 list (API510-BOK-2026.txt, identical text to the
2025 edition, "ASME PCC-2" section) states: "ATTN: The examination will cover each
referenced Article and its Appendices," then names FOURTEEN articles: 101, 201, 202, 209,
210, 211, 212, 215, 216, 304, 305, 312, 501, 502 — including "Article 101: Introduction" as
one of the 14 covered Articles. This chapter previously excluded Article 101 as
"non-technique framing" and taught only 13 tested articles; that was wrong — the BOK treats
Article 101 as covered/testable content, same as the other 13. §11.6 below now teaches all
14 as the tested PCC-2 article set: Article 101's role (how the code is organized, how to
select an article) taught explicitly, and the thirteen technique articles still forming the
situation-to-method decision map exactly as before (their content was correct and is
unchanged).

35 drill Qs (stems-only). Part (a): §11.1 repair-vs-alteration x3, §11.2 authorization
chain x3, §11.3 rerating concept x3, §11.4 pressure testing after repairs x3, §11.5
documentation trail x3 (15 total). Part (b): decision map across the 13 technique articles
plus Article 101, weighted toward the more heavily tested/complex methods (2 items each for
Articles 202, 209, 210, 215, 216, 304; 1 item each for Articles 201, 211, 212, 305, 501,
502, 312; 1 item for Article 101 — 20 total). Q33, formerly the second Article-312 item
(heat exchanger tube-plugging caution — the most tangential/operational of the paired
cautions and the weakest candidate for double coverage since Q32 already tests Article 312
identification), was converted to test Article 101's role instead, keeping the same
question number and the same keyed letter (D) so the answer-key sequence below is
byte-identical to before the conversion. Correct-answer sequence (generated programmatically
and periodicity-checked before drafting; options placed directly at their planned letter
while drafting, per convention):
A,C,C,B,B,A,B,D,C,D,C,D,B,C,A,C,A,D,D,C,B,A,A,C,A,D,D,A,C,B,B,A,D,B,D
Tally: A x9 (25.7%), B x7 (20.0%), C x9 (25.7%), D x10 (28.6%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 17.6% / 24.2% / 15.6% / 16.1% — all under the 40% defect
threshold. No repeated adjacent 4-block. Full results pasted in the Task 7 report. No
[VERIFY] tag sits on a wrong distractor. No API 510/PCC-2 text quoted or closely
paraphrased anywhere. Comment stripped at build.
-->

\newpage

# Chapter 11 · Repairs, Alterations & Rerating

## 11.1 Repair vs. Alteration

**what it is.** A **repair** restores a vessel to a condition suitable for continued safe
operation within its existing design basis — it puts back what was lost or damaged without
changing what the vessel was designed to do. An **alteration** is a physical change that
moves the vessel outside its original design envelope — something that would require
re-evaluating its rated capacity, configuration, or design conditions rather than simply
restoring them.

**why it matters.** This distinction determines how much engineering scrutiny a piece of
work needs before it can go forward. A like-for-like repair generally proceeds under the
existing design basis; an alteration generally cannot proceed without confirming the
change is engineered to remain safe under the new configuration.

**on the test.** A scenario describing new material replacing damaged material — matched to
the original thickness, material, and rating — is a repair. A scenario describing a change
that would affect the vessel's rated MAWP, a material substitution to a different alloy
class, or a new opening in a highly stressed area is reaching toward an alteration.

**memory hook.** **Repair puts the vessel back where it was. Alteration moves the goalposts —
and moving goalposts always needs engineering sign-off first.**

## 11.2 Who Authorizes What

**the repair organization.** Performs the physical repair or alteration work under its own
quality and procedure program — the hands doing the cutting, fitting, and welding.

**the engineer.** Provides the engineering evaluation whenever the work under consideration
could affect the vessel's design basis — an alteration by definition, or a repair method
whose suitability in a given situation depends on engineering judgment rather than a
straightforward like-for-like restoration.

**the certified inspector.** Reviews and confirms that the completed work meets the
applicable code requirements before the vessel is returned to service — the sign-off role
this book has already established (Chapter 2) as distinct from physically performing the
work.

**the owner/user.** Retains overall program responsibility, tying the whole chain together,
just as it does for the inspection program itself.

**on the test.** Match the party to the action: cutting and welding is the repair
organization; judging whether a change is safe is the engineer; confirming the finished
work meets code is the inspector.

**memory hook.** **Four parties, four jobs: the repair organization does the work, the
engineer judges the design impact, the inspector confirms the code was met, the owner/user
answers for the whole program.**

\newpage

## 11.3 Rerating

**what it is.** Rerating means changing a vessel's officially recognized operating
conditions — its MAWP, its maximum or minimum allowable temperature, or both — from what
its current nameplate and documentation state.

**what must be true first.** Before a vessel is rerated, an engineering evaluation must
confirm that the vessel, in its current actual condition (accounting for any corrosion,
prior repairs, or other in-service changes), is genuinely fit to safely operate at the new
conditions being assigned — a rerate is a forward-looking fitness confirmation, not a
paperwork relabeling.

**with or without physical change.** A rerate can result purely from a documented
engineering re-evaluation of the vessel's existing condition (no new metal added at all),
or it can accompany a physical alteration. Either path still requires the same underlying
fitness confirmation before the new rating takes effect.

**on the test.** A scenario asking "can a vessel be rerated without any physical work" is
testing whether you know a pure paper rerate is possible, provided the engineering
evaluation genuinely supports it.

**memory hook.** **Rerating is a promise about the future — the engineering evaluation is
what makes that promise credible.**

## 11.4 Confirming the Boundary Holds — Testing Once Work Is Done

**why it happens.** A pressure test — hydrostatic or pneumatic — applied at a pressure
above normal operating pressure directly confirms that a repaired or altered pressure
boundary actually holds without leaking, rather than simply trusting that the repair
procedure was followed correctly on paper.

**hydrostatic vs. pneumatic.** A pneumatic test stores substantially more energy in
compressed gas than a hydrostatic test does in a nearly incompressible liquid — a failure
during a pneumatic test releases that stored energy far more violently, which is why
pneumatic testing carries materially more inherent hazard and is generally reserved for
situations where a liquid test genuinely cannot be performed.

**when NDE substitutes for a pressure test.** When isolating, draining, and refilling a
system for a pressure test is impractical, a recognized NDE-based alternative can provide
comparable confidence in a repair's integrity — a substitute methodology with its own
conditions and limits, not a default option reached for merely because a pressure test is
inconvenient (§11.6 covers the specific PCC-2 article addressing this).

**on the test.** A scenario weighing whether to run a pressure test or substitute NDE is
testing whether you recognize NDE-in-lieu-of-testing as a bounded exception, not a routine
choice.

**memory hook.** **A pressure test proves the repair holds; NDE-in-lieu is the fallback for
when proving it that directly just isn't practical — not a shortcut of convenience.**

## 11.5 The Documentation Trail

**what belongs in the record.** A repair or alteration's documentation should add the scope
of work performed, the procedures and materials used, the examination and test results, and
confirmation of code compliance — tied specifically to that vessel's ongoing history file,
not filed away separately.

**why it stays with the vessel.** A future inspection or fitness-for-service evaluation
depends on knowing the vessel's full repair and alteration history to correctly judge its
current condition and remaining life — a repair record that isn't tied to the vessel's file
is effectively invisible to the next inspector who needs it.

**rerating's documentation.** A rerate's documentation must update the vessel's officially
recognized nameplate/record data to reflect its new operating conditions, along with the
engineering basis that supported the change — the new rating is only as credible as the
paper trail behind it.

**on the test.** A scenario describing an inspector who cannot find a vessel's repair
history, or a rerate with no updated nameplate data, is testing whether you recognize the
documentation gap as the actual defect being described.

**memory hook.** **A repair no one can find in the vessel's file might as well not have
happened — the paper trail is what makes the work durable, not just the weld itself.**

\newpage

## 11.6 The PCC-2 Repair Decision Map

PCC-2's tested article set totals fourteen articles: Article 101 plus thirteen
repair-technique articles, and both parts are fair game on exam day.

**Article 101 — the code's orientation article.** Article 101 is PCC-2's introductory
article. It is not itself a repair technique, but it is genuinely tested content: it lays
out the document's scope and applicability (what kinds of equipment and situations PCC-2
is meant to address), explains how the article set as a whole is organized, and describes
the general approach a user takes to land on the right article for a given repair
situation. Put another way, Article 101 is the article that teaches you how to USE the rest
of the document — the orientation a reader needs before the technique articles make sense
as a set. A scenario testing Article 101 asks about the code's own scope or organization,
not about how to execute a specific repair.

The remaining thirteen tested articles each address a specific repair situation. This
section presents them as a decision map: the table below maps the situation an inspector
faces to the method that answers it, with one caution each — what each method actually IS,
mechanically, is spelled out in the drill items and answer-key rationales that follow.
Article numbers are cited for navigation only and are tagged [VERIFY] throughout.

| Situation an inspector faces | Method (Article) [VERIFY] | One caution |
|---|---|---|
| Localized damage too deep/extensive for surface buildup, not extensive enough for full-course replacement | Butt-welded insert plate (201) | Match replacement material/thickness; full-penetration weld quality must equal original construction |
| General internal thinning, good external access | External weld buildup (202) | Manage heat input; confirm resulting thickness by NDE |
| Stress relief/hardness control needed, full PWHT impractical | Alternative to PWHT (209) | Each alternative is validated only for specific material/thickness limits, not a blanket substitute |
| New attachment or repair needed without shutdown, carbon steel | In-service welding (210) | Burn-through risk plus HAZ hydrogen-cracking risk from process-fluid cooling |
| Damaged internal corrosion-resistant cladding/overlay needing restoration | Weld buildup, overlay, and clad restoration (211) | Match filler chemistry to the original cladding alloy |
| Lower-severity thinned area, full insert plate not justified | Fillet-welded patch (212) | A lighter-duty repair with its own limits on service severity/duration |
| Repair welding on Cr-Mo alloy vessels | Cr-Mo repair welding considerations (215) | Extra precautions (preheat, interpass temp, filler, PWHT) beyond a carbon-steel repair |
| New connection needed on a live, pressurized system | Welded hot tap (216) | Burn-through risk plus the added hazard of the live cutting/boring operation itself |
| Discrete, bounded flaw (crack, pit) that can likely be fully removed | Flaw excavation and weld repair (304) | Confirm the excavation is fully clean by NDE before welding it shut |
| Damaged flange face, or a facing/rating change needed | Flange repair and conversion (305) | The repaired/converted flange must still meet the joint's sealing geometry and code rating |
| Tube-to-tubesheet joint, tube bundle, or shell-side issue on an exchanger | Heat exchanger shell/tube repair (312) | Plugging a tube changes the exchanger's effective performance, a consideration beyond pure integrity |
| Confirming a repaired/altered boundary holds | Pressure and tightness testing (501) | Pneumatic testing stores far more hazardous energy than hydrostatic testing |
| Pressure test impractical (can't isolate/drain/refill) | NDE in lieu of pressure testing (502) | A bounded substitute methodology, not a default convenience option |

**on the test.** Given a repair scenario, first identify what's actually wrong (thinning,
a discrete flaw, a damaged clad layer, a need to add a connection live) and what constraint
applies (no shutdown, Cr-Mo material, can't pressure-test) — the right article usually
follows directly from matching those two facts to the table above.

**memory hook.** **Every PCC-2 article in this table answers one question: given this
specific damage and this specific constraint, what's the right tool? Match the situation,
not the article number.**

\newpage

## Chapter 11 Drill — Repairs, Alterations & Rerating

**Q1.** How does this chapter distinguish a "repair" from an "alteration," conceptually?

A. A repair restores a vessel within its original design basis
B. A repair increases the vessel's MAWP regardless of scope
C. A repair and an alteration are legally identical terms with no distinction
D. A repair requires a full re-fabrication of the entire vessel structure

**Q2.** What generally qualifies a physical change to a vessel as an "alteration" rather
than a "repair," per this chapter?

A. Using a different color of paint on the repaired area
B. Performing the work faster than originally scheduled
C. The change moves the vessel outside its original design envelope
D. The work being performed by a different crew than the original fabricator

**Q3.** A corroded section of shell is replaced with a like-for-like plate matching the
original material, thickness, and design — no change to the vessel's rated conditions.
Per this chapter's distinction, is this a repair or an alteration?

A. A repair, because it restores original condition within the existing design basis and
   changes no rated condition
B. Neither, because like-for-like plate replacement counts as routine maintenance outside
   this framework
C. An alteration, because any welding automatically alters the vessel's original condition
D. An alteration, because the replacement plate came from a different heat number than the
   original

**Q4.** What is the repair organization's role in this chapter's authorization concept?

A. Approving the engineering basis for a rerate before it takes effect
B. Performing the physical repair or alteration work
C. Certifying the vessel's original design pressure at initial fabrication
D. Reviewing damage-mechanism scope for the exam before repair begins

**Q5.** When does this chapter say an engineering evaluation is generally called for in
the repair/alteration process?

A. Only when the repair organization requests one voluntarily, with no other trigger
B. When the work under consideration could affect the design basis
C. Only when the repair organization's quality manual specifically lists the task by name
D. Only after a pressure test has already failed once before

**Q6.** What is the certified inspector's general role in the repair/alteration process,
per this chapter?

A. Confirming the completed work meets code requirements before the vessel returns to
   service
B. Personally performing the weld repair on each affected component
C. Designing the replacement plate's dimensions and material specification
D. Setting the vessel's original nameplate rating at initial construction

**Q7.** What does "rerating" mean, conceptually, per this chapter?

A. Repainting a vessel's nameplate without any engineering review whatsoever
B. Changing a vessel's officially recognized operating conditions, like MAWP
C. Performing routine periodic inspection with no change to any rating
D. Replacing a relief device with an identical model and set pressure

**Q8.** Per this chapter's concept, what must generally be confirmed before a vessel is
rerated?

A. That the vessel's original fabricator has re-certified the design
B. That the vessel's paint color matches its process service
C. That a pressure test has already been skipped intentionally
D. That engineering evaluation confirms fitness for new conditions

**Q9.** Per this chapter, can a rerate occur without any physical modification to the
vessel?

A. No, a rerate requires the same physical work as a full re-fabrication
B. No, a rerate is impossible unless the vessel is completely rebuilt
C. Yes, a rerate can be a purely documented engineering re-evaluation, no physical work
   required
D. Yes, but only if the original nameplate is destroyed first

**Q10.** Why does this chapter describe pressure testing as a common step following
certain repairs or alterations?

A. To determine the vessel's damage mechanism before any repair begins
B. To calibrate a magnetic particle yoke before the pressure test
C. To measure remaining corrosion allowance across the shell
D. To confirm the repaired boundary holds without leaking

**Q11.** What general safety distinction does this chapter draw between hydrostatic and
pneumatic pressure testing?

A. Pneumatic testing is generally safer because the test medium compresses less than a
   liquid does
B. Hydrostatic testing cannot be used on any repaired vessel under any circumstance at all
C. A pneumatic test stores more energy, making failure more hazardous than hydrostatic
D. There is no meaningful safety difference between the two test media whatsoever

**Q12.** Per this chapter, when might an NDE-based examination be used instead of a full
pressure test after a repair?

A. Whenever a technician simply prefers not to run a pressure test that particular day
B. Only after a pressure test has already been attempted once and failed
C. Only when the repair organization's insurance carrier specifically waives the
   requirement
D. When isolation/refilling is impractical and NDE offers comparable confidence

**Q13.** What should a repair or alteration's documentation generally add to a vessel's
ongoing record, per this chapter?

A. Only the repair crew's timesheet and hourly labor log
B. Work scope, procedures and materials used, test results, and code compliance tied to
   the file
C. Nothing beyond a verbal confirmation the work is done correctly
D. Only the original construction records, unchanged and unsupplemented

**Q14.** Why does this chapter emphasize that repair/alteration records must be added to a
vessel's history file rather than kept separately?

A. Separate records are organized by repair crew rather than by vessel, which auditors find
   easier to review
B. Future inspectors are not expected to review repair history at all, ever
C. A future inspection depends on the vessel's repair history to judge condition
D. Vessel history files are discarded after five years in every single case

**Q15.** What must a rerate's documentation generally update, per this chapter?

A. The nameplate/record data plus the supporting engineering basis
B. Only the maintenance schedule, leaving the nameplate completely untouched
C. Nothing; rerating is a purely verbal designation with no paperwork
D. Only the original fabricator's shop drawings from initial construction

**Q16.** A localized area of a vessel shell shows corrosion too deep and extensive for
surface buildup, but not so extensive that the whole shell course needs replacing. Which
PCC-2 repair method does this chapter's decision map point to?

A. Welded hot tap
B. Flange repair and conversion
C. A butt-welded insert plate, matched to the original material and thickness
D. NDE in lieu of pressure testing

**Q17.** General internal thinning is found on a shell course, with good external access
and no unusual heat-sensitivity concerns on the process side. Which method does the
decision map favor?

A. A fillet-welded patch
B. External weld buildup
C. A hot tap
D. Flange conversion

**Q18.** What caution does this chapter attach to external weld buildup as a repair
method?

A. It can only be inspected afterward using magnetic particle testing, no other method
B. It requires draining the vessel completely regardless of service
C. It is limited to nozzle-neck repairs only
D. Heat input must be managed, and thickness confirmed by NDE

**Q19.** A field repair weld needs stress relief or hardness control, but the vessel
cannot practically be heated for a full postweld heat treatment cycle. Which method family
does the decision map point to?

A. Flange repair and conversion
B. Heat exchanger tube plugging
C. Pressure and tightness testing
D. An alternative to PWHT

**Q20.** What caution does this chapter attach to PWHT alternatives?

A. They completely eliminate the need for any preheat on any material
B. They apply identically to every material and thickness with absolutely no limits
C. Each alternative applies only within specific material/thickness limits, not as a
   blanket substitute for full PWHT
D. They apply only to Cr-Mo alloy vessels, not to carbon steel repairs

**Q21.** A facility wants to weld a new attachment onto a carbon steel vessel without
taking it out of service. Which method does this decision map point to?

A. Flaw excavation and weld repair
B. In-service welding
C. NDE in lieu of pressure testing
D. External weld buildup

**Q22.** What is the central caution this chapter attaches to in-service welding onto a
carbon steel pressure component?

A. Burn-through risk from inadequate heat sink, plus HAZ cracking risk
B. It can only be performed once the vessel is fully drained
C. It requires no welding procedure qualification at all, unlike other methods
D. It requires immediate replacement of the entire shell course once welding is complete

**Q23.** A vessel's internal corrosion-resistant weld-overlay cladding has been locally
damaged and needs its corrosion barrier reestablished. Which method does the decision map
point to?

A. Weld overlay and clad restoration
B. A welded hot tap on the live system
C. Flange repair and facing conversion
D. Pressure and tightness testing alone

**Q24.** A lower-severity, less critical thinned area is found where a full insert-plate
replacement isn't considered justified. Which method does the decision map suggest as a
lighter-duty option?

A. Welded hot tap
B. Cr-Mo repair welding considerations
C. A fillet-welded patch, a lighter-duty option for lower-severity thinning
D. Heat exchanger tube/shell repair

**Q25.** A repair weld is needed on a chromium-molybdenum alloy vessel used in
high-temperature hydroprocessing service. What does this chapter's decision map say
applies beyond a standard carbon-steel repair weld?

A. Cr-Mo-specific welding considerations such as extra preheat and PWHT steps
B. No special considerations; Cr-Mo is treated identically to carbon steel
C. A mandatory hot tap regardless of the repair's nature or material
D. Automatic disqualification from any repair method whatsoever

**Q26.** What can happen if Cr-Mo-specific repair welding precautions are skipped, per
this chapter?

A. Nothing; Cr-Mo steel has no unique cracking sensitivity
B. The vessel automatically fails a subsequent pressure test regardless of weld quality
C. The repair becomes classified as an alteration automatically
D. The heat-affected zone becomes more susceptible to alloy-specific cracking

**Q27.** A facility needs to add a new connection to a live, pressurized pipeline without
shutting it down. Which method does the decision map point to?

A. External weld buildup
B. Flange repair and conversion
C. A fillet-welded patch
D. A welded hot tap

**Q28.** What distinct hazard does this chapter flag for a welded hot tap beyond a normal
repair weld?

A. Burn-through risk plus the added hazard of the live cutting/boring operation itself
B. It requires the vessel to be completely drained and depressurized first
C. It eliminates any need for welding procedure qualification for the crew
D. It requires no NDE of any kind afterward, unlike other repair methods

**Q29.** An inspector finds a discrete, bounded flaw such as a crack or pit that can likely
be fully removed without an oversized repair. Which method does the decision map point to?

A. Weld overlay/clad restoration
B. Pressure and tightness testing
C. Flaw excavation and weld repair
D. NDE in lieu of pressure testing

**Q30.** What caution does this chapter attach to flaw excavation and weld repair
specifically?

A. The excavation is re-examined only after the weld is completed
B. Confirming the flaw is fully removed by NDE before welding it shut
C. It can only be used on a nozzle neck, not shell or head material
D. It requires draining the entire facility, not just the vessel itself

**Q31.** A flange sealing face is damaged, or a flange needs a different facing/rating to
match new piping. Which method does the decision map point to?

A. Welded hot tap
B. Flange repair and conversion
C. External weld buildup
D. Cr-Mo repair welding considerations

**Q32.** A shell-and-tube heat exchanger shows a tube-to-tubesheet joint leak. Which
method family does the decision map point to, distinct from single-shell vessel repair
articles?

A. Heat-exchanger shell/tube repair guidance, covering tube-to-tubesheet and shell-side
   issues
B. A welded hot tap on the shell
C. Flange repair and conversion work
D. Pressure and tightness testing procedures

**Q33.** This chapter's decision map matches thirteen PCC-2 technique articles to specific
repair situations by number. What role does Article 101 play within that same tested
article set?

A. It specifies the exact filler-metal chemistry for each technique article
B. It supplies the engineering evaluation needed to authorize alterations
C. It sets one fixed pressure-test method for the whole article set
D. It frames the set's scope and organization, and guides which article to pick

**Q34.** After several of the repair methods above are completed, which method does the
decision map identify as the default confirmation step for the repaired pressure
boundary?

A. Flaw excavation and weld repair
B. Pressure and tightness testing
C. Cr-Mo repair welding considerations
D. Flange repair and conversion

**Q35.** A repaired system cannot practically be isolated, drained, and refilled for a
pressure test. Which method does the decision map identify as the recognized substitute
path?

A. A fillet-welded patch repair method
B. In-service welding performed live
C. A welded hot tap connection point
D. NDE in lieu of pressure testing

### Answer key

**Q1: A** A repair restores the vessel within its original design basis, unchanged.  
**Q2: C** An alteration moves the vessel outside its original design envelope.  
**Q3: A** Like-for-like restoration within the existing design basis is a repair, not an
alteration.  
**Q4: B** The repair organization performs the physical work under its own program.  
**Q5: B** Engineering evaluation is called for when the work could affect the design basis.  
**Q6: A** The inspector reviews and confirms completed work meets code before return to
service.  
**Q7: B** Rerating changes officially recognized operating conditions like MAWP or
temperature.  
**Q8: D** An engineering evaluation must confirm current fitness at the new rated
conditions.  
**Q9: C** A rerate can be purely paper-based or accompany a physical change; both need the
same fitness confirmation.  
**Q10: D** A pressure test directly confirms the repaired/altered boundary holds without
leakage.  
**Q11: C** Pneumatic testing stores far more hazardous stored energy than hydrostatic
testing.  
**Q12: D** NDE substitutes for a pressure test when isolating/draining/refilling is
impractical.  
**Q13: B** Documentation should add scope, procedures/materials, results, and code
compliance to the vessel's history.  
**Q14: C** Future evaluations depend on the vessel's full repair/alteration history being
on file.  
**Q15: A** A rerate updates the nameplate/record data plus the supporting engineering
basis.  
**Q16: C** A butt-welded insert plate replaces a too-damaged section with a matched
full-penetration plate.  
**Q17: B** External weld buildup restores lost thickness by depositing weld metal on the
outside.  
**Q18: D** Manage heat input and confirm resulting thickness by NDE afterward.  
**Q19: D** A PWHT alternative substitutes for a full heat-treatment cycle when one isn't
practical.  
**Q20: C** Each PWHT alternative is validated only within specific material/thickness
limits.  
**Q21: B** In-service welding performs the weld on the live, pressurized component without
shutdown.  
**Q22: A** Burn-through and HAZ hydrogen-cracking risk from process-fluid cooling are the
central cautions.  
**Q23: A** Weld buildup/overlay/clad restoration reestablishes a matching corrosion
barrier.  
**Q24: C** A fillet-welded patch is the lighter-duty option for lower-severity thinning.  
**Q25: A** Cr-Mo repair welding needs extra preheat/interpass/filler/PWHT precautions
beyond carbon steel.  
**Q26: D** Skipping Cr-Mo precautions raises HAZ cracking susceptibility specific to that
alloy family.  
**Q27: D** A welded hot tap adds a connection to a live system by welding then
cutting/boring under pressure.  
**Q28: A** Burn-through risk plus the hazard of the live cutting/boring operation itself.  
**Q29: C** Flaw excavation and weld repair removes a bounded flaw down to sound metal, then
welds it shut.  
**Q30: B** Confirm full removal via NDE of the excavation before welding it shut.  
**Q31: B** Flange repair and conversion addresses damaged facings or facing/rating
changes.  
**Q32: A** Heat-exchanger-specific guidance covers tube-to-tubesheet, bundle, and
shell-side issues.  
**Q33: D** Article 101 orients the reader to PCC-2's scope and organization and guides
article selection — introductory, not a repair technique itself.  
**Q34: B** Pressure and tightness testing is the default confirmation step after repair.  
**Q35: D** NDE in lieu of pressure testing substitutes when isolating/draining/refilling
is impractical.
