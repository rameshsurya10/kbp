# Chapter 1 — Reading a Specification

Part B is an open-book test, but open-book does not mean easy. The answer is printed somewhere in the book you are handed, and the skill being tested is finding the right sentence fast, reading it exactly as written, and applying it to what you measured. This chapter teaches that skill using Practice Specification PS-1 (Appendix A), so that every later chapter can say "per PS-1" and you already know how to look it up.

## What a Specification Is — and What It Is Not

A welded job is controlled by several documents at once. They answer different questions, and the first habit of a good inspector is knowing which document answers which question.

| Document | The question it answers | Who usually writes it |
|---|---|---|
| **Code** | What are the minimum rules for this kind of structure, written for a whole industry? | A standards body (AWS, ASME, API) |
| **Specification** | What are the rules for *this* job or *this* owner? | The owner, the engineer or the contract |
| **Drawing** | What shape and size is the part, and where are the welds? | The designer or detailer |
| **WPS** (welding procedure specification) | How exactly is this weld to be made — process, filler, amps, volts, preheat? | The fabricator, backed by a PQR |
| **PQR** (procedure qualification record) | What happened when the procedure was actually tested, and did it pass? | The fabricator, certified by its engineer |
| **Welder qualification record** | Which welds is this person allowed to make? | The fabricator or a test facility |
| **MTR** (mill test report) | What is this heat of steel, and what were its tested properties? | The steel mill |

A **code** is a general rulebook. It becomes binding when a contract or a law says it applies. A **specification** is narrower: it is the rulebook for one job, one owner or one product line. It often says "follow such-and-such code, except for these changes." On Part B you are handed a book that plays the role of the specification. PS-1 plays that role in this book.

A **drawing** tells you *what* to build. It gives weld sizes, lengths, locations and joint details, usually through welding symbols. It rarely tells you how good the weld has to look; that is the specification's job.

A **WPS** tells the welder *how* to make one type of weld. It is a recipe: process, filler metal, joint design, position, amps, volts, travel speed, preheat. It must be supported by a **PQR** that proves the recipe works (PS-1 10.1).

Why this matters on the exam: many wrong answers are "right answers from the wrong document." If a question asks whether a weld is acceptable, the WPS is the wrong place to look; acceptance lives in the specification. If a question asks what amperage was allowed, the specification is the wrong place to look; that lives in the WPS.

> **What the exam asks:** Expect a few questions that test whether you know which document holds the answer — WPS for settings, drawing for size and location, specification for acceptance, MTR for the steel itself.

## How a Specification Is Organized

Most welding specifications follow the life of a weld, from start to finish. PS-1 is laid out the same way, and its section titles make a useful map (see Figure 1-1 and the table below):

![PS-1 drawn as a chain of eight parts from Scope down to Records, with section numbers](../images/diagrams/ch01-spec-anatomy.png)

*Figure 1-1. PS-1 runs in job order, from scope to records. The two shaded parts, workmanship (visual acceptance) and test acceptance, hold the limits most Part B questions ask you to apply.*

| PS-1 section | Stage of the job | Typical questions it answers |
|---|---|---|
| 1 Scope | Before anything | Does this book apply? Which document wins a conflict? |
| 2 Definitions | Before anything | What does a word mean *in this book*? |
| 3 Materials and consumables | Receiving and storage | Which filler goes with which steel? How are electrodes stored? |
| 4 Joint preparation and fit-up | Before welding | Is this root opening, gap or offset acceptable? |
| 5 Preheat and interpass | Before and during welding | How hot must the steel be? How hot may it get? |
| 6 Visual acceptance | After welding | Is this undercut, porosity, size or convexity acceptable? |
| 7 Bend tests | Qualification testing | Does this bent specimen pass? |
| 8 Tension tests | Qualification testing | Did this specimen reach the required strength? |
| 9 Welder qualification | Paperwork | What is this welder qualified to do? |
| 10 WPS | Paperwork | Does this procedure need requalifying? Is this heat input allowed? |
| 11 Inspection records | After inspection | What must the report say? |

Learn the map before you learn the numbers. If you know that undercut lives in "the visual acceptance section" and preheat lives in "the preheat section," you can find the number in seconds. If you try to remember the numbers instead, you will mix them up under pressure — and you do not need to remember them, because the book is open in front of you.

### Read the scope and definitions first

The scope tells you whether the book applies at all. PS-1 1.1 limits it to carbon steel under **static loading**, 1/8 in. to 1-1/2 in. thick. A question about a 2 in. plate, or about a bridge girder under cyclic loading, is outside PS-1, and the honest answer is that PS-1 does not cover it.

Definitions matter because a specification may use an everyday word in a narrow way. In PS-1, "linear" has an exact meaning (2.3: length more than three times width), and "in any 12 in." has an exact meaning (2.5). If a stem uses a word that the definitions section defines, use the book's meaning, not the everyday one.

> **What the exam asks:** Questions often turn on a defined word. When a stem uses a term like "linear," "accumulated length" or "nominal size," check the definitions before you answer.

## Finding the Governing Clause Fast

The **governing clause** is the one sentence that decides the question. Your goal on every "per the specification" question is to land on it quickly and read it completely.

### The five-step lookup

1. **Name the topic in one or two words.** "Undercut." "Preheat." "Root gap." "Welder positions."
2. **Go to the section** that covers that stage of the job (use the map above or the table of contents).
3. **Find the clause or table** for that topic. Read its title and every column heading, including units.
4. **Read the whole clause**, including the lines under the table and any lettered sub-items — (a), (b), (c). The exception is often in the last line.
5. **Compare and decide.** Put your measured value next to the limit and say out loud which is bigger.

### Reading a table correctly

Most Part B numbers live in tables. Tables cause more wrong answers than any other part of a specification, for three reasons.

**Boundary words.** "Up to 3/4 in." *includes* 3/4 in. "Over 3/4 in." *does not include* 3/4 in. So in PS-1 5.1 a plate exactly 3/4 in. thick falls in the first row (50°F), not the second. In PS-1 6.7 a face width of exactly 3/8 in. falls in the "3/8 in. or less" row. Always ask: which row does my exact number fall in?

**Wrong row, wrong column.** PS-1 5.1 has two columns, G1 and G2. Reading the right row but the wrong column gives a confident wrong answer. Put a finger on the row, a second finger on the column, and read where they meet.

**What the table is measured on.** PS-1 5.1 is based on the *thickest part at the joint*. PS-1 4.4 is based on the *thinner part*. PS-1 6.7 is based on *face width*, not leg size. The heading tells you which measurement to use.

### Notes, conditions and lettered sub-items

The number in a table is rarely the whole rule. Look for:

- **Conditions** attached to a number. PS-1 6.9(b) allows suck-back up to 1/16 in. *provided the total weld thickness is at least the pipe wall thickness*. Both parts must be true.
- **Sentences under a table.** Under PS-1 6.7 there is a separate rule for concave fillets. A reader who stops at the table misses it.
- **Lettered sub-items** that work as steps. PS-1 6.4 is a three-step ladder: (a) up to 1/32 in. is fine at any length; (b) between 1/32 in. and 1/16 in. is fine only within a length limit; (c) over 1/16 in. is rejected.

### Phrases that change the answer

| Phrase | What it means | Common mistake |
|---|---|---|
| **"whichever is smaller"** | Work out every limit listed, then use the *lowest* one | Using only the first limit, or the larger one |
| **"whichever is greater"** / "if greater" | Work out each, use the *highest* | Using the first one listed |
| **"in any 12 in."** | Slide a 12 in. window anywhere along the weld; the limit must hold in *every* position of the window (PS-1 2.5) | Checking only the first 12 in., or only fixed 12 in. blocks |
| **"accumulated length"** | Add the lengths of all the pieces of one type inside the window (PS-1 2.4) | Judging each piece by itself |
| **"shall"** | A requirement. It must be done | Treating it as advice |
| **"may"** | Permission. It is allowed but not required | Treating it as a requirement |
| **"should"** | A recommendation, not a requirement | Treating it as a requirement |
| **"and" / "nor"** | Every condition must be met | Checking only one |
| **"or"** | Meeting any one condition is enough | Requiring all of them |

**"Whichever is smaller" in action.** PS-1 4.4 limits plate misalignment to 10% of the thinner part *or* 1/8 in., whichever is smaller. For thin plate, the 10% figure is smaller and controls. For thick plate, 1/8 in. is smaller and controls. The changeover is at 1-1/4 in. (10% of 1-1/4 in. = 0.125 in. = 1/8 in.). Below that thickness, 10% governs; above it, 1/8 in. governs.

**"In any 12 in." in action.** Suppose a 36 in. weld has two short undercut pieces, one near the 3 in. mark and one near the 13 in. mark. If you only look at "the first 12 in." and "the second 12 in.," each block contains one piece and both seem fine. But a 12 in. window placed from 3 in. to 15 in. contains *both* pieces. PS-1 2.5 says that window counts. Always ask: can I place one window that catches more?

> **Bench tip:** When a weld has several small discontinuities, lay a 12 in. steel rule (or a strip of paper cut to 12 in.) along the weld and slide it. Note where the most pieces fit under it at once. That is the window you judge.

> **What the exam asks:** Expect several stems built to catch a one-word mistake — reading the wrong table row at a boundary, missing "whichever is smaller," or judging undercut piece by piece instead of in a 12 in. window.

## Which Document Wins: The Precedence Rule

Sooner or later two documents disagree. A good specification says ahead of time which one wins. PS-1 1.3 says:

- for **dimensions**, the **drawing** governs;
- for **workmanship and acceptance**, **PS-1** governs.

That split makes sense. The designer knows how big the weld must be and where it goes; that is a design decision, so the drawing wins on size, length and location. The specification is the agreed standard of quality; that is a contract decision, so PS-1 wins on what counts as acceptable.

**Example A.** The drawing shows a 5/16 in. fillet weld 18 in. long. PS-1 has no opinion about the size; it only says the weld may not be shorter than the drawing shows (6.13). The drawing governs the size and length, so the nominal size is 5/16 in. and the minimum length is 18 in.

**Example B.** A note on the drawing says "minor undercut acceptable." PS-1 6.4 gives exact undercut limits. Undercut is an acceptance question, so PS-1 governs. The inspector judges undercut by 6.4, not by the word "minor."

**Example C.** The drawing shows a weld size in both inches and millimeters, and the two do not quite match. PS-1 1.4 says inches are the units of record; the metric value is for reference only. Use the inch value.

Real specifications have their own precedence rules, and they are not all the same. On the exam, look for the precedence clause in the book you are handed rather than assuming.

> **What the exam asks:** A conflict question usually has one answer that sounds sensible ("use the stricter one") but is not what the book says. Find the precedence clause and apply it literally.

## Worked Examples: Looking Things Up in PS-1

Each example follows the five-step lookup. Read along with Appendix A open.

### Example 1 — Plate misalignment

*A butt joint joins a 1/2 in. plate to a 3/4 in. plate. The offset between surfaces measures 3/32 in. Is it acceptable per PS-1?*

1. Topic: misalignment of a plate butt joint.
2. Section: fit-up, Section 4.
3. Clause: 4.4.
4. Read it all: "10% of the thinner part, or 1/8 in., whichever is smaller."
5. Compare:
   - Thinner part = 1/2 in. 10% of 1/2 in. = 0.050 in.
   - Second limit = 1/8 in. = 0.125 in.
   - Smaller = 0.050 in. That is the limit.
   - Measured 3/32 in. = 0.094 in. 0.094 > 0.050.

**Decision:** Reject per PS-1 4.4. A reader who used the thicker plate (10% of 3/4 in. = 0.075 in.) or took the 1/8 in. limit without comparing would still reject here — but on a different offset they would accept something that should fail. Use the thinner part, then take the smaller limit.

### Example 2 — Undercut in any 12 in.

*A fillet weld is 30 in. long. Undercut is found in two places, both 3/64 in. deep: a 3/4 in. piece starting 4 in. from the left end, and a 1/2 in. piece starting 11 in. from the left end. Elsewhere, undercut is no deeper than 1/32 in. Accept or reject?*

1. Topic: undercut.
2. Section: visual acceptance, Section 6.
3. Clause: 6.4.
4. Read all three sub-items. 3/64 in. is deeper than 1/32 in. (2/64 in.) and not deeper than 1/16 in. (4/64 in.), so sub-item (b) applies: accumulated length 1 in. or less in any 12 in. The shallow undercut elsewhere falls under (a) and is fine at any length.
5. Compare: the two deeper pieces span from 4 in. to 11-1/2 in. — well inside one 12 in. window (for example, 2 in. to 14 in.). Accumulated length = 3/4 in. + 1/2 in. = 1-1/4 in. 1-1/4 in. > 1 in.

**Decision:** Reject per PS-1 6.4(b). Record the depth (3/64 in.), the accumulated length (1-1/4 in.) and the window.

### Example 3 — Preheat for thick G2 steel

*A joint in 1-1/4 in. ASTM A992 plate is about to be welded. The shop is at 65°F. What is the minimum preheat, and where is it measured?*

1. Topic: preheat.
2. Section: 5.
3. First find the material group: PS-1 3.1 puts A992 in G2. Then table 5.1.
4. Thickest part 1-1/4 in. is in the "Over 3/4 in. to 1-1/2 in." row. Column G2: 225°F. The steel is above 32°F, so 5.4 does not add anything.
5. Clause 5.2: measure 3 in. from the joint, or a distance equal to the thickness if greater. 1-1/4 in. is less than 3 in., so measure 3 in. away, before the arc is started.

**Decision:** 225°F minimum, measured on the base metal 3 in. from the joint. Notice that this one question needed three clauses (3.1, 5.1, 5.2). That is normal on Part B.

### Example 4 — The boundary case

*Same steel, but the plate is exactly 3/4 in. thick. Minimum preheat?*

The first row reads "Up to 3/4 in." — which includes 3/4 in. Column G2: 50°F. A reader who sees "3/4" in both rows and picks the second will answer 225°F and be wrong.

### Example 5 — Cold steel

*A 1/2 in. A36 plate has been sitting outside at 20°F. What temperature must it be brought to?*

Table 5.1 gives 50°F (G1, up to 3/4 in.). But 5.4 adds a rule for steel below 32°F: heat to at least 70°F, or the table value if higher. 70°F is higher than 50°F, so the answer is 70°F, kept there during welding. The table alone gives the wrong answer; the clause after it changes it.

### Example 6 — Using an exhibit with the specification

*Using Exhibit B-1 (WPS-01), a fit-up shows a root opening of 5/16 in. and a groove angle of 52°. Acceptable?*

- WPS-01 says root opening 1/4 in. and groove angle 45°.
- PS-1 4.2: root opening ±1/16 in., so 3/16 in. to 5/16 in. Measured 5/16 in. is at the upper limit — acceptable.
- PS-1 4.2: groove angle −5° / +10°, so 40° to 55°. Measured 52° — acceptable.

The WPS gave the target; the specification gave the tolerance. Neither document answers the question alone.

> **What the exam asks:** Most Part B lookups chain two or three clauses together — a group from one table, a limit from another, a condition from a sentence below it. Slow down long enough to find every link.

## Open-Book Exam Strategy for Part B

Part B has 46 questions. Many are measurements on replicas and many are lookups in the book of specifications and exhibits. Time is the enemy, not knowledge.

### Budget your time

Work out your average time per question before you start: divide the time allowed (check your current AWS exam notice) by the 46 questions. At two hours, for example, that would be about 2-1/2 minutes per question. Some lookups take 30 seconds; some measurement questions take 4 minutes. The average is what matters.

### Two passes

1. **First pass:** answer every question you can settle quickly. When a question is going to take a long search or a tricky measurement, choose your best answer, mark the question number on your scratch sheet, and move on.
2. **Second pass:** return to the marked questions with the time you saved.

Never leave an answer blank on the first pass. Your score is the number of questions you answer correctly, so a blank can never earn a point and a reasoned guess sometimes will. Confirm the scoring rules in your current AWS exam information.

### Build your map before exam day

At the exam you are handed the book, and you should assume you may not tab, highlight or write in it unless the proctor says otherwise. So the map has to be in your head. While you study with PS-1:

- tab the sections you use most (fit-up, preheat, visual acceptance, qualification) so you learn where they sit;
- practice finding a clause from the table of contents alone, without tabs;
- time yourself: 30 seconds from "topic" to "clause" is a good target.

### Read the stem twice

Before you open the book, underline (or note) three things in the stem:

1. **The question being asked** — accept/reject, a maximum value, a minimum value, a clause number.
2. **The facts given** — material, thickness, weld type, measured value, position.
3. **Trap words** — "NOT," "first," "best," "per the WPS," "per PS-1."

A stem that says "Using Exhibit B-3" wants an answer from that exhibit. A stem that says "per PS-1" wants an answer from the specification. A stem that says both wants you to combine them.

### Write the arithmetic down

Every percentage, sum and unit conversion goes on scratch paper. Convert fractions to the same denominator (64ths are easiest) or to decimals before comparing. "Is 5/64 in. more than 1/16 in.?" becomes "Is 5/64 more than 4/64?" — and the answer is obvious.

> **Bench tip:** Keep a small fraction ladder on your scratch sheet at the start: 1/64 = 0.016, 1/32 = 0.031, 3/64 = 0.047, 1/16 = 0.063, 3/32 = 0.094, 1/8 = 0.125, 5/32 = 0.156, 3/16 = 0.188, 1/4 = 0.250. It saves time on every comparison.

> **What the exam asks:** Strategy is not scored directly, but it decides how many questions you reach. Expect lookups to be quick points if your map is solid, and measurement questions to be where the minutes go.

## Practice Questions

**1-1.** Which document tells the welder the amperage, voltage and electrode to use for a particular joint?

A. The specification
B. The WPS
C. The drawing
D. The mill test report

**1-2.** Per PS-1, PS-1 applies to welded carbon-steel structures under which type of loading?

A. Cyclic
B. Dynamic
C. Fatigue
D. Static

**1-3.** Per PS-1 1.3, the drawing shows a fillet weld 18 in. long, but an older shop sketch shows the same weld 15 in. long. Which document governs the length?

A. The drawing, because it governs dimensions
B. PS-1, because it governs workmanship
C. Whichever is longer, to be safe
D. The shop sketch, because it is more recent

**1-4.** Per PS-1 1.3, a drawing note says "undercut up to 1/16 in. acceptable at any length." Which document decides whether undercut is acceptable?

A. The drawing, because notes on drawings always govern
B. Whichever document is more lenient
C. PS-1, because it governs workmanship and acceptance
D. The shop foreman

**1-5.** Per PS-1 4.4, a butt joint joins a 1/2 in. plate to a 3/4 in. plate. What is the maximum allowed offset?

A. 1/8 in.
B. 0.050 in.
C. 0.075 in.
D. 1/16 in.

**1-6.** Per PS-1 4.4, a butt joint joins two 1-1/2 in. plates. What is the maximum allowed offset?

A. 1/8 in.
B. 0.150 in.
C. 3/16 in.
D. 1/16 in.

**1-7.** A clause sets two limits and ends with "whichever is smaller." How do you apply it?

A. Use the first limit listed
B. Use the larger limit, since either is allowed
C. Average the two limits
D. Work out both limits and use the lower one

**1-8.** Per PS-1 6.4, a 36 in. fillet weld has undercut 3/64 in. deep in two places: a 5/8 in. piece starting 3 in. from the left end and a 1/2 in. piece starting 13 in. from the left end. All other undercut is 1/32 in. or less. What is the correct decision?

A. Accept, because each 12 in. block from the left end contains less than 1 in.
B. Accept, because 3/64 in. is within the 1/32 in. allowance
C. Reject per 6.4(b), because one 12 in. window contains 1-1/8 in.
D. Reject per 6.4(c), because the undercut is deeper than 1/16 in.

**1-9.** Per PS-1 2.5, what does "in any 12 in." mean?

A. Any 12 in. window that can be placed anywhere along the weld
B. The first 12 in. of the weld only
C. Fixed 12 in. blocks measured from the start of the weld
D. The 12 in. at the center of the weld

**1-10.** Per PS-1 6.4, undercut exactly 1/32 in. deep runs the full 20 in. length of a fillet weld. What is the decision?

A. Reject per 6.4(b), because the accumulated length exceeds 1 in.
B. Accept per 6.4(a)
C. Reject per 6.4(c)
D. Accept only after the undercut is ground smooth

**1-11.** In a specification, the word "shall" indicates:

A. a recommendation
B. a permission
C. an optional practice
D. a mandatory requirement

**1-12.** Per PS-1 3.3, a can of E7018 electrodes is found to have been wet. What must be done?

A. Dry them per the manufacturer's directions and use them
B. Store them in an oven at 250°F before use
C. Discard them
D. Use them on G1 steel only

**1-13.** Per PS-1 5.1, a joint in 1-1/4 in. ASTM A992 plate is to be welded. The steel is at 65°F. What is the minimum preheat?

A. 150°F
B. 225°F
C. 50°F
D. 70°F

**1-14.** Per PS-1 5.1, a joint in 3/4 in. ASTM A572 Grade 50 plate is to be welded. The steel is at 60°F. What is the minimum preheat?

A. 50°F
B. 150°F
C. 225°F
D. 70°F

**1-15.** Per PS-1 5.2, preheat on a 1-1/4 in. plate is measured how far from the joint?

A. 1-1/4 in.
B. 1 in.
C. 3 in.
D. 6 in.

**1-16.** Per PS-1, a 1/2 in. ASTM A36 plate is at 20°F. To what minimum temperature must it be heated and kept during welding?

A. 32°F
B. 50°F
C. 150°F
D. 70°F

**1-17.** Per PS-1 6.5, a fillet weld has these surface pores within one 1 in. length: 1/16 in., 1/16 in., 3/32 in., and three pores of 1/64 in. There are no other pores in the weld. What is the decision?

A. Accept; the counted sum is 7/32 in., within 1/4 in.
B. Reject; the total of all pores is 17/64 in., over 1/4 in.
C. Reject; no visible porosity is allowed
D. Reject; any pore 1/16 in. or larger is rejected

**1-18.** Per PS-1 6.5, a complete joint penetration groove weld has a single visible surface pore 1/32 in. in diameter. What is the decision?

A. Accept, because pores smaller than 1/16 in. are not counted
B. Reject per 6.5(a)
C. Accept, because the sum is less than 1/4 in. in 1 in.
D. Accept if the pore is ground out

**1-19.** Per PS-1 6.7, a fillet weld has a face width of exactly 3/8 in. What is the maximum convexity?

A. 1/8 in.
B. 3/16 in.
C. 1/16 in.
D. 3/32 in.

**1-20.** Per PS-1 6.7, a fillet weld has a face width of 3/4 in. and a measured convexity of 5/32 in. What is the decision?

A. Accept; the limit is 3/16 in.
B. Accept; the limit is 5/32 in.
C. Accept; convexity is only limited on concave welds
D. Reject; the limit is 1/8 in.

**1-21.** Per PS-1 4.3, a T-joint to receive a 1/4 in. fillet weld has a root gap of 1/8 in. What is required?

A. Nothing; the gap is acceptable with no change
B. Increase the fillet leg to 3/8 in.
C. Reject the fit-up and correct it before welding
D. Increase the fillet leg to 5/16 in.

**1-22.** Per PS-1 4.3, a fillet weld root gap measures 1/4 in. What is the correct action?

A. Reject the fit-up and correct it before welding
B. Increase the fillet leg by 1/4 in.
C. Accept with no change
D. Reduce the fillet leg by 1/4 in.

**1-23.** Using Exhibit B-1 (WPS-01) and PS-1 4.2, what root opening range is acceptable at fit-up?

A. 1/4 in. to 5/16 in.
B. 1/8 in. to 3/8 in.
C. 3/16 in. to 1/4 in.
D. 3/16 in. to 5/16 in.

**1-24.** Using Exhibit B-1 (WPS-01) and PS-1 4.2, a groove angle measures 38°. What is the decision?

A. Accept; it is within 10° of 45°
B. Accept; it is within the −5° / +10° tolerance
C. Reject; it is below the 40° minimum
D. Reject; it is above the 55° maximum

**1-25.** Using Exhibit B-1 (WPS-01) and PS-1 4.2, a groove angle measures 54°. What is the decision?

A. Accept; the maximum is 55°
B. Reject; the maximum is 50°
C. Reject; the angle must be 45°
D. Reject; the maximum is 52°

**1-26.** Per PS-1 1.4, a drawing gives a weld size as "5/16 in. (8 mm)." Which value is the value of record?

A. 8 mm
B. 5/16 in.
C. Whichever is larger
D. Whichever is smaller

**1-27.** Which section of PS-1 should you open first to decide whether a crack in a finished production weld is acceptable?

A. Section 4
B. Section 7
C. Section 6
D. Section 11

**1-28.** Which of these is NOT a good open-book habit?

A. Reading a table's column headings and units before reading a value
B. Checking for lettered sub-items and sentences under a table
C. Marking a slow question and returning to it later
D. Reading the whole specification from the start for each question

**1-29.** Per PS-1 3.2, which filler metal may be used for SMAW fill passes on ASTM A572 Grade 50?

A. E6010
B. E7018
C. ER70S-6
D. E71T-1C

**1-30.** Per PS-1 3.2, may E6010 be used for the root pass on ASTM A992?

A. No; E6010 is approved for G1 root passes only
B. Yes, for root passes only
C. Yes, for any pass
D. Yes, if the steel is preheated

**1-31.** Exhibit B-6 (draft WPS-03) lists a maximum interpass temperature of 600°F. Which PS-1 clause shows this is wrong?

A. 5.1
B. 5.2
C. 5.3
D. 10.3

**1-32.** Using Exhibit B-5 and PS-1, what is the material group of the plate, and what minimum tensile strength would a reduced-section tension specimen of that group need to reach?

A. G1; 58,000 psi
B. G1; 65,000 psi
C. G2; 58,000 psi
D. G2; 65,000 psi

**1-33.** Per PS-1 3.5, a plate is marked with heat number 4B2217. The only mill test report on file is Exhibit B-5. What should the inspector do?

A. Hold the plate, because the marked heat number does not match the MTR
B. Accept the plate, because the digits are only transposed
C. Accept the plate, because the grade matches
D. Accept the plate, because the MTR tensile strength meets PS-1 8.1

**1-34.** During Part B, a lookup question is taking much longer than your time budget. What is the BEST action?

A. Keep searching until you find the clause, however long it takes
B. Mark your best answer, note the question number and return to it later
C. Leave it blank and never return
D. Skip to the last question and work backward

**1-35.** Per PS-1 6.6, a nominal 1/4 in. fillet weld is 30 in. long. One stretch 2-1/2 in. long, starting 10 in. from one end, has a leg of 3/16 in. The rest is full size. What is the decision?

A. Reject; no undersize is permitted
B. Reject; the undersize stretch is longer than 2 in.
C. Accept per 6.6(a)
D. Reject; the undersize is more than 1/16 in.
