# Chapter 13: IRS e-File: Providers, EROs, Compliance and Signatures

<!-- drafting-notes: Domain d4, 52 items (4.3 x14 Q1-Q14, 4.4 x14 Q15-Q28, 4.5 x12 Q29-Q40, 4.6 x12 Q41-Q52), PLAN.md sections 3-4. Figure F6 (f06-efile-signature-flow.svg, PLAN.md section 5) was placed 2026-11-25 at the end of the acknowledgments and rejects section (figures/SOURCES.md). Drafted 2026-11-25 per WRITER-BRIEF.md from cached primary sources: Pub 3112 (Rev. 11-2026), Pub 1345 (Rev. 10-2026), Form 8879 (Rev. 12-2026), Form 8453 (2026), Form 8948 (Rev. 9-2018, rules only), IRC 6011(e)(3), Treas. Reg. 301.6011-7, the irs.gov e-file provider, e-Services and IP PIN pages (fetched 2026-11-25). Wording rule (PROGRESS.md 2026-11-25): "accepted into IRS e-file", never a claim of IRS approval for a firm or this book; the program's provider designation is described, not used as a claim. No dollar amount from a GAP row is printed. Ledger: sme/13-irs-e-file.md. -->

Most individual returns now reach the IRS electronically, and the rules for the firms that send them are a full section of the Part 3 outline. This chapter follows a return through the system: the firm applies to take part, the Electronic Return Originator (ERO) takes in the client's information, the taxpayer signs with a PIN, the return is transmitted, and the IRS sends back an acceptance or a reject. Along the way it covers who must e-file, how providers advertise, how the IRS polices the program and how a provider challenges a sanction.

The rules here come from the IRS's e-file publications (Publication 3112 for applying and taking part, Publication 1345 for providers of individual returns) and from the Code and regulations for the preparer e-file requirement. They reflect what the exam tests for tax year 2026. The publications are revised every year, so check the current editions before relying on a detail in practice.

## Who takes part in IRS e-file (4.3) {#ch13-provider-roles}

IRS e-file is the brand name of the IRS's electronic filing program [VERIFY: p3112 (Advertising Standards)]. A firm the IRS accepts into the program is an e-file **provider**. A provider can be a sole proprietorship, a partnership, a corporation or another kind of entity, and it receives an Electronic Filing Identification Number (EFIN) once it passes the application and a suitability check [VERIFY: p3112 (Introduction to IRS e-file)].

A firm picks one or more **provider options** on its application [VERIFY: p3112 (Provider Options)]:

| Provider option | What it does |
|---|---|
| Electronic Return Originator (ERO) | Starts the electronic submission of returns it prepared or collected; the choice for a firm that wants to e-file for clients |
| Intermediate Service Provider | Takes return data from an ERO or a self-filing taxpayer, processes it and passes it to a transmitter |
| Transmitter | Sends the return data straight to the IRS; needs suitable hardware and software and must pass communication testing |
| Software Developer | Writes origination or transmission software to IRS specifications and must pass acceptance or assurance testing |
| Online Provider | Lets taxpayers prepare their own returns with software or a website; a secondary role that must be paired with another option |
| Reporting Agent | A payroll service company that originates or transmits certain returns for clients; needs Form 8655 on file |

The roles are separate from return preparation. A firm can prepare returns without being a provider, and a provider's e-file duties are distinct from its duties as a preparer [VERIFY: p3112 (Introduction to IRS e-file)]. An ERO that collects client information through a website is still an ERO, not an Online Provider [VERIFY: p3112 (Provider Options)].

**Acceptance is not an endorsement.** Being accepted into IRS e-file does not mean the IRS or Treasury endorses the provider's software or the quality of its services [VERIFY: p3112 (Advertising Standards)].

## Applying: e-Services, suitability and the EFIN (4.3) {#ch13-application-efin}

**Where to apply.** The application is online. A person who will act for the firm signs in to **e-Services**, the IRS's suite of web tools for tax professionals, and opens the e-file application under E-file Provider Services [VERIFY: irs_eservices] [VERIFY: p3112 (Access IRS e-file Application)]. Every Principal and Responsible Official must have an e-Services account and enter their information before the application is submitted [VERIFY: p3112 (Complete and Submit Your IRS e-file Application)]. Allow time: processing an application can take the IRS as long as **45 days** [VERIFY: p3112 (Complete and Submit Your IRS e-file Application)] [VERIFY: irs_efile_provider].

**Who goes on the application.** Each **Principal** and each **Responsible Official** is listed [VERIFY: p3112 (Principals and Responsible Officials)]:

- For a sole proprietorship, the owner is the Principal.
- For a partnership, every partner with an interest of **5 percent or more** is a Principal; if no partner reaches 5 percent, the person who can act for the partnership in legal or tax matters is.
- For a corporation, the Principals are its President, Vice-President, Secretary and Treasurer.
- For any other entity, such as an LLC, it is a person who can act for the entity in legal or tax matters.

A large firm with layers of management may list **Key Persons** who substantially take part in the e-file operation in place of Principals who are not involved [VERIFY: p3112 (Principals)]. A **Responsible Official** has authority over the e-file operation at one or more offices, is the IRS's first point of contact and makes sure the firm follows the e-file rules [VERIFY: p3112 (Responsible Officials)].

**Eligibility.** Every Principal and Responsible Official must be a U.S. citizen or a lawful permanent resident, be at least **18** on the application date, and meet any state and local licensing or bonding rules for preparing returns [VERIFY: p3112 (Principals and Responsible Officials)].

**Fingerprints or credentials.** A Principal or Responsible Official is fingerprinted through the IRS's designated vendor unless the person enters current professional credentials as one of the following [VERIFY: p3112 (Principals and Responsible Officials)]:

- an attorney in good standing;
- a CPA with a current license (a licensed public accountant who is not a CPA must be fingerprinted);
- an enrolled agent with a valid enrollment number;
- an officer of a publicly held corporation; or
- a bank officer who has been bonded, and fingerprinted, in the past two years.

**Suitability.** While processing the application, the IRS checks the firm and each Principal and Responsible Official. The check may include a tax compliance check (returns filed, balances paid or under an installment agreement), a look at past e-file noncompliance and a criminal background check [VERIFY: p3112 (Processing the e-file Application)]; the IRS's web page also mentions a credit check [VERIFY: irs_efile_provider]. The IRS may deny an applicant for reasons that include a criminal indictment or conviction, failing to file accurate returns or pay tax, assessed fraud penalties, suspension or disbarment from practice, misrepresentation on the application, unethical return preparation practices, noncompliance with the section 6695(g) due diligence rules, and **stockpiling** returns before acceptance [VERIFY: p3112 (Denial to Participate in IRS e-file)]. A denied applicant is told when it may reapply and that it may reapply sooner if it resolves the suitability issue [VERIFY: p3112 (Denial to Participate in IRS e-file)].

**The EFIN.** After the firm passes, the IRS assigns an EFIN to every provider, plus an Electronic Transmitter Identification Number (ETIN) to transmitters, software developers and online providers [VERIFY: p3112 (Acceptance or Denial of an e-file Application)]. Once accepted, a provider does not reapply each year as long as it keeps e-filing and stays suitable [VERIFY: p3112 (Acceptance or Denial of an e-file Application)].

## Keeping the application current and protecting the EFIN (4.3) {#ch13-efin-protection}

**Updates within 30 days.** A provider must update its application within **30 days** of any change, such as a new address or telephone number, a new or departing Principal or Responsible Official, or a death [VERIFY: p3112 (Keeping Your IRS e-file Application Up to Date)]. If a deceased Principal or Responsible Official is not removed within 30 days of the death, the IRS inactivates the firm's EFIN, and it does the same when its mail comes back undeliverable; every return the firm sends is rejected until the application is fixed and the EFIN is reactivated [VERIFY: p3112 (Keeping Your IRS e-file Application Up to Date)]. Adding or removing a Principal, Responsible Official, Delegated User or contact, or adding a provider option, means resubmitting the application [VERIFY: p3112 (Revision of the IRS e-file Application Requiring Resubmission)].

**A new application instead of an update.** A new application is needed when a firm has never taken part, was denied or suspended before, has sent no e-filed returns this year or last year, or changes its business structure so that it needs a new taxpayer identification number, for example a sole proprietorship that incorporates [VERIFY: p3112 (When to Submit a New Application)] [VERIFY: p3112 (Keeping Your IRS e-file Application Up to Date)].

**One EFIN per originating office.** An ERO needs a separate application and EFIN for each **fixed location** (an office it owns or leases) from which it originates returns. An office that only prepares or gathers returns and sends them to another office for electronic submission does not need its own application [VERIFY: p3112 (Adding New Business Locations)].

**The EFIN is not for sale.** A provider must protect its EFIN and ETIN and never share, rent, lease, sell or transfer them, including when it sells the business. A provider found renting, leasing or buying an EFIN, or letting someone who has not passed suitability use its EFIN, is sanctioned [VERIFY: p3112 (EFINs and ETINs)]. A buyer of an e-file business must file its **own** application and get its own EFIN, submitting the application with proof of the sale, transfer or gift in the window that starts **45 days before** and ends **30 days after** the acquisition date [VERIFY: p3112 (Acquiring an IRS e-file Business by Purchase, Transfer or Gift)]. A provider that sells or closes its e-file business tells the IRS within 30 days [VERIFY: p3112 (Keeping Your IRS e-file Application Up to Date)].

**Working with others.** Providers may do e-file work, such as originating and transmitting, only with other providers in the program. A transmitter should confirm that an ERO it transmits for is in the program and has an active EFIN [VERIFY: p3112 (Checking Other Providers)]. A provider may use a non-participating third party for related tasks such as advertising or collecting data only if that party agrees to follow the e-file rules [VERIFY: p3112 (Using Third Parties for IRS e-file Related Activities)].

**Websites.** A provider registers every website it uses, directly or through a third party, to collect taxpayer information for federal e-filing, giving its EFIN, the web addresses and a Principal's or Responsible Official's name before the site goes live; changes are made within **three business days** [VERIFY: p3112 (Registration of Websites with the IRS)].

## Who must e-file: the preparer requirement and Form 8948 (4.3) {#ch13-efile-mandate}

**The rule.** Under section 6011(e)(3), when a preparer who has **specified tax return preparer** status that year both prepares and files an individual income tax return, the return must go in electronically [VERIFY: usc26_6011 ((e)(3)(A))]. A preparer counts as a specified preparer **unless** its reasonable expectation for the calendar year is to file **10 or fewer** such returns [VERIFY: usc26_6011 ((e)(3)(B))]. "Individual income tax return" here means a return of income tax for an individual, an estate or a trust [VERIFY: usc26_6011 ((e)(3)(C))].

**Firm aggregation.** For a preparer who is a member of a firm, the count is the total that all the firm's members reasonably expect to file. A "member" includes an employee, agent, partner, shareholder or other owner [VERIFY: cfr26_301_6011_7 ((a)(3))]. The expectation is judged for each calendar year from the facts before the firm first files a return that year [VERIFY: cfr26_301_6011_7 ((d)(2))].

**What "filed by the preparer" means.** A return is filed by the preparer if the preparer, or anyone in the preparer's firm, submits it to the IRS, on paper or electronically [VERIFY: cfr26_301_6011_7 ((a)(4)(i))]. Giving the client an addressed envelope or mailing instructions is not filing by the preparer, as long as the client actually mails it [VERIFY: f8948 (When a return is considered filed by a preparer)].

**The taxpayer's choice.** A return is not treated as filed by the preparer if, by the filing date, the preparer has in hand a **statement the taxpayer signed by hand and dated** (either spouse may sign for a joint return) saying the taxpayer chooses paper and will submit the return personally [VERIFY: cfr26_301_6011_7 ((a)(4)(ii))]. The statement stays in the preparer's records; it is not attached to the return or sent to the IRS [VERIFY: f8948 (Specified Tax Return Preparer)].

**Counting.** Returns the clients choose to file on paper this way are left out of the 10-return count, and so are returns covered by an IRS administrative exemption. Returns covered by a hardship waiver still count [VERIFY: cfr26_301_6011_7 ((d)(1))].

**Waivers and exemptions.** The IRS may grant an undue hardship waiver on application [VERIFY: cfr26_301_6011_7 ((c)(1))]; the request is made on Form 8944 [VERIFY: f8948 (Line 2)]. The statute also lets the IRS waive the requirement, on application, for a preparer in an area without internet access other than dial-up or satellite [VERIFY: usc26_6011 ((e)(3)(D))].

**Worked example.** A firm has three preparers who expect to file 4, 3 and 5 individual returns this year. Two of the 5 belong to clients who will sign taxpayer-choice statements and mail paper returns themselves. The countable total is 5 - 2 = 3 for the third preparer, then 4 + 3 = 7 and 7 + 3 = 10. Ten is not more than 10, so no one in the firm is a specified tax return preparer this year. Without the two choice statements, 4 + 3 = 7 and 7 + 5 = 12, and every preparer in the firm would have to e-file. Likewise, a firm of 4 preparers who each expect 3 returns has 4 x 3 = 12, so all four would be covered.

**Form 8948.** A specified tax return preparer who files a covered return on paper attaches **Form 8948**, Preparer Explanation for Not Filing Electronically, and checks one reason [VERIFY: f8948 (Purpose of Form)]:

1. the taxpayer chose to file on paper;
2. the preparer received a hardship waiver;
3. the preparer belongs to a recognized religious group conscientiously opposed to e-filing;
4. the return was rejected and the reject could not be resolved;
5. the preparer's software does not support a form or schedule on the return; or
6. other reasons, such as a foreign preparer without an SSN who cannot enroll, a preparer barred from e-file by an IRS sanction, or another documented technical problem.

Form 8948 is **not** used when the IRS itself cannot accept the return, or an attachment to it, electronically [VERIFY: f8948 (Covered returns that cannot be filed electronically)] [VERIFY: f8948 (Line 5)].

### Practice set: applying, the EFIN and the e-file requirement (Q1-Q14)

**Q1.** A two-partner tax practice wants to start e-filing its clients' returns. How does the firm apply to take part in IRS e-file?

A. Attach Form 8948 to the first paper return the firm files
B. Request an EFIN through each partner's online PTIN account
C. File Form 2848 naming the firm as each client's representative
D. Complete the online e-file application through e-Services

<!-- FORMAT: direct -->

### Answer key
**Q1: D** — Correct: the e-file application sits in e-Services under E-file Provider Services, and the firm's people sign in to complete and submit it [VERIFY: p3112 (Access IRS e-file Application)] [VERIFY: irs_eservices]. Why not the others: A uses the form that explains a paper filing, not an application to e-file; B mixes up the PTIN system with the separate e-file application that issues the EFIN; C confuses a power of attorney for clients with the firm's own application.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-application-efin -->

**Q2.** On its e-file application, a return preparation firm that wants to e-file its clients' returns should select the provider option for

A. Electronic Return Originator
B. Intermediate Service Provider
C. Online Provider
D. Software Developer

<!-- FORMAT: incomplete -->

### Answer key
**Q2: A** — Correct: a business that wants to e-file for clients chooses the Electronic Return Originator (ERO) option [VERIFY: p3112 (Complete and Submit Your IRS e-file Application)] [VERIFY: p3112 (Provider Options)]. Why not the others: B describes a firm that processes data from EROs and forwards it to a transmitter; C is a secondary role for software or websites that let taxpayers prepare their own returns; D is the role for firms that write e-file software to IRS specifications.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-provider-roles -->

**Q3.** A partnership that prepares returns is owned 40 percent, 35 percent, 22 percent and 3 percent by four partners. Whom must it list as Principals on its e-file application?

A. Only the partners who personally prepare returns
B. All four partners, whatever their ownership share
C. The three partners who each own at least 5 percent
D. The managing partner, and no one else

<!-- FORMAT: direct -->

### Answer key
**Q3: C** — Correct: each partner with an interest of 5 percent or more is a Principal of a partnership [VERIFY: p3112 (Principals)]. Why not the others: A makes return preparation, rather than the ownership share, the test; B ignores the 5 percent threshold for partnership Principals; D uses the fallback rule that applies only when no partner owns 5 percent or more.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-application-efin -->

**Q4.** A Principal or Responsible Official can avoid e-file fingerprinting by entering current professional credentials as each of the following **EXCEPT**:

A. an attorney in good standing with a state bar
B. a licensed public accountant who is not a CPA
C. an enrolled agent with a valid enrollment number
D. an officer of a publicly held corporation

<!-- FORMAT: except -->

### Answer key
**Q4: B** — Correct: licensed public accountants must provide fingerprints, while attorneys, CPAs, enrolled agents, officers of publicly held corporations and bonded bank officials may give credentials instead [VERIFY: p3112 (Principals and Responsible Officials)]. Why not the others: A is a listed credential that replaces fingerprinting; C is a listed credential that replaces fingerprinting; D is a listed credential that replaces fingerprinting.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-application-efin -->

**Q5.** The Responsible Official named on your firm's new e-file application has not filed his own federal returns for the last two years. What is the most likely result?

A. The IRS accepts the firm and assesses a preparer penalty instead
B. Nothing, since the suitability check looks at the firm, not its people
C. The IRS accepts the firm but limits its EFIN to state returns
D. The IRS denies the firm, which may reapply sooner once he fixes the issue

<!-- FORMAT: direct -->

### Answer key
**Q5: D** — Correct: the suitability check covers each Responsible Official and may include a tax compliance check, a failure to file can lead to denial, and a denied applicant may reapply sooner once the issue is resolved [VERIFY: p3112 (Processing the e-file Application)] [VERIFY: p3112 (Denial to Participate in IRS e-file)]. Why not the others: A swaps a suitability denial for a preparer penalty that does not apply; B ignores that the check covers every Principal and Responsible Official; C invents a partial acceptance that the program does not offer.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-application-efin -->

**Q6.** A firm planning its first e-file season should allow for the IRS to take up to

A. 15 days
B. 30 days
C. 45 days
D. 60 days

<!-- FORMAT: incomplete -->

### Answer key
**Q6: C** — Correct: processing an e-file application can take the IRS as long as 45 days [VERIFY: p3112 (Complete and Submit Your IRS e-file Application)] [VERIFY: irs_efile_provider]. Why not the others: A understates the processing time the IRS tells applicants to plan for; B uses the deadline for updating an application, not the processing time; D uses the reply period for reactivating an inactive provider.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-application-efin -->

**Q7.** Your firm originates every e-filed return from its main office. It opens a second leased office where staff will only meet clients and gather documents, which are then sent to the main office for electronic submission. Does the second office need its own e-file application?

A. Yes, unless the second office is in the same state as the main office
B. Yes, because every office the firm owns or leases needs its own EFIN
C. No, because no returns will be originated from the second office
D. No, if the second office registers its own website with the IRS

<!-- FORMAT: direct -->

### Answer key
**Q7: C** — Correct: an ERO needs a separate EFIN for each fixed location that originates returns, but a site that only prepares or gathers returns for another office does not [VERIFY: p3112 (Adding New Business Locations)]. Why not the others: A invents a same-state exception the rule does not contain; B applies the per-location rule to an office that does not originate returns; D confuses website registration with the per-location EFIN rule.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efin-protection -->

**Q8.** Your firm is buying an existing e-file practice. Which statement describes your obligation regarding the EFIN?

A. Apply for your own EFIN from 45 days before to 30 days after the purchase
B. Wait until the seller closes its e-file office before filing any application
C. Lease the seller's EFIN for one year while your own application is pending
D. Keep using the seller's EFIN until the end of the current filing season

<!-- FORMAT: direct -->

### Answer key
**Q8: A** — Correct: a buyer must file its own application with proof of the sale during the period that begins 45 days before and ends 30 days after the acquisition date, and may not use the seller's EFIN [VERIFY: p3112 (Acquiring an IRS e-file Business by Purchase, Transfer or Gift)]. Why not the others: B misses the window that opens 45 days before the acquisition date; C describes leasing an EFIN, which leads to sanctions; D ignores that a buyer may never use the previous provider's EFIN.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efin-protection -->

**Q9.** An e-file provider that moves its office to a new address must update its e-file application within

A. 10 days
B. 30 days
C. 45 days
D. 60 days

<!-- FORMAT: incomplete -->

### Answer key
**Q9: B** — Correct: providers must submit updates to their e-file application within 30 days of a change [VERIFY: p3112 (Keeping Your IRS e-file Application Up to Date)]. Why not the others: A shortens the period, and three business days is the separate rule for website changes; C uses the IRS's application processing time; D uses the reactivation reply period for inactive providers.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efin-protection -->

**Q10.** A Principal listed on your firm's e-file application died on January 10, 2027, and on February 20, 2027 the firm still has not removed her. What is the risk?

A. Returns keep processing normally, but the firm owes $65 per return in penalties
B. The IRS can inactivate the EFIN and reject returns until the update is made
C. The firm must file a new application and get a new EFIN from scratch
D. Nothing, since the remaining partners still meet the age requirement

<!-- FORMAT: direct -->

### Answer key
**Q10: B** — Correct: the IRS inactivates EFINs when a deceased Principal or Responsible Official is not removed within 30 days of death, and rejects returns until the application is updated [VERIFY: p3112 (Keeping Your IRS e-file Application Up to Date)]. Why not the others: A attaches a preparer penalty amount to an application update problem; C treats a routine update as a change requiring a new application; D ignores the 30-day removal rule for a deceased Principal.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efin-protection -->

**Q11.** A firm's three preparers expect to file 4, 3 and 5 individual income tax returns this year. Two of the third preparer's 5 clients will sign hand-signed, dated statements choosing to mail paper returns themselves. Is anyone in the firm a specified tax return preparer?

A. No, the firm's countable total is 10
B. Yes, only the preparer who expects 5 returns
C. Yes, all three, because the total is 12
D. No, because no single preparer expects more than 10

<!-- FORMAT: direct -->

### Answer key
**Q11: A** — Correct: returns covered by a taxpayer-choice statement are not counted, so 5 - 2 = 3, 4 + 3 = 7 and 7 + 3 = 10, which is not more than 10 [VERIFY: cfr26_301_6011_7 ((a)(3), (d)(1))] [VERIFY: usc26_6011 ((e)(3)(B))]. Why not the others: B tests one preparer alone instead of aggregating the firm; C counts the two taxpayer-choice returns, which the regulation leaves out (4 + 3 = 7 and 7 + 5 = 12); D skips firm aggregation, which is the test for a preparer in a firm.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efile-mandate -->

**Q12.** A specified tax return preparer attaches Form 8948 to explain a paper filing in each of the following situations **EXCEPT** when

A. the client signed a statement choosing paper
B. the IRS does not accept that form electronically
C. a reject could not be resolved after several attempts
D. the preparer's software lacks a needed schedule

<!-- FORMAT: except -->

### Answer key
**Q12: B** — Correct: when the IRS itself cannot accept a return or attachment electronically, the preparer does not complete Form 8948 [VERIFY: f8948 (Covered returns that cannot be filed electronically)] [VERIFY: f8948 (Line 5)]. Why not the others: A is a listed reason on Form 8948 (taxpayer choice); C is a listed reason on Form 8948; D is a listed reason when the preparer's own software is the problem.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efile-mandate -->

**Q13.** A client tells you she wants to mail her own paper return, and you are a specified tax return preparer. She signs and dates a statement saying she chooses paper and will mail it herself. What do you do with the statement?

A. Keep it in your own records and do not send it to the IRS
B. Mail it to the IRS separately before the paper return is mailed
C. Attach it to Form 8948 and file both with the return
D. Send it with Form 8453 as a supporting paper document

<!-- FORMAT: direct -->

### Answer key
**Q13: A** — Correct: the taxpayer choice statement is kept with the preparer's records and is not attached to the return or sent to the IRS [VERIFY: f8948 (Specified Tax Return Preparer)] [VERIFY: cfr26_301_6011_7 ((a)(4)(ii))]. Why not the others: B sends the IRS a document that stays in the preparer's file; C attaches the statement, which the instructions say to keep instead; D uses the e-file transmittal for a return that is not being e-filed.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efile-mandate -->

**Q14.** A specified tax return preparer who cannot e-file because of undue hardship requests a waiver from the e-file requirement on

A. Form 14157
B. Form 8948
C. Form 8453
D. Form 8944

<!-- FORMAT: incomplete -->

### Answer key
**Q14: D** — Correct: the hardship waiver request is Form 8944, and a preparer who receives a waiver notes it on Form 8948 [VERIFY: f8948 (Line 2)] [VERIFY: cfr26_301_6011_7 ((c)(1))]. Why not the others: A is the complaint form for reporting a preparer's misconduct; B is attached to each paper return to explain it, not used to request the waiver; C is the transmittal for paper attachments to an e-filed return.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch13-efile-mandate -->


## The ERO's job from intake to transmission (4.4) {#ch13-ero-duties}

An **ERO** is the provider that gets a return's electronic submission under way, and it is usually the taxpayer's first contact with IRS e-file [VERIFY: p3112 (Electronic Return Originator)]. It may originate only returns it prepared or collected from a taxpayer or from another provider, and it starts the submission by sending the return to a transmitter, transmitting it directly (with the transmitter role) or handing it to an intermediate service provider [VERIFY: p1345 (Obtaining, Handling and Processing Return Information from Taxpayers)].

**Core duties.** An ERO originates returns promptly, sends the IRS any required paper documents, gives taxpayers copies, keeps records and makes them available to the IRS, accepts returns only from taxpayers and other providers, and reports its e-file income through the firm named on the application [VERIFY: p3112 (The Origination of an Electronic Return)]. It enters the paid preparer's name, address, EIN if any and PTIN in the electronic record [VERIFY: p1345 (Obtaining, Handling and Processing Return Information from Taxpayers)].

**Verifying identity.** To keep stolen identities out of the system, an ERO should ask a taxpayer it does not know for **two forms of identification**, preferably with photos, showing the name and current or recent address, and should look at the Social Security cards and ITIN letters for everyone on the return [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)]. An ERO must not submit a return that is very likely part of identity theft refund fraud [VERIFY: p1345 (Safeguarding IRS e-file From Fraud and Abuse)].

**Wage statements first.** An ERO may not e-file an individual return before it receives the Forms W-2, W-2G and 1099-R. If the taxpayer cannot get a correct form, the ERO may e-file after the taxpayer completes Form 4852, the substitute form, with the nonstandard indicator in the record [VERIFY: p1345 (Submitting the Electronic Return to the IRS)]. An altered, handwritten or typed W-2, W-2G or 1099-R also gets the nonstandard code, and a provider never changes a form after the taxpayer hands it over [VERIFY: p1345 (Be Aware of Non-Standard Information Returns and Documents)].

**Addresses.** Any different address shown on a W-2, a 1099-R, a Schedule C or another form goes into the electronic record as shown. A provider never puts its own address in a field meant for the taxpayer's address, unless the provider **is** the taxpayer or holds a power of attorney for the taxpayer for that return [VERIFY: p1345 (Be Careful with Addresses)].

**No stockpiling.** **Stockpiling** means either collecting returns before the firm is accepted into IRS e-file or, once accepted, letting **more than three calendar days** pass, once the ERO has everything needed to originate a return, before submitting it [VERIFY: p1345 (Submitting the Electronic Return to the IRS)]. Holding current-year returns until the IRS opens e-file for the season is not stockpiling, but the client must be told the return cannot go in before that date [VERIFY: p1345 (Glossary: Stockpiling)].

**Required data.** Each individual return carries the public IP address of the computer used to prepare or originate it, with the date, time and time zone; the IRS rejects returns without the IP address [VERIFY: p1345 (Internet Protocol Information)].

**Fraud and abuse.** Providers must watch for and report fraud and abuse and cooperate with IRS investigations by producing information and documents on request [VERIFY: p3112 (Safeguarding IRS e-file)]. Warning signs include poor answers to questions about filing status, several returns sharing one address, and income and expense schedules that are missing or incomplete [VERIFY: p3112 (Safeguarding IRS e-file)].

**Worked example.** Your firm, already accepted into IRS e-file, has the client's signed Form 8879 and every document it needs on Monday, February 8, 2027. Waiting more than three calendar days is stockpiling, so the latest day to originate is Thursday, February 11, 2027.

<!-- FACT-CHECK: all information in hand Monday, February 8, 2027; three calendar days later is Thursday, February 11, 2027; originating on February 12 would be stockpiling | p1345 (Submitting the Electronic Return to the IRS) "more than three calendar days" -->

## Advertising standards (4.4) {#ch13-advertising}

A provider's advertising is held to Circular 230 §10.30: nothing in its public communications or private solicitations may be false, fraudulent, coercive, misleading or deceptive. Consumer protection laws at every level of government apply too [VERIFY: p3112 (Advertising Standards)].

- **The IRS's name.** A provider may not put "Internal Revenue Service" or "IRS" in its doing-business-as name. After acceptance, it may describe itself with the program's designation for accepted providers [VERIFY: p3112 (Advertising Standards)].
- **Seals.** Advertising may not carry the IRS, Treasury or Financial Management Service seals [VERIFY: p3112 (Advertising Standards)].
- **Faster refunds.** Any claim that e-filing brings a faster refund must match the language of IRS publications [VERIFY: p3112 (Advertising Standards)].
- **Refund-related loans.** An advertisement for a refund anticipation loan (RAL) or a similar refund-based product has to be easy to spot and easy to read, and must make clear that the taxpayer is borrowing against an expected refund or buying a financial product, not receiving the refund itself [VERIFY: p3112 (Advertising Standards)] [VERIFY: p1345 (Advertising Standards)].
- **No e-filing before the W-2.** An ad may not say the provider can e-file before it has the client's W-2, W-2G and 1099-R forms, or that pay stubs will do [VERIFY: p1345 (Advertising Standards)].
- **The IRS e-file logo.** It may be used only to show that the provider offers e-filing. Do not combine it with the eagle symbol the IRS uses, the word "Federal" or anything suggesting a special relationship with the IRS; keep other text at least 1/4 inch away; do not print over it; keep its lettering and spacing unchanged. A one-color version is printed in a single solid color, preferably a set shade of blue [VERIFY: p3112 (Advertising Standards)].
- **Keeping copies.** For radio, television, internet, signs and similar advertising, keep the text or the recording, and for direct mail, email or fax, keep a copy plus a list or description of who received it. Either way, keep it until the end of the calendar year **after** the last use or mailing, and produce it if the IRS asks [VERIFY: p3112 (Advertising Standards)].

If a provider's advertising breaks these rules, the IRS may temporarily inactivate its e-file privileges until the advertising is fixed; repeated violations can lead to sanctions [VERIFY: p3112 (Advertising Standards)]. Every location and website where taxpayer information is gathered must clearly display the provider's doing-business-as name [VERIFY: p3112 (Participating in IRS e-file)].

## Refunds, direct deposit and refund products (4.4) {#ch13-refunds-products}

- A provider has to honor a client's choice of direct deposit to a qualified account in the client's name, and it may **not add a separate charge** for direct deposit [VERIFY: p1345 (Direct Deposit of Refunds)]. A refund can be split among up to three accounts on Form 8888 [VERIFY: p1345 (Direct Deposit of Refunds)].
- A taxpayer should not route a refund to an account that is not in the taxpayer's own name, such as the preparer's account [VERIFY: p1345 (Direct Deposit of Refunds)]. A provider may not direct, or accept, payment of a client's federal tax refund to itself or a related firm, and may be sanctioned for doing so [VERIFY: p1345 (Refund Returns)].
- After the client signs, a provider may not change the direct deposit information in the record [VERIFY: p1345 (Direct Deposit of Refunds)].
- For a refund-related financial product, the provider tells the client that the refund will go to the financial institution rather than come from the IRS, that a RAL is an interest-bearing loan and not a faster refund, and what fees will come out of the refund. It must get the client's written consent under Treas. Reg. §301.7216-3 before disclosing return information to the lender, and the preparer may not be related to the lender [VERIFY: p1345 (Tax Refund-Related Products)].
- Sharing return information among providers to format and transmit a return needs no consent; using it for anything else, such as offering financial products, does [VERIFY: p1345 (Disclosure of Tax Return Information)].

### Practice set: the ERO, advertising and refunds (Q15-Q28)

**Q15.** In IRS e-file, the Electronic Return Originator is the provider that

A. reformats data from EROs for a transmitter
B. writes software to IRS e-file specifications
C. gets the electronic submission of a return under way
D. sends the return data straight to the IRS

<!-- FORMAT: incomplete -->

### Answer key
**Q15: C** — Correct: the ERO starts the electronic submission of returns it prepared or collected and is usually the taxpayer's first contact [VERIFY: p3112 (Electronic Return Originator)]. Why not the others: A describes an intermediate service provider; B describes a software developer; D describes a transmitter.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q16.** A local preparer whose firm is not in IRS e-file offers to send your ERO 200 completed client returns each week for you to submit. Under the e-file rules, how should you respond?

A. Accept, as long as you sign each return as its paid preparer
B. Decline, since an ERO takes returns only from taxpayers or other providers
C. Accept, as long as each of the clients also signs a Form 8879 for you
D. Accept, but transmit the returns under the other preparer's own PTIN number

<!-- FORMAT: direct -->

### Answer key
**Q16: B** — Correct: an ERO accepts returns only from taxpayers and providers, and e-file work is done only with other providers in the program [VERIFY: p3112 (The Origination of an Electronic Return)] [VERIFY: p3112 (Checking Other Providers)]. Why not the others: A adds a signature but still originates returns from a non-participating firm; C fixes the signature step while ignoring where the returns come from; D misuses a PTIN as if it were an e-file identification number.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q17.** Your firm, already accepted into IRS e-file, has a client's signed Form 8879 and every document needed to originate her return on Monday, February 8, 2027. What is the latest date you can originate the return without stockpiling?

A. February 9, 2027
B. February 11, 2027
C. February 12, 2027
D. February 15, 2027

<!-- FORMAT: direct -->
<!-- FACT-CHECK: all information in hand Monday, February 8, 2027; plus three calendar days is Thursday, February 11, 2027 | p1345 (Submitting the Electronic Return to the IRS) -->

### Answer key
**Q17: B** — Correct: holding a return for more than three calendar days after the ERO has all it needs is stockpiling, and 8 + 3 = 11, so Thursday, February 11, 2027 is the last day [VERIFY: p1345 (Submitting the Electronic Return to the IRS)]. Why not the others: A allows only one day when the rule allows three calendar days; C counts three business days rather than three calendar days; D allows a full week, more than twice the permitted wait.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q18.** An ERO's responsibilities include each of the following **EXCEPT**:

A. keeping records and making them available to the IRS
B. submitting any required paper documents to the IRS
C. sending each signed Form 8879 to the IRS
D. giving taxpayers copies of their returns

<!-- FORMAT: except -->

### Answer key
**Q18: C** — Correct: EROs keep Form 8879 and must not send it to the IRS unless asked [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))]. Why not the others: A is one of the ERO's listed duties; B is one of the ERO's listed duties; D is one of the ERO's listed duties.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q19.** It is late February 2027. A client has his final 2026 pay stub, but his employer has not issued his Form W-2, and he wants his return e-filed today. What may you do?

A. E-file today and mail the W-2 to the IRS later with Form 8453
B. E-file today using the year-to-date amounts on the final pay stub
C. File the return on paper with Form 8948 explaining the missing W-2
D. Wait for the W-2, or use Form 4852 if he cannot get one

<!-- FORMAT: direct -->

### Answer key
**Q19: D** — Correct: an ERO may not e-file before receiving Forms W-2, W-2G and 1099-R, but may e-file after the taxpayer completes Form 4852 when a correct form cannot be obtained [VERIFY: p1345 (Submitting the Electronic Return to the IRS)]. Why not the others: A sends a W-2 with Form 8453, which is not one of its attachments; B uses a pay stub, which the rules and advertising standards do not allow; C uses a paper-filing explanation that does not fit a missing wage statement.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q20.** A new walk-in client you have never met asks your ERO to prepare and e-file her return. What does Publication 1345 recommend to guard against identity theft?

A. Ask for two IDs, preferably with photos, showing her name and address
B. Have her sign Form 14039 before you begin preparing the return
C. Accept her verbal confirmation of her SSN, address and date of birth
D. Require her to obtain an IP PIN before you can e-file the return

<!-- FORMAT: direct -->

### Answer key
**Q20: A** — Correct: an ERO should ask a taxpayer it does not know for two forms of identification, photo IDs preferred, that show the name and current or recent address [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)]. Why not the others: B uses the identity theft affidavit for a client who has not reported identity theft; C relies on unverified statements, the gap the identification check is meant to close; D makes an optional IRS program a condition of e-filing.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q21.** An ERO may enter its own address in the electronic return's fields for the taxpayer's address only when the ERO

A. is located in the same ZIP code as the client's home
B. has the client's verbal permission to receive all of her mail
C. is the taxpayer or holds her power of attorney for the return
D. promises to forward all IRS notices within one week

<!-- FORMAT: incomplete -->

### Answer key
**Q21: C** — Correct: a provider never uses its address in taxpayer address fields unless it is the taxpayer or holds a power of attorney for the taxpayer for that return [VERIFY: p1345 (Be Careful with Addresses)]. Why not the others: A makes location the test instead of the ERO's relationship to the return; B treats informal permission as enough when the rule needs a power of attorney; D invents a forwarding exception the rule does not contain.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-ero-duties -->

**Q22.** Which of the following advertising plans for an e-file provider complies with the IRS e-file advertising standards?

A. A new storefront name, Federal IRS Refund Center, for its main office
B. A website banner showing the seal of the Treasury Department beside the e-file logo
C. A radio spot promising listeners that their IRS refunds arrive within 24 hours
D. A flyer saying the firm e-files, with the logo set apart from other text

<!-- FORMAT: direct -->

### Answer key
**Q22: D** — Correct: a provider may use the IRS e-file logo to show it offers e-filing, keeping other text at least 1/4 inch away and adding nothing that implies a special relationship [VERIFY: p3112 (Advertising Standards)]. Why not the others: A puts the IRS's name in a doing-business-as name, which is prohibited; B uses the seal of the Treasury Department, which advertising may not carry; C makes a faster-refund claim that does not match IRS publications.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-advertising -->

**Q23.** A provider's poster reads "Get your refund today!" in large print, and the small print explains that the money is a loan from a bank secured by the expected refund. What is wrong with the poster under the e-file advertising standards?

A. Nothing, because the loan terms appear somewhere on the poster
B. Loans tied to refunds may not be advertised by e-file providers
C. It must also show the e-file logo next to the loan offer
D. It does not make clear the money is a loan, not the refund

<!-- FORMAT: direct -->

### Answer key
**Q23: D** — Correct: advertising for a refund anticipation loan must be easy to identify and readable and must make clear that the client is taking out a loan secured by the expected refund [VERIFY: p3112 (Advertising Standards)] [VERIFY: p1345 (Advertising Standards)]. Why not the others: A accepts fine print, when the loan nature must be clear and easy to read; B bans refund-related loan advertising that the standards permit when clear; C adds a logo requirement the standards do not impose.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-advertising -->

**Q24.** A provider that advertises IRS e-file on the radio must keep a copy of the recorded advertisement until

A. the IRS's next monitoring visit to the office
B. three years after the advertisement first aired
C. the end of the year after its last use
D. the end of the filing season in which it aired

<!-- FORMAT: incomplete -->

### Answer key
**Q24: C** — Correct: a provider keeps the text or recording until the calendar year after the last broadcast or use has ended, and gives it to the IRS on request [VERIFY: p3112 (Advertising Standards)]. Why not the others: A ties retention to a visit instead of the date of last use; B borrows a three-year period from other record rules; D cuts the period short, well before the year after last use.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-advertising -->

**Q25.** When an e-file provider uses the IRS e-file logo, the guidelines permit each of the following **EXCEPT**:

A. printing it in a single solid color
B. using it to show the firm offers e-filing
C. placing the eagle symbol beside the logo
D. keeping all other text a quarter inch away

<!-- FORMAT: except -->

### Answer key
**Q25: C** — Correct: the logo may not be combined with the eagle symbol the IRS uses, the word "Federal" or anything suggesting a special relationship with the IRS [VERIFY: p3112 (Advertising Standards)]. Why not the others: A is allowed, and the guidelines prefer a particular blue for one-color printing; B is the permitted use of the logo; D follows the spacing guideline for the logo.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-advertising -->

**Q26.** To cover added costs, your firm plans to charge e-file clients a $15 fee for choosing direct deposit of their refunds. Is that permitted?

A. Yes, if the fee is deducted from the refund by the bank
B. No, a separate fee for direct deposit is not allowed
C. Yes, if the fee is disclosed before the client signs Form 8879
D. No, unless the client splits the refund among accounts

<!-- FORMAT: direct -->

### Answer key
**Q26: B** — Correct: Publication 1345 bars providers from charging any separate fee for direct deposit [VERIFY: p1345 (Direct Deposit of Refunds)]. Why not the others: A changes how the fee is collected without changing the prohibition; C treats disclosure as curing a fee that is not allowed at all; D invents an exception for refunds split on Form 8888.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-refunds-products -->

**Q27.** A client asks you to have her refund deposited into your firm's bank account so you can deduct your fee and send her the rest. What should you do?

A. Agree, if you send her the balance within three business days
B. Agree, if she signs a written authorization for the arrangement
C. Refuse, and deposit the refund to an account in her name
D. Agree, but only for the part of the refund equal to your fee

<!-- FORMAT: direct -->

### Answer key
**Q27: C** — Correct: a provider may not direct or accept payment of a client's refund to itself, and a refund should not go to an account outside the taxpayer's name, such as the preparer's [VERIFY: p1345 (Refund Returns)] [VERIFY: p1345 (Direct Deposit of Refunds)]. Why not the others: A focuses on prompt payment while still routing the refund to the provider; B treats client consent as making a prohibited arrangement acceptable; D splits the refund so part of it still goes to the provider.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-refunds-products -->

**Q28.** Before your firm sends a client's return information to a bank so she can get a refund-related financial product, what must you obtain?

A. Her written consent under the section 7216 rules
B. Nothing beyond her signed Form 8879 for the return
C. Nothing, since providers may share data with each other
D. A Form 8821 naming the bank as her appointed designee

<!-- FORMAT: direct -->

### Answer key
**Q28: A** — Correct: the provider must secure the taxpayer's written consent under Treas. Reg. §301.7216-3 before disclosing return information to the lender [VERIFY: p1345 (Tax Refund-Related Products)] [VERIFY: p1345 (Disclosure of Tax Return Information)]. Why not the others: B relies on the e-file signature, which does not consent to disclosure to a lender; C stretches the provider-to-provider rule, which covers only formatting and transmitting; D uses a tax information authorization, which controls IRS disclosures, not the preparer's.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch13-refunds-products -->


## Monitoring, sanctions and levels of infractions (4.5) {#ch13-infractions}

**Staying in the program.** A provider keeps its place by following every e-file rule, whether it appears in the governing revenue procedure, a publication or a notice [VERIFY: p3112 (Participating in IRS e-file)]. Under **continuous suitability**, the IRS keeps checking providers after acceptance and may revoke or sanction a firm or person that no longer meets the requirements [VERIFY: p3112 (Continuous Suitability)].

**Inactive providers.** A provider that sends no e-filed returns in the current processing year or the one before it may receive an IRS notice that it is being removed. It is reactivated if it replies within **60 days** asking for reactivation; otherwise it must reapply [VERIFY: p3112 (Acceptance or Denial of an e-file Application)].

**Monitoring visits.** The IRS reviews its own records and visits provider offices. It may look at the quality of submissions (rejects and other defects), check that signature requirements were met, scrutinize advertising, review records, observe office and security procedures, and check the tax compliance of the firm and its Principals and Responsible Officials [VERIFY: p3112 (IRS e-file Monitoring Visitations)].

**Sanctions.** The IRS may warn or sanction a provider, its Principals and its Responsible Officials for breaking any e-file rule, and for any reason it could deny an application. Those denial grounds, listed earlier in this chapter, include criminal convictions, unfiled returns or unpaid tax, fraud penalties, suspension from practice, misrepresentation, unethical preparation practices, section 6695(g) noncompliance and stockpiling [VERIFY: p3112 (Denial to Participate in IRS e-file)]. The IRS may send a warning letter describing the corrective action first, but it does not have to [VERIFY: p3112 (Sanctioning)]. Depending on how serious the infraction is, the sanction is a **reprimand in writing**, a **suspension** or an **expulsion** [VERIFY: p3112 (Sanctioning)]:

| Level | What it is | Possible result |
|---|---|---|
| Level One | Little or no adverse impact on e-filed returns or on IRS e-file | Written reprimand or other sanction |
| Level Two | An adverse impact; includes a Level One infraction that continues after the IRS points it out | Suspension for one or two years |
| Level Three | A significant adverse impact; includes a Level Two infraction that continues after notice, and conduct such as identity theft, fraud or crimes | Suspension for two years, or immediate suspension or expulsion; the IRS may act before administrative review |

[VERIFY: p3112 (Levels of Infractions)]

A suspended provider usually cannot take part for one or two years from the sanction's effective date, though it may reapply once suitability issues are resolved, and people whose firms were expelled can be considered again after **five years** [VERIFY: p3112 (Sanctioning)]. A sanction usually takes effect on the later of 30 days after the sanction letter's date or the date it is upheld by the reviewing office or by Appeals; in some cases the IRS suspends or expels immediately [VERIFY: p3112 (Sanctioning)]. A suspension or expulsion of a firm, Principal or Responsible Official can carry over to every other e-file application on which the same people appear [VERIFY: p3112 (Sanctioning)], and the IRS may publish the names of suspended, expelled or revoked providers [VERIFY: p3112 (Sanctioning)].

**Revocation by court order.** If a federal court order bars a firm or person from filing returns, or some other federal or state legal action keeps them out of e-file, the IRS may revoke participation, and there is no administrative review. They may reapply once the injunction or legal action expires or is reversed [VERIFY: p3112 (Revocation)].

## Administrative review and appeal (4.5) {#ch13-admin-review}

A denied applicant or a sanctioned provider, and its Principals and Responsible Officials, can challenge the decision in up to two steps [VERIFY: p3112 (Administrative Review Process Overview)]:

1. **Administrative review.** Send a written request to the office that issued the denial or sanction, explaining with supporting documents why the decision should be reversed.
2. **Appeal.** If that office upholds the denial or sanction, send a written, signed appeal to the **IRS Independent Office of Appeals**.

Each step must be taken within **30 calendar days** of the date of the denial or sanction letter, and missing the deadline ends the right to review or appeal [VERIFY: p3112 (Administrative Review Process Overview)]. During review, a denial and an immediate sanction stay in effect [VERIFY: p3112 (Administrative Review Process for Denial of Participation in IRS e-file)] [VERIFY: p3112 (The Administrative Review Process for Sanctioning)].

**What can be appealed.** Suspensions and expulsions, whether proposed, recommended or immediate, can be reviewed and appealed. A **written reprimand** can get an administrative review but cannot be appealed, because it carries no immediate consequence [VERIFY: p3112 (The Administrative Review Process for Sanctioning)]. A denial based on a court injunction or a legal bar cannot be appealed at all [VERIFY: p3112 (Denial to Participate in IRS e-file)].

**After expulsion.** An expelled individual may ask to be reconsidered after a five-year wait, counted from the expulsion or from the end of rehabilitation such as a prison term, parole, probation or restitution, and must explain why reapplying should be allowed [VERIFY: p3112 (Reconsideration after Expulsion)].

**Worked example.** A sanction letter proposing a two-year suspension is dated Tuesday, March 2, 2027. Thirty calendar days later is Thursday, April 1, 2027, the last day for the firm's written request for administrative review.

<!-- FACT-CHECK: letter dated Tuesday, March 2, 2027; 30 calendar days later is Thursday, April 1, 2027 | p3112 (Administrative Review Process Overview), 30 calendar days from the letter date -->

### Practice set: monitoring, sanctions and appeals (Q29-Q40)

**Q29.** A Level One infraction, which does little or no harm to the quality of e-filed returns or to IRS e-file, may result in

A. a one-year suspension
B. immediate expulsion
C. a two-year suspension
D. a written reprimand

<!-- FORMAT: incomplete -->

### Answer key
**Q29: D** — Correct: a Level One infraction can bring a written reprimand, or another sanction, from the IRS [VERIFY: p3112 (Levels of Infractions)]. Why not the others: A is a possible result of a Level Two infraction; B is reserved for the most serious Level Three cases; C fits Level Two or Level Three infractions.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q30.** The IRS sends your firm a letter about a Level One infraction, and the firm keeps repeating the same violation afterward. How may the IRS treat the continued violation?

A. As a Level Two infraction, with a possible one- or two-year suspension
B. As a criminal referral with no effect on e-file participation
C. As a brand-new Level One infraction calling for another written reprimand
D. As a Level Three infraction requiring immediate expulsion

<!-- FORMAT: direct -->

### Answer key
**Q30: A** — Correct: a Level One infraction that goes on after the IRS has raised it becomes Level Two, and may bring a suspension of one or two years [VERIFY: p3112 (Levels of Infractions)]. Why not the others: B removes the e-file sanction that the level system provides; C ignores the escalation rule for repeated infractions; D skips Level Two, which is where a continued Level One infraction goes.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q31.** The IRS finds that a provider filed returns using stolen identities. Which sanction approach does Publication 3112 describe for this kind of Level Three infraction?

A. Immediate suspension or expulsion, even before administrative review
B. A one-year suspension that takes effect after any appeal is finished
C. A written reprimand, followed by a suspension if the conduct continues
D. Loss of the EFIN with no other e-file consequence for the people involved

<!-- FORMAT: direct -->

### Answer key
**Q31: A** — Correct: Level Three conduct such as identity theft or fraud may lead to immediate suspension or expulsion, and the IRS reserves the right to act before administrative review [VERIFY: p3112 (Levels of Infractions)]. Why not the others: B understates the sanction and delays it despite the IRS's right to act first; C treats identity theft as a Level One infraction; D ignores that sanctions reach Principals, Responsible Officials and their other applications.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q32.** An individual who cannot take part in IRS e-file because his firm was expelled may be eligible for reconsideration after a waiting period of

A. 2 years
B. 5 years
C. 6 years
D. 10 years

<!-- FORMAT: incomplete -->

### Answer key
**Q32: B** — Correct: a person barred because he or his firm was expelled may ask for reconsideration once five years have passed [VERIFY: p3112 (Reconsideration after Expulsion)] [VERIFY: p3112 (Sanctioning)]. Why not the others: A uses the longer suspension period, not the post-expulsion wait; C borrows the 6-year record period for a large income omission; D doubles the waiting period stated in the publication.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q33.** Your firm receives an IRS letter dated Tuesday, March 9, 2027 proposing a two-year suspension from IRS e-file. By what date must the firm request an administrative review?

A. March 23, 2027
B. April 8, 2027
C. April 20, 2027
D. May 8, 2027

<!-- FORMAT: direct -->
<!-- FACT-CHECK: letter dated Tuesday, March 9, 2027 plus 30 calendar days is Thursday, April 8, 2027; 30 business days would be April 20, 2027 | p3112 (Administrative Review Process Overview) -->

### Answer key
**Q33: B** — Correct: a review must be requested within 30 calendar days of the letter's date, and 30 days after March 9, 2027 is Thursday, April 8, 2027 [VERIFY: p3112 (Administrative Review Process Overview)]. Why not the others: A allows only 14 days instead of 30 calendar days; C counts 30 business days instead of calendar days; D allows 60 days, double the permitted time.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-admin-review -->

**Q34.** After your firm's written request, the office that proposed your suspension upholds it. Where may the firm turn next?

A. The United States Tax Court, by filing a petition within 90 days
B. The Taxpayer Advocate Service, by filing Form 911
C. The Office of Professional Responsibility, by letter
D. The Independent Office of Appeals, in writing within 30 days

<!-- FORMAT: direct -->

### Answer key
**Q34: D** — Correct: if the reviewing office upholds a denial or sanction, the second step is a written, signed appeal to the IRS Independent Office of Appeals within 30 calendar days [VERIFY: p3112 (Administrative Review Process Overview)] [VERIFY: p3112 (The Administrative Review Process for Sanctioning)]. Why not the others: A borrows the deficiency petition rule, which does not govern e-file sanctions; B uses the TAS assistance request instead of the appeal step; C sends an e-file sanction to the office that handles Circular 230 discipline.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-admin-review -->

**Q35.** A provider may appeal each of the following to the IRS Independent Office of Appeals **EXCEPT**:

A. a proposed suspension
B. a written reprimand
C. a recommended suspension
D. an immediate expulsion

<!-- FORMAT: except -->

### Answer key
**Q35: B** — Correct: a written reprimand can get an administrative review but cannot be appealed because it carries no immediate consequence [VERIFY: p3112 (The Administrative Review Process for Sanctioning)]. Why not the others: A is a sanction for which review and appeal are available; C is a sanction for which review and appeal are available; D may be reviewed and appealed, though it stays in effect meanwhile.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-admin-review -->

**Q36.** A federal court enjoins a firm's owner from preparing or filing returns, and the IRS revokes the firm's participation in IRS e-file. What review is available?

A. Reconsideration by the IRS after a five-year waiting period
B. A collection due process hearing requested on Form 12153
C. Administrative review, followed by an appeal to the Independent Office of Appeals
D. None, though the firm may reapply if the injunction expires or is reversed

<!-- FORMAT: direct -->

### Answer key
**Q36: D** — Correct: there is no administrative review of a revocation based on a federal court injunction, but the provider may reapply after the injunction expires or is reversed [VERIFY: p3112 (Revocation)]. Why not the others: A applies the post-expulsion waiting rule to a revocation; B uses a collection appeal that has nothing to do with e-file participation; C applies the ordinary sanction appeal path to a court-ordered revocation.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q37.** A provider that filed no e-file returns in either the current or the prior processing year gets an IRS notice that it is being removed from IRS e-file. To stay in the program without a new application, the provider should

A. resume e-filing next season, since the notice expires
B. ask the Independent Office of Appeals to review the notice
C. file a revised application adding a new provider option
D. reply within sixty days and ask to be reactivated

<!-- FORMAT: incomplete -->

### Answer key
**Q37: D** — Correct: the IRS may reactivate a provider that replies within sixty days asking for reactivation; otherwise the provider must reapply [VERIFY: p3112 (Acceptance or Denial of an e-file Application)]. Why not the others: A ignores that without a timely reply the provider must reapply; B treats a removal for inactivity as a sanction that goes to Appeals; C uses an application revision, which does not answer a removal notice.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q38.** During an IRS e-file monitoring visit to your office, which of the following may the IRS check?

A. Whether signed Forms 8879 are on file for the returns you sent
B. Whether your fees are lower than other firms in the area
C. Whether your practice earned a profit in the prior year
D. Whether your clients' bank balances match their refunds

<!-- FORMAT: direct -->

### Answer key
**Q38: A** — Correct: monitoring may include checking adherence to signature requirements, reviewing records, scrutinizing advertising and observing security procedures [VERIFY: p3112 (IRS e-file Monitoring Visitations)]. Why not the others: B turns monitoring into price regulation, which it does not cover; C looks at profitability, which is not an e-file compliance item; D reaches into client finances instead of the provider's compliance.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q39.** A Principal of Firm A is expelled from IRS e-file. She is also listed as a Responsible Official on Firm B's separate e-file application. What may happen to Firm B?

A. Nothing, because each firm's application is judged entirely on its own
B. It may keep her listed, but must pay a $665 penalty for each return
C. It must transfer her EFIN to Firm A before the expulsion takes effect
D. It may receive the same sanction because the same person is involved

<!-- FORMAT: direct -->

### Answer key
**Q39: D** — Correct: when a Principal or Responsible Official is suspended or expelled, other e-file applications involving the same individuals may get the same sanction [VERIFY: p3112 (Sanctioning)]. Why not the others: A ignores the rule extending sanctions to other applications with the same people; B attaches a preparer penalty amount to an e-file sanction question; C describes an EFIN transfer, which is never allowed.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->

**Q40.** The IRS may deny an e-file application, or sanction a provider, for each of the following reasons **EXCEPT**:

A. a client's return was picked for audit
B. a Principal's assessment of civil fraud penalties
C. stockpiling returns before acceptance into e-file
D. failing the section 6695(g) due diligence rules

<!-- FORMAT: except -->

### Answer key
**Q40: A** — Correct: an IRS examination of a client's return is not among the listed grounds, which include convictions, failure to file or pay, fraud penalties, suspension from practice and stockpiling [VERIFY: p3112 (Denial to Participate in IRS e-file)] [VERIFY: p3112 (Sanctioning)]. Why not the others: B is a listed ground for denial and sanction; C is a listed ground for denial and sanction; D is a listed ground for denial and sanction.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch13-infractions -->


## Signing an e-filed return: PINs and Form 8879 (4.6) {#ch13-signatures}

An e-filed individual return is signed electronically with a five-digit **personal identification number (PIN)**, just as a paper return is signed in ink by the taxpayer and any paid preparer [VERIFY: p1345 (Signing an Electronic Tax Return)]. Before the return is transmitted, the taxpayer signs a declaration, under penalties of perjury, stating that the return is accurate and complete, and consents to the IRS telling the providers whether the return was accepted or rejected, why processing is delayed and when the refund was issued [VERIFY: p1345 (Signing an Electronic Tax Return)].

**Two PIN methods** [VERIFY: p1345 (Electronic Signature Methods)]:

- **Self-Select PIN.** The IRS authenticates the taxpayer with the prior-year adjusted gross income or prior-year PIN. It can be fully paperless if the taxpayer keys in the PIN after reviewing the return. A primary taxpayer under age 16 who has never filed, and a secondary taxpayer under 16 who did not file for the prior year, cannot use it.
- **Practitioner PIN.** No prior-year AGI or PIN is needed, but the taxpayer **always** signs a completed signature authorization form, even when keying in the PIN personally.

**Form 8879.** Whenever the ERO enters the taxpayer's PIN, under either method, the taxpayer must sign Form 8879, IRS e-file Signature Authorization, before the ERO originates the return. The ERO may type the PIN into the record first, but the signed and dated form must be in hand before submission [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))]. The taxpayer signs after reviewing the return and checking that the amounts on Form 8879 match it, and may return the form by hand, mail, private delivery service, fax, email or a website [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))]. On a joint return, one spouse may let the ERO enter a PIN while the other enters his or her own, but nobody may enter the PIN of a spouse who is not there [VERIFY: f8879 (Important Notes for EROs)].

**The ERO's own signature.** The ERO also signs with a PIN and should use the same PIN for the whole tax year; by entering it, the ERO attests to the ERO declaration [VERIFY: p1345 (Electronic Signatures for EROs)]. On Form 8879's Practitioner PIN section, the ERO enters its six-digit EFIN followed by its five-digit PIN [VERIFY: f8879 (Part III)]. EROs may sign Form 8879 by rubber stamp, mechanical device or software, but the taxpayer's signature must still be handwritten or electronic [VERIFY: p1345 (Electronic Signatures for EROs)].

**Electronic signatures on Form 8879.** If the software supports it, the taxpayer may sign Form 8879 electronically, and the ERO must verify identity. For an in-person signing, the ERO inspects a valid government photo ID unless it has a multi-year relationship with the client; for a remote signing, identity is checked against records. If a taxpayer misses the knowledge-based identity questions on three tries, the ERO must get a handwritten signature [VERIFY: p1345 (Electronic Signature Via In-Person Transaction)] [VERIFY: p1345 (Identity Verification Failure)].

**Keeping Form 8879.** The ERO keeps Form 8879 for **3 years** from the return's due date or the date the IRS received the return, whichever is later, and does not send it to the IRS unless asked [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))] [VERIFY: f8879 (Important Notes for EROs)]. The 20-digit Submission ID is linked to the form, either written on it or through the acknowledgment kept with it [VERIFY: p1345 (Record Keeping and Documentation Requirements)].

**Changes after signing.** The taxpayer must sign a new declaration if the return changes after signing and the amounts differ by more than **$50** in total income or AGI, or by more than **$14** in total tax, federal income tax withheld, the refund or the amount owed [VERIFY: p1345 (Signing an Electronic Tax Return)].

**Worked example.** Your client signed Form 8879 showing AGI of $72,480 and a refund of $1,196. You then find a $40 interest statement she forgot. The corrected AGI is 72,480 + 40 = 72,520, a change of 72,520 - 72,480 = 40, and the refund drops to $1,187, a change of 1,196 - 1,187 = 9. Neither change passes its limit ($50 and $14), so no new signature is needed, though the client should get a corrected copy of Form 8879 [VERIFY: f8879 (Important Notes for EROs)].

**Worked example.** A 2026 return due April 15, 2027 is filed on extension, and the IRS receives it on October 4, 2027. The later of the two dates is October 4, 2027, so the ERO keeps the signed Form 8879 until October 4, 2030.

<!-- FACT-CHECK: due April 15, 2027; IRS received October 4, 2027 (later); three years later is October 4, 2030 | p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879)), three years from the later of due date or received date -->

## Form 8453 and paper attachments (4.6) {#ch13-form-8453}

An e-filed return contains everything a paper return would. A form with an electronic format is sent electronically, and some documents can be attached as PDF files [VERIFY: p1345 (Submission of Paper Documents to the IRS)]. The few paper documents that must still go to the IRS travel with **Form 8453**, the transmittal form for an e-filed individual return [VERIFY: f8453 (Purpose of Form)]. The 2026 form lists, among others [VERIFY: f8453 (2026)]:

- Form 1098-C (or an equivalent written acknowledgment) for donated vehicles, boats and airplanes;
- Form 2848, or another power of attorney that specifically lets the agent sign the return, when an agent signs the e-filed return;
- Form 3115, Form 5713, Form 8283 (when a statement or qualified appraisal is required), Form 8332 (or the allowed pages of an older divorce decree) and Form 8858; and
- Form 8949, or a statement with the same information, when the taxpayer chooses not to report the transactions electronically.

Forms W-2, W-2G and 1099-R are **not** mailed with Form 8453, and the form itself is not signed [VERIFY: f8453 (Purpose of Form)] [VERIFY: f8453 (2026)]. If a required document is not on the form's list, the return cannot be e-filed [VERIFY: f8453 (Purpose of Form)]. An ERO mails Form 8453 within **3 business days** after receiving the acknowledgment that the IRS accepted the return [VERIFY: f8453 (When and Where To File)].

## Acknowledgments, rejects and the IP PIN (4.6) {#ch13-rejects-ip-pin}

**Acknowledgments.** The IRS acknowledges every transmission. An accepted return is treated as filed once it is signed electronically (or the paper signature arrives); a rejected return is treated as **not filed**, and the acknowledgment uses business rules and element names to show what went wrong [VERIFY: p1345 (Acknowledgments of Transmitted Return Data)]. The ERO should check acknowledgments regularly and follow up [VERIFY: p1345 (Acknowledgments of Transmitted Return Data)]. On request, the ERO must give the client the date the IRS accepted the return [VERIFY: p1345 (Acknowledgments of Transmitted Return Data)].

**Fixing a reject.** A rejected return can be corrected and sent again without new signatures if the changes stay within the same $50 and $14 limits; the ERO gives the taxpayer copies of the new data [VERIFY: p1345 (Acknowledgments of Transmitted Return Data)].

**Telling the client.** If the ERO cannot fix the reject itself, it must take reasonable steps to tell the taxpayer within **24 hours** that the return has not been filed, giving the business rule and an explanation [VERIFY: p1345 (Resubmission of Rejected Tax Returns)].

**Timely resubmission.** A return first transmitted on or before its due date and then rejected is still timely if the corrected electronic return goes back in no later than **five calendar days after the due date** [VERIFY: p1345 (Resubmission of Rejected Tax Returns)]. If the taxpayer chooses paper instead, or the IRS cannot accept the return electronically, the paper return is timely if it is filed by whichever comes **later**: the due date, or **10 calendar days** after the IRS's notice of the reject, with an explanation of why it is late [VERIFY: p1345 (Resubmission of Rejected Tax Returns)].

**Worked example.** A 2026 return transmitted on April 14, 2027 rejects. Corrected electronically, it is timely if resubmitted by April 15 + 5 = April 20, 2027. If the IRS's reject notice is dated April 16, 2027 and the client decides to file on paper, the deadline is the later of April 15, 2027 or April 16 + 10 = April 26, 2027, which is April 26, 2027.

<!-- FACT-CHECK: due Thursday, April 15, 2027; fifth calendar day after is Tuesday, April 20, 2027; reject notice Friday, April 16, 2027 plus 10 calendar days is Monday, April 26, 2027 | p1345 (Resubmission of Rejected Tax Returns) -->

**Common rejects.** Wrong or duplicated identifying numbers, names that do not match the SSN (Chapter 12), a missing IP address, and a missing or wrong Identity Protection PIN.

**The Identity Protection PIN (IP PIN).** The IP PIN is a **six-digit** code shared only between the taxpayer and the IRS; it stops an identity thief from filing under the taxpayer's SSN or ITIN. Anyone with an SSN or ITIN who can verify identity may get one, including for dependents [VERIFY: irs_ip_pin]. Key rules [VERIFY: irs_ip_pin]:

- An IP PIN is good for **one calendar year**, and a new one is issued each year.
- The IP PIN in effect must be used on **every** federal return filed during that year, including prior-year returns; it goes on Form 1040 and on Forms 1040-SR, 1040-NR, 1040-SS and 1040-PR.
- A missing or wrong IP PIN makes an e-filed return reject (a paper return is delayed while the IRS verifies it).
- A taxpayer who lost the IP PIN retrieves it through the IRS online account or app or asks to have it reissued; Form 15227 is not used to replace a lost one.
- The IRS never asks for an IP PIN by phone, email or text; such requests are scams. The taxpayer shares it only with the tax professional, and only when ready to sign and file.

The IRS's IP PIN page notes that the online IP PIN system is offline for maintenance from November 16, 2026 until mid-January 2027 [VERIFY: irs_ip_pin]; check the page for the current status before advising a client.

Figure F6 follows an e-filed return from the client's signature to an accepted or rejected acknowledgment, and through the steps for a reject.

![Figure F6. The e-file signature and acknowledgment flow: Form 8879 and the ERO's PIN, acceptance and Form 8453, and for a reject the correction, the 24-hour client notice and the resubmission deadlines; a missing or wrong IP PIN causes a reject.](../figures/src/f06-efile-signature-flow.svg "Figure F6"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: signatures, Form 8453, rejects and the IP PIN (Q41-Q52)

**Q41.** Your client lost last year's return and cannot find her prior-year AGI or PIN, and she wants to e-file today. Which signing approach fits?

A. Her five-digit IP PIN used in place of a signature PIN
B. A paper Form 8453 signed by her in place of a PIN
C. Practitioner PIN method, with her signed Form 8879
D. The Self-Select PIN method, with no form to sign

<!-- FORMAT: direct -->

### Answer key
**Q41: C** — Correct: with the Practitioner PIN method no prior-year AGI or PIN is needed, but the taxpayer must always sign Form 8879 [VERIFY: p1345 (Electronic Signature Methods)]. Why not the others: A confuses the six-digit IP PIN with the signature PIN; B uses Form 8453, which is a transmittal and is not signed; D requires the prior-year AGI or PIN she does not have.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-signatures -->

**Q42.** A client using the Self-Select PIN method asks you, as the ERO, to type her chosen PIN into the return for her. What is required?

A. She must sign Form 8879 before you originate the return
B. She must mail a signed Form 8453 within 3 business days
C. Nothing more, because the Self-Select method is paperless
D. You must switch her to the Practitioner PIN method

<!-- FORMAT: direct -->

### Answer key
**Q42: A** — Correct: whenever the ERO enters the taxpayer's PIN, under either method, the taxpayer must sign Form 8879 before the return is originated [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))]. Why not the others: B mixes up the signature form with the paper-attachment transmittal; C applies the paperless option, which works only when the taxpayer keys in the PIN; D forces a method change the rules do not require.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-signatures -->

**Q43.** In Part III of Form 8879, used for the Practitioner PIN method, the ERO's signature entry is

A. its six-digit EFIN and then its five-digit PIN
B. the client's six-digit IP PIN and the tax year
C. its EIN followed by a new PIN for each return
D. its own PTIN followed by the client's five-digit PIN

<!-- FORMAT: incomplete -->

### Answer key
**Q43: A** — Correct: the ERO enters its six-digit EFIN followed by its five-digit self-selected PIN [VERIFY: f8879 (Part III)]. Why not the others: B confuses the client's IP PIN with the ERO's signature; C uses the EIN and a new PIN, when the ERO should keep one PIN for the year; D uses the preparer's PTIN and the client's PIN instead of the ERO's EFIN and PIN.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-signatures -->

**Q44.** A client's 2026 return was due April 15, 2027. It was filed on extension, and the IRS received it on October 4, 2027. Until what date must the ERO keep the signed Form 8879?

A. December 31, 2027
B. April 15, 2030
C. October 4, 2030
D. October 15, 2030

<!-- FORMAT: direct -->
<!-- FACT-CHECK: due April 15, 2027; IRS received October 4, 2027 (later date); three years later is October 4, 2030 | p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879)); f8879 (Important Notes for EROs) -->

### Answer key
**Q44: C** — Correct: Form 8879 is kept 3 years from whichever is later, the due date or the date the IRS received the return, and three years after October 4, 2027 is October 4, 2030 [VERIFY: p1345 (IRS e-file Signature Authorization (Forms 8878 and 8879))] [VERIFY: f8879 (Important Notes for EROs)]. Why not the others: A uses the end-of-year rule for other ERO records, not the Form 8879 rule; B measures from the due date although the IRS received date is later; D uses the extended due date instead of the date the IRS received the return.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-signatures -->

**Q45.** Your client signed Form 8879 showing AGI of $72,480 and a refund of $1,196. You then add a $40 interest statement she forgot, which makes her AGI $72,520 and her refund $1,187. Must she sign a new Form 8879?

A. Yes, because any change at all after signing needs a new declaration
B. No, because only a change in the refund over $50 matters
C. No, the changes of 40 in AGI and 9 in refund are within limits
D. Yes, because the AGI change of 40 is more than the $14 limit

<!-- FORMAT: direct -->

### Answer key
**Q45: C** — Correct: a new declaration is needed only if AGI changes by more than $50 or the refund by more than $14, and here 72,520 - 72,480 = 40 and 1,196 - 1,187 = 9 [VERIFY: p1345 (Signing an Electronic Tax Return)]. Why not the others: A ignores the dollar tolerances in Publication 1345; B applies the AGI limit to the refund and ignores the AGI test; D applies the $14 limit for tax, withholding, refund and balance due to the AGI change.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-signatures -->

**Q46.** Your client's e-filed return rejects for a reason you cannot fix without more information from her. What must you do?

A. Resubmit the same return until it is accepted, then tell her
B. Wait for the IRS to send her a notice explaining the reject
C. Mail her a paper copy of the return to sign and file within 10 days
D. Tell her within 24 hours, giving the business rule and an explanation

<!-- FORMAT: direct -->

### Answer key
**Q46: D** — Correct: when the ERO cannot fix a reject, it must take reasonable steps within 24 hours to tell the taxpayer the return was not filed, giving the business rule with an explanation [VERIFY: p1345 (Resubmission of Rejected Tax Returns)]. Why not the others: A retransmits without fixing the cause and delays telling the client; B leaves the notice to the IRS, when the ERO must tell the client; C jumps to paper filing before the client has been told about the reject.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-rejects-ip-pin -->

**Q47.** A 2026 individual return due April 15, 2027 is transmitted on April 14, 2027 and rejected. To be treated as timely, the corrected electronic return must be resubmitted no later than

A. April 15, 2027
B. April 20, 2027
C. April 25, 2027
D. April 26, 2027

<!-- FORMAT: incomplete -->
<!-- FACT-CHECK: due Thursday, April 15, 2027; fifth calendar day after is Tuesday, April 20, 2027 | p1345 (Resubmission of Rejected Tax Returns) -->

### Answer key
**Q47: B** — Correct: a rejected return sent by the due date is timely if it goes back in within five calendar days after the due date, and 15 + 5 = 20 [VERIFY: p1345 (Resubmission of Rejected Tax Returns)]. Why not the others: A ignores the five-day grace period for correcting a timely rejected return; C uses the 10-day paper rule but counts from the due date; D is the paper filing deadline when the reject notice is dated April 16.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-rejects-ip-pin -->

**Q48.** A 2026 return due April 15, 2027 was transmitted April 14, 2027 and rejected, and the IRS's reject notification is dated April 16, 2027. The client decides to file on paper instead. By what date must the paper return be filed to be timely?

A. April 15, 2027
B. April 20, 2027
C. April 26, 2027
D. May 17, 2027

<!-- FORMAT: direct -->
<!-- FACT-CHECK: reject notice Friday, April 16, 2027 plus 10 calendar days is Monday, April 26, 2027, later than the April 15 due date | p1345 (Resubmission of Rejected Tax Returns) -->

### Answer key
**Q48: C** — Correct: the paper return is timely if filed by whichever is later, the due date or 10 calendar days after the reject notice, and 16 + 10 = 26, so April 26, 2027 [VERIFY: p1345 (Resubmission of Rejected Tax Returns)]. Why not the others: A ignores the extra time allowed after a reject notice; B applies the five-day electronic resubmission rule to a paper return; D allows a month, far beyond the 10-day rule.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-rejects-ip-pin -->

**Q49.** An ERO mails Form 8453 with each of the following documents for an e-filed 2026 return **EXCEPT**:

A. a Form 2848 for an agent who signs
B. the client's Forms W-2
C. Form 8332 from a custodial parent
D. Form 3115 for a method change

<!-- FORMAT: except -->

### Answer key
**Q49: B** — Correct: Forms W-2, W-2G and 1099-R are not sent with Form 8453 [VERIFY: f8453 (Purpose of Form)]. Why not the others: A is listed for a return signed by an agent; C is listed on Form 8453 for a custodial parent's release; D is listed on Form 8453.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-form-8453 -->

**Q50.** An ERO that has paper documents to send with Form 8453 must mail the form

A. within 30 days after the client signs Form 8879
B. within 3 business days after the IRS accepts the return
C. before it transmits the electronic part of the client's return
D. by the return's due date, counting any extension

<!-- FORMAT: incomplete -->

### Answer key
**Q50: B** — Correct: an ERO mails Form 8453 within 3 business days after receiving acknowledgment that the IRS accepted the return [VERIFY: f8453 (When and Where To File)]. Why not the others: A ties the deadline to the signature instead of the acceptance; C reverses the order, since the form follows the acceptance; D uses the return deadline instead of the period after acceptance.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-form-8453 -->

**Q51.** Your client was issued an IP PIN for 2027 but cannot find it when you are ready to e-file her return. What should she do?

A. Get it from her IRS online account or app, or have it reissued
B. File Form 15227 to apply for a replacement IP PIN
C. Use the IP PIN she was issued for the prior year
D. File the return without it, since the IP PIN is optional once issued

<!-- FORMAT: direct -->

### Answer key
**Q51: A** — Correct: a lost IP PIN is viewed online or reissued, Form 15227 is not used to replace it, and a missing or wrong IP PIN causes an e-filed return to reject [VERIFY: irs_ip_pin]. Why not the others: B uses the application form, which the IRS says not to file for a lost IP PIN; C uses an expired number, since a new IP PIN is issued each year; D ignores that a missing IP PIN causes the e-filed return to reject.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-rejects-ip-pin -->

**Q52.** A client who has an IP PIN for calendar year 2027 files her late 2024 Form 1040 in June 2027. On that return she must enter

A. no IP PIN at all
B. the IP PIN from 2024
C. her signature PIN instead
D. her 2027 IP PIN

<!-- FORMAT: incomplete -->

### Answer key
**Q52: D** — Correct: an IP PIN must be used on any federal return filed during the year, including prior-year returns, and it is valid for one calendar year [VERIFY: irs_ip_pin]. Why not the others: A assumes prior-year returns are exempt, which they are not; B uses a number that is no longer valid; C substitutes the five-digit signature PIN for the six-digit IP PIN.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch13-rejects-ip-pin -->
