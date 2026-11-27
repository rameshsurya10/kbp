# SME ledger: Practice Exam 2, lane d3, writer G6 (drafts/parts/exam2-d3-G6.md, Q72-Q84)

Rows per sme/_TEMPLATE.md. Every row cleared from the cached tier-1 text in tools/refcache/ (no SME). Key letters are never printed here.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam2-d3:Q72 | VERIFY usc26_6402 ((a)) | usc26_6402.txt l.9 'credit the amount of such overpayment ... against any liability in respect of an internal revenue tax' | Y | python: 1900-1200=700 ok |
| 2 | exam2-d3:Q73 | VERIFY f56 (Form title) | f56.txt l.4 'Notice Concerning Fiduciary Relationship' | Y |  |
| 3 | exam2-d3:Q73 | VERIFY f56 (Part II) | f56.txt l.61 'Part II Revocation or Termination of Notice' | Y |  |
| 4 | exam2-d3:Q74 | VERIFY i1040x (General Instructions) | i1040x.txt l.110-112 'File a separate Form 1040-X for each year'; 'You can file Form 1040-X electronically' | Y |  |
| 5 | exam2-d3:Q74 | VERIFY i843 (Do not use Form 843 when you must use a different tax form) | i843.txt l.13 'do not use Form 843 to amend a previously filed income ... return' | Y |  |
| 6 | exam2-d3:Q75 | VERIFY i843 (Purpose of Form) | i843.txt l.53-64 'abatement or refund ... Trust Fund Recovery Penalty'; 'interest due to IRS error or delay'; reasonable cause bullet | Y |  |
| 7 | exam2-d3:Q75 | VERIFY usc26_6404 ((e)(1)) | usc26_6404.txt l.58 'after the Internal Revenue Service has contacted the taxpayer in writing' | Y |  |
| 8 | exam2-d3:Q76 | VERIFY usc26_6404 ((f)(2)(B)) | usc26_6404.txt l.95 'did not result from a failure ... to provide adequate or accurate information' | Y |  |
| 9 | exam2-d3:Q76 | VERIFY usc26_6404 ((f)(2)(A)) | usc26_6404.txt l.91 'in response to a specific written request of the taxpayer' | Y |  |
| 10 | exam2-d3:Q77 | VERIFY usc26_6404 ((e)(2)) | usc26_6404.txt l.64-72 'abate ... interest on any erroneous refund ... until the date demand for repayment is made'; 'exceeds $50,000' | Y | python: 120*1.5=180; 40*1.5=60; 80*1.5=120; 160*1.5=240 ok |
| 11 | exam2-d3:Q78 | VERIFY usc26_7521 ((b)(2)) | usc26_7521.txt l.48 'other than an interview initiated by an administrative summons' | Y |  |
| 12 | exam2-d3:Q79 | VERIFY usc26_7602 ((c)(3)(A)) | usc26_7602.txt l.53 'to any contact which the taxpayer has authorized' | Y |  |
| 13 | exam2-d3:Q80 | VERIFY usc26_7491 ((a)(2)(C)) | usc26_7491.txt l.24 'partnership, corporation, or trust ... described in section 7430(c)(4)(A)(ii)' | Y |  |
| 14 | exam2-d3:Q81 | VERIFY p3498 (Results of the Examination) | p3498.txt l.201-205 'Unagreed ... you understand but disagree with the changes' | Y |  |
| 15 | exam2-d3:Q82 | VERIFY p5 (IRS Independent Office of Appeals) | p5.txt l.224-228 'the only level of administrative appeal within the IRS'; 'based only on moral, religious, political' | Y |  |
| 16 | exam2-d3:Q83 | VERIFY p5 (IRS Independent Office of Appeals) | p5.txt l.224-228 'the only level of administrative appeal within the IRS'; 'based only on moral, religious, political' | Y |  |
| 17 | exam2-d3:Q83 | VERIFY p3498 (How To Appeal a Decision) | p3498.txt l.304, l.333 'conferences by telephone, video, or in-person'; 'only on moral, religious, political' | Y |  |
| 18 | exam2-d3:Q84 | VERIFY usc26_6213 ((a)) | usc26_6213.txt l.5-7 'within 90 days ... (not counting Saturday, Sunday, or a legal holiday ...)' | Y |  |
| 19 | exam2-d3:Q84 | FACT-CHECK (date): Notice mailed Monday June 1, 2026; day 90 = Sunday August 30, 2026; next business day Monday August 31, 2026 (no D.C. holiday); prior Friday = August 28, 2026; 150 days = October 29, 2026 | usc26_6213 (a) | Y | re-computed: python3 -c "import datetime as d; s=d.date(2026,6,1); print(s.strftime('%A'), s+d.timedelta(90), (s+d.timedelta(90)).strftime('%A'), s+d.timedelta(91), s+d.timedelta(88), s+d.timedelta(150))" gives Monday 2026-08-30 Sunday 2026-08-31 2026-08-28 2026-10-29 |
