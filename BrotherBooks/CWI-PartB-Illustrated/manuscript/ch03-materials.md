# Chapter 3 — Base Metal, Filler Metal and Consumables

A weld can look perfect and still be wrong if it was made on the wrong steel, with the wrong rod, or with electrodes that soaked up moisture overnight. Part B tests this with paperwork: a mill test report, a filler metal list, a storage rule. This chapter shows you how to read each one and check it against the specification, step by step.

## Base Metal Groups

A specification cannot write a separate rule for every steel on the market. Instead it sorts steels into **groups** of similar strength and weldability, and then writes its preheat, filler and qualification rules by group. Once you know a steel's group, you know which rows of every table apply to it.

PS-1 3.1 has two groups:

| Group | Base metals | What they have in common |
|---|---|---|
| G1 | ASTM A36, ASTM A53 Grade B pipe | Mild steels, about 36 ksi minimum yield |
| G2 | ASTM A572 Grade 50, ASTM A992 | Higher-strength steels, 50 ksi minimum yield |

For reference, the published minimums of these steels are roughly:

| Steel | Minimum yield | Minimum tensile |
|---|---|---|
| ASTM A36 (plate and shapes) | 36,000 psi | 58,000 psi (with a maximum of 80,000 psi) |
| ASTM A53 Grade B (pipe) | 35,000 psi | 60,000 psi |
| ASTM A572 Grade 50 | 50,000 psi | 65,000 psi |
| ASTM A992 (wide-flange shapes) | 50,000 psi (with a maximum of 65,000 psi) | 65,000 psi |

Why does group matter so much? Higher-strength steels usually carry more alloy (manganese, sometimes small amounts of vanadium or niobium). That extra alloy makes the heat-affected zone harder when it cools quickly, and a harder zone is more likely to crack if hydrogen is present. That is why PS-1 asks for more preheat on thick G2 steel than on thick G1 steel (PS-1 5.1), and why a WPS qualified on one group cannot simply be used on the other (PS-1 10.2(c)).

> **What the exam asks:** You will be given a material name and asked which group, table row or WPS applies. Find the group first; every later answer hangs on it.

## The Mill Test Report

### What an MTR is

When a steel mill pours a batch of molten steel, that batch is called a **heat**. Every plate, bar or pipe rolled from it carries the same **heat number**. The mill samples the heat, runs a chemical analysis, pulls tension tests, and prints the results on a **mill test report (MTR)**, also called a mill certificate or "mill cert."

An MTR usually shows:

- the mill's name and the date;
- the specification and grade the steel was made to (for example, ASTM A572 Grade 50);
- the product and size (plate thickness, width, length, or pipe size and wall);
- the **heat number**;
- **chemical analysis** (carbon, manganese, phosphorus, sulfur, silicon and so on, in percent by weight);
- **mechanical properties**: yield strength, tensile strength and elongation;
- a statement that the material meets the specification.

### Checking an MTR against the material specification

The MTR is the mill's claim. Your job is to check that the claim meets the specification the drawing or purchase order calls for.

**Method:**

1. Read the specification and grade the job requires (drawing, purchase order or WPS).
2. Read the specification and grade printed on the MTR. They must match.
3. Read the heat number on the MTR and the heat number marked on the steel. They must match (PS-1 3.5).
4. Compare each mechanical value with the minimum for that grade. Each must be **at or above** the minimum (and below any maximum, where the grade has one).
5. Check the size on the MTR covers the material you received.
6. If everything agrees, accept and record. If anything disagrees, place the material on hold and report it.

**Worked example — Exhibit B-5.** The job calls for ASTM A572 Grade 50 plate, 3/4 in. thick. Exhibit B-5 shows:

| Item | On the MTR | Required for A572 Gr 50 | Result |
|---|---|---|---|
| Specification and grade | A572 Grade 50 | A572 Grade 50 | Match |
| Product | Plate, 3/4 in. | 3/4 in. plate | Match |
| Yield strength | 57,800 psi | 50,000 psi minimum | Meets (7,800 psi over) |
| Tensile strength | 74,100 psi | 65,000 psi minimum | Meets (9,100 psi over) |
| Elongation in 8 in. | 22% | 18% minimum | Meets |
| Carbon / manganese | 0.18% / 1.12% | Maximums set by the ASTM standard | Within |

The paperwork is acceptable. The last step is to walk to the plate and confirm it is marked **4B2271**.

Notice the tensile requirement in PS-1 8.1 for G2 steel is also 65,000 psi. That is not a coincidence: a weld tension test must reach the minimum tensile strength of the base metal, so the number in the welding specification is borrowed from the material specification.

> **Bench tip:** Read heat numbers character by character and say them out loud. "4B2271" and "4B2217" look alike at a glance, and a swapped digit is the most common traceability error.

> **What the exam asks:** Expect a short MTR and a question such as "Does this material meet the specification?" or "By how much does the tensile strength exceed the minimum?" Subtract carefully and remember the test is "at or above the minimum."

### Heat-number traceability

**Traceability** means you can trace any piece of steel in the finished job back to its MTR. PS-1 3.5 says each heat of base metal shall have an MTR, and the heat number on the MTR shall match the number marked on the material.

Why it matters: if a problem is found later (say, the mill recalls a heat for low toughness), the owner needs to know exactly which members came from that heat. Without traceability, every member is suspect.

In practice:

- Heat numbers are painted, stenciled, stamped or tagged on the steel by the mill.
- When a plate is cut into smaller pieces, the shop **transfers** the heat number to each piece before cutting, so that the drop pieces are not left unmarked.
- The inspector checks that the number on the piece and the number on the MTR agree.

If the steel has no heat number, or the number does not match any MTR on file, the material cannot be accepted. It goes on hold until the right MTR is found or the material is rejected.

> **What the exam asks:** A question may give an MTR heat number and a slightly different number "stenciled on the plate." The answer is never "accept, close enough." It is "hold and do not use until resolved."

## Electrode and Filler Metal Classification

Every filler metal carries an AWS classification printed on the box, the spool and often on the electrode coating itself. The classification is a code. Each part tells you something, and Part B expects you to read it without a chart. Figure 3-1 breaks down the two codes this chapter decodes in detail, E7018 and E71T-1C.

![E7018 and E71T-1C classifications split into labeled boxes](../images/diagrams/ch03-electrode-class.png)

*Figure 3-1. Read each code box by box. In E7018 the strength takes two digits (70) and the last two digits are read together; in E71T-1C the strength takes one digit (7) and the next digit is the position.*

### SMAW covered electrodes: E7018 and E6010

A stick electrode classification has the form **E XX Y Z**:

| Part | Meaning |
|---|---|
| **E** | Electrode (it carries the current) |
| **XX** (first two digits) | Minimum tensile strength of the weld metal, in thousands of psi (ksi) |
| **Y** (third digit) | Welding positions the electrode can be used in |
| **Z** (fourth digit) | Read **together with** the third digit: type of coating and the current it runs on |

Position digit meanings:

| Third digit | Positions |
|---|---|
| 1 | All positions (flat, horizontal, vertical, overhead) |
| 2 | Flat, and horizontal fillet welds only |
| 4 | Flat, horizontal, overhead and vertical-down |

**Decoding E7018:**

- **E** — electrode.
- **70** — weld metal minimum tensile strength 70,000 psi.
- **1** — all positions.
- **18** — low-hydrogen potassium coating with iron powder; runs on AC or DC electrode positive (DCEP).

**Decoding E6010:**

- **E** — electrode.
- **60** — weld metal minimum tensile strength 60,000 psi.
- **1** — all positions.
- **10** — high-cellulose sodium coating; DCEP only.

Why the shop uses both: E6010 digs deep and freezes fast, so it is a favorite for open roots, especially on pipe. E7018 is the workhorse for fill and cap passes because its low-hydrogen coating resists cracking and its weld metal is stronger.

Optional designators may follow the classification on the label. **H4**, **H8** or **H16** means the weld metal has no more than 4, 8 or 16 mL of diffusible hydrogen per 100 g of deposited metal. An **R** means the coating is moisture resistant. These add detail; they do not change the basic classification.

A common trap: the classification tells you what the electrode *can* do, not what the WPS *lets* you do. E7018 is an all-position rod, but WPS-01 (Exhibit B-1) allows only flat, horizontal and vertical-up. The WPS wins.

### GMAW solid wire: ER70S-6

| Part | Meaning |
|---|---|
| **E** | Can be used as an electrode (GMAW, the wire carries current) |
| **R** | Can be used as a filler rod (GTAW or oxyfuel, the wire is fed by hand) |
| **70** | Weld metal minimum tensile strength 70,000 psi |
| **S** | Solid wire |
| **6** | Chemical composition. The -6 grade has higher manganese and silicon (deoxidizers) than -3, which helps on steel with light mill scale or rust |

### FCAW tubular wire: E71T-1C

| Part | Meaning |
|---|---|
| **E** | Electrode |
| **7** | Weld metal minimum tensile strength, in tens of ksi: 7 = 70,000 psi |
| **1** | Positions: 1 = all positions; 0 would mean flat and horizontal only |
| **T** | Tubular (flux cored) wire |
| **1** | Usability designator: T-1 is a gas-shielded, DCEP wire with a fast-freezing slag |
| **C** | Shielding gas: C = 100% carbon dioxide (CO2). An **M** here would mean an argon-CO2 mixture |

Watch the digit count. In E7018 the strength takes **two** digits (70). In E71T-1C the strength takes **one** digit (7), and the next digit is position. A candidate who reads "71" as the strength has misread the code.

Newer AWS flux cored filler specifications use a longer classification format with extra designators. This book uses the short form because PS-1 does; on the job, match the full classification on the label to the one on the WPS.

Also note the match between Exhibit B-3 and this code: WPS-02 lists E71T-1C with 100% CO2 shielding gas. The "C" in the wire classification and the gas on the WPS agree. If the shop switched to an argon mixture, the wire would no longer be used with the gas it was classified with, and the WPS would no longer apply (PS-1 3.4 and 10.2(d)).

> **What the exam asks:** Expect "What does the 1 in E7018 mean?" or "Which part of E71T-1C identifies the shielding gas?" Write the code out, label each part, then answer.

## Approved Filler Metals

PS-1 3.2 lists which filler may be used on which group:

| Process | Classification | May be used on |
|---|---|---|
| SMAW | E7018 | G1, G2 |
| SMAW | E6010 | G1 root passes only |
| GMAW | ER70S-6 | G1, G2 |
| FCAW | E71T-1C | G1, G2 |

Read the restrictions carefully:

- **E6010 is approved for G1 root passes only.** It may not be used for fill or cap on G1, and it may not be used at all on G2 (not even for the root). Its 60 ksi weld metal is weaker than G2 steel, and its cellulose coating puts a lot of hydrogen into the weld.
- The other three are 70 ksi fillers and may be used on either group.
- The table says what PS-1 *permits*. The WPS for a given job then picks one. A filler being on the PS-1 list does not let a welder swap it into a WPS that names a different one; a change in filler metal classification is an essential variable (PS-1 10.2(b)).

**Worked example — Exhibit B-6.** The draft WPS-03 is for Group G2 base metal and lists "E6010 root, E7018 fill and cap." E7018 is fine on G2, but E6010 is approved only for G1 root passes. The E6010 root is an error under PS-1 3.2.

> **What the exam asks:** A question will name a filler and a base metal and ask whether it is permitted. Find the base metal group (3.1), then read across 3.2, including any "only" restriction.

## Low-Hydrogen Electrode Storage and Exposure

### Why hydrogen matters

Moisture in an electrode coating breaks down in the arc and puts hydrogen into the weld pool. Hydrogen dissolves in the hot metal, then tries to escape as the weld cools. If it gets trapped in a hard heat-affected zone under stress, it can cause **hydrogen-induced cracking**, also called delayed cracking or cold cracking. These cracks may not appear until hours or even days after welding, often after the weld has already been inspected.

Low-hydrogen electrodes such as E7018 leave the factory with very little moisture in the coating, packed in hermetically sealed cans. The moment the can is opened, the coating starts picking up moisture from the air. The storage rules exist to stop that.

### The PS-1 rules

PS-1 3.3 sets three rules for E7018:

1. **Once a hermetically sealed container is opened**, the electrodes go into a storage oven held at **250°F minimum**.
2. Electrodes **out of the oven for more than 4 hours** shall be dried per the manufacturer's directions before use, or discarded.
3. Electrodes that **have been wet** shall be discarded. No drying, no exceptions.

**Worked example.** A welder takes E7018 from the oven at 6:45 a.m. At 10:30 a.m. you check his rod can.

- Time out: 6:45 to 10:30 = 3 hours 45 minutes.
- Limit: 4 hours. 3 h 45 min is less, so the electrodes may still be used.
- At 10:45 a.m. they reach 4 hours. After that they must go back for drying per the manufacturer, or be thrown out.

> **Bench tip:** Ask the welder when the rods came out and look for a portable rod oven (a "rod can") at the work station. Many shops keep a sign-out log at the main oven. If nobody can say when the electrodes left the oven, treat the exposure time as unknown and send them back.

Note what PS-1 3.3 does *not* say. It does not give a drying temperature (the manufacturer's directions do), and it does not let a wet electrode be saved by drying. On the real exam the book may give different temperatures and times. The method is the same: find the oven temperature, find the exposure limit, and do the clock arithmetic.

> **What the exam asks:** Expect a time-of-day problem ("removed at 7:00 a.m., now 11:30 a.m.") or a question on what to do with electrodes that got rained on. Subtract the times carefully, then compare with the limit.

## Shielding Gas

For GMAW and FCAW the shielding gas protects the molten metal from the air. It also changes how the arc behaves, how deep the weld penetrates, and the strength and toughness of the weld metal. That is why PS-1 treats gas as a controlled item:

- PS-1 3.4: the shielding gas shall be the mixture listed on the WPS. A change of gas is a change to the WPS.
- PS-1 10.2(d): shielding gas is an **essential variable**. Changing it needs a new or revised WPS and a new PQR.

**Example.** WPS-02 (Exhibit B-3) lists 100% CO2. A foreman wants to use a 75% argon / 25% CO2 mix because it runs smoother. However good the reason, it is not allowed under WPS-02. A new WPS, backed by a PQR welded with that gas, is needed first.

WPS-02 also lists a flow rate of 35–45 ft³/h. Flow that is too low lets air in (porosity); flow that is too high causes turbulence that pulls air in as well. A flowmeter reading outside the WPS range should be corrected before welding.

When you check gas at the work station, look at:

- the **cylinder label** (not the cylinder color, which varies by supplier);
- the **flowmeter** reading against the WPS range;
- hoses and fittings for leaks or damage.

> **What the exam asks:** Expect "The WPS lists gas X; the welder is using gas Y. What is required?" The answer is a new or revised WPS supported by a PQR, not a supervisor's approval.

## Receiving Inspection

Receiving inspection is where materials and consumables are checked **before** they reach the shop floor. Catching a wrong plate at the dock is cheap; catching it after it is welded into a frame is not.

**Base metal — steps:**

1. Compare the packing list with the purchase order: specification, grade, size, quantity.
2. Find the heat number on each piece.
3. Find the MTR with the same heat number (PS-1 3.5).
4. Check the MTR against the material specification: grade, mechanical properties, chemistry (see the method above).
5. Check the size and thickness of the steel with a tape or caliper.
6. Look over the surface: deep pitting, laminations at cut edges, heavy rust, bends or damage.
7. Accept and record, or tag the material **on hold** and report it.

**Filler metal — steps:**

1. Check the AWS classification and diameter on the label against the WPS (for example E7018, 1/8 in.).
2. Check that low-hydrogen containers are still hermetically sealed and undamaged.
3. Record the lot or batch number, if the job requires it.
4. Store as required (low-hydrogen electrodes into the oven once opened, PS-1 3.3; wire in a dry place).

**Shielding gas — steps:**

1. Read the cylinder label and confirm it is the gas the WPS lists.
2. Check that regulators and flowmeters are suitable and working.

**When something does not match:** do not accept "close enough." Mark the item, keep it apart from accepted stock (a hold area or hold tag), record what was wrong, and report it. Material that cannot be traced, or does not meet its specification, does not go into the work.

> **What the exam asks:** Expect a "which comes first" or "which is NOT part of receiving inspection" question. Paperwork and heat-number match come before the steel goes into the shop; welding procedure questions come later.

## Practice Questions

**3-1.** In the classification E7018, what does "70" indicate?

A. Minimum tensile strength of the weld metal, 70,000 psi
B. Minimum yield strength of the weld metal, 70,000 psi
C. Maximum tensile strength of the weld metal, 70,000 psi
D. Electrode length of 70 cm

**3-2.** In the classification E7018, what does the third digit "1" indicate?

A. The coating contains 1% iron powder
B. The electrode is for flat position only
C. The electrode can be used in all positions
D. The electrode runs on DC only

**3-3.** Read together, what do the last two digits "18" of E7018 identify?

A. A high-cellulose sodium coating, DCEP only
B. A low-hydrogen potassium coating with iron powder, AC or DCEP
C. A rutile coating, AC or DCEN
D. A high-cellulose potassium coating, AC only

**3-4.** On what current should E6010 electrodes be used?

A. AC only
B. DC electrode negative only
C. AC or DC electrode negative
D. DC electrode positive only

**3-5.** In ER70S-6, what does the letter "S" stand for?

A. Stainless steel
B. Spray transfer
C. Solid wire
D. Self-shielded

**3-6.** In ER70S-6, what does the letter "R" tell you?

A. The wire can also be used as a filler rod
B. The wire is rust resistant
C. The wire must be used with reverse polarity only
D. The wire is moisture resistant

**3-7.** In ER70S-6, what does the final "6" identify?

A. The minimum elongation, 6%
B. The wire diameter group
C. Six positions qualified
D. The chemical composition of the wire

**3-8.** In E71T-1C, which part identifies the shielding gas?

A. The "E"
B. The "C"
C. The "T"
D. The second "1"

**3-9.** In E71T-1C, what does the "7" indicate?

A. Weld metal minimum tensile strength of 70,000 psi
B. Weld metal minimum tensile strength of 71,000 psi
C. Weld metal minimum yield strength of 70,000 psi
D. Usability designator 7

**3-10.** In E71T-1C, what does the "1" immediately after the "7" indicate?

A. A gas-shielded wire
B. Flat and horizontal positions only
C. 1% nickel content
D. All positions

**3-11.** A candidate says E71T-1C has "71 ksi minimum tensile strength." What mistake has the candidate made?

A. None; the statement is correct
B. The candidate confused the usability designator with the gas designator
C. The candidate read the position digit as part of the strength
D. The candidate read tensile strength where it means yield strength

**3-12.** Per PS-1 3.1, ASTM A992 belongs to which base metal group?

A. G1
B. G2
C. G1 for thin material, G2 for thick
D. It is not listed in PS-1

**3-13.** Per PS-1 3.1, ASTM A53 Grade B pipe belongs to which group?

A. G2
B. G1 and G2
C. Neither
D. G1

**3-14.** Per PS-1 3.2, which filler metal may NOT be used for a root pass on ASTM A572 Grade 50 plate?

A. E6010
B. E7018
C. ER70S-6
D. E71T-1C

**3-15.** Per PS-1 3.2, which SMAW electrode may be used for the fill passes of a groove weld in ASTM A36?

A. E6010 only
B. Either E6010 or E7018
C. E7018 only
D. Neither; SMAW fill passes are not permitted on G1

**3-16.** Using Exhibit B-5, does the yield strength reported on the MTR meet the minimum for ASTM A572 Grade 50?

A. No; it is below 58,000 psi
B. Yes; 57,800 psi is at or above the 50,000 psi minimum
C. No; yield must be at least 65,000 psi
D. It cannot be judged without a weld test

**3-17.** Using Exhibit B-5, by how much does the reported tensile strength exceed the minimum tensile strength for ASTM A572 Grade 50?

A. 7,800 psi
B. 16,300 psi
C. 9,100 psi
D. 24,100 psi

**3-18.** A plate on the receiving dock is stenciled "A572-50 HT 4B2217." The only MTR on file is Exhibit B-5. Per PS-1 3.5, what should the inspector do?

A. Accept it; the specification and grade match
B. Accept it; one transposed digit is a clerical error
C. Reject the plate and send it for scrap
D. Hold the plate and not use it until a matching MTR is found or the mismatch is resolved

**3-19.** The plate in Exhibit B-5 is to be joined with a single-V groove weld by SMAW. May WPS-01 (Exhibit B-1) be used?

A. Yes; WPS-01 covers SMAW single-V grooves up to 3/4 in.
B. Yes, if the welder is qualified
C. No; WPS-01 is for Group G1 and the plate is Group G2, which is an essential variable change
D. No; WPS-01 does not allow 3/4 in. material

**3-20.** Per PS-1 5.1, what is the minimum preheat for a joint made entirely of the plate in Exhibit B-5?

A. 50°F
B. 150°F
C. 225°F
D. 70°F

**3-21.** An MTR for ASTM A572 Grade 50 plate reports a tensile strength of 63,500 psi. All other values meet the specification. What is the correct decision?

A. Accept; the yield strength governs
B. Accept; 63,500 psi is within 5% of the minimum
C. Accept if the weld tension tests reach 65,000 psi
D. Do not accept; the tensile strength is below the 65,000 psi minimum

**3-22.** Per PS-1 3.3, what is the minimum oven temperature for opened E7018 electrodes?

A. 150°F
B. 200°F
C. 250°F
D. 300°F

**3-23.** A welder removed E7018 electrodes from the oven at 7:00 a.m. At 12:15 p.m. he wants to use the rest. Per PS-1 3.3, what applies?

A. They exceed the 4-hour limit; dry them per the manufacturer's directions or discard them
B. They may be used until 1:00 p.m.
C. They must be discarded; drying is not allowed
D. They may be used if they are kept in the sun

**3-24.** A can of opened E7018 electrodes was left outside and soaked by rain. Per PS-1 3.3, what is required?

A. Dry them per the manufacturer's directions
B. Return them to the 250°F oven for 4 hours
C. Use them for root passes only
D. Discard them

**3-25.** E7018 electrodes were taken from the oven 3 hours ago and have stayed dry. Per PS-1 3.3, may they be used?

A. No; they must be redried every 2 hours
B. Yes; they have been out less than 4 hours
C. No; once out of the oven they must be discarded
D. Only for tack welds

**3-26.** Why are E7018 electrodes kept in a heated oven once their sealed container is opened?

A. To keep the coating from picking up moisture, which adds hydrogen to the weld
B. To preheat the base metal as the electrode melts
C. To raise the electrode's tensile strength classification
D. To make the slag easier to remove

**3-27.** WPS-02 (Exhibit B-3) is being used, and the welder hooks up a cylinder labeled 75% argon / 25% CO2. Per PS-1, what is required?

A. Nothing, if the flow rate is 35–45 ft³/h
B. The supervisor's written approval
C. A new or revised WPS supported by a PQR, because shielding gas is an essential variable
D. Only that the wire be changed to an "M" classification

**3-28.** On a job using WPS-02 (Exhibit B-3), the flowmeter reads 28 ft³/h. What is the correct action?

A. Accept it; flow rate is not checked by inspectors
B. Have the flow corrected into the 35–45 ft³/h range before welding continues
C. Accept it; lower flow saves gas without changing the weld
D. Stop the job until a new PQR is welded

**3-29.** Which document reports a steel heat's chemical analysis and mechanical test results?

A. Welding procedure specification
B. Procedure qualification record
C. Welder qualification record
D. Mill test report

**3-30.** A heat number identifies:

A. Steel from one melt (batch) at the mill
B. The preheat temperature used in welding
C. The plate's position in the shop rack
D. The welder who will weld the plate

**3-31.** Using Exhibit B-6 (draft WPS-03), which filler metal entry conflicts with PS-1 3.2?

A. E7018 for fill and cap on G2
B. E7018 for the cap pass only
C. E6010 for the root pass on G2
D. None; both fillers are approved for G2

**3-32.** A job uses WPS-02 (Exhibit B-3). A welder brings a spool of ER70S-6 to the station. What is the correct decision?

A. Accept; ER70S-6 is approved for G1 and G2 under PS-1 3.2
B. Do not accept; WPS-02 calls for E71T-1C, and filler classification is an essential variable
C. Accept, if 100% CO2 shielding is used
D. Accept for root passes only

**3-33.** Which of the following is NOT a normal part of receiving inspection for base metal?

A. Measuring the welder's travel speed
B. Measuring the plate thickness
C. Checking the heat number on the steel against the MTR
D. Comparing the MTR grade with the purchase order

**3-34.** On an E7018 box label you see "E7018-H4R." What does "H4" mean?

A. The electrode is for horizontal welding, 4 passes maximum
B. The weld metal has no more than 4 mL of diffusible hydrogen per 100 g
C. The electrode may be out of the oven for 4 hours
D. The coating has 4% hydrogen

**3-35.** In receiving inspection of shielding gas, what is the best way to confirm the gas is the one the WPS lists?

A. Check the cylinder color
B. Ask the gas delivery driver
C. Smell the gas at the regulator
D. Read the cylinder label
