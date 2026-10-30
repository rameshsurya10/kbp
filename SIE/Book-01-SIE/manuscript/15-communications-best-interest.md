<!-- drafting-notes
Chapter 15, SIE Task 15 (2026-10-22). Outline 3.2.5 (communications with the public,
telemarketing and do-not-call, best interest and suitability), section s3, 24 items.
Every VERIFY names a file in tools/refcache/. finra_rule_3230.txt was fetched for this
chapter on 2026-10-22 (row in tools/refcache/_pending/15-communications-best-interest.json).
Written fresh: no rule text copied, no outline wording beyond short headings, no person
names, no fictional issuer or firm names (generic roles only).
Ownership: the account-opening information list (Rule 4512) belongs to Ch13; prohibited
conduct (churning as manipulation, unauthorized trading and the rest) belongs to Ch16.
This chapter teaches quantitative suitability as a suitability duty only.
Research (Rule 2241) is taught at outline depth: what a research report is and the
wall between research and investment banking. No 2241 disclosure periods are printed.
-->

# Chapter 15: Communications, Best Interest and Suitability

This chapter covers outline topic 3.2.5: what a firm may say to the public and how, when it may pick up the phone, and what it owes a customer when it recommends something. The first half is about labels. FINRA sorts every written message into one of three categories, and the category decides who approves it, whether it is filed, and what records are kept. The second half is about duties. Regulation Best Interest governs recommendations to retail customers, Form CRS tells those customers what kind of relationship they are entering, and FINRA's suitability and know-your-customer rules fill in the rest. Exam questions in this area are mostly short scenarios: read who received the message, how many of them there were, and what the firm did.

## Three kinds of communication (3.2.5) {#ch15-classes}

FINRA Rule 2210 covers a member firm's written communications, electronic ones included, and splits them into three categories: correspondence, retail communications and institutional communications. [VERIFY: finra_rule_2210.txt ((a)(1) communications)] Which category a piece falls into depends on two questions: who can see it, and how many retail investors receive it in a set window.

- **Correspondence** is written material that reaches no more than 25 retail investors, counting everyone it was sent or made available to, in any 30 calendar-day period. [VERIFY: finra_rule_2210.txt ((a)(2) correspondence)]
- **Retail communication** is written material that reaches more than 25 retail investors, counted the same way, in any 30 calendar-day period. [VERIFY: finra_rule_2210.txt ((a)(5) retail communication)] A page on a public website, an advertisement or a mass email is the typical case, because it is made available to everyone who looks.
- **Institutional communication** is written material sent or made available only to institutional investors. The firm's internal memos are not part of this category. [VERIFY: finra_rule_2210.txt ((a)(3) institutional communication)]

The count matters in one direction only. Twenty-five retail investors in a 30-day window is still correspondence; the 26th turns the piece into a retail communication. The window also adds up small batches: a note sent to 25 new retail investors each week for four weeks reaches 25 x 4 = 100 of them in 28 days, so it is a retail communication even though no single batch passed the limit.

A **retail investor** is simply anyone who is not an institutional investor, and it makes no difference whether that person has an account with the firm. [VERIFY: finra_rule_2210.txt ((a)(6) retail investor)] The **institutional investor** list is specific. It includes the persons described in Rule 4512(c), governments and their subdivisions, certain employee benefit and qualified plans with at least 100 participants (but not the participants themselves), FINRA member firms and their registered persons, and anyone acting solely for one of these. [VERIFY: finra_rule_2210.txt ((a)(4) institutional investor)]

One limit keeps firms honest. A firm may not treat a piece as institutional if it has reason to believe the piece, or an excerpt of it, will be passed along to a retail investor. [VERIFY: finra_rule_2210.txt ((a)(4) forwarded to any retail investor)] A plan sponsor that will hand the piece to its individual participants, for example, makes it a retail piece.

Spoken remarks at a seminar or in an interview are not one of the three written categories. FINRA calls them **public appearances**: the speaker must still follow the general content standards, and any scripts, slides or handouts used are treated as communications in their own right. [VERIFY: finra_rule_2210.txt ((f)(1) and (f)(4) public appearances)]

### Practice set: classifying communications (Q1-Q4)

**Q1.** A broker-dealer posts a written commentary about interest rates on the public section of its website, where anyone can read it. How does FINRA classify the commentary?

A. Correspondence, because no one received it by mail or email
B. Retail communication
C. Institutional communication, because no specific person was addressed
D. A public appearance by the firm's economist

### Answer key
**Q1: B** — Correct: a piece made available to more than 25 retail investors within a 30 calendar-day period is a retail communication, and an open web page is available to the public at large [VERIFY: finra_rule_2210.txt ((a)(5) retail communication)]. Why not the others: A ignores that "made available" counts as well as "sent", so an open page reaches far more than 25 people; C applies a label reserved for material that goes only to institutional investors; D describes unscripted spoken remarks, not a written posting.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-classes -->

**Q2.** Under FINRA's communications rule, which of these recipients is an institutional investor?

A. An individual who has traded actively for twenty years
B. A participant in an employer's 403(b) plan with 300 participants
C. An individual investor who has no account with the firm
D. A county government

### Answer key
**Q2: D** — Correct: governmental entities and their subdivisions are on the institutional investor list [VERIFY: finra_rule_2210.txt ((a)(4)(B) governmental entity)]. Why not the others: A treats trading experience as a test, when experience alone does not move a person onto the list; B confuses the plan with its members, since the definition covers a large plan but excludes its participants; C is a retail investor, because the retail label applies whether or not the person has an account.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-classes -->

**Q3.** A firm prepares a written market piece for its pension plan clients. It has reason to believe the plans will hand copies to their individual members. How must the firm treat the piece?

A. It may not treat the piece as an institutional communication
B. As an institutional communication, because the first recipients are institutions
C. As correspondence, because each plan receives a single copy
D. As outside FINRA's communications rule, because the plans do the forwarding

### Answer key
**Q3: A** — Correct: a firm may not treat a piece as going to institutional investors when it has reason to believe the piece will be forwarded to retail investors [VERIFY: finra_rule_2210.txt ((a)(4) forwarded to any retail investor)]. Why not the others: B looks only at the first recipients and ignores the expected forwarding; C counts the plans, when the retail investors who will see the piece are what matter; D shifts responsibility to the plans, when the rule binds the firm that knows the piece will travel.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-classes -->

**Q4.** In the past 30 calendar days, a registered representative has emailed the same written note to 17 retail investors. At most, how many more retail investors can receive the note within that same 30-day window while it remains correspondence?

A. 3
B. 7
C. 8
D. 9

### Answer key
**Q4: C** — Correct: correspondence reaches 25 or fewer retail investors within any 30 calendar-day period, so 25 - 17 = 8 more may receive it [VERIFY: finra_rule_2210.txt ((a)(2) correspondence)]. Why not the others: A uses a 20-recipient limit the rule does not contain, 20 - 17 = 3; B stops one short, as if the 25th recipient already crossed the line; D counts a 26th recipient, which would make the note a retail communication.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-classes -->

## Approval, filing and content standards (3.2.5) {#ch15-approval}

Each category carries its own supervision duty.

- **Retail communications** need approval by an appropriately qualified registered principal before the earlier of first use or filing with FINRA's Advertising Regulation Department. [VERIFY: finra_rule_2210.txt ((b)(1)(A) principal approval)] The rule carves out a few exceptions, such as a retail piece that makes no recommendation and does not promote a product or service of the firm; those are supervised the way correspondence is. [VERIFY: finra_rule_2210.txt ((b)(1)(D)(iii) no recommendation or promotion)]
- **Correspondence** falls under the firm's general supervision and review procedures under Rule 3110. [VERIFY: finra_rule_2210.txt ((b)(2) correspondence supervision)] Rule 2210 does not require a principal to sign off on each piece before it is sent.
- **Institutional communications** are reviewed under written procedures the firm sets for its own size and business. If those procedures do not review every piece before first use, the firm must train its people and follow up to make sure the procedures work. [VERIFY: finra_rule_2210.txt ((b)(3) institutional communications)]

Retail and institutional communications are kept for the retention period in SEA Rule 17a-4(b), with the approving principal's name and the date of approval. [VERIFY: finra_rule_2210.txt ((b)(4)(A) recordkeeping)] Chapter 14 covers retention periods.

**Filing.** Most communications are never filed with FINRA. Correspondence and institutional communications are excluded from the filing requirements altogether. [VERIFY: finra_rule_2210.txt ((c)(7)(J) and (K) exclusions)] Two filing duties are worth knowing at exam depth:

1. A new member firm, for its first year of membership, must file retail communications used in public media (websites, newspapers, radio, television and the like) at least 10 business days before first use. [VERIFY: finra_rule_2210.txt ((c)(1)(A) new member filing)]
2. Retail communications that promote a specific registered investment company, such as a mutual fund or an ETF, are filed within 10 business days after first use. [VERIFY: finra_rule_2210.txt ((c)(3)(A) investment company filing)]

**Content standards.** Every communication, in every category, must be fair and balanced, rest on fair dealing and good faith, and give a sound basis for judging the facts. Leaving out a material fact that makes the piece misleading is a violation. [VERIFY: finra_rule_2210.txt ((d)(1)(A) general standards)] False, exaggerated, unwarranted or promissory claims are banned. [VERIFY: finra_rule_2210.txt ((d)(1)(B) no promissory claims)] So are predictions or projections of performance, with narrow exceptions such as a hypothetical illustration of math principles that does not project how a real investment will do. [VERIFY: finra_rule_2210.txt ((d)(1)(F) no projections)] Retail communications and correspondence must name the member firm prominently. [VERIFY: finra_rule_2210.txt ((d)(3) disclosure of member's name)] A testimonial about the firm's advice or performance in either of those must say that it may not represent other customers' experience and does not promise future results, and must say it was paid for if more than $100 changed hands. [VERIFY: finra_rule_2210.txt ((d)(6)(B) testimonials)]

## Research reports at outline depth (3.2.5) {#ch15-research}

A **research report** under FINRA Rule 2241 is a written analysis of the equity securities of individual companies or industries that gives enough information to base an investment decision on. [VERIFY: finra_rule_2241.txt ((a)(11) research report)] Commentary on broad indexes or on general economic and market conditions falls outside the definition. [VERIFY: finra_rule_2241.txt ((a)(11)(A) exclusions)]

The rule's main job is to keep research independent of investment banking. A firm's procedures must bar investment banking personnel from reviewing or approving research reports before they are published; legal and compliance staff may still review them. [VERIFY: finra_rule_2241.txt ((b)(2)(A) prepublication review)] Investment bankers may not supervise or control research analysts or influence their pay. [VERIFY: finra_rule_2241.txt ((b)(2)(C) supervision or control)] The company that is the subject of a report may see a draft only to check facts. [VERIFY: finra_rule_2241.txt ((b)(2)(N) subject company review)]

### Practice set: approval, filing and research (Q5-Q9)

**Q5.** A firm has drafted a newspaper advertisement for its brokerage services. Who must approve it, and when?

A. A qualified registered principal, before the earlier of first use or filing with FINRA
B. Any registered representative of the firm, at any time after the advertisement first runs
C. FINRA's Advertising Regulation Department, before each time it runs
D. The firm's compliance staff, within 30 days after the advertisement first runs

### Answer key
**Q5: A** — Correct: an appropriately qualified registered principal must approve each retail communication before the earlier of its first use or its filing with FINRA [VERIFY: finra_rule_2210.txt ((b)(1)(A) principal approval)]. Why not the others: B gives the duty to a representative and moves it after use; C makes FINRA the approver, when FINRA reviews filed pieces but approval belongs to the firm's principal; D invents an after-the-fact window, when approval comes before use.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-approval -->

**Q6.** A broker-dealer became a FINRA member four months ago. It plans to run a radio advertisement for its brokerage services. What filing duty applies?

A. None, because new members are exempt from filing during their first year
B. File it with FINRA at least 10 business days before first use
C. File it with FINRA within 10 business days after first use
D. File it with the SEC as part of the firm's Form BD

### Answer key
**Q6: B** — Correct: for its first year of membership, a firm must file retail communications used in public media, radio included, at least 10 business days before first use [VERIFY: finra_rule_2210.txt ((c)(1)(A) new member filing)]. Why not the others: A reverses the rule, since the first year is when the pre-use filing applies; C is the after-use timing for pieces that promote a registered fund; D sends the piece to the wrong regulator and the wrong form.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-approval -->

**Q7.** Which statement in a retail communication breaks FINRA's content standards?

A. A description of a fund's potential benefits next to its main risks
B. The member firm's name, shown prominently at the top of the page
C. A hypothetical example of compounding that names no actual investment
D. A promise that a fund will keep paying its current yield next year

### Answer key
**Q7: D** — Correct: communications may not make promissory claims or predict or project performance [VERIFY: finra_rule_2210.txt ((d)(1)(B) no promissory claims)] [VERIFY: finra_rule_2210.txt ((d)(1)(F) no projections)]. Why not the others: A is the balanced treatment of risks and benefits the standards call for; B is required, because retail communications must name the member prominently; C fits the exception for a hypothetical illustration of math principles that projects no real investment.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-approval -->

**Q8.** A member firm publishes equity research reports and also runs an investment banking business. Which practice must its procedures prohibit?

A. The research department editing and revising its own report before it is published
B. Legal and compliance staff reviewing a report before publication
C. Investment banking staff reviewing and approving a report before publication
D. The subject company checking a draft for factual accuracy

### Answer key
**Q8: C** — Correct: a firm's research procedures must bar prepublication review, clearance or approval of research reports by people engaged in investment banking [VERIFY: finra_rule_2241.txt ((b)(2)(A) prepublication review)]. Why not the others: A is ordinary editing by the people responsible for the report; B is review the rule expressly leaves open to legal and compliance staff; D is the one purpose for which the subject company may see a draft.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-research -->

**Q9.** A registered representative emails a written note to six retail customers. Which requirement applies to the note under FINRA's communications rule?

A. It must be filed with FINRA within 10 business days after it is sent
B. A principal must approve it before it is sent, as for an advertisement
C. It is exempt from review because it reached fewer than 25 people
D. It is subject to the firm's supervision and review procedures

### Answer key
**Q9: D** — Correct: the note is correspondence, and correspondence is subject to the firm's supervision and review procedures under Rule 3110 [VERIFY: finra_rule_2210.txt ((b)(2) correspondence supervision)]. Why not the others: A applies a filing duty from which correspondence is excluded; B applies the pre-use approval written for retail communications; C confuses "not filed" with "not reviewed", when correspondence is still supervised.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-approval -->

## Telemarketing and do-not-call (3.2.5) {#ch15-telemarketing}

FINRA Rule 3230 governs outbound sales calls by member firms and their associated persons. [VERIFY: finra_rule_3230.txt (3230 Telemarketing)] It applies to calls to cell phones as well as landlines. [VERIFY: finra_rule_3230.txt ((e) wireless communications)] A firm may not place an outbound call to:

1. **A residence outside calling hours:** before 8 a.m. or after 9 p.m., measured by local time where the called person is. [VERIFY: finra_rule_3230.txt ((a)(1) 8 a.m. to 9 p.m.)] The hours give way in three cases: the person already does business with the firm (the established business relationship defined below), the person invited or permitted the call in advance, or the person called is a broker-dealer. [VERIFY: finra_rule_3230.txt ((a)(1)(A)-(C))]
2. **A person on the firm's own do-not-call list,** meaning anyone who has told the firm not to call. [VERIFY: finra_rule_3230.txt ((a)(2) firm-specific list)]
3. **A number listed on the national do-not-call registry** that the Federal Trade Commission keeps. [VERIFY: finra_rule_3230.txt ((a)(3) national registry)]

Time zones are where the questions hide. A representative in Chicago who dials at 8:30 a.m. Central time reaches a household in Seattle at 6:30 a.m. Pacific time, which is too early for a cold call.

**Exceptions to the national registry.** A firm may call a number on the national registry if any of these is true:

- **Established business relationship.** The person made a transaction, held a position or balance, or had account activity with the firm within the previous 18 months, or asked the firm about a product or service within the previous three months. [VERIFY: finra_rule_3230.txt ((m)(12) 18 months; three months)] [VERIFY: finra_rule_3230.txt ((b)(1) established business relationship exception)]
- **Prior express written consent.** A signed written agreement, which may be electronic, in which the person agrees to be called at a stated number. [VERIFY: finra_rule_3230.txt ((b)(2) prior express written consent)]
- **Personal relationship.** The caller is a family member, friend or acquaintance of the person called. [VERIFY: finra_rule_3230.txt ((b)(3) and (m)(18) personal relationship)]

The firm's own list beats the business relationship. Once a customer asks to go on the firm's do-not-call list, the established business relationship exception no longer lets that firm call, even if the customer keeps the account open. [VERIFY: finra_rule_3230.txt ((b)(1) request terminates the exception)]

**Procedures.** Before it telemarkets, a firm needs a written do-not-call policy and must train the people who make calls. [VERIFY: finra_rule_3230.txt ((d)(1)-(2) written policy; training)] When a person asks not to be called, the firm records the request at once and honors it within a reasonable time. FINRA Rule 3230 caps that time at 30 days [VERIFY: finra_rule_3230.txt ((d)(3) 30 days)], but the FCC's own telemarketing rule, which also binds firms that make sales calls, now caps it at 10 business days [VERIFY: ecfr_47cfr64_1200.txt ((d)(3) ten business days)]. A firm has to meet the shorter limit. Because the two rules have moved apart, check finra.org and fcc.gov before relying on either number (as of October 2026). On each call, the caller gives the called person the caller's own name, the firm's name, an address or phone number for the firm, and the fact that the call is to sell securities or a related service. [VERIFY: finra_rule_3230.txt ((d)(4) identification)] A firm that hires an outside telemarketer stays responsible for compliance. [VERIFY: finra_rule_3230.txt ((f) outsourcing)] Under the safe harbor, a firm that slips up by mistake is protected only if its routine practice includes written procedures, training, a recorded no-call list, and a copy of the national registry obtained no more than 31 days before the call. [VERIFY: finra_rule_3230.txt ((c)(4) 31 days)]

### Practice set: telemarketing (Q10-Q14)

**Q10.** At 8:30 a.m. Eastern time, a representative in New York wants to cold-call a prospect at home in California. The prospect has no relationship with the firm and has given no permission to call. May the representative make the call now?

A. No, because it is before 8 a.m. at the prospect's location
B. Yes, because calling hours are measured by the caller's local time
C. Yes, because the call falls within calling hours in Eastern time
D. No, because cold calls are permitted only between 9 a.m. and 5 p.m.

### Answer key
**Q10: A** — Correct: a cold call to a home must come no earlier than 8 a.m. and no later than 9 p.m., judged by the clock where the prospect is, and 8:30 a.m. Eastern is 5:30 a.m. in California [VERIFY: finra_rule_3230.txt ((a)(1) 8 a.m. to 9 p.m.)]. Why not the others: B measures the hours at the wrong end of the call; C repeats that error by using the caller's time zone; D invents business-hour limits that the rule does not set.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-telemarketing -->

**Q11.** A broker-dealer hires an outside telemarketing company to make sales calls for it. The company keeps calling a person who asked to be put on the do-not-call list. Who is responsible for the failure under FINRA's telemarketing rule?

A. Only the outside company, because its staff placed the calls
B. The broker-dealer, because using an outside company does not shift its duty to comply
C. No one, as long as the outside company had a written do-not-call policy
D. The national registry, because it should have listed the person's number

### Answer key
**Q11: B** — Correct: a member that uses another registered or licensed party to telemarket for it remains responsible for making sure the rule is followed [VERIFY: finra_rule_3230.txt ((f) outsourcing)]. Why not the others: A assumes the duty moves to the vendor, when the rule keeps it with the member; C treats a written policy as a defense, but a policy does not excuse calls the policy failed to stop; D blames the national registry, which lists numbers people submit and does not enforce a firm's own do-not-call list.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-telemarketing -->

**Q12.** A person's number is on the national do-not-call registry, and the person has never asked this firm to stop calling. Which fact lets the firm's representative call the number for a sales purpose?

A. The person opened an account at a different firm six months ago
B. The representative found the number in a published phone directory
C. The person bought a bond through this firm 14 months ago
D. The person asked this firm about a fund five months ago

### Answer key
**Q12: C** — Correct: a transaction with the firm within the previous 18 months creates an established business relationship, which is an exception to the national registry [VERIFY: finra_rule_3230.txt ((m)(12)(A) 18 months)]. Why not the others: A involves a different firm, and the relationship must be with the firm making the call; B gives no consent and no relationship, since a listed number is not permission; D falls outside the three-month window that applies to an inquiry.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-telemarketing -->

**Q13.** A customer with an active account asks the firm to put her on its do-not-call list but keeps the account open. What is the effect on the firm's sales calls to her?

A. The firm may no longer rely on its business relationship to call her
B. The firm may keep calling, because her open account is a business relationship
C. The request covers only the national registry, not the firm's own list
D. The request lapses automatically after 18 months of account activity

### Answer key
**Q13: A** — Correct: a request to be placed on the firm's own do-not-call list ends the established business relationship exception for that firm, even if the person keeps doing business with it [VERIFY: finra_rule_3230.txt ((b)(1) request terminates the exception)]. Why not the others: B lets the account override the request, which reverses the rule; C mixes up the two lists, since she asked for the firm's own list; D borrows the 18-month look-back, which measures a relationship and does not end a request.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-telemarketing -->

**Q14.** A representative places an outbound sales call to a prospect. What must the representative tell the person who answers?

A. The representative's CRD number and the exact commission to be earned on the sale
B. The prospect's credit score and the list the phone number was taken from
C. The name of the firm's clearing firm and the address of its main office
D. The caller's and firm's names, a firm contact, and the call's sales purpose

### Answer key
**Q14: D** — Correct: the caller must give the individual caller's name, the firm's name, an address or phone number for the firm, and that the call is to solicit a purchase of securities or a related service [VERIFY: finra_rule_3230.txt ((d)(4) identification)]. Why not the others: A lists details the identification duty does not require; B asks for personal and list-source details the rule does not mention; C names the clearing firm, when the rule asks for the calling member's own name and contact.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-telemarketing -->

## Regulation Best Interest (3.2.5) {#ch15-reg-bi}

Regulation Best Interest, SEC Rule 15l-1, applies when a broker-dealer or one of its associated persons recommends a securities transaction or an investment strategy involving securities, including a recommendation of an account type, to a **retail customer**. At the moment of the recommendation, the firm must act in the customer's best interest and may not put its own financial or other interest ahead of the customer's. [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(1) best interest obligation)]

A retail customer, for this rule, is a natural person (or that person's legal representative) who receives the recommendation and uses it mainly for personal, family or household purposes. [VERIFY: ecfr_17cfr240_15l_1.txt ((b)(1) retail customer)] A corporation or a pension plan is not one.

The general obligation is met by satisfying four component obligations:

1. **Disclosure.** Before or at the time of the recommendation, the firm gives the customer, in writing, full and fair disclosure of the material facts about the relationship (that it is acting as a broker-dealer, the material fees and costs, and the type and scope of its services, including limits on what it may recommend) and of the material facts about conflicts of interest tied to the recommendation. [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(i) disclosure obligation)]
2. **Care.** The firm uses reasonable diligence, care and skill to understand the risks, rewards and costs of what it recommends and to have a reasonable basis to think it could serve the best interest of at least some retail customers; to believe it is in the best interest of this particular customer, given that customer's investment profile; and to believe that a series of recommended transactions is not excessive when taken together. [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(ii) care obligation)]
3. **Conflict of interest.** The firm keeps written policies and procedures to identify conflicts and at least disclose them or eliminate them; to mitigate conflicts that give a representative an incentive to put the firm's or his own interest first; to disclose and manage limits on the products it offers; and to find and remove any sales contest, quota, bonus or non-cash reward tied to selling particular securities, or particular kinds of securities, over a limited time. [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(iii) conflict of interest obligation)]
4. **Compliance.** The firm keeps written policies and procedures reasonably designed to achieve compliance with the regulation as a whole. [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(iv) compliance obligation)]

The care obligation looks a lot like FINRA's three suitability duties, covered at the end of this chapter: one test for the product in general, one for the particular customer, and one for the pattern of trades. The regulation defines a conflict of interest broadly, as any interest that might incline the firm or representative, consciously or not, to make a recommendation that is not disinterested. [VERIFY: ecfr_17cfr240_15l_1.txt ((b)(3) conflict of interest)]

## Form CRS (3.2.5) {#ch15-form-crs}

Form CRS is the short relationship summary that a broker-dealer offering services to retail investors must prepare, file electronically with the SEC through FINRA's Web CRD system, and keep current. The duty comes from SEC Rule 17a-14. [VERIFY: ecfr_17cfr240_17a_14.txt ((a) scope; (b) file through Web CRD)] A retail investor here is a natural person, or that person's legal representative, who seeks or receives services mainly for personal, family or household purposes. [VERIFY: ecfr_17cfr240_17a_14.txt ((e) retail investor)]

Delivery timing is the testable part:

- **New retail investors:** before or at the earliest of a recommendation of an account type, a transaction or a strategy; placing an order; or opening a brokerage account. [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(1) earliest of three events)]
- **Existing customers:** again when the firm opens a new account of a different type, recommends a rollover from a retirement account, or recommends a new service or investment that would not be held in an existing account. [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(2) existing customers)]
- **Website:** posted prominently, if the firm has a public website. [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(3) post on website)]
- **Changes:** communicated to existing retail customers within 60 days after the amendments are required, without charge. [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(4) 60 days)]
- **On request:** delivered within 30 days. [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(5) 30 days)]

Delivering Form CRS does not satisfy any other disclosure duty the firm has, including Reg BI's disclosure obligation. [VERIFY: ecfr_17cfr240_17a_14.txt ((d) other disclosure obligations)]

### Practice set: Reg BI and Form CRS (Q15-Q20)

**Q15.** A representative recommends a stock purchase to four different clients. For which client does Regulation Best Interest apply to the recommendation?

A. A pension plan buying shares for the benefit of its participants
B. A corporation investing its surplus cash
C. A retired teacher investing her own savings for household needs
D. An insurance company investing the assets of its general account

### Answer key
**Q15: C** — Correct: Reg BI covers recommendations to a retail customer, a natural person who uses the recommendation mainly for personal, family or household purposes [VERIFY: ecfr_17cfr240_15l_1.txt ((b)(1) retail customer)]. Why not the others: A is a plan, not a natural person; B is a business entity using the advice for business purposes; D is a company investing for its business, not a natural person acting for a household.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-reg-bi -->

**Q16.** A broker-dealer runs a one-month contest that pays a bonus to the representative who sells the most shares of one particular fund. Which Reg BI component obligation requires the firm to identify and eliminate this contest?

A. The disclosure obligation
B. The conflict of interest obligation
C. The care obligation
D. The duty to deliver Form CRS to the customer

### Answer key
**Q16: B** — Correct: the conflict of interest obligation requires policies to identify and eliminate sales contests, quotas, bonuses and non-cash compensation tied to selling specific securities within a limited period [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(iii)(D) sales contests)]. Why not the others: A would let the firm disclose this contest, when the regulation says eliminate it; C governs the analysis behind each recommendation, not the firm's pay programs; D is a separate SEC rule about the relationship summary.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-reg-bi -->

**Q17.** Under Regulation Best Interest, when must a broker-dealer give a retail customer the required written disclosure about a recommendation?

A. With the trade confirmation sent after the order is filled
B. Within 30 days after the customer's account is opened
C. Before or at the time the recommendation is made
D. Within 60 days after the customer asks for it

### Answer key
**Q17: C** — Correct: the disclosure obligation calls for full and fair written disclosure before or at the time of the recommendation [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(i) prior to or at the time)]. Why not the others: A arrives after the customer has already acted; B borrows a delivery window from Form CRS requests and moves the disclosure away from the recommendation; D borrows the Form CRS amendment window and makes disclosure depend on a request.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-reg-bi -->

**Q18.** Under the care obligation of Regulation Best Interest, what must a representative do before recommending a complex product to any retail customer?

A. Understand its risks, rewards and costs, and believe it fits some retail customers
B. Obtain the customer's signed waiver of the best interest standard for complex products
C. Confirm that the product is the lowest-cost one available anywhere in the market
D. Register the product with FINRA before the first recommendation is made

### Answer key
**Q18: A** — Correct: the care obligation requires reasonable diligence, care and skill to understand a recommendation's potential risks, rewards and costs and to have a reasonable basis to think it could serve the best interest of some retail customers [VERIFY: ecfr_17cfr240_15l_1.txt ((a)(2)(ii)(A) care obligation)]. Why not the others: B invents a waiver, when the obligation applies at the time of each recommendation; C turns cost, one factor alongside risks and rewards, into the sole test; D adds a product registration step that the care obligation does not contain.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-reg-bi -->

**Q19.** A new retail investor contacts a broker-dealer. When must the firm deliver its Form CRS?

A. Within 30 days after the investor's brokerage account has been opened
B. With the trade confirmation for the investor's first purchase or sale
C. By the earliest of a recommendation, an order or an account opening
D. Only after the investor asks the firm for a copy of it in writing

### Answer key
**Q19: C** — Correct: Form CRS goes to a retail investor before or at the earliest of a recommendation, placing an order, or opening a brokerage account [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(1) earliest of three events)]. Why not the others: A moves delivery after the account opening and borrows the 30-day request window; B ties delivery to a confirmation that comes after the first order; D makes delivery depend on a request, when the 30-day request rule is in addition to the standard delivery.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-form-crs -->

**Q20.** A broker-dealer amends its Form CRS. Within how many days after the amendments are required must it communicate the changes to its existing retail customers?

A. 30 days
B. 60 days
C. 90 days
D. 120 days

### Answer key
**Q20: B** — Correct: changes must be communicated to existing retail customers within 60 days after the amendments are required, at no charge [VERIFY: ecfr_17cfr240_17a_14.txt ((c)(4) 60 days)]. Why not the others: A is the window for delivering Form CRS when a retail investor requests it; C is longer than the rule allows; D doubles the actual window.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-form-crs -->

## Know your customer and suitability (3.2.5) {#ch15-suitability}

**Know your customer.** FINRA Rule 2090 requires reasonable diligence, both when an account is opened and for as long as it is maintained, to know and keep the essential facts about every customer and about the authority of anyone acting for the customer. [VERIFY: finra_rule_2090.txt (2090 know your customer)] Essential facts are the ones needed to service the account, follow any special handling instructions, understand who may act for the customer, and comply with the law and the rules. [VERIFY: finra_rule_2090.txt (.01 essential facts)] Note that the duty applies to every account, whether or not anything is ever recommended. Chapter 13 lists the information a firm collects when it opens an account.

**Suitability.** FINRA Rule 2111 says a firm or representative who recommends a securities transaction or strategy must have a reasonable basis to think it suits the customer. That basis comes from reasonable diligence into the customer's **investment profile**, which covers the customer's age, tax status, financial situation and needs, other investments, objectives, experience, time horizon, liquidity needs and risk tolerance, plus anything else the customer shares. [VERIFY: finra_rule_2111.txt ((a) investment profile)] A firm cannot disclaim its suitability duties. [VERIFY: finra_rule_2111.txt (.02 disclaimers)]

The rule has three main obligations. [VERIFY: finra_rule_2111.txt (.05 three main obligations)]

- **Reasonable-basis suitability:** the product or strategy is suitable for at least some investors. This requires understanding its risks and rewards; recommending something the representative does not understand violates the rule on its own. [VERIFY: finra_rule_2111.txt (.05(a) reasonable-basis)]
- **Customer-specific suitability:** the recommendation is suitable for this customer, based on this customer's profile. [VERIFY: finra_rule_2111.txt (.05(b) customer-specific)]
- **Quantitative suitability:** a series of recommended transactions, each suitable alone, is not excessive when taken together. No single test decides it; the account's turnover rate, its cost-equity ratio and in-and-out trading are among the signs examiners look at. [VERIFY: finra_rule_2111.txt (.05(c) quantitative)]

For an institutional account, the customer-specific duty is met if the firm reasonably believes the institution can evaluate risk independently and the institution affirmatively says it is exercising independent judgment. [VERIFY: finra_rule_2111.txt ((b) institutional account)]

**What counts as a recommendation.** "Investment strategy" is read broadly: an explicit recommendation to hold a security is covered. [VERIFY: finra_rule_2111.txt (.03 recommendation to hold)] General educational material is not, as long as it does not recommend a particular security. Examples are basic concepts such as risk and return, diversification and dollar cost averaging; historic returns of asset classes; the effects of inflation; descriptions of an employer's retirement plan; and properly disclosed asset allocation models. [VERIFY: finra_rule_2111.txt (.03(a)-(d) excluded communications)]

**How the two rules fit.** Rule 2111 does not apply to recommendations that are covered by Regulation Best Interest. [VERIFY: finra_rule_2111.txt (.08 Regulation Best Interest)] For a retail customer, Reg BI sets the standard; Rule 2111 still matters for recommendations outside Reg BI, such as those made to an institution.

### Practice set: KYC and suitability (Q21-Q24)

**Q21.** Under FINRA's know-your-customer rule, when must a firm use reasonable diligence to know the essential facts about a customer?

A. When a representative first recommends a security to the customer
B. When the customer's account is being closed and transferred out
C. When the account is opened, with no duty to update later
D. When the account is opened and while it is maintained

### Answer key
**Q21: D** — Correct: Rule 2090 applies to both the opening and the maintenance of every account [VERIFY: finra_rule_2090.txt (2090 know your customer)]. Why not the others: A ties the duty to a recommendation, when it applies to every account whether or not anything is recommended; B looks at the end of the relationship, not its opening and upkeep; C drops the ongoing part of the duty.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-suitability -->

**Q22.** A representative recommends a newly issued structured product to several customers without learning how its payout works or what could make it lose value. Which suitability obligation has the representative failed?

A. Customer-specific suitability
B. Quantitative suitability
C. The institutional customer exemption
D. Reasonable-basis suitability

### Answer key
**Q22: D** — Correct: reasonable-basis suitability requires enough diligence to understand a product's risks and rewards, and recommending without that understanding violates the rule [VERIFY: finra_rule_2111.txt (.05(a) reasonable-basis)]. Why not the others: A is about matching a product to one customer's profile, a step that comes after understanding the product; B is about the frequency of trades, not knowledge of a product; C is an institutional relief from the customer-specific duty, not an obligation that can be failed.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-suitability -->

**Q23.** A supervisor is checking a customer account for a possible quantitative suitability problem. Which evidence bears most directly on that question?

A. High turnover and cost-equity ratio, with frequent in-and-out trades
B. The customer's age, as recorded when the account was opened
C. The risk factors section of the prospectus for one fund the customer holds
D. The customer's tax status and marginal income tax bracket

### Answer key
**Q23: A** — Correct: quantitative suitability asks whether a series of trades is excessive taken together, and the turnover rate, the cost-equity ratio and in-and-out trading are factors that may show it [VERIFY: finra_rule_2111.txt (.05(c) quantitative)]. Why not the others: B is a single profile fact used for customer-specific suitability; C bears on understanding one product, which is reasonable-basis suitability; D is another profile fact, not a measure of how much trading occurred.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-suitability -->

**Q24.** Standing alone, which communication falls outside FINRA's suitability rule?

A. A representative's explicit advice to keep holding a particular stock
B. A brochure on diversification and dollar cost averaging that names no security
C. A recommended strategy of writing covered calls against the customer's named shares
D. A suggestion that the customer buy a specific municipal bond

### Answer key
**Q24: B** — Correct: general financial and investment information, such as basic concepts like diversification and dollar cost averaging, is excluded as long as it does not recommend a particular security [VERIFY: finra_rule_2111.txt (.03(a) general financial information)]. Why not the others: A is covered, because an explicit recommendation to hold counts as a strategy; C is a strategy involving specific securities; D is a recommendation of a particular security.

<!-- TAG: s3 | OUTLINE: 3.2.5 | TEACH: ch15-suitability -->
