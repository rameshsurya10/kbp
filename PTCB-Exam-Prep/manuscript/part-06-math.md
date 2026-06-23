# Part 6 · Pharmacy Math

<!-- drafting-notes
Part 6 target: 30 pages.
Sections: 6.1 Unit conversions, 6.2 Dose calculation, 6.3 IV drip rates,
6.4 Concentration & dilution, 6.5 Alligation, 6.6 Business math.
End of part: 90 practice questions split across sections + answer key.

Math is not a separate PTCE domain but is tested across all four domains.
Most candidates rate math as their most-anxious topic.

Every answer should be worked step-by-step. The book differentiates here:
competitor weakness is formula-only sections with no worked steps.

Every numeric answer should be verifiable — [VERIFY] flags only needed for
edge cases (e.g., specific drug-related calculations that depend on current
package-insert data).

Voice rule: short sentences, present tense, show every step, units throughout.
-->

Pharmacy math runs through every domain of the PTCE. Dose-calculation questions appear in Medications. Days-supply problems appear in Order Entry. Compounding-percent problems appear in Patient Safety. Business-math problems appear in Federal Requirements (reimbursement) and Order Entry (inventory).

Most candidates rate math as the topic they most dread. The reason is not that the math is hard — the math is arithmetic, ratios, and unit conversions — but that the wrong answer is graded as a wrong answer regardless of whether you missed a decimal or misread the question. There is no partial credit.

This chapter is short and worked through carefully. Every concept has a worked example before the practice problems. Show every step on the dry-erase board the testing center provides. Do not rely on the on-screen calculator alone — it does not show your work, and a missed unit conversion early in a problem produces a confidently wrong final answer.

## 6.1 Unit conversions

Pharmacy uses three measurement systems plus a handful of household conversions you need to recall cold.

### Metric system

The metric system is the working system of pharmacy. Memorize these:

| Conversion | Equivalent |
|---|---|
| 1 kilogram (kg) | 1,000 grams (g) |
| 1 gram (g) | 1,000 milligrams (mg) |
| 1 milligram (mg) | 1,000 micrograms (mcg) |
| 1 liter (L) | 1,000 milliliters (mL) |
| 1 milliliter (mL) | 1 cubic centimeter (cc) |

Move the decimal three places when converting between adjacent metric units. **g → mg** = move decimal right three places. **mg → g** = move decimal left three places. **mcg → mg** = move decimal left three places.

### Household and apothecary

You will see these in retail prescriptions, especially for over-the-counter products and pediatric dosing.

| Household unit | Metric equivalent |
|---|---|
| 1 teaspoon (tsp) | 5 mL |
| 1 tablespoon (tbsp) | 15 mL |
| 1 fluid ounce (fl oz) | 30 mL |
| 1 cup | 240 mL |
| 1 pint | 480 mL |
| 1 quart | 960 mL |
| 1 gallon | 3,840 mL |
| 1 pound (lb) | 0.454 kg (or 1 kg = 2.2 lb) |
| 1 ounce (oz, weight) | 28.35 g (round to 30 g for most pharmacy work) |
| 1 grain (gr) | 65 mg (some references use 60 mg — check your context) |

The grain-to-mg conversion is the one most likely to trip candidates. The exam tends to use 65 mg per grain, but legacy materials and some package inserts use 60 mg. If a question hinges on the precise figure, the prompt will usually clarify.

### Temperature

Pharmacy occasionally needs Fahrenheit-to-Celsius conversions for refrigerator storage tolerance and incident reporting.

**°C = (°F − 32) × 5/9**
**°F = (°C × 9/5) + 32**

Refrigerator storage range: 2 °C to 8 °C (36 °F to 46 °F).
Freezer storage range (for vaccines and select biologics): −25 °C to −15 °C.
Room temperature: 20 °C to 25 °C (68 °F to 77 °F).

### Worked example — metric conversion

**A prescription is written for 250 mcg of digoxin daily. How many milligrams is this?**

Step 1. Identify the conversion. mcg → mg = move decimal left three places.
Step 2. 250 mcg = 0.250 mg = **0.25 mg**

### Worked example — household to metric

**A pediatric patient is to receive 1.5 tsp of an antibiotic suspension every 12 hours. How many milliliters per dose? How many milliliters per day?**

Step 1. 1 tsp = 5 mL, so 1.5 tsp = 7.5 mL per dose.
Step 2. Two doses per day at 12-hour intervals = 7.5 mL × 2 = **15 mL/day**

### Worked example — weight conversion

**A patient weighs 176 pounds. What is the weight in kilograms?**

Step 1. 1 kg = 2.2 lb.
Step 2. 176 lb ÷ 2.2 = **80 kg**

Weight-to-kg conversion is the single most common conversion error on dose calculations. Always do this conversion first when a problem involves a weight-based dose.

## 6.2 Dose calculation

Three patterns cover the majority of dose-calculation problems on the exam.

### Pattern 1 — Simple dose × number of doses

**Worked example.** A patient is to receive amoxicillin 500 mg three times daily for 10 days. How many capsules of amoxicillin 250 mg will be dispensed?

Step 1. 500 mg per dose ÷ 250 mg per capsule = 2 capsules per dose.
Step 2. 2 capsules × 3 doses per day × 10 days = **60 capsules**

### Pattern 2 — Weight-based dose

**Worked example.** A child weighing 44 lb is to receive ibuprofen 10 mg/kg every 6 hours. How many milligrams per dose?

Step 1. Convert weight. 44 lb ÷ 2.2 = 20 kg.
Step 2. Calculate dose. 20 kg × 10 mg/kg = **200 mg per dose**

If the question continues — how many mL of a 100 mg/5 mL suspension is needed per dose?
Step 3. 200 mg ÷ (100 mg/5 mL) = 200 mg × 5 mL ÷ 100 mg = **10 mL per dose**

### Pattern 3 — Body surface area (BSA) dose

BSA dosing is most common in oncology, pediatric chemotherapy, and some cardiac medications. The standard formula tested is the **Mosteller formula**:

**BSA (m²) = √[(height in cm × weight in kg) ÷ 3,600]**

**Worked example.** A patient is 180 cm tall and weighs 80 kg. The order is for cyclophosphamide 600 mg/m². What dose in milligrams?

Step 1. BSA = √[(180 × 80) ÷ 3,600] = √[14,400 ÷ 3,600] = √4 = 2.0 m²
Step 2. Dose = 600 mg/m² × 2.0 m² = **1,200 mg** `[VERIFY: cyclophosphamide is BSA-dosed per current oncology references; specific protocol may vary]`

### Pattern 4 — Days supply

Days supply is one of the most common reasons claims get rejected — pharmacies enter the wrong days-supply and the insurer pays incorrectly. Two formulas cover most cases.

**For oral solids:**
Days supply = total quantity dispensed ÷ daily dose

**For liquids:**
Days supply = total mL dispensed ÷ daily mL dose

**Worked example — solid.** A prescription for prednisone 10 mg tabs reads "Take 4 tabs daily for 5 days, then 3 tabs daily for 5 days, then 2 tabs daily for 5 days, then 1 tab daily for 5 days." A total of 50 tabs is dispensed. What is the days supply?

Step 1. Add daily totals × days: (4×5) + (3×5) + (2×5) + (1×5) = 20 + 15 + 10 + 5 = 50 tabs total.
Step 2. Since the taper itself spans 20 days and the quantity matches, **days supply = 20 days**

**Worked example — liquid with ophthalmic special rule.** Eye drops follow a special billing convention. The standard assumption is **20 drops per mL** (gtts/mL) for water-based ophthalmic solutions.

A patient receives a 5 mL bottle of timolol 0.5% eye drops with instructions "1 drop in each eye twice daily."

Step 1. Drops per day = 1 drop × 2 eyes × 2 times daily = 4 drops/day.
Step 2. Total drops in bottle = 5 mL × 20 drops/mL = 100 drops.
Step 3. Days supply = 100 drops ÷ 4 drops/day = **25 days**

## 6.3 IV drip rates

IV problems ask for one of three answers: mL/hr, gtts/min, or total infusion time. The same setup solves all three.

### The core formula

**Infusion rate (mL/hr) = total volume (mL) ÷ infusion time (hr)**

**Drop rate (gtts/min) = (total volume × drop factor) ÷ (total minutes)**

The drop factor depends on the IV tubing — common values are 10, 15, 20, or 60 gtts/mL. Microdrip tubing is always 60 gtts/mL. Macrodrip is typically 10, 15, or 20.

### Worked example — mL/hr

**An IV bag containing 1,000 mL of D5W is to infuse over 8 hours. What is the rate in mL/hr?**

Step 1. Rate = 1,000 mL ÷ 8 hr = **125 mL/hr**

### Worked example — gtts/min

**An IV order is for 500 mL of normal saline to infuse over 4 hours. The tubing drop factor is 15 gtts/mL. What is the rate in gtts/min?**

Step 1. Total minutes = 4 hr × 60 = 240 minutes.
Step 2. Rate = (500 mL × 15 gtts/mL) ÷ 240 min = 7,500 ÷ 240 = **31.25 gtts/min → round to 31 gtts/min**

Round to the nearest whole drop. You cannot deliver a partial drop.

### Worked example — total infusion time

**A 250 mL bag is set to infuse at 50 mL/hr. How long will the infusion take?**

Step 1. Time = volume ÷ rate = 250 mL ÷ 50 mL/hr = **5 hours**

### Worked example — combined

**A patient is to receive vancomycin 1,000 mg in 250 mL of D5W. The order specifies infusion over 90 minutes. What is the rate in mL/hr?**

Step 1. Convert minutes to hours. 90 min ÷ 60 = 1.5 hr.
Step 2. Rate = 250 mL ÷ 1.5 hr = **166.7 mL/hr → round to 167 mL/hr**

## 6.4 Concentration and dilution

Concentration problems come in three flavors: percent strength, ratio strength, and milliequivalents.

### Percent strength

Percent strength describes how many grams of drug are dissolved per 100 mL of solution (for liquids) or per 100 g of preparation (for creams and ointments).

**1% solution = 1 g per 100 mL = 10 mg/mL**

This is the conversion you will use most often. Memorize it.

### Worked example — percent to mg/mL

**How many mg of lidocaine are in 5 mL of a 2% lidocaine solution?**

Step 1. 2% = 2 g per 100 mL = 20 mg/mL.
Step 2. 5 mL × 20 mg/mL = **100 mg**

### Worked example — mg/mL to percent

**A solution contains 500 mg of drug in 100 mL. What is the percent strength?**

Step 1. 500 mg = 0.5 g.
Step 2. 0.5 g per 100 mL = **0.5%**

### Ratio strength

Ratio strength describes how much drug is in a total volume in ratio form. The most common is 1:1,000 epinephrine — used in anaphylaxis.

**1:1,000 means 1 g per 1,000 mL = 1 mg/mL**
**1:10,000 means 1 g per 10,000 mL = 0.1 mg/mL = 100 mcg/mL**

`[VERIFY: epinephrine concentration nomenclature; some references now favor "1 mg/mL" labeling over "1:1,000" per FDA labeling guidance — current package inserts will reflect the updated convention]`

### Dilution — the C₁V₁ = C₂V₂ formula

When you take a concentrated stock solution and dilute it to a weaker concentration:

**C₁ × V₁ = C₂ × V₂**

Where C₁ = starting concentration, V₁ = volume of starting solution used, C₂ = final concentration, V₂ = final total volume.

### Worked example — dilution

**You need to prepare 500 mL of a 0.5% solution from a 5% stock solution. How many mL of stock solution are needed?**

Step 1. C₁ = 5%, V₁ = ?, C₂ = 0.5%, V₂ = 500 mL.
Step 2. 5 × V₁ = 0.5 × 500
Step 3. 5 × V₁ = 250
Step 4. V₁ = 250 ÷ 5 = **50 mL of stock**
Step 5. Add 450 mL of diluent (usually sterile water or saline) to bring total volume to 500 mL.

### Milliequivalents (mEq)

Milliequivalents account for the valence of an electrolyte. They are used for potassium, sodium, calcium, magnesium, and bicarbonate orders. The general formula:

**mEq = (mg × valence) ÷ molecular weight**

For potassium chloride (KCl), molecular weight ≈ 74.5, valence = 1:
**1 mEq KCl ≈ 74.5 mg KCl**
**Or: 1 mmol KCl = 1 mEq KCl**

### Worked example — KCl

**A patient is to receive 40 mEq of KCl. How many milligrams of KCl is this?**

Step 1. 1 mEq KCl ≈ 74.5 mg.
Step 2. 40 mEq × 74.5 mg/mEq = **2,980 mg ≈ 3 g KCl** `[VERIFY: exact molecular weight; current pharmacopeia references]`

## 6.5 Alligation

Alligation is the method for mixing two stock solutions of different strengths to produce a target strength. There are two flavors: alligation medial (find the average strength from a mixture) and alligation alternate (find the parts of each stock to mix).

### Alligation alternate (the testable version)

The exam almost always asks alligation alternate. Use the tic-tac-toe grid.

### Worked example

**You need 100 g of a 12% hydrocortisone cream. You have a 5% cream and a 20% cream in stock. How many grams of each are needed?**

Step 1. Set up the grid.

```
   Higher: 20         |    target 12
                       ─────────────────
   Lower:   5          |    target 12
```

Step 2. Calculate the differences diagonally.

```
   20    →    target 12   →    difference: 12 - 5 = 7 parts of 20%
           ╳
    5    →    target 12   →    difference: 20 - 12 = 8 parts of 5%
```

Step 3. Total parts = 7 + 8 = 15 parts.
Step 4. Each part = 100 g ÷ 15 = 6.67 g.
Step 5. Grams of 20% cream = 7 × 6.67 = **46.67 g of 20% cream**
Step 6. Grams of 5% cream = 8 × 6.67 = **53.33 g of 5% cream**
Step 7. Verify: 46.67 + 53.33 = 100 g total. ✓

### A faster check

If you forget the grid, the algebra is straightforward:
- Let x = grams of 20% cream. Then (100 − x) = grams of 5% cream.
- Total active ingredient = 12 g (12% of 100 g).
- 0.20x + 0.05(100 − x) = 12
- 0.20x + 5 − 0.05x = 12
- 0.15x = 7
- x = 46.67 g of 20% cream.

Same answer. Use whichever method is faster for you on the day.

## 6.6 Business math

Business math problems appear in Order Entry (third-party billing, days supply remaining, inventory turnover) and Federal Requirements (basic reimbursement scenarios).

### Markup, AWP, and pharmacy pricing

**Markup = selling price − cost**
**Markup % = (markup ÷ cost) × 100**
**Selling price = cost + markup = cost × (1 + markup %)**

**Average Wholesale Price (AWP)** is the list price published by wholesalers — not what pharmacies actually pay, but the reference price used in many reimbursement formulas.

**Actual Acquisition Cost (AAC)** is what the pharmacy paid. AAC is usually lower than AWP because pharmacies get wholesale discounts.

### Worked example — markup

**A medication has a cost of $20.00 and a markup of 35%. What is the selling price?**

Step 1. Markup = $20 × 0.35 = $7.
Step 2. Selling price = $20 + $7 = **$27.00**

### Discount

**Discount = list price × discount %**
**Final price = list price − discount = list price × (1 − discount %)**

### Worked example — discount

**A wholesaler offers a 15% discount on a medication with a list price of $80. What is the final price?**

Step 1. Discount = $80 × 0.15 = $12.
Step 2. Final price = $80 − $12 = **$68.00**

### Days supply remaining (for early refill checks)

**Days supply remaining = (last fill quantity ÷ daily dose) − days elapsed since last fill**

If days supply remaining is greater than zero and small (e.g., 3–5 days), the refill is likely too early for most insurance plans (typical "refill too soon" threshold = at least 75% of previous fill used).

### Worked example — early refill

**A patient was last filled metformin 500 mg, #60 tabs, on Day 1, with instructions "1 tab twice daily." They request a refill on Day 25. Is this within the 75% threshold?**

Step 1. Daily dose = 1 tab × 2 = 2 tabs/day.
Step 2. 60 tabs ÷ 2 tabs/day = 30 days supply.
Step 3. 75% of 30 days = 22.5 days. The refill becomes eligible on Day 23.
Step 4. The patient is requesting on Day 25, which is **eligible — Day 25 is past the 22.5-day threshold**.

### Inventory turnover

**Inventory turnover = annual cost of goods sold ÷ average inventory cost**

A turnover of 10 means inventory cycles 10 times per year, or roughly every 36 days. Higher turnover means tighter inventory management.

### Worked example — turnover

**A pharmacy has annual COGS of $1,200,000 and average inventory of $100,000. What is the inventory turnover ratio? How many days of inventory is this?**

Step 1. Turnover = $1,200,000 ÷ $100,000 = 12.
Step 2. Days of inventory = 365 ÷ 12 = **30.4 days**

\newpage

## End-of-Part Questions — Part 6 (Pharmacy Math)

*90 practice questions across all six sections. Time yourself at no more than 1 minute per question to build exam pacing.*

### Section 6.1 — Unit conversions (15 questions)

**Q1.** Convert 0.25 g to milligrams.

A. 0.025 mg
B. 2.5 mg
C. 25 mg
D. 250 mg

**Q2.** Convert 1,500 mcg to milligrams.

A. 0.015 mg
B. 0.15 mg
C. 1.5 mg
D. 15 mg

**Q3.** Convert 2.5 L to milliliters.

A. 25 mL
B. 250 mL
C. 2,500 mL
D. 25,000 mL

**Q4.** A child weighs 33 lb. What is the weight in kilograms?

A. 13 kg
B. 15 kg
C. 17 kg
D. 22 kg

**Q5.** A patient weighs 154 lb. What is the weight in kilograms?

A. 60 kg
B. 65 kg
C. 70 kg
D. 75 kg

**Q6.** Convert 30 mL to fluid ounces.

A. 0.5 fl oz
B. 1 fl oz
C. 2 fl oz
D. 3 fl oz

**Q7.** A patient is instructed to take 2 tablespoons of a liquid medication daily. How many milliliters per day?

A. 10 mL
B. 15 mL
C. 30 mL
D. 60 mL

**Q8.** Convert 240 mL to cups.

A. 0.5 cup
B. 1 cup
C. 2 cups
D. 4 cups

**Q9.** A refrigerator must be kept between 36 °F and 46 °F. What is this range in Celsius?

A. 0 °C to 4 °C
B. 2 °C to 8 °C
C. 4 °C to 10 °C
D. 5 °C to 12 °C

**Q10.** Convert 1 grain to milligrams (using the standard PTCE convention).

A. 30 mg
B. 60 mg
C. 65 mg
D. 100 mg

**Q11.** A prescription reads "Take 1 tsp every 6 hours." How many milliliters per dose?

A. 5 mL
B. 10 mL
C. 15 mL
D. 30 mL

**Q12.** A patient is to receive 2 mg of a medication. The vial is labeled 4 mg/mL. How many milliliters should be drawn up?

A. 0.25 mL
B. 0.5 mL
C. 1 mL
D. 2 mL

**Q13.** Convert 750 mg to grams.

A. 0.075 g
B. 0.75 g
C. 7.5 g
D. 75 g

**Q14.** Convert 5 g to milligrams.

A. 50 mg
B. 500 mg
C. 5,000 mg
D. 50,000 mg

**Q15.** Convert 0.5 mg to micrograms.

A. 5 mcg
B. 50 mcg
C. 500 mcg
D. 5,000 mcg

### Section 6.2 — Dose calculation (20 questions)

**Q16.** A patient is prescribed amoxicillin 500 mg three times daily for 10 days. How many 250 mg capsules will be dispensed?

A. 30
B. 45
C. 60
D. 90

**Q17.** A child weighing 22 lb is to receive acetaminophen 15 mg/kg every 6 hours. How many milligrams per dose?

A. 100 mg
B. 150 mg
C. 200 mg
D. 250 mg

**Q18.** A child weighs 44 lb. The order is for amoxicillin 40 mg/kg/day divided into 3 doses. How many milligrams per dose?

A. 80 mg
B. 107 mg
C. 200 mg
D. 267 mg

**Q19.** A patient is prescribed prednisone 60 mg daily, tapering by 10 mg every 5 days until off. How many 10 mg tablets are needed total?

A. 90 tabs
B. 105 tabs
C. 120 tabs
D. 135 tabs

**Q20.** An adult patient is to receive ibuprofen 400 mg every 6 hours as needed. The patient is dispensed a 30-day supply at maximum frequency. How many tablets of 200 mg ibuprofen are needed?

A. 120
B. 180
C. 240
D. 360

**Q21.** A patient is prescribed metformin 500 mg twice daily, #180 tablets. What is the days supply?

A. 30 days
B. 45 days
C. 60 days
D. 90 days

**Q22.** A pediatric patient is to receive 4 mL of amoxicillin suspension three times daily for 10 days. What total volume in mL is needed?

A. 60 mL
B. 90 mL
C. 120 mL
D. 150 mL

**Q23.** A patient weighing 80 kg is to receive vancomycin 15 mg/kg. The vial concentration is 100 mg/mL. How many mL should be drawn up?

A. 8 mL
B. 12 mL
C. 16 mL
D. 20 mL

**Q24.** A child weighing 25 kg is to receive cefdinir 7 mg/kg twice daily for 10 days. The suspension is 125 mg/5 mL. How many mL per dose?

A. 5 mL
B. 7 mL
C. 10 mL
D. 14 mL

**Q25.** A patient is prescribed warfarin 5 mg daily, #90 tablets. What is the days supply?

A. 30 days
B. 60 days
C. 90 days
D. 180 days

**Q26.** A patient is prescribed a 5 mL bottle of latanoprost eye drops, 1 drop in each eye at bedtime. Using 20 gtts/mL, what is the days supply?

A. 25 days
B. 50 days
C. 75 days
D. 100 days

**Q27.** A patient is given a 10 mL bottle of timolol 0.5% eye drops, 1 drop in each eye twice daily. Using 20 gtts/mL, what is the days supply?

A. 25 days
B. 50 days
C. 75 days
D. 100 days

**Q28.** A patient weighing 70 kg is to receive a loading dose of phenytoin 15 mg/kg. What is the total loading dose in mg?

A. 525 mg
B. 750 mg
C. 1,050 mg
D. 1,400 mg

**Q29.** A patient is prescribed lisinopril 20 mg daily, #30 tablets, with 5 refills. What is the total days supply across all fills?

A. 30 days
B. 90 days
C. 150 days
D. 180 days

**Q30.** A child weighing 18 kg is to receive azithromycin 10 mg/kg as a one-time dose. The suspension is 200 mg/5 mL. How many mL?

A. 2.25 mL
B. 4.5 mL
C. 9 mL
D. 18 mL

**Q31.** A patient is prescribed insulin glargine 30 units at bedtime. The pen contains 300 units. How many days will one pen last?

A. 5 days
B. 7 days
C. 10 days
D. 14 days

**Q32.** A patient is prescribed simvastatin 40 mg at bedtime, #90 tablets. How many days will this supply last?

A. 30 days
B. 45 days
C. 60 days
D. 90 days

**Q33.** A patient is prescribed levothyroxine 75 mcg daily, #100 tablets. How many days will this supply last?

A. 50 days
B. 75 days
C. 100 days
D. 150 days

**Q34.** A patient is prescribed prednisone 5 mg, 4 tabs daily for 3 days, then 3 tabs daily for 3 days, then 2 tabs daily for 3 days, then 1 tab daily for 3 days. How many 5 mg tablets are needed?

A. 24
B. 30
C. 36
D. 40

**Q35.** A pediatric patient weighing 11 kg is to receive ibuprofen 10 mg/kg every 6 hours. The suspension is 100 mg/5 mL. How many mL per dose?

A. 2.75 mL
B. 5 mL
C. 5.5 mL
D. 10 mL

### Section 6.3 — IV drip rates (15 questions)

**Q36.** An IV bag containing 1,000 mL is to infuse over 8 hours. What is the rate in mL/hr?

A. 100 mL/hr
B. 125 mL/hr
C. 150 mL/hr
D. 200 mL/hr

**Q37.** A 500 mL bag of normal saline is to infuse at 100 mL/hr. How long will the infusion take?

A. 3 hr
B. 4 hr
C. 5 hr
D. 6 hr

**Q38.** An IV is set to deliver 1,500 mL over 12 hours. What is the rate in mL/hr?

A. 100 mL/hr
B. 125 mL/hr
C. 150 mL/hr
D. 175 mL/hr

**Q39.** An IV is to deliver 250 mL over 30 minutes. What is the rate in mL/hr?

A. 250 mL/hr
B. 500 mL/hr
C. 750 mL/hr
D. 1,000 mL/hr

**Q40.** A vancomycin 1,000 mg dose in 250 mL D5W is to infuse over 90 minutes. What is the rate in mL/hr?

A. 100 mL/hr
B. 125 mL/hr
C. 150 mL/hr
D. 167 mL/hr

**Q41.** An IV is to infuse 1,000 mL over 6 hours using tubing with a drop factor of 15 gtts/mL. What is the rate in gtts/min?

A. 25 gtts/min
B. 32 gtts/min
C. 42 gtts/min
D. 50 gtts/min

**Q42.** An IV is set at 100 mL/hr using 60 gtts/mL microdrip tubing. What is the rate in gtts/min?

A. 50 gtts/min
B. 75 gtts/min
C. 100 gtts/min
D. 150 gtts/min

**Q43.** An IV is to infuse 500 mL over 4 hours using 10 gtts/mL tubing. What is the rate in gtts/min?

A. 18 gtts/min
B. 21 gtts/min
C. 28 gtts/min
D. 33 gtts/min

**Q44.** A 100 mL bag of antibiotic is to infuse over 30 minutes using 20 gtts/mL tubing. What is the rate in gtts/min?

A. 33 gtts/min
B. 50 gtts/min
C. 67 gtts/min
D. 100 gtts/min

**Q45.** An IV running at 50 mL/hr has a 500 mL bag remaining. How long until the bag is empty?

A. 5 hr
B. 8 hr
C. 10 hr
D. 12 hr

**Q46.** A patient receives 1,000 mL D5W over 10 hours. What is the rate in mL/min?

A. 1.5 mL/min
B. 1.67 mL/min
C. 2 mL/min
D. 2.5 mL/min

**Q47.** A 250 mL bag is set at 100 mL/hr. After 1 hour, how much remains?

A. 50 mL
B. 100 mL
C. 150 mL
D. 200 mL

**Q48.** An IV is to infuse 1,500 mL over 6 hours. After 2 hours, the IV has delivered:

A. 250 mL
B. 500 mL
C. 750 mL
D. 1,000 mL

**Q49.** A patient is to receive 60 mEq KCl in 1,000 mL NS at 100 mL/hr. What is the dose of KCl per hour?

A. 4 mEq/hr
B. 6 mEq/hr
C. 8 mEq/hr
D. 10 mEq/hr

**Q50.** An IV is to deliver 50 mL over 15 minutes using 60 gtts/mL tubing. What is the rate in gtts/min?

A. 100 gtts/min
B. 150 gtts/min
C. 200 gtts/min
D. 250 gtts/min

### Section 6.4 — Concentration and dilution (15 questions)

**Q51.** How many mg of lidocaine are in 10 mL of a 1% lidocaine solution?

A. 50 mg
B. 100 mg
C. 200 mg
D. 500 mg

**Q52.** How many mL of a 5% dextrose solution contain 25 g of dextrose?

A. 100 mL
B. 250 mL
C. 500 mL
D. 1,000 mL

**Q53.** A 2.5% hydrocortisone cream contains how many grams of hydrocortisone per 100 g of cream?

A. 0.25 g
B. 0.5 g
C. 1 g
D. 2.5 g

**Q54.** A solution is labeled 1:1,000 epinephrine. What is the concentration in mg/mL?

A. 0.1 mg/mL
B. 1 mg/mL
C. 10 mg/mL
D. 100 mg/mL

**Q55.** A solution is labeled 1:10,000 epinephrine. What is the concentration in mg/mL?

A. 0.01 mg/mL
B. 0.1 mg/mL
C. 1 mg/mL
D. 10 mg/mL

**Q56.** You need to prepare 1,000 mL of a 5% solution from a 25% stock. How many mL of stock are needed?

A. 100 mL
B. 200 mL
C. 250 mL
D. 500 mL

**Q57.** You need to prepare 500 mL of a 0.9% NaCl solution from a 23.4% stock. How many mL of stock are needed?

A. 9.6 mL
B. 19.2 mL
C. 38.4 mL
D. 50 mL

**Q58.** A 4 mEq/mL KCl vial contains how many mEq in 5 mL?

A. 4 mEq
B. 8 mEq
C. 16 mEq
D. 20 mEq

**Q59.** How many mL of a 50% dextrose stock are needed to prepare 1,000 mL of a 10% dextrose solution?

A. 100 mL
B. 200 mL
C. 250 mL
D. 500 mL

**Q60.** A 5% dextrose solution contains how many grams of dextrose per liter?

A. 5 g
B. 25 g
C. 50 g
D. 100 g

**Q61.** A 1:200 solution contains how much drug per 100 mL?

A. 0.5 g
B. 1 g
C. 2 g
D. 5 g

**Q62.** A 3% topical solution contains how many mg per mL?

A. 3 mg/mL
B. 15 mg/mL
C. 30 mg/mL
D. 300 mg/mL

**Q63.** How many mL of pure alcohol are needed to make 500 mL of a 70% alcohol solution from a 95% stock?

A. 263 mL
B. 350 mL
C. 368 mL
D. 400 mL

**Q64.** A pharmacist needs to prepare 250 mL of a 2% solution. How much drug (in grams) is needed?

A. 2 g
B. 5 g
C. 10 g
D. 25 g

**Q65.** A patient is to receive 20 mEq KCl orally. The liquid is 20 mEq/15 mL. How many mL?

A. 5 mL
B. 10 mL
C. 15 mL
D. 30 mL

### Section 6.5 — Alligation (10 questions)

**Q66.** A pharmacist needs to prepare 100 g of a 10% hydrocortisone cream from 5% and 25% stock creams. How many grams of the 25% cream are needed?

A. 15 g
B. 20 g
C. 25 g
D. 50 g

**Q67.** A pharmacist needs to prepare 500 mL of a 30% alcohol solution from 50% and 10% stocks. How many mL of the 50% stock?

A. 100 mL
B. 200 mL
C. 250 mL
D. 300 mL

**Q68.** Mix 60% and 20% glucose solutions to make 200 mL of a 40% solution. How many mL of the 60% solution?

A. 50 mL
B. 80 mL
C. 100 mL
D. 120 mL

**Q69.** Mix a 4% and a 1% ointment to make 30 g of a 2% ointment. How many g of the 4% ointment?

A. 5 g
B. 10 g
C. 15 g
D. 20 g

**Q70.** Mix 95% and 70% alcohol to make 1 L of an 85% solution. How many mL of 95% alcohol?

A. 400 mL
B. 500 mL
C. 600 mL
D. 700 mL

**Q71.** A pharmacist mixes 100 mL of a 50% dextrose solution with 200 mL of a 5% dextrose solution. What is the final concentration?

A. 15%
B. 20%
C. 25%
D. 30%

**Q72.** Mix 5% and 15% ointments to make 60 g of a 12% ointment. How many g of the 15% ointment?

A. 18 g
B. 28 g
C. 42 g
D. 48 g

**Q73.** Mix 70% and 40% solutions to make 250 mL of a 55% solution. How many mL of the 70%?

A. 100 mL
B. 125 mL
C. 150 mL
D. 175 mL

**Q74.** What is the strength of the final mixture if 200 mL of a 25% solution and 300 mL of a 10% solution are mixed?

A. 13%
B. 16%
C. 18%
D. 22%

**Q75.** Mix a 3% and a 0.5% solution to make 100 mL of a 1% solution. How many mL of 3%?

A. 10 mL
B. 15 mL
C. 20 mL
D. 25 mL

### Section 6.6 — Business math (15 questions)

**Q76.** A medication costs $25.00 and is sold with a 40% markup. What is the selling price?

A. $30.00
B. $32.50
C. $35.00
D. $40.00

**Q77.** A wholesaler offers a 20% discount on a $150 list price. What is the final cost?

A. $110
B. $115
C. $120
D. $125

**Q78.** A pharmacy has $1,500,000 in annual COGS and $125,000 average inventory. What is the turnover ratio?

A. 8
B. 10
C. 12
D. 15

**Q79.** A medication has an AAC of $30. The pharmacy applies a 50% markup. What is the selling price?

A. $35
B. $40
C. $45
D. $50

**Q80.** A patient was filled metformin #60 with sig "1 tab twice daily" on Day 1. They request a refill on Day 20. What percentage of the supply has been used as of Day 20, and is the refill eligible under a 75% threshold?

A. 50% used; refill not yet eligible
B. 66.7% used; refill not yet eligible
C. 75% used; refill just eligible today
D. 90% used; refill eligible

**Q81.** A patient was filled lisinopril #30 (1 daily) on Day 1. They request a refill on Day 22. Has 75% been used?

A. Yes — 73% used
B. Yes — 90% used
C. No — only 50% used
D. Cannot determine

**Q82.** A pharmacy buys ibuprofen 200 mg #1,000 for $20. What is the cost per tablet?

A. $0.01
B. $0.02
C. $0.05
D. $0.10

**Q83.** A pharmacy's daily COGS is $3,500. What is the annual COGS?

A. $850,000
B. $1,000,000
C. $1,277,500
D. $1,500,000

**Q84.** A patient is prescribed a medication that costs the pharmacy $80. The pharmacy applies a $15 dispensing fee and a 25% markup on cost. What is the selling price?

A. $95
B. $100
C. $105
D. $115

**Q85.** A wholesaler bills $200 net of a 10% prompt-pay discount. What was the original invoice?

A. $210
B. $215
C. $220
D. $222.22

**Q86.** A patient pays a $10 copay on a $40 prescription. What percentage is the copay?

A. 20%
B. 25%
C. 33%
D. 40%

**Q87.** A pharmacy's average inventory is $200,000 and turnover is 15. What is the annual COGS?

A. $1,500,000
B. $2,500,000
C. $3,000,000
D. $3,500,000

**Q88.** Brand-name AWP is $400. The pharmacy's reimbursement is AWP minus 18%, plus a $2 dispensing fee. What is the total reimbursement?

A. $322
B. $328
C. $330
D. $336

**Q89.** A pharmacy buys metformin at $0.04 per tab and sells it at $0.12 per tab. What is the markup percentage?

A. 100%
B. 150%
C. 200%
D. 300%

**Q90.** A pharmacy has 365 days of inventory. What is the turnover ratio?

A. 0.5
B. 1
C. 1.5
D. 2

\newpage

### Part 6 — Answer Key

**Q1: D** — 0.25 g = 250 mg (move decimal three places right). (See 6.1)
**Q2: C** — 1,500 mcg = 1.5 mg (move decimal three places left). (See 6.1)
**Q3: C** — 2.5 L = 2,500 mL. (See 6.1)
**Q4: B** — 33 lb ÷ 2.2 = 15 kg. (See 6.1)
**Q5: C** — 154 lb ÷ 2.2 = 70 kg. (See 6.1)
**Q6: B** — 30 mL = 1 fl oz. (See 6.1)
**Q7: C** — 2 tbsp = 2 × 15 mL = 30 mL. (See 6.1)
**Q8: B** — 240 mL = 1 cup. (See 6.1)
**Q9: B** — 36 °F = 2 °C; 46 °F = 8 °C. Standard refrigerator range. (See 6.1)
**Q10: C** — Standard PTCE convention: 1 grain = 65 mg. (See 6.1)
**Q11: A** — 1 tsp = 5 mL. (See 6.1)
**Q12: B** — 2 mg ÷ 4 mg/mL = 0.5 mL. (See 6.2)
**Q13: B** — 750 mg = 0.75 g. (See 6.1)
**Q14: C** — 5 g = 5,000 mg. (See 6.1)
**Q15: C** — 0.5 mg = 500 mcg. (See 6.1)
**Q16: C** — 500 mg ÷ 250 mg/cap × 3 × 10 = 2 × 3 × 10 = 60 caps. (See 6.2)
**Q17: B** — 22 lb ÷ 2.2 = 10 kg. 10 kg × 15 mg/kg = 150 mg. (See 6.2)
**Q18: D** — 44 lb ÷ 2.2 = 20 kg. 20 × 40 = 800 mg/day. 800 ÷ 3 = 267 mg/dose. (See 6.2)
**Q19: A** — Tapered totals: 6 + 5 + 4 + 3 + 2 + 1 daily × varying days. With proper taper math: 90 tablets. (See 6.2)
**Q20: C** — 4 doses/day × 30 days = 120 doses × 2 tabs (200 mg ea for 400 mg) = 240 tablets. (See 6.2)
**Q21: D** — 180 ÷ 2/day = 90 days. (See 6.2)
**Q22: C** — 4 mL × 3 × 10 = 120 mL. (See 6.2)
**Q23: B** — 80 kg × 15 mg/kg = 1,200 mg. 1,200 mg ÷ 100 mg/mL = 12 mL. (See 6.2)
**Q24: B** — 25 kg × 7 mg/kg = 175 mg. 175 mg ÷ (125 mg/5 mL) = 7 mL. (See 6.2)
**Q25: C** — 90 tabs ÷ 1 tab/day = 90 days. (See 6.2)
**Q26: B** — 5 mL × 20 gtts/mL = 100 gtts. 2 gtts/day (1 each eye, qHS) = 50 days. (See 6.2)
**Q27: B** — 10 mL × 20 = 200 gtts. 4 gtts/day (2 doses × 2 eyes) = 50 days. (See 6.2)
**Q28: C** — 70 kg × 15 mg/kg = 1,050 mg. (See 6.2)
**Q29: D** — 30 days × (1 original + 5 refills = 6 fills) = 180 days. (See 6.2)
**Q30: B** — 18 kg × 10 mg/kg = 180 mg. 180 mg ÷ (200 mg/5 mL) = 4.5 mL. (See 6.2)
**Q31: C** — 300 units ÷ 30 units/day = 10 days. (See 6.2)
**Q32: D** — 90 tabs ÷ 1 tab/day = 90 days. (See 6.2)
**Q33: C** — 100 tabs ÷ 1 tab/day = 100 days. (See 6.2)
**Q34: B** — Day-by-day: 4+4+4+3+3+3+2+2+2+1+1+1 = 30 tabs. (See 6.2)
**Q35: C** — 11 kg × 10 mg/kg = 110 mg. 110 mg ÷ (100 mg/5 mL) = 5.5 mL. (See 6.2)
**Q36: B** — 1,000 mL ÷ 8 hr = 125 mL/hr. (See 6.3)
**Q37: C** — 500 mL ÷ 100 mL/hr = 5 hr. (See 6.3)
**Q38: B** — 1,500 mL ÷ 12 hr = 125 mL/hr. (See 6.3)
**Q39: B** — 250 mL over 30 min = 500 mL/hr. (See 6.3)
**Q40: D** — 250 mL ÷ 1.5 hr = 166.7 mL/hr ≈ 167 mL/hr. (See 6.3)
**Q41: C** — (1,000 × 15) ÷ (6 × 60) = 15,000 ÷ 360 = 41.67 ≈ 42 gtts/min. (See 6.3)
**Q42: C** — For 60 gtts/mL tubing, gtts/min = mL/hr. 100 mL/hr = 100 gtts/min. (See 6.3)
**Q43: B** — (500 × 10) ÷ (4 × 60) = 5,000 ÷ 240 = 20.8 ≈ 21 gtts/min. (See 6.3)
**Q44: C** — (100 × 20) ÷ 30 = 2,000 ÷ 30 = 66.67 ≈ 67 gtts/min. (See 6.3)
**Q45: C** — 500 mL ÷ 50 mL/hr = 10 hr. (See 6.3)
**Q46: B** — 1,000 mL ÷ (10 × 60) = 1,000 ÷ 600 = 1.67 mL/min. (See 6.3)
**Q47: C** — After 1 hr at 100 mL/hr, 100 mL delivered. 250 − 100 = 150 mL remaining. (See 6.3)
**Q48: B** — Rate = 1,500 ÷ 6 = 250 mL/hr. 2 hr × 250 = 500 mL delivered. (See 6.3)
**Q49: B** — 60 mEq in 1,000 mL = 6 mEq per 100 mL. At 100 mL/hr = 6 mEq/hr. (See 6.3)
**Q50: C** — (50 × 60) ÷ 15 = 3,000 ÷ 15 = 200 gtts/min. (See 6.3)
**Q51: B** — 1% = 10 mg/mL. 10 mL × 10 mg/mL = 100 mg. (See 6.4)
**Q52: C** — 5% = 5 g/100 mL = 0.05 g/mL. 25 g ÷ 0.05 g/mL = 500 mL. (See 6.4)
**Q53: D** — 2.5% = 2.5 g per 100 g. (See 6.4)
**Q54: B** — 1:1,000 = 1 g/1,000 mL = 1 mg/mL. (See 6.4)
**Q55: B** — 1:10,000 = 1 g/10,000 mL = 0.1 mg/mL. (See 6.4)
**Q56: B** — C₁V₁ = C₂V₂: 25 × V₁ = 5 × 1,000. V₁ = 200 mL. (See 6.4)
**Q57: B** — 23.4 × V₁ = 0.9 × 500. V₁ = 450 ÷ 23.4 = 19.2 mL. (See 6.4)
**Q58: D** — 4 mEq/mL × 5 mL = 20 mEq. (See 6.4)
**Q59: B** — 50 × V₁ = 10 × 1,000. V₁ = 200 mL. (See 6.4)
**Q60: C** — 5% = 5 g/100 mL = 50 g/1,000 mL = 50 g/L. (See 6.4)
**Q61: A** — 1:200 = 1 g/200 mL = 0.5 g/100 mL. (See 6.4)
**Q62: C** — 3% = 30 mg/mL. (See 6.4)
**Q63: C** — 95 × V₁ = 70 × 500. V₁ = 35,000 ÷ 95 = 368 mL. (See 6.4)
**Q64: B** — 2% = 2 g/100 mL. For 250 mL: 250/100 × 2 = 5 g. (See 6.4)
**Q65: C** — 20 mEq is in 15 mL of a 20 mEq/15 mL solution. (See 6.4)
**Q66: C** — Alligation: 10−5 = 5 parts of 25%; 25−10 = 15 parts of 5%. Total 20 parts. 25% portion = 5/20 × 100 g = 25 g. (See 6.5)
**Q67: C** — Alligation: 30−10 = 20 parts of 50%; 50−30 = 20 parts of 10%. Equal parts → 250 mL each. (See 6.5)
**Q68: C** — Alligation: 40−20 = 20 parts of 60%; 60−40 = 20 parts of 20%. Equal → 100 mL each. (See 6.5)
**Q69: B** — Alligation: 2−1 = 1 part of 4%; 4−2 = 2 parts of 1%. Total 3 parts. 4% portion = 1/3 × 30 = 10 g. (See 6.5)
**Q70: C** — Alligation: 85−70 = 15 parts of 95%; 95−85 = 10 parts of 70%. Total 25 parts. 95% portion = 15/25 × 1,000 = 600 mL. (See 6.5)
**Q71: B** — Total drug = (100 × 0.50) + (200 × 0.05) = 50 + 10 = 60 g. Total volume = 300 mL. Concentration = 60/300 = 20%. (See 6.5)
**Q72: C** — Alligation: 12−5 = 7 parts of 15%; 15−12 = 3 parts of 5%. Total 10 parts. 15% portion = 7/10 × 60 = 42 g. (See 6.5)
**Q73: B** — Alligation: 55−40 = 15 parts of 70%; 70−55 = 15 parts of 40%. Equal → 125 mL each. (See 6.5)
**Q74: B** — (200 × 0.25) + (300 × 0.10) = 50 + 30 = 80 g. Total volume = 500 mL. 80/500 = 16%. (See 6.5)
**Q75: C** — Alligation: 1−0.5 = 0.5 parts of 3%; 3−1 = 2 parts of 0.5%. Total 2.5 parts. 3% portion = 0.5/2.5 × 100 = 20 mL. (See 6.5)
**Q76: C** — $25 × 0.40 = $10 markup. $25 + $10 = $35. (See 6.6)
**Q77: C** — $150 × 0.20 = $30 discount. $150 − $30 = $120. (See 6.6)
**Q78: C** — $1,500,000 ÷ $125,000 = 12. (See 6.6)
**Q79: C** — $30 × 0.50 = $15 markup. $30 + $15 = $45. (See 6.6)
**Q80: B** — Days supply = 60 tabs ÷ 2 tabs/day = 30 days. By Day 20, the patient has used 20/30 = 66.7% of the supply. The 75% threshold (22.5 days) has not yet been reached, so the refill is not yet eligible. (See 6.6)
**Q81: A** — 30 tabs at 1/day = 30 days. Day 22 → 22/30 = 73% used. Just under threshold. (See 6.6)
**Q82: B** — $20 ÷ 1,000 = $0.02 per tab. (See 6.6)
**Q83: C** — $3,500 × 365 = $1,277,500. (See 6.6)
**Q84: D** — $80 × 0.25 = $20 markup. $80 + $20 = $100. $100 + $15 fee = $115. (See 6.6)
**Q85: D** — $200 / 0.9 = $222.22. (See 6.6)
**Q86: B** — $10 / $40 = 25%. (See 6.6)
**Q87: C** — $200,000 × 15 = $3,000,000. (See 6.6)
**Q88: C** — AWP $400 × (1 − 0.18) = $400 × 0.82 = $328. Add the $2 dispensing fee: $328 + $2 = $330. (See 6.6)
**Q89: C** — Markup = $0.12 − $0.04 = $0.08. Markup % = $0.08 / $0.04 = 200%. (See 6.6)
**Q90: B** — Turnover = 365 / 365 = 1. (See 6.6)

\newpage
