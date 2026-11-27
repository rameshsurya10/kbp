# Chapter 10: Trust Fund Recovery Penalty, Account Adjustments, Refund Claims and Abatement

<!-- drafting-notes: Domain d3, 36 items (3.4 x8, 3.5 x8, 3.6 x10, 3.7 x10; PLAN.md sections 3-4). Drafted 2026-11-25 per WRITER-BRIEF.md by the d3 lane. Rules read in tools/refcache: IRC 6213(b), 6402, 6404, 6501(d), 6511, 6513, 6532, 6601, 6621, 6651, 6672; Treas. Reg. 301.6404-2; IRM 4.13.1, 5.7.3, 5.7.4, 20.2.7; Pub 594; Forms 56, 1310, 843 and 1040-X instructions; irs.gov first-time-abate/AEP and reasonable-cause pages (fetched 2026-11-25; AEP taught only as the page states it, dated "begins summer 2026"). 2026 amounts: Rev. Proc. 2025-32 section 4.52 (minimum failure-to-file addition, returns required to be filed in 2027); interest rate printed with its quarter and given in stems. Every computed answer and every date step re-run in python (FACT-CHECK rows). No GAP row printed; no new sources cached. Ledger: sme/10-tfrp-refunds-abatement.md. -->

This chapter covers what happens to an account after the tax is on the books: a business owner who learns the payroll taxes the company never paid are now personally his, a client who wants to reverse an audit assessment, an executor who needs a decedent's refund, a taxpayer who overpaid three years ago, and a client who wants a penalty taken off. Each has a form, a deadline and a standard of proof, and the exam tests all three.

Everything here reflects tax year 2026 rules as Part 3 tests them. Treat the scenarios as practice for the exam rather than guidance on a client's own case, and check the current forms and IRM before you file anything.

## The trust fund recovery penalty (3.4) {#ch10-tfrp}

An employer withholds income tax and the employee's share of social security and Medicare tax from each paycheck. Those amounts are **trust fund taxes**: the income tax, social security tax and Medicare tax withheld from employees' wages [VERIFY: p594 (About trust fund taxes)], held "in trust" for the government until deposited. When a business keeps that money and spends it elsewhere, section 6672 lets the IRS collect it from the people behind the business.

**The amount.** The penalty equals the full amount of tax the person failed to collect or pay over, or tried to evade [VERIFY: usc26_6672 ((a))]. For payroll, that is the **trust fund portion**: withheld income tax plus the employee's share of social security and Medicare [VERIFY: irm_5_7_4 (5.7.4.3.1)]. The employer's own matching share is the non-trust fund portion [VERIFY: irm_5_7_4 (5.7.4.3.1)] and is not part of the penalty, and neither are the business's penalties.

**Worked example.** For one quarter a company withheld 12,300 of income tax and 4,900 of employee social security and Medicare tax, owed a matching employer share of 4,900, and was charged deposit penalties. The trust fund recovery penalty (TFRP) is 12,300 + 4,900 = 17,200.

**Two tests: responsible and willful.**

- **Responsible.** Responsibility is a matter of status, duty and authority [VERIFY: irm_5_7_3 (5.7.3.4.1)]. The IRS looks at who could decide which creditors were paid [VERIFY: irm_5_7_3 (5.7.3.4.1)], who signed checks and returns, who controlled payroll and who hired and fired. A title alone does not decide it; a bookkeeper who pays bills only as directed may not be responsible, while an owner who chooses to pay rent and suppliers instead of the IRS usually is.
- **Willful.** A willful failure is intentional, deliberate or reckless rather than accidental [VERIFY: irm_5_7_3 (5.7.3.4.2)], and the IRS does not have to prove a bad motive [VERIFY: irm_5_7_3 (5.7.3.4.2)]. Paying other creditors after learning the taxes are unpaid is the classic proof.

**More than one responsible person.** Any responsible person can be held for the whole unpaid trust fund amount (joint and several liability) [VERIFY: irm_5_7_3 (5.7.3.1.1)], but the IRS collects it a single time [VERIFY: irm_5_7_3 (5.7.3.1.1)]. A person who pays more than a proportionate share may recover the excess from the others [VERIFY: usc26_6672 ((d))], in a separate proceeding. An unpaid, volunteer board member of a tax-exempt organization who serves in an honorary capacity, stays out of day-to-day and financial operations, and has no actual knowledge of the failure [VERIFY: usc26_6672 ((e))] is not liable, unless that would leave nobody liable.

**Procedure.** The IRS proposes the penalty with Letter 1153 and Form 2751 [VERIFY: p594 (Trust Fund Recovery Penalty)]. The preliminary notice must precede the notice and demand of the penalty by at least 60 days [VERIFY: usc26_6672 ((b)(2))]. The person has 60 days from the date of Letter 1153 to appeal to Appeals [VERIFY: p594 (Trust Fund Recovery Penalty)]. The IRS can assess the penalty whether or not the company is still in business [VERIFY: p594 (Trust Fund Recovery Penalty)]. When the letter is sent in time, the assessment period stays open until the later of 90 days after the letter was mailed [VERIFY: usc26_6672 ((b)(3)(A))] or, after a timely protest, 30 days after the final administrative determination [VERIFY: usc26_6672 ((b)(3)(B))].

**Paying and contesting.** Because the TFRP is divisible (one employee's withholding for one quarter at a time), a person can pay a small part, file a claim for refund and sue for it. If, within 30 days after notice and demand [VERIFY: usc26_6672 ((c)(1))], the person pays that minimum amount, files a refund claim and posts a bond of 1½ times the unpaid balance [VERIFY: usc26_6672 ((c)(3))], the IRS may not levy for the rest while the suit is pending. A refund or abatement claim for the TFRP goes on Form 843 [VERIFY: i843 (Purpose of Form)].

**Designating payments.** When a business makes a voluntary payment, it may designate it to the trust fund portion. The payment must be voluntary [VERIFY: irm_5_7_4 (5.7.4.4)], and the designation must be in writing, specific, and given when the payment is made [VERIFY: irm_5_7_4 (5.7.4.4)]. Undesignated payments are applied to the non-trust fund portion first, which leaves the responsible people exposed. Telling a struggling client to designate is one of the most useful things a representative can do.

### Practice set: the trust fund recovery penalty (Q1-Q8)

**Q1.** For one quarter, a company your client controls withheld $18,400 of federal income tax and $7,650 of employee social security and Medicare tax from wages, owes a $7,650 employer share, and was charged $1,900 of deposit penalties. None of it was paid. If the IRS asserts the trust fund recovery penalty against your client for that quarter, what is the amount?

A. $18,400
B. $26,050
C. $33,700
D. $35,600

<!-- FORMAT: direct -->

### Answer key
**Q1: B** — Correct: the penalty equals the unpaid trust fund portion, which is withholding plus the employee share of FICA [VERIFY: irm_5_7_4 (5.7.4.3.1)]: 18,400 + 7,650 = 26,050 [VERIFY: usc26_6672 ((a))]. Why not the others: A counts the withheld income tax but leaves out the employee's share of social security and Medicare; C adds the employer's matching share, which is not a trust fund tax: 26,050 + 7,650 = 33,700; D adds both the employer share and the business's deposit penalties: 33,700 + 1,900 = 35,600.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q2.** A corporation has unpaid payroll taxes. Which person is most likely to be a responsible person for trust fund recovery penalty purposes?

A. An outside investor who owns 10 percent of the stock but takes no part in running the business
B. A payroll clerk who prepares checks that the president must approve and sign
C. A new office manager hired after the quarters in question had closed
D. The president, who decides each month which creditors the company pays

<!-- FORMAT: direct -->

### Answer key
**Q2: D** — Correct: responsibility is a matter of status, duty and authority [VERIFY: irm_5_7_3 (5.7.3.4.1)], and authority to decide which creditors will be paid is a key indicator [VERIFY: irm_5_7_3 (5.7.3.4.1)]. Why not the others: A equates ownership with the status, duty and authority the IRS looks for; B describes someone with no authority over which creditors are paid; C ignores that responsibility is judged for the periods when the taxes went unpaid.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q3.** For the trust fund recovery penalty, a responsible person acts willfully when that person

A. Knowingly pays other creditors ahead of the IRS, even with no bad motive
B. Intends to cheat the government out of the withheld taxes for personal gain
C. Signs the quarterly payroll tax return, whether or not the person knew of the unpaid balance
D. Is convicted of a payroll tax crime in a federal court

<!-- FORMAT: incomplete -->

### Answer key
**Q3: A** — Correct: willfulness covers knowing, deliberate or reckless conduct as opposed to an accident [VERIFY: irm_5_7_3 (5.7.3.4.2)], and it needs no bad motive [VERIFY: irm_5_7_3 (5.7.3.4.2)]. Why not the others: B adds an evil-intent requirement that the willfulness test does not contain; C treats signing a return as enough by itself, without knowledge or reckless disregard; D confuses the civil willfulness standard with a criminal conviction.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q4.** Your client receives Letter 1153 proposing a trust fund recovery penalty. She disagrees and wants Appeals to consider her case. Her appeal is due within

A. 30 days from the date of the letter
B. 45 days from the date of the letter
C. 60 days from the date of the letter
D. 90 days from the date the letter was mailed

<!-- FORMAT: incomplete -->

### Answer key
**Q4: C** — Correct: Publication 594 gives 60 days from the date of Letter 1153 to appeal [VERIFY: p594 (Trust Fund Recovery Penalty)]. Why not the others: A uses the 30-day period that follows many examination reports; B uses the advance notice period for third-party contacts; D uses the Tax Court petition period for a notice of deficiency.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q5.** The IRS mailed a Letter 1153 to your client before the assessment period for the trust fund recovery penalty ran out, and your client filed a timely protest. The assessment period for that penalty will not expire before the later of 90 days after the letter was mailed or

A. 1 year after the IRS receives the protest
B. 30 days after a final administrative determination on the protest
C. 60 days after the IRS makes a final administrative determination on the protest
D. The date the company files its final payroll return

<!-- FORMAT: incomplete -->

### Answer key
**Q5: B** — Correct: section 6672(b)(3) holds the period open until the later of 90 days after mailing [VERIFY: usc26_6672 ((b)(3)(A))] or 30 days after a final administrative determination on a timely protest [VERIFY: usc26_6672 ((b)(3)(B))]. Why not the others: A borrows the one-year equivalent hearing window; C uses the 60-day appeal window instead of the 30-day period in section 6672(b)(3); D replaces the statutory extension with a date the statute does not use.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q6.** Two officers were each assessed the full $40,000 trust fund recovery penalty for the same company. Your client paid the entire $40,000; the other officer paid nothing. What right does your client have?

A. To no recovery, because joint and several liability bars claims between responsible persons
B. To have the IRS collect the penalty a second time from the other officer and pay it to her
C. To recover her excess payment from the other officer in a separate case
D. To a refund from the IRS of half of what she paid

<!-- FORMAT: direct -->

### Answer key
**Q6: C** — Correct: section 6672(d) lets a person who paid recover the excess over a proportionate share from others liable [VERIFY: usc26_6672 ((d))], in a proceeding separate from the IRS collection case. Why not the others: A overlooks the statutory right of contribution; B ignores that the IRS collects the trust fund amount only once; D is wrong because each person is liable for the full amount, so the IRS owes no refund.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q7.** All of the following statements about the trust fund recovery penalty are correct **EXCEPT**:

A. The penalty includes the employer's matching share of FICA tax
B. Each responsible person is liable for the entire unpaid trust fund amount
C. The IRS may assert the penalty even if the business is still operating
D. The IRS collects the unpaid trust fund amount a single time

<!-- FORMAT: except -->

### Answer key
**Q7: A** — Correct: the employer's share of FICA is the non-trust fund portion [VERIFY: irm_5_7_4 (5.7.4.3.1)], so it is not part of the penalty; the other three statements are correct [VERIFY: irm_5_7_3 (5.7.3.1.1)] [VERIFY: irm_5_7_3 (5.7.3.1.1)] [VERIFY: p594 (Trust Fund Recovery Penalty)]. Why not the others: B is correct: liability is joint and several; C is correct under Publication 594; D is correct under the IRM.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

**Q8.** A client's business is behind on payroll taxes and can make a $15,000 voluntary payment this month. Why should you advise the business to designate the payment in writing?

A. So the business avoids filing its quarterly payroll returns
B. So the IRS treats the payment as an offer in compromise of the whole balance
C. So the IRS applies it to the employer's share, which is collected first from the officers
D. So it reduces the trust fund amount the owners could owe personally

<!-- FORMAT: direct -->

### Answer key
**Q8: D** — Correct: a voluntary payment may be designated if the designation is specific, in writing and made when paid [VERIFY: irm_5_7_4 (5.7.4.4)]; undesignated payments go first to the non-trust fund portion [VERIFY: irm_5_7_4 (5.7.4.3.1)], leaving the trust fund amount for which officers can be liable. Why not the others: A treats a payment designation as a substitute for filing; B confuses a designated payment with an offer; C reverses the rule: undesignated payments already go to the employer share, which is not collectible through the TFRP.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch10-tfrp -->

## Adjusting an assessed account: abatements and refund offsets (3.5) {#ch10-adjustments}

**Abatement.** The IRS may abate the unpaid part of an assessment that is excessive or was assessed after the limitation period [VERIFY: usc26_6404 ((a))], or that was erroneously or illegally assessed [VERIFY: usc26_6404 ((a)(3))]. It may also abate small balances when collection costs would not justify collecting [VERIFY: usc26_6404 ((c))]. But a taxpayer may **not** file a claim to abate an assessment of income, estate or gift tax [VERIFY: usc26_6404 ((b))]. For an unpaid income tax assessment the client disagrees with, the routes are an audit reconsideration (below), or paying and filing a claim for refund.

**Math error assessments are different.** When the IRS assesses tax from a mathematical or clerical error on the return, the notice is not a notice of deficiency. The client may request abatement within 60 days after the notice is sent [VERIFY: usc26_6213 ((b)(2)(A))], and the IRS must abate; if it still thinks the tax is owed, it must use deficiency procedures.

**Refund offsets.** The IRS may credit an overpayment, with interest, against any federal tax the same person owes [VERIFY: usc26_6402 ((a))]. The overpayment is also reduced for:

- past-due child support certified by a state [VERIFY: usc26_6402 ((c))], which is taken before any other reduction [VERIFY: usc26_6402 ((c))] and before a credit to future tax;
- debts owed to federal agencies [VERIFY: usc26_6402 ((d))];
- past-due state income tax obligations; and
- certain unemployment compensation debts [VERIFY: usc26_6402 ((f))].

No federal court may hear a suit to stop or review a child support, agency, state tax or unemployment offset [VERIFY: usc26_6402 ((g))]; the client's dispute is with the agency or state that received the money. When a joint refund is taken for one spouse's separate debt, the other spouse claims a share on Form 8379, Injured Spouse Allocation [VERIFY: i843 (Do not use Form 843 when you must use a different tax form)].

## Audit reconsideration (3.5) {#ch10-audit-recon}

An **audit reconsideration** is the IRS process for re-evaluating a prior audit that assessed additional tax that remains unpaid [VERIFY: irm_4_13_1 (4.13.1.2)] (or reversed a credit). It is also how a taxpayer contests a substitute for return by filing an original delinquent return [VERIFY: irm_4_13_1 (4.13.1.2)]. Under IRM 4.13.1, the client must:

- have filed a tax return [VERIFY: irm_4_13_1 (4.13.1.2.1)];
- have an assessment that remains unpaid (or credits reversed that are in dispute);
- identify the adjustments being disputed; and
- provide new information for the audited issues not considered in the original examination [VERIFY: irm_4_13_1 (4.13.1.2.1)], unless the IRS made a computational or processing error [VERIFY: irm_4_13_1 (4.13.1.2.1)].

If the assessment is fully paid, the client does not qualify for reconsideration but may file a claim for refund [VERIFY: irm_4_13_1 (4.13.1.3.1)]. The IRS will not reopen a case decided by the Tax Court [VERIFY: irm_4_13_1 (4.13.1.4.5)], a closing agreement [VERIFY: irm_4_13_1 (4.13.1.4.5)], or an Appeals mutual-concession settlement on Form 870-AD [VERIFY: irm_4_13_1 (4.13.1.4.5)].

## Representing a decedent (3.5) {#ch10-decedent}

- **Form 56, Notice Concerning Fiduciary Relationship** [VERIFY: f56 (Form title)], tells the IRS that an executor, administrator or other fiduciary now acts for the taxpayer, so notices go to the right person. Part II of the form is used to revoke or end the notice [VERIFY: f56 (Part II)].
- **Form 1310** claims a refund due a deceased taxpayer [VERIFY: f1310 (Purpose of Form)]. It is not needed by a surviving spouse filing an original or amended joint return [VERIFY: f1310 (Who Must File)], or by a court-appointed personal representative filing the original return with a copy of the court certificate.
- **Prompt assessment.** For income tax returns of a decedent or the estate, the executor may make a written request for prompt assessment; the IRS must then assess within 18 months after the request [VERIFY: usc26_6501 ((d))] rather than the usual 3 years, so the estate can be distributed with less risk.

### Practice set: account adjustments, reconsideration and decedents (Q9-Q16)

**Q9.** An examination assessed $9,800 of additional 2024 income tax against your client, who has paid none of it. He has new receipts the examiner never saw. He asks you to file Form 843 to abate the assessment. What is your best advice?

A. Wait for the collection statute to expire, because nothing else can reduce the assessment
B. File Form 1040-X for 2024, because an amended return is the way to reduce an exam assessment
C. File Form 843, because Form 843 covers abatement of any assessed tax
D. Request an audit reconsideration with the new receipts instead

<!-- FORMAT: direct -->

### Answer key
**Q9: D** — Correct: a taxpayer may not file a claim for abatement of income tax [VERIFY: usc26_6404 ((b))], and an unpaid exam assessment with new information not considered in the audit qualifies for audit reconsideration [VERIFY: irm_4_13_1 (4.13.1.2)] [VERIFY: irm_4_13_1 (4.13.1.2.1)]. Why not the others: A overlooks the remedies that do exist; B skips the reconsideration process built for unpaid exam assessments with new information; C ignores that no claim for abatement of an income tax assessment may be filed.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-audit-recon -->

**Q10.** Your client receives a math error notice increasing her tax. She believes the IRS misread her return. She may request abatement of the math error assessment within

A. 30 days after the notice is sent
B. 60 days after the notice is sent
C. 90 days after the notice is sent
D. 150 days after the notice is sent

<!-- FORMAT: incomplete -->

### Answer key
**Q10: B** — Correct: section 6213(b)(2)(A) allows a request for abatement within 60 days after the math error notice is sent [VERIFY: usc26_6213 ((b)(2)(A))]. Why not the others: A uses the period common to examination letters; C uses the period for petitioning the Tax Court after a notice of deficiency; D uses the petition period for a notice of deficiency addressed outside the United States.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-adjustments -->

**Q11.** A client's 2025 overpayment is $3,000. A state has certified $1,200 of past-due child support, and the client owes $900 of 2023 federal income tax. Which reduction does the IRS apply first?

A. The past-due child support
B. Neither, because the client chose to apply the overpayment to 2026 estimated tax
C. The 2023 federal income tax
D. Whichever debt is older

<!-- FORMAT: direct -->

### Answer key
**Q11: A** — Correct: section 6402(c) applies the past-due support reduction before any other reduction allowed by law [VERIFY: usc26_6402 ((c))] [VERIFY: usc26_6402 ((c))]. Why not the others: B ignores that the support reduction comes before a credit to future tax; C puts the tax credit ahead of the child support reduction, which the statute applies first; D invents an age-of-debt rule the statute does not contain.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-adjustments -->

**Q12.** All of the following statements about refund offsets are correct **EXCEPT**:

A. A spouse may claim her share of a joint refund taken for the other spouse's debt on Form 8379
B. An overpayment may be reduced by certain unemployment compensation debts
C. A client may sue the IRS in federal court to undo an agency-debt offset
D. An overpayment may be credited against any federal tax the same person owes

<!-- FORMAT: except -->

### Answer key
**Q12: C** — Correct: no federal court may hear an action to restrain or review an offset for a federal agency debt [VERIFY: usc26_6402 ((g))]; the client's remedy is against the agency. The other three statements are correct [VERIFY: usc26_6402 ((a))] [VERIFY: usc26_6402 ((f))] [VERIFY: i843 (Do not use Form 843 when you must use a different tax form)]. Why not the others: A is correct: Form 8379 is the injured spouse allocation; B is correct under section 6402(f); D is correct under section 6402(a).

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-adjustments -->

**Q13.** A client asks for an audit reconsideration of a 2022 examination. All of the following are among the IRM criteria for the request **EXCEPT**:

A. The client must provide new information the examiner did not consider
B. The client must identify the adjustments being disputed
C. The client must have filed a tax return for the year
D. The client must first pay the assessment in full

<!-- FORMAT: except -->

### Answer key
**Q13: D** — Correct: reconsideration applies when the assessment remains unpaid [VERIFY: irm_4_13_1 (4.13.1.2)]; a fully paid client does not qualify and may file a claim instead [VERIFY: irm_4_13_1 (4.13.1.3.1)]. Why not the others: A is one of the IRM criteria, unless the IRS made a computational or processing error; B is one of the IRM criteria; C is one of the IRM criteria.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-audit-recon -->

**Q14.** A client settled his 2021 case with Appeals on a Form 870-AD mutual-concession agreement. He now has new documents and wants an audit reconsideration. What should you tell him?

A. The IRS will not reopen a mutual-concession settlement on Form 870-AD
B. Reconsideration is available for cases closed by Form 870-AD and no others
C. He must first petition the Tax Court and then ask for reconsideration
D. The IRS must reopen a closed case whenever the taxpayer brings new information

<!-- FORMAT: direct -->

### Answer key
**Q14: A** — Correct: IRM 4.13.1 lists Appeals mutual-concession settlements on Form 870-AD among the cases the IRS will not reopen [VERIFY: irm_4_13_1 (4.13.1.4.5)]. Why not the others: B turns the exclusion into the only qualifying case; C reverses the rule, since Tax Court decisions are also excluded; D ignores the cases the IRM excludes from reconsideration.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-audit-recon -->

**Q15.** An executor files the final income tax return for a decedent and wants the estate's exposure closed sooner than the normal assessment period. After the executor makes a written request for prompt assessment, the IRS must assess any additional income tax within

A. 6 months after the request
B. 12 months after the request
C. 18 months after the request
D. 36 months after the request is received

<!-- FORMAT: incomplete -->

### Answer key
**Q15: C** — Correct: section 6501(d) requires assessment within 18 months after the fiduciary's written request [VERIFY: usc26_6501 ((d))]. Why not the others: A uses the 6-month waiting period for a refund suit; B shortens the statutory prompt-assessment period; D uses the normal 3-year assessment period, which the request shortens.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-decedent -->

**Q16.** A widow files an amended 2025 joint return with her late husband to claim an additional refund. Does she need to attach Form 1310?

A. No, a surviving spouse filing a joint return does not need it
B. Yes, because Form 1310 must accompany each refund claimed for a decedent
C. No, because refunds on amended returns cannot be paid to a decedent's spouse
D. Yes, because an amended return requires Form 56 and Form 1310 together

<!-- FORMAT: direct -->

### Answer key
**Q16: A** — Correct: Form 1310 instructions say not to file it when a surviving spouse files an original or amended joint return with the decedent [VERIFY: f1310 (Who Must File)]. Why not the others: B ignores the surviving spouse exception; C invents a bar on paying the refund; D confuses the fiduciary notice with the refund claim form.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch10-decedent -->

## Amended returns and claims for refund (3.6) {#ch10-refund-claims}

**Which form.** An individual corrects an income tax return on **Form 1040-X** [VERIFY: i843 (Do not use Form 843 when you must use a different tax form)]: a separate Form 1040-X for each year [VERIFY: i1040x (General Instructions)], and it can be filed electronically [VERIFY: i1040x (General Instructions)]. **Form 843** is for refunds or abatements of other taxes, penalties, interest and fees [VERIFY: i843 (Purpose of Form)], including penalty relief for reasonable cause [VERIFY: i843 (Purpose of Form)], interest abatement for IRS error or delay [VERIFY: i843 (Purpose of Form)] and the trust fund recovery penalty. A client who wants back only a penalty or interest she has already paid uses Form 843, not Form 1040-X.

**When a claim is timely (section 6511(a)).** A claim is on time if it is filed within 3 years of the return's filing date [VERIFY: usc26_6511 ((a))], or inside 2 years from payment of the tax, whichever is later [VERIFY: usc26_6511 ((a))]. If the taxpayer filed no return, the limit is 2 years from payment [VERIFY: usc26_6511 ((a))]; a substitute for return that the IRS prepares is not a return filed by the taxpayer.

**How much can be refunded (the lookback rules in section 6511(b)(2)).**

- Claim made inside the 3-year window: the refund is capped at tax paid during the 3 years, plus any filing extension period [VERIFY: usc26_6511 ((b)(2)(A))], before the claim.
- Claim filed after the 3-year period: only tax paid during the 2 years before the claim [VERIFY: usc26_6511 ((b)(2)(B))].

**When tax counts as paid (section 6513).**

- An early return counts as filed on the due date itself [VERIFY: usc26_6513 ((a))].
- Wage withholding counts as paid on April 15 after the end of a calendar tax year (the 15th day of the fourth month) [VERIFY: usc26_6513 ((b)(1))], however early in the year it was withheld.
- Estimated tax is treated as paid on the return due date, without extensions [VERIFY: usc26_6513 ((b)(2))].

**Worked example.** A client filed her 2023 return on July 1, 2024 after getting a 6-month extension. Her 5,000 of withholding counts as paid on April 15, 2024. She files an amended return on May 1, 2027, within 3 years of filing. The lookback is 3 years plus 6 months, reaching back to November 1, 2023, so the withholding counts and up to 5,000 can be refunded. Without the extension period, the lookback would start May 1, 2024 and the withholding would be outside it.

**Special periods.** A claim from a bad debt or a worthless security has a 7-year period [VERIFY: usc26_6511 ((d)(1))]. If the client signs a consent extending the assessment period while the refund period is still open, the refund period does not end until 6 months after the extended assessment period [VERIFY: usc26_6511 ((c)(1))].

**Refund suits.** If the IRS denies the claim or sits on it, the client may sue in federal district court or the Court of Federal Claims. Suit may not start until 6 months after the claim is filed [VERIFY: usc26_6532 ((a)(1))], unless the IRS decides sooner, and must start within 2 years after the IRS mails a notice of disallowance [VERIFY: usc26_6532 ((a)(1))].

### Practice set: amended returns and refund claims (Q17-Q26)

**Q17.** A client filed her 2023 Form 1040 on September 3, 2024 under a valid extension to October 15, 2024. Her $6,200 of withholding counts as paid on April 15, 2024, and she paid $1,450 with the return on September 3, 2024. On August 20, 2027 she files Form 1040-X showing a $2,000 overpayment. Before applying it to her overpayment, what is the lookback limit on her refund?

A. $1,450
B. $2,000
C. $6,200
D. $7,650

<!-- FORMAT: direct -->

### Answer key
**Q17: D** — Correct: the claim is within 3 years of filing [VERIFY: usc26_6511 ((a))], so the lookback is 3 years plus the 6-month extension [VERIFY: usc26_6511 ((b)(2)(A))], reaching back to February 20, 2024. Both payments fall inside it, and 6,200 + 1,450 = 7,650 [VERIFY: usc26_6513 ((b)(1))]. Why not the others: A measures the lookback as 3 years without the 6-month extension, which drops the withholding deemed paid April 15, 2024; B gives the overpayment she claims, not the lookback limit the question asks for; C counts the withholding but leaves out the payment made with the return.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->
<!-- FACT-CHECK: Claim filed Aug 20, 2027; 3 years after Sept 3, 2024 filing = Sept 3, 2027 (timely); lookback 3 years 6 months before Aug 20, 2027 = Feb 20, 2024; without extension = Aug 20, 2024, which excludes the April 15, 2024 withholding | usc26_6511 (a), (b)(2)(A); usc26_6513 (b)(1) | python3 -c "import datetime as d; print(d.date(2024,9,3).replace(year=2027), d.date(2027,8,20).replace(year=2024,month=2), d.date(2027,8,20).replace(year=2024))" gives 2027-09-03 2024-02-20 2024-08-20 -->

**Q18.** A client filed his 2021 return late, on June 2, 2022. In 2024 the IRS assessed more 2021 tax, which he paid in 12 monthly payments of $250 from April 2024 through March 2025. His $5,000 of 2021 withholding counts as paid on April 15, 2022. On March 10, 2026 he files a claim showing a $4,200 overpayment for 2021. What is the most the IRS may refund?

A. $3,000
B. $4,200
C. $5,000
D. $8,000

<!-- FORMAT: direct -->

### Answer key
**Q18: A** — Correct: the claim is more than 3 years after filing, so it is timely only because it is within 2 years of the payments [VERIFY: usc26_6511 ((a))], so the refund cannot exceed what he paid in the 2 years before filing the claim [VERIFY: usc26_6511 ((b)(2)(B))]: 12 x 250 = 3,000. Why not the others: B refunds the full overpayment and ignores the 2-year lookback limit; C refunds the withholding, which was paid long before the 2-year lookback window; D adds the old withholding to the recent payments: 5,000 + 3,000 = 8,000.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->
<!-- FACT-CHECK: Filed June 2, 2022; 3-year period ended June 2, 2025, before the March 10, 2026 claim; 2-year lookback starts March 10, 2024, so all 12 payments (April 2024 to March 2025) count and the April 15, 2022 withholding does not | usc26_6511 (a), (b)(2)(B) | python3 -c "import datetime as d; print(d.date(2022,6,2).replace(year=2025), d.date(2026,3,10).replace(year=2024))" gives 2025-06-02 2024-03-10 -->

**Q19.** A client filed her 2023 Form 1040 early, on February 20, 2024, with no extension; the due date was April 15, 2024. During 2023, $4,250 of income tax was withheld from her wages and she made $1,350 of estimated tax payments. On April 10, 2027 she files Form 1040-X showing a $2,000 overpayment. What is the lookback limit on her refund?

A. $1,350
B. $2,000
C. $4,250
D. $5,600

<!-- FORMAT: direct -->

### Answer key
**Q19: D** — Correct: her early return counts as filed April 15, 2024 [VERIFY: usc26_6513 ((a))], so the claim is within 3 years of filing [VERIFY: usc26_6511 ((a))] and the lookback runs back 3 years to April 10, 2024. Withholding and estimated tax are both treated as paid on April 15, 2024 [VERIFY: usc26_6513 ((b)(1))] [VERIFY: usc26_6513 ((b)(2))], inside that window: 4,250 + 1,350 = 5,600. Why not the others: A counts the estimated payments but treats the withholding as paid in 2023, when it was taken from her wages; B gives the overpayment she claims, not the lookback limit the question asks for; C counts the withholding but drops the estimated payments, which are also treated as paid on April 15, 2024.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->
<!-- FACT-CHECK: Early return Feb 20, 2024 deemed filed April 15, 2024; 3-year claim period ends April 15, 2027 (Thursday), so the April 10, 2027 claim is timely; 3-year lookback from April 10, 2027 starts April 10, 2024, before the April 15, 2024 deemed payment date | usc26_6511 (a), (b)(2)(A); usc26_6513 (a), (b)(1), (b)(2) | python3 -c "import datetime as d; print(d.date(2024,4,15).replace(year=2027).strftime('%A'), d.date(2027,4,10).replace(year=2024) < d.date(2024,4,15))" gives Thursday True -->

**Q20.** A client wants a refund of a failure-to-file penalty she paid for 2024, arguing reasonable cause. Her income tax figures are correct. Which form should you file?

A. Form 1040-X
B. Form 843
C. A request for audit reconsideration
D. Form 9423

<!-- FORMAT: direct -->

### Answer key
**Q20: B** — Correct: Form 843 is used to claim a refund or request abatement of penalties, including relief for reasonable cause [VERIFY: i843 (Purpose of Form)] [VERIFY: i843 (Purpose of Form)]. Why not the others: A is for changing amounts on the income tax return, not for refunding a penalty alone; C is for reopening an unpaid examination assessment, not for refunding a paid penalty; D is the Collection Appeal Request, not a refund claim.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->

**Q21.** All of the following statements about Form 1040-X are correct **EXCEPT**:

A. A refund claim on it is subject to the section 6511 time limits
B. It can be filed electronically
C. One Form 1040-X may amend several tax years at once
D. It is the form an individual uses to change amounts on Form 1040

<!-- FORMAT: except -->

### Answer key
**Q21: C** — Correct: the instructions require a separate Form 1040-X for each year being amended [VERIFY: i1040x (General Instructions)]; the other statements are correct [VERIFY: i1040x (General Instructions)] [VERIFY: i843 (Do not use Form 843 when you must use a different tax form)] [VERIFY: usc26_6511 ((a))]. Why not the others: A is correct: an amended return claiming a refund is a claim for refund; B is correct under the current instructions; D is correct under the Form 843 instructions.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->

**Q22.** A client's overpayment comes from estimated tax payments she made during 2025. For figuring the refund lookback, those payments are treated as paid

A. On the dates she actually mailed each payment
B. On the return due date, without regard to any extensions of time
C. On the extended due date if she requested an extension
D. On December 31, 2025, when her tax year ended

<!-- FORMAT: incomplete -->

### Answer key
**Q22: B** — Correct: estimated tax counts as paid on the return's due date, ignoring extensions [VERIFY: usc26_6513 ((b)(2))]. Why not the others: A ignores the deeming rule in section 6513(b)(2); C counts an extension the deeming rule disregards; D picks the year-end instead of the return due date.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->

**Q23.** A client filed a claim for refund on March 2, 2026. The IRS has neither allowed nor disallowed it. Assuming no notice of disallowance is mailed, the earliest she may file a refund suit is

A. One month after the claim was filed
B. 6 months after the claim was filed
C. 2 years after the claim was filed with the IRS
D. 3 years after the claim was filed

<!-- FORMAT: incomplete -->

### Answer key
**Q23: B** — Correct: section 6532(a)(1) bars a suit before 6 months after the claim is filed unless the IRS decides it sooner [VERIFY: usc26_6532 ((a)(1))]. Why not the others: A shortens the statutory waiting period; C uses the deadline for suing after a notice of disallowance; D uses the refund claim period instead of the suit waiting period.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->

**Q24.** A client's 2019 refund period has closed under the general rule, but she now learns that a loan she made became a worthless bad debt in 2019. Which limitation period governs her claim for the bad debt deduction?

A. No period, because bad debt claims stay open indefinitely
B. The 2-year period from the date she paid the tax
C. The special 7-year period for bad debt and worthless security claims
D. The general 3-year period from filing, which has already closed for 2019

<!-- FORMAT: direct -->

### Answer key
**Q24: C** — Correct: section 6511(d)(1) gives a seven-year period for claims relating to bad debts and worthless securities [VERIFY: usc26_6511 ((d)(1))]. Why not the others: A invents an unlimited period; B applies the alternative general period instead of the special one; D overlooks the special period for bad debts.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->

**Q25.** During an examination, your client signs a consent extending the assessment period for her 2023 return while her refund period is still open. How does the consent affect her time to claim a refund for 2023?

A. It extends her refund period by exactly 1 year from the signing date
B. It ends her refund period on the date she signs the consent
C. Her refund period stays open until 6 months after the end of the extended assessment period
D. It has no effect, because a consent extends the IRS's time to assess and nothing else

<!-- FORMAT: direct -->

### Answer key
**Q25: C** — Correct: section 6511(c)(1) keeps the refund period open until 6 months after the extended assessment period [VERIFY: usc26_6511 ((c)(1))]. Why not the others: A invents a fixed one-year extension; B reverses the effect of the consent; D ignores the matching rule in section 6511(c).

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->

**Q26.** The IRS prepared a substitute for return for a client's 2022 tax year. The client has never filed her own 2022 return and does not plan to. She paid the resulting assessment in full on June 1, 2025. What is her deadline for a refund claim on that payment?

A. June 1, 2026
B. June 1, 2027
C. June 1, 2028
D. June 1, 2035

<!-- FORMAT: direct -->

### Answer key
**Q26: B** — Correct: when the taxpayer filed no return, the claim must be filed within 2 years from the time the tax was paid [VERIFY: usc26_6511 ((a))], and 2 years after June 1, 2025 is June 1, 2027. Why not the others: A uses a one-year period, like the equivalent hearing window, instead of the refund rule; C applies the 3-year period, which runs from a return filed by the taxpayer, and she filed none; D uses the 10-year collection period instead of the refund claim period.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch10-refund-claims -->
<!-- FACT-CHECK: No return filed by the taxpayer (substitute for return only); payment June 1, 2025; claim deadline 2 years later = June 1, 2027, a Tuesday | usc26_6511 (a) | python3 -c "import datetime as d; x=d.date(2025,6,1).replace(year=2027); print(x, x.strftime('%A'))" gives 2027-06-01 Tuesday -->

## Penalty relief: reasonable cause, first-time abate and AEP (3.7) {#ch10-penalty-relief}

Most penalty relief requests involve the failure-to-file and failure-to-pay additions in section 6651, so start with how they are figured.

- **Failure to file:** 5 percent of the unpaid tax per month, counting a partial month as a full one [VERIFY: usc26_6651 ((a)(1))], with a ceiling of 25 percent [VERIFY: usc26_6651 ((a)(1))].
- **Failure to pay:** 0.5 percent a month on the unpaid tax shown on the return, with the same 25 percent ceiling.
- **Overlap:** for a month when both apply, the failure-to-file addition is reduced by the failure-to-pay addition [VERIFY: usc26_6651 ((c)(1))].
- **Minimum for a very late return:** for a return required to be filed in 2027 [VERIFY: rp_2025_32 (section 4.52)] (including a 2026 Form 1040) that is more than 60 days late, counting extensions [VERIFY: rp_2025_32 (section 4.52)], the failure-to-file addition is at least $535 or, if smaller, the full tax required on the return [VERIFY: rp_2025_32 (section 4.52)].

**Worked example.** A 2026 return due April 15, 2027 is filed with full payment of the 4,000 balance on June 1, 2027, without an extension: two months and part of a third. Failure to pay: 3 x 0.005 = 0.015 and 0.015 x 4,000 = 60. Failure to file before the overlap: 3 x 0.05 = 0.15 and 0.15 x 4,000 = 600, reduced by 60 to 540. The return is not more than 60 days late, so the $535 minimum does not apply.

**Reasonable cause.** Relief is available when the client exercised ordinary care and prudence and was nevertheless unable to file or pay on time [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)]. The IRS decides case by case. Examples that may qualify: the death, serious illness or unavoidable absence of the client or a close family member [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)]; fire, natural disaster or civil unrest [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)]; and being unable to obtain records [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)]. Reasons that generally do not qualify on their own: reliance on a tax professional [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)], lack of knowledge [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)], mistakes, and lack of funds [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)]. Reasonable cause does not apply to every penalty; the estimated tax penalty is one exception [VERIFY: irs_reasonable_cause (Reasonable cause)]. For the accuracy-related penalty, the IRS weighs the client's efforts, the complexity of the issue and the client's education, experience and knowledge of tax law [VERIFY: irs_reasonable_cause (Accuracy-related penalties)].

**First-time abate (FTA).** FTA is administrative relief for a good history. The client needs three prior years (or 12 consecutive quarters) of timely filed returns of the same type [VERIFY: irs_fta (How to qualify for the relief)], and either had no penalty (other than the estimated tax penalty) [VERIFY: irs_fta (How to qualify for the relief)] or had a penalty that the IRS later removed for reasonable cause or its own error [VERIFY: irs_fta (How to qualify for the relief)]. Both FTA and AEP cover the failure-to-file, failure-to-pay and failure-to-deposit penalties, whatever the amount [VERIFY: irs_fta (Penalties eligible for relief)]; neither reaches the accuracy-related penalty. Taxpayers must contact the IRS to request FTA [VERIFY: irs_fta (Comparing FTA and AEP)], but they do not need to name it or send documents [VERIFY: irs_fta (First Time Abate (FTA))]; the IRS reviews the account.

**Automatic Exemption from Penalty (AEP).** The IRS's penalty-relief page announces that FTA is transitioning to AEP and that AEP begins summer 2026 [VERIFY: irs_fta (Automatic Exemption from Penalty (AEP))]. As the page describes it:

- AEP is applied when the original return completes processing [VERIFY: irs_fta (How AEP works)]. If IRS records show three prior years of timely filing and payment, the late-filing, late-payment and late-deposit penalties are simply not assessed [VERIFY: irs_fta (How AEP works)], and the IRS mails a notice explaining why.
- It covers 2025 tax year returns and later [VERIFY: irs_fta (Automatic Exemption from Penalty (AEP))] (and 2026 quarterly returns and later) for Forms 1040, 1065 and 1120 [VERIFY: irs_fta (Automatic Exemption from Penalty (AEP))] and the employment and CT-1 series listed on the page.
- Nothing has to be sent back to the IRS [VERIFY: irs_fta (How AEP works)], and the failure-to-pay penalty does not accrue on unpaid tax under AEP [VERIFY: irs_fta (Comparing FTA and AEP)], while under FTA it may continue to accrue until the tax is paid [VERIFY: irs_fta (Comparing FTA and AEP)].
- The client still owes any unpaid tax, interest and penalties not covered by AEP [VERIFY: irs_fta (How AEP works)].

Treat AEP details beyond the page as unsettled and check the current page before advising a client.

**Erroneous written advice from the IRS (section 6404(f)).** The IRS must abate a penalty caused by erroneous written IRS advice if the advice answered a specific written request [VERIFY: usc26_6404 ((f)(2)(A))], the client reasonably relied on it, and the penalty did not come from the client giving inadequate or inaccurate information [VERIFY: usc26_6404 ((f)(2)(B))]. Oral advice does not qualify under this rule.

**How to ask.** Many penalties can be removed over the phone [VERIFY: irs_reasonable_cause (How to request penalty relief)]; otherwise request relief in writing with Form 843 [VERIFY: irs_reasonable_cause (How to request penalty relief)]. A denial can be appealed. When a penalty is reduced or removed, the related interest is reduced or removed automatically [VERIFY: irs_reasonable_cause (Interest relief)].

## Interest: when it runs and when it can be abated (3.7) {#ch10-interest}

**When interest runs.** Interest on unpaid tax runs from the last date prescribed for payment to the date paid [VERIFY: usc26_6601 ((a))], at the underpayment rate: the federal short-term rate plus 3 percentage points [VERIFY: usc26_6621 ((a)(2))]. The IRS sets the rate each quarter. For the fourth quarter (October to December) of 2026 [VERIFY: irs_interest_rates (2026 interest rates by category)], the underpayment rate is 7 percent [VERIFY: irs_interest_rates (2026 interest rates by category)]. Exam items give you the rate in the question.

**Interest on penalties.** Interest on the failure-to-file addition runs from the return's due date. Most other penalties carry interest only if not paid within 21 calendar days after notice and demand [VERIFY: usc26_6601 ((e)(2)(A))] (other than additions such as the section 6651(a)(1) failure-to-file addition [VERIFY: usc26_6601 ((e)(2)(A))]), and then only from the notice and demand date.

**No reasonable cause for interest.** Interest is not abated just because the client had reasonable cause [VERIFY: irm_20_2_7 (20.2.7.2)]. Interest comes off only when the law allows:

- **IRS error or delay (section 6404(e)).** The IRS may abate interest caused by an unreasonable error or delay by an IRS employee in performing a ministerial or managerial act [VERIFY: usc26_6404 ((e)(1))], counting only the period after the IRS contacted the taxpayer in writing [VERIFY: usc26_6404 ((e)(1))] and only if the client is not responsible for any significant part of the error or delay [VERIFY: usc26_6404 ((e)(1))]. A **ministerial act** is a mechanical, procedural step that calls for no judgment or discretion [VERIFY: cfr26_301_6404_2 ((b)(2))], such as transferring a case once a transfer is approved. A **managerial act** involves the loss of records [VERIFY: cfr26_301_6404_2 ((b)(1))] or judgment about managing personnel. A decision about how the tax law applies is neither [VERIFY: cfr26_301_6404_2 ((b)(2))]. Request this on Form 843. If the IRS refuses, the Tax Court may review the refusal for abuse of discretion, if the client files within 180 days after the IRS mails its final determination [VERIFY: usc26_6404 ((h)(1)(B))].
- **Penalty removed.** Interest on a penalty comes off with the penalty [VERIFY: irs_reasonable_cause (Interest relief)].
- **Erroneous refund.** Interest on an erroneous refund the taxpayer did not cause is abated until the IRS demands repayment, unless the refund exceeds $50,000 [VERIFY: usc26_6404 ((e)(2)(B))].

**Suspension when the IRS is slow to notify (section 6404(g)).** For an individual who files on time (with extensions), if the IRS does not send a notice stating the added liability and its basis within 36 months after the later of the filing date or the unextended due date [VERIFY: usc26_6404 ((g)(1)(A))], interest and time-based penalties on that item stop until 21 days after the IRS gives the notice [VERIFY: usc26_6404 ((g)(3)(B))]. The suspension does not apply to the section 6651 penalties [VERIFY: usc26_6404 ((g)(2)(A))], fraud, or tax shown on the return [VERIFY: usc26_6404 ((g)(2)(C))]. Under IRS procedures, an underreporter notice [VERIFY: irm_20_2_7 (20.2.7.8.5)] such as a CP 2000 notice [VERIFY: irm_20_2_7 (20.2.7.8.5)] counts as notice for this rule.

**Worked example.** After writing to a client about an exam adjustment, the IRS misplaced her file for 150 days; before that letter, an earlier 60-day IRS delay occurred. Interest on the deficiency was running at 4 a day. Only the post-contact period counts: 4 x 150 = 600 may be abated; the 60 days before written contact do not qualify.

### Practice set: penalty and interest relief (Q27-Q36)

**Q27.** A client's 2026 Form 1040 was due April 15, 2027. She filed it with no extension on June 30, 2027, and paid the $6,400 balance with the return. After the failure-to-pay reduction, what is her failure-to-file addition?

A. $535
B. $864
C. $960
D. $1,056

<!-- FORMAT: direct -->

### Answer key
**Q27: B** — Correct: the return is 76 days late, which counts as 3 months, so 3 x 0.05 = 0.15 and 0.15 x 6,400 = 960 [VERIFY: usc26_6651 ((a)(1))]; the failure-to-pay addition is 3 x 0.005 = 0.015 and 0.015 x 6,400 = 96, and the overlap reduction [VERIFY: usc26_6651 ((c)(1))] gives 960 - 96 = 864. The return is over 60 days late, but 864 already exceeds the lesser of 535 or the tax [VERIFY: rp_2025_32 (section 4.52)]. Why not the others: A applies the minimum for returns more than 60 days late, though the computed addition is larger than the minimum; C skips the reduction for months when both penalties apply: 0.15 x 6,400 = 960; D adds the failure-to-pay amount to the unreduced failure-to-file amount: 960 + 96 = 1,056.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->
<!-- FACT-CHECK: Due April 15, 2027; filed June 30, 2027 = 2 full months plus a fraction (3 months for section 6651); more than 60 days late (June 14, 2027 is day 60) | usc26_6651 (a)(1), (a)(2), (c)(1); rp_2025_32 section 4.52 | python3 -c "import datetime as d; print(d.date(2027,4,15)+d.timedelta(days=60), (d.date(2027,6,30)-d.date(2027,4,15)).days)" gives 2027-06-14 76 -->

**Q28.** Your client did not file her return on time because she was hospitalized from March 20 through June 1 with a serious illness, and she filed within days of leaving the hospital. Which basis for penalty relief best fits her facts?

A. Reasonable cause, because a serious illness kept her from filing on time
B. Reasonable cause, because she relied on a tax preparer to file for her
C. Abatement for erroneous written advice from the IRS
D. Interest abatement for an IRS ministerial delay

<!-- FORMAT: direct -->

### Answer key
**Q28: A** — Correct: serious illness of the taxpayer is an example of reasonable cause [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)] when, even with ordinary care and prudence, she could not file on time [VERIFY: irs_reasonable_cause (Failure to file or pay penalties)]. Why not the others: B cites a reason that generally does not qualify and is not her situation; C needs written IRS advice given in answer to a specific written request; D addresses interest caused by IRS delay, not a late filing penalty caused by illness.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->

**Q29.** A client filed his 2024 return late and was charged a failure-to-file penalty. He timely filed his returns for the three prior years. For one of those years he had a failure-to-pay penalty, which the IRS later abated for reasonable cause. He has no other penalties. Does his history disqualify him from first-time abate?

A. Yes, because first-time abate covers failure-to-pay penalties but not failure-to-file penalties
B. No, because first-time abate is granted to any taxpayer who asks
C. Yes, because any penalty in the prior three years disqualifies him
D. No, because a penalty later abated for reasonable cause does not count against him

<!-- FORMAT: direct -->

### Answer key
**Q29: D** — Correct: the history test treats a penalty later removed for reasonable cause or IRS error as if it had not been assessed [VERIFY: irs_fta (How to qualify for the relief)], and he also meets the three-year timely filing test [VERIFY: irs_fta (How to qualify for the relief)]. Why not the others: A is wrong because the relief covers failure-to-file penalties too; B ignores the compliance-history requirement; C overlooks that a penalty later abated for reasonable cause or IRS error is disregarded.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->

**Q30.** First-time abate and the Automatic Exemption from Penalty reach all of the following penalties **EXCEPT**:

A. The 20 percent accuracy-related penalty
B. The failure-to-pay penalty on tax shown on the return
C. The failure-to-deposit penalty on employment taxes
D. The failure-to-file penalty on an individual return

<!-- FORMAT: except -->

### Answer key
**Q30: A** — Correct: the penalty-relief page lists failure-to-file, failure-to-pay and failure-to-deposit penalties as eligible regardless of amount [VERIFY: irs_fta (Penalties eligible for relief)]; the accuracy-related penalty is not on the list. Why not the others: B is listed as eligible for relief; C is listed as eligible for relief; D is listed as eligible for relief.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->

**Q31.** Your client filed his 2025 Form 1040 two weeks late and paid in full with the return. IRS records show he filed and paid on time for the prior three years. As the IRS describes the Automatic Exemption from Penalty on its penalty-relief page, what should he expect?

A. No relief, because AEP starts with returns for 2026 and later years
B. A penalty assessed now and removed if he later files Form 843 with records
C. No failure-to-file penalty assessed, and a notice from the IRS explaining the relief
D. A failure-to-file penalty assessed now, which he must call to have removed

<!-- FORMAT: direct -->

### Answer key
**Q31: C** — Correct: the page states that AEP is applied when the original return completes processing [VERIFY: irs_fta (How AEP works)], that no failure-to-file penalty is assessed for a taxpayer with timely compliance history [VERIFY: irs_fta (How AEP works)], and that it begins with 2025 tax year returns [VERIFY: irs_fta (Automatic Exemption from Penalty (AEP))]; no response is needed [VERIFY: irs_fta (How AEP works)]. Why not the others: A is wrong because the page says AEP begins with 2025 tax year returns; B adds a filing and documentation step the page says AEP does not need; D describes the request-based first-time abate process, not AEP.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->

**Q32.** A client says an IRS employee told her by phone that she did not need to file a certain return, and she was later penalized for not filing it. Can the penalty be abated under section 6404(f) for erroneous IRS advice?

A. Yes, because any advice from an IRS employee binds the IRS
B. Yes, if she can name the employee who gave the advice
C. No, because section 6404(f) covers interest, not penalties
D. No, because the advice was oral rather than written

<!-- FORMAT: direct -->

### Answer key
**Q32: D** — Correct: section 6404(f) covers advice the IRS gave in writing in answer to the taxpayer's own specific written request [VERIFY: usc26_6404 ((f)(2)(A))], and phone advice is not that. Why not the others: A ignores the written-advice and written-request conditions; B adds a condition that does not cure the lack of written advice; C reverses the scope of the subsection, which covers penalties and additions to tax.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->

**Q33.** Which of the following delays most clearly supports a request to abate interest under section 6404(e)?

A. The IRS delayed processing returns nationwide while it reorganized a service center
B. The examiner took four months to decide how a Code section applied to the client's facts
C. After the IRS wrote to the client about the exam, it lost the case file for five full months
D. Before the IRS contacted the client in writing, the return sat unexamined for a year

<!-- FORMAT: direct -->

### Answer key
**Q33: C** — Correct: a managerial act includes the loss of records during the processing of a case [VERIFY: cfr26_301_6404_2 ((b)(1))], and the error must occur after the IRS contacted the taxpayer in writing [VERIFY: usc26_6404 ((e)(1))]; a decision on the proper application of tax law does not qualify [VERIFY: cfr26_301_6404_2 ((b)(2))]. Why not the others: A is a general administrative decision, not a managerial act in the client's case; B is a decision about applying the tax law, which is neither ministerial nor managerial; D falls before written contact, which the statute excludes.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-penalty-relief -->

**Q34.** The IRS contacted your client in writing about a deficiency. Afterward, an IRS employee misplaced the file, and nothing happened on the case for 150 days. Before the written contact, the IRS had also let the case sit for 60 days. No part of either delay is due to the client. Interest on the deficiency accrues at $4 a day. How much interest may be abated under section 6404(e)?

A. $240
B. $360
C. $600
D. $840

<!-- FORMAT: direct -->

### Answer key
**Q34: C** — Correct: only delay after the IRS contacted the taxpayer in writing counts [VERIFY: usc26_6404 ((e)(1))], and the loss of a file is a managerial act [VERIFY: cfr26_301_6404_2 ((b)(1))]: 4 x 150 = 600. Why not the others: A abates the 60 days before written contact instead of the 150 days after it: 4 x 60 = 240; B subtracts the pre-contact days from the post-contact days: 150 - 60 = 90 and 4 x 90 = 360; D counts both delays, though days before written contact do not qualify: 4 x 210 = 840.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-interest -->

**Q35.** A client filed his 2022 return on time. The IRS first notified him of an additional liability on an item 40 months after the due date, by an underreporter notice stating the amount and its basis. No exception applies. Under section 6404(g), interest on that item

A. Is abated in full for each month since the due date
B. Stops from the end of the 36-month period until 21 days after the IRS gives the notice
C. Runs without interruption, because underreporter notices do not count as notice
D. Is suspended if he also shows reasonable cause for the error

<!-- FORMAT: incomplete -->

### Answer key
**Q35: B** — Correct: if no notice is given within the 36-month period [VERIFY: usc26_6404 ((g)(1)(A))], interest is suspended from the day after that period until 21 days after notice [VERIFY: usc26_6404 ((g)(3)(B))]; an underreporter notice is adequate notice [VERIFY: irm_20_2_7 (20.2.7.8.5)]. Why not the others: A treats the suspension as forgiving interest for the whole period; C is wrong because an underreporter notice is adequate notice under IRS procedures; D adds a reasonable-cause test, which never applies to interest.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-interest -->

**Q36.** The IRS assesses a $2,000 accuracy-related penalty and mails notice and demand on May 1. The client pays the penalty in full on May 15. Interest on that penalty

A. Is not charged, because she paid within 21 calendar days of notice and demand
B. Runs from the due date of the 2025 return through May 15, the payment date
C. Runs until abated for reasonable cause
D. Runs from May 1 to May 15

<!-- FORMAT: incomplete -->

### Answer key
**Q36: A** — Correct: interest on most penalties is imposed only if the penalty is not paid within 21 calendar days from notice and demand [VERIFY: usc26_6601 ((e)(2)(A))]; May 15 is 14 days after May 1. Why not the others: B applies the failure-to-file rule to a penalty that carries interest only after notice and demand; C confuses penalty relief with interest, which reasonable cause never abates; D ignores the 21-day grace period after notice and demand.

<!-- TAG: d3 | OUTLINE: 3.7 | TEACH: ch10-interest -->
