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
and placed on 2026-11-17. Each was drawn for this book by the author; none is
reproduced from another publication.

| file | book | figure number | url | license | modified |
|---|---|---|---|---|---|
| f01-filing-status-decision.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-qualifying-child-vs-relative.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-income-to-taxable-income.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-capital-gain-netting.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-amt-flow.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-estate-tax-computation.svg | original | F6 | n/a | author, all rights reserved | no |

## Facts printed on each figure and their cached sources

Every printed value comes from a file in `tools/refcache/` (2026 values only,
FINAL rows of `tools/refcache/KEY-FACTS-2026.md`); the same note is kept as an XML
comment at the top of each SVG. No pre-2026 dollar figure, no GAP or DRAFT-FORM
value, no form facsimile and no form line number is printed. Rate-schedule dollar
breakpoints that are not KEY-FACTS rows (the estate tax $345,800 / $1,000,000
step) are left off F6.

| fig | chapter | facts and source |
|---|---|---|
| F1 | Ch2 | standard deduction $32,200 MFJ/QSS, $24,150 HOH, $16,100 single and MFS: rp_2025_32 §4.14(1); QSS tests: usc26_2 (a)(1)-(2); married at year end, spouse died during the year: usc26_6013 (a)(2), (d)(1); considered unmarried: usc26_2 (c), p501 (rule only); HOH qualifying person and parent rule: usc26_2 (b)(1)(A)-(B); choose the lower tax: p501 (rule only) |
| F2 | Ch3 | every-dependent rules: usc26_152 (b)(1)-(3); qualifying child: usc26_152 (c)(1)-(3), (f)(1), (f)(2), (f)(4); qualifying relative: usc26_152 (d)(1)-(3); gross income test $5,300: rp_2025_32 §4.23 |
| F3 | Ch3 | FEIE $132,900: rp_2025_32 §4.39; student loan interest $2,500: rp_2025_32 §4.29; educator expenses $350: rp_2025_32 §4.12; standard deductions: rp_2025_32 §4.14(1); tips $25,000: usc26_224 (b)(1); overtime $12,500 / $25,000 joint: usc26_225 (b); car-loan interest $10,000: usc26_163 (h)(4); senior $6,000: usc26_151 (d)(5)(C); non-itemizer cash gifts $1,000 / $2,000: usc26_170 (p); below-AGI deductions with the standard deduction: usc26_63 (b); refundable CTC $1,700: rp_2025_32 §4.05; AOTC 40% refundable: usc26_25a (i) |
| F4 | Ch6 | short-term / long-term and net capital gain: usc26_1222; loss limit $3,000 ($1,500 MFS): usc26_1211 (b); carryover, character kept, deducted amount treated as short-term gain: usc26_1212 (b)(1)-(2); worked example as in Ch6 |
| F5 | Ch10 | AMT exemption $140,200 / $90,100 / $70,100; phase-out from $1,000,000 (joint/QSS) and $500,000 (others); 28% rate from $244,500 ($122,250 MFS): rp_2025_32 §4.10; 50 cents per dollar from 2026: pl119_21 §70107; structure: usc26_55 (a), (b)(1), (b)(3); adjustments: usc26_56 (b)(1), (b)(3); preference: usc26_57 (a)(5) |
| F6 | Ch13 | basic exclusion amount $15,000,000: usc26_2010 (c)(3)(A), rp_2025_32 §2.14; structure: usc26_2001 (a)-(b); credit: usc26_2010 (a), (c)(1)-(2), (d); 40% top rate: usc26_2001 (c); marital deduction no cap: usc26_2056 (a); gross estate contents and deduction list: p559 (rules only); worked example as in Ch13 |

## Placement lines (as placed)

Each figure is placed at `{width=6.5in}` (the design width in `design-widths.json`),
with a prose sentence ("Figure Fn ...") just before it and the credit line
`*Figure: original illustration by the author.*` on the next non-blank line after
it. Rebuild the SVGs with `python3 figures/build_svgs.py` and the back-matter
credits with `python3 tools/build_figure_credits.py`.
