<!-- drafting-notes
Ch 7 "Calculation Workshop" — CodePass Book 1 (ICC Fire Inspector I, Exam 66, 2024
edition), Task 10. Teaches the three quantitative skills Exam 66 tests directly —
occupant-load determination, egress capacity/required width, and fire-flow evaluation —
as three worked "stations" (formula -> substitution -> result), all run on the invented
Brackenfield Crossing Complex from `19-practice-building-file.md`, then a 26-item drill
bank exercising the same three skills.

COPYRIGHT: no IFC/IBC/IFSTA text, table, or figure reproduced anywhere in this file. Every
numeric factor used below is either (a) drawn from the Practice Building File's
VALUES-INDEX and cited "(Practice Building File)," or (b) stated directly in a drill's own
stem as a stand-alone invented value, per CONVENTIONS.md's three-sources-of-truth rule —
no real code occupant-load factor, egress-capacity factor, or fire-flow figure is cited as
fact anywhere in this chapter. No "shall be" / "shall not" / "is permitted to" or other
reproduced code phrasing appears anywhere below (manual red-flag scan). No [VERIFY] tags
appear in this chapter — every number here is either a Practice-Building-File value or a
stand-alone invented drill value, neither of which is a real-code claim.

MCQ bank: 26 items — Station 1 (Occupant-Load Determination) Q1-Q9, Station 2 (Egress
Capacity & Required Width, including two travel-distance comparisons) Q10-Q18, Station 3
(Fire-Flow Evaluation) Q19-Q26. Answer-letter sequence (6 A / 7 B / 6 C / 7 D of 26, no
same-letter run longer than 2, no repeated 4-question letter window anywhere in the file)
was generated with a constrained script BEFORE drafting, then content was written to fit
the pre-set key position per question. All four options in every item follow one shared
template per item (plain "N occupants" for Station 1 items; "X in required; provided Y in
-> verdict[, margin/deficit]" for Station 2 width items; "within/exceeds limit by N ft" for
travel-distance items; "N gal"/"N gpm"/"N minutes" for Station 3 items) — no parenthetical
or qualifying clause appears on the keyed option alone; "why the distractors are wrong"
lives only in the answer-key rationale line. Distractors are wrong on substance (a
mis-applied factor from a different space, a forgotten round-up, an omitted space in a
combined-load sum, a flipped adequate/not-adequate conclusion, a swapped required-vs-
available comparison) rather than via absolute-word framing — no always/never/only/all/
none/every/entirely/exclusively appears in any option in this file, keeping both the keyed
and distractor absolute-word rate at 0%. All 26 calculation keys were independently
recomputed by hand before this task was reported done; the four Station-2 width rows and
both travel-distance rows cross-checked exact against the Practice Building File's own
Egress Components table. Comment stripped at build.
-->

\newpage

# Chapter 7 · Calculation Workshop

Three skills on Exam 66 are calculated, not looked up: figuring out how many people a space is planned for, checking whether its exits are wide enough for that many people, and evaluating whether a water supply meets a building's fire-flow needs. This chapter walks each skill once, step by step — formula, then substitution, then result — using one invented building, the Brackenfield Crossing Complex (Practice Building File), so every number below traces back to a single consistent set of facts. After the three worked stations, a 26-question drill bank gives you practice on all three skills, some drawn from the same building and some from fresh stand-alone numbers stated directly in the stem. For every drill item, work the arithmetic yourself before checking the answer key — the key shows the full calculation, not just the final number, so you can find exactly where your own work diverged if it doesn't match.

## 7.1 Station 1 — Occupant-Load Determination

**The formula.** Occupant load = floor area ÷ occupant-load factor, with any fractional result rounded UP to the next whole person. When a single egress component (a corridor, a stairway, a shared exit) serves more than one space, calculate each space's load separately first, then add the individual results together.

**Worked example — a single space.** Concourse Retail Floor's floor area is 8,200 sq ft, and its Mercantile occupant-load factor is 30 sq ft per person (Practice Building File). Substituting: 8,200 ÷ 30 = 273.33. That raw quotient rounds UP to **274 occupants**, even though the fractional part (0.33) is well under a half — the round-up rule doesn't care how small the fraction is, only whether one exists.

**Worked example — combining spaces.** Level 2's south corridor serves two rooms at once: Pre-Function Lobby (2,100 sq ft ÷ 7 sq ft/person = 300.00 → 300 occupants) and Breakout Meeting Room A (1,350 sq ft ÷ 18 sq ft/person = 75.00 → 75 occupants), both Practice Building File values. Neither room's load is calculated against the corridor's own area — the corridor doesn't have an occupant-load factor of its own, because people don't linger there the way they do in the rooms it serves. Instead, the two already-calculated room loads are added: 300 + 75 = **375 occupants** served by that corridor. This combined figure carries straight into Station 2 below.

**Worked example — a fixed-count method instead of area ÷ factor.** Not every space uses the area ÷ factor method. Level 5's Residential Dwelling Units (Practice Building File) are counted with a fixed per-unit planning figure instead: 14 dwelling units × 2 occupants per unit = **28 occupants**, independent of any individual unit's square footage. Reading a floor plan correctly means recognizing which method a given space calls for before reaching for the division key — an exam scenario can test that recognition before it ever asks for the number.

## 7.2 Station 2 — Egress Capacity & Required Width

**The formula.** Required width = occupant load served × the applicable capacity factor, rounded UP to the next whole inch. A level component (a door or a corridor) and a stairway are not interchangeable — each uses its own factor, and applying the wrong one changes the result even though the arithmetic itself is done correctly.

**Worked example — a comfortable margin.** Grand Event Hall's exit doors serve its full occupant load of 640, and the Practice Building File's door/corridor capacity factor is 0.25 in of clear width per occupant. Substituting: 640 × 0.25 = 160.00 → **160 in required**. The four door pairs actually installed provide 288 in of clear width combined (72 in each, or 24 ft total, dual-unit check) — comfortably above the 160 in required, a margin of +128 in.

**Worked example — a tight margin.** The Level 2 south corridor's combined load of 375 occupants (calculated above in Station 1) is checked against the same 0.25 in/occupant factor: 375 × 0.25 = 93.75 → round UP to **94 in required**. The corridor's provided width is 96 in (8 ft) — still adequate, but by only 2 in. This is the pass-but-barely case: the round-up rule matters most exactly here, because rounding the raw 93.75 down to 93 in would have overstated the margin by a full inch.

**Worked example — a stairway, a different factor.** Level 3's two exit stairways together serve the whole floor's occupant load: 114 (Open-Plan Office Suite) + 113 (Training Room) = 227 occupants. Stairways use the Practice Building File's separate stairway capacity factor of 0.40 in per occupant, not the door/corridor factor: 227 × 0.40 = 90.8 → round UP to **91 in required**. The two stairways provide 48 in each, 96 in combined — adequate, a margin of +5 in.

**A related comparison — maximum travel distance.** Egress evaluation isn't only about width; it also checks how far an occupant has to walk to reach an exit against an allowable maximum, a straight subtraction rather than a multiplication. Grand Event Hall's allowable travel distance is 250 ft, and its measured longest travel path is 118 ft (Practice Building File): 250 − 118 = **132 ft to spare**, within the allowable limit.

## 7.3 Station 3 — Fire-Flow Evaluation

**The formulas.** Total water volume needed = required flow (gpm) × required duration, with duration converted to minutes first if it's stated in hours. Adequacy of an available supply = available flow − required flow; a positive result is a surplus (adequate), a negative result is a deficit (not adequate).

**Worked example — volume from flow and duration.** The Practice Building File's required fire flow for the whole building is 4,750 gpm, sustained for a required duration of 4 hours. Converting duration first: 4 hours × 60 min/hour = 240 min. Substituting: 4,750 gpm × 240 min = **1,140,000 gal** — the total volume the water supply has to be able to deliver to meet this building's required duration, not just its required rate.

**Worked example — comparing required to available.** The site's private fire-main loop delivers an available fire flow of 5,200 gpm (Practice Building File). Comparing to the 4,750 gpm required: 5,200 − 4,750 = **+450 gpm**, a surplus — the available supply is adequate, with 450 gpm to spare.

**Worked example — a smaller system, the same two formulas.** The building's sprinkler system demand is 550 gpm, with a required water-supply duration of 60 minutes (Practice Building File): 550 gpm × 60 min = **33,000 gal**. Its standpipe system's required flow is 750 gpm — made up of 500 gpm for the first riser plus 250 gpm for the second riser — with a required duration of 30 minutes: 750 gpm × 30 min = **22,500 gal**. Same two formulas as the whole-building figures above, just applied to a smaller system's own numbers — the method doesn't change with the system's size.

\newpage

## 7.4 Calculation Workshop Drill Bank

The 26 questions below drill the three stations above — Occupant-Load Determination (Q1-Q9), Egress Capacity & Required Width (Q10-Q18, including two travel-distance comparisons), and Fire-Flow Evaluation (Q19-Q26). Items citing "(Practice Building File)" restate every value they use from Brackenfield Crossing's VALUES-INDEX; other items state their own stand-alone invented values directly in the stem. Work each calculation yourself before checking the answer key — every key line shows the full formula → substitution → result, so you can pinpoint exactly where your own arithmetic diverged if your answer doesn't match.

#### Station 1 Drills — Occupant-Load Determination

**Q1.** Anchor Boutique Suite has a floor area of 3,600 sq ft and an occupant-load factor of 40 sq ft per person (Practice Building File). Determine its occupant load.

A. 72 occupants.
B. 80 occupants.
C. 120 occupants.
D. 90 occupants.

**Q2.** Workshop and Fabrication Bay has a floor area of 4,500 sq ft and an occupant-load factor of 150 sq ft per person (Practice Building File). Determine its occupant load.

A. 18 occupants.
B. 30 occupants.
C. 45 occupants.
D. 150 occupants.

**Q3.** Back-of-House Stockroom has a floor area of 2,800 sq ft and an occupant-load factor of 250 sq ft per person (Practice Building File). Determine its occupant load.

A. 9 occupants.
B. 12 occupants.
C. 11 occupants.
D. 14 occupants.

**Q4.** Level 2's south corridor serves two rooms at once: Pre-Function Lobby, with a calculated occupant load of 300, and Breakout Meeting Room A, with a calculated occupant load of 75 (Practice Building File). Determine the combined occupant load the corridor serves.

A. 300 occupants.
B. 75 occupants.
C. 375 occupants.
D. 640 occupants.

**Q5.** Training Room has a floor area of 2,250 sq ft and an occupant-load factor of 20 sq ft per person (Practice Building File). Determine its occupant load.

A. 112 occupants.
B. 90 occupants.
C. 113 occupants.
D. 115 occupants.

**Q6.** Residential Dwelling Units consists of 14 individual apartments, and the Practice Building File counts this space with a fixed planning figure of 2 occupants per dwelling unit rather than an area ÷ factor calculation. Determine its occupant load and the method that produces it.

A. 28 occupants, using the fixed 2-occupants-per-unit method.
B. 91 occupants, using an area ÷ factor calculation applied to the total dwelling-unit area.
C. 14 occupants, using one occupant assumed per dwelling unit.
D. 35 occupants, using a 2.5-occupants-per-unit assumption.

**Q7.** A stand-alone banquet room (not part of the Practice Building File) measures 9,000 sq ft of gross floor area, but built-in stage risers, a fixed catering counter, and a mechanical chase reduce its actually-occupied net floor area to 7,800 sq ft. Its stated occupant-load factor of 15 sq ft per person applies to net floor area, not gross. Determine its occupant load.

A. 520 occupants, using the net floor area figure.
B. 600 occupants, using the gross floor area figure.
C. 390 occupants, using the net floor area figure with a 20 sq ft/person factor.
D. 560 occupants, using the average of the gross and net floor area figures.

**Q8.** A stand-alone assembly room (not part of the Practice Building File) has a floor area of 3,300 sq ft and an occupant-load factor of 15 sq ft per person. Determine its occupant load.

A. 165 occupants.
B. 330 occupants.
C. 220 occupants.
D. 219 occupants.

**Q9.** General Storage Room has a floor area of 6,000 sq ft and an occupant-load factor of 250 sq ft per person (Practice Building File). Determine its occupant load.

A. 24 occupants.
B. 20 occupants.
C. 40 occupants.
D. 25 occupants.

#### Station 2 Drills — Egress Capacity & Required Width

**Q10.** Grand Event Hall's exit doors serve its full occupant load of 640, and the door/corridor capacity factor is 0.25 in of clear width per occupant. The four door pairs installed provide 288 in of clear width combined (Practice Building File). Determine the required width and whether the provided width is adequate.

A. 160 in required; provided 288 in → not adequate, deficit of 128 in.
B. 160 in required; provided 288 in → adequate, +128 in margin.
C. 256 in required; provided 288 in → adequate, +32 in margin.
D. 128 in required; provided 288 in → adequate, +160 in margin.

**Q11.** Level 2's south corridor serves a combined occupant load of 375, and the door/corridor capacity factor is 0.25 in of clear width per occupant. Its provided width is 96 in (Practice Building File). Determine the required width and whether the provided width is adequate.

A. 93 in required; provided 96 in → adequate, +3 in margin.
B. 75 in required; provided 96 in → adequate, +21 in margin.
C. 19 in required; provided 96 in → adequate, +77 in margin.
D. 94 in required; provided 96 in → adequate, +2 in margin.

**Q12.** Level 2's north corridor serves Breakout Meeting Room B's occupant load of 55, and the door/corridor capacity factor is 0.25 in of clear width per occupant. Its provided width is 44 in (Practice Building File). Determine the required width and whether the provided width is adequate.

A. 13 in required; provided 44 in → adequate, +31 in margin.
B. 22 in required; provided 44 in → adequate, +22 in margin.
C. 14 in required; provided 44 in → adequate, +30 in margin.
D. 14 in required; provided 44 in → not adequate, deficit of 30 in.

**Q13.** Level 3's two exit stairways together serve the whole floor's occupant load of 227, and the stairway capacity factor is 0.40 in of clear width per occupant. The two stairways provide 96 in of clear width combined (Practice Building File). Determine the required width and whether the provided width is adequate.

A. 57 in required; provided 96 in → adequate, +39 in margin.
B. 90 in required; provided 96 in → adequate, +6 in margin.
C. 91 in required; provided 96 in → not adequate, deficit of 5 in.
D. 91 in required; provided 96 in → adequate, +5 in margin.

**Q14.** A stand-alone meeting-room corridor (not part of the Practice Building File) serves 220 occupants and uses this drill's own stated capacity factor of 0.20 in of clear width per occupant. Its provided width is 48 in. Determine the required width and whether the provided width is adequate.

A. 44.0 in required; provided 48 in → not adequate, deficit of 4.0 in.
B. 55.0 in required; provided 48 in → not adequate, deficit of 7.0 in.
C. 22.0 in required; provided 48 in → adequate, +26.0 in margin.
D. 44.0 in required; provided 48 in → adequate, +4.0 in margin.

**Q15.** Grand Event Hall's maximum allowable travel distance is 250 ft, and its measured longest travel path is 118 ft (Practice Building File). Determine whether the measured path is within the allowable limit, and by how much.

A. Within limit, 132 ft to spare.
B. Within limit, 142 ft to spare.
C. Exceeds the limit by 132 ft.
D. Within limit, 118 ft to spare.

**Q16.** Level 3's Open-Plan Office Suite has a maximum allowable travel distance of 300 ft, and its measured longest travel path is 187 ft (Practice Building File). Determine whether the measured path is within the allowable limit, and by how much.

A. Exceeds the limit by 113 ft.
B. Within limit, 187 ft to spare.
C. Within limit, 113 ft to spare.
D. Within limit, 123 ft to spare.

**Q17.** A stand-alone conference wing (not part of the Practice Building File) has an occupant load of 500 and uses a stated door/corridor capacity factor of 0.30 in of clear width per occupant. Its provided corridor width is 140 in. Determine the required width and whether the provided width is adequate.

A. 150.0 in required; provided 140 in → adequate, +10.0 in margin.
B. 150.0 in required; provided 140 in → not adequate, deficit of 10.0 in.
C. 120.0 in required; provided 140 in → adequate, +20.0 in margin.
D. 155.0 in required; provided 140 in → not adequate, deficit of 15.0 in.

**Q18.** A stand-alone training suite (not part of the Practice Building File) has two adjoining rooms feeding a single shared corridor: Room 1 with an occupant load of 140 and Room 2 with an occupant load of 95. The shared corridor uses a stated door/corridor capacity factor of 0.25 in of clear width per occupant, and its provided width is 60 in. Determine the combined occupant load served, the required width, and whether the provided width is adequate.

A. 235 combined occupants; 59 in required; provided 60 in → adequate, +1 in margin.
B. 140 combined occupants; 35 in required; provided 60 in → adequate, +25 in margin.
C. 235 combined occupants; 58 in required; provided 60 in → adequate, +2 in margin.
D. 235 combined occupants; 59 in required; provided 60 in → not adequate, deficit of 1 in.

#### Station 3 Drills — Fire-Flow Evaluation

**Q19.** The Practice Building File's required fire flow for the whole building is 4,750 gpm, sustained for a required duration of 4 hours. Determine the total water volume needed to sustain the required fire flow for its full required duration.

A. 19,000 gal.
B. 132,000 gal.
C. 1,040,000 gal.
D. 1,140,000 gal.

**Q20.** The Practice Building File's required fire flow is 4,750 gpm, and the site's available fire flow (private fire-main loop) is 5,200 gpm. Determine whether the available supply is adequate, and by how much.

A. Deficient by 450 gpm.
B. Adequate, surplus of 550 gpm.
C. Adequate, surplus of 350 gpm.
D. Adequate, surplus of 450 gpm.

**Q21.** The Practice Building File's sprinkler system demand is 550 gpm, with a required water-supply duration of 60 minutes. Determine the total water volume needed to sustain that demand for its full required duration.

A. 16,500 gal.
B. 33,000 gal.
C. 45,000 gal.
D. 32,000 gal.

**Q22.** The Practice Building File's standpipe system has a required flow of 750 gpm, with a required duration of 30 minutes. Determine the total water volume needed to sustain that flow for its full required duration.

A. 45,000 gal.
B. 16,500 gal.
C. 22,500 gal.
D. 21,500 gal.

**Q23.** The Practice Building File's standpipe system serves 2 risers, one in each of the two exit stairways: the first riser is rated for 500 gpm and the second riser is rated for 250 gpm. Determine the standpipe system's total required flow.

A. 500 gpm.
B. 250 gpm.
C. 700 gpm.
D. 750 gpm.

**Q24.** A stand-alone fire-flow drill (not part of the Practice Building File) requires a sustained flow of 1,500 gpm for a duration of 120 minutes. Determine the total water volume needed to sustain that flow for its full duration.

A. 180,000 gal.
B. 18,000 gal.
C. 170,000 gal.
D. 9,000,000 gal.

**Q25.** A stand-alone commercial block (not part of the Practice Building File) has a required fire flow of 2,200 gpm, and its available water supply delivers 2,000 gpm. Determine whether the available supply is adequate, and by how much.

A. Adequate, surplus of 200 gpm.
B. Deficient by 200 gpm.
C. Deficient by 2,200 gpm.
D. Deficient by 220 gpm.

**Q26.** A stand-alone tank truck (not part of the Practice Building File) holds 90,000 gal of water and is being drawn down at a sustained rate of 1,000 gpm. Determine how long the tank can sustain that draw before running dry.

A. 100 minutes.
B. 90 minutes.
C. 80 minutes.
D. 9 minutes.

### Answer key

**Q1: D** 3,600 sq ft ÷ 40 sq ft/person = 90.00 → 90 occupants (Practice Building File, Anchor Boutique Suite; exact division, no rounding needed; Option C reuses the Concourse Retail Floor's 30 sq ft/person factor by mistake).
**Q2: B** 4,500 sq ft ÷ 150 sq ft/person = 30.00 → 30 occupants (Practice Building File, Workshop and Fabrication Bay; Option A applies the Storage factor of 250 sq ft/person and Option D applies the Mercantile factor of 30 sq ft/person, both from other spaces in error).
**Q3: B** 2,800 sq ft ÷ 250 sq ft/person = 11.2 → 12 occupants (Practice Building File, Back-of-House Stockroom; Option C truncates the raw quotient instead of rounding up).
**Q4: C** 300 occupants (Pre-Function Lobby) + 75 occupants (Breakout Meeting Room A) = 375 occupants (Practice Building File, Level 2 south corridor's combined load; each space's occupant load is calculated separately, then summed for the shared egress component).
**Q5: C** 2,250 sq ft ÷ 20 sq ft/person = 112.5 → 113 occupants (Practice Building File, Training Room; Option A rounds down instead of up; Option B applies the Level 4 classroom factor of 25 sq ft/person in error).
**Q6: A** 14 dwelling units × 2 occupants/unit = 28 occupants (Practice Building File, Residential Dwelling Units; this space uses the fixed per-unit planning method the file states for it, not an area ÷ factor calculation).
**Q7: A** 7,800 sq ft net floor area ÷ 15 sq ft/person = 520.00 → 520 occupants, using the net area because the stem specifies the stated factor applies to net floor area, not the room's 9,000 sq ft gross figure (Option B applies the gross figure instead).
**Q8: C** 3,300 sq ft ÷ 15 sq ft/person = 220.00 → 220 occupants (exact division, no rounding needed).
**Q9: A** 6,000 sq ft ÷ 250 sq ft/person = 24.00 → 24 occupants (Practice Building File, General Storage Room; Option B applies the Regulated Materials Storage Room's 300 sq ft/person factor and Option C applies the Workshop's 150 sq ft/person factor, both in error).
**Q10: B** 640 occupants × 0.25 in/occupant = 160.00 → 160 in required; provided 288 in (4 door pairs × 72 in) → adequate, +128 in margin (Practice Building File, Grand Event Hall exit doors; Option C applies the 0.40 in/occupant stairway factor to a door/corridor component in error).
**Q11: D** 375 occupants × 0.25 in/occupant = 93.75 → round up to 94 in required; provided 96 in → adequate, +2 in margin (Practice Building File, Level 2 south corridor — a tight-margin pass; Option A fails to round the raw quotient up).
**Q12: C** 55 occupants × 0.25 in/occupant = 13.75 → round up to 14 in required; provided 44 in → adequate, +30 in margin (Practice Building File, Level 2 north corridor; Option B applies the stairway factor in error).
**Q13: D** 227 occupants × 0.40 in/occupant = 90.8 → round up to 91 in required; provided 96 in (2 stairs × 48 in) → adequate, +5 in margin (Practice Building File, Level 3 exit stairways; Option A applies the door/corridor factor in error).
**Q14: D** 220 occupants × 0.20 in/occupant = 44.0 in required; provided 48 in → adequate, +4.0 in margin (Option B substitutes a 0.25 in/occupant factor that this stand-alone drill never stated).
**Q15: A** 250 ft allowable − 118 ft measured = 132 ft to spare, within limit (Practice Building File, Grand Event Hall travel distance).
**Q16: C** 300 ft allowable − 187 ft measured = 113 ft to spare, within limit (Practice Building File, Level 3 Open-Plan Office Suite travel distance).
**Q17: B** 500 occupants × 0.30 in/occupant = 150.0 in required; provided 140 in → not adequate, deficit of 10.0 in.
**Q18: A** 140 occupants + 95 occupants = 235 combined occupants; 235 × 0.25 in/occupant = 58.75 → round up to 59 in required; provided 60 in → adequate, +1 in margin (Option C fails to round the raw quotient up).
**Q19: D** 4 hours × 60 min/hour = 240 min; 4,750 gpm × 240 min = 1,140,000 gal (Practice Building File, required fire flow and its 4-hour required duration).
**Q20: D** 5,200 gpm available − 4,750 gpm required = 450 gpm; adequate, surplus of 450 gpm (Practice Building File, available fire flow vs. required fire flow).
**Q21: B** 550 gpm × 60 min = 33,000 gal (Practice Building File, sprinkler system demand and its 60-minute required duration).
**Q22: C** 750 gpm × 30 min = 22,500 gal (Practice Building File, standpipe required flow and its 30-minute required duration).
**Q23: D** 500 gpm (first riser) + 250 gpm (second riser) = 750 gpm total (Practice Building File, standpipe system's two risers).
**Q24: A** 1,500 gpm × 120 min = 180,000 gal.
**Q25: B** 2,000 gpm available − 2,200 gpm required = −200 gpm; deficient by 200 gpm.
**Q26: B** 90,000 gal ÷ 1,000 gpm = 90 minutes (= 1.5 hours).
