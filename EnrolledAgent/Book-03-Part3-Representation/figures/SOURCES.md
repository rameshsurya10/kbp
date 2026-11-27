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
and placed on 2026-11-25. Each was drawn for this book by the author; none is
reproduced from another publication, and none reuses a Part 1 (EA1-2026) or Part 2
(EA2-2026) figure.

| file | book | figure number | url | license | modified |
|---|---|---|---|---|---|
| f01-practice-rights.svg | original | F1 | n/a | author, all rights reserved | no |
| f02-2848-vs-8821.svg | original | F2 | n/a | author, all rights reserved | no |
| f03-three-statutes.svg | original | F3 | n/a | author, all rights reserved | no |
| f04-collection-appeals.svg | original | F4 | n/a | author, all rights reserved | no |
| f05-exam-to-tax-court.svg | original | F5 | n/a | author, all rights reserved | no |
| f06-efile-signature-flow.svg | original | F6 | n/a | author, all rights reserved | no |

## Facts printed on each figure and their cached sources

Every printed rule and time period comes from a file in `tools/refcache/` (STATUTORY or
FINAL rows of `tools/refcache/KEY-FACTS-2026-PROCEDURE.md`, or the cached source the
chapter itself cites); the same note is kept as an XML comment at the top of each SVG.
**No dollar figure is printed in any figure** (the Appeals small case amount and the
Pub 1345 signature tolerances are named but not printed), no calendar date is printed,
no GAP value is used, and no form or notice facsimile is drawn: forms are named in words.

| fig | chapter | facts and source |
|---|---|---|
| F1 | Ch2 | attorneys and CPAs, written declaration: cfr31_10_3 (a), (b), cfr31_10_2 (a)(1)-(2); enrolled agents: cfr31_10_3 (c); unlimited rights: irs_afsp; enrolled actuaries: cfr31_10_3 (d)(1)-(2); ERPAs: cfr31_10_3 (e)(2); AFSP limited representation: rp_2014_42 (6.01), irs_afsp; PTIN holders without a credential or record: rp_2014_42 (6.02); limited practice: cfr31_10_7 (c)(1) |
| F2 | Ch6 | who may be named and default authority: i2848 (Line 2; Authority Granted); lines 5a, 5b, 6: f2848, cfr26_601_505 (a)(1); Form 8821 purpose and limits, line 5: i8821 (Purpose of Form; Line 5); Form 2848 does not revoke Form 8821: i2848 (Line 6); CAF: cfr26_601_506 (d)(1)-(3); no refund check endorsement: i2848, i8821 |
| F3 | Ch8 | assessment 3 years, early return: usc26_6501 (a), (b)(1); 6 years for omission over 25 percent: usc26_6501 (e)(1)(A); no limit: usc26_6501 (c)(1), (c)(3); collection 10 years: usc26_6502 (a)(1); suspensions: usc26_6503, usc26_6330 (e)(1); refund deadline and lookback: usc26_6511 (a), (b)(2) |
| F4 | Ch9 | lien notice and window: usc26_6320 (a)(2), (a)(3)(B); levy notice and window: usc26_6330 (a)(2), (a)(3)(B), usc26_6331 (d)(2); Form 12153: p1660; hearing rules: usc26_6330 (b)(3), (c)(2), (e)(1); Tax Court 30 days: usc26_6330 (d)(1); equivalent hearing: cfr26_301_6330_1 (i); CAP: f9423 (Instructions), p1660 |
| F5 | Ch11 | outcomes and report: p3498, irm_4_10_8 (4.10.8.2.2); 30-day letter: p3498 (Unagreed), irm_4_10_8 (4.10.8.12.1); small case request or protest: p3498, f12203 (amount not printed); Appeals: usc26_7803 (e)(3), irm_8_6_1 (8.6.1.7.2); notice of deficiency: usc26_6212 (a); 90/150 days, assessment bar: usc26_6213 (a), (c); refund route: p5 (Court Actions) |
| F6 | Ch13 | Form 8879 timing and 3-year retention: p1345, f8879; ERO PIN: p1345; acknowledgments, filed/not filed, correction without new signatures: p1345 (Acknowledgments of Transmitted Return Data); Form 8453 within 3 business days: f8453 (When and Where To File); 24 hours, 5 and 10 calendar days: p1345 (Resubmission of Rejected Tax Returns); IP PIN: irs_ip_pin |

## Placement lines (as placed)

Each figure is placed at `{width=6.5in}` (the design width in `design-widths.json`),
with a prose sentence ("Figure Fn ...") just before it and the credit line
`*Figure: original illustration by the author.*` on the next non-blank line after
it. The bracketed caption is the figure's alt text; each SVG also carries a
`<title>` description. Rebuild the SVGs with `python3 figures/build_svgs.py` and the
back-matter credits with `python3 tools/build_figure_credits.py`.

| fig | file | placed before |
|---|---|---|
| F1 | 02-practice-before-the-irs.md | "## Limited practice, self-representation and special appearances" |
| F2 | 06-powers-of-attorney-disclosure.md | "## The CAF number and the CAF system" |
| F3 | 08-statutes-deadlines-taxpayer-rights.md | "## Deadlines, mailing and weekends" |
| F4 | 09-collection.md | "### Practice set: collection due process and CAP" |
| F5 | 11-audits-appeals.md | "### Practice set: Appeals and the 90-day letter" |
| F6 | 13-irs-e-file.md | "### Practice set: signatures, Form 8453, rejects and the IP PIN" |
