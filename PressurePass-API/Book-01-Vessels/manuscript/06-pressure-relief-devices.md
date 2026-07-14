<!-- drafting-notes
Ch 6: Pressure-Relieving Devices — taught from API RP 576's *inspection practices*
perspective, in fully original words, no RP 576 sentence structures or lists reproduced.
SCOPE NOTE: RP 576's entire body is in scope for the real exam except its annexes
[VERIFY], but relief-device SIZING is a named exclusion from the BOK's engineering-
calculation list [VERIFY] — this chapter stays strictly conceptual (why devices exist,
how each family works, what an inspector checks) and never teaches a sizing formula or
capacity calculation. That exclusion is stated explicitly in §6.1 and again at the top of
the drill so a reader does not go hunting for sizing math that was never coming.

Sections: 6.1 why relief devices exist (last line of defense, layered protection concept);
6.2 device families (spring-loaded conventional PRV, balanced-bellows PRV, pilot-operated
PRV, rupture disk alone, PRV-plus-disk combination, weighted/pallet-type and vacuum
relief devices) each taught what-it-is/how-it-works/typical-use/inspector's-angle; 6.3
common deficiencies an inspector looks for (corrosion/deposit plugging, seat leakage,
spring corrosion or fatigue, wrong set pressure, improper installation orientation,
blocked inlet/outlet piping); 6.4 inspection and shop-servicing concepts (why devices are
tested/serviced on an interval, transportation and handling care to avoid damaging a
precision device, bench-test concepts, popping/reseat behavior conceptually); 6.5
installation checkpoints (inlet/outlet piping sizing and configuration concepts without
doing the sizing math, block-valve administrative control, car-seal/lock-open awareness).

All numeric interval/frequency claims and the RP 576 body/annex-exclusion scope claim are
tagged [VERIFY] with matching SME-PUNCHLIST rows appended. Device mechanics, deficiency
categories, and inspection concepts are taught from general pressure-relief-engineering
and RP-576-practices-perspective knowledge in original words — no RP 576 text quoted or
closely paraphrased, no "shall be"/"shall not" language.

25 drill Qs (stems-only). Coverage: all six device families appear at least twice; the
sizing-exclusion point is tested once (Q1) so a reader who skips the prose still absorbs
the scope boundary. Correct-answer sequence (generated + periodicity-checked before
drafting; first draft accidentally organically-keyed instead of following the pre-
generated sequence, caught on self-review, and corrected by swapping option CONTENT
between letters per convention, never by renumbering):
A,C,B,B,C,A,A,B,C,D,C,D,B,C,A,B,C,B,D,A,D,D,A,D,A
Tally: A x7, B x6, C x6, D x6 (28.0/24.0/24.0/24.0%). Longest same-letter run = 2
(positions 6-7 "A,A"). Full periodicity results pasted in the Task 6 report. No [VERIFY]
tag sits on a wrong distractor — verified by re-reading every option after drafting.
Comment stripped at build.
-->

\newpage

# Chapter 6 · Pressure-Relieving Devices

## 6.1 The Last Line of Defense

**what it is.** A pressure vessel's design already gives it a rated capacity — its
maximum allowable working pressure — but real operations sometimes push a system past
that rating anyway: a blocked outlet, a control failure, a fire outside the vessel, an
operator error. A pressure-relieving device is the mechanical safeguard installed to open
automatically before pressure climbs past a safe limit, dump the excess, and reseat once
conditions return to normal. It does not prevent the upset from happening — it exists
entirely for the moment every earlier layer of protection has already failed.

**why it matters.** Think of vessel protection as a stack of layers: good design, sound
operating procedure, instrumented alarms and trips, and finally the relieving device
sitting underneath all of it. Every layer above the relief device is meant to keep the
system from ever needing it. The relief device is the layer with no layer beneath it — if
it does not work when called on, the vessel itself becomes the pressure boundary that
fails. That is why an inspector's attention to these devices is not a side task; from an
RP 576 practices perspective, verifying that the last line of defense will actually work
when needed is one of the most consequential things an inspector does.

**on the test.** This chapter, and the real exam's relief-device content, is scoped to
*inspection* of these devices — how an inspector recognizes device types, spots
deficiencies, and confirms proper installation and servicing — not to *sizing* them.
Calculating the required relieving capacity or orifice area for a given service is
explicitly outside what this book (or the exam, per its published exclusion list) covers
[VERIFY]; if a scenario asks you to size a device, that is a signal you have wandered
outside this chapter's — and the exam's — intended territory.

**memory hook.** **Every other safeguard is there to prevent the emergency. The relief
device is there because the emergency happened anyway.**

## 6.2 Device Families — How Each One Actually Works

This section walks through the relief-device types an inspector is expected to recognize
on sight, in increasing order of mechanical sophistication. Each is taught the same way:
what it is, how it works conceptually, where it typically shows up, and what an inspector
specifically watches for on that type.

### 6.2.1 Spring-Loaded (Conventional) Pressure Relief Valve

**what it is.** The baseline relief device: a valve disc held closed against a nozzle seat
by a calibrated spring. When upstream pressure pushes on the disc hard enough to overcome
the spring's force, the disc lifts, the valve opens, and once pressure drops back below
that threshold the spring reseats the disc.

**how it works, conceptually.** The spring is set at the factory (or in a certified
repair shop) to a specific set pressure — the point at which the force from pressure
acting on the disc area first exceeds the spring's holding force. Because the valve is
purely mechanical and self-actuated, it needs no external power or instrument signal to
function, which is part of why it remains the most common relief device in general
service.

**typical use.** General clean, non-fouling process and utility services where
back-pressure downstream of the valve stays low and steady.

**inspector's angle.** Because the conventional design vents directly to whatever piping
sits downstream, a rising or fluctuating back-pressure can shift the effective set point —
an inspector reviewing a conventional PRV installation checks that the downstream system
was designed with this sensitivity in mind, not just that the valve itself looks sound.

**memory hook.** **Conventional PRV: spring versus pressure, nothing else in the
equation — which is exactly why back-pressure matters so much to it.**

### 6.2.2 Balanced-Bellows Pressure Relief Valve

**what it is.** A spring-loaded relief valve with an added bellows (or piston)
arrangement above the disc that isolates the top of the disc from downstream pressure,
so that back-pressure pushing up from the outlet side no longer meaningfully shifts the
valve's set point.

**how it works, conceptually.** The bellows creates a balanced area on both sides of the
disc with respect to back-pressure, effectively canceling out its influence on when the
valve opens. The trade-off is a device with more precision parts — the bellows itself
becomes something an inspector must specifically evaluate for integrity.

**typical use.** Services with variable or high back-pressure, or where the discharged
fluid is corrosive enough that isolating the spring and bonnet from process fluid contact
is valuable in its own right.

**inspector's angle.** A breached or fatigued bellows silently removes the entire benefit
this design exists to provide — a bellows-style valve inspection specifically evaluates
bellows integrity, not just seat condition, because a failed bellows can look
externally identical to a healthy one until it is opened and tested.

**memory hook.** **Balanced bellows removes back-pressure from the equation —
right up until the bellows itself fails, so check the bellows, not just the seat.**

### 6.2.3 Pilot-Operated Pressure Relief Valve

**what it is.** A relief device where a small external pilot — itself a miniature
pressure-sensing valve — controls a main valve's opening and closing, rather than a
single spring acting directly on the main disc.

**how it works, conceptually.** The pilot senses system pressure and uses that signal
(hydraulically, through process pressure itself) to hold the main valve's larger disc
tightly closed under normal conditions and to release it fully open once set pressure is
reached. Because the main disc can be held very tightly shut right up to set pressure,
this design tends to offer very low leakage in the approach to relief and a very sharp,
full-open response once it does relieve.

**typical use.** High-pressure or high-capacity services where tight sealing right up to
the set point, or a very large required flow area, makes a purely spring-actuated design
impractical.

**inspector's angle.** The pilot mechanism itself — its sensing lines, its own small
seats — becomes an additional component an inspector must consider; a plugged or fouled
pilot sensing line can prevent the whole assembly from relieving even though the main
valve looks mechanically fine.

**memory hook.** **Pilot-operated: a small brain controlling a big valve — inspect the
brain's sensing lines, not just the big valve's body.**

### 6.2.4 Rupture Disk (Non-Reclosing Device)

**what it is.** A thin, precisely manufactured metal (or specialty-material) diaphragm
held across a flow path, engineered to burst open at a specific pressure and stay open —
it does not reseat once it has relieved.

**how it works, conceptually.** Because the disk's entire function depends on it bursting
at a known, repeatable pressure, its material, thickness, and manufacturing process are
tightly controlled; once it opens, the process fluid vents freely through the resulting
hole until the process is shut down and the disk is physically replaced.

**typical use.** Very fast-developing overpressure events, extremely corrosive or fouling
services where a reclosing valve's seat would be unreliable, or as a companion device
protecting a spring-loaded valve from the process fluid.

**inspector's angle.** Because a rupture disk gives no warning before it fails open and
cannot reclose, an inspector's attention centers on confirming the installed disk matches
its specified rating and orientation, and that nothing (a missed disk-support ring, a
reversed installation) has quietly changed its actual burst behavior from what its rating
promises.

**memory hook.** **A rupture disk relieves exactly once — get the rating, orientation,
and installation right, because there is no second chance to catch a mistake.**

### 6.2.5 PRV-Plus-Disk Combination

**what it is.** A rupture disk installed in series with a spring-loaded or pilot-operated
relief valve — most commonly on the valve's inlet side, sometimes on its outlet side —
rather than either device standing alone.

**how it works, conceptually.** An inlet-side disk isolates the valve's internals from
constant contact with a corrosive or fouling process fluid, only exposing the valve
itself once the disk has already burst; an outlet-side disk can protect the valve from a
corrosive or toxic discharge environment downstream. Either arrangement adds one more
question an inspector must answer: is the space between the disk and the valve properly
monitored, since a disk that has already burst without the valve relieving can trap
pressure in that intermediate space unnoticed.

**typical use.** Highly corrosive, fouling, or toxic services where a valve alone would
degrade quickly, or where a leak-tight, zero-leakage boundary is required until the
protected pressure is actually reached.

**inspector's angle.** The classic deficiency this combination introduces is exactly that
unmonitored intermediate space — an inspector confirms whatever telltale or gauge
arrangement the installation uses to reveal a burst disk is functional and actually being
watched, not just present.

**memory hook.** **Disk-plus-valve adds protection and adds a question: what tells anyone
the disk already burst?**

### 6.2.6 Weighted (Pallet-Type) and Vacuum Relief Devices

**what it is.** A weight-loaded pallet device uses a deadweight (rather than a calibrated
spring) resting on a disc to hold it closed until pressure lifts the weight; a vacuum
relief device works the opposite direction, opening to admit air or gas into a vessel
when internal pressure drops below atmospheric so the vessel is not crushed by external
pressure.

**how it works, conceptually.** Weighted pallet devices tend to appear in very low-
pressure or atmospheric-adjacent services where a light, simple deadweight can provide
the needed holding force without the added parts of a spring. Vacuum relief devices exist
because a vessel can be just as structurally threatened by an unintended vacuum
(condensing vapor, a pump-out with no vent path) as by overpressure, and many vessels are
not designed to resist meaningful external pressure at all.

**typical use.** Low-pressure storage and atmospheric-adjacent vessels for pallet-type
devices; any vessel where a credible vacuum-forming scenario exists (steam-heated
equipment cooling down, vapor being drawn out faster than it can be replaced) for vacuum
relief devices.

**inspector's angle.** A pallet resting improperly, or corroded/stuck in its guide, can
silently raise or lower the effective opening point without any spring to visibly show
fatigue; a vacuum device that is stuck, plugged, or was simply never installed on a
vessel that actually needs one is a deficiency in its own right, distinct from anything
tested by the overpressure side of relief.

**memory hook.** **Weight instead of spring on one side, air instead of process fluid on
the other — both protect against a direction of failure the other device families
don't.**

\newpage

## 6.3 Deficiencies an Inspector Looks For

A relief device that looks intact from the outside can still fail to perform its one job.
This section groups the deficiency categories an inspector is trained to specifically
rule out.

**corrosion, deposits, and plugging.** Process fluid residue, polymerized material, or
general corrosion product can build up on a seat, in a nozzle, or across an inlet
strainer, either preventing the device from opening at its intended pressure or
restricting flow once it does open. This is one of the most common findings driving a
device's removal for shop service.

**seat leakage.** A device that weeps or passes fluid below its set pressure is failing
quietly — wasting product, creating a safety and environmental concern, and often
signaling seat damage from a prior relief event, corrosion, or debris trapped on the
seating surface.

**spring issues.** Corrosion, fatigue from repeated cycling, or a spring that was simply
replaced with the wrong part can shift a device's actual set pressure away from its
intended value in either direction — a spring problem often shows no external sign until
the device is tested or opened.

**improper installation.** A device installed upside down, at the wrong orientation, on
the wrong nozzle, or without the clearances its design assumes can defeat its function
even though the device itself is in perfect working order — installation-condition
deficiencies are a distinct category from mechanical-condition deficiencies, and an
inspector checks both.

**blocked inlet or outlet piping.** A closed block valve where an open one is required, a
plugged discharge line, or discharge piping that was modified without re-checking its
effect on the device are among the most serious deficiencies possible, because they can
silently defeat an otherwise perfectly functioning device.

**wrong set pressure.** A device correctly manufactured and installed but set (at the
factory or during shop servicing) to a pressure that does not match what the protected
equipment actually requires is a deficiency of documentation and process control as much
as of hardware — and one an inspector catches by comparing the device's nameplate/tag
data against the equipment it protects.

**on the test.** When a scenario names a specific symptom (weeping at the seat,
inconsistent popping, a scale buildup on a strainer), match it to the deficiency category
above before reasoning about what corrective action follows.

**memory hook.** **A relief device can fail by never opening, opening too early, opening
too late, or opening but not really relieving — know which failure mode a given symptom
points to.**

## 6.4 Inspection and Shop-Servicing Concepts

**why devices come off the vessel periodically.** Because a relief device's condition
cannot be fully verified while it sits in service protecting a live system, these devices
are removed and tested on a defined interval [VERIFY interval specifics] appropriate to
the service's fouling tendency and criticality — a clean, non-fouling service can often
run longer between removals than a heavily fouling or corrosive one.

**transportation and handling care.** A relief device is a precision-calibrated
instrument, not a generic valve — rough handling, dropping, or improper support during
removal and transport to a test bench can shift its set pressure or damage its seat
before it ever reaches the shop, which is why careful handling procedure is itself an
inspection-relevant concept, not just a logistics detail.

**bench-testing concepts.** In the shop, a device is tested by raising pressure under
controlled conditions and observing the pressure at which it actually opens (commonly
called popping) and the pressure at which it recloses (reseating), then comparing both
against its stamped or specified values; a device that pops or reseats meaningfully off
its intended values is adjusted or repaired before being returned to service.

**as-found versus as-left.** A conscientious test records the device's condition exactly
as it arrived (as-found) before any adjustment, and again after any needed correction
(as-left) — the as-found reading is the one that actually tells an inspector how the
device was truly performing in service, which is why it is never skipped in favor of only
recording the corrected result.

**on the test.** A scenario describing a device's set-pressure test result is almost
always testing whether you can tell as-found from as-left, or whether you recognize that
popping/reseating behavior — not a sizing calculation — is what a bench test evaluates.

**memory hook.** **As-found tells you what happened in service; as-left tells you the
device is fixed. Never let the second one erase the first.**

## 6.5 Installation Checkpoints

**inlet piping concepts.** The piping leading up to a relief device is expected to offer
minimal restriction, because any meaningful pressure drop in that inlet run effectively
reduces the pressure the device actually sees compared to the pressure at the protected
equipment — an inspector reviewing an installation looks at inlet piping configuration
and length conceptually (short, unobstructed, adequately sized) without performing the
sizing calculation itself, which sits outside this book's and the exam's scope [VERIFY].

**outlet (discharge) piping concepts.** Discharge piping is expected to route the
relieved fluid to a safe location without imposing back-pressure the device was not
designed to tolerate, and without allowing debris, liquid, or corrosion product to
collect in a way that could obstruct future relief events — again, a configuration and
condition check rather than a sizing exercise.

**block-valve administrative control.** Because closing the block valve upstream (or,
less commonly, downstream) of a relief device can completely defeat its protection, any
installation where a block valve exists is expected to carry strict administrative
control over that valve's position — this is exactly the kind of finding ("blocked inlet
piping" in §6.3) that turns an installed, well-maintained device into a non-functioning
one.

**car-seal and lock-open awareness.** A car seal (or equivalent locking device) applied to
a block valve in its required open position is a physical, tamper-evident control
confirming the valve has not been closed without authorization; an inspector recognizes a
missing or broken car seal on a relief-device block valve as a finding in its own right,
independent of the device's own mechanical condition.

**on the test.** A scenario describing a car-sealed or locked-open valve upstream of a
relief device is testing whether you recognize that control as protecting the device's
function — a broken seal or an unsealed valve in that position is the finding, even if
the device itself tests perfectly.

**memory hook.** **A perfect relief device behind a closed block valve protects nothing —
installation and administrative control matter as much as the device itself.**

\newpage

## Chapter 6 Drill — Pressure-Relieving Devices

**Q1.** According to this chapter, which of the following is explicitly OUTSIDE what an
inspector is expected to calculate for a relief device?

A. The device's required relieving capacity or orifice sizing
B. Which device family is installed on a given nozzle
C. Whether a car seal on the block valve is intact
D. Whether a spring shows visible corrosion

**Q2.** A relief valve's set pressure is defined in this chapter as the point at which:

A. The pilot sensing line becomes plugged with debris
B. The bellows fully collapses under back-pressure
C. Spring force and disc pressure force first balance
D. The rupture disk physically bursts under load

**Q3.** Which relief device family is described as most sensitive to changes in
downstream back-pressure shifting its effective set point?

A. Pilot-operated PRV, using a sensing line
B. Conventional spring-loaded PRV
C. Balanced-bellows PRV, using an isolating bellows
D. Rupture disk, a non-reclosing device

**Q4.** What design feature does a balanced-bellows PRV add specifically to counter
variable back-pressure?

A. A deadweight pallet resting on the disc
B. A bellows that isolates the disc from back pressure
C. A second spring installed in series with the first
D. A pilot sensing line routed to the main valve body

**Q5.** Per this chapter's inspector's-angle guidance, what should a bellows-style valve
inspection specifically evaluate that a simple external look would miss?

A. The nameplate paint condition and legibility
B. The color of the discharge piping system
C. Bellows integrity rather than outward look alone
D. The vessel's corrosion allowance margin

**Q6.** In a pilot-operated PRV, what role does the pilot play?

A. It senses pressure and controls valve action
B. It physically welds the disc shut permanently
C. It replaces the need for any main valve at all
D. It only functions after the main valve has already opened

**Q7.** A pilot-operated relief valve fails to open even though its main valve appears
mechanically sound. Which deficiency does this chapter identify as a likely cause?

A. A plugged or fouled pilot sensing line
B. A broken car seal
C. Excessive inlet piping length
D. A missing rupture disk support ring

**Q8.** What distinguishes a rupture disk from a spring-loaded relief valve, per this
chapter?

A. A rupture disk reseats automatically after relieving, a spring-loaded valve does not
B. A rupture disk is a non-reclosing device that must be physically replaced after it
   opens
C. A rupture disk requires a pilot sensing line to function
D. A rupture disk uses a deadweight pallet instead of a diaphragm

**Q9.** Why might a rupture disk be installed in series on the inlet side of a
spring-loaded relief valve?

A. To eliminate the need for any device set pressure
B. To make the assembly reclose faster after relief
C. To keep the valve internals off a corrosive fluid
D. To remove the need for a discharge line

**Q10.** In a PRV-plus-disk combination, what deficiency does this chapter flag as the
classic risk of the space between a burst inlet disk and the valve?

A. The valve automatically over-relieves the system
B. The space cannot physically exist in a real installation
C. The disk will re-form itself once pressure drops
D. Pressure can become trapped there unnoticed

**Q11.** What is the primary function of a weighted (pallet-type) relief device, as
described in this chapter?

A. Sensing vacuum conditions, not overpressure
B. Replacing the spring in a pilot-operated valve assembly
C. A deadweight on the disc holds it closed until lifted
D. Bursting once and requiring full replacement afterward

**Q12.** Why does this chapter say some vessels need a vacuum relief device in addition
to overpressure protection?

A. Vacuum devices are purely decorative on most vessels
B. Vacuum matters for rupture disks, not for the vessel itself
C. Vacuum devices replace the need for any spring-loaded PRV
D. Vacuum can threaten a vessel like overpressure does

**Q13.** A pallet-type device is found corroded and stuck in its guide. What does this
chapter say this can do to the device's opening point?

A. Nothing — pallet devices cannot be affected by corrosion
B. It can silently shift the opening point either way
C. It raises the set pressure exactly to design intent
D. It only affects the discharge piping, not the opening point

**Q14.** Which of the following is described in this chapter as a common cause of a
device failing to open at its intended pressure?

A. A correctly matched spring rated for the design set point
B. A properly car-sealed open block valve upstream
C. Corrosion or plugging built up on the seat or nozzle
D. An as-found test reading that matches the as-left reading

**Q15.** A relief valve is found to be weeping fluid below its set pressure. Which
deficiency category does this chapter identify as most consistent with that symptom?

A. Seat leakage
B. Wrong device family selected
C. Vacuum relief malfunction
D. Car seal failure

**Q16.** Why does this chapter treat "improper installation" as a distinct deficiency
category from "mechanical condition"?

A. Because installation problems are rare enough to ignore in practice
B. Installation problems can defeat an otherwise sound device
C. Because mechanical condition determines installation quality
D. Because the two categories are identical and interchangeable

**Q17.** An inspector finds a block valve upstream of a relief device closed, with no
documentation authorizing the closure. Per this chapter, what does this represent?

A. A normal, fully acceptable operating condition here
B. A finding relevant only to vacuum relief devices
C. A serious deficiency that can defeat its protection
D. Something that only matters if the spring is also corroded

**Q18.** What does a car seal (or equivalent lock) on a relief-device block valve
physically confirm, per this chapter?

A. That the spring has been replaced recently
B. That the valve position has not been changed
C. That the device has already relieved at least once
D. That the discharge piping was recently repainted

**Q19.** Why does this chapter caution against skipping the as-found reading during a
bench test?

A. As-found readings are legally unnecessary
B. As-left readings typically match as-found readings anyway
C. As-found readings only matter for rupture disks
D. It reveals true performance before correction is made

**Q20.** What does "popping" refer to in a bench-test context, per this chapter?

A. The pressure at which the device opens during test
B. The sound a car seal makes when it is removed
C. The pressure at which a rupture disk is manufactured
D. The moment the inlet piping is disconnected

**Q21.** Why does this chapter emphasize careful transportation and handling of a relief
device being sent out for shop service?

A. Because transportation only matters for vacuum relief devices
B. Because handling has no effect on a properly manufactured device
C. Because only rupture disks require careful handling
D. Rough handling can shift its set pressure or damage its seat

**Q22.** Per this chapter's installation-checkpoint guidance, why is minimal restriction
in inlet piping important to a relief device's function?

A. Restriction improves the device's response time
B. Inlet piping has no bearing on relief-device performance
C. Inlet piping restriction affects vacuum relief devices, not spring-loaded ones
D. Inlet drop reduces the pressure the device senses

**Q23.** What is the primary concern this chapter identifies for discharge (outlet)
piping serving a relief device?

A. Routing fluid safely without excess back-pressure or blockage
B. Ensuring the discharge piping is painted a specific color
C. Ensuring the piping is exactly the same length as the inlet piping
D. Ensuring the piping contains a second rupture disk

**Q24.** According to this chapter, which topic sits explicitly outside the scope of
relief-device inspection covered here?

A. Recognizing common installation deficiencies
B. Recognizing device families on sight
C. Recognizing a missing or broken car seal
D. Sizing a device's required relieving capacity

**Q25.** A vessel in cyclic, heavy-fouling service and a vessel in clean, steady service
both use conventional spring-loaded PRVs. Per this chapter's servicing concepts, what
would reasonably differ between them?

A. The fouling-service device warrants closer and more frequent attention
B. Nothing — every device is serviced on an identical interval regardless of service
C. Only the vacuum relief device's schedule would differ
D. Only the discharge piping color would ever differ

### Answer key

**Q1: A** Relief-device sizing/capacity calculations are the named exclusion; recognizing
device types, installation, and administrative controls remain in scope.  
**Q2: C** Set pressure is where spring force and the pressure-driven force on the disc
first balance, lifting it.  
**Q3: B** The conventional (non-balanced) design has no feature isolating the disc top
from downstream pressure, so back-pressure shifts its effective set point most.  
**Q4: B** A bellows (or piston) isolates the disc top from downstream pressure,
neutralizing back-pressure's influence.  
**Q5: C** Bellows integrity is the specific check, since a breached bellows can look fine
externally while the design's benefit is already gone.  
**Q6: A** The pilot senses pressure and controls the main valve's open/close behavior.  
**Q7: A** A plugged/fouled pilot sensing line can stop the assembly from relieving even
with a sound main valve.  
**Q8: B** A rupture disk is non-reclosing — it must be physically replaced once it bursts.  
**Q9: C** An inlet-side disk isolates the valve's internals from corrosive/fouling
process-fluid contact until it bursts.  
**Q10: D** The intermediate space between a burst inlet disk and the valve can trap
pressure unnoticed without monitoring.  
**Q11: C** Weighted pallet devices use a deadweight instead of a spring, typical in
low-pressure/atmospheric-adjacent service.  
**Q12: D** Vacuum can structurally threaten a vessel just as overpressure can, and many
vessels resist little external pressure.  
**Q13: B** Corrosion/sticking in the guide can silently shift the opening point with no
visible spring fatigue to warn of it.  
**Q14: C** Corrosion, deposits, and plugging on the seat/nozzle/strainer are the common
cause of failure to open at the intended pressure.  
**Q15: A** Weeping below set pressure is the signature symptom of seat leakage.  
**Q16: B** Installation problems (wrong orientation, wrong nozzle, missing clearance) can
defeat a perfectly sound device, which is why the chapter treats it as its own deficiency
category.  
**Q17: C** An unauthorized closed block valve can completely defeat the device's
protection — a serious deficiency.  
**Q18: B** A car seal is a tamper-evident confirmation the valve position was not changed
without authorization.  
**Q19: D** As-found is the only reading that reflects true in-service performance before
any correction is applied.  
**Q20: A** Popping is the pressure at which the device actually opens during the bench
test.  
**Q21: D** Precision calibration means rough handling/transport can shift set pressure or
damage the seat before the device is even tested.  
**Q22: D** Inlet pressure drop effectively reduces what the device senses compared to the
protected equipment's actual pressure.  
**Q23: A** Discharge piping must route fluid safely without excess back-pressure or debris
buildup that could obstruct future relief.  
**Q24: D** Sizing the required relieving capacity is the named exclusion from this
chapter's (and the exam's) scope.  
**Q25: A** A heavier-fouling service reasonably warrants closer attention/shorter
intervals given its greater plugging tendency.
