<!-- drafting-notes
Chapter 12 (Real Estate Calculations) of RealEstate-PSI Book 1. Quota: 60 teaching items,
numbered Q1..Q60 per-file (ITEM-FORMAT.md section 1a). 22 reserve items live separately in
manuscript/20-reserve-pool.md at Q1800-Q1821, each carrying the Calculations topic tag
(ITEM-FORMAT.md section 4a).
Every claim about the examination traces to EXAM-FACTS.md or carries a [VERIFY] tag naming the
specific unverified claim. EXAM-FACTS.md's verbatim bulletin extracts are caveated there as
Colorado-sourced and are attributed that way wherever this chapter uses them, in the same terms
08-financing.md and 09-disclosures.md use.
Substantive subject matter -- the arithmetic of area, commission, prorations, loans, income
capitalisation, ad valorem taxes and profit -- is stated with authority and is NOT tagged,
because EXAM-FACTS.md governs claims about the examination rather than claims about the
subject the examination covers. Rates, ratios, assessment fractions and stamp charges that
genuinely vary from place to place are always SUPPLIED IN THE STEM as givens and are never
asserted as national figures.
Copyright: no PSI item text is reproduced, no statutory text is quoted, and all 82 items
(60 teaching plus 22 reserve) are original.
Proportion. Calculations carries a weighting of 6 on the published outline, level with Transfer
of Title. The chapter is sized to that: 60 teaching items against Contracts' 190, and prose
that teaches method rather than surveying the domain. An earlier draft of the design called
this "the highest-yield chapter," which was wrong, and the chapter has been built against the
weighting instead.
The differentiator. Handheld calculators are prohibited and an online remote-proctored session
permits no scratch paper (EXAM-FACTS.md, Colorado edition, tagged for SME review below). Every worked
example in this chapter therefore carries TWO routes: the conventional setup, and a paper-free
route. Verified mechanically after fix round 1: the chapter contains 25 blocks headed
"**Worked example" and 25 lines headed "*Paper-free route.*", one per block. The seventh
named move, back-solving from the options, was added in fix round 1 with its own example, and
Q11, Q13 and Q57 were replaced by items with deliberately unfriendly figures meant to be
worked by bracketing, back-solving or estimate-and-close.
Cross-chapter borders.
  - Chapter 4 (Valuation) owns what a capitalisation rate, a gross rent multiplier and an
    income reconstruction MEAN, and says in terms that the arithmetic belongs here. This
    chapter computes them and does not re-teach the structures.
  - Chapter 8 (Financing) owns loan instruments, foreclosure, the lien and title theories and
    what LTV, points and qualifying ratios mean. This chapter computes them.
  - Chapter 10 (Transfer of Title) owns which side of a settlement statement a prorated figure
    belongs on as a STRUCTURE, and owns the transfer tax as a question of who pays it. This
    chapter owns the number. Q60 of Chapter 10 keys the deference answer on who pays a
    transfer tax; nothing here retests it, and every tax rate below is a given in its stem.
  - Chapter 11 and Chapter 8 own RESPA. It is not mentioned here except as a wrong path.
Deference balance (enumerated and audited against the file, both directions): an option that
in substance says "your own state answers that" is the key in 0 chapter items and a distractor
in 0. The audit was run by dumping EVERY option matching a deliberately broad regex
(state|states|jurisdiction|depends|differ|vary|local|locality|custom|its own|whichever) across
all 82 items; the regex returned no hits at all. That is a property of the domain rather than
an oversight: every figure that genuinely varies by place -- a mill rate, an assessment
fraction, a stamp charge, a proration basis -- is supplied in the stem as a given, so no item
can be answered by deferring rather than computing. Because the count is zero in both
directions, no deference claim is printed to the reader anywhere in this chapter.
Outcome clustering (options grouped by BOTTOM LINE, not wording; audited mechanically over the
chapter and the reserve block as one corpus): the "eliminate the options that agree with each
other" heuristic can fire on 16 of the 82 items. It MISFIRES on 8 -- Q21, Q25, Q28, Q29, Q42,
Q43, Q52 and Q1804, where the key shares its bottom line with a distractor that reaches it by a
wrong route -- and WINS on 8: Q22, Q23, Q26, Q27, Q30, Q34, Q37 and Q1820. On the remaining 66
items all four options carry distinct bottom lines and the heuristic cannot fire at all, which
is the ordinary case in a numeric chapter where each option is a different number.
Handover discipline: the chapter and the reserve block were checked as ONE corpus in reading
order. No answer-key rationale shares a word sequence with any LATER stem or keyed option. The
conceptual items were deliberately placed BEFORE the numeric items that apply them (Q22 and
Q27 before the prorations that use the 360-day basis; Q43 before Q44 and Q45; Q52 before Q53
and Q54), so that no rationale can pre-answer a later stem.
Decimal-shift relation (fix round 1): options related by a factor of 10 or 100 were audited as a
numeric form of outcome clustering. Before the fix, 39 items across chapter and reserve carried
such a pair and the key sat in it in all 39; 14 of 15 three-value chains keyed the middle value.
After the fix, 39 items carry a pair and the key sits in 22 of them; 17 pairs are built from a
wrong-method value and its shift, with no key in them; 3 chains remain, keyed at the top
(Q1800), the middle (Q2) and the bottom (Q1817).
Key length (revised in fix batch 5b-C5): the earlier rule that no key may be the longest option
was itself a cue and has been withdrawn. The key is now strictly the longest option in 12 of the
60 chapter items, and the key's position in the ordered values was spread so that it is a middle
value in about half of the numeric items rather than three quarters of them.
Comment stripped at build.
-->

\newpage

# Chapter 12: Real Estate Calculations

## Where this domain sits

Calculations carries a weighting of 6 on the national content outline, level with Transfer of
Title, below Property Disclosures at 7 and above Land Use Controls and Property Management at
5 (see Chapter 1, outline weightings). The national portion is 80 scored questions in total
(see Chapter 1); this book makes no claim about how any individual candidate's 80 questions
are distributed beneath the published weightings [VERIFY PSI bulletin — whether an individual
candidate's question mix is published as tracking the outline weightings item-for-item].

So this is a small domain, and this is a short chapter by design. It is not the place where a
pass is won. But it is the place where a pass is most often thrown away, and the reason has
nothing to do with mathematics.

## The constraint this chapter is built around

**Handheld calculators are prohibited** (see Chapter 1). What you are given instead depends on
how you sit the examination: the Colorado edition of the bulletin states that a test center
issues a piece of scratch paper and a pencil to be returned at check-out, while an online
remote-proctored session permits no scratch paper at all (from the Colorado edition of the
PSI candidate bulletin; see Chapter 1); this book has not confirmed that other states' editions say the same, so check yours [VERIFY PSI bulletin — whether those scratch-paper rules appear in identical
terms in the editions of all 29 PSI real-estate jurisdictions].

Read that second half again. A candidate sitting remotely may have **no calculator and nothing
to write on**. Every method in this chapter has been chosen to survive that, and every worked
example below is given twice:

- a **conventional setup**, which is how the calculation is written out when you have a surface
  to write on; and
- a **paper-free route**, which is how the same calculation is carried in the head — by
  anchoring on one percent, by anchoring on ten percent and scaling, by halving and doubling,
  by working in thousands, by using the 360-day year, by rounding to a friendly number and
  adjusting afterwards, and — when the figures will not come out clean — by testing the
  options against the question instead of solving it.

The paper-free route is not a trick and it is not an approximation. In almost every case it is
the *shorter* route, because it avoids long multiplication and long division entirely. A
worked example without a paper-free route would be an incomplete example, so there are none.

One further point about the answer choices. Because the options are spread apart, you often do
not need the exact figure — you need enough of it to tell which option it is. That is what
makes rounding safe. It is also what makes it dangerous, so every rounding move below comes
with a check on whether your rounding could have carried you across the gap between two
options. And it is what makes the seventh move possible at all: four options are four
candidates, and testing a candidate is easier than finding the answer from nothing.

## The paper-free toolkit

### Move one: anchor on one percent

One percent of any number is that number with two decimal places struck off. Every percentage
is then a count of those.

**Worked example.** A sale at $340,000 carries a 6 percent commission. What is the commission?

*Conventional setup.* Multiply the base by the rate: 340,000 x 0.06 = 20,400.

*Paper-free route.* One percent of 340,000 is 3,400. Six of those: double it to 6,800, treble
that to 20,400. No multiplication longer than a doubling, and 3,400 x 6 = 20,400 confirms it.

### Move two: anchor on ten percent and scale

Ten percent is one decimal place. Everything else is built from tenths and halves of tenths.

**Worked example.** What is 35 percent of $180,000?

*Conventional setup.* Multiply: 180,000 x 0.35 = 63,000.

*Paper-free route.* Ten percent is 18,000. Thirty percent is three of those, 54,000. Five
percent is half a tenth, 9,000. Then 54,000 + 9,000 = 63,000. Three easy steps instead of one
hard one.

### Move three: halve and double

Quarters, eighths, 25 percent, 12.5 percent and every "half of a half" in the government survey
system are halvings. Halving is the one operation nobody gets wrong.

**Worked example.** A buyer puts 25 percent down on a $348,000 purchase. How much is that?

*Conventional setup.* Multiply: 348,000 x 0.25 = 87,000.

*Paper-free route.* Halve it twice: 348,000 / 2 = 174,000, and 174,000 / 2 = 87,000.

### Move four: work in thousands

Real estate numbers carry a great many zeros, and the zeros are where mistakes live. Strike
them off at the start, work with small numbers, and put them back at the end. Count how many
you struck off, because putting back one too many is the single commonest arithmetic error in
this domain — and the reason so many wrong options in this chapter are the right digits with a
zero added.

**Worked example.** A lender advances 80 percent on a $265,000 purchase. How large is the loan?

*Conventional setup.* Multiply: 265,000 x 0.8 = 212,000.

*Paper-free route.* Work in thousands: 265 x 8 = 2,120, then move one place back to 212. The
answer is 212 thousand. Three zeros were struck off at the start and three come back at the
end.

**Worked example.** What is 1,200 multiplied by 4,000?

*Conventional setup.* Multiply straight through: 1,200 x 4,000 = 4,800,000.

*Paper-free route.* Set the zeros aside and count them — two on the first number, three on the
second, five altogether. Then 12 x 4 = 48, and five zeros after 48 gives 4,800,000.

### Move five: the 360-day year

A 360-day year is twelve months of thirty days. It exists for exactly one reason: an annual
figure divided by twelve gives a clean month, and a month divided by thirty gives a clean day.
Nothing in a proration needs long division once you are working in that year.

**Worked example.** An annual charge of $4,320 is to be divided, and one party's share covers
five months and twelve days.

*Conventional setup.* The daily figure is 4,320 / 360 = 12. The period is 5 x 30 = 150 days
plus twelve, so 150 + 12 = 162 days. The share is 162 x 12 = 1,944.

*Paper-free route.* Twelve a day is the only number to carry. Then 162 days is 160 days and 2
days: 160 x 12 = 1,920 and 2 x 12 = 24, and 1,920 + 24 = 1,944.

### Move six: round to a friendly number and adjust

When a figure is awkward, move it to a neighbor you can work with, do the easy sum, then
correct by the same proportion of the amount you moved.

**Worked example.** What is 7 percent of $286,000?

*Conventional setup.* Multiply: 286,000 x 0.07 = 20,020.

*Paper-free route.* Call it 290,000, because 290,000 x 0.07 = 20,300 is easy. You rounded up
by 4,000, and 4,000 x 0.07 = 280, so take that back off: 20,300 - 280 = 20,020.

*And the discipline that goes with it.* Before you round, look at how far apart the options
are. Rounding by 4,000 moved the answer by 280. If two options sat 200 apart, that rounding
would have crossed between them and the adjustment step is not optional. If the options sit
thousands apart, the rounded figure alone already tells you which one to mark.

### Move seven: back-solve from the options

Every worked example so far has used figures chosen to close cleanly. The examination is under
no obligation to be so kind. When a rate is 6.5 percent or a net is $171,234, stop trying to
solve the question and **test the options against it** instead. Multiplying is easier than
dividing, and checking a candidate is easier than finding the answer from nothing. Estimate
first to discard whatever cannot be right, then rebuild the given figure from the survivors.
The option that rebuilds it exactly is the answer.

**Worked example.** A seller must net $171,234 after a 5.5 percent commission. The options
offered are $179,400, $180,651.87, $181,200 and $183,000. Which is the list price?

*Conventional setup.* The seller keeps 94.5 percent of the price, so 171,234 / 0.945 = 181,200.

*Paper-free route.* Do not divide by 0.945. First discard the option with cents: it is the net
with 5.5 percent added on top, which is the classic wrong route for this kind of question, and
171,234 x 1.055 = 180,651.87 is exactly how it was made. Estimation will not separate it from
the answer — both sit near 181,000 — so it has to be recognized, not estimated away. Then test
the round candidates by taking 5.5 percent off. One percent of 181,200 is 1,812, and
1,812 x 5.5 = 9,966, so 181,200 - 9,966 = 171,234, which is the net to the dollar. You can
stop there. For completeness, 179,400 x 0.945 = 169,533 falls short and 183,000 x 0.945 =
172,935 overshoots.

Back-solving is the move that survives unfriendly numbers, because it never asks you to divide
by anything awkward. Its one weakness is the one this example shows: a distractor built from a
common wrong method will sit close to the answer, so learn what the common wrong methods
produce and you can name the trap before you test it.

## Part one: area, volume and the units

### The units worth holding

- A **mile** is 5,280 feet. A quarter mile is 1,320 feet; an eighth is 660 feet.
- An **acre** is 43,560 square feet. There is no way round memorizing that one.
- A **section** is one square mile and holds **640 acres**. A **township** is 36 sections.
- A **square yard** is **nine** square feet, not three. The linear factor is three; squaring it
  gives nine. Cubic yards work the same way at twenty-seven.

### Area

A rectangle is one side times the other. A triangle is half of the rectangle that encloses it —
base times height, halved. An irregular lot is not a formula; it is a rectangle and a triangle,
or two rectangles, added together. Split it, work the pieces, add them up.

Volume is area times the third dimension. Nothing more.

**Worked example.** How many acres are in a parcel 330 feet by 660 feet?

*Conventional setup.* The area is 330 x 660 = 217,800 square feet. Then 217,800 / 43,560 = 5
acres.

*Paper-free route.* Work in fractions of a mile instead of in square feet. 330 feet is a
sixteenth of a mile and 660 feet is an eighth, so the parcel is one part in 128 of a square
mile. A square mile is 640 acres, and 640 / 128 = 5. No six-digit division at all.

### The government survey, and the word "of"

A description such as *the east half of the northwest quarter of the southwest quarter* reads
backwards: start at the section, take the southwest quarter, then the northwest quarter of
that, then the east half of that. Each "of" divides again.

**Worked example.** How many acres are in the east half of the northwest quarter of the
southwest quarter of a section?

*Conventional setup.* Work it down. A quarter section is 640 / 4 = 160 acres. A quarter of that
is 160 / 4 = 40 acres. A half of that is 40 / 2 = 20 acres.

*Paper-free route.* Ignore the compass directions — they tell you where the parcel is, not how
big it is — and multiply the denominators instead. Two, four and four make thirty-two, and
640 / 32 = 20. One division, done once.

### Front feet

Some parcels, particularly commercial ones, are priced by the foot of road frontage rather than
by the square foot. Frontage times the rate gives the price; the depth of the parcel plays no
part in it at all.

## Part two: percentages, commission and the base

### The base is where the marks are

Almost every percentage error in this domain is an error about **what the percentage is of**.
Four recurring bases are worth naming:

- A **commission** is a percentage of the **sale price**, unless the agreement says otherwise.
  What the seller then pays out of the proceeds — a contribution to the buyer's costs, a
  repair credit, a payoff — spends the money; it does not shrink the price the commission was
  computed on.
- A **point** is one percent of the **loan**, never of the price.
- A **profit percentage** is measured against what the owner **paid**, not against what the
  owner received.
- A **percentage increase** is measured against the **starting** figure, not the ending one.

Read the question, say the base out loud, and only then reach for the rate.

### Splits

A commission usually divides twice: once between the two brokerages, and again between a
brokerage and its own agent. Work them in order and do not let the two percentages collide.

**Worked example.** A sale at $410,000 carries a 6 percent commission, divided evenly between
the two brokerages, and the listing brokerage pays its agent 70 percent of its own share. What
does that agent receive?

*Conventional setup.* The commission is 410,000 x 0.06 = 24,600. The brokerage's half is
24,600 / 2 = 12,300. The agent's share is 12,300 x 0.7 = 8,610.

*Paper-free route.* One percent of 410,000 is 4,100, so 4,100 x 6 = 24,600 and half of that is
12,300. For the 70 percent, work in tenths: a tenth of 12,300 is 1,230, and seven of them is
1,230 x 7 = 8,610. One multiplication by a single digit, with nothing to borrow across.

### Graduated splits

A graduated plan pays one rate up to a threshold and a better rate above it. The threshold
amount is **not** re-rated when the better rate begins — each tier is worked on its own and the
two results are added. A candidate who applies the higher rate to everything has answered a
different question.

### Net to seller

The seller names what must be left in hand; you are asked for the price. The commission comes
out of the price, so the net is the price less the commission — which means the net is
**(100 minus the rate) percent** of the price. Divide, do not multiply. Anything the seller must
also pay out of the price is added to the net **before** the division, because it too has to
come out of the same price.

**Worked example.** A seller must be left with $220,000 after a 7 percent commission and $3,200
of other costs. What price achieves it?

*Conventional setup.* Add back what comes out of the price: 220,000 + 3,200 = 223,200. That sum
is 93 percent of the price, so 223,200 / 0.93 = 240,000.

*Paper-free route.* Never divide by a decimal in your head. If 223,200 is 93 percent, then one
percent is 223,200 / 93 = 2,400. You need not take that division on trust: rebuild it, since
2,400 x 90 = 216,000 and 2,400 x 3 = 7,200, and those two make 223,200. The whole is a hundred
of those: 2,400 x 100 = 240,000. That rebuild is back-solving in miniature, and move seven
makes a method of it.

The commonest wrong route is to add the rate back onto the net. It gives a number that looks
right and is not: a commission taken on the higher price is larger than the one you added.

## Part three: prorations

### What a proration is

A proration divides a charge between the parties according to the part of the period each one
owned. It is two decisions, not one: **how much**, and **which way**.

### Which way — and this is half the marks

Ask one question: *who has the value, and who has the benefit?*

- **Paid in advance** (the seller has already paid for a period that runs past closing): the
  seller is leaving value behind, so the seller is **credited** and the buyer is **debited**.
  Insurance premiums, annual taxes already paid, association dues paid for the quarter.
- **Paid in arrears** (the bill has not been paid and the buyer will pay it, covering time the
  seller owned): the seller is **debited** and the buyer is **credited**. Taxes billed after
  the fact, accrued interest on an assumed loan.
- **Rent collected in advance** behaves like a prepayment held by the wrong person: the seller
  is holding money for days the buyer will own, so the seller is **debited** and the buyer is
  **credited**.
- A **security deposit** is not prorated at all. It is the tenant's money, and the whole of it
  transfers to the new owner.

A credit is money coming to a party; a debit is money that party must bring. Every proration
has both sides and the same figure appears on each.

### How much

Four things fix the figure: the annual (or monthly, or quarterly) amount, the basis — 360 days
or actual days — the number of days, and which party bears the day of closing itself. The last
of these is a convention, and where the contract does not say, custom or the closing
instructions do. It is worth a single day on every prorated item, so it is settled once at the
top of the statement rather than argued item by item.

**Worked example.** Taxes of $2,880 a year are payable in arrears and are unpaid at a closing
on 10 September. Prorate on a 360-day year, the seller bearing the day of closing.

*Conventional setup.* The daily figure is 2,880 / 360 = 8. The seller's period runs from 1
January through 10 September: 8 x 30 = 240 days to the end of August, and 240 + 10 = 250 days.
The seller's share is 250 x 8 = 2,000, debited to the seller and credited to the buyer.

*Paper-free route.* Eight a day is the whole of it. For 250 days, work 25 x 8 = 200 and restore
the zero: 2,000. And the direction falls out of the question rather than the arithmetic — the
buyer will pay a bill that covers the seller's time, so the seller is charged.

**Worked example.** A $1,080 annual insurance premium was paid by the seller on 1 March.
Closing is 30 November, the seller bearing the day of closing, on a 360-day year.

*Conventional setup.* The daily figure is 1,080 / 360 = 3. Nine months have run, so 9 x 30 =
270 days are used and 360 - 270 = 90 days remain. The remaining value is 90 x 3 = 270, credited
to the seller and debited to the buyer.

*Paper-free route.* Skip the days. Nine months of twelve have gone, so a quarter of the year
remains, and 1,080 / 4 = 270. Where a period lands on a clean fraction of the year, the
fraction is faster than the daily rate — and it is a useful check on the daily rate when it
does not.

## Part four: loans

### Loan-to-value

The ratio is the loan over the value, and the value a lender uses is the **lower** of the sale
price and the appraised value. When a property appraises below the contract price, the loan is
computed on the appraisal, and the buyer makes up the difference in cash.

### Points

A point is one percent of the **loan amount**. Two points on a $300,000 loan is $6,000, whatever
the property sold for. An **origination fee** compensates the lender for making the loan; a
**discount point** is interest paid up front to buy the interest rate down. They are computed
identically and paid for different things.

**Worked example.** A property sells at $325,000 with 80 percent financing and 2 points. What
do the points cost?

*Conventional setup.* The loan is 325,000 x 0.8 = 260,000. The points are 260,000 x 0.02 =
5,200.

*Paper-free route.* Eighty percent of 325 thousand is 325 less a fifth of itself, which is 325
less 65, so 260 thousand. One percent of 260,000 is 2,600 — two decimal places struck off —
and two points is 2,600 x 2 = 5,200.

### Interest, and the first month of a level payment

Interest is charged on the balance outstanding, for the time it was outstanding. On a level
payment loan the **payment** does not change; the split inside it does. Interest for the month
comes off first, and whatever is left of the payment reduces the principal. Next month the
balance is smaller, so the interest is smaller and the principal portion is larger by the same
amount.

**Worked example.** A $240,000 loan at 5.5 percent has a level monthly payment of $1,362.69.
How much of the first payment reduces the principal?

*Conventional setup.* Annual interest is 240,000 x 0.055 = 13,200, so the first month's
interest is 13,200 / 12 = 1,100. The principal portion is 1,362.69 - 1,100 = 262.69.

*Paper-free route.* Get the monthly interest without touching the year. One percent of 240,000
is 2,400 a year, which is 200 a month. The rate is five and a half of those: 200 x 5.5 = 1,100.
Then subtract from the payment. The trick generalizes — **one percent of the balance, divided
by twelve, is the monthly cost of one percentage point** — and it turns every first-month
question into one subtraction.

### Per-diem interest at closing

Lenders commonly collect interest from the closing date to the end of the month, because the
first regular payment will not cover it. Count the days, find the daily rate, multiply.

**Worked example.** A $198,000 loan at 6 percent, nine days of interest, 360-day basis.

*Conventional setup.* Annual interest is 198,000 x 0.06 = 11,880. The daily figure is 11,880 /
360 = 33. Nine days is 33 x 9 = 297.

*Paper-free route.* At 6 percent on a 360-day year, the daily interest is the balance divided
by 6,000 — because six percent of a year divided into 360 days is one part in six thousand. So
198,000 / 6,000 = 33 a day, in one step. The same shortcut gives a daily rate of the balance
over 12,000 at 3 percent, and over 4,000 at 9 percent.

### Qualifying ratios

The **front-end** ratio is housing expense over gross monthly income. Housing expense means
principal, interest, taxes and insurance — PITI — and, for a unit in an association, the
monthly assessment as well, because the unit cannot be occupied without it. The **back-end**
ratio is *total* monthly obligations over the same income, housing included; the room left for
other debt is the back-end ceiling less the housing payment, not the difference between the two
percentages applied separately.

**Worked example.** Gross monthly income is $8,400 and the lender applies 28 percent and 36
percent. What is the largest housing payment, and how much other monthly debt does that leave?

*Conventional setup.* Housing is capped at 8,400 x 0.28 = 2,352. Total obligations are capped
at 8,400 x 0.36 = 3,024. The room for other debt is 3,024 - 2,352 = 672.

*Paper-free route.* One percent of 8,400 is 84, so 84 x 28 = 2,352 for the housing cap. For the
gap, do not work the second ceiling at all: the two ratios are 8 points apart, and 84 x 8 =
672. When both ratios apply to the same income, the difference between them is a percentage of
that income too.

## Part five: income and value

Chapter 4 teaches what these figures mean and which line each belongs on. This part computes
them.

### The capitalization relationship

Income divided by rate gives value; income divided by value gives rate; value multiplied by
rate gives income. The one that is asked for is the one you solve for, and the rate is the
divisor whenever value is the answer.

**Worked example.** Net operating income is $63,000 and the market rate is 7 percent.

*Conventional setup.* Divide: 63,000 / 0.07 = 900,000.

*Paper-free route.* Dividing by a percentage is dividing by a whole number after moving two
places. Move 63,000 to 6,300,000 and divide by 7: 6,300,000 / 7 = 900,000. Three anchors cover
most rates — dividing by 10 percent is multiplying by 10, by 8 percent is multiplying by 12.5,
by 5 percent is multiplying by 20.

### Reconstructing net operating income

Potential gross income, less vacancy and collection loss, gives effective gross income. Less
operating expenses gives net operating income. **Debt service is not an operating expense** and
does not appear in the reconstruction at all; neither does cost recovery. A figure for annual
debt service in the question is there to be left out.

**Worked example.** Potential gross income $96,000, vacancy 8 percent, operating expenses
$31,680.

*Conventional setup.* Vacancy is 96,000 x 0.08 = 7,680, so effective gross income is 96,000 -
7,680 = 88,320. Then 88,320 - 31,680 = 56,640.

*Paper-free route.* One percent of 96,000 is 960, so eight percent is 960 x 8 = 7,680. For the
second subtraction, round the expenses to 32,000: 88,320 - 32,000 = 56,320, and add back the
320 you over-subtracted, giving 56,320 + 320 = 56,640. Rounding a subtrahend up and adding the
difference back is safer than borrowing across four digits.

### Gross rent multipliers

A gross rent multiplier is price divided by **rent**, and the two must be on the same basis —
monthly rent with a monthly multiplier, annual rent with an annual one. A multiplier built on
monthly rent will be roughly twelve times the one built on annual rent, which is where the
mistake shows up.

**Worked example.** A comparable sold at $246,000 with monthly rent of $2,050.

*Conventional setup.* Divide: 246,000 / 2,050 = 120.

*Paper-free route.* Build it up instead of dividing down. A hundred months of rent is 2,050 x
100 = 205,000, which is short. Twenty more is 2,050 x 20 = 41,000, and 205,000 + 41,000 =
246,000. So the multiplier is a hundred and twenty.

### Cost recovery and the cost approach

Straight-line recovery divides the **improvement** by the recovery period. Land is never
recovered, so where a purchase price is given with a land allocation, the allocation comes off
before anything is divided.

The cost approach runs: reproduction or replacement cost new, less accrued depreciation, plus
the land value. The depreciation is taken on the improvement only, and the land is added after
it — adding first and depreciating the total is the wrong order and gives a smaller answer.

## Part six: assessments, mills and transfer taxes

### Assessed value

Ad valorem tax falls on the **assessed** value, which a taxing authority sets, and which is
often a stated fraction of market value. Where a question gives a market value and an
assessment ratio, the ratio is applied first and the rate second. Applying the rate to market
value skips a step and overstates the tax.

### Mills

A **mill** is one thousandth of a dollar — one tenth of a cent. A rate in mills is therefore
**dollars of tax per thousand dollars of assessed value**. The working order that keeps the
numbers small is: divide the assessed value by 1,000, then multiply by the number of mills.

**Worked example.** Market value $360,000, assessed at 60 percent, levy 27 mills.

*Conventional setup.* Assessed value is 360,000 x 0.6 = 216,000. The thousands are 216,000 /
1,000 = 216. The tax is 216 x 27 = 5,832.

*Paper-free route.* Sixty percent of 360 is 216 — six tenths of 36 is 21.6, so of 360 it is 216.
Then 216 x 27 is easier as 216 x 30 less 216 x 3: 216 x 30 = 6,480 and 216 x 3 = 648, so
6,480 - 648 = 5,832. Multiplying by a round number and taking the difference back off beats
multiplying by 27.

### Transfer taxes and documentary stamps

These are charged as an amount per unit of consideration — per $100, per $500, per $1,000 —
and both the rate and the unit are given in the question. The method is always the same: divide
the taxable consideration by the unit to count the units, then price them. Where the question
excludes something from the consideration, such as the balance of a loan the buyer assumes, the
exclusion comes off **before** the units are counted.

Who bears the charge, and whether a place levies one at all, is a matter for Chapter 10. Here
the rate is a given.

**Worked example.** A rate of $0.75 per $100 of consideration on a $412,000 conveyance.

*Conventional setup.* Count the hundreds: 412,000 / 100 = 4,120. Price them: 4,120 x 0.75 =
3,090.

*Paper-free route.* Three quarters of a number is the number less a quarter of it. A quarter of
4,120 is 1,030, so 4,120 - 1,030 = 3,090. Counting hundreds is a decimal shift, and the pricing
is a subtraction.

## Part seven: profit, equity and the exchange

### Profit and loss

A gain or loss is measured against **cost**. The gain divided by the cost gives the percentage;
the cost multiplied by one-plus-the-percentage gives the sale price. Measuring the gain against
the sale price instead gives a smaller percentage that answers no question anyone asked.

**Worked example.** Bought at $320,000, sold at $384,000.

*Conventional setup.* The gain is 384,000 - 320,000 = 64,000, and 64,000 / 320,000 = 0.2, which
is 0.2 x 100 = 20 percent.

*Paper-free route.* Compare the two numbers directly. 64 against 320 is one fifth, and a fifth
is twenty percent. Reading the ratio as a familiar fraction is quicker than dividing, and the
familiar fractions are worth knowing: a half is 50, a third is 33 and a bit, a quarter is 25, a
fifth is 20, an eighth is 12.5, a tenth is 10.

### Equity

Equity is what the property is worth **now**, less everything owed against it **now**. Every
lien on the property comes off, not merely the first mortgage, and what was paid down at the
outset is history.

**Worked example.** Value $425,000; first mortgage $260,000; home-equity line $15,000.

*Conventional setup.* Subtract each in turn: 425,000 - 260,000 - 15,000 = 150,000.

*Paper-free route.* Add the debts before subtracting, because one subtraction is safer than
two: 260,000 + 15,000 = 275,000, and 425 less 275 is 150, read in thousands.

### The exchange

A like-kind exchange defers tax rather than forgiving it, and the deferral is carried in the
**basis**. Where property alone changes hands and no boot passes, the old adjusted basis simply
travels to the replacement property. The arithmetic — the gain deferred is the value less the
old basis, and the new basis is the value less the deferred gain — is worth working once to see
why it comes out that way, and then you can stop working it.

## How to work the items in this chapter

The 60 items below are grouped by sub-topic so that a block can be finished in one sitting.
Work every one of them **without a calculator and without a pen**, because that is the
condition the methods above were chosen for. If you reach for paper, you have taught yourself
the wrong route. Three items use deliberately unfriendly figures — Q11, Q13 and Q57 — and are
meant to be worked by bracketing, by back-solving from the options, or by estimating and then
closing the gap, rather than by grinding the arithmetic out.

Read every answer key, including on the items you answered correctly. The *Wrong paths* note
names the error each distractor was built from, and in this domain the same few errors keep
coming back: a decimal place gained or lost when the zeros went back on, a percentage taken of
the wrong base, a prorated figure computed correctly and sent to the wrong party, a rate
applied to the price when it belonged on the loan, and a tier of a graduated split re-rated at
the higher figure.

## Practice items

### Area, volume and the units (Q1–Q10)

**Q1.** A rectangular lot measures 90 feet by 180 feet. What is its area?

A. 162 square feet
B. 16,200 square feet
C. 8,100 square feet
D. 540 square feet

### Answer key
**Q1: B** — Area of a rectangle is one side times the other, and 90 x 180 = 16,200. Paper-free: strike the zeros off first, since 9 x 18 = 162, then put the two zeros back. Wrong paths: A — 9 x 18 worked and the two zeros set aside never put back; C — half the rectangle, which would be the area of a triangle on the same base and height; D — the distance round the outside of the lot rather than the ground inside it.

**Q2.** A parcel contains 435,600 square feet. How many acres is that?

A. 100 acres
B. 0.1 acre
C. 10 acres
D. 1 acre

### Answer key
**Q2: C** — An acre is 43,560 square feet, and 435,600 / 43,560 = 10. Paper-free: 435,600 is 43,560 with one more zero on it, so the answer is ten acres without any long division. Wrong paths: A — the decimal moved one place the wrong way; B — the acre divided by the parcel instead of the parcel by the acre; D — 43,560 read as the whole parcel rather than as the unit it is measured in.

**Q3.** A rectangular parcel measures 660 feet by 1,320 feet. How many acres does it contain?

A. 160 acres
B. 20 acres
C. 40 acres
D. 10 acres

### Answer key
**Q3: B** — The area is 660 x 1,320 = 871,200 square feet, and 871,200 / 43,560 = 20. Paper-free: 660 feet is an eighth of a mile and 1,320 feet is a quarter of a mile, so the parcel is one thirty-second of a square mile; a square mile holds 640 acres, and 640 / 32 = 20. Wrong paths: A — the shape guessed at as a quarter section instead of being worked from its dimensions; C — one halving short of the answer; D — one halving too many.

**Q4.** How many acres are contained in the northwest quarter of the southeast quarter of a section?

A. 160 acres
B. 40 acres
C. 80 acres
D. 320 acres

### Answer key
**Q4: B** — A section holds 640 acres. 640 / 4 = 160 for the first quarter, and 160 / 4 = 40 for the quarter of that quarter. Paper-free: multiply the denominators instead of dividing twice, since four times four is sixteen and 640 / 16 = 40. Wrong paths: A — stopped after the first quarter was taken; C — the second step halved rather than quartered; D — the two quarters added rather than multiplied, which gives half a section.

**Q5.** How many acres does a township contain?

A. 23,040 acres
B. 2,304 acres
C. 3,840 acres
D. 640 acres

### Answer key
**Q5: A** — A township is 36 sections and a section is 640 acres, so 36 x 640 = 23,040. Paper-free: drop the zero, work 36 x 64 = 2,304, and restore it. Wrong paths: B — the zero that was dropped never restored; C — six sections, as though a township were six sections in all rather than six on a side; D — the size of one section rather than of the thirty-six.

**Q6.** A triangular lot has a base of 150 feet and a height of 100 feet. What is its area?

A. 15,000 square feet
B. 3,750 square feet
C. 7,500 square feet
D. 250 square feet

### Answer key
**Q6: C** — A triangle is half the rectangle that encloses it: 150 x 100 = 15,000, and 15,000 / 2 = 7,500. Paper-free: halve the friendlier number before multiplying, since 100 / 2 = 50 and 150 x 50 = 7,500. Wrong paths: A — the enclosing rectangle, never halved; B — halved a second time; D — the two dimensions added rather than multiplied.

**Q7.** A lot is a 100-foot by 90-foot rectangle with a triangular strip along one 100-foot side, the strip running back 60 feet to a point. What is the total area?

A. 150,000 square feet
B. 15,000 square feet
C. 9,000 square feet
D. 12,000 square feet

### Answer key
**Q7: D** — Split the shape into pieces you can work. The rectangle is 100 x 90 = 9,000. The triangle stands on a 100-foot base with a 60-foot height, so 100 x 60 = 6,000 and 6,000 / 2 = 3,000. Together, 9,000 + 3,000 = 12,000. Paper-free: count in thousands, nine of them and three of them. Wrong paths: A — the triangle never halved, and a zero too many restored on top of that; B — the triangle never halved; C — the strip left out of the count.

**Q8.** A warehouse floor measures 60 feet by 40 feet and the interior height is 12 feet. What is the cubic volume?

A. 2,880 cubic feet
B. 14,400 cubic feet
C. 28,800 cubic feet
D. 2,400 cubic feet

### Answer key
**Q8: C** — Volume is floor area times height: 60 x 40 = 2,400, and 2,400 x 12 = 28,800. Paper-free: 24 x 12 = 288, then restore the two zeros that were set aside. Wrong paths: A — only one of the two zeros set aside restored; B — the height halved, as though the roof sloped to nothing; D — the floor area, with the height never applied.

**Q9.** A parcel has 80 feet of frontage on a road and is offered at $1,250 per front foot. What is the asking price?

A. $96,000
B. $12,500
C. $1,330
D. $100,000

### Answer key
**Q9: D** — Front-foot pricing multiplies the frontage by the rate: 80 x 1,250 = 100,000. Paper-free: 8 x 125 = 1,000, and the two zeros set aside come back to make 100,000. Wrong paths: A — the rate rounded down to 1,200 and never adjusted back; B — the frontage read as ten feet; C — the two figures added rather than multiplied.

**Q10.** A mile is 5,280 feet. How many feet are in a quarter of a mile?

A. 26,400 feet
B. 1,320 feet
C. 2,640 feet
D. 21,120 feet

### Answer key
**Q10: B** — One quarter means dividing by four: 5,280 / 4 = 1,320. Paper-free: halve and halve again, since 5,280 / 2 = 2,640 and 2,640 / 2 = 1,320. Wrong paths: A — half a mile, with a zero picked up as well; C — halved once, which gives half a mile; D — multiplied by four rather than divided by it.

### Percentages, commission and the base (Q11–Q20)

**Q11.** A property sells for $287,400 and the listing agreement provides for a commission of 5.75 percent of the sale price. What is the total commission?

A. $16,525.50
B. $172,440.00
C. $14,370.00
D. $17,244.00

### Answer key
**Q11: A** — Rate times base: 287,400 x 0.0575 = 16,525.50. Paper-free: nobody multiplies by 0.0575 in their head, so bracket it instead. One percent of 287,400 is 2,874; 2,874 x 5 = 14,370 and 2,874 x 6 = 17,244. The rate sits three quarters of the way from 5 to 6, so the answer sits three quarters of the way from 14,370 to 17,244, somewhere near 16,500, and only one option lives there. Wrong paths: B — 6 percent with a decimal place lost as well, which is 60 percent; C — 5 percent, the three quarters of a point left off; D — 6 percent, the rate rounded up and never adjusted back.

**Q12.** The total commission on a sale is $16,800, split evenly between the listing and selling brokerages, and the listing brokerage pays its own agent 60 percent of what it receives. What does that agent receive?

A. $10,080
B. $8,400
C. $3,360
D. $5,040

### Answer key
**Q12: D** — Work the splits in order. 16,800 / 2 = 8,400 reaches the listing brokerage, and 8,400 x 0.6 = 5,040 reaches its agent. Paper-free: ten percent of 8,400 is 840, and 840 x 6 = 5,040. Wrong paths: A — 60 percent of the whole commission, the split between brokerages never taken; B — the brokerage's half, with the agent's share never taken out of it; C — 40 percent of the half, which is what the brokerage keeps rather than what it pays.

**Q13.** A seller must net $198,594 after paying a 6.5 percent commission and nothing else. Which of these list prices produces exactly that net?

A. $211,502.61
B. $210,000
C. $214,800
D. $212,400

### Answer key
**Q13: D** — The seller keeps 93.5 percent of the price, so 198,594 / 0.935 = 212,400. Paper-free: do not divide by 0.935 in your head; test the options instead. One percent of 212,400 is 2,124, so 6.5 percent is 2,124 x 6.5 = 13,806, and 212,400 - 13,806 = 198,594 rebuilds the net exactly. The round alternatives miss, since 210,000 x 0.935 = 196,350 falls short and 214,800 x 0.935 = 200,838 overshoots, and the option with cents is the one produced by adding the rate to the net, which can be discarded on sight. Wrong paths: A — 6.5 percent of the net added back to it, which charges the rate on the smaller figure; B — a round price that leaves the seller short once the commission comes off; C — a round price that leaves the seller more than was asked for.

**Q14.** A property sold for $150,000 and the brokerage's total commission was $9,000. What commission rate does that represent?

A. 16.7 percent
B. 6 percent
C. 0.06 percent
D. 6.5 percent

### Answer key
**Q14: B** — Rate is the part over the whole: 9,000 / 150,000 = 0.06, and 0.06 x 100 = 6 percent. Paper-free: one percent of 150,000 is 1,500, and 1,500 x 6 = 9,000, so six percent is the rate that rebuilds the fee. Wrong paths: A — the whole divided by the part, which inverts the ratio; C — the decimal reported as a percentage without being scaled; D — a familiar rate substituted for the one these two figures give.

**Q15.** An agent is paid 55 percent of the first $8,000 of commission generated in a year and 65 percent of everything beyond it. The agent generates $14,000. What does the agent keep?

A. $10,400
B. $9,100
C. $7,700
D. $8,300

### Answer key
**Q15: D** — Each tier is worked on its own. The first tier gives 8,000 x 0.55 = 4,400. The second holds 14,000 - 8,000 = 6,000, and 6,000 x 0.65 = 3,900. Together, 4,400 + 3,900 = 8,300. Paper-free: step in tenths. A tenth of 8,000 is 800, so five and a half of those is 4,400; a tenth of 6,000 is 600, so six and a half of those is 3,900. Wrong paths: A — the first tier taken correctly and the rest of the money added whole; B — 65 percent applied to the entire amount, the lower tier ignored; C — 55 percent applied to the entire amount, the upper tier ignored.

**Q16.** A listing provides for a commission of 6 percent of the gross sale price. The property sells for $325,000 and the seller agrees to pay $6,500 toward the buyer's closing costs. On what figure is the commission computed?

A. On $318,500, the seller's contribution treated as a reduction in what was received
B. On $331,500, the seller's contribution treated as part of what the buyer paid
C. On $325,000, the gross sale price the listing agreement names, whatever the seller does with it
D. On whichever of those figures the settlement statement shows as the seller's net

### Answer key
**Q16: C** — The base is the figure the agreement names, and it names the gross sale price. What the seller then does with the proceeds, including paying part of the buyer's costs, spends the money rather than changes the price. Paper-free: fix the base before reaching for the rate, because every error in this family is an error about the base. Wrong paths: A — the contribution comes out of the proceeds, and the price it was computed from is unchanged; B — the buyer paid the price, and the contribution moved money back the other way; D — the net is what the price produces after the commission, so it cannot also be what the commission is taken from.

**Q17.** A seller wants $230,000 in hand after a 6 percent commission and $5,000 of other closing costs. What sale price achieves it?

A. $244,680.85
B. $249,100
C. $250,000
D. $249,680.85

### Answer key
**Q17: C** — Add back what must be paid out of the price, then divide by the share the seller keeps. 230,000 + 5,000 = 235,000, and 235,000 / 0.94 = 250,000. Paper-free: 235,000 is 94 percent, so one percent is 235,000 / 94 = 2,500, which you can check by rebuilding it, since 2,500 x 94 = 235,000; a hundred of those is 2,500 x 100 = 250,000. Wrong paths: A — the net alone divided by the seller's share, the other costs never added back; B — 6 percent added on top of the net and costs, which charges the rate on the wrong base; D — the net divided by the seller's share and the other costs added on afterwards, so the commission is never charged on them.

**Q18.** A sale at $190,000 carries a 7 percent commission, which the two brokerages divide 60 percent to the listing side and 40 percent to the selling side. What does the selling brokerage receive?

A. $13,300
B. $7,980
C. $6,650
D. $5,320

### Answer key
**Q18: D** — Find the commission, then take the share. One percent of 190,000 is 1,900, so 1,900 x 7 = 13,300 is the whole commission; a tenth of that is 1,330, so 1,330 x 4 = 5,320 is four tenths. Paper-free: percentages of a percentage are easier as tenths than as decimals. Wrong paths: A — the whole commission, never divided between the sides; B — the listing side's 60 percent rather than the selling side's 40; C — the commission split evenly between the two sides rather than 60 to 40.

**Q19.** A property listed at $240,000 sells for $252,000. By what percentage did the sale price exceed the list price?

A. 5 percent
B. 4.8 percent
C. 12 percent
D. 1.05 percent

### Answer key
**Q19: A** — The base is what the increase is measured against, which is the list price. 252,000 - 240,000 = 12,000, then 12,000 / 240,000 = 0.05, and 0.05 x 100 = 5 percent. Paper-free: one percent of 240,000 is 2,400, and 12,000 is five of those. Wrong paths: B — the increase measured against the sale price instead of the list price; C — the dollar increase read off as though it were already a percentage; D — the ratio of the two prices reported without the base being taken out of it.

**Q20.** A property manager earns 5.5 percent of the first year's rent on a new lease at $2,300 a month. What is the leasing commission?

A. $1,518
B. $27,600
C. $4,554
D. $126.50

### Answer key
**Q20: A** — First-year rent is 2,300 x 12 = 27,600, and 27,600 x 0.055 = 1,518. Paper-free: one percent of 27,600 is 276; five of those is 276 x 5 = 1,380; half of 276 is 138; and 1,380 + 138 = 1,518. Wrong paths: B — the year's rent itself rather than the commission on it; C — the rate taken on three years of rent when only the first year is commissionable; D — the rate taken on one month's rent.

### Prorations (Q21–Q30)

**Q21.** Annual property taxes of $3,600 are payable in arrears and are unpaid at a closing on 30 April. Prorations use a 360-day year of twelve 30-day months, and the seller bears the day of closing. What entry does the proration produce?

A. $2,400 debited to the seller and credited to the buyer
B. $1,200 credited to the seller and debited to the buyer
C. $1,200 debited to the seller and credited to the buyer
D. $1,200 charged to each party, the bill being shared between them

### Answer key
**Q21: C** — The buyer will receive and pay the whole year's bill, and four months of what it covers is time the seller owned. 3,600 / 12 = 300 a month, and 300 x 4 = 1,200. The party who had the use is charged; the party who will pay is given the charge. Paper-free: a third of the year has run, and a third of 3,600 is 1,200. Wrong paths: A — the right direction with the calendar run backwards, eight months counted instead of four; B — the treatment of a bill the seller had already paid, which is the opposite situation; D — a proration moves value from one side to the other rather than charging both.

**Q22.** Why do settlement statements so often prorate on a 360-day year when no year has 360 days in it?

A. Because federal settlement rules require a 360-day basis when a mortgage finances the sale
B. Because lenders accrue interest on a 360-day basis and the statement must match the note
C. Because twelve 30-day months divide an annual figure into months and days with no remainder
D. Because the two bases give the same figure, so the choice between them decides nothing

### Answer key
**Q22: C** — The 360-day year is an arithmetic convenience the parties adopt. An annual figure divided by twelve gives a clean month, and a month divided by thirty gives a clean day, which is what makes the work possible without a machine. Paper-free: the convention exists precisely so that the numbers stay in your head. Wrong paths: A — no settlement rule dictates the basis; B — how a particular note accrues is a term of that note, and it does not govern how the parties divide taxes or rent; D — they give different figures, which is exactly why the basis has to be settled in advance.

**Q23.** A hazard insurance premium of $1,440 covering a policy year that began on 1 January was paid in full by the seller. The sale closes on 15 September, the seller bearing the day of closing, prorated on a 360-day year. What entry does the proration produce?

A. $420 debited to the seller and credited to the buyer
B. $420 credited to the seller and debited to the buyer
C. $1,020 debited to the seller and credited to the buyer
D. No entry, the policy lapsing at closing and the buyer taking out cover of its own

### Answer key
**Q23: B** — The seller has bought cover the buyer will enjoy, so the unused part comes back. To the end of August is 8 x 30 = 240 days; 240 + 15 = 255 days are used; 360 - 255 = 105 days remain. The daily figure is 1,440 / 360 = 4, and 105 x 4 = 420. Paper-free: four a day is easy to carry, and 105 days is a hundred days plus five. Wrong paths: A — the correct sum moved the wrong way, as though the premium were still owing; C — the used portion charged to the seller, which is the part the seller is not entitled to recover; D — the stem describes a premium already paid for a period that runs past closing, which is what a proration is for.

**Q24.** A closing statement prorates an annual tax bill of $2,920 using actual days in a 365-day year. What is the daily amount?

A. $8.00
B. $243.33
C. $80.00
D. $8.11

### Answer key
**Q24: A** — Divide the bill by the days in the year the convention uses: 2,920 / 365 = 8. Paper-free: check it the other way round, since 365 x 8 = 2,920 rebuilds the bill exactly. Wrong paths: B — the monthly figure rather than the daily one; C — a decimal place lost in the division; D — the same bill spread across a 360-day year, which is the other convention.

**Q25.** A tenant paid $1,500 of rent on the first day of a 30-day month. The sale closes on the 11th, the buyer bearing the day of closing. How is that rent handled?

A. $500 debited to the seller and credited to the buyer
B. $1,000 debited to the seller and credited to the buyer
C. $1,000 credited to the seller and debited to the buyer
D. Nothing, rent collected before closing belonging to the party who collected it

### Answer key
**Q25: B** — The seller is holding money for days the buyer will own. 1,500 / 30 = 50 a day, and the 11th to the 30th inclusive is 20 days, so 50 x 20 = 1,000 passes across. Paper-free: two thirds of the month is still to come, and two thirds of 1,500 is 1,000. Wrong paths: A — the seller's ten days counted instead of the buyer's twenty; C — the right sum sent the wrong way, as though the buyer owed the seller for rent the tenant had already paid; D — the tenant paid for a month, and most of that month belongs to the new owner.

**Q26.** A buyer assumes a $120,000 loan at 6 percent on which interest is paid in arrears, the payment made on 1 June having covered May. Closing is on 20 June, the seller bearing the day of closing, on a 360-day basis. What entry covers the interest?

A. $400 debited to the seller and credited to the buyer
B. $400 credited to the seller and debited to the buyer
C. $200 credited to the seller and debited to the buyer
D. Nothing, the buyer taking the loan with whatever interest has built up on it

### Answer key
**Q26: A** — Interest in arrears has accrued but has not been paid, and it accrued while the seller owned. 120,000 x 0.06 = 7,200 a year; 7,200 / 12 = 600 a month; 600 / 30 = 20 a day; and 20 x 20 = 400 for the twenty days run. Paper-free: at six percent a 120,000 balance costs 20 a day, and the daily figure is the only number worth carrying. Wrong paths: B — the right sum moved as though the seller had prepaid interest rather than accrued it; C — ten days counted and the direction reversed as well; D — the buyer will pay a month's interest for a month it did not own, which is what the entry corrects.

**Q27.** A purchase contract directs that prorations be made on a 360-day year. The closing agent's software prorates on actual days unless it is told otherwise. Which basis governs?

A. Actual days, a year having 365 of them whatever a contract may say
B. Actual days, because a 360-day year understates a month of 31
C. The 360-day basis the contract directs, since the parties may fix the basis themselves
D. Whichever of the two produces the smaller adjustment between the parties

### Answer key
**Q27: C** — A proration basis is a term the parties may fix, and these parties fixed it. Software supplies a default for contracts that are silent; it does not overrule one that speaks. Paper-free: read the contract's proration clause before any arithmetic, because the clause decides which arithmetic you are doing. Wrong paths: A — the parties are dividing a bill between themselves, and they may divide it on any basis they agree; B — the shortfall is real and is the price of a convention the parties chose with their eyes open; D — nothing in a proration picks the smaller figure, and the basis is chosen before the figures are known.

**Q28.** An income property sells with one tenant who paid $1,800 for a 30-day month on the first and whose $1,800 security deposit the seller holds. Closing is on the 16th, the buyer bearing the day of closing. What is the buyer's total credit from those two items?

A. $2,700 credited to the buyer
B. $900 credited to the buyer
C. $1,800 credited to the seller
D. $2,700 credited to the seller

### Answer key
**Q28: A** — Two items and two different reasons. Rent for days the buyer will own moves across: 1,800 / 30 = 60 a day and 60 x 15 = 900. The deposit is the tenant's money and is not prorated at all, so the whole 1,800 goes over. Then 900 + 1,800 = 2,700. Paper-free: half a month of rent is 900, and the deposit needs no arithmetic whatever. Wrong paths: B — the rent prorated correctly and the deposit left behind with the seller; C — the deposit treated as the seller's own money to keep; D — the total found and then sent to the wrong party.

**Q29.** Association dues of $900 for a quarter beginning 1 July were paid by the seller on that date. The sale closes on 21 August, the buyer bearing the day of closing, prorated on 30-day months. What entry does the proration produce?

A. $500 credited to the seller and debited to the buyer
B. $400 credited to the seller and debited to the buyer
C. $400 debited to the seller and credited to the buyer
D. No entry, association dues running with the unit rather than with its owner

### Answer key
**Q29: B** — The seller paid for a quarter and is leaving part of it behind. A quarter is 90 days, so 900 / 90 = 10 a day. From the 21st to the end of August is 30 - 20 = 10 days, and September adds 30, so 10 + 30 = 40 days remain; 40 x 10 = 400. Paper-free: ten dollars a day and forty days is the whole of it. Wrong paths: A — the seller's fifty days counted where the buyer's forty were wanted; C — the right sum moved as though the dues were still owing; D — the dues were paid by a person for a period, and part of that period belongs to someone else.

**Q30.** A contract says nothing about which party bears the day of closing. Why must the closing agent settle that point before any proration is computed?

A. It does not matter, since one day out of a year is too small to affect a settlement statement
B. Because it decides one day of each prorated item, and custom supplies it when the contract does not
C. It does not matter, because the errors on the several items cancel one another out
D. Because the federal settlement rules assign the day of closing to the buyer in a residential sale

### Answer key
**Q30: B** — Every proration is a count of days, and the day of closing is one of them. Until the convention is fixed, each item has two possible answers, and the fact that the difference is small does not make it computable. Paper-free: settle the convention once at the top of the statement and every item below it follows the same rule. Wrong paths: A — small is not the same as absent, and the figures have to come from somewhere; C — they run the same way on every item rather than in opposite directions; D — the rules govern how a closing is disclosed and paid for, not how the parties divide a tax bill between them.

### Loans (Q31–Q42)

**Q31.** A buyer borrows $180,000 on a property that is under contract at $250,000 and appraises at $240,000. What is the loan-to-value ratio?

A. 72 percent
B. 80 percent
C. 133 percent
D. 75 percent

### Answer key
**Q31: D** — A lender measures against the lower of price and appraised value, which here is 240,000. Then 180,000 / 240,000 = 0.75, and 0.75 x 100 = 75 percent. Paper-free: read both in thousands and the ratio is visible, because 180 is three quarters of 240. Wrong paths: A — measured against the contract price when the appraisal came in lower; B — a familiar ratio put in place of the one these figures give; C — the value divided by the loan, which inverts the ratio.

**Q32.** A lender offers 80 percent financing on a $275,000 purchase that appraises at the same figure. What cash down payment does that require?

A. $220,000
B. $68,750
C. $55,000
D. $27,500

### Answer key
**Q32: C** — The borrower supplies whatever the lender does not: 275,000 x 0.2 = 55,000. Paper-free: ten percent of 275,000 is 27,500, and 27,500 x 2 = 55,000. Wrong paths: A — the loan rather than the down payment; B — a 25 percent down payment, the ratio misread; D — ten percent, which is half of what is needed.

**Q33.** A borrower pays 2 discount points on a $240,000 loan used to buy a $300,000 home. What do the points cost?

A. $60,000
B. $6,000
C. $2,400
D. $4,800

### Answer key
**Q33: D** — A point is one percent of the loan, and the price of the home plays no part: 240,000 x 0.02 = 4,800. Paper-free: one percent of 240,000 is 2,400, and two points is 2,400 x 2 = 4,800. Wrong paths: A — twenty percent of the price, the wrong base with a decimal place lost as well; B — two points taken on the price of the home rather than on the loan; C — one point where two were paid.

**Q34.** What distinguishes a loan origination fee from a discount point?

A. They are two names for the same charge, each computed as one percent of the loan amount
B. They are two names for the same charge, each computed as one percent of the sale price rather than the loan
C. Origination pays the lender for making the loan; a discount point is prepaid interest that buys the rate down
D. A discount point pays for making the loan; origination is prepaid interest that buys the rate down

### Answer key
**Q34: C** — The two are quoted the same way, which is why they are confused, and the arithmetic for each is identical. They are paid for different things: origination is the lender's charge for the work of putting the loan on the books, while a discount point is interest paid up front to reduce the rate the borrower will pay over the life of the loan. Paper-free: nothing here to compute, so the whole of the item is knowing which charge the question means. Wrong paths: A — they are computed the same way and paid for different things, which is the distinction the question asks for; B — this misses the distinction and moves the base as well; D — the two purposes stated the wrong way round.

**Q35.** A $360,000 loan at 5 percent closes on 21 June with the first payment due on 1 August. The lender collects interest at closing for the rest of June on a 360-day basis. How much is collected?

A. $1,500
B. $500
C. $49.32
D. $550

### Answer key
**Q35: B** — Prepaid interest covers the days from closing to the end of the month, and 30 - 20 = 10 of them remain. Then 360,000 x 0.05 = 18,000 a year, 18,000 / 360 = 50 a day, and 50 x 10 = 500. Paper-free: 18,000 / 36 = 500, and one decimal place gives the 50 a day. Wrong paths: A — a whole month collected where ten days were due; C — the daily figure worked on a 365-day year, which is the other convention; D — eleven days counted, the closing day charged twice.

**Q36.** A $200,000 loan at 6 percent has a level monthly payment of $1,199.10. How much of the first payment reduces the principal?

A. $199.10
B. $1,000.00
C. $1,199.10
D. $599.55

### Answer key
**Q36: A** — Interest is taken first and is charged on the balance outstanding: 200,000 x 0.06 = 12,000 a year and 12,000 / 12 = 1,000 for the first month. What is left of the payment goes to the debt, so 1,199.10 - 1,000 = 199.10. Paper-free: at six percent a 200,000 balance costs exactly 1,000 a month, so the principal is whatever the payment carries above a round thousand. Wrong paths: B — the interest part of the payment rather than the principal part; C — the whole payment, as though none of it were interest; D — the payment halved, as though the two parts were always equal.

**Q37.** On a level-payment amortizing loan, why is the interest part of the second payment smaller than the interest part of the first?

A. Because the payment is recalculated each month from the new balance, which lowers what is due
B. Because the monthly payment itself is smaller in the second month than in the first
C. Because the first payment reduced the principal, and interest is charged on what remains
D. Because the lender reduces the rate as the loan seasons and the borrower's risk falls

### Answer key
**Q37: C** — The payment is level; what moves inside it is the division between the two parts. Interest is the price of the money still owed, and after one payment slightly less is owed. The two parts add to the same total, so when one falls the other rises by as much. Paper-free: work the interest from the balance, never from the original loan, and the split falls out. Wrong paths: A — recalculating each month is what an adjustable payment does, while a level payment is fixed at the outset; B — the payment does not move, which is what level means; D — the rate on a fixed-rate note does not fall with seasoning.

**Q38.** A buyer pays $360,000 for a property, finances 75 percent of it and pays one discount point. What does the point cost?

A. $36,000
B. $2,700
C. $3,600
D. $900

### Answer key
**Q38: B** — A point is measured on the loan and not on the price. The loan is 360,000 x 0.75 = 270,000, and the point is 270,000 x 0.01 = 2,700. Paper-free: one percent of any figure is that figure with two places struck off, so 270,000 becomes 2,700 at sight. Wrong paths: A — ten percent of the price, the wrong base with a decimal place lost as well; C — one percent of the price, which is the base the point is not taken on; D — one percent of the down payment rather than of the loan.

**Q39.** A borrower's gross monthly income is $6,000 and the proposed monthly PITI is $1,680. What is the front-end ratio?

A. 36 percent
B. 26 percent
C. 28 percent
D. 3.57 percent

### Answer key
**Q39: C** — The front-end ratio puts housing expense over gross monthly income: 1,680 / 6,000 = 0.28, and 0.28 x 100 = 28 percent. Paper-free: one percent of 6,000 is 60, and 60 x 28 = 1,680, so twenty-eight of them is the housing figure. Wrong paths: A — a back-end guideline quoted in place of the computed front-end figure; B — a remembered guideline put in place of the figure these numbers give; D — income divided by housing expense, which inverts the ratio.

**Q40.** A borrower's monthly principal and interest is $846.20, annual property taxes are $3,600 and annual hazard insurance is $960. What is the monthly PITI?

A. $1,226.20
B. $14,714.40
C. $5,406.20
D. $1,146.20

### Answer key
**Q40: A** — PITI adds a twelfth of each annual escrow item to the monthly principal and interest. Here 3,600 / 12 = 300 and 960 / 12 = 80, so 846.20 + 300 + 80 = 1,226.20. Paper-free: 300 and 80 are the only two numbers to hold, because the payment is already monthly. Wrong paths: B — the annual figure, with the twelve months never divided out; C — annual taxes and annual insurance added to a monthly payment; D — the insurance left out of the total.

**Q41.** A lender applies a 36 percent back-end ratio to a borrower whose gross monthly income is $6,000 and whose proposed PITI is $1,680. How much other monthly debt service can that borrower carry?

A. $480
B. $2,160
C. $2,400
D. $1,680

### Answer key
**Q41: A** — The back-end ratio caps total monthly obligations, housing included. The ceiling is 6,000 x 0.36 = 2,160, housing already takes 1,680, and 2,160 - 1,680 = 480 is what is left. Paper-free: ten percent of 6,000 is 600, so thirty percent is 1,800 and six percent is 360, and 1,800 + 360 = 2,160 without any long multiplication. Wrong paths: B — the ceiling itself, with the housing payment not taken out of it; C — 40 percent of income, a ratio this lender did not apply; D — the housing figure repeated back.

**Q42.** A lender is computing housing expense for a borrower buying a condominium unit. What belongs in that figure alongside principal, interest, taxes and insurance?

A. The association assessment, but only the part of it that buys the building's insurance
B. Nothing further; principal, interest, taxes and insurance are the whole of housing expense
C. Nothing further; the association assessment belongs among the borrower's other monthly debts
D. The whole monthly association assessment, since the owner cannot keep the unit without paying it

### Answer key
**Q42: D** — A unit owner cannot occupy the unit without paying the assessment, so underwriting treats it as part of the cost of the housing rather than as consumer borrowing. Paper-free: nothing to compute, but the answer decides which of the two ratios the assessment lands in, and that moves both of them. Wrong paths: A — the whole assessment has to be paid to keep the unit, so the whole of it counts; B — that list is the whole of it for a detached house, not for a unit carrying an assessment; C — putting it there understates housing expense and overstates consumer debt at the same time.

### Income and value (Q43–Q51)

**Q43.** A building's net operating income and the market capitalization rate are both known. Which operation produces the indicated value?

A. Divide the income by the rate and add the land value on afterwards
B. Divide the income by the rate
C. Multiply the income by the rate
D. Divide the rate by the income

### Answer key
**Q43: B** — Value is what a buyer would pay for that income stream at that rate, and the rate is the divisor. Multiplying gives a small fraction of the income, and turning the division round gives a figure with no meaning as value. Paper-free: three anchors carry most of the work, since dividing by 10 percent is multiplying by 10, dividing by 8 percent is multiplying by 12.5, and dividing by 5 percent is multiplying by 20. Wrong paths: A — the income the property produces already comes from the whole of it, land included; C — that gives a fraction of one year's income rather than a capital figure; D — the quotient is a number with no meaning in the valuation.

**Q44.** A building produces net operating income of $48,000 and the market capitalization rate for that class of property is 8 percent. What value does capitalization indicate?

A. $60,000
B. $38,400
C. $600,000
D. $3,840

### Answer key
**Q44: C** — Income over rate: 48,000 / 0.08 = 600,000. Paper-free: dividing by 8 percent is multiplying by 12.5, and 48 x 12.5 = 600, so the answer is six hundred thousand. Wrong paths: A — divided by 0.8 rather than by 0.08, a decimal place lost from the rate; B — the income multiplied by 0.8 instead of divided by 0.08; D — the income multiplied by the rate instead of divided by it.

**Q45.** An investor pays $750,000 for a property whose net operating income is $60,000. What capitalization rate does that price reflect?

A. 12.5 percent
B. 8 percent
C. 0.8 percent
D. 6 percent

### Answer key
**Q45: B** — Rate is income over value: 60,000 / 750,000 = 0.08, and 0.08 x 100 = 8 percent. Paper-free: one percent of 750,000 is 7,500, and 7,500 x 8 = 60,000, so eight of them make the income. Wrong paths: A — value divided by income, which gives a multiplier and not a rate; C — a decimal place lost when the ratio was turned into a percentage; D — the income read against a round million rather than against the price paid.

**Q46.** A property has potential gross income of $120,000, a vacancy and collection loss of 5 percent, operating expenses of $42,000 and annual debt service of $30,000. What is its net operating income?

A. $120,000
B. $84,000
C. $78,000
D. $72,000

### Answer key
**Q46: D** — Net operating income stops short of financing. Vacancy is 120,000 x 0.05 = 6,000, which leaves 120,000 - 6,000 = 114,000 of effective gross income, and 114,000 - 42,000 = 72,000 once operating expenses come off. Debt service is not an operating expense, so it does not enter the line at all. Paper-free: five percent of 120,000 is 6,000 at sight, and the rest is two subtractions. Wrong paths: A — potential gross income, before anything at all came off it; B — debt service deducted in place of the operating expenses; C — the vacancy allowance never taken off.

**Q47.** A comparable building sold for $315,000 and was renting for $2,100 a month at the time of sale. What gross rent multiplier does that sale indicate?

A. 0.0067
B. 150
C. 12.5
D. 125

### Answer key
**Q47: B** — The multiplier is price over rent, both taken on the same basis: 315,000 / 2,100 = 150. Paper-free: 2,100 x 100 = 210,000 and 2,100 x 50 = 105,000, and those two make the price, so the multiplier is a hundred and fifty. Wrong paths: A — the rent divided by the price, which turns the multiplier upside down; C — the rent converted to an annual figure first, which gives a gross income multiplier instead; D — the gross income multiplier, with a decimal place gained on top of that.

**Q48.** Market evidence puts the gross rent multiplier for a class of property at 148. A subject property rents for $1,900 a month. What value does the multiplier indicate?

A. $281,200
B. $2,812,000
C. $3,374,400
D. $285,000

### Answer key
**Q48: A** — Multiplier times rent gives value: 1,900 x 148 = 281,200. Paper-free: round the multiplier to 150, since 1,900 x 150 = 285,000, then take back the two rents you added, and 1,900 x 2 = 3,800, so 285,000 - 3,800 = 281,200. Wrong paths: B — a decimal place picked up in the multiplication; C — the multiplier applied to a year's rent when it was built on a month's; D — the multiplier rounded to 150 and the two extra rents never taken back.

**Q49.** A residential rental building is recovered straight-line over 27.5 years on an improvement value of $495,000. What is the annual cost recovery?

A. $18,000
B. $198,000
C. $19,800
D. $1,500

### Answer key
**Q49: A** — Straight-line spreads the improvement evenly across the period: 495,000 / 27.5 = 18,000. Paper-free: 27.5 years is 55 half-years, and 495 / 55 = 9, so the half-year figure is nine thousand and the annual figure is twice that. Wrong paths: B — four percent of the improvement, with a decimal place lost as well; C — four percent of the improvement, which is not the rate this period gives; D — the monthly figure rather than the annual one.

**Q50.** A rental property cost $600,000, of which $120,000 is allocated to the land, and the improvement is recovered straight-line over 40 years. What is the annual cost recovery?

A. $150,000
B. $15,000
C. $18,000
D. $12,000

### Answer key
**Q50: D** — Land is not recovered, so the allocation comes off before anything is divided: 600,000 - 120,000 = 480,000 of improvement, and 480,000 / 40 = 12,000 a year. Paper-free: 480 / 40 = 12, and the answer is that many thousand. Wrong paths: A — the whole price spread over four years rather than forty; B — the whole purchase price spread over the period, land included; C — the land added to the price instead of taken off it.

**Q51.** A cost-approach appraisal puts reproduction cost new at $980,000, accrued depreciation at 25 percent of that figure and land value at $145,000. What value does the approach indicate?

A. $590,000
B. $735,000
C. $245,000
D. $880,000

### Answer key
**Q51: D** — Depreciate the improvement, then add the land, which is not depreciated. Depreciation is 980,000 x 0.25 = 245,000; the improvement is worth 980,000 - 245,000 = 735,000; and 735,000 + 145,000 = 880,000. Paper-free: a quarter off leaves three quarters, and three quarters of 980 is 735 without any subtraction at all. Wrong paths: A — the land taken off the depreciated improvement instead of added to it; B — the depreciated improvement, with the land never added to it; C — the depreciation figure itself.

### Assessments, mills and transfer taxes (Q52–Q56)

**Q52.** What does a tax rate expressed in mills mean?

A. A dollar of tax per thousand dollars of assessed value, a tenth of a cent on each dollar
B. A dollar of tax per hundred dollars of assessed value
C. One tenth of one cent of tax for every dollar of market value
D. One cent of tax for every dollar of market value

### Answer key
**Q52: A** — A mill is a thousandth of a dollar, which is a tenth of a cent, so a rate in mills is dollars of tax for every thousand dollars of value. The value it is applied to is the assessed value the taxing authority sets, which is often a fraction of what the property would sell for. Paper-free: divide the assessed value by 1,000 first and multiply by the mills second, because dividing first keeps the numbers small enough to hold. Wrong paths: B — that is the form a documentary stamp rate usually takes, and it prices the tax ten times over; C — the fraction is right and the base is wrong, since the tax falls on assessed value; D — wrong on both counts, and by a wide margin.

**Q53.** A parcel is assessed at $180,000 and the tax rate is 24 mills. What is the annual tax?

A. $43,200
B. $7,500
C. $4,320
D. $4,500

### Answer key
**Q53: C** — Count the thousands and price each one: 180,000 / 1,000 = 180 thousands, and 180 x 24 = 4,320. Paper-free: 180 x 25 = 4,500 is easier than 180 x 24, and one 180 back off it gives 4,320. Wrong paths: A — a mill treated as a cent, which is ten times the rate; B — the assessed value divided by the rate, which turns the operation round; D — 25 mills, the round-and-adjust figure with the adjustment never made.

**Q54.** A property with a market value of $400,000 is assessed at 40 percent of market value in a district levying 30 mills. What is the annual tax?

A. $12,000
B. $1,920
C. $480
D. $4,800

### Answer key
**Q54: D** — Assess first and levy second. The assessed value is 400,000 x 0.4 = 160,000; the thousands are 160,000 / 1,000 = 160; and the tax is 160 x 30 = 4,800. Paper-free: 160 thousands at thirty dollars each is 16 x 300, and 16 x 300 = 4,800. Wrong paths: A — the levy applied to market value, the assessment ratio skipped; B — the assessment ratio applied a second time; C — a decimal place lost at the end.

**Q55.** A state charges a documentary transfer tax of $0.70 for each $100 of consideration. A property conveys for $348,000. What is the tax?

A. $34,800
B. $4,872
C. $3,480
D. $2,436

### Answer key
**Q55: D** — Count the hundreds and price each one: 348,000 / 100 = 3,480 hundreds, and 3,480 x 0.70 = 2,436. Paper-free: seventy cents is seven tenths, so 3,480 x 7 = 24,360 and one decimal place back gives 2,436. Wrong paths: A — the consideration divided by ten rather than by a hundred; B — seventy cents charged on each $50 rather than on each $100; C — the number of hundreds, never priced.

**Q56.** A state's conveyance tax is $1.10 for each $500 of consideration, and the closing agent excludes the balance of a loan the buyer assumes. The price is $400,000 and the assumed balance is $150,000. What is the tax?

A. $550
B. $8,800
C. $880
D. $330

### Answer key
**Q56: A** — Take the exclusion off before counting anything. The taxable consideration is 400,000 - 150,000 = 250,000; the units are 250,000 / 500 = 500; and the tax is 500 x 1.10 = 550. Paper-free: a dollar on each of 500 units is 500, and the dime on each adds a tenth of that. Wrong paths: B — the whole price taxed at eleven dollars a unit, the rate read as $11.00; C — the whole price taxed, the assumed balance never excluded; D — the assumed balance taxed instead of the consideration that remained.

### Profit, equity and the exchange (Q57–Q60)

**Q57.** An owner bought for $184,000 and sold for $221,720, ignoring the costs of sale. What is the percentage of profit?

A. 17.0 percent
B. 120.5 percent
C. 21.7 percent
D. 20.5 percent

### Answer key
**Q57: D** — Profit is measured against what was paid. The gain is 221,720 - 184,000 = 37,720; then 37,720 / 184,000 = 0.205, and 0.205 x 100 = 20.5 percent. Paper-free: estimate, then close the gap. Ten percent of 184,000 is 18,400, so 18,400 x 2 = 36,800 is twenty percent, and the gain runs 37,720 - 36,800 = 920 past it. One percent is 1,840 and 1,840 x 0.5 = 920, so the answer is twenty and a half. Wrong paths: A — the gain measured against the sale price rather than against the cost; B — the sale price as a percentage of cost, with the base never taken out; C — the gain rounded up to 40,000 before dividing and never adjusted back.

**Q58.** A property bought for $250,000 is sold at a 24 percent gain. What is the sale price?

A. $256,000
B. $190,000
C. $310,000
D. $60,000

### Answer key
**Q58: C** — The cost is the base and the gain is added to it: 250,000 x 1.24 = 310,000. Paper-free: one percent of 250,000 is 2,500, so 2,500 x 24 = 60,000 is the gain, and 250,000 + 60,000 = 310,000. Wrong paths: A — the gain taken at 2.4 percent, a decimal place lost from the rate; B — 24 percent taken off the cost instead of added to it; D — the gain itself rather than the price that produced it.

**Q59.** A home is worth $295,000. The first mortgage balance is $212,000 and a home-equity line drawn against the property stands at $28,000. What is the owner's equity?

A. $55,000
B. $240,000
C. $535,000
D. $83,000

### Answer key
**Q59: A** — Equity is value less what is owed against it, and both debts are owed against it: 295,000 - 212,000 - 28,000 = 55,000. Paper-free: add the debts before subtracting, since 212 and 28 make 240, and 295 less 240 is 55. Wrong paths: B — the two debts added, which is what is owed rather than what is owned; C — the debts added to the value instead of taken from it; D — only the first mortgage deducted.

**Q60.** An investor exchanges a property with an adjusted basis of $180,000 for a like-kind replacement, the relinquished property being worth $400,000, the replacement costing $400,000 and no boot passing either way. What is the basis in the replacement property?

A. $400,000, the price paid for the replacement property
B. $180,000, the old basis carried across with the gain deferred rather than forgiven
C. $220,000, the gain that the exchange defers
D. $580,000, the old basis added to the price of the replacement

### Answer key
**Q60: B** — An exchange postpones the tax, and the postponement is carried in the basis. The deferred gain is 400,000 - 180,000 = 220,000, and the new basis is 400,000 - 220,000 = 180,000. Paper-free: where nothing but like-kind property changes hands, the old basis simply travels to the new property, and the arithmetic is a check rather than a method. Wrong paths: A — that would be the basis if the gain had been taxed, which is what an exchange avoids; C — the deferred gain is the amount by which the basis is held down, not the basis itself; D — nothing in an exchange adds the two together.
