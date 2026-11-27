# Chapter 8: Depreciation, Section 179, Amortization and Capitalization

<!-- drafting-notes: Domain d2; 42 items, all 2.5, PLAN.md sections 3-4. Drafted 2026-11-24 per WRITER-BRIEF.md. 2026 figures: section 179 limit $2,560,000, phase-out threshold $4,090,000 and SUV cap $32,000 (rp_2025_32 section 4.24); 100% bonus for property acquired after January 19, 2025 (usc26_168 (k)(1); pl119_21 section 70301(c)); section 174A (pl119_21 section 70302). MACRS methods, periods and conventions come from usc26_168; table percentages (Tables A-1, A-2, A-5, A-7a, A-8) from p946 (2025), which are statutory computations unchanged by P.L. 119-21, and each one used here was re-derived from the section 168(b)-(d) method. GAPs NOT keyed: the 2026 section 280F passenger-automobile caps and the de minimis safe harbor dollar amounts (taught as "check the current guidance"). Newly cached tier-1 sources: usc26_197, usc26_611, usc26_613, usc26_613a, cfr26_1_263_a_1, cfr26_1_263_a_3, cfr26_1_162_3 (tools/refcache/_pending/08-depreciation-capitalization.json). Figure F4 (cost-recovery order) was drawn by figures/build_svgs.py and placed in ch08-bonus on 2026-11-24. -->

When a business buys something that will help it earn income for several years, it usually cannot deduct the whole cost at once. It **capitalizes** the cost and recovers it over time through depreciation, amortization or depletion. Or, if the law allows, it writes the cost off at once with section 179 or bonus depreciation. This chapter teaches the recovery system (MACRS), the two fast-write-off tools and the order in which they apply, the special rules for cars and other listed property, amortization of start-up costs and intangibles, depletion, how to fix depreciation mistakes, recapture, and where the line falls between a deductible repair and a capitalized improvement. Everything states tax year 2026 law as the exam tests it; treat the examples as practice, not advice for a real client, and confirm each rule in the current instructions.

## What can be depreciated, and from when (2.5) {#ch08-depreciation-basics}

Depreciation is a reasonable allowance for the exhaustion and wear of property used in a trade or business or held to produce income [VERIFY: usc26_167 ((a))]. To be depreciable, property must be owned by the taxpayer, used in business or for the production of income, and have a determinable useful life of more than one year [VERIFY: p946 (What property can be depreciated)].

What cannot be depreciated: **land** (it does not wear out), **inventory** (it is recovered through cost of goods sold), an asset bought and gotten rid of within a single year, and personal-use property.

**When it starts.** Depreciation begins when property is **placed in service**: ready and available for its specific use, whether or not it is actually used yet. It ends when the cost is fully recovered or the property is retired.

**Basis for depreciation.** The starting point is cost: the purchase price plus sales tax, freight and delivery, and installation and testing. A service contract or extended warranty bought with the equipment is not part of its basis; it is a separate prepaid expense. For mixed-use property, only the business-use percentage of basis is depreciated.

**Allowed or allowable.** Each year, basis goes down by the depreciation that was **allowed or allowable**, whichever is greater [VERIFY: p946 (Basis Adjustment for Depreciation Allowed or Allowable)]. A business that forgets to claim depreciation still loses that basis, so the missed deduction should be recovered (see correcting errors, later).

**Worked example.** Your client buys a commercial oven for $36,000, pays $2,520 of sales tax, $480 to have it delivered and $1,000 to have it installed, and buys a 3-year service plan for $1,800. Its depreciable basis is 36,000 + 2,520 = 38,520, then 38,520 + 480 = 39,000, then 39,000 + 1,000 = 40,000. The service plan is left out.

## MACRS: classes, methods and conventions (2.5) {#ch08-macrs}

The Modified Accelerated Cost Recovery System (MACRS) sets every tangible asset's deduction by three choices made for it by law: the **method**, the **recovery period** and the **convention** [VERIFY: usc26_168 ((a))]. Salvage value is treated as zero [VERIFY: usc26_168 ((b)(4))].

**Recovery periods under the general depreciation system (GDS)** [VERIFY: usc26_168 ((c))] [VERIFY: usc26_168 ((e)(3))]:

| Class | Common examples |
|---|---|
| 5-year | Cars, light trucks, computers and peripheral equipment, office machines |
| 7-year | Office furniture and fixtures, most machinery and equipment, any property with no assigned class life |
| 15-year | Land improvements (fences, parking lots), qualified improvement property |
| 27.5-year | Residential rental property (buildings, not land) |
| 39-year | Nonresidential real property (office buildings, stores, warehouses) |

**Methods** [VERIFY: usc26_168 ((b)(1)-(3))]:

- 3-, 5-, 7- and 10-year property: **200% declining balance**, switching to straight line in the year straight line gives a larger deduction.
- 15- and 20-year property: **150% declining balance**.
- Residential rental and nonresidential real property, and qualified improvement property: **straight line**.

A taxpayer may elect a slower method (150% declining balance, or straight line) for a whole class for the year [VERIFY: usc26_168 ((b)(5))].

**Conventions** decide how much of the first and last years counts [VERIFY: usc26_168 ((d))]:

- **Half-year**, the default for personal property: every asset is treated as starting service at midyear, whatever the actual date.
- **Mid-quarter**: required instead when the personal property put into service in the **final quarter** carries more than **40%** of the year's total depreciable basis for such property. Each asset then counts as starting at the midpoint of its own quarter. Real property and property expensed under section 179 are left out of the 40% test [VERIFY: usc26_168 ((d)(3))].
- **Mid-month**, required for residential rental and nonresidential real property: the building is treated as placed in service in the middle of its month.

**Reading the rates.** The IRS percentage tables in Publication 946 apply the method and convention for you [VERIFY: p946 (Table A-1)]. You can check any first-year rate yourself. For 5-year property, the 200% declining balance rate is 2 / 5 = 0.4; the half-year convention allows half a year, so the first-year rate is 0.4 x 0.5 = 0.2 (20%), and the second year is 0.4 x 0.8 = 0.32 (32%) of the original basis. For 7-year property the first-year rate is 14.29%. Under the mid-quarter convention, 5-year property placed in service in the first quarter gets 0.4 x 10.5 / 12, or 35%, and in the fourth quarter 0.4 x 1.5 / 12, or 5% [VERIFY: p946 (Tables A-2 and A-5)]. A nonresidential building placed in service in March gets 2.033% in its first year [VERIFY: p946 (Table A-7a)].

**The alternative depreciation system (ADS)** uses straight line over generally longer periods. It is required for listed property used 50% or less for business (covered below) and certain other property, and anyone may elect it [VERIFY: usc26_168 ((g))].

**Worked example.** A dentist places a $90,000 dental chair system (7-year property) in service in May 2026, has no other property placed in service, and elects out of bonus depreciation for the class. Her 2026 MACRS deduction is 0.1429 x 90,000 = 12,861.

## Section 179 expensing (2.5) {#ch08-section-179}

Section 179 lets a taxpayer **elect** to deduct the cost of qualifying property in the year it is placed in service instead of depreciating it [VERIFY: usc26_179 ((a))]. For taxable years beginning in 2026 [VERIFY: rp_2025_32 (§4.24)]:

- **Dollar limit: $2,560,000.**
- **Phase-out:** the limit falls by one dollar for every dollar by which the year's total section 179 property goes above **$4,090,000**.
- **Sport utility vehicle cap:** no more than **$32,000** of the cost of an SUV (a vehicle over 6,000 pounds that escapes the section 280F caps, up to 14,000 pounds) may be expensed [VERIFY: usc26_179 ((b)(5))].

P.L. 119-21 raised these limits for property put into service in tax years that start in 2025 or later [VERIFY: pl119_21 (§70306)].

**Business income limit.** After the dollar limit and phase-out, the deduction cannot exceed the taxable income the taxpayer earns from actively running any trade or business, figured without the section 179 deduction. Any amount disallowed carries forward to later years [VERIFY: usc26_179 ((b)(3))]. Unlike bonus depreciation, section 179 cannot create or increase a loss.

**What qualifies** [VERIFY: usc26_179 ((d)(1))]: tangible section 1245 property (machinery, equipment, furniture, vehicles), off-the-shelf computer software, and, if the taxpayer elects, **qualified real property**: qualified improvement property and roofs, heating, ventilation and air-conditioning property, fire protection and alarm systems, and security systems added to nonresidential real property after it was first placed in service [VERIFY: usc26_179 ((e))]. The property must be bought (not inherited or received from a related party) for use in actively running a business. Residential rental buildings and other buildings themselves do not qualify.

**Other rules to know:**

- **Partnerships and S corporations:** the limits apply at the entity level and again at the partner or shareholder level [VERIFY: usc26_179 ((d)(8))].
- **Married filing separately:** the spouses are treated as one taxpayer for the dollar limit and phase-out, and unless they elect otherwise, half of the limit goes to each [VERIFY: usc26_179 ((b)(4))].
- **Recapture:** if section 179 property stops being used **more than 50%** in the business in a later year, the benefit is recaptured. The excess of the section 179 deduction over the depreciation that would have been allowed is included in income [VERIFY: usc26_179 ((d)(10))] [VERIFY: p946 (When Must You Recapture the Deduction?)].
- Section 179 reduces the property's basis before any other depreciation is figured.

**Worked example.** In 2026 a contractor places in service $4,200,000 of equipment. The excess over the threshold is 4,200,000 - 4,090,000 = 110,000, so its dollar limit is 2,560,000 - 110,000 = 2,450,000.

## Bonus depreciation under section 168(k) (2.5) {#ch08-bonus}

Bonus depreciation (the **special depreciation allowance**) adds a first-year deduction equal to **100%** of the adjusted basis of **qualified property** [VERIFY: usc26_168 ((k)(1))]. P.L. 119-21 made 100% permanent for property **acquired after January 19, 2025** [VERIFY: pl119_21 (§70301(c))]. Property acquired earlier under a binding contract follows the older phase-down rules; check the instructions for that case. In the first tax year to end after January 19, 2025, a taxpayer could instead elect 40% (60% for certain longer-production property) [VERIFY: usc26_168 ((k)(10))]; for a calendar-year business that was the 2025 return.

**Qualified property** includes MACRS property with a recovery period of **20 years or less**, off-the-shelf computer software, water utility property and certain film and stage productions [VERIFY: usc26_168 ((k)(2)(A))]. Qualified improvement property is 15-year property, so it qualifies [VERIFY: usc26_168 ((e)(3)(E))]. **Used** property qualifies too, if the taxpayer never used it before and buys it from an unrelated party [VERIFY: usc26_168 ((k)(2)(E)(i))]. Buildings (27.5- and 39-year property) do not qualify.

**Key differences from section 179:**

- Bonus is **automatic** unless the taxpayer **elects out**, and the election out is made **by class** for the year (for example, all 5-year property) [VERIFY: usc26_168 ((k)(7))].
- Bonus has **no dollar limit** and **no income limit**, so it can create or increase a loss.
- Bonus has no more-than-50% business-use rule of its own, but listed property used 50% or less for business does not qualify (below).

**The order.** When more than one tool applies to the same asset, take them in this order: (1) section 179, (2) bonus depreciation on what is left, (3) regular MACRS on whatever basis still remains [VERIFY: p946 (Chapter 3, Introduction)].

**Worked example.** A printing business places a $300,000 press (7-year property, acquired in 2026) in service, elects section 179 for $100,000 and elects out of bonus depreciation for 7-year property. Its 2026 deduction is 100,000 of section 179, plus MACRS on the rest: 300,000 - 100,000 = 200,000 and 0.1429 x 200,000 = 28,580, for a total of 100,000 + 28,580 = 128,580. Had it kept bonus depreciation, the whole $300,000 would be deducted in 2026.

Figure F4 summarizes the order, with the 2026 section 179 limits and this worked example.

![Figure F4. The cost-recovery order for property placed in service in 2026: section 179, then bonus depreciation on the remaining basis, then regular MACRS.](../figures/src/f04-cost-recovery-order.svg "Figure F4"){width=6.5in}

*Figure: original illustration by the author.*

## Listed property and passenger automobiles (2.5) {#ch08-listed-property}

**Listed property** is property that invites personal use: passenger automobiles, other property used for transportation (trucks, boats, airplanes), and property of a type generally used for entertainment, recreation or amusement [VERIFY: usc26_280f ((d)(4))]. Computers are no longer on the list. Property used substantially all in a business of transporting people or goods for hire is excluded from the transportation category.

**The more-than-50% test.** If qualified business use of listed property is 50% or less in any year, depreciation for that year and every later year must use **ADS** (straight line), and the property cannot take section 179 or bonus depreciation [VERIFY: usc26_280f ((b)(1))]. If it passed the test when placed in service and later fails it, the **excess depreciation** (what was claimed, including section 179 and bonus, over what ADS would have allowed for those years) is **recaptured** as income in the year it fails, and ADS applies from then on [VERIFY: usc26_280f ((b)(2))].

**Passenger automobiles.** A passenger automobile is a four-wheeled vehicle made mainly for use on public roads and rated at **6,000 pounds** or less (unloaded gross vehicle weight for cars; gross vehicle weight for trucks and vans) [VERIFY: usc26_280f ((d)(5))]. Its depreciation, including section 179 and bonus, is capped each year at dollar amounts set annually by the IRS. **The 2026 caps were not available in a final source when this book was prepared; use the amounts in the current IRS guidance for 2026.** Heavier vehicles (over 6,000 pounds) escape those caps, which is why the SUV limit under section 179 exists.

**Worked example.** A consultant uses a car 40% for business in its first year. Because business use is not over 50%, she must use ADS straight line on 40% of its basis and may not claim section 179 or bonus depreciation on it.

## Amortization: start-up costs, organizational costs, intangibles and research (2.5) {#ch08-amortization}

Amortization recovers the cost of intangibles and certain capitalized expenses in equal monthly amounts.

**Start-up costs (section 195).** Costs of investigating or creating a business before it opens (market studies, training staff, pre-opening advertising) are not deducted as ordinary expenses. If the taxpayer elects, it may deduct up to **$5,000** in the year the active business **begins**, reduced dollar for dollar by start-up costs above **$50,000**; the rest is amortized ratably over **180 months**, starting with the month the business begins [VERIFY: usc26_195 ((b)(1))]. If the business is sold or closed before the 180 months end, the remaining costs may be deducted as a loss [VERIFY: usc26_195 ((b)(2))].

**Organizational costs (section 248).** A corporation's costs of organizing itself (legal fees for the charter, state incorporation fees, organizational meetings) follow the same pattern: up to **$5,000** in the first year, reduced by costs over **$50,000**, with the rest over **180 months** from the month the business begins [VERIFY: usc26_248 ((a))]. Costs of issuing or selling stock are not organizational costs.

**Section 197 intangibles.** Goodwill, going-concern value, customer lists, a noncompete agreement signed as part of buying a business, licenses, franchises, trademarks and trade names that are **acquired** are amortized ratably over **15 years** (180 months), starting with the **month acquired** [VERIFY: usc26_197 ((a))]. No other depreciation or amortization is allowed for them [VERIFY: usc26_197 ((b))]. Goodwill and similar intangibles a business **creates itself** are not amortizable [VERIFY: usc26_197 ((c)(2))]. A covenant not to compete is amortized over 15 years even if it runs for a shorter term.

**Research and experimental expenditures.** For costs paid or incurred in tax years starting in 2025 or later, **domestic** research or experimental expenditures are deductible when paid or incurred under new section 174A [VERIFY: usc26_174a ((a))] [VERIFY: pl119_21 (§70302)]. A taxpayer may instead elect to capitalize them and amortize them over a period of **at least 60 months** chosen by the taxpayer, beginning in the month it first realizes benefits [VERIFY: usc26_174a ((c)(1))]. **Foreign** research or experimental expenditures must still be capitalized and amortized over **15 years**, beginning at the **midpoint** of the year paid or incurred [VERIFY: usc26_174 ((a))].

**Worked example.** A restaurant spends $46,000 on start-up costs and opens in July 2026. It deducts $5,000 (the costs are under $50,000), and amortizes 46,000 - 5,000 = 41,000 over 180 months. For 2026 it has 6 months of amortization; 41,000 / 180 = 227.78 a month, so about 227.78 x 6 = 1,366.68.

## Depletion (2.5) {#ch08-depletion}

Depletion is cost recovery for natural resources: mines, oil and gas wells, other mineral deposits and timber [VERIFY: usc26_611 ((a))]. There are two methods.

**Cost depletion.** Divide the property's adjusted basis by the total recoverable units (tons, barrels) estimated at the start of the year, then multiply by the units **sold** during the year. Basis is reduced by the depletion taken.

**Percentage depletion.** Multiply the gross income from the property (less any rents or royalties paid for it) by a statutory percentage that depends on the mineral. The result cannot exceed **50%** of the taxable income from the property, figured without the depletion deduction, or **100%** for oil and gas properties [VERIFY: usc26_613 ((a))]. For oil and gas, percentage depletion is generally available only to **independent producers and royalty owners**, at **15%**, on production up to 1,000 barrels a day (or the gas equivalent) [VERIFY: usc26_613a ((c)(1))] [VERIFY: usc26_613a ((c)(3))], and it is also limited to **65%** of the taxpayer's overall taxable income [VERIFY: usc26_613a ((d)(1))].

**Which one?** The deduction is never less than cost depletion, so each year the taxpayer takes the **larger** of the two [VERIFY: usc26_613 ((a))].

**Worked example.** A quarry's adjusted basis is $600,000 at the start of 2026, with 200,000 tons estimated recoverable. It sells 30,000 tons. Cost depletion is 600,000 / 200,000 = 3 per ton, and 3 x 30,000 = 90,000.

## Correcting depreciation errors (2.5) {#ch08-correcting-errors}

How a depreciation mistake is fixed depends on whether the wrong treatment has become a **method of accounting** [VERIFY: p946 (How Do You Correct Depreciation Deductions?)]:

- **Amended return.** A math or posting error can be fixed on an amended return for that year. So can an incorrect amount on property for which the taxpayer has not yet adopted a method, for example when the error appears on only one return. The amended return must be filed within the normal period for a refund claim.
- **Form 3115.** Using the same impermissible method on **two or more consecutively filed returns** adopts it as a method [VERIFY: p946 (Adoption of accounting method defined)]. The fix is a change in accounting method on Form 3115 (most depreciation changes are automatic), with a **section 481(a) adjustment** for all the missed or excess depreciation through the year before the change [VERIFY: p946 (Section 481(a) adjustment)]. Missed depreciation produces a **negative** adjustment, deducted in full in the year of change; excess depreciation produces a **positive** adjustment, generally spread over 4 years (Chapter 6).

Because of the allowed-or-allowable rule, a business that simply skips the missed depreciation still loses that basis and will report a larger gain when it sells. The Form 3115 route lets it recover the deduction without amending old years.

## Depreciation recapture (2.5) {#ch08-recapture}

Depreciation lowers ordinary income while the asset is held. Recapture makes sure some of that comes back as ordinary income on a sale.

**Section 1245 property** (machinery, equipment, vehicles, furniture, most intangibles): gain on disposition is **ordinary income** up to the depreciation and amortization taken, including section 179 and bonus [VERIFY: usc26_1245 ((a)(1)-(2))]. Only gain above all the depreciation taken (that is, a sale for more than original cost) can be section 1231 gain. Chapter 9 covers how section 1231 gains and losses are netted.

**Section 1250 property** (buildings): ordinary-income recapture applies only to **additional depreciation**, the excess over straight line [VERIFY: usc26_1250 ((a)(1))]. Buildings under MACRS are depreciated straight line, so a sale of MACRS real property generally has no section 1250 ordinary income. For an individual, the gain attributable to that straight-line depreciation is **unrecaptured section 1250 gain**, taxed at a maximum rate of 25% [VERIFY: usc26_1 ((h)(1)(E))] [VERIFY: usc26_1 ((h)(6))].

**Worked example.** A business bought a machine for $60,000, has deducted $45,000 of depreciation, and sells it for $32,000. Adjusted basis is 60,000 - 45,000 = 15,000, and the gain is 32,000 - 15,000 = 17,000. All of it is section 1245 ordinary income, because the gain is less than the $45,000 of depreciation taken.

## Capitalization and the repair regulations (2.5) {#ch08-repair-regs}

No deduction is allowed for amounts paid for new buildings or for permanent improvements that increase the value of property [VERIFY: usc26_263 ((a)(1))]. The tangible property regulations draw the line between a deductible **repair** and a capitalized **improvement**.

**The improvement tests (BAR).** An amount must be capitalized if it results in a **betterment** to the unit of property (fixes a pre-existing defect, enlarges or expands it, or increases its capacity, strength or quality), a **restoration** (replaces a major component or substantial structural part, or returns it to working order after it has fallen into disrepair), or an **adaptation** to a new or different use [VERIFY: cfr26_1_263_a_3 ((d))]. For a building, the tests are applied to the building structure and to each major building system (HVAC, plumbing, electrical, elevators, fire protection, security and others) separately.

**Routine maintenance safe harbor.** Recurring work to keep property in its ordinarily efficient operating condition (inspection, cleaning, testing, and replacing worn parts with comparable parts) is treated as **not** an improvement if, for a building, the taxpayer reasonably expects to do it **more than once in the 10 years** after the building structure or system is placed in service; for other property, more than once during its class life [VERIFY: cfr26_1_263_a_3 ((i)(1))]. The safe harbor does not cover work that betters property or adapts it to a new use.

**Small taxpayer safe harbor for buildings.** A taxpayer with average annual gross receipts of **$10,000,000** or less for the 3 prior years may elect not to capitalize repairs, maintenance and improvements on a building with an unadjusted basis of **$1,000,000** or less, if the year's total of such costs on that building does not exceed the **lesser of 2% of the building's unadjusted basis or $10,000** [VERIFY: cfr26_1_263_a_3 ((h)(1))] [VERIFY: cfr26_1_263_a_3 ((h)(3)-(4))]. If the total goes over, the safe harbor is unavailable for that building for the year, and the normal rules apply to all of the costs.

**De minimis safe harbor.** A taxpayer may make an annual election to deduct low-cost items it expenses on its books under a written or consistent accounting policy, up to a per-item or per-invoice dollar ceiling that is higher for a taxpayer with an applicable financial statement [VERIFY: cfr26_1_263_a_1 ((f)(1))]. **The ceilings are set by separate IRS guidance not covered in this book; check the current instructions for the amounts.**

**Materials and supplies.** Non-incidental materials and supplies (parts for repairs, fuel, items with a useful life of 12 months or less, and units costing $200 or less, unless guidance sets another amount) are deducted when used or consumed [VERIFY: cfr26_1_162_3 ((a)(1))] [VERIFY: cfr26_1_162_3 ((c)(1))].

**Worked example.** A small business (average gross receipts of $2,700,000) owns a building with an unadjusted basis of $380,000. Its safe-harbor ceiling is the lesser of 0.02 x 380,000 = 7,600 and $10,000, so $7,600. If its 2026 repairs, maintenance and improvements on the building total $7,100, it may elect the safe harbor and deduct them all.

### Practice set: basics, MACRS and section 179 (Q1-Q17)

**Q1.** Your client buys a packaging machine for $48,000. She pays $3,360 of sales tax, $640 for delivery and $1,000 for installation, and she also buys a 2-year service contract for $2,400. What is the machine's basis for depreciation?

A. $48,000
B. $51,360
C. $53,000
D. $55,400

<!-- FORMAT: direct -->

### Answer key
**Q1: C** — Correct: basis is the price plus sales tax, delivery and installation, 48,000 + 3,360 = 51,360, then 51,360 + 640 = 52,000 and 52,000 + 1,000 = 53,000 [VERIFY: p946 (What property can be depreciated)]; the service contract is a separate prepaid expense. Why not the others: A uses the price alone and drops the costs of getting the machine ready for use; B adds only the sales tax; D also adds the service contract, 53,000 + 2,400 = 55,400, though a service contract is not part of the machine's cost.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-depreciation-basics -->

**Q2.** A business owns all of the following and uses them in its operations. All of them are depreciable **EXCEPT**:

A. the warehouse building where it stores goods
B. a delivery van it drives on business routes
C. a computer used solely for business
D. the land under its warehouse

<!-- FORMAT: except -->

### Answer key
**Q2: D** — Correct: land does not wear out or get used up, so it is never depreciated; only the building on it is [VERIFY: p946 (What property can be depreciated)]. Why not the others: A is nonresidential real property depreciated over 39 years; B is 5-year property; C is also 5-year property [VERIFY: usc26_168 ((e)(3))].

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-depreciation-basics -->

**Q3.** If a business fails to claim depreciation it was entitled to on an asset, the asset's basis is reduced by

A. nothing, because no deduction was taken
B. half of the depreciation it could have claimed
C. the allowable depreciation, though it was never claimed
D. the depreciation once the business files an amended return to claim it

<!-- FORMAT: incomplete -->

### Answer key
**Q3: C** — Correct: basis is reduced by depreciation allowed or allowable, whichever is greater, so unclaimed depreciation still reduces basis [VERIFY: p946 (Basis Adjustment for Depreciation Allowed or Allowable)]. Why not the others: A ignores the allowable rule; B invents a partial reduction; D ties the basis reduction to an amended return, though the reduction happens whether or not the deduction is later claimed.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-depreciation-basics -->

**Q4.** Under the general depreciation system, a light general-purpose truck and a laptop computer used in a business are both

A. 3-year property depreciated with the half-year convention
B. 7-year property, the class for assets with no assigned life
C. 15-year property depreciated with 150% declining balance
D. 5-year property depreciated using the 200% declining balance method

<!-- FORMAT: incomplete -->

### Answer key
**Q4: D** — Correct: automobiles, light general-purpose trucks and computers are 5-year property, and 5-year property uses the 200% declining balance method [VERIFY: usc26_168 ((e)(3)(B))] [VERIFY: usc26_168 ((b)(1))]. Why not the others: A puts them in a class reserved for a few short-lived assets such as certain tractor units; B is the default for assets without a class life, which these have; C is the class for land improvements and qualified improvement property.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q5.** A calendar-year business places a $70,000 piece of 7-year machinery in service in June 2026. It places no other property in service that year, claims no section 179 deduction and elects out of bonus depreciation for 7-year property. What is its 2026 MACRS deduction for the machine?

A. $5,000
B. $10,000
C. $10,003
D. $19,999

<!-- FORMAT: direct -->

### Answer key
**Q5: C** — Correct: under the half-year convention the first-year rate for 7-year property is 14.29%, so 0.1429 x 70,000 = 10,003 [VERIFY: p946 (Table A-1)] [VERIFY: usc26_168 ((d)(1))]. Why not the others: A uses straight line with a half-year, 70,000 / 7 = 10,000 and 10,000 / 2 = 5,000, instead of 200% declining balance; B takes a full year of straight line, 70,000 / 7 = 10,000; D takes a full year of 200% declining balance, 0.2857 x 70,000 = 19,999, ignoring the half-year convention.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q6.** A calendar-year business placed a $40,000 piece of 5-year equipment in service in 2025 under the half-year convention. It took no section 179 or bonus depreciation and has deducted the correct MACRS amounts. What is the equipment's adjusted basis at the end of 2026?

A. $19,200
B. $24,000
C. $27,200
D. $32,000

<!-- FORMAT: direct -->

### Answer key
**Q6: A** — Correct: the 5-year rates are 20% and then 32%, so 0.2 x 40,000 = 8,000 for 2025 and 0.32 x 40,000 = 12,800 for 2026 [VERIFY: p946 (Table A-1)]; basis falls to 40,000 - 8,000 = 32,000 and then 32,000 - 12,800 = 19,200. Why not the others: B applies the first-year rate twice, 2 x 8,000 = 16,000 and 40,000 - 16,000 = 24,000; C subtracts only the 2026 deduction, 40,000 - 12,800 = 27,200; D subtracts only the 2025 deduction.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q7.** A calendar-year business places $50,000 of 5-year equipment in service in March 2026 and $60,000 of 5-year equipment in service in November 2026. It buys no real property and claims no section 179. Which convention applies to the equipment?

A. Half-year, because each item is 5-year property
B. Half-year, because the mid-quarter rule applies to real property instead
C. Mid-month, because the purchases fell in two different months
D. Mid-quarter since too much of the year's basis came in the last quarter

<!-- FORMAT: direct -->

### Answer key
**Q7: D** — Correct: the year's basis is 50,000 + 60,000 = 110,000, and the November share is 60,000 / 110,000 x 100 = 54.55 percent, which is more than 40 percent in the last 3 months, so the mid-quarter convention applies [VERIFY: usc26_168 ((d)(3))]. Why not the others: A treats the class as controlling the convention, though the 40-percent test does; B overlooks the mid-quarter rule for personal property; C applies the mid-month convention, which is only for real property.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q8.** Continue with the business in the previous question: $50,000 of 5-year equipment placed in service in March 2026 and $60,000 in November 2026, under the mid-quarter convention, with no section 179 and bonus elected out. What is its total 2026 MACRS deduction?

A. $5,500
B. $20,500
C. $22,000
D. $38,500

<!-- FORMAT: direct -->

### Answer key
**Q8: B** — Correct: the first-quarter rate for 5-year property is 35% and the fourth-quarter rate is 5% [VERIFY: p946 (Tables A-2 and A-5)], so 0.35 x 50,000 = 17,500 and 0.05 x 60,000 = 3,000, for 17,500 + 3,000 = 20,500. Why not the others: A applies the fourth-quarter rate to both purchases, 0.05 x 110,000 = 5,500; C uses the half-year convention, 0.2 x 110,000 = 22,000; D applies the first-quarter rate to both, 0.35 x 110,000 = 38,500.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q9.** In March 2026 a business pays $600,000 for an office building, of which $100,000 is for the land. It places the building in service that month. Using the 2.033% first-year rate for nonresidential real property placed in service in March, what is the 2026 depreciation?

A. $10,165
B. $12,198
C. $12,820
D. $14,395

<!-- FORMAT: direct -->

### Answer key
**Q9: A** — Correct: land is not depreciable, so the building's basis is 600,000 - 100,000 = 500,000, and 0.02033 x 500,000 = 10,165 [VERIFY: p946 (Table A-7a)] [VERIFY: usc26_168 ((d)(2))]. Why not the others: B depreciates the land too, 0.02033 x 600,000 = 12,198; C takes a full year of 39-year straight line, 0.02564 x 500,000 = 12,820, ignoring the mid-month convention; D uses the March rate for 27.5-year residential property, 0.02879 x 500,000 = 14,395.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q10.** Under the general depreciation system, a residential rental building is depreciated using

A. straight line over 27.5 years with the mid-month convention
B. declining balance at twice the straight-line rate over 27.5 years, half-year convention
C. the straight line method over 39 years with the mid-month convention
D. declining balance at one and a half times the straight-line rate over 15 years, mid-quarter

<!-- FORMAT: incomplete -->

### Answer key
**Q10: A** — Correct: residential rental property uses straight line, a 27.5-year recovery period and the mid-month convention [VERIFY: usc26_168 ((b)(3))] [VERIFY: usc26_168 ((c))] [VERIFY: usc26_168 ((d)(2))]. Why not the others: B gives a building the method and convention meant for personal property; C uses the 39-year period for nonresidential real property; D uses the treatment for 15-year property such as land improvements.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-macrs -->

**Q11.** A calendar-year corporation places $4,300,000 of section 179 property in service in 2026 and has ample business income. What is the most it may elect to expense under section 179?

A. $820,000
B. $2,350,000
C. $2,560,000
D. $4,300,000

<!-- FORMAT: direct -->

### Answer key
**Q11: B** — Correct: the 2026 limit of $2,560,000 drops by the cost over $4,090,000 [VERIFY: rp_2025_32 (§4.24)], so 4,300,000 - 4,090,000 = 210,000 and 2,560,000 - 210,000 = 2,350,000. Why not the others: A measures the excess from the dollar limit instead of the threshold, 4,300,000 - 2,560,000 = 1,740,000 and 2,560,000 - 1,740,000 = 820,000; C ignores the phase-out; D expenses the whole cost, ignoring both the limit and the phase-out.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

**Q12.** A sole proprietor places $90,000 of equipment in service in 2026, elects out of bonus depreciation and elects section 179 for the full cost. Her taxable income from the active conduct of her business, figured without section 179, is $62,000, and she has no other business income. How is the section 179 amount treated?

A. $90,000 deducted, creating a $28,000 business loss
B. $62,000 deducted, and the other $28,000 is lost for good
C. Nothing deducted, because her income is less than the cost
D. $62,000 deducted and the other $28,000 carried forward to 2027

<!-- FORMAT: direct -->

### Answer key
**Q12: D** — Correct: the deduction cannot exceed taxable income from the active conduct of a business, so $62,000 is deducted and the disallowed 90,000 - 62,000 = 28,000 carries forward [VERIFY: usc26_179 ((b)(3))]. Why not the others: A lets section 179 create a loss, which the income limit prevents; B discards the excess, though it carries forward; C denies the deduction entirely instead of limiting it to the income.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

**Q13.** In 2026 a business buys a $70,000 sport utility vehicle with a gross vehicle weight of 6,500 pounds and uses it 100% for business. It elects out of bonus depreciation for 5-year property, claims the largest section 179 deduction allowed for the vehicle, and depreciates the rest under MACRS with the half-year convention. What is its total 2026 deduction for the vehicle?

A. $32,000
B. $39,600
C. $46,000
D. $70,000

<!-- FORMAT: direct -->

### Answer key
**Q13: B** — Correct: section 179 for an SUV is capped at $32,000 for 2026 [VERIFY: rp_2025_32 (§4.24)], leaving 70,000 - 32,000 = 38,000, and the first-year 5-year rate gives 0.2 x 38,000 = 7,600, so 32,000 + 7,600 = 39,600. Why not the others: A stops after section 179 and skips MACRS on the rest; C figures MACRS on the full cost without reducing basis for section 179, 0.2 x 70,000 = 14,000 and 32,000 + 14,000 = 46,000; D expenses the full cost, ignoring the SUV cap.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

**Q14.** Each of the following can be section 179 property for a business in 2026 **EXCEPT**:

A. off-the-shelf software bought for the office
B. a new roof put on the business's existing warehouse
C. an apartment building that the business rents to tenants
D. production machinery bought from an unrelated dealer

<!-- FORMAT: except -->

### Answer key
**Q14: C** — Correct: section 179 covers tangible section 1245 property, off-the-shelf software and, by election, qualified real property; a residential rental building is none of these [VERIFY: usc26_179 ((d)(1))]. Why not the others: A is off-the-shelf computer software; B is a roof added to nonresidential real property, which is qualified real property [VERIFY: usc26_179 ((e))]; D is tangible section 1245 property bought for the business.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

**Q15.** A business expensed the full cost of equipment under section 179 in 2025, when it used the equipment 100% for business. In 2026 business use falls to 40%. What happens?

A. Nothing, because section 179 is tested in the placed-in-service year alone
B. The entire section 179 deduction is included in 2026 income
C. The 2025 return must be amended to remove the section 179 deduction
D. The section 179 deduction minus allowable depreciation is recaptured

<!-- FORMAT: direct -->

### Answer key
**Q15: D** — Correct: when section 179 property is no longer used more than 50% in the business, the benefit is recaptured: the excess of the section 179 deduction over the depreciation that would have been allowable is included in income in the year use drops [VERIFY: usc26_179 ((d)(10))] [VERIFY: p946 (When Must You Recapture the Deduction?)]. Why not the others: A ignores the recapture rule; B recaptures too much, since the depreciation that would have been allowed is not recaptured; C reopens the earlier year, though recapture is reported in the year use falls.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

**Q16.** For a partnership, the section 179 dollar limit applies

A. to each partner, but not to the partnership itself
B. to the partnership itself, but not to the partners
C. to the partnership if it has more than 10 partners
D. to the partnership and again to each partner

<!-- FORMAT: incomplete -->

### Answer key
**Q16: D** — Correct: the limits bind the partnership and also bind each partner, and the same pattern applies to an S corporation and its shareholders [VERIFY: usc26_179 ((d)(8))]. Why not the others: A skips the entity-level limit; B skips the partner-level limit, which matters when a partner has section 179 amounts from several sources; C invents a partner-count test.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

**Q17.** Spouses who file separate 2026 returns each operate a business, and neither elects a different allocation. For the section 179 dollar limit, each spouse may use

A. $1,280,000
B. $2,045,000
C. $2,560,000
D. $5,120,000

<!-- FORMAT: incomplete -->

### Answer key
**Q17: A** — Correct: spouses filing separately are one taxpayer for the dollar limit, and unless they elect otherwise half goes to each [VERIFY: usc26_179 ((b)(4))], so 0.5 x 2,560,000 = 1,280,000 [VERIFY: rp_2025_32 (§4.24)]. Why not the others: B halves the phase-out threshold instead of the dollar limit, 0.5 x 4,090,000 = 2,045,000; C gives each spouse the full limit; D doubles the limit, 2 x 2,560,000 = 5,120,000, as if the spouses were unrelated taxpayers with a combined allowance.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

### Practice set: bonus depreciation, listed property and amortization (Q18-Q32)

**Q18.** In April 2026 a calendar-year business places in service a $500,000 machine (7-year property) that it acquired that month. It elects section 179 for $200,000 and elects out of bonus depreciation for 7-year property. What is its total 2026 deduction for the machine?

A. $71,450
B. $242,870
C. $271,450
D. $500,000

<!-- FORMAT: direct -->

### Answer key
**Q18: B** — Correct: section 179 comes first and reduces basis, 500,000 - 200,000 = 300,000; with bonus elected out, MACRS on the rest is 0.1429 x 300,000 = 42,870 [VERIFY: p946 (Table A-1)]; and 200,000 + 42,870 = 242,870. Why not the others: A ignores the section 179 election and takes MACRS on the full cost, 0.1429 x 500,000 = 71,450; C adds section 179 to MACRS on the full cost, 200,000 + 71,450 = 271,450, without reducing basis; D claims bonus depreciation on the remainder although the business elected out for the class [VERIFY: usc26_168 ((k)(7))].

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-bonus -->

**Q19.** For property placed in service in 2026, the 100% special depreciation allowance applies to qualified property

A. placed in service after December 31, 2025, whenever acquired
B. acquired after January 19, 2025
C. acquired after September 27, 2017
D. with a recovery period of more than 20 years

<!-- FORMAT: incomplete -->

### Answer key
**Q19: B** — Correct: P.L. 119-21 made the 100% allowance permanent for property acquired after January 19, 2025 [VERIFY: pl119_21 (§70301(c))] [VERIFY: usc26_168 ((k)(1))]. Why not the others: A keys on the placed-in-service date, though the act keys on the acquisition date; C is the start date of the earlier 100% allowance, which phased down for property acquired before the new law; D reverses the class rule, since qualified property has a recovery period of 20 years or less.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-bonus -->

**Q20.** Each of the following, acquired and placed in service in 2026, can be qualified property for the 100% special depreciation allowance **EXCEPT**:

A. used equipment new to this business, bought from an unrelated dealer
B. off-the-shelf software installed on office computers
C. qualified improvement property in the business's office building
D. a newly built office building the business occupies

<!-- FORMAT: except -->

### Answer key
**Q20: D** — Correct: qualified property must have a recovery period of 20 years or less, and a nonresidential building is 39-year property [VERIFY: usc26_168 ((k)(2)(A))]. Why not the others: A meets the rule for used property the taxpayer never used before [VERIFY: usc26_168 ((k)(2)(E)(i))]; B is computer software, which qualifies; C is 15-year property [VERIFY: usc26_168 ((e)(3)(E))].

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-bonus -->

**Q21.** A business wants to claim bonus depreciation on the 7-year machinery it bought in 2026 but not on the 5-year computers it bought that year. What should it do?

A. Elect out of bonus for each computer one by one and keep it for the machinery
B. Claim section 179 on the computers, which turns off bonus for the other classes
C. Elect out of bonus for the 5-year class for 2026
D. Use the mid-quarter convention, which bars bonus for that year

<!-- FORMAT: direct -->

### Answer key
**Q21: C** — Correct: the election out of bonus depreciation is made for a whole class of property for the year, so electing out for 5-year property leaves the 7-year machinery eligible [VERIFY: usc26_168 ((k)(7))]. Why not the others: A treats the election as asset by asset, though it covers the entire class; B misstates how section 179 interacts with bonus, since section 179 only reduces the basis bonus applies to; D invents a link between the convention and bonus eligibility.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-bonus -->

**Q22.** A sole proprietor's business income for 2026, before cost recovery, is $40,000. She places in service $100,000 of 5-year equipment acquired in 2026, elects out of bonus depreciation for 5-year property, and elects section 179 for the full $100,000. What is her 2026 cost-recovery deduction for the equipment?

A. $20,000
B. $40,000
C. $52,000
D. $100,000

<!-- FORMAT: direct -->

### Answer key
**Q22: B** — Correct: section 179 is limited to taxable income from the active conduct of the business, so of the $100,000 elected, 100,000 - 40,000 = 60,000 is disallowed and carries forward, and 100,000 - 60,000 = 40,000 is deducted; because she elected section 179 for the full cost, no basis is left for MACRS [VERIFY: usc26_179 ((b)(3))]. Why not the others: A takes only first-year MACRS, 0.2 x 100,000 = 20,000, as if section 179 had not been elected; C adds MACRS on the carried-forward amount, 0.2 x 60,000 = 12,000 and 40,000 + 12,000 = 52,000, though that basis was already used by the election; D ignores the income limit, which bonus depreciation would not have had.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-bonus -->

**Q23.** A consultant places a passenger automobile in service in 2026 and uses it 45% for business. What depreciation rules apply to the car?

A. ADS straight line on the business share; no section 179 or bonus
B. MACRS 200% declining balance on the business share, with bonus allowed
C. Section 179 on the business share, because the car is used partly for business
D. No depreciation, because personal use exceeds business use

<!-- FORMAT: direct -->

### Answer key
**Q23: A** — Correct: listed property not used more than 50% in a qualified business use must be depreciated under ADS, which also rules out section 179 and bonus depreciation [VERIFY: usc26_280f ((b)(1))]. Why not the others: B gives the regular method to a car that fails the more-than-50% test; C allows section 179, which requires predominant business use; D denies the business share altogether, though ADS still allows depreciation on it.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-listed-property -->

**Q24.** For the section 280F depreciation caps, a passenger automobile is a four-wheeled vehicle made mainly for public roads and rated at

A. more than 6,000 pounds gross vehicle weight
B. 10,000 pounds gross vehicle weight or less, fully loaded
C. 6,000 pounds or less (unloaded weight for cars)
D. 14,000 pounds gross vehicle weight or less

<!-- FORMAT: incomplete -->

### Answer key
**Q24: C** — Correct: the definition uses 6,000 pounds unloaded gross vehicle weight or less, and for a truck or van, 6,000 pounds gross vehicle weight [VERIFY: usc26_280f ((d)(5))]. Why not the others: A describes the heavier vehicles that escape the caps; B states no weight test the law uses; D is the upper weight limit in the section 179 definition of a sport utility vehicle [VERIFY: usc26_179 ((b)(5))].

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-listed-property -->

**Q25.** In 2025 a business placed in service a $50,000 pickup truck rated at 7,000 pounds and used it 80% for business. It elected out of bonus depreciation, claimed no section 179, and deducted 2025 MACRS of 0.2 x 40,000 = 8,000 on the business share. In 2026 business use drops to 40%. Under ADS, the truck is 5-year property with a 10% first-year straight-line rate. How much excess depreciation is recaptured in 2026?

A. $3,200
B. $4,000
C. $6,000
D. $8,000

<!-- FORMAT: direct -->

### Answer key
**Q25: B** — Correct: the 2025 business share was 0.8 x 50,000 = 40,000, ADS would have allowed 0.1 x 40,000 = 4,000, and the excess of what was claimed over ADS, 8,000 - 4,000 = 4,000, is recaptured in the year use falls to 50% or less [VERIFY: usc26_280f ((b)(2))] [VERIFY: p946 (Table A-8)]. Why not the others: A multiplies the earlier deduction by the new business use, 0.4 x 8,000 = 3,200; C figures the ADS amount with the 2026 business use, 0.4 x 50,000 = 20,000 and 0.1 x 20,000 = 2,000, so 8,000 - 2,000 = 6,000; D recaptures all of the 2025 depreciation, though only the excess over ADS comes back.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-listed-property -->

**Q26.** Each of the following is listed property **EXCEPT**:

A. a desktop computer in the business's office
B. a passenger car used by a sales representative
C. a pickup truck used to visit job sites
D. a sailboat used partly to host clients

<!-- FORMAT: except -->

### Answer key
**Q26: A** — Correct: listed property covers passenger automobiles, other property used for transportation and property used for entertainment, recreation or amusement; computers are not on the list [VERIFY: usc26_280f ((d)(4))]. Why not the others: B is a passenger automobile; C is other property used for transportation; D is property of a type used for recreation or amusement.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-listed-property -->

**Q27.** A business elects to deduct and amortize its start-up costs, which total $51,800, and it begins operating on October 1, 2026. What is its total 2026 deduction for start-up costs?

A. $3,200
B. $4,010
C. $5,780
D. $6,440

<!-- FORMAT: direct -->

### Answer key
**Q27: B** — Correct: the $5,000 first-year amount drops by the costs over $50,000, 51,800 - 50,000 = 1,800 and 5,000 - 1,800 = 3,200; the rest, 51,800 - 3,200 = 48,600, is amortized over 180 months, 48,600 / 180 = 270 a month, and 270 x 3 = 810 for October through December, so 3,200 + 810 = 4,010 [VERIFY: usc26_195 ((b)(1))]. Why not the others: A leaves out the 3 months of amortization; C does not reduce the $5,000 for costs over $50,000, so 51,800 - 5,000 = 46,800, 46,800 / 180 = 260 and 260 x 3 = 780, giving 5,780; D takes a full year of amortization, 270 x 12 = 3,240 and 3,200 + 3,240 = 6,440, though amortization starts in the month the business begins.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-amortization -->

**Q28.** A calendar-year C corporation begins business on January 2, 2026 and elects to deduct and amortize its $14,000 of organizational expenditures. What is its 2026 deduction for them?

A. $5,000
B. $5,600
C. $6,800
D. $14,000

<!-- FORMAT: direct -->

### Answer key
**Q28: B** — Correct: the corporation deducts $5,000 (its costs are under $50,000) and amortizes the rest over 180 months, 14,000 - 5,000 = 9,000 and 9,000 / 180 = 50 a month, so 50 x 12 = 600 and 5,000 + 600 = 5,600 [VERIFY: usc26_248 ((a))]. Why not the others: A leaves out the year's amortization; C amortizes over 60 months instead of 180, 9,000 / 60 = 150 and 150 x 12 = 1,800, giving 6,800; D deducts the whole amount, which the law does not allow.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-amortization -->

**Q29.** On April 1, 2026 a calendar-year business buys the assets of another business, paying $360,000 for goodwill and $90,000 for the seller's 3-year covenant not to compete. What is its 2026 amortization for these two intangibles?

A. $15,000
B. $18,000
C. $22,500
D. $30,000

<!-- FORMAT: direct -->

### Answer key
**Q29: C** — Correct: both are section 197 intangibles amortized over 180 months from the month acquired, 360,000 + 90,000 = 450,000, 450,000 / 180 = 2,500 a month, and 2,500 x 9 = 22,500 for April through December [VERIFY: usc26_197 ((a))]. Why not the others: A applies a half-year convention, 2,500 x 6 = 15,000, which section 197 does not use; B amortizes only the goodwill, 360,000 / 180 = 2,000 and 2,000 x 9 = 18,000, though a covenant tied to buying a business is also a 15-year intangible; D takes a full year, 2,500 x 12 = 30,000.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-amortization -->

**Q30.** All of the following are amortized over 15 years under section 197 when acquired as part of buying a business in 2026 **EXCEPT**:

A. goodwill the buyer later builds through its own ads
B. the seller's customer list
C. a franchise transferred to the buyer
D. a covenant not to compete signed by the seller at the closing

<!-- FORMAT: except -->

### Answer key
**Q30: A** — Correct: goodwill that a business creates itself is not an amortizable section 197 intangible [VERIFY: usc26_197 ((c)(2))]. Why not the others: B, C and D are acquired section 197 intangibles amortized over 15 years from the month acquired [VERIFY: usc26_197 ((a))], and a covenant counts even when it runs for a shorter term, since the amortization period is set by the statute, not the contract.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-amortization -->

**Q31.** A calendar-year business pays $300,000 of domestic research and experimental expenditures in 2026. How may it treat them?

A. It must capitalize them and amortize them over 15 years from the midpoint of 2026.
B. It must capitalize them and amortize them over 5 years from the midpoint of 2026.
C. It may deduct them in 2026 or elect to amortize them over at least 60 months.
D. It may deduct them after first claiming the research credit on the same amounts.

<!-- FORMAT: direct -->

### Answer key
**Q31: C** — Correct: under section 174A, domestic research or experimental expenditures paid in taxable years beginning after 2024 are deductible, or the taxpayer may elect to amortize them over a period of at least 60 months [VERIFY: usc26_174a ((a))] [VERIFY: usc26_174a ((c)(1))]. Why not the others: A is the rule for foreign research [VERIFY: usc26_174 ((a))]; B is the capitalization rule that P.L. 119-21 replaced for domestic research; D invents a condition linking the deduction to the research credit.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-amortization -->

**Q32.** Foreign research or experimental expenditures paid in 2026 are

A. deducted in full in the year paid
B. amortized over a period of at least 60 months that the taxpayer elects
C. amortized over 5 years from the month paid
D. capitalized and amortized over 15 years from the midpoint of the year

<!-- FORMAT: incomplete -->

### Answer key
**Q32: D** — Correct: foreign research or experimental expenditures are capitalized and written off evenly over 15 years, with the clock starting at the middle of the year of payment [VERIFY: usc26_174 ((a))]. Why not the others: A applies the section 174A deduction, which covers only domestic research; B is the optional amortization period for domestic research [VERIFY: usc26_174a ((c)(1))]; C states a period the statute does not use for foreign research.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-amortization -->

### Practice set: depletion, corrections, recapture and repairs (Q33-Q42)

**Q33.** A mine cost $1,200,000, and $300,000 of depletion was taken before 2026. At the start of 2026 an estimated 300,000 tons remain recoverable. In 2026 the owner mines 50,000 tons and sells 45,000 tons. What is the 2026 cost depletion?

A. $135,000
B. $150,000
C. $180,000
D. $200,000

<!-- FORMAT: direct -->

### Answer key
**Q33: A** — Correct: adjusted basis is 1,200,000 - 300,000 = 900,000; per ton, 900,000 / 300,000 = 3; and cost depletion follows units sold, 3 x 45,000 = 135,000 [VERIFY: usc26_611 ((a))]. Why not the others: B uses tons mined instead of tons sold, 3 x 50,000 = 150,000; C uses the original cost instead of adjusted basis, 1,200,000 / 300,000 = 4 and 4 x 45,000 = 180,000; D makes both errors, 4 x 50,000 = 200,000.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-depletion -->

**Q34.** An independent oil producer, within the daily production limit, has 2026 gross income from a well of $400,000 and taxable income from the well, before depletion, of $50,000. Its cost depletion for the well would be $22,000, and the 65% overall limit does not apply. What is its 2026 depletion deduction for the well?

A. $22,000
B. $25,000
C. $50,000
D. $60,000

<!-- FORMAT: direct -->

### Answer key
**Q34: C** — Correct: percentage depletion at 15% is 0.15 x 400,000 = 60,000, but for oil and gas it is limited to 100% of taxable income from the property, 1 x 50,000 = 50,000; that is more than cost depletion of $22,000, and the larger amount is deducted [VERIFY: usc26_613a ((c)(1))] [VERIFY: usc26_613 ((a))]. Why not the others: A takes cost depletion although percentage depletion is larger; B applies the 50% limit for other minerals, 0.5 x 50,000 = 25,000; D ignores the taxable-income limit.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-depletion -->

**Q35.** Each year, a taxpayer's depletion deduction for a mineral property eligible for both methods is

A. cost depletion, unless the taxpayer elects percentage depletion for later years
B. percentage depletion, which replaces cost depletion once it is chosen
C. the larger of cost depletion and percentage depletion
D. the average of cost depletion and percentage depletion

<!-- FORMAT: incomplete -->

### Answer key
**Q35: C** — Correct: the depletion allowance is never less than it would be without the percentage method, so the taxpayer takes the larger of the two each year [VERIFY: usc26_613 ((a))]. Why not the others: A treats the choice as a binding election; B treats percentage depletion as a permanent replacement; D averages two figures in a way no rule provides.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-depletion -->

**Q36.** A business placed equipment in service in 2023 but has never claimed any depreciation on it, on its 2023, 2024 and 2025 returns. How does it generally recover the missed depreciation?

A. By amending each of the three earlier returns within the refund period
B. Form 3115, with a negative section 481(a) adjustment in the year of change
C. By claiming the missed depreciation when the equipment is sold
D. It cannot recover them, but its basis is not reduced by the missed amounts

<!-- FORMAT: direct -->

### Answer key
**Q36: B** — Correct: not claiming depreciation on two or more consecutively filed returns is an adopted method, so the fix is an accounting method change on Form 3115, with the missed allowable depreciation taken as a negative section 481(a) adjustment in the year of change [VERIFY: p946 (Adoption of accounting method defined)] [VERIFY: p946 (Section 481(a) adjustment)]. Why not the others: A uses amended returns, which do not change an adopted method; C waits for a sale, which only produces a larger gain, since basis was already reduced; D misstates the allowed-or-allowable rule, under which basis is reduced anyway.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-correcting-errors -->

**Q37.** A business placed an asset in service in 2025 and used the wrong recovery period on its 2025 return, the only return filed so far that includes the asset. The error can be corrected

A. by filing Form 3115 for 2026
B. by changing the period when the asset is sold
C. by recapturing the difference as ordinary income
D. by filing an amended 2025 return

<!-- FORMAT: incomplete -->

### Answer key
**Q37: D** — Correct: an impermissible method becomes an adopted method only after it is used on two or more consecutively filed returns, so an error on a single return can be fixed on an amended return [VERIFY: p946 (Adoption of accounting method defined)] [VERIFY: p946 (Filing an Amended Return)]. Why not the others: A requires a method change before a method has been adopted; B delays the fix to a sale, which does not correct the deductions; C confuses a correction with recapture on disposition.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-correcting-errors -->

**Q38.** A business bought equipment for $80,000, claimed a $30,000 section 179 deduction and has since taken $20,000 of MACRS depreciation. In 2026 it sells the equipment for $55,000. How is the gain treated?

A. $25,000 of ordinary income and no section 1231 gain on the sale
B. $20,000 of ordinary income and $5,000 of section 1231 gain
C. $25,000 of section 1231 gain, and no ordinary income
D. $50,000 of ordinary income and a $25,000 section 1231 loss

<!-- FORMAT: direct -->

### Answer key
**Q38: A** — Correct: adjusted basis is 80,000 - 30,000 = 50,000 and 50,000 - 20,000 = 30,000, so the gain is 55,000 - 30,000 = 25,000; section 1245 treats gain as ordinary income up to all depreciation taken, including section 179, which here totals 30,000 + 20,000 = 50,000, so the whole gain is ordinary [VERIFY: usc26_1245 ((a)(1)-(2))]. Why not the others: B recaptures only the MACRS depreciation and leaves out the section 179 deduction; C ignores recapture; D recaptures more than the gain, though recapture is limited to the gain realized.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-recapture -->

**Q39.** When an individual sells at a gain a nonresidential building that was depreciated under MACRS, section 1250

A. recaptures the full depreciation as ordinary income
B. recaptures half of the depreciation as ordinary income
C. treats the whole gain as ordinary income because the property is business real estate
D. generally recaptures nothing as ordinary income, because straight line was used

<!-- FORMAT: incomplete -->

### Answer key
**Q39: D** — Correct: section 1250 recaptures only additional depreciation, the excess over straight line, and MACRS real property is depreciated straight line, so there is generally no section 1250 ordinary income [VERIFY: usc26_1250 ((a)(1))]; for an individual, the gain from that depreciation is unrecaptured section 1250 gain taxed at up to 25 percent [VERIFY: usc26_1 ((h)(6))]. Why not the others: A applies the section 1245 rule to a building; B invents a partial recapture rule; C ignores the capital and section 1231 character that gain on business real estate can have.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-recapture -->

**Q40.** Which of the following 2026 costs must a business capitalize as an improvement to its warehouse?

A. Adding a dock that expands the building's capacity
B. Repainting the interior walls between tenants' uses
C. Replacing a few cracked roof shingles after a storm
D. The yearly inspection and cleaning of the heating system

<!-- FORMAT: direct -->

### Answer key
**Q40: A** — Correct: an expansion that increases the building's capacity is a betterment, one of the three improvement tests, so it is capitalized [VERIFY: cfr26_1_263_a_3 ((d))]. Why not the others: B is ordinary upkeep that keeps the building in its usual condition; C is a minor repair, not the replacement of a major component; D is routine maintenance expected more than once in 10 years [VERIFY: cfr26_1_263_a_3 ((i)(1))].

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-repair-regs -->

**Q41.** A business with average annual gross receipts of $3,000,000 owns an office building with an unadjusted basis of $450,000. What is the most it may spend in 2026 on repairs, maintenance and improvements to the building and still elect the safe harbor for small taxpayers?

A. $9,000
B. $10,000
C. $19,000
D. $20,000

<!-- FORMAT: direct -->

### Answer key
**Q41: A** — Correct: the ceiling is the lesser of 2% of the building's unadjusted basis or $10,000, and 0.02 x 450,000 = 9,000 is the lesser [VERIFY: cfr26_1_263_a_3 ((h)(1))]. Why not the others: B uses the $10,000 cap though the 2% amount is lower; C adds the two amounts, 9,000 + 10,000 = 19,000, instead of taking the lesser; D applies 2% to the $1,000,000 eligibility ceiling for buildings, 0.02 x 1,000,000 = 20,000, instead of to this building's basis.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-repair-regs -->

**Q42.** All of the following are true of the routine maintenance safe harbor for a building **EXCEPT**:

A. the work must be expected to recur more than once in 10 years
B. it covers betterments, such as adding a new wing
C. it includes inspection, cleaning and testing of building systems
D. it covers replacing worn parts with comparable parts

<!-- FORMAT: except -->

### Answer key
**Q42: B** — Correct: routine maintenance keeps property in its ordinarily efficient operating condition, and the safe harbor does not reach work that is a betterment, such as an addition [VERIFY: cfr26_1_263_a_3 ((i)(1))]. Why not the others: A states the 10-year expectation test for buildings; C lists typical routine maintenance activities; D describes replacement with comparable parts, which the safe harbor covers.

<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-repair-regs -->
