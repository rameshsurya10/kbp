# Chapter 11 — Inspection Reports and Nonconformances

An inspection that is not written down did not happen, as far as anyone else can tell. The report is the product the inspector delivers: it is what the engineer reads, what the repair crew works from, and what the owner relies on years later. This chapter covers what a report must record, how to word a finding so nobody can argue with it, and what happens to a rejected weld from the moment you mark it until it is accepted.

## What a Good Inspection Report Records

PS-1 11.1 lists what the inspector shall record for each weld inspected:

| Item | Why it is needed |
|---|---|
| **Weld identification** | Ties the record to one weld, so it can be found again on the structure |
| **Date** | Shows when the weld was seen, which matters if conditions or work change later |
| **WPS used** | Shows which approved recipe the weld was made to (PS-1 10.1) |
| **Welder identification** | Ties the weld to a person whose qualification can be checked (PS-1 Section 9) |
| **Result** — accept or reject | The decision itself |
| **For rejects only:** the PS-1 clause and the measured value | Shows *why* it was rejected, in a form anyone can check |

Notice the last row. An accepted weld needs the first five items. A rejected weld needs all of them **plus** the clause and the measured value. That extra pair is what turns "I didn't like it" into "it broke this rule by this much."

### More than the minimum

PS-1 11.1 is the minimum. A useful report often adds:

- **Location along the weld**, measured from a stated reference ("4 in. from the north end"). A defect you cannot find again cannot be repaired.
- **The tool used** ("fillet gauge," "undercut gauge," "6 in. scale"), so a second inspector can repeat the measurement the same way.
- **The extent inspected** — full length, one side only, accessible areas only. If you could not see part of the weld, say so.
- **Your name or inspector number and signature**, so the reader knows who stands behind the record.

### One line per weld

Think of the report as a table with one line for each weld. A clean format makes missing items obvious:

| Weld ID | Date | WPS | Welder | Result | Clause | Measured value / location |
|---|---|---|---|---|---|---|
| B-12 | 12/10/2026 | WPS-01 | W-14 | Accept | — | — |
| B-13 | 12/10/2026 | WPS-01 | W-14 | Reject | 6.4(c) | Undercut 5/64 in. deep, 7 in. to 8 in. from east end |

If a cell is blank where it should not be, the record is incomplete.

> **What the exam asks:** Expect a question that shows a report entry and asks which required item is missing, or which items PS-1 requires only for rejected welds.

## Wording Findings Factually

A finding is a statement of what you measured, where, and which rule it breaks. It is not an opinion about the weld, the welder or the shop.

### The three-part finding

Every reject finding should answer three questions:

1. **What and how much?** The discontinuity and its measured value, in units. "Undercut 3/64 in. deep."
2. **Where?** Location from a stated reference, and length or extent. "From 6 in. to 7-1/4 in. from the south end."
3. **Which rule?** The clause and, if it helps, the limit. "PS-1 6.4(b): accumulated length 1-1/4 in. in a 12 in. window; limit 1 in."

### Weak and strong wording

| Weak (opinion) | Strong (finding) |
|---|---|
| "Bad undercut." | "Undercut 3/64 in. deep, accumulated 1-1/4 in. in the 12 in. window from 4 in. to 16 in.; PS-1 6.4(b), limit 1 in." |
| "Weld looks small." | "Leg 1/4 in. measured (nominal 5/16 in.) from 1 in. to 4 in. from west end; PS-1 6.6(a) and (b)." |
| "Too much convexity." | "Convexity 3/16 in. measured, face width 1/2 in.; PS-1 6.7, maximum 1/8 in." |
| "Welder was careless." | (Leave it out. It is not a finding.) |
| "Possible crack?" | "Crack 3/8 in. long at weld toe, 4 in. from north end; PS-1 6.1." — or, if you are not sure it is a crack, describe exactly what you see and request further examination. |

Why it matters: a strong finding can be checked by anyone with a gauge. The repair crew knows what to fix and where. The engineer can decide on a repair without walking out to look. And if the finding is ever challenged, it rests on a measurement, not on your mood that day.

### Use the book's words

Write the standard terms: *undercut*, *incomplete fusion*, *overlap*, *convexity*, *underfill*, *leg*, *face width*. A report that says "cold lap" or "suck-back" may be understood in your shop but means less to an engineer elsewhere. If you use a shop word, add the standard term with it.

### Record what you measured, not what you expected

Write the value the gauge showed. If the gauge shows 1/4 in., write 1/4 in. — not "about 5/16 in." and not "slightly under." If the measurement is hard to make, measure again carefully, then record what you found and note any difficulty ("limited access, measured with mirror").

> **What the exam asks:** A common question gives four ways to write the same finding and asks which is best. Pick the one with a measured value, a location and a clause, and no opinions.

## Marking Rejects and Writing the NCR

### Marking at the defect

PS-1 11.2 requires rejected welds to be **marked at the location of the defect**. A mark on the weld start, or only on the drawing, is not enough; the repair crew needs to see exactly where to work.

Good marking practice:

- Mark the start and end of the rejected stretch, not just one spot.
- Use a marker the shop has agreed on, one that stays legible through handling but will not harm the steel. Do not hard-stamp the weld to mark a reject.
- Make the mark match the report. If the report says "7 in. to 8 in. from east end," the marks should be there.

### The nonconformance report (NCR)

PS-1 11.2 also requires every rejected weld to be **listed on a nonconformance report**. The NCR is a formal record that something does not meet the requirements, and it stays open until the problem is resolved.

A typical NCR contains:

| Section | What goes in it |
|---|---|
| NCR number and date | A unique number so it can be tracked |
| Item | Weld ID, drawing number, location |
| Requirement | The clause that was not met, with its limit |
| Actual condition | The measured value and extent |
| Disposition | What will be done (filled in by the person with that authority) |
| Corrective action | Steps taken, including the repair and who made it |
| Re-inspection | Result of the re-inspection, date and inspector |
| Closure | Signature that the NCR is resolved |

### Who decides the disposition

The inspector reports the nonconformance. The **disposition** — what to do about it — is normally decided by whoever the contract gives that authority to, usually the responsible engineer, sometimes with the owner. Common dispositions are:

- **Repair** — fix the weld, then re-inspect it.
- **Rework** — remove and remake the weld or part.
- **Use as is** — accept the condition after an engineering review. This needs a documented engineering decision; the inspector does not grant it.
- **Scrap** — reject the part entirely.

The inspector's job is to state the facts accurately and to check that whatever disposition is chosen is carried out and recorded. An inspector who quietly "lets it go" has made an engineering decision without the authority to make it.

> **What the exam asks:** Expect recall questions on PS-1 11.2 (mark at the defect, list on an NCR) and on the difference between reporting a nonconformance and deciding what to do about it.

## Repair and Re-Inspection

PS-1 11.3 is short: **repaired welds shall be re-inspected to the same criteria as the original weld.** There is no easier standard for a repair. Figure 11-1 traces a rejected weld from the first finding to a closed NCR.

![Flow from reject to mark, NCR, disposition and repair, re-inspection and acceptance, with a loop back if the repair fails](../images/diagrams/ch11-ncr-flow.png)

*Figure 11-1. A rejected weld is marked at the defect and listed on an NCR, then repaired and re-inspected to the same criteria. A repair that fails goes back around the loop; the NCR closes only after a passing re-inspection is recorded.*

What that means in practice:

1. **The repair is a production weld.** PS-1 10.1 requires every production weld to be made to a WPS supported by a PQR, so the repair needs a WPS too. The welder must be qualified for it (PS-1 Section 9).
2. **Preheat still applies.** Section 5 has no exception for repairs. A repair on 1 in. G2 plate needs the same 225°F minimum as the original weld.
3. **Re-inspect against all of Section 6**, not only the defect you found the first time. A repair to fix undercut can leave new porosity, overlap or a crater. All of them are judged.
4. **Re-check the size.** Grinding out a defect and refilling it can leave the repaired area undersize or with too much convexity.
5. **Record it.** The re-inspection gets its own report line and closes out the NCR.

### Checking the paperwork behind the repair

Before you accept a repair, check:

- **Is the welder qualified?** Welder W-14 in Exhibit B-4 is qualified for SMAW only. If W-14 made a repair with FCAW, PS-1 9.4 is not met: a change of process requires a new test.
- **Is the qualification current?** PS-1 9.5: qualification lapses if the welder has not used the process for 6 months. Count from the last logged use of the process, not from the original test date.
- **Were the WPS limits followed?** PS-1 10.3 requires amps, volts and travel speed within the WPS ranges and heat input not above the WPS maximum. If you measured settings during the work, compare them and calculate heat input with PS-1 10.4.

> **What the exam asks:** Repair questions usually test that a repair is held to exactly the same criteria as the original, and that the repair welder and procedure must still be qualified.

## Hold Points and Witness Points

An inspection plan lists the steps where the inspector checks the work. Two kinds of step matter:

- **Hold point** — work stops at this step until the inspector has checked it and released it. The fabricator may not continue past a hold point on their own.
- **Witness point** — the inspector is notified and may attend. If the inspector chooses not to come, work may continue.

Hold points belong where a problem would be expensive or impossible to find later. PS-1 has several natural ones:

| Stage | Why it is a good hold point | PS-1 clause |
|---|---|---|
| Material receipt | Heat number must match the MTR before the steel is cut | 3.5 |
| Fit-up | A bad root gap must be "corrected before welding" | 4.2, 4.3, 4.4 |
| Preheat | Temperature is measured "before the arc is started" | 5.2 |
| Final visual | Must be done before painting hides the weld | Section 6 |

Fit-up is the classic hold point. Once the weld is made over a 1/4 in. root gap, PS-1 4.3 cannot be applied any more — the gap is buried.

> **What the exam asks:** Expect a definition question (hold vs witness), or a question asking which check must be made before welding starts.

## Ethics: Report What You Saw

AWS certification carries a code of ethics that every CWI agrees to follow. The details are in AWS's certification documents, but the core idea is plain: the inspector's record must be true.

That means:

- **Record only what you inspected.** If you did not see a weld, write "not inspected." Never sign for a weld you did not examine.
- **Record the value you measured.** Do not change it because someone asks, because it would be convenient, or because the weld is "close enough."
- **Report every nonconformance you find**, even if it causes delay or cost.
- **Stay inside your authority.** You report facts and apply the specification. You do not grant engineering acceptance.
- **Handle pressure through the right channel.** If a supervisor disputes your finding, re-measure carefully and openly. If the disagreement remains, record your result and refer the dispute to whoever the contract names — the responsible engineer or the owner's representative.

Why it matters: the owner, the engineer and the public rely on the report without seeing the weld. A false report does not just break a rule; it hides a defect that someone else will rely on.

> **What the exam asks:** Ethics questions describe a situation (pressure to accept, a weld you could not see) and ask for the correct action. The correct answer always records the truth and keeps decisions with the person who has authority to make them.

## Worked Example: Filling a Report Line for a Rejected Fillet Weld

**The situation.** Weld F-27 is a 5/16 in. fillet weld, 24 in. long, on a T-joint in 1/2 in. A36 plate, made to Exhibit B-3 (WPS-02) by welder W-09 on December 10, 2026. You measure the leg along the full length with a fillet gauge, starting from the west end.

- From 0 in. to 1 in.: leg 5/16 in.
- From 1 in. to 4 in.: leg 1/4 in.
- From 4 in. to 24 in.: leg 5/16 in. or larger.
- No other discontinuities.

**Step 1 — Find the clause.** Size of a fillet weld: PS-1 6.6.

**Step 2 — Find the nominal size.** PS-1 2.1: the size on the drawing or welding symbol. Nominal = 5/16 in.

**Step 3 — How much undersize?** 5/16 in. − 1/4 in. = 1/16 in. That is the most 6.6(a) allows, so the depth alone does not reject the weld.

**Step 4 — How long?** The undersize runs from 1 in. to 4 in. = 3 in. PS-1 6.6(a) allows an accumulated length of 10% of the weld length: 10% × 24 in. = 2.4 in. 3 in. > 2.4 in. **Fails 6.6(a).**

**Step 5 — Where?** The undersize starts 1 in. from the west end. PS-1 6.6(b) allows no undersize within 2 in. of either end. The stretch from 1 in. to 2 in. is inside the end zone. **Fails 6.6(b).**

**Step 6 — Decide.** Reject. Two separate clauses are broken; record both.

**Step 7 — Write the report line.**

| Weld ID | Date | WPS | Welder | Result | Clause | Measured value / location |
|---|---|---|---|---|---|---|
| F-27 | 12/10/2026 | WPS-02 | W-09 | Reject | 6.6(a), 6.6(b) | Leg 1/4 in. (nominal 5/16 in.) from 1 in. to 4 in. from west end; 3 in. undersize exceeds 2.4 in. (10% of 24 in.); undersize within 2 in. of west end |

**Step 8 — Mark and list.** Mark the weld at 1 in. and 4 in. from the west end (PS-1 11.2), and enter F-27 on an NCR.

**Step 9 — After repair.** Re-inspect the whole of F-27 to all of Section 6 (PS-1 11.3): size, convexity, undercut, porosity, craters and overlap. Add a new report line with the new result and close the NCR.

Compare that line with "F-27 — undersize — reject." The short version tells the reader almost nothing: not how much, not where, not which rule. The full version can be checked, repaired and closed without anyone asking you a question.

> **What the exam asks:** A Part B question may give a set of measurements like these and ask for the decision and the clause. Work through depth, length and location separately — a weld can pass one and fail another.

## Practice Questions

**11-1.** Per PS-1 11.1, which item is required for a rejected weld but NOT for an accepted weld?

A. Weld identification
B. Welder identification
C. The PS-1 clause and the measured value
D. The WPS used

**11-2.** Per PS-1 11.1, in addition to weld ID, date, WPS, welder and result, a record for a rejected weld must include:

A. the PS-1 clause and the measured value
B. a photograph of the defect
C. the welder's signature
D. the repair WPS

**11-3.** Which is the BEST wording for a reject finding?

A. "Bad undercut on this weld."
B. "Undercut looks excessive, needs repair."
C. "Welder was careless; undercut throughout."
D. "Undercut 3/64 in. deep, accumulated 1-1/4 in. in the 12 in. window from 6 in. to 18 in.; PS-1 6.4(b)."

**11-4.** Per PS-1 11.2, a rejected weld shall be:

A. ground out immediately by the inspector
B. marked at the location of the defect and listed on an NCR
C. reported to the foreman verbally
D. stamped with the welder's identification

**11-5.** Per PS-1 11.3, a repaired weld is re-inspected to:

A. the same criteria as the original weld
B. relaxed criteria, since it has already been inspected once
C. the original defect type only
D. stricter criteria than the original weld

**11-6.** What is a hold point?

A. A step the inspector may attend if convenient, while work continues
B. A random audit made after the job is finished
C. A step past which work may not proceed until the inspector releases it
D. The final visual inspection only

**11-7.** Which PS-1 check is the most natural hold point before welding begins?

A. Spatter removal (PS-1 6.12)
B. Fillet weld root gap at fit-up (PS-1 4.3)
C. Weld length (PS-1 6.13)
D. Grinding arc strikes (PS-1 6.11)

**11-8.** A supervisor asks you to mark "accept" for a weld you were not able to inspect. What should you do?

A. Mark "accept," since the supervisor is responsible
B. Mark "accept" and add a note in pencil
C. Mark "reject" to be safe
D. Record the weld as not inspected and do not sign for it

**11-9.** Who normally decides the disposition of a nonconformance (repair, rework, use as is or scrap)?

A. The welder who made the weld
B. The inspector alone
C. The responsible engineer or other authority named in the contract
D. The shop foreman

**11-10.** Per PS-1 6.6(a), a nominal 5/16 in. fillet weld is 24 in. long. What is the maximum accumulated length that may be 1/16 in. undersize?

A. 2.4 in.
B. 2 in.
C. 1 in.
D. 3 in.

**11-11.** Per PS-1 6.6, a fillet weld is 1/16 in. undersize for 1 in. of length, starting 1 in. from one end. The weld is 40 in. long. What is the decision?

A. Accept, because the undersize is less than 10% of the length
B. Reject, because the undersize is within 2 in. of an end
C. Accept, because the undersize is not more than 1/16 in.
D. Reject, because any undersize over 1/32 in. is rejected

**11-12.** A report line reads: "W-31, 12/10/2026, WPS-02, Reject — PS-1 6.4(c), undercut 5/64 in. deep, 3 in. from east end." Which PS-1 11.1 item is missing?

A. Date
B. WPS used
C. PS-1 clause
D. Welder identification

**11-13.** Per PS-1, undercut is measured at 5/64 in. deep. Which clause should the reject finding cite?

A. 6.4(c)
B. 6.4(a)
C. 6.4(b)
D. 6.10

**11-14.** Per PS-1 6.7, a fillet weld has a face width of 1/2 in. and a convexity of 3/16 in. Which finding is correct?

A. "Accept — PS-1 6.7, limit 3/16 in."
B. "Reject — PS-1 6.7: convexity 3/16 in., limit 1/16 in."
C. "Reject — PS-1 6.7: convexity 3/16 in. measured, face width 1/2 in., maximum 1/8 in."
D. "Reject — PS-1 6.10: overlap."

**11-15.** Per PS-1 11.3, a fillet weld repaired for undercut is re-inspected. The undercut is gone, but the counted pores in one 1 in. length now total 5/16 in. What is the decision?

A. Accept; repairs are judged only for the original defect
B. Reject per PS-1 6.5(b)
C. Accept; porosity was not on the NCR
D. Reject per PS-1 6.5(a)

**11-16.** You measure undercut at 3/64 in. A supervisor says it measures 1/32 in. "from the other side" and asks you to change your report. Which action is NOT acceptable?

A. Re-measure carefully with the supervisor present
B. Record the value you actually measure
C. Refer an unresolved disagreement to the authority named in the contract
D. Write 1/32 in. on the report because the supervisor asked

**11-17.** Why does PS-1 11.1 require the measured value to be recorded for a rejected weld?

A. To calculate the welder's pay
B. To identify which welder made the weld
C. So the decision can be checked against the clause and the repair crew knows what to fix
D. Only for legal reasons; it has no practical use

**11-18.** A rejected fillet weld has undercut from 6 in. to 9 in. from its north end. Per PS-1 11.2, where is it marked?

A. On the weld, at the 6 in. to 9 in. location
B. Next to the welder's identification stamp
C. At the start of the weld only
D. On the drawing only

**11-19.** Which of these is NOT normally part of an NCR?

A. The requirement that was not met
B. The actual measured condition
C. The item and weld identification
D. The inspector's opinion of the welder's attitude

**11-20.** A repair weld is to be made on a rejected production weld. Per PS-1, it must be made:

A. with any procedure, since it is only a repair
B. to a WPS supported by a PQR, by a qualified welder
C. only by the welder who made the original weld
D. without preheat, to avoid distortion

**11-21.** A repair weld is to be made in 1 in. ASTM A572 Grade 50 plate at a shop temperature of 60°F. Per PS-1, what is the minimum preheat?

A. 225°F
B. 50°F
C. 150°F
D. No preheat is needed for repairs

**11-22.** In this chapter's worked example (weld F-27), the 3 in. undersize stretch starts 1 in. from the west end of a 24 in. weld. Which clauses does the reject finding cite?

A. 6.6(a) only
B. 6.6(b) only
C. Both 6.6(a) and 6.6(b)
D. 6.6(c)

**11-23.** A report shows welder W-14 (Exhibit B-4) made a fillet weld with FCAW to WPS-02. What should the inspector note?

A. Nothing; W-14 is qualified for fillet welds
B. Nothing, as long as the weld was made in the flat position
C. Nothing, as long as E7018 was used
D. W-14 is qualified for SMAW only; a change of process requires a new test (PS-1 9.4)

**11-24.** Using Exhibit B-4, welder W-14 makes an SMAW repair on January 15, 2027. Per PS-1 9.5, is W-14's qualification current?

A. No; more than 6 months have passed since the March 10, 2026 test
B. Yes; less than 6 months have passed since SMAW was last used on August 28, 2026
C. No; more than 6 months have passed since the June 2, 2026 entry
D. It cannot be determined from Exhibit B-4

**11-25.** After a repair, which re-inspection meets PS-1 11.3?

A. Checking only for the defect type originally reported
B. Checking only by a different method from the original
C. Checking the repaired weld against all the same Section 6 criteria as the original
D. No re-inspection, if the welder signs that the repair is good

**11-26.** Which statement is a factual finding rather than an opinion?

A. "Crack 3/8 in. long at weld toe, 4 in. from north end; PS-1 6.1."
B. "This weld looks like it might crack later."
C. "Poor workmanship throughout."
D. "The welder rushed this joint."

**11-27.** Per PS-1 6.1, a crack 1/32 in. long is found at a weld toe. What is the decision?

A. Accept; it is shorter than 1/16 in.
B. Reject; no crack of any size is acceptable
C. Accept if it is ground out without repair welding
D. Accept, because it is not linear

**11-28.** During production with Exhibit B-3 (WPS-02), you record 240 A, 27 V and a travel speed of 9 in./min. Per PS-1 10.3 and 10.4, what should the report note?

A. No nonconformance
B. Travel speed below the WPS range only
C. Heat input of 43.2 kJ/in. above the WPS maximum only
D. Travel speed below the WPS range, and heat input of 43.2 kJ/in. above the 40 kJ/in. maximum

**11-29.** Per PS-1 5.2, when must preheat be verified?

A. Before the arc is started
B. After the root pass
C. After welding is complete
D. At the end of each shift

**11-30.** An arc strike is found 2 in. from a fillet weld. Per PS-1, what is required?

A. Nothing; arc strikes outside the weld are not inspected
B. Reject the whole weld per PS-1 6.1
C. Grind it smooth and check it for cracks (PS-1 6.11)
D. Remove it only if the surface will be painted
