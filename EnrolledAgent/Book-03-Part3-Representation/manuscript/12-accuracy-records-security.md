# Chapter 12: Return Accuracy, Recordkeeping and Data Security

<!-- drafting-notes: Domain d4, 30 items (4.1 x12 Q1-Q12, 4.2 x18 Q13-Q30), PLAN.md sections 3-4, no figures. Drafted 2026-11-25 per WRITER-BRIEF.md. Numbers read in tools/refcache: section 6695(d) $65 per failure and $33,000 maximum for a return or claim filed in 2027 (rp_2025_32 section 4.54); section 6713 $250 / $10,000 and $1,000 / $50,000 (statutory, usc26_6713); section 7216 fine and term (usc26_7216); FTC Safeguards Rule 500 consumers / 30 days / two-year disposal / six-month and annual testing (cfr16_314_4); record periods (irs_keep_records, fetched 2026-11-25 and listed in tools/refcache/_pending/12-accuracy-records-security.json). No GAP row is printed or keyed. The 16 CFR 314.6 small-institution exceptions are not cached and are not taught. Ledger: sme/12-accuracy-records-security.md. -->

Part 3 ends with the filing process, and this chapter covers the part of it that happens before and after a return leaves your office: getting the numbers right, keeping the right papers for the right length of time, and protecting the client data you hold. The next chapter covers IRS e-file itself.

The exam treats these as professional duties, not office tips. Software that adds correctly does not excuse a return you did not review. A missing copy of a return can cost a penalty for each return. A stolen laptop can turn into a criminal disclosure question. Everything below reflects the rules the exam tests for tax year 2026; check the current publications before you rely on any of it in practice.

## Software is a tool, not a reviewer (4.1) {#ch12-software-review}

Tax software does the arithmetic, fills in the forms and flags many missing entries. What it cannot do is know whether the facts you typed in are true, complete and entered once. That judgment stays with you.

**Your duty under Circular 230.** A practitioner must use due diligence when preparing, helping to prepare, approving and filing returns and other papers on IRS matters [VERIFY: cfr31_10_22 ((a)(1))]. "The software calculated it" is not due diligence. Review is.

**Relying on staff.** When you rely on work done by someone else, such as a staff preparer, you are presumed to have used due diligence if you were reasonably careful in choosing, supervising, training and evaluating that person [VERIFY: cfr31_10_22 ((b))]. The presumption protects a practitioner who built a sound review system, not one who signs whatever the staff hands over.

**Relying on the client.** You may generally rely in good faith on what the client tells you without checking it against outside records. You may not ignore what the information implies, and you must ask reasonable questions when it looks wrong, inconsistent with another fact or incomplete [VERIFY: cfr31_10_34 ((d))]. The preparer penalty regulations give the same good-faith reliance rule [VERIFY: cfr26_1_6694_1 ((e)(1))]. Why the limit exists: a preparer who asks nothing can make any return look "supported".

### Where software-driven errors come from

- **Roll-forward data.** Many programs carry last year's entries into the new year. The IRS warns that some software reuses the prior year's bank account information unless someone changes it, and asks preparers to check whether repeat clients have new accounts [VERIFY: p1345 (Direct Deposit of Refunds)]. A direct deposit election cannot be canceled or changed once the IRS accepts the return [VERIFY: p1345 (Direct Deposit of Refunds)], so a stale account number is expensive.
- **Imported and keyed twice.** A form downloaded from a payer and then typed in by hand appears twice. Income, withholding or both are overstated.
- **Auto-filled identifying numbers.** For a client who files with an individual taxpayer identification number (ITIN), the Form W-2 in the electronic record must carry the number the employer printed, usually an SSN. The software should make you key that number by hand, and you should confirm it does not copy the ITIN into the W-2 [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)].
- **Typing errors in identifying numbers.** The IRS lists wrong TINs, the same TIN used on more than one return and a name that does not go with the TIN among the most common reasons returns reject [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)].

**Name controls.** The IRS checks each SSN against a name control, built from the first four significant letters of the last name on file with the IRS or the Social Security Administration (SSA). The classic mismatch is a newly married client who files under a new last name before telling SSA about the change [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)]. The fix is to check names and numbers before transmitting, not after the reject.

### A review routine that catches duplicates

The IRS asks preparers to take care when entering data and to check the return carefully before signing it [VERIFY: p1345 (Avoiding Refund Delays)], and to look over the return one last time before e-filing, with special attention to the direct deposit details [VERIFY: p4557 (Take Basic Security Steps)]. In practice that review means:

1. Count the source documents the client gave you and count the matching entries on the return.
2. Compare each major line with last year's return and ask about any large swing.
3. Add the withholding on the Forms W-2 and 1099 yourself and compare the total with the return.
4. Read back the bank account and routing numbers with the client.

The IRS's own tips for avoiding rejects and refund delays add a few more habits: ask for documents showing each person's identifying number and name, confirm that no ITIN on the return has expired, and ask whether anything went wrong with last year's refund [VERIFY: p1345 (Avoiding Refund Delays)].

**Worked example.** Your client brings three Forms 1099-INT showing $220, $315 and $180. The draft return shows interest of $1,030. The correct total is 220 + 315 = 535 and 535 + 180 = 715. The draft is 1,030 - 715 = 315 too high, which is exactly one form's amount: the $315 form was imported and also keyed in.

### When the software itself is wrong

The IRS does not write or sell return preparation software. If a program misbehaves, a provider goes to the vendor or the support service that came with the package [VERIFY: p1345 (Where to Get More Information)]. Software developers in IRS e-file, for their part, must promptly fix any software error that causes returns to reject, distribute the fix and make sure their software produces accurate returns [VERIFY: p3112 (Software Developer)].

## Miscalculations and changes to a return someone else prepared (4.1) {#ch12-miscalculations}

**The math error process.** Section 6213 lets the IRS correct certain mistakes without a notice of deficiency. A "mathematical or clerical error" includes an arithmetic mistake in adding, subtracting, multiplying or dividing; an incorrect use of an IRS table that is apparent from the return; an entry that conflicts with another entry on the same return; an omission of information needed to support an entry; and a deduction or credit that exceeds a limit the statute states as a dollar amount or percentage [VERIFY: usc26_6213 ((g)(2))].

When the IRS assesses tax because of such an error, the notice is not a notice of deficiency, and it gives the taxpayer no right to petition the Tax Court [VERIFY: usc26_6213 ((b)(1))]. The taxpayer may ask for abatement **within 60 days** after the notice is sent. The IRS must then abate the assessment, any reassessment must go through the deficiency procedures, and the IRS may not levy while the abatement window is open [VERIFY: usc26_6213 ((b)(2))]. That 60-day window is the reason a client's math error notice is a "do not file it away" document.

What is **not** a math error: a disagreement about whether an expense is substantiated or whether a position is correct. Those require an examination and the deficiency procedures covered in Chapters 8 and 11.

**Penalties and honest slips.** A taxpayer facing an accuracy-related penalty can show reasonable cause and good faith. Under the regulations, a single, isolated slip in computing or copying a figure generally does not defeat that showing [VERIFY: cfr26_1_6664_4 ((b)(1))]. A pattern of careless errors is a different story.

**An ERO who fixes a collected return.** The Electronic Return Originator (ERO), the e-file provider that begins sending a return to the IRS electronically, is covered in Chapter 13. An ERO may originate a return the client prepared and simply hands over. If, while entering the data, the ERO finds errors that need substantive changes and makes them, the ERO becomes the return's preparer and must sign it as preparer. A **non-substantive** change is limited to four kinds of fix: a transposition error, a misplaced entry, a spelling error or an arithmetic correction. Every other change is substantive [VERIFY: p1345 (Obtaining, Handling and Processing Return Information from Taxpayers)]. The same line is drawn for preparer penalties: a provider whose work stays within typing, reproduction or other mechanical help is generally not a preparer for most preparer penalties, but one that changes a return beyond the non-substantive fixes can be held liable for them [VERIFY: p1345 (Penalty Information)] [VERIFY: cfr26_301_7701_15 ((f)(1)(viii))].

### Practice set: software, review and miscalculations (Q1-Q12)

**Q1.** A returning client switched banks during 2026 but did not mention it. Your software carried last year's routing and account numbers into the 2026 return. Which step best reflects IRS guidance before you transmit the return?

A. Confirm the account numbers with the client in a final review before e-filing
B. Leave the account fields blank so the refund is mailed as a paper check
C. Transmit now and have the client change the account after the IRS accepts it
D. Rely on the software's check that the routing number has a valid format

<!-- FORMAT: direct -->

### Answer key
**Q1: A** — Correct: the IRS warns that some software reuses the prior year's bank details unless changed and asks for one last look at the return, with special attention to direct deposit details, before e-filing [VERIFY: p4557 (Take Basic Security Steps)] [VERIFY: p1345 (Direct Deposit of Refunds)]. Why not the others: B drops the client's election instead of correcting it and skips the review the guidance calls for; C ignores that a direct deposit election cannot be changed once the IRS accepts the return; D trusts a format check, which cannot tell whether the account still belongs to the client.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q2.** Under Circular 230 §10.22, a practitioner who relies on a staff preparer's work product is presumed to have exercised due diligence if the practitioner

A. used return software that completed the IRS's testing for developers
B. compared the refund on the return with the refund the client expected
C. had the staff preparer sign the return as its paid preparer and enter a PTIN
D. took reasonable care in hiring, supervising, training and evaluating that person

<!-- FORMAT: incomplete -->

### Answer key
**Q2: D** — Correct: the presumption applies when the practitioner was reasonably careful in hiring, supervising, training and evaluating the person whose work is relied on [VERIFY: cfr31_10_22 ((b))]. Why not the others: A treats the software's testing status as a substitute for supervising the person; B describes a single outcome check, not care in hiring, training and supervising the preparer; C confuses the signature requirement with the reasonable-care conditions for the presumption.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q3.** A client's organizer lists no interest income, but the same organizer shows a new savings account opened in March 2026 with a large balance. Under Circular 230 §10.34(d), what should you do before relying on the organizer?

A. Withdraw from the engagement because the organizer is unreliable
B. Obtain the bank's statements directly and audit each account the client holds
C. Accept the organizer as given, since good-faith reliance needs no follow-up
D. Ask the client about the account and any interest it earned

<!-- FORMAT: direct -->

### Answer key
**Q3: D** — Correct: a practitioner may generally rely in good faith on client information but must make reasonable inquiries when it appears incorrect, inconsistent or incomplete [VERIFY: cfr31_10_34 ((d))]. Why not the others: A jumps to withdrawal when a reasonable question would resolve the inconsistency; B goes beyond the rule, which calls for reasonable inquiries, not an independent audit of the client's records; C stops at good-faith reliance and ignores the duty to ask when the information looks inconsistent.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q4.** A client gives you three Forms 1099-INT showing interest of $220, $315 and $180. The draft return your software produced reports interest of $1,030. By how much does the draft overstate the client's interest income?

A. $180
B. $315
C. $715
D. $1,030

<!-- FORMAT: direct -->

### Answer key
**Q4: B** — Correct: 220 + 315 = 535 and 535 + 180 = 715 is the true total, and 1,030 - 715 = 315, so the $315 form was counted twice [VERIFY: p1345 (Avoiding Refund Delays)]. Why not the others: A is the smallest form's amount, not the amount that was entered twice; C is the correct interest total, not the overstatement; D is the draft amount itself rather than the excess over the correct total.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q5.** Your client married in June 2026 and now uses her spouse's last name. Her e-filed return rejects because the SSN and name control for the primary taxpayer do not match IRS records. What most likely caused the reject?

A. The return lists her spouse as the primary taxpayer instead of her
B. Her employer printed her former last name on her Form W-2
C. She has not updated her name with the Social Security Administration
D. She chose married filing jointly rather than married filing separately

<!-- FORMAT: direct -->

### Answer key
**Q5: C** — Correct: the name control comes from SSA or IRS records, and the typical mismatch is a newly married taxpayer filing under a new name before updating SSA [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)]. Why not the others: A contradicts the stem, which reports a mismatch for the primary taxpayer's own SSN and name; B points to the W-2, but the name control is checked against SSA or IRS records for the SSN; D blames filing status, which does not create an SSN and name control mismatch.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q6.** An ERO is entering a return that the client prepared and brought in for e-filing. The ERO can make each of the following corrections without becoming the return's preparer **EXCEPT**:

A. adding a dependent care credit the client overlooked
B. fixing two transposed digits in the wage amount
C. moving an amount the client wrote on the wrong line
D. correcting the addition on the client's total income line

<!-- FORMAT: except -->

### Answer key
**Q6: A** — Correct: adding an omitted credit is a substantive change, and an ERO that makes substantive changes becomes the preparer and must sign as one [VERIFY: p1345 (Obtaining, Handling and Processing Return Information from Taxpayers)]. Why not the others: B is a transposition error, one of the four non-substantive fixes; C is a misplaced entry, which the rule treats as non-substantive; D is an arithmetic correction, which does not make the ERO a preparer.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-miscalculations -->

**Q7.** An ERO originating a return that a client prepared notices the client left off a Form 1099-NEC, adds the income and recomputes the tax. What is the effect of that change?

A. The ERO must attach Form 8948 to explain why the return changed
B. Nothing changes, because an ERO is never a preparer of a collected return
C. The ERO becomes the return's preparer and must sign as preparer
D. The client must mail the corrected return on paper with Form 8453

<!-- FORMAT: direct -->

### Answer key
**Q7: C** — Correct: adding omitted income is a substantive change, so the ERO becomes the return's preparer and must sign as preparer [VERIFY: p1345 (Obtaining, Handling and Processing Return Information from Taxpayers)]. Why not the others: A misuses Form 8948, which explains why a specified preparer files a return on paper; B ignores the rule that a collecting ERO becomes a preparer once it makes substantive changes; D invents a paper filing step for a change that only affects who must sign as preparer.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-miscalculations -->

**Q8.** When a client's Form W-2 is imported from the employer's file and the same form is also keyed in by hand, the draft return will most likely

A. show the correct wages because software discards repeated forms
B. require the client to obtain an IP PIN before the return is filed
C. understate the wages because the software nets the two entries
D. overstate both the wages and the federal income tax withheld

<!-- FORMAT: incomplete -->

### Answer key
**Q8: D** — Correct: a form entered twice doubles every amount it carries, so both wages and withholding are overstated, which a count of documents against entries catches before signing [VERIFY: p1345 (Avoiding Refund Delays)]. Why not the others: A relies on software to spot a duplicate, which is the reviewer's job; B links a data-entry error to the identity protection program, which it does not affect; C assumes the software cancels duplicates, when it adds each entry it is given.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q9.** Which of the following may the IRS correct as a mathematical or clerical error, without issuing a notice of deficiency?

A. A business expense the IRS believes the taxpayer cannot substantiate
B. Wages an employer reported to the IRS that the taxpayer left off the return
C. A return position the IRS thinks is contrary to a regulation
D. A line that conflicts with the same item entered elsewhere on the same return

<!-- FORMAT: direct -->

### Answer key
**Q9: D** — Correct: a figure that conflicts with another entry for the same or a different item on the return fits the statutory definition of a mathematical or clerical error [VERIFY: usc26_6213 ((g)(2))]. Why not the others: A is a substantiation dispute, which needs an examination and the deficiency procedures; B describes unreported income found by matching, which is handled through a proposed adjustment and the deficiency rules; C is a disagreement about the law, not an error apparent from the face of the return.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-miscalculations -->

**Q10.** Your client's large and otherwise carefully kept return contained a single transposed figure that caused an underpayment, and the IRS proposes an accuracy-related penalty. Which argument has the strongest support in the regulations?

A. One isolated transcription error is generally consistent with good faith
B. The software vendor caused the error, so the penalty must be assessed against the vendor
C. A math error notice was not sent, so no penalty can apply to the underpayment
D. Accuracy-related penalties apply only when the taxpayer acted willfully and knew it

<!-- FORMAT: direct -->

### Answer key
**Q10: A** — Correct: the regulations state that a single, isolated slip in computing or copying a figure generally does not defeat a showing of reasonable cause and good faith [VERIFY: cfr26_1_6664_4 ((b)(1))]. Why not the others: B shifts the penalty to a vendor, which is not how the accuracy-related penalty works; C confuses the summary assessment procedure with the reasonable cause defense; D imports a willfulness standard that the reasonable cause analysis does not require.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-miscalculations -->

**Q11.** When an e-file provider's return preparation software produces errors, IRS guidance directs the provider to

A. contact the software vendor or its support service
B. file each affected return on paper with Form 8948 attached
C. transmit the returns anyway and rely on the IRS math error process
D. ask the IRS e-help Desk to correct the software's calculations

<!-- FORMAT: incomplete -->

### Answer key
**Q11: A** — Correct: the IRS does not write or sell return software, so problems go to the vendor or the package's support operation [VERIFY: p1345 (Where to Get More Information)]. Why not the others: B applies a paper-filing explanation where the remedy is to fix the software; C uses the math error process as a substitute for the provider's own accurate returns; D assumes the IRS maintains the software, which it does not.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->

**Q12.** IRS guidance for e-file providers on avoiding rejects and refund delays includes each of the following practices **EXCEPT**:

A. asking clients whether last year's refund ran into problems
B. letting software copy an ITIN into the Form W-2 number field
C. requiring documentation of identifying numbers for taxpayers and dependents
D. checking that any ITINs on the return are still unexpired and valid

<!-- FORMAT: except -->

### Answer key
**Q12: B** — Correct: the W-2 must carry the number the employer printed, so the ERO should confirm the software does not auto-fill the ITIN there [VERIFY: p1345 (Verifying Taxpayer Identity and Taxpayer Identification Numbers)]. Why not the others: A is a listed practice for finding conditions that may recur; C is on the IRS list of steps that prevent identity-number rejects; D is one of the listed steps for avoiding rejects and delays.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch12-software-review -->


## How long taxpayers keep records (4.2) {#ch12-taxpayer-records}

**The legal rule.** Every person liable for tax must keep the records the IRS prescribes [VERIFY: usc26_6001]. For income tax, that means books or records sufficient to establish gross income, deductions, credits and other return items [VERIFY: cfr26_1_6001_1 ((a))]. The records must be available for inspection and kept for as long as they might matter to administering the tax law [VERIFY: cfr26_1_6001_1 ((e))].

**The practical rule.** "As long as material" in practice means until the limitation period for that return ends, because after that the IRS can no longer assess more tax and the taxpayer can no longer claim a refund. The IRS's guidance on how long to keep records [VERIFY: irs_keep_records]:

| Situation | Keep the records for |
|---|---|
| None of the special situations below | 3 years |
| A refund or credit claim made after the original return was filed | The later of 3 years after filing or 2 years after payment |
| A deduction for a bad debt, or a loss on securities that became worthless | 7 years |
| Unreported income that exceeds 25% of the gross income the return shows | 6 years |
| No return filed | Indefinitely |
| A fraudulent return | Indefinitely |
| Employment tax records | At least 4 years, counted from whichever is later, the due date or the payment date |

Unless the table says otherwise, each period starts when the return was filed, and an early return is deemed filed on the date it was due [VERIFY: irs_keep_records] [VERIFY: usc26_6501 ((b)(1))].

**Property records.** Records that show basis in property are kept until the limitation period closes for the year the taxpayer **disposes** of the property, because they are needed to figure depreciation and the gain or loss on the sale. If the property came from a nontaxable exchange, the records for the old property are kept too, until the period ends for the year the new property is disposed of [VERIFY: irs_keep_records].

**Worked example.** A retiree mails his 2026 Form 1040 on March 1, 2027. Because the deadline was April 15, 2027, the law treats the early return as filed that day. With no special situation, his 3-year clock ends April 15, 2030, and the supporting records can go after that date. A copy of the return itself is worth keeping longer, since it helps with later returns and any amendment.

<!-- FACT-CHECK: early return deemed filed on the due date; March 1, 2027 filing, April 15, 2027 due date, records kept to April 15, 2030 | usc26_6501 (b)(1); irs_keep_records (early returns count as filed on the due date) -->

## What preparers and EROs must keep (4.2) {#ch12-preparer-records}

**The preparer's copy or list.** A tax return preparer must give the taxpayer a completed copy of the return no later than when it is presented for signature [VERIFY: usc26_6107 ((a))]. The preparer must also keep either a completed copy of each return or claim for refund, or a list showing the taxpayer's name and taxpayer identification number, and make that copy or list available to the IRS on request [VERIFY: usc26_6107 ((b))].

The regulation fills in the details for the **signing** preparer [VERIFY: cfr26_1_6107_1 ((b)(1))]:

- a list instead of copies must show the taxpayer's name, taxpayer identification number, taxable year and the type of return or claim; and
- the preparer must also keep a record of the name of the individual preparer who was required to sign each return.

**For how long.** The copy or list must stay available for three years after the end of the **return period** in which the client was asked to sign the return [VERIFY: cfr26_1_6107_1 ((b)(2))]. A return period is the 12-month period that begins on July 1 [VERIFY: usc26_6060 ((c))]. So a return presented for signature in March 2027 falls in the return period July 1, 2026 through June 30, 2027, and the copy or list is kept through June 30, 2030.

<!-- FACT-CHECK: return presented March 10, 2027 falls in the July 1, 2026 to June 30, 2027 return period; 3 years after June 30, 2027 is June 30, 2030 | usc26_6060 (c) (return period starts July 1); cfr26_1_6107_1 (b)(2) (three years after the return period closes) -->

A preparer may keep a client's tax return information, including copies of returns, on paper or electronically, and may use it to prepare that client's other returns or to deal with an IRS examination of the return [VERIFY: cfr26_301_7216_2 ((m))].

**The penalty for not keeping it.** A preparer who fails to keep the copy or list owes a penalty for each failure, unless the preparer shows reasonable cause and no willful neglect, and the maximum is measured per return period [VERIFY: usc26_6695 ((d))]. When the failure involves a return or refund claim filed in 2027, the amount is **$65 per return or claim**, with a maximum of **$33,000** [VERIFY: rp_2025_32 (§4.54)]. The penalty counts returns, not clients: a married couple's joint return is one return, and a client with three returns is three.

**Worked example.** A preparer cannot produce a copy or a list for 140 returns filed in 2027 and presented in the same return period, with no reasonable cause. The penalty is 140 x 65 = 9,100, well under the $33,000 maximum.

**What an ERO keeps.** On top of any preparer duty, an ERO holds on to these items through the end of the calendar year, keeping them in the office that originated the return or somewhere it can reach them quickly when the IRS asks: its copy of Form 8453 with any supporting papers that were not sent electronically; copies of the client's W-2, W-2G and 1099-R forms; the signed consents to disclosure; a full copy of the electronic part of the return that could be turned back into a transmission; and the acknowledgment file for each accepted return [VERIFY: p1345 (Record Keeping and Documentation Requirements)]. The longer retention rule for signed Forms 8879 is in Chapter 13.

**Scanning instead of paper.** An ERO may image and store its paper records electronically if the storage system meets Rev. Proc. 97-22: the transfer to electronic media must be accurate and complete, and the ERO must be able to display and print every record, signatures included, legibly on screen and on paper [VERIFY: p1345 (Record Keeping and Documentation Requirements)].

Returning a client's own records on request is a separate Circular 230 duty, covered in Chapter 3.

## The FTC Safeguards Rule and your written security plan (4.2) {#ch12-safeguards-rule}

**Why a tax office is a "financial institution".** The Gramm-Leach-Bliley Act makes financial institutions protect the data of their customers, and the Federal Trade Commission (FTC) carries it out through the Safeguards Rule. Tax and accounting professionals count as financial institutions under that law **regardless of size**, and one requirement is a written information security plan (WISP) [VERIFY: p5708 (Requirements)]. The IRS repeats the point: tax return preparers must create and carry out security plans, and failing to do so can lead to an FTC investigation [VERIFY: p4557 (Introduction)].

**What the rule requires.** The FTC's list of elements, in plain terms:

| Element | What it means |
|---|---|
| A Qualified Individual | One person oversees, carries out and enforces the program [VERIFY: cfr16_314_4 ((a))] |
| A written risk assessment | Identify foreseeable inside and outside risks and judge whether current safeguards control them [VERIFY: cfr16_314_4 ((b)(1))] |
| Access controls | Let in only users who need the data for their duties [VERIFY: cfr16_314_4 ((c)(1))] |
| Encryption | Encrypt customer information both when it is stored and when it travels over outside networks [VERIFY: cfr16_314_4 ((c)(3))] |
| Multi-factor authentication | Required for any individual who accesses any information system, unless the Qualified Individual approves an equivalent or stronger control in writing [VERIFY: cfr16_314_4 ((c)(5))] |
| Secure disposal | Dispose of customer information no later than 2 years after it was last used to serve that customer, unless it is needed for business, required by law to be kept, or cannot feasibly be singled out [VERIFY: cfr16_314_4 ((c)(6))] |
| Change management and activity logs | Control changes and monitor what permitted users do [VERIFY: cfr16_314_4 ((c)(7), (c)(8))] |
| Testing | Continuous monitoring, or else yearly penetration testing and vulnerability assessments at least every six months [VERIFY: cfr16_314_4 ((d)(2))] |
| Training and service providers | Train staff, and pick, contract with and periodically check vendors who touch the data [VERIFY: cfr16_314_4 ((e), (f))] |
| Incident response plan | A written plan for responding to and recovering from a security event [VERIFY: cfr16_314_4 ((h))] |
| Annual report | The Qualified Individual reports in writing at least once a year to the board or a senior officer [VERIFY: cfr16_314_4 ((i))] |
| FTC notice | A notification event involving information about 500 or more consumers must be reported to the FTC promptly, and in any case within 30 days after the firm learns of it [VERIFY: cfr16_314_4 ((j)(1))] |

Nothing in the rule asks you to send the plan to the IRS; you keep it, use it and update it. A sole practitioner's plan can be shorter than a ten-partner firm's, and a good plan covers physical, technical and administrative safeguards [VERIFY: p5708 (Getting Started on your WISP)].

**Electronic safeguards the IRS recommends** include security software set to update automatically, strong and unique passwords of at least 8 characters, multi-factor authentication, encryption of sensitive files and emails, backups kept on a source that is not connected to the network full time, wiping or destroying old drives, limiting access to those who need it, audit logs, and a weekly check of how many returns were filed under your identification numbers [VERIFY: p4557 (Take Basic Security Steps)].

**Paper safeguards** matter just as much: lock the rooms and cabinets that hold records, keep a clean desk, and never post passwords in work areas [VERIFY: p4557 (Employee Management and Training)]. When a record's retention period is over, destroy it beyond recognition and reconstruction by shredding, burning, mulching, pulping or pulverizing it [VERIFY: p1345 (Disposal of Taxpayer Information)].

**Worked example.** On February 3, 2027 your firm discovers that an intruder copied a client database with records on 640 clients. Because 500 or more consumers are involved, the FTC must hear about it within 30 days after the discovery. Thirty days after February 3, 2027 is March 5, 2027.

<!-- FACT-CHECK: FTC notice no later than 30 days after discovery; discovery February 3, 2027 plus 30 days is March 5, 2027 (Friday) | cfr16_314_4 (j)(1) "no later than 30 days after discovery of the event" -->

## Spotting and reporting a data theft (4.2) {#ch12-data-theft}

**Warning signs.** The IRS lists clues that a practice has been breached [VERIFY: p4557 (Spot Data Theft)]:

- clients' e-filed returns reject because a return was already filed under their SSN;
- clients who have not filed receive IRS identity authentication letters, refunds or transcripts they never asked for;
- more returns show up under your EFIN (Electronic Filing Identification Number) or your PTIN (Preparer Tax Identification Number) than you actually filed;
- clients or colleagues answer emails you never sent; and
- computers run slowly, turn themselves on, or show a cursor moving on its own.

**Checking your numbers.** You can see a weekly count of returns filed under your EFIN in your e-Services e-file application ("EFIN Status") and should call the IRS e-help Desk whenever the count runs above the returns you filed. PTIN counts are available only to attorneys, CPAs, enrolled agents and Annual Filing Season Program participants who file 50 or more returns, and misuse of a PTIN is reported on Form 14157. Practitioners with a CAF number should also remove authorizations for people who are no longer clients [VERIFY: p4557 (Monitor EFIN/PTINs)].

**Reporting.** Report a data theft or loss to your local IRS Stakeholder Liaison right away so the IRS can protect your clients' accounts. Contact the states where you prepare returns, local police, and the FBI if the IRS directs you to; bring in a security expert and your insurer [VERIFY: p4557 (Report Data Loss to IRS/States)]. A ransomware attack is also reported to the FBI and to the Cybersecurity and Infrastructure Security Agency [VERIFY: p4557 (Report Data Loss to IRS/States)].

**The e-file provider standard.** E-file providers that handle individual income tax returns must report a security incident to the IRS promptly, and **at the latest on the next business day** after confirming it. An event that could lead to disclosure without permission, misuse, change or destruction of taxpayer information counts. A firm that acts only as an ERO reports through its local stakeholder liaison, and a provider whose website caused the incident must stop collecting taxpayer data through it until the cause is fixed [VERIFY: p1345 (IRS e-file Security, Privacy and Business Standards)]. This IRS deadline is separate from the FTC's 30-day notice.

**Recovering.** Work out how the intrusion happened and fix it before you resume preparing returns and before a new EFIN is issued [VERIFY: p4557 (Respond and Recover from a Data Loss)].

## The disclosure rules behind data security (4.2) {#ch12-disclosure-limits}

Security failures matter on the exam because the Code punishes preparers who disclose or misuse return information.

**Criminal: section 7216.** A person in the business of preparing returns, or who prepares them for pay, who **knowingly or recklessly** discloses information furnished for a return, or uses it for any purpose other than preparing the return, commits a misdemeanor. The penalty is a fine of up to $1,000 ($100,000 when the identity-theft rule of section 6713(b) applies), up to a year in prison, or both, plus the costs of prosecution [VERIFY: usc26_7216 ((a))].

**Civil: section 6713.** The civil penalty is **$250 for each** disclosure or use, with a total of no more than **$10,000** for a calendar year [VERIFY: usc26_6713 ((a))]. When the disclosure or use is tied to a crime involving misappropriation of another person's taxpayer identity, the amounts become $1,000 and $50,000 [VERIFY: usc26_6713 ((b)(1))]. The IRS warns that a security failure leading to a disclosure without permission can bring penalties under both sections [VERIFY: p1345 (Safeguarding IRS e-file)].

**Worked example.** In 2027 a preparer sends return information on 46 clients to a marketing company without consent; no identity theft is involved. The penalty is 46 x 250 = 11,500 before the cap, so the calendar-year limit holds it to $10,000.

**Disclosures the rules allow.** A preparer may share return information with a contractor who programs, maintains, repairs, tests or supplies the equipment or software used to prepare returns, but only as far as the job requires, and only after making sure each person who will see the information gets **written notice** of what sections 6713 and 7216 require and the penalties they carry [VERIFY: cfr26_301_7216_2 ((d)(2))]. Other uses need the taxpayer's written consent, given before the disclosure [VERIFY: cfr26_301_7216_3 ((b)(1))], signed and dated by the taxpayer [VERIFY: cfr26_301_7216_3 ((a)(3)(i)(E))]. A consent that names no end date lasts one year, counted from the day the taxpayer signed it [VERIFY: cfr26_301_7216_3 ((b)(5))]. Chapter 6 covers consents and disclosure from the representation side.

### Practice set: records, safeguards and disclosure (Q13-Q30)

**Q13.** A wage earner asks you how long to hold on to the records behind his 2026 income tax return. The return was due April 15, 2027, he filed it early on March 1, 2027, and none of the special record periods applies. Until what date should he keep them?

A. December 31, 2029
B. April 15, 2030
C. April 15, 2033
D. April 15, 2034

<!-- FORMAT: direct -->
<!-- FACT-CHECK: return filed March 1, 2027, deemed filed April 15, 2027 (due date); three years later is April 15, 2030 | usc26_6501 (b)(1); irs_keep_records basic 3-year period -->

### Answer key
**Q13: B** — Correct: an early return is deemed filed on the date it was due, so his 3 years run from April 15, 2027 and end on April 15, 2030 [VERIFY: irs_keep_records] [VERIFY: usc26_6501 ((b)(1))]. Why not the others: A stops three calendar years after the close of the 2026 tax year rather than running from the deemed filing date; C uses the 6-year period that applies when a large share of income was left off; D uses the longer period reserved for bad debt and worthless stock claims.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-taxpayer-records -->

**Q14.** Your client, a small employer, asks about payroll tax records for one quarter. The employment tax for that quarter was due on April 30, 2027 and was paid on May 12, 2027. Under IRS guidance, until at least what date should the client keep those employment tax records?

A. April 30, 2030
B. April 30, 2031
C. May 12, 2031
D. May 12, 2033

<!-- FORMAT: direct -->
<!-- FACT-CHECK: employment tax for a quarter due Friday, April 30, 2027 and paid Wednesday, May 12, 2027; later date May 12, 2027 plus 4 years is Monday, May 12, 2031 | irs_keep_records (employment tax records) -->

### Answer key
**Q14: C** — Correct: payroll tax records stay at least 4 years past the later of the due date and the payment date, and 4 years after May 12, 2027 is May 12, 2031 [VERIFY: irs_keep_records]. Why not the others: A uses the 3-year period for income tax records and starts it on the due date; B uses 4 years but measures from the due date, which is the earlier of the two dates; D applies the 6-year period for a large omission of income to payroll records.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-taxpayer-records -->

**Q15.** Under the security standards in Publication 1345, a provider of individual income tax returns in IRS e-file must report a confirmed security incident to the IRS no later than

A. 30 days after discovering the incident
B. the next business day after confirming the incident
C. the date the provider files its next e-file application update
D. the end of the calendar quarter in which it occurred

<!-- FORMAT: incomplete -->

### Answer key
**Q15: B** — Correct: the standard calls for a prompt report, at the latest on the next business day after the incident is confirmed [VERIFY: p1345 (IRS e-file Security, Privacy and Business Standards)]. Why not the others: A uses the FTC's notice deadline for events involving at least 500 consumers; C ties the report to an application update instead of the incident; D invents a quarterly reporting cycle that the standard does not use.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-data-theft -->

**Q16.** Under section 6001 and its income tax regulations, a taxpayer's records must meet each of the following requirements **EXCEPT** that they must

A. be sent to the IRS with the return each year
B. be available when IRS officers ask to inspect them
C. be kept for as long as they might matter to the tax law
D. be enough to establish the income, deductions and credits

<!-- FORMAT: except -->

### Answer key
**Q16: A** — Correct: the regulations require records that establish the return items, kept available for inspection and retained while they may be material, but they are not filed with the return [VERIFY: cfr26_1_6001_1 ((a), (e))] [VERIFY: usc26_6001]. Why not the others: B is part of the retention rule in the regulation; C states the regulation's retention standard; D is the basic sufficiency requirement in the regulation.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-taxpayer-records -->

**Q17.** In 2021 your client traded a rental building she bought in 2012 for another rental building in a nontaxable exchange, and she still owns the building she received. She asks whether she can now shred the 2012 purchase records. What do you tell her?

A. She may shred them once 7 years have passed since the 2012 purchase
B. She may shred them once 3 years have passed since she filed her 2021 return
C. Keep them until the limitation period closes for the year she sells the new building
D. She needs only the 2021 exchange agreement, which replaces the older purchase records

<!-- FORMAT: direct -->

### Answer key
**Q17: C** — Correct: after a nontaxable exchange, the old building's basis records stay with the new building's records until the limitation period closes for the year she gets rid of the new one [VERIFY: irs_keep_records]. Why not the others: A borrows the 7-year bad debt period and measures it from the purchase; B ends the period at the exchange, although the old basis carries into the new building; D treats the exchange papers as proof of basis, which still depends on the 2012 purchase.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-taxpayer-records -->

**Q18.** A preparer presented 140 returns for signature in the same return period, and all were filed in 2027. The preparer kept neither copies nor a list, and has no reasonable cause. The 140 returns belong to 95 clients. What is the section 6695(d) penalty?

A. $6,175
B. $9,100
C. $18,200
D. $33,000

<!-- FORMAT: direct -->

### Answer key
**Q18: B** — Correct: each failure costs $65 when the return was filed in 2027, so 140 x 65 = 9,100, which is under the $33,000 maximum [VERIFY: rp_2025_32 (§4.54)] [VERIFY: usc26_6695 ((d))]. Why not the others: A applies the amount per client (95 x 65 = 6,175) instead of per return; C counts the missing copy and the missing list as two failures per return (2 x 9,100 = 18,200), when keeping either one satisfies the rule; D treats the yearly maximum as the penalty although the per-return total is far below it.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-preparer-records -->

**Q19.** A high-volume preparer presented 620 returns for signature in one return period, all filed in 2027, and can produce neither copies nor a list for any of them. There is no reasonable cause. What is the section 6695(d) penalty for that return period?

A. $10,000
B. $33,000
C. $40,300
D. $80,600

<!-- FORMAT: direct -->

### Answer key
**Q19: B** — Correct: 620 x 65 = 40,300, but for returns filed in 2027 the maximum for this failure is $33,000 per return period, so 40,300 - 7,300 = 33,000 is the penalty after the excess of 7,300 is cut off [VERIFY: rp_2025_32 (§4.54)] [VERIFY: usc26_6695 ((d))]. Why not the others: A uses the calendar-year cap from the section 6713 disclosure penalty; C multiplies correctly but ignores the maximum; D counts the missing copy and the missing list as two failures per return (2 x 40,300 = 80,600) and also ignores the maximum.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-preparer-records -->

**Q20.** A signing preparer presented a client's 2026 return for signature on March 10, 2027. Under section 6107(b) and its regulation, the preparer must keep the copy of the return, or the list, available for inspection through

A. March 10, 2030
B. April 15, 2030
C. June 30, 2030
D. December 31, 2030

<!-- FORMAT: incomplete -->
<!-- FACT-CHECK: presented March 10, 2027; return period July 1, 2026 to June 30, 2027; 3 years after close is June 30, 2030 | usc26_6060 (c); cfr26_1_6107_1 (b)(2) -->

### Answer key
**Q20: C** — Correct: the return period runs from July 1, 2026 to June 30, 2027, and the copy or list is kept for the 3 years after that period closes [VERIFY: usc26_6060 ((c))] [VERIFY: cfr26_1_6107_1 ((b)(2))]. Why not the others: A counts 3 years from the signing date instead of from the close of the return period; B counts from the return's due date, which is the taxpayer's record rule, not the preparer's; D uses a calendar-year period instead of the July-to-June return period.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-preparer-records -->

**Q21.** A signing preparer who keeps a list instead of copies of the returns must record each of the following for every return **EXCEPT**:

A. the taxpayer's name and taxpayer identification number
B. the name of the individual preparer required to sign the return
C. the taxable year and the type of return or claim prepared
D. the refund or balance due shown on the return

<!-- FORMAT: except -->

### Answer key
**Q21: D** — Correct: the list needs the taxpayer's name, identifying number, taxable year and type of return, plus the name of the individual required to sign, not the refund or balance due [VERIFY: cfr26_1_6107_1 ((b)(1))]. Why not the others: A is a required entry on the list; B is a record the signing preparer must keep for each return; C is a required entry on the list.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-preparer-records -->

**Q22.** An ERO wants to scan its paper Forms 8453, client Forms W-2 and signed signature forms and shred the paper. Under Publication 1345, what must its storage system be able to do?

A. Store the images in the ERO's e-Services account
B. Send a copy of each scanned record to the IRS within three business days
C. Keep the paper originals for one year after scanning as a backup
D. Reproduce each record, signatures included, legibly on screen and on paper

<!-- FORMAT: direct -->

### Answer key
**Q22: D** — Correct: EROs may image and store required records if the system meets Rev. Proc. 97-22, including an accurate transfer and legible reproduction with the taxpayers' signatures [VERIFY: p1345 (Record Keeping and Documentation Requirements)]. Why not the others: A puts client records in an IRS system that is not used for the ERO's own storage; B confuses storage with the deadline for mailing Form 8453 after acceptance; C adds a paper-retention step the imaging rule does not require.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-preparer-records -->

**Q23.** A sole practitioner who prepares returns for about 40 clients believes the FTC Safeguards Rule does not reach an office her size. Is she required to have a written information security plan?

A. No, the rule reaches only firms that have been accepted into IRS e-file
B. Yes, but only if her state has adopted the FTC rule into state law
C. Yes, size does not matter, though her plan may be simpler
D. No, the rule applies to a preparer once the preparer has suffered a data breach

<!-- FORMAT: direct -->

### Answer key
**Q23: C** — Correct: tax and accounting professionals are financial institutions under the Gramm-Leach-Bliley Act regardless of size, a WISP is required, and a sole practitioner may use a simpler plan [VERIFY: p5708 (Requirements)] [VERIFY: p5708 (Getting Started on your WISP)]. Why not the others: A ties the plan to e-file participation instead of the preparer's status under the Act; B treats a federal rule as dependent on state adoption; D makes a past breach the trigger, when the plan is a standing requirement.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-safeguards-rule -->

**Q24.** The FTC Safeguards Rule requires a tax preparation firm's information security program to include each of the following **EXCEPT**:

A. a written risk assessment of foreseeable inside and outside risks
B. a Qualified Individual who oversees and enforces the program
C. multi-factor authentication for anyone who accesses the information system
D. sending a copy of the written plan to the IRS each year

<!-- FORMAT: except -->

### Answer key
**Q24: D** — Correct: the rule's elements include a Qualified Individual, a written risk assessment and multi-factor authentication, but no annual filing of the plan with the IRS [VERIFY: cfr16_314_4 ((a), (b)(1), (c)(5))]. Why not the others: A is required, and the assessment must be in writing; B is the first element of the rule; C is required unless the Qualified Individual approves an equivalent control in writing.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-safeguards-rule -->

**Q25.** A firm discovers on February 3, 2027 that an intruder copied records on 640 clients. Under the FTC Safeguards Rule, the firm must notify the FTC no later than

A. February 4, 2027
B. February 17, 2027
C. March 5, 2027
D. May 4, 2027

<!-- FORMAT: incomplete -->
<!-- FACT-CHECK: discovery February 3, 2027 plus 30 days is March 5, 2027 (Friday) | cfr16_314_4 (j)(1) -->

### Answer key
**Q25: C** — Correct: an event involving 500 or more consumers is reported within 30 days after discovery, and 30 days after February 3, 2027 is March 5, 2027 [VERIFY: cfr16_314_4 ((j)(1))]. Why not the others: A applies the next-business-day IRS standard for e-file providers to the FTC notice; B uses a 14-day period that the rule does not contain; D allows 90 days, three times the period the rule sets.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-safeguards-rule -->

**Q26.** A former client's data was last used to provide a service on May 1, 2026, and the firm has no business need or legal requirement to keep it. Under the FTC Safeguards Rule's disposal provision, the firm's procedures should dispose of it no later than

A. May 1, 2027
B. May 1, 2028
C. May 1, 2029
D. May 1, 2033

<!-- FORMAT: incomplete -->
<!-- FACT-CHECK: last use May 1, 2026 plus two years is May 1, 2028 (Monday) | cfr16_314_4 (c)(6) -->

### Answer key
**Q26: B** — Correct: customer information is disposed of no later than two years after it was last used for the customer, absent a business need or legal retention requirement, and two years after May 1, 2026 is May 1, 2028 [VERIFY: cfr16_314_4 ((c)(6))]. Why not the others: A uses one year instead of the two years in the disposal provision; C uses the 3-year taxpayer record period in place of the disposal rule; D applies the 7-year record period for bad debt claims.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-safeguards-rule -->

**Q27.** Your e-Services EFIN status page shows 1,140 returns filed under your EFIN this season, but your records show you transmitted 1,005. What does Publication 4557 tell you to do?

A. Wait until the filing season ends and reconcile the counts then
B. Contact the IRS e-help Desk about the extra returns
C. Attach Form 8948 to your remaining returns and file them on paper
D. File Form 14157 to report that someone is misusing your PTIN

<!-- FORMAT: direct -->

### Answer key
**Q27: B** — Correct: a weekly EFIN count higher than the returns actually filed is a sign of data theft, and the guidance says to contact the e-help Desk [VERIFY: p4557 (Monitor EFIN/PTINs)] [VERIFY: p4557 (Spot Data Theft)]. Why not the others: A delays action on a clear warning sign of data theft; C misuses the paper-filing explanation form for a security problem; D uses the PTIN misuse form for an EFIN count problem.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-data-theft -->

**Q28.** In 2027 a return preparer sells return information on 46 clients to a marketing company without the clients' consent. No identity theft crime is involved. What is the preparer's maximum civil penalty under section 6713 for these disclosures?

A. $10,000
B. $11,500
C. $46,000
D. $50,000

<!-- FORMAT: direct -->

### Answer key
**Q28: A** — Correct: the penalty is $250 for each disclosure, and 46 x 250 = 11,500, but the total for a calendar year cannot exceed $10,000, so 11,500 - 1,500 = 10,000 [VERIFY: usc26_6713 ((a))]. Why not the others: B multiplies correctly but skips the calendar-year limit; C uses the $1,000 identity-theft amount (46 x 1,000 = 46,000) when no identity theft is involved; D uses the higher identity-theft cap.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-disclosure-limits -->

**Q29.** A preparer who knowingly or recklessly discloses a client's return information without a permitted reason, in a case not involving identity theft, faces criminal prosecution under section 7216 for

A. a felony punishable by up to five years in prison
B. a misdemeanor punishable by a fine of up to $100,000 in every case
C. a civil penalty of $250 per disclosure and no criminal charge
D. a misdemeanor: up to $1,000 in fines, a year in prison, or both

<!-- FORMAT: incomplete -->

### Answer key
**Q29: D** — Correct: section 7216 makes the disclosure a misdemeanor with a fine of up to $1,000, up to a year in prison, or both, plus costs [VERIFY: usc26_7216 ((a))]. Why not the others: A upgrades the offense to a felony the statute does not create; B applies the higher fine that is reserved for identity-theft cases; C describes the separate civil penalty in section 6713 instead.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-disclosure-limits -->

**Q30.** Your firm hires an outside technician to repair the server that runs your tax software, and the technician will be able to see client return data. What must you do to share that access without the clients' consent?

A. Give each person who will see the data written notice about sections 6713 and 7216
B. Ask the IRS Stakeholder Liaison to approve the repair visit in advance
C. Obtain a signed and dated consent from each client whose data is on the server
D. File Form 8821 naming the repair company for each client

<!-- FORMAT: direct -->

### Answer key
**Q30: A** — Correct: disclosure to a contractor who repairs or maintains preparation equipment or software is allowed only as far as needed and only if each recipient gets written notice of sections 6713 and 7216 [VERIFY: cfr26_301_7216_2 ((d)(2))]. Why not the others: B turns the liaison, who receives data theft reports, into an approver of routine repairs; C requires consents the regulation does not require for this contractor exception; D uses a tax information authorization, which governs IRS disclosures, not a preparer's disclosure to a vendor.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch12-disclosure-limits -->
