<!-- drafting-notes: G7 part for Exam 2, d4 Filing Process, Q85-Q100 (lanes.md section 3). Facts keyed per item: Q85 ch12-software-review (4.1, incomplete, R): software developer must promptly fix reject-causing errors and distribute the fix || Q86 ch12-miscalculations (4.1, direct, A): mechanical assistance only: generally not a preparer for preparer penalties || Q87 ch12-taxpayer-records (4.2, direct, A): records period for a later refund claim: later of 3 years after filing or 2 years after payment || Q88 ch12-preparer-records (4.2, except, R): items an ERO keeps to the end of the calendar year (Form 8879 kept 3 years instead) || Q89 ch12-safeguards-rule (4.2, incomplete, R): Qualified Individual reports in writing at least annually to the board or a senior officer || Q90 ch12-disclosure-limits (4.2, direct, A): a consent with no stated duration lasts one year from signing || Q91 ch13-application-efin (4.3, except, R): corporate Principals = President, Vice-President, Secretary, Treasurer || Q92 ch13-efin-protection (4.3, direct, A): business-structure change needing a new TIN requires a new application || Q93 ch13-efile-mandate (4.3, direct, A): the 10-return expectation is judged before the firm first files that year || Q94 ch13-ero-duties (4.4, direct, A): altered or handwritten W-2 entered as received with the non-standard code || Q95 ch13-advertising (4.4, incomplete, R): faster-refund claims must match IRS publications || Q96 ch13-refunds-products (4.4, direct, A): Form 8888 splits a refund among up to three qualified accounts || Q97 ch13-infractions (4.5, direct, A): warning letter optional before a sanction || Q98 ch13-admin-review (4.5, direct, A): a denial stays in effect during administrative review || Q99 ch13-signatures (4.6, direct, A): new declaration when total tax changes by more than $14 || Q100 ch13-rejects-ip-pin (4.6, incomplete, R): a rejected return is treated as not filed -->

**Q85.** Under Publication 3112, a Software Developer in IRS e-file that learns its program is causing returns to reject must

A. tell its customers to file on paper until its next annual release
B. ask the IRS to waive the rejects for returns made with its program
C. promptly correct the error and distribute the fix so its software makes accurate returns
D. report each affected taxpayer to an IRS Stakeholder Liaison within 24 hours of finding the defect

### Answer key
**Q85: C** — Correct: a Software Developer whose product makes returns reject must fix the defect promptly, get the fix out to its users and keep its software producing accurate returns [VERIFY: p3112 (Software Developer)]. Why not the others: A pushes users to paper instead of fixing the defect, which the developer must do promptly; B shifts the fix to the IRS, while the duty to correct is the developer's; D borrows the data-theft reporting channel and the 24-hour client notice, neither of which fits a software defect.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch12-software-review -->
<!-- TAG: d4 | OUTLINE: 4.1 -->

**Q86.** A client prepared her own return and brings it to your firm to e-file. You key in her figures exactly as written, change nothing and transmit the return. For most return preparer penalties, how are you treated?

A. Generally not as a preparer, since your help was only mechanical, such as typing
B. As the return's preparer, because you transmitted it
C. As a preparer only if the return claims a refund
D. As a preparer, unless she first signs a written statement accepting responsibility for the figures

### Answer key
**Q86: A** — Correct: a provider whose work is confined to keying, copying or similar mechanical help is usually outside most preparer penalties, while one that makes changes beyond non-substantive fixes can be [VERIFY: p1345 (Penalty Information)] [VERIFY: cfr26_301_7701_15 ((f)(1)(viii))]. Why not the others: B treats transmission as preparation, which the mechanical-assistance rule does not do; C invents a refund condition that has nothing to do with who prepared the return; D invents a written release, while the test is whether the work went beyond mechanical help.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-miscalculations -->
<!-- TAG: d4 | OUTLINE: 4.1 -->

**Q87.** Your client filed her 2026 return on its due date, April 15, 2027. She paid the last of the tax shown on it on September 24, 2029, and in 2030 she files a claim for refund for that year. Under the IRS's record-keeping guidance, until what date should she keep the records for that return?

A. April 15, 2030
B. September 24, 2031
C. April 15, 2033
D. April 15, 2034

### Answer key
**Q87: B** — Correct: when a refund claim is filed after the original return, records are kept 3 years from filing or 2 years from payment, whichever is later: 2027 + 3 = 2030 gives April 15, 2030, and 2029 + 2 = 2031 gives September 24, 2031, which comes later [VERIFY: irs_keep_records]. Why not the others: A stops at 3 years after filing and ignores the 2-year period running from the later payment; C applies the 6-year period for income omitted by more than 25 percent; D applies the 7-year period for a worthless securities or bad debt loss.

<!-- FACT-CHECK: dates: April 15, 2027 + 3 yrs = April 15, 2030; September 24, 2029 (Monday) + 2 yrs = September 24, 2031; later = September 24, 2031 (python datetime) | irs_keep_records l.13 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-taxpayer-records -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q88.** Under Publication 1345, an ERO may stop keeping each of the following at the end of the calendar year in which it originated the return **EXCEPT**:

A. the taxpayer's signed Form 8879
B. its copy of Form 8453 and the supporting papers not sent electronically
C. copies of the client's Forms W-2, W-2G and 1099-R
D. the acknowledgment file for each accepted return

### Answer key
**Q88: A** — Correct: Form 8453 copies, wage and pension statements, signed disclosure consents, the electronic return copy and acknowledgment files are kept to the end of the calendar year, but a signed Form 8879 is kept 3 years from the due date or the IRS received date, whichever is later [VERIFY: p1345 (Record Keeping and Documentation Requirements)] [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))]. Why not the others: B is on the end-of-calendar-year list, so it may go after that year; C is on the end-of-calendar-year list, so it may go after that year; D is on the end-of-calendar-year list, so it may go after that year.

<!-- FORMAT: except -->
<!-- ANCHOR: ch12-preparer-records -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q89.** Under the FTC Safeguards Rule, the Qualified Individual who runs a tax firm's information security program must report on it in writing

A. to the IRS each time the firm updates or resubmits its e-file application
B. to the FTC after each staff training session
C. only after a security event involving 500 or more consumers
D. at least once a year, to the board or, if there is none, a senior officer

### Answer key
**Q89: D** — Correct: the person the firm names as its Qualified Individual gives the board, or a senior officer when the firm has no board, a written report on the program on a regular basis and no less than yearly [VERIFY: cfr16_314_4 ((i))]. Why not the others: A sends the report to the IRS, while the rule directs it to the firm's own governing body; B invents an FTC filing, while the only FTC notice is for a notification event; C confuses the regular internal report with the FTC notice for a large notification event.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch12-safeguards-rule -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q90.** On March 3, 2027 a client signs and dates your written consent letting you use her return information to offer her bookkeeping services. The consent states no ending date. When does the consent stop being effective?

A. At the end of 2027
B. One year after she signed it, on March 3, 2028
C. Three years after she signed it, on March 3, 2030
D. It stays effective until she revokes it in writing

### Answer key
**Q90: B** — Correct: a consent silent about its length runs for one year, measured from the taxpayer's signature date, and one year after March 3, 2027 is March 3, 2028 [VERIFY: cfr26_301_7216_3 ((b)(5))]. Why not the others: A ends the consent with the calendar year, a cutoff the regulation does not use; C uses a three-year period that the consent rules do not provide; D treats an undated consent as open-ended, while the regulation supplies a one-year limit.

<!-- FACT-CHECK: dates: March 3, 2027 + 1 year = March 3, 2028 (python datetime) | cfr26_301_7216_3 l.402-407 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch12-disclosure-limits -->
<!-- TAG: d4 | OUTLINE: 4.2 -->

**Q91.** A corporation applying to take part in IRS e-file must list its Principals. Its largest shareholder owns 30 percent of the stock and holds no office. Each of the following is a Principal of the corporation for this purpose **EXCEPT**:

A. the corporation's President
B. the corporation's Vice-President
C. the corporation's Treasurer
D. its 30 percent shareholder

### Answer key
**Q91: D** — Correct: for a corporation the Principals are the President, Vice-President, Secretary and Treasurer, and stock ownership alone does not make a shareholder a Principal (the 5 percent ownership test applies to partners) [VERIFY: p3112 (Principals and Responsible Officials)]. Why not the others: A is a Principal, since the President is one of the four officers Publication 3112 names; B is a Principal, since the Vice-President is one of the four officers Publication 3112 names; C is a Principal, since the Treasurer is one of the four officers Publication 3112 names.

<!-- FORMAT: except -->
<!-- ANCHOR: ch13-application-efin -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q92.** A sole proprietor who has e-filed for years under her own EFIN incorporates her practice in 2027, and the new corporation gets its own EIN. What must she do so the corporation can e-file?

A. Submit a new e-file application for the corporation
B. Update the existing application within 30 days with the new name
C. Nothing, because the EFIN belongs to her personally
D. Move her existing EFIN to the corporation on the application

### Answer key
**Q92: A** — Correct: a provider must submit a new application when its business structure changes so that it needs a new or different taxpayer identification number, as when a sole proprietorship incorporates [VERIFY: p3112 (When to Submit a New Application)]. Why not the others: B treats a change of structure that needs a new TIN as a routine 30-day update; C treats the EFIN as personal property that follows the owner into a new entity; D transfers an EFIN, which a provider may never share or transfer.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-efin-protection -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q93.** Before filing its first return of 2027, a three-preparer firm reasonably expects, based on its client list and past years, that each preparer will file 3 individual income tax returns in 2027. In October, unexpected new clients push its actual filings to 13. Were the firm's preparers specified tax return preparers for 2027?

A. Yes, from its very first return of the year, because actual filings passed 10
B. No, the test uses the expectation formed before its first filing that year
C. Yes, but only for the returns it filed after its count actually passed 10
D. No, because a firm with three preparers is never covered

### Answer key
**Q93: B** — Correct: the expectation is determined for each calendar year from the facts known before the preparer and the firm first file an individual return that year, and the firm expected 3 x 3 = 9, which is not more than 10, so later unexpected filings do not change the result for 2027 [VERIFY: cfr26_301_6011_7 ((d)(2))]. Why not the others: A tests actual filings, while the rule tests the reasonable expectation; C invents a mid-year switch that the regulation does not contain; D makes firm size the test, while the count is what all members expect to file.

<!-- FACT-CHECK: regulation example: preparer B's estimate made before first filing controls even after later unexpected Forms 1041 | cfr26_301_6011_7 l.246-253, l.337-355 -->
<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-efile-mandate -->
<!-- TAG: d4 | OUTLINE: 4.3 -->

**Q94.** A client hands you a Form W-2 on which the wage figure has been corrected by hand and initialed. You still plan to e-file her return. What do you do?

A. Retype a clean W-2 with the corrected figure and enter it as a standard form
B. Refuse to e-file her return in any case
C. Enter it as received, with the non-standard form code
D. Get permission from the IRS e-help Desk before entering it

### Answer key
**Q94: C** — Correct: an altered, handwritten or typed Form W-2 is entered with the non-standard form code, and the provider never changes the form after the taxpayer provides it [VERIFY: p1345 (Be Aware of Non-Standard Information Returns and Documents)]. Why not the others: A alters the form, which a provider never does once the taxpayer hands it over; B bars e-filing, while the rules allow it with the non-standard code; D adds an approval step the rules do not require.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-ero-duties -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q95.** Under the IRS e-file advertising standards, a statement in a provider's ad that e-filing brings a faster refund

A. must be consistent with the language in IRS publications
B. must name a specific number of days
C. may not appear in any provider advertising
D. may be made only by providers that offer refund-related loans

### Answer key
**Q95: A** — Correct: any claim that e-filing produces a faster refund must be consistent with the language in IRS publications [VERIFY: p3112 (Advertising Standards)]. Why not the others: B invents a days requirement that the standards do not contain; C bans a claim the standards allow when it matches IRS publications; D ties the claim to refund loans, which have their own separate disclosure rules.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch13-advertising -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q96.** A client wants her e-filed 2026 refund split among her checking account and two savings accounts, all in her own name. Can the e-filed return do this?

A. No, an e-filed refund can go to just one account
B. Yes, but only if she pays the firm its separate fee for direct deposit service
C. Yes, by using Form 8888, which allows up to three qualified accounts
D. No, unless one account belongs to the preparer's firm

### Answer key
**Q96: C** — Correct: a taxpayer may split a direct-deposited refund among up to three qualified accounts by filing Form 8888 with the return [VERIFY: p1345 (Direct Deposit of Refunds)]. Why not the others: A overlooks Form 8888, which allows a split; B adds a direct deposit charge, which a provider may not impose; D routes the refund to the firm, which a provider may not direct or accept.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-refunds-products -->
<!-- TAG: d4 | OUTLINE: 4.4 -->

**Q97.** The IRS finds that your firm broke an e-file rule and proposes a suspension. The firm never received a warning letter. Did the IRS have to send one first?

A. Yes, a warning letter must come before any sanction
B. Yes, but only for a Level Two infraction
C. No, because warning letters are sent only to applicants, not to accepted providers
D. No, it may warn first, but it may also sanction without a warning

### Answer key
**Q97: D** — Correct: before imposing a stricter sanction the IRS may issue a warning letter describing corrective action, but it may also sanction without one [VERIFY: p3112 (Sanctioning)]. Why not the others: A makes the warning letter mandatory, while Publication 3112 makes it optional; B invents a level-based warning requirement; C limits warning letters to applicants, while they are a tool for accepted providers.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-infractions -->
<!-- TAG: d4 | OUTLINE: 4.5 -->

**Q98.** Your firm's application to take part in IRS e-file is denied, and you send a timely written request for administrative review. While the review is pending, may the firm e-file clients' returns?

A. Yes, a timely request suspends the denial until the review ends
B. Yes, but just for clients it served before the denial
C. No, the denial remains in effect during the administrative review
D. Yes, if it uses another provider's EFIN in the meantime

### Answer key
**Q98: C** — Correct: the denial keeps applying while the review runs, so the firm cannot e-file until the IRS reverses it [VERIFY: p3112 (Administrative Review Process for Denial of Participation in IRS e-file)]. Why not the others: A treats the request as suspending the denial, which stays in force; B invents a carve-out for existing clients; D uses someone else's EFIN, which providers may never share or lend.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-admin-review -->
<!-- TAG: d4 | OUTLINE: 4.5 -->

**Q99.** After your client signed Form 8879, you correct an entry. Her AGI rises by $35, and her total tax rises from $4,812 to $4,835. Must she sign a new declaration?

A. No, because the AGI change is under $50
B. No, because changes the ERO makes do not need a new signature
C. Yes, because any change after signing needs a new declaration
D. Yes, because total tax changed by $23, more than the $14 limit

### Answer key
**Q99: D** — Correct: a new declaration is needed when total income or AGI changes by more than $50 or total tax, withholding, the refund or the amount owed changes by more than $14, and 4,835 - 4,812 = 23, which passes the $14 limit even though the AGI change is within $50 [VERIFY: p1345 (Signing an Electronic Tax Return)]. Why not the others: A tests only AGI, while each limit is checked separately; B invents an ERO exception to the re-signing rule; C ignores that changes within both limits need no new signature.

<!-- FORMAT: direct -->
<!-- ANCHOR: ch13-signatures -->
<!-- TAG: d4 | OUTLINE: 4.6 -->

**Q100.** When the IRS rejects an e-filed return and no corrected return is sent, the rejected return is treated as

A. filed on the date it was first transmitted
B. not filed
C. filed, but subject to a late-filing penalty
D. filed once the ERO has the signed Form 8879

### Answer key
**Q100: B** — Correct: an accepted return is treated as filed, while a rejected return is treated as not filed [VERIFY: p1345 (Acknowledgments of Transmitted Return Data)]. Why not the others: A gives a reject the effect of a filing, which it does not have; C treats the reject as a late filing, while it is no filing at all; D makes the signature form the filing event, while only an accepted return counts.

<!-- FORMAT: incomplete -->
<!-- ANCHOR: ch13-rejects-ip-pin -->
<!-- TAG: d4 | OUTLINE: 4.6 -->
