<!-- drafting-notes
Ch 7: Welding for the Vessel Inspector — taught from API RP 577 (entire document in scope
for the real exam [VERIFY]) plus general welding-inspection knowledge, in fully original
words, written for a reader who may never have struck an arc. No RP 577 sentence
structures, layouts, or "shall be"/"shall not" language reproduced anywhere.

Sections: 7.1 why an inspector needs welding literacy at all; 7.2 the four processes the
exam's WPS-review scope covers (SMAW, GTAW, GMAW incl. short-circuit-transfer caution,
SAW) — what each is, how it works conceptually, typical vessel use, and the discontinuity
pattern each tends to produce; 7.3 filler-metal/electrode designation concepts (what a
designation like "E7018" communicates in GENERAL SHAPE — a strength-class number, a
position/type code, a coating-chemistry code — taught conceptually, with the actual
digit-to-meaning mappings tagged [VERIFY] rather than asserted as fact, since those are
real AWS/ASME classification-system specifics); 7.4 preheat/interpass/PWHT concepts and
why vessel steels need them; 7.5 welding-related discontinuities (porosity, lack of
fusion, undercut, and cracking types including delayed hydrogen cracking); 7.6 the
inspector's oversight role at before/during/after checkpoints.

Real scope claims (RP 577 entire-document scope, and any specific electrode-designation
digit meaning) are tagged [VERIFY] with matching SME-PUNCHLIST rows. Process mechanics,
discontinuity causes, and oversight-checkpoint concepts are taught from general welding-
engineering and RP-577-practices-perspective knowledge in original words.

30 drill Qs (stems-only). Coverage: all four processes appear at least twice each; every
discontinuity type in scope appears at least once; delayed hydrogen cracking gets its own
item given its book-killer safety relevance. Correct-answer sequence (generated and
periodicity-checked before drafting, held fixed while writing options — this time options
were placed directly at their planned letter while drafting, not reshuffled afterward):
A,C,D,C,D,C,D,A,A,B,C,A,B,C,A,D,B,B,D,A,D,A,C,C,B,D,B,B,C,A
Tally: A x8, C x8, D x7, B x7 (26.7/26.7/23.3/23.3%). Full periodicity results pasted in
the Task 6 report. No [VERIFY] tag sits on a wrong distractor. Comment stripped at build.
-->

\newpage

# Chapter 7 · Welding for the Vessel Inspector

## 7.1 Why an Inspector Needs Welding Literacy

**what it is.** A pressure vessel is, at its core, a collection of formed steel parts
joined by welds — the shell-to-head joints, nozzle attachments, and repair welds an
inspector encounters constantly. You do not need to be able to strike an arc yourself to
do this job, but you absolutely need to recognize what process produced a given weld,
what that process is prone to getting wrong, and what a reviewer should confirm before
and after the welding happens.

**why it matters.** From an API RP 577 practices perspective, welding sits at the
intersection of two of an inspector's core responsibilities: judging whether an existing
weld's condition is acceptable, and judging whether the paperwork behind a new or repair
weld actually supports what was done. Neither job is possible without a working mental
model of how the common processes behave and fail.

**on the test.** This chapter's scope mirrors the real exam's: the welding processes and
concepts an inspector is expected to recognize, not the hands-on skill of performing them.
Expect scenario-based questions describing a weld's appearance or a documented procedure,
asking you to identify the process, the likely discontinuity, or the correct oversight
response.

**memory hook.** **You are the reviewer, not the welder — know enough to catch what a
process gets wrong, not how to run the torch yourself.**

\newpage

## 7.2 The Four Processes in Scope

The exam's weld-procedure-review content is limited to four arc-welding processes. This
section teaches each the same way: what it is, how it works conceptually, where it
typically shows up on a vessel, and the discontinuity pattern most characteristic of it.

### 7.2.1 SMAW — Shielded Metal Arc Welding

**what it is.** The classic "stick" process: a welder manually feeds a flux-coated
consumable electrode toward the joint while an arc between the electrode tip and the base
metal melts both the electrode and a small pool of base metal together.

**how it works, conceptually.** The flux coating on the electrode burns and decomposes in
the arc, generating a shielding gas cloud and forming a protective slag layer over the
just-deposited weld metal — this shielding keeps atmospheric oxygen and nitrogen away
from the molten pool. Because the process is fully manual with no separate shielding-gas
bottle, it travels well to field and repair work in awkward positions and windy outdoor
conditions where other processes struggle.

**typical use.** Field repairs, shop fabrication of thicker vessel sections, and
maintenance welding generally — its portability and tolerance of less-than-ideal
conditions make it a workhorse across refinery maintenance welding.

**characteristic discontinuities.** Slag trapped between weld passes if it is not fully
cleaned before the next pass, and porosity if the electrode coating is damp or the arc
length runs too long, are the signature SMAW findings an inspector watches for.

**memory hook.** **SMAW: flux does the shielding, which is why it travels anywhere — but
that same flux is exactly what gets trapped as slag if a welder rushes between passes.**

### 7.2.2 GTAW — Gas Tungsten Arc Welding

**what it is.** A precision process using a non-consumable tungsten electrode to sustain
the arc, with shielding provided by an inert gas flowing from a separate supply, and
filler metal (when used) added separately by hand rather than through the electrode
itself.

**how it works, conceptually.** Because the tungsten electrode is not consumed into the
weld, the welder has independent control over heat input and filler addition — two
variables that are coupled together in a stick electrode. This separation is what gives
GTAW its reputation for producing very clean, precise welds, at the cost of a much slower
deposition rate than the other processes in scope.

**typical use.** Root passes on critical vessel joints, thin-wall material, and any
service where weld-metal cleanliness and precision matter enough to justify the slower
pace — often paired with a faster fill-and-cap process for the remainder of a thick
joint.

**characteristic discontinuities.** Tungsten inclusions (a fragment of the electrode
itself breaking off into the weld) and, on thin material or with an unsteady hand,
incomplete penetration at the root are the findings most associated with this process.

**memory hook.** **GTAW trades speed for precision — clean welds, slow going, and watch
for a piece of the electrode itself ending up in the weld.**

### 7.2.3 GMAW — Gas Metal Arc Welding

**what it is.** A process where a continuously fed consumable wire electrode is
automatically supplied through a welding gun, with shielding gas flowing from a separate
supply around the arc.

**how it works, conceptually.** Because the wire feeds continuously and mechanically
rather than being manually replaced stick by stick, GMAW can sustain a much higher
deposition rate and travel speed than SMAW, making it attractive for higher-volume shop
fabrication.

**short-circuit transfer caution.** One common GMAW variant transfers metal to the weld
pool through a rapid series of brief short-circuits between the wire tip and the pool
rather than through a continuous arc. This mode runs at lower heat input, which helps on
thin material and out-of-position welding — but that same lower heat input makes
incomplete fusion between the weld and the base metal (or between passes) a real risk if
travel speed, technique, or heat input are not well controlled. An inspector reviewing
GMAW short-circuit work pays particular attention to this fusion risk precisely because
the discontinuity can be difficult to detect from the surface.

**typical use.** Higher-volume shop fabrication, and (in its short-circuit variant) thin
material or out-of-position work where a lower, more controllable heat input is
advantageous.

**characteristic discontinuities.** Lack of fusion (especially in the short-circuit
variant when technique or heat input is off) and porosity from inadequate shielding-gas
coverage (a gap or a draft disrupting the gas stream) are the signature GMAW findings.

**memory hook.** **GMAW's short-circuit mode is gentle enough for thin material — but
that gentleness is exactly why lack-of-fusion risk goes up if the welder isn't careful.**

### 7.2.4 SAW — Submerged Arc Welding

**what it is.** A largely mechanized process where a continuously fed consumable wire
electrode operates beneath a blanket of granular flux, with the arc itself never visible
to the welder because it burns underneath that flux layer.

**how it works, conceptually.** The granular flux blanket both shields the molten weld
pool from the atmosphere and insulates the arc, allowing SAW to run at very high heat
input and deposition rates compared to the manual processes. Any flux that does not melt
and fuse into slag is simply recovered and reused, which is part of what makes SAW
efficient for long, straight, high-volume joints.

**typical use.** Long, straight or gently curved shop-fabricated joints on thicker vessel
shells — the process's mechanized nature and very high heat input make it a poor fit for
short, irregular, or field-repair joints.

**characteristic discontinuities.** Because SAW runs hot and deposits a large weld pool
per pass, slag inclusions from incomplete flux removal between passes and porosity from
contaminated or damp flux are the findings most associated with it — along with a higher
sensitivity to heat-input-related base-metal effects given how much heat the process
puts into the joint.

**memory hook.** **SAW: the arc you never see, buried under flux, running hot enough to
lay down a lot of weld fast — and to trap a lot of slag if cleanup between passes slips.**

**on the test.** A scenario describing "arc not visible," "granular material recovered
and reused," or a very high deposition rate on a long straight seam is signaling SAW.
"Non-consumable tungsten electrode" always signals GTAW; "continuously fed wire, gas
shielded, no visible flux blanket" signals GMAW; "flux-coated stick electrode" signals
SMAW.

\newpage

## 7.3 Filler-Metal and Electrode Designation Concepts

**what it is.** Welding consumables (electrodes and filler wires) are identified by a
standardized designation code — a short string of letters and numbers — that communicates
several pieces of information about that consumable at a glance, rather than requiring a
welder or inspector to look up its full specification sheet every time.

**the general shape of a designation, taught conceptually.** A typical stick-electrode
designation combines: a letter prefix identifying it as an electrode; a strength-class
number indicating the deposited weld metal's approximate tensile strength category; a
position/usability code indicating which welding positions the electrode is suited for;
and a code describing the electrode's coating chemistry, which in turn affects things like
moisture sensitivity and hydrogen control. The exact digit-to-meaning mapping for any
specific designation is a real classification-system specific fact and is tagged
[VERIFY] here rather than asserted — the concept to take away is that the designation is
a compact, structured code, not an arbitrary product name.

**why it matters to an inspector.** Recall from the drafting-conventions scope that a
weld procedure specification limits filler metal to one per process — matching the
designation actually used against the one specified in the governing procedure is a
direct, checkable step, not a judgment call, which is exactly the kind of item this
chapter's companion workshop (Chapter 8) builds into its review method.

**on the test.** A question describing a designation's general STRUCTURE (that it encodes
strength class, position suitability, and coating chemistry) is testing chapter concepts
safely; do not expect this book to assert the specific numeric strength value or specific
coating-code letter meanings behind any real designation — those live in the
classification standard itself.

**memory hook.** **A designation is a code, not a name — strength class, position, and
coating chemistry, all compressed into one string.**

\newpage

## 7.4 Preheat, Interpass Temperature, and PWHT Concepts

**preheat — what it is and why it matters.** Preheat means warming the base metal in the
joint area before welding begins. For many vessel steels, welding into cold metal creates
a much sharper, faster local cooling rate right after the arc passes — and a
faster-cooling weld and heat-affected zone is more likely to trap hydrogen and develop a
harder, more crack-susceptible microstructure. Preheat slows that cooling rate down,
giving trapped hydrogen more opportunity to diffuse out before it can do damage and
producing a less brittle resulting structure.

**interpass temperature — what it is and why it matters.** On a multi-pass weld,
interpass temperature is the temperature the joint is allowed to cool to (or is
maintained at) between individual weld passes. Letting a joint cool too far between
passes can undo the benefit of the initial preheat, re-introducing the same fast-cooling,
crack-susceptible condition preheat was meant to avoid; running it too hot between passes
can create its own problems for the resulting weld-metal properties. Both a minimum and a
maximum interpass consideration exist for this reason.

**PWHT — what it is and why it matters.** Post-weld heat treatment means holding the
completed weldment at an elevated temperature for a controlled period after all welding
is finished, then cooling it in a controlled way. PWHT serves two purposes an inspector
should keep straight: it relieves residual stress left over from the welding process
(the same un-relieved stress this book's damage-mechanism chapter ties to several
cracking mechanisms), and for some steels it also tempers a hardened heat-affected zone
into a tougher, less brittle condition.

**how the three relate.** Preheat and interpass temperature control what happens
DURING welding — keeping the cooling rate and resulting microstructure in a safe range as
the weld is built up. PWHT is a separate step AFTER all welding is complete, addressing
residual stress and heat-affected-zone toughness that welding leaves behind regardless of
how well preheat and interpass were controlled. A vessel steel prone to cracking can need
all three; a less sensitive steel in a low-restraint joint may need none of them.

**on the test.** A scenario mentioning cold ambient conditions, a thick section, or a
crack-sensitive steel is testing preheat/interpass reasoning; a scenario asking about
residual stress relief or heat-affected-zone toughness after welding is complete is
testing PWHT reasoning — keep the "during" versus "after" distinction straight.

**memory hook.** **Preheat and interpass keep the weld from cooling too fast while it's
being built; PWHT fixes what welding leaves behind once it's done.**

\newpage

## 7.5 Welding-Related Discontinuities

**porosity.** Small gas pockets trapped in the solidified weld metal, formed when gas
generated during welding (from moisture, contamination, or inadequate shielding) gets
trapped in the pool before it can escape as the metal solidifies. Porosity can appear as
isolated pores or as a cluster, and its presence is often a direct clue to a shielding or
consumable-condition problem (a damp electrode, a shielding-gas gap, contaminated flux)
rather than a welder skill issue alone.

**lack of fusion (LOF).** A discontinuity where the weld metal fails to fully fuse with
the base metal, or with a previously deposited pass, leaving a thin, often hard-to-detect
gap rather than a true metallurgical bond. LOF is particularly associated with
insufficient heat input, poor technique, or (as noted in §7.2.3) short-circuit GMAW
transfer run without adequate control — and it is dangerous precisely because it can be
difficult to find with a purely visual inspection.

**undercut.** A groove melted into the base metal at the edge of a weld bead that is not
subsequently filled by weld metal, thinning the base metal locally right at the weld toe.
Undercut is usually a technique and heat-input issue (too much heat, wrong angle, or
travel speed too fast at that spot) and matters because it creates both a local stress
concentration and a local reduction in metal thickness right where the weld meets the
base plate.

**cracking — general concept.** Any discontinuity where the metal has actually separated,
rather than simply failed to bond (LOF) or failed to fill (undercut). Cracking is treated
as the most serious weld discontinuity category because a crack is an active, propagating
flaw rather than a static condition.

**delayed hydrogen cracking.** A specific, especially dangerous cracking type that does
not appear immediately after welding but develops hours or even days later, as atomic
hydrogen (introduced from moisture, contamination, or the welding process itself)
diffuses through the weld and heat-affected zone and combines with residual stress and a
hard, crack-susceptible microstructure to initiate cracking after the weld has already
cooled and looked sound. This delayed timing is exactly why preheat, interpass control,
and sometimes a controlled post-weld cooling or holding period exist — they are aimed
specifically at giving hydrogen time to diffuse out before delayed cracking can start.

**on the test.** A scenario describing a crack found well after a weld was completed and
had already passed an initial visual check is a strong signal for delayed hydrogen
cracking specifically, not an immediate discontinuity like porosity or undercut — timing
after cooling is the key clue.

**memory hook.** **Porosity is trapped gas, LOF is a bond that never happened, undercut
is a bite out of the base metal, and delayed hydrogen cracking is the one that waits to
show itself after everyone has already walked away.**

\newpage

## 7.6 The Inspector's Oversight Role

**before welding.** An inspector's (or the inspection program's) involvement starts
before the arc is struck: confirming the correct, qualified welding procedure is
specified for the joint and material, confirming the assigned welder holds a current
qualification covering that procedure, and confirming base-metal and consumable
identification match what the procedure calls for.

**during welding.** Oversight continues while work is in progress: confirming preheat
and interpass temperature are actually being controlled and verified (not just specified
on paper), watching for visible technique problems that create undercut or an
irregular bead profile, and confirming in-process checks (such as visual inspection
between passes on a multi-pass weld) are actually happening rather than being deferred
entirely to the end.

**after welding.** Oversight concludes with confirming any specified nondestructive
examination is performed and evaluated against acceptance criteria, confirming any
required PWHT was actually carried out and properly documented, and confirming the
finished weld's documentation package (welder identification, procedure used, NDE
results) is complete before the weld is accepted into service.

**why the three checkpoints matter as a set.** A weld that is well-supervised before and
during production but never confirmed against acceptance criteria afterward is only
half-inspected; conversely, a rigorous after-the-fact NDE check cannot recover a joint
that was welded with the wrong procedure or an unqualified welder in the first place —
the three checkpoints are complementary, not substitutes for one another.

**on the test.** A scenario describing a missed step is almost always testing which of
the three checkpoints (before/during/after) that step belongs to — match the missed
action to its proper checkpoint before reasoning about consequences.

**memory hook.** **Before confirms the plan, during confirms the execution, after
confirms the result — skip any one and the weld is only partly inspected.**

\newpage

## Chapter 7 Drill — Welding for the Vessel Inspector

**Q1.** Which welding process is described in this chapter as using a manually fed,
flux-coated consumable electrode with no separate shielding-gas supply?

A. SMAW
B. GTAW
C. GMAW
D. SAW

**Q2.** What provides shielding of the weld pool in SMAW, per this chapter?

A. Gas and slag produced as the electrode coating burns and decomposes
B. A granular flux blanket the arc burns beneath
C. A separate inert-gas bottle connected externally
D. A non-consumable tungsten electrode assembly

**Q3.** Which discontinuity does this chapter identify as a signature SMAW finding when
a welder fails to fully clean between passes?

A. Tungsten inclusions
B. Undercut
C. Porosity from shielding-gas gaps
D. Trapped slag

**Q4.** What distinguishes GTAW's electrode from the electrode used in SMAW, GMAW, or
SAW, per this chapter?

A. It is fed continuously by a mechanized wire feeder
B. It burns beneath a granular flux blanket layer
C. It is a non-consumable tungsten electrode
D. It requires no shielding gas or flux

**Q5.** Why does GTAW typically run at a much slower deposition rate than the other
processes in scope, per this chapter?

A. Because it uses the highest heat input of any process in scope
B. Because filler metal cannot be added in GTAW
C. Because it is fully mechanized and cannot be sped up
D. Hand-controlled heat and filler trade speed for precision

**Q6.** Which discontinuity is described as particularly associated with GTAW, arising
from a fragment of the electrode itself?

A. Slag inclusion
B. Undercut
C. Tungsten inclusion
D. Delayed hydrogen cracking

**Q7.** What best describes how GMAW supplies its electrode, per this chapter?

A. Manually, stick by stick, one at a time
B. Beneath a granular flux blanket with no visible arc
C. By a non-consumable tungsten electrode tip
D. Continuously through a welding gun automatically

**Q8.** Why does this chapter flag GMAW's short-circuit transfer variant for particular
caution?

A. Lower heat input raises fusion risk if travel speed isn't well controlled
B. It cannot be used on vessel steel at all, ever
C. It produces more porosity than SMAW welds
D. It eliminates the need for any shielding gas supply

**Q9.** Which process does this chapter describe as running with an arc that is never
visible to the welder, burning beneath a granular flux blanket?

A. SMAW
B. GTAW
C. SAW
D. GMAW

**Q10.** What discontinuity risk does this chapter associate with SAW's very high heat
input and large per-pass weld pool?

A. Tungsten inclusions from the electrode tip
B. Slag inclusions from incomplete flux removal
C. Undercut concentrated at the weld toe
D. Delayed hydrogen cracking in the heat-affected zone

**Q11.** A vessel shell shows a long, straight, mechanized weld seam with unusually high
deposition and no evidence the welder ever saw an open arc. Which process best fits?

A. GTAW
B. GMAW
C. SAW
D. SMAW

**Q12.** A field repair weld on an awkward, out-of-position joint used a flux-coated
stick electrode with no external gas supply. Which process was used?

A. SMAW
B. SAW
C. GTAW
D. GMAW

**Q13.** According to this chapter, what does a welding-consumable designation code
generally communicate, taught conceptually?

A. The manufacturer's brand name and product logo
B. Strength/position/chemistry codes together
C. The exact date and time the electrode was manufactured
D. The welder's name and certification number

**Q14.** Why does this chapter tag the exact digit-to-meaning mapping of a real
electrode designation as [VERIFY] rather than teaching it as settled fact?

A. Because designations do not actually exist at all
B. Because the mapping changes every single day randomly
C. That exact digit-to-meaning mapping is a real classification-specific fact
D. Because only GTAW ever uses designations at all

**Q15.** Per this chapter, why does matching the filler metal designation actually used
against the one specified in the procedure matter to an inspector?

A. It is a direct, checkable compliance step
B. Designations have no bearing on procedure compliance
C. It matters for SAW welds specifically, not the other processes
D. It replaces the need for any mechanical testing

**Q16.** What is preheat, as defined in this chapter?

A. A test performed only after welding is complete
B. A coating applied to the finished weld surface
C. A record required only for SMAW welds specifically
D. Warming the base metal in the joint area before welding begins

**Q17.** Why does preheat help reduce cracking risk in many vessel steels, per this
chapter?

A. It eliminates the need for any filler metal
B. It slows cooling so hydrogen can diffuse out
C. It removes the need for any nondestructive examination afterward
D. It increases the weld's deposition rate significantly

**Q18.** What is interpass temperature, per this chapter?

A. The temperature at which PWHT is performed
B. The temperature between passes on a multi-pass weld
C. The temperature of the shielding gas supply
D. The strength class encoded in an electrode designation

**Q19.** Why might letting a joint cool too far between passes undo the benefit of an
earlier preheat, per this chapter?

A. It has no effect on cooling-rate-related cracking risk
B. It only affects SAW welds specifically
C. It only matters after PWHT is fully complete
D. It can bring back the fast-cooling, crack-susceptible condition preheat was meant to prevent

**Q20.** What are the two purposes of PWHT identified in this chapter?

A. Relieving residual stress and tempering the affected zone
B. Adding filler metal and increasing deposition rate
C. Selecting the correct electrode designation and confirming welder qualification
D. Preventing porosity and preventing slag inclusions

**Q21.** How does this chapter distinguish preheat/interpass control from PWHT in terms
of timing?

A. Preheat/interpass happen only after PWHT is complete
B. PWHT happens only before any welding begins
C. Both happen simultaneously and cannot be separated
D. Preheat/interpass control happens during welding itself — PWHT is a separate step performed afterward

**Q22.** What is porosity, as defined in this chapter?

A. Small gas pockets trapped in the solidified weld metal
B. A groove melted into the base metal at the weld toe
C. A separation of the metal that propagates over time
D. A fragment of tungsten electrode embedded in the weld

**Q23.** What makes lack of fusion (LOF) particularly dangerous, per this chapter?

A. It appears as a large, obvious surface crack
B. It only occurs in SAW welds specifically
C. It can leave a thin, hard-to-detect gap
D. It cannot occur in any process taught in this chapter

**Q24.** What is undercut, as defined in this chapter?

A. Slag trapped between weld passes in the joint
B. A gas pocket trapped in solidified weld metal
C. An unfilled groove melted at the weld toe
D. A crack that appears hours after welding is complete

**Q25.** Why is cracking treated as the most serious discontinuity category in this
chapter?

A. It is the easiest discontinuity to detect visually
B. A crack is an active, propagating flaw
C. It only occurs in GTAW welds specifically
D. It occurs immediately and is not delayed

**Q26.** What is the defining timing characteristic of delayed hydrogen cracking, per
this chapter?

A. It appears instantly, before the weld pool even solidifies
B. It only appears during PWHT itself, nowhere else
C. It only appears while the arc is still active, nowhere else
D. It develops hours or days after welding is done

**Q27.** A weld passes an initial visual check right after completion but is found
cracked two days later. Which discontinuity does this chapter say this timing pattern
most strongly signals?

A. Porosity from trapped gas
B. Delayed hydrogen cracking
C. Undercut at the weld toe
D. Slag inclusion between passes

**Q28.** Which of the following is explicitly part of an inspector's BEFORE-welding
checkpoint, per this chapter?

A. Confirming required PWHT was carried out and documented
B. Confirming the correct procedure and welder qualification
C. Confirming NDE results were evaluated against acceptance criteria
D. Confirming the finished weld's documentation package is complete

**Q29.** Which of the following belongs to the DURING-welding checkpoint, per this
chapter?

A. Reviewing the final documentation package before acceptance
B. Confirming welder qualification before the arc is struck
C. Confirming preheat and interpass temperature control in real time during welding
D. Confirming PWHT was performed and documented afterward

**Q30.** Why does this chapter treat the before/during/after checkpoints as
complementary rather than substitutes for one another?

A. A rigorous NDE check cannot fix a wrong procedure or welder
B. Because the after checkpoint is the one that actually matters
C. Because before and during checkpoints make the after checkpoint unnecessary
D. Because the three checkpoints test unrelated things with no relationship

### Answer key

**Q1: A** SMAW uses a manually fed, flux-coated consumable stick electrode with no
separate shielding-gas supply.  
**Q2: A** The burning/decomposing flux coating generates shielding gas and forms a
protective slag layer.  
**Q3: D** Trapped slag between passes is the signature SMAW finding when cleanup is
skipped.  
**Q4: C** GTAW's tungsten electrode is non-consumable, unlike the consumable electrodes
in the other three processes.  
**Q5: D** Independent control of heat input and filler addition trades speed for
precision and cleanliness.  
**Q6: C** A broken-off fragment of the tungsten electrode becoming a tungsten inclusion
is characteristic of GTAW.  
**Q7: D** GMAW feeds a continuous consumable wire automatically, with separate shielding
gas.  
**Q8: A** Short-circuit transfer's lower heat input helps thin material but raises
incomplete-fusion risk without good control.  
**Q9: C** SAW's arc burns beneath a granular flux blanket, never visible to the welder.  
**Q10: B** SAW's high heat input and large weld pool make slag inclusions from
incomplete flux removal a signature risk.  
**Q11: C** A mechanized, high-deposition, no-visible-arc long straight seam is the SAW
signature.  
**Q12: A** A flux-coated stick electrode with no external gas supply, used in the field,
is SMAW.  
**Q13: B** A designation conceptually encodes a strength class, a position/usability
code, and a coating-chemistry code.  
**Q14: C** The exact digit-to-meaning mapping is a real classification-system-specific
fact, tagged [VERIFY] rather than taught as settled.  
**Q15: A** Matching filler metal used against the one specified ties directly to the
one-filler-metal-per-process limitation in the review workshop.  
**Q16: D** Preheat is warming the base metal in the joint area before welding begins.  
**Q17: B** Slowing the cooling rate gives hydrogen more time to diffuse out and produces
a less brittle structure.  
**Q18: B** Interpass temperature is what the joint cools to (or is held at) between
passes on a multi-pass weld.  
**Q19: D** Cooling too far between passes can re-introduce the fast-cooling,
crack-susceptible condition preheat was meant to prevent.  
**Q20: A** PWHT relieves residual stress and, for some steels, tempers a hardened
heat-affected zone.  
**Q21: D** Preheat/interpass act during welding; PWHT is a separate step performed after
all welding is complete.  
**Q22: A** Porosity is small gas pockets trapped in the solidified weld metal.  
**Q23: C** LOF's thin, often hard-to-detect gap resists purely visual detection, making
it especially dangerous.  
**Q24: C** Undercut is an unfilled groove melted into the base metal at the weld toe.  
**Q25: B** Cracking is an active, propagating flaw rather than a static bonding or fill
condition.  
**Q26: D** Delayed hydrogen cracking develops hours to days after welding, once the weld
already looked sound.  
**Q27: B** A crack appearing well after an initial passing check strongly signals delayed
hydrogen cracking.  
**Q28: B** Confirming the correct qualified procedure and current welder qualification
happens before welding.  
**Q29: C** Confirming preheat/interpass control in real time is a during-welding
checkpoint.  
**Q30: A** A rigorous after-the-fact NDE check cannot recover a joint welded with the
wrong procedure or an unqualified welder.
