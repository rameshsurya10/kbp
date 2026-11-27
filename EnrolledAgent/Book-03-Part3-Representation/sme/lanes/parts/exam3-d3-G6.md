# SME ledger: Practice Exam 3, lane d3, writer G6 (drafts/parts/exam3-d3-G6.md, Q72-Q84)

Rows per sme/_TEMPLATE.md. Every row cleared from the cached tier-1 text in tools/refcache/ (no SME). Key letters are never printed here.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam3-d3:Q72 | VERIFY irm_4_13_1 (4.13.1.2.1) | irm_4_13_1.txt l.735 'There was an IRS computational or processing error in assessing the tax' | Y |  |
| 2 | exam3-d3:Q72 | VERIFY irm_4_13_1 (4.13.1.2) | irm_4_13_1.txt l.704 'additional tax was assessed and remains unpaid'; 'contests a substitute for return ... original delinquent return' | Y |  |
| 3 | exam3-d3:Q73 | VERIFY f1310 (Who Must File) | f1310.txt l.69-75 'Don't file Form 1310 if ... personal representative ... original Form 1040 ... court certificate ... attached' | Y |  |
| 4 | exam3-d3:Q74 | VERIFY i1040x (General Instructions) | i1040x.txt l.110-112 'File a separate Form 1040-X for each year'; 'You can file Form 1040-X electronically' | Y |  |
| 5 | exam3-d3:Q74 | VERIFY i843 (Do not use Form 843 when you must use a different tax form) | i843.txt l.13 'do not use Form 843 to amend a previously filed income ... return' | Y |  |
| 6 | exam3-d3:Q75 | VERIFY usc26_6532 ((a)(1)) | usc26_6532.txt l.8 'nor after the expiration of 2 years from the date of mailing' | Y |  |
| 7 | exam3-d3:Q76 | VERIFY usc26_6651 ((a)(2)) | usc26_6651.txt l.12 '0.5 percent ... for each additional month or fraction thereof' | Y | python: 6*0.005*5000=150; 125, 250, 300 ok |
| 8 | exam3-d3:Q77 | VERIFY usc26_6404 ((h)(1)(B)) | usc26_6404.txt l.183-192 'not later than the date which is 180 days after' the mailing of the final determination | Y |  |
| 9 | exam3-d3:Q78 | VERIFY usc26_7521 ((b)(1)(A)) | usc26_7521.txt l.37 'an explanation of the audit process and the taxpayer's rights under such process' | Y |  |
| 10 | exam3-d3:Q79 | VERIFY p3498 (Examinations by Mail) | p3498.txt l.88-91 'conducts some examinations entirely by mail ... asking for additional information about certain items' | Y |  |
| 11 | exam3-d3:Q80 | VERIFY usc26_7491 ((a)(1)) | usc26_7491.txt l.8 'introduces credible evidence ... the Secretary shall have the burden of proof' | Y |  |
| 12 | exam3-d3:Q80 | VERIFY usc26_7491 ((a)(2)(B)) | usc26_7491.txt l.20 'maintained all records required ... and has cooperated with reasonable requests' | Y |  |
| 13 | exam3-d3:Q81 | VERIFY irm_20_2_7 (20.2.7.8.5.1) | irm_20_2_7.txt l.1072-1103 'Automated Underreporter (AUR) generated a CP 2000 notice' | Y |  |
| 14 | exam3-d3:Q81 | VERIFY usc26_6212 ((a)) | usc26_6212.txt l.9 notice of deficiency 'by certified mail or registered mail' before assessment | Y |  |
| 15 | exam3-d3:Q82 | VERIFY p5 (Representation) | p5.txt l.234 'provide a properly completed power of attorney ... before the representative can receive or inspect confidential information' | Y |  |
| 16 | exam3-d3:Q83 | VERIFY p3498 (Formal Written Protest) | p3498.txt l.325-327, l.367 'generally 30 days from the date of the letter'; 'We will send your protest and case to Appeals'; representative personal knowledge statements | Y |  |
| 17 | exam3-d3:Q84 | VERIFY usc26_6212 ((b)(1)) | usc26_6212.txt l.19 'if mailed to the taxpayer at his last known address, shall be sufficient' | Y |  |
| 18 | exam3-d3:Q84 | VERIFY usc26_6213 ((a)) | usc26_6213.txt l.5-7 'within 90 days ... (not counting Saturday, Sunday, or a legal holiday ...)' | Y |  |
| 19 | exam3-d3:Q75 | FACT-CHECK (date): Notice of disallowance mailed June 9, 2026; 2 years later = June 9, 2028, a Friday; 6 months = December 9, 2026; 1 year = June 9, 2027; 3 years = June 9, 2029 | usc26_6532 (a)(1) | Y | re-computed: python3 -c "import datetime as d; x=d.date(2026,6,9).replace(year=2028); print(x, x.strftime('%A'))" gives 2028-06-09 Friday |
| 20 | exam3-d3:Q76 | FACT-CHECK (date): Due and filed April 15, 2027; paid September 20, 2027 = 158 days, 5 full months (to September 15) plus a fraction = 6 months for section 6651(a)(2) | usc26_6651 (a)(2) | Y | re-computed: python3 -c "import datetime as d; print((d.date(2027,9,20)-d.date(2027,4,15)).days, d.date(2027,9,15) < d.date(2027,9,20))" gives 158 True |
| 21 | exam3-d3:Q77 | FACT-CHECK (date): Final determination mailed March 3, 2027; +180 days = August 30, 2027 (Monday); +30 = April 2, 2027; +90 = June 1, 2027; 2 years = March 3, 2029 | usc26_6404 (h)(1)(B) | Y | re-computed: python3 -c "import datetime as d; s=d.date(2027,3,3); x=s+d.timedelta(180); print(x, x.strftime('%A'), s+d.timedelta(30), s+d.timedelta(90))" gives 2027-08-30 Monday 2027-04-02 2027-06-01 |
