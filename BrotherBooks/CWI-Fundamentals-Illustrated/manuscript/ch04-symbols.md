# Chapter 4 — Weld and Examination Symbols

A drawing has to tell the welder exactly what weld to make, where to make it, and how big it must be, and it has to do that without pages of notes. Welding symbols are the shorthand that does this job, and examination symbols do the same for nondestructive testing. As an inspector you will read these symbols every day, and you cannot check a weld against a drawing you cannot read.

## Why Symbols Exist

Picture a structural drawing for a single beam connection. It might call for fillet welds on both sides of a stiffener, a groove weld on a flange, a field weld at the column, and magnetic particle testing on the flange weld. Writing all of that out in sentences would clutter the drawing and leave room for mistakes. A symbol packs the same information into a small, standard picture that any trained person can read the same way.

The system used in the United States is published by the American Welding Society in **AWS A2.4**, which covers symbols for welding, brazing, and nondestructive examination. The terms used with those symbols (fillet weld, groove angle, root opening and so on) are defined in the AWS terms-and-definitions standard, AWS A3.0. You do not need to memorize either document, but you must know the system well enough to read any symbol you are handed.

Symbols help three groups of people:

- **The designer** puts the engineering requirement on paper in a compact form.
- **The welder and fitter** learn what joint preparation to cut and what weld to deposit.
- **The inspector** knows what to measure and what the finished weld must look like.

If the symbol is wrong or misread, the wrong weld gets made, and that weld may look fine while being too small or on the wrong side of the joint. That is why the exam spends so much time on symbol reading.

### Welding symbol versus weld symbol

These two terms sound almost the same, and the exam uses that on purpose.

- The **weld symbol** (also called the basic weld symbol) is the small shape that shows the *type* of weld: a triangle for a fillet, a V for a V-groove, a rectangle for a plug or slot, and so on.
- The **welding symbol** is the *whole assembly*: reference line, arrow, weld symbol, dimensions, supplementary symbols, and tail.

So the weld symbol is one part of the welding symbol. A welding symbol can carry more than one weld symbol (for example, a fillet on each side of the reference line), but it always has a reference line and an arrow.

> **Memory aid:** "Weld" is the shape; "welding" is the whole sentence. The longer word names the larger thing.

> **What the exam asks:** Expect a direct question on the difference between a weld symbol and a welding symbol, and expect wrong answers that swap the two terms.

## The Parts of the Welding Symbol

Every welding symbol is built on the same frame. Learn where each piece sits and you can read symbols you have never seen before.

![Labeled welding symbol showing reference line, arrow, tail, fillet weld symbols, size, length-pitch, field-weld flag and weld-all-around circle](../images/diagrams/ch04-symbol-anatomy.png)

*Figure 4-1. The parts of a welding symbol. Notice where each item sits relative to the reference line: sizes to the left of the weld symbol, length and pitch to the right, the flag and circle at the arrow end, and the tail at the far end.*

### Reference line

The **reference line** is the horizontal line that everything else hangs on. It is the one element that every welding symbol must have. It is always drawn horizontal, parallel to the bottom of the drawing. Weld symbols and their dimensions are placed above it, below it, or (for a few weld types) centered on it.

### Arrow

The **arrow** connects the reference line to the joint. It can leave either end of the reference line and can point at any angle, but it must touch the joint (or the line that represents the joint) where the weld is wanted. The side of the joint the arrow touches is called the **arrow side**. The opposite side is the **other side**.

When a symbol has more than one reference line stacked on the same arrow, the line closest to the arrow is the first operation, the next line out is the second, and so on. This is how a drawing shows a sequence, such as "make the groove weld, then back gouge, then make the back weld."

### Tail

The **tail** is the V-shaped fork at the end of the reference line away from the arrow. It holds information that does not fit anywhere else: the welding process (such as SMAW or GMAW), a welding procedure specification (WPS) number, a reference to a detail or note, or a statement such as "CJP" for complete joint penetration. When no such information is needed, the tail may be left off.

Process abbreviations in the tail are the standard AWS letter codes, the same ones you learned in Chapter 2: SMAW, GMAW, FCAW, GTAW, SAW, and so on.

### Basic weld symbol

The **basic weld symbol** sits on the reference line and tells the weld type. Its position (below or above the line) tells which side of the joint gets the weld. The full set of shapes is covered later in this chapter.

### Dimensions and other data

Numbers around the weld symbol give size, length, pitch, root opening, groove angle, number of welds, and similar data. Each kind of number has a fixed home. Size goes to the left of the weld symbol; length and pitch go to the right; root opening goes inside a groove symbol; groove angle goes just outside it. Because the location tells you what the number means, you rarely see units or labels on a welding symbol. A fraction to the left of a fillet triangle is the fillet size, period.

### Supplementary symbols

**Supplementary symbols** add instructions that the basic shape cannot carry by itself:

- **Weld-all-around**: a small circle at the point where the arrow meets the reference line. The weld goes completely around the joint, such as around a pipe or a tube end.
- **Field weld**: a small flag at the same point. The weld is made at the job site (in the field) instead of in the shop.
- **Melt-through**, **backing**, **spacer**, and **contour** symbols, which are covered later in this chapter.

### Finish symbols

A **finish symbol** is a letter placed with a contour symbol to tell how the contour is to be produced, for example G for grinding or M for machining. These come up again in the section on contours.

> **What the exam asks:** You will be asked to name an element of the welding symbol from a description ("the circle at the junction of the arrow and reference line indicates…"), and to say which element is always required (the reference line).

## Arrow Side, Other Side, and Both Sides

This is the single most tested idea in symbol reading, so take your time with it.

![Three welding symbols for a T-joint: fillet below the line welds the arrow side, fillet above the line welds the other side, fillets on both sides weld both sides](../images/diagrams/ch04-arrow-vs-other-side.png)

*Figure 4-2. Where the weld symbol sits decides where the weld goes. Below the reference line means the arrow side; above means the other side; on both sides of the line means both sides of the joint.*

The rule is simple:

- Weld symbol **below** the reference line: weld on the **arrow side** of the joint.
- Weld symbol **above** the reference line: weld on the **other side** of the joint.
- Weld symbols **above and below**: weld on **both sides**.

In Figure 4-2 the arrow touches the left corner of the T-joint stem every time. In the first drawing the fillet triangle hangs below the line, so the fillet goes where the arrow touches. In the second, the triangle sits above the line, so the fillet goes on the opposite corner, even though the arrow still points at the left. In the third, triangles on both sides call for a fillet on each corner.

Two points trip people up:

1. **The direction of the tail does not matter.** The reference line can run left from the arrow or right from it. Below is still the arrow side and above is still the other side. Do not try to "flip" the meaning when the tail points the other way.
2. **The arrow side is not "the side you are looking at."** It is the side of the joint the arrow actually touches. On a drawing of a T-joint seen from the end, the arrow side might be the left corner, the right corner, the near face, or the far face. Follow the arrowhead.

A few weld symbols, such as resistance spot and seam welds, have no arrow-side or other-side meaning. In those cases the symbol is drawn centered across the reference line.

### Fillet, bevel, and J orientation

The fillet, bevel, and J-groove symbols each have one vertical leg. That vertical leg is **always drawn on the left**, no matter which way the arrow or tail points. You can see this in every fillet in Figure 4-1 and Figure 4-2. The symbol shape does not show which plate gets the bevel or which leg of the fillet is which. Other parts of the symbol (and the drawing itself) do that.

> **Memory aid:** "Arrow is below, other is over." Read the line as a floor: what hangs underneath points at the arrow's side.

> **What the exam asks:** Picture questions show a symbol and ask which side of the joint is welded. Watch for symbols with the tail on the left, and for "other side" symbols where the arrow seems to point right at the weld location.

## The Arrow-Line Break: Which Member Gets Prepared

A V-groove or U-groove is symmetrical, so both members are prepared the same way. A bevel-groove or J-groove is not. Only one member gets cut; the other keeps a square edge. The symbol has to say which one.

![Bevel-groove welding symbol whose arrow line has a definite bend, with the arrow pointing at the plate that is beveled](../images/diagrams/ch04-arrow-break.png)

*Figure 4-3. A break (bend) in the arrow line points toward the member that gets the bevel. Here the left plate is beveled and the right plate is left square.*

The drafter shows this with an **arrow-line break**: the arrow line has a sharp bend in it, and the arrowhead after the bend points at the member to be prepared. In Figure 4-3 the bevel symbol is below the reference line (arrow side), and the bent arrow touches the left plate, which is the one with the bevel cut on it.

Rules to remember:

- The break is used with bevel-groove and J-groove symbols, and with flare-bevel grooves where one member must be identified.
- If there is no break, the drawing is telling you that it does not matter which member is prepared, or that it is obvious from the drawing (for example, in a T-joint where only the stem can be beveled).
- The break says *which member* is cut. The position of the symbol (above or below the line) still says *which side of the joint* gets the weld. These are two separate questions.

> **What the exam asks:** Expect "What does the break in the arrow line indicate?" The answer is the member to be beveled or J-grooved, not the side of the weld, not the weld sequence, and not the start point.

## Basic Weld Symbols

Figure 4-4 shows the basic weld symbols drawn on the arrow side. Learn each shape well enough to name it on sight.

![Chart of basic weld symbols: fillet, square groove, V-groove, bevel groove, U-groove, J-groove, flare-V groove, flare-bevel groove, plug or slot, spot, seam, surfacing](../images/diagrams/ch04-basic-symbols-chart.png)

*Figure 4-4. Basic weld symbols, all shown below the reference line (arrow side). Each shape is a rough sketch of the weld's cross section or of the joint preparation.*

### Fillet

A right triangle with the vertical leg on the left. It looks like the cross section of a fillet weld sitting in a corner. Fillet welds are used on T-joints, lap joints, and corner joints.

### Groove symbols

Groove symbols show the shape of the edge preparation, so the drawing of the symbol looks like the groove itself:

- **Square groove**: two parallel vertical lines. The edges are left square, with or without a root opening.
- **V-groove**: a V. Both members are beveled.
- **Bevel groove**: one vertical line and one slanted line. Only one member is beveled. Vertical leg on the left.
- **U-groove**: a U shape. Both members are given a curved (J-shaped) preparation that together form a U.
- **J-groove**: a vertical line with a curved line beside it. Only one member gets the curved preparation. Vertical leg on the left.
- **Flare-V groove**: two curves facing away from each other, like ) (. Used where two rounded members (such as two bars or two bent edges) meet and form a natural V-shaped groove.
- **Flare-bevel groove**: one straight line and one curve. Used where a rounded member meets a flat one, such as a bar or tube laid against a plate.

A groove symbol on both sides of the reference line makes a **double** groove: double-V, double-bevel, double-U, double-J. A square-groove symbol on both sides means a square-groove weld welded from both sides.

### Plug and slot

A rectangle. **Plug** welds fill a round hole in one member of a lap joint; **slot** welds fill an elongated hole. Both use the same symbol. The dimensions and the drawing tell which one is meant: a plug weld is given a diameter, while a slot weld is given a width and a length, and its orientation is shown on the drawing.

Plug and slot symbols are placed on the side of the line that matches the member with the hole. Below the line means the hole is in the arrow-side member.

### Spot and projection

A circle. A **spot** weld joins overlapping sheets at a point. For resistance spot welding the circle is usually centered on the reference line because the weld has no arrow or other side. For processes that weld from one side (such as an arc spot weld made through the top sheet), the circle goes above or below the line to show which side the weld is made from. Projection welds also use the circle, with the process given in the tail.

### Seam

A circle with two horizontal lines running through it. A **seam** weld is a continuous line of overlapping spots, as made by roller electrodes. Like the spot symbol, it is centered on the line when side has no meaning.

### Surfacing

Two small half-circles side by side, hanging below the line. **Surfacing** is weld metal laid on a surface (for hardfacing, buildup, or cladding) rather than to join two parts. The surfacing symbol is always drawn on the arrow side, below the line, because it has no other side. The number to its left is the minimum thickness of the built-up layer.

### Back weld and backing weld

A half-circle (open, not filled) placed on the side of the reference line **opposite** the groove symbol. It means a weld on the back of a groove weld. The same shape is used for two different operations:

- A **back weld** is made *after* the groove weld, on the root side.
- A **backing weld** is made *before* the groove weld, to support the root.

Because the shape is the same, the drawing must tell you which one is meant, usually with a note, a WPS reference in the tail, or stacked reference lines that show the order.

### Edge

The **edge weld** symbol is used where the edges of two or more parallel (or nearly parallel) members are welded together, as on a flanged edge of sheet metal. It is not shown in Figure 4-4. Learn what it is used for; the exam usually tests it only by name.

> **What the exam asks:** Name-the-shape questions are common. The pairs most often confused are bevel versus J, V versus U, flare-V versus flare-bevel, and spot versus seam. Also expect "Which symbol is used for both plug and slot welds?"

## Fillet Weld Dimensions

Fillet weld dimensions are read in a fixed order, left to right: **size, symbol, length, pitch**.

### Size

The **fillet size** goes to the left of the triangle, on the same side of the line as the triangle. A "1/4" there means a 1/4-in fillet. When the legs are equal, one number is enough. When the legs are unequal, the size is written with both legs, such as 1/4 × 3/8, and the drawing must show which leg goes on which member.

If a fillet appears on both sides of the line, each side gets its own size, even when the sizes are the same. A dimension on the arrow side tells you nothing about the other side.

### Length

The **length** of the weld goes to the right of the triangle. If no length is shown, the weld runs the full length of the joint, or between the points where the joint changes direction sharply. A weld-all-around circle overrides that and carries the weld around the corners.

### Pitch and intermittent welds

An **intermittent** fillet weld is a series of short welds with gaps between them. The symbol shows it with two numbers separated by a hyphen to the right of the triangle: **length-pitch**. A note of "2-6" means 2-in-long weld segments, with a **pitch** of 6 in. Pitch is the **center-to-center** distance between segments, not the gap between them. With 2-in welds on 6-in centers, the clear gap between welds is 4 in.

![Two welding symbols for intermittent fillets: on the left, fillet symbols aligned above and below the line with 1/4 and 2-6; on the right, the same fillets offset from each other](../images/diagrams/ch04-intermittent-fillets.png)

*Figure 4-5. Chain-intermittent fillets have their weld symbols lined up directly opposite each other. Staggered-intermittent fillets have the symbols offset along the reference line.*

When intermittent welds are on both sides of a joint, there are two ways to arrange them:

- **Chain intermittent**: the segments on the two sides are directly opposite each other. On the symbol, the two triangles are lined up one above the other (left side of Figure 4-5).
- **Staggered intermittent**: the segments on one side fall opposite the gaps on the other side. On the symbol, the two triangles are offset, one shifted along the line from the other (right side of Figure 4-5).

The numbers are the same in both cases. Only the alignment of the triangles tells you chain or staggered, so look at the shapes, not just the numbers.

> **Memory aid:** A chain has links lined up; a staggered crowd is out of step.

> **What the exam asks:** You will be asked to compute something from length and pitch (such as the gap between welds, or how many segments fit on a joint), and to tell chain from staggered by symbol layout. The classic trap is treating pitch as the gap.

## Groove Weld Dimensions

Groove welds carry more numbers than fillets, and each number has its own home.

![V-groove welding symbol with 1/2 (5/8) to the left of the symbol, 1/8 inside the symbol, and 60 degrees below the symbol](../images/diagrams/ch04-groove-dimensions.png)

*Figure 4-6. Groove weld dimensions. The depth of groove preparation (S) and the groove weld size (E) go to the left; the root opening goes inside the symbol; the groove angle goes outside it.*

### Depth of groove preparation and groove weld size

To the left of a groove symbol you may see a pair of numbers like **1/2 (5/8)**:

- The number **outside** the parentheses is the **depth of groove preparation**, often labeled S. It tells the fitter how deep to cut the bevel or groove.
- The number **inside** the parentheses is the **groove weld size**, often labeled E. This is the effective throat of the finished weld, the depth of weld the engineer is counting on for strength.

The two can differ. The weld size can be smaller than the preparation depth (for example, a partial joint penetration weld that does not fully fill the root), or larger than it when the process reliably penetrates beyond the bottom of the preparation, as in Figure 4-6. The inspector checks against the weld size in parentheses when judging the throat.

If only the weld size in parentheses is shown, the depth of preparation is left to the WPS. If no size is shown at all on a single-groove or symmetrical double-groove weld, the usual reading is that complete joint penetration is required. Many drawings remove all doubt by writing **CJP** in the tail. Partial joint penetration welds always need their size shown, because the drawing must say how much is enough.

### Root opening

The **root opening** is written **inside** the groove symbol, between its legs. In Figure 4-6 the 1/8 inside the V calls for a 1/8-in gap between the members at the root. A zero root opening may be shown as 0 or simply left out, depending on the drawing.

### Groove angle

The **groove angle** is written **outside** the symbol, beyond its open end: below the symbol on the arrow side, above it on the other side. In Figure 4-6 the 60° is the included angle of the V. For a bevel-groove symbol, the number in this spot is the **bevel angle** of the one prepared member, since only one member is cut. On a double-groove symbol each side gets its own angle.

### Groove radius and land

U- and J-grooves also have a **groove radius** and sometimes a **root face** (land). These are not written on the symbol itself. They are given on a cross-section or detail drawing, or in other data, usually with a reference to it in the tail.

> **Memory aid:** "Open inside, angle outside." The root opening sits in the root of the V; the angle opens out past its mouth.

> **What the exam asks:** Expect to identify which number is the weld size (the one in parentheses), which is the root opening (inside), and which is the groove angle (outside). A common trap gives the depth of preparation as the effective throat.

## Plug, Slot, Spot, and Seam Dimensions

### Plug welds

For a plug weld:

- The **diameter** of the hole (at its base, where it meets the other member) goes to the left of the rectangle.
- The **included angle of countersink**, if the hole is countersunk, goes just outside the symbol.
- The **depth of filling** goes inside the rectangle. If no depth is shown, the hole is filled completely.
- The **pitch** (center-to-center spacing) goes to the right.
- The **number** of plug welds, if needed, goes in parentheses near the symbol.

### Slot welds

A slot weld uses the same rectangle. The **width** of the slot goes to the left, and the **length** and **pitch** go to the right as length-pitch. The direction the slots run is shown on the drawing, usually in a detail, because the symbol cannot show it.

### Spot welds

For spot welds, the **size** (diameter of the weld at the faying surface) or the required **shear strength** per spot goes to the left of the circle. The **pitch** goes to the right. The **number of spot welds** is shown in parentheses near the symbol. If the spots run in a line, the drawing gives the extent of that line.

### Seam welds

For seam welds, the **width** of the seam goes to the left and the **length** to the right. If the seam is intermittent, length and pitch are given as for fillets.

> **What the exam asks:** Most questions here are "what does the number to the left of the symbol mean?" For plug welds that is the hole diameter; for spot welds it is the spot size or strength; for slot welds it is the width.

## Supplementary Symbols

Supplementary symbols carry information that changes how the weld is made or what it must look like when done.

![Supplementary symbols: weld-all-around circle, field-weld flag, filled melt-through symbol over a V-groove, and flat, convex and concave contour marks under fillet symbols](../images/diagrams/ch04-supplementary-symbols.png)

*Figure 4-7. Supplementary symbols. The circle and flag sit at the arrow end of the reference line. Melt-through is drawn on the side opposite the groove symbol. Contour marks sit just beyond the weld symbol.*

### Weld-all-around

The **circle** at the junction of the arrow and reference line means the weld continues all the way around the joint. It is common on pipe-to-plate, tube, and column base welds. Without it, a weld called out on one face of a rectangular tube would stop at the corners.

### Field weld

The **flag** at the junction means the weld is made in the field, not in the shop. This matters for planning, for which inspector covers the weld, and sometimes for which procedure applies. Without a flag, the weld is a shop weld.

The circle and flag can appear together: a weld all around, made in the field.

### Melt-through

The **melt-through** symbol is a **filled** (solid black) half-circle placed on the side of the reference line **opposite** the groove symbol. It means the weld is made from one side and must show complete joint penetration with visible root reinforcement on the far side. A height for that reinforcement may be shown to the left of the symbol.

Do not confuse it with the back/backing weld symbol. The shapes are nearly the same, but:

- **Open** half-circle: a separate back weld or backing weld is deposited on the root side.
- **Filled** half-circle: no second weld; the root side must simply show melt-through from the single-sided weld.

### Backing

A **backing** symbol (a small rectangle on the side opposite the groove symbol) shows that a backing strip or bar is used. If the backing is to be removed after welding, the letter **R** is placed inside the rectangle. The backing material and size are given in the tail or a note.

### Spacer

A **spacer** is a strip of metal inserted in the root of a double-groove joint to hold the root opening. Its symbol is a rectangle placed across the reference line, inside the groove symbol. The spacer material and size go in the tail or a note.

### Consumable insert

A **consumable insert** (a preplaced ring or strip of filler that melts into the root, common in pipe) has its own symbol, a small square on the side opposite the groove symbol, with its class given in the tail.

### Contour and finish

A **contour** symbol tells the shape the finished weld face must have:

- **Flush** or **flat**: a straight line. The face must be level with the surface (for a groove weld) or flat (for a fillet).
- **Convex**: an arc that bulges away from the weld symbol, outward.
- **Concave**: an arc that curves inward toward the weld symbol.

The contour mark sits just beyond the weld symbol, on the same side of the reference line, as in the lower row of Figure 4-7.

A **finish letter** placed with the contour mark tells the method used to get that contour:

- **C**: chipping
- **G**: grinding
- **H**: hammering
- **M**: machining
- **R**: rolling
- **U**: unspecified (any method the shop chooses)

These are the letters you should know. Older drawings may show letters from earlier editions of the standard, such as P for peening; read the drawing's notes if a letter is unfamiliar.

A contour mark **without** a finish letter means the welder must achieve the contour as welded, with no after-treatment. A flush contour with a G means "grind it flush." The letter tells the method; it does not set a degree of smoothness. Surface finish values, where they matter, come from the drawing or the code.

> **Memory aid:** Filled half-moon = "filled through" from one side. Open half-moon = "open for another weld."

> **What the exam asks:** Expect to identify the field-weld flag and the all-around circle, to tell melt-through from a back weld, and to decode a finish letter such as G or M. Questions also ask what a contour symbol without a letter requires.

## Examination (NDE) Symbols

Drawings often say which welds get nondestructive examination and how. AWS A2.4 gives a system for this that is built on the same frame as the welding symbol, so most of what you already learned carries straight over. There is no figure for NDE symbols in this chapter, so read this section closely.

### The frame

An examination symbol has:

- A **reference line**, drawn horizontal, as with welding symbols.
- An **arrow** that touches the part or weld to be examined.
- A **tail** (optional) for a specification, procedure, or acceptance reference.
- **Method letters** on the reference line that name the examination method.

### Method letter designations

The examination method is written as letters in place of a weld symbol. The common ones are:

| Letters | Method |
|---|---|
| VT | Visual testing |
| PT | Penetrant testing (liquid penetrant) |
| MT | Magnetic particle testing |
| UT | Ultrasonic testing |
| RT | Radiographic testing |
| ET | Electromagnetic testing (eddy current) |
| LT | Leak testing |
| AET | Acoustic emission testing |
| NRT | Neutron radiographic testing |
| PRT | Proof testing |

The standard lists a few less common methods as well. The ones in this table are the ones to know for the exam.

### Which side to examine

Placement works exactly like a weld symbol:

- Method letters **below** the line: examine the **arrow side**.
- Method letters **above** the line: examine the **other side**.
- Letters **on both sides**: examine both sides.
- Letters **centered on** the reference line: the side does not matter, or the method examines the whole thickness at once (radiography is a common example).

### All-around and field

The same supplementary marks apply:

- A **circle** at the junction of arrow and reference line means **examine all around**.
- A **flag** at the junction means the examination is done **in the field**.

### Number of examinations and length

- The **number of examinations** is written in **parentheses** next to the method letters, for example RT (4) for four radiographs.
- The **length** of the section to examine is written to the **right** of the method letters. If no length is given, the full length of the weld or part is examined. A drawing may instead call for only part of the length to be examined, such as a partial or random examination, stated as a percentage. Follow the notation the drawing uses.

### Combining methods

More than one method can be called for on one symbol. Methods can be placed on the same reference line (for example MT and UT together) or on multiple reference lines. A welding symbol and an examination symbol can also be combined, with the welding information on one reference line and the examination on another.

### Radiation direction

For radiographic and neutron radiographic examinations, the drawing may show the direction the radiation should travel using a separate direction symbol, with the angle written beside it.

> **What the exam asks:** Expect to decode method letters (MT, PT, UT, RT, VT especially), to tell arrow side from other side for an NDE symbol, and to recognize the all-around circle and field flag in an examination context.

## Common Reading Mistakes the Exam Targets

The exam is less about rare symbols and more about common ones read carelessly. These are the traps that show up again and again.

1. **Reversing arrow side and other side.** Below the line is the arrow side. Always. The tail direction does not change it.
2. **Treating pitch as the gap.** Pitch is center to center. With 3-in welds on 8-in pitch, the gap is 5 in.
3. **Mixing up chain and staggered.** The numbers can be identical; only the alignment of the symbols differs.
4. **Reading the depth of preparation as the weld size.** The weld size (effective throat) is the number in parentheses.
5. **Putting the root opening and groove angle in the wrong places.** Root opening inside the symbol; groove angle outside.
6. **Assuming a size on one side applies to the other.** Each side of a both-sides symbol carries its own dimensions.
7. **Thinking the arrow-line break shows the weld side.** It shows which member is prepared. The weld side comes from the symbol's position.
8. **Confusing melt-through with back weld.** Filled half-circle is melt-through; open half-circle is a back or backing weld.
9. **Confusing "weld symbol" with "welding symbol."** The weld symbol is the shape; the welding symbol is the whole thing.
10. **Missing the flag or circle.** These are small and sit right where the arrow meets the line. Check that corner every time.
11. **Ignoring the tail.** A process, WPS number, or "CJP" in the tail is part of the requirement.
12. **Expecting the fillet's vertical leg to show direction.** The vertical leg is always on the left. It is a drawing convention, not information.

A good habit: read every symbol in the same order. Start at the arrow (what joint, which member, any break?), check the junction (flag? circle?), read below the line (arrow side: shape, size, length, pitch, angle, contour), read above the line (other side: same items), then finish at the tail.

> **What the exam asks:** Many symbol questions have two answers that differ in only one detail (side, size, pitch, chain versus staggered). Read every part of the symbol before choosing.

## Practice Questions

**4-1.** Which element must appear in every welding symbol?

A. Tail
B. Reference line
C. Field-weld flag
D. Finish symbol

**4-2.** The small shape that shows only the type of weld, such as a triangle for a fillet, is called the:

A. welding symbol
B. supplementary symbol
C. weld symbol
D. contour symbol

**4-3.** A weld symbol drawn below the reference line indicates that the weld is to be made on the:

A. other side
B. both sides
C. side nearest the tail
D. arrow side

**4-4.** A welding symbol has its tail on the left and its arrow on the right, with a fillet symbol below the reference line. Where does the fillet go?

A. Arrow side
B. Other side
C. Both sides
D. It cannot be determined because the tail is reversed

**4-5.** A circle drawn where the arrow meets the reference line means the weld is to be:

A. made in the field
B. made all around the joint
C. ground flush
D. examined by radiography

**4-6.** A small flag at the junction of the arrow and reference line indicates:

A. a field weld
B. a weld made in the shop
C. a weld that must be inspected
D. the start point of the weld

**4-7.** Which information is normally placed in the tail of a welding symbol?

A. Fillet weld size
B. Root opening
C. Groove angle
D. Welding process or WPS reference

**4-8.** On a fillet weld symbol, the fillet size is placed:

A. to the right of the weld symbol
B. to the left of the weld symbol
C. in the tail
D. inside the weld symbol

**4-9.** An intermittent fillet weld is marked 2-6. What is the clear gap between the weld segments?

A. 2 in
B. 6 in
C. 4 in
D. 8 in

**4-10.** In an intermittent fillet weld callout, the pitch is the:

A. distance between the end of one weld and the start of the next
B. length of each weld segment
C. total length of welding on the joint
D. center-to-center distance between weld segments

**4-11.** How does a welding symbol distinguish staggered-intermittent fillets from chain-intermittent fillets?

A. The weld symbols on the two sides are offset instead of aligned
B. The pitch is written in parentheses
C. The letters ST appear in the tail
D. Staggered welds use a larger length number

**4-12.** On a groove weld symbol marked 1/2 (5/8), the 5/8 is the:

A. depth of groove preparation
B. root opening
C. groove weld size (effective throat)
D. root face

**4-13.** Where is the root opening shown on a groove weld symbol?

A. Inside the groove symbol
B. Outside the groove symbol, beyond its open end
C. In the tail
D. To the right of the groove symbol

**4-14.** Where is the groove angle shown on a groove weld symbol?

A. Inside the groove symbol
B. To the left of the groove symbol in parentheses
C. Outside the groove symbol, beyond its open end
D. In the tail

**4-15.** A break (bend) in the arrow line of a bevel-groove welding symbol indicates:

A. the side of the joint to be welded
B. the member to be beveled
C. the welding sequence
D. that the weld is intermittent

**4-16.** A bevel-groove welding symbol has no break in its arrow line. What does this mean?

A. Both members must be beveled
B. The weld must be made on both sides
C. A J-groove may be substituted
D. It does not matter which member is beveled, or the drawing makes it obvious

**4-17.** Which pair of basic weld symbols always has its vertical leg drawn on the left?

A. Fillet and bevel groove
B. V-groove and U-groove
C. Square groove and flare-V groove
D. Spot and seam

**4-18.** One symbol is used for both plug welds and slot welds. What is its shape?

A. Circle
B. Half-circle
C. Rectangle
D. Triangle

**4-19.** Which symbol shows two curves facing away from each other, like ) (?

A. U-groove
B. Flare-bevel groove
C. Seam
D. Flare-V groove

**4-20.** A circle with two horizontal lines through it is the symbol for a:

A. seam weld
B. spot weld
C. plug weld
D. weld-all-around

**4-21.** The surfacing weld symbol is placed:

A. only above the reference line
B. centered on the reference line
C. only below the reference line (arrow side)
D. on either side, depending on which face is surfaced

**4-22.** What is the difference between a back weld and a backing weld?

A. A back weld uses a backing strip; a backing weld does not
B. A back weld is made after the groove weld; a backing weld is made before it
C. A back weld is a fillet; a backing weld is a groove weld
D. There is no difference; the terms mean the same weld

**4-23.** A filled (solid) half-circle on the side of the reference line opposite a groove symbol calls for:

A. a back weld
B. a backing strip
C. a consumable insert
D. melt-through

**4-24.** A contour symbol is shown with the letter G. What does the G mean?

A. The contour is to be produced by grinding
B. The contour is to be produced by gouging
C. The weld is a groove weld
D. The weld is made with GMAW

**4-25.** A flush contour symbol is shown with no finish letter. What does this require?

A. The welder may use any finishing method
B. The weld must be machined
C. The flush contour must be achieved as welded, without finishing
D. The contour requirement is optional

**4-26.** A convex contour symbol is drawn as:

A. a straight line beyond the weld symbol
B. an arc bulging away from the weld symbol
C. an arc curving toward the weld symbol
D. a filled half-circle

**4-27.** Which finish letter means the method is left to the shop?

A. M
B. C
C. R
D. U

**4-28.** On an examination symbol, what do the letters MT mean?

A. Magnetic particle testing
B. Mechanical testing
C. Macroetch testing
D. Metallographic testing

**4-29.** Method letters PT placed above the reference line of an examination symbol call for:

A. penetrant testing on the arrow side
B. proof testing of the whole part
C. penetrant testing on the other side
D. penetrant testing on both sides

**4-30.** On an examination symbol, a circle at the junction of the arrow and reference line means:

A. examine in the field
B. examine all around
C. examine with radiography only
D. examine the full length

**4-31.** On an examination symbol, a number in parentheses next to the method letters gives the:

A. length of weld to examine
B. acceptance class
C. percentage to examine
D. number of examinations

**4-32.** An examination symbol shows UT with no length given. What length is to be examined?

A. The full length
B. Ten percent of the length
C. A length set by the inspector
D. Only the ends of the weld

**4-33.** Which letters identify radiographic testing on an examination symbol?

A. RAD
B. RT
C. XT
D. NRT

**4-34.** A welding symbol has three reference lines stacked on one arrow. Which line describes the first operation?

A. The line farthest from the arrow
B. The middle line
C. Whichever line carries the tail
D. The line nearest the arrow

**4-35.** A fillet symbol appears on both sides of the reference line. A 5/16 is written next to the arrow-side symbol, and nothing is written next to the other-side symbol. What size is the other-side fillet?

A. 5/16 in, the same as the arrow side
B. Not specified by the symbol
C. Half of 5/16 in
D. The minimum size for the material thickness, by default

**4-36.** A fillet weld symbol shows a size but no length, and has no weld-all-around circle. How long is the weld?

A. The full length of the joint, or between abrupt changes in direction
B. 1 in
C. As long as the welder decides
D. All around the part

**4-37.** An intermittent fillet is called out 3-10 on a joint. Which statement is correct?

A. The welds are 10 in long, spaced 3 in apart
B. The welds are 3 in long, with 10 in clear between them
C. The welds are 3 in long, on 10-in centers, with 7 in clear between them
D. There are 3 welds, each 10 in long

**4-38.** For a plug weld, the number written to the left of the symbol is the:

A. depth of filling
B. pitch
C. number of plug welds
D. diameter of the hole

**4-39.** For a plug weld, what does a number written inside the rectangle mean?

A. Depth of filling
B. Hole diameter
C. Countersink angle
D. Number of welds

**4-40.** A groove weld symbol shows 3/8 (1/4) to the left of a bevel symbol. Which statement is BEST?

A. The weld must be 3/8 in deep and the bevel 1/4 in
B. The preparation is 3/8 in deep and the required weld size is 1/4 in, a partial joint penetration weld
C. The root opening is 3/8 in and the root face is 1/4 in
D. The weld is a complete joint penetration weld 3/8 in thick

**4-41.** An inspector checks the throat of a groove weld called out 1/2 (5/8). Which value should the inspector compare against the effective throat requirement?

A. 1/2 in
B. The plate thickness
C. 5/8 in
D. The sum, 1-1/8 in

![Welding symbol drill 1](../images/diagrams/ch04-drill-01.png)

*Figure for Question 4-42.*

**4-42.** What does this welding symbol specify?

A. 1/4-in fillet weld, other side, continuous
B. 1/4-in fillet weld, both sides, continuous
C. 1/4-in fillet weld, arrow side, intermittent
D. 1/4-in fillet weld, arrow side, continuous

![Welding symbol drill 2](../images/diagrams/ch04-drill-02.png)

*Figure for Question 4-43.*

**4-43.** What does this welding symbol specify?

A. 5/16-in fillet weld, other side, continuous
B. 5/16-in fillet weld, arrow side, continuous
C. 5/16-in fillet welds on both sides
D. 5/16-in bevel-groove weld, other side

![Welding symbol drill 3](../images/diagrams/ch04-drill-03.png)

*Figure for Question 4-44.*

**4-44.** What does this welding symbol specify?

A. A 3/8-in fillet weld on the arrow side only
B. 3/8-in fillet welds on both sides
C. A 3/4-in fillet weld on the arrow side
D. 3/8-in staggered-intermittent fillets on both sides

![Welding symbol drill 4](../images/diagrams/ch04-drill-04.png)

*Figure for Question 4-45.*

**4-45.** What does the circle on this welding symbol add to the requirement?

A. The weld is made in the field
B. The weld must be examined
C. The weld is a spot weld
D. The 1/4-in fillet goes all around the joint

![Welding symbol drill 5](../images/diagrams/ch04-drill-05.png)

*Figure for Question 4-46.*

**4-46.** What does this welding symbol specify?

A. 1/4-in fillet weld, arrow side, made in the field
B. 1/4-in fillet weld, other side, made in the field
C. 1/4-in fillet weld, arrow side, all around
D. 1/4-in fillet weld, arrow side, made in the shop

![Welding symbol drill 6](../images/diagrams/ch04-drill-06.png)

*Figure for Question 4-47.*

**4-47.** What does this welding symbol specify?

A. 1/4-in staggered-intermittent fillets both sides, 2-in segments on 6-in pitch
B. 1/4-in chain-intermittent fillets both sides, 6-in segments on 2-in pitch
C. 1/4-in chain-intermittent fillets both sides, 2-in segments on 6-in pitch
D. 1/4-in continuous fillets both sides, 2 in to 6 in long

![Welding symbol drill 7](../images/diagrams/ch04-drill-07.png)

*Figure for Question 4-48.*

**4-48.** What does this welding symbol specify?

A. 5/16-in chain-intermittent fillets both sides, 3-in segments on 8-in pitch
B. 5/16-in staggered-intermittent fillets both sides, 3-in segments on 8-in pitch
C. 5/16-in staggered-intermittent fillets both sides, 8-in segments on 3-in pitch
D. 5/16-in staggered-intermittent fillets both sides, 3-in segments with 8-in gaps

![Welding symbol drill 8](../images/diagrams/ch04-drill-08.png)

*Figure for Question 4-49.*

**4-49.** In this welding symbol, what do the 1/8 and the 60° specify?

A. 1/8-in root face and 60° bevel angle
B. 1/8-in groove depth and 60° groove angle
C. 1/8-in weld size and 60° root angle
D. 1/8-in root opening and 60° groove angle

![Welding symbol drill 9](../images/diagrams/ch04-drill-09.png)

*Figure for Question 4-50.*

**4-50.** What does this welding symbol specify?

A. Double-V groove weld (V-groove both sides), 60° groove angles
B. Double-bevel groove weld, 60° bevel angles
C. V-groove weld on the arrow side with a 120° groove angle
D. Two fillet welds crossing at 60°

![Welding symbol drill 10](../images/diagrams/ch04-drill-10.png)

*Figure for Question 4-51.*

**4-51.** What does this welding symbol specify?

A. Bevel-groove weld, arrow side, 3/8-in groove depth, 45° bevel
B. Bevel-groove weld, other side, 3/8-in groove depth, 45° bevel; the arrow-line break marks the member to bevel
C. J-groove weld, other side, 3/8-in root opening, 45° groove angle
D. Bevel-groove weld, other side, 3/8-in root opening; the arrow-line break marks the weld start

![Welding symbol drill 11](../images/diagrams/ch04-drill-11.png)

*Figure for Question 4-52.*

**4-52.** What does this welding symbol specify?

A. V-groove weld on the arrow side with melt-through on the other side
B. V-groove weld on the other side with a back weld on the arrow side
C. V-groove weld on the arrow side with a back weld on the other side
D. V-groove weld on the arrow side with a removable backing strip

![Welding symbol drill 12](../images/diagrams/ch04-drill-12.png)

*Figure for Question 4-53.*

**4-53.** What does this welding symbol specify?

A. V-groove weld, arrow side, with a back weld on the other side
B. V-groove weld, arrow side, with complete melt-through visible on the other side
C. V-groove weld, other side, ground flush
D. V-groove weld, arrow side, with a convex contour

![Welding symbol drill 13](../images/diagrams/ch04-drill-13.png)

*Figure for Question 4-54.*

**4-54.** What does this welding symbol specify?

A. Seam weld
B. Square-groove weld, arrow side only
C. Square-groove weld, both sides
D. Double fillet weld

![Welding symbol drill 14](../images/diagrams/ch04-drill-14.png)

*Figure for Question 4-55.*

**4-55.** What does this welding symbol specify?

A. U-groove weld, arrow side
B. J-groove weld, arrow side
C. U-groove weld, other side
D. Back weld, arrow side

![Welding symbol drill 15](../images/diagrams/ch04-drill-15.png)

*Figure for Question 4-56.*

**4-56.** What does this welding symbol specify?

A. Bevel-groove weld, other side; the arrow-line break marks the member to prepare
B. U-groove weld, other side
C. J-groove weld, arrow side; the arrow-line break marks the side to weld
D. J-groove weld, other side; the arrow-line break marks the member to prepare

![Welding symbol drill 16](../images/diagrams/ch04-drill-16.png)

*Figure for Question 4-57.*

**4-57.** What does this welding symbol specify?

A. Flare-V groove weld, arrow side
B. Flare-bevel groove weld, arrow side
C. J-groove weld, arrow side
D. Flare-bevel groove weld, other side

![Welding symbol drill 17](../images/diagrams/ch04-drill-17.png)

*Figure for Question 4-58.*

**4-58.** What does this welding symbol specify?

A. Slot weld, 1-in long, arrow side
B. Plug weld, 1-in deep fill, other side
C. Plug weld, 1-in diameter, arrow side
D. One spot weld, arrow side

![Welding symbol drill 19](../images/diagrams/ch04-drill-19.png)

*Figure for Question 4-59.*

**4-59.** What does this welding symbol specify?

A. 1/4-in fillet weld, arrow side, with a concave finished contour
B. 1/4-in fillet weld, arrow side, with a convex contour produced by grinding
C. 1/4-in fillet weld, other side, with a convex finished contour
D. 1/4-in fillet weld, arrow side, with a convex finished contour

![Welding symbol drill 20](../images/diagrams/ch04-drill-20.png)

*Figure for Question 4-60.*

**4-60.** What does this welding symbol specify?

A. 1/4-in fillet weld, arrow side, made with gas metal arc welding (GMAW)
B. 1/4-in fillet weld, other side, made with GMAW
C. 1/4-in fillet weld, arrow side, to be examined after welding
D. 1/4-in fillet weld, arrow side, made with gas tungsten arc welding (GTAW)
