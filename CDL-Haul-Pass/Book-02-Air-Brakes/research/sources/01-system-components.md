# Sourced-Research Gate — Air Brake System & Components

**Book 02 — Air Brakes (CDL Haul Pass series)**
**Scope of this file:** Why air brakes; the three braking systems; the parts of an air brake system; dual air brake systems; Antilock Braking Systems (ABS).
**Extraction date:** 2026-06-12
**Rule for the writer:** Every regulatory/technical fact below carries a `[VERIFY: source — date]` tag. Do NOT introduce specs that are not in this file. Where a number varies, the range and the conflict are stated explicitly. Items marked `[UNCONFIRMED — needs human SME]` must not be stated as fact without SME sign-off.

> **Sourcing note:** Spec facts were cross-checked against the **California DMV Commercial Driver Handbook, Section 5 (Air Brakes)** — a state reprint of the **AAMVA Model CDL Manual §5** — and against the **federal regulations (49 CFR Part 393)** via search of law.cornell.edu / ecfr.gov. Facts and numeric specs are not copyrightable; all wording here is original. Manual sentences/tables were NOT copied.

---

## 1. Why air brakes / the three braking systems

- **Air brakes use compressed air to make the brakes work; they are an effective and safe way to stop large, heavy vehicles — but only if well maintained and used correctly.** — **[VERIFY: AAMVA CDL Manual §5 / CA DMV CDL Handbook §5 — 2026-06-12]**

- **Air brakes are really three different braking systems combined: the service brake system, the parking brake system, and the emergency brake system.** — **[VERIFY: AAMVA CDL Manual §5 / CA DMV CDL Handbook §5 — 2026-06-12]**
  - **Service brakes** — apply and release the brakes when the driver presses the brake pedal during normal driving. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
  - **Parking brakes** — apply and release the parking brakes when the driver uses the parking brake control (knob). — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
  - **Emergency brakes** — use parts of the service and parking brake systems to stop the vehicle if the brake system fails. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**

- **Air-brake fail-safe principle:** On heavy vehicles, air pressure is used to *hold the spring brakes off*. If air pressure is lost, the springs apply the brakes mechanically — so a major air loss makes the brakes come on rather than fail open. This is a key advantage over hydraulic brakes. — **[VERIFY: AAMVA CDL Manual §5 (spring brakes) + air-brake engineering refs — 2026-06-12]**

- **Air vs. hydraulic (why heavy vehicles use air):** The air supply is effectively unlimited (a compressor keeps refilling tanks), so the system cannot "run out of fluid" the way a closed hydraulic system can; **minor air leaks do not cause immediate brake failure**, and air-line couplings connect/disconnect easily (important for trailers). — **[VERIFY: air-brake engineering references (HowStuffWorks/UTI/Wikipedia "Air brake (road vehicle)") — 2026-06-12]** *(General engineering background, NOT a tested AAMVA spec — treat as supporting context, not exam fact.)*

---

## 2. Parts of an air brake system

### 2.1 Air compressor & compressor governor
- **The air compressor pumps air into the air storage tanks (reservoirs).** It is connected to (driven by) the engine. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **The governor controls when the compressor pumps air into the tanks.**
  - **Cut-out:** when tank pressure rises to the cut-out level (**about 125 psi**), the governor stops the compressor from pumping air. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
  - **Cut-in:** when tank pressure falls to the cut-in level (**about 100 psi**), the governor lets the compressor start pumping again. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
  - Plain statement of the tested fact: pumping should **start at about 100 psi and stop at about 125 psi**. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**

### 2.2 Air storage tanks / reservoirs
- **Air storage tanks hold compressed air for the brakes.** — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **Number/size of tanks varies by vehicle.** Tanks hold enough air to allow the brakes to be used several times even if the compressor stops working. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**

### 2.3 Air tank drains (why draining matters)
- **Compressed air normally contains some water and some compressor oil, which are bad for the air brake system** (e.g., water can freeze in cold weather and cause brake failure). Water and oil collect at the bottom of each tank. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Each air tank has a drain valve at the bottom.** Two types:
  - **Manually operated** drain valve — operated by turning a quarter-turn or pulling a cable. **Must be drained at the end of each driving day** to remove water and oil. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
  - **Automatic** drain valve — water and oil are expelled automatically; may have a manual override. (Note: many manuals still say daily draining/inspection is good practice.) — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**

### 2.4 Alcohol evaporator
- **Some systems have an alcohol evaporator that puts alcohol into the air system to reduce the risk of ice forming in air brake valves and other parts during cold weather.** Check and refill the alcohol level daily during cold weather. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.5 Safety valve / safety relief valve
- **A safety relief valve is installed in the first tank the compressor pumps air to.** It protects the tank and the rest of the system from too much pressure. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **The valve is usually set to open at 150 psi.** If it opens, something is wrong; have it fixed. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.6 Foot brake / foot valve / treadle (brake pedal)
- **The brake pedal is also called the foot valve or treadle valve.** Pressing the pedal applies the brakes; pressing it **harder** applies **more air pressure**. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Letting up on the pedal reduces air pressure and releases the brakes. Each brake application uses up some air from the tanks, which the compressor must replace.** Pumping (pressing and releasing) the pedal unnecessarily can release air faster than the compressor can refill it, lowering tank pressure until the spring brakes come on. So "pressing harder" is not free — it consumes the air supply. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.7 Brake chambers, push rods, slack adjusters (foundation brakes, S-cam type)
- **Air pressure entering a brake chamber pushes the push rod (slack-adjuster rod) outward.** — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **The push rod moves the slack adjuster (a lever arm), which twists the brake camshaft (S-cam).** — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **The turning S-cam forces the brake shoes apart and presses them (and their linings) against the inside of the brake drum, creating the friction that slows the wheel.** — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**

### 2.8 Brake drums, shoes, linings — brake fade
- **At each wheel: brake drums, brake shoes, and linings (friction material).** Linings must not be loose, oil/grease-soaked, or dangerously thin. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
  - Manual guidance commonly cited: linings worn to **less than 1/4 inch** are dangerously thin. **[VERIFY: state CDL manual §5 (lining wear) — 2026-06-12]** *(Note: the 1/4-inch figure appears in some manual/practice sources; confirm exact AAMVA wording — see Open Questions.)*
- **Brakes work by converting motion (kinetic energy) into heat through friction.** — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **Brake fade:** Excessive heat causes chemical changes in the brake lining that **reduce friction**, and causes the **brake drums to expand**. As overheated drums expand, the shoes/linings must move farther to contact them, and contact force is reduced — so braking power drops. Continued overuse increases fade until the vehicle may not slow or stop. Fade is caused by overuse (e.g., riding the brakes on a long downgrade) rather than proper braking. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.9 Pressure gauges
- **Supply pressure gauge:** Every air-brake vehicle has a gauge showing how much pressure is in the air tanks. **On a dual air brake system there is a gauge for each half** (or one gauge with two needles). — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Application pressure gauge:** Shows how much air pressure the driver is applying to the brakes. **Not present on all vehicles.** A rising application pressure needed to hold a constant speed (e.g., on a downgrade) signals brake fade. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.10 Low air pressure warning signal
- **A low air pressure warning signal is required on vehicles with air brakes.** It must come on **before tank pressure drops below 60 psi** (typically a red light, and often a buzzer). — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Wig-wag:** On some older vehicles, the warning is a mechanical "wig-wag" arm that drops into the driver's view when pressure falls below about 60 psi; on an automatic-reset wig-wag it rises out of view when pressure rises above about 60 psi. — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **Large buses** commonly have the low-pressure warning set higher, often at **80–85 psi**. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Federal regulation (49 CFR §393.51):** A CMV with air brakes must have a pressure gauge and a low-air-pressure warning device that gives a continuous warning to the driver. For older vehicles (not subject to FMVSS 121), the warning must activate **at 55 psi or one-half of the governor cut-out pressure, whichever is less.** — **[VERIFY: 49 CFR §393.51 (via law.cornell.edu / ecfr.gov) — 2026-06-12]**
  - **Note the gap:** the regulatory floor (55 psi for older vehicles / one-half cut-out) is the legal minimum; the AAMVA-taught/tested rule of thumb is **"before 60 psi."** State the 60 psi rule for the exam and cite §393.51 for the regulatory basis. (See Open Questions.)

### 2.11 Stop-light switch
- **An air-pressure-operated electrical switch turns on the brake (stop) lights when the driver applies the air brakes**, warning drivers behind. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.12 Front brake limiting valve (largely historical)
- **Some vehicles made before 1975 have a front brake limiting valve with a cab control marked "normal" and "slippery."** In the "slippery" position the valve **cut the normal air pressure to the front brakes by about half.** It was intended to reduce front-wheel skids on slippery roads. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Modern understanding:** Studies showed front-wheel braking is effective and these valves reduce stopping effectiveness, so the limiting valve is now considered unnecessary; the control should be kept in the "normal" position for full stopping power. Largely historical. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.13 Spring brakes
- **Heavy vehicles use spring brakes for parking and emergency braking.** Powerful springs are held back (held off) by air pressure during normal driving. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **If air pressure is lost, the springs apply the brakes** — this is why brakes apply automatically when air is lost (and why they can't be released without air). — **[VERIFY: AAMVA CDL Manual §5 — 2026-06-12]**
- **Spring (parking) brakes come fully on automatically when air pressure drops into the range of about 20 to 45 psi** (commonly cited typical engagement 20–30 psi). Drivers should NOT wait for automatic application — stop safely as soon as the low-air warning comes on, while service brakes still work. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

### 2.14 Parking brake controls (the knobs)
- **Parking brake control:** Usually a **yellow, diamond-shaped, push-pull knob.** Pull out to apply the parking (spring) brakes; push in to release. **Never** push in (release) when low on air, and never apply the parking brake while the brakes are hot (after hard use) or wet in freezing weather. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Trailer air supply control:** Usually a **red, eight-sided (octagon) push-pull knob** labeled "trailer air supply." Push in to supply air to the trailer; pull out to shut off air to the trailer and apply the trailer's spring/parking brakes. (Found on combination/tractor-trailer vehicles.) — **[VERIFY: AAMVA CDL Manual §5/§6 / CA DMV §5 — 2026-06-12]**

---

## 3. Dual air brake systems
- **Most heavy vehicles use a dual air brake system for safety: two separate air brake systems that use a single set of brake controls.** Each system (primary and secondary) has its own air tanks, lines, and hoses. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Typical split:** one system (often the **primary**) operates the regular brakes on the rear axle(s); the other (**secondary**) operates the regular brakes on the front axle (and possibly one rear axle). — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Build-up requirement before driving:** Allow time for the compressor to build up **at least 100 psi in BOTH the primary and secondary systems.** — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **If one system leaks / loses pressure:** the other system can still stop the vehicle, but with reduced braking (either front or rear brakes won't operate fully), so stopping distance increases. **The low-air warning light and buzzer should come on before pressure in either system drops below 60 psi.** If that happens, stop safely and get repairs before continuing. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

---

## 4. Antilock Braking Systems (ABS)
- **ABS is a computer-controlled system that keeps the wheels from locking up during hard braking.** Sensors detect impending wheel lockup and rapidly modulate brake pressure. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **What ABS DOES:** helps the driver maintain control and steer during hard braking, and helps avoid skids from wheel lockup/over-braking. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **What ABS does NOT do:** ABS **does not necessarily shorten stopping distance**, does not change normal braking technique, does not "do the braking for you," and does not increase or decrease ultimate stopping power — it activates only when wheels are about to lock. **Brake normally; if you have ABS, you still brake the same way.** — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **If ABS fails:** you still have normal (non-ABS) brakes. Drive and brake normally and get the system serviced soon. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
- **Malfunction lamp:**
  - **Tractors / trucks / buses:** a **yellow** ABS malfunction lamp on the instrument panel. — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**
  - **Trailers:** a **yellow** ABS malfunction lamp on the **left side** (front or rear corner). — **[VERIFY: AAMVA CDL Manual §5/§6 / CA DMV §5 — 2026-06-12]**
  - On newer vehicles the lamp lights at start-up for a bulb check, then goes out. On older systems it may stay on until the vehicle is moving above about 5 mph. **If the lamp stays on after the bulb check or comes on while driving, ABS may be disabled at one or more wheels.** — **[VERIFY: AAMVA CDL Manual §5 / CA DMV §5 — 2026-06-12]**

---

## Source URLs
*(Searched/read 2026-06-12. WebFetch was unavailable in this environment; facts were extracted from search-returned content of these official pages. The writer / SME should open and confirm directly before publication.)*

- California DMV — Commercial Driver Handbook, Section 5: Air Brakes (AAMVA §5 reprint): https://www.dmv.ca.gov/portal/handbook/commercial-driver-handbook/section-5-air-brakes/
- New York DMV — CDL-10 Section 5 Air Brakes (PDF): https://dmv.ny.gov/brochure/cdl10sec05.pdf
- Michigan SOS — CDL Manual, Section 5 Air Brakes (PDF): https://www.michigan.gov/-/media/Project/Websites/sos/Resources/Forms-and-publications/CDL-Manual/Section_5__Air_Brakes.pdf
- Pennsylvania DMV — Pub 223 CDL Manual Section 5 Air Brakes (PDF): https://www.pa.gov/content/dam/copapwp-pagov/en/dmv/documents/driver-services/commercial-drivers/pub%20223%20-%20section%205.pdf
- Oregon DMV — Commercial Driver Manual Section 5: https://www.oregon.gov/odot/dmv/pages/online_cdl_manual_2/section_5.aspx
- Georgia DDS — Section 5 (Air Brakes) index: https://dds.georgia.gov/section-5
- 49 CFR §393.51 — Warning signals, air pressure and vacuum gauges (Cornell LII): https://www.law.cornell.edu/cfr/text/49/393.51
- 49 CFR §393.51 (eCFR current): https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-C/section-393.51
- 49 CFR Part 393 Subpart C — Brakes (eCFR): https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-C
- Supporting engineering background (air vs hydraulic): https://en.wikipedia.org/wiki/Air_brake_(road_vehicle) ; https://www.uti.edu/blog/diesel/air-brakes

---

## Open questions / conflicts

1. **Low-air warning threshold — 60 psi (taught) vs. 55 psi / one-half cut-out (regulation).** The AAMVA-taught, tested rule of thumb is "the warning must come on before 60 psi." 49 CFR §393.51 sets the regulatory minimum for older (non-FMVSS-121) vehicles at **55 psi or one-half the governor cut-out pressure, whichever is less.** Newer vehicles fall under FMVSS No. 121. For the exam, teach **"before 60 psi."** Flag for SME: confirm we present 60 psi as the exam answer and §393.51 only as regulatory background, to avoid confusing learners. **Need: direct read of §393.51 full text (WebFetch blocked here).**

2. **Air-leakage-rate test numbers vary across sources.** Returned content gave two different sets: (a) "less than 2 psi/min single vehicle, less than 3 psi/min combination" *with engine off, parking brake released, brakes not applied*; and (b) "3 psi/min single, 4 psi/min combination" *with the brakes applied (engine off)*. These are TWO DIFFERENT tests (static leakage with brakes released vs. applied-pressure leakdown) and the allowed rates differ accordingly. **This is part of the inspection/inspection-test chapter, not strictly "components" — defer exact numbers to that research file and have SME confirm both tests and both number sets.** Do not publish a single leakage number from this file.

3. **Lining wear "1/4 inch."** The dangerously-thin lining figure (less than 1/4 inch) appears in practice-test/manual-adjacent sources; confirm exact AAMVA §5 wording and whether it's stated as a hard number or qualitative ("dangerously thin"). **[Confirm before stating a number.]**

4. **Spring-brake engagement range 20–45 psi vs typical 20–30 psi.** Manuals state the springs come fully on somewhere in the 20–45 psi band; "20–30 psi" is given as typical. Present the **20–45 psi range** as the spec; "20–30" as typical. SME to confirm preferred phrasing.

5. **Governor cut-in/cut-out "about 100 / about 125 psi"** are approximate and vehicle-specific (set by manufacturer). Keep the word "about." Some vehicles differ; do not present as exact universal values.

6. **WebFetch was denied in this run**, so primary-source PDFs (state manuals) and the CFR full text were not opened line-by-line; facts came from search-engine extractions of those official pages. **Recommend a human/SME pass that opens the CA DMV §5 page and 49 CFR §393.51 directly to lock exact wording/numbers before this gate is treated as final.**
