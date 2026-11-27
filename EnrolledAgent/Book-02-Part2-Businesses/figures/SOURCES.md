# Figure sources

Every figure file used anywhere in `manuscript/*.md` must have exactly one row
here, keyed by filename. `qa/fig_credit_check.py` checks this table
mechanically: a figure used in the manuscript but not listed here fails the
gate (`<name> not listed in SOURCES.md`). The gate also requires the credit
line `*Figure: original illustration by the author.*` directly below every use
of the figure (see the CONVENTIONS.md figure rules).

**Allowed sources (CONVENTIONS section 7):** original code-drawn SVG line art in
`figures/src/` only, drawn by `figures/build_svgs.py`. No stock, CC-licensed or AI
images, and nothing traced or adapted from IRS forms, IRS publication art, PSI
material or any prep vendor's art. A figure may name a form and line in words;
it never draws a form facsimile. The book prints in black and white: grayscale
fills and hatching, never meaning carried by tone alone. Labels are at least
7 pt at placed width (`qa/fig_width_check.py`). Figures are numbered F1, F2, ...
by order of first reference in the book (`qa/fig_order_check.py`).

Columns: `file | book | figure number | url | license | modified`. An original
row's `book` reads `original`, `url` reads `n/a`, `license` reads
`author, all rights reserved`, and `modified` reads `no`.

All six planned figures (PLAN.md section 5) were drawn by `figures/build_svgs.py`
and placed on 2026-11-24. Each was drawn for this book by the author; none is
reproduced from another publication, and none reuses a Part 1 (EA1-2026) figure.

| file | book | figure number | url | license | modified |
|---|---|---|---|---|---|
| f01-entity-classification.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-partner-outside-basis.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-s-corp-shareholder-basis.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-cost-recovery-order.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-dni-flow.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-rental-passive-loss.svg | original | F6 | n/a | author, all rights reserved | no |

## Facts printed on each figure and their cached sources

Every printed tax-law value comes from a file in `tools/refcache/` (2026 values only,
FINAL or STATUTORY rows of `tools/refcache/KEY-FACTS-2026-BUSINESS.md`); the same note
is kept as an XML comment at the top of each SVG. No pre-2026 dollar figure, no GAP
value (the 2026 section 280F caps are named but not printed), no form facsimile and no
form line number is printed. Worked-example amounts are scenario data copied from the
chapter's own worked example.

| fig | chapter | facts and source |
|---|---|---|
| F1 | Ch2 | eligible entity and its elections: cfr26_301_7701_3 (a); domestic defaults: (b)(1); foreign defaults: (b)(2)(i); Form 8832 effective date (75 days before, 12 months after filing): (c)(1)(iii); 60-month rule: (c)(1)(iv); S election treated as association election: (c)(1)(v)(C) |
| F2 | Ch3 | starting basis: usc26_722, usc26_705 (a); increases and decreases: usc26_705 (a); liabilities as money: usc26_752 (a)-(b); loss limit and carryforward: usc26_704 (d)(1)-(2); distribution/loss order left to the K-1 basis worksheet: p541 (Adjusted Basis, rule only); example is scenario data |
| F3 | Ch5 | increases: usc26_1367 (a)(1); decreases: usc26_1367 (a)(2); distributions before losses: usc26_1366 (d)(1)(A), usc26_1368 (d); loss limit and carryforward: usc26_1366 (d)(1), (d)(2)(A); loan basis reduced and restored: usc26_1367 (b)(2)(A)-(B); example as in Ch5 |
| F4 | Ch8 | section 179 $2,560,000 / $4,090,000 / SUV $32,000: rp_2025_32 §4.24 (FINAL); business income limit: usc26_179 (b)(3); 100% bonus for property acquired after January 19, 2025: usc26_168 (k)(1), pl119_21 §70301 (FINAL); election out by class: usc26_168 (k)(7); order 179, bonus, MACRS: p946 (rule only); 280F caps not printed (GAP); example as in Ch8 |
| F5 | Ch12 | FAI: usc26_643 (b); DNI adjustments: usc26_643 (a)(1)-(5); simple-trust deduction: usc26_651 (b); complex trust or estate: usc26_661 (a), (c); character and timing: usc26_652 (b), usc26_662 (a)-(c); exemption amount not printed; example as in Ch12 |
| F6 | Ch13 | residence test, fewer than 15 days, allocation and cap: usc26_280a (d)(1), (g), (e)(1), (c)(5); rental passive: usc26_469 (c)(2); real estate professional: usc26_469 (c)(7)(A)-(B); active participation 10%: usc26_469 (i)(6); $25,000 allowance, 50% of modified AGI over $100,000 (STATUTORY): usc26_469 (i)(1)-(3); release on full disposition: usc26_469 (g)(1); example as in Ch13 |

## Placement lines (as placed)

Each figure is placed at `{width=6.5in}` (the design width in `design-widths.json`),
with a prose sentence ("Figure Fn ...") just before it and the credit line
`*Figure: original illustration by the author.*` on the next non-blank line after
it. The bracketed caption is the figure's alt text; each SVG also carries a
`<title>` description. Rebuild the SVGs with `python3 figures/build_svgs.py` and the
back-matter credits with `python3 tools/build_figure_credits.py`.
