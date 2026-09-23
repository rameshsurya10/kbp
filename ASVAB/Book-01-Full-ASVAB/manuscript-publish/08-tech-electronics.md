# Technical: Electronics Information

Electronics Information tests basic knowledge of electricity and the components that use it. You
won't need advanced circuit theory — you need to know what current, voltage, and resistance are,
how Ohm's law relates them, how series and parallel circuits behave, and what common components
do and look like on a schematic. This chapter works through each of those, then drills them,
including the arithmetic Ohm's law and power problems the real subtest favors.

## 8.1 Current, Voltage, Resistance, and Ohm's Law

Voltage is the electrical "push" that drives current through a circuit, measured in volts. Current
is the actual flow of electric charge, measured in amps. Resistance opposes that flow, measured in
ohms, and depends on a material's makeup, thickness, and length.

Ohm's law ties the three together: **V = I × R**. Rearranged, that also gives **I = V / R** (current
equals voltage divided by resistance) and **R = V / I** (resistance equals voltage divided by
current). Given any two of the three values, you can find the third. The formulas below drill each
version.

**Q1.** A circuit has a voltage of 12 volts across a resistance of 4 ohms. Using I = V / R, what is
the current?

A. 0.33 A
B. 8 A
C. 3 A
D. 48 A

**Q2.** A circuit carries 2 amps of current through a resistance of 6 ohms. Using V = I × R, what
is the voltage across it?

A. 3 V
B. 8 V
C. 12 V
D. 0.33 V

**Q3.** A circuit has 24 volts across it and carries 6 amps of current. Using R = V / I, what is
the resistance?

A. 4 Ω
B. 144 Ω
C. 0.25 Ω
D. 18 Ω

**Q4.** A circuit has 5 volts across a resistance of 2.5 ohms. Using I = V / R, what is the
current?

A. 12.5 A
B. 0.5 A
C. 2.5 A
D. 2 A

**Q5.** A circuit carries 0.5 amps through a resistance of 100 ohms. Using V = I × R, what is the
voltage?

A. 50 V
B. 200 V
C. 100.5 V
D. 0.005 V

**Q6.** A circuit has 120 volts across a resistance of 60 ohms. Using I = V / R, what is the
current?

A. 7200 A
B. 0.5 A
C. 2 A
D. 60 A

**Q7.** A circuit carries 4 amps of current through a resistance of 10 ohms. Using V = I × R,
what is the voltage?

A. 40 V
B. 2.5 V
C. 14 V
D. 6 V

**Q8.** A circuit has 9 volts across it and carries 3 amps of current. Using R = V / I, what is
the resistance?

A. 27 Ω
B. 0.33 Ω
C. 3 Ω
D. 6 Ω

## 8.2 Series and Parallel Circuits

In a **series circuit**, components are connected end to end along a single path, so the same
current flows through every component. Total resistance in series is simply the sum of the
individual resistances. Break the loop anywhere — a burned-out bulb, a loose wire — and the whole
circuit stops working, because there's only one path for current to take.

In a **parallel circuit**, components are connected across separate branches that share the same
two connection points, so the full source voltage appears across every branch. Total resistance in
parallel is always less than the smallest individual resistance, because current has multiple paths
to flow through. For two resistors in parallel, total resistance equals their product divided by
their sum.

**Q9.** Two resistors, 6 ohms and 9 ohms, are wired in series. What is the total resistance of the
circuit?

A. 3 Ω
B. 15 Ω
C. 54 Ω
D. 3.6 Ω

**Q10.** Two 10-ohm resistors are wired in parallel. What is the total resistance of the
combination?

A. 20 Ω
B. 100 Ω
C. 0.2 Ω
D. 5 Ω

**Q11.** In a series circuit with a single loop, the current at every point in the circuit is:

A. Different at each resistor, depending on its size
B. Zero everywhere except right at the battery
C. The same everywhere in the loop
D. Highest right after the battery and lowest at the end

**Q12.** The two 10-ohm resistors from the previous problem (5 ohms combined) are connected to a
20-volt supply. What is the total current drawn from the supply?

A. 0.25 A
B. 100 A
C. 4 A
D. 15 A

**Q13.** In a parallel circuit, the voltage across each branch is:

A. Divided evenly among the branches based on their resistance
B. The same as the source voltage, across every branch
C. Zero in every branch except the one with the least resistance
D. Always higher in branches with more resistance

**Q14.** If one bulb burns out in a simple series circuit with several bulbs, what happens to the
rest of the circuit?

A. Only the burned-out bulb goes dark; the others stay lit at full brightness
B. All the other bulbs get brighter to compensate
C. The circuit reroutes current automatically through a parallel path
D. The circuit is broken, and every bulb in the loop goes dark

## 8.3 Power

Electrical power is the rate at which a circuit uses energy, measured in watts. The main formula is
**P = I × V** (power equals current times voltage). Two other forms come directly from combining
that with Ohm's law: **P = I² × R** and **P = V² / R**. Any of the three lets you find power if you
know the other two values, and any can be rearranged to solve for current or voltage instead.

**Q15.** A device draws 5 amps of current at 10 volts. Using P = I × V, what power does it use?

A. 50 W
B. 2 W
C. 15 W
D. 0.5 W

**Q16.** A resistor carries 3 amps of current and has a resistance of 4 ohms. Using P = I² × R,
what power does it dissipate?

A. 12 W
B. 36 W
C. 7 W
D. 0.75 W

**Q17.** A component has 12 volts across it and a resistance of 6 ohms. Using P = V² / R, what
power does it dissipate?

A. 2 W
B. 24 W
C. 72 W
D. 18 W

**Q18.** A device is rated at 60 watts and operates on a 12-volt supply. Using I = P / V, what
current does it draw?

A. 72 A
B. 0.2 A
C. 5 A
D. 48 A

## 8.4 Conductors, Insulators, and Common Components

A **conductor** is a material that allows electric current to flow through it easily — most metals,
especially copper, are good conductors, which is why they're used in wiring. An **insulator**
resists the flow of current — rubber, glass, and most plastics are common insulators, used to
coat wires and protect people from shock.

Circuits are built from a handful of components you should recognize by function and by schematic
symbol:
- A **resistor** (zigzag-line symbol) limits or controls current flow.
- A **capacitor** (two parallel lines) stores electrical energy in an electric field between two
  plates.
- A **diode** (a triangle pointing into a bar) allows current to flow in only one direction.
- A **transformer** (two coils drawn near each other) steps AC voltage up or down between two
  circuits.
- A **fuse** (a thin line inside a small rectangle) protects a circuit by melting and breaking the
  connection when current exceeds a safe level.

**Q19.** Which material is a good electrical conductor, commonly used in wiring?

A. Copper
B. Rubber
C. Glass
D. Plastic

**Q20.** An electrical insulator is a material that:

A. Allows electric current to flow through it easily
B. Generates its own electric current
C. Resists the flow of electric current
D. Stores large amounts of electric charge permanently

**Q21.** In a circuit, a resistor's main function is to:

A. Limit or control the flow of current
B. Store energy in an electric field for later release
C. Convert AC to DC
D. Step voltage up or down between two circuits

**Q22.** A capacitor is a component that primarily:

A. Stores electrical energy in an electric field between two plates
B. Converts electrical energy directly into light
C. Limits current using resistance
D. Allows current to flow in one direction

**Q23.** A diode is a component that:

A. Steps voltage up or down between circuits
B. Stores energy for release later
C. Resists all current flow at all times
D. Allows current to flow in one direction only

**Q24.** A transformer in an AC circuit is used mainly to:

A. Step voltage up or down between two circuits
B. Block direct current while passing alternating current
C. Store energy in a magnetic field permanently
D. Convert AC into DC

**Q25.** The purpose of a fuse in a circuit is to:

A. Step up the voltage during a power surge
B. Store extra current for later use
C. Convert AC to DC during an overload
D. Break the circuit by melting when current exceeds a safe level, protecting the circuit

**Q26.** On a circuit schematic, a component drawn as a zigzag line typically represents a:

A. Capacitor
B. Resistor
C. Diode
D. Transformer

## 8.5 AC vs. DC and Basic Safety

**Direct current (DC)** flows in one constant direction — the kind stored in a battery or a
flashlight cell. **Alternating current (AC)** periodically reverses direction, which is how power
is delivered from wall outlets and power lines; it's more efficient to transmit over long
distances.

Basic electrical safety comes down to a few habits: disconnect a circuit from its power source
before working on it, never assume a device is de-energized just because it looks off, and stay
aware of water. Water lowers the resistance of your body, which lets far more current flow through
you if you contact a live circuit — that's why wet hands, wet floors, and electrical work don't mix.

**Q27.** The main difference between AC and DC electricity is that:

A. DC periodically reverses direction while AC stays constant
B. AC is only used in batteries, and DC is only used in wall outlets
C. AC and DC always produce the same voltage
D. AC periodically reverses direction, while DC flows in one constant direction

**Q28.** Which of the following is typically powered by direct current (DC)?

A. A household wall outlet
B. A flashlight battery
C. Power lines running from a power plant
D. A standard wall outlet in a workshop

**Q29.** Before working on any electrical circuit or device, the first safety step should be to:

A. Test it with a multimeter set to the highest voltage range
B. Disconnect the circuit from its power source
C. Touch the case briefly to check for warmth
D. Assume it is safe because the device appears to be switched off

**Q30.** Why is working with electrical devices dangerous when your hands or the floor are wet?

A. Water increases the resistance of your body, blocking current
B. Water has no effect on electrical safety
C. Water only affects DC circuits, not AC circuits
D. Water lowers the resistance of your body, allowing more current to flow through you

### Answer key

**Q1: C** — 12 / 4 = 3 A.
Wrong paths: A inverts the formula (4 / 12 instead of 12 / 4); B subtracts the resistance from the
voltage instead of dividing; D multiplies voltage by resistance instead of dividing.

**Q2: C** — 2 × 6 = 12 V.
Wrong paths: A divides resistance by current instead of multiplying; B adds current and
resistance instead of multiplying; D divides current by resistance instead of multiplying.

**Q3: A** — 24 / 6 = 4 Ω.
Wrong paths: B multiplies voltage by current instead of dividing; C inverts the formula (current
divided by voltage); D subtracts current from voltage instead of dividing.

**Q4: D** — 5 / 2.5 = 2 A.
Wrong paths: A multiplies voltage by resistance instead of dividing; B inverts the formula
(resistance divided by voltage); C mistakes the resistance value itself for the current.

**Q5: A** — 0.5 × 100 = 50 V.
Wrong paths: B divides resistance by current instead of multiplying; C adds current and
resistance instead of multiplying; D divides current by resistance instead of multiplying.

**Q6: C** — 120 / 60 = 2 A.
Wrong paths: A multiplies voltage by resistance instead of dividing; B inverts the formula
(resistance divided by voltage); D subtracts resistance from voltage instead of dividing.

**Q7: A** — 4 × 10 = 40 V.
Wrong paths: B inverts the formula (resistance divided by current); C adds current and
resistance instead of multiplying; D subtracts current from resistance instead of multiplying.

**Q8: C** — 9 / 3 = 3 Ω.
Wrong paths: A multiplies voltage by current instead of dividing; B inverts the formula (current
divided by voltage); D subtracts current from voltage instead of dividing.

**Q9: B** — 6 + 9 = 15 Ω.
Wrong paths: A subtracts the two resistances instead of adding them; C multiplies the two
resistances instead of adding them; D applies the parallel-circuit formula to a series circuit.

**Q10: D** — 10 × 10 / 20 = 5 Ω.
Wrong paths: A adds the two resistances as if they were wired in series; B multiplies the
resistances but never divides by their sum; C inverts the correctly computed value.

**Q11: C** — In a single-loop series circuit, the current has only one path, so it is the same at
every point.

**Q12: C** — 20 / 5 = 4 A.
Wrong paths: A inverts the formula (5 / 20 instead of 20 / 5); B multiplies voltage by resistance
instead of dividing; D subtracts resistance from voltage instead of dividing.

**Q13: B** — Every branch of a parallel circuit sits across the same two connection points, so
each sees the full source voltage.

**Q14: D** — A series circuit has only one current path; breaking it anywhere stops current
everywhere in the loop.

**Q15: A** — 5 × 10 = 50 W.
Wrong paths: B divides voltage by current instead of multiplying; C adds current and voltage
instead of multiplying; D divides current by voltage instead of multiplying.

**Q16: B** — 3^2 × 4 = 36 W.
Wrong paths: A multiplies current by resistance without squaring the current; C adds current and
resistance instead of using the power formula; D divides current by resistance instead of using
the power formula.

**Q17: B** — 12^2 / 6 = 24 W.
Wrong paths: A divides voltage by resistance without squaring the voltage; C multiplies voltage
by resistance instead of using the power formula; D adds voltage and resistance instead of using
the power formula.

**Q18: C** — 60 / 12 = 5 A.
Wrong paths: A multiplies power by voltage instead of dividing; B inverts the formula (voltage
divided by power); D subtracts voltage from power instead of dividing.

**Q19: A** — Copper is a highly conductive metal, which is why it's the standard material for
electrical wiring.
**Q20: C** — An insulator resists the flow of electric current, unlike a conductor.
**Q21: A** — A resistor's job is to limit or control how much current flows in a circuit.
**Q22: A** — A capacitor stores electrical energy in an electric field between two conductive
plates.
**Q23: D** — A diode is a one-way valve for current, allowing flow in only one direction.
**Q24: A** — A transformer steps AC voltage up or down between two circuits using electromagnetic
induction.
**Q25: D** — A fuse protects a circuit by melting and breaking the connection once current exceeds
a safe threshold.
**Q26: B** — The zigzag line is the standard schematic symbol for a resistor.
**Q27: D** — AC periodically reverses direction; DC flows in one constant direction.
**Q28: B** — A flashlight battery supplies direct current; wall outlets and power lines carry AC.
**Q29: B** — Disconnecting the power source is the first step before working on any circuit or
device.
**Q30: D** — Wet skin has lower resistance, which allows more current to pass through the body if
it contacts a live circuit — increasing shock danger.
