<!-- drafting-notes
Chapter 2, section s1, 45 items, outline 1.I.A-1.I.D and 1.II.A-1.II.C. Drafted 2026-11-03 per WRITER-BRIEF.md.
Every VERIFY names a file in tools/refcache/. New sources (tools/refcache/_pending/02-department-workflow-safety.json):
osha_etool_csupply_chemicals, osha_etool_csupply_msd, osha_etool_csupply_slips, osha_etool_csupply_burns_cuts,
niosh_ergonomics_about (all plain scripted fetches, no bot check). va_vha_directive_1116 is cited from the copy another
writer cached (listed in _pending/05-cleaning-decontamination.json).
Environmental numbers come from the CDC environmental guideline's Table B.2 (which reprints the AIA 2001 table) and the
CDC disinfection and sterilization guideline; the two differ on sterile storage humidity and ACH, so no item is keyed on
those numbers. ASHRAE, AAMI and AORN are named only. No fictional names; roles only. Figure F1 is marked by a comment
for the figure task (not drawn here, and not referenced in prose until it is placed).
Calculation items: Q10 (air changes per hour), Q12 (F to C), Q42 (lb to kg).
-->

# Chapter 2: The SP Department: Workflow, Environment, Attire and Safety

A sterile processing (SP) department is built around one idea: used, contaminated instruments and finished, sterile instruments must never share the same space or the same air. The walls, the doors, the air handling, the clothing rules and even the order in which the floors are mopped all serve that idea. This chapter walks through the department the way an instrument tray does, then covers the room conditions that keep each area safe, the chemicals you will handle, how you dress, and how to set up the work so your body holds up over a long career.

What follows is what the exam expects a central service technician to know. In a real department, the manufacturer's instructions for use (IFU), your department's policies and the standards your facility follows govern the work.

## One-way workflow from soiled to sterile (1.II.B) {#ch02-one-way-workflow}

**Why one central department.** The CDC guideline on disinfection and sterilization advises hospitals to do most of their cleaning, disinfecting and sterilizing in a central processing department, because quality is easier to control in one place. The guideline states the aim plainly: move instruments through processing in an orderly way that protects patients from infection, keeps risk to staff low, and preserves the instruments themselves.

**The three zones.** The same guideline says the space should ideally be divided into a minimum of three zones: decontamination first, packaging second, and sterilization and storage third. Physical barriers, meaning real walls and doors, should wall the decontamination zone off from the others so that contamination stays with the used items. In decontamination, contaminated reusable items are received, sorted and decontaminated. The packaging zone is where clean items, which are not yet sterile, are inspected, assembled and packaged.

**One direction only.** Put those zones in a line and you have the path every reusable item follows:

1. Soiled receiving and decontamination: used items arrive, are sorted, taken apart and cleaned.
2. Preparation and packaging: clean items are inspected, assembled into sets and wrapped or contained.
3. Sterilization: packaged items go through the sterilizer that their IFU calls for.
4. Sterile storage: finished packages wait on shelves in a controlled room.
5. Distribution: packages and case carts leave for the operating room and patient care units.

The path runs from dirty to clean to sterile and never backward. If an item in a clean area turns out to be soiled, or becomes contaminated, it does not get "spot cleaned" where it sits. It goes back to decontamination and starts the path again, because soil left on an item shields microorganisms from the sterilant.
<!-- FACT-CHECK: a soiled or recontaminated item in a clean area returns to decontamination rather than being cleaned in place | cdc_ds_sterilizing_practices.txt (physical barriers separate decontamination to contain contamination on used items) + cdc_ds_cleaning.txt (cleaning must precede sterilization) -->

Figure F1 traces that one-way path through the department.

![Figure F1. One-way workflow: used items enter decontamination (negative pressure, air flows in), cross a physical barrier to prep and packaging (positive pressure), then move through sterilization and sterile storage (positive pressure, limited access) to distribution.](../figures/src/f01-one-way-workflow.svg "Figure F1"){width=6.5in}

*Figure: original illustration by the author.*

**People and carts follow the same rule.** The path applies to staff and equipment, not only to instruments. Before leaving decontamination, a technician takes off all personal protective equipment (PPE) inside the room, as the OSHA bloodborne pathogens standard requires before leaving a work area, and then cleans their hands. Soiled case carts and transport containers come back through the soiled receiving side and are cleaned before they return to clean service. In many departments the washer-disinfectors and cart washers are built into the wall between decontamination and the clean side, loaded from the dirty side and emptied from the clean side, so the equipment itself enforces the one-way path; your department's layout may differ.
<!-- FACT-CHECK: pass-through washers loaded on the soiled side and unloaded on the clean side are common but not universal (hedged "in many departments"; no item keyed on it) | cdc_ds_sterilizing_practices.txt (mechanical cleaning machines such as washer-disinfectors facilitate decontamination) -->

The clean side has its own discipline. The VA's sterile processing directive, for example, says the preparation and packaging room must not double as a distribution area or a place to stage case carts. Keeping each room to its one job keeps the flow from tangling.

## Work zones and traffic control (1.II.B) {#ch02-traffic-control}

**Naming the zones.** Departments label their areas by what each one holds and how tightly entry is controlled. Decontamination holds soiled items. Prep and packaging and the sterilizer area hold clean items. Sterile storage holds finished packages, and the CDC guideline describes it as a limited-access area. The VA directive calls its prep room and its main sterile storage room restricted rooms that require proper attire, and it holds visitors to the same attire rules as SP employees. Some facilities borrow the words unrestricted, semi-restricted and restricted from operating room design. Use the map, signs and terms your facility posts.

**Why traffic matters.** Every person who walks through a clean or sterile room brings shed skin, hair, lint and moving air. The CDC guideline lists traffic among the events that can contaminate a stored sterile package, along with humidity, air movement, insects and the storage location itself. Fewer trips through sterile storage mean fewer chances for contamination, which is why departments limit who goes in and why.

**Doors stay closed.** Pressure relationships between rooms only work when the doors between them are shut. The CDC environmental guideline notes that self-closing doors are required on pressurized patient rooms precisely to help hold the pressure difference. The same logic applies to decontamination and sterile storage: a door propped open lets the air balance collapse, so contaminated air can drift out of decontamination or dust can drift into a clean room.

**Practical traffic rules.** Expect your department to:

- Route soiled items and carts in through decontamination and send clean and sterile items out through the clean side.
- Keep technicians in decontamination PPE out of clean rooms.
- Require visitors, vendors and maintenance staff to dress as SP staff do and to enter only the areas their task requires.
- Keep doors closed except when people or carts are passing through.

### Practice set: workflow and traffic (Q1-Q7)

**Q1.** During assembly in the prep area, a technician spots dried tissue inside the hinge of a retractor that has just come out of the washer-disinfector. What should happen to the retractor?

A. Wipe the hinge with a disinfectant wipe at the assembly table and finish the set
B. Send it back to decontamination to be cleaned again
C. Package it as planned, since the sterilization cycle will kill whatever remains
D. Place it in sterile storage with a note so the supervisor can decide later

### Answer key
**Q1: B** — Correct: soil is removed only in decontamination, so the retractor travels back to the start of the one-way path to be recleaned. Why not the others: A brings soil removal into the clean workroom, which the wall around decontamination exists to prevent; C counts on the sterilizer to make up for poor cleaning, but leftover soil can shield microbes from the sterilant; D moves a soiled, unprocessed item into the sterile zone.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-one-way-workflow -->

**Q2.** A new technician asks why the decontamination room is closed off by walls and a door instead of sharing open floor space with the prep area. What is the main reason?

A. To keep contamination from used items confined to the area where they are cleaned
B. To keep noise from washers and ultrasonic cleaners away from the assembly benches
C. To give the department a secure room for storing high-value instrument sets
D. To let decontamination staff work without wearing protective equipment in that room

### Answer key
**Q2: A** — Correct: the CDC guideline calls for physical barriers between decontamination and the other zones so contamination stays with the used items. Why not the others: B offers a comfort benefit, not the infection-control purpose of the barrier; C confuses decontamination with a storage room, and nothing clean is stored there; D reverses the rule, since decontamination is the area where PPE is required.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-one-way-workflow -->

**Q3.** Which sequence matches the one-way path an instrument tray follows through the department after a surgical case?

A. Prep and packaging, decontamination, sterilization, sterile storage
B. Decontamination, sterile storage, prep and packaging, sterilization
C. Sterilization, decontamination, prep and packaging, sterile storage
D. Decontamination, prep and packaging, sterilization, sterile storage

### Answer key
**Q3: D** — Correct: used items are cleaned first, then inspected and packaged, then sterilized, then stored. Why not the others: A packages a tray before it has been cleaned; B puts an unsterilized tray into sterile storage before it is even assembled; C sterilizes a tray that is still soiled and then sends it backward into decontamination.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-one-way-workflow -->

**Q4.** A technician working at the decontamination sink in a gown, gloves and face shield needs to step into the prep area to ask the lead tech a question. What should the technician do first?

A. Change into a fresh pair of gloves so the prep area stays clean
B. Remove the protective equipment in decontamination and perform hand hygiene
C. Keep the gown on but remove the face shield, which is the most contaminated item
D. Ask a prep technician to hold the door so the decontamination door handle is not touched

### Answer key
**Q4: B** — Correct: OSHA requires all PPE to come off before the worker leaves the work area, followed by hand washing. Why not the others: A carries a used gown and face shield into a clean room and only swaps the gloves; C leaves the gown, which faces the same splashes, on the technician in the clean room; D protects a door handle but still walks contaminated PPE into prep.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-one-way-workflow -->

**Q5.** Why does a department limit how many people walk through its sterile storage room?

A. Foot traffic warms the room above the temperature range that wrapped packages can tolerate
B. Traffic is one of the events that can lead to contamination of stored packages
C. Each visit has to be logged, and fewer visits keep the log short
D. Sterile storage is under negative pressure, which visitors disrupt

### Answer key
**Q5: B** — Correct: the CDC guideline lists traffic among the event-related factors that can contaminate stored sterile items. Why not the others: A claims a heat effect, while the real concern is dust, lint and air movement that people bring; C treats record keeping as the goal rather than protecting the packages; D gets the pressure backward, since sterile storage is designed with air moving out of the room.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-traffic-control -->

**Q6.** On a busy afternoon, the door between the decontamination room and the main corridor has been propped open to save time. Why is this a problem?

A. It lets the room's temperature fall below its design range within minutes
B. It allows people to enter decontamination without passing the badge reader
C. It weakens the pressure difference that keeps contaminated air in the room
D. It increases the humidity in the corridor, which can trigger the fire alarm

### Answer key
**Q6: C** — Correct: closed doors help hold the pressure difference between rooms, and decontamination depends on air moving into the room. Why not the others: A blames a temperature effect that is not the reason doors stay shut; B is a security matter, not the airflow problem the open door creates; D invents a link between corridor humidity and fire alarms.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-traffic-control -->

**Q7.** A case cart full of used instruments comes back from the operating room. Where should it enter the department?

A. Through the soiled receiving side of decontamination
B. Through the prep area, where the instruments will be assembled
C. Through sterile storage, so the cart can be restocked right away
D. Through the main office, where the case is logged in

### Answer key
**Q7: A** — Correct: soiled items and carts enter through decontamination so the one-way path starts at the dirty end. Why not the others: B brings contaminated instruments into the clean workroom; C rolls a soiled cart into the room that must stay the cleanest; D sends contaminated items through an office with no barrier or PPE.

<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-traffic-control -->

## Air movement, temperature and humidity by area (1.I.A) {#ch02-air-temp-humidity}

The outline asks you to know the room conditions for each work area. Facilities design SP ventilation to a ventilation standard; ASHRAE publishes the one most hospitals use, but it is paywalled, and this book does not reproduce its tables. The free CDC environmental infection control guideline (2003, updated July 2019) reprints an earlier design table from the American Institute of Architects (2001 edition), and the CDC disinfection and sterilization guideline adds its own figures. The values below come from those CDC documents. Your facility follows the edition its engineers designed to, so treat these as typical values and learn the reasons behind them.

**Positive and negative pressure.** These terms describe the pressure difference between two neighboring spaces, such as a room and its corridor. Air moves away from a room under positive pressure and toward a room under negative pressure. The general design rule is that air should travel from cleaner spaces toward less clean ones.

- **Decontamination** is negative: air flows in from the neighboring spaces. In the CDC table, all of its air is exhausted straight to the outdoors, and recirculating room units are not allowed. The table's notes explain that air from contaminated or odor-producing areas goes outside instead of being sent to other rooms.
- **The clean workroom** (prep and packaging) and **sterile storage** are positive: air flows out of them, which helps keep dust and microorganisms from drifting in.

**Air changes per hour (ACH).** ACH compares how much air flows through a room in an hour with the volume of the room. To calculate it, convert the airflow to an hourly figure and divide by the room's volume. A 1,500-cubic-foot room supplied with 100 cubic feet of air per minute gets 100 x 60 = 6,000 cubic feet per hour, and 6,000 / 1,500 = 4 ACH. The CDC table lists a minimum of 6 total ACH for a soiled or decontamination room and 4 for both the clean workroom and sterile storage. The CDC sterilization guideline reports the architects' minimum of six for decontamination, notes that AAMI recommends 10, and cites 10 ACH with positive pressure for the sterilizer equipment room. Because published figures differ, the number that applies to you is the one in your facility's adopted standards.

**Temperature.** The CDC table gives a design range of 68–73 °F (20–23 °C) for a soiled or decontamination room and a single figure of 75 °F (24 °C) for the clean workroom; a single figure means the system can heat or cool the room to at least that temperature. The CDC sterilization guideline says sterile storage can run up to 75 °F. To turn a Fahrenheit reading into Celsius, take away 32 and divide what is left by 1.8. For example, 77 - 32 = 45, and 45 / 1.8 = 25 °C.

**Humidity.** Relative humidity (RH) compares how much moisture the air is holding with the most it could hold at its current temperature. For most hospital areas, the CDC environmental guideline gives a comfort range of 30%–60% RH, and it warns that RH above 60% encourages fungal growth. The CDC table lists 30–60% RH for sterile storage. The CDC sterilization guideline, though, gives 30–60% for work areas and says sterile storage should not exceed 70%. When sources disagree like this, your facility's policy settles the range. What every source agrees on is the reason: damp air breeds mold and can wet package materials, and a wet package cannot be used. Some products, such as sterilant cartridges and indicators, also list their own storage conditions in their IFU.

**Checking airflow direction.** Engineers confirm pressure with monitors, and simple visual checks also work: a puff of smoke, a ball-in-tube device or a light fluttering strip held at the door gap shows which way the air is moving. At a decontamination door, the strip should be drawn into the room. At a sterile storage door, it should be pushed out toward the corridor. If your department asks technicians to do this check, record the result as your policy directs.

### Practice set: room conditions (Q8-Q15)

**Q8.** In the CDC environmental guideline's ventilation table, how should air move between a soiled or decontamination room and the spaces next to it?

A. Out of the room toward the adjacent spaces
B. Neither way, because the room is balanced at neutral pressure
C. Into the room from the adjacent spaces
D. Out of the room during the day and into it at night

### Answer key
**Q8: C** — Correct: the table marks the decontamination room's air movement as "In," meaning negative pressure that keeps contaminated air inside. Why not the others: A describes positive pressure, which would push contaminated air into the corridor; B removes the pressure difference that contains contamination; D describes a switching design that the table does not use for this room.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q9.** Sterile storage and the clean workroom are both designed with positive pressure relative to the areas around them. What does positive pressure accomplish?

A. Air flows out of the room, which helps keep dust and microbes from drifting in
B. Air is pulled into the room, which carries contaminants toward the exhaust
C. The room holds a higher humidity, which protects wrapped packages
D. The room cools faster, which keeps sterilized loads from forming condensation

### Answer key
**Q9: A** — Correct: air moves away from a positively pressured room, so particles in the corridor are not swept inside. Why not the others: B describes negative pressure, the design for decontamination; C confuses pressure with humidity, and extra moisture harms packages; D links pressure to cooling speed, which is not what the pressure relationship controls.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q10.** A decontamination room has a volume of 2,000 cubic feet. The facilities report says the room receives 200 cubic feet of supply air per minute. How many air changes per hour (ACH) does that represent?

A. 3 ACH
B. 6 ACH
C. 10 ACH
D. 12 ACH

### Answer key
**Q10: B** — Correct: ACH compares the hourly airflow with the room volume. 200 x 60 = 12,000 cubic feet per hour, and 12,000 / 2,000 = 6 ACH. Why not the others: A converts minutes to hours using 30 instead of 60, which halves the true rate; C divides the room volume by the per-minute airflow, which flips the ratio and skips the hour conversion; D divides the hourly flow by 1,000 instead of by the room's 2,000-cubic-foot volume.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q11.** The CDC ventilation table marks decontamination room air as exhausted directly outdoors and not recirculated through room units. What is the reason for that design?

A. Outdoor exhaust lets the room run at a higher temperature for drying
B. Recirculating units would raise the room's humidity above the design range
C. Exhausting outdoors removes the need for any filters in the supply air
D. Air from a contaminated area should not be carried into other spaces

### Answer key
**Q11: D** — Correct: the table's notes say air from areas with contamination or odor problems goes outside and is not recirculated to other areas. Why not the others: A ties exhaust to drying heat, which is not its purpose; B blames humidity, while the concern is contaminated air reaching clean spaces; C drops supply filtration, which the exhaust design does not replace.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q12.** The CDC ventilation table lists 68 °F as the low end of the design temperature for a decontamination room. The room's wall display reads in degrees Celsius. Using the NIST method (take away 32, then divide the remainder by 1.8), what Celsius value equals 68 °F?

A. 18 °C
B. 20 °C
C. 36 °C
D. 38 °C

### Answer key
**Q12: B** — Correct: 68 - 32 = 36, and 36 / 1.8 = 20 °C, which matches the table's printed range. Why not the others: A halves 36 instead of dividing it by 1.8; C stops after subtracting 32 and never divides; D divides 68 by 1.8 and rounds without first subtracting 32.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q13.** The relative humidity in a sterile storage room has been running well above 60% for several days. Why is that a concern?

A. Humid air lowers the room's pressure until it turns negative
B. Damp air encourages mold growth and can leave package materials wet
C. Humidity above 60% makes chemical indicators change color on the shelf
D. High humidity sets a fixed expiration date for each package on the shelf

### Answer key
**Q13: B** — Correct: the CDC environmental guideline warns that RH above 60% promotes fungal growth, and a wet package cannot be used. Why not the others: A confuses humidity with the pressure relationship, which the air handler sets; C misstates how indicators work, since they respond to sterilization conditions, not room air; D confuses moisture, an event that can compromise a package, with a dating rule.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q14.** To check airflow direction at the decontamination door, a technician holds a thin paper strip at the gap under the closed door from the corridor side. Which result shows the room is working as designed?

A. The strip is drawn toward the gap and into the room
B. The strip is pushed away from the door toward the corridor
C. The strip hangs straight down without moving
D. The strip flutters back and forth in both directions

### Answer key
**Q14: A** — Correct: decontamination is negative, so air from the corridor flows into the room and pulls the strip with it. Why not the others: B shows positive pressure, with air escaping from decontamination; C shows no pressure difference, so nothing is holding contaminated air in; D shows an unstable balance that needs to be reported, not a working design.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

**Q15.** A technician reads that one published source lists 6 air changes per hour as the minimum for decontamination, while another recommends 10. Which approach does the exam expect?

A. Use the lower number, because it is the legal minimum in every state
B. Average the two numbers and post the result on the door
C. Adjust the room's air handler until it reaches the higher number
D. Follow the values in the standards and policy your facility has adopted

### Answer key
**Q15: D** — Correct: the CDC guideline itself reports both figures, so the governing value is the one in the facility's adopted standards. Why not the others: A claims a nationwide legal floor that the sources do not state; B invents a value that no source gives; C has a technician change the ventilation system, which is engineering's job.

<!-- TAG: s1 | OUTLINE: 1.I.A | TEACH: ch02-air-temp-humidity -->

## When a reading falls outside its range (1.I.B) {#ch02-corrective-action}

Monitors and logs are only useful if someone acts on what they show. Facilities engineering designs, adjusts and repairs the air-handling system. The technician's job is narrower and just as important: notice the problem, report it, document it, and protect the products in the room until the people responsible decide what to do.

**A model process.** The VA's sterile processing directive is a useful public example of a written corrective-action process. It calls for automated, continuous monitoring of temperature, humidity and pressure difference in SP areas and storage rooms, with the monitors calibrated once a year. It requires a written procedure that names who responds and what they do when temperature, humidity or air changes fall out of range, and it requires variances to be reported to the facility's environment-of-care and device-reprocessing committees. It also has SP staff and the committee evaluate each variance to decide whether a risk assessment is needed. Your facility's process will have its own names and forms, but the steps are the same.

**What the technician does:**

1. **Recognize it.** Compare each reading with the range posted for that room in your department's log or monitoring screen.
2. **Report it.** Tell the supervisor right away and follow the policy for calling facilities engineering. Do not wait for more readings before speaking up.
3. **Record it.** Write down the reading, the time, who you told and what was done. The CDC sterilization guideline recommends documenting every deviation from policy and having everyone involved agree on corrective actions.
4. **Protect the product.** Check packages in the affected room as your policy directs. A package that is wet, torn or punctured is not used. Whether the rest of the stock can stay is decided by the supervisor and infection prevention, not by the technician alone.

**What the technician does not do.** Do not change thermostat or humidity setpoints, switch off air handlers, prop doors open to "air out" a room, or set up portable fans or dehumidifiers on your own. The VA directive bars stand-alone units such as portable dehumidifiers or air conditioners without prior approval. When engineers finish a repair, they restore the correct air changes, humidity and pressure difference, which is the same order of business the CDC environmental guideline gives after construction work.

**Why the record matters.** A log of out-of-range readings and the fixes that followed shows that a problem was caught and handled. Over months, it also shows patterns, such as humidity that climbs every summer, that point to a lasting engineering fix.

### Practice set: corrective action (Q16-Q20)

**Q16.** On arriving for the day shift, a technician reads the sterile storage humidity monitor and finds a value above the range posted on the department's log sheet. What is the technician's correct first step?

A. Turn the room's air handler off until the humidity drops back into range
B. Wait for two more readings before telling anyone, since one reading may be wrong
C. Record the reading and report it to the supervisor following department policy
D. Move the packages in the room to decontamination for reprocessing

### Answer key
**Q16: C** — Correct: the technician's role is to document the variance and report it so the people named in the written procedure can respond. Why not the others: A has a technician shut down the ventilation, which also stops the pressure control; B delays the report the process depends on; D makes a product decision that belongs to the supervisor and infection prevention.

<!-- TAG: s1 | OUTLINE: 1.I.B | TEACH: ch02-corrective-action -->

**Q17.** After several humid days, a technician finds a wrapped instrument tray on a sterile storage shelf with a damp, water-stained wrapper. What should happen to the tray?

A. Pull it from use and handle it as a compromised package under department policy
B. Leave it on the shelf, because the contents inside the wrap are still sterile
C. Dry the wrapper with a clean towel and return the tray to its shelf location
D. Send it to the operating room first so it is used before more moisture collects

### Answer key
**Q17: A** — Correct: a sterilized package that is wet is not used. Why not the others: B assumes sterility survived an event that compromises packages; C hides the damage without restoring the barrier; D sends a compromised package to a patient.

<!-- TAG: s1 | OUTLINE: 1.I.B | TEACH: ch02-corrective-action -->

**Q18.** The decontamination room has felt warm all morning, and a technician notices the room's thermostat panel is unlocked. What is the technician's role?

A. Report the condition so facilities engineering can check and correct the system
B. Open the corridor door to bring in cooler air until the room feels comfortable
C. Lower the setpoint a few degrees and record the change on the log
D. Prop a fan in the doorway to push the warm air out toward the prep area

### Answer key
**Q18: A** — Correct: engineering corrects the system under the facility's written procedure, and the technician reports what was found. Why not the others: B breaks the negative pressure that keeps contaminated air in decontamination; C has the technician change a setting that engineering controls; D blows decontamination air toward a clean area.

<!-- TAG: s1 | OUTLINE: 1.I.B | TEACH: ch02-corrective-action -->

**Q19.** Why does a department write down each out-of-range environmental reading along with what was done about it?

A. The record replaces the need to report the problem to the supervisor
B. Written logs let the department stop routine checks after a quiet stretch
C. The log lets technicians adjust the ventilation themselves next time
D. It shows the problem was found, reported and resolved, and it reveals trends

### Answer key
**Q19: D** — Correct: the CDC guideline recommends documenting deviations and the corrective actions chosen, which creates a record and shows patterns over time. Why not the others: A treats writing it down as a substitute for reporting it; B ends monitoring, which is how the next problem would be caught; C hands an engineering task to technicians.

<!-- TAG: s1 | OUTLINE: 1.I.B | TEACH: ch02-corrective-action -->

**Q20.** A pressure monitor outside the decontamination room alarms and shows the room is now positive to the corridor. What does that mean?

A. The room is working as designed, because decontamination is a positive-pressure area
B. Clean air from the corridor is flowing into decontamination faster than normal
C. The humidity in the room has climbed above its design range
D. Air may be flowing out of decontamination into the corridor

### Answer key
**Q20: D** — Correct: air moves away from a positively pressured room, and decontamination is designed for air to flow in, so the alarm needs to be reported. Why not the others: A gets the design backward; B describes the normal negative condition, not what a positive reading means; C reads a pressure alarm as a humidity alarm.

<!-- TAG: s1 | OUTLINE: 1.I.B | TEACH: ch02-corrective-action -->

## Cleaning the work areas themselves (1.I.C) {#ch02-area-cleaning}

Instruments are not the only things that need cleaning. Counters, floors, carts, shelving and sinks collect soil, dust and splashes, and in SP each area's cleaning routine is set by policy and shared between SP staff and environmental services.

**The general rules.** The CDC environmental guideline recommends regular cleaning that keeps floors, walls, tabletops and similar housekeeping surfaces looking clean, with spills wiped up promptly. Surfaces that hands touch often get cleaned more often than ones they rarely touch. Cleaning solutions are mixed fresh each day or as needed and replaced often. Mop heads are changed at the start of the day and after a large spill of blood or body fluids, and mops and cloths are either cleaned and dried before reuse or thrown away after one use.

**The right product.** Environmental surfaces get an EPA-registered disinfectant or detergent used as its label directs. High-level disinfectants and liquid chemical sterilants are never used on environmental surfaces: their labels do not allow it and they are toxic. Alcohol is not used to disinfect large surfaces.

**Keep the dust down.** Floor methods that throw up little mist, aerosol or dust are preferred, such as wet mopping. Spraying or fogging disinfectant into the air is not recommended for routine infection control. Floors also have to stay dry: steam and washing processes make SP floors slippery, and OSHA requires floors kept clean and dry and aisles kept clear.

**Area by area.**

- **Decontamination:** Under the OSHA bloodborne pathogens standard, contaminated work surfaces get a suitable disinfectant when a procedure is done, again right away (or as soon as feasible) whenever blood spills or the surface is plainly soiled, and once more when the shift ends if contamination since the last cleaning is possible. Cleaning tools used here stay here.
- **Prep and packaging:** Counters and assembly tables are wiped with an EPA-registered product on the schedule your policy sets, and lint and dust are kept down because both can end up inside a package.
- **Sterile storage:** The CDC sterilization guideline asks for a well-ventilated room protected from dust, moisture, insects and extremes of temperature and humidity. The CDC environmental guideline names central sterile supply among the areas that need an active pest-control plan and keeps animals, including fish tanks, out of central sterile supply and clean and sterile storage areas.

A common-sense order follows from the one-way path: clean the cleaner areas with their own equipment, and keep mops, buckets and cloths used in decontamination from traveling into clean rooms. Follow the order and the equipment assignments in your department's cleaning procedure.
<!-- FACT-CHECK: cleaning equipment used in decontamination stays there and clean rooms use their own equipment (hedged to "your department's cleaning procedure"; no item keyed on order) | cdc_ds_sterilizing_practices.txt (physical barriers contain contamination in decontamination) -->

### Practice set: cleaning the areas (Q21-Q25)

**Q21.** Which product should a technician use to wipe down the countertops in the decontamination room at the end of the shift?

A. An EPA-registered hospital disinfectant, used as its label directs
B. A high-level disinfectant poured from the endoscope reprocessing station
C. Isopropyl alcohol, spread across the entire counter surface
D. Plain tap water, because detergents leave residue on counters

### Answer key
**Q21: A** — Correct: environmental surfaces are cleaned with an EPA-registered disinfectant or detergent according to its label. Why not the others: B brings a toxic high-level disinfectant onto an environmental surface, which its label does not allow; C uses alcohol on a large surface, which the CDC advises against; D skips the disinfectant that OSHA expects on contaminated work surfaces.

<!-- TAG: s1 | OUTLINE: 1.I.C | TEACH: ch02-area-cleaning -->

**Q22.** Midway through the shift, blood splashes across a work counter in the decontamination room. Under the OSHA bloodborne pathogens standard, when must the counter be decontaminated?

A. When the shift ends, along with the other surfaces
B. When environmental services makes its next scheduled round
C. Right away, or as soon as it is feasible to do so
D. After the counter has dried, so the blood wipes off as a film

### Answer key
**Q22: C** — Correct: OSHA requires a surface to be decontaminated right away, or as soon as feasible, once blood is spilled on it. Why not the others: A delays cleanup until the end-of-shift wipe-down, which the standard adds on top of spill cleanup rather than in place of it; B hands a known spill to a later schedule; D lets blood dry, which makes it harder to remove and leaves the surface contaminated in the meantime.

<!-- TAG: s1 | OUTLINE: 1.I.C | TEACH: ch02-area-cleaning -->

**Q23.** Which floor-cleaning approach is the better choice in the sterile storage room?

A. Using a pressure washer so the floor drains clear the dirty water
B. Dry sweeping with a broom, followed by a fan to dry any spots
C. Spraying disinfectant into the air to settle the dust before sweeping
D. Wet mopping or another method that produces little dust or mist

### Answer key
**Q23: D** — Correct: the CDC prefers floor methods that create minimal mist, aerosol or dust. Why not the others: A throws water and spray around a room that must stay dry; B stirs dust into the air and blows it across stored packages; C is the spraying or fogging approach the CDC does not recommend.

<!-- TAG: s1 | OUTLINE: 1.I.C | TEACH: ch02-area-cleaning -->

**Q24.** An environmental services worker has just used a mop to clean up a large blood spill on the floor outside decontamination. What should happen to the mop head?

A. Rinse it in the decontamination sink and keep mopping the rest of the area
B. Replace it with a fresh mop head before continuing
C. Hang it in sterile storage to air-dry before the next use
D. Wring it out and use it on the prep area floor

### Answer key
**Q24: B** — Correct: the CDC recommends changing the mop head after cleaning up a large spill of blood or other body substances. Why not the others: A smears the spill's contamination across the rest of the floor; C brings a contaminated mop into the room that must stay cleanest; D carries blood-soiled equipment into a clean workroom.

<!-- TAG: s1 | OUTLINE: 1.I.C | TEACH: ch02-area-cleaning -->

**Q25.** A technician wants to set a small aquarium on the counter in sterile storage to make the room more pleasant. How does the CDC environmental guideline treat that idea?

A. It is acceptable if the tank has a tight-fitting lid
B. It is acceptable if environmental services cleans the tank weekly
C. It is acceptable in sterile storage but not in decontamination
D. It keeps fish tanks out of central sterile supply and storage areas

### Answer key
**Q25: D** — Correct: the guideline restricts resident animals, fish tanks included, from central sterile supply and from clean and sterile storage areas. Why not the others: A counts a lid as a fix, but the tank's water and the animal stay in the room; B adds a cleaning schedule to something that does not belong there; C reverses the concern, since sterile storage is the area that most needs protection.

<!-- TAG: s1 | OUTLINE: 1.I.C | TEACH: ch02-area-cleaning -->

## Chemical safety: the IFU, labels and safety data sheets (1.I.D) {#ch02-chemical-safety}

SP uses strong chemicals every day. OSHA's hospital guidance for central sterile supply lists strongly acidic or alkaline concentrates, sterilants in liquid and gas form, the vapors of plasma systems, and a range of disinfectant liquids and sprays. Two documents tell you how to handle each one, and they answer different questions.

**The IFU answers "how do I use it?"** The manufacturer's instructions for use and the product label give the dilution, water temperature, contact time, compatible devices and equipment, and how long the product lasts once opened or mixed. Mix every chemical exactly as its IFU directs, measured, not poured by eye.

**The safety data sheet answers "how can it hurt me, and what do I do?"** OSHA's rule at 29 CFR 1910.1200, called the Hazard Communication Standard, requires employers to keep a written hazard communication program, a list of the hazardous chemicals in the workplace, a label on each container, a safety data sheet (SDS) for each hazardous chemical, and training for employees. Workers are trained on their first assignment and again each time a chemical with a new hazard arrives in their area.

Every SDS follows the same 16-section order. The sections a technician uses most:

| Section | What you find there |
|---|---|
| 2, Hazard(s) identification | The hazard class, signal word, hazard statements, pictograms and precautions |
| 4, First-aid measures | Immediate care after the product touches skin or eyes, is breathed in or is swallowed |
| 6, Accidental release measures | How to contain and clean up a spill, leak or release, and what to wear while doing it |
| 7, Handling and storage | Safe handling, storage conditions and incompatible materials |
| 8, Exposure controls/personal protection | Exposure limits, engineering controls and the PPE to wear, down to glove material |
| 13, Disposal considerations | Disposal containers and methods (a section OSHA does not enforce) |



SDSs must be readily accessible to employees in their work areas during each work shift. Electronic access is allowed as long as nothing stands in the way of getting the information immediately.

**Reading a label.** A label on a shipped container names the product, shows one of two signal words and the matching pictograms, states the hazards and the precautions to take, and gives contact details for the maker or supplier. Of the two signal words, "Danger" goes on the products with the worse hazards and "Warning" on the milder ones. Workplace labels must be legible, in English (other languages may be added) and prominently displayed, and an existing label on an incoming container must not be removed or defaced.

**Secondary containers.** When you pour a chemical from a labeled container into a bottle, basin or sprayer, that container needs a label unless you, the person who filled it, will use it right away and nobody else will. A spray bottle left on a shelf for the next shift needs a workplace label.

**Protect yourself while handling chemicals.** OSHA expects goggles, gloves and splash aprons as appropriate when technicians change out detergent in washer-disinfectors, ultrasonic cleaners and cart washers, or handle hazardous detergents. Never mix chemicals unless the IFU tells you to; Section 7 and Section 10 of each SDS list the materials a product must not meet. Some chemicals have their own OSHA standards as well, such as ethylene oxide under 29 CFR 1910.1047, covered with low-temperature sterilization in Chapter 10.

## Spills, disposal and the emergency eyewash (1.I.D) {#ch02-spills-eyewash}

**Chemical spills.** Start with the SDS: Section 6 gives the containment, cleanup and protective equipment for that product, and it may treat large and small spills differently. OSHA's best-practice guide for glutaraldehyde, a high-level disinfectant, describes a pattern that fits most SP chemicals: a small spill is cleaned up at once, while a big one, or any spill nobody can deal with promptly, calls for shutting the doors, warning the people nearby and summoning the facility's hazardous materials team. Know where your spill kits are and which spills you are trained to handle.

**Blood and body fluid spills.** For a large blood or body fluid spill, the CDC environmental guideline has the worker soak up the visible material first, using something absorbent such as paper towels that go into a leak-proof, labeled container, and only then clean the area and disinfect it. Disinfectant labels assume a surface that has already been cleaned, and even strong bleach solutions can fail in large amounts of blood, which is why the bulk of the spill comes up first. The worker wears gloves and other PPE suited to the task.

**Disposal.** Disposal follows the SDS, your facility's waste policy and local rules. Section 13 of the SDS, where the manufacturer completes it, describes disposal containers and methods. Do not pour a used solution down a sink or floor drain unless your policy and the IFU say that is how it is disposed of in your facility; OSHA's glutaraldehyde guide lists emptying spent solution into the sanitary sewer as a task that can expose workers to vapor, so wear the PPE the SDS calls for.

**The emergency eyewash.** If a harmful corrosive could splash a worker's eyes or body, OSHA's first aid standard, 29 CFR 1910.151(c), requires equipment for rapidly drenching or flushing the eyes and body, placed in the work area itself so it can be used at once in an emergency. OSHA's glutaraldehyde guide adds detail: the eyewash should let you rinse your eyes for no less than 15 minutes, and it should sit no more than 10 seconds' travel from the areas it serves, in line with the ANSI Z358.1 eyewash standard. Keep the path to the eyewash clear, know how to open it without looking, and check it on the schedule your department's policy sets. After any exposure, flush first, then report it.

### Practice set: chemicals, spills and the eyewash (Q26-Q34)

**Q26.** A container of concentrated detergent leaks across the floor of the chemical storage closet. Which section of the product's safety data sheet (SDS) describes containment and cleanup for a spill?

A. Accidental release measures
B. First-aid measures
C. Exposure controls and personal protection
D. Disposal considerations

### Answer key
**Q26: A** — Correct: the accidental release section covers spills, leaks and releases, including containment and cleanup methods. Why not the others: B covers care for a person who has been exposed, not the spill itself; C lists exposure limits and PPE but not the cleanup steps; D covers disposing of the product or container afterward.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-chemical-safety -->

**Q27.** A technician compares the labels on two cleaning chemicals. One label carries the signal word "Warning" and the other carries "Danger." What does the difference tell the technician?

A. "Warning" marks the product with the more severe hazard
B. The two words are interchangeable, picked to suit the maker's label design
C. "Danger" marks the product with the more severe hazard
D. "Danger" appears on products that need a respirator to use

### Answer key
**Q27: C** — Correct: the hazard communication standard ranks the two signal words, with "Danger" reserved for the worse hazards. Why not the others: A swaps the meanings of the signal words; B ignores that the standard defines the words to rank severity; D ties the signal word to respirator use, which Section 8 of the SDS addresses instead.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-chemical-safety -->

**Q28.** A technician fills an unmarked spray bottle with disinfectant from a labeled gallon jug. The bottle will stay on the shelf for other staff to use on later shifts. What does the hazard communication standard require?

A. Nothing, because the chemical came from a labeled container
B. A workplace label on the bottle, since others will use it later
C. A copy of the SDS taped to the bottle in place of a label
D. A label once the bottle has been refilled more than once

### Answer key
**Q28: B** — Correct: the labeling exception covers a portable container that the person who filled it uses right away, and this bottle will sit for others. Why not the others: A stretches the exception to a container other people will use later; C swaps the required label for a document the standard keeps separately in the work area; D invents a refill count that the standard does not use.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-chemical-safety -->

**Q29.** The department replaces its SDS binder with an electronic library that staff open on a workstation in each area. Is that acceptable under the hazard communication standard?

A. Yes, as long as the supervisor prints a sheet each time someone asks
B. No, because paper copies must be kept beside each chemical
C. Yes, if staff can reach the sheets during each shift with no barriers
D. No, because SDSs must be posted on the wall of each work area

### Answer key
**Q29: C** — Correct: electronic access is permitted when nothing blocks employees from getting the information immediately during each work shift. Why not the others: A makes access depend on one person being present and willing; B requires paper, which the standard does not; D invents a posting requirement in place of ready access.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-chemical-safety -->

**Q30.** The department switches to a new instrument detergent with different hazards from the old one. Under the hazard communication standard, when must staff be trained on it?

A. At their next annual competency review
B. After someone reports a problem with the new product
C. When the old product's stock runs out completely
D. As soon as the new hazard arrives in their work area

### Answer key
**Q30: D** — Correct: OSHA requires training on first assignment and again each time a new chemical hazard comes into the work area. Why not the others: A delays training past the point the hazard arrives; B waits for an injury or complaint before teaching the hazard; C ties training to inventory instead of to the new hazard.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-chemical-safety -->

**Q31.** A splash of glutaraldehyde solution reaches a technician's eyes. According to OSHA's best-practice guide for glutaraldehyde, for at least how long should the eyes be flushed at the eyewash?

A. 4 minutes
B. 8 minutes
C. 15 minutes
D. 25 minutes

### Answer key
**Q31: C** — Correct: the guide's minimum rinse at the eyewash is 15 minutes, and longer is fine if the eyes still hurt. Why not the others: A ends the rinse at roughly a quarter of the guide's minimum; B ends it at about half the minimum; D is more than the guide's floor, which can be reasonable in practice but is not the minimum the guide states.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-spills-eyewash -->

**Q32.** A gallon of glutaraldehyde solution spills in the endoscope reprocessing room, and the technician has no spill kit or training for a release that size. What should the technician do?

A. Mop it up quickly with paper towels before the vapor spreads
B. Leave, close the doors, warn others and call the spill response team
C. Open the windows and turn on fans to blow the vapor into the corridor
D. Pour water on the spill to dilute it and let it run to the floor drain

### Answer key
**Q32: B** — Correct: for a large spill or a delayed response, OSHA's guide has staff shut the doors, warn coworkers and call in the hazardous materials spill team. Why not the others: A has an untrained, unequipped worker tackle a large release; C pushes chemical vapor into other occupied spaces; D spreads the spill and sends it down a drain without regard to the SDS or local rules.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-spills-eyewash -->

**Q33.** A large pool of blood is on the decontamination floor after a container tipped over. In what order should it be handled?

A. Spray disinfectant on the pool, wait, then mop the mixture into the drain
B. Mop the area with plain water first, then absorb what remains with towels
C. Absorb the visible blood, then clean the surface, then apply disinfectant
D. Pour bleach on the pool first, then leave the area to air-dry overnight

### Answer key
**Q33: C** — Correct: the CDC has the bulk of the blood soaked up with absorbent material first, and the surface cleaned and disinfected as the last step. Why not the others: A applies disinfectant to bulk blood, which can defeat it; B spreads the blood with water before it is contained; D relies on bleach in a large volume of blood, where even strong solutions can fail, and leaves the hazard on the floor.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-spills-eyewash -->

**Q34.** A technician is mixing an enzymatic detergent for the manual cleaning sink and needs the correct dilution and water temperature. Where should the technician look?

A. The product's IFU and label
B. Section 8 of the product's SDS
C. The department's hazardous chemical inventory list
D. The eyewash station's posted instructions

### Answer key
**Q34: A** — Correct: the manufacturer's IFU and label tell the user how to prepare and use the product, while the SDS covers hazards and protection. Why not the others: B gives exposure limits and PPE, not use directions; C lists which chemicals are on site, not how to mix them; D covers emergency flushing, not product preparation.

<!-- TAG: s1 | OUTLINE: 1.I.D | TEACH: ch02-chemical-safety -->

## Dress code and hand hygiene (1.II.A) {#ch02-dress-code}

SP attire does two jobs. It keeps the wearer's hair, skin and lint off clean instruments and packages, and in decontamination it shields the wearer from blood and chemicals. Department dress codes are built from OSHA rules, CDC hand hygiene guidance and professional standards such as AAMI's and AORN's, which this book names but does not reproduce. Your department's written dress code is the one you follow.

**Facility attire.** Staff change into facility-provided scrubs at work. Many dress codes also require hair to be fully covered in the prep, sterilization and sterile storage areas and limit jewelry there; check your own policy for the details. The VA's sterile processing directive gives a concrete public example for its prep and sterile storage rooms: if short-sleeved scrub tops are issued, staff wear a jacket, kept closed, whose cuffs reach the wrists, and dedicated hospital shoes are worn only inside the facility, with shoe covers required and removed before leaving the restricted area when such shoes are not worn.
<!-- FACT-CHECK: many SP dress codes require full hair covering and limit jewelry in clean areas (hedged "many dress codes ... check your own policy"; no item keyed on it) | va_vha_directive_1116.txt (para 4.a, appropriate attire in restricted areas) + osha_29cfr1910_1030.txt ((d)(3)(xii) surgical caps or hoods where gross contamination anticipated) -->

**Nails and rings.** The CDC's hand hygiene guidance for healthcare personnel says natural nails should be no longer than the tip of the finger, and that artificial nails and extensions should not be worn by staff with direct contact with high-risk patients such as those in intensive care units or operating rooms, because germs can live under artificial nails both before and after hand hygiene. SP dress codes commonly apply the same rule to staff who handle surgical instruments. The same CDC page notes that skin under rings has been found to carry more germs, and rings, watches and bracelets come off before a surgical hand scrub.

**Hand hygiene.** Clean your hands when you start work, before and after breaks, after removing gloves or other PPE, and whenever you move from a dirty task to a clean one. OSHA requires hands to be washed right away, or as soon as feasible, once gloves or other PPE come off. Gloves do not replace hand hygiene. Alcohol-based hand sanitizer is preferred in most situations, but hands that are visibly soiled are washed with soap and water. With sanitizer, cover all surfaces and rub until dry, about 20 seconds. With soap and water, rub vigorously for at least 15 seconds, rinse, dry with a disposable towel and use the towel to turn off the faucet.

**Decontamination PPE and OSHA rules.** In decontamination, technicians wear the PPE their tasks call for, such as goggles or a face shield, gloves and a fluid-resistant gown or apron, as Chapter 4 explains. The OSHA bloodborne pathogens standard adds rules that apply to SP:

- A garment that contaminated fluid has soaked through comes off right away, or as soon as feasible.
- PPE comes off before the worker leaves the work area.
- The employer cleans, launders and disposes of required PPE at no cost to the employee, so contaminated PPE does not go home.
- In areas where exposure is reasonably likely, OSHA rules out eating and drinking, smoking, makeup and lip balm, and touching contact lenses, and food and drink are not stored anywhere blood or other infectious material is kept.

### Practice set: dress code and hand hygiene (Q35-Q41)

**Q35.** A department's dress code bans artificial nails and nail extensions for staff who handle instruments. What is the reasoning behind that rule?

A. Artificial nails scratch the finish on stainless steel instruments
B. Artificial nails melt when they touch trays from the sterilizer
C. Artificial nails make it harder to read the small print on indicator strips
D. Germs can remain under artificial nails even after hand hygiene

### Answer key
**Q35: D** — Correct: the CDC notes that germs can live under artificial nails both before and after hand hygiene. Why not the others: A names instrument damage, which is not the infection-control reason; B invents a heat hazard; C names a reading problem instead of the contamination risk.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

**Q36.** How long may natural fingernails be under the CDC's hand hygiene guidance for healthcare personnel?

A. No longer than 1/2 inch past the fingertip
B. Any length, as long as gloves are worn over them
C. Any length, as long as they are unpolished
D. Not extending past the fingertip

### Answer key
**Q36: D** — Correct: the CDC limits natural nails to no longer than the tip of the finger. Why not the others: A allows length beyond the fingertip that the guidance does not; B lets gloves stand in for nail care and hand hygiene; C makes polish the only limit and ignores length.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

**Q37.** After taking off torn utility gloves, a technician sees visible soil on both hands. How should the technician clean them?

A. Rub in alcohol-based hand sanitizer until the hands feel dry
B. Put on a new pair of gloves over the soiled hands
C. Wash with soap and water
D. Wipe the hands with a disinfectant wipe from the counter

### Answer key
**Q37: C** — Correct: hands that are visibly soiled are washed with soap and water rather than cleaned with sanitizer. Why not the others: A uses sanitizer on visibly soiled hands, where soap and water is the choice; B skips hand hygiene, and gloves are not a substitute for it; D uses a surface product on skin.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

**Q38.** A department's dress code, modeled on a federal health system's sterile processing directive, requires covered arms in the prep and sterile storage areas. A technician's scrub top has short sleeves. What should she do?

A. Wear a closed jacket with cuffs at the wrists over the scrub top
B. Wear the top as is, because attire rules apply to decontamination and not to prep
C. Wear a fleece sweater from home over the scrub top for warmth
D. Pull on a sterile surgical gown over the scrub top

### Answer key
**Q38: A** — Correct: the VA directive has staff in short-sleeved scrubs put on a closed jacket with wrist-length cuffs in its prep and sterile storage rooms. Why not the others: B exposes the arms in a restricted room that has its own attire rules; C adds home clothing that is not part of the facility's attire; D wastes a sterile item meant for surgery on a dress-code problem.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

**Q39.** A technician at the decontamination sink reaches under her face shield to apply lip balm. Why is this a problem?

A. Lip balm residue can fog the inside of the face shield
B. Lip balm contains alcohol that damages the face shield's coating
C. It is acceptable as long as the gloves are changed first
D. OSHA bans it where blood exposure is reasonably likely

### Answer key
**Q39: D** — Correct: the bloodborne pathogens standard bars cosmetics and lip balm wherever a worker can reasonably expect exposure. Why not the others: A cites a visibility nuisance instead of the exposure route to the mouth; B invents a material problem; C allows a practice the standard prohibits in that area.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

**Q40.** Spray from a pressurized water gun soaks through the sleeve of a technician's gown and wets the scrub underneath with contaminated fluid. What does the OSHA bloodborne pathogens standard require?

A. Finish the tray at the sink, then change when the shift is over
B. Remove the penetrated garment as soon as feasible and replace it
C. Blot the sleeve dry with a towel and cover it with a second gown
D. Rinse the sleeve under the faucet, then continue working

### Answer key
**Q40: B** — Correct: OSHA requires a garment that contaminated fluid has soaked through to come off as soon as feasible, ideally right there at the sink. Why not the others: A wears the soaked garment on until the shift is over; C traps the contamination under another layer; D spreads the fluid and leaves the wet garment in place.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

**Q41.** A technician plans to take a contaminated reusable gown home to wash it with the family laundry. What does the OSHA bloodborne pathogens standard say about cleaning protective equipment?

A. Employees launder their own PPE, as long as they use hot water
B. Employees may take PPE home if it is sealed in a plastic bag
C. The employer launders it, at no cost to the employee
D. PPE may go home once it has been sprayed with disinfectant

### Answer key
**Q41: C** — Correct: OSHA puts the cleaning, laundering and disposal of required PPE on the employer, and charges the worker nothing. Why not the others: A passes the employer's duty over to the employee; B moves contaminated PPE into a home; D treats a surface spray as a substitute for proper laundering by the employer.

<!-- TAG: s1 | OUTLINE: 1.II.A | TEACH: ch02-dress-code -->

## Ergonomics and moving safely (1.II.C) {#ch02-ergonomics}

**What ergonomics means.** NIOSH describes ergonomics as shaping the job to suit the worker rather than the reverse. The aim is to prevent musculoskeletal disorders (MSDs), which are injuries to the body's muscles, tendons, ligaments, nerves, joints, discs and cartilage brought on by force, vibration, repeated motion or awkward posture. Work raises the risk when it requires lifting, pushing, pulling or carrying many or oddly shaped objects, holding awkward postures, working in cold conditions, tolerating vibration, or doing more of an activity, more often, for longer. NIOSH also advises using assistive lifting devices.

**Where SP work strains the body.** OSHA's hospital guidance for central sterile supply describes the pattern: arms stretched out while sorting packages, lifting overhead to load or unload top shelves, pushing and pulling heavy carts of soiled or clean items, standing in one spot for long periods, and leaning the wrists on hard, sharp-edged counters while instruments are sorted. These lead to back and shoulder strains and sprains and to contact injuries of the forearms.

**Controls OSHA recognizes for central sterile supply:**

- Arrange each station so supplies and equipment are within reach while your elbows stay near your sides.
- Use carts, manual or powered, with large wheels that roll easily over mixed flooring and over the gaps at elevator doors.
- Cut down on overhead reaching, for example by bringing the top storage level down to shoulder height.
- Choose tables whose height adjusts, or lift tables, so you are not bending your neck forward for hours.
- Rotate staff through tasks that use different body parts and motions, so the same muscle groups are not worked all shift.
- Pad counter edges where elbows and forearms rest.
- Provide sit/stand stools, anti-fatigue mats and a foot rest bar so posture can change, and wear well-cushioned shoes where mats cannot be used.

**Weight.** The CDC sterilization guideline says surgical sets no longer have a set weight ceiling for sterilization, yet a heavy load of metal is one cause of wet packs, so many departments set their own limits by policy. If your department records weights in kilograms, multiply pounds by 0.45. For example, a 30 lb set is 30 x 0.45 = 13.5 kg. Get help or use a lift aid for anything your policy says is too heavy to move alone.

**At the sterilizer.** Burns and cuts happen when hot items or sharp instruments are handled straight out of the sterilizer. OSHA's guidance is to let items cool before removing them, keep hands away from sharp ends, use forceps or similar tools to lift sharp instruments out of baskets, and wear gloves suited to hot or sharp items.

### Practice set: ergonomics (Q42-Q45)

**Q42.** A department's tray-weight log is kept in kilograms. A technician weighs a loaded instrument tray at 20 lb. Using the NIST factor of 0.45 kg per pound, what should the technician record?

A. 9 kg
B. 10 kg
C. 20 kg
D. 44 kg

### Answer key
**Q42: A** — Correct: pounds times 0.45 gives kilograms, so 20 x 0.45 = 9 kg. Why not the others: B takes a kilogram as exactly two pounds and simply halves the weight; C copies the pound value into the kilogram column without converting; D uses 2.2, the factor for going from kilograms to pounds, so the conversion runs backward.

<!-- TAG: s1 | OUTLINE: 1.II.C | TEACH: ch02-ergonomics -->

**Q43.** Heavy instrument sets in a storage area are kept on the top shelf, and technicians must lift them above shoulder height several times a shift. Which change best matches OSHA's recognized controls for central sterile supply?

A. Ask technicians to lift the sets quickly so each period of strain lasts a shorter time
B. Lower the stacking height so heavy sets sit no higher than shoulder level
C. Assign the top shelf to the tallest technician on each shift
D. Add a step stool so technicians can reach the top shelf more easily

### Answer key
**Q43: B** — Correct: OSHA's guidance is to minimize overhead work, for example by lowering stacking shelves to shoulder height. Why not the others: A adds speed and force to an awkward lift; C moves the strain onto one person instead of removing it; D adds a fall hazard while keeping the overhead lift.

<!-- TAG: s1 | OUTLINE: 1.II.C | TEACH: ch02-ergonomics -->

**Q44.** A technician assembles trays while standing in one spot on a hard floor for most of the shift and has started to feel foot and back pain. Which control does OSHA's central sterile supply guidance recognize for this?

A. Raising the work surface well above elbow height
B. A sit/stand stool and an anti-fatigue mat at the workstation
C. Leaning forearms on the counter edge to rest the back
D. Skipping breaks so the shift ends sooner

### Answer key
**Q44: B** — Correct: OSHA lists sit/stand stools and anti-fatigue mats among the controls for prolonged standing at SP workstations. Why not the others: A draws the arms away from the body, the opposite of OSHA's elbows-close setup; C rests forearms on a hard edge, which OSHA links to contact injuries; D lengthens the continuous standing that causes the pain.

<!-- TAG: s1 | OUTLINE: 1.II.C | TEACH: ch02-ergonomics -->

**Q45.** A supervisor moves technicians among case cart picking, tray assembly and sterilizer loading during a shift. From an ergonomics standpoint, what does this rotation do?

A. It lets each technician skip hand hygiene between tasks
B. It keeps the same muscles working all shift so they build strength
C. It spreads the work across different muscle groups and motions
D. It lowers the number of technicians the shift needs

### Answer key
**Q45: C** — Correct: OSHA recognizes rotating workers through tasks that use different body parts and motions to lessen repeated strain on the same muscle groups. Why not the others: A is unrelated to ergonomics and breaks hand hygiene rules; B describes the repetitive loading that rotation is meant to prevent; D names a staffing effect rather than the ergonomic purpose.

<!-- TAG: s1 | OUTLINE: 1.II.C | TEACH: ch02-ergonomics -->
