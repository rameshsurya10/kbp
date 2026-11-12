<!-- drafting-notes
Chapter 12, section s5, 54 items, outline 5.I.A-5.V.F. Drafted 2026-11-03 per WRITER-BRIEF.md.
Every VERIFY names a file in tools/refcache/. New sources this chapter (tools/refcache/_pending/12-storage-distribution-inventory.json):
va_vha_directive_1761 (VHA Directive 1761, Supply Chain Management Operations, 2020: PAR, consignment, breakout room,
corrugated containers, shelf clearances, FIFO/FEFO, distribution handling, off-site transport), va_pg1812_sps_logistics_design_guide
(VA PG-18-12 design guide, rev. 2022: case cart, exchange cart, low unit of measure, breakout, 18 in from sprinklers),
ecfr_21cfr801_15 (symbols in device labeling). All plain scripted fetches; no bot check met. va_vha_directive_1116 and
osha_etool_csupply_msd are cached by other chapters (their _pending rows).
Storage clearances are printed as CDC's D&S guideline states them (and as VHA 1761 restates them); F11 may carry those
numbers with the same citations. Humidity values differ between sources (CDC D&S text, CDC environmental Table B.2,
VHA 1761), so they are printed side by side with a hedge and no item keys on a humidity value. VA-only rules (2 business
days for loaners, same-business-day returns, weekly shelf checks) are printed as one federal system's policy and no item
keys on those numbers. No fixed shelf life is printed as universal. Calculation items use only givens in their stems
plus the NIST inch-to-centimeter factor. No fictional names; roles only.
-->

# Chapter 12: Sterile Storage, Distribution and Inventory

A tray can be cleaned perfectly, packaged neatly and sterilized in a cycle that passes every check, and still reach the patient contaminated. What happens after the sterilizer door opens decides whether sterility survives: where the package sits, how often it is handled, what it rides in, and whether anyone notices the water stain on its wrapper. The second half of this chapter covers the supply side of the job: how supplies are counted, ordered, received, rotated, located, tracked and pulled back when a manufacturer recalls them.

The exam tests what a central service technician should know about storage, distribution and inventory. In practice, the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern every step. AAMI ST79, the steam sterilization standard, also addresses storage and transport; this chapter teaches from free government sources and names that standard only for reference.

## Safety in the sterile storage area (5.I.A) {#ch12-area-safety}

**Workflow.** Clean and sterile items move in one direction: from sterilization to storage, then to case cart staging, then out to the users. Soiled items never travel back through storage. A VA design guide for sterile processing departments describes exactly this one-way path. [VERIFY: va_pg1812_sps_logistics_design_guide (SPS internal workflow unidirectional; clean items to sterilization, storage, case cart staging, dispatch)] Clean and soiled supplies are also kept apart on the way out: VA supply policy forbids moving them together, and a cart that carried a soiled item is cleaned before it carries anything else. [VERIFY: va_vha_directive_1761 (Appendix I f: clean and soiled supplies never transported together)]

**The room itself.** CDC's disinfection and sterilization guideline describes sterile storage as a limited-access area with controlled temperature and humidity, and recommends a well-ventilated room that protects items from dust, moisture, insects and extremes of temperature and humidity. [VERIFY: cdc_ds_summary_recommendations (18.a well-ventilated, protection against dust, moisture, insects)] The same guideline says the temperature there can run up to 75 °F. [VERIFY: cdc_ds_sterilizing_practices (sterile storage controlled temperature, may be as high as 75°F)] Air should move from cleaner spaces to less clean ones, so sterile storage is kept at positive pressure: CDC's environmental guideline lists the air movement for sterile storage as "Out" to the adjacent area, with a minimum of 4 total air changes per hour in its ventilation table. [VERIFY: cdc_env_appendix_b_air (Table B.2, sterile storage: Out, 4 total ACH)] Humidity figures differ by source: CDC's sterilization guideline says relative humidity in sterile storage should not exceed 70%, CDC's environmental ventilation table lists 30-60%, and VA supply policy lists 20-60% with 66-75 °F for clean and sterile supply rooms. [VERIFY: cdc_ds_sterilizing_practices (RH sterile storage not exceed 70%)] [VERIFY: cdc_env_appendix_b_air (Table B.2 sterile storage RH 30-60)] [VERIFY: va_vha_directive_1761 (Appendix F 1.b: positive air flow, 20-60% humidity, 66-75 degrees F)] Your facility's engineering staff and policy set the range your department monitors; your job is to read the monitor, log the reading the way policy asks, and report a reading out of range.

**Pests and food.** Ants and cockroaches go where it is warm and damp, and CDC notes that ants can find their way into sterile packs. [VERIFY: cdc_env_services_spills (ants found in sterile packs; insects in central sterile supply)] VA policy bans food, drinks and tobacco from supply storage areas because they draw pests and encourage microbial growth. [VERIFY: va_vha_directive_1761 (Appendix F 3.a: no food, drinks or tobacco in supply storage)]

**Ergonomics.** OSHA's hospital eTool for central sterile supply describes the strain of reaching overhead to high shelves and pushing heavy carts. Its listed controls include lowering stacking shelves to shoulder height, using carts with large, low-resistance wheels and rotating workers through tasks that use different muscle groups. [VERIFY: osha_etool_csupply_msd (lower stacking shelves to shoulder height; large low-resistance wheels; rotate tasks)] In practice, store heavy trays at a height you can lift from without reaching above your shoulders, use a step stool rather than climbing shelving, and push carts rather than pull them when you can see the path ahead.

**Fire and walkways.** Sprinkler heads need room to spray. VA design and supply rules both keep stored supplies a minimum of 18 inches below sprinkler heads, and CDC links that same gap to local fire codes. [VERIFY: va_pg1812_sps_logistics_design_guide (Life Safety: supplies at least 18 inches from sprinkler heads)] [VERIFY: cdc_ds_sterilizing_practices (Storage: at least 18 inches from sprinkler heads, fire codes)] OSHA's walking-working surfaces rule, 29 CFR 1910.22, requires aisles and passageways to be kept clear and in good repair, so carts are parked out of aisles and never in front of exits, extinguishers or electrical panels. [VERIFY: osha_etool_csupply_slips (29 CFR 1910.22(a): aisles and passageways clear)]

### Practice set: storage area safety (Q1-Q4)

**Q1.** A technician notices that the sterile storage room's pressure monitor shows air flowing into the room from the corridor. Why does this matter?

A. Inward airflow dries out wrapped packs and makes their wrappers brittle over time
B. The room should pull air in so that dust stays inside the sterile storage area
C. Air direction affects staff comfort only, so it can wait for routine maintenance
D. Sterile storage is kept at positive pressure so air moves out toward less clean space

### Answer key
**Q1: D** — Correct: CDC's environmental ventilation table lists sterile storage air movement as "Out" to the adjacent area, so cleaner air pushes outward and corridor dust stays out; the technician reports the reading. [VERIFY: cdc_env_appendix_b_air (Table B.2, sterile storage: Out)] Why not the others: A invents a drying effect and misses the contamination risk of air flowing in; B describes negative pressure, which belongs to the decontamination area; C treats a contamination control as a comfort setting.

<!-- TAG: s5 | OUTLINE: 5.I.A | TEACH: ch12-area-safety -->

**Q2.** A coworker wants to keep a box of snacks on a low shelf in the sterile storage room for the night shift. What is the best response?

A. Allow it if the box is sealed and kept on the bottom shelf
B. Allow it as long as the snacks stay away from implant trays
C. Allow it if the snacks are moved out before the morning count
D. Keep food out of the room, because food draws pests to stored supplies

### Answer key
**Q2: D** — Correct: food in a supply storage area attracts insects and rodents and encourages microbial growth, and CDC notes that ants can get into sterile packs, so food stays out of the room. [VERIFY: va_vha_directive_1761 (Appendix F 3.a: no food or drinks in supply storage)] Why not the others: A still brings food and its pest risk into the room; B protects one kind of tray while pests reach every other pack; C limits the time but not the attraction to pests.

<!-- TAG: s5 | OUTLINE: 5.I.A | TEACH: ch12-area-safety -->

**Q3.** A technician restocking sterile storage must place several heavy instrument trays. Which practice best lowers the risk of a shoulder or back injury?

A. Store the heavy trays on shelves at or below shoulder height
B. Store the heavy trays on the top shelf, where they are least disturbed
C. Stack two heavy trays together so each lift is quicker
D. Climb the lower shelves to reach the top shelf faster

### Answer key
**Q3: A** — Correct: OSHA's central supply eTool names overhead reaching as a strain hazard and recommends keeping stacking shelves at shoulder height, so heavy trays go where they can be lifted without reaching overhead. [VERIFY: osha_etool_csupply_msd (lower stacking shelves to shoulder height)] Why not the others: B forces an overhead lift of the heaviest items; C doubles the weight of each lift and can crush the lower package; D turns shelving into a ladder and adds a fall hazard.

<!-- TAG: s5 | OUTLINE: 5.I.A | TEACH: ch12-area-safety -->

**Q4.** During a busy morning, a loaded case cart is parked in front of the storage room's fire extinguisher. What should a technician do?

A. Leave it, because the cart will be dispatched within the hour
B. Hang a note on the cart telling others where the extinguisher is
C. Move the cart so the aisle and the extinguisher are clear
D. Turn the cart sideways so a person can squeeze past it

### Answer key
**Q4: C** — Correct: OSHA requires aisles and passageways to be kept clear of obstructions, and fire equipment has to be reachable at once, so the cart is moved now. [VERIFY: osha_etool_csupply_slips (29 CFR 1910.22(a): aisles and passageways clear)] Why not the others: A leaves the extinguisher blocked for an hour; B describes the hazard instead of removing it; D still narrows the path and blocks the equipment.

<!-- TAG: s5 | OUTLINE: 5.I.A | TEACH: ch12-area-safety -->

## Shelving and storage requirements (5.III.D) {#ch12-shelving}

Where a package sits on the shelf decides how much dust, moisture and handling it meets. CDC's disinfection and sterilization guideline gives the clearances for sterile supplies: 8 to 10 inches from the floor, 5 inches from the ceiling, 18 inches from a sprinkler head, and 2 inches from outside walls. [VERIFY: cdc_ds_sterilizing_practices (Storage: floor 8 to 10 inches, ceiling 5 inches, sprinkler 18 inches, outside walls 2 inches)] Each gap has a reason: the floor gap lets the floor be cleaned and keeps packs above splashes from mopping; the ceiling and sprinkler gaps let air circulate and let sprinklers work; and the outside-wall gap keeps packs off a surface where condensation can form. VA supply policy restates the same numbers and adds that the lowest shelf must be solid. [VERIFY: va_vha_directive_1761 (Appendix F 2.b: eight inches floor, solid lowest shelf, five inches ceiling, 18 inches sprinkler, two inches exterior walls)] Your facility's policy and local fire code may set more than these minimums.

Figure F11 shows these clearances on two shelving units.

![Figure F11. Sterile storage clearances: 8 to 10 inches from the floor, 5 inches from the ceiling, 18 inches from a sprinkler head and 2 inches from an outside wall, with a solid bottom shelf (CDC).](../figures/src/f11-storage-clearances.svg "Figure F11"){width=6.5in}

*Figure: original illustration by the author.*

**Water is the enemy.** CDC says not to store sterile supplies under sinks or anywhere they could get wet, because a wet sterile item is considered contaminated: moisture carries microorganisms from air and surfaces into the package. [VERIFY: cdc_ds_sterilizing_practices (Storage: not under sinks; wet items considered contaminated)] VA policy also requires dry, nonabsorbent, easily cleaned shelving, bans bare wood shelves and never allows supplies directly on the floor. [VERIFY: va_vha_directive_1761 (Appendix F 2.e-g: shelving dry, nonabsorbent, no bare wood, never on floor)]

**Closed or open shelving.** CDC calls closed or covered cabinets the ideal and still accepts open shelving for sterile storage. [VERIFY: cdc_ds_sterilizing_practices (Storage: closed or covered cabinets ideal, open shelving may be used)] Whichever your department uses, keep traffic low and keep the room clean.

**Weight and crush.** CDC says to store sterile items so their packaging is not punctured or bent. [VERIFY: cdc_ds_summary_recommendations (18.b packaging not compromised, punctured, bent)] Do not stack heavy trays on top of each other or on top of peel pouches, do not cram packs into a bin so tightly that pulling one tears another, and never bundle packages with rubber bands, tape or clips. [VERIFY: va_vha_directive_1761 (Appendix I b: no rubber bands, paper clips or tape)]

### Practice set: shelving and clearances (Q5-Q8)

**Q5.** According to CDC's disinfection and sterilization guideline, how far must sterile supplies be kept from sprinkler heads at a minimum?

A. 5 in
B. 10 in
C. 18 in
D. 24 in

### Answer key
**Q5: C** — Correct: CDC sets 18 inches as the minimum gap between supplies and a sprinkler head, matching local fire codes, and VA design rules repeat the figure. [VERIFY: cdc_ds_sterilizing_practices (Storage: at least 18 inches from sprinkler heads)] Why not the others: A is the general ceiling clearance, which does not apply right under a sprinkler head; B falls within the floor clearance range; D is more than the guideline's stated minimum, not the figure it gives.

<!-- TAG: s5 | OUTLINE: 5.III.D | TEACH: ch12-shelving -->

**Q6.** A shelving unit stands in a room with no sprinkler head above it. Under CDC's guideline, how much space should be left between the top of the stored supplies and the ceiling?

A. 2 in
B. 5 in
C. 8 in
D. 18 in

### Answer key
**Q6: B** — Correct: CDC lists 5 inches from the ceiling where no sprinkler head is near, which lets air circulate over the top shelf. [VERIFY: cdc_ds_sterilizing_practices (Storage: ceiling 5 inches unless near a sprinkler head)] Why not the others: A is the outside-wall clearance; C is the low end of the floor clearance; D is the clearance from a sprinkler head, which this room does not have.

<!-- TAG: s5 | OUTLINE: 5.III.D | TEACH: ch12-shelving -->

**Q7.** A storage plan drawn in metric units must show the 18 in clearance below sprinkler heads. Using 1 in = 2.54 cm, what is that clearance in centimeters?

A. 20.54 cm
B. 39.6 cm
C. 45.72 cm
D. 59.04 cm

### Answer key
**Q7: C** — Correct: multiply inches by 2.54, so 18 x 2.54 = 45.72 cm. [VERIFY: nist_us_to_metric (inch to centimeter, multiply by 2.54)] [VERIFY: cdc_ds_sterilizing_practices (Storage: 18 inches from sprinkler head)] Why not the others: A adds 2.54 to 18 instead of multiplying; B uses 2.2, the kilogram-to-pound factor, as 18 x 2.2 = 39.6; D uses 3.28, the meter-to-foot factor, as 18 x 3.28 = 59.04.

<!-- TAG: s5 | OUTLINE: 5.III.D | TEACH: ch12-shelving -->

**Q8.** A unit wants to keep a small stock of sterile dressing packs in the cabinet under its handwashing sink. What should the technician advise?

A. Store them there if the cabinet door closes tightly
B. Store them there if the packs are placed in a plastic bin
C. Store them there if each pack is checked weekly for stains
D. Store them somewhere else, because packs there can become wet

### Answer key
**Q8: D** — Correct: CDC says not to keep sterile supplies under sinks or anywhere they could get wet, because a wet sterile item is considered contaminated. [VERIFY: cdc_ds_sterilizing_practices (Storage: not under sinks; wet items contaminated)] Why not the others: A does not stop a leaking drain from soaking the packs; B can hold water against the packs instead of keeping it out; C finds damage after it has happened instead of preventing it.

<!-- TAG: s5 | OUTLINE: 5.III.D | TEACH: ch12-shelving -->

## Shelf life: event-related and time-related (5.III.B) {#ch12-shelf-life}

How long does a sterile package stay sterile? Early studies tied the answer to the wrapper material, and some hospitals still date every pack with an expiration date. This is **time-related** shelf life. Many hospitals have moved to **event-related** shelf life instead: the item is treated as sterile until something happens to it, such as a tear, a wet spot or a broken seal. [VERIFY: cdc_ds_sterilizing_practices (Storage: time-related vs event-related shelf-life practice)] CDC cites study data supporting the event-related approach and concludes that contamination is event-related and becomes more likely the more an item is handled. [VERIFY: cdc_ds_sterilizing_practices (Storage: contamination event-related, increases with handling)] The VA requires event-related sterility in all of its medical centers. [VERIFY: va_vha_directive_1116 (5.c event-related sterility guidelines must be used)]

What affects shelf life? CDC names five influences: how good the wrap is, how and where the item is stored, how it travels, how often hands touch it, and events like wetting that breach the package. [VERIFY: cdc_ds_summary_recommendations (18.d shelf life depends on wrapper, storage, transport, handling, moisture)] It also lists contributors in the environment: the dirt load in the room, air currents, foot traffic, where the item sits, humidity, insects and vermin, flooding, crowding, open versus closed shelving, temperature and the wrap itself. [VERIFY: cdc_ds_sterilizing_practices (Storage: event-related factors list)]

**The two rules in practice.**

- Under event-related storage, a package can be used indefinitely unless its packaging is compromised. [VERIFY: cdc_ds_summary_recommendations (18.d used indefinitely unless packaging compromised)]
- Under time-related storage, the pack is labeled with an expiration date when it is sterilized, and once that date passes the pack is reprocessed. [VERIFY: cdc_ds_summary_recommendations (18.g label expiration date; reprocess once expired)]
- Either way, check each package before use. If it is torn, wet or punctured, it is repackaged and reprocessed before use. [VERIFY: cdc_ds_summary_recommendations (18.e-f evaluate before use; repack and reprocess if torn, wet, punctured)]
- A commercially sterile item from a manufacturer carries the manufacturer's expiration date when it has one; a technician does not extend it.

**Dropped packages.** CDC says to inspect any package dropped on the floor for damage to its wrapping, and to its contents as well when they are breakable. A package heat-sealed in impervious plastic with its seal still intact is considered not contaminated. [VERIFY: cdc_ds_sterilizing_practices (Storage: dropped package inspected; heat-sealed impervious plastic intact not contaminated)] VA supply policy adds that a dropped item whose wrapping is torn, punctured, wet or soiled comes out of storage. [VERIFY: va_vha_directive_1761 (Appendix I c: fallen items inspected; wet, soiled, torn removed)] A woven or paper wrapper that hits a wet or dirty floor, or any package with visible damage, follows your department's policy, which usually means it returns for reprocessing.

**Dust covers.** CDC reports that heat-sealed plastic peel pouches and wrapped packs sealed in a 3-mil polyethylene overwrap after sterilization have been reported to remain sterile up to 9 months after processing, and that the overwrap is used to extend shelf life for items used infrequently. [VERIFY: cdc_ds_sterilizing_practices (Storage: 3-mil polyethylene overwrap, as long as 9 months)] That is a reported finding, not a universal shelf life; your department's policy decides how dust covers are used and how long items are kept.

### Practice set: shelf life (Q9-Q12)

**Q9.** A department uses event-related shelf life. A wrapped tray has sat on a closed shelf for many months, and its wrapper, tape and indicator are intact and dry. What is its status?

A. Expired, because wrapped trays lose sterility after a set number of days
B. Usable after a new biological indicator is run on the tray
C. Usable, because nothing has compromised its packaging
D. Usable once it is resterilized before it goes to the OR

### Answer key
**Q9: C** — Correct: under event-related storage CDC says a packaged sterile item can be used indefinitely unless its packaging is compromised, and nothing has happened to this one. [VERIFY: cdc_ds_summary_recommendations (18.d used indefinitely unless packaging compromised)] Why not the others: A applies a time-related rule the department does not use; B confuses load monitoring with storage, since a biological indicator tests a sterilization cycle, not a stored pack; D reprocesses an intact pack for no reason and adds wear and handling.

<!-- TAG: s5 | OUTLINE: 5.III.B | TEACH: ch12-shelf-life -->

**Q10.** Which statement best describes event-related shelf life?

A. Every pack expires on a fixed date that is chosen by its wrapper type
B. A pack is safe until the end of the month in which it was processed
C. A pack is safe as long as its chemical indicator has changed color
D. A pack stays sterile until an event such as a tear compromises it

### Answer key
**Q10: D** — Correct: CDC describes event-related practice as treating the product as sterile until an event, such as a tear, wetting or a broken seal, contaminates it. [VERIFY: cdc_ds_sterilizing_practices (Storage: event-related practice, tear, wet, seal broken)] Why not the others: A describes time-related dating; B invents a calendar rule found in neither practice; C confuses a processing indicator with proof that the package stayed intact in storage.

<!-- TAG: s5 | OUTLINE: 5.III.B | TEACH: ch12-shelf-life -->

**Q11.** A peel pouch heat-sealed in impervious plastic slides off a shelf onto a dry floor. The seal is intact and the pouch is undamaged. What does CDC's guideline say about it?

A. It must be reprocessed, because any contact with the floor ends sterility
B. It must be opened and the contents inspected before it goes back on the shelf
C. It can be considered not contaminated after it is inspected
D. It must be thrown away, because floor contact cannot be undone

### Answer key
**Q11: C** — Correct: CDC says a dropped package is inspected, and one heat-sealed in impervious plastic with its seal intact is considered not contaminated; undamaged plastic packages need not be reprocessed. [VERIFY: cdc_ds_sterilizing_practices (Storage: heat-sealed impervious plastic intact not contaminated)] Why not the others: A ignores the guideline's exception for intact impervious plastic; B opens a sterile package and destroys the barrier being checked; D wastes an item that the guideline says is still usable.

<!-- TAG: s5 | OUTLINE: 5.III.B | TEACH: ch12-shelf-life -->

**Q12.** A department uses time-related shelf life. A technician finds a wrapped pack whose labeled expiration date passed last week. The wrapper looks fine. What should happen to it?

A. Return it to the shelf, because an intact wrapper overrides the date
B. Pull it and send it for reprocessing
C. Write a new date on the label one month later
D. Keep it for emergencies only, where an expired pack is allowed

### Answer key
**Q12: B** — Correct: under time-related storage CDC says to label the pack with an expiration date at sterilization and reprocess it once that date passes. [VERIFY: cdc_ds_summary_recommendations (18.g once this date expires, reprocess)] Why not the others: A applies the event-related rule to a department that dates its packs; C changes a record instead of reprocessing the item; D sends an expired pack to the patients who can least afford a failure.

<!-- TAG: s5 | OUTLINE: 5.III.B | TEACH: ch12-shelf-life -->

## Stock rotation and finding items (5.III.A, 5.III.C) {#ch12-rotation}

**First in, first out.** Stock rotation uses the oldest stock first, so nothing sits at the back of the shelf until it expires. VA policy requires sterile reusable devices to be rotated first in, first out (FIFO) and inspected for package integrity before they are distributed. [VERIFY: va_vha_directive_1116 (5.d first in, first out; inspect package integrity before distribution)] For items that carry expiration dates, VA supply policy uses **first-expired, first-out (FEFO)**: the item that expires soonest goes first, even if it arrived later. [VERIFY: va_vha_directive_1761 (Appendix F 3.g FIFO; FEFO for items with expiration dates)] A simple habit makes rotation work: put new stock behind or beneath the old (load from the back), and pull from the front. VA policy describes pulling from the front and stocking from the back as one acceptable way to support FIFO. [VERIFY: va_vha_directive_1761 (Appendix F 3.g pull from front, stock from back)]

**Item locators.** Every item needs a home. A locator system assigns each item a fixed location (room, aisle, shelf and bin) and records that location in a list, a card file or the inventory computer, so any technician can find any item and can see at a glance when a bin is low. VA supply policy requires barcode labels at each item's storage location showing the item number, a short description, the stock levels and the unit of issue, and a locator list where a label cannot be fixed. [VERIFY: va_vha_directive_1761 (Appendix D 4: barcode labels at storage location; locator list)] Instrument sets and carts get locations too: a set's location on a shelf or cart lets the team find it fast for an urgent case.

The **unique device identifier (UDI)** helps identify the exact product in a location. FDA's UDI rule requires labelers to put a UDI on device labels and packages, and to mark it directly on a reusable device that is reprocessed between uses. [VERIFY: fda_udi_basics (UDI on labels and packages; direct mark on reprocessed multi-use devices)] Chapter 8 and the next section explain how to read one.

### Practice set: rotation and location (Q13-Q17)

**Q13.** A technician restocks a bin of sterile pouches. Twelve pouches are already in the bin and twenty new ones have arrived. How should the new pouches be placed?

A. On top of the old ones, so the new stock is easy to see
B. In a separate bin, to be used after the old bin runs out completely
C. Behind the old ones, so the older pouches are used first
D. Mixed in at random, so both batches are used at the same rate

### Answer key
**Q13: C** — Correct: first in, first out means the oldest stock is used first, so new stock goes behind or under the old and users pull from the front. [VERIFY: va_vha_directive_1761 (Appendix F 3.g FIFO, stock beginning left, back)] Why not the others: A puts the newest pouches where users grab first, so the old ones age at the bottom; B splits one item across two locations and invites users to open the wrong bin; D leaves some old pouches at the back indefinitely.

<!-- TAG: s5 | OUTLINE: 5.III.C | TEACH: ch12-rotation -->

**Q14.** Two lots of the same sterile catheter are on the shelf. Lot 1 arrived first and expires in 18 months. Lot 2 arrived last week and expires in 4 months. Under first-expired, first-out, which should be used first?

A. Lot 1, because it arrived first
B. Whichever lot is easiest to reach on the shelf
C. Lot 2, because it expires sooner
D. Equal numbers from each lot each day

### Answer key
**Q14: C** — Correct: for items with expiration dates VA supply policy rotates first-expired, first-out, so the lot that expires soonest is used first, whatever its arrival date. [VERIFY: va_vha_directive_1761 (Appendix F 3.g FEFO for items with expiration dates)] Why not the others: A applies arrival order when the expiration dates point the other way, so Lot 2 would expire on the shelf; B leaves rotation to chance; D slows the use of the short-dated lot and still risks losing it.

<!-- TAG: s5 | OUTLINE: 5.III.C | TEACH: ch12-rotation -->

**Q15.** What is the main purpose of stock rotation in sterile storage?

A. To move each item to a new shelf once a month
B. To use older stock before newer stock
C. To keep the heaviest items closest to the floor
D. To spread each item across several locations

### Answer key
**Q15: B** — Correct: VA supply policy describes FIFO as rotating stock so older supplies are used before newer ones, which prevents unnecessary outdates and their cost. [VERIFY: va_vha_directive_1761 (Appendix F: rotation prevents unnecessary outdates; FIFO older supplies used first)] Why not the others: A moves items without controlling which ones are used first; C describes safe placement for lifting, not rotation; D breaks the one-location rule that lets staff find and count items.

<!-- TAG: s5 | OUTLINE: 5.III.C | TEACH: ch12-rotation -->

**Q16.** A new technician cannot find a requested sterile item. Which tool should tell the technician where it is kept?

A. The sterilizer load record for the day
B. The supplier's packing slip from the last delivery
C. The department's shift schedule
D. The department's item locator list or inventory system

### Answer key
**Q16: D** — Correct: an item locator system records each item's assigned location, and VA supply policy requires location labels or a locator list in the storage area. [VERIFY: va_vha_directive_1761 (Appendix D 4.c locator list available in storage location)] Why not the others: A lists what was in a sterilizer load, not where stock is kept; B shows what arrived, not where it was put away; C shows who is working, not where items are.

<!-- TAG: s5 | OUTLINE: 5.III.A | TEACH: ch12-rotation -->

**Q17.** Which feature of a storage location label lets a technician scan the item and see its stock levels in the inventory system?

A. A handwritten date
B. The color of the bin
C. A barcode printed on the label
D. The name of the person who stocked it

### Answer key
**Q17: C** — Correct: VA supply policy requires computerized barcode labels at item locations, carrying the item number, description, stock levels and unit of issue for scanning. [VERIFY: va_vha_directive_1761 (Appendix D 4.a-b barcode labels; stock level, unit of issue)] Why not the others: A records a date, not an identity a system can read; B is not machine-readable and carries no item data; D records a person, not the item.

<!-- TAG: s5 | OUTLINE: 5.III.A | TEACH: ch12-rotation -->

## Replenishment, ordering and shortages (5.II.A, 5.II.B, 5.II.D) {#ch12-replenish}

Supplies reach the units through a few common systems. Many departments use more than one.

- **PAR level.** A periodic automatic replacement (PAR) level is the amount of an item a location should hold for a set period. When stock falls below that level, it is restocked automatically. [VERIFY: va_vha_directive_1761 (3.w PAR level inventory system definition)] The restock amount is the PAR level minus what is on hand. If a unit's PAR for a dressing is 30 and 18 are on the shelf, the order is 30 - 18 = 12.
- **Exchange cart.** A unit holds a fully stocked cart. On a set schedule, a second, freshly stocked cart replaces it, and the used cart goes back to be counted and restocked. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: Exchange Cart Replenishment, predetermined schedules)]
- **Requisition.** The unit orders what it needs, when it needs it, on a paper or electronic request. The VA design guide calls this demand-based requisition. [VERIFY: va_pg1812_sps_logistics_design_guide (Logistics: demand-based requisitions)]
- **Low (logical) unit of measure.** Vendors deliver products in ready-to-use quantities straight to the user area, part of a just-in-time supply model. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: Logical Unit of Measure, ready-to-use format, just in time)]

**Stock and non-stock items.** A stock item is kept on hand with a reorder point; a non-stock item is not kept on the shelf and is ordered when needed. [VERIFY: va_vha_directive_1761 (Appendix D 1: stock vs nonstock items)]

**Ordering and unit of measure.** Orders may be entered in a computer system or written on a manual form. Computer systems can generate a replenishment order by comparing on-hand counts with set levels; VA policy has inventory managers use that automatic option. [VERIFY: va_vha_directive_1761 (Appendix D 3.c auto-generation of orders against preset levels)] Whichever method you use, the **unit of measure** must be right. A product may be sold by the each, the box or the case. A box of 12 is one unit of "box" and 12 units of "each". Ordering 5 when the system's unit is "case" instead of "each" can bring in dozens of times what the unit needed. Before you order, confirm the unit of measure on the item record and convert: a request for 48 each of an item packed 12 to a box is 48 / 12 = 4 boxes.

**Shortages and substitutes.** Outages happen: a manufacturer back order, a recall, a spike in use. When an item runs short, tell your supervisor and the users who depend on it as early as possible, record what is missing, and follow your department's process. A substitute product is chosen by the people authorized to approve it (often the supervisor with the clinical users, and for some products a committee); a technician does not swap in a different product on their own, because a substitute may differ in size, material or IFU.

### Practice set: replenishment and ordering (Q18-Q25)

**Q18.** Which system sets a target quantity for each item at a location and restocks it automatically when stock falls below that level?

A. Exchange cart system
B. PAR level system
C. Requisition system
D. Case cart system

### Answer key
**Q18: B** — Correct: VA supply policy defines a PAR level system as one that sets the minimum stock for a period and replenishes automatically when stock falls below it. [VERIFY: va_vha_directive_1761 (3.w PAR level inventory system)] Why not the others: A swaps a whole stocked cart on a schedule instead of topping up to a level; C waits for the unit to request items; D assembles supplies for one procedure, not a location's stock.

<!-- TAG: s5 | OUTLINE: 5.II.A | TEACH: ch12-replenish -->

**Q19.** A unit's PAR level for a sterile dressing kit is 40. During the restock round, a technician counts 13 on the shelf. How many kits should be brought up?

A. 27 each
B. 40 each
C. 53 each
D. 80 each

### Answer key
**Q19: A** — Correct: the restock amount is the PAR level minus the count on hand, 40 - 13 = 27 kits. [VERIFY: va_vha_directive_1761 (3.w PAR replenishment when below level)] Why not the others: B brings a full PAR on top of the 13 already there; C adds the count to the PAR instead of subtracting it; D doubles the PAR level.

<!-- TAG: s5 | OUTLINE: 5.II.B | TEACH: ch12-replenish -->

**Q20.** On a fixed schedule, a technician wheels a fully stocked supply cart to a nursing unit and takes the unit's partly used cart back to be counted and refilled. Which system is this?

A. Requisition system
B. Just-in-time vendor delivery
C. Periodic automatic replacement by shelf count
D. Exchange cart system

### Answer key
**Q20: D** — Correct: in an exchange cart system, a restocked cart replaces the one in use on a predetermined schedule, and the used cart is refilled back in the department. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: Exchange Cart Replenishment)] Why not the others: A depends on the unit placing an order; B sends vendor deliveries to the user area instead of swapping carts; C refills the unit's own shelves to a level rather than replacing the whole cart.

<!-- TAG: s5 | OUTLINE: 5.II.A | TEACH: ch12-replenish -->

**Q21.** An OR needs 60 each of a sterile sponge pack. The item record shows the pack is ordered by the box, with 12 each per box. How many boxes should be ordered?

A. 3 boxes
B. 4 boxes
C. 5 boxes
D. 12 boxes

### Answer key
**Q21: C** — Correct: convert each to boxes, 60 / 12 = 5 boxes. Why not the others: A brings in 36 each, short of the need; B brings in 48 each, still short; D orders the per-box count as the number of boxes, 144 each.

<!-- TAG: s5 | OUTLINE: 5.II.B | TEACH: ch12-replenish -->

**Q22.** A clinic does not keep a stock cart. Its staff send a request to central supply whenever they need items. Which system is this?

A. Exchange cart system
B. Requisition system
C. PAR level system
D. Consignment system

### Answer key
**Q22: B** — Correct: a requisition system is demand-based, so the user orders what it needs when it needs it. [VERIFY: va_pg1812_sps_logistics_design_guide (Logistics: demand-based requisitions)] Why not the others: A swaps stocked carts on a schedule; C restocks automatically to a set level; D describes who owns the stock, not how the clinic orders it.

<!-- TAG: s5 | OUTLINE: 5.II.A | TEACH: ch12-replenish -->

**Q23.** A technician enters an order for "6" of an item without checking the item record. The record's unit of measure is "case," with 24 boxes per case, but the unit needed 6 boxes. What went wrong?

A. The order quantity should have been rounded up to the next case
B. The PAR level was set too low for the unit
C. The vendor shipped the wrong product
D. The technician did not confirm the unit of measure before ordering

### Answer key
**Q23: D** — Correct: the same number means very different amounts by the each, the box or the case, so the unit of measure is confirmed on the item record before an order goes in. Why not the others: A adds even more stock to an order that is already 24 times too large; B blames the stock level for a data-entry error; C blames the vendor for shipping exactly what was ordered.

<!-- TAG: s5 | OUTLINE: 5.II.B | TEACH: ch12-replenish -->

**Q24.** While restocking, a technician finds that a sterile drape used by labor and delivery is on manufacturer back order and the shelf is nearly empty. What should the technician do first?

A. Tell the supervisor and the affected unit right away
B. Wait to see whether the next delivery includes the drape
C. Order a similar drape from a different vendor on the technician's own authority
D. Move the last few drapes to another unit that uses more of them

### Answer key
**Q24: A** — Correct: an outage is communicated early to the supervisor and the users who depend on the item, so a plan can be made before the shelf is empty. Why not the others: B loses the time the users need to plan; C makes a substitution decision that belongs to the people authorized to approve products; D shifts the shortage to labor and delivery without telling anyone.

<!-- TAG: s5 | OUTLINE: 5.II.D | TEACH: ch12-replenish -->

**Q25.** An approved substitute is being considered for a sterile item on back order. What makes a technician's role here appropriate?

A. Sharing product facts and following the approvers' decision
B. Choosing the substitute that looks most similar on the shelf
C. Taking the lowest-priced product the vendor offers that week
D. Asking the vendor's sales representative to decide

### Answer key
**Q25: A** — Correct: a substitute may differ in size, material or IFU, so the technician supplies information and follows the decision of the people authorized to approve products. Why not the others: B judges a product by its look instead of its specifications; C lets price stand in for clinical fit; D hands the decision to someone with a sales interest.

<!-- TAG: s5 | OUTLINE: 5.II.D | TEACH: ch12-replenish -->

## Identifying products (5.II.C) {#ch12-product-id}

Several labels on the same box can identify a product, and each does a different job.

- **Catalog number.** The manufacturer's number for one product version, often called the reference or model number.
- **Item number.** Your facility's own number for the product in its inventory system. VA supply policy keeps item numbers and descriptions in an item master file, and prints the item number on each location label. [VERIFY: va_vha_directive_1761 (3.q Item Master File: item description, packaging, manufacturer information)]
- **Description.** The plain-words name, size and type. Read it with the numbers: two products can share a description and differ in size.
- **UDI.** FDA's unique device identifier has two parts: a fixed device identifier (DI) for the labeler and the model or version, and a variable production identifier (PI) that can carry the lot or batch number, serial number, expiration date and manufacture date. [VERIFY: fda_udi_basics (DI fixed portion; PI lot, serial, expiration, manufacture date)] The UDI appears in plain text and in a machine-readable form such as a barcode, and dates on device labels follow a year-month-day format (YYYY-MM-DD). [VERIFY: fda_udi_basics (plain-text and AIDC forms; dates YYYY-MM-DD)] 21 CFR 801.20 requires the label of every medical device, and every device package, to bear a UDI, unless an exception applies. [VERIFY: ecfr_21cfr801_20 ((a) label and package bear UDI; (b) exceptions)]
- **Symbols.** Labels use symbols for things like "do not reuse," "use by" and "sterile." Under 21 CFR 801.15, a symbol may appear with explanatory text beside it, or alone if it comes from an FDA-recognized or standards-developed symbol set and is explained in a symbols glossary in the device's labeling. [VERIFY: ecfr_21cfr801_15 ((c)(1)(i) symbol with adjacent text, or standalone with symbols glossary)] When you do not know a symbol, look it up in the product's glossary or IFU; never guess.

### Practice set: product identification (Q26-Q27)

**Q26.** On a device label's unique device identifier (UDI), which part tells you who labeled the device and which model or version it is?

A. The production identifier
B. The device identifier
C. The lot number
D. The expiration date

### Answer key
**Q26: B** — Correct: FDA describes the device identifier as the mandatory, fixed part of the UDI, naming the labeler and the device's model or version. [VERIFY: fda_udi_basics (Device identifier, mandatory fixed portion)] Why not the others: A is the variable part that carries production data such as lot and dates; C is one possible element of the production identifier; D is another production identifier element, not the model.

<!-- TAG: s5 | OUTLINE: 5.II.C | TEACH: ch12-product-id -->

**Q27.** A technician sees an unfamiliar symbol, with no text beside it, on a sterile device package. What is the best way to learn what it means?

A. Assume it means the same as the closest familiar symbol
B. Look it up in the product's symbols glossary or IFU
C. Ask the vendor's courier who delivered the box
D. Ignore it, because symbols are meant for the manufacturer

### Answer key
**Q27: B** — Correct: under 21 CFR 801.15 a symbol shown without adjacent text is explained in a symbols glossary included with the device labeling, so the technician looks it up there. [VERIFY: ecfr_21cfr801_15 ((c)(1)(i) symbols glossary in labeling)] Why not the others: A risks misreading a warning such as single use or a storage limit; C asks someone with no knowledge of the labeling; D ignores labeling meant for the user.

<!-- TAG: s5 | OUTLINE: 5.II.C | TEACH: ch12-product-id -->

## Receiving, break-out and package inspection (5.II.E, 5.II.F) {#ch12-receiving}

**Break-out.** Shipping cartons travel through trucks, docks and warehouses, and they carry that dust and debris with them. VA supply policy defines a **breakout room** as the work area where items come out of their original shipping containers, are inspected, and then move into the supply storage room, so dust and debris stay behind. [VERIFY: va_vha_directive_1761 (3.c Breakout Room definition)] The same policy bans outside shipping and corrugated cartons for storage in clean and sterile storerooms, and treats external shipping cartons as contaminated, keeping them away from individual clean or sterile items. [VERIFY: va_vha_directive_1761 (Appendix F 3.c corrugated not used for storage; 4.a(6) external cartons considered contaminated)] VA's design guide places a receiving breakout and inspection room at the entry to sterile processing for the same reason. [VERIFY: va_pg1812_sps_logistics_design_guide (Receiving Breakout and Inspection Room: removal of outer packaging)] The rule of thumb: the shipping carton stops at break-out; only the product in its own packaging (or in a clean bin) goes on.

**Order reconciliation.** As items are unpacked, compare what arrived with the packing slip and the purchase order: right item, right catalog number, right quantity and unit of measure, and nothing missing or extra. Record the receipt in the inventory system and report any mismatch, short shipment or damage the way your department directs.

**Package inspection.** Check every incoming sterile package before it goes on the shelf, and again before it is issued. VA policy requires a visual check of package integrity before sterile items are distributed and used. [VERIFY: va_vha_directive_1116 (5.d packages visibly inspected for integrity prior to distribution)] Look for:

- **Integrity:** tears, punctures, crushed corners, broken or open seals, and water stains. A torn, wet or punctured package is not used. [VERIFY: cdc_ds_summary_recommendations (18.e-f torn, wet or punctured: repack and reprocess)]
- **Expiration date:** a commercially sterile item past its date is pulled, not shelved.
- **Manufacturing date and lot:** recorded where your process calls for it, because lot numbers are what a recall notice lists.

A damaged commercial product is set aside and handled as your department directs (often returned to the vendor for credit); it is never "fixed" with tape.

### Practice set: receiving and inspection (Q28-Q33)

**Q28.** A delivery of sterile catheters arrives in corrugated shipping cartons. Where should the cartons be removed?

A. On the sterile storage shelves, as each catheter is put away
B. In the decontamination area, where the cartons can be cleaned
C. In the break-out area, before clean or sterile storage
D. At the unit, after the cartons are delivered to the users

### Answer key
**Q28: C** — Correct: a breakout room is where items come out of their shipping containers and are inspected before moving into supply storage, so carton dust and debris stay out. [VERIFY: va_vha_directive_1761 (3.c Breakout Room)] Why not the others: A brings the cartons, and their dust, into sterile storage; B sends clean product into the soiled side of the department; D carries the cartons through the clean supply chain all the way to patient areas.

<!-- TAG: s5 | OUTLINE: 5.II.E | TEACH: ch12-receiving -->

**Q29.** Space is tight, so a coworker suggests keeping sterile supplies in their original shipping boxes on the sterile storage shelves. What is the main problem?

A. Shipping boxes are too heavy for most shelving
B. Shipping boxes block the item labels from view
C. Shipping boxes make counting slower during inventory
D. Shipping boxes carry outside dust and contamination

### Answer key
**Q29: D** — Correct: VA supply policy treats external shipping cartons as contaminated and bans them for storage in clean and sterile storerooms. [VERIFY: va_vha_directive_1761 (Appendix F 3.c; 4.a(6) external cartons contaminated)] Why not the others: A is not the reason, since an empty carton is light; B is an inconvenience, not the infection risk; C names a workflow cost and misses the contamination.

<!-- TAG: s5 | OUTLINE: 5.II.E | TEACH: ch12-receiving -->

**Q30.** While unpacking an order, a technician finds 8 boxes of a sterile item. The packing slip and purchase order both list 10. What should the technician do?

A. Receive all 10 in the system, since the vendor will send the rest
B. Record the 8 received and report the shortage
C. Reject the whole delivery and send it back
D. Change the purchase order to 8 so the records match

### Answer key
**Q30: B** — Correct: order reconciliation compares what arrived with the packing slip and purchase order, records what was really received, and reports any difference. Why not the others: A records stock that is not on the shelf, so counts will be wrong; C refuses usable product over a short shipment; D rewrites the order to hide the shortage.

<!-- TAG: s5 | OUTLINE: 5.II.E | TEACH: ch12-receiving -->

**Q31.** During receiving, a technician finds a sterile pouch with a corner seal that has peeled open. The product inside looks new. What should happen?

A. Reseal the corner with tape and shelve the pouch
B. Shelve it, because the product inside looks undamaged
C. Use it first, before the seal opens further
D. Set it aside as damaged, per department process

### Answer key
**Q31: D** — Correct: a package whose integrity is compromised is not used, so the pouch is set aside and handled as the department directs. [VERIFY: cdc_ds_summary_recommendations (18.e-f pack not used if integrity compromised)] Why not the others: A hides the breach instead of restoring sterility; B judges sterility by the look of the contents; C sends a compromised package to a patient sooner.

<!-- TAG: s5 | OUTLINE: 5.II.F | TEACH: ch12-receiving -->

**Q32.** Which check is part of inspecting an incoming commercially sterile package?

A. Weighing the package against the catalog weight
B. Opening a sample package to see whether the contents are sterile
C. Running a chemical indicator through with the package
D. Checking the package for damage and confirming its expiration date

### Answer key
**Q32: D** — Correct: incoming sterile packages are checked for integrity, such as tears, punctures, wetness and open seals, and for the expiration date before they are shelved. [VERIFY: cdc_ds_summary_recommendations (18.e evaluate packages for loss of integrity)] Why not the others: A is not a receiving check for sterile goods; B destroys the sterility it claims to test; C confuses sterilizer monitoring with receiving inspection.

<!-- TAG: s5 | OUTLINE: 5.II.F | TEACH: ch12-receiving -->

**Q33.** Why does a technician record the lot number from incoming sterile products where the department's process requires it?

A. It shows how many units are packed inside one box
B. It shows who delivered the product
C. It lets the department find recalled items
D. It sets the product's PAR level

### Answer key
**Q33: C** — Correct: a lot or batch number is part of the UDI production identifier, and it is how a recall notice identifies the affected product. [VERIFY: fda_udi_basics (PI includes lot or batch number)] Why not the others: A is the unit of measure, not the lot; B is a delivery record; D is a stocking decision, not a lot identity.

<!-- TAG: s5 | OUTLINE: 5.II.F | TEACH: ch12-receiving -->

## Distribution systems (5.IV.A) {#ch12-distribution}

Distribution gets the right items to the right place when they are needed.

- **Case cart system.** A case cart holds most of the supplies and instruments for one surgical procedure, picked for that procedure, surgeon and patient and sent to a scheduled room at a scheduled time. The VA design guide says case carts are typically assembled 24 hours ahead, or assembled as needed, which it calls a just-in-time cart. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: Case Cart, typically pre-assembled 24-hours in advance, just-in-time cart)] Carts are picked from a pick list (also called a preference card or procedure list); a missing or substituted item is noted on the list and reported so the OR is not surprised.
- **Exchange cart system.** Covered earlier: a stocked cart replaces the one in use on a schedule.
- **Just-in-time (JIT).** Items arrive close to when they are used, which keeps less stock on hand but leaves less room for a late delivery. Low-unit-of-measure vendor delivery is a JIT model. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: LUM, just in time vendor supported replenishment)]
- **Requisition and par restock.** Also covered earlier.

Unused items come back too. VA policy lets unused sterile items that stayed in a secured, controlled environment with no sign of compromise return to storage when they come back the same business day; items that were opened, damaged or left in an uncontrolled environment go back through decontamination. [VERIFY: va_vha_directive_1116 (5.e unused devices returned same business day; opened or uncontrolled reprocessed)] Your department's policy sets its own rule; what never changes is that anything opened, damaged or of unknown history is reprocessed.

### Practice set: distribution (Q34-Q36)

**Q34.** A cart holds the instrument sets and supplies picked for one surgeon's knee procedure, scheduled for room 4 tomorrow morning. What is this called?

A. A case cart
B. An exchange cart
C. A PAR cart
D. A code cart

### Answer key
**Q34: A** — Correct: a case cart holds the supplies and instruments for a specific procedure, surgeon or patient, sent to a scheduled room at a scheduled time. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: Case Cart)] Why not the others: B restocks a unit's general supplies on a schedule; C refers to restocking a location to a set level, not one procedure; D is an emergency cart for resuscitation.

<!-- TAG: s5 | OUTLINE: 5.IV.A | TEACH: ch12-distribution -->

**Q35.** A department builds each case cart shortly before the procedure instead of the day before. What is this approach called?

A. Just-in-time assembly
B. Exchange cart replenishment
C. Periodic automatic replacement
D. Consignment

### Answer key
**Q35: A** — Correct: the VA design guide calls a case cart assembled as needed, rather than about 24 hours ahead, a just-in-time cart. [VERIFY: va_pg1812_sps_logistics_design_guide (Definitions: Case Cart, assembled as needed, just-in-time cart)] Why not the others: B swaps stocked unit carts on a schedule; C restocks locations to a set level; D describes vendor-owned stock.

<!-- TAG: s5 | OUTLINE: 5.IV.A | TEACH: ch12-distribution -->

**Q36.** While picking a case cart, a technician finds that one instrument set on the pick list is still in the sterilizer. What should the technician do?

A. Leave the set off and send the cart without comment
B. Pull a different set that looks similar from the shelf
C. Note the missing set on the pick list and tell the OR
D. Hold the whole cart until the end of the day

### Answer key
**Q36: C** — Correct: a missing item on a case cart is documented and communicated, so the OR knows what to expect and when the set will arrive. Why not the others: A lets the team discover the gap during the case; B substitutes an instrument set without approval; D delays every other item on the cart for one set.

<!-- TAG: s5 | OUTLINE: 5.IV.A | TEACH: ch12-distribution -->

## Handling and transport (5.IV.B, 5.IV.C) {#ch12-transport}

**Handling.** CDC says that after sterilization, devices are handled with aseptic technique to prevent contamination, and that the chance of contamination grows with every handling. [VERIFY: cdc_ds_sterilizing_practices (Storage: handled using aseptic technique; contamination increases with handling)] So handle sterile items as little as possible, with clean, dry hands. Carry packages flat and supported, never tucked under an arm or squeezed against the body, and do not drag one across a shelf edge. VA policy says items must be handled so they are not crushed, bent, compressed or punctured, and pen marks go only on the manufacturer's label area. [VERIFY: va_vha_directive_1761 (Appendix I a, d: not crushed or punctured; marks limited to label area)] Hand-carry small items when a cart is not needed; use a cart for anything heavy, bulky or numerous.

**Carts and containers.** Sterile items move in carts or containers that protect them from dust, moisture and touch: closed carts, or open carts with a cover over the load, and clean bins. CDC lists the conditions during transport among the things that decide shelf life. [VERIFY: cdc_ds_summary_recommendations (18.d shelf life depends on conditions during transport)] Carts are cleaned between uses, and clean and soiled items never ride together. [VERIFY: va_vha_directive_1761 (Appendix I e-f: carts cleaned; clean and soiled never together)] Where a department is stacked above or below the OR, the VA design guide requires separate clean and soiled cart elevators. [VERIFY: va_pg1812_sps_logistics_design_guide (dedicated clean and soiled cart transport elevators)] Pneumatic tube systems are not used to move reusable medical devices in VA facilities, [VERIFY: va_vha_directive_1116 (6.d(2) pneumatic tube not used to transport RMD)] and CDC says the carrying case meant for shipping an endoscope outside the facility is not used to store it or move it within the facility. [VERIFY: cdc_ds_summary_recommendations (do not use the endoscope carrying case to store or transport within the facility)]

**Off-site transport.** Moving sterile items to another building or facility adds weather, road dust and time. VA supply policy for such moves requires sealed plastic containers or plastic bags, vehicles that are fully enclosed and inspected before use, containers secured so they cannot shift, and a vehicle that is locked whenever it is left unattended. On arrival, items are inspected for event-related damage before they go on the new shelves. [VERIFY: va_vha_directive_1761 (Appendix F 4: sealed containers; fully enclosed vehicle; secured; inspected on arrival)]

### Practice set: handling and transport (Q37-Q41)

**Q37.** Which practice best protects a wrapped sterile tray while a technician carries it a short distance by hand?

A. Holding it upright by one corner to keep the other hand free
B. Tucking it under one arm against the body
C. Sliding it along the counter edge to the cart
D. Carrying it level with both hands, away from the body

### Answer key
**Q37: D** — Correct: a sterile package is handled as little as possible and kept supported, so it is not crushed, bent or punctured on the way. [VERIFY: va_vha_directive_1761 (Appendix I a: not crushed, bent, compressed, punctured)] Why not the others: A puts the whole weight on one corner of the wrapper; B presses the pack against a uniform that may carry lint or moisture; C drags the wrapper over an edge that can wear a hole.

<!-- TAG: s5 | OUTLINE: 5.IV.B | TEACH: ch12-transport -->

**Q38.** A technician wants to bundle five small peel pouches together with a rubber band so they are easier to carry. What is the problem?

A. Bands and clips can crease or puncture sterile packaging
B. Rubber bands leave the pouches too loose to stay together
C. Bundled pouches cannot be counted at the unit
D. There is no problem if the band is removed before use

### Answer key
**Q38: A** — Correct: VA policy forbids bundling clean or sterile packages with rubber bands, paper clips, tape or anything else that can damage the packaging. [VERIFY: va_vha_directive_1761 (Appendix I b: no rubber bands, paper clips, tape)] Why not the others: B misses the damage the band does to the pouches; C names an inconvenience, not the risk; D ignores damage that happens while the band is on.

<!-- TAG: s5 | OUTLINE: 5.IV.B | TEACH: ch12-transport -->

**Q39.** Sterile trays are going from central supply to a clinic down the hall. Which cart setup is best?

A. An open cart shared with that morning's soiled returns
B. A closed cart, or an open cart with the load covered
C. An open cart with the trays stacked as high as possible
D. Any cart, as long as the trip takes under five minutes

### Answer key
**Q39: B** — Correct: transport conditions affect shelf life, so sterile items ride in a closed or covered cart that keeps out dust, moisture and touch. [VERIFY: cdc_ds_summary_recommendations (18.d conditions during transport)] Why not the others: A mixes clean and soiled items, which is not allowed; C exposes the load and invites crushing and falls; D treats a short trip as a reason to skip protection.

<!-- TAG: s5 | OUTLINE: 5.IV.C | TEACH: ch12-transport -->

**Q40.** A cart that just carried a soiled instrument tray back from a clinic is needed right away to deliver clean supplies. What must happen first?

A. The cart must be cleaned before it carries clean supplies
B. The cart may be used if a clean towel is laid on its shelves
C. The cart may be used if the clean supplies stay in their wrappers
D. The cart may be used if the trip is short

### Answer key
**Q40: A** — Correct: VA supply policy says clean and soiled supplies are never transported together, and a cart that carried a soiled item is properly cleaned before it carries anything else. [VERIFY: va_vha_directive_1761 (Appendix I f: cart cleaned before other supplies)] Why not the others: B covers contamination instead of removing it; C trusts wrappers to protect against a dirty surface; D treats a short trip as a reason to skip cleaning.

<!-- TAG: s5 | OUTLINE: 5.IV.C | TEACH: ch12-transport -->

**Q41.** Sterile supplies are being driven to an outpatient center across town. Which practice matches VA policy for this kind of transport?

A. Use a fully enclosed vehicle with the containers secured so they cannot shift
B. Use an open pickup bed if the containers have lids
C. Carry the supplies in their outer shipping cartons for extra protection
D. Leave the vehicle unlocked at stops so the driver can unload quickly

### Answer key
**Q41: A** — Correct: VA supply policy for off-site moves requires fully enclosed vehicles, secured containers, sealed containers or bags, and a locked vehicle whenever it is unattended. [VERIFY: va_vha_directive_1761 (Appendix F 4.b fully enclosed vehicle; containers secured; locked)] Why not the others: B exposes the load to weather and road dirt; C brings contaminated shipping cartons into contact with sterile items; D leaves the supplies unsecured.

<!-- TAG: s5 | OUTLINE: 5.IV.C | TEACH: ch12-transport -->

## Specialty carts and critical items (5.V.A, 5.V.B) {#ch12-special-carts}

**Specialty carts.** Some carts are built for one purpose and must be ready at once: code (crash) carts for resuscitation, emergency or trauma carts, cesarean section (c-section) carts in labor and delivery, airway carts and others. Each has a standard content list. When one comes back after use, it is restocked to that list, every item is checked for package integrity and expiration date, and the cart is sealed or locked as policy directs and documented. VA policy puts sterile devices stored on crash carts into quality audits of package integrity. [VERIFY: va_vha_directive_1116 (5.e(3) RMD on crash carts included in QA audits for package integrity)] Do not borrow from a specialty cart to fill a routine request: the next emergency needs a complete cart.

**Critical items.** Some items are not kept in routine stock: special-order products, non-stock items, a surgeon's preference items ("doctor specials") and patient-specific items such as a custom implant. A non-stock item is ordered as needed rather than kept on the shelf. [VERIFY: va_vha_directive_1761 (Appendix D 1: nonstock items ordered as needed)] Because there is often no backup, these items need extra care: track the order, confirm the arrival date against the procedure date, label patient-specific items clearly with the patient and procedure details your policy requires, and tell the requester at once about any delay.

### Practice set: specialty carts and critical items (Q42-Q45)

**Q42.** A code cart returns to central supply after a resuscitation. Which step is part of readying it for its next use?

A. Restock only the items the nurse says were used
B. Swap its sterile packs for any similar packs nearest to hand
C. Leave it unsealed so the next team can check it quickly
D. Restock to its list and check each package and date

### Answer key
**Q42: D** — Correct: a specialty cart is restocked to its standard list, and sterile items on crash carts are checked for package integrity and expiration so the cart is ready for the next emergency. [VERIFY: va_vha_directive_1116 (5.e(3) crash carts included in QA audits for package integrity)] Why not the others: A relies on memory from a chaotic event instead of the content list; B puts unlisted items where the code team expects standard ones; C leaves no way to tell whether the cart has been opened since it was checked.

<!-- TAG: s5 | OUTLINE: 5.V.A | TEACH: ch12-special-carts -->

**Q43.** A unit asks to borrow a sterile suction kit from the labor and delivery c-section cart because the regular shelf is empty. What is the best response?

A. Take the kit and replace it when the next delivery arrives
B. Fill the request from stock and leave the cart complete
C. Take the kit and leave a note on the cart
D. Take the kit if the cart has not been used today

### Answer key
**Q43: B** — Correct: a specialty cart must be complete and ready for an emergency, so routine shortages are filled from stock or escalated, never from the cart. Why not the others: A leaves the cart short until a delivery that may be late; C documents the gap but leaves it in place; D assumes no emergency will come before the restock.

<!-- TAG: s5 | OUTLINE: 5.V.A | TEACH: ch12-special-carts -->

**Q44.** A patient-specific custom implant has been ordered for a procedure in three days. What is the technician's best step to protect the case?

A. Track the order and confirm it arrives in time
B. Order a standard implant as a backup without asking anyone
C. Wait until the morning of the procedure to check the delivery
D. Store the implant with general stock when it arrives

### Answer key
**Q44: A** — Correct: critical items such as patient-specific implants often have no backup, so the order is tracked and the arrival date is confirmed against the procedure date, with any delay reported at once. Why not the others: B makes a product decision that belongs to the surgeon and approvers; C leaves no time to recover from a delay; D lets a patient-specific item get mixed with general stock.

<!-- TAG: s5 | OUTLINE: 5.V.B | TEACH: ch12-special-carts -->

**Q45.** Which best describes a non-stock item?

A. An item kept on the shelf with a reorder point
B. An item ordered as needed rather than kept on hand
C. An item that is no longer made by its manufacturer
D. An item that is owned by the vendor until it is used

### Answer key
**Q45: B** — Correct: VA supply policy describes non-stock items as items not kept on hand in the storeroom but ordered as needed. [VERIFY: va_vha_directive_1761 (Appendix D 1: nonstock item ordered as needed)] Why not the others: A describes a stock item; C describes an obsolete or discontinued item; D describes consignment.

<!-- TAG: s5 | OUTLINE: 5.V.B | TEACH: ch12-special-carts -->

## Vendor-owned items: loaners, consignment and implants (5.V.C) {#ch12-loaners}

**Loaner sets.** A loaner is a set of instruments (often with implants) that a vendor lends for a scheduled procedure. Its history before it arrives is unknown, so it is treated as non-sterile on arrival and goes through the full process: decontamination, inspection, assembly, packaging and sterilization under the vendor's IFU. VA policy states each of those points: loaned devices are non-sterile on arrival, come with the vendor's inventory sheets and IFU, are inventoried and inspected on receipt and on departure, and should arrive at least 2 business days before use. [VERIFY: va_vha_directive_1116 (6.e loaned RMD non-sterile on arrival; inventory sheets and MIFU; inventoried on receipt and departure; 2 business days)] Your department's policy sets its own lead time. Inventorying the set when it leaves confirms every piece goes back and protects the facility from being charged for a missing one.

**Consignment.** Consigned stock sits on the facility's shelves but belongs to the vendor; the facility pays only for what it uses, and whatever is left unused is returned when the agreement period ends. [VERIFY: va_vha_directive_1761 (3.g consignment agreement, reimbursed only when used; unused returned)] Consigned items are stored, rotated and inspected like any other sterile stock, and their use is recorded so the vendor can be paid and the stock replaced.

**Implants.** Implants need the strictest records. CDC recommends a biological indicator in every load that contains implantable items, with the items quarantined, whenever possible, until the indicator result is negative. [VERIFY: cdc_ds_summary_recommendations (BI every load with implantables; quarantine until negative)] Chapter 11 covers load release in detail.

### Practice set: vendor-owned items (Q46-Q47)

**Q46.** A vendor delivers a loaner orthopedic set in sealed wrap and says it was sterilized at another hospital yesterday. What should the technician do?

A. Shelve it as sterile, since the wrap is sealed
B. Process it in full, starting with decontamination, under the vendor's IFU
C. Send it straight to the OR, since the case is today
D. Run a chemical indicator through the wrap and shelve it if the indicator passes

### Answer key
**Q46: B** — Correct: loaned sets are considered non-sterile on arrival, so they are inventoried, inspected and fully reprocessed under the vendor's IFU. [VERIFY: va_vha_directive_1116 (6.e(2) loaned RMD non-sterile upon arrival)] Why not the others: A trusts a process the department cannot verify; C sends an unverified set to a patient; D confuses a processing indicator with proof that the set was cleaned and sterilized correctly.

<!-- TAG: s5 | OUTLINE: 5.V.C | TEACH: ch12-loaners -->

**Q47.** Which describes consigned inventory?

A. Stock kept at the facility that the vendor owns until it is used
B. Stock the facility buys in bulk at a discount
C. Stock that has passed its expiration date and awaits return
D. Stock moved from one hospital unit to another

### Answer key
**Q47: A** — Correct: under a consignment agreement the vendor supplies items for use and is paid only when an item is used; unused items return to the vendor. [VERIFY: va_vha_directive_1761 (3.g consignment agreement)] Why not the others: B describes a purchase the facility already owns; C describes expired stock, whoever owns it; D describes an internal transfer.

<!-- TAG: s5 | OUTLINE: 5.V.C | TEACH: ch12-loaners -->

## Tracking inventory (5.V.D) {#ch12-tracking}

Inventory can be tracked by hand, by scanner or automatically.

- **Manual systems** use count sheets, cards or logs. They cost little but depend on every person recording every movement, and errors creep in.
- **Computerized systems** record receipts and issues as they happen, show on-hand counts, flag items below their reorder point and can generate orders. Barcodes speed entry: the VA design guide equips sterile processing and logistics areas with hand-held barcode readers for automated inventory. [VERIFY: va_pg1812_sps_logistics_design_guide (Equipment: hand-held bar code reader for automated inventory)] UDI barcodes carry the device identifier and production data in machine-readable form. [VERIFY: fda_udi_basics (AIDC machine-readable UDI)]
- **Radio frequency identification (RFID)** uses tags that a reader detects by radio signal. The VA design guide expects sensors that track items through the distribution chain to make inventory control more accurate. [VERIFY: va_pg1812_sps_logistics_design_guide (Logistics: sensors for tracking items through distribution chain)]

Whatever the system, counts are checked against the shelf. VA supply policy has its secondary inventory points scanned and reconciled at least monthly. [VERIFY: va_vha_directive_1761 (Section 7: secondary inventories scanned and reconciled at least monthly)] A count that does not match the system is reported and investigated, not quietly corrected.

### Practice set: tracking (Q48-Q49)

**Q48.** Compared with a paper count sheet, what is a main advantage of a computerized, barcode-based inventory system?

A. It removes the need for anyone to look at the shelves
B. It records issues as they happen and flags low stock
C. It makes the department's storage clearances unnecessary
D. It lets expired items stay in stock longer

### Answer key
**Q48: B** — Correct: a computerized system records receipts and issues at the time they happen, shows on-hand counts and flags low stock, and barcodes speed and steady the data entry. [VERIFY: va_pg1812_sps_logistics_design_guide (hand-held bar code reader for automated inventory)] Why not the others: A ignores the shelf checks that keep system counts honest; C confuses inventory records with storage requirements; D has nothing to do with tracking and is never a goal.

<!-- TAG: s5 | OUTLINE: 5.V.D | TEACH: ch12-tracking -->

**Q49.** During a monthly count, the shelf holds 14 boxes of an item, but the inventory system shows 20. What should the technician do?

A. Report the difference so it can be investigated and corrected
B. Change the system to 14 without telling anyone
C. Order 6 more boxes so the shelf matches the system
D. Ignore it, because system counts are always a little off

### Answer key
**Q49: A** — Correct: counts are reconciled against the shelf, and a mismatch is reported so its cause, such as unrecorded issues, waste or loss, can be found. [VERIFY: va_vha_directive_1761 (Section 7: scanned and reconciled)] Why not the others: B hides the cause of the gap; C buys stock to cover a records problem; D lets the error grow.

<!-- TAG: s5 | OUTLINE: 5.V.D | TEACH: ch12-tracking -->

## Manufacturer recalls (5.V.E) {#ch12-recalls}

When a manufacturer finds a problem with a device, it acts by **correction** (fixing the problem where the device is in use or on sale) or **removal** (taking the device out of those places). FDA calls the action a recall when the device violates FDA law. A recall does not always mean returning the product; it can mean inspecting, adjusting, repairing or relabeling it. [VERIFY: fda_what_is_recall (correction vs removal; recall actions include inspecting, repairing, relabeling)] FDA assigns recall classes by risk: [VERIFY: ecfr_21cfr7_3 ((m) recall classification Class I, II, III)]

- **Class I:** use of the product is reasonably likely to cause serious harm or death (the most serious).
- **Class II:** use may cause temporary or medically reversible harm, or serious harm is remote.
- **Class III:** use is unlikely to harm health at all.

A **market withdrawal** is different: a removal or correction for a minor violation that FDA would not act on, or for no violation at all. [VERIFY: ecfr_21cfr7_3 (market withdrawal definition)]

**What the technician does.** Recall notices name the product, catalog number and affected lot or serial numbers. When one arrives, follow your department's recall procedure: search every storage location (main storage, satellite stock, carts and case carts) for the affected lots, remove them, label and quarantine them away from usable stock, record what was found and where, and report to your supervisor so the required notices and returns can be made. Do not use, discard or return recalled products on your own; the notice and your policy say which. VA facilities name a facility recall coordinator for this process. [VERIFY: va_vha_directive_1761 (Facility Recall Coordinator appointed)]

Your own department's sterilized items can also be recalled. CDC recommends a load number on every sterilized item, showing the sterilizer, the cycle or load number, the sterilization date and any expiration date, so items from a suspect load can be traced and pulled. [VERIFY: cdc_ds_summary_recommendations (18.c load number: sterilizer, cycle, date, expiration)] Chapter 11 covers sterilizer-related recalls.

### Practice set: recalls (Q50-Q52)

**Q50.** FDA classifies a device recall in which using the product is reasonably likely to cause serious harm or death. Which class is it?

A. Class III
B. Market withdrawal
C. Class II
D. Class I

### Answer key
**Q50: D** — Correct: FDA's recall rules define Class I as the case where use is reasonably likely to cause serious harm or death. [VERIFY: ecfr_21cfr7_3 ((m)(1) Class I)] Why not the others: A is the least serious class, where harm is not likely; B covers minor or no violations and is not a recall class; C covers temporary or reversible harm, or a remote chance of serious harm.

<!-- TAG: s5 | OUTLINE: 5.V.E | TEACH: ch12-recalls -->

**Q51.** A recall notice lists two lot numbers of a sterile catheter. What should the technician do first?

A. Find those lots wherever they are stored and quarantine them
B. Check only the main storage room, since carts restock from there
C. Throw away every catheter of that type, whatever its lot
D. Keep using the catheters until the vendor arrives to collect them

### Answer key
**Q51: A** — Correct: affected lots are found in every location they could be, pulled and quarantined from usable stock, and the actions are recorded and reported per the recall procedure. [VERIFY: fda_what_is_recall (recall identifies affected lot, model or product line)] Why not the others: B misses stock already on carts and in satellite areas; C discards unaffected product and skips the notice's instructions; D keeps a recalled product in use.

<!-- TAG: s5 | OUTLINE: 5.V.E | TEACH: ch12-recalls -->

**Q52.** A manufacturer sends a notice saying a device needs a labeling correction but does not have to be returned. What does this show about recalls?

A. It is not a recall, because no product is returned
B. A recall can mean fixing or relabeling, not removal
C. The device must still be discarded at once by the user
D. Only Class III recalls allow relabeling

### Answer key
**Q52: B** — Correct: FDA explains that a recall does not always mean returning the product; it may mean checking, adjusting, fixing or relabeling it. [VERIFY: fda_what_is_recall (recall does not always mean return; re-labeling)] Why not the others: A ignores that a correction is a form of recall; C adds a step the notice does not require; D invents a link between recall class and relabeling.

<!-- TAG: s5 | OUTLINE: 5.V.E | TEACH: ch12-recalls -->

## Waste and loss (5.V.F) {#ch12-waste}

Every item thrown away unused costs money and sometimes a case. The common causes:

- **Damage:** crushed packs from overfilled bins, heavy items stacked on light ones, wet packs from leaks, torn wrappers from rough handling.
- **Expiration:** over-ordering, poor rotation, and stock tucked away on a unit where no one checks it.
- **Obsolescence:** products no longer used after a surgeon leaves, a product change or a standardization project.
- **Loss:** items taken without being recorded, and loaner or consigned pieces not tracked.

VA supply policy ties these together: storage areas are monitored for expired, damaged and obsolete items, rotation prevents needless outdates, and shelves and bins are checked weekly for cleanliness, expiration and damage. [VERIFY: va_vha_directive_1761 (Appendix F: monitored for expired, damaged, obsolete; rotation prevents outdates; weekly checks)] Your department sets its own check schedule. Controls that work everywhere: right-size PAR levels to real use, rotate stock, store items so they cannot be crushed or wetted, record every issue, and report slow-moving items so they can be returned or moved before they expire.

### Practice set: waste and loss (Q53-Q54)

**Q53.** A department discards dozens of expired sterile packs each quarter. Most are items stocked at high PAR levels that units rarely use. Which change addresses the main cause?

A. Order larger quantities to get a lower price per item
B. Move the expired packs to a different shelf
C. Set PAR levels to real use and report slow movers
D. Remove the expiration dates from the shelf labels

### Answer key
**Q53: C** — Correct: over-stocking slow items leads to outdates, so setting PAR levels to real use and flagging slow movers cuts expired waste. [VERIFY: va_vha_directive_1761 (Appendix F: rotation of stock prevents unnecessary outdates)] Why not the others: A buys more of the items that already expire; B moves the problem instead of solving it; D hides dates that rotation depends on.

<!-- TAG: s5 | OUTLINE: 5.V.F | TEACH: ch12-waste -->

**Q54.** Which practice is most likely to cause damage-related waste in sterile storage?

A. Rotating stock first in, first out
B. Storing packs on dry, cleanable shelving
C. Packing bins so tightly that packs tear
D. Inspecting packages before they are issued

### Answer key
**Q54: C** — Correct: overfilled bins crush and tear packages, and a compromised package can no longer be used, so crowding is a direct cause of waste. [VERIFY: cdc_ds_summary_recommendations (18.b store so packaging is not compromised)] Why not the others: A prevents expiration waste; B protects packs from moisture; D catches damage before use instead of causing it.

<!-- TAG: s5 | OUTLINE: 5.V.F | TEACH: ch12-waste -->
