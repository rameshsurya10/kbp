<!-- drafting-notes: G7 part for Exam 3, d4 Filing Process, Q85-Q100 (lanes.md section 3). Facts keyed per item: Q85 ch12-software-review (4.1, incomplete, R): IRS reject-avoidance tip: confirm no ITIN on the return has expired || Q86 ch12-miscalculations (4.1, direct, A): correcting a misplaced entry is non-substantive, ERO is not the preparer || Q87 ch12-taxpayer-records (4.2, direct, A): boundary: omission of exactly 25 percent does not trigger the 6-year record period || Q88 ch12-preparer-records (4.2, direct, A): stored return information may be used for the client's other returns and an examination (301.7216-2(m)) || Q89 ch12-data-theft (4.2, incomplete, A): report a data theft to the local IRS Stakeholder Liaison right away || Q90 ch12-disclosure-limits (4.2, direct, A): consent must be obtained before the disclosure || Q91 ch13-application-efin (4.3, direct, A): accepted providers do not reapply each year || Q92 ch13-efin-protection (4.3, direct, A): a non-provider third party may do related tasks only if it agrees to follow the e-file rules || Q93 ch13-provider-roles (4.3, incomplete, R): Reporting Agent = payroll service company, Form 8655 || Q94 ch13-ero-duties (4.4, except, R): Pub 3112 indicators of abusive or fraudulent returns || Q95 ch13-advertising (4.4, direct, A): DBA name displayed at every location and website collecting information || Q96 ch13-refunds-products (4.4, except, R): refund-related product disclosures; preparer may not be related to the lender || Q97 ch13-infractions (4.5, direct, R): IRS may publish names of suspended, expelled or revoked providers || Q98 ch13-admin-review (4.5, direct, A): appeal of an affirmed sanction within 30 calendar days of the affirming letter || Q99 ch13-form-8453 (4.6, incomplete, R): a required paper document not listed on Form 8453 means the return cannot be e-filed || Q100 ch13-rejects-ip-pin (4.6, direct, A): the IRS never asks for an IP PIN by phone, email or text -->

**Q85.** Among the IRS's tips for avoiding rejects and refund delays, before e-filing a return that lists a dependent with an ITIN you should

A. replace the ITIN with the parent's SSN
B. confirm that the ITIN has not expired
C. file the return on paper instead
D. attach the ITIN assignment letter as a PDF

### Answer key
**Q85: B** — Correct: IRS guidance tells providers to confirm that any ITIN reported on the return has not expired [VERIFY: p1345 (Avoiding Refund Delays)]. Why not the others: A puts another person's number on the dependent, which causes the TIN mismatches the IRS warns about; C abandons e-file, while the tip is a check made before transmitting; D invents an attachment that the IRS does not ask for.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch12-software-review -->
<!-- TAG: d4 | OUTLINE: 4.1 -->

**Q86.** A married couple prepared their own joint return and bring it to your firm to e-file. While keying it in, you notice they entered each spouse's occupation in the other spouse's box, so you switch them. You make no other change. What is the effect on your role?

A. You become the return's preparer and must sign as preparer
B. You stay only the ERO, since a misplaced entry is a non-substantive fix
C. You must have the couple prepare a new paper return before you transmit anything
D. You must attach Form 8948 to explain the change

### Answer key
**Q86: B** — Correct: Publication 1345 treats just four kinds of fix as non-substantive (a transposed figure, an entry in the wrong place, a misspelling and an arithmetic correction), and an ERO that makes nothing more than such a fix does not become the return's preparer [VERIFY: p1345 (Obtaining, Handling and Processing Return Information from Taxpayers)]. Why not the others: A treats a misplaced entry as a substantive change; C invents a re-preparation step for a permitted fix; D misuses Form 8948, which explains why a covered return was filed on paper.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-miscalculations -->
<!-- TAG: d4 | OUTLINE: 4.1 -->

**Q87.** Your client filed his 2026 return on April 15, 2027. It reports gross income of $96,000, and by mistake he left off $24,000 of income he should have reported. Under the IRS's record-keeping guidance, until what date should he keep the records for that return?

A. April 15, 2030
B. April 15, 2033
C. April 15, 2034
D. Indefinitely

### Answer key
**Q87: A** — Correct: 24,000 / 96,000 = 0.25, so the left-out income equals one quarter of the reported gross income without topping it, the 6-year period does not apply, and the ordinary 3-year period runs from the filing date: 2027 + 3 = 2030 gives April 15, 2030 [VERIFY: irs_keep_records]. Why not the others: B applies the 6-year period, which needs an omission of more than 25 percent, not exactly 25 percent; C applies the 7-year period for a worthless securities or bad debt loss; D applies the period for an unfiled or fraudulent return, facts the stem does not give.

<!-- FACT-CHECK: dates: April 15, 2027 + 3 years = April 15, 2030 (python datetime); 24,000/96,000 = 0.25 is not more than 25 percent | irs_keep_records l.11, l.17 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-taxpayer-records -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q88.** You prepared a client's 2026 return and kept a copy in your firm's electronic files. In 2028 she hires you to prepare her 2027 return, and later the IRS examines her 2026 return and she asks you to handle it. Without a separate written consent, may you use the stored 2026 information for this work?

A. No, stored information may be used just for the return it came from
B. Only for the examination, not for her later returns
C. After telling the IRS that you keep electronic copies, but not before
D. Yes, for preparing her other returns and for the examination of that return

### Answer key
**Q88: D** — Correct: the retention rule in the section 7216 regulations lets a preparer hold a client's return data in either paper or electronic form and draw on it for that client's other returns or an IRS examination [VERIFY: cfr26_301_7216_2 ((m))]. Why not the others: A ignores the retention rule that allows use for the client's other returns and an examination; B drops the use for her other returns, which the rule also allows; C invents a notice to the IRS that the rule does not require.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-preparer-records -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q89.** Your office discovers that client files were copied from its server. So that the IRS can protect your clients' accounts, Publication 4557 tells you to report the theft right away to

A. the Taxpayer Advocate Service
B. the Office of Professional Responsibility
C. your local IRS Stakeholder Liaison
D. no one at the IRS, since each client must report the theft personally

### Answer key
**Q89: C** — Correct: tax practitioners report client data theft immediately to their local IRS stakeholder liaison so the IRS can protect the clients from fraudulent returns [VERIFY: p4557 (Report Data Loss to IRS/States)]. Why not the others: A sends the report to the office that helps taxpayers with IRS problems, not the channel for data losses; B sends the report to the office that disciplines practitioners; D leaves the IRS uninformed, while the practitioner is told to report immediately.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch12-data-theft -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q90.** Last month your firm, without asking, gave a client's return information to an insurance agency so it could quote her a policy. This week she signs and dates a consent form covering that disclosure. Does the consent make the earlier disclosure permitted?

A. Yes, because a consent may be signed at any time within one year
B. Yes, because she signed and dated the form
C. No, because insurance quotes can never be covered by a consent
D. No, the written consent had to come before the disclosure

### Answer key
**Q90: D** — Correct: a preparer must obtain the taxpayer's written consent before disclosing or using return information for such a purpose, so a consent signed afterward cannot cure the earlier disclosure [VERIFY: cfr26_301_7216_3 ((b)(1))]. Why not the others: A turns the one-year default length of a consent into a look-back window; B treats signing and dating as enough, while the consent also had to come first; C invents a purpose bar, while the defect here is the timing.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-disclosure-limits -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q91.** Your firm was accepted into IRS e-file in 2024 and has e-filed client returns every season since, with no suitability issues. Must it file a new e-file application before the 2027 filing season?

A. Yes, accepted providers reapply each year
B. Yes, once every three years
C. No, as long as it keeps e-filing and stays in compliance
D. No, but it must pay a yearly renewal fee to keep its EFIN active

### Answer key
**Q91: C** — Correct: an accepted firm keeps its place without a yearly application so long as it goes on e-filing and follows the program's rules [VERIFY: p3112 (Acceptance or Denial of an e-file Application)]. Why not the others: A imposes an annual reapplication the program does not require; B invents a three-year reapplication cycle; D invents a renewal fee that Publication 3112 does not mention.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-application-efin -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q92.** Your firm wants an outside marketing company, which is not in IRS e-file, to run its ads and collect prospective clients' tax documents through a web form. Under Publication 3112, when may the firm use the company?

A. Never, because only accepted providers may handle any task linked to e-file work
B. Only if the company first obtains its own EFIN
C. Only if it agrees to follow all applicable IRS e-file requirements
D. Freely, because advertising is outside the e-file rules

### Answer key
**Q92: C** — Correct: a provider may bring in an outside party that is not in IRS e-file for related work such as ads, data gathering or web services, on the condition that the outside party commits to following every e-file requirement that applies [VERIFY: p3112 (Using Third Parties for IRS e-file Related Activities)]. Why not the others: A bars a use that the publication allows for related, non-e-file tasks; B adds an EFIN requirement for tasks that are not e-file activities; D ignores that the third party must agree to follow the e-file requirements.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-efin-protection -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q93.** Among the IRS e-file provider options, a Reporting Agent is

A. a payroll company that starts or sends certain client returns electronically
B. an individual preparer who reports data thefts at clients' firms to the IRS each season
C. the firm that writes e-file software and passes IRS testing
D. any ERO that collects client information through a website

### Answer key
**Q93: A** — Correct: Reporting Agents are payroll service companies, not individuals, that start or send certain client returns electronically, and each files Form 8655 [VERIFY: p3112 (Provider Options)]. Why not the others: B describes data-loss reporting, while a Reporting Agent is a company with a payroll role; C describes a Software Developer; D treats a web-collecting ERO as another role, while it remains an ERO.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch13-provider-roles -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q94.** Publication 3112 lists each of the following as a possible indicator of an abusive or fraudulent return **EXCEPT**:

A. a new client who shows two forms of photo identification
B. unsatisfactory answers to questions about filing status
C. several returns showing the same address
D. missing or incomplete schedules for income and expenses

### Answer key
**Q94: A** — Correct: the publication's warning signs are weak answers about filing status, a cluster of returns at one address and income or expense schedules that are absent or partial, while two photo IDs are what IRS guidance asks a new client to show [VERIFY: p3112 (Safeguarding IRS e-file)]. Why not the others: B is a listed indicator of an abusive or fraudulent return; C is a listed indicator of an abusive or fraudulent return; D is a listed indicator of an abusive or fraudulent return.

<!-- FORMAT: except -->
<!-- ANCHOR: ch13-ero-duties -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q95.** Your firm collects client information for e-filing at two storefronts and through a business partner's website. Under Publication 3112, where must the firm's doing-business-as name be clearly displayed?

A. Only on the firm's e-file application and its registered website list
B. Only at the storefront listed as the main office
C. Only on printed ads that show the IRS e-file logo
D. At every location and website where it collects taxpayer information

### Answer key
**Q95: D** — Correct: each provider shows its doing-business-as name clearly wherever it, or a third party working for it, gathers client information for e-filing, both at offices and on websites [VERIFY: p3112 (Participating in IRS e-file)]. Why not the others: A keeps the name off the places where clients actually give their information; B leaves out the second storefront and the website; C limits the rule to logo advertising.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-advertising -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q96.** Before arranging a refund anticipation loan for a client, an ERO must do each of the following **EXCEPT**:

A. place the loan with a lender related to the firm
B. tell her the refund will be sent to the lender instead of coming from the IRS
C. explain that the loan bears interest and is not a faster refund
D. tell her what fees will be taken out of the refund

### Answer key
**Q96: A** — Correct: Publication 1345 has the ERO explain where the refund will go, that a refund loan carries interest and does not speed up the refund, and what fees will be deducted, and it bars a preparer from being related to the lender [VERIFY: p1345 (Tax Refund-Related Products)]. Why not the others: B is a required disclosure, because the client must know where the refund goes; C is a required disclosure, because a refund loan must not be passed off as a faster refund; D is a required disclosure, because the fees must be spelled out.

<!-- FORMAT: except -->
<!-- ANCHOR: ch13-refunds-products -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q97.** Your firm is expelled from IRS e-file. Under Publication 3112, which of the following may the IRS do?

A. Keep the expulsion confidential so the public does not learn of it
B. List its name, owner and effective date in the Internal Revenue Bulletin
C. Announce the expulsion publicly only if the firm agrees to it in writing
D. Publish the names of the firm's clients

### Answer key
**Q97: B** — Correct: Publication 3112 lets the IRS announce, in the Internal Revenue Bulletin, newsletters or other outlets, who owns a suspended, expelled or revoked firm, the firm's name and when the action took effect [VERIFY: p3112 (Sanctioning)]. Why not the others: A assumes the action stays private, while the publication lets the IRS announce it; C invents a consent requirement; D extends publication to clients, while only the provider and its owner are named.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-infractions -->
<!-- TAG: d4 | OUTLINE: 4.5 -->

**Q98.** Your firm asked for administrative review of a proposed suspension. The reviewing office's letter upholding the suspension is dated Monday, June 7, 2027. By what date must the firm's written, signed appeal to the IRS Independent Office of Appeals be sent?

A. June 10, 2027
B. July 7, 2027
C. August 6, 2027
D. September 5, 2027

### Answer key
**Q98: B** — Correct: once a reviewing office affirms a suspension, the firm's appeal, in writing and signed, is due within 30 calendar days counted from that letter's date, and 30 days after June 7, 2027 is July 7, 2027 [VERIFY: p3112 (The Administrative Review Process for Sanctioning)]. Why not the others: A uses three business days, the window for website registration changes; C uses 60 days, the reply window for an inactive provider; D uses 90 days, the period a taxpayer has to petition the Tax Court on a deficiency.

<!-- FACT-CHECK: dates: June 7, 2027 + 30 days = July 7, 2027; + 60 = August 6, 2027; + 90 = September 5, 2027; June 10, 2027 = 3 business days (python datetime) | p3112 l.1170-1173 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-admin-review -->
<!-- TAG: d4 | OUTLINE: 4.5 -->

**Q99.** If a taxpayer must send the IRS a paper document that is not among those listed on Form 8453, the return

A. can still be e-filed, with the document mailed separately
B. can be e-filed once Form 8948 is attached
C. can be e-filed if the ERO keeps the document with Form 8879
D. cannot be e-filed

### Answer key
**Q99: D** — Correct: if a required document is not listed on Form 8453, the return cannot be filed electronically [VERIFY: f8453 (Purpose of Form)]. Why not the others: A lets an unlisted document travel by mail, which the form's instructions do not allow; B misuses Form 8948, the preparer's explanation for a paper filing; C keeps a document from the IRS that the IRS requires.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch13-form-8453 -->
<!-- TAG: d4 | OUTLINE: 4.6 -->

**Q100.** Your client receives a text message that appears to come from the IRS, asking her to reply with her Identity Protection PIN so her return can be processed. What should you tell her?

A. Reply, because the IRS needs the IP PIN to release refunds
B. Reply only if the text shows her correct SSN
C. Do not reply, because such requests are scams
D. Call the number in the text and give the IP PIN by phone

### Answer key
**Q100: C** — Correct: the IRS never asks for an IP PIN, and phone calls, emails or texts asking for one are scams, so the taxpayer shares it only with her tax professional when ready to file [VERIFY: irs_ip_pin]. Why not the others: A treats the request as genuine, while such messages are scams; B treats a correct SSN as proof the message is genuine; D moves the scam to a phone call, which the IRS also never uses to ask for an IP PIN.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-rejects-ip-pin -->
<!-- TAG: d4 | OUTLINE: 4.6 -->
