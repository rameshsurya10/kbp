# Chapter 8 — Discontinuities Against the Specification

Finding a pore or a stretch of undercut on a replica is only half the job. The other half is deciding whether the weld passes, and that decision has to come from the words of the specification, not from how bad the flaw looks. This chapter turns the visual acceptance clauses of PS-1 into a repeatable routine: name it, measure it, find the clause, compare, decide, and write it down.

## The Decision Method

Every acceptance question on Part B, however it is dressed up, follows the same five moves. Figure 8-1 lays them out as a flow chart.

![Flow chart: identify, measure, find the clause, compare, then accept or reject and record](../images/diagrams/ch08-decision-flow.png)

*Figure 8-1. The decision method. Notice that "Accept" sends you back to check the next item, while "Reject" sends you to the record.*

1. **Identify** what you are looking at. A round hole is a pore. A groove melted into the base metal along the toe is undercut. A sharp, thin line is a crack. A dish at the end of a bead is a crater. The name decides which clause you will read, so a wrong name gives a wrong answer even when every measurement is perfect.
2. **Measure** what the clause will need: diameter for a pore, depth and length for undercut, position along the weld for anything that is summed over a length. Write each value down with its position, for example "3/32 in. pore at 1-1/4 in."
3. **Find the clause.** In PS-1 the visual criteria are all in Section 6. Read the whole clause, including the small print such as "in any 12 in." or "pores smaller than 1/32 in. are not counted."
4. **Compare** the measured value with the limit, paying attention to the exact wording ("not exceed," "or less," "over").
5. **Decide and record.** If the weld fails, record the clause and the measured value (PS-1 11.1). If it passes this item, go back and check the next kind of discontinuity. One passed check does not accept the weld.

**Worked example.** A 10 in. fillet weld has one pore. You identify it as a rounded pore (step 1). With a magnifier and rule it measures 3/32 in. across, at 6 in. from the start (step 2). Because the weld is a fillet weld, PS-1 6.5(b) applies, not 6.5(a) (step 3). The sum in the worst 1 in. is 3/32 in., which does not exceed 1/4 in.; the sum in the worst 12 in. (here the whole weld) is 3/32 in., which does not exceed 1/2 in. (step 4). The weld passes the porosity check. You then look for cracks, undercut, craters, overlap and the rest before you write "accept" (step 5).

> **What the exam asks:** Most Part B acceptance items give you a replica or a drawing and ask "accept or reject, and why?" The wrong options are usually built from skipping one step: the wrong clause, a missed "in any 12 in.," or a pore that should not have been counted.

## Linear or Rounded? (PS-1 2.3)

PS-1 2.3 sorts discontinuities by shape. A **linear** discontinuity is one whose length is **more than three times its width**. Anything else is **rounded**.

![A long thin linear indication with L/W of 6 beside a nearly round indication with L/W of 1.5](../images/diagrams/ch08-linear-vs-rounded.png)

*Figure 8-2. Divide length by width. The left indication (3/16 in. by 1/32 in.) gives 6 and is linear; the right one (3/32 in. by 1/16 in.) gives 1.5 and is rounded. Both are drawn eight times true size.*

**Method:**

1. Measure the longest dimension (length, L) and the dimension at right angles to it (width, W).
2. Convert both to the same fraction, such as 32nds or 64ths.
3. Divide L by W.
4. If the answer is **greater than 3**, the indication is linear. If it is **3 or less**, it is rounded.

| Length | Width | L ÷ W | Class |
|---|---|---|---|
| 3/16 in. (6/32) | 1/32 in. | 6 | Linear |
| 3/32 in. | 1/16 in. (2/32) | 1.5 | Rounded |
| 3/32 in. | 1/32 in. | 3 | Rounded (3 is not *more than* 3) |
| 1/4 in. (4/16) | 1/16 in. | 4 | Linear |

**Why the class matters.** The PS-1 porosity rule in 6.5(b) adds up pore **diameters**. That arithmetic only makes sense for a hole that is about as wide as it is long. A thin indication several times longer than it is wide is not a pore in the sense of that rule. It may be a crack, incomplete fusion, a line of slag or an elongated gas pocket. Do not slip its length into the porosity sum. Identify what it is and judge it by its own clause: a crack goes to PS-1 6.1, lack of fusion to 6.2. If you cannot tell what it is from the surface, say so in your report and refer it on rather than scoring it as a pore.

> **Bench tip:** On a small indication, measure the width first. A width you can barely see is your warning that the thing may be a line, not a hole, and that it deserves a closer look under the magnifier.

> **What the exam asks:** Expect a pair of dimensions and the question "linear or rounded?" Divide, and watch the exact value 3: it is rounded under "more than three times."

## Counting Pores (PS-1 6.5(b))

### What counts

For fillet welds, PS-1 6.5(b) limits the **sum of the diameters** of visible surface pores. Two details in that clause catch more candidates than the arithmetic:

- **Only pores 1/32 in. or larger are counted.** A pore of exactly 1/32 in. counts. A 1/64 in. pore does not, no matter how many there are.
- **You add diameters, not areas.** A 1/8 in. pore adds 1/8 in. to the sum, even though it covers four times the area of a 1/16 in. pore.

![Seven pores in a strip with their diameters; the three 1/64 in. pores are crossed out](../images/diagrams/ch08-pore-sizing.png)

*Figure 8-3. Count the four pores of 1/32 in. and larger; ignore the three 1/64 in. pores. The counted sum is 3/32 + 1/16 + 1/32 + 1/8 = 5/16 in.*

### Measuring a pore

Lay the edge of a steel rule across the pore and read it under a magnifier with a flashlight held low to the surface. A pore gauge or a printed set of circles of known size is quicker when you have one: find the smallest circle that just covers the pore. Measure the widest part of the opening. If a pore sits between two marks, take the larger one; you cannot accept a weld on the strength of rounding down.

### Doing the arithmetic

Mixed fractions are where errors creep in. Convert every diameter to 32nds before you add:

| Diameter | In 32nds |
|---|---|
| 1/32 in. | 1/32 |
| 3/64 in. | 1.5/32 |
| 1/16 in. | 2/32 |
| 3/32 in. | 3/32 |
| 1/8 in. | 4/32 |
| 5/32 in. | 5/32 |
| 3/16 in. | 6/32 |

The limits convert the same way: **1/4 in. = 8/32** and **1/2 in. = 16/32**. Now every comparison is between whole numbers. For Figure 8-3: 3 + 2 + 1 + 4 = 10, so the sum is 10/32 = 5/16 in.

> **Bench tip:** Write a short list down the margin of your answer sheet, position then size in 32nds ("1.25 – 3, 1.5 – 3, 1.9 – 2"). Every window check in the next section is then a matter of adding a few small numbers from that list.

> **What the exam asks:** Replicas and drawings often scatter very small pores among the large ones. The answer that counts them is always offered as a wrong choice.

## Sliding Windows: "In Any 1 in." and "In Any 12 in."

### What "any" means

PS-1 6.5(b) gives two limits, and a fillet weld must meet both:

- the counted sum shall not exceed **1/4 in. in any 1 in.** of weld; and
- the counted sum shall not exceed **1/2 in. in any 12 in.** of weld.

PS-1 2.5 defines "in any 12 in." as **any 12 in. window that can be placed on the weld**, not only the first 12 in. The same reading applies to "in any 1 in." Think of a strip of cardboard exactly 1 in. (or 12 in.) long that you may slide anywhere along the weld. If there is even one position where the pores under the strip add up to more than the limit, the weld fails.

![24 in. weld with five 1/8 in. pores; fixed 0-12 and 12-24 blocks pass, but the window from 4 to 16 in. holds 5/8 in.](../images/diagrams/ch08-sliding-window.png)

*Figure 8-4. Cutting the weld into fixed 12 in. blocks shows 3/8 in. and 1/4 in., both acceptable. Slide the window to 4–16 in. and it holds all five pores, 5/8 in. The weld is rejected.*

Figure 8-4 is the whole lesson in one picture. A weld can pass every fixed block and still fail, because a cluster can straddle the line between two blocks.

### How to find the worst window

You do not need to try every possible position. The worst window always has a pore at its starting edge, because sliding a window forward until its leading edge touches the first pore inside it never loses a pore. That gives a short, reliable search:

1. List the counted pores in order of position, with sizes in 32nds.
2. Put the start of the window on the **first** pore. Add every pore whose position is within the window length after it (1 in. or 12 in.).
3. Move the start to the **next** pore and add again.
4. Repeat until you have started on every pore.
5. The largest sum is the worst window. Compare it with the limit.

When pores are measured center to center, two pores belong in one window if the distance between them is no more than the window length.

**Worked example: the 1 in. limit.** A 4 in. fillet weld has these counted pores:

| Position | Diameter | 32nds |
|---|---|---|
| 0.5 in. | 1/16 in. | 2 |
| 1.7 in. | 1/8 in. | 4 |
| 2.3 in. | 1/8 in. | 4 |
| 2.6 in. | 1/32 in. | 1 |

Fixed blocks: 0–1 in. holds 2/32; 1–2 in. holds 4/32; 2–3 in. holds 5/32; 3–4 in. holds nothing. Every block is under 8/32, so a quick look says "accept." Now run the search:

| Window starts at | Covers to | Pores inside | Sum |
|---|---|---|---|
| 0.5 in. | 1.5 in. | 0.5 | 2/32 |
| 1.7 in. | 2.7 in. | 1.7, 2.3, 2.6 | 9/32 |
| 2.3 in. | 3.3 in. | 2.3, 2.6 | 5/32 |
| 2.6 in. | 3.6 in. | 2.6 | 1/32 |

The window starting at 1.7 in. holds 9/32 in., which exceeds 8/32 (1/4 in.). **Reject, PS-1 6.5(b), 9/32 in. in 1 in.**

**Worked example: the 12 in. limit.** A 20 in. fillet weld has 1/8 in. pores at 3, 9, 11 and 14 in. and a 1/16 in. pore at 19 in.

- Start at 3 in. (covers to 15 in.): 4 + 4 + 4 + 4 = 16/32.
- Start at 9 in. (covers to 21 in.): 4 + 4 + 4 + 2 = 14/32.
- Starts at 11, 14 and 19 in. give smaller sums.

The worst 12 in. holds 16/32 = 1/2 in. The limit is "shall not exceed 1/2 in.," and 1/2 in. does not exceed 1/2 in. No two pores are within 1 in. of each other, so the 1 in. check passes too. **Accept.**

### Welds shorter than the window

If a fillet weld is only 8 in. long, a 12 in. window placed on it covers the whole weld. So the 12 in. limit applies to the total counted sum of that short weld. An 8 in. weld carrying 9/16 in. of counted pores fails the 12 in. limit, even if its pores are so spread out that no 1 in. window holds more than 1/8 in. Do not read "in any 12 in." as "only welds 12 in. or longer."

The reverse trap appears on long welds. A 14 in. weld may carry more than 1/2 in. in total and still pass, if its end pores are farther apart than 12 in. so that no single window can reach them all. The total of the whole weld is not the test; the worst window is.

> **What the exam asks:** Look for a strip where the pores bunch near a block boundary (around 1 in., 2 in., 12 in.), or a long weld whose total is over 1/2 in. Both are built to test whether you slide the window or just cut the weld into blocks.

## Exact Limits: "Not Exceed" Versus "More Than"

Many Part B answers turn on a value that lands exactly on the limit. The wording of the clause decides it, so read the words, not just the number.

| PS-1 wording | Does a value exactly at the number pass? | Where it appears |
|---|---|---|
| "shall not exceed 1/4 in." | Yes. 1/4 in. does not exceed 1/4 in. | 6.5(b) |
| "1 in. or less" | Yes | 6.4(b) |
| "up to 1/32 in." | Yes, 1/32 in. is included | 6.4(a) |
| "1/32 in. or larger" | Yes, a 1/32 in. pore is counted | 6.5(b) |
| "smaller than 1/32 in." | No, a 1/32 in. pore is not "smaller" | 6.5(b) |
| "over 1/16 in." | No, 1/16 in. is not "over" | 6.4(c) |
| "more than three times" | No, exactly 3 is not "more than" | 2.3 |

A good habit is to say the comparison out loud in the clause's own words: "Is 1/2 in. more than 1/2 in.? No. Accept." Saying it that way stops you from treating "reaches the limit" as "breaks the limit."

> **What the exam asks:** At least one strip or replica is usually set exactly on a limit, because that is where people talk themselves into a reject. "Not exceed" and "or less" both include the limit.

## Undercut: Depth Bands and Accumulated Length (PS-1 6.4)

How to measure undercut depth with a gauge is covered in Chapter 6. Here the question is what to do with the depths once you have them. PS-1 6.4 sorts undercut into three depth bands, and each band has its own rule:

| Depth band | Rule | Clause |
|---|---|---|
| Up to 1/32 in. deep | Acceptable at **any** length | 6.4(a) |
| Over 1/32 in. up to 1/16 in. deep | Acceptable only if the **accumulated length is 1 in. or less in any 12 in.** | 6.4(b) |
| Over 1/16 in. deep | Rejected, at any length | 6.4(c) |

**Method:**

1. Measure the depth and length of each run of undercut and note where it starts.
2. Put each run in its band. Remember 3/64 in. (1.5/32) is in the middle band, 1/16 in. exactly is in the middle band, and 5/64 in. is over 1/16 in.
3. If **any** run is in the top band, stop: reject under 6.4(c). Length does not matter.
4. Ignore the shallow band for the length count. It is acceptable at any length.
5. Add the lengths of the middle-band runs that fall within a 12 in. window. "Accumulated length" (PS-1 2.4) means the sum of the lengths of all discontinuities of one type within the stated length.
6. Slide the 12 in. window exactly as you did for pores. If any window holds more than 1 in., reject under 6.4(b).

**Worked example.** A 16 in. fillet weld has four runs of undercut at the toe:

| Start | Length | Depth | Band |
|---|---|---|---|
| 0.5 in. | 5 in. | 1/32 in. | (a), any length |
| 6 in. | 1/2 in. | 3/64 in. | (b) |
| 9 in. | 3/8 in. | 1/16 in. | (b) |
| 15 in. | 1/4 in. | 3/64 in. | (b) |

No run is over 1/16 in., so 6.4(c) is not triggered. The 5 in. shallow run is ignored for length. The middle-band runs total 1/2 + 3/8 + 1/4 = 1-1/8 in. The fixed block 0–12 in. holds only 1/2 + 3/8 = 7/8 in. But a window from 4 to 16 in. holds all three middle-band runs: 1-1/8 in., which is over 1 in. **Reject, PS-1 6.4(b), 1-1/8 in. accumulated in 12 in.**

Two points from this example are worth fixing in your memory. First, a long shallow run looks bad and is perfectly acceptable. Second, a short deep run looks minor and rejects the weld on its own. Depth sets the band; only then does length matter.

> **What the exam asks:** Expect a drawing with several undercut runs of different depths. The wrong answers come from adding the shallow runs into the accumulated length, from missing a single run over 1/16 in., or from checking only the first 12 in.

## Porosity in Groove Welds (PS-1 6.5(a))

The pore allowance in 6.5(b) belongs to fillet welds only. For groove welds PS-1 6.5(a) is short: **no visible porosity is acceptable.**

That means:

- One visible pore of any size rejects a groove weld.
- There is no 1/32 in. cut-off for groove welds. The "not counted" sentence is part of the fillet weld rule in 6.5(b); it does not carry over to 6.5(a).
- No window arithmetic is needed. You only need to identify the joint type.

So the first thing to settle before any porosity question is: **is this a groove weld or a fillet weld?** Look at the drawing label, the joint shown, or the WPS the weld was made to. Exhibit B-1 (WPS-01) covers single-V groove welds, so a weld made to WPS-01 is judged by 6.5(a). Exhibit B-3 (WPS-02) covers fillet welds, so a weld made to WPS-02 is judged by 6.5(b).

**Worked example.** A 6 in. butt joint welded to WPS-01 shows one 1/32 in. pore on the face. A candidate who reaches for 6.5(b) would find 1/32 in. well under 1/4 in. and accept. But the weld is a groove weld, so 6.5(a) applies. **Reject, PS-1 6.5(a), one visible pore 1/32 in.** The exact same pore in a fillet weld would be acceptable.

> **What the exam asks:** A single small pore in a butt weld is one of the most common traps. Read the joint type before you read the pore size.

## Cracks and Craters (PS-1 6.1 and 6.3)

### Cracks

PS-1 6.1: **no crack of any size is acceptable.** There is no length limit and no window. Once you have identified a crack, the decision is made; measuring its length is only for the record.

Cracks are worth extra care at the identify step because they can be small and tight. Look along the weld face, both toes and especially at the ends of the bead. Hold the flashlight low and to the side so the edges of a crack cast a shadow, and use the magnifier on anything that looks like a fine line. Transverse cracks run across the weld; longitudinal cracks run along it. Both are rejected.

### Craters

PS-1 6.3: craters shall be **filled to the full cross-section of the weld.** A crater is the dish left where the welder broke the arc. If the surface at the stop dips below the line of the bead, the weld does not have its full cross-section at that spot and it fails 6.3, even with no crack in it.

Craters are also where cracks like to form, because the last metal to freeze shrinks with no fresh metal to feed it. These **crater cracks** are often star-shaped or a short line in the middle of the dish. A crater crack is judged by 6.1, so a crater that has been filled to full size but contains a crack is still rejected. An unfilled crater that also contains a crack fails both 6.3 and 6.1; record both.

> **Bench tip:** Check every stop and every restart, not just the final end of the weld. A tie-in in the middle of a long weld can leave a crater too.

> **What the exam asks:** Crack questions are quick points: any crack rejects. Crater questions test whether you know an unfilled crater rejects on its own under 6.3, without a crack.

## One Weld, Several Checks

PS-1 Section 6 opens by saying a weld that fails **any** item is rejected. That has two practical effects:

- **Passing one check proves nothing about the others.** A fillet weld with perfect porosity results can still fail for an unfilled crater, a crack, deep undercut or overlap (PS-1 6.10).
- **One failure is enough.** Once a weld fails one item, it is rejected. On the job you still note every failure you find, because the repair has to fix all of them.

A practical order on a replica:

1. Cracks (6.1), anywhere, including inside craters.
2. Craters (6.3) at every stop.
3. Overlap (6.10) and fusion (6.2) at the toes.
4. Undercut (6.4): bands, then accumulated length.
5. Porosity (6.5): groove or fillet first, then the count.
6. Size and profile checks covered in Chapters 6 and 7.

Cracks go first because they decide the weld instantly and are easy to miss once you are busy counting pores.

> **What the exam asks:** Questions of the form "Which finding does NOT by itself cause rejection?" list several discontinuities. Run each one through its clause separately.

## Recording the Result (PS-1 Section 11)

A decision that is not written down did not happen. PS-1 11.1 requires the inspector to record, for **each weld inspected**:

- weld identification;
- date;
- WPS used;
- welder identification;
- result (accept or reject);
- and, **for rejects**, the PS-1 clause and the measured value.

PS-1 11.2 adds that a rejected weld shall be **marked at the location of the defect** and listed on a **nonconformance report (NCR)**. PS-1 11.3 says a repaired weld is re-inspected to the **same criteria** as the original weld. A repair is not judged more gently because someone has already worked on it.

**Sample entries:**

| Weld | Date | WPS | Welder | Result | Clause and measured value |
|---|---|---|---|---|---|
| F-12 | 3/14/26 | WPS-02 | W-14 | Reject | 6.5(b): 9/32 in. counted porosity in 1 in. (1.7–2.7 in.) |
| F-13 | 3/14/26 | WPS-02 | W-14 | Accept | — |
| G-4 | 3/14/26 | WPS-01 | W-14 | Reject | 6.5(a): one visible pore, 1/32 in., at 2 in. |

Notice that each reject names the clause **and** gives the number and the location. "Too much porosity" is not a record. "6.5(b), 9/32 in. in the 1 in. window from 1.7 to 2.7 in." tells the next person exactly what to repair and how to check it again.

> **What the exam asks:** Record-keeping questions ask what must be written for every weld, what extra must be written for a reject, and what happens to a rejected and then repaired weld. The answers are in PS-1 11.1 to 11.3; on exam day, find the equivalent section in the book you are given.

## Practice Questions

**8-1.** Per PS-1 2.3, a discontinuity is classed as linear when:

A. it is longer than 1/8 in.
B. its length is more than three times its width
C. its length is at least twice its width
D. it lies along the axis of the weld

**8-2.** An indication measures 3/32 in. long and 1/32 in. wide. Per PS-1 2.3 it is:

A. linear, because the ratio is over 3
B. linear, because its width is 1/32 in. or more
C. impossible to classify without its depth
D. rounded, because a ratio of exactly 3 is not more than three times

**8-3.** An indication measures 1/4 in. long and 1/16 in. wide. Per PS-1 2.3 it is:

A. linear, because its length is four times its width
B. rounded, because its width is 1/32 in. or larger
C. rounded, because its width is one quarter of its length
D. linear only if it is longer than 1/4 in.

![A long thin linear indication with L/W of 6 beside a nearly round indication with L/W of 1.5](../images/diagrams/ch08-linear-vs-rounded.png)

*Figure for Question 8-4.*

**8-4.** The rounded indication on the right of the figure is 1/16 in. wide. If it grew longer while its width stayed 1/16 in., what is the greatest length it could reach and still be rounded per PS-1 2.3?

A. 1/8 in.
B. 5/32 in.
C. 3/16 in.
D. 1/4 in.

**8-5.** Per PS-1 6.1, what is the longest crack acceptable in a fillet weld?

A. 1/32 in.
B. 1/16 in.
C. 1/8 in., if it is not at the end of the weld
D. No crack of any size is acceptable

**8-6.** Per PS-1 6.5(b), pores smaller than what diameter are not counted in a fillet weld?

A. 1/32 in.
B. 1/64 in.
C. 1/16 in.
D. 3/32 in.

**8-7.** Which of these pores in a fillet weld is NOT counted in the PS-1 6.5(b) sum?

A. A 1/32 in. pore
B. A 1/64 in. pore
C. A 3/64 in. pore
D. A 1/16 in. pore

![Seven pores in a strip with their diameters; the three 1/64 in. pores are crossed out](../images/diagrams/ch08-pore-sizing.png)

*Figure for Question 8-8.*

**8-8.** The strip is part of a fillet weld. What sum of pore diameters counts under PS-1 6.5(b)?

A. 9/32 in.
B. 23/64 in.
C. 5/16 in.
D. 3/8 in.

**8-9.** PS-1 6.5(b) limits the counted pore diameters in a fillet weld to:

A. 1/4 in. in any 1 in. and 1/2 in. in any 12 in.
B. 1/2 in. in any 1 in. and 1/4 in. in any 12 in.
C. 1/4 in. in any 12 in. only
D. 1/8 in. in any 1 in. and 1/2 in. in any 12 in.

**8-10.** Per PS-1 2.5, "in any 12 in." of weld means:

A. the first 12 in. measured from the start of the weld
B. any 12 in. window that can be placed anywhere on the weld
C. each fixed 12 in. block measured from the start of the weld
D. the total of the weld averaged over each 12 in. of its length

**8-11.** For which PS-1 phrase does a measured value exactly equal to the stated number NOT satisfy the phrase?

A. "shall not exceed 1/4 in."
B. "1 in. or less"
C. "up to 1/32 in."
D. "over 1/16 in."

**8-12.** In the decision method of this chapter, what is the first step?

A. Identify what the discontinuity is
B. Measure its size
C. Turn to Section 6 of the specification
D. Compare it with the limit

![Flow chart: identify, measure, find the clause, compare, then accept or reject and record](../images/diagrams/ch08-decision-flow.png)

*Figure for Question 8-13.*

**8-13.** According to the flow chart, when a measured value is over the limit, what must be recorded with the reject?

A. Only the weld identification
B. Only the welder's name
C. The specification clause and the measured value
D. The time of day and the inspector's initials

**8-14.** What is the most reliable way to find the worst 1 in. window of porosity on a fillet weld?

A. Check the fixed blocks 0–1 in., 1–2 in., 2–3 in. and so on
B. Start a window at each counted pore in turn, add the pores within 1 in. after it, and keep the largest sum
C. Divide the total counted sum by the weld length in inches
D. Check only the 1 in. around the largest pore

![24 in. weld with five 1/8 in. pores and a 12 in. window bracket from 4 to 16 in.](../images/diagrams/ch08-sliding-window.png)

*Figure for Question 8-15.*

**8-15.** The drawing shows a 24 in. fillet weld. What is the greatest sum of counted pore diameters in any 12 in. of this weld?

A. 1/4 in.
B. 3/8 in.
C. 1/2 in.
D. 5/8 in.

![4 in. fillet weld with pores of 1/16, 3/32, 1/16 and 1/16 in. along a rule](../images/diagrams/ch08-st-01.png)

*Figure for Question 8-16.*

**8-16.** What is the greatest sum of counted pore diameters in any 1 in. of this fillet weld?

A. 1/8 in.
B. 1/4 in.
C. 5/32 in.
D. 9/32 in.

![4 in. fillet weld with pores of 3/32, 3/32, 1/16 and 1/32 in. along a rule](../images/diagrams/ch08-st-02.png)

*Figure for Question 8-17.*

**8-17.** Per PS-1 6.5(b), this fillet weld is:

A. acceptable, because the worst 1 in. holds exactly 1/4 in., which does not exceed the limit
B. rejected, because 1/4 in. in 1 in. reaches the limit
C. rejected, because the total of 9/32 in. exceeds 1/4 in.
D. acceptable, because only fixed 1 in. blocks are checked

![4 in. fillet weld with pores of 1/16, 1/8, 3/32 and 1/16 in. along a rule](../images/diagrams/ch08-st-03.png)

*Figure for Question 8-18.*

**8-18.** Per PS-1 6.5(b), this fillet weld is:

A. acceptable, because the total of 11/32 in. is under 1/2 in.
B. rejected, because a 1 in. window holds 9/32 in., which exceeds 1/4 in.
C. acceptable, because the largest single pore is only 1/8 in.
D. rejected, because the total of 11/32 in. exceeds 1/4 in. in 12 in.

![4 in. fillet weld with a 3/32 and a 1/8 in. pore and several 1/64 in. dots](../images/diagrams/ch08-st-04.png)

*Figure for Question 8-19.*

**8-19.** What is the counted sum in the worst 1 in. of this fillet weld, and the verdict per PS-1 6.5(b)?

A. 19/64 in., reject
B. 19/64 in., accept
C. 7/32 in., reject
D. 7/32 in., accept

![4 in. fillet weld with a 1/16 in. pore near the start and 1/8 and 5/32 in. pores near the end](../images/diagrams/ch08-st-05.png)

*Figure for Question 8-20.*

**8-20.** Which statement about this fillet weld is correct per PS-1 6.5(b)?

A. Each fixed 1 in. block holds 1/4 in. or less, so the weld is acceptable.
B. The worst 1 in. holds 11/32 in., so the weld is rejected.
C. A 1 in. window from 2-1/2 in. to 3-1/2 in. holds 9/32 in., so the weld is rejected.
D. The worst 1 in. holds 3/16 in., so the weld is acceptable.

![4 in. fillet weld with a 3/16 in. pore followed by three 1/32 in. pores](../images/diagrams/ch08-st-06.png)

*Figure for Question 8-21.*

**8-21.** Per PS-1 6.5(b), this fillet weld is:

A. rejected, because the 1/32 in. pores are counted and the worst 1 in. holds 9/32 in.
B. acceptable, because the 1/32 in. pores are ignored and the worst 1 in. holds 3/16 in.
C. acceptable, because the total of 9/32 in. is under 1/2 in.
D. rejected, because a single pore may not exceed 1/8 in.

![14 in. fillet weld with pores of 1/8, 3/32, 1/8, 3/32 and 1/8 in. spread along it](../images/diagrams/ch08-st-07.png)

*Figure for Question 8-22.*

**8-22.** What is the greatest sum of counted pore diameters in any 12 in. of this 14 in. fillet weld?

A. 9/16 in.
B. 7/16 in.
C. 3/8 in.
D. 1/2 in.

![12 in. fillet weld with pores of 1/8, 1/8, 3/32, 3/32 and 1/16 in.](../images/diagrams/ch08-st-08.png)

*Figure for Question 8-23.*

**8-23.** Per PS-1 6.5(b), this 12 in. fillet weld is:

A. rejected, because the total reaches 1/2 in.
B. rejected, because 1/8 in. pores exceed the 1 in. limit
C. acceptable, because welds exactly 12 in. long are exempt from the 12 in. limit
D. acceptable, because 1/2 in. in 12 in. does not exceed the limit

![12 in. fillet weld with pores of 1/8, 1/8, 1/8, 3/32 and 1/16 in.](../images/diagrams/ch08-st-09.png)

*Figure for Question 8-24.*

**8-24.** What is the counted sum for this 12 in. fillet weld, and the verdict per PS-1 6.5(b)?

A. 1/2 in., accept
B. 15/32 in., accept
C. 17/32 in., reject
D. 9/16 in., reject

![24 in. fillet weld with seven pores, four 1/8 in. pores grouped between 7 and 13 in.](../images/diagrams/ch08-st-10.png)

*Figure for Question 8-25.*

**8-25.** Which statement about this 24 in. fillet weld is correct per PS-1 6.5(b)?

A. The window from 6 to 18 in. holds 19/32 in., so the weld is rejected.
B. The block from 0 to 12 in. holds 7/16 in., so the weld is acceptable.
C. The block from 12 to 24 in. holds 9/32 in., so the weld is acceptable.
D. The total of 23/32 in. averages under 1/2 in. per 12 in., so the weld is acceptable.

![14 in. fillet weld with four large pores and many 1/64 in. dots](../images/diagrams/ch08-st-11.png)

*Figure for Question 8-26.*

**8-26.** What is the counted sum for this 14 in. fillet weld, and the verdict per PS-1 6.5(b)?

A. 5/8 in., reject
B. 15/32 in., accept
C. 15/32 in., reject
D. 1/2 in., accept

**8-27.** An 8 in. fillet weld has counted pores of 3/32 in. at 1/2 in., 1/8 in. at 2-1/2 in., 1/8 in. at 4-1/2 in., 3/32 in. at 6-1/2 in. and 1/8 in. at 7-3/4 in. Per PS-1 6.5(b) the weld is:

A. acceptable, because a weld shorter than 12 in. is not checked against the 12 in. limit
B. acceptable, because no 1 in. window holds more than 1/8 in.
C. rejected, because a 1/8 in. pore is over the single-pore limit
D. rejected, because the whole weld lies within one 12 in. window and its 9/16 in. exceeds 1/2 in.

**8-28.** Per PS-1 6.4, undercut is acceptable at any length when its depth is:

A. 1/32 in. or less
B. 3/64 in. or less
C. 1/16 in. or less
D. Undercut is never acceptable at any length

**8-29.** Per PS-1 2.4, "accumulated length" means:

A. the length of the longest single discontinuity
B. the sum of the lengths of all discontinuities of every type
C. the sum of the lengths of all discontinuities of one type within the stated length of weld
D. the weld length minus the length that is free of discontinuities

**8-30.** A 12 in. fillet weld has undercut 1/32 in. deep along 8 in. of one toe and no other discontinuities. Per PS-1 6.4 the weld is:

A. rejected, because the undercut exceeds 1 in. in 12 in.
B. acceptable, because undercut up to 1/32 in. deep is allowed at any length
C. rejected, because the undercut covers more than 10% of the weld
D. acceptable only after the undercut is repaired

**8-31.** A 12 in. fillet weld has two runs of undercut, each 3/64 in. deep: one 5/8 in. long and one 1/2 in. long. Per PS-1 6.4 the weld is:

A. acceptable, because each run is under 1 in. long
B. acceptable, because 3/64 in. is under 1/16 in., so length does not matter
C. rejected under 6.4(c), because 3/64 in. is too deep
D. rejected under 6.4(b), because the accumulated length of 1-1/8 in. exceeds 1 in.

**8-32.** An 18 in. fillet weld has two runs of undercut, each 3/64 in. deep and 3/4 in. long. One starts at 2 in. and the other at 12-1/2 in. Per PS-1 6.4 the weld is:

A. rejected, because a 12 in. window from 2 in. to 14 in. holds 1-1/2 in. of undercut
B. acceptable, because 1-1/2 in. over 18 in. is 1 in. per 12 in.
C. acceptable, because the blocks 0–12 in. and 12–18 in. each hold only 3/4 in.
D. rejected under 6.4(c), because 3/64 in. is over 1/32 in.

![12 in. fillet weld with three undercut runs: 1/32 in. deep 3 in. long, 3/64 in. deep 1/2 in. long, 3/64 in. deep 1/4 in. long](../images/diagrams/ch08-st-12.png)

*Figure for Question 8-33.*

**8-33.** What accumulated length of undercut counts toward the PS-1 6.4(b) limit on this weld?

A. 3-3/4 in.
B. 3 in.
C. 3/4 in.
D. 1/2 in.

![12 in. fillet weld with undercut runs of 3/64 in. by 1/2 in., 1/16 in. by 1/2 in., and 3/64 in. by 1/4 in.](../images/diagrams/ch08-st-13.png)

*Figure for Question 8-34.*

**8-34.** Per PS-1 6.4, this fillet weld is:

A. acceptable, because no single run is longer than 1/2 in.
B. rejected, because 1-1/4 in. of undercut over 1/32 in. deep in 12 in. exceeds 1 in.
C. rejected under 6.4(c), because one run is 1/16 in. deep
D. acceptable, because only the 1/16 in. run is counted

![12 in. fillet weld with undercut runs of 1/32 in. by 1/2 in. and 5/64 in. by 1/4 in.](../images/diagrams/ch08-st-14.png)

*Figure for Question 8-35.*

**8-35.** Per PS-1 6.4, this fillet weld is:

A. acceptable, because the accumulated 6.4(b) length is zero
B. acceptable, because the total undercut is only 3/4 in.
C. rejected under 6.4(b), because 3/4 in. of undercut exceeds the limit
D. rejected under 6.4(c), because the 5/64 in. deep run is over 1/16 in.

![12 in. fillet weld with two undercut runs, each 1/16 in. deep and 1/2 in. long](../images/diagrams/ch08-st-15.png)

*Figure for Question 8-36.*

**8-36.** Per PS-1 6.4, this fillet weld is:

A. acceptable: 1/16 in. falls in 6.4(b) and the accumulated 1 in. equals the limit
B. rejected under 6.4(c), because 1/16 in. deep is over the limit
C. rejected under 6.4(b), because 1 in. of undercut exceeds the limit
D. acceptable under 6.4(a), because undercut is allowed at any length

**8-37.** Per PS-1 6.5(a), how much visible porosity is acceptable in a groove weld?

A. 1/4 in. in any 1 in.
B. Any number of pores smaller than 1/32 in.
C. None
D. 1/2 in. in any 12 in.

**8-38.** The only visible indication on a groove weld is one 1/64 in. pore. Per PS-1 the weld is:

A. acceptable, because pores under 1/32 in. are not counted
B. rejected under 6.5(a), because the 1/32 in. cut-off belongs only to the fillet weld rule
C. acceptable if the pore is in the reinforcement
D. not decidable until the weld is radiographed

**8-39.** Using Exhibit B-1 (WPS-01), a completed weld made to this WPS shows one 3/64 in. surface pore and nothing else. Per PS-1 the weld is:

A. acceptable under 6.5(b), because 3/64 in. is under 1/4 in.
B. acceptable, because the pore is smaller than 1/16 in.
C. rejected only if a second pore lies within 1 in.
D. rejected under 6.5(a), because WPS-01 covers groove welds

![6 in. groove weld in a butt joint with one 1/16 in. pore](../images/diagrams/ch08-st-16.png)

*Figure for Question 8-40.*

**8-40.** Per PS-1, this weld is:

A. rejected under 6.5(a), because no visible porosity is allowed in a groove weld
B. acceptable, because 1/16 in. is under 1/4 in. in any 1 in.
C. acceptable, because only pores of 3/32 in. and larger are counted
D. rejected, because 1/16 in. is over a 1/32 in. single-pore limit

**8-41.** The crater at the end of a fillet weld has been filled to full cross-section, but a 1/16 in. star-shaped crack is visible in it. Per PS-1 the weld is:

A. acceptable, because 6.3 is met
B. acceptable, because the crack is under 1/8 in.
C. rejected under 6.1
D. rejected under 6.3 only

**8-42.** At the stop of a fillet weld, the surface dips below the line of the bead. There is no crack. Per PS-1 the weld is:

A. acceptable, because there is no crack
B. rejected under 6.3
C. acceptable if the dip is less than 1/16 in. deep
D. rejected under 6.1

![6 in. fillet weld with a transverse crack 1/4 in. long near the middle](../images/diagrams/ch08-st-17.png)

*Figure for Question 8-43.*

**8-43.** Per PS-1, this fillet weld is:

A. acceptable, because the crack is under 1/2 in. long
B. acceptable, because transverse cracks are judged only by bend test
C. acceptable, because the crack length is averaged over the 6 in. weld
D. rejected under 6.1, because no crack of any size is acceptable

![6 in. fillet weld ending in a crater that sits below the bead surface](../images/diagrams/ch08-st-18.png)

*Figure for Question 8-44.*

**8-44.** Which PS-1 clause rejects this fillet weld?

A. 6.3
B. 6.1
C. 6.5(b)
D. 6.10

**8-45.** A fillet weld was made to WPS-02 (Exhibit B-3). Which single finding would NOT by itself cause rejection per PS-1?

A. A 1/8 in. crack at one toe
B. Overlap at one toe
C. One 3/32 in. pore with no other pores on the weld
D. Undercut 5/64 in. deep and 1/4 in. long

**8-46.** On a fillet weld face you find an indication 3/16 in. long and 1/32 in. wide. What is the best action?

A. Add 3/16 in. to the porosity sum
B. Treat it as linear, not as a pore; identify what it is (for example a crack, judged by 6.1) and apply that clause
C. Ignore it, because its width is only 1/32 in.
D. Add its 1/32 in. width to the porosity sum

**8-47.** Per PS-1 11.1, which items must be recorded for every weld inspected, accepted or rejected?

A. Weld identification and result only
B. Result, plus the clause and measured value even for accepted welds
C. Welder identification and filler metal lot number
D. Weld identification, date, WPS used, welder identification and result

**8-48.** Which item is NOT required by PS-1 11.1?

A. The WPS used
B. The welder identification
C. The electrode lot number
D. The date

**8-49.** Per PS-1 11.2, a rejected weld shall be:

A. marked at the location of the defect and listed on a nonconformance report
B. ground out immediately by the inspector
C. painted along its full length
D. reported verbally to the welder

**8-50.** Per PS-1 11.3, a repaired weld is:

A. inspected only at the repair, to relaxed criteria
B. re-inspected to the same criteria as the original weld
C. accepted without inspection if the welder is qualified
D. inspected only if a new WPS was written
