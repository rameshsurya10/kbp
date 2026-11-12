# Figure sources

Every figure file used anywhere in `manuscript/*.md` must have exactly one row
here, keyed by filename. `qa/fig_credit_check.py` checks this table
mechanically: a figure used in the manuscript but not listed here fails the
gate (`<name> not listed in SOURCES.md`). The gate also requires the credit
line `*Figure: original illustration by the author.*` directly below every use
of the figure (see the CONVENTIONS.md figure rules).

**Allowed sources (CONVENTIONS section 7):** original code-drawn SVG line art in
`figures/src/` only, drawn by `figures/build_svgs.py`. No stock, CC-licensed or AI
images, and nothing traced or adapted from HSPA, AAMI, AORN, ISO or manufacturer
art. The book prints in black and white: grayscale fills and hatching, never
meaning carried by tone alone. Labels are at least 7 pt at placed width
(`qa/fig_width_check.py`). Figures are numbered F1, F2, ... by order of first
reference in the book (`qa/fig_order_check.py`).

Columns: `file | book | figure number | url | license | modified`. An original
row's `book` reads `original`, `url` reads `n/a`, `license` reads
`author, all rights reserved`, and `modified` reads `no`.

| file | book | figure number | url | license | modified |
|---|---|---|---|---|---|
| f01-one-way-workflow.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-chain-of-infection.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-cleaning-sequence.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-spaulding.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-instrument-anatomy.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-wrapping-folds.svg | original | F6 | n/a | author, all rights reserved | no |
| f07-indicator-types.svg | original | F7 | n/a | author, all rights reserved | no |
| f08-steam-sterilizer.svg | original | F8 | n/a | author, all rights reserved | no |
| f09-cycle-phases.svg | original | F9 | n/a | author, all rights reserved | no |
| f10-monitoring-release.svg | original | F10 | n/a | author, all rights reserved | no |
| f11-storage-clearances.svg | original | F11 | n/a | author, all rights reserved | no |

## Facts printed on each figure and their cached sources

Every printed value comes from a file in `tools/refcache/`; the same note is kept
as an XML comment at the top of each SVG. PLAN section 4 source-gaps rule: F7
shows no ISO 11140-1 class table (the classification is named only); F11's
inch values are each stated in the cached CDC guideline text.

| fig | chapter | facts and source |
|---|---|---|
| F1 | Ch2 | zones and barrier: cdc_ds_sterilizing_practices.txt l.32; air In/Out: cdc_env_appendix_b_air.txt l.1153-1220 (no ACH, temperature or humidity values printed) |
| F2 | Ch4 | link names and order: cdc_chain_of_infection.txt l.10-20; vaccination (Host); PPE at portals of entry (mask and gloves example) |
| F3 | Ch5 | fda_reprocessing_how.txt; fda_reprocessing_guidance_pdf.txt (A-C); cdc_ds_cleaning.txt; osha_29cfr1910_1030.txt (d)(2)(viii),(xi); va_vha_directive_1116.txt 4.b.(3); no numbers |
| F4 | Ch6 | cdc_ds_rational_approach_spaulding.txt; cdc_ds_methods_table1.txt; no numbers |
| F5 | Ch7 | part names from the Ch7 teaching; schematic, no dimensions |
| F6 | Ch8 | procedure note: cdc_ds_sterilizing_practices.txt (Packaging); fold steps from the Ch8 teaching (no cached source gives fold steps); no numbers |
| F7 | Ch8 | cdc_ds_sterilizing_practices.txt l.134-140; cdc_ds_summary_recommendations.txt 16.b; no ISO class numbers, no color meanings |
| F8 | Ch9 | cdc_reach_autoclave_job_aid.txt Steps 4-10; cdc_ds_steam_sterilization.txt; cdc_ds_glossary.txt (Mechanical indicator); no thermostatic trap, no numbers |
| F9 | Ch9 | cdc_ds_glossary.txt (Sterilizer, prevacuum type; Exposure time); cdc_reach_autoclave_job_aid.txt Step 19; no numbers |
| F10 | Ch11 | cdc_ds_summary_recommendations.txt 16.b, 16.c, 16.g; cdc_ds_sterilizing_practices.txt (Monitoring); cdc_ds_glossary.txt (Control, positive); cdc_ds_positive_bi_management.txt Table 12; no temperatures, times or frequencies |
| F11 | Ch12 | 8 to 10 in floor, 5 in ceiling, 18 in sprinkler head, 2 in outside wall: cdc_ds_sterilizing_practices.txt l.124; solid lowest shelf: va_vha_directive_1761.txt Appendix F 2.b |

## Placement lines (as placed)

Each figure is placed at `{width=6.5in}` (the design width in `design-widths.json`),
with the credit line on the next non-blank line and a prose sentence ("Figure Fn
shows ...") just before it. Rebuild the SVGs with `python3 figures/build_svgs.py`.

| fig | chapter | placement line |
|---|---|---|
| F1 | Ch2 | `![Figure F1. One-way workflow: used items enter decontamination (negative pressure, air flows in), cross a physical barrier to prep and packaging (positive pressure), then move through sterilization and sterile storage (positive pressure, limited access) to distribution.](../figures/src/f01-one-way-workflow.svg "Figure F1"){width=6.5in}` |
| F2 | Ch4 | `![Figure F2. The six links of the chain of infection, each paired with a sterile processing practice that breaks it.](../figures/src/f02-chain-of-infection.svg "Figure F2"){width=6.5in}` |
| F3 | Ch5 | `![Figure F3. The cleaning sequence: point-of-use care, closed transport, sorting and disassembly, manual cleaning, mechanical cleaning and inspection.](../figures/src/f03-cleaning-sequence.svg "Figure F3"){width=6.5in}` |
| F4 | Ch6 | `![Figure F4. The Spaulding classification: what each class of item touches, the minimum process it needs and typical examples.](../figures/src/f04-spaulding.svg "Figure F4"){width=6.5in}` |
| F5 | Ch7 | `![Figure F5. Parts of a ring-handled instrument: finger rings, shanks, ratchet, box lock, jaws, serrations and tips (schematic, not to scale).](../figures/src/f05-instrument-anatomy.svg "Figure F5"){width=6.5in}` |
| F6 | Ch8 | `![Figure F6. The envelope fold and the square fold for flat wrapping, in numbered steps.](../figures/src/f06-wrapping-folds.svg "Figure F6"){width=6.5in}` |
| F7 | Ch8 | `![Figure F7. External and internal chemical indicators, the biological indicator and the air-removal (Bowie-Dick) test: where each is used and what each shows.](../figures/src/f07-indicator-types.svg "Figure F7"){width=6.5in}` |
| F8 | Ch9 | `![Figure F8. Cutaway of a jacketed steam sterilizer: chamber and load cart, jacket, pressure gauges, door and gasket, drain screen and drain, vacuum pump or ejector, and the control panel with its recording printer.](../figures/src/f08-steam-sterilizer.svg "Figure F8"){width=6.5in}` |
| F9 | Ch9 | `![Figure F9. Chamber pressure over a dynamic-air-removal (prevacuum) cycle: conditioning pulses, exposure plateau, exhaust and drying (schematic, no values).](../figures/src/f09-cycle-phases.svg "Figure F9"){width=6.5in}` |
| F10 | Ch11 | `![Figure F10. Reading the monitors in order: physical monitors, chemical indicators and the biological indicator lead to the release decision, with the failure path below.](../figures/src/f10-monitoring-release.svg "Figure F10"){width=6.5in}` |
| F11 | Ch12 | `![Figure F11. Sterile storage clearances: 8 to 10 inches from the floor, 5 inches from the ceiling, 18 inches from a sprinkler head and 2 inches from an outside wall, with a solid bottom shelf (CDC).](../figures/src/f11-storage-clearances.svg "Figure F11"){width=6.5in}` |

Credit line for every figure: `*Figure: original illustration by the author.*`
