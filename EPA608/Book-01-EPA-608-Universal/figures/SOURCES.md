# Figure sources

Every figure file used anywhere in `manuscript/*.md` must have exactly one row
here, keyed by filename. `qa/fig_credit_check.py` checks this table
mechanically: a figure used in the manuscript but not listed here fails the
gate (`<name> not listed in SOURCES.md`). The gate also requires the credit
line `*Figure: original illustration by the author.*` directly below every use
of the figure (see the CONVENTIONS.md figure rules).

**Allowed sources (CONVENTIONS section 7):** original code-drawn SVG line art in
`figures/src/` only, drawn by `figures/build_svgs.py`. No stock, CC-licensed or AI
images, and nothing traced or adapted from EPA, ASHRAE, AHRI, UL, manufacturer
or trade-school art. The ASHRAE 34 safety-class grid (f02) prints class names
only, never a copied table. The book prints in black and white: grayscale fills
and hatching, never meaning carried by tone alone (the recovery cylinder's gray
body and yellow top in f06 are written as labels). Labels are at least 7 pt at
placed width (`qa/fig_width_check.py`). Figures are numbered F1, F2, ... by
order of first reference in the book (`qa/fig_order_check.py`).

Columns: `file | book | figure number | url | license | modified`. An original
row's `book` reads `original`, `url` reads `n/a`, `license` reads
`author, all rights reserved`, and `modified` reads `no`.

All eight figures are drawn (2026-11-12) by `figures/build_svgs.py` and placed,
one row per file below.

| file | book | figure number | url | license | modified |
|---|---|---|---|---|---|
| f01-ozone-depletion-chain.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-safety-class-grid.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-refrigeration-cycle.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-manifold-gauges.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-recovery-setup.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-recovery-cylinder.svg | original | F6 | n/a | author, all rights reserved | no |
| f07-small-appliance-passive-recovery.svg | original | F7 | n/a | author, all rights reserved | no |
| f08-low-pressure-chiller.svg | original | F8 | n/a | author, all rights reserved | no |

## Facts printed on each figure and their cached sources

Every printed value comes from a file in `tools/refcache/`; the same note is kept
as an XML comment at the top of each SVG. A value no cached tier-1 source states
is left off the figure: F6 prints no fill percentage and F8 prints no pressure
value of any kind (GAPS.md).

| fig | chapter | facts and source |
|---|---|---|
| F1 | Ch2 | ozone layer about 9 to 18 miles up, troposphere to about 6 miles (10 km): oz_basic_science.txt l.26, l.38; stable, no rain-out, two to five years to rise: oz_basic_science.txt l.83 and section II; UV frees chlorine: oz_basic_science.txt (ODS glossary); one chlorine atom, over 100,000 ozone molecules: oz_basic_science.txt l.58 |
| F2 | Ch4 | ASHRAE 34 designations as printed in SNAP tables: snap_refrigerant_safety.txt (Toxicity and Flammability of Refrigerants); letter/number meanings follow the Ch4 teaching (FACT-CHECK, hedged, never keyed); class names only, no copied table, no limits, no example refrigerants |
| F3 | Ch5 | component list: cfr40_82_152.txt ("Component"); closed loop moving heat: hfc_frequent_questions.txt; high/low side and states as a topic: epa608_test_topics.txt (Core and Type 2, Refrigeration); functions and states are general physics (Ch5 FACT-CHECK, SME pass); no pressures or temperatures |
| F4 | Ch5 | hoses and gauges are technician work: cfr40_82_152.txt ("Technician"); gauge construction, ranges and blue/red/yellow colors have no tier-1 text (Ch5 FACT-CHECK) and are printed as a common manufacturing convention; no scale numbers |
| F5 | Ch6 | liquid at the start speeds recovery: epa608_test_topics.txt l.194, l.262; certified, self-contained equipment: cfr40_82_154.txt (b)(2), cfr40_82_158.txt, cfr40_82_152.txt; fill by weight on a scale: cfr49_173_304a.txt (c); no rates, levels or percentages |
| F6 | Ch7 | refillable, DOT-approved, yellow and gray color code, overfill risk: epa608_test_topics.txt l.124-126; liquid/vapor valves and relief device: Ch7 FACT-CHECK, cfr29_1910_101.txt (c), cfr49_173_301.txt (f)(1); fill by weight: cfr49_173_304a.txt (c); fill line labeled only "do not overfill — follow the cylinder's rated capacity" (no percentage printed; the 80 percent figure stays EPA test-topic guidance in the text, never a rule) |
| F7 | Ch8 | both access valves, heat and strike the compressor, vacuum pump with a non-pressurized container: epa608_test_topics.txt l.150-152; system-dependent equipment and small appliance: cfr40_82_152.txt; process stub: cfr40_82_154.txt (e); remove solderless fittings: epa608_test_topics.txt (Type 1); capillary-tube reason is refrigeration practice (Ch8 FACT-CHECK); no amounts |
| F8 | Ch11 | low-pressure appliance: cfr40_82_152.txt; boiling near room temperature at atmospheric pressure: cfr40_82F_appendix_A.txt 5.2.3.2; centrifugal chillers: snap_chillers.txt; purge unit purpose and evaporator charging valve: epa608_test_topics.txt l.276, l.300; rupture-disc setting and maximum test pressure are GAPS (tools/refcache/GAPS.md): no pressure value printed |

## Placement lines (as placed)

Each figure is placed at `{width=6.5in}` (the design width in `design-widths.json`),
with the credit line on the next non-blank line and a prose sentence ("Figure Fn
shows ...") just before it. Rebuild the SVGs with `python3 figures/build_svgs.py`.

| fig | chapter | placement line |
|---|---|---|
| F1 | Ch2 | `![Figure F1. The ozone-depletion chain: a CFC released at ground level stays intact in the lower atmosphere, climbs to the stratosphere over two to five years, is split by strong UV light, and frees a chlorine atom that destroys ozone molecule after molecule.](../figures/src/f01-ozone-depletion-chain.svg "Figure F1"){width=6.5in}` |
| F2 | Ch4 | `![Figure F2. Refrigerant safety-class names: the toxicity letter (A lower, B higher) by the flammability number (1, 2L, 2, 3), giving the classes A1 through B3 (class names only).](../figures/src/f02-safety-class-grid.svg "Figure F2"){width=6.5in}` |
| F3 | Ch5 | `![Figure F3. The refrigeration cycle: compressor, condenser, metering device and evaporator, with the high side above the dashed line, the low side below it, and the state of the refrigerant in each line.](../figures/src/f03-refrigeration-cycle.svg "Figure F3"){width=6.5in}` |
| F4 | Ch5 | `![Figure F4. A manifold gauge set: the compound low-side gauge, the high-side gauge, two hand valves and three hoses (low side, center utility, high side), with the common colors named in words.](../figures/src/f04-manifold-gauges.svg "Figure F4"){width=6.5in}` |
| F5 | Ch6 | `![Figure F5. A recovery setup: the system, a certified recovery machine and a recovery cylinder on a scale, recovering liquid first (solid hose) and then vapor (dashed hose).](../figures/src/f05-recovery-setup.svg "Figure F5"){width=6.5in}` |
| F6 | Ch7 | `![Figure F6. A recovery cylinder: gray body and yellow top named in words, liquid valve with its dip tube, vapor valve, pressure relief device, and a fill line marked do not overfill (follow the cylinder's rated capacity).](../figures/src/f06-recovery-cylinder.svg "Figure F6"){width=6.5in}` |
| F7 | Ch8 | `![Figure F7. Passive recovery from a small appliance: high-side and low-side access valves, hoses joined at a tee, and a non-pressurized recovery container.](../figures/src/f07-small-appliance-passive-recovery.svg "Figure F7"){width=6.5in}` |
| F8 | Ch11 | `![Figure F8. A low-pressure centrifugal chiller: condenser with purge unit, evaporator running in a vacuum, rupture disc and evaporator charging valve (no pressure values shown).](../figures/src/f08-low-pressure-chiller.svg "Figure F8"){width=6.5in}` |
