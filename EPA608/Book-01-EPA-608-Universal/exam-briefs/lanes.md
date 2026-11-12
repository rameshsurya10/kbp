# Exam lane allocation (scaffold 2026-11-12; anchors filled 2026-11-12)

Three Universal practice exams x four sections x 25 items = 12 lanes, 300
items. Each lane drafts ONE section of ONE exam, numbered in its final range
(`qa/domain_mix.py` SECTION_RANGE). §3 gives each lane its anchors (and, for
shared anchors, its fact slice); §4 says which lane owns each fact that more
than one chapter teaches. Chapter items' keyed facts are listed in
`exam-briefs/banned-targets-chapters.md`.

## 1. Lanes

| Lane | File | Questions | Section | Name pool |
|---|---|---|---|---|
| E1-core | `drafts/exam1-core.md` | Q1-25 | core | A-B |
| E1-t1 | `drafts/exam1-t1.md` | Q26-50 | t1 | C-D |
| E1-t2 | `drafts/exam1-t2.md` | Q51-75 | t2 | E-F |
| E1-t3 | `drafts/exam1-t3.md` | Q76-100 | t3 | G-H |
| E2-core | `drafts/exam2-core.md` | Q1-25 | core | I-J |
| E2-t1 | `drafts/exam2-t1.md` | Q26-50 | t1 | K-L |
| E2-t2 | `drafts/exam2-t2.md` | Q51-75 | t2 | M-N |
| E2-t3 | `drafts/exam2-t3.md` | Q76-100 | t3 | O-P |
| E3-core | `drafts/exam3-core.md` | Q1-25 | core | Q-R |
| E3-t1 | `drafts/exam3-t1.md` | Q26-50 | t1 | S-T |
| E3-t2 | `drafts/exam3-t2.md` | Q51-75 | t2 | U-V |
| E3-t3 | `drafts/exam3-t3.md` | Q76-100 | t3 | W-Z |

Merged by `tools/merge_exam.py --exam N` into `manuscript/12-…`, `13-…`, `14-…`.

## 2. Outline-code quotas per lane (same in all three exams)

EPA publishes no weights within a section, so these quotas are the book's
proposal: proportional to how many test topics EPA lists under each code
(`tools/refcache/epa608_test_topics.txt`), with at least 2 items per code.

| Section | Code quotas (25 per lane) |
|---|---|
| core | C.1 3 · C.2 4 · C.3 5 · C.4 4 · C.5 3 · C.6 3 · C.7 3 |
| t1 | I.1 4 · I.2 9 · I.3 10 · I.4 2 |
| t2 | II.1 4 · II.2 6 · II.3 4 · II.4 5 · II.5 3 · II.6 3 |
| t3 | III.1 4 · III.2 4 · III.3 5 · III.4 3 · III.5 4 · III.6 3 · III.7 2 |

Leak-repair codes (II.2, III.2): across the three exams, key both programs
(82.157 CFC/HCFC 50 lb and 84.106 HFC/GWP > 53 15 lb), and every stem names the
refrigerant class and charge.

## 3. Anchor split (filled 2026-11-12, after Ch2-Ch11 approval)

All 90 teaching anchors in Ch2-Ch11 are dealt below. Where a section has at
least three anchors for a code, each anchor belongs to exactly ONE lane, and
anchors that teach the same facts in two chapters (for example `ch02-venting` and
`ch03-venting-prohibition`) are kept in the same lane so that only one exam can
test those facts. Where a code has fewer than three anchors (I.1, I.2, I.3, I.4 and all
of Type III except III.2's pair), the anchor is shared and the lane's **slice**
is listed after "keys:". A lane keys ONLY the facts in its slice; the rest of
that section belongs to the other two exams. Facts that more than one chapter
teaches are settled in §4 (ownership) and override any slice.

How to read a line: `code` `anchor` heading, then keys/do-not-key notes.
"Key" means the fact your correct option states. A fact you do not own may
still appear in a stem as given information or as a wrong option's idea.

### E1-core (Q1-25)

- C.1 `ch02-refrigerant-families` CFCs, HCFCs and HFCs (R-number to family, class I vs class II at ODP 0.2, blends containing HCFC-22 count as class II)
- C.1 `ch02-odp-gwp` ODP and GWP (ODP ranking by family, GWP and CO2-equivalent arithmetic, zero ODP is not a license to vent)
- C.2 `ch02-venting` The venting prohibition (1992 / 1995 start dates, at service AND disposal, substitutes covered, exempt substitutes by end-use)
- C.2 `ch02-penalties` Penalties and enforcement (per day, per violation; never an exact dollar figure)
- C.3 `ch03-venting-prohibition` The venting prohibition (three permitted release types, de minimis conditions, release after recovery is venting)
- C.3 `ch03-technician-certification` Technician certification (Types II, III, Universal and MVAC/MVAC-like mapping, apprentices, keeping proof, no expiry, scrappers need no card); Type I mapping belongs to E2-t1
- C.3 `ch03-sales-restriction` The sales restriction (allowed buyers, 2018 extension to substitutes, a 609-only card cannot buy stationary refrigerant, factory-charged appliances may be sold to anyone, seller records three years)
- C.4 `ch04-refrigerant-families` Refrigerant families (composition by atoms, HFCs are greenhouse gases, other substitutes such as HFOs); do NOT key its leak-program list or "R-22 today" (owned elsewhere, §4)
- C.4 `ch04-blends-fractionation` Blends and fractionation (zeotropic vs azeotropic, fractionation, charge blends as liquid)
- C.4 `ch04-oils` Oils and lubricant compatibility (ester oils with HFC-134a, alkylbenzene with HCFCs, refrigerant hides in oil)
- C.5 `ch05-refrigeration-cycle` How the cycle moves heat (what each component does to heat and pressure)
- C.5 `ch05-states-and-pressures` States and pressures (high side vs low side, superheat and subcooling definitions); do NOT key receiver vs accumulator (E3-t2)
- C.6 `ch06-no-mixing` Keep refrigerants separate (why: reclaim purity, one refrigerant per cylinder, clear machine and hoses)
- C.6 `ch06-recovery-speed` Recovery speed (Core factors only: hose length and diameter, ambient temperature, machine size, the time-estimate arithmetic); liquid first and pressure rise belong to E1-t2, chill/heat to E2-t2
- C.7 `ch07-exposure-risks` Exposure risks (the four Core risks, heart effects, frostbite, acute vs chronic, SDS)
- C.7 `ch07-ppe` PPE (gloves and goggles, SCBA only in extreme cases, employer duties, brazing shade)

### E1-t1 (Q26-50)

- I.1 `ch08-small-appliance-definition` — keys: the two conditions (factory-sealed AND 5 lb or less); 5 lb = 80 oz conversions
- I.1 `ch08-type-i-scope` — keys: what counts as technician work (power cord or coil cleaning vs hooking up gauges); mail-in Type I passing score 84 percent and that it does not count toward Universal
- I.2 `ch08-recovery-levels` — keys: 90 percent with equipment made on/after Nov 15, 1993 and a working compressor (including ounce arithmetic); the date is the RECOVERY EQUIPMENT's, not the appliance's; why a working compressor permits the higher level; use equipment per the maker's directions
- I.2 `ch08-disposal` — keys: who the final processor is and its two options (recover, or verify by signed statement/contract); signed-statement contents (name, address, date); no stickers; records kept three years
- I.3 `ch08-passive-recovery` — keys: self-contained vs system-dependent definitions ("passive"); run a working compressor during passive recovery
- I.3 `ch08-access-valves` — keys: the process-stub requirement on small appliances; what a piercing (line-tap) valve does and why it avoids cutting a line
- I.3 `ch08-pressure-temperature` — keys: conditions for a meaningful standing reading (off, uniform temperature, liquid present); nameplate first, a P-T match narrows but does not prove identity
- I.3 `ch08-small-appliance-refrigerants` — keys: HFC-134a as the substitute for CFC-12, with zero ODP
- I.4 `ch08-decomposition-safety` — keys: refrigerant meeting a flame or hot surface breaks down into toxic, corrosive products; recover before brazing

### E1-t2 (Q51-75)

- II.1, II.5 `ch09-leak-signs` Signs that a high-pressure system is leaking (excessive superheat, oil traces on hermetic systems); its P-T and 14.7 paragraphs are keyed under `ch10-pt-conversion` here
- II.2 `ch09-which-rule` Which leak-repair rule covers the appliance (84.106: HFC or GWP > 53 at 15 lb or more from Jan 1, 2026; R-22 under 50 lb under neither; GWP 53 or lower not covered; residential/light-commercial AC excluded; each circuit counts alone). The 82.157 50-lb CFC/HCFC side is keyed by E2-t3.
- II.2 `ch09-leak-rate-calculation` Calculating the leak rate (annualizing method arithmetic; the 2026 start-up rule for HFC appliances)
- II.2 `ch09-retrofit-retirement` Retrofit or retirement plans (30 days to write, one-year completion, 180-day relief, seven-month request)
- II.3 `ch10-liquid-first` Liquid first (why liquid is faster, where liquid sits: receiver/liquid line); its 80 percent cylinder arithmetic belongs to E2-core (§4)
- II.3 `ch10-pressure-rise` Waiting for a pressure rise (isolate, wait, a rise means liquid or oil-held refrigerant remains; confirm the level on the gauge before opening)
- II.4 `ch10-table-one` Table 1 for Type II appliances (row values by class, 200 lb and 1993 date; each circuit counts alone)
- II.5 `ch10-pt-conversion` P-T charts and the 14.7 conversion (psig to psia and back; a psig-vs-psia mix-up). OWNER of all psig/psia arithmetic in the book (§4)
- II.6 `ch10-equipment-room` — keys: ASHRAE 15 oxygen-deprivation sensor in equipment rooms whatever the refrigerant; vapors heavier than air pool in low areas and pits
- II.6 `ch10-pressure-test-safety` — keys: never exceed the equipment maker's listed test pressure (nameplate/instructions). Its nitrogen, oxygen, regulator and cylinder paragraphs are owned by E3-core and E2-core (§4)

### E1-t3 (Q76-100)

- III.1 `ch11-leak-testing` — keys: why the pressure must be raised before leak hunting (low side in vacuum, air flows in, nothing escapes to detect); heat first (controlled hot water or the built-in heating/pressurization device); a standing pressure or vacuum-decay check must be paired with a method that locates the leak
- III.2 `ch11-leak-repair-rules` — keys: an HFC chiller of 15 lb or more is covered by 84.106 because chillers are not the residential/light-commercial subsector; a comfort-cooling chiller's 10 percent rate (and that the rate must be EXCEEDED, not met); the rolling-average calculation on a chiller; one calculation method for all of a facility's appliances, done by the owner after each addition
- III.3 `ch11-recovery` — keys: liquid first speeds recovery but the vapor must still be recovered down to the required level; heat the oil to 130 °F before draining it (warm oil holds less refrigerant)
- III.4 `ch11-recharging` — keys: vapor before liquid, and why (liquid flashing at deep vacuum chills and freezes tube water)
- III.5 `ch11-evacuation-repairs` — keys: 25 mm Hg absolute does not change with the recovery-equipment date or the charge size; mm Hg absolute is counted up from a perfect vacuum (the deepest row of Table 1)
- III.6 `ch11-low-pressure-basics` — keys: why a running low-pressure chiller's evaporator is in a vacuum (these refrigerants boil near room temperature at atmospheric pressure); consequence: low-side leaks let air and moisture in; R-11, R-123, R-113, R-245fa are low-pressure refrigerants, so the work needs Type III
- III.7 `ch11-equipment-room-safety` — keys: the ASHRAE 15 refrigerant sensor for R-123 in the equipment room

### E2-core (Q1-25)

- C.1 `ch02-ozone-layer` The ozone layer and what it blocks (stratosphere, UV-B filtering, effects on people, crops, ocean life, materials)
- C.2 `ch02-aim-act` The AIM Act and the HFC phasedown (enacted Dec 27, 2020; the three program areas: phasedown, management, technology transitions; 85 percent below baseline by 2036). Its 84.106 paragraph is owned elsewhere (§4)
- C.3 `ch03-equipment-certification` Certified recovery and recycling equipment (certified-label contents, retest every three years, pre-1993 machines, altering a design voids certification, no EPA filing by technicians)
- C.3 `ch03-records-leak-overview` Records — keys: the mid-size disposal record (more than 5 lb and less than 50 lb, its contents, three years); a service record goes to the owner. Do NOT key the program thresholds, trigger rates or chronic-leaker rule (t2/t3, §4)
- C.3 `ch03-safe-disposal` Safe disposal — keys: what "disposal" includes; 2018 extension to substitutes; the servicing-aperture design requirement. Final-processor duties belong to the t1 lanes (§4)
- C.4 `ch04-snap-listings` What the SNAP program decides (four listing types, narrow listings, no DIY exemption, 90-day notice)
- C.4 `ch04-no-drop-ins` No drop-ins (what a retrofit changes, who supplies procedures, R-410A unit on an R-22 coil, material compatibility)
- C.4 `ch04-low-gwp-transition` Lower-GWP transition (GWP 700 limit for new residential/light-commercial AC systems and self-contained products; 150 for household refrigerators; existing equipment keeps running). OWNER of the GWP-limit comparisons (§4)
- C.5 `ch05-leak-rate` Leak rate — keys: the definition (share of full charge lost over 12 months) only. Numeric calculations belong to E1-t2 and E1-t3; program thresholds and rates to t2/t3 (§4)
- C.5 `ch05-leak-detection-methods` Finding leaks — keys: how each tool works (electronic detector, bubbles, ultrasonic, standing pressure test, standing vacuum test: rise = leak OR moisture). Test-gas ranking is E2-t2's; nitrogen safety is E3-core's; inspection exclusions and documentation are E3-t2's, automatic leak detection is E2-t3's and E3-t2's
- C.6 `ch06-recovery-equipment` Certified recovery equipment (certified for refrigerant and appliance type, low-loss fittings, 3 percent purge loss, use per maker's directions). OWNER of low-loss fittings (§4)
- C.6 `ch06-evacuation-levels` Evacuation levels — keys: the Table 1 STRUCTURE only (in Hg of vacuum from 29.9; the three factors that set the level; low-pressure row in mm Hg absolute as a unit; small appliances/MVACs excluded). Row values, non-major, oil-change and leaky-appliance rules belong to t2/t3 (§4)
- C.6 `ch06-dehydration` Dehydration (recovery evacuation vs dehydration evacuation, vacuum pump only after recovery, no 608 dehydration level)
- C.7 `ch07-cylinder-types` Recovery vs disposable cylinders (gray body / yellow top, DOT inspection before filling, never refill disposables, 2028 heel rule and 15 in Hg shortcut)
- C.7 `ch07-eighty-percent` The 80 percent guideline (why, fill by weight, tare arithmetic). OWNER of all 80-percent arithmetic (§4)

### E2-t1 (Q26-50)

- I.1 `ch08-small-appliance-definition` — keys: the listed examples (PTAC, under-counter ice maker, vending machine, water cooler, dehumidifier) and that location of use does not matter; a split system brazed and charged in the field, or a walk-in with a field-installed condensing unit, is not a small appliance
- I.1 `ch08-type-i-scope` — keys: who needs Type I, and that Universal covers small appliances (OWNER of the Type I certification mapping, §4)
- I.2 `ch08-recovery-levels` — keys: 80 percent with a dead compressor on post-1993 equipment (including lb-to-oz arithmetic); 80 percent either way on pre-1993 equipment; how small-appliance recovery equipment is certified (test stand: 90 percent running / 80 percent stopped; Appendix C high-side and low-side compressor cases)
- I.2 `ch08-disposal` — keys: the contract route (regular suppliers, not peddlers or individuals); telling suppliers by signs, letters or equivalent; accepting paperwork known or suspected false is a violation; since 2018 the disposal rules cover CFC, HCFC and non-exempt substitute appliances
- I.3 `ch08-passive-recovery` — keys: dead compressor: install access valves on BOTH the high and low side, and why (the capillary tube traps refrigerant on both sides)
- I.3 `ch08-access-valves` — keys: remove solderless access fittings at the end of the job (they become leak points); a permanent fitting per the maker's instructions when future access is needed
- I.3 `ch08-pressure-temperature` — keys: standing pressure clearly ABOVE the chart value points to noncondensables (OWNER of the noncondensables sign, §4)
- I.3 `ch08-small-appliance-refrigerants` — keys: with R-600a/R-290 ignition sources are the main hazard; recovery equipment for flammable refrigerants is tested under its own appendix (B4). Do not key their A3 designation or GWP numbers (E3-core / E2-core)
- I.4 `ch08-decomposition-safety` — keys: the SDS is where to find a refrigerant's decomposition products and hazards; ventilate and keep vapor away from pilot lights, burners and space heaters

### E2-t2 (Q51-75)

- II.1 `ch09-leak-test-before-charging` Leak-test before you charge (why; test-gas ranking: nitrogen alone, then nitrogen with trace R-22, then refrigerant last; why a trace gas; plain nitrogen may be released after the test). OWNER of the test-gas ranking (§4)
- II.2 `ch09-leak-rate-thresholds` Leak-rate thresholds — keys: commercial refrigeration 20 percent and what counts as commercial; industrial process refrigeration 30 percent, what counts, and the half-capacity rule. The comfort-cooling 10 percent belongs to E1-t3
- II.2 `ch09-repair-extensions` Extensions (parts unavailable: 30 days after delivery, capped at 180 / 270 days; radiological, other-law conditions; major-contributor leaks still due; documentation to EPA)
- II.2 `ch09-chronic-leakers-records` — keys: records kept at least three years; the service record's contents. Chronic leakers (125 percent / March 1) and the full-charge record belong to E3-t3
- II.3 `ch10-speeding-recovery` Other ways to speed recovery (chill the recovery cylinder, warm the appliance side, why a cold morning is slow, remove valve cores)
- II.4 `ch10-before-opening` Before you open (what "opening" means; hoses and gauges are not opening; isolating a part in a system receiver). OWNER of the hoses-are-not-opening fact (§4)
- II.4 `ch10-major-repair` Major and non-major repairs (the four components, 4 square inches for 15 minutes; non-major Type II: 0 psig or lower). OWNER of the major-repair definition (§4)
- II.5 `ch10-identify-refrigerant` Identifying the refrigerant (nameplate, service history and retrofit tag; Type II class membership by R-number)
- II.5 `ch10-no-hydrocarbons` No hydrocarbon retrofits (hydrocarbons not approved as retrofits; Jan 3, 2017 Class 3 unacceptable for unitary split retrofits). OWNER of the no-hydrocarbon-retrofit fact (§4)
- II.6 `ch10-equipment-room` — keys: if the room alarm is sounding, stay out, ventilate from outside, wait for responders with SCBA
- II.6 `ch10-hermetic-vacuum` — keys: after service, do not start the compressor until the vacuum is broken and the system is charged to a positive pressure

### E2-t3 (Q76-100)

- III.1 `ch11-leak-testing` — keys: nitrogen only second, when heat is unavailable or not enough, and why (nitrogen must be purged out afterward and takes refrigerant with it); over-pressurizing during a leak test can burst the rupture disc and dump the charge
- III.2 `ch11-leak-repair-rules` — keys: 82.157 covers a CFC or HCFC chiller (R-11, R-123) with a full charge of 50 lb or more (OWNER of the 82.157 applicability side, §4); mothballing pauses the repair clock until refrigerant is added back
- III.2 `ch11-inspections-records` — keys: an automatic leak detection system with an annual audit or calibration replaces the scheduled inspections for the parts it watches
- III.3 `ch11-recovery` — keys: circulate (or drain) the tube water during evacuation, and why the tubes can freeze and split; after reaching the recovery vacuum, valve off and wait: a rise means more refrigerant (Type III angle; Type II angle is E1-t2's)
- III.4 `ch11-recharging` — keys: when a repair required evacuation, the initial verification test comes before any refrigerant is added back; keep water flowing through the tubes while charging per the maker
- III.5 `ch11-evacuation-repairs` — keys: non-major repair on a low-pressure appliance: RAISE the pressure to no more than 0 psig instead of evacuating, and why; boiling point at or below 85 °F: heat only, no nitrogen
- III.6 `ch11-purge-units` — keys: what a purge unit does (draws from the top of the condenser, separates air, returns refrigerant, discharges air); purged refrigerant sent to verified destruction at 98 percent or better may be left out of the leak rate, with records to back it
- III.7 `ch11-equipment-room-safety` — keys: what a rupture disc is and does (bursts and vents so the shell does not fail)

### E3-core (Q1-25)

- C.1 `ch02-chlorine-chain` How chlorine destroys ozone (stability at ground level, slow climb, UV frees chlorine, catalytic chain, bromine worse, natural chlorine not the culprit). OWNER of the chlorine mechanism (§4)
- C.2 `ch02-montreal-caa` The Montreal Protocol and Title VI (treaty, Kigali/HFCs join, Title VI programs, SNAP under Section 612)
- C.2 `ch02-phaseout-dates` Phaseout dates (meaning of phaseout; 1994 halons, 1996 CFCs; HCFC 2003/2010/2015/2020/2030; R-22 servicing since 2020; smuggled refrigerant). OWNER of all phaseout dates and "R-22 today" (§4)
- C.3 `ch03-covered-equipment` What the rules cover (the appliance definition; 2018 extension to substitutes; MVACs under Section 609; AIM Act Part 84 purpose)
- C.3 `ch03-pressure-classes` Pressure classes and appliance types (class boundaries in psia at 104 °F, very-high critical-temperature clause). OWNER of the class boundaries (§4)
- C.3 `ch03-reclaim-standard` Reclaim, recycling and the resale rule (AHRI 700, who may reclaim, batch analysis, resale rule, same-owner exception, reclaimed HFCs since 2026, 15 percent virgin)
- C.4 `ch04-safety-classes` Safety classes (ASHRAE 34 letter/number meaning, A1/A2L/A2/A3/B2 designations, LFL/UFL). OWNER of safety-class designations (§4); do not key GWP numbers (E2-core)
- C.4 `ch04-flammable-handling` Handling flammable refrigerants (only in equipment designed for them, what R-22a is and why it pools, use conditions and local codes). The no-hydrocarbon-retrofit rule itself belongs to E2-t2 (§4)
- C.5 `ch05-pressure-temperature` Pressure, temperature and the P-T chart — keys: pressure follows temperature where liquid and vapor share a space (warm cylinder, higher pressure; higher pressure, higher boiling point); identifying a refrigerant in a CYLINDER by P-T; in Hg of vacuum below atmospheric. Noncondensables belong to E2-t1, 14.7 arithmetic to E1-t2 (§4)
- C.5 `ch05-manifold-gauges` Manifold gauges (low-side compound gauge, high-side gauge, center hose, connections). Low-loss fittings belong to E2-core
- C.6 `ch06-three-rs` Recover, recycle, reclaim (definitions)
- C.6 `ch06-where-it-goes` Where recovered refrigerant may go (same owner, new owner only after reclaim, how it reaches a reclaimer, what a reclaimer must do). Disposal records belong to E2-core
- C.7 `ch07-nitrogen` Nitrogen for testing (never oxygen or compressed air, and why; regulator plus relief valve; nitrogen may be released; caps and securing cylinders). OWNER of nitrogen/oxygen/regulator safety (§4)
- C.7 `ch07-shipping-labels` Shipping and labeling (refrigerant label, DOT label, checks before a cylinder leaves)

### E3-t1 (Q26-50)

- I.1 `ch08-small-appliance-definition` — keys: a factory-sealed unit holding more than 5 lb is serviced under Type II, not Type I; an MVAC-like appliance (open-drive compressor, 20 lb or less) is not a small appliance (do not key the 609 mapping, which is E1-core's); the full charge comes from the nameplate, and what you recover from a leaking unit is not the full charge
- I.1 `ch08-type-i-scope` — keys: neither leak-repair program reaches a small appliance because both start above 5 lb (the venting prohibition and recovery rules still apply)
- I.2 `ch08-recovery-levels` — keys: the 4 in Hg vacuum alternative (any equipment date, any compressor condition); checking a job as recovered / full charge x 100; Table 1 never applies to small appliances; pre-1993 equipment is treated as certified if it reaches 80 percent or a 4-inch vacuum
- I.2 `ch08-disposal` — keys: recovering before disposal must meet the same levels as service; equipment used only for pre-disposal evacuation may be certified by reaching a four-inch vacuum; the leaked-out signed statement and what "leaked out" excludes (a snipped line, negligence); EPA dropped the Regional Office equipment statement
- I.3 `ch08-passive-recovery` — keys: dead compressor: warm it with a flameless heat source and strike the shell to free refrigerant from the oil; a vacuum pump may help draw refrigerant into a non-pressurized container; a passive device must still be certified under 82.158(e)
- I.3 `ch08-pressure-temperature` — keys: standing pressure clearly BELOW the chart value means no liquid is left (most of the charge leaked); a system topped off with a second refrigerant cannot be identified on a P-T chart
- I.3 `ch08-small-appliance-refrigerants` — keys: CFC-12 is the class I refrigerant of older household units (CFCs carry the highest ODP); HFC-134a became unacceptable in NEW household refrigerators and freezers from Jan 1, 2021 while existing units are still serviced; recharge only with the nameplate refrigerant
- I.4 `ch08-decomposition-safety` — keys: use a heat source with no flame when warming a compressor; no sparks, flames or hot surfaces near R-600a/R-290 work

### E3-t2 (Q51-75)

- II.1, II.2 `ch09-leak-inspection-methods` Locating leaks during a leak inspection (locating vs "is it leaking" methods; the three excused component groups incl. more than two meters; the technician's documentation). OWNER of inspection exclusions and documentation (§4)
- II.2 `ch09-repair-and-verification` Repair deadlines and verification tests (30 / 120 days, certified technician locates; goal is below the trigger, presumed fixed after 12 months; initial and follow-up tests, 10 days; mothballing is E2-t3's, the evacuated-repair initial-test timing is E2-t3's)
- II.2 `ch09-follow-up-inspections` Follow-up inspections and automatic leak detection (quarterly for commercial/IPR of 500 lb or more until four quarters under; ALD mandatory for HFC commercial/IPR of 1,500 lb or more). The annual-inspection row belongs to E3-t3, the ALD-replaces-inspections rule to E2-t3
- II.3 `ch10-cross-contamination` Switching refrigerants (trapped refrigerant, the maker's clearing method, push the leftover into the just-recovered refrigerant's cylinder, change filters). Low-loss fittings are E2-core's, one-refrigerant-per-cylinder is E1-core's
- II.4 `ch10-oil-and-leaks` Oil changes and leaky appliances (5 psig or lower or oil into a system receiver; leaky sections no higher than 0 psig; tight sections still to Table 1). OWNER for all pressure classes (§4)
- II.4 `ch10-system-dependent` System-dependent equipment and the 15-lb limit (15 lb cap, permanent pump-out exception, owner's own pump-out appliances exemption). OWNER of the 15-lb rule (§4)
- II.5 `ch10-component-states` What state the refrigerant is in (component by component; receiver vs accumulator). OWNER of receiver/accumulator (§4)
- II.6 `ch10-hermetic-vacuum` — keys: never energize a hermetic compressor under a vacuum, and why; leave it off and locked out during recovery and evacuation

### E3-t3 (Q76-100)

- III.1 `ch11-leak-testing` — keys: the Type III leak signs: excessive purging, rising condenser pressure, moisture in the system (OWNER of "excessive purging means a leak", §4); the maximum test pressure comes from the chiller maker (no number is printed in this book, never key one)
- III.2 `ch11-inspections-records` — keys: a chronically leaking appliance loses 125 percent or more of its full charge in a calendar year, with the report due to EPA by March 1 (OWNER, §4); comfort-cooling appliances of any covered size are inspected once a year until a year passes under the rate; the full-charge record stays on file until the appliance has been retired for three years
- III.3 `ch11-recovery` — keys: the recovery device's high-pressure cut-out (what it does, why it trips, setting from the maker; never key a number); lower the pressure before an oil change so dissolved refrigerant is recovered, not drained
- III.4 `ch11-recharging` — keys: centrifugal chillers are charged through the evaporator charging valve (not a purge, relief or service fitting); switch from vapor to liquid only once the pressure is high enough that tube water cannot freeze (P-T chart and maker's instructions)
- III.5 `ch11-evacuation-repairs` — keys: boiling point above 85 °F: heat first, then nitrogen only to finish up to atmospheric; nitrogen-type methods are not used on low-pressure appliances except those containing R-113; a chiller dismantled on site is evacuated to the same level as for service (key the "same as service" rule, not the 25 mm Hg number, which is E1-t3's)
- III.6 `ch11-low-pressure-basics` — keys: P-T on a low-pressure chiller (evaporator reads in in Hg vacuum; a small gauge change is a real temperature change; read the chart for the refrigerant actually in the machine)
- III.6 `ch11-purge-units` — keys: noncondensables collect in the condenser and raise condensing pressure and power use; log purge run time to spot a trend
- III.7 `ch11-equipment-room-safety` — keys: the rupture disc's rating is set by the chiller maker (no number), and every pressurizing method must stay below it

## 4. Shared-fact ownership (overrides the slices above)

These facts are taught in more than one chapter. Only the OWNER lane may key
them; any other lane may use them in a stem as given information or a distractor
but never as the answer. Owners are spread so no two exams key the same fact.

| Fact | Taught in | Owner lane |
|---|---|---|
| psig + 14.7 = psia and back (any arithmetic) | ch05, ch08, ch09, ch10, ch11 | E1-t2 (`ch10-pt-conversion`) |
| Pressure-class boundaries (45 / 170 / 355 psia at 104 °F) | ch03, ch05, ch11 | E3-core (`ch03-pressure-classes`) |
| Type II class membership by R-number | ch06, ch10 | E2-t2 (`ch10-identify-refrigerant`) |
| Low-pressure refrigerant membership, needs Type III | ch03, ch11 | E1-t3 (`ch11-low-pressure-basics`) |
| Standing pressure above chart = noncondensables | ch05, ch08, ch09, ch10 | E2-t1 (`ch08-pressure-temperature`) |
| Venting: dates, three permitted releases, de minimis, exempt list, release after recovery | ch02, ch03, ch08, ch11 | E1-core |
| Technician-certification mapping (Types II/III/Universal, MVAC, apprentices, scrappers) | ch03, ch08, ch11 | E1-core; Type I mapping E2-t1 |
| Sales restriction | ch03, ch08 | E1-core |
| Final-processor duties (statement, contract, leaked-out, records) | ch03, ch08 | t1 lanes per slice |
| Process stub on small appliances | ch03, ch08 | E1-t1 (servicing aperture: E2-core) |
| Leak-repair applicability: 84.106 HFC/GWP > 53 at 15 lb | ch03, ch04, ch05, ch08, ch09, ch11 | E1-t2 (E3-t1 may key only "neither program reaches a small appliance") |
| Leak-repair applicability: 82.157 CFC/HCFC at 50 lb | same | E2-t3 |
| Trigger rates 20 / 30 percent | ch03, ch05, ch09, ch11 | E2-t2 |
| Trigger rate 10 percent (comfort cooling; exceed, not meet) | same | E1-t3 |
| Leak-rate arithmetic: annualizing / rolling average | ch03, ch05, ch09, ch11 | E1-t2 / E1-t3 |
| 30/120-day repair clock, verification tests | ch05, ch09, ch11 | E3-t2 (initial test before recharge after evacuation: E2-t3) |
| Chronic leaker 125 percent / March 1 | ch03, ch09, ch11 | E3-t3 |
| Inspection exclusions, technician documentation | ch05, ch09, ch11 | E3-t2 |
| Automatic leak detection replaces inspections / mandatory at 1,500 lb | ch05, ch09, ch11 | E2-t3 / E3-t2 |
| Table 1 row values (Type II) | ch06, ch10 | E1-t2 |
| 25 mm Hg absolute (low-pressure row) | ch06, ch11 | E1-t3 |
| Major-repair definition; non-major Type II 0 psig | ch06, ch10, ch11 | E2-t2 |
| Oil change 5 psig; leaky-appliance 0 psig ceiling | ch06, ch10, ch11 | E3-t2 |
| Hoses and gauges are not "opening an appliance" | ch08, ch10 | E2-t2 |
| Certified-equipment label, retest, pre-1993 machines | ch03, ch06 | E2-core |
| Low-loss fittings; 3 percent purge loss | ch03, ch05, ch06, ch10 | E2-core |
| System-dependent 15-lb limit and pump-out exceptions | ch03, ch06, ch08, ch10, ch11 | E3-t2 |
| Liquid first (Type II); wait for a pressure rise (Type II) | ch06, ch10 | E1-t2 (Type III angles: E1-t3 / E2-t3) |
| Chill the cylinder / heat the appliance | ch06, ch10 | E2-t2 |
| Hose, ambient and machine-size speed factors | ch06, ch10 | E1-core |
| One refrigerant per cylinder, why mixing ruins reclaim | ch06, ch08, ch10 | E1-core |
| Nitrogen not oxygen/air; regulator and relief valve; nitrogen may be vented | ch05, ch07, ch09, ch10, ch11 | E3-core |
| Test-gas ranking (nitrogen, nitrogen + trace R-22, refrigerant) | ch05, ch09 | E2-t2 |
| 80 percent fill and cylinder arithmetic; gray/yellow cylinders | ch07, ch10 | E2-core |
| Four Core exposure risks, frostbite, SCBA, PPE | ch07, ch08, ch10, ch11 | E1-core |
| ASHRAE 15 oxygen-deprivation sensor | ch10, ch11 | E1-t2 |
| Excessive purging means a low-side leak | ch11 (III.1, III.6) | E3-t3 |
| Phaseout dates, R-22 servicing since 2020 | ch02, ch04, ch08, ch11 | E3-core |
| Chlorine/UV ozone mechanism | ch02, ch04 | E3-core |
| ODP ranking; GWP and CO2e | ch02, ch04, ch08 | E1-core |
| ASHRAE 34 designations (A1, A2L, A3, B2) | ch04, ch08 | E3-core |
| GWP limits 700 / 150 and refrigerant GWP values | ch04, ch08 | E2-core |
| No hydrocarbon retrofits (SNAP Rule 21, Jan 3, 2017) | ch04, ch10 | E2-t2 |
| Receiver vs accumulator | ch05, ch10 | E3-t2 |
| Reclaim to AHRI 700; same-owner and resale rules | ch03, ch06, ch11 | E3-core |
| Mid-size (5-50 lb) disposal records | ch03, ch06 | E2-core |

**Name pools and lanes do not change these rules.** Before you finish, search
the other lanes' anchor lists above for each of your keys: if the fact is
listed under another lane, re-key the item on a fact in your own slice.
