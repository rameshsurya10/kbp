<!-- drafting-notes
Ch 5: Joints, weld symbols, terminology. ALL original wording and original descriptions —
NO AWS A2.4 / A3.0 / D1.1 text, tables, figures, or chart pages reproduced. The welding-symbol
"element placement" rules (above/below reference line = other-side/arrow-side, weld symbol
attached to reference line, etc.) are taught as PRINCIPLES in our own words, not as copies of
any chart. Standards are NAMED with their governing purpose only (A2.4 = symbols, A3.0 = terms).
[VERIFY] tags placed on any code-tied convention or numeric/geometric value where the exact
detail could be miscalled (e.g. the side-of-line convention, throat = 0.707 x leg for equal-leg
fillet, position-number/letter mappings 1G-6G, F-V-H-OH). Concepts taught even where tagged.
Four-beat pattern + 30-Q drill + answer key, correct-letter varied. Comment stripped at build.
-->

\newpage

# Chapter 5 · Joints, Weld Symbols, and Terminology

A welder lays down metal; an inspector reads a drawing and decides whether the
metal that got laid down is the metal the engineer asked for. That conversation
happens in a shared language — joint names, weld types, positions, and the
shorthand symbol that rides on an engineering drawing. This chapter teaches that
language in plain words. Learn it well: half of Part A's "easy" points are just
naming things correctly under pressure.

## 5.1 The five basic joint types

**what it is.** A **joint** is simply *where two pieces of metal meet*. There are
five basic ways they can meet, and every real-world connection is one of them or
a mix of them:

- **Butt joint** — two pieces in roughly the **same plane**, edge to edge, like
  two boards laid end to end on a table.
- **Lap joint** — two pieces **overlapping**, one lying partly on top of the
  other.
- **Tee joint** — one piece meeting another at about a **right angle**, forming
  the shape of the letter **T**.
- **Corner joint** — two pieces meeting at a **corner**, forming an **L**, edges
  coming together at the outside angle.
- **Edge joint** — two pieces lying **face to face (or nearly parallel)** with
  their **edges lined up**, welded along that common edge.

**why it matters.** The joint type does not tell you the weld — it tells you the
*geometry*. The same butt joint might be welded with a groove weld; the same tee
joint might be welded with a fillet. Inspectors must name the joint correctly
because codes, procedures, and symbols all key off it.

**on the test.** Expect a described or pictured connection and a "what joint is
this?" question. The two most confused are the **corner** (an L, edges at the
outside) and the **edge** (faces together, weld along the lined-up edges). A tee
is a T; a lap is an overlap.

**memory hook.** **B-L-T-C-E: Butt, Lap, Tee, Corner, Edge** — *"BLT, see?"*

## 5.2 Groove welds vs. fillet welds

**what it is.** Almost every weld you inspect is one of two big families:

- A **fillet weld** is a roughly **triangular** weld deposited in the **inside
  corner** where two surfaces meet at an angle — the classic tee-joint and
  lap-joint weld. No special edge preparation is needed; you just fill the
  corner.
- A **groove weld** fills a **groove prepared between the two pieces** — the edges
  are shaped (beveled, squared, etc.) to leave a gap the weld metal fills. Groove
  welds are the standard way to join butt joints and are used wherever you need
  the weld to penetrate through the joint.

**why it matters.** The two families are measured and judged differently. A fillet
is sized by its **leg/throat**; a groove is judged on **penetration and fusion
through the prepared joint**. Many groove welds are **full-penetration** (they
fuse the entire thickness) and carry the highest structural demand.

**on the test.** "Triangle in a corner, no prep" = fillet. "Shaped edges, filled
gap, often full thickness" = groove. Watch for questions that pair a **joint
type** with the **likely weld**: tee/lap → fillet; butt → groove.

**memory hook.** **Fillet fills a corner; a groove fills a gap.**

## 5.3 The common groove types

**what it is.** A groove is named by the **shape the prepared edges make**. The
common ones, described by what their cross-section looks like:

- **Square groove** — edges left square (or nearly), a small gap between them;
  used on thin material.
- **V-groove** — both edges beveled outward so the opening looks like a **V**.
- **Bevel groove** — only **one** edge beveled; the other stays square (half a V).
- **U-groove** — edges curved so the opening looks like a **U**; uses less weld
  metal than a V on thick plate.
- **J-groove** — only one edge curved (half a U), the other square.

Two more terms ride along: a **single** groove is prepared from one side; a
**double** groove is prepared from **both** sides (a double-V looks like an X in
cross-section) and is used on thick material to balance shrinkage.

**why it matters.** Groove shape drives **how much weld metal** a joint needs and
**how the welder reaches the root**. Thicker plate favors U and J shapes to save
filler and reduce distortion. The shape is also spelled out on the weld symbol, so
naming it is part of reading a drawing.

**on the test.** Match the letter to the shape: **V** = both edges beveled, **U**
= both edges curved, **bevel** = one edge beveled, **J** = one edge curved.
"Prepared from both sides" = double.

**memory hook.** **V and U take two; bevel and J take one** (one prepared edge).

## 5.4 Parts and terms of a weld

**what it is.** Inspectors describe welds with a fixed vocabulary. Learn these
terms as **locations on the weld**:

- **Root** — the **bottom of the joint**, the point or area deepest in, where the
  two pieces come closest. **Root penetration / root fusion** happen here, and
  many failures start here.
- **Face** — the **exposed outer surface** of a completed weld (the side you see).
- **Toe** — the **line where the weld face meets the base metal** — the edge of the
  weld. Cracks and undercut love to live at the toe because stress concentrates
  there.
- **Leg** (fillet) — the distance from the **joint root to the toe** along each
  fused face; an equal-leg fillet has two equal legs.
- **Throat** (fillet) — the shortest distance from the **root to the weld face**;
  the **theoretical throat** is the height of the largest triangle that fits inside
  the weld and is what the weld's strength is figured on.
- **Reinforcement** — weld metal that sits **above the surface** of the base metal
  beyond what's needed to fill the joint. **Face reinforcement** is on the front;
  **root reinforcement** is on the back of a groove weld.

**why it matters.** Acceptance criteria are written in these terms — a code may
limit how much **reinforcement** is allowed or require a smooth transition at the
**toe**. If you can't name the part, you can't apply the rule.

**on the test.** Toe = weld-meets-base edge. Root = deepest point of the joint.
Reinforcement = excess metal above flush. Throat = shortest root-to-face distance.
These show up constantly, both here and in the discontinuities chapter.

**memory hook.** **Root is down, face is out, toe is the edge, reinforcement is
extra.**

## 5.5 Sizing a fillet weld: leg and throat

**what it is.** A fillet's **size** is its **leg length** — for an equal-leg
fillet, the length of one of the two equal sides of that triangle. The
**throat** (the strength dimension) is shorter than the leg. For a standard
equal-leg fillet with a flat or slightly convex face, the theoretical throat is
about **0.707 times the leg** (that's the leg multiplied by the sine of 45°).

**why it matters.** Engineers specify the **leg** on the drawing because it is easy
to measure with a fillet gauge, but the weld carries load through the **throat**.
An inspector measures the leg, checks it against the symbol, and watches for a weld
that is **undersized** (too small a leg) or has **insufficient throat** from a
deeply concave face.

**on the test.** "Size of a fillet weld" = **leg length**. Throat is the
**strength**/shortest dimension. Remember the rough **0.707** relationship for an
equal-leg fillet. A **convex** fillet adds metal above the theoretical face;
a **concave** fillet can thin the throat.

**memory hook.** **Leg is what you measure; throat is what holds.**

## 5.6 Welding positions — the idea

**what it is.** The **position** describes **how the joint is oriented** while it's
being welded — which way gravity is pulling on the molten puddle. The four basic
positions:

- **Flat** — welding on the **top** of the joint, puddle held up by the plate
  below it; the easiest position.
- **Horizontal** — welding along a **side-to-side (horizontal) line**, the puddle
  fighting to sag downward.
- **Vertical** — welding **up or down a vertical line**.
- **Overhead** — welding on the **underside**, puddle fighting gravity the whole
  time; the hardest.

**why it matters.** Position changes difficulty and the skill a welder must prove.
A welder qualified only in the easy positions may not be allowed to weld in the
hard ones. Procedures and welder qualifications are **position-specific**, so the
inspector must recognize the position to check that the right person is doing the
right work.

**on the test.** Flat is easiest, overhead is hardest. Expect the position to be
described by the joint's orientation, not by a number alone, and then asked to
name it or rank its difficulty.

**memory hook.** **Flat, Horizontal, Vertical, Overhead — easiest to hardest, the
ladder of gravity.**

## 5.7 Position numbers and letters (plate and pipe)

**what it is.** Codes label welder/procedure qualification positions with a
**number for the position** and a **letter for the weld family** — **G for groove**
and **F for fillet**. The numbers run from easiest to hardest:

- **1 = flat, 2 = horizontal, 3 = vertical, 4 = overhead.**
  So **1G** is a flat groove, **3F** a vertical fillet, **4G** an overhead groove,
  and so on.

For **pipe**, the pipe can be rotated or fixed, which adds positions beyond the
four:

- **1G (pipe)** — pipe **horizontal and rotated** so welding stays in the flat
  position; easiest.
- **2G (pipe)** — pipe **vertical, fixed**, weld runs horizontally around it.
- **5G (pipe)** — pipe **horizontal and fixed** (can't rotate); the welder works
  flat, vertical, and overhead around the circumference in one weld.
- **6G (pipe)** — pipe **fixed at a 45° angle**; the toughest common test because
  it blends every position at once.

**why it matters.** A welder who passes a harder position is generally qualified
for the easier ones it covers — **6G is prized** because it qualifies the welder
across the widest range of pipe work. Inspectors verify that a welder's
qualification position actually covers the work being performed.

**on the test.** Match number to position (1–4 = flat/horizontal/vertical/
overhead), letter to weld (G/F), and know that **6G (45° fixed pipe)** is the
broadest, hardest common pipe test, with **5G** (fixed horizontal pipe) close
behind.

**memory hook.** **G is groove, F is fillet; on pipe, 6G is the boss** (45°, all
positions at once).

## 5.8 The welding symbol — the big picture

**what it is.** A **welding symbol** is the shorthand an engineer draws on a print
to tell the welder exactly what weld to make, where, and how big — without a
paragraph of text. The symbol you read on the drawing is governed by a standard
that exists only to define these symbols; this book teaches the **principles** of
reading it, in our own words, not any chart from that standard.

The symbol is built around a few parts:

- A **reference line** — a **horizontal line** that is the backbone of the symbol;
  everything attaches to it.
- An **arrow** — runs from one end of the reference line and **points at the joint**
  being welded.
- A **tail** (optional) — a forked end on the other side of the reference line that
  holds **extra information**: the process, a specification, or a note. If there's
  nothing to add, the tail is left off.
- The **weld symbol** itself — a small mark (a triangle for a fillet, shapes for
  groove types) **attached to the reference line** that says *what kind* of weld.
- **Dimensions and data** placed around the weld symbol — size, length, spacing,
  angle, and finish.

**why it matters.** The symbol is the instruction the weld must match. Reading it
correctly is the difference between accepting a correct weld and rejecting a good
one (or passing a wrong one). This is bread-and-butter inspector work.

**on the test.** Know the **named parts** — reference line, arrow, tail, weld
symbol — and what each does. The arrow **points to the joint**; the tail holds
**reference info** like the process or spec.

**memory hook.** **Reference line carries it, arrow points it, tail explains it.**

## 5.9 Arrow side vs. other side

**what it is.** The single most important reading rule: the welding symbol uses the
**reference line** to tell you **which side of the joint** the weld goes on.

- A weld symbol drawn **below the reference line** means the weld is on the
  **arrow side** — the side the arrow points to.
- A weld symbol drawn **above the reference line** means the weld is on the
  **other side** — the side opposite the arrow.
- A weld symbol shown **on both sides of the reference line** means weld **both
  sides** of the joint.

The **arrow** itself can break or jog to point at a specific member (for example,
to show which plate of a corner joint gets the bevel). When the order of operations
matters, the symbol can also show what's done arrow side versus other side.

**why it matters.** Put the weld on the wrong face and the joint can be wrong even
if the weld is perfect. Inspectors constantly translate "which side of the line"
into "which face of the steel," so this rule has to be automatic.

**on the test.** This is a guaranteed question. **Below the line = arrow side;
above the line = other side; both = both sides.** The arrow always points at the
joint.

**memory hook.** **Below points down to the arrow side; above flips to the other
side.**

## 5.10 Dimensions and extra data on the symbol

**what it is.** Once you know the side and the weld type, the **numbers and marks**
around the weld symbol fill in the details:

- **Size** — for a fillet, the **leg length**, shown to the **left** of the weld
  symbol.
- **Length** of the weld and, for stitch/intermittent welds, the **pitch** (the
  center-to-center spacing) — shown to the **right**.
- **Field weld flag** — a small flag at the junction of arrow and reference line
  means **"weld this in the field,"** not in the shop.
- **Weld-all-around** — a **circle** at that same junction means **weld
  completely around the joint**.
- **Contour and finish** — added marks calling for a **flush** or **convex**
  finish and how it's to be achieved.
- The **tail** still carries the **process, spec, or note**.

**why it matters.** These details set the acceptance bar: required leg size,
required length and spacing, whether it's a field weld, whether it wraps the joint.
Miss one and you may accept an undersized or short weld.

**on the test.** Know the two "junction" symbols cold: a **flag = field weld**,
a **circle = weld all around**. Fillet **size sits left**, **length/pitch sit
right**, the **tail holds the process or spec**.

**memory hook.** **Flag = field, circle = all around; size left, length right, tail
last.**

\newpage

## Chapter 5 Drill

**Q1.** Two plates meet edge to edge in the same plane. Which joint is this?
A. Lap joint
B. Butt joint
C. Tee joint
D. Edge joint

**Q2.** A weld deposited in the inside corner where two surfaces meet at an angle, with no edge preparation, is a:
A. Plug weld
B. Groove weld
C. Fillet weld
D. Surfacing weld

**Q3.** On a welding symbol, the part that points at the joint to be welded is the:
A. Reference line
B. Tail
C. Arrow
D. Weld symbol

**Q4.** A weld symbol drawn below the reference line indicates the weld is on the:
A. Arrow side
B. Other side (opposite the arrow)
C. Both sides
D. Field side

**Q5.** The bottom of the joint, where the two pieces come closest together, is the:
A. Face
B. Root
C. Toe
D. Reinforcement

**Q6.** Which joint forms the shape of the letter T?
A. Corner joint
B. Tee joint
C. Lap joint
D. Edge joint

**Q7.** Weld metal that sits above the surface of the base metal, beyond what is needed to fill the joint, is called:
A. Throat
B. Leg
C. Penetration
D. Reinforcement

**Q8.** For a standard equal-leg fillet weld, the "size" specified on the drawing refers to the:
A. Throat
B. Reinforcement height
C. Root opening
D. Leg length

**Q9.** A groove with only one edge beveled and the other left square is a:
A. V-groove
B. Bevel groove
C. U-groove
D. Square groove

**Q10.** The line where the weld face meets the base metal — a common site for cracks and undercut — is the:
A. Root
B. Throat
C. Face
D. Toe

**Q11.** On a welding symbol, the optional forked feature that holds the process, specification, or a note is the:
A. Arrow
B. Reference line
C. Tail
D. Field flag

**Q12.** Which weld family is the standard choice for joining a butt joint that must be welded through its thickness?
A. Fillet weld
B. Groove weld
C. Spot weld
D. Seam weld

**Q13.** A small flag at the junction of the arrow and reference line means:
A. Weld this in the field, not the shop
B. Weld all around the joint
C. Grind the weld flush
D. The weld is on the other side

**Q14.** For an equal-leg fillet, the theoretical throat is approximately what fraction of the leg?
A. 0.707 times the leg
B. 1.0 times the leg
C. 0.5 times the leg
D. 1.414 times the leg

**Q15.** Two pieces overlap, one lying partly on top of the other. This is a:
A. Butt joint
B. Edge joint
C. Corner joint
D. Lap joint

**Q16.** In position-and-letter labeling, the letter "F" stands for which weld family?
A. Flat
B. Field
C. Full-penetration
D. Fillet

**Q17.** Which welding position is generally the most difficult because the puddle fights gravity throughout?
A. Flat
B. Horizontal
C. Overhead
D. Vertical

**Q18.** A circle placed at the junction of the arrow and reference line on a welding symbol means:
A. Weld all the way around the joint
B. This is a field weld
C. Inspect by radiography
D. Grind to a convex contour

**Q19.** The pipe test position in which the pipe is fixed at a 45° angle, blending all positions at once, is:
A. 1G
B. 6G
C. 2G
D. 5G

**Q20.** The shortest distance from the root of a fillet weld to its face — the dimension its strength is figured on — is the:
A. Leg
B. Toe
C. Throat
D. Reinforcement

**Q21.** Which groove type, in cross-section, looks like both edges curved into a U shape?
A. U-groove
B. V-groove
C. Bevel groove
D. J-groove

**Q22.** A weld symbol shown on both sides of the reference line indicates:
A. Weld the arrow side only
B. Weld both sides of the joint
C. Weld the other side only
D. The drawing is in error

**Q23.** Two pieces meet at an outside corner, forming an L. This joint is a:
A. Tee joint
B. Lap joint
C. Butt joint
D. Corner joint

**Q24.** Which statement about welding position numbers is correct?
A. 1 is overhead and 4 is flat
B. Numbers apply only to pipe, never plate
C. 1 is flat and 4 is overhead
D. The numbers describe the weld family, not the position

**Q25.** A "double-V" groove is best described as a groove that is:
A. Twice as wide as a single V
B. Prepared from both sides of the joint
C. Used only on thin sheet
D. Welded without any root opening

**Q26.** The exposed outer surface of a completed weld is the weld:
A. Root
B. Toe
C. Leg
D. Face

**Q27.** Why is a 6G pipe qualification especially valued?
A. It qualifies a welder across the widest range of pipe positions
B. It is the easiest position to pass
C. It applies only to fillet welds
D. It requires no welder skill, only a fixture

**Q28.** On a welding symbol, the fillet weld size is conventionally placed:
A. To the left of the weld symbol
B. To the right of the weld symbol
C. Inside the tail
D. Above the arrow

**Q29.** Two flat pieces lie face to face with their edges lined up and are welded along that common edge. This is a(n):
A. Lap joint
B. Tee joint
C. Edge joint
D. Butt joint

**Q30.** The backbone of a welding symbol, the horizontal line everything else attaches to, is the:
A. Reference line
B. Arrow
C. Tail
D. Extension line

\newpage

### Chapter 5 — Answer Key

**Q1: B** — Edge to edge in the same plane is a butt joint.
**Q2: C** — A triangular weld filling an inside corner with no prep is a fillet weld.
**Q3: C** — The arrow points from the reference line to the joint being welded.
**Q4: A** — A weld symbol below the reference line places the weld on the arrow side.
**Q5: B** — The root is the deepest part of the joint, where the pieces come closest.
**Q6: B** — A tee joint forms the letter T; an L would be a corner joint.
**Q7: D** — Excess metal above the flush surface is reinforcement.
**Q8: D** — A fillet's specified size is its leg length, easily checked with a gauge.
**Q9: B** — One edge beveled, one square, is a bevel groove (half a V).
**Q10: D** — The toe is where the weld face meets base metal, a stress-concentration site.
**Q11: C** — The tail carries the process, spec, or note; it's omitted when unused.
**Q12: B** — Groove welds fill prepared joints and are standard for butt joints needing through-thickness fusion.
**Q13: A** — A flag at the arrow/reference junction designates a field weld.
**Q14: A** — For an equal-leg fillet the throat is about 0.707 × leg (sin 45°).
**Q15: D** — Overlapping pieces form a lap joint.
**Q16: D** — F = fillet; G = groove. (Flat is a position, labeled by number.)
**Q17: C** — Overhead is hardest; the puddle fights gravity throughout.
**Q18: A** — A circle at that junction means weld all around the joint.
**Q19: B** — 6G is the fixed 45° pipe test that blends all positions; the hardest common one.
**Q20: C** — The throat is the shortest root-to-face distance and governs strength.
**Q21: A** — Both edges curved into a U shape make a U-groove.
**Q22: B** — A weld symbol above and below the line calls for welding both sides.
**Q23: D** — Two pieces meeting at an outside corner (an L) form a corner joint.
**Q24: C** — Positions run 1 = flat, 2 = horizontal, 3 = vertical, 4 = overhead.
**Q25: B** — A double groove is prepared from both sides; a double-V looks like an X in section.
**Q26: D** — The face is the exposed outer surface of the finished weld.
**Q27: A** — 6G covers the widest range of pipe positions, so it qualifies a welder broadly.
**Q28: A** — By convention the fillet size sits to the left of the weld symbol; length/pitch to the right.
**Q29: C** — Faces together with edges lined up, welded along that edge, is an edge joint.
**Q30: A** — The reference line is the horizontal backbone everything attaches to.

\newpage
