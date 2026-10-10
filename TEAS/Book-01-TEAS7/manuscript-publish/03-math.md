<!-- drafting-notes
Chapter 3 (Math), Task 5. Replaces the Task 1 scaffolding stub in full. 110
items: Numbers and Algebra 58 (Q1-Q58, tagged math-na), Measurement and Data
52 (Q59-Q110, tagged math-md), matching EXAM-FACTS.md section 1's 18/16 exam
ratio scaled up for practice volume. Subtopics per the Task 5 brief: fractions
(Q1-10), decimals (Q11-18), percent (Q19-28), ratio and proportion (Q29-38),
algebra and word-problem equations (Q39-48), word problems (Q49-58), metric
<-> US customary conversions (Q59-68), dosage-style proportions (Q69-76),
perimeter (Q77-82), area (Q83-90), volume (Q91-96), charts and graphs
(Q97-104), mean/median/mode/range (Q105-110). Every scenario, dataset, and
chart is invented for this book; no real patient, brand, or published dataset
is used, per CONVENTIONS.md section 6's original-material rule extended to
math word problems. The answer-key letter sequence was planned before
drafting with a constrained-search script (whole-file run<=2, no repeated
4-window, per-letter count 24-27% of 110) to satisfy CONVENTIONS.md section
11; for every item with sorted numeric options, the planned letter was
achieved by choosing distractor magnitudes so the correct value naturally
sorts into that position ascending -- no post-hoc permutation of an
ascending ladder was ever needed, so no ladder exemption is claimed. Every
option ends without a trailing period (uniform across all four options in
every item) so qa/punct_tell.py's asymmetry check cannot fire. Every
arithmetic step in every rationale is written A x B = C or A / B = C
(qa/calc_check.py's parsed forms); "->" introduces a rounding step only
where the real-world context rounds up (tablets/vials/pieces cannot be
fractional), matching calc_check.py's ceiling-only verification of a stated
"->" target. The ::: {.sec-math} div opens before the chapter heading and
stays open across all 110 items' stems/options, closing after Q110's final
option, before its own "### Answer key" heading -- the same pattern Task 4
used for 02-reading.md's .sec-reading div, verified safe there because
relocate_answer_keys() matches "### Answer key" headings by text, not by
div position. Comment stripped at build.

Fix round 1 (task-5-review.md): all 110 keys were already correct (confirmed
by an independent blind solve), so no key letter or correct value changed in
this round. Fixed instead: (1) answer_check.py's 60 violations -- Unicode
"-" replaced with ASCII "-" file-wide so subtraction is machine-checkable;
rounded results now stated with "->" or exempted from "=" rather than
asserting a false exact equality (repeating decimals can never exactly equal
a short decimal string, so a rounded result is never followed by "=" in this
file); the Fractions block (Q1-10, Q56) now carries a parseable decimal
alongside every fraction option and a decimal-form landing computation. (2)
The magnitude-outlier tell (I-2): every option >=5x/<=1/5x the median of the
other three, when not the key, was replaced with a same-order-of-magnitude
plausible error; qa/outlier_tell.py is the new permanent gate (wired into
run_all.sh) and reports 0 on this file. Reintroducing tighter magnitudes
also reopened the length-tell gate (measure.py), refixed per CONVENTIONS
section 11 by varying DECIMAL PRECISION across options (e.g. "24" ->
"24.0"), not magnitude -- the fraction options were also reformatted
decimal-first ("0.625 (5/8)" not "5/8 (0.625)") since a fraction's numerator
is not its magnitude and was confusing outlier_tell's leading-value parse.
(3) About a dozen wrong-path rationales in the Fractions block stated false
or vague arithmetic; every one was recomputed against its own displayed
option value. (4) Q57's C/D clauses were swapped; Q33's false "128/9=14"
was replaced with an honest error path. (5) The unsourced "the exam gives
any conversion factor" claim was replaced with a stated-vs-memorized framing
plus a short US<->metric conversion table; four items (Q60, Q62, Q66, Q68)
were replaced in place (same key letters) to add in-cm, tbsp-tsp, cup-qt and
lb-oz coverage the review flagged as missing, and Chart 2 (Q100-101) now
carries an original SVG line graph (figures/src/temp-line-chart.svg) instead
of a table only, per the "add a bar or line graph" finding.
-->

\newpage

::: {.sec-math}
# Chapter 3: Math

This chapter covers both Math sub-domains on the ATI TEAS, Version 7: Number and Algebra and Measurement and Data. Every scenario, dataset, and chart in this chapter was written specifically for this book. Work each problem by hand first, then check your answer against the options — do not assume the closest-looking number is correct without finishing the calculation. The exam provides a basic four-function on-screen calculator (addition, subtraction, multiplication, division, percent, square root, and memory), so every problem below is solvable with that same basic toolset; none requires a scientific or graphing calculator.

::: {.callout}
**Math tip.** Write out every step on scratch paper (or the space provided), even a step that seems obvious. Most wrong answers on a math section come from a rushed step, not a misunderstood concept — a skipped unit conversion, a dropped decimal point, or a sign error. Label your units at every step so an answer in the wrong unit stands out before you pick it.
:::

## Number and Algebra

Number and Algebra questions test fractions, decimals, percentages, ratios, proportions, and algebraic equations, including translating a word problem into an equation and solving it. Convert between fraction, decimal, and percent forms confidently — the exam mixes all three freely, sometimes within the same problem.

### Fractions

To add or subtract fractions, first rewrite them with a common denominator, then add or subtract the numerators only. To multiply fractions, multiply the numerators together and the denominators together. To divide fractions, multiply the first fraction by the reciprocal (flip) of the second. Always reduce a final answer to lowest terms, and convert an improper fraction to a mixed number when the options are given that way.

**Q1.** What is 3/8 + 1/4?

A. 0.33 (1/3)
B. 0.5 (1/2)
C. 0.625 (5/8)
D. 0.875 (7/8)

### Answer key
**Q1: C** — Convert to decimals and add: 3/8 + 1/4 = 0.625. Wrong paths: A adds the numerators and denominators separately instead of finding a common denominator, (3+1) over (8+4), which reduces to 1/3 (0.33); B treats 1/4 as though it were 1/8 instead of converting properly, 0.375 + 0.125 = 0.5; D converts 1/4 to 4/8 instead of 2/8, then adds 0.375 + 0.5 = 0.875.

<!-- TAG: math-na -->

**Q2.** What is 5/6 - 1/3?

A. 0.5 (1/2)
B. 0.67 (2/3)
C. 1.17 (7/6)
D. 1.33 (4/3)

### Answer key
**Q2: A** — Convert to decimals and subtract: 5/6 - 1/3 = 0.5. Wrong paths: B mistakes 1/3 for 1/6 and subtracts 5/6 - 1/6 instead, landing on 2/3 (0.67); C adds the fractions instead of subtracting them, landing on 7/6 (1.17); D subtracts numerators and denominators separately instead of finding a common denominator, (5-1) over (6-3), giving 4/3 (1.33).

<!-- TAG: math-na -->

**Q3.** What is 2/3 × 3/5?

A. 1.11 (10/9)
B. 0.4 (2/5)
C. 1.27 (19/15)
D. 0.9 (9/10)

### Answer key
**Q3: B** — Multiply numerators and denominators straight across, then simplify: 2/3 x 3/5 = 0.4. Wrong paths: A divides instead of multiplying, flipping the second fraction the wrong way, 2/3 x 5/3, landing near 10/9 (1.11); C adds the two fractions instead of multiplying them, 2/3 + 3/5, landing near 19/15 (1.27); D cross-multiplies instead of multiplying straight across, 3 x 3 = 9 and 2 x 5 = 10, giving 9/10 instead of the correct 2/5.

<!-- TAG: math-na -->

**Q4.** What is 4/5 ÷ 2/3?

A. 1.2 (6/5)
B. 0.27 (4/15)
C. 0.53 (8/15)
D. 2

### Answer key
**Q4: A** — Multiply by the reciprocal of the second fraction: 4/5 x 3/2 = 1.2. Wrong paths: B takes the straight-across product without flipping the second fraction, 4 x 2 = 8 and 5 x 3 = 15, giving 8/15, then mistakenly halves it to 4/15; C is that same straight-across product, 8/15, left as stated instead of flipping first; D rounds the true quotient of 1.2 up to the next whole number instead of keeping it as a fraction.

<!-- TAG: math-na -->

**Q5.** A pitcher holds 2 1/4 cups of juice. A recipe uses 3/4 cup per serving. How many full servings can be poured from the pitcher?

A. 2
B. 4.5
C. 3
D. 6

### Answer key
**Q5: C** — Convert 2 1/4 to an improper fraction, 9/4, then divide by 3/4: 9/4 x 4/3 = 3. Wrong paths: A drops both fractional parts and treats the pitcher as 2 cups and the recipe as 1 cup per serving, 2 / 1 = 2; B misreads the serving size as 1/2 cup instead of 3/4 cup, 9/4 / 0.5 = 4.5; D doubles the correct method by mistaking the serving size for 3/8 cup instead of 3/4 cup, 9/4 x 8/3 = 6.

<!-- TAG: math-na -->

**Q6.** What is 1 1/2 + 3/8, written as a mixed number?

A. 1.125 (1 1/8)
B. 1.625 (1 5/8)
C. 1.875 (1 7/8)
D. 2.125 (2 1/8)

### Answer key
**Q6: C** — Rewrite 1 1/2 as 1.5, then add: 1.5 + 0.375 = 1.875. Wrong paths: A subtracts the fractional parts instead of adding them, 0.5 - 0.375 = 0.125, then adds the whole number back to 1.125; B misreads 1 1/2 as 1 1/4, 1.25 + 0.375 = 1.625; D mishandles a carry that was never needed, adding an extra 0.25 to the correct sum, 1.875 + 0.25 = 2.125.

<!-- TAG: math-na -->

**Q7.** A board is 5/6 of a yard long. A carpenter cuts off 1/2 yard. How much board remains, in yards?

A. 0.17 (1/6)
B. 0.25 (1/4)
C. 0.5 (1/2)
D. 0.33 (1/3)

### Answer key
**Q7: D** — Rewrite 1/2 as 3/6, then subtract the numerators: 5 - 3 = 2, giving 2/6, which reduces to 1/3 (check: 1/3 x 3 = 1). Wrong paths: A subtracts 4/6 instead of 3/6, an error in converting 1/2; B misreads the board's original length as 3/4 yard instead of 5/6, 0.75 - 0.5 = 0.25; C repeats the amount cut off rather than the remainder left over.

<!-- TAG: math-na -->

**Q8.** What is 1/6 + 1/4 + 1/3?

A. 0.75 (3/4)
B. 0.67 (2/3)
C. 0.83 (5/6)
D. 0.92 (11/12)

### Answer key
**Q8: A** — The least common denominator is 12: 1/6 is equivalent to 2/12, 1/4 to 3/12, and 1/3 to 4/12. Adding the numerators, 2 + 3 + 4 = 9, so 9/12 = 0.75. Wrong paths: B misreads 1/3 as 3/12 instead of 4/12, 2 + 3 + 3 = 8, giving 8/12, which reduces to 2/3; C misreads 1/6 as 3/12 instead of 2/12, 3 + 3 + 4 = 10, giving 10/12, which reduces to 5/6; D double-counts the 1/6 numerator, 4 + 3 + 4 = 11, giving 11/12.

<!-- TAG: math-na -->

**Q9.** A recipe calls for 2/3 cup of sugar. A baker wants to make 1 1/2 times the recipe. How much sugar is needed?

A. 0.44 cup (4/9)
B. 1 cup
C. 1.33 cup (1 1/3)
D. 1.5 cup (1 1/2)

### Answer key
**Q9: B** — Multiply 2/3 by 3/2 (1 1/2 as an improper fraction): 2/3 x 3/2 = 1. Wrong paths: A divides 2/3 by 3/2 instead of multiplying, landing near 0.44 cup; C multiplies 2/3 by 2 instead of by 1 1/2, landing near 1.33 cup; D confuses the multiplier itself with the answer, restating 1 1/2 instead of computing.

<!-- TAG: math-na -->

**Q10.** What is 9/10 ÷ 3/5?

A. 1.5 (3/2)
B. 0.67 (2/3)
C. 1.2 (6/5)
D. 0.54 (27/50)

### Answer key
**Q10: A** — Multiply by the reciprocal: 9/10 x 5/3 = 1.5. Wrong paths: B flips the first fraction instead of the second, 10/9 x 3/5, giving 2/3; C subtracts the numerators and denominators of the two fractions instead of dividing, 9 - 3 = 6 and 10 - 5 = 5, giving 6/5; D multiplies straight across without flipping the second fraction, 9 x 3 = 27 and 10 x 5 = 50, giving 27/50.

<!-- TAG: math-na -->

### Decimals

Line up decimal points before adding or subtracting. To multiply two decimals, multiply as whole numbers and then place the decimal point so the answer has the same total number of decimal places as both factors combined. To divide a decimal by a whole number, divide normally and keep the decimal point in the same position in the quotient; to divide by a decimal, first move the decimal point in both numbers the same number of places to make the divisor a whole number. To round to a given place, look one digit to the right — 5 or higher rounds the target digit up, 4 or lower leaves it unchanged.

**Q11.** A nurse records fluid intake of 2.75 L, 1.4 L, and 0.85 L across three shifts. What is the total intake, in liters?

A. 5
B. 5.1
C. 5.15
D. 17.6

### Answer key
**Q11: A** — Line up the decimal points and add: 2.75 + 1.4 + 0.85 = 5. Wrong paths: B misaligns the decimal point of 1.4, effectively adding an extra tenth; C carries an extra 0.15 from rounding 0.85 up to 1.00 before adding; D misreads 1.4 L as 14 L (a misplaced decimal point), 2.75 + 14 + 0.85 = 17.6.

<!-- TAG: math-na -->

**Q12.** A medication vial contains 0.4 mg of drug per mL. How many mg are in 6.5 mL?

A. 3.25
B. 2.4
C. 2.6
D. 6.9

### Answer key
**Q12: C** — Multiply the concentration by the volume: 0.4 x 6.5 = 2.6 mg. Wrong paths: A misreads the concentration as 0.5 mg per mL instead of 0.4, 0.5 x 6.5 = 3.25; B rounds 6.5 down to 6 first, 0.4 x 6 = 2.4; D confuses the operation and adds instead of multiplies, 0.4 + 6.5 = 6.9.

<!-- TAG: math-na -->

**Q13.** A 3.6 L bottle of saline is divided evenly into 4 bags. How many liters are in each bag?

A. 0.9
B. 1.2
C. 1.44
D. 0.72

### Answer key
**Q13: A** — Divide the total by the number of bags: 3.6 / 4 = 0.9 L. Wrong paths: B divides by 3 bags instead of 4, 3.6 / 3 = 1.2; C divides by 2.5 instead of 4, 3.6 / 2.5 = 1.44; D misreads the number of bags as 5 instead of 4, 3.6 / 5 = 0.72.

<!-- TAG: math-na -->

**Q14.** What is 5/8 written as a decimal?

A. 0.625
B. 0.63
C. 0.8
D. 1.6

### Answer key
**Q14: A** — Divide the numerator by the denominator: 5 / 8 = 0.625. Wrong paths: B rounds the exact value to the nearest hundredth when the question asks for the exact decimal; C confuses the fraction with 4/5, which equals 0.8; D flips the fraction and computes 8 / 5 = 1.6 instead of 5 / 8.

<!-- TAG: math-na -->

**Q15.** What is 0.375 written as a percent?

A. 32.5%
B. 35%
C. 37.5%
D. 47.5%

### Answer key
**Q15: C** — Multiply the decimal by 100 to convert to a percent: 0.375 x 100 = 37.5%. Wrong paths: A misreads 0.375 as 0.325, 0.325 x 100 = 32.5%; B rounds 0.375 down to 0.35 before converting, 0.35 x 100 = 35%; D misreads 0.375 as 0.475, 0.475 x 100 = 47.5%.

<!-- TAG: math-na -->

**Q16.** A pharmacy charges $1.25 per tablet. How much do 14 tablets cost?

A. $16.25
B. $16.80
C. $17.50
D. $18.90

### Answer key
**Q16: C** — Multiply the price per tablet by the number of tablets: 1.25 x 14 = 17.50. Wrong paths: A multiplies by 13 tablets instead of 14, 1.25 x 13 = 16.25; B rounds the price down to $1.20 first, 1.20 x 14 = 16.80; D misreads the price as $1.35 instead of $1.25, 1.35 x 14 = 18.90.

<!-- TAG: math-na -->

**Q17.** A 12.5-mile trail is divided into 5 equal rest-stop segments. How long is each segment, in miles?

A. 2.5
B. 3.125
C. 5
D. 6.25

### Answer key
**Q17: A** — Divide the total distance by the number of segments: 12.5 / 5 = 2.5 miles. Wrong paths: B divides by 4 segments instead of 5, 12.5 / 4 = 3.125; C divides by 2.5 instead of 5, 12.5 / 2.5 = 5; D misreads the number of segments as 2 instead of 5, 12.5 / 2 = 6.25.

<!-- TAG: math-na -->

**Q18.** What is 3.4652 rounded to the nearest hundredth?

A. 3.4
B. 3.46
C. 3.47
D. 3.5

### Answer key
**Q18: C** — The digit in the thousandths place is 5, so the hundredths digit rounds up from 6 to 7, giving 3.47. Wrong paths: A truncates after the tenths place instead of rounding, simply dropping the remaining digits rather than checking them; B rounds down despite a thousandths digit of 5, which always rounds the target digit up; D correctly rounds to the nearest tenth (3.5) but answers the wrong place value, since the question asks for the nearest hundredth.

<!-- TAG: math-na -->

### Percent

To find a percent of a number, convert the percent to a decimal (divide by 100) and multiply. To find a percent increase or decrease, divide the amount of change by the original value, then multiply by 100. To find an original value after a known percent discount, divide the final price by (1 minus the discount as a decimal) rather than adding the percent back onto the final price. Reading which number is the "whole" (the denominator) correctly is the most common source of error in percent word problems — reread the question to confirm what the percent is a percent *of*.

**Q19.** What is 20% of 250?

A. 20
B. 12.5
C. 25
D. 50

### Answer key
**Q19: D** — Convert 20% to a decimal and multiply: 250 x 0.20 = 50. Wrong paths: A misreads the percent as 8% instead of 20%, 250 x 0.08 = 20; B divides by 20 instead of converting the percent to a decimal first, 250 / 20 = 12.5; C uses 10% instead of 20%, 250 x 0.10 = 25.

<!-- TAG: math-na -->

**Q20.** A jacket regularly priced at $80 is discounted 15%. What is the discount amount?

A. $12
B. $16
C. $20
D. $24

### Answer key
**Q20: A** — Convert 15% to a decimal and multiply: 80 x 0.15 = 12. Wrong paths: B uses 20% instead of 15%, 80 x 0.20 = 16; C uses 25% instead of 15%, 80 x 0.25 = 20; D uses 30% instead of 15%, 80 x 0.30 = 24.

<!-- TAG: math-na -->

**Q21.** A hospital's patient count grew from 200 to 250. What is the percent increase?

A. 20%
B. 22%
C. 24%
D. 25%

### Answer key
**Q21: D** — Divide the amount of increase by the original value, then convert to a percent: 50 / 200 = 0.25, and 0.25 x 100 = 25%. Wrong paths: A divides the increase by the new total instead of the original value, 50 / 250 = 0.20; B misreads the increase as 44 patients instead of 50, 44 / 200 = 0.22; C misreads the increase as 48 patients instead of 50, 48 / 200 = 0.24.

<!-- TAG: math-na -->

**Q22.** A $60 item is marked down to $45. What is the percent decrease?

A. 15%
B. 20%
C. 25%
D. 33.3%

### Answer key
**Q22: C** — Divide the amount of decrease by the original price, then convert to a percent: 15 / 60 = 0.25, and 0.25 x 100 = 25%. Wrong paths: A divides the decrease by 100 instead of the original price, 15 / 100 = 0.15; B divides by an incorrect original price of 75, 15 / 75 = 0.20; D divides the decrease by the new price instead of the original price, landing near 33.3%.

<!-- TAG: math-na -->

**Q23.** A restaurant bill is $42. What is an 18% tip, rounded to the nearest cent?

A. $4.20
B. $7.56
C. $8.40
D. $10.50

### Answer key
**Q23: B** — Convert 18% to a decimal and multiply: 42 x 0.18 = 7.56. Wrong paths: A uses 10% instead of 18%, 42 x 0.10 = 4.20; C uses 20% instead of 18%, 42 x 0.20 = 8.40; D uses 25% instead of 18%, 42 x 0.25 = 10.50.

<!-- TAG: math-na -->

**Q24.** A $150 purchase has 8% sales tax added. What is the total price including tax?

A. $162
B. $165
C. $174
D. $180

### Answer key
**Q24: A** — Find the tax and add it to the price: 150 x 0.08 = 12, then 150 + 12 = 162. Wrong paths: B uses 10% tax instead of 8%, 150 x 0.10 = 15, then 150 + 15 = 165; C adds the correct tax amount twice, 150 + 12 + 12 = 174; D uses 20% tax instead of 8%, 150 x 1.20 = 180.

<!-- TAG: math-na -->

**Q25.** A wholesaler buys an item for $40 and marks it up 35% for retail. What is the retail price?

A. $14
B. $46
C. $50
D. $54

### Answer key
**Q25: D** — Find the markup and add it to the cost: 40 x 0.35 = 14, then 40 + 14 = 54. Wrong paths: A computes only the markup amount and stops without adding it to the original cost; B uses 15% instead of 35%, 40 x 0.15 = 6, then 40 + 6 = 46; C uses 25% instead of 35%, 40 x 0.25 = 10, then 40 + 10 = 50.

<!-- TAG: math-na -->

**Q26.** A nursing class has 24 students; 9 are men. What percent of the class is men?

A. 33.3%
B. 37.5%
C. 41.7%
D. 60%

### Answer key
**Q26: B** — Divide the number of men by the total class size, then convert to a percent: 9 / 24 = 0.375, and 0.375 x 100 = 37.5%. Wrong paths: A miscounts the number of men as 8 instead of 9, landing near 33.3%; C miscounts the number of men as 10 instead of 9, landing near 41.7%; D divides by the number of women (15) instead of the total class size, 9 / 15 = 0.6.

<!-- TAG: math-na -->

**Q27.** A $200 wheelchair is on sale for 30% off. What is the sale price?

A. $140
B. $150
C. $160
D. $180

### Answer key
**Q27: A** — Find the discount and subtract it from the price: 200 x 0.30 = 60, then 200 - 60 = 140. Wrong paths: B uses 25% instead of 30%, 200 x 0.25 = 50, then 200 - 50 = 150; C uses 20% instead of 30%, 200 x 0.20 = 40, then 200 - 40 = 160; D uses a 10% discount instead of 30%, paying 90% of the price, 200 x 0.90 = 180.

<!-- TAG: math-na -->

**Q28.** After a 20% discount, a blood pressure monitor costs $64. What was the original price?

A. $80.00
B. $85.33
C. $91.43
D. $106.67

### Answer key
**Q28: A** — Divide the discounted price by (1 minus the discount as a decimal) rather than adding the percent back onto the discounted price: 64 / 0.80 = 80. Wrong paths: B misreads the discount as 25% instead of 20%, dividing by 0.75 to land near $85.33; C misreads the discount as 30% instead of 20%, dividing by 0.70 to land near $91.43; D misreads the discount as 40% instead of 20%, dividing by 0.60 to land near $106.67.

<!-- TAG: math-na -->

### Ratio and proportion

A ratio compares two quantities; reduce it to lowest terms by dividing both terms by their greatest common factor, the same way you reduce a fraction. A proportion states that two ratios are equal and is solved by cross-multiplying: if A/B = C/D, then A x D = B x C. For a rate problem ("how far in this much time," "how much per unit"), find the unit rate first (the amount per one unit), then multiply by however many units the question asks about. For an inverse relationship (more workers finish a fixed job faster), multiply the two known quantities to find a constant total, then divide by the new quantity.

**Q29.** A recipe uses a ratio of 3 cups flour to 2 cups sugar. If a baker uses 9 cups of flour, how much sugar is needed, in cups?

A. 3
B. 4.5
C. 5.4
D. 6

### Answer key
**Q29: D** — Multiply the flour amount by the sugar-to-flour ratio: 9 x 2 = 18, then 18 / 3 = 6 cups of sugar. Wrong paths: A divides 9 by 3 and stops, forgetting to multiply by the sugar side of the ratio, 9 / 3 = 3; B multiplies correctly by 2 but divides by an incorrect flour ratio of 4, 18 / 4 = 4.5; C misremembers the ratio as 3:5 instead of 3:2, 9 x 3 = 27, then 27 / 5 = 5.4.

<!-- TAG: math-na -->

**Q30.** What is the ratio 18:24 written in lowest terms?

A. 4:3
B. 6:8
C. 3:4
D. 9:12

### Answer key
**Q30: C** — Divide both terms by their greatest common factor, 6: 18 / 6 = 3 and 24 / 6 = 4, giving 3:4. Wrong paths: A reverses the order of the two terms instead of keeping the original 18:24 order intact; B divides both terms by 3 instead of 6, 18 / 3 = 6 and 24 / 3 = 8, leaving the ratio not fully reduced; D divides both terms by 2 instead of 6, 18 / 2 = 9 and 24 / 2 = 12, also not fully reduced.

<!-- TAG: math-na -->

**Q31.** A car travels 180 miles on 6 gallons of gas. At this rate, how many miles can it travel on 10 gallons?

A. 240
B. 250
C. 270
D. 300

### Answer key
**Q31: D** — Find the unit rate, then multiply by the new number of gallons: 180 / 6 = 30 miles per gallon, then 30 x 10 = 300 miles. Wrong paths: A multiplies the correct rate by 8 gallons instead of 10, 30 x 8 = 240; B miscalculates the rate as 25 miles per gallon instead of 30, 25 x 10 = 250; C multiplies the correct rate by 9 gallons instead of 10, 30 x 9 = 270.

<!-- TAG: math-na -->

**Q32.** On a map, 2 inches represents 50 miles. How many miles does 7 inches represent?

A. 125
B. 150
C. 175
D. 210

### Answer key
**Q32: C** — Find the unit rate, then multiply by the new number of inches: 50 / 2 = 25 miles per inch, then 25 x 7 = 175 miles. Wrong paths: A multiplies the rate by 5 inches instead of 7, 25 x 5 = 125; B multiplies the rate by 6 inches instead of 7, 25 x 6 = 150; D misreads the rate as 30 miles per inch instead of 25, 30 x 7 = 210.

<!-- TAG: math-na -->

**Q33.** Solve for x: 4/9 = x/36.

A. 12
B. 15
C. 16
D. 24

### Answer key
**Q33: C** — Cross-multiply: 4 x 36 = 144, then 144 / 9 = 16. Wrong paths: A misreads 36 as 27, 4 x 27 = 108, then 108 / 9 = 12; B misreads the 9 as 9.6, 144 / 9.6 = 15; D misreads the 9 as 6, 144 / 6 = 24.

<!-- TAG: math-na -->

**Q34.** A pump delivers medication at a rate of 125 mL per hour. How many mL are delivered in 3.5 hours?

A. 375
B. 406.25
C. 425
D. 437.5

### Answer key
**Q34: D** — Multiply the hourly rate by the number of hours: 125 x 3.5 = 437.5 mL. Wrong paths: A rounds the time down to 3 hours before multiplying, 125 x 3 = 375; B rounds the time to 3.25 hours, 125 x 3.25 = 406.25; C rounds the time to 3.4 hours, 125 x 3.4 = 425.

<!-- TAG: math-na -->

**Q35.** A class has a ratio of boys to girls of 5:7. If there are 35 girls, how many boys are there?

A. 20
B. 25
C. 35
D. 45

### Answer key
**Q35: B** — Find the value of one ratio unit, then multiply by the boys' share: 35 / 7 = 5 per unit, then 5 x 5 = 25 boys. Wrong paths: A misreads the ratio as 4:7 instead of 5:7, 5 x 4 = 20; C multiplies the per-unit value by 7 instead of 5, 5 x 7 = 35; D misreads the ratio as 9:7 instead of 5:7, 35 / 7 x 9 = 45.

<!-- TAG: math-na -->

**Q36.** A 15 oz jar of peanut butter costs $4.50. What is the price per ounce, rounded to the nearest cent?

A. $0.25
B. $0.28
C. $0.30
D. $0.45

### Answer key
**Q36: C** — Divide the price by the number of ounces: 4.50 / 15 = 0.30 per ounce. Wrong paths: A misreads the jar size as 18 oz instead of 15, 4.50 / 18 = 0.25; B misreads the jar size as 16 oz instead of 15, dividing to land near $0.28; D misreads the jar size as 10 oz instead of 15, 4.50 / 10 = 0.45.

<!-- TAG: math-na -->

**Q37.** If 8 workers can complete a job in 15 days, how many days would 6 workers take, working at the same rate?

A. 11.25
B. 15
C. 17.14
D. 20

### Answer key
**Q37: D** — Multiply workers by days to find the constant amount of work, then divide by the new number of workers: 8 x 15 = 120 worker-days, then 120 / 6 = 20 days. Wrong paths: A wrongly treats workers and days as directly, not inversely, proportional, 6 / 8 x 15 = 11.25; B divides the constant by the original 8 workers instead of the new 6, 120 / 8 = 15; C divides the constant by 7 workers instead of 6, landing near 17.14 days.

<!-- TAG: math-na -->

**Q38.** A recipe for 4 servings uses 2.5 cups of rice. How many cups of rice are needed for 10 servings?

A. 5
B. 5.625
C. 6.25
D. 7.5

### Answer key
**Q38: C** — Find the amount per serving, then multiply by the new number of servings: 2.5 / 4 = 0.625 cups per serving, then 0.625 x 10 = 6.25 cups. Wrong paths: A multiplies the per-serving amount by 8 servings instead of 10, 0.625 x 8 = 5; B multiplies by 9 servings instead of 10, 0.625 x 9 = 5.625; D multiplies by 12 servings instead of 10, 0.625 x 12 = 7.5.

<!-- TAG: math-na -->

### Algebra

Solve a one-step equation by doing the opposite operation to both sides: undo addition with subtraction, undo multiplication with division, and so on. For a two-step equation, undo addition or subtraction first, then undo multiplication or division. For an equation with parentheses, either distribute across the parentheses first or, if a single term multiplies the whole parenthetical group, divide both sides by that term before removing the parentheses. Combine like terms (terms with the same variable and exponent) before doing anything else. To evaluate an expression at a given value, substitute the value in for the variable first, then follow the order of operations: parentheses, exponents, multiplication and division left to right, addition and subtraction left to right.

**Q39.** Solve for x: x + 15 = 42.

A. 24
B. 25
C. 26
D. 27

### Answer key
**Q39: D** — Subtract 15 from both sides: 42 - 15 = 27. Wrong paths: A misreads the constant as 18 instead of 15, 42 - 18 = 24; B misreads the constant as 17 instead of 15, 42 - 17 = 25; C misreads the constant as 16 instead of 15, 42 - 16 = 26.

<!-- TAG: math-na -->

**Q40.** Solve for x: 3x = 36.

A. 9
B. 12
C. 18
D. 36

### Answer key
**Q40: B** — Divide both sides by 3: 36 / 3 = 12. Wrong paths: A divides by 4 instead of 3, 36 / 4 = 9; C divides by 2 instead of 3, 36 / 2 = 18; D forgets to divide and simply restates the constant, 36.

<!-- TAG: math-na -->

**Q41.** Solve for x: 2x + 7 = 23.

A. 5.33
B. 6
C. 7
D. 8

### Answer key
**Q41: D** — Subtract 7 from both sides, then divide by 2: 23 - 7 = 16, then 16 / 2 = 8. Wrong paths: A divides the correct 16 by 3 instead of 2, landing near 5.33; B misreads 7 as 11, 23 - 11 = 12, then 12 / 2 = 6; C misreads 7 as 9, 23 - 9 = 14, then 14 / 2 = 7.

<!-- TAG: math-na -->

**Q42.** Solve for x: x/4 = 9.

A. 36
B. 40
C. 45
D. 63

### Answer key
**Q42: A** — Multiply both sides by 4: 9 x 4 = 36. Wrong paths: B misreads 9 as 10 before multiplying, 10 x 4 = 40; C misreads 4 as 5, 9 x 5 = 45; D misreads 4 as 7, 9 x 7 = 63.

<!-- TAG: math-na -->

**Q43.** Solve for x: 5x - 8 = 27.

A. 3.8
B. 7
C. 8.75
D. 9

### Answer key
**Q43: B** — Add 8 to both sides, then divide by 5: 27 + 8 = 35, then 35 / 5 = 7. Wrong paths: A subtracts 8 instead of adding, 27 - 8 = 19, then 19 / 5 = 3.8; C divides the correct 35 by 4 instead of 5, 35 / 4 = 8.75; D misreads 27 as 37, 37 + 8 = 45, then 45 / 5 = 9.

<!-- TAG: math-na -->

**Q44.** Solve for x: 4(x - 3) = 20.

A. 5
B. 8
C. 9
D. 10

### Answer key
**Q44: B** — Divide both sides by 4, then add 3: 20 / 4 = 5, then 5 + 3 = 8. Wrong paths: A divides correctly but forgets to add the 3 back, stopping at 5; C misreads 20 as 24, 24 / 4 = 6, then 6 + 3 = 9; D misreads the 3 inside the parentheses as 5, 5 + 5 = 10.

<!-- TAG: math-na -->

**Q45.** Solve for x: x/3 + 4 = 10.

A. 18
B. 24
C. 27
D. 30

### Answer key
**Q45: A** — Subtract 4 from both sides, then multiply by 3: 10 - 4 = 6, then 6 x 3 = 18. Wrong paths: B misreads 4 as 2, 10 - 2 = 8, then 8 x 3 = 24; C misreads 10 as 13, 13 - 4 = 9, then 9 x 3 = 27; D misreads the 3 as 5, 6 x 5 = 30.

<!-- TAG: math-na -->

**Q46.** Solve for x: 2x + 3x = 45.

A. 7.2
B. 9
C. 10.8
D. 11.25

### Answer key
**Q46: B** — Combine like terms, then divide: 2x + 3x = 5x, and 45 / 5 = 9. Wrong paths: A misreads 45 as 36, 36 / 5 = 7.2; C misreads 45 as 54, 54 / 5 = 10.8; D miscombines the like terms as 4x instead of 5x, 45 / 4 = 11.25.

<!-- TAG: math-na -->

**Q47.** Evaluate 3x² - 4 when x = 3.

A. 23
B. 31
C. 32
D. 44

### Answer key
**Q47: A** — Square x first, then multiply, then subtract: 3 x 9 = 27 (since 3² = 9), then 27 - 4 = 23. Wrong paths: B adds 4 instead of subtracting, 27 + 4 = 31; C misreads the coefficient as 4 instead of 3, 4 x 9 = 36, then 36 - 4 = 32; D misreads x as 4 instead of 3, 3 x 16 = 48, then 48 - 4 = 44.

<!-- TAG: math-na -->

**Q48.** Solve for x: (x + 5)/2 = 9.

A. 4
B. 13
C. 15
D. 17

### Answer key
**Q48: B** — Multiply both sides by 2, then subtract 5: 9 x 2 = 18, then 18 - 5 = 13. Wrong paths: A skips the multiplication step and subtracts 5 directly from 9, 9 - 5 = 4; C misreads the 5 as 3, 18 - 3 = 15; D misreads the 9 as 11 before multiplying, 11 x 2 = 22, then 22 - 5 = 17.

<!-- TAG: math-na -->

### Word problems

Translate a word problem into an equation before solving: "sum" and "more than" mean addition, "difference" and "less than" mean subtraction (careful with order — "5 less than a number" is x - 5, not 5 - x), "product" and "times" mean multiplication, and "quotient" means division. "Twice a number decreased by 5" translates to 2x - 5. Read the whole problem once for the general situation, then reread it a second time while writing the equation term by term.

**Q49.** The sum of a number and 12 is 31. What is the number?

A. 16
B. 17
C. 19
D. 23

### Answer key
**Q49: C** — 31 - 12 = 19. Wrong paths: A misreads 12 as 15, 31 - 15 = 16; B misreads 31 as 29, 29 - 12 = 17; D misreads 12 as 8, 31 - 8 = 23.

<!-- TAG: math-na -->

**Q50.** Twice a number, decreased by 5, is 21. What is the number?

A. 12
B. 13
C. 14
D. 16

### Answer key
**Q50: B** — Add 5 to both sides, then divide by 2: 21 + 5 = 26, then 26 / 2 = 13. Wrong paths: A misreads 21 as 19, 19 + 5 = 24, then 24 / 2 = 12; C misreads the 5 as 7, 21 + 7 = 28, then 28 / 2 = 14; D misreads 21 as 27, 27 + 5 = 32, then 32 / 2 = 16.

<!-- TAG: math-na -->

**Q51.** Maria is 4 years older than twice her brother's age. If Maria is 24, how old is her brother?

A. 9
B. 10
C. 11
D. 12

### Answer key
**Q51: B** — Subtract 4, then divide by 2: 24 - 4 = 20, then 20 / 2 = 10. Wrong paths: A misreads 24 as 22, 22 - 4 = 18, then 18 / 2 = 9; C misreads the 4 as 2, 24 - 2 = 22, then 22 / 2 = 11; D misreads 24 as 28, 28 - 4 = 24, then 24 / 2 = 12.

<!-- TAG: math-na -->

**Q52.** A rectangle's length is 3 more than twice its width. If the length is 17, what is the width?

A. 7
B. 8
C. 8.5
D. 10

### Answer key
**Q52: A** — Subtract 3, then divide by 2: 17 - 3 = 14, then 14 / 2 = 7. Wrong paths: B misreads 17 as 19, 19 - 3 = 16, then 16 / 2 = 8; C forgets to subtract the 3 first and divides 17 / 2 = 8.5; D misreads 17 as 23, 23 - 3 = 20, then 20 / 2 = 10.

<!-- TAG: math-na -->

**Q53.** The sum of three consecutive integers is 72. What is the smallest of the three?

A. 23
B. 23.67
C. 24
D. 26

### Answer key
**Q53: A** — Subtract 3 (the total of the "+1" and "+2" offsets) from 72, then divide by 3: 72 - 3 = 69, then 69 / 3 = 23. Wrong paths: B subtracts only 1 instead of 3, 72 - 1 = 71, then divides by 3 to land near 23.67; C misreads 72 as 75, 75 - 3 = 72, then 72 / 3 = 24; D misreads 72 as 81, 81 - 3 = 78, then 78 / 3 = 26.

<!-- TAG: math-na -->

**Q54.** A movie ticket costs $9 more than a matinee ticket. Two movie tickets and one matinee ticket cost $57 total. What is the price of a matinee ticket?

A. $11
B. $13
C. $14
D. $15

### Answer key
**Q54: B** — Setting m as the matinee price, the total is 3m + 18 (since two movie tickets add the $9 difference twice): 57 - 18 = 39, then 39 / 3 = 13. Wrong paths: A misreads the $9 difference as $12, 57 - 24 = 33, then 33 / 3 = 11; C misreads the total as $60, 60 - 18 = 42, then 42 / 3 = 14; D misreads the $9 difference as $6, 57 - 12 = 45, then 45 / 3 = 15.

<!-- TAG: math-na -->

**Q55.** A car rental costs $35 per day plus $0.20 per mile. If a one-day rental costs $63 total, how many miles were driven?

A. 120
B. 130
C. 140
D. 155.56

### Answer key
**Q55: C** — Subtract the flat daily rate, then divide by the per-mile rate: 63 - 35 = 28, then 28 / 0.20 = 140 miles. Wrong paths: A misreads the total as $59, 59 - 35 = 24, then 24 / 0.20 = 120; B misreads the daily rate as $37, 63 - 37 = 26, then 26 / 0.20 = 130; D misreads the per-mile rate as $0.18, dividing the same $28 to land near 155.56 miles.

<!-- TAG: math-na -->

**Q56.** A clinic survey of patients found 1/4 prefer morning appointments and 3/8 prefer afternoon appointments. The rest prefer evening appointments. What fraction prefer evening appointments?

A. 0.125 (1/8)
B. 0.25 (1/4)
C. 0.3125 (5/16)
D. 0.375 (3/8)

### Answer key
**Q56: D** — Convert 1/4 to eighths (2/8), then add the two known fractions and subtract from the whole: 2 + 3 = 5, and 8 - 5 = 3, so 3/8 = 0.375. Wrong paths: A subtracts the morning fraction from the afternoon fraction instead of subtracting their combined total from the whole, 0.375 - 0.25 = 0.125; B stops after converting only the morning fraction to eighths and never finishes the subtraction, restating 0.25 as if it were the final answer; C adds the numerators correctly but doubles the denominator instead of keeping it common, 2 + 3 = 5 over 16 instead of 8, giving 0.3125.

<!-- TAG: math-na -->

**Q57.** Two cyclists start 45 miles apart and ride toward each other, one at 12 mph and the other at 13 mph. How long until they meet, in hours?

A. 1.8
B. 2
C. 2.16
D. 3.46

### Answer key
**Q57: A** — Add the two speeds to find the combined closing rate, then divide the distance by that rate: 12 + 13 = 25 mph, then 45 / 25 = 1.8 hours. Wrong paths: B misreads the distance as 50 miles, 50 / 25 = 2; C misreads the distance as 54 miles, 54 / 25 = 2.16; D uses only one rider's speed, 13 mph, instead of the combined rate, dividing 45 by 13 to land near 3.46.

<!-- TAG: math-na -->

**Q58.** A savings account earns simple interest at 4% per year. If $2,500 is deposited, how much interest is earned after 3 years?

A. $200
B. $225
C. $300
D. $450

### Answer key
**Q58: C** — Multiply principal by the yearly rate, then by the number of years: 2500 x 0.04 = 100 per year, then 100 x 3 = 300. Wrong paths: A uses 2 years instead of 3, 100 x 2 = 200; B uses a 3% rate instead of 4%, 2500 x 0.03 = 75, then 75 x 3 = 225; D uses a 6% rate instead of 4%, 2500 x 0.06 = 150, then 150 x 3 = 450.

<!-- TAG: math-na -->

## Measurement and Data

Measurement and Data questions test unit conversion (both within the metric system and between metric and US customary units), reading data from charts, tables, and graphs, and calculating measures of center and spread. Some conversion items state the factor directly; others expect you to know a common equivalent on sight.

### Metric and US customary conversions

To convert from one unit to another, multiply by the conversion factor when moving from a larger unit to a smaller one, and divide when moving from a smaller unit to a larger one. If the given factor is stated as "units per" the unknown (for example, "1 fl oz ≈ 30 mL" when converting mL to fl oz), divide by that factor instead. Within the metric system, moving between milli-, centi-, and kilo- prefixes is always a matter of multiplying or dividing by a power of ten (1,000 mL = 1 L; 1,000 g = 1 kg; 100 cm = 1 m). Read carefully which unit the question wants the answer expressed in — a correct conversion given in the wrong unit is still wrong.

Learn these common equivalents:

| Metric ↔ US customary | Within US customary |
|---|---|
| 1 in = 2.54 cm | 1 cup = 8 fl oz |
| 1 kg ≈ 2.2 lb | 1 pt = 2 cups |
| 1 fl oz ≈ 30 mL | 1 qt = 2 pt |
| 1 tsp ≈ 5 mL | 1 gal = 4 qt |
| 1 tbsp ≈ 15 mL | 1 tbsp = 3 tsp |
| 1 lb = 16 oz | |

**Q59.** Convert 8.5 kg to pounds. Use 1 kg ≈ 2.2 lb.

A. 18.7
B. 19.8
C. 21.25
D. 22

### Answer key
**Q59: A** — 8.5 x 2.2 = 18.7 lb. Wrong paths: B misreads 8.5 as 9, 9 x 2.2 = 19.8; C misreads the conversion factor as 2.5, 8.5 x 2.5 = 21.25; D misreads 8.5 as 10, 10 x 2.2 = 22.

<!-- TAG: math-md -->

**Q60.** Convert 8 inches to centimeters. Use 1 in = 2.54 cm.

A. 17.78
B. 19.2
C. 20.32
D. 22.86

### Answer key
**Q60: C** — 8 x 2.54 = 20.32 cm. Wrong paths: A misreads 8 as 7, 7 x 2.54 = 17.78; B misreads the conversion factor as 2.4, 8 x 2.4 = 19.2; D misreads 8 as 9, 9 x 2.54 = 22.86.

<!-- TAG: math-md -->

**Q61.** Convert 6 feet to inches.

A. 60
B. 66
C. 72
D. 84

### Answer key
**Q61: C** — 6 x 12 = 72 inches. Wrong paths: A misreads the conversion factor as 10 inches per foot instead of 12, 6 x 10 = 60; B misreads the conversion factor as 11 inches per foot, 6 x 11 = 66; D misreads 6 feet as 7 feet, 7 x 12 = 84.

<!-- TAG: math-md -->

**Q62.** Convert 4 tablespoons to teaspoons. Use 1 tbsp = 3 tsp.

A. 9
B. 12
C. 15
D. 16

### Answer key
**Q62: B** — 4 x 3 = 12 tsp. Wrong paths: A misreads 4 tbsp as 3, 3 x 3 = 9; C misreads 4 tbsp as 5, 5 x 3 = 15; D misreads the conversion factor as 4 tsp per tbsp instead of 3, 4 x 4 = 16.

<!-- TAG: math-md -->

**Q63.** Convert 3.5 miles to kilometers. Use 1 mile ≈ 1.6 km.

A. 4.8
B. 5.25
C. 5.6
D. 6.4

### Answer key
**Q63: C** — 3.5 x 1.6 = 5.6 km. Wrong paths: A misreads 3.5 as 3, 3 x 1.6 = 4.8; B misreads the conversion factor as 1.5, 3.5 x 1.5 = 5.25; D misreads 3.5 as 4, 4 x 1.6 = 6.4.

<!-- TAG: math-md -->

**Q64.** Convert 2,500 g to kilograms.

A. 2
B. 2.08
C. 2.2
D. 2.5

### Answer key
**Q64: D** — 2500 / 1000 = 2.5 kg. Wrong paths: A misreads the conversion factor as 1,250 g per kg instead of 1,000, 2500 / 1250 = 2; B misreads the conversion factor as 1,200 g per kg instead of 1,000, dividing to land near 2.08; C misreads 2,500 as 2,200, 2200 / 1000 = 2.2.

<!-- TAG: math-md -->

**Q65.** Convert 10 pounds to kilograms, rounded to the nearest hundredth. Use 1 kg ≈ 2.2 lb.

A. 4
B. 4.09
C. 4.17
D. 4.55

### Answer key
**Q65: D** — Divide 10 lb by the conversion factor: 10 / 2.2 rounds to 4.55 kg. Wrong paths: A divides by an incorrect factor of 2.5 instead of 2.2, landing on exactly 4; B misreads 10 as 9, dividing by 2.2 to land near 4.09; C misreads the conversion factor as 2.4, dividing to land near 4.17.

<!-- TAG: math-md -->

**Q66.** A recipe needs 10 cups of broth. How many quarts is that? Use 1 qt = 4 cups.

A. 2
B. 2.22
C. 2.5
D. 3.33

### Answer key
**Q66: C** — 10 / 4 = 2.5 qt. Wrong paths: A misreads 10 cups as 8, 8 / 4 = 2; B misreads the conversion factor as 4.5 cups per quart, dividing to land near 2.22; D misreads the conversion factor as 3 cups per quart, dividing to land near 3.33.

<!-- TAG: math-md -->

**Q67.** Convert 68°F to Celsius. Use C = (F - 32) / 1.8.

A. 18.33
B. 20
C. 22.22
D. 22.5

### Answer key
**Q67: B** — 68 - 32 = 36, then 36 / 1.8 = 20°C. Wrong paths: A misreads 68 as 65, 65 - 32 = 33, then divides by 1.8 to land near 18.33; C misreads 32 as 28, 68 - 28 = 40, then divides by 1.8 to land near 22.22; D misreads the conversion factor as 1.6, 36 / 1.6 = 22.5.

<!-- TAG: math-md -->

**Q68.** Convert 3.5 pounds to ounces. Use 1 lb = 16 oz.

A. 48
B. 56
C. 63
D. 64

### Answer key
**Q68: B** — 3.5 x 16 = 56 oz. Wrong paths: A misreads 3.5 lb as 3, 3 x 16 = 48; C misreads the conversion factor as 18 oz per lb instead of 16, 3.5 x 18 = 63; D misreads 3.5 lb as 4, 4 x 16 = 64.

<!-- TAG: math-md -->

### Dosage-style proportions

A dosage calculation is a proportion: divide the ordered dose by the strength on hand, then multiply by the volume or form the strength is supplied in (tablets, mL, and so on) — "desired over have, times the quantity." For an infusion rate, divide the total volume by the total time to get mL/hr, and for a drip rate in drops per minute, multiply the mL/hr rate by the tubing's drop factor and divide by 60 minutes. Convert every quantity to the same unit (grams to milligrams, liters to milliliters) before dividing.

**Q69.** A physician orders 750 mg of a medication. The medication is available as 250 mg per tablet. How many tablets should be given?

A. 2
B. 2.5
C. 3
D. 4

### Answer key
**Q69: C** — 750 / 250 = 3 tablets. Wrong paths: A misreads the order as 500 mg, 500 / 250 = 2; B misreads the available strength as 300 mg per tablet, 750 / 300 = 2.5; D misreads the order as 1,000 mg, 1000 / 250 = 4.

<!-- TAG: math-md -->

**Q70.** An order calls for 40 mg of a drug. It is available as 10 mg per 2 mL. How many mL should be given?

A. 6.4
B. 8
C. 9.6
D. 10

### Answer key
**Q70: B** — Divide the order by the strength, then multiply by the volume: 40 / 10 = 4, then 4 x 2 = 8 mL. Wrong paths: A misreads the order as 32 mg, 32 / 10 = 3.2, then 3.2 x 2 = 6.4; C misreads the order as 48 mg, 48 / 10 = 4.8, then 4.8 x 2 = 9.6; D misreads the available strength as 8 mg, 40 / 8 = 5, then 5 x 2 = 10.

<!-- TAG: math-md -->

**Q71.** A patient is to receive 0.25 mg of a drug. It is supplied as 0.5 mg per tablet. How many tablets should be given?

A. 0.5
B. 0.625
C. 0.75
D. 1

### Answer key
**Q71: A** — 0.25 / 0.5 = 0.5 tablet. Wrong paths: B misreads the available strength as 0.4 mg per tablet, 0.25 / 0.4 = 0.625; C misreads the order as 0.375 mg, 0.375 / 0.5 = 0.75; D misreads the order as 0.5 mg, 0.5 / 0.5 = 1.

<!-- TAG: math-md -->

**Q72.** An IV order calls for 1,000 mL to infuse over 8 hours. What is the hourly infusion rate, in mL/hr?

A. 100
B. 112.5
C. 125
D. 166.67

### Answer key
**Q72: C** — 1000 / 8 = 125 mL/hr. Wrong paths: A misreads the infusion time as 10 hours, 1000 / 10 = 100; B misreads the total volume as 900 mL, 900 / 8 = 112.5; D misreads the infusion time as 6 hours, dividing to land near 166.67.

<!-- TAG: math-md -->

**Q73.** A patient's IV is set to infuse at 125 mL/hr using tubing with a drop factor of 15 gtt/mL. What is the flow rate in gtt/min?

A. 20.83
B. 25
C. 26.04
D. 31.25

### Answer key
**Q73: D** — Multiply the hourly rate by the drop factor, then divide by 60 minutes: 125 x 15 = 1,875, then 1875 / 60 = 31.25 gtt/min. Wrong paths: A misreads the drop factor as 10 gtt/mL, 125 x 10 = 1250, then divides by 60 to land near 20.83; B misreads the rate as 100 mL/hr, 100 x 15 = 1500, then 1500 / 60 = 25; C divides the correct 1,875 by an incorrect 72 instead of 60, landing near 26.04.

<!-- TAG: math-md -->

**Q74.** A child weighing 18 kg is prescribed a medication at 5 mg/kg/day, divided into 3 equal doses. How many mg per dose?

A. 25
B. 30
C. 36
D. 45

### Answer key
**Q74: B** — Multiply weight by the daily rate, then divide by the number of doses: 18 x 5 = 90 mg/day, then 90 / 3 = 30 mg per dose. Wrong paths: A misreads the weight as 15 kg, 15 x 5 = 75, then 75 / 3 = 25; C misreads the dosage rate as 6 mg/kg/day, 18 x 6 = 108, then 108 / 3 = 36; D misreads the number of doses as 2 instead of 3, 90 / 2 = 45.

<!-- TAG: math-md -->

**Q75.** A vial contains 1 g of medication in 4 mL. How many mL contain 250 mg?

A. 0.8
B. 1
C. 1.11
D. 1.25

### Answer key
**Q75: B** — Convert 1 g to 1,000 mg, divide the order by the total strength, then multiply by the volume: 250 / 1000 = 0.25, then 0.25 x 4 = 1 mL. Wrong paths: A misreads the order as 200 mg, 200 / 1000 = 0.2, then 0.2 x 4 = 0.8; C misreads the vial strength as 900 mg instead of 1,000, dividing then multiplying by the volume to land near 1.11; D misreads the vial volume as 5 mL, 0.25 x 5 = 1.25.

<!-- TAG: math-md -->

**Q76.** A patient needs 2 L of fluid over 24 hours via IV. What is the hourly rate, in mL/hr?

A. 66.67
B. 75
C. 83.33
D. 100

### Answer key
**Q76: C** — Convert 2 L to 2,000 mL, then divide by the hours: 2000 / 24 rounds to 83.33 mL/hr. Wrong paths: A misreads the time as 30 hours, dividing to land near 66.67; B misreads the volume as 1,800 mL, dividing by 24 to land on exactly 75; D misreads the time as 20 hours, dividing to land on exactly 100.

<!-- TAG: math-md -->

### Perimeter

Perimeter is the distance around a shape's outer edge. For a rectangle, add the length and width, then double the sum (or add all four sides). For a square, multiply one side by 4. For any polygon, add all the side lengths. For a circle, the perimeter is called the circumference: multiply the diameter by π, or multiply the radius by 2 and then by π (they give the same result, since diameter is twice the radius).

**Q77.** A rectangular garden is 12 ft long and 8 ft wide. What is its perimeter?

A. 20
B. 24
C. 36
D. 40

### Answer key
**Q77: D** — Add the length and width, then double the sum: 12 + 8 = 20, then 20 x 2 = 40 ft. Wrong paths: A adds the length and width correctly but forgets to double the sum, stopping at 20; B doubles only the length, 12 x 2 = 24; C misreads the width as 6 ft, 12 + 6 = 18, then 18 x 2 = 36.

<!-- TAG: math-md -->

**Q78.** A square patio has a side length of 9 ft. What is its perimeter?

A. 32
B. 36
C. 40
D. 45

### Answer key
**Q78: B** — 4 x 9 = 36 ft. Wrong paths: A misreads the side length as 8 ft, 4 x 8 = 32; C misreads the side length as 10 ft, 4 x 10 = 40; D mistakenly multiplies by 5 sides instead of 4, 9 x 5 = 45.

<!-- TAG: math-md -->

**Q79.** A triangular sign has sides of 7 in, 9 in, and 11 in. What is its perimeter?

A. 27
B. 29
C. 30
D. 126

### Answer key
**Q79: A** — 7 + 9 + 11 = 27 in. Wrong paths: B misreads the first side as 9 in instead of 7, 9 + 9 + 11 = 29; C misreads the second side as 12 in instead of 9, 7 + 12 + 11 = 30; D misreads the third side as 110 in instead of 11 (an extra digit, not a decimal shift), 7 + 9 + 110 = 126.

<!-- TAG: math-md -->

**Q80.** A circular pool has a radius of 5 ft. What is its circumference, rounded to the nearest hundredth? Use π ≈ 3.14.

A. 15.7
B. 31.4
C. 34.54
D. 35

### Answer key
**Q80: B** — Double the radius, multiply by π: 2 x 3.14 = 6.28, then 6.28 x 5 = 31.4 ft. Wrong paths: A uses radius times π only, forgetting to double the radius first, 3.14 x 5 = 15.7; C misreads the radius as 5.5 ft, 6.28 x 5.5 = 34.54; D misreads π as 3.5, 2 x 3.5 = 7, then 7 x 5 = 35.

<!-- TAG: math-md -->

**Q81.** A rectangular room is 15 ft by 11 ft. A baseboard is installed around the entire perimeter, minus a 3 ft doorway that needs no baseboard. How many feet of baseboard are needed?

A. 45
B. 46
C. 47
D. 49

### Answer key
**Q81: D** — Find the full perimeter, then subtract the doorway: 2 x (15 + 11) = 52, then 52 - 3 = 49 ft. Wrong paths: A misreads the width as 9 ft instead of 11, 2 x (15 + 9) = 48, then 48 - 3 = 45; B subtracts the doorway twice, 52 - 3 - 3 = 46; C misreads the doorway width as 5 ft instead of 3, 52 - 5 = 47.

<!-- TAG: math-md -->

**Q82.** A rectangular frame has a perimeter of 60 in. The length is twice the width. What is the width?

A. 9
B. 10
C. 11
D. 12

### Answer key
**Q82: B** — Since the length is twice the width, the perimeter equals 6 times the width: 60 / 6 = 10 in. Wrong paths: A misreads the perimeter as 54 in, 54 / 6 = 9; C misreads the perimeter as 66 in, 66 / 6 = 11; D miscounts the formula as 5 widths instead of 6, 60 / 5 = 12.

<!-- TAG: math-md -->

### Area

Area measures the surface a shape covers, in square units. For a rectangle, multiply length by width. For a square, multiply one side by itself. For a triangle, multiply base by height and divide by 2. For a parallelogram, multiply base by height (no division by 2). For a trapezoid, add the two parallel sides, multiply by the height, and divide by 2. For a circle, square the radius and multiply by π. When a problem removes one shape's area from another (a walkway cut out of a lot, a rug that does not reach the wall), find each area separately, then subtract.

**Q83.** A rectangular room is 14 ft by 10 ft. What is its area?

A. 112
B. 120
C. 140
D. 160

### Answer key
**Q83: C** — 14 x 10 = 140 sq ft. Wrong paths: A misreads the width as 8 ft, 14 x 8 = 112; B misreads the length as 12 ft, 12 x 10 = 120; D misreads the length as 16 ft, 16 x 10 = 160.

<!-- TAG: math-md -->

**Q84.** A square tile has a side length of 6 in. What is its area?

A. 24
B. 25
C. 36
D. 49

### Answer key
**Q84: C** — 6 x 6 = 36 sq in. Wrong paths: A confuses area with perimeter, 4 x 6 = 24; B misreads the side length as 5 in, 5 x 5 = 25; D misreads the side length as 7 in, 7 x 7 = 49.

<!-- TAG: math-md -->

**Q85.** A triangular flag has a base of 16 in and a height of 9 in. What is its area?

A. 64
B. 72
C. 81
D. 144

### Answer key
**Q85: B** — Multiply base by height, then divide by 2: 16 x 9 = 144, then 144 / 2 = 72 sq in. Wrong paths: A misreads the height as 8 in, 16 x 8 = 128, then 128 / 2 = 64; C misreads the base as 18 in, 18 x 9 = 162, then 162 / 2 = 81; D forgets to divide by 2 after multiplying, stopping at 144.

<!-- TAG: math-md -->

**Q86.** A circular garden has a radius of 4 ft. What is its area, rounded to the nearest hundredth? Use π ≈ 3.14.

A. 50.24
B. 56
C. 63.59
D. 200.96

### Answer key
**Q86: A** — Square the radius, then multiply by π: 4 x 4 = 16, then 3.14 x 16 = 50.24 sq ft. Wrong paths: B misreads π as 3.5, 3.5 x 16 = 56; C misreads the radius as 4.5 ft, 4.5 x 4.5 = 20.25, then 3.14 x 20.25 = 63.585, which rounds to 63.59; D confuses radius with diameter and squares 8 instead of 4, 8 x 8 = 64, then 3.14 x 64 = 200.96.

<!-- TAG: math-md -->

**Q87.** A rectangular parking lot is 45 ft by 30 ft. A 5 ft wide walkway runs the full length along one 45 ft side and is excluded from the parking area. What is the remaining parking area?

A. 1,000
B. 1,125
C. 1,170
D. 1,350

### Answer key
**Q87: B** — Find the total area, then subtract the walkway's area: 45 x 30 = 1,350, then 45 x 5 = 225, then 1350 - 225 = 1,125 sq ft. Wrong paths: A misreads the lot length as 40 ft throughout, 40 x 30 = 1200, then 40 x 5 = 200, then 1200 - 200 = 1000; C misreads the walkway width as 4 ft, 45 x 4 = 180, then 1350 - 180 = 1170; D forgets to subtract the walkway area at all, stopping at the total, 45 x 30 = 1350.

<!-- TAG: math-md -->

**Q88.** A trapezoid has parallel sides of 8 in and 12 in, and a height of 5 in. What is its area?

A. 45
B. 50
C. 60
D. 100

### Answer key
**Q88: B** — Add the parallel sides, multiply by the height, then divide by 2: 8 + 12 = 20, then 20 x 5 = 100, then 100 / 2 = 50 sq in. Wrong paths: A misreads the second parallel side as 10 in, 8 + 10 = 18, then 18 x 5 = 90, then 90 / 2 = 45; C misreads the height as 6 in, 20 x 6 = 120, then 120 / 2 = 60; D forgets to divide by 2 after multiplying, stopping at 100.

<!-- TAG: math-md -->

**Q89.** A parallelogram has a base of 11 cm and a height of 7 cm. What is its area?

A. 55
B. 63
C. 77
D. 91

### Answer key
**Q89: C** — 11 x 7 = 77 sq cm. Wrong paths: A misreads the height as 5 cm, 11 x 5 = 55; B misreads the base as 9 cm, 9 x 7 = 63; D misreads the base as 13 cm, 13 x 7 = 91.

<!-- TAG: math-md -->

**Q90.** A rectangular banner is 6.5 ft by 3 ft. What is its area?

A. 19.5
B. 21
C. 22.75
D. 24

### Answer key
**Q90: A** — 6.5 x 3 = 19.5 sq ft. Wrong paths: B misreads the length as 7 ft, 7 x 3 = 21; C misreads the width as 3.5 ft, 6.5 x 3.5 = 22.75; D misreads the length as 8 ft, 8 x 3 = 24.

<!-- TAG: math-md -->

### Volume

Volume measures the space inside a three-dimensional shape, in cubic units. For a rectangular prism (a box), multiply length by width by height. For a cube, multiply one side length by itself three times. For a cylinder, square the radius, multiply by π, then multiply by the height. For a sphere, use V = (4/3)πr³ — cube the radius, multiply by π, multiply by 4, then divide by 3. Given a volume and asked for a side length, look for a whole number that, cubed (or squared, for area-based problems), produces the stated volume.

**Q91.** A rectangular storage box is 4 ft long, 3 ft wide, and 2 ft tall. What is its volume?

A. 24
B. 30
C. 32
D. 36

### Answer key
**Q91: A** — 4 x 3 = 12, then 12 x 2 = 24 cubic ft. Wrong paths: B misreads the length as 5 ft, 5 x 3 = 15, then 15 x 2 = 30; C misreads the width as 4 ft, 4 x 4 = 16, then 16 x 2 = 32; D misreads the height as 3 ft, 4 x 3 = 12, then 12 x 3 = 36.

<!-- TAG: math-md -->

**Q92.** A cube-shaped crate has a side length of 5 ft. What is its volume?

A. 25
B. 64
C. 91.125
D. 125

### Answer key
**Q92: D** — 5 x 5 = 25, then 25 x 5 = 125 cubic ft. Wrong paths: A stops after finding the area of one face, 5 x 5 = 25, without cubing a third time; B misreads the side length as 4 ft, 4 x 4 = 16, then 16 x 4 = 64; C misreads the side length as 4.5 ft, 4.5 x 4.5 = 20.25, then 20.25 x 4.5 = 91.125.

<!-- TAG: math-md -->

**Q93.** A cylindrical water tank has a radius of 3 ft and a height of 10 ft. What is its volume, rounded to the nearest hundredth? Use π ≈ 3.14.

A. 70.65
B. 196.25
C. 226.08
D. 282.6

### Answer key
**Q93: D** — Square the radius, multiply by π, then multiply by the height: 3 x 3 = 9, then 3.14 x 9 = 28.26, then 28.26 x 10 = 282.6 cubic ft. Wrong paths: A mistakenly halves the radius to 1.5 ft first, 1.5 x 1.5 = 2.25, then 3.14 x 2.25 = 7.065, then 7.065 x 10 = 70.65; B misreads the radius as 2.5 ft, 2.5 x 2.5 = 6.25, then 3.14 x 6.25 = 19.625, then 19.625 x 10 = 196.25; C misreads the height as 8 ft, 28.26 x 8 = 226.08.

<!-- TAG: math-md -->

**Q94.** A rectangular fish tank is 24 in long, 12 in wide, and 15 in tall. What is its volume, in cubic inches?

A. 4,320
B. 5,040
C. 5,184
D. 5,400

### Answer key
**Q94: A** — 24 x 12 = 288, then 288 x 15 = 4,320 cubic in. Wrong paths: B misreads the width as 14 in, 24 x 14 = 336, then 336 x 15 = 5040; C misreads the height as 18 in, 288 x 18 = 5184; D misreads the length as 30 in, 30 x 12 = 360, then 360 x 15 = 5400.

<!-- TAG: math-md -->

**Q95.** A cube-shaped storage box has a volume of 216 cubic ft. What is the length of one side?

A. 6
B. 7
C. 8
D. 9

### Answer key
**Q95: A** — 6 x 6 = 36, then 36 x 6 = 216 cubic ft, and 216 / 36 = 6 confirms the side length. Wrong paths: B guesses 7 ft, but 7 x 7 = 49, then 49 x 7 = 343, larger than the given 216 cubic ft; C guesses 8 ft, but 8 x 8 = 64, then 64 x 8 = 512, far larger than 216; D guesses 9 ft, but 9 x 9 = 81, then 81 x 9 = 729, far larger than 216.

<!-- TAG: math-md -->

**Q96.** A sphere-shaped balloon has a radius of 3 in. What is its approximate volume, rounded to the nearest hundredth? Use V = (4/3)πr³ and π ≈ 3.14.

A. 33.49
B. 65.42
C. 108
D. 113.04

### Answer key
**Q96: D** — Cube the radius, multiply by π, by 4, then divide by 3: 4 x 3.14 = 12.56, then 12.56 x 27 = 339.12, then 339.12 / 3 = 113.04 cubic in. Wrong paths: A misreads the radius as 2 in (r³ = 8), 12.56 x 8 = 100.48, then divides by 3 to land near 33.49; B misreads the radius as 2.5 in (r³ = 15.625), 12.56 x 15.625 = 196.25, then divides by 3 to land near 65.42; C misreads π as 3 instead of 3.14, 4 x 3 = 12, then 12 x 27 = 324, then 324 / 3 = 108.

<!-- TAG: math-md -->

### Charts and graphs

A table, bar chart, or line graph presents data you read directly, then use in a calculation — the reading step and the math step are both graded. Read the axis labels, units, and any legend before answering, and double-check which row or category a question actually asks about; a value copied from the wrong row is the most common error on this item type.

### Chart 1 — Patients seen by department, Monday

| Department | Patients seen |
|---|---|
| Emergency | 48 |
| Pediatrics | 22 |
| Cardiology | 15 |
| Orthopedics | 19 |
| Total | 104 |

**Q97.** How many more patients were seen in Emergency than in Cardiology?

A. 30
B. 33
C. 36
D. 40

### Answer key
**Q97: B** — 48 - 15 = 33 more patients. Wrong paths: A misreads the Emergency count as 45, 45 - 15 = 30; C misreads the Cardiology count as 12, 48 - 12 = 36; D misreads the Emergency count as 55, 55 - 15 = 40.

<!-- TAG: math-md -->

**Q98.** What percent of the total patients were seen in Pediatrics, rounded to the nearest whole percent?

A. 17%
B. 18%
C. 19%
D. 21%

### Answer key
**Q98: D** — Divide the Pediatrics count by the total, then convert to a percent: 22 / 104 rounds to 21%. Wrong paths: A misreads the Pediatrics count as 18, dividing by 104 to round to 17%; B misreads the total as 120, dividing 22 by 120 to round to 18%; C misreads the Pediatrics count as 20, dividing by 104 to round to 19%.

<!-- TAG: math-md -->

**Q99.** If the Emergency count were corrected to 52 instead of 48, what would the new total be across all four departments?

A. 104
B. 105
C. 106
D. 108

### Answer key
**Q99: D** — 52 + 22 = 74, then 74 + 15 = 89, then 89 + 19 = 108 total patients. Wrong paths: A forgets to apply the correction and restates the original total, 104; B misreads the Cardiology count as 12, 52 + 22 + 12 + 19 = 105; C misreads the Orthopedics count as 17, 52 + 22 + 15 + 17 = 106.

<!-- TAG: math-md -->

### Chart 2 — Hourly temperature readings

![Line graph of hourly temperature readings: 8 AM 58°F, 10 AM 64°F, 12 PM 71°F, 2 PM 75°F, 4 PM 69°F](../figures/src/temp-line-chart.svg)

*Figure: original illustration by the author.*

**Q100.** What is the range of the temperatures recorded?

A. 14
B. 15
C. 17
D. 20

### Answer key
**Q100: C** — Subtract the lowest reading from the highest: 75 - 58 = 17°F. Wrong paths: A misreads the low as 61°F instead of 58°F, 75 - 61 = 14; B misreads the high as 73°F instead of 75°F, 73 - 58 = 15; D misreads the low as 55°F instead of 58°F, 75 - 55 = 20.

<!-- TAG: math-md -->

**Q101.** By how many degrees did the temperature increase from 8 AM to 12 PM?

A. 13
B. 17
C. 18
D. 20

### Answer key
**Q101: A** — 71 - 58 = 13°F. Wrong paths: B misreads the noon reading as 75°F, 75 - 58 = 17; C misreads the 8 AM reading as 53°F, 71 - 53 = 18; D misreads the noon reading as 78°F, 78 - 58 = 20.

<!-- TAG: math-md -->

### Chart 3 — Preferred appointment time (survey of 200 patients)

| Time | Percent of patients |
|---|---|
| Morning | 35% |
| Afternoon | 40% |
| Evening | 25% |

**Q102.** How many of the 200 patients preferred an afternoon appointment?

A. 50
B. 70
C. 72
D. 80

### Answer key
**Q102: D** — 200 x 0.40 = 80 patients. Wrong paths: A uses the evening percentage instead of afternoon, 200 x 0.25 = 50; B uses the morning percentage instead of afternoon, 200 x 0.35 = 70; C misreads the total as 180 patients, 180 x 0.40 = 72.

<!-- TAG: math-md -->

**Q103.** How many more patients preferred afternoon appointments than evening appointments?

A. 24
B. 26
C. 28.5
D. 30

### Answer key
**Q103: D** — 200 x 0.40 = 80, then 200 x 0.25 = 50, then 80 - 50 = 30 more patients. Wrong paths: A misreads the evening percentage as 28%, 200 x 0.28 = 56, then 80 - 56 = 24; B misreads the afternoon percentage as 38%, 200 x 0.38 = 76, then 76 - 50 = 26; C misreads the total as 190 patients throughout, 190 x 0.40 = 76, then 190 x 0.25 = 47.5, then 76 - 47.5 = 28.5.

<!-- TAG: math-md -->

**Q104.** If the survey had included 50 more patients, all of whom preferred morning appointments, what percent of the new total would prefer morning appointments, rounded to the nearest whole percent?

A. 44%
B. 46%
C. 48%
D. 57%

### Answer key
**Q104: C** — 200 x 0.35 = 70 original morning patients, then 70 + 50 = 120, then 200 + 50 = 250 new total, then 120 / 250 = 0.48, and 0.48 x 100 = 48%. Wrong paths: A misreads the original morning count as 60, 60 + 50 = 110, then 110 / 250 = 0.44, or 44%; B misreads the new total as 260, dividing the correct 120 by 260 to land near 46%; D misreads the new total as 210 instead of 250, dividing the correct 120 by 210 to land near 57%.

<!-- TAG: math-md -->

### Mean, median, mode, and range

The mean (average) is the sum of all values divided by the number of values. The median is the middle value once the data is sorted from least to greatest — with an even number of values, average the two middle numbers. The mode is the value that appears most often (a data set can have no mode, one mode, or more than one). The range is the highest value minus the lowest value. Always sort the data first for median and range; skipping that step is the single most common error on this item type.

**Q105.** Find the mean of: 12, 18, 15, 21, 19.

A. 14.17
B. 16
C. 16.4
D. 17

### Answer key
**Q105: D** — 12 + 18 + 15 + 21 + 19 = 85, then 85 / 5 = 17. Wrong paths: A divides the correct sum of 85 by 6 instead of the 5 data points, landing near 14.17; B misreads 19 as 14, lowering the sum to 80, then 80 / 5 = 16; C misreads 21 as 18, lowering the sum to 82, then 82 / 5 = 16.4.

<!-- TAG: math-md -->

**Q106.** Find the median of: 8, 22, 5, 14, 11.

A. 5
B. 8
C. 6.5
D. 11

### Answer key
**Q106: D** — Sort the values in order: 5, 8, 11, 14, 22, then take the middle value: 8 + 3 = 11. Wrong paths: A reports the middle value of the original, unsorted list instead of sorting first, landing on 5; B reports the first value in the original list, 8; C mistakenly treats the five-value list like an even-count list and averages the two smallest sorted values instead of taking the single middle one, 5 + 8 = 13, then 13 / 2 = 6.5.

<!-- TAG: math-md -->

**Q107.** Find the mode of: 14, 9, 14, 22, 9, 14.

A. 14
B. 13
C. 15.5
D. 22

### Answer key
**Q107: A** — 14 appears three times, more than any other value (9 appears twice, 22 appears once), so the mode is 14. Wrong paths: B computes the range instead of identifying the mode, landing on 13 (22 minus 9); C averages the two least-frequent values instead of identifying the mode, 9 and 22, landing near 15.5; D mistakes the highest value in the list, 22, for the most frequent one.

<!-- TAG: math-md -->

**Q108.** Find the range of: 45, 32, 58, 41, 39.

A. 18
B. 20
C. 22
D. 26

### Answer key
**Q108: D** — 58 - 32 = 26. Wrong paths: A misreads the high as 50 instead of 58, 50 - 32 = 18; B misreads the low as 38 instead of 32, 58 - 38 = 20; C misreads the high as 54 instead of 58, 54 - 32 = 22.

<!-- TAG: math-md -->

**Q109.** Find the mean of: 76, 84, 91, 88, 79, 82.

A. 71.43
B. 83.33
C. 85
D. 86.67

### Answer key
**Q109: B** — Add the six values (76 + 84 + 91 + 88 + 79 + 82) to get 500, then 500 / 6 rounds to 83.33. Wrong paths: A divides the correct sum by 7 instead of the 6 data points, landing near 71.43; C misreads 79 as 89, raising the sum to 510, then dividing by 6 to land on exactly 85; D misreads 76 as 96, raising the sum to 520, then dividing by 6 to land near 86.67.

<!-- TAG: math-md -->

**Q110.** Find the median of: 33, 47, 29, 52, 41, 38.

A. 31
B. 37.5
C. 39.5
D. 42.5

:::

### Answer key
**Q110: C** — Sort the values: 29, 33, 38, 41, 47, 52. With six values, average the two middle numbers: 38 + 41 = 79, then 79 / 2 = 39.5. Wrong paths: A averages the two smallest values instead of the two middle values, 29 + 33 = 62, then 62 / 2 = 31; B misreads 41 as 37, shifting the sorted middle pair, 37 + 38 = 75, then 75 / 2 = 37.5; D misreads 38 as 44, shifting the sorted middle pair, 41 + 44 = 85, then 85 / 2 = 42.5.

<!-- TAG: math-md -->
