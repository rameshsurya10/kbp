<!-- drafting-notes
Ch 24: Rapid-Fire Review — the night-before flashcard drill, Part 5's closing item before
back matter. 60 flashcards, format `**N. Question?**` then a one-line answer — deliberately
NOT the `**Qn.**` MCQ stem format, so this file does not match the `^\*\*Q[0-9]+\.` item-
counting regex per PP-DRAFTING-CONVENTIONS.md; these 60 cards are additive to, not part of,
the book's MCQ item count.

Coverage map (60 cards, by bucket): 1-5 the five calculation-bench formula families with
variable meanings (corrosion rate, remaining life, cylindrical-shell t/MAWP, static head,
test pressure); 6-20 all fifteen Chapter 5 damage mechanisms, one card each, "what
identifies it" phrasing drawn from each mechanism's own "what it looks like"/"on the test"
language, never a new claim; 21-25 NDE method-to-defect-type matching (Ch 9 §9.6) plus two
Article-scope cards; 26-30 WPS/PQR/WPQ roles and the essential/non-essential variable
distinction (Ch 8 §8.1-8.2); 31-33 relief-device deficiency categories (Ch 6 §6.3); 34-36
repair-vs-alteration and the rerating fitness-confirmation prerequisite (Ch 11 §11.1,
§11.3); 37-41 the "which document opens first" archetype table (Ch 13 §13.4), restated
verbatim in claim (not a new location or a new document assignment) — this table carried
inline [VERIFY] tags in Ch 13 itself but had no individual SME-PUNCHLIST.md row before this
task, so a new row was added for it (gap-fill, not a new claim); 42-45 key unit conversions/constants (0.433 psi/ft, 9.81 kPa/m, 0.7 throat/leg
factor, mils-to-inches); 46-50 exam-day logistics, all [VERIFY]-tagged, including one
genuinely new claim (calculator policy, card 50) with its own new SME-PUNCHLIST.md row;
51-60 a mixed close covering interval logic/caps/RBI (Ch 3 §3.8-3.9), CML selection and
who may gather data (Ch 3 §3.4, §3.7), XRF/OES (Ch 10 §10.3), and three PCC-2 article
matches restating Ch 11/13's existing decision-map rows.

No card introduces a location, number, or scope claim that is new to the manuscript except
card 50 (calculator policy) — every other [VERIFY] tag here restates a claim already
carrying an SME-PUNCHLIST.md row in an earlier chapter; this file's filename has been added
to each restated row's Chapter column (and Ch 13's "Ch 13 location claims" section, for the
three PCC-2 article cards) rather than creating duplicate rows, per the dedupe convention
Chapter 13 already established. Card 50 (calculator policy) is new and gets its own fresh
row; the §13.4 archetype table behind cards 37-41 restates an existing in-chapter claim but
had no dedicated row before this task, so one was added as a gap-fill (not a new fact). No API 510/RP 571-578/ASME V/VIII/IX/PCC-2 text is quoted or paraphrased anywhere
below — every answer line states a topic, a location, or this book's own original
teaching phrase, never code prose. Comment stripped at build.
-->

\newpage

# Rapid-Fire Review — The Night Before

Sixty cards. No four-option guessing, no distractor to reason past — just the question and
the answer, back to back, the way you will actually need the fact to surface on exam day.
Read down the list once cold. Anything that makes you pause before the answer comes to
mind is exactly what deserves one more slow pass through the chapter it came from before
you sleep. This is a recall check, not a new lesson — every fact here was already taught in
full earlier in this book.

**1. What's the formula for corrosion rate, and what do its terms mean?**
rate (mils/yr) = (earlier reading − later reading) × 1,000 ÷ years elapsed [readings in
inches]; rate (mm/yr) = (earlier reading − later reading) ÷ years elapsed [readings in mm].
The two readings must come from the same CML.

**2. What's the formula for remaining life, and what does each term represent?**
remaining life = RCA ÷ corrosion rate. RCA (remaining corrosion allowance) is the unused
portion of the original design margin still left; corrosion rate is the current rate at
that same location.

**3. What's the cylindrical-shell required-thickness formula, and what does each letter mean?**
t = PR ÷ (SE − 0.6P). P = design pressure, R = inside radius, S = allowable stress, E =
joint efficiency, t = required thickness.

**4. What's the static-head formula, in both unit systems?**
US customary: P_static (psi) = 0.433 × SG × height (ft). SI: P_static (kPa) ≈ 9.81 × SG ×
height (m). SG = specific gravity; height = the liquid column above the point being
checked.

**5. What's the test-pressure formula, and what does each term correct for?**
test pressure = multiplier × MAWP × (S_test ÷ S_design). The multiplier is the standard
code factor for the test type; the stress ratio corrects for the difference between the
material's allowable stress at test temperature and at design temperature.

**6. What identifies Amine Stress Corrosion Cracking?**
Fine, branching cracks clustered at an as-welded, never-stress-relieved weld in amine
treating service.

**7. What identifies Caustic Stress Corrosion Cracking?**
Branching cracks at an un-stress-relieved weld where caustic has concentrated by
evaporating at a hot surface.

**8. What identifies Chloride Stress Corrosion Cracking?**
Branched, transgranular craze-cracking on warm, chloride-exposed austenitic stainless
steel — needs all four factors together: stainless, chloride, stress, and warmth.

**9. What identifies Wet H2S Damage?**
Hydrogen-driven damage in a wet H2S environment, in four sub-forms: blistering and HIC
need no applied stress; SOHIC and SSC both do.

**10. What identifies High-Temperature H2/H2S Corrosion?**
General surface thinning under a visible sulfide scale, where hydrogen and H2S are both
present together at high temperature.

**11. What identifies High-Temperature Hydrogen Attack (HTHA)?**
Internal fissuring and decarburization from hydrogen at high temperature and pressure —
invisible at the surface, confirmed only by internal or volumetric examination.

**12. What identifies Sulfidation?**
General metal loss under a sulfide scale, driven by sulfur compounds at high temperature
with no meaningful hydrogen present in the stream.

**13. What identifies Naphthenic Acid Corrosion?**
Sharp, gouged metal loss that tracks the highest-velocity flow path in high-acid crude
service at elevated temperature.

**14. What identifies Atmospheric Corrosion?**
General rust and scale on an exposed, uncoated or poorly coated exterior surface —
heaviest at pooling low points and failed coating.

**15. What identifies Boiler Water / Steam Condensate Corrosion?**
Pitting or grooved thinning inside a steam-generating or condensate-return system, tied to
water-chemistry excursions rather than a hydrocarbon process stream.

**16. What identifies Caustic Corrosion?**
Localized wall loss or gouging, with no cracking, at a hot-surface caustic-concentration
point.

**17. What identifies Hydrochloric Acid Corrosion?**
Sharp, localized pitting right where water first condenses out of a vapor stream, worsened
by under-treated wash water.

**18. What identifies Corrosion Under Insulation (CUI)?**
Hidden, often severe thinning found only once insulation is removed — worst inside the
temperature band that stays warm enough to sustain corrosion without getting hot enough to
dry out.

**19. What identifies Erosion / Erosion-Corrosion?**
Smooth, wavy wall loss that tracks the flow path, concentrated at elbows, tees, and other
geometry changes.

**20. What identifies Brittle Fracture?**
A sudden, low-deformation fracture at cold metal temperature, most often at startup, where
an existing flaw or stress concentrator is present.

**21. Which NDE method family fits a surface-breaking crack?**
A surface method — liquid penetrant (Article 6) or magnetic particle (Article 7).

**22. Which NDE method fits a buried, volumetric weld flaw such as porosity or slag?**
Radiography (Article 2) — it reveals a flaw's presence and general form throughout the
material's volume, not just at the surface.

**23. Which NDE method fits general wall loss (thinning)?**
Manual ultrasonic pulse-echo thickness measurement (Article 23, SE-797) — it directly
quantifies remaining thickness rather than locating a discrete flaw.

**24. What technique limit applies to this exam's Article 7 magnetic particle scope? [VERIFY]**
Yoke and prod techniques only — other industry MT techniques, such as coil or
central-conductor methods, sit outside this exam's tested scope.

**25. What does Article 6's tested scope include beyond the basic liquid-penetrant method? [VERIFY]**
Its Mandatory Appendices II and III.

**26. What is a WPS, and when is it written?**
A Welding Procedure Specification — the recipe, written before any production welding
happens.

**27. What is a PQR, and what does it prove?**
A Procedure Qualification Record — the proof-test record showing that the WPS's recipe
genuinely produces sound weld metal.

**28. What is a WPQ, and what does it qualify?**
A Welder Performance Qualification — proof that an individual welder can follow a
qualified procedure. It qualifies the person, not the procedure.

**29. What makes a welding parameter "essential," and what does changing one require?**
Changing it is understood to meaningfully affect the weld's mechanical properties, so the
procedure must be re-qualified with new supporting test data before it can be used again.

**30. What makes a welding parameter "non-essential"?**
Changing it has little to no meaningful effect on the weld's mechanical properties, so the
change needs documentation only, not re-qualification.

**31. What deficiency does a device that weeps or passes fluid below its set pressure show?**
Seat leakage.

**32. What deficiency exists when a device is correctly built and installed but set away
from what the equipment actually requires?**
Wrong set pressure — a deficiency of documentation and process control, not hardware.

**33. Why is a plugged discharge line one of the most serious relief-device deficiencies?**
Because it can silently defeat a device's ability to relieve at all, even when the device
itself is mechanically sound.

**34. What's the difference between a repair and an alteration?**
A repair restores a vessel within its existing design basis; an alteration moves the
vessel outside that basis.

**35. What must be confirmed before a vessel is rerated?**
An engineering evaluation confirming the vessel's current actual condition is genuinely
fit to safely operate at the new rated conditions.

**36. Can a vessel be rerated with no physical work at all?**
Yes — a rerate can come purely from a documented engineering re-evaluation, provided that
evaluation genuinely supports the new conditions.

**37. A calculation scenario (thickness, MAWP, test pressure, joint efficiency, weld size)
— which document do you open first? [VERIFY]**
ASME Section VIII, Division 1.

**38. A damage/mechanism identification scenario — which document do you open first? [VERIFY]**
API RP 571.

**39. A WPS/PQR/WPQ record-review scenario — which document do you open first? [VERIFY]**
ASME Section IX.

**40. A repair-method-selection scenario — which document do you open first? [VERIFY]**
ASME PCC-2.

**41. A relief-device (PRV) scenario — which document do you open first? [VERIFY]**
API RP 576.

**42. What does 0.433 psi/ft mean?**
The pressure a one-foot column of water exerts — the US-customary static-head constant.

**43. What does 9.81 kPa/m mean?**
The SI static-head constant — the pressure a one-meter column of water (SG = 1.0) exerts.

**44. What's the fillet-weld throat-to-leg conversion factor? [VERIFY]**
0.7 — throat = 0.7 × leg; leg = throat ÷ 0.7.

**45. How many mils are in one inch?**
1,000 mils = 1 inch. A mil is one-thousandth of an inch.

**46. How is the API 510 exam day structured? [VERIFY]**
170 questions, 140 scored: 110 closed-book in 2.75 hours, then 60 open-book in 3.75
hours — a 7.5-hour day at a Prometric CBT center.

**47. How many exam windows run per year, and roughly when? [VERIFY]**
Three — a roughly January, May, and September cadence.

**48. Are the open-book reference documents paper or on-screen? [VERIFY]**
On-screen at the workstation. Candidates cannot bring tabbed hard copies.

**49. What must you confirm before finalizing which code edition you study from? [VERIFY]**
Your specific exam window's Publications Effectivity Sheet, published directly by API.

**50. What calculator, if any, is permitted at the testing center? [VERIFY]**
Policy varies by testing center and can change between exam windows — confirm the current
calculator policy directly with API/Prometric before exam day rather than assuming your
own calculator, or any calculator at all, is allowed in the room.

**51. Where does the next inspection interval generally get set, relative to remaining life? [VERIFY]**
Roughly half of the calculated remaining life, not the full figure — so a
worse-than-expected corrosion rate is caught early.

**52. Does the half-remaining-life interval run unbounded? [VERIFY]**
No — API 510 also applies a maximum interval cap that a calculated half-life may not
exceed.

**53. How does RBI relate to the base interval logic? [VERIFY]**
It can adjust — lengthen or shorten — an interval within its own governing rules, acting
as a modifier layered on top of the base logic, not a way to bypass it.

**54. What is a CML, and why does good CML selection matter? [VERIFY]**
A condition-monitoring location — a marked, repeatable thickness-reading point. A trend is
only as good as the CML it was measured at, twice.

**55. Who may physically gather thickness/NDE data on an inspection program? [VERIFY]**
Qualified technicians can gather it, working under or reporting to the certified
Authorized Pressure Vessel Inspector, depending on the facility's program.

**56. What's XRF good at, and what's its main limitation? [VERIFY]**
Fast field screening of heavier alloying elements (chromium, molybdenum, nickel);
generally weak at detecting light elements such as carbon.

**57. When does material verification matter most?**
Whenever new material enters the pressure boundary — a component can look correct and
still be made of the wrong alloy.

**58. Which PCC-2 article fits localized damage too deep for buildup but not extensive
enough for full replacement? [VERIFY]**
Article 201.

**59. Which PCC-2 article fits a new connection on a live, pressurized system? [VERIFY]**
Article 216.

**60. Is PCC-2's Article 101 itself a tested repair technique? [VERIFY]**
No. It's introductory, explaining how the code is organized — it never answers a "which
repair method" question.

\newpage
