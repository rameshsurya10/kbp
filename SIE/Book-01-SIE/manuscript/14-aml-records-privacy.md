<!-- drafting-notes
Chapter 14, SIE Task 15 (drafted 2026-10-22). Outline 3.2.3 (AML) and 3.2.4 (books and records, privacy), section s3, 32 items.
Every VERIFY names a file in tools/refcache/ (cached 2026-10-13, or fetched 2026-10-22 and listed in tools/refcache/_pending/14-aml-records-privacy.json).
Written fresh: no rule text copied, no person or issuer names (generic roles only).
Figure F9 (the three stages of money laundering) is placed here; the SVG is drawn by Task 4 (figures/src/f09-aml-stages.svg).
SIPC has one owner, Ch2: this chapter prints a one-sentence pointer and no SIPC figures, and no item keys on SIPC.
Reg S-P compliance dates: the SEC fact sheet gives 18 and 24 months after Federal Register publication; the eCFR amendment citation dates that publication June 3, 2024 (89 FR 47786). Printed dates follow from both.
Customer reserve computation frequency (weekly or daily) is in transition under the amended Rule 15c3-3: not printed, and no item keys on it.
-->

# Chapter 14: Anti-Money Laundering, Books and Records, and Privacy

This chapter covers outline topics 3.2.3 and 3.2.4: the duties a broker-dealer carries in the background of every account. Money laundering comes first, because the exam expects you to know its three stages, the two reports at its center (the Suspicious Activity Report and the Currency Transaction Report), the agencies behind them, and the sanctions list every firm screens against. The second half turns to records: how long a firm keeps what, what it must send a customer after a trade, how it keeps customer assets apart from its own, how it plans for a disaster, and how it protects a customer's personal information under Regulation S-P. Much of this topic is a set of numbers, and every number here carries its source. Learn each one with the record or report it belongs to; the exam rarely asks for a number on its own.

## Money laundering and its three stages (3.2.3) {#ch14-stages}

Money laundering is the process of making money gained through crime look as if it came from a legal source. [VERIFY: fincen_history_aml_laws.txt (opening paragraph)] A launderer's problem is simple: cash from drug sales or fraud cannot be spent openly without drawing attention, so it has to be moved into the financial system and given a clean history first.

The main federal law against it is the Bank Secrecy Act, or BSA, established in 1970. [VERIFY: fincen_history_aml_laws.txt (The BSA was established in 1970)] The Financial Crimes Enforcement Network, **FinCEN**, administers the BSA, and the Treasury Department writes the regulations that carry it out. [VERIFY: fincen_history_aml_laws.txt (designated administrator of the Bank Secrecy Act); finra_rule_3310.txt (implementing regulations ... by the Department of the Treasury)] Later laws added to it. The USA PATRIOT Act of 2001 strengthened customer identification and extended anti-money laundering (AML) program requirements to all financial institutions, broker-dealers included. [VERIFY: fincen_history_aml_laws.txt (strengthening customer identification procedures; Expanded the anti-money laundering program requirements to all financial institutions)]

FinCEN describes laundering as typically moving through three steps. [VERIFY: fincen_history_aml_laws.txt (three steps: placement, layering and integration)] Figure F9 shows them in order.

![Figure F9. The three stages of money laundering: placement, layering and integration.](../figures/src/f09-aml-stages.svg "Figure F9"){width=6.5in}
*Figure: original illustration by the author.*

- **Placement.** The illegal money first enters the legitimate financial system, for example as cash deposits.
- **Layering.** The money is moved around to confuse the trail, often by wiring or transferring it through many accounts.
- **Integration.** Further transactions bring the money back into ordinary economic use, where it now looks clean. [VERIFY: fincen_history_aml_laws.txt (First ... Then ... Finally)]

A way to keep them apart: placement is about getting cash in the door, layering is about distance from the source, and integration is about spending money that now has a respectable story. Splitting a large amount of cash into smaller deposits to dodge a report, called **structuring**, is a placement technique, because it is how cash enters the system unnoticed; the [CTR section](#ch14-ctr) below explains why it is a crime in its own right.

<!-- FACT-CHECK: structuring taught as a placement-stage technique | fincen_history_aml_laws.txt (placement = funds introduced into the financial system) with fincen_sar_faq_2025_10.txt l.57-65 (structuring = transactions in currency to evade CTR reporting) -->

### Practice set: the three stages (Q1-Q4)

**Q1.** A person who runs an illegal gambling operation begins depositing its cash proceeds into several bank and brokerage accounts. Which stage of money laundering does this represent?

A. Layering
B. Placement
C. Integration
D. Conversion

### Answer key
**Q1: B** — Correct: placement is the stage at which illegal funds are first introduced into the legitimate financial system, and depositing the cash does exactly that [VERIFY: fincen_history_aml_laws.txt (illegitimate funds are furtively introduced)]. Why not the others: A comes after placement, when money already inside the system is shuffled between accounts; C is the final stage, when the funds are put back into ordinary use looking clean; D is not one of the three stages FinCEN names.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-stages -->

**Q2.** Which activity describes the layering stage of money laundering?

A. Cash proceeds of a crime are deposited at a bank for the first time
B. Cleaned-up funds are spent on a business that now looks legitimate
C. A firm reports the activity to FinCEN on a suspicious activity form
D. Money is wired through many accounts to hide its origin

### Answer key
**Q2: D** — Correct: layering moves money around, often by wiring or transferring it through many accounts, so its origin is hard to trace [VERIFY: fincen_history_aml_laws.txt (moved around to create confusion)]. Why not the others: A is placement, the first entry of the cash into the system; B is integration, the last stage; C is a firm's reporting response to laundering, not a stage of the launderer's scheme.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-stages -->

**Q3.** After months of transfers among overseas accounts, a launderer uses the funds to buy an office building, and the rent it collects now appears to be ordinary business income. Which stage does the purchase represent?

A. Integration
B. Placement
C. Layering
D. Structuring

### Answer key
**Q3: A** — Correct: integration is the final stage, when further transactions return the money to ordinary economic use so that it appears clean [VERIFY: fincen_history_aml_laws.txt (Finally, it is integrated)]. Why not the others: B describes cash first entering the system, which happened long before the purchase; C describes the months of transfers that came before the purchase; D is a way of getting cash in under the reporting threshold, not a way of spending laundered money.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-stages -->

**Q4.** Which federal law is the foundation of U.S. anti-money laundering reporting, and which agency administers it?

A. The Securities Exchange Act of 1934, administered by the SEC
B. The USA PATRIOT Act, administered by FINRA
C. The Bank Secrecy Act, administered by FinCEN
D. The Investment Company Act, administered by OFAC

### Answer key
**Q4: C** — Correct: the Bank Secrecy Act, established in 1970, is the core AML statute, and FinCEN is its designated administrator [VERIFY: fincen_history_aml_laws.txt (The BSA was established in 1970)]. Why not the others: A is the main securities trading law, and the SEC is not the BSA's administrator; B names a later law that added to the BSA, and FINRA enforces its own rule on AML programs rather than administering any statute; D is a fund law, and OFAC runs sanctions programs rather than the BSA.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-stages -->

## The firm's AML program and customer identification (3.2.3) {#ch14-program}

FINRA Rule 3310 requires every member firm to develop and carry out a written AML program designed to achieve and monitor compliance with the BSA and Treasury's regulations under it. A member of senior management must approve the program in writing. [VERIFY: finra_rule_3310.txt (approved, in writing, by a member of senior management)] At a minimum, the program must:

- set policies and procedures that can be expected to detect and cause the reporting of suspicious transactions;
- set policies, procedures and internal controls designed to achieve BSA compliance;
- provide for independent testing every calendar year, or every two calendar years for a firm that holds no customer accounts and does not act as an introducing broker for any (one that trades only for itself, for example); [VERIFY: finra_rule_3310.txt (c) annual independent testing; every two years]
- name an individual, who must be an associated person of the firm, to run and monitor the program day to day, and tell FINRA who that person is and of any change; [VERIFY: finra_rule_3310.txt (d) Designate and identify to FINRA]
- provide ongoing training for the right personnel; and
- include risk-based procedures for ongoing customer due diligence: understanding the nature and purpose of each customer relationship to build a risk profile, and monitoring to spot and report suspicious transactions. [VERIFY: finra_rule_3310.txt (e) Provide ongoing training; (f) ongoing customer due diligence]

The independent test cannot be run by the person who performs the functions being tested, by the designated AML person, or by anyone who reports to either of them. [VERIFY: finra_rule_3310.txt (Supplementary Material .01(c) a person who performs the functions being tested)]

**Customer identification program (CIP).** Part of the program is knowing who a new customer is. Before it opens an account, a broker-dealer must obtain at least four facts: the customer's name, date of birth (for an individual), address, and an identification number, which for a U.S. person is a taxpayer identification number. [VERIFY: ecfr_31cfr1023_220.txt (a)(2)(i)(A) minimum information prior to opening an account] For a non-U.S. person, a passport number or another government-issued document number can serve. The firm then verifies the customer's identity, by documents, by non-documentary methods or by both, within a reasonable time before or after the account is opened. [VERIFY: ecfr_31cfr1023_220.txt (a)(2)(ii) within a reasonable time before or after] The CIP must also check whether the customer appears on any federal list of known or suspected terrorists or terrorist organizations, and it must give customers notice, before the account opens, that the firm is asking for this information to verify identity. [VERIFY: ecfr_31cfr1023_220.txt (a)(4) comparison with government lists; (a)(5) customer notice]

### Practice set: the AML program (Q5-Q7)

**Q5.** Under FINRA Rule 3310, who must approve a member firm's written anti-money laundering program?

A. The firm's designated AML compliance person, acting alone
B. FinCEN, before the program may take effect
C. A member of the firm's senior management, in writing
D. The outside party that tests the program each year

### Answer key
**Q5: C** — Correct: Rule 3310 requires the written program to be approved in writing by a member of senior management [VERIFY: finra_rule_3310.txt (approved, in writing, by a member of senior management)]. Why not the others: A names the person who runs the program day to day, not the approver the rule names; B gives FinCEN a pre-approval role that Rule 3310 does not create; D names a tester, who checks the program but does not approve it.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-program -->

**Q6.** A broker-dealer carries accounts for retail customers. How often must its AML program be independently tested under FINRA Rule 3310?

A. Once each calendar year
B. Once in two calendar years
C. Once in three years
D. Once in five years

### Answer key
**Q6: A** — Correct: a firm that holds customer accounts must provide for independent testing every calendar year [VERIFY: finra_rule_3310.txt (c) annual (on a calendar-year basis) independent testing]. Why not the others: B is the longer cycle allowed only for a firm that holds no customer accounts, such as a firm trading solely for itself; C is not a cycle that Rule 3310 sets for any firm; D is far longer than any testing cycle the rule allows.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-program -->

**Q7.** An individual applies to open a brokerage account. Under the firm's customer identification program, which information must the firm obtain, at a minimum, before opening the account?

A. Name, address, employer, annual income and net worth
B. Name, date of birth and two bank references
C. Name, address and a copy of the most recent tax return
D. Name, date of birth, address and an ID number

### Answer key
**Q7: D** — Correct: the CIP minimum for an individual is name, date of birth, address and an identification number, such as a taxpayer identification number for a U.S. person [VERIFY: ecfr_31cfr1023_220.txt (a)(2)(i)(A)]. Why not the others: A mixes in financial-profile facts that suitability rules care about but that are not part of the CIP minimum, and it drops the date of birth and ID number; B swaps the address and ID number for bank references; C asks for a tax return instead of a date of birth and an ID number.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-program -->

## Suspicious Activity Reports (3.2.3) {#ch14-sar}

A broker-dealer files a **Suspicious Activity Report (SAR)** with FinCEN. [VERIFY: ecfr_31cfr1023_320.txt (a)(1) shall file with FinCEN] A firm must report a transaction that runs through it, whether completed or only attempted, when the funds or other assets involved come to $5,000 or more (related pieces counted together) and the firm knows of, suspects, or has reason to suspect one of four problems. [VERIFY: ecfr_31cfr1023_320.txt (a)(2) at least $5,000]

1. It involves money from illegal activity, or is meant to hide such money.
2. It is designed, by structuring or otherwise, to evade a BSA requirement.
3. It has no business or apparent lawful purpose, or is not the kind of transaction this customer would normally be expected to make, and the firm knows of no reasonable explanation after examining the facts.
4. It uses the firm to help commit a crime. [VERIFY: ecfr_31cfr1023_320.txt (a)(2)(i)-(iv) Has no business or apparent lawful purpose]

**Timing.** The SAR is due no later than 30 calendar days after the firm first detects facts that may be a basis for filing. If no suspect has been identified by then, the firm may take another 30 calendar days to identify one, but reporting may never be delayed more than 60 calendar days after initial detection. [VERIFY: ecfr_31cfr1023_320.txt (b)(3) 30 calendar days; 60 calendar days] When a situation needs immediate attention, such as terrorist financing or an ongoing laundering scheme, the firm must also notify an appropriate law enforcement authority by telephone right away, in addition to filing the SAR on time. [VERIFY: ecfr_31cfr1023_320.txt (b)(3) immediately notify by telephone]

**Confidentiality.** A SAR, and any information that would reveal that one exists, is confidential. Neither the firm nor any of its employees may tell the customer, or anyone else outside the permitted channels, that a SAR has been filed. [VERIFY: ecfr_31cfr1023_320.txt (e) any information that would reveal the existence of a SAR, are confidential] The firm keeps a copy of each SAR and its supporting documents for five years from the filing date. [VERIFY: ecfr_31cfr1023_320.txt (d) five years from the date of filing]

### Practice set: SARs (Q8-Q11)

**Q8.** For a broker-dealer, a suspicious transaction must be reported on a SAR when it involves or aggregates funds or other assets of at least what amount?

A. $3,000
B. $5,000
C. $10,000
D. $20,000

### Answer key
**Q8: B** — Correct: the broker-dealer SAR rule applies to a transaction that involves or aggregates at least $5,000 when the firm knows, suspects or has reason to suspect it is suspicious [VERIFY: ecfr_31cfr1023_320.txt (a)(2) at least $5,000]. Why not the others: A is lower than the reporting floor in the broker-dealer SAR rule; C is the currency transaction report trigger, which applies to cash over that amount, not to suspicious activity; D is not a threshold in either BSA report the chapter covers.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-sar -->

**Q9.** A firm's surveillance staff first detects facts that may justify a SAR, and the customer involved is identified the same day. What is the latest the firm may file the SAR?

A. 30 calendar days after initial detection
B. 60 calendar days after initial detection
C. 90 calendar days after initial detection
D. 120 calendar days after initial detection

### Answer key
**Q9: A** — Correct: a SAR is due no later than 30 calendar days after the firm first detects facts that may be a basis for filing [VERIFY: ecfr_31cfr1023_320.txt (b)(3) no later than 30 calendar days]. Why not the others: B is the outer limit that applies only when no suspect has been identified, and here one was identified at once; C is the review period FinCEN suggests for reporting continuing activity, not the first deadline; D is the guidance deadline for a continuing-activity SAR, not the first filing.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-sar -->

**Q10.** A firm recently filed a SAR about a customer's trading. The customer calls her registered representative and asks whether the firm has reported anything about her account. What should the representative do?

A. Confirm the filing, because customers may see records about their own accounts
B. Decline to say whether any such report exists
C. Tell her once FinCEN has finished reviewing the report
D. Send her a copy if she makes the request in writing

### Answer key
**Q10: B** — Correct: a SAR, and any information that would reveal that one exists, is confidential, so the representative may not confirm or deny it [VERIFY: ecfr_31cfr1023_320.txt (e) shall not disclose a SAR]. Why not the others: A treats a SAR like an ordinary account record, which it is not; C invents a point after which disclosure becomes allowed; D adds a written-request route that the confidentiality rule does not provide.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-sar -->

**Q11.** A broker-dealer detects wire activity in an account that appears to be financing terrorism. In addition to filing a SAR on time, what must the firm do?

A. Freeze the account and send the customer a written explanation
B. Wait for FinCEN to respond before taking any further step
C. File a currency transaction report instead of the SAR
D. Telephone an appropriate law enforcement authority at once

### Answer key
**Q11: D** — Correct: when a violation needs immediate attention, such as terrorist financing, the firm must immediately notify an appropriate law enforcement authority by telephone as well as file a timely SAR [VERIFY: ecfr_31cfr1023_320.txt (b)(3) immediately notify by telephone]. Why not the others: A tells the customer about the suspicion, which risks revealing the SAR; B delays the immediate call the rule requires; C swaps in a cash report that does not address suspicious wire activity at all.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-sar -->

## Currency Transaction Reports and structuring (3.2.3) {#ch14-ctr}

A financial institution must file a **Currency Transaction Report (CTR)** for each deposit, withdrawal, exchange or other transfer in currency of more than $10,000. [VERIFY: ecfr_31cfr1010_311.txt (more than $10,000)] Cash transactions by or for the same person during one business day are added together: cash in is added to cash in, cash out to cash out, and the two are never netted against each other. If either total is more than $10,000, a CTR is required. [VERIFY: fincen_ctr_faq.txt (aggregated; If cash debit or credit totals exceed $10,000 in a business day)] A CTR is due within 15 calendar days of the transaction. [VERIFY: fincen_ctr_faq.txt (filed within 15 calendar days)] Unlike a SAR, a CTR says nothing about suspicion: it is a routine report triggered by the amount alone.

**Structuring** means conducting cash transactions, in any amount and on one or more days, for the purpose of evading the CTR requirement, for example by breaking a sum of more than $10,000 into smaller deposits. It is unlawful under the BSA even if the money itself is clean. [VERIFY: fincen_sar_faq_2025_10.txt (structuring ... unlawful under the BSA)] A transaction designed to evade a BSA report is one of the SAR categories above. The mere fact that a deposit is near $10,000 does not by itself require a SAR; the firm must know, suspect or have reason to suspect that the deposits were designed to evade the report. [VERIFY: fincen_sar_faq_2025_10.txt (Question 1: mere presence ... at or near the $10,000 CTR threshold)]

**Worked example.** A customer brings in $7,200 in cash in the morning and $3,300 in cash that afternoon. The day's cash in is 7,200 + 3,300 = 10,500 dollars, which is more than $10,000, so the firm files one CTR. Had the customer said she split the cash "so nothing gets reported," the firm would also be looking at a SAR.

### Practice set: CTRs and structuring (Q12-Q14)

**Q12.** During one business day, a customer deposits $6,000 in cash in the morning and $4,500 in cash in the afternoon. What must the firm do?

A. Nothing, because neither deposit by itself is more than $10,000
B. File a SAR, because any cash deposit over $5,000 is suspicious
C. File a CTR because the day's cash deposits total $10,500
D. File a CTR, but not unless the customer requests one

### Answer key
**Q12: C** — Correct: cash deposits by the same person in one business day are aggregated, and 6,000 + 4,500 = 10,500, which is more than $10,000, so a CTR is required [VERIFY: fincen_ctr_faq.txt (must be aggregated)]. Why not the others: A looks at each deposit alone instead of adding the day's deposits together; B treats the SAR floor as a trigger by itself, when a SAR also needs a reason to suspect the activity; D makes a required report depend on the customer's wishes.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-ctr -->

**Q13.** A firm must file a currency transaction report. Within what period after the transaction is it due?

A. 3 business days
B. 5 business days
C. 10 calendar days
D. 15 calendar days

### Answer key
**Q13: D** — Correct: FinCEN requires every CTR to be filed within 15 calendar days of the reported transaction [VERIFY: fincen_ctr_faq.txt (filed within 15 calendar days)]. Why not the others: A is not a CTR deadline, which is counted in calendar days; B is also not a CTR deadline; C is the ten-business-day window for reporting blocked property to OFAC, recast here as calendar days.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-ctr -->

**Q14.** A customer holding $27,000 in cash asks to deposit $9,000 on each of three days so that "no paperwork gets filed." Which statement is accurate?

A. The plan is lawful because no single deposit is more than $10,000
B. The firm must file a separate CTR for each $9,000 deposit
C. The plan is structuring and is an unlawful attempt to evade CTR reporting
D. The plan becomes acceptable if each deposit goes to a different account

### Answer key
**Q14: C** — Correct: splitting cash into smaller transactions on one or more days for the purpose of evading the CTR requirement is structuring, which is unlawful under the BSA [VERIFY: fincen_sar_faq_2025_10.txt (structuring ... unlawful under the BSA)]. With $27,000 in hand, 3 x 9,000 = 27,000, so the plan moves the whole sum in pieces chosen to stay under the trigger. Why not the others: A ignores that structuring is defined by its purpose, not by the size of each piece; B misapplies the CTR rule, because each day's cash in is $9,000, which does not pass the more-than-$10,000 trigger; D changes only the destination, and spreading the money across accounts does nothing to cure the purpose of evading the report.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-ctr -->

## OFAC and the SDN list (3.2.3) {#ch14-ofac}

The Treasury's Office of Foreign Assets Control, **OFAC**, administers U.S. sanctions programs and publishes the **Specially Designated Nationals and Blocked Persons List**, called the SDN list. It names individuals, entities and groups that OFAC has designated, and it also lists blocked vessels and aircraft. [VERIFY: ofac_sanctions_list_service.txt (SDN list contains the names of individuals, entities and groups)] Property of a person on the list that is in the United States or held by a U.S. person is blocked, and U.S. persons are generally prohibited from dealing with listed persons. [VERIFY: ofac_faq_91_lists.txt (are blocked; generally prohibited from dealing)]

The list is not the whole story. Some sanctions block categories of persons who never appear on it, and under OFAC's **50 Percent Rule** an entity owned 50 percent or more, directly or indirectly, by one or more blocked persons, alone or together, is itself blocked even though it is not listed. [VERIFY: ofac_faq_91_lists.txt (50 Percent Rule: owned individually or in the aggregate)] A firm that blocks property must report it to OFAC within 10 business days of the date the property becomes blocked. [VERIFY: ecfr_31cfr501_603.txt (b)(1) within 10 business days] In practice, a broker-dealer screens new and existing customers, and the parties to their transactions, against the SDN list.

### Practice set: OFAC (Q15-Q17)

**Q15.** What is the SDN list?

A. FinCEN's register of customers named in past suspicious activity reports
B. OFAC's list of individuals and entities whose property is blocked
C. FINRA's list of persons barred from the securities industry
D. The SEC's list of issuers whose stock trading has been suspended

### Answer key
**Q15: B** — Correct: the Specially Designated Nationals and Blocked Persons List is published by OFAC, and the property of those on it that is in the U.S. or held by U.S. persons is blocked [VERIFY: ofac_faq_91_lists.txt (SDN List)]. Why not the others: A invents a FinCEN register, when SARs are confidential and are not published as a list; C describes FINRA disciplinary records, not a sanctions list; D describes SEC trading suspensions, which have nothing to do with OFAC sanctions.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-ofac -->

**Q16.** A broker-dealer matches a new customer to the SDN list and blocks the account's assets. Within what period must the firm report the blocked property to OFAC?

A. 10 business days
B. 15 calendar days
C. 30 calendar days
D. 60 calendar days

### Answer key
**Q16: A** — Correct: a report of blocked property is due within 10 business days from the date the property becomes blocked [VERIFY: ecfr_31cfr501_603.txt (b)(1) within 10 business days]. Why not the others: B is the CTR filing deadline; C is the SAR deadline when a suspect is known; D is the outer SAR limit when no suspect has been identified.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-ofac -->

**Q17.** A corporation applying for an account does not appear on the SDN list, but two persons who are on the list together own 60 percent of it. How does OFAC treat the corporation's property?

A. It is free of restrictions because the corporation itself is not listed
B. Blocked, since listed persons together own 50 percent or more
C. It is blocked if a single listed person owns more than half of it
D. It must be reported on a CTR but is otherwise free of restrictions

### Answer key
**Q17: B** — Correct: under OFAC's 50 Percent Rule, an entity owned 50 percent or more, individually or in the aggregate, by blocked persons is itself blocked whether or not it is listed [VERIFY: ofac_faq_91_lists.txt (50 Percent Rule: owned individually or in the aggregate)]. Why not the others: A treats the list as complete, when the 50 Percent Rule reaches unlisted entities; C ignores that ownership by several blocked persons is added together; D confuses a cash report with sanctions blocking.

<!-- TAG: s3 | OUTLINE: 3.2.3 | TEACH: ch14-ofac -->

## Books and records and how long to keep them (3.2.4) {#ch14-records}

Two SEC rules split the job. **Rule 17a-3** lists the records a broker-dealer must make, such as blotters, ledgers, order memoranda, trade confirmations and customer account records. **Rule 17a-4** says how long each must be preserved. [VERIFY: ecfr_17cfr240_17a_3.txt (a)(1)-(9); ecfr_17cfr240_17a_4.txt (a)-(e)] FINRA Rule 4511 requires members to make and preserve the records those rules and FINRA's own rules require, and it sets a default: a FINRA record with no specified period is kept for at least six years. [VERIFY: finra_rule_4511.txt (b) at least six years]

Learn the periods in groups. Every period below is a minimum, and the 6-year and 3-year groups both keep the first two years in an easily accessible place.

| Period | Records |
|---|---|
| 6 years | Blotters (the daily record of trades, cash and securities movements), general ledgers, each customer's account ledger, and securities position records [VERIFY: ecfr_17cfr240_17a_4.txt (a) not less than 6 years, first two years easily accessible] |
| 3 years | Order memoranda (order tickets), copies of trade confirmations, written customer complaint records, and communications sent and received, including inter-office memos [VERIFY: ecfr_17cfr240_17a_4.txt (b)(1), (b)(4) not less than three years] |
| 6 years after the account closes | Account records on the terms and conditions of opening and maintaining a customer's account [VERIFY: ecfr_17cfr240_17a_4.txt (c) six years after the closing] |
| Life of the firm | Articles of incorporation or partnership, minute books, stock certificate books, and Forms BD with their amendments [VERIFY: ecfr_17cfr240_17a_4.txt (d) life of the enterprise] |
| 3 years after the person leaves | The employment application or questionnaire for each associated person [VERIFY: ecfr_17cfr240_17a_4.txt (e)(1) three years after ... employment ... terminated] |

<!-- FACT-CHECK: table groupings: blotters = 17a-3(a)(1), ledgers (a)(2), customer ledger accounts (a)(3), securities record (a)(5) -> 17a-4(a); order memoranda (a)(6), confirmations (a)(8), complaint records (a)(18) -> 17a-4(b)(1); communications -> (b)(4); employment application (a)(12) -> (e)(1) | ecfr_17cfr240_17a_3.txt (a)(1)-(18); ecfr_17cfr240_17a_4.txt (a), (b) -->

A memory hook: the books that show the firm's money and positions (blotters and ledgers) get six years; the paper that sits around a single trade (the order ticket and the confirmation) gets three; and the documents that show the firm exists at all are kept for as long as it does.

### Practice set: retention periods (Q18-Q21)

**Q18.** Under SEC Rule 17a-4, which of these records must a broker-dealer preserve for at least six years?

A. Its general ledger of assets and liabilities
B. Its memoranda of customer orders, executed or not
C. Its copies of the trade confirmations sent to customers
D. Its copies of communications sent to customers

### Answer key
**Q18: A** — Correct: ledgers reflecting assets, liabilities, income, expense and capital fall in the group kept for not less than six years, the first two easily accessible [VERIFY: ecfr_17cfr240_17a_4.txt (a); ecfr_17cfr240_17a_3.txt (a)(2)]. Why not the others: B, order memoranda, fall in the three-year group; C, trade confirmation copies, also fall in the three-year group; D, communications sent and received, are kept for three years.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-records -->

**Q19.** For at least how long must a broker-dealer preserve its order tickets (memoranda of brokerage orders)?

A. 1 year
B. 2 years
C. 3 years
D. 6 years

### Answer key
**Q19: C** — Correct: order memoranda belong to the three-year group, and the first two of those years must be in an easily accessible place [VERIFY: ecfr_17cfr240_17a_4.txt (b)(1); ecfr_17cfr240_17a_3.txt (a)(6)]. Why not the others: A is shorter than any 17a-4 period for these records; B is only the easily accessible part of the period, not the whole of it; D is the period for blotters and ledgers.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-records -->

**Q20.** A customer closes her account. For at least how long after the closing must the firm keep the records on the terms and conditions of opening and maintaining that account?

A. 1 year after the account closes
B. 2 years after the account closes
C. 3 years after the account closes
D. 6 years after the account closes

### Answer key
**Q20: D** — Correct: account records on the terms and conditions of opening and maintaining an account are kept for not less than six years after the account is closed [VERIFY: ecfr_17cfr240_17a_4.txt (c) six years after the closing]. Why not the others: A is shorter than any 17a-4 period; B is the easily accessible part of the 3- and 6-year periods, not a period of its own; C is the period for order tickets and confirmations.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-records -->

**Q21.** Which records must a broker-dealer keep for the life of the firm?

A. Its articles of incorporation, minute books and Forms BD
B. Its records of written customer complaints against its reps
C. Its daily blotters and its general ledgers
D. Its copies of the trade confirmations sent to customers

### Answer key
**Q21: A** — Correct: the charter documents, minute books, stock certificate books and every Form BD with its amendments are kept for the life of the enterprise and any successor [VERIFY: ecfr_17cfr240_17a_4.txt (d) life of the enterprise]. Why not the others: B, complaint records, are in the three-year group; C, blotters and ledgers, are kept for six years; D, confirmation copies, are kept for three years.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-records -->

## Confirmations, account statements and held mail (3.2.4) {#ch14-statements}

**Confirmations.** SEC Rule 10b-10 requires a broker-dealer to give or send the customer a written notice of each trade **at or before completion of the transaction**. [VERIFY: ecfr_17cfr240_10b_10.txt (a) at or before completion of such transaction] The confirmation shows the date and time of the trade (or says the time is available on written request), the security, the price, and the number of shares or the principal amount. It also states the firm's **capacity**: agent (working for the customer, for another party, or for both) or principal (trading from its own inventory). A firm acting as principal also says whether it makes a market in that security. [VERIFY: ecfr_17cfr240_10b_10.txt (a)(1) The date and time of the transaction; (a)(2)] Rule 10b-10 does not cover U.S. savings bonds or municipal securities; municipal trades are confirmed under MSRB Rule G-15, on the same "at or before completion" timing. [VERIFY: ecfr_17cfr240_10b_10.txt (a) other than U.S. Savings Bonds or municipal securities; msrb_rule_g_15.txt (a)(i) at or before the completion]

**Account statements.** Under FINRA Rule 2231, a firm sends an account statement at least once each calendar quarter to every customer whose account had a securities position, a money balance or any activity since the last statement. The statement describes those positions, balances and activity. [VERIFY: finra_rule_2231.txt (a) not less than once every calendar quarter] It also tells the customer to report any inaccuracy or discrepancy to the firm promptly, and to re-confirm any oral communication in writing to protect the customer's rights. [VERIFY: finra_rule_2231.txt (a) report promptly any inaccuracy or discrepancy]

**Holding customer mail.** A customer who will be away from home can ask the firm to hold her mail. Under FINRA Rule 3150, the firm needs written instructions from the customer that state how long to hold it. A hold longer than three consecutive months, counting earlier requests together, needs an acceptable reason such as safety or security; convenience is not enough. [VERIFY: finra_rule_3150.txt (a)(1) longer than three consecutive months; Convenience is not an acceptable reason] The firm must also tell the customer in writing about other ways to follow the account, such as email or the firm's website, get the customer's confirmation that she received that information, and check at reasonable intervals that the instructions still apply. While mail is held, the firm must still be able to reach the customer promptly with important account information. [VERIFY: finra_rule_3150.txt (a)(2), (a)(3), (b)]

### Practice set: confirmations, statements and mail (Q22-Q24)

**Q22.** A customer buys shares of a listed stock through a broker-dealer. Under SEC Rule 10b-10, when must the firm give or send the customer a written confirmation of the trade?

A. Within 15 days after the end of the month in which the trade occurred
B. With the customer's next quarterly account statement
C. On settlement date, if the customer asks for one
D. At or before completion of the transaction

### Answer key
**Q22: D** — Correct: Rule 10b-10 requires written notice of the trade at or before completion of the transaction [VERIFY: ecfr_17cfr240_10b_10.txt (a) at or before completion of such transaction]. Why not the others: A invents a monthly lag that the rule does not allow; B folds the confirmation into the periodic statement, which is a separate document; C makes a required notice depend on the customer's request.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-statements -->

**Q23.** Which item must appear on a customer's trade confirmation under SEC Rule 10b-10?

A. The registered representative's share of the commission
B. The broker-dealer's current net capital figure
C. Whether the firm acted as agent or as principal
D. The firm's research rating on the security

### Answer key
**Q23: C** — Correct: the confirmation must state the firm's capacity, that is, whether it acted as agent for the customer or someone else, or as principal for its own account [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2) Whether the broker or dealer is acting as agent]. Why not the others: A is an internal payout figure that the rule does not ask the firm to print; B is a firm financial figure, not a term of the customer's trade; D is a research opinion, not trade information.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-statements -->

**Q24.** A customer asks her broker-dealer to hold her mail for five months while she travels, and in her written request she gives convenience as the reason. Under FINRA Rule 3150, what is the problem with the request?

A. A firm may hold a customer's mail for no more than 30 days at a time
B. Holds over three months need an acceptable reason, and convenience is not one
C. A firm must get FINRA's approval before it holds a customer's mail
D. A customer must cancel each of her open orders before any hold of her mail can begin

### Answer key
**Q24: B** — Correct: a hold longer than three consecutive months requires an acceptable reason, such as safety or security, and Rule 3150 says convenience is not one [VERIFY: finra_rule_3150.txt (a)(1) Convenience is not an acceptable reason]. Why not the others: A invents a 30-day cap, when holds of up to three months need no special reason; C adds a FINRA approval step, when the rule relies on the customer's written instructions; D invents a condition about open orders that Rule 3150 does not contain.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-statements -->

## Customer protection and custody of assets (3.2.4) {#ch14-custody}

SEC Rule 15c3-3, the **customer protection rule**, keeps customer assets apart from the firm's own business. It has two main parts. [VERIFY: ecfr_17cfr240_15c3_3.txt (b)(1) physical possession or control; (e)(1) Special Reserve Bank Account]

- **Possession or control of securities.** A broker-dealer must promptly get, and then hold onto, possession or control of the fully paid and excess margin securities it carries for customers. [VERIFY: ecfr_17cfr240_15c3_3.txt (b)(1) fully-paid securities and excess margin securities] A fully paid security is one the customer has paid for in full. Excess margin securities are the margin-account securities whose market value is above 140 percent of the customer's debit balance, the part the firm does not need as collateral for the loan. [VERIFY: ecfr_17cfr240_15c3_3.txt (a)(5) in excess of 140 percent of the total of the debit balances; (a)(3) fully paid securities]
- **The reserve account.** A broker-dealer must maintain a "Special Reserve Bank Account for the Exclusive Benefit of Customers" and deposit into it the amount a reserve formula requires. The formula compares what the firm owes its customers (credits, such as free cash balances) with what customers owe the firm (debits, such as margin loans), so that customer cash is not used to run the firm's business. [VERIFY: ecfr_17cfr240_15c3_3.txt (e)(1) Special Reserve Bank Account for the Exclusive Benefit of Customers]

<!-- FACT-CHECK: reserve formula compares credits owed to customers with debits owed by customers; net excess of credits kept in the reserve account | ecfr_17cfr240_15c3_3.txt l.494-496 (Total Credits exceed Total Debits ... net amount ... maintained in the Customer Reserve Bank Account) -->

If a firm fails anyway, the Securities Investor Protection Corporation (SIPC) steps in for customers up to set limits; Chapter 2 covers what SIPC protects in [SIPC and the FDIC](#ch02-sipc-fdic).

### Practice set: customer protection (Q25-Q26)

**Q25.** Under SEC Rule 15c3-3, which securities must a broker-dealer promptly obtain and keep in its physical possession or control?

A. Securities it holds in its own proprietary trading account
B. Securities a customer has pledged to secure an unpaid margin loan
C. Customers' fully paid securities and excess margin securities
D. Securities registered in the customer's name at the transfer agent

### Answer key
**Q25: C** — Correct: the customer protection rule requires a firm to promptly obtain and then maintain possession or control of all fully paid and excess margin securities it carries for customers [VERIFY: ecfr_17cfr240_15c3_3.txt (b)(1)]. Why not the others: A is the firm's own inventory, which the rule does not wall off for customers; B is collateral for a margin loan, which the firm may use within limits, unlike the excess above that amount; D describes securities the firm does not carry for the customer at all.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-custody -->

**Q26.** What is the purpose of a broker-dealer's Special Reserve Bank Account for the Exclusive Benefit of Customers?

A. To pay the firm's annual assessments to SIPC
B. To set aside, for customers' benefit, money the firm owes them
C. To hold the minimum net capital the firm needs to stay in business
D. To hold customer property that has been blocked under OFAC sanctions

### Answer key
**Q26: B** — Correct: Rule 15c3-3 requires the firm to keep a special reserve bank account for the exclusive benefit of customers and to deposit the amount its reserve formula requires, which measures what it owes customers net of what they owe it [VERIFY: ecfr_17cfr240_15c3_3.txt (e)(1) Special Reserve Bank Account; (e) to the extent Total Credits exceed Total Debits]. Why not the others: A confuses customer protection with the firm's funding of SIPC; C describes the separate net capital requirement; D mixes in sanctions blocking, which has its own reporting rules.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-custody -->

## Business continuity plans (3.2.4) {#ch14-bcp}

FINRA Rule 4370 requires every member to create and maintain a written **business continuity plan (BCP)** setting out its procedures for an emergency or significant business disruption. The procedures must be designed so the firm can keep meeting its obligations to customers, and they must address its relationships with other broker-dealers and counterparties. The plan must be given promptly to FINRA staff on request. [VERIFY: finra_rule_4370.txt (a) made available promptly upon request to FINRA staff]

- **Review.** The plan is updated after any material change to the firm's operations, structure, business or location, and reviewed every year. [VERIFY: finra_rule_4370.txt (b) annual review]
- **Contents.** The elements can be tailored to the firm's size and needs, but at a minimum the plan addresses data backup and recovery, mission critical systems, financial and operational assessments, alternate communications with customers and with employees, an alternate physical location for employees, the effect on critical business constituents, banks and counterparties, regulatory reporting, communications with regulators, and how customers will get prompt access to their funds and securities if the firm cannot continue its business. A category that does not apply may be left out, but the plan must record why. [VERIFY: finra_rule_4370.txt (c)(1)-(10) Data back-up and recovery; rationale for not including such category]
- **Approval.** A member of senior management who is also a registered principal approves the plan and conducts the annual review. [VERIFY: finra_rule_4370.txt (d) registered principal]
- **Customer disclosure.** The firm tells customers how its plan addresses a future significant business disruption and how it would respond to events of varying scope. At a minimum, the disclosure is given in writing at account opening, posted on the firm's website if it has one, and mailed on request. [VERIFY: finra_rule_4370.txt (e) disclose to its customers how its business continuity plan]
- **Emergency contacts.** The firm reports two emergency contact persons to FINRA; at least one must be a member of senior management and a registered principal. [VERIFY: finra_rule_4370.txt (f)(1) two associated persons]

### Practice set: business continuity (Q27-Q28)

**Q27.** Under FINRA Rule 4370, who must approve a member firm's business continuity plan?

A. A member of senior management who is a registered principal
B. FINRA staff, before the plan takes effect
C. The firm's clearing firm, if it uses one
D. A majority of the firm's customers

### Answer key
**Q27: A** — Correct: the plan is approved by a designated member of senior management who is also a registered principal, and that person conducts the annual review [VERIFY: finra_rule_4370.txt (d) Members must designate a member of senior management]. Why not the others: B gives FINRA an approval role, when the rule only requires the plan to be available to FINRA staff on request; C names a counterparty the plan must address, not the person who approves it; D invents a customer vote that the rule does not mention.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-bcp -->

**Q28.** How must a member firm tell customers about its business continuity plan under FINRA Rule 4370?

A. By mailing each customer a full copy of the plan once a year
B. It need not tell them, because the plan goes to FINRA alone
C. By printing the address of its backup site on each trade confirmation
D. In writing at account opening, on its website, and by mail on request

### Answer key
**Q28: D** — Correct: the firm discloses how its plan addresses a significant business disruption in writing at account opening, posts the disclosure on its website if it has one, and mails it to customers who ask [VERIFY: finra_rule_4370.txt (e) disclose to its customers how its business continuity plan]. Why not the others: A replaces a disclosure of how the plan works with an annual mailing of the full plan, which the rule does not require; B ignores the customer disclosure duty; C invents a confirmation requirement.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-bcp -->

## Privacy: Regulation S-P (3.2.4) {#ch14-privacy}

The SEC's Regulation S-P governs how broker-dealers, investment companies and registered investment advisers treat **nonpublic personal information** about consumers, and how they safeguard customer information. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.1 governs the treatment of nonpublic personal information)] It protects individuals who obtain financial services for personal, family or household purposes, not companies. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.1(b) applies only to ... individuals)]

**What is protected.** Nonpublic personal information is personally identifiable financial information: what a consumer gives the firm to get a product or service, what the firm learns from the consumer's transactions, and what it otherwise obtains in serving the consumer. Account balances and payment history are examples. Information that is publicly available is generally not covered, unless it is part of a list built from nonpublic data, such as a list of names and addresses pulled using account numbers. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.3(u) A consumer provides to you to obtain a financial product or service; 248.3(t)(3) derived in whole or in part using personally identifiable financial information)]

**Consumers and customers.** A consumer is an individual who gives the firm personal information in seeking brokerage or advisory services, whether or not an account is opened. A customer is a consumer with a continuing relationship, such as an account. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.3 consumer; customer relationship)] The difference matters for notices.

**Privacy notices.**

- **Initial notice.** A customer gets a clear privacy notice no later than when the customer relationship is established, as when the account opens. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.4 not later than when you establish a customer relationship)]
- **Annual notice.** The firm then gives the customer a notice at least once in any 12 consecutive months while the relationship lasts, but not to a former customer. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.5(a) at least once in any period of 12 consecutive months)] A firm may skip the annual notice if it shares nonpublic personal information with nonaffiliated third parties only under the rule's exceptions and has not changed its sharing policies since its last notice. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.5(e) exception to annual privacy notice requirement)]
- **Opt out.** Outside those exceptions, before a firm discloses a consumer's nonpublic personal information to a nonaffiliated third party, it must give the consumer an opt-out notice and a reasonable opportunity to opt out. Mailing the notices and allowing 30 days to respond by mail, toll-free number or other reasonable means is the rule's example of a reasonable opportunity. [VERIFY: ecfr_17cfr248_subpart_a.txt (248.10(a)(3)(i) within 30 days after the date you mailed the notices)]

**Safeguards and disposal.** Every covered firm must have written policies and procedures with administrative, technical and physical safeguards to protect customer information (the **safeguards rule**), and it must dispose of consumer information properly (the **disposal rule**). [VERIFY: ecfr_17cfr248_subpart_a.txt (248.30(a) administrative, technical, and physical safeguards); sec_reg_sp_2024_fact_sheet.txt (safeguards rule; disposal rule)]

**The 2024 amendments.** On May 15, 2024, the SEC adopted amendments to Regulation S-P. [VERIFY: sec_reg_sp_2024_fact_sheet.txt (adopted amendments on May 15, 2024)] At outline depth, they add three things.

1. An **incident response program**, as part of the safeguards policies, built to spot incidents in which someone gets into customer information or uses it without authorization, and to respond and recover, with oversight of the firm's service providers.
2. **Customer notification.** When it is known or reasonably likely that someone accessed or used a person's sensitive customer information without authorization, that person must be notified as soon as practicable, and not later than 30 days after the firm becomes aware of the incident. The notice can be delayed only at the request of the U.S. Attorney General on national security or public safety grounds, and it is not required if the firm determines the information is not reasonably likely to be used to cause substantial harm or inconvenience. [VERIFY: sec_reg_sp_2024_fact_sheet.txt (not later than 30 days); ecfr_17cfr248_subpart_a.txt (248.30(a)(4)(iii) Attorney General delay)]
3. **Records and scope.** Firms must keep written records of their compliance with the safeguards and disposal rules, and both rules now reach transfer agents. [VERIFY: sec_reg_sp_2024_fact_sheet.txt (make and maintain written records documenting compliance; transfer agents registered)]

Larger firms had to comply by December 3, 2025, and smaller firms by June 3, 2026, so both dates have passed and the amended rule now applies to all covered firms. [VERIFY: sec_reg_sp_2024_fact_sheet.txt (18 months ... 24 months after publication in the Federal Register); ecfr_17cfr248_subpart_a.txt (89 FR 47786, June 3, 2024)] If an exam item describes the incident response program or the breach notice, treat them as current requirements.

<!-- FACT-CHECK: compliance dates derived: Federal Register publication June 3, 2024 (eCFR amendment citation 89 FR 47786) + 18 months = December 3, 2025; + 24 months = June 3, 2026 | sec_reg_sp_2024_fact_sheet.txt l.96-98; ecfr_17cfr248_subpart_a.txt (source note at 248.5) -->

### Practice set: Regulation S-P (Q29-Q32)

**Q29.** Under Regulation S-P, which of these is nonpublic personal information about a brokerage customer?

A. A street address that appears in a public property record and is not linked to the firm
B. Aggregate trading statistics for the firm with no personal identifiers
C. Information about a corporate client's institutional account
D. The customer's account balance and payment history with the firm

### Answer key
**Q29: D** — Correct: information the firm obtains from a consumer's transactions, such as account balances and payment history, is personally identifiable financial information and therefore nonpublic personal information [VERIFY: ecfr_17cfr248_subpart_a.txt (248.3(u) account balance information, payment history)]. Why not the others: A is publicly available information that has not been tied to the firm's customer list; B is aggregate data with no personal identifiers, which the definition excludes; C concerns a company, and Regulation S-P protects individuals who obtain services for personal, family or household purposes.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-privacy -->

**Q30.** An individual opens a new brokerage account. Under Regulation S-P, when must the firm give her its initial privacy notice?

A. Within 30 days after the account is opened
B. Within 12 months after the account is opened
C. No later than when the customer relationship is established
D. When the firm first shares her information with an affiliate

### Answer key
**Q30: C** — Correct: an individual who becomes a customer must get the initial privacy notice not later than when the customer relationship is established [VERIFY: ecfr_17cfr248_subpart_a.txt (248.4(a)(1))]. Why not the others: A borrows the 30-day opt-out example, which is a response window for the consumer, not a delivery deadline; B is the annual-notice cycle, which follows the initial notice; D ties the notice to a sharing event, when the duty arises when the relationship begins.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-privacy -->

**Q31.** A broker-dealer learns that customers' sensitive information has been, or is reasonably likely to have been, accessed without authorization. Absent a delay requested by the U.S. Attorney General, under the amended Regulation S-P what is the latest it may notify affected individuals?

A. 30 days after becoming aware of the incident
B. 60 days after becoming aware of the incident
C. 90 days after becoming aware of the incident
D. 120 days after becoming aware of the incident

### Answer key
**Q31: A** — Correct: the 2024 amendments require notice as soon as practicable, and not later than 30 days after the firm becomes aware of the unauthorized access or use [VERIFY: sec_reg_sp_2024_fact_sheet.txt (not later than 30 days)]. Why not the others: B is double the deadline; C is triple the deadline; D is four times the deadline the amendments set.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-privacy -->

**Q32.** Outside the rule's exceptions, a broker-dealer wants to share a consumer's nonpublic personal information with a nonaffiliated marketing company. Under Regulation S-P, what must the firm do first?

A. Obtain the consumer's signed and notarized consent to the sharing
B. Give the consumer notice and a reasonable opportunity to opt out
C. File a notice of the planned disclosure with the SEC
D. Wait until it has sent the consumer an annual privacy notice

### Answer key
**Q32: B** — Correct: before disclosing nonpublic personal information to a nonaffiliated third party, the firm must give the consumer the required notices and a reasonable opportunity to opt out of the disclosure [VERIFY: ecfr_17cfr248_subpart_a.txt (248.10(a)(1) reasonable opportunity, before you disclose the information to the nonaffiliated third party)]. Why not the others: A sets an opt-in consent standard, when Regulation S-P uses an opt-out; C invents an SEC filing; D treats the annual notice as the trigger, when the opt-out notice and chance to respond must come before the disclosure.

<!-- TAG: s3 | OUTLINE: 3.2.4 | TEACH: ch14-privacy -->
