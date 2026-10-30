# Figure sources

Every figure file used anywhere in `manuscript/*.md` must have exactly one row
here, keyed by filename. `qa/fig_credit_check.py` checks this table
mechanically: a figure used in the manuscript but not listed here fails the
gate (`<name> not listed in SOURCES.md`). The gate also requires the credit
line `*Figure: original illustration by the author.*` directly below every use
of the figure (see the CONVENTIONS.md figure rules).

**Allowed sources (CONVENTIONS section 7):** original code-drawn SVG line art in
`figures/src/` only. No stock, CC-licensed or AI images. The book prints in
black and white: grayscale fills and hatching, never meaning carried by color.
Labels are at least 7 pt at placed width (`qa/fig_width_check.py`). Figures are
numbered F1, F2, ... by order of first reference in the book
(`qa/fig_order_check.py`).

Columns: `file | book | figure number | url | license | modified`. An original
row's `book` reads `original`, `url` reads `n/a`, `license` reads
`author, all rights reserved`, and `modified` reads `no`.

| file | book | figure number | url | license | modified |
|---|---|---|---|---|---|
| f01-body-planes-directions.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-injection-angles.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-im-injection-sites.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-chain-of-infection.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-ppe-don-doff.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-antecubital-veins.svg | original | F6 | n/a | author, all rights reserved | no |
| f07-order-of-draw.svg | original | F7 | n/a | author, all rights reserved | no |
| f08-ekg-electrode-placement.svg | original | F8 | n/a | author, all rights reserved | no |
| f09-ekg-waveform.svg | original | F9 | n/a | author, all rights reserved | no |
| f10-revenue-cycle.svg | original | F10 | n/a | author, all rights reserved | no |

## Placement lines (copy exactly)

Numbering follows PLAN.md section 4 (first appearance in chapter order). Each
chapter writer places its figure with the line below, at `{width=6.5in}` (the
design width in `design-widths.json`), puts the credit line on the next
non-blank line, and refers to the figure in prose ("Figure F4 shows ...")
before or near it. The captions are new wording; a writer may shorten one but
must not reuse source text. The facts in each figure are logged in
`sme/figures.md`. Rebuild the SVGs with `python3 figures/build_svgs.py`.

| fig | chapter | placement line |
|---|---|---|
| F1 | Ch2 | `![Figure F1. The body in anatomical position with the sagittal, frontal (coronal) and transverse planes, and arrows for superior and inferior, anterior and posterior, medial and lateral, and proximal and distal.](../figures/src/f01-body-planes-directions.svg "Figure F1"){width=6.5in}` |
| F2 | Ch7 | `![Figure F2. Needle angles for the three injection routes: intramuscular at 90 degrees, subcutaneous at 45 degrees and intradermal at 5 to 15 degrees (per CDC).](../figures/src/f02-injection-angles.svg "Figure F2"){width=6.5in}` |
| F3 | Ch7 | `![Figure F3. Three intramuscular sites drawn as simple outlines: the deltoid, the vastus lateralis and the ventrogluteal site with its three bony landmarks.](../figures/src/f03-im-injection-sites.svg "Figure F3"){width=6.5in}` |
| F4 | Ch9 | `![Figure F4. The six links of the chain of infection, each with one way to break it (adapted from CDC teaching).](../figures/src/f04-chain-of-infection.svg "Figure F4"){width=6.5in}` |
| F5 | Ch9 | `![Figure F5. The CDC order for putting on PPE, and CDC's two example orders for taking it off.](../figures/src/f05-ppe-don-doff.svg "Figure F5"){width=6.5in}` |
| F6 | Ch11 | `![Figure F6. The cephalic, basilic and median cubital veins at the front of the elbow, right arm.](../figures/src/f06-antecubital-veins.svg "Figure F6"){width=6.5in}` |
| F7 | Ch11 | `![Figure F7. A commonly published order of draw, first tube to last, with each closure named in words and its additive (based on CLSI guidance).](../figures/src/f07-order-of-draw.svg "Figure F7"){width=6.5in}` |
| F8 | Ch12 | `![Figure F8. Electrode placement for a 12-lead EKG: chest electrodes V1 to V6 with their rib-space and line landmarks, and the four limb electrodes RA, LA, RL and LL.](../figures/src/f08-ekg-electrode-placement.svg "Figure F8"){width=6.5in}` |
| F9 | Ch12 | `![Figure F9. One normal beat on EKG grid paper, labeling the P wave, QRS complex, T wave, PR interval, ST segment and QT interval, with small and large boxes marked.](../figures/src/f09-ekg-waveform.svg "Figure F9"){width=6.5in}` |
| F10 | Ch14 | `![Figure F10. The revenue cycle of a medical office, from scheduling through claims, payment posting and follow-up.](../figures/src/f10-revenue-cycle.svg "Figure F10"){width=6.5in}` |

Credit line for every figure: `*Figure: original illustration by the author.*`
