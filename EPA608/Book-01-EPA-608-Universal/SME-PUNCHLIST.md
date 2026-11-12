# Source-verification punch list (merged by tools/merge_sme.py)

Every factual claim in the book is checked against a primary source cached in `tools/refcache/`.
A row is cleared from a primary source, hedged in print, or cut; a recommended SME pass by a certified HVAC/R technician (user decision pending) reviews the high-risk rows (leak-rate thresholds, evacuation levels, dates).

- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.
- `sme/00-high-risk.md` section 1 holds the high-risk seeded rows (leak-rate thresholds and which rule applies, evacuation levels, small-appliance percentages, dates, penalty, exam facts).
- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.

Result codes:

| Code | Meaning |
|---|---|
| Y | supported as printed by the cited primary source |
| FIXED-CITE | tag corrected |
| FETCHED-Y | supported by a newly cached primary source |
| CHANGED | printed wording corrected |
| HEDGED | hedged in print (dated 'as of' the cached regulation text / 'confirm with your certifying program' / 'follow the manufacturer instructions'); hedge text grepped in the publish PDF |
| SME | OPEN: no primary source settles it yet (must be 0 at upload: clear, hedge or cut) |
| ESCALATE | OPEN: waiting on a controller ruling |
| N/A | moot: the claim is not printed (comment only) |

## Summary by file

| file | rows | Y | FIXED-CITE | FETCHED-Y | CHANGED | HEDGED | SME | ESCALATE | N/A |
|---|---|---|---|---|---|---|---|---|---|
| [00-front-matter.md](sme/00-front-matter.md) | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [01-exam-decoded.md](sme/01-exam-decoded.md) | 48 | 45 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| [02-ozone-climate-law.md](sme/02-ozone-climate-law.md) | 126 | 120 | 0 | 0 | 0 | 6 | 0 | 0 | 0 |
| [03-section-608-rules.md](sme/03-section-608-rules.md) | 128 | 124 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| [04-refrigerants-oils-a2l.md](sme/04-refrigerants-oils-a2l.md) | 107 | 102 | 0 | 0 | 2 | 3 | 0 | 0 | 0 |
| [05-cycle-gauges-leaks.md](sme/05-cycle-gauges-leaks.md) | 93 | 70 | 0 | 0 | 1 | 0 | 22 | 0 | 0 |
| [06-recovery-evacuation.md](sme/06-recovery-evacuation.md) | 76 | 72 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| [07-safety-cylinders-shipping.md](sme/07-safety-cylinders-shipping.md) | 84 | 78 | 0 | 0 | 2 | 4 | 0 | 0 | 0 |
| [08-type-i-small-appliances.md](sme/08-type-i-small-appliances.md) | 166 | 154 | 0 | 0 | 4 | 0 | 8 | 0 | 0 |
| [09-type-ii-leaks-repair.md](sme/09-type-ii-leaks-repair.md) | 192 | 174 | 0 | 0 | 1 | 0 | 17 | 0 | 0 |
| [10-type-ii-recovery-safety.md](sme/10-type-ii-recovery-safety.md) | 132 | 118 | 0 | 0 | 0 | 0 | 14 | 0 | 0 |
| [11-type-iii-low-pressure.md](sme/11-type-iii-low-pressure.md) | 179 | 163 | 0 | 0 | 8 | 8 | 0 | 0 | 0 |
| **total** | **1339** | **1228** | **0** | **0** | **22** | **28** | **61** | **0** | **0** |

High-risk section: 0 high-risk rows, 0 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (61; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
| 05-cycle-gauges-leaks | 68 | evaporator boils low-pressure liquid and absorbs heat (cooling occurs there); compressor raises pressure and temperature ... | SME |
| 05-cycle-gauges-leaks | 69 | heat flows from warmer to cooler, so condenser vapor must be hotter than the outdoor ... | SME |
| 05-cycle-gauges-leaks | 70 | high side = compressor outlet to metering device inlet, low side = metering device outlet ... | SME |
| 05-cycle-gauges-leaks | 71 | saturated liquid-vapor mixture has a pressure set by temperature; each refrigerant has its own P-T ... | SME |
| 05-cycle-gauges-leaks | 72 | noncondensables add their own pressure, so the reading is higher than the P-T chart value | SME |
| 05-cycle-gauges-leaks | 73 | compound gauge reads psig and in Hg vacuum on the low side; high-side gauge has ... | SME |
| 05-cycle-gauges-leaks | 74 | oil escapes with refrigerant at a leak; a short charge raises superheat | SME |
| 05-cycle-gauges-leaks | 75 | how electronic, bubble, ultrasonic, standing pressure and standing vacuum tests work | SME |
| 05-cycle-gauges-leaks | 76 | oxygen with oil under pressure can explode; compressed air adds moisture and oxygen; a nitrogen ... | SME |
| 05-cycle-gauges-leaks | 77 | heat is absorbed in the evaporator as low-pressure liquid boils | SME |
| 05-cycle-gauges-leaks | 78 | compressor raises pressure and temperature of the vapor, which stays a vapor | SME |
| 05-cycle-gauges-leaks | 79 | heat flows from warmer to cooler, so condenser vapor must be hotter than ambient air | SME |
| 05-cycle-gauges-leaks | 80 | metering device drops pressure and part of the liquid flashes, cooling the rest | SME |
| 05-cycle-gauges-leaks | 81 | condenser rejects evaporator heat plus heat of compression | SME |
| 05-cycle-gauges-leaks | 82 | low side = metering device outlet to compressor inlet; accumulator on the suction line | SME |
| 05-cycle-gauges-leaks | 83 | discharge line carries hot high-pressure vapor | SME |
| 05-cycle-gauges-leaks | 84 | accumulator protects the compressor from liquid; receiver stores high-side liquid | SME |
| 05-cycle-gauges-leaks | 85 | noncondensables raise pressure above the P-T value; R-134a is a single-component refrigerant | SME |
| 05-cycle-gauges-leaks | 86 | compound gauge reads both psig and in Hg vacuum; high-side gauge has no vacuum scale | SME |
| 05-cycle-gauges-leaks | 87 | blue low side, red high side, yellow center hose; hedged in print as a manufacturing ... | SME |
| 05-cycle-gauges-leaks | 88 | high-side pressure can exceed and damage a compound gauge | SME |
| 05-cycle-gauges-leaks | 89 | reasons against compressed air and oxygen; cylinder pressure exceeds system rating | SME |
| 08-type-i-small-appliances | 159 | a running compressor moves refrigerant toward the recovery connection and helps drive it out of ... | SME |
| 08-type-i-small-appliances | 160 | with the compressor stopped the capillary tube restricts flow, so refrigerant stays on both sides ... | SME |
| 08-type-i-small-appliances | 161 | refrigerant dissolves in compressor oil; heat and a sharp strike help release it | SME |
| 08-type-i-small-appliances | 162 | solderless piercing (line-tap, saddle) valves clamp on and pierce the tubing for temporary access | SME |
| 08-type-i-small-appliances | 163 | a mixture of two refrigerants does not follow either pure refrigerant's P-T chart line | SME |
| 08-type-i-small-appliances | 164 | some refrigerants have nearly equal saturation pressures at room temperature, so a P-T match narrows ... | SME |
| 08-type-i-small-appliances | 165 | standing pressure of a pure refrigerant with liquid present equals the chart value at that ... | SME |
| 08-type-i-small-appliances | 166 | refrigerant at an open flame or hot surface breaks down into toxic, partly corrosive products | SME |
| 09-type-ii-leaks-repair | 171 | with too little charge the liquid finishes boiling partway through the coil, so suction vapor ... | SME |
| 09-type-ii-leaks-repair | 172 | oil travels with refrigerant and is left behind at the leak point as a film ... | SME |
| 09-type-ii-leaks-repair | 173 | identify by standing pressure at a steady known temperature vs the P-T chart; air drawn ... | SME |
| 09-type-ii-leaks-repair | 174 | electronic detectors sense refrigerant but not nitrogen, which is why a trace gas is added | SME |
| 09-type-ii-leaks-repair | 175 | oxygen plus oil under pressure can ignite or explode; shop air brings oxygen and moisture | SME |
| 09-type-ii-leaks-repair | 176 | nitrogen cylinder pressure exceeds system design pressure; test no higher than the manufacturer's allowed test ... | SME |
| 09-type-ii-leaks-repair | 177 | standing pressure test procedure; pressure drop at steady temperature shows a leak but not its ... | SME |
| 09-type-ii-leaks-repair | 178 | cool sweating suction line, warm condenser discharge air and a steady oil level are normal ... | SME |
| 09-type-ii-leaks-repair | 179 | oil circulates with refrigerant and stays at the leak point as a film | SME |
| 09-type-ii-leaks-repair | 180 | missing charge runs out partway through the coil, raising superheat | SME |
| 09-type-ii-leaks-repair | 181 | standing pressure at a steady known temperature identifies the refrigerant by P-T chart | SME |
| 09-type-ii-leaks-repair | 182 | noncondensables raise standing pressure above the P-T value; short charge with liquid present still follows ... | SME |
| 09-type-ii-leaks-repair | 183 | pressurized oxygen with compressor oil is a fire and explosion hazard | SME |
| 09-type-ii-leaks-repair | 184 | a nitrogen cylinder's pressure exceeds system design pressure; nitrogen is not flammable | SME |
| 09-type-ii-leaks-repair | 185 | pressure drop at steady temperature indicates a leak | SME |
| 09-type-ii-leaks-repair | 187 | R-410A is a blend of two HFCs (HFC-32 and HFC-125, 50/50) | SME |
| 09-type-ii-leaks-repair | 191 | R-404A is a blend of HFCs (HFC-125, HFC-143a, HFC-134a) | SME |
| 10-type-ii-recovery-safety | 119 | liquid refrigerant is much denser than its vapor, so a liquid connection moves the charge ... | SME |
| 10-type-ii-recovery-safety | 120 | chilling the cylinder lowers its pressure; warming the appliance raises its pressure; ice water around ... | SME |
| 10-type-ii-recovery-safety | 121 | push leftover refrigerant into the cylinder of the refrigerant just recovered; low-loss fittings close as ... | SME |
| 10-type-ii-recovery-safety | 122 | after liquid recovery, vapor is recovered from both high and low sides | SME |
| 10-type-ii-recovery-safety | 123 | the nameplate names the refrigerant and factory charge; a retrofit tag or service record shows ... | SME |
| 10-type-ii-recovery-safety | 124 | discharge line hot high-pressure vapor; condenser vapor in, liquid out; receiver stores high-side liquid; evaporator ... | SME |
| 10-type-ii-recovery-safety | 125 | the nameplate names the refrigerant; a retrofit tag shows a conversion | SME |
| 10-type-ii-recovery-safety | 126 | a standing pressure above the chart value points to noncondensables or a different refrigerant | SME |
| 10-type-ii-recovery-safety | 127 | in a deep vacuum little gas surrounds the motor windings, insulation breaks down more easily, ... | SME |
| 10-type-ii-recovery-safety | 128 | most refrigerant vapors are heavier than air and collect in low areas; a large leak ... | SME |
| 10-type-ii-recovery-safety | 129 | oxygen under pressure reacts violently with oil; compressed air brings moisture and oxygen; a nitrogen ... | SME |
| 10-type-ii-recovery-safety | 130 | little gas around windings in deep vacuum; insulation fails more easily; arc or short | SME |
| 10-type-ii-recovery-safety | 131 | oxygen under pressure reacts violently with oil | SME |
| 10-type-ii-recovery-safety | 132 | liquid expands as it warms, so a full cylinder can over-pressurize | SME |
