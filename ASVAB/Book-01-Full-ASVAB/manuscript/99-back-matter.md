<!-- drafting-notes
Back matter for ASVAB Book 1 (Full ASVAB). Task 15. Carries zero practice items — it is
outside the 800-item budget the same way front matter is — so qa/measure.py must report
stems=0 for this file. No [VERIFY] tags: every exam-program fact restated here (subtest
list, AFQT composition, CAT/P&P item counts and timings, AO's administration on paper) is
already resolved per Task 3 and the shared AUTHORING-CONTEXT.md, not a fresh claim.

Four required pieces, per the Task 15 brief: (A) a formula card covering the arithmetic,
algebra and geometry relationships taught across chapters 3 and 4 (AR and MK); (B) a
200-word high-frequency Word Knowledge vocabulary list with original one-line definitions;
(C) a score-tracking sheet spanning the diagnostic and both practice tests; (D) a short
review request plus a repeat of the independent-study-aid statement and the free-resources
notice. The two full practice tests (21, 22) are being written concurrently by other agents
and were not read or touched — the tracking sheet asks the reader to fill in each test's
own per-subtest item counts from that test's own summary rather than guessing a split here,
and both tests are described as 160-item study instruments, not length-accurate
simulations of either official form (neither the 135-item CAT nor the 225-item P&P form
runs 160 items). Comment stripped at build.
-->

# Back Matter

\newpage

## Formula Card: Arithmetic Reasoning and Mathematics Knowledge

Every relationship used across Chapters 3 and 4 (AR and MK), in one place. This card is a
reminder, not a re-teach — if a line here doesn't make sense, go back to the section named
next to it.

### Rates, work, ratios, percent, averages (Ch. 3 — Arithmetic Reasoning)

- **Rate/time/distance:** `distance = rate x time` (3.1)
- **Combined rate, moving toward each other:** add the two rates to get the closing rate;
  divide the gap by that combined rate for time (3.1)
- **Combined rate, one chasing another:** subtract the rates for the closing rate (3.1)
- **Work rate:** convert each worker's time to a fraction of the job per hour, then add
  rates — never average or add raw times (3.2)
- **Worker-hours (worker-days):** workers x time = a fixed total; redistribute across a
  different number of equally able workers by dividing that total back out (3.2)
- **Ratio to fractional part:** a ratio of `a:b` puts one group at `a/(a+b)` of the whole
  and the other at `b/(a+b)` — not `a/b` of the whole (3.3)
- **Proportion (cross-multiply):** `a/b = c/d` -> `a x d = b x c`; keep matching units on
  the same side, top and bottom (3.3)
- **Similar shapes / shadows:** `height = shadow x (known height / known shadow)` (3.3)
- **Percent of:** `part = whole x (percent / 100)` (3.4)
- **Percent increase or decrease:** `change / original` — always divide by the *original*
  amount, never the new one (3.4)
- **Successive percents:** apply one at a time; multiply the successive *retained*
  fractions (e.g., two 25%-and-10% discounts: `0.75 x 0.90`), never add the percents (3.4)
- **Working backward from an "after" value:** `old x (1 + rate) = new`, so
  `old = new / (1 + rate)` (3.4)
- **Simple interest:** `interest = principal x rate x time`, time in years (3.4)
- **Mean and total:** `total = mean x count`; solve most average problems by moving
  between the two (3.5)
- **Weighted average:** rebuild each group's total separately and combine — never average
  two averages of different-sized groups (3.5)
- **Unit conversion:** write the conversion as a fraction equal to 1, arranged so the
  unwanted unit cancels; going to a *smaller* unit always gives a *bigger* number (3.6)

### Algebra (Ch. 4 — Mathematics Knowledge)

- **Exponents, multiplying like bases:** `x^a * x^b = x^(a+b)` (4.2)
- **Exponents, dividing like bases:** `x^a / x^b = x^(a-b)` (4.2)
- **Power of a power:** `(x^a)^b = x^(a*b)` (4.2)
- **Anything to the zero power:** `x^0 = 1` (4.2)
- **Power of a product:** `(kx^a)^b = k^b * x^(a*b)` — the coefficient gets the outside
  exponent too (4.2)
- **Roots do not distribute over addition:** `sqrt(a) + sqrt(b) != sqrt(a + b)` (4.2)
- **Order of operations:** grouping symbols, then exponents/roots, then multiplication and
  division left to right, then addition and subtraction left to right (4.3)
- **Like terms:** combine only terms with the identical variable part; add or subtract the
  coefficients and leave the variable part alone (4.4)
- **Distributing:** multiply the outside term across every term inside the parentheses,
  including its sign (4.4)
- **Binomial product:** `(x + m)(x + n) = x^2 + (m+n)x + mn` (4.4)
- **Linear equation:** isolate the variable by undoing operations in reverse order — undo
  addition/subtraction before multiplication/division (4.5)
- **Variable on both sides:** collect variable terms on one side, numbers on the other,
  before isolating (4.5)
- **Two-variable elimination:** add or subtract the two equations to cancel one variable,
  then back-substitute (4.5)
- **Rearranging a formula:** apply the same steps to isolate any letter; a division at the
  end applies to the *entire* other side (4.5)
- **Greatest common factor:** pull out everything every term shares, and divide *every*
  term by it (4.6)
- **Simple trinomial:** `x^2 + bx + c` factors to `(x+m)(x+n)` where `m*n = c` and
  `m+n = b` (4.6)
- **Difference of squares:** `a^2 - b^2 = (a+b)(a-b)` (4.6)
- **Perfect square trinomial:** `a^2 + 2ab + b^2 = (a+b)^2` (4.6)
- **Inequality sign flip:** multiplying or dividing both sides by a *negative* number
  reverses the inequality's direction; adding or subtracting never does (4.7)
- **Compound inequality:** apply the same operation to all three parts at once (4.7)

### Geometry (4.8)

| Shape | Formula |
|---|---|
| Rectangle area | `A = length x width` |
| Rectangle perimeter | `P = 2(length + width)` |
| Square area / perimeter | `A = side^2` / `P = 4 x side` |
| Triangle area | `A = 1/2 x base x height` (height is perpendicular to the base) |
| Triangle angle sum | interior angles total 180 degrees |
| Circle area | `A = pi x r^2` |
| Circle circumference | `C = 2 x pi x r = pi x diameter` |
| Rectangular box volume | `V = length x width x height` |
| Cylinder volume | `V = pi x r^2 x height` |
| Complementary angles | two angles that total 90 degrees |
| Supplementary angles | two angles that total 180 degrees |
| Vertical angles | angles opposite each other at a crossing — always equal |
| Pythagorean relationship | `leg^2 + leg^2 = hypotenuse^2`; common triples: 3-4-5, 5-12-13, 8-15-17, and their multiples |

If a problem gives a diameter, halve it to get the radius before doing anything else — the
single most common circle error on the test.

\newpage

## 200 High-Frequency Words for Word Knowledge

WK rewards words you already recognize on sight more than clever guessing under time
pressure — a word you have seen before is a word you no longer have to reason about. These
200 are common across ASVAB-level Word Knowledge and Paragraph Comprehension material.
Read a group at a sitting, cover the definitions, and test yourself before moving on. For
a method to handle a word that isn't on this list, see Chapter 5, section 5.1.

### Words 1-20

**abate** — to become less intense, or to reduce something's intensity
**abundant** — existing in large quantities
**accord** — agreement or harmony between people or things
**acute** — sharp or severe; also, quick to notice or understand
**adept** — highly skilled at something
**adjacent** — next to or bordering something
**adverse** — unfavorable or working against a good outcome
**aggregate** — a whole formed by combining separate parts
**alleviate** — to make suffering or a problem less severe
**ambiguous** — open to more than one interpretation
**amend** — to change something in order to improve or correct it
**amiable** — friendly and easy to get along with
**ample** — more than enough
**analogous** — similar in a way that supports a comparison
**anomaly** — something that departs from what is normal or expected
**apprehensive** — anxious about something that might happen
**arbitrary** — decided by random choice rather than reason
**articulate** — able to express ideas clearly
**ascertain** — to find something out for certain
**assert** — to state something confidently and firmly

### Words 21-40

**austere** — plain and severe, without comfort or luxury
**authentic** — genuine; of proven origin
**autonomous** — acting independently, not controlled by another
**avert** — to prevent or turn away something undesirable
**barren** — unable to produce vegetation, crops, or offspring
**belligerent** — hostile and eager to fight or argue
**benevolent** — kind and generous toward others
**bias** — an unfair tendency to favor one side
**bleak** — without hope or cheer; harsh
**blunt** — direct in speech, sometimes to the point of rudeness
**bolster** — to support or strengthen something
**boundary** — a line marking the limit of an area
**brittle** — hard but easily broken or snapped
**candid** — honest and direct, without holding back
**capacity** — the greatest amount something can hold or produce
**catalyst** — something that triggers a change or event
**caution** — great care taken to avoid danger or error
**chronic** — persisting for a long time; recurring constantly
**coherent** — logical and easy to follow
**collaborate** — to work jointly with others toward a shared goal

### Words 41-60

**commence** — to begin
**commodity** — a raw material or product that is bought and sold
**compatible** — able to exist or function together without conflict
**compensate** — to make up for a loss or shortfall
**complacent** — comfortably satisfied and unaware of a risk
**complement** — something that completes or improves another thing
**comply** — to act according to a rule or request
**comprehensive** — complete, covering everything needed
**compromise** — a settlement reached by each side giving up something
**concede** — to admit something is true, often reluctantly
**concise** — expressed clearly in few words
**condense** — to make something shorter or more compact
**confine** — to keep something within set limits
**conform** — to match expected rules or standards
**congested** — overcrowded or blocked by excess
**consecutive** — following one after another without a break
**consensus** — general agreement among a group
**constitute** — to form or make up a whole
**contaminate** — to make something impure by introducing a harmful substance
**contemplate** — to think about something carefully over time

### Words 61-80

**contend** — to struggle with a difficulty, or to argue a position
**contradict** — to say the opposite of what has been stated
**converge** — to come together from different directions
**conviction** — a firmly held belief
**corrode** — to wear away gradually through chemical action
**counter** — to act in opposition to something
**crucial** — extremely important; deciding an outcome
**cumulative** — growing larger through successive additions
**curtail** — to cut short or reduce
**debilitate** — to weaken someone or something
**decisive** — settling an issue conclusively
**deduce** — to reach a conclusion by reasoning from known facts
**defer** — to put an action off until later
**deficient** — lacking a necessary quality or amount
**deliberate** — done on purpose, after careful thought
**depict** — to represent something in words or an image
**deplete** — to use up a supply of something
**deprive** — to take something away from someone
**derive** — to obtain something from a stated source
**designate** — to officially assign a name, role, or purpose

### Words 81-100

**deter** — to discourage an action through fear of the consequences
**deviate** — to depart from an established course or standard
**devise** — to invent or plan something through careful thought
**diligent** — showing steady, careful effort
**diminish** — to make or become smaller or less
**discern** — to perceive or recognize something clearly
**discrepancy** — a difference between things that ought to match
**disperse** — to scatter in different directions
**distinct** — clearly different or separate
**diverse** — showing a range of different types
**document** — to record something in written or recorded form
**dominant** — most powerful or influential
**dormant** — inactive for a time, but able to become active again
**dubious** — doubtful; not to be relied on
**durable** — able to withstand wear and last a long time
**eccentric** — unconventional or slightly odd in behavior
**elicit** — to draw out a response or reaction
**eliminate** — to remove completely
**eminent** — well known and respected in a field
**empirical** — based on observation or experience rather than theory alone

### Words 101-120

**enact** — to make a law or plan official
**endure** — to withstand a hardship without giving way
**enhance** — to improve the quality or value of something
**enormous** — very great in size or amount
**equivalent** — equal in value, amount, or meaning
**erode** — to wear away gradually
**erratic** — irregular; not following a consistent pattern
**essential** — absolutely necessary
**evaluate** — to judge or assess the value of something
**evident** — clearly seen or understood
**exceed** — to go beyond a stated limit
**exempt** — released from an obligation that applies to others
**exert** — to apply force, effort, or influence
**exhaustive** — covering every part thoroughly
**expedite** — to make a process happen more quickly
**explicit** — stated clearly, leaving no room for doubt
**extensive** — covering a large area, range, or amount
**extract** — to remove or pull out, often with effort
**fabricate** — to construct something, or to invent a false account
**facilitate** — to make an action or process easier

### Words 121-140

**feasible** — capable of being done easily and practically
**fluctuate** — to rise and fall irregularly
**formidable** — impressive enough to inspire respect or fear
**fortify** — to strengthen something against attack or failure
**fragment** — a small piece broken off from something larger
**fundamental** — forming a necessary base or core part
**futile** — incapable of producing a useful result
**generate** — to produce or bring into existence
**genuine** — real; truly what it claims to be
**hazard** — a source of danger or risk
**hierarchy** — a system that ranks people or things by level
**hinder** — to create difficulty for someone's progress
**hostile** — unfriendly and openly opposed
**hypothesis** — a proposed explanation based on limited evidence
**ignite** — to set something on fire, or to spark an event
**illicit** — forbidden by law or rule
**immerse** — to involve oneself deeply in something
**imminent** — about to happen very soon
**impair** — to weaken or damage the function of something
**implement** — to put a plan or decision into effect

### Words 141-160

**imply** — to suggest something without stating it outright
**impose** — to force something to be accepted
**inadequate** — not sufficient for a purpose
**inclined** — tending toward a particular attitude or action
**incorporate** — to include something as part of a larger whole
**indicate** — to point out or show
**inevitable** — certain to happen; unavoidable
**infer** — to work out an idea from evidence, without being told directly
**inhibit** — to hold back or restrain
**initiate** — to cause something to begin
**innovative** — introducing new methods or ideas
**insight** — a clear, deep understanding of a situation
**integral** — essential to the completeness of a whole
**intermittent** — occurring at irregular intervals, not continuously
**intricate** — having many finely detailed, complex parts
**intrinsic** — belonging to something by its very nature
**inventory** — a complete list of items on hand
**isolate** — to set something apart from everything else
**justify** — to show that an action or decision is reasonable
**lenient** — tolerant and not harsh in judgment

### Words 161-180

**liable** — legally responsible, or likely to do or experience something
**magnitude** — the great size or importance of something
**maintain** — to keep something in its existing, working state
**mandatory** — required by rule or law
**marginal** — barely meeting a minimum; close to the limit
**mediate** — to intervene between two sides to settle a dispute
**meticulous** — extremely careful about details
**mitigate** — to make a bad situation less severe
**mobilize** — to organize people or resources for a purpose
**momentum** — the force a moving object or effort has built up
**negligible** — too small to be worth considering
**notable** — worth noticing; remarkable
**notify** — to inform someone officially of something
**obscure** — not clearly expressed, or not well known
**obsolete** — no longer used because something newer has replaced it
**optimal** — the best or most favorable option available
**orient** — to position or align correctly relative to surroundings
**pertinent** — directly relevant to the matter at hand
**plausible** — reasonable enough to seem believable
**precede** — to come before something else in time or order

### Words 181-200

**precise** — exact and accurate
**predominant** — present as the strongest or main element
**prevalent** — widespread at a given time or in a given area
**proficient** — skilled and competent at a task
**prohibit** — to formally forbid something
**prompt** — done without delay
**prone** — likely to experience or do something, usually undesirable
**rational** — based on clear reasoning rather than emotion
**reciprocal** — given or done in return; mutual
**redundant** — no longer needed because it repeats something else
**resilient** — able to recover quickly from difficulty
**sequential** — following a fixed order, one after another
**sparse** — thinly spread out
**stagnant** — not moving, changing, or developing
**subsequent** — coming after something else in time
**substantial** — considerable in size, value, or importance
**tentative** — not yet certain or fixed; provisional
**thorough** — complete and carried out with great care
**viable** — capable of working or succeeding
**volatile** — likely to change rapidly and unpredictably

\newpage

## Score-Tracking Sheet

This page tracks your raw subtest counts across the Chapter 2 diagnostic and both full
practice tests, so you can see which subtests are actually improving and which are stuck.
It does **not** calculate a Standard Score, an AFQT percentile, or anything the real
testing program would recognize as a score — that conversion depends on tables the
Department of Defense does not publish for outside use, and no book can reproduce it
honestly. Use this sheet to compare yourself against yourself, session to session.

A note on the two full practice tests in Part 5: each is 160 items, a length chosen to
give you a large, thorough study instrument — it is not a length-accurate simulation of
either official form. (The real CAT-ASVAB runs 135 questions; the real paper form runs
225.) Take the item count for each subtest from that test's own instructions or answer-key
summary and write it into the blank cells below.

### Raw score tracker

| Subtest | Diagnostic (out of 6) | Practice Test 1 (out of ___) | Practice Test 2 (out of ___) |
|---|---|---|---|
| General Science (GS) | _____ | _____ | _____ |
| Arithmetic Reasoning (AR) — AFQT | _____ | _____ | _____ |
| Word Knowledge (WK) — AFQT | _____ | _____ | _____ |
| Paragraph Comprehension (PC) — AFQT | _____ | _____ | _____ |
| Mathematics Knowledge (MK) — AFQT | _____ | _____ | _____ |
| Electronics Information (EI) | _____ | _____ | _____ |
| Auto Information (AI) | _____ | _____ | _____ |
| Shop Information (SI) | _____ | _____ | _____ |
| Mechanical Comprehension (MC) | _____ | _____ | _____ |
| Assembling Objects (AO) | _____ | _____ | _____ |
| **AFQT subtotal — AR + MK + PC + WK only** | _____ / 24 | _____ | _____ |
| **Overall total** | _____ / 60 | _____ / 160 | _____ / 160 |

Two things this table deliberately keeps separate:

- **AI and SI stay on their own rows here**, matching how Chapters 9 and 10 teach them
  separately, even though the real **paper** ASVAB merges them into a single subtest
  labeled **AS**. If you are prepping for a paper administration, add your AI and SI rows
  together to see your combined AS-equivalent count.
- **AO is tracked but never added into the AFQT subtotal.** It affects specific job
  qualifications, not enlistment eligibility. The AFQT subtotal row is AR + MK + PC + WK
  and nothing else — that is the one number tied to whether you can enlist at all.

### Progress log

| Assessment | Date taken | Overall raw score | AFQT-subtest raw score | Weakest 1-2 subtests this time |
|---|---|---|---|---|
| Diagnostic | _____________ | _____ / 60 | _____ / 24 | _____________________ |
| Practice Test 1 | _____________ | _____ / 160 | _____ / _____ | _____________________ |
| Practice Test 2 | _____________ | _____ / 160 | _____ / _____ | _____________________ |

If your AFQT-subtest count is flat or falling across attempts while your overall count
climbs, you are improving in subtests that do not decide enlistment eligibility. Redirect
your next study block to whichever of AR, MK, PC, or WK is lowest — see the three study
plans in the front matter for how to fit that into the time you have left.

\newpage

## A request

If this book helped you get ready, an honest review — even two or three sentences on
what worked or what you'd have wanted more of — helps the next person deciding whether to
trust it with their study time. Reviews from people who actually took the diagnostic and
both practice tests are worth more than any marketing claim this book could make about
itself. Thank you for reading this far and working the problems; that's the part that
actually moves your score.

## Before you test — the reminder that matters most

This book is an **independent, unofficial study aid**. It is not affiliated with,
endorsed by, or sponsored by the Department of Defense, the Military Entrance Processing
Command, the official ASVAB testing program, or any branch of the United States Armed
Forces. It contains no actual ASVAB questions — every item in it was written from scratch
to the ASVAB's own published subtest descriptions — and it makes **no guarantee** of any
score, percentile, or enlistment eligibility. Nobody outside the testing program can
promise you an outcome on a government test, including this book.

Before you spend another dollar on prep, and before test day itself, use the free
official material. It comes from the testing program directly, it costs nothing, and most
people never look at it:

**`asvabprogram.com/student`** — the student site for the official ASVAB Career
Exploration Program, with free practice content and career-exploration tools.

**`officialasvab.com/applicants/sample-questions`** — official sample questions for
enlistment applicants, straight from the enlistment testing program itself.

**`march2success.com`** — the US Army's free online study site, open to anyone, covering
the math and verbal skills the AFQT is built on.

Your recruiter can also often arrange a free official practice test. Use the free
resources for authenticity, use this book for volume and explanation, and go into the
testing room knowing exactly what to expect.
