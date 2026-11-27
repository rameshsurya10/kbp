<!-- drafting-notes: Exam 3, lane d3, writer G6 (codes 3.5-3.9), Q72-Q84. Per item: anchor / fact keyed / R or A.
Q72 ch10-audit-recon / an IRS computational or processing error qualifies for audit reconsideration without new information / A
Q73 ch10-decedent / Form 1310 is not needed when a court-appointed personal representative files the original return with the court certificate / A
Q74 ch10-refund-claims / Form 1040-X can be filed electronically / A
Q75 ch10-refund-claims / a refund suit must begin within 2 years after the notice of disallowance is mailed (date) / A
Q76 ch10-penalty-relief / failure-to-pay addition: 0.5 percent per month or fraction on tax shown, return filed on time (computation) / A
Q77 ch10-interest / Tax Court review of a refusal to abate interest: within 180 days after the final determination is mailed (date) / A
Q78 ch11-interviews / section 7521(b)(1): before or at the first in-person interview the IRS explains the audit process and the taxpayer's rights / R
Q79 ch11-exam-process / a correspondence (mail) examination asks for records on specific items by letter / A
Q80 ch11-burden / the section 7491(a) shift needs credible evidence on the issue; records and cooperation alone are not enough / A
Q81 ch11-cp2000 / a CP 2000 is not a notice of deficiency; a disputed deficiency still needs a notice of deficiency before assessment / R
Q82 ch11-appeals / a representative needs a properly completed power of attorney before receiving or inspecting confidential information / A
Q83 ch11-appeals / the protest goes to the office named in the letter, which sends it and the case to Appeals / R
Q84 ch11-90-day / a notice of deficiency mailed to the last known address is sufficient even if never received / A
Formats: 8 direct (Q72, Q75, Q76, Q78, Q79, Q80, Q82, Q84), 3 incomplete (Q73, Q74, Q77), 2 except (Q81, Q83). R 3 / A 10. Computations: Q76. Date items (keep options in time order; freeze in fix_exam_sequence): Q75, Q77. Numeric (auto-frozen): Q76. -->

**Q72.** An examination assessed additional tax against your client, and the balance is unpaid. She has no documents the examiner did not already see. Reviewing the examination report, you find that the examiner counted one $4,000 adjustment twice when computing the tax. Does she qualify for an audit reconsideration?

A. No, because she must bring new information to qualify
B. No, because she must first pay the tax and then file a claim for refund
C. Yes, but only after she petitions the Tax Court on the adjustment
D. Yes, because an IRS computational error is enough

### Answer key
**Q72: D** — Correct: under IRM 4.13.1, the taxpayer must provide new information unless the IRS made a computational or processing error in assessing the tax [VERIFY: irm_4_13_1 (4.13.1.2.1)], and the assessment here remains unpaid [VERIFY: irm_4_13_1 (4.13.1.2)]. Why not the others: A overlooks the computational-error exception to the new-information requirement; B reverses the rule, since reconsideration is for unpaid assessments and a paid one leads to a refund claim; C invents a court step, and a Tax Court decision would bar reconsideration.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch10-audit-recon -->
<!-- TAG: d3 | OUTLINE: 3.5 -->

**Q73.** A court appointed a decedent's son as personal representative of the estate. The son files his father's original 2026 Form 1040, which shows a refund, and attaches a copy of the court certificate showing his appointment. Form 1310

A. is not required with this return
B. must be attached with the certificate
C. must be filed with a death certificate
D. replaces the court certificate

### Answer key
**Q73: A** — Correct: Form 1310 is not filed by a personal representative who files the decedent's original return with the court certificate showing the appointment attached [VERIFY: f1310 (Who Must File)]. Why not the others: B ignores that exception for the original return with the certificate attached; C adds a death certificate the instructions say not to attach unless requested; D reverses the roles, since the certificate is what makes Form 1310 unnecessary.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch10-decedent -->
<!-- TAG: d3 | OUTLINE: 3.5 -->

**Q74.** Your client e-filed her 2025 Form 1040 and now must amend it because a payer sent a corrected interest statement. Her Form 1040-X

A. must be mailed, because amended returns are paper-only
B. can be filed electronically with tax filing software
C. should be replaced by Form 843 for the extra tax
D. must wait until her 2026 return is filed

### Answer key
**Q74: B** — Correct: Form 1040-X can be filed electronically [VERIFY: i1040x (General Instructions)], and it is the form for changing the income tax on Form 1040 [VERIFY: i843 (Do not use Form 843 when you must use a different tax form)]. Why not the others: A ignores that electronic filing is available for Form 1040-X; C uses the form for penalties, interest and other taxes instead of the amended income tax return; D invents a waiting rule tied to the next year's return.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch10-refund-claims -->
<!-- TAG: d3 | OUTLINE: 3.6 -->

**Q75.** The IRS disallowed your client's refund claim in full and mailed the notice of disallowance by certified mail on June 9, 2026. She has signed no waiver and no extension. What is the last day she may begin a refund suit in a federal district court?

A. December 9, 2026
B. June 9, 2027
C. June 9, 2028
D. June 9, 2029

### Answer key
**Q75: C** — Correct: a refund suit may not begin after 2 years from the date the notice of disallowance is mailed [VERIFY: usc26_6532 ((a)(1))], and two years after June 9, 2026 is June 9, 2028. Why not the others: A uses the 6-month waiting period, which sets the earliest date for suit, not the last; B uses a one-year period the statute does not contain; D uses 3 years, the general period for filing a claim, not for suing on a denied one.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch10-refund-claims -->
<!-- TAG: d3 | OUTLINE: 3.6 -->
<!-- FACT-CHECK: Notice of disallowance mailed June 9, 2026; 2 years later = June 9, 2028, a Friday; 6 months = December 9, 2026; 1 year = June 9, 2027; 3 years = June 9, 2029 | usc26_6532 (a)(1) | python3 -c "import datetime as d; x=d.date(2026,6,9).replace(year=2028); print(x, x.strftime('%A'))" gives 2028-06-09 Friday -->

**Q76.** Your client filed her 2026 Form 1040 on its due date, April 15, 2027. It shows $5,000 of tax still owed, and she paid that balance on September 20, 2027. She has no installment agreement, received no notice of intent to levy, and no relief applies. What is her failure-to-pay addition?

A. $125
B. $150
C. $250
D. $300

### Answer key
**Q76: B** — Correct: the addition is 0.5 percent of the unpaid tax shown for each month or fraction of a month [VERIFY: usc26_6651 ((a)(2))]. From April 15 to September 20 is 5 months plus a fraction, so 6 months count: 6 x 0.005 = 0.03 and 0.03 x 5,000 = 150. Why not the others: A drops the partial sixth month: 5 x 0.005 = 0.025 and 0.025 x 5,000 = 125; C uses the 1 percent rate that applies after a notice of intent to levy and also drops the partial month: 5 x 0.01 = 0.05 and 0.05 x 5,000 = 250; D uses the 1 percent rate, though she received no notice of intent to levy: 6 x 0.01 = 0.06 and 0.06 x 5,000 = 300.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch10-penalty-relief -->
<!-- TAG: d3 | OUTLINE: 3.7 -->
<!-- FACT-CHECK: Due and filed April 15, 2027; paid September 20, 2027 = 158 days, 5 full months (to September 15) plus a fraction = 6 months for section 6651(a)(2) | usc26_6651 (a)(2) | python3 -c "import datetime as d; print((d.date(2027,9,20)-d.date(2027,4,15)).days, d.date(2027,9,15) < d.date(2027,9,20))" gives 158 True -->

**Q77.** Your client asked the IRS to abate interest under section 6404(e), and she meets the net worth requirements for Tax Court review. The IRS mailed its final determination not to abate on March 3, 2027. To ask the Tax Court to review that refusal, she must file no later than

A. April 2, 2027
B. June 1, 2027
C. August 30, 2027
D. March 3, 2029

### Answer key
**Q77: C** — Correct: the Tax Court may review a failure to abate interest if the action is brought no later than 180 days after the final determination is mailed [VERIFY: usc26_6404 ((h)(1)(B))], and 180 days after March 3, 2027 is Monday, August 30, 2027. Why not the others: A uses a 30-day period, like the one for responding to an examination letter; B uses 90 days, the deficiency petition period; D uses 2 years, the period for suing after a refund claim is disallowed.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch10-interest -->
<!-- TAG: d3 | OUTLINE: 3.7 -->
<!-- FACT-CHECK: Final determination mailed March 3, 2027; +180 days = August 30, 2027 (Monday); +30 = April 2, 2027; +90 = June 1, 2027; 2 years = March 3, 2029 | usc26_6404 (h)(1)(B) | python3 -c "import datetime as d; s=d.date(2027,3,3); x=s+d.timedelta(180); print(x, x.strftime('%A'), s+d.timedelta(30), s+d.timedelta(90))" gives 2027-08-30 Monday 2027-04-02 2027-06-01 -->

**Q78.** Your client has her first in-person interview with a revenue agent about her 2025 income tax. Under section 7521, what must the agent provide before or at that interview?

A. A copy of any recording the IRS plans to make of it
B. A list of the third parties the IRS has already contacted
C. An explanation of the audit process and her rights in it
D. A draft of the examination report the agent expects to issue

### Answer key
**Q78: C** — Correct: section 7521(b)(1)(A) requires the agent, no later than that first in-person interview, to explain how the audit works and what rights the client has during it [VERIFY: usc26_7521 ((b)(1)(A))]. Why not the others: A misstates the recording rule, which gives a copy only on request and at the taxpayer's cost; B confuses this duty with the separate rules on third-party contacts; D invents a duty to share a report before the examination is done.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch11-interviews -->
<!-- TAG: d3 | OUTLINE: 3.8 -->

**Q79.** Your client receives an IRS letter asking her to mail receipts that support the charitable deductions and medical expenses on her return. No meeting is scheduled, and no examiner has called. What is she dealing with?

A. A field examination that will move to her home
B. An underreporter notice about unreported income
C. A math error notice that changed her tax
D. A correspondence examination of specific items

### Answer key
**Q79: D** — Correct: some examinations are conducted entirely by mail, with a letter asking for records that support specific items on the return [VERIFY: p3498 (Examinations by Mail)]. Why not the others: A describes an in-person examination, which begins with an appointment; B describes a notice about income missing from the return, not a request to support deductions; C describes a notice that corrects an arithmetic or clerical error and assesses tax.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch11-exam-process -->
<!-- TAG: d3 | OUTLINE: 3.8 -->

**Q80.** In a Tax Court case, your individual client kept all required records, substantiated her items and cooperated with every reasonable IRS request. On whether a $20,000 payment she received was a loan, she offers no credible evidence at all. Who bears the burden of proof on that issue?

A. The client, lacking credible evidence
B. The IRS, because she kept records and cooperated
C. The IRS, because she is an individual taxpayer
D. Both parties equally, because the issue is factual

### Answer key
**Q80: A** — Correct: the burden shifts to the IRS on a factual issue only when the taxpayer introduces credible evidence on that issue [VERIFY: usc26_7491 ((a)(1))] and also meets the records and cooperation conditions [VERIFY: usc26_7491 ((a)(2)(B))]. Why not the others: B treats the records and cooperation conditions as enough by themselves; C invents a blanket shift for individuals that section 7491 does not contain; D invents a shared burden.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch11-burden -->
<!-- TAG: d3 | OUTLINE: 3.8 -->

**Q81.** All of the following statements about a CP 2000 notice are correct **EXCEPT**:

A. It proposes a change and asks the client to agree or explain
B. It is a notice of deficiency that opens a petition period
C. It comes from matching the return against payers' information returns
D. Under IRS procedures, it counts as notice for the section 6404(g) rule

### Answer key
**Q81: B** — Correct: a CP 2000 is an underreporter notice generated from payer data [VERIFY: irm_20_2_7 (20.2.7.8.5.1)], not a notice of deficiency, and if the matter is not resolved the IRS must still mail a notice of deficiency before assessing a disputed deficiency [VERIFY: usc26_6212 ((a))]. Why not the others: A is correct, since the notice proposes a change and asks for agreement or an explanation; C is correct, since the underreporter program compares returns with payer reports; D is correct, since IRS procedures treat an underreporter notice as notice for section 6404(g).

<!-- FORMAT: except -->
<!-- ANCHOR: ch11-cp2000 -->
<!-- TAG: d3 | OUTLINE: 3.8 -->

**Q82.** Your client asked you to handle her Appeals conference, but she has signed nothing naming you. The Appeals officer will not discuss the confidential details of her case with you. What do you need first?

A. A properly completed power of attorney
B. A completed Form 12203 listing you as the contact person
C. Her oral permission given to the officer by telephone
D. A copy of the protest that you prepared for her

### Answer key
**Q82: A** — Correct: the IRS needs a properly completed power of attorney before a representative can receive or inspect confidential information [VERIFY: p5 (Representation)], and Form 2848 is the usual form. Why not the others: B confuses the small case request form with an authorization to represent; C substitutes a call for the written authorization the IRS needs; D treats preparing the protest as if it granted the authority.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch11-appeals -->
<!-- TAG: d3 | OUTLINE: 3.9 -->

**Q83.** All of the following statements about sending a formal protest after a 30-day letter are correct **EXCEPT**:

A. The protest is generally due within 30 days from the date of the letter
B. The client follows the instructions in the letter she received
C. The IRS office named in the letter sends the protest and case to Appeals
D. The client mails it straight to an Appeals office she chooses

### Answer key
**Q83: D** — Correct: the protest goes to the office named in the letter, which sends it and the case to Appeals [VERIFY: p3498 (Formal Written Protest)], so the client does not pick an Appeals office herself. Why not the others: A is correct, since the time limit is generally 30 days from the letter's date; B is correct, since the letter's instructions govern the request; C is correct, since the IRS forwards the protest and case to Appeals.

<!-- FORMAT: except -->
<!-- ANCHOR: ch11-appeals -->
<!-- TAG: d3 | OUTLINE: 3.9 -->

**Q84.** The IRS mailed a notice of deficiency by certified mail to your client's last known address, the one on his most recent return. He had moved without telling the IRS and never received it. He learns of the notice 100 days after it was mailed. What is the effect?

A. The notice is void, because he never received it
B. His 90 days begin on the day he learns of the notice
C. The IRS must mail a new notice before it may assess
D. The notice is valid, and his petition period has passed

### Answer key
**Q84: D** — Correct: a notice of deficiency mailed to the taxpayer's last known address is sufficient [VERIFY: usc26_6212 ((b)(1))], and the petition period runs 90 days from mailing [VERIFY: usc26_6213 ((a))], so it ended before he learned of the notice. Why not the others: A ignores that mailing to the last known address is enough even without receipt; B starts the period on discovery instead of the mailing date; C requires a second notice the statute does not require.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch11-90-day -->
<!-- TAG: d3 | OUTLINE: 3.9 -->
