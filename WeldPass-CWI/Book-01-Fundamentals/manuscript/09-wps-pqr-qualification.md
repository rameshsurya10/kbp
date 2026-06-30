<!-- drafting-notes
Ch 9: WPS / PQR / Welder Qualification. All original, plain-English teaching — no AWS code
text, no clause numbers, no qualification-table values reproduced. Concepts described are
general fabrication-QA concepts common across construction codes (AWS D1.1, ASME IX, API 1104):
a WPS is a written welding recipe, a PQR records the test that proved it, a WPQ qualifies a
person. Essential / nonessential / supplementary-essential variable framework is described in
our own words — NO specific variable lists, ranges, thickness limits, position limits, or
amperage tolerances are reproduced (those are code-/table-specific and vary by code).
Any place where a learner might expect a hard number, the principle is taught instead and a
[VERIFY] tag flags that exact ranges are code-specific. Standards named for purpose only.
Format mirrors Chapter 1: 4-beat teaching, drill block of 25 MCQs, answer key with one-line
rationales, varied correct-answer letters. Comment stripped at build.
-->

\newpage

# Chapter 9 · WPS, PQR, and Welder Qualification

Up to now you have learned how welds are made, how they fail, and how they are
tested. This chapter is about the **paperwork that proves the work was done
right** — and reviewing that paperwork is where a great deal of an inspector's
real day goes. Three documents do the heavy lifting: the **WPS** (the recipe),
the **PQR** (the proof the recipe works), and the **welder qualification** (proof
the person can follow the recipe). Get these three straight and you have one of
the highest-yield, most testable areas in Part A.

## 9.1 What a WPS is

**what it is.** A **Welding Procedure Specification (WPS)** is a written
instruction sheet for making a specific weld — think of it as a **recipe**. It
tells the welder *how* to do the job: which process to use, what base metals it
covers, what filler metal and electrode, what shielding gas or flux, the joint
design, the welding position, the electrical settings (current, voltage, travel
speed), preheat and interpass temperature, any post-weld heat treatment, and the
technique. If a welder follows the WPS, the result should be a sound weld every
time.

**why it matters.** The WPS removes guesswork from the shop floor. Two different
welders following the same WPS should produce welds of the same quality. It is
the bridge between an engineer's design intent and the metal that actually gets
deposited. No qualified WPS means no controlled, repeatable weld.

**on the test.** Expect to be asked what a WPS *is* and what it *contains*. The
classic trap is confusing the WPS (the instructions going forward) with the PQR
(the record of the test that backed it up). Remember: the WPS **tells you what to
do**; it looks forward to future production welds.

**memory hook.** **WPS = the recipe. It tells the welder how to cook the weld.**

## 9.2 The ranges on a WPS

**what it is.** A WPS usually does not give one single value for each setting — it
gives a **range** or a **qualified limit**. For example, it may cover a band of
base-metal thicknesses, a span of amperage, or several welding positions, rather
than one exact number. The WPS is only valid **within the limits that its
supporting test actually proved**.

**why it matters.** Production isn't laboratory-perfect. Allowing sensible ranges
lets a welder adapt to real fit-up and real material while staying inside proven,
safe limits. But the ranges are not arbitrary — they come from what was tested and
from the rules of the governing code. Step outside the qualified range and the WPS
no longer applies.

**on the test.** Know that a WPS specifies ranges and limits, not just single
values, and that those limits are tied to the qualification test behind it. The
exact thickness, position, and amperage ranges allowed are **code-specific** and
not something to memorize as universal numbers.

**memory hook.** **A WPS lives inside its proven box — outside the box, it's void.**

## 9.3 What a PQR is

**what it is.** A **Procedure Qualification Record (PQR)** is the **record of the
actual test weld** that was made to prove a WPS works. Someone welds a test
coupon following the proposed procedure, writes down the **actual values used**
(not ranges — the real numbers on the day), then the coupon is destructively
tested. The PQR captures both the as-welded settings **and the test results** —
tensile strength, bend-test soundness, and whatever else the code requires.

**why it matters.** A WPS without a PQR is just a wish list. The PQR is the
**evidence** that a weld made this way actually passed real mechanical testing.
The PQR is a historical document — it records something that already happened and
does not change. The WPS is then written to stay within the limits the PQR
supports.

**on the test.** The key contrasts: PQR records **actual single values used**
during the test; WPS lists **ranges** for production. PQR is backward-looking
(what was done and proven); WPS is forward-looking (what to do now). One PQR can
support more than one WPS, and one WPS can be backed by more than one PQR.

**memory hook.** **PQR = the receipt. It proves the recipe was tested and passed.**

## 9.4 How the PQR supports the WPS

**what it is.** The relationship is cause-and-effect: you **weld a coupon, test
it, record the results on the PQR, and then write a WPS** whose allowed ranges
fall within what the PQR proved. The PQR is the foundation; the WPS is the
building you put on top. The qualified ranges on the WPS are derived from the
single test values on the PQR using the code's qualification rules.

**why it matters.** This chain is what gives a code-built structure its
traceability. If an inspector questions a production weld, the trail runs:
production weld → WPS it was made to → PQR that qualified that WPS → mechanical
test results that passed. Break any link and the weld is unsupported.

**on the test.** Be ready for "which document does which job" questions. Sequence
matters: **the test and PQR come first; the WPS is written from it.** You cannot
have a qualified WPS without a supporting PQR (in codes that require procedure
qualification by test).

**memory hook.** **Test first, record second (PQR), write the recipe third (WPS).**

## 9.5 Qualifying a procedure vs. qualifying a welder

**what it is.** These are **two different qualifications, often confused.**
*Qualifying the procedure* asks: *does this recipe produce a sound weld?* That's
the WPS/PQR world. *Qualifying the welder* asks: *can this particular person
follow a recipe and produce a sound weld?* That second test produces a **Welder
Performance Qualification (WPQ)** — sometimes called a welder qualification test
record. The procedure test proves the **method**; the welder test proves the
**person's skill**.

**why it matters.** A perfect procedure means nothing if the welder can't execute
it, and a skilled welder still needs a qualified procedure to work to. Both must
be in place. An inspector verifies that the welder on the job holds a current
qualification that **covers** the work being performed.

**on the test.** This is a favorite distinction. Remember: **WPS/PQR qualifies the
procedure; WPQ qualifies the person.** A welder qualification test focuses on the
welder's ability — so it leans heavily on a **bend test or visual/soundness
check** of the welder's coupon, and usually does **not** require the full tensile
and toughness testing that a procedure qualification does.

**memory hook.** **PQR proves the recipe; WPQ proves the cook.**

## 9.6 What a welder qualification covers and limits

**what it is.** When a welder passes a qualification test, the result is not "can
weld anything." It qualifies the welder for a **defined range** of work — bounded
by things like the **welding positions** tested, the **process** used, the type of
joint, the material group, and the thickness or pipe diameter of the test coupon.
Welding in a harder position generally qualifies you for the easier ones too,
because the harder test proves more skill.

**why it matters.** The limits keep people honest. A welder who only tested in a
flat, downhand position has not proven they can weld overhead, where gravity
fights the molten pool. An inspector must check that each welder's qualification
**actually covers** the position, process, and material of the real joint in front
of them.

**on the test.** Know the **principle** that the harder position qualifies the
easier ones, and that qualification is limited by position, process, and
thickness/diameter range. The **exact** position-to-position coverage and
thickness limits are set by the governing code and are not universal numbers.

**memory hook.** **Qualify hard, work easy — but only within the box you tested.**

## 9.7 Essential and nonessential variables

**what it is.** Codes sort the settings on a procedure into categories based on
how much a change affects weld quality. An **essential variable** is one that, if
changed beyond its allowed limit, **changes the mechanical properties** of the
weld enough that you must **re-qualify** — make a new test weld and a new PQR.
Things like base-metal group, filler metal type, big swings in preheat, or a
change of process are typically essential. A **nonessential variable** is one you
can change **without re-qualifying** the procedure — you just revise the WPS to
note the new value. Joint-detail tweaks that don't affect properties are often
nonessential.

**why it matters.** This is the rule that tells you, in the shop, whether a change
to how you're welding is a paperwork edit or a full re-test. Mis-judge it and you
either waste money re-qualifying needlessly or — far worse — ship welds made
outside what was ever proven.

**on the test.** Learn the **concept and the consequence**: change an essential
variable → re-qualification required (new PQR). Change a nonessential variable →
just revise the WPS, no re-test. The *exact lists* of which variable sits in which
bucket differ by code, so learn the rule, then the lists for your chosen code.

**memory hook.** **Essential = re-test. Nonessential = just re-type the WPS.**

## 9.8 Supplementary essential variables

**what it is.** Some codes add a third category called **supplementary essential
variables.** These are variables that matter **only when toughness (notch
toughness / impact resistance) is a requirement** for the job — for instance, work
that must survive low temperatures or impact loading. When toughness testing is
required, this extra set of variables becomes essential too; when toughness is
**not** required, they are treated as nonessential and you can ignore them.

**why it matters.** Toughness-critical work — cold-service piping, structures that
take impact — is less forgiving. The supplementary-essential category exists so the
procedure is re-qualified for those tougher conditions only when toughness actually
matters, instead of burdening every routine job with the stricter rules.

**on the test.** Tie this one to **toughness/impact requirements.** The trigger
phrase is "when notch-toughness is required." If a question mentions impact testing
or low-temperature service, supplementary essential variables are in play.

**memory hook.** **Supplementary essential = the toughness switch — on only when impact matters.**

## 9.9 How qualification testing actually proves things

**what it is.** Qualification — of a procedure or a welder — is proven by **making
a real weld and then destroying or examining it.** Procedure qualification leans on
the **destructive tests** from Chapter 7: tensile tests prove strength, **bend
tests** prove soundness and ductility (the coupon is bent and the surface checked
for opening flaws), and impact tests prove toughness when required. Welder
qualification usually relies on **bend tests, visual inspection, or radiography**
of the welder's coupon to show the deposit is sound. Volumetric NDT (RT or UT) can
sometimes stand in for mechanical bend tests in welder qualification, depending on
the code.

**why it matters.** A signature on a form means nothing without a test behind it.
The whole credibility of the WPS/PQR/WPQ system rests on the fact that **real metal
was loaded, bent, or X-rayed and it passed.** This is why the inspector cares about
the test reports, not just the cover sheets.

**on the test.** Connect qualification back to testing methods you already know:
**bend test = the workhorse for soundness/ductility**, tensile = strength, impact =
toughness. Know that welder qualification can often use bend tests *or* an
acceptable radiograph to prove a sound deposit.

**memory hook.** **No bend, no proof — qualification is a test you can't talk your way past.**

## 9.10 The inspector's role with these documents

**what it is.** Reviewing these documents is core inspector work. Before and during
a job the inspector checks that: a **qualified WPS exists** and covers the joint;
the WPS is **supported by a PQR**; the **PQR's test results passed**; the welder on
the joint holds a **current, in-scope qualification (WPQ)**; and the production weld
is actually being made **within the WPS's qualified ranges** (right preheat,
position, settings, filler). The inspector verifies the paperwork is **complete,
consistent, and current** — and that the work matches it.

**why it matters.** This review is the inspector's first line of defense, done
**before** a single production weld is judged. Catching that a welder's
qualification has lapsed, or that the WPS doesn't cover the actual material, stops
bad welds from ever being made. It is cheaper and safer to fix on paper than to cut
out a finished weld.

**on the test.** Expect "the inspector should verify ___" questions. The inspector
**reviews and verifies** these records — confirming a qualified WPS, a supporting
PQR, and a current welder qualification that covers the work. The inspector does
**not** write the WPS or design the procedure; that is engineering's job. Know that
line clearly.

**memory hook.** **Inspector checks the paper before judging the weld: qualified WPS, supporting PQR, current welder.**

\newpage

## Chapter 9 Drill

**Q1.** A Welding Procedure Specification (WPS) is best described as:
A. A written instruction sheet telling a welder how to make a specific weld
B. A record of a destructive test already performed
C. A certificate that a welder is skilled
D. A code clause reproduced for the shop

**Q2.** Which document records the actual values used and the test results of a qualification test weld?
A. WPS
B. WPQ
C. The shop drawing
D. PQR

**Q3.** The WPS and the PQR differ in that:
A. The WPS lists ranges for production; the PQR records the actual values used in the test
B. The WPS records past test results; the PQR lists future ranges
C. They are two names for the same document
D. The PQR is written before any welding is done

**Q4.** What does a Welder Performance Qualification (WPQ) prove?
A. That a welding procedure produces sound welds
B. That the base metal meets its chemistry spec
C. That a particular person can follow a procedure and produce a sound weld
D. That the code has been purchased

**Q5.** In codes that require procedure qualification by test, what must come first?
A. A coupon is welded and tested, recorded on a PQR, then the WPS is written from it
B. The WPS is written, then a coupon is tested to match it
C. The welder is qualified before any procedure exists
D. The inspector writes the procedure

**Q6.** An essential variable is one that, when changed beyond its limit:
A. Requires only a revision note on the WPS
B. Changes weld properties enough to require re-qualification (a new PQR)
C. Has no effect and can be ignored
D. Applies only to welder qualification

**Q7.** A nonessential variable can be changed by:
A. Re-welding and re-testing a new coupon for a new PQR
B. Notifying the certifying body only
C. Revising the WPS without re-qualifying the procedure
D. Replacing the welder

**Q8.** Supplementary essential variables become essential only when:
A. The weld is made in the flat position
B. Notch-toughness (impact) testing is a requirement
C. The welder is newly qualified
D. The base metal is mild steel

**Q9.** Which test is the workhorse for proving the soundness and ductility of a qualification coupon?
A. Hardness test
B. Visual color check
C. Leak test
D. Bend test

**Q10.** One PQR can:
A. Support more than one WPS
B. Support only one WPS, ever
C. Replace the need for any WPS
D. Qualify the welder personally

**Q11.** The ranges given on a WPS (such as a band of amperage or several positions) are valid:
A. For any condition the welder prefers
B. Only on the day of the test
C. Only within the limits proven by the supporting qualification test
D. Without any test behind them

**Q12.** When a welder qualifies in a more difficult position, they generally:
A. Are limited to that one position only
B. Must immediately retest in the flat position
C. Also become qualified for easier positions covered by that test
D. Lose qualification for all other positions

**Q13.** Who is responsible for writing and qualifying the welding procedure?
A. Engineering / the responsible welding authority, not the inspector
B. The inspector
C. The welder alone
D. The certifying body

**Q14.** During document review, the inspector should verify all of the following EXCEPT:
A. That the inspector personally designed the joint
B. A qualified WPS exists and covers the joint
C. The WPS is supported by a passing PQR
D. The welder holds a current, in-scope qualification

**Q15.** A WPS without any supporting PQR (in a code that requires qualification by test) is:
A. Fully valid for production
B. Just an unproven instruction with no evidence behind it
C. The same as a PQR
D. A welder qualification

**Q16.** The values written on a PQR are:
A. Ranges allowed for production
B. The actual single values used while welding the test coupon
C. Estimated future settings
D. Copied from the code book

**Q17.** Welder qualification testing typically does NOT require:
A. A sound, defect-free deposit
B. Bend testing or an acceptable radiograph of the coupon
C. The full tensile and toughness testing required for procedure qualification
D. Welding in a position covered by the job

**Q18.** A change of welding process (for example, from one process to a different one) is usually:
A. A nonessential variable
B. Irrelevant to qualification
C. An essential variable requiring re-qualification
D. Only a welder-qualification concern

**Q19.** The traceability chain for a production weld runs from:
A. Welder's paycheck → timecard → WPS
B. Inspector → code → AWS
C. Drawing → invoice → shipment
D. Production weld → WPS → supporting PQR → passing test results

**Q20.** A volumetric NDT method such as radiography can sometimes substitute for a bend test in:
A. Procedure tensile testing
B. Welder qualification, to prove a sound deposit
C. Hardness verification
D. Preheat measurement

**Q21.** The main reason WPS settings are given as ranges rather than single fixed numbers is:
A. To let welders adapt to real conditions while staying within proven limits
B. To confuse the welder
C. Because exact numbers are illegal
D. To avoid needing a PQR

**Q22.** Which statement correctly pairs document and purpose?
A. PQR — tells the welder how to weld going forward
B. WPS — records the destructive test that already happened
C. PQR — qualifies the individual welder
D. WPQ — proves the person's welding skill

**Q23.** If an essential variable is changed beyond its allowed limit, the correct action is to:
A. Continue welding and note it later
B. Simply revise the WPS text
C. Ask the welder to weld faster
D. Make a new test weld and create a new PQR

**Q24.** The inspector's review of WPS/PQR/WPQ documents is most valuable because it:
A. Replaces all weld inspection
B. Catches problems on paper before bad production welds are ever made
C. Is required only after the job is finished
D. Is the engineer's responsibility

**Q25.** "Qualify hard, work easy" captures the idea that:
A. Welders should pick the easiest possible test
B. Procedures never need testing
C. The PQR lists production ranges
D. Passing a harder-position test generally covers the easier positions within the qualified range

\newpage

### Chapter 9 — Answer Key

**Q1: A** — A WPS is the written recipe telling a welder how to make a specific weld; it looks forward to production.
**Q2: D** — The PQR records the actual values used and the mechanical-test results of the qualification coupon.
**Q3: A** — The WPS gives production ranges; the PQR records the single actual values used during the proving test.
**Q4: C** — A WPQ proves a specific person can follow a procedure and lay down a sound weld.
**Q5: A** — Test the coupon and record the PQR first; the qualified WPS is then written from what the PQR proved.
**Q6: B** — An essential variable changed beyond its limit alters weld properties and forces re-qualification (a new PQR).
**Q7: C** — A nonessential variable can be changed by simply revising the WPS, with no re-qualification.
**Q8: B** — Supplementary essential variables apply only when notch-toughness (impact) testing is required.
**Q9: D** — The bend test is the workhorse for proving coupon soundness and ductility.
**Q10: A** — One PQR can support more than one WPS (and one WPS can rest on more than one PQR).
**Q11: C** — A WPS is valid only within the limits its supporting qualification test actually proved.
**Q12: C** — Qualifying in a harder position generally also covers the easier positions that test demonstrates.
**Q13: A** — Writing and qualifying procedures is engineering's job; the inspector reviews, not authors, them.
**Q14: A** — The inspector verifies the records; designing the joint is not the inspector's role.
**Q15: B** — Without a supporting PQR, a WPS is just an unproven instruction with no evidence behind it.
**Q16: B** — A PQR captures the actual single values used while welding the test coupon, not production ranges.
**Q17: C** — Welder qualification proves a sound deposit (bend/RT) and does not require the full tensile/toughness suite of procedure qualification.
**Q18: C** — Changing the welding process is normally an essential variable that requires re-qualification.
**Q19: D** — Traceability runs production weld → WPS → supporting PQR → passing test results.
**Q20: B** — Radiography can sometimes substitute for bend testing in welder qualification to show a sound deposit.
**Q21: A** — Ranges let welders adapt to real conditions while staying inside proven, qualified limits.
**Q22: D** — The WPQ proves the individual welder's skill; the other pairings are reversed.
**Q23: D** — An essential-variable change beyond limits requires a new test weld and a new PQR.
**Q24: B** — Reviewing the documents catches problems on paper before bad welds are ever produced.
**Q25: D** — "Qualify hard, work easy" means a harder-position pass covers the easier positions within the qualified range.

\newpage
