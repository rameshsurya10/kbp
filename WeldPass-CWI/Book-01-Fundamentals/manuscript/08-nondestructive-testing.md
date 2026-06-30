<!-- drafting-notes
Ch 8: Nondestructive Testing (NDT) for CWI Part A. All original, plain-English explanations of
how each method works and what it can and cannot find. NO code/standard text reproduced — methods
are named with their governing standards mentioned by purpose only (e.g., AWS D1.1 acceptance
criteria, ASNT SNT-TC-1A personnel qualification) without quoting clause text, tables, or shades.
Conceptual facts (surface vs subsurface capability, density/orientation effects, RT safety) are
widely published NDT fundamentals. Uncertainty markers were placed on any specific numeric value
(penetrant dwell times, RT exclusion distances, film density numbers, IQI/penetrameter shades,
frequency ranges) until an SME/official-source pass cleared them — better to teach the principle
than to state a wrong exam-critical number; those numbers are now taught as concepts. Mirrors
Ch 1 four-beat teaching + drill + answer key format.
Comment stripped at build.
-->

\newpage

# Chapter 8 · Nondestructive Testing (NDT)

Nondestructive testing — NDT — is how an inspector proves a weld is sound
**without cutting it apart**. The part stays usable. That is the whole point:
you find the flaws, the weld survives, and the work ships. Part A loves NDT
because there are five or six methods, each one works on a different principle,
and each one has a clear list of what it can and cannot find. Learn the
principle behind each method and the rest falls into place. This is one of the
biggest scoring blocks on the exam — earn every point here.

## 8.1 What NDT is and why it rules the test

**what it is.** NDT is any inspection method that checks a weld or base metal
for flaws **without damaging or destroying the part**. Compare it with the
destructive tests in Chapter 7, which cut, bend, or break a sample to measure it.
NDT leaves the production part intact and in service.

**why it matters.** You cannot break every weld on a bridge or a pipeline to
check it — there would be nothing left to use. NDT lets you inspect the
**actual production welds**, often 100% of them, and still deliver the product.
It is the everyday tool of the working inspector.

**on the test.** Expect questions that ask you to match a method to a flaw, to
sort methods by **surface versus subsurface** capability, and to name each
method's biggest advantage and biggest limitation. Know the standard letter
codes: **VT, PT, MT, RT, UT, ET, LT.**

**memory hook.** **Nondestructive = the part lives.**

## 8.2 The big sort: surface versus subsurface

**what it is.** Every NDT method either looks at the **surface** (and just below
it) or sees **inside** the metal. This single split organizes the whole chapter.

- **Surface methods:** VT, PT, MT, ET. They find flaws that are **on the surface
  or break the surface** — and MT and ET reach a little below it.
- **Volumetric (subsurface) methods:** RT and UT. They see **through the
  thickness** and find buried flaws.

**why it matters.** If a flaw is buried in the middle of a thick weld, a surface
method will never see it — you need RT or UT. If a crack is a hairline on the
surface, a volumetric method may miss it while PT or MT lights it up. Picking the
wrong category wastes money and misses defects.

**on the test.** The classic trap: "Which method finds a **subsurface** lack of
fusion?" The answer is a volumetric method (RT or UT), never PT or VT.

**memory hook.** **PT, MT, VT, ET watch the skin; RT and UT see within.**

## 8.3 VT — Visual Testing (the one you use most)

**what it is.** VT is inspection with the **eye** — aided by good light, a
measuring scale, a magnifier, a mirror, and weld gauges. The inspector looks at
the weld and the joint and judges size, profile, and visible flaws.

**why it matters.** VT is the **most-used NDT method in the world** and the
foundation of all the others. It is fast, cheap, needs no fancy equipment, and is
often the **first and required** check before any other method is run. Many
defects — undercut, overlap, wrong size, surface porosity, surface cracks,
spatter, bad profile — are caught by eye alone. Most codes require visual
inspection of **every** weld even when other NDT is also specified.

**on the test.** Know that VT only finds **surface and visible** conditions — it
cannot see inside the weld. Know that good lighting and the inspector's vision
(near-vision acuity, checked on a Jaeger-type chart, with periodic eye exams)
are requirements, not extras. VT is done **before, during, and after** welding —
fit-up before, interpass during, final after.

**memory hook.** **If you can't see it, you can't VT it — and you always VT
first.**

## 8.4 PT — Liquid Penetrant Testing

**what it is.** PT uses a **colored or fluorescent liquid** that is drawn into
tiny surface openings by capillary action. You clean the part, apply the
penetrant, let it soak (the **dwell** time), wipe the excess off the surface,
then apply a chalky **developer** that pulls the trapped penetrant back out. The
penetrant bleeds out and **marks the flaw** so the eye can see it.

**why it matters.** PT makes a crack too fine to see with the naked eye jump out
as a bright red line or a glowing indication. It works on almost any **nonporous
material** — steel, aluminum, stainless, even some plastics — magnetic or not.
That last point matters: PT works on materials MT cannot.

**on the test.** The single hard limit: PT only finds flaws that are **open to
the surface**. A subsurface void traps no penetrant and shows nothing. PT cannot
be used on **porous** materials (the penetrant soaks in everywhere). The two
families are **visible dye** (red on white developer, ordinary light) and
**fluorescent** (glows under ultraviolet light in a darkened area, more
sensitive). Dwell time must be long enough or fine flaws are missed — the
required dwell is set by the penetrant procedure for the material and the
type of flaw being sought, so always follow the procedure rather than guess.

**memory hook.** **Soak, wipe, develop — penetrant only talks if the flaw opens
to daylight.**

## 8.5 MT — Magnetic Particle Testing

**what it is.** MT magnetizes a **ferromagnetic** part, then dusts it with fine
**iron particles** (dry powder or wet suspension). Where a flaw interrupts the
magnetic field, the field leaks out at the surface, and the particles **pile up
along the flaw**, drawing its outline.

**why it matters.** MT finds surface cracks **and** flaws **just below** the
surface — a real advantage over PT, which sees surface-open flaws only. It is
fast and well suited to detecting surface and near-surface cracks in steel welds.

**on the test.** The hard limit: MT works **only on ferromagnetic materials**
(carbon and many alloy steels). It is **useless on aluminum, copper, and
austenitic stainless** — they are not magnetic. Flaw **orientation** matters: a
flaw shows best when it lies **across** the magnetic field, and may be missed
when it lies **parallel** to it — so the part is magnetized in **two
perpendicular directions** to catch flaws in any orientation. After testing,
parts are usually **demagnetized**.

**memory hook.** **Magnets need iron — no iron, no MT; and cross the field to
catch the crack.**

## 8.6 RT — Radiographic Testing

**what it is.** RT shoots **X-rays or gamma rays** through the weld onto film or
a digital detector on the far side. Denser material absorbs more radiation; a
flaw (a void, a gas pocket, slag) is **less dense**, so **more radiation passes
through** and the flaw shows up as a **darker area** on the developed image.

**why it matters.** RT is **volumetric** — it sees **inside** the full thickness
and gives a permanent, reviewable picture (a radiograph) of buried flaws:
porosity, slag inclusions, incomplete penetration, and many cracks. The image is
a record you can file and re-examine.

**on the test.** RT's strength is finding **volume-type** flaws — anything with
measurable thickness change like porosity and slag. Its weakness is
**tight, planar** flaws (fine cracks, lack of fusion) that lie **across** the
beam — if the crack doesn't line up with the radiation direction, little extra
radiation passes through and it can be **missed**. Image quality is judged with
an **image quality indicator (IQI / penetrameter)** placed on the part, and film
must reach the **density** range the governing code requires to be valid — the
specific density limits and the IQI/penetrameter sensitivity required are set by
the applicable code, not chosen by the inspector. RT shows **where** a flaw is
side-to-side but is poor at telling you its **depth** through the thickness.

**memory hook.** **More rays through = darker spot = a flaw; RT sees volume, not
hairlines across the beam.**

## 8.7 RT safety — the radiation rules

**what it is.** RT uses **ionizing radiation**, which is hazardous to people. So
RT carries safety controls no other common NDT method needs.

**why it matters.** Radiation overexposure causes serious, cumulative health
harm you cannot feel happening. The whole job is built around keeping dose low:
**time, distance, and shielding** are the three levers — less time near the
source, more distance from it, and lead or concrete between you and it.

**on the test.** Know the controls: a **restricted/exclusion area** roped off
and posted with warning signs, **dosimeters** (film badges, pocket dosimeters)
worn by personnel to track dose, a **survey meter** to confirm radiation levels,
and qualified, often **licensed** radiographers. Gamma sources stay in shielded
containers when not in use. RT is frequently scheduled for **off-shifts** to keep
other workers clear. The exact boundary of the exclusion area and the allowable
dose limits are set by the governing regulations and the site's radiation-safety
plan — the radiographer surveys to those limits rather than to a fixed number.

**memory hook.** **Time, distance, shielding — and badge up before you shoot.**

## 8.8 UT — Ultrasonic Testing

**what it is.** UT sends a **high-frequency sound pulse** into the metal through
a hand-held transducer. The sound travels through the part and **bounces off**
the far wall and off any flaw. The instrument times the **echoes** and displays
them as blips on a screen — an echo coming back early, before the back wall,
means **something is in the way**: a flaw.

**why it matters.** UT is **volumetric** and is excellent at finding **planar**
flaws — cracks and lack of fusion — that RT struggles with, especially when a
shear-wave (angled) probe is used to hit weld-line flaws. It also **measures
depth**: the echo timing tells you **how far down** the flaw sits, which RT
cannot do well. It needs access to only **one side** and uses no radiation.

**on the test.** UT's edge over RT: it finds **tight, planar** cracks and lack of
fusion and tells you their **depth**. Its limits: it needs a **couplant** (a gel
or liquid) to pass sound from probe to part, it is **highly operator-dependent**
(skill and interpretation matter enormously), it struggles with **very thin** or
**coarse-grained** material, and it leaves **no permanent picture** the way film
does (though digital systems now record data). A **calibration block** /
reference standard is used to set the instrument before testing. The probe
frequency is chosen to suit the material thickness and grain structure under the
governing procedure — higher frequencies resolve fine flaws, lower frequencies
penetrate thicker or coarser material — so the procedure, not a fixed number,
sets it.

**memory hook.** **Sound goes in, echo comes back early = a flaw; UT finds cracks
and tells you how deep.**

## 8.9 ET — Eddy Current Testing

**what it is.** ET passes an **alternating-current coil** near a **conductive**
part. The coil induces swirling **eddy currents** in the metal. A flaw disturbs
those currents, and the instrument senses the change in the coil's electrical
behavior.

**why it matters.** ET finds **surface and near-surface** flaws fast, with **no
couplant and no contact required**, and it works on **non-magnetic conductive**
metals where MT cannot. It is widely used to scan **tubing**, to sort alloys, and
to measure coating thickness or conductivity.

**on the test.** ET works only on **electrically conductive** materials and reads
mainly **surface and near-surface** conditions — it does not see deep into thick
sections. It is sensitive but the signals take training to interpret, and surface
geometry can confuse it.

**memory hook.** **Swirling currents, no contact — ET reads the conductive
skin.**

## 8.10 LT — Leak Testing

**what it is.** LT checks whether a **sealed or pressurized** assembly **leaks**.
Methods range from simple — pump the vessel up and brush **soapy water** on the
joints to watch for bubbles — to sensitive **tracer-gas** methods that sniff for
helium escaping through a tiny path.

**why it matters.** For tanks, pressure vessels, and piping, the question isn't
just "is the weld sound?" but "does it **hold**?" A weld can look perfect and
still leak through a fine through-path. LT proves containment.

**on the test.** Know that LT detects a **through-leak path** — a flaw that
passes clean through the wall — rather than mapping internal flaw size. The
**bubble (soap) test** is the simple end; **helium mass-spectrometer** testing is
the sensitive end. Match the method to how small a leak you must catch.

**memory hook.** **Pressure in, bubbles or sniffer out — LT proves it holds.**

## 8.11 Choosing the right method (and who's qualified to run it)

**what it is.** No single method does everything. The inspector — or the
procedure — picks the method by **what flaw is feared, where it sits, and what
the material is.**

- **Surface crack, any metal:** PT.
- **Surface or near-surface crack, steel:** MT (faster than PT on steel).
- **Buried volume flaw (porosity, slag):** RT.
- **Buried planar flaw (crack, lack of fusion) or need depth:** UT.
- **Surface/near-surface flaw in non-magnetic conductive metal or tubing:** ET.
- **Does it hold pressure?** LT.
- **Always, first, and on everything visible:** VT.

**why it matters.** Specifying the wrong method either misses the defect you
care about or wastes money proving something the part didn't need. Method
selection is a core inspector judgment.

**on the test.** Personnel running NDT are usually **qualified and certified to a
recognized scheme** (commonly **Level I, II, III**) — a widely used industry
personnel-qualification practice governs training, experience, and certification.
Acceptance — whether an indication is a rejectable **defect** — is decided
against the **governing code**, not the inspector's opinion. Name the standards
by role only; never quote their limits from memory on the job — that's what the
code book is for.

**memory hook.** **Right flaw, right method, certified hands, code says
accept-or-reject.**

\newpage

## Chapter 8 Drill

**Q1.** What is the defining feature of all nondestructive testing methods?
A. The part is sectioned to measure grain size
B. The part is loaded until it breaks
C. The part is inspected without being damaged or destroyed
D. The part is melted and re-cast

**Q2.** Which NDT method is the most widely used and is typically required on every weld?
A. Ultrasonic testing
B. Radiographic testing
C. Visual testing
D. Eddy current testing

**Q3.** A flaw is buried in the center of a thick weld. Which category of method can detect it?
A. A surface method such as PT
B. A volumetric method such as RT or UT
C. Visual testing only
D. Magnetic particle testing only

**Q4.** Liquid penetrant testing (PT) can detect only flaws that are:
A. Open to the surface
B. Buried below the surface
C. Inside porous castings
D. Oriented parallel to a magnetic field

**Q5.** Which material would prevent the use of magnetic particle testing (MT)?
A. Carbon steel
B. Low-alloy steel
C. Cast iron
D. Austenitic stainless steel

**Q6.** In radiographic testing, a void or porosity in a weld typically appears on the image as a:
A. Lighter area than the surrounding metal
B. Darker area than the surrounding metal
C. Bright fluorescent line
D. Cluster of iron particles

**Q7.** Which method is generally best for finding tight, planar cracks and for measuring how deep a flaw lies?
A. Radiographic testing
B. Ultrasonic testing
C. Visual testing
D. Leak testing

**Q8.** A key safety control unique to radiographic testing is:
A. A restricted/exclusion area with radiation monitoring
B. A couplant gel
C. A chalky developer
D. Demagnetizing the part afterward

**Q9.** Why is MT able to find some flaws that PT cannot?
A. MT works on any material
B. MT produces a permanent film record
C. MT reads slightly below the surface, not just surface-open flaws
D. MT measures flaw depth precisely

**Q10.** Which NDT method requires a couplant between the probe and the part?
A. Ultrasonic testing
B. Penetrant testing
C. Magnetic particle testing
D. Visual testing

**Q11.** Eddy current testing (ET) can be used on:
A. Electrically conductive materials
B. Any material, conductive or not
C. Porous materials only
D. Non-conductive plastics

**Q12.** A weld looks perfect but the question is whether a sealed tank holds pressure. Which method applies?
A. Magnetic particle testing
B. Leak testing
C. Visual testing
D. Radiographic testing

**Q13.** Which statement about visual testing (VT) is correct?
A. VT can detect subsurface lack of fusion
B. VT requires a couplant
C. VT only detects surface and visible conditions
D. VT uses ionizing radiation

**Q14.** The three primary levers for controlling radiation exposure during RT are:
A. Penetrant, developer, and dwell
B. Couplant, calibration, and gain
C. Time, distance, and shielding
D. Magnetize, dust, demagnetize

**Q15.** Which flaw type is radiographic testing most likely to MISS?
A. Rounded gas porosity
B. Slag inclusions with volume
C. A tight crack oriented across the radiation beam
D. Large internal voids

**Q16.** In penetrant testing, the role of the developer is to:
A. Clean grease off the surface before testing
B. Magnetize the part
C. Draw trapped penetrant back out so the flaw is visible
D. Block radiation from the film

**Q17.** Why is a part magnetized in two perpendicular directions during MT?
A. To demagnetize it faster
B. To reduce the iron powder needed
C. To make it conductive for ET
D. To catch flaws regardless of their orientation

**Q18.** Which group lists only surface (or near-surface) NDT methods?
A. VT, PT, MT, ET
B. RT, UT, LT
C. UT, ET, RT
D. PT, RT, VT

**Q19.** A major limitation of ultrasonic testing is that it is:
A. Unable to find any cracks
B. Highly dependent on operator skill and interpretation
C. Limited to ferromagnetic materials only
D. Only able to test porous materials

**Q20.** Which method would you choose to find a surface crack on an aluminum weldment?
A. Liquid penetrant testing
B. Magnetic particle testing
C. Eddy current on a non-conductive surface
D. None can inspect aluminum

**Q21.** A radiograph provides which advantage over most other NDT methods?
A. It measures flaw depth precisely
B. It needs no radiation source
C. It works only on the surface
D. It produces a permanent, reviewable image of the weld interior

**Q22.** Fluorescent penetrant differs from visible dye penetrant in that it:
A. Works only on magnetic materials
B. Requires no developer
C. Detects subsurface flaws
D. Is read under ultraviolet light in a darkened area

**Q23.** When during fabrication is visual inspection performed?
A. Only after welding is complete
B. Only before welding begins
C. Only when other NDT fails
D. Before, during, and after welding

**Q24.** Ultrasonic testing detects a flaw when the instrument receives:
A. Extra radiation passing through the part
B. An echo returning before the back-wall echo
C. Iron particles gathering at the surface
D. Penetrant bleeding from a crack

**Q25.** Which method is best suited to scanning long runs of conductive tubing without contact or couplant?
A. Radiographic testing
B. Leak testing
C. Penetrant testing
D. Eddy current testing

**Q26.** An inspector must decide whether an indication is a rejectable defect. That decision is based on:
A. The governing code's acceptance criteria
B. The inspector's personal preference
C. Whichever method found it
D. The welder's opinion

**Q27.** Which best describes the capability split between RT and UT?
A. RT excels at planar flaws; UT excels at volume flaws
B. RT excels at volume flaws; UT excels at planar flaws and depth
C. Both are surface-only methods
D. Neither can see inside the weld

**Q28.** A simple form of leak testing is to:
A. Shoot gamma rays through the joint
B. Dust the joint with iron powder
C. Soak the joint in fluorescent penetrant
D. Apply soapy water to a pressurized joint and watch for bubbles

**Q29.** Personnel who perform NDT are commonly certified to which kind of leveled scheme?
A. Class A, B, C
B. Level I, II, III
C. Grade 1, 2, 3
D. Tier X, Y, Z

**Q30.** Which statement about method selection is most accurate?
A. The method is chosen by flaw type, flaw location, and material
B. One method can reliably find every flaw type
C. RT should be used for every weld regardless of cost
D. Surface methods can find buried flaws if dwell time is long enough

\newpage

### Chapter 8 — Answer Key

**Q1: C** — NDT inspects the part without damaging or destroying it, leaving it usable.
**Q2: C** — Visual testing is the most-used method and is required on essentially every weld.
**Q3: B** — Only volumetric methods (RT, UT) see buried flaws inside thick material.
**Q4: A** — Penetrant is drawn into surface-open flaws by capillary action; it cannot reach buried voids.
**Q5: D** — MT needs a ferromagnetic material; austenitic stainless is non-magnetic, so MT will not work.
**Q6: B** — A less-dense flaw lets more radiation through, exposing the film more, so it reads darker.
**Q7: B** — UT excels at tight planar cracks and uniquely measures flaw depth from echo timing.
**Q8: A** — RT uses ionizing radiation, so a posted exclusion area plus dose/level monitoring is required.
**Q9: C** — MT detects surface and slightly subsurface flaws, while PT is limited to surface-open flaws.
**Q10: A** — UT needs a couplant to carry sound from the probe into the part.
**Q11: A** — Eddy current works only on electrically conductive materials.
**Q12: B** — Leak testing checks whether a sealed/pressurized assembly holds, regardless of how the weld looks.
**Q13: C** — VT detects only surface and visible conditions; it cannot see inside the weld.
**Q14: C** — Radiation dose is controlled by minimizing time, maximizing distance, and using shielding.
**Q15: C** — A tight crack lying across the beam changes density little, so RT can miss it.
**Q16: C** — The developer pulls trapped penetrant back to the surface so the flaw becomes visible.
**Q17: D** — Flaws show best across the field, so two perpendicular magnetizations catch any orientation.
**Q18: A** — VT, PT, MT, and ET are surface or near-surface methods; RT and UT are volumetric.
**Q19: B** — UT results depend heavily on operator skill and interpretation.
**Q20: A** — Aluminum is non-magnetic, so MT is out; PT works on any nonporous material including aluminum.
**Q21: D** — A radiograph is a permanent, reviewable image of the weld's interior.
**Q22: D** — Fluorescent penetrant is read under ultraviolet light in a darkened area and is more sensitive.
**Q23: D** — Visual inspection happens before (fit-up), during (interpass), and after welding.
**Q24: B** — An echo returning before the back-wall echo means a reflector (flaw) is in the sound path.
**Q25: D** — ET scans conductive tubing quickly with no contact or couplant.
**Q26: A** — Accept-or-reject is decided against the governing code's acceptance criteria, not opinion.
**Q27: B** — RT is strong on volume flaws; UT is strong on planar flaws and uniquely gives depth.
**Q28: D** — The bubble (soap) test pressurizes the part and watches for bubbles at a leak path.
**Q29: B** — NDT personnel are commonly certified as Level I, II, or III.
**Q30: A** — Method choice follows the feared flaw type, its location, and the material; no method finds everything.

\newpage
