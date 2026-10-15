# Figure sources

Every figure file used anywhere in `manuscript/*.md` must have exactly one row
here, keyed by filename. `qa/fig_credit_check.py` checks this table
mechanically: a figure used in the manuscript but not listed here fails the
gate (`<name> not listed in SOURCES.md`). The gate also requires the credit
line `*Figure: original illustration by the author.*` directly below every use
of the figure (see the CONVENTIONS.md figure rules).

**Allowed sources (plan "Figures"):** original code-drawn SVG line art in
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
| f01-regulator-map.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-primary-secondary-market.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-underwriting-syndicate.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-liquidation-order.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-price-yield-seesaw.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-yield-ladder.svg | original | F6 | n/a | author, all rights reserved | no |
| f07-option-payoffs.svg | original | F7 | n/a | author, all rights reserved | no |
| f08-dividend-dates-t1.svg | original | F8 | n/a | author, all rights reserved | no |
| f09-aml-stages.svg | original | F9 | n/a | author, all rights reserved | no |
| f10-u4-u5-timeline.svg | original | F10 | n/a | author, all rights reserved | no |

## Placement lines (Task 4; copy exactly)

Numbering follows the plan's figure table (first appearance in chapter order).
Each chapter writer places its figure with the line below, at `{width=6.5in}`
(the design width in `design-widths.json`), puts the credit line on the next
non-blank line, and refers to the figure in prose ("Figure F4 shows ...")
before or near it. The captions are new wording; a writer may shorten one but
must not reuse source text. The facts in each figure are logged in
`sme/figures.md`. Rebuild the SVGs with `python3 figures/build_svgs.py`.

| fig | chapter | placement line |
|---|---|---|
| F1 | Ch2 | `![Figure F1. The regulator map: the SEC over the SROs, the other government regulators, and the two protection funds.](../figures/src/f01-regulator-map.svg "Figure F1"){width=6.5in}` |
| F2 | Ch3 | `![Figure F2. In the primary market the issuer raises money; in the secondary market investors trade with each other.](../figures/src/f02-primary-secondary-market.svg "Figure F2"){width=6.5in}` |
| F3 | Ch3 | `![Figure F3. How a syndicate and a selling group move a new issue from the issuer to investors.](../figures/src/f03-underwriting-syndicate.svg "Figure F3"){width=6.5in}` |
| F4 | Ch5 | `![Figure F4. Order of payment when a corporation is liquidated, from secured creditors down to common stockholders.](../figures/src/f04-liquidation-order.svg "Figure F4"){width=6.5in}` |
| F5 | Ch6 | `![Figure F5. The price-yield seesaw: an existing bond's price and its yield move in opposite directions.](../figures/src/f05-price-yield-seesaw.svg "Figure F5"){width=6.5in}` |
| F6 | Ch6 | `![Figure F6. Where nominal yield, current yield, YTM and YTC sit for discount, par and premium bonds.](../figures/src/f06-yield-ladder.svg "Figure F6"){width=6.5in}` |
| F7 | Ch8 | `![Figure F7. Profit and loss at expiration for the four basic option positions, with breakeven, maximum gain and maximum loss.](../figures/src/f07-option-payoffs.svg "Figure F7"){width=6.5in}` |
| F8 | Ch12 | `![Figure F8. Dividend dates under T+1: the ex-date is normally the record date itself, so a buyer must trade before it to get the dividend.](../figures/src/f08-dividend-dates-t1.svg "Figure F8"){width=6.5in}` |
| F9 | Ch14 | `![Figure F9. The three stages of money laundering: placement, layering and integration.](../figures/src/f09-aml-stages.svg "Figure F9"){width=6.5in}` |
| F10 | Ch17 | `![Figure F10. Filing deadlines for Form U4 amendments, Form U5 and Rule 4530 reports.](../figures/src/f10-u4-u5-timeline.svg "Figure F10"){width=6.5in}` |

Credit line for every figure: `*Figure: original illustration by the author.*`
