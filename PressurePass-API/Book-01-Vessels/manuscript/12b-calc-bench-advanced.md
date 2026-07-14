<!-- drafting-notes
Ch 12b: Calculation Bench II — The Judgment Five. Covers BOK Section I stations 5-9
(pressure testing; impact-test exemption logic; weld sizes at openings; nozzle
reinforcement — concepts only; external pressure — rules-awareness only, no calculations).
Station 8 and Station 9 deliberately contain ZERO numeric formulas of their own, matching
the BOK's own scope: nozzle reinforcement is tested at the concept level only (replacement
of strength removed, limits of reinforcement — no area calculation), and external pressure
is tested at the rules-awareness level only (the BOK states plainly that the inspector will
not be required to perform external-pressure calculations). All formulas taught in fully
original wording; no API 510/ASME VIII/PCC-2 text reproduced. Station 6's "Practice MDMT
Exemption Chart" is this book's own invented teaching tool (fictional group/thickness/
temperature values, disclaimed in-line) — not ASME UCS-66, and its own numbers carry no
[VERIFY] tag, exactly like the Practice Joint-Efficiency Table in Chapter 19/12. A
standalone Python verification script (Task 9 report) independently recomputed every
worked-example result, every drill's keyed answer, AND every distractor's stated wrong path
for both this file and 12, ending in an explicit ALL-PASS.

[VERIFY] tags in this chapter (each carries a new SME-PUNCHLIST.md row): the standard
hydrostatic test multiplier value (1.3, taught here); hydro/pneumatic minimum-test-
temperature and overpressure-protection precaution claims; the impact-testing-exemption-
determination scope claim itself (that the inspector must be able to determine the minimum
exempt metal temperature); the 0.7 fillet throat/leg conversion factor; the general
minimum-weld-size-at-openings logic claim; the nozzle-reinforcement concept characterization
(replacement of strength removed, limits of reinforcement); the external-pressure rules-
location claim; and the explicit "exam does not require external-pressure calculations"
scope claim (itself a direct, if reworded, restatement of a real BOK scope line, so it is
tagged and punchlisted like every other real-fact claim in this book rather than assumed
safe). No [VERIFY] tag sits on a Practice Vessel File value, an invented practice-chart
value, or any drill distractor.

35 drill Qs (stems-only), by station: Station 5 (pressure testing) Q1-8; Station 6
(impact-test exemption logic) Q9-16; Station 7 (weld sizes at openings) Q17-23; Station 8
(nozzle reinforcement, concepts only) Q24-29; Station 9 (external pressure, rules-awareness
only) Q30-35. Correct-answer sequence (generated programmatically, periodicity-checked
before drafting; options placed directly at their planned letter while drafting, per
convention):
A,D,C,C,A,D,C,D,B,A,D,A,A,C,B,A,D,B,D,D,B,C,B,C,A,C,A,B,A,B,C,D,B,D,B
Tally: A x9 (25.7%), B x9 (25.7%), C x8 (22.9%), D x9 (25.7%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 8.8% / 33.3% / 25.0% / 19.4% — all under the 40% defect
threshold. No repeated adjacent 4-block. Full script output in the Task 9 report. No
API 510/ASME/PCC-2 text quoted or closely paraphrased anywhere. Comment stripped at build.
-->

\newpage

# Chapter 12b · Calculation Bench II — The Judgment Five

The first four stations were mostly pure arithmetic: plug in numbers, get a number out.
This chapter's five stations lean more on **judgment layered on top of arithmetic** — a
temperature-corrected test pressure, a table lookup that only sometimes clears a vessel,
a factor applied in the right direction, and two stations (8 and 9) that are tested purely
as concepts, with no calculation at all. Knowing *when a calculation applies and when it
doesn't* is as much a tested skill here as the arithmetic itself.

## 12b.1 Station 5 — Pressure Testing

**what it is.** A pressure test — hydrostatic or pneumatic — confirms a vessel's boundary
holds at a pressure above its normal operating pressure. The **test pressure** itself is not
simply "some multiple of MAWP" — it also corrects for the fact that a vessel is often tested
at a different temperature than its design temperature, where the material's allowable
stress can differ:

> **test pressure = multiplier × MAWP × (S\_test ÷ S\_design)**

where the **multiplier** is the standard code factor for the test type — commonly cited as
**1.3 for a hydrostatic test** [VERIFY the exact multiplier value against current code] —
and **(S\_test ÷ S\_design)** is a stress-ratio correction comparing the material's allowable
stress at the temperature the test is actually run at against its allowable stress at the
vessel's design temperature. Both the multiplier and the stress ratio are given directly in
this station's stems; no code table lookup is required to work these drills.

**hydrostatic vs. pneumatic precautions.** A pressure test procedure generally specifies a
**minimum test temperature**, so the test is not run cold enough for the material to behave
in a brittle rather than ductile manner under the elevated test pressure — a concern that
applies to both test media but carries extra weight for a pneumatic test given how much more
energy a compressed gas stores at the same pressure [VERIFY]. A test procedure also
generally calls for **overpressure protection** — a relief device or a pressure-limiting
control on the test pump — so an excursion cannot climb past the intended test pressure
unchecked [VERIFY].

**why it matters.** Skipping the stress-ratio correction and using the multiplier alone
understates the pressure a properly corrected test would call for whenever the material is
actually stronger at the test temperature than at the design temperature.

**on the test.** Confirm three things before multiplying: the multiplier value stated for
that test type, the MAWP being tested from, and the direction and size of the given stress
ratio — then multiply all three together.

**memory hook.** **Test pressure is never just "MAWP times a number" — it's MAWP times the
code multiplier times a temperature-correction ratio, every time a ratio is given.**

### Worked Example 1 — Test pressure, ratio above 1.0

A vessel's nameplate MAWP = 300 psig (2,068.4 kPa). At the actual test temperature, the
material's allowable stress ratio S\_test ÷ S\_design = 1.05. Using a hydrostatic multiplier
of 1.3:

**US customary.** test pressure = 1.3 × 300 × 1.05 = **409.5 psig**.

**SI.** test pressure = 1.3 × 2,068.4 × 1.05 = **2,823.4 kPa**.

### Worked Example 2 — Test pressure, ratio below 1.0

A different vessel's nameplate MAWP = 450 psig (3,102.6 kPa). At the actual test
temperature, S\_test ÷ S\_design = 0.92. Using the same 1.3 hydrostatic multiplier:

**US customary.** test pressure = 1.3 × 450 × 0.92 = **538.2 psig**.

**SI.** test pressure = 1.3 × 3,102.6 × 0.92 = **3,710.8 kPa**.

A ratio below 1.0 still multiplies through exactly the same way — the formula does not care
whether the ratio pushes the result up or down.

### Station 5 Drill — Pressure Testing

**Q1.** What does the stress-ratio term (S\_test ÷ S\_design) in the test-pressure formula
account for?

A. The stress difference between test and design temperature
B. The vessel's corrosion allowance, unrelated to this particular formula
C. The joint efficiency of the tested seam, folded into this formula's multiplier value
D. The static head contributed by the column of test fluid in the vessel

**Q2.** A vessel's MAWP = 300 psig, S\_test ÷ S\_design = 1.05, and the hydrostatic
multiplier = 1.3. What is the test pressure?

A. 390.0 psig
B. 300.0 psig
C. 315.0 psig
D. 409.5 psig

**Q3.** A different vessel's MAWP = 450 psig, S\_test ÷ S\_design = 0.92, and the
hydrostatic multiplier = 1.3. What is the test pressure?

A. 585.0 psig
B. 414.0 psig
C. 538.2 psig
D. 450.0 psig

**Q4.** Why does using the multiplier alone (skipping the stress-ratio term) tend to
understate the needed test pressure when the material is actually stronger at test
temperature than at design temperature?

A. The multiplier alone overstates the needed pressure whenever the material is weaker at
   test temperature than at design temperature
B. The stress-ratio term replaces the multiplier in the formula whenever S\_test exceeds
   S\_design
C. The stress-ratio term scales the result upward for a genuinely stronger material
D. Temperature has no effect on the required test pressure under this formula, regardless
   of the stress ratio given

**Q5.** Why does hydrostatic and pneumatic test procedure generally specify a minimum test
temperature [VERIFY]?

A. To avoid a test run cold enough for brittle, not ductile, material behavior
B. To make sure the test fluid does not freeze inside the vessel, with no other reason
   behind the requirement
C. Minimum test temperature has nothing to do with material behavior under any circumstance
D. The minimum temperature exists purely to standardize paperwork across facilities, with
   no technical basis at all

**Q6.** What precaution does this station describe for guarding against accidental
overpressure while a test is in progress [VERIFY]?

A. No overpressure protection is ever needed once a vessel has passed its original design
   review
B. Overpressure protection is required only once the test pressure exceeds the vessel's
   original design pressure by a wide margin
C. Overpressure protection is satisfied by posting a warning sign near the test area
D. A relief or pressure-limiting means should be in place so an excursion can't exceed
   target

**Q7.** Why does this station describe a hydrostatic test as generally preferred over a
pneumatic test, where a liquid test is practical [VERIFY]?

A. Pneumatic testing is generally preferred because it avoids any risk of trapped test
   fluid corroding the vessel
B. Hydrostatic testing requires no minimum-test-temperature consideration at all, unlike
   pneumatic testing
C. A hydrostatic test's liquid medium stores far less energy than a compressed gas
D. The two test media are equally hazardous in every scenario, regardless of the pressure
   involved

**Q8.** A vessel's MAWP = 250 psig (1,723.7 kPa), the test is run exactly at design
temperature so S\_test ÷ S\_design = 1.00, and the hydrostatic multiplier = 1.3. What is the
test pressure?

A. 250.0 psig
B. 192.3 psig
C. 300.0 psig
D. 325.0 psig

### Station 5 Answer key

**Q1: A** The stress ratio corrects for allowable-stress difference between test
temperature and design temperature.  
**Q2: D** test pressure = 1.3 × 300 × 1.05 = 409.5 psig (2,823.4 kPa). Wrong paths: A = the stress-ratio term was omitted (1.3 × 300 only); B = the MAWP was reported alone, with neither the multiplier nor the ratio applied; C = only the stress-ratio term was applied, with the multiplier omitted (300 × 1.05).  
**Q3: C** test pressure = 1.3 × 450 × 0.92 = 538.2 psig (3,710.8 kPa). Wrong paths: A = the stress-ratio term was omitted (1.3 × 450 only); B = only the stress-ratio term was applied, with the multiplier omitted (450 × 0.92); D = the MAWP was reported alone, with neither the multiplier nor the ratio applied.  
**Q4: C** The stress ratio further scales the result to reflect a genuinely stronger
material at test temperature.  
**Q5: A** Minimum test temperature guards against brittle behavior under test pressure
[VERIFY].  
**Q6: D** A relief device or pressure-limiting control should guard against an
overpressure excursion [VERIFY].  
**Q7: C** A liquid stores far less energy than a compressed gas at the same pressure
[VERIFY].  
**Q8: D** test pressure = 1.3 × 250 × 1.00 = 325.0 psig (2,240.8 kPa). Wrong paths: A = the MAWP was reported alone, with no multiplier applied; B = the multiplier was inverted (divided by 1.3 instead of multiplying); C = an incorrect multiplier of 1.2 was used instead of the stated 1.3.

\newpage

## 12b.2 Station 6 — Impact-Test Exemption Logic

**what it is.** Not every vessel needs formal impact (Charpy) testing to confirm it will
behave in a ductile — not brittle — manner at its coldest expected metal temperature. This
station's scope, per the exam's own coverage of the topic, is finding the coldest metal
temperature a given material/thickness combination can run at without triggering that
requirement [VERIFY the exact exemption-determination scope against current code], generally
by combining two inputs — the material's temperature group and the governing thickness at
the location being evaluated — against an exemption reference. This station's own invented
teaching tool, the **PressurePass Practice MDMT Exemption Chart**, stands in for that lookup:

| Practice temperature group | Governing thickness | Chart exemption temperature |
|---|---|---|
| Practice Group I | ≤ 0.394 in (10 mm) | −20 °F (−28.9 °C) |
| Practice Group I | 0.394–0.787 in (10–20 mm) | 0 °F (−17.8 °C) |
| Practice Group II | ≤ 0.394 in (10 mm) | −50 °F (−45.6 °C) |
| Practice Group II | 0.394–0.787 in (10–20 mm) | −20 °F (−28.9 °C) |

> This chart is this book's own invented teaching tool — not ASME UCS-66 or any real
> exemption curve. Its group names and its four temperature values were chosen for
> arithmetic and logic practice only; do not carry any value on this chart onto a real
> exam or a real vessel.

**the decision flow.** Look up the material's group and the governing thickness on the
chart to get an exemption temperature. If the vessel's actual (or intended) MDMT is **at or
warmer than** that exemption temperature, the chart alone supports exemption from impact
testing. If the MDMT is **colder** than the chart's exemption temperature, the chart alone
does not exempt the vessel — but a **second, tested-basis path** can still support
exemption: documented impact-test data (from the original fabrication records) covering the
actual MDMT with adequate margin.

**when impact testing becomes required.** Per this station, impact testing generally
becomes required when **neither** the chart's thickness/group exemption temperature **nor**
a documented tested-basis margin supports operating at the vessel's actual (or intended)
MDMT.

**why it matters to an in-service inspector.** The original exemption determination was made
at design/fabrication time — but a repair, alteration, or rerate review can change the
governing thickness or the intended minimum operating temperature, and the inspector needs
to recognize whether such a change could push the vessel outside the basis its original
exemption or tested margin relied on.

**on the test.** Work the chart lookup first (group + thickness → exemption temperature),
compare it to the stated MDMT, and only reach for a tested-basis margin if the chart alone
does not clear the vessel.

**memory hook.** **Group and thickness pick the chart's exemption temperature. Colder than
that isn't automatically disqualifying — a documented tested margin is the second path in.**

### Worked Example — The cold-service vessel (Practice Vessel File)

V-104 (Propane Feed Drum) has a stamped MDMT of −20 °F (−28.9 °C) and a governing (nominal)
thickness of 0.4375 in (11.113 mm) — falling in the chart's 0.394–0.787 in band. For this
station's exercise, treat D-104's material as **Practice Group I** (an assignment made here
for teaching purposes, not a real material-group determination).

**chart lookup.** Practice Group I, 0.394–0.787 in band → chart exemption temperature =
**0 °F (−17.8 °C)**.

**compare to stamped MDMT.** D-104's stamped MDMT (−20 °F) is **colder** than the chart's
0 °F exemption temperature for that group and thickness — so the chart alone does **not**
exempt this vessel from impact testing.

**the tested-basis path.** D-104's on-file fabrication records show Charpy impact testing
down to −50 °F (−45.6 °C) — a full 30 °F (16.7 °C) of margin below the −20 °F stamped MDMT
(Practice Vessel File). That documented tested margin is the second path this station
teaches: even where the chart's group/thickness lookup alone would not clear the vessel, an
adequately margined, on-file impact-test result can support operating at the stamped MDMT
without further testing.

### Station 6 Drill — Impact-Test Exemption Logic

**Q9.** What two inputs does the Practice Exemption Chart use to look up an exemption
temperature?

A. The vessel's corrosion rate and its calculated remaining life at that location
B. The material's temperature group and the governing thickness at the location
C. The joint efficiency value and the radiographic examination level assigned
D. The static head value and the fluid's specific gravity at that location

**Q10.** Using the Practice Exemption Chart, what exemption temperature applies to Practice
Group I material at a governing thickness of 0.4375 in (the 0.394–0.787 in band)?

A. 0 °F (−17.8 °C)
B. −20 °F
C. −50 °F
D. 10 °F (−12.2 °C)

**Q11.** D-104's stamped MDMT is −20 °F (Practice Vessel File), and its chart exemption
temperature (Q10) is 0 °F. Does the chart alone exempt D-104 from impact testing?

A. Yes, because −20 °F is numerically "above" the chart value in a simple magnitude sense
B. Yes, because the chart does not apply to cold-service vessels
C. The chart is inconclusive, and no determination can be made from it either way
D. No, D-104's MDMT is colder than the chart's exemption temperature, so the chart doesn't
   exempt it

**Q12.** D-104's on-file fabrication records show impact testing down to −50 °F, against a
stamped MDMT of −20 °F (Practice Vessel File). What documented margin exists between the
tested temperature and the stamped MDMT?

A. 30 °F
B. 50 °F
C. 20 °F
D. 70 °F

**Q13.** What does the documented impact-test margin from Q12 provide, per this station's
teaching?

A. A second, tested-basis path to support operating at the stamped MDMT
B. Nothing; only the chart-based exemption path is ever valid
C. Proof that the vessel's corrosion rate is zero
D. A basis for increasing the vessel's MAWP

**Q14.** Per this station, when does impact testing generally become required, as opposed
to exempt?

A. Impact testing is required only for vessels fabricated before a specific year
B. Impact testing is required whenever the governing thickness exceeds the chart's
   thinnest listed band
C. When neither the chart nor a documented tested-basis margin supports the actual MDMT
D. Impact testing is required only for vessels operating above 200 °F, per this scenario

**Q15.** Why does this station say an in-service API 510 inspector needs to understand
impact-test exemption logic, even though the original exemption determination was made at
design/fabrication time?

A. The inspector's understanding matters only for the original fabrication paperwork, not
   for field decisions
B. So the inspector can recognize a later change that could push the vessel outside its
   original exemption basis
C. Only new-construction reviewers need this logic, since in-service work uses a separate
   chart
D. Exemption logic only matters for vessels that carry zero corrosion allowance
   whatsoever, per this framing

**Q16.** A different vessel (not in the Practice Vessel File) has a governing thickness of
0.30 in, Practice Group II — chart exemption temperature = −50 °F. Its actual MDMT is
−40 °F. Is this vessel exempt from impact testing on the chart alone?

A. Yes, its actual MDMT is warmer than the chart's exemption temperature, so the chart
   alone supports exemption
B. No — a governing thickness of 0.30 in falls outside the chart's covered range
C. The chart cannot be applied to this vessel, since it is not part of the Practice Vessel
   File appendix
D. Exemption cannot be determined here without first calculating the vessel's remaining
   corrosion allowance

### Station 6 Answer key

**Q9: B** Group and governing thickness are the chart's two lookup inputs.  
**Q10: A** Practice Group I, 0.394–0.787 in band → 0 °F (−17.8 °C). Wrong paths: B = this is the ≤ 0.394 in band's value for Group I, the wrong thickness band; C = this is Practice Group II's value, the wrong group; D = misread from the wrong row of the chart entirely.  
**Q11: D** −20 °F is colder than the 0 °F chart value, so the chart alone does not exempt
D-104.  
**Q12: A** −20 − (−50) = 30 °F (16.7 °C) of margin. Wrong paths: B = the tested temperature's magnitude was used alone, with no subtraction of the MDMT; C = only the MDMT's magnitude was used, with no reference to the tested temperature; D = the two temperatures' magnitudes were added instead of subtracted.  
**Q13: A** A documented tested-basis margin is a second exemption path, usable even where
the chart alone would not clear the vessel.  
**Q14: C** Impact testing is generally required when neither path supports the actual/
intended MDMT.  
**Q15: B** A later repair/alteration/rerate could push the vessel outside its original
exemption basis.  
**Q16: A** −40 °F is warmer than −50 °F, so the chart alone supports exemption.

\newpage

## 12b.3 Station 7 — Weld Sizes at Openings

**what it is.** A fillet weld's **leg** dimension and its effective **throat** dimension are
not the same measurement. The throat is the shorter perpendicular distance actually resisting
load across the weld, and it works out to roughly **0.7 times the leg** for a standard
equal-leg fillet weld [VERIFY the exact factor the exam expects]:

> **throat = 0.7 × leg**
> **leg = throat ÷ 0.7**

**minimum weld size at a nozzle attachment.** Per this station, the code-required minimum
weld size at a nozzle-to-shell attachment is generally driven by the thickness of the parts
being joined (thicker material generally needs a larger attachment weld) and the loading the
attachment weld must carry at that specific opening [VERIFY]. A nozzle opening removes shell
material and concentrates stress around the opening, so the attachment weld connecting the
nozzle to the shell must actually meet its own required size — an inspector checking an
opening should not assume an ordinary shell-seam weld is automatically adequate there.

**why it matters.** Throat-leg conversions come up whenever a field measurement is taken in
one dimension (usually the leg, since it is the easier one to gauge in the field) but the
code requirement is stated in the other.

**on the test.** Identify which dimension the problem gives you and which it asks for, then
apply the 0.7 factor in the correct direction — multiply to go from leg to throat, divide to
go from throat to leg.

**memory hook.** **Leg is what you can usually measure. Throat is what actually resists load.
Multiply by 0.7 to get from leg to throat; divide by 0.7 to go back.**

### Worked Example 1 — Leg to throat

A fillet weld's measured leg = 0.375 in (9.525 mm).

**throat.** = 0.7 × 0.375 = **0.2625 in** (SI: 0.7 × 9.525 = **6.6675 mm**).

### Worked Example 2 — Throat to leg

A fillet weld's required throat = 0.315 in (8.001 mm).

**leg.** = 0.315 ÷ 0.7 = **0.450 in** (SI: 8.001 ÷ 0.7 = **11.430 mm**).

### Station 7 Drill — Weld Sizes at Openings

**Q17.** What does the 0.7 factor relate, per this station [VERIFY the exact factor the
exam expects]?

A. The joint efficiency and the radiographic examination level
B. The corrosion allowance and the nominal thickness
C. The static head and the specific gravity
D. A fillet weld's leg dimension and its effective throat dimension

**Q18.** A fillet weld's measured leg = 0.500 in (12.700 mm). What is the throat?

A. 0.500 in
B. 0.350 in
C. 0.714 in
D. 0.450 in

**Q19.** A fillet weld's required throat = 0.245 in (6.223 mm). What is the leg?

A. 0.245 in
B. 0.172 in
C. 0.327 in
D. 0.350 in

**Q20.** Per this station, what two considerations generally drive the code-required
minimum weld size at a nozzle-to-shell attachment [VERIFY]?

A. The vessel's paint specification and the ambient humidity on the day of welding
B. The vessel's nameplate MAWP alone, with thickness playing no role whatsoever
C. The inspector's personal preference for weld appearance, nothing else
D. Joint thickness and the local weld loading

**Q21.** Why does this station say weld size matters more at a nozzle opening than at an
ordinary, unremarkable stretch of shell seam?

A. Openings carry the same weld-size requirement as a plain shell seam, since both use
   identical joint categories
B. A nozzle opening removes shell material and concentrates stress, so its attachment weld
   must meet its own required size
C. Nozzle welds are inspected only after the vessel returns to service, not during the
   repair itself
D. The nozzle weld's size only matters for vessels operating below atmospheric pressure

**Q22.** A fillet weld's measured leg = 0.625 in. What is the throat, in both units?

A. 0.625 in
B. 0.893 in
C. 0.4375 in
D. 0.500 in

**Q23.** A fillet weld's required throat = 0.28 in (7.112 mm). What is the leg?

A. 0.28 in
B. 0.40 in
C. 0.196 in
D. 0.35 in

### Station 7 Answer key

**Q17: D** The 0.7 factor relates a fillet weld's leg to its effective throat [VERIFY].  
**Q18: B** throat = 0.500 × 0.7 = 0.350 in (8.890 mm). Wrong paths: A = the leg was reported directly, with no conversion applied; C = the factor was inverted (divided by 0.7 instead of multiplying); D = an incorrect factor of 0.9 was used instead of 0.7.  
**Q19: D** leg = 0.245 ÷ 0.7 = 0.350 in (8.890 mm). Wrong paths: A = the throat was reported directly, with no conversion applied; B = the factor was inverted (multiplied by 0.7 instead of dividing); C = an incorrect factor of 0.75 was used instead of 0.7.  
**Q20: D** Thickness of the joined parts and the loading the weld must carry are the two
drivers [VERIFY].  
**Q21: B** An opening concentrates stress; its attachment weld must meet its own required
size.  
**Q22: C** throat = 0.625 × 0.7 = 0.4375 in (11.113 mm). Wrong paths: A = the leg was reported directly, with no conversion applied; B = the factor was inverted (divided by 0.7 instead of multiplying); D = an incorrect factor of 0.8 was used instead of 0.7.  
**Q23: B** leg = 0.28 ÷ 0.7 = 0.40 in (10.16 mm). Wrong paths: A = the throat was reported directly, with no conversion applied; C = the factor was inverted (multiplied by 0.7 instead of dividing); D = an incorrect factor of 0.8 was used instead of 0.7.

\newpage

## 12b.4 Station 8 — Nozzle Reinforcement (Concepts Only)

**what it is.** This station teaches two ideas only — no area calculation. **Replacement of
strength removed**: when an opening is cut into a shell or head, the surrounding structure
must be reinforced with enough additional metal to make up for the load-carrying material
the opening removed, rather than simply leaving the opening unreinforced [VERIFY]. **Limits
of reinforcement**: reinforcing metal only counts toward satisfying that requirement if it
falls within a defined zone close to the opening — both along the shell/head surface and out
along the nozzle neck — metal placed outside that zone does not help satisfy the requirement,
even if it is otherwise structurally present [VERIFY].

**how the reinforcing metal gets there.** Two general approaches supply it: a separate
**reinforcing pad** welded around the opening, or a nozzle neck built with **extra wall
thickness** beyond what its own pressure rating alone would require, so the excess thickness
itself supplies the needed reinforcing metal.

**why it matters to an in-service inspector.** The exam does not expect a candidate to work
the full reinforcement area calculation — only to understand these two concepts well enough
to recognize when an opening's surrounding structure looks under-built, damaged, or thinned
in a way that could threaten its reinforcement. Corrosion eating into a reinforcing pad, for
example, is a more significant finding than the same corrosion on an unremarkable stretch of
plain shell, because the pad exists specifically to make up for the strength the opening
removed.

**on the test.** Expect purely conceptual items here — what the two ideas mean, why they
exist, and what an inspector should notice in the field — never a numeric area check.

**memory hook.** **An opening takes strength away. Reinforcement gives it back — but only the
metal inside the defined zone actually counts.**

### Station 8 Drill — Nozzle Reinforcement

**Q24.** What does "replacement of strength removed" mean, per this station [VERIFY]?

A. The opening is filled back in with weld metal instead of using a reinforcing pad
B. The nozzle must be replaced with an identical nozzle every time it is reinforced
C. An opening cut into a shell or head needs enough added metal to replace what it
   removed
D. Reinforcement replaces the vessel's original corrosion allowance

**Q25.** What is the "limits of reinforcement" idea, per this station [VERIFY]?

A. Only metal within a defined zone near the opening counts
B. There is no limit; any reinforcing metal anywhere on the vessel counts equally, no
   matter how far away
C. The limit refers only to the maximum number of nozzles a vessel is permitted to have
D. The limit refers to the maximum corrosion rate a reinforced opening is permitted to
   experience

**Q26.** Why should an inspector care about nozzle reinforcement concepts during a field
inspection, even without personally running the full area calculation?

A. The inspector only needs to think about nozzle reinforcement if the vessel has zero
   corrosion allowance remaining
B. Nozzle reinforcement concepts apply only to vessels still under their original
   fabrication warranty
C. To recognize when an opening's surrounding structure looks under-built or damaged
D. Nozzle reinforcement concepts matter only for vessels with zero corrosion allowance,
   per this framing

**Q27.** What does the API 510 exam NOT require an inspector-candidate to do regarding
nozzle reinforcement, per the scope this station follows [VERIFY]?

A. Perform the full nozzle-reinforcement area calculation
B. Recognize that openings need any reinforcement at all
C. Understand that a reinforcing pad exists as one way to supply reinforcing metal
D. Acknowledge that nozzles are ever inspected

**Q28.** Per this station, name two general ways a design can supply the reinforcing metal a
replacement-of-strength requirement calls for.

A. Increasing the vessel's corrosion allowance everywhere on the shell, not just locally
B. A reinforcing pad welded around the opening, or extra nozzle-neck wall thickness
C. Selecting a higher joint efficiency for the shell's longitudinal seam alone
D. Lowering the vessel's design pressure until reinforcement is no longer structurally
   needed

**Q29.** An inspector finds significant corrosion on a reinforcing pad surrounding a nozzle
opening. Why is that finding potentially more significant than similar corrosion on an
unremarkable stretch of plain shell, per this station?

A. The reinforcing pad exists specifically to make up for the strength the opening
   removed, so thinning it can erode that reinforcement
B. Corrosion on a reinforcing pad is treated the same as corrosion on the vessel's paint
   layer
C. Reinforcing pads resist corrosion better than the shell, because they are typically a
   thicker cut of the same material
D. Corrosion on a reinforcing pad automatically means the entire vessel must be replaced
   immediately, with no engineering evaluation

### Station 8 Answer key

**Q24: C** Reinforcement makes up for the load-carrying material an opening removed
[VERIFY].  
**Q25: A** Only reinforcing metal within the defined zone near the opening counts
[VERIFY].  
**Q26: C** Field awareness lets the inspector recognize threats to an opening's
reinforcement.  
**Q27: A** The exam does not require the full area calculation, only the concepts
[VERIFY].  
**Q28: B** A reinforcing pad or an extra-thick nozzle neck are the two general approaches.  
**Q29: A** A thinning reinforcing pad erodes the specific reinforcement the opening depends
on.

\newpage

## 12b.5 Station 9 — External Pressure (Rules-Awareness Only)

**what it is.** This station teaches awareness, not arithmetic — the API 510 exam does not
require an inspector-candidate to perform external-pressure design calculations [VERIFY].
What it does expect is an understanding of what external pressure does to a shell and why
the rules governing it exist.

**how external pressure threatens a shell, conceptually.** Internal pressure tends to stress
a shell in tension, resisted mainly by the material's tensile strength. External pressure
tends to push the shell **inward**, and risks a sudden **buckling/collapse** failure governed
more by geometry — thickness, unsupported length, diameter — than by simple tensile strength
alone. This is a fundamentally different failure mode from anything the internal-pressure
formulas in Station 4 address.

**why stiffening rings exist.** A stiffening ring shortens the effective unsupported length
of shell that could buckle under external pressure — conceptually similar to how bracing a
slender column at intervals raises the load it can carry before buckling [VERIFY the exact
stiffening-ring design logic against current code].

**where the rules live.** The rules governing shell and tube design under external pressure
sit in a dedicated section of the applicable ASME code, referenced here for awareness only,
not for calculation [VERIFY the exact paragraph/section location against the current code
edition].

**a common in-service scenario.** A vessel designed mainly for internal pressure can still
experience an external-pressure event in service — most commonly during a shutdown, steam-out,
or vacuum-purge evolution that pulls the vessel below atmospheric pressure even though it
normally runs pressurized.

**why it matters.** An inspector who recognizes when a vessel could see an external-pressure
event, and who understands that stiffening rings and shell geometry govern its resistance to
buckling, can flag a real risk in the field — without personally working the external-
pressure design formulas the exam does not require.

**on the test.** Expect purely conceptual items here — what buckling is, why stiffening
rings exist, and when external pressure can occur — never a numeric external-pressure
calculation.

**memory hook.** **Internal pressure stretches a shell; external pressure can buckle it. The
exam wants you to understand why stiffening rings exist — not to calculate them.**

### Station 9 Drill — External Pressure

**Q30.** How does external pressure threaten a shell differently than internal pressure,
per this station?

A. External pressure and internal pressure both produce failure through simple tensile
   overload of the material
B. Internal pressure stresses the shell in tension, while external pressure risks a
   geometry-governed buckling failure
C. External pressure only matters for vessels made from low-alloy steel, per this
   scenario
D. External pressure has no effect on a shell unless the vessel is also over-pressurized
   internally at the same time

**Q31.** Why do stiffening rings exist, per this station [VERIFY]?

A. A stiffening ring exists purely to add corrosion allowance at that specific location
B. A stiffening ring exists to increase the vessel's internal-pressure joint efficiency
   rating
C. A stiffening ring shortens the shell length that could buckle under external pressure
D. A stiffening ring exists only to provide a lifting point during original fabrication

**Q32.** Where do the external-pressure design rules generally live, per this station
[VERIFY]?

A. In the same joint-efficiency table this book's Station 2 teaches
B. In API RP 577
C. In the Practice Vessel File appendix at the back of this book
D. In a dedicated ASME section governing external pressure, for awareness only

**Q33.** Does the API 510 exam require an inspector-candidate to perform external-pressure
design calculations, per this station [VERIFY]?

A. Yes, external-pressure calculations are a major scored component of the exam, per
   this framing
B. No — conceptual understanding is expected, not the calculation itself
C. Yes, but only for vessels built before 1990, per this scenario
D. No, because external pressure only occurs on vessels specifically fabricated as vacuum
   vessels

**Q34.** What in-service scenario commonly produces external pressure on a vessel designed
mainly for internal pressure?

A. External pressure results only from a nameplate MAWP that was calculated incorrectly at
   fabrication
B. External pressure occurs only during the vessel's original hydrostatic test, and at
   no other time in its service life
C. External pressure is purely a theoretical condition this station teaches for
   completeness only, with no real in-service occurrence
D. A shutdown, steam-out, or vacuum-purge evolution can pull a normally-pressurized
   vessel below atmospheric pressure

**Q35.** Given that the exam does not require the external-pressure calculation itself
[VERIFY], what is this station's practical takeaway for an inspector?

A. External pressure risk can be fully assessed from the nameplate MAWP alone, without
   field judgment
B. Recognize the risk of an external-pressure event and the role of stiffening rings
C. An inspector should perform the full external-pressure calculation in the field before
   flagging any concern
D. External-pressure awareness is relevant only to new-vessel designers, not to in-service
   inspection

### Station 9 Answer key

**Q30: B** Internal pressure stresses in tension; external pressure risks a geometry-
governed buckling failure.  
**Q31: C** A stiffening ring shortens the unsupported shell length that could buckle
[VERIFY].  
**Q32: D** The rules sit in a dedicated ASME external-pressure design section, for
awareness only [VERIFY].  
**Q33: B** The exam expects conceptual understanding, not the calculation itself
[VERIFY].  
**Q34: D** A shutdown/steam-out/vacuum-purge evolution can pull a vessel below atmospheric
pressure.  
**Q35: B** Recognize external-pressure risk and the role of stiffening rings, without
working the formulas.
