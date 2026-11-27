<!-- drafting-notes: G7 part for Exam 1, d4 Filing Process, Q85-Q100 (lanes.md section 3). Facts keyed per item: Q85 ch12-software-review (4.1, incomplete, R): name control = first four significant letters of the last name in IRS/SSA records || Q86 ch12-software-review (4.1, direct, A): an accepted return's direct deposit election cannot be changed or canceled || Q87 ch12-taxpayer-records (4.2, direct, A): 7-year record period for a worthless securities loss, early return deemed filed on the due date || Q88 ch12-preparer-records (4.2, direct, A): section 6107(a): copy to the taxpayer no later than presentation for signature || Q89 ch12-safeguards-rule (4.2, incomplete, R): Safeguards Rule testing: without continuous monitoring, annual penetration testing + vulnerability assessments every six months || Q90 ch12-data-theft (4.2, except, R): IRS list of data-theft warning signs (refund delay is not one) || Q91 ch13-application-efin (4.3, direct, A): Principals and Responsible Officials must be U.S. citizens or lawful permanent residents || Q92 ch13-efin-protection (4.3, incomplete, A): website registration changes within three business days || Q93 ch13-efile-mandate (4.3, direct, A): estate and trust returns count toward the 10-return test || Q94 ch13-ero-duties (4.4, direct, A): returns without the required IP address are rejected || Q95 ch13-ero-duties (4.4, direct, A): holding returns until the IRS opens e-file is not stockpiling (client told) || Q96 ch13-advertising (4.4, incomplete, R): after acceptance a firm may call itself an Authorized IRS e-file Provider || Q97 ch13-infractions (4.5, direct, A): continuous suitability after acceptance || Q98 ch13-infractions (4.5, direct, A): sanction effective 30 days after the letter date (no review) || Q99 ch13-signatures (4.6, except, R): ERO may stamp its own signature, taxpayer signature must be handwritten or electronic || Q100 ch13-form-8453 (4.6, direct, A): power of attorney travels with Form 8453 when an agent signs -->

**Q85.** When the IRS matches the primary taxpayer's SSN on an e-filed return against its records, the name control it checks is taken from

A. the first four letters of the first name exactly as it is typed on the return in the software
B. the last four digits of the SSN combined with the date of birth
C. the first four significant letters of the last name in IRS or SSA records
D. the full last name printed on the taxpayer's latest Form W-2

### Answer key
**Q85: C** — Correct: the match uses a four-letter name control drawn from the surname the IRS or the Social Security Administration holds, so a client whose new surname has not reached SSA can trigger a reject [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)]. Why not the others: A uses the first name, while the control is built from the last name; B mixes in digits and a birth date that the name control does not use; D looks to a payer's form instead of the name in IRS or Social Security records.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch12-software-review -->
<!-- TAG: d4 | OUTLINE: 4.1 -->

**Q86.** The IRS accepted a returning client's e-filed 2026 return yesterday. This morning she tells you that the bank account your software carried forward from last year was closed in the fall. What can you do about the direct deposit election now?

A. Nothing, because the election cannot be changed or canceled once accepted
B. Send a corrected direct deposit record through your transmitter within five business days
C. Ask the IRS e-help Desk to substitute her new account number
D. Transmit the return a second time with the new account

### Answer key
**Q86: A** — Correct: once the IRS accepts the return, the direct deposit election cannot be canceled or changed, which is why the account data a program rolls forward should be confirmed before transmission [VERIFY: p1345 (Direct Deposit of Refunds)]. Why not the others: B invents a correction record that the e-file rules do not provide; C treats the e-help Desk as able to edit an election the rules say cannot be changed; D assumes a second transmission can replace the election on a return the IRS already accepted.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-software-review -->
<!-- TAG: d4 | OUTLINE: 4.1 -->

**Q87.** Your client deducted a loss on stock that became worthless in 2026. She mailed her 2026 return early, on March 8, 2027; it was due April 15, 2027. Under the IRS's record-keeping guidance, until what date should she keep the records that support the loss?

A. April 15, 2030
B. April 15, 2033
C. March 8, 2034
D. April 15, 2034

### Answer key
**Q87: D** — Correct: IRS guidance sets a 7-year holding period for records behind a worthless-stock loss, and because a return mailed ahead of the deadline is deemed filed on the deadline, the 7 years count from April 15, 2027 and 2027 + 7 = 2034, ending April 15, 2034 [VERIFY: irs_keep_records]. Why not the others: A applies the ordinary 3-year period, which does not cover a worthless securities loss; B uses the 6-year period that belongs to income left off the return by more than 25 percent; C starts the 7 years on the mailing date and ignores the deemed-filing rule for early returns.

<!-- FACT-CHECK: dates: 7 years after April 15, 2027 = April 15, 2034 (python datetime); early return treated as filed on due date | irs_keep_records l.4, l.15 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-taxpayer-records -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q88.** You will hand a client her finished 2026 return for review and signature at a meeting on March 2, 2027. She says she only needs her own copy once everything is filed. Under section 6107(a), when must you give her a completed copy of the return?

A. Within 30 days after the IRS acknowledges the return
B. No later than when you present the return to her for signature
C. Only if she asks for a copy in writing
D. By the close of the return period that covers the filing

### Answer key
**Q88: B** — Correct: section 6107(a) requires the preparer to hand the client a completed copy no later than the moment the return is presented for her signature, whatever she prefers [VERIFY: usc26_6107 ((a))]. Why not the others: A ties the copy to an acknowledgment the statute never mentions, and comes after the signing meeting; C adds a written-request condition the statute does not impose; D borrows the return-period idea that governs how long the preparer keeps its own copy or list.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-preparer-records -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q89.** Under the FTC Safeguards Rule, a tax firm that does not continuously monitor its information systems must instead

A. send its written information security plan to the IRS for review each filing season
B. have an outside auditor certify the written plan once per three-year cycle and file the certificate
C. run penetration tests every year and vulnerability assessments at least every six months
D. report each failed login attempt to the FTC within 30 days

### Answer key
**Q89: C** — Correct: a firm without effective continuous monitoring must test by penetration once a year and assess vulnerabilities no less often than twice a year [VERIFY: cfr16_314_4 ((d)(2))]. Why not the others: A treats the plan as something filed with the IRS, while the firm keeps and uses it; B invents a certification cycle that the rule does not contain; D stretches the 30-day FTC notice, which covers a notification event involving 500 or more consumers, to routine login failures.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch12-safeguards-rule -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q90.** IRS guidance lists each of the following as a sign that a tax practice's client data may have been stolen **EXCEPT**:

A. several clients' e-filed returns bounce because someone already filed using their SSNs
B. one client's refund arrives two weeks later than she expected
C. clients who have not filed yet receive IRS letters asking them to confirm their identity
D. office computers whose cursors move with no one touching the mouse

### Answer key
**Q90: B** — Correct: a refund that arrives later than a client hoped is not among the IRS's warning signs, which cover duplicate-filing rejects, unrequested authentication letters, refunds or transcripts, extra returns under the EFIN or PTIN, emails the office never sent and computers acting on their own [VERIFY: p4557 (Spot Data Theft)]. Why not the others: A is on the IRS list, because a duplicate-filing reject suggests a thief used the client's SSN first; C is on the IRS list, because unrequested authentication letters point to returns filed by someone else; D is on the IRS list, because a cursor moving on its own suggests remote control by an intruder.

<!-- FORMAT: except -->
<!-- ANCHOR: ch12-data-theft -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q91.** Your firm's e-file application will name as its Responsible Official an office manager who lives in the United States on a temporary work visa and is neither a U.S. citizen nor a lawful permanent resident. What is the problem?

A. She must be fingerprinted twice because she is not a citizen
B. She cannot serve, because she is not a U.S. citizen or lawful permanent resident
C. No problem arises, as long as she holds a current PTIN
D. She may serve after first working through one full filing season as the firm's Delegated User

### Answer key
**Q91: B** — Correct: Publication 3112 limits these roles to people who hold U.S. citizenship or lawful permanent residence (and are 18 or older when the firm applies), so the firm must name someone else [VERIFY: p3112 (Principals and Responsible Officials)]. Why not the others: A invents a second fingerprint step, and fingerprinting does not cure the citizenship or residency requirement; C treats a PTIN as satisfying an eligibility rule that a PTIN does not address; D invents a waiting period that Publication 3112 does not contain.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-application-efin -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q92.** A provider that registered the website it uses to collect client information for e-filing moves the site to a new web address. Under Publication 3112, the provider must change the registration

A. within three business days
B. before the next filing season opens
C. within 30 days, along with its other application updates
D. when it next renews its EFIN

### Answer key
**Q92: A** — Correct: a provider registers each website that collects taxpayer information for e-filing before the site goes live, and a change to that registration has to be entered in the e-file application within three business days [VERIFY: p3112 (Registration of Websites with the IRS)]. Why not the others: B lets the change wait for a season, far past the deadline for website changes; C applies the 30-day window for updates such as a new office address or Principal; D ties the change to an EFIN renewal, but an accepted provider does not renew its EFIN on a cycle.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch13-efin-protection -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q93.** Before the firm files its first return of 2027, each of its two preparers reasonably expects to prepare and file 4 Forms 1040 and 2 Forms 1041 for estates during 2027. No client will choose to file on paper. Are the preparers specified tax return preparers for 2027?

A. Yes, because the firm expects 12 covered returns, more than 10
B. No, because Forms 1041 are not counted, which leaves just 8 returns
C. No, because each preparer expects to file just 6 returns
D. Yes, because any preparer who files even one Form 1041 must e-file

### Answer key
**Q93: A** — Correct: an individual income tax return for this rule includes returns of estates and trusts, so each preparer expects 4 + 2 = 6, and a preparer in a firm counts what all members expect to file, 2 x 6 = 12, which is more than 10 [VERIFY: usc26_6011 ((e)(3)(B))] [VERIFY: usc26_6011 ((e)(3)(C))] [VERIFY: cfr26_301_6011_7 ((a)(3))]. Why not the others: B drops the estate returns, which the definition expressly includes, and so counts only 2 x 4 = 8; C tests each preparer alone, while a firm member counts the returns all members expect to file; D makes a single Form 1041 the trigger, while the trigger is expecting to file more than 10 covered returns.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-efile-mandate -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q94.** Your firm's new office network setup means your software captures no IP address for the individual returns you originate. What will happen to those returns?

A. The IRS accepts them but holds each refund for an identity review
B. They are accepted as long as the ERO's own PIN appears on each client's Form 8879
C. The IRS rejects them, because each must carry the IP address
D. The rule reaches just the returns that claim a refund

### Answer key
**Q94: C** — Correct: each e-filed individual return must carry the public IP address of the computer used, and the IRS rejects individual returns e-filed without it [VERIFY: p1345 (Internet Protocol Information)]. Why not the others: A treats a missing IP address as a processing flag, while the IRS rejects the return; B treats the ERO's signature PIN as a stand-in for required return data; D limits the rule to refund returns, while it covers every individual return.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-ero-duties -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q95.** In early January 2027 your firm, already accepted into IRS e-file, has three clients' complete 2026 returns with signed Forms 8879, but the IRS has not yet opened e-filing for the season. Which statement is correct?

A. Holding them is stockpiling, so you must mail paper returns for the three clients within three days
B. You may send them now, and the IRS will keep them until the season opens
C. Holding them is stockpiling unless each client signs a new Form 8879 on opening day
D. It is not stockpiling, but each client must be told the return cannot go in yet

### Answer key
**Q95: D** — Correct: stockpiling covers gathering returns before acceptance or sitting on a ready return for more than three calendar days, and Publication 1345 excludes waiting for the season's opening day, provided each client learns the return cannot be sent before then [VERIFY: p1345 (Glossary: Stockpiling)]. Why not the others: A treats waiting for the season to open as stockpiling, which the definition excludes; B assumes a return can go in before e-file opens, the very limit the client has to be told about; C invents a re-signing step that the stockpiling rule does not contain.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-ero-duties -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q96.** After it is accepted into IRS e-file, a firm planning a new storefront sign may

A. use "IRS Refund Center" as its doing-business-as name
B. show the Financial Management Service seal next to its IRS e-file logo
C. add the word "Federal" to the IRS e-file logo
D. describe itself as an Authorized IRS e-file Provider

### Answer key
**Q96: D** — Correct: a provider may not use "IRS" in its doing-business-as name, but once accepted it may represent itself as an Authorized IRS e-file Provider, the program's own designation [VERIFY: p3112 (Advertising Standards)]. Why not the others: A puts "IRS" in a doing-business-as name, which the standards bar; B uses a government seal, which provider advertising may not carry; C combines the logo with the word "Federal", which the logo rules forbid.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch13-advertising -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q97.** Two years after your firm was accepted into IRS e-file, one of its Principals is convicted of a crime involving tax fraud. The firm itself has broken no e-file rule. What may the IRS do?

A. Sanction or revoke the firm, because suitability is monitored after acceptance
B. Nothing, since suitability is checked once, when an application is processed
C. Warn the Principal alone, since the firm itself broke no rule
D. Wait until the firm's next renewal application to review it

### Answer key
**Q97: A** — Correct: under continuous suitability the IRS keeps checking accepted providers and may revoke or sanction a firm whose Principal no longer meets the requirements, and it may sanction for any reason it could deny an application, including a criminal conviction [VERIFY: p3112 (Continuous Suitability)] [VERIFY: p3112 (Sanctioning)]. Why not the others: B ignores the continuous suitability checks that run after acceptance; C limits the IRS to a warning, but it may act against the firm when one of its Principals stops meeting the requirements; D assumes an annual renewal, while accepted providers do not reapply each year.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-infractions -->
<!-- TAG: d4 | OUTLINE: 4.5 -->

**Q98.** The IRS sends your firm a letter dated May 3, 2027 imposing a one-year suspension for a Level Two infraction. It is not an immediate sanction, and the firm does not ask for administrative review. On what date does the suspension take effect?

A. May 3, 2027
B. June 2, 2027
C. July 2, 2027
D. May 3, 2028

### Answer key
**Q98: B** — Correct: in most cases a sanction takes effect 30 days after the date of the letter or on the date a review or appeal affirms it, whichever is later, and with no review requested, 30 days after May 3, 2027 is June 2, 2027 [VERIFY: p3112 (Sanctioning)]. Why not the others: A treats the sanction as immediate, which the stem rules out; C uses 60 days, the reply window for an inactive provider asking to be reactivated; D adds the one-year length of the suspension to the letter date, which measures how long it lasts, not when it starts.

<!-- FACT-CHECK: dates: May 3, 2027 + 30 days = June 2, 2027; + 60 = July 2, 2027 (python datetime) | p3112 l.1078-1080 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-infractions -->
<!-- TAG: d4 | OUTLINE: 4.5 -->

**Q99.** For a client's Form 8879, each of the following is permitted **EXCEPT**:

A. the ERO signing its own part of the form with a rubber stamp
B. the taxpayer signing electronically when the software supports it and the ERO verifies identity
C. the taxpayer returning the signed form to the ERO by fax
D. the ERO applying the taxpayer's signature with its own signature software

### Answer key
**Q99: D** — Correct: the stamp, device or software option belongs only to the ERO's own signature, and the taxpayer's signature on Form 8879 must be handwritten or the taxpayer's own electronic signature [VERIFY: p1345 (Electronic Signatures for EROs)]. Why not the others: A is permitted, because an ERO may sign by rubber stamp, mechanical device or software; B is permitted, because an electronic taxpayer signature is allowed with identity verification; C is permitted, because the form may come back by hand, mail, private delivery, fax, email or a website.

<!-- FORMAT: except -->
<!-- ANCHOR: ch13-signatures -->
<!-- TAG: d4 | OUTLINE: 4.6 -->

**Q100.** Your client is working overseas, and his agent signs his e-filed 2026 return under a power of attorney that expressly gives the agent authority to sign it. What paper document must go to the IRS with Form 8453?

A. The client's Forms W-2
B. A copy of the Form 8879 the agent signed
C. The power of attorney giving the agent authority to sign
D. Nothing, because an e-filed return never needs any paper document mailed with it

### Answer key
**Q100: C** — Correct: when an agent signs an e-filed return, the 2026 Form 8453 calls for the agent's signing authority, Form 2848 or another power of attorney granting it expressly, to be mailed with the form [VERIFY: f8453 (2026)]. Why not the others: A sends wage statements, which are not mailed with Form 8453; B sends Form 8879, which the ERO keeps and sends only if the IRS asks; D ignores the short list of documents that still travel on paper with Form 8453.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-form-8453 -->
<!-- TAG: d4 | OUTLINE: 4.6 -->
