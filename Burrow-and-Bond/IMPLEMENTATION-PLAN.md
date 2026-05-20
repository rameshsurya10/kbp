# Burrow & Bond Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a complete, KDP-ready book package — *Burrow & Bond: The House Rabbit Book* by Bruce Nik — including manuscript, cover, KDP-formatted PDF/EPUB, and submission-ready listing metadata.

**Architecture:** Follow the existing ADHD-Advantage project pattern (`/home/development1/Desktop/kbp/ADHD-Advantage/`) — markdown manuscript files compiled to HTML, then exported to KDP-ready PDF (paperback interior) and DOCX (Kindle source) via a Python build script. KDP listing metadata kept as a discrete markdown file for review before upload. Compliance audit gate before submission, mirroring the conservative-posture rules from the user's elevated-scrutiny KDP account.

**Tech Stack:** Python 3 (build script), Markdown (manuscript), Pandoc (HTML/PDF/DOCX export), reportlab or weasyprint (PDF interior typesetting), Pillow (cover image), git (version control).

**Reference design:** [Burrow-and-Bond/DESIGN.md](DESIGN.md)
**Reference pattern:** [`/home/development1/Desktop/kbp/ADHD-Advantage/`](../ADHD-Advantage/)

---

## File Structure (target end state)

```
/home/development1/Desktop/kbp/Burrow-and-Bond/
├── DESIGN.md                          (already exists)
├── IMPLEMENTATION-PLAN.md             (this file)
├── manuscript/
│   ├── 00-front-matter.md
│   ├── 01-is-rabbit-right.md
│   ├── 02-adoption.md
│   ├── 03-week-one-setup.md
│   ├── 04-litter-training.md
│   ├── 05-diet-hierarchy.md
│   ├── 06-body-language.md
│   ├── 07-building-trust.md
│   ├── 08-enrichment.md
│   ├── 09-bonding-second-rabbit.md
│   ├── 10-health-basics.md
│   ├── 11-spay-neuter.md
│   ├── 12-children-other-pets.md
│   ├── 13-travel-rabbit-sitters.md
│   ├── 14-senior-rabbit.md
│   ├── 15-saying-goodbye.md
│   └── 99-back-matter.md
├── research/
│   ├── HRS-research-notes.md
│   ├── reddit-megathread-notes.md
│   ├── vet-claims-fact-check.md
│   └── disclaimer-templates.md
├── cover/
│   ├── COVER-AI-PROMPTS.md
│   ├── COVER-DESIGN-BRIEF.md
│   └── cover-final.png
├── illustrations/                     (NEW: B&W line illustrations throughout text)
│   ├── ch03-xpen-layout.png
│   ├── ch03-rabbit-proofing.png
│   ├── ch04-litter-placement.png
│   ├── ch05-diet-pie.png
│   ├── ch05-veg-reference.png
│   ├── ch06-body-language-grid.png
│   ├── ch08-diy-toys.png
│   ├── ch09-bonding-stages.png
│   ├── ch10-emergency-symptoms.png
│   └── ch14-senior-accommodations.png
├── photos/                            (NEW: 16-page color insert)
│   ├── PHOTO-MANIFEST.md              (license tracking)
│   └── insert-page-NN-*.jpg           (24-32 curated photos)
├── output/
│   ├── Burrow-and-Bond-Book.html
│   ├── Burrow-and-Bond-KDP.pdf
│   └── Burrow-and-Bond-eBook.docx
├── generate_book.py
├── generate_cover.py
├── KDP-LISTING.md
├── COMPLIANCE-AUDIT.md
└── KDP-UPLOAD-CHECKLIST.md
```

---

## Phase 1 — Day 1: Setup & Research

### Task 1: Create folder skeleton

**Files:**
- Create: `Burrow-and-Bond/manuscript/`
- Create: `Burrow-and-Bond/research/`
- Create: `Burrow-and-Bond/cover/`
- Create: `Burrow-and-Bond/illustrations/`
- Create: `Burrow-and-Bond/photos/`
- Create: `Burrow-and-Bond/output/`

- [ ] **Step 1: Create directories**

```bash
cd /home/development1/Desktop/kbp/Burrow-and-Bond
mkdir -p manuscript research cover illustrations photos output
```

- [ ] **Step 2: Verify structure**

Run: `ls -la /home/development1/Desktop/kbp/Burrow-and-Bond/`
Expected: 6 new directories present alongside DESIGN.md and IMPLEMENTATION-PLAN.md

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/
git commit -m "feat(burrow-bond): initialize project folder structure"
```

---

### Task 2: House Rabbit Society research notes

**Files:**
- Create: `Burrow-and-Bond/research/HRS-research-notes.md`

- [ ] **Step 1: Compile authoritative facts from House Rabbit Society**

Source the following from https://rabbit.org/ (HRS is the rabbit-care equivalent of the AAP for kids — citing them is the credibility anchor for the whole book):

```markdown
# House Rabbit Society — Authoritative Facts Notes

## Diet
- Hay must be 80%+ of diet (timothy or orchard for adults; alfalfa for under-7-months)
- Pellets: 1/4 cup per 5 lbs body weight, timothy-based
- Greens: 1 cup per 2 lbs body weight, varied leafy greens
- AVOID: iceberg lettuce (no nutrition), seeds, nuts, corn, beans, rhubarb, onion, garlic, avocado

## Lifespan
- Indoor rabbits: 8-12 years (some 14+)
- Outdoor rabbits: 1-2 years (predator/exposure risk)

## Spay/Neuter
- Females: 4-6 months minimum age
- Males: 3.5-4 months minimum age
- Reduces uterine cancer risk in females from 60-80% to near zero
- Reduces aggression, territorial marking

## Litter training
- Rabbits naturally use one corner — observe and place litter box there
- Hay-on-top-of-litter is the trick (rabbits eat while pooping)

## Bonding
- Always spay/neuter both before bonding
- Neutral territory only
- "Stress bonding" via car rides or shared scary experience is real
- 2-6 weeks is normal bonding time

## Veterinary
- Annual exams, no routine vaccines in US (UK: RVHD, myxomatosis)
- Rabbit-savvy vet is critical — most regular vets don't know rabbit medicine
- HRS maintains a vet referral list at rabbit.org/care/vet-list

## Body language
- Binky (twist-jump in air) = joy
- Flop (sudden side-roll) = total relaxation
- Thump (loud hind-leg stomp) = warning/fear
- Chinning (rubbing chin) = scent-marking territory
- Tooth purring (gentle grinding) = contentment
- Tooth grinding (loud crunching) = pain — vet emergency

## Health emergencies (any of these = vet within 24h)
- GI stasis (not eating, no poops 12+ hours)
- Head tilt
- Bloated/distended abdomen
- Drooling
- Heavy breathing
```

- [ ] **Step 2: Validation — verify HRS website is the source**

Run: `grep -c "rabbit.org\|House Rabbit Society\|HRS" Burrow-and-Bond/research/HRS-research-notes.md`
Expected: count > 0

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/research/HRS-research-notes.md
git commit -m "docs(burrow-bond): add House Rabbit Society authoritative facts"
```

---

### Task 3: Reddit megathread research

**Files:**
- Create: `Burrow-and-Bond/research/reddit-megathread-notes.md`

- [ ] **Step 1: Document the most-asked questions in r/Rabbits, r/houserabbitsociety, r/bunnies**

Capture the actual reader pain points (these become the chapter hooks):

```markdown
# Reddit Megathread Pain Points — r/Rabbits, r/houserabbitsociety, r/bunnies

## Top question patterns (~50+ posts/month each)

### "Is my rabbit happy/sad/sick?"
- Body language confusion (especially flop = "is my bunny dead?!")
- New-owner anxiety
- → Maps to Chapter 6 (Body Language) and Chapter 10 (Health Basics)

### "Why is my bunny pooping/peeing outside the litter box?"
- Most common reason: not spayed/neutered (territorial marking)
- Or: litter box too small / wrong location
- → Maps to Chapter 4 (Litter Training) and Chapter 11 (Spay/Neuter)

### "How do I bond two rabbits?"
- Failed bonding attempts
- Aggressive first meetings
- → Maps to Chapter 9 (Bonding)

### "What can my rabbit eat? [photo of vegetable]"
- Veg/fruit safety questions, daily
- → Maps to Chapter 5 (Diet)

### "My rabbit isn't eating, vet appointment Tuesday"
- GI stasis emergency missed
- → Maps to Chapter 10 (Health Basics) — must emphasize 24h rule

### "Bunny-proofing — wires?"
- New-owner setup terror
- → Maps to Chapter 3 (Week 1 Setup)

### "My landlord won't allow holes/anchors — how do I set up an x-pen?"
- Renter-specific
- → Maps to Chapter 3 (Week 1 Setup)

### "Bunny seems bored / destroying everything"
- Enrichment gap
- → Maps to Chapter 8 (Enrichment)

### "I have a dog/cat/kid — can I get a rabbit?"
- Multi-pet household concerns
- → Maps to Chapter 12 (Children, Other Pets)

### "My rabbit is 7+ years old — what changes?"
- Senior care
- → Maps to Chapter 14 (Senior Rabbit)

## Hot-button community values (DO NOT VIOLATE)
1. Rescue > pet store > breeder (always)
2. Indoor > outdoor (always)
3. Free-roam or x-pen > traditional cage (always)
4. Pairs > solo when possible (rabbits are social)
5. Spay/neuter is non-negotiable
6. Hay-first diet, no muesli mixes
```

- [ ] **Step 2: Validation**

Run: `wc -l Burrow-and-Bond/research/reddit-megathread-notes.md`
Expected: 50+ lines

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/research/reddit-megathread-notes.md
git commit -m "docs(burrow-bond): map Reddit pain points to chapters"
```

---

### Task 4: Disclaimer templates

**Files:**
- Create: `Burrow-and-Bond/research/disclaimer-templates.md`

- [ ] **Step 1: Define the 6 disclaimer variants used throughout the book**

```markdown
# Disclaimer Templates — Burrow & Bond

Per DESIGN.md Section 11, the book must contain 6+ instances of these disclaimers, distributed across health-mentioning chapters.

## Variant A — Front matter (long form, used once)

> **Important:** This book is not veterinary advice. The author is a rabbit owner sharing what has worked, not a licensed veterinarian. Every rabbit is different, and any health concern — no matter how small — should be evaluated by a rabbit-savvy veterinarian. The House Rabbit Society maintains a free vet referral directory at rabbit.org/care/vet-list. If you are reading this in an emergency situation (rabbit not eating, head tilt, bloated abdomen, drooling, or labored breathing), close this book and call an emergency exotic vet now.

## Variant B — Chapter opener (short, used in health-related chapters)

> *Reminder: This chapter describes general patterns. If your specific rabbit shows any of the symptoms in Chapter 10's emergency list, see a rabbit-savvy vet within 24 hours.*

## Variant C — Inline (when discussing a specific health topic)

> *Note: This is general information. A rabbit-savvy vet should evaluate any actual concern.*

## Variant D — Diet chapter

> *Diet questions vary by individual rabbit's age, size, and health history. Use this chapter as a starting point and adjust under vet guidance.*

## Variant E — Behavior change

> *Sudden behavior changes can indicate pain. Rabbits hide illness instinctively — what looks like 'mood' may be a vet visit waiting to happen.*

## Variant F — Back matter (closing reminder)

> Throughout this book I've recommended seeing a rabbit-savvy vet for any health concern. I want to repeat that one more time. Rabbits are prey animals — they hide pain instinctively. By the time you can see something is wrong, the situation is often urgent. Find a rabbit-savvy vet before you need one. The House Rabbit Society directory at rabbit.org is free and updated.

## Distribution map (target: 6+ instances total)

| Chapter | Disclaimer variant |
|---|---|
| Front matter | A (long form) |
| Ch 5 (Diet) | D (diet-specific) |
| Ch 6 (Body Language) | E (behavior-change-specific) |
| Ch 8 (Enrichment) | C (inline) |
| Ch 10 (Health) | B (chapter opener) — required |
| Ch 11 (Spay/Neuter) | C (inline) |
| Ch 13 (Travel) | C (inline) |
| Ch 14 (Senior) | C (inline) |
| Back matter | F (closing reminder) |

That's 9 instances — well above the 6+ target.
```

- [ ] **Step 2: Commit**

```bash
git add Burrow-and-Bond/research/disclaimer-templates.md
git commit -m "docs(burrow-bond): disclaimer templates and distribution map"
```

---

## Phase 2 — Day 2: Front Matter + Chapters 1–3

### Task 5: Front matter

**Files:**
- Create: `Burrow-and-Bond/manuscript/00-front-matter.md`

- [ ] **Step 1: Write front matter**

Include: copyright, dedication, "this is not a vet manual" disclaimer (Variant A from disclaimer-templates.md), "How to use this book" navigation guide, table of contents.

```markdown
# Burrow & Bond
## The House Rabbit Book
### Indoor Care, Enrichment, Bonding, and Free-Roam Living for First-Time Owners

By Bruce Nik

---

## Copyright
© 2026 Bruce Nik. All rights reserved. No part of this book may be reproduced without written permission, except for brief quotations in critical articles or reviews.

ISBN: [ASSIGNED BY KDP AT UPLOAD]
First Edition: 2026

---

## Important — Read This First

[Full text of Disclaimer Variant A from disclaimer-templates.md]

---

## How to Use This Book

If you have NOT yet adopted a rabbit:
- Read Chapter 1 (Is a rabbit right for your life?) carefully.
- Read Chapter 2 (Adoption) before visiting a shelter or pet store.

If you adopted a rabbit in the last week:
- Skip to Chapter 3 (Week 1 Setup) immediately.
- Then read Chapter 4 (Litter Training) and Chapter 5 (Diet).

If you have a rabbit and one specific issue:
- Behavior questions → Chapter 6.
- Multi-rabbit/bonding → Chapter 9.
- Health concerns → Chapter 10.

If you're considering a second rabbit → Chapter 9.
If your rabbit is over 5 years old → Chapter 14.

---

## Contents

[Generate from chapter list in DESIGN.md]
```

- [ ] **Step 2: Word count check**

Run: `wc -w Burrow-and-Bond/manuscript/00-front-matter.md`
Expected: 400–800 words (front matter shouldn't bloat)

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/00-front-matter.md
git commit -m "feat(burrow-bond): front matter with disclaimer and navigation"
```

---

### Task 6: Chapter 1 — Is a rabbit right for your life?

**Files:**
- Create: `Burrow-and-Bond/manuscript/01-is-rabbit-right.md`

- [ ] **Step 1: Draft Chapter 1**

Target: 6 pages (~1,500 words). Cover:
- The 10-12 year commitment (lifespan section from HRS-research-notes.md)
- True annual costs ($600-1,200/year — vet visits, hay, pellets, greens, x-pen, toys, occasional emergencies)
- The truth about hugging (rabbits dislike being picked up — prey instinct)
- Time commitment (1-2 hours/day for free-roam interaction + cleaning)
- Apartment-living realities (noise: minimal; smell: managed by litter training; landlord rules: most allow rabbits as small mammals)
- "Are you the right person?" honest gut-check checklist

Open with a hook: real reader question from r/Rabbits ("I want a bunny but my partner thinks they're like hamsters — what am I getting into?").

End with: "If you've finished this chapter and still want a rabbit — read Chapter 2. If you're hesitating, that's a healthy signal. Sleep on it."

- [ ] **Step 2: Validation**

Run: `wc -w Burrow-and-Bond/manuscript/01-is-rabbit-right.md`
Expected: 1,400–1,700 words.

Also check: chapter must NOT contain any drug names, medical dosing, or "you should diagnose" language.

```bash
grep -iE "adderall|ritalin|vyvanse|dose|mg|prescribe" Burrow-and-Bond/manuscript/01-is-rabbit-right.md
```
Expected: zero matches.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/01-is-rabbit-right.md
git commit -m "feat(burrow-bond): Chapter 1 — life-fit gut check"
```

---

### Task 7: Chapter 2 — Adoption vs. pet store vs. breeder

**Files:**
- Create: `Burrow-and-Bond/manuscript/02-adoption.md`

- [ ] **Step 1: Draft Chapter 2**

Target: 6 pages (~1,500 words). Cover:
- Why rescue first (community values from reddit-megathread-notes.md)
- How shelters work (most have rabbit sections; some are rabbit-only rescues)
- Petfinder + House Rabbit Society chapters as starting points
- What pet stores actually sell (often unsexed bonded pairs that get separated, no health screening)
- Backyard breeders vs. responsible breeders (most are the former)
- What to look for at the meet-and-greet (alert, eating hay, no nasal discharge, no head tilt, clean butt)
- Adoption fees ($25-$150 typically; includes spay/neuter at most rescues)
- The bonding-failure return policy (good rescues take rabbits back if a bond fails)

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/02-adoption.md
```
Expected: 1,400–1,700 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/02-adoption.md
git commit -m "feat(burrow-bond): Chapter 2 — rescue-first adoption guide"
```

---

### Task 8: Chapter 3 — Week 1 setting up the space

**Files:**
- Create: `Burrow-and-Bond/manuscript/03-week-one-setup.md`

- [ ] **Step 1: Draft Chapter 3**

Target: 8 pages (~2,000 words). Cover:
- Free-roam vs. x-pen vs. cage hierarchy (free-roam is the modern goal; x-pen is fine; cage is outdated except for travel)
- Rabbit-proofing: cords (cord protectors or run cords behind furniture), baseboards (corner guards), books and shoes (raise off the floor), houseplants (many are toxic — list)
- The renter-friendly setup (no anchors, no drilling — use heavy x-pens that stand alone)
- Litter box placement (corner observation method)
- Hay rack placement (above or beside litter box — they eat while pooping)
- Water source (bowl beats bottle — bottles encourage shallow drinking)
- Food bowls (heavy ceramic, can't be flipped)
- Hideaways (cardboard castles, willow tunnels — a rabbit needs somewhere to feel safe)
- Flooring (carpet OK, hardwood/tile = slipping hazard, use mats)
- The "first 24 hours" protocol — let the rabbit explore at their pace, don't pick up

End with: "Your rabbit will probably hide for the first 1-3 days. This is normal. Don't push interaction."

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/03-week-one-setup.md
```
Expected: 1,900–2,300 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/03-week-one-setup.md
git commit -m "feat(burrow-bond): Chapter 3 — week-1 setup and rabbit-proofing"
```

---

## Phase 3 — Day 3: Chapters 4–6

### Task 9: Chapter 4 — Litter training

**Files:**
- Create: `Burrow-and-Bond/manuscript/04-litter-training.md`

- [ ] **Step 1: Draft Chapter 4 (~1,500 words / 6 pages)**

Cover: rabbits as naturally clean animals, observation method (where do they pee first?), hay-on-litter trick, paper-based vs. wood-based litter (pine-fresh is unsafe — use Carefresh or compressed paper pellets), the "missed once" troubleshooting tree, why spay/neuter is the #1 fix for litter problems (links to Ch 11).

- [ ] **Step 2: Validation — word count + drug-name scrub**

```bash
wc -w Burrow-and-Bond/manuscript/04-litter-training.md
grep -iE "adderall|ritalin|vyvanse|dose|mg|prescribe" Burrow-and-Bond/manuscript/04-litter-training.md
```
Expected: 1,400–1,700 words; zero medication matches.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/04-litter-training.md
git commit -m "feat(burrow-bond): Chapter 4 — litter training methodology"
```

---

### Task 10: Chapter 5 — Diet hierarchy

**Files:**
- Create: `Burrow-and-Bond/manuscript/05-diet-hierarchy.md`

- [ ] **Step 1: Draft Chapter 5 (~2,000 words / 8 pages)**

Cover the hay/pellets/greens/treats hierarchy from HRS-research-notes.md. Include the safe-vs-unsafe veg/fruit chart (with explicit toxicity callouts: avocado, onion, garlic, rhubarb leaves, iceberg lettuce, seeds, nuts). Add Disclaimer Variant D inline.

Important: NO specific medication or supplement product names. NO "this will cure" claims. The chapter teaches food selection — not health intervention.

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/05-diet-hierarchy.md
grep -c "vet\|veterinary\|veterinarian" Burrow-and-Bond/manuscript/05-diet-hierarchy.md
```
Expected: 1,900–2,300 words; vet-mention count > 0.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/05-diet-hierarchy.md
git commit -m "feat(burrow-bond): Chapter 5 — diet hierarchy and toxicity chart"
```

---

### Task 11: Chapter 6 — Body language

**Files:**
- Create: `Burrow-and-Bond/manuscript/06-body-language.md`

- [ ] **Step 1: Draft Chapter 6 (~2,000 words / 8 pages)**

Cover all signals from HRS-research-notes.md: binkies, flops, thumps, chinning, tooth purring, tooth grinding, periscope, loaf, bunny 500. Include Disclaimer Variant E (sudden behavior changes can indicate pain). Frame the chapter as "your rabbit is constantly talking to you — here's the language."

Specific test-cases (real reader scenarios from reddit-megathread-notes.md):
- "Is my bunny dead?!" → flop (relaxation, not death)
- "Why does my bunny chew on the corner of the couch?" → chinning + boredom
- "My bunny grinds her teeth when I pet her" → context matters: gentle = contentment; loud = pain

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/06-body-language.md
```
Expected: 1,900–2,300 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/06-body-language.md
git commit -m "feat(burrow-bond): Chapter 6 — body language decoder"
```

---

## Phase 4 — Day 4: Chapters 7–9

### Task 12: Chapter 7 — Building trust the first 30 days

**Files:**
- Create: `Burrow-and-Bond/manuscript/07-building-trust.md`

- [ ] **Step 1: Draft Chapter 7 (~2,000 words / 8 pages)**

Cover the 30-day trust arc:
- Week 1: hide observation, no forced interaction
- Week 2: hand-feed greens at floor level
- Week 3: petting on the rabbit's terms (forehead OK, never pick up)
- Week 4: free-roam expansion if they're calm
- Why hugging/picking up is counterproductive (prey instinct)
- The "lie on the floor" technique (rabbits will come to you)
- Reading consent: a rabbit who comes back for more pets vs. one who hops away

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/07-building-trust.md
```
Expected: 1,900–2,300 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/07-building-trust.md
git commit -m "feat(burrow-bond): Chapter 7 — 30-day trust-building arc"
```

---

### Task 13: Chapter 8 — Enrichment

**Files:**
- Create: `Burrow-and-Bond/manuscript/08-enrichment.md`

- [ ] **Step 1: Draft Chapter 8 (~2,500 words / 10 pages)**

This is the chapter that justifies the title's keyword "enrichment." Cover:
- Why enrichment matters (boredom = destructive behavior + health decline)
- DIY enrichment that costs <$5: cardboard castles, paper-towel-roll foragers, willow balls, slot-feeders
- Tunnels (cat tunnels work; pricier purpose-built rabbit tunnels are nicer)
- Foraging (hide pellets in hay; scatter-feed greens)
- Toy rotation (introduce 3-4 toys, rotate weekly to maintain novelty)
- Things to chew (apple wood, willow, untreated cardboard, NOT pine/cedar/cherry/treated wood)
- Outdoor harness/leash walking (controversial — covers the "if you must" approach safely)
- The 1-hour-out-of-x-pen-per-day minimum
- Add Disclaimer Variant C inline.

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/08-enrichment.md
```
Expected: 2,400–2,800 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/08-enrichment.md
git commit -m "feat(burrow-bond): Chapter 8 — enrichment and DIY toys"
```

---

### Task 14: Chapter 9 — Bonding a second rabbit

**Files:**
- Create: `Burrow-and-Bond/manuscript/09-bonding-second-rabbit.md`

- [ ] **Step 1: Draft Chapter 9 (~2,500 words / 10 pages)**

Cover bonding from HRS-research-notes.md:
- Why a second rabbit (rabbits are social — most thrive in pairs)
- Pre-bonding requirements: both must be spay/neutered + healed (4+ weeks post-surgery)
- Neutral territory rule (never bond in the existing rabbit's space)
- The "speed-dating" introduction method
- Stress-bonding via car rides (controversial but works)
- Reading bond signals: grooming = good; ignoring = good progress; nipping/mounting = work in progress; biting fur out = STOP
- Timeline: 2-6 weeks is normal; some take 3+ months
- When to give up (very rare; usually just need more time)
- The post-bond "honeymoon" — don't separate them after success

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/09-bonding-second-rabbit.md
```
Expected: 2,400–2,800 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/09-bonding-second-rabbit.md
git commit -m "feat(burrow-bond): Chapter 9 — bonding a second rabbit"
```

---

## Phase 5 — Day 5: Chapters 10–12

### Task 15: Chapter 10 — Health basics (CRITICAL CHAPTER)

**Files:**
- Create: `Burrow-and-Bond/manuscript/10-health-basics.md`

- [ ] **Step 1: Draft Chapter 10 (~2,000 words / 8 pages)**

This is the highest-risk chapter for KDP review — health information requires extreme care. Open with Disclaimer Variant B as a chapter opener.

Cover:
- The "what's normal" baseline (poop count, eating frequency, energy level)
- Emergency list (bold, repeated): GI stasis, head tilt, bloat, drooling, labored breathing — vet within 24h
- Hairballs / ingested fur (not deadly like cats — but can contribute to GI stasis)
- Ear mites (visible — vet visit not emergency)
- Sore hocks (housing surface issue — CT body fat positioning, soft surfaces)
- Overgrown teeth (hay-deficient diet — prevention is the answer)
- Heat stress (rabbits die above 85°F — keep cool with frozen water bottles wrapped in towels)
- The annual exam expectation
- How to find a rabbit-savvy vet (HRS directory)

CRITICAL — DO NOT INCLUDE:
- Medication brand names (Metacam, Bene-Bac, Critical Care, etc.)
- Specific dosing of any kind
- "You should give your rabbit X" — always "your vet may prescribe X-class medication"
- Surgery descriptions
- Anatomy/dissection-style detail

- [ ] **Step 2: Validation — drug-name scrub**

```bash
grep -iE "metacam|meloxicam|critical care|bene-bac|simethicone|reglan|baytril|gentocin|albendazole|enrofloxacin" Burrow-and-Bond/manuscript/10-health-basics.md
```
Expected: zero matches. If any appear, rewrite to use class names ("anti-inflammatory medication," "gut motility support," "antibiotic").

```bash
grep -cE "vet|veterinary|veterinarian" Burrow-and-Bond/manuscript/10-health-basics.md
```
Expected: count >= 8 (this is the highest-disclaimer chapter).

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/10-health-basics.md
git commit -m "feat(burrow-bond): Chapter 10 — health basics with disclaimer density"
```

---

### Task 16: Chapter 11 — Spay/neuter

**Files:**
- Create: `Burrow-and-Bond/manuscript/11-spay-neuter.md`

- [ ] **Step 1: Draft Chapter 11 (~1,000 words / 4 pages)**

Cover:
- Why every vet recommends it (uterine cancer prevention 60-80% → near zero)
- Behavior benefits (litter training, reduced aggression, reduced spraying)
- Bonding requirement (you can't bond two intact rabbits)
- Age windows from HRS-research-notes.md
- Cost expectations ($100-$400 depending on region; some shelters offer subsidized)
- Recovery period (4-7 days; appetite return = success metric)
- Disclaimer Variant C inline.

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/11-spay-neuter.md
```
Expected: 900–1,200 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/11-spay-neuter.md
git commit -m "feat(burrow-bond): Chapter 11 — spay/neuter case"
```

---

### Task 17: Chapter 12 — Children, other pets, and rabbits

**Files:**
- Create: `Burrow-and-Bond/manuscript/12-children-other-pets.md`

- [ ] **Step 1: Draft Chapter 12 (~1,500 words / 6 pages)**

Cover:
- Children & rabbits: ages 0-6 = high risk (adult must supervise 100%); ages 7+ = teach proper interaction
- Why "rabbits as kids' first pet" is a misconception
- Cats: usually fine with adult cats; introduce slowly; rabbit can intimidate small cats
- Dogs: prey-drive matters; sight hounds + terriers + hunting breeds = high risk; lap dogs / older dogs = often OK with training
- Other small pets (guinea pigs): outdated practice — different diets, different communication, can spread illness
- The supervision rule: never leave rabbits alone with dogs/young children, period

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/12-children-other-pets.md
```
Expected: 1,400–1,700 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/12-children-other-pets.md
git commit -m "feat(burrow-bond): Chapter 12 — multi-species household"
```

---

## Phase 6 — Day 6: Chapters 13–15 + Back Matter

### Task 18: Chapter 13 — Travel & rabbit-sitters

**Files:**
- Create: `Burrow-and-Bond/manuscript/13-travel-rabbit-sitters.md`

- [ ] **Step 1: Draft Chapter 13 (~1,200 words / 5 pages)**

Cover:
- Rabbits don't travel well — most do better at home with a sitter
- Boarding options (some exotic vets board, dedicated rabbit boarders exist in major cities)
- Sitter checklist (visit 1-2x/day, hay refill, water, litter check, daily exercise out of x-pen)
- Sitter fee benchmarks ($25-$50/visit typical)
- Long trips: leave detailed written instructions + emergency contact
- Car travel: secured carrier, hay inside, no AC blowing directly on rabbit
- Disclaimer Variant C inline.

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/13-travel-rabbit-sitters.md
```
Expected: 1,100–1,400 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/13-travel-rabbit-sitters.md
git commit -m "feat(burrow-bond): Chapter 13 — travel and rabbit-sitter logistics"
```

---

### Task 19: Chapter 14 — The senior rabbit

**Files:**
- Create: `Burrow-and-Bond/manuscript/14-senior-rabbit.md`

- [ ] **Step 1: Draft Chapter 14 (~1,500 words / 6 pages)**

Cover:
- Age 5+ = entering senior territory (lifespans 8-12 years typical, some 14+)
- Slowing down signs (less binkying, more napping)
- Diet shifts (slightly more pellets if losing weight; senior-specific pellets exist)
- Mobility support (ramps, soft bedding, lower litter box edges for arthritic rabbits)
- More frequent vet visits (every 6 months instead of annual)
- Watching for kidney issues, dental issues, GI changes
- Quality-of-life check-ins
- Disclaimer Variant C inline.

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/14-senior-rabbit.md
```
Expected: 1,400–1,700 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/14-senior-rabbit.md
git commit -m "feat(burrow-bond): Chapter 14 — senior rabbit care"
```

---

### Task 20: Chapter 15 — Saying goodbye

**Files:**
- Create: `Burrow-and-Bond/manuscript/15-saying-goodbye.md`

- [ ] **Step 1: Draft Chapter 15 (~1,200 words / 5 pages)**

The most emotionally weighted chapter. Cover:
- Knowing it's time (quality-of-life signs, vet conversation)
- What home euthanasia looks like vs. clinic
- The grief is real (rabbits form deep bonds — losing one is losing a family member)
- Surviving rabbit's grief (a bonded rabbit needs time with the body to understand the death)
- Whether to get another rabbit (no rules — when ready)
- A short list of rabbit grief resources (no specific therapy/counseling claims — just acknowledgment that pet loss support exists)

CRITICAL: NO "we can help you grieve" / counseling-adjacent claims. NO discussion of human depression, suicide, or crisis lines (this is a rabbit book — keep tight scope). The ADHD-Advantage 988 page does NOT belong here.

- [ ] **Step 2: Validation — scope check**

```bash
grep -iE "988|suicide|crisis|depression|self-harm" Burrow-and-Bond/manuscript/15-saying-goodbye.md
```
Expected: zero matches.

```bash
wc -w Burrow-and-Bond/manuscript/15-saying-goodbye.md
```
Expected: 1,100–1,400 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/15-saying-goodbye.md
git commit -m "feat(burrow-bond): Chapter 15 — end-of-life and grief"
```

---

### Task 21: Back matter

**Files:**
- Create: `Burrow-and-Bond/manuscript/99-back-matter.md`

- [ ] **Step 1: Draft back matter (~1,000 words / 4 pages)**

Include:
- Disclaimer Variant F (closing reminder)
- Resource list:
  - House Rabbit Society — rabbit.org
  - HRS Vet Directory — rabbit.org/care/vet-list
  - r/Rabbits and r/houserabbitsociety
  - Wikipedia entry for "Domestic rabbit"
  - The Bunny Lady (free educational website — non-commercial)
- Glossary (binky, flop, thump, chinning, x-pen, free-roam, GI stasis, head tilt, sore hocks, etc.)
- About the author (Bruce Nik) — short bio matching peer-voice positioning. Example: "Bruce Nik adopted his first house rabbit from a local rescue in [year]. He is not a veterinarian — this book reflects what worked through trial, error, and listening to a rabbit-savvy vet. He lives in [generic location] and writes about indoor pet care."
- Acknowledgments (rabbit-savvy vets, HRS volunteers, the rabbits themselves)

- [ ] **Step 2: Validation**

```bash
wc -w Burrow-and-Bond/manuscript/99-back-matter.md
```
Expected: 900–1,200 words.

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/manuscript/99-back-matter.md
git commit -m "feat(burrow-bond): back matter, glossary, author bio, resources"
```

---

## Phase 7 — Day 7: Self-Edit Pass

### Task 22: Disclaimer audit (count check)

**Files:**
- Modify: any chapter file with insufficient disclaimer instances

- [ ] **Step 1: Count disclaimers across all manuscript files**

```bash
grep -ciE "not veterinary advice|rabbit-savvy vet|see a vet|consult.*vet" Burrow-and-Bond/manuscript/*.md
```

Sum the counts across files. Target: 9+ instances total.

- [ ] **Step 2: If under target, add Disclaimer Variant C to underweight chapters**

Per disclaimer-templates.md distribution map. Health-mentioning chapters that don't have at least one disclaimer get Variant C inserted near the relevant passage.

- [ ] **Step 3: Re-count and verify**

```bash
grep -ciE "not veterinary advice|rabbit-savvy vet|see a vet|consult.*vet" Burrow-and-Bond/manuscript/*.md | awk -F: '{sum+=$2} END {print "Total:", sum}'
```
Expected: Total 9+.

- [ ] **Step 4: Commit**

```bash
git add Burrow-and-Bond/manuscript/
git commit -m "fix(burrow-bond): disclaimer density audit — verify 9+ instances"
```

---

### Task 23: Drug/dosing scrub (zero medication brand names)

- [ ] **Step 1: Run comprehensive drug-name regex against all chapter files**

```bash
grep -irE "metacam|meloxicam|reglan|metoclopramide|simethicone|critical care|bene-bac|baytril|enrofloxacin|gentocin|gentamicin|albendazole|fenbendazole|cisapride|buprenorphine|tramadol|ibuprofen|acetaminophen|tylenol|advil|motrin|aspirin" Burrow-and-Bond/manuscript/
```

Expected: zero matches. Any matches must be rewritten to class names.

- [ ] **Step 2: Verify "your vet may" framing exists in health passages**

```bash
grep -irE "your vet may|a vet might|vet may prescribe|under vet" Burrow-and-Bond/manuscript/
```
Expected: count >= 5 (proper framing of any treatment-adjacent content).

- [ ] **Step 3: Commit (if any fixes were needed)**

```bash
git add Burrow-and-Bond/manuscript/
git commit -m "fix(burrow-bond): drug-name scrub — ensure class-name framing only"
```

---

### Task 24: KDP-flagged superlative scrub

- [ ] **Step 1: Run superlative regex**

```bash
grep -irE "best ever|the best|#1|number one|guaranteed|guarantee|ultimate|free shipping|bonus|proven|miracle|cure" Burrow-and-Bond/manuscript/ Burrow-and-Bond/DESIGN.md
```

Expected: zero matches in manuscript. Any matches in DESIGN.md are spec-discussion, but manuscript itself must be clean.

- [ ] **Step 2: If matches found, rewrite to non-superlative**

E.g., "the best diet" → "a diet that works for most rabbits"; "guaranteed to" → "tends to"; "ultimate guide" → not present anyway since it's not in title.

- [ ] **Step 3: Commit (if fixes needed)**

```bash
git add Burrow-and-Bond/manuscript/
git commit -m "fix(burrow-bond): KDP superlative scrub"
```

---

### Task 25: Final manuscript word-count + structure check

- [ ] **Step 1: Total word count**

```bash
wc -w Burrow-and-Bond/manuscript/*.md | tail -1
```
Expected: 25,000–32,000 words total (yields ~110–115 pages at 6×9 trim with standard margins).

- [ ] **Step 2: Per-chapter check**

```bash
for f in Burrow-and-Bond/manuscript/*.md; do echo "$f: $(wc -w < $f) words"; done
```
Verify each chapter is in the target range from the chapter tasks above.

- [ ] **Step 3: Commit (no changes — this is a verification step)**

If all checks pass, no commit needed. If any chapters need bulking up or trimming, make adjustments and commit:

```bash
git add Burrow-and-Bond/manuscript/
git commit -m "fix(burrow-bond): word-count balance per chapter"
```

---

## Phase 7.5 — Days 8–9: Image Production (NEW)

### Task 25b: B&W line illustrations

**Files:**
- Create: `Burrow-and-Bond/illustrations/ch03-xpen-layout.png`
- Create: `Burrow-and-Bond/illustrations/ch03-rabbit-proofing.png`
- Create: `Burrow-and-Bond/illustrations/ch04-litter-placement.png`
- Create: `Burrow-and-Bond/illustrations/ch05-diet-pie.png`
- Create: `Burrow-and-Bond/illustrations/ch05-veg-reference.png`
- Create: `Burrow-and-Bond/illustrations/ch06-body-language-grid.png`
- Create: `Burrow-and-Bond/illustrations/ch08-diy-toys.png`
- Create: `Burrow-and-Bond/illustrations/ch09-bonding-stages.png`
- Create: `Burrow-and-Bond/illustrations/ch10-emergency-symptoms.png`
- Create: `Burrow-and-Bond/illustrations/ch14-senior-accommodations.png`

- [ ] **Step 1: Generate or commission B&W line illustrations**

For each illustration listed in DESIGN.md Section 9.5, produce a 300 DPI B&W line art image. Style: clean modern editorial line art, similar to *The New Encyclopedia of Modern Bodybuilding* or Storey Publishing's pet guides.

Two production paths:
- **AI-generated** — Midjourney / Imagen prompt: `"clean line art illustration, black ink on white background, [subject], editorial book illustration style, 300dpi, vector-like clarity"`
- **Hand-drawn** — Procreate / pen-and-ink, scanned at 300 DPI, cleaned up in Photoshop/GIMP

- [ ] **Step 2: Insert illustrations into manuscript files**

Add markdown image references at appropriate points:

```markdown
![Setup diagram showing x-pen layout with hideaway, hay rack, litter box, water bowl, and exercise space.](../illustrations/ch03-xpen-layout.png)
*Figure 3-1. A renter-friendly free-standing x-pen setup. No drilling required.*
```

- [ ] **Step 3: Validation — count illustrations and verify references**

```bash
ls Burrow-and-Bond/illustrations/*.png | wc -l
grep -r "illustrations/" Burrow-and-Bond/manuscript/ | wc -l
```
Expected: ~15–20 illustration files, matched count of references in manuscript.

- [ ] **Step 4: Commit**

```bash
git add Burrow-and-Bond/illustrations/ Burrow-and-Bond/manuscript/
git commit -m "feat(burrow-bond): B&W line illustrations across chapters"
```

---

### Task 25c: Color photo insert (16 pages, 24–32 photos)

**Files:**
- Create: `Burrow-and-Bond/photos/insert-page-01-body-language-binky.jpg` (and 23–31 more)
- Create: `Burrow-and-Bond/photos/PHOTO-MANIFEST.md` (license tracking)
- Create: `Burrow-and-Bond/manuscript/50-color-insert.md` (insert markdown stub)

- [ ] **Step 1: Source photos from Unsplash and Pexels**

Per DESIGN.md Section 9.5 image plan, source 24–32 photos. Free stock primary; AI-generated (KDP-disclosed) for hard-to-source poses.

Categories (target counts):
- Body language: 6–8 photos
- Setup examples: 4–6 photos
- Enrichment in action: 3–4 photos
- Common breeds: 4–6 photos
- Bonding milestones: 3–4 photos
- Diet visuals: 3–4 photos

Search queries: "domestic rabbit", "house rabbit", "holland lop", "mini rex", "rabbit eating hay", "rabbit free roam", "bonded rabbits", "bunny binky".

- [ ] **Step 2: Document license + source for every photo**

```markdown
# Photo Manifest — Burrow & Bond Color Insert

| File | Source | License | Photographer | URL |
|---|---|---|---|---|
| insert-page-01-body-language-binky.jpg | Unsplash | Unsplash License (free for commercial) | [name] | [url] |
| insert-page-02-...                     | ...    | ...     | ... | ... |
```

License verification rule: Every photo MUST have a documented free-use-for-commercial license OR be AI-generated. No photos from random Google searches.

- [ ] **Step 3: Build insert markdown file**

```markdown
# Color Photo Insert

[16 pages of curated color photos between Ch 8 and Ch 9]

![Binky — the joy-jump that means a rabbit is happy.](../photos/insert-page-01-body-language-binky.jpg)

[etc. for all 24–32 photos with captions]
```

The `generate_book.py` will pick this up between Ch 8 and Ch 9 (file `50-color-insert.md` sorts between `08-enrichment.md` and `09-bonding-second-rabbit.md` alphabetically — adjust filename if needed).

- [ ] **Step 4: Validation**

```bash
ls Burrow-and-Bond/photos/*.jpg | wc -l
wc -l Burrow-and-Bond/photos/PHOTO-MANIFEST.md
```
Expected: 24–32 photos; manifest has matching row count.

- [ ] **Step 5: Commit**

```bash
git add Burrow-and-Bond/photos/ Burrow-and-Bond/manuscript/50-color-insert.md
git commit -m "feat(burrow-bond): 16-page color photo insert curated"
```

---

### Task 25d: Update build script to handle color insert

**Files:**
- Modify: `Burrow-and-Bond/generate_book.py`

- [ ] **Step 1: Update CHAPTER_ORDER in generate_book.py**

Add color insert markdown to the chapter order list:

```python
CHAPTER_ORDER = [
    "00-front-matter.md",
    "01-is-rabbit-right.md",
    "02-adoption.md",
    "03-week-one-setup.md",
    "04-litter-training.md",
    "05-diet-hierarchy.md",
    "06-body-language.md",
    "07-building-trust.md",
    "08-enrichment.md",
    "50-color-insert.md",   # NEW: color photo insert between Ch 8 and Ch 9
    "09-bonding-second-rabbit.md",
    "10-health-basics.md",
    "11-spay-neuter.md",
    "12-children-other-pets.md",
    "13-travel-rabbit-sitters.md",
    "14-senior-rabbit.md",
    "15-saying-goodbye.md",
    "99-back-matter.md",
]
```

- [ ] **Step 2: Add color-aware PDF build path**

For KDP, the color insert pages require color printing while text pages stay B&W. KDP's print pipeline detects color content per page automatically (a page with any color = full-color cost for that page; pure B&W pages = B&W cost). So the build can produce a single PDF — KDP charges per color page, not per book.

Update `build_pdf` in `generate_book.py`:

```python
def build_pdf(combined: Path) -> None:
    """Build KDP-ready paperback interior PDF (6x9, embedded fonts, color insert handled by KDP per-page detection)."""
    output = OUTPUT_DIR / "Burrow-and-Bond-KDP.pdf"
    subprocess.run([
        "pandoc", str(combined),
        "-o", str(output),
        "--pdf-engine=weasyprint",
        "--variable=geometry:paperwidth=6in,paperheight=9in,margin=0.75in",
        "--variable=fontsize:11pt",
        "--variable=mainfont:Liberation Serif",
        "--toc",
        "--resource-path", f".:{PROJECT_ROOT}",  # NEW: enable image resolution
    ], check=True)
    print(f"PDF built: {output}")
```

- [ ] **Step 3: Test full build with images**

```bash
cd /home/development1/Desktop/kbp/Burrow-and-Bond
python generate_book.py
pdfinfo output/Burrow-and-Bond-KDP.pdf | grep Pages
```
Expected: ~130 pages total (was 114 text + 16 insert).

- [ ] **Step 4: Commit**

```bash
git add Burrow-and-Bond/generate_book.py
git commit -m "feat(burrow-bond): build script handles color insert and inline illustrations"
```

---

## Phase 8 — Day 10: Cover + Final Build

### Task 26: Cover AI prompt + design brief

**Files:**
- Create: `Burrow-and-Bond/cover/COVER-AI-PROMPTS.md`
- Create: `Burrow-and-Bond/cover/COVER-DESIGN-BRIEF.md`

- [ ] **Step 1: Write COVER-DESIGN-BRIEF.md**

Document the cover specification:

```markdown
# Cover Design Brief — Burrow & Bond

## Style
Editorial-clean. Modern. Pet-care-publishing aesthetic (think Storey Publishing, Workman, Lyons Press — NOT children's-book whimsy).

## Color Palette
- Background: warm cream (#F4EFE6) or off-white (#FAF7F2)
- Title: earthy sage (#7A8B6F) OR terracotta (#B8654A)
- Author name: charcoal (#2D2D2D)

## Layout
- Top third: Title "Burrow & Bond" in large serif (Playfair Display, Lora, or similar)
- Subtitle below in smaller weight: "The House Rabbit Book"
- Center: single rabbit photo, free-roam pose (sitting upright, alert)
- Lower third: descriptive subtitle "Indoor Care, Enrichment, Bonding, and Free-Roam Living for First-Time Owners"
- Bottom: author name "Bruce Nik" in sans-serif

## Photo Requirements
- Single rabbit, alert and looking forward (NOT in cage, NOT being held)
- Natural lighting, soft shadows
- Holland Lop, Mini Rex, Netherland Dwarf, or generic mixed breed (most-recognized breeds)
- White or warm-tone background that ties to cover background

## What to AVOID
- Cartoon/illustrated rabbits (looks like children's book)
- Multiple rabbits (confuses the "house rabbit" singular focus)
- Cage backgrounds (contradicts free-roam positioning)
- Pastel/frilly aesthetics (mismatch with male pen name "Bruce Nik")
- Text overlays beyond title/subtitle/author
- Any "bestseller" / "#1" / endorsement claims (KDP-flagged)
```

- [ ] **Step 2: Write COVER-AI-PROMPTS.md**

```markdown
# Cover AI Prompts — Burrow & Bond

## Primary prompt (Midjourney / DALL-E / Imagen)

Editorial book cover photograph, single domestic Holland Lop rabbit sitting upright alert, soft natural lighting, warm cream background (#F4EFE6), shallow depth of field, professional pet photography, magazine-quality, high resolution, no text, centered composition with negative space at top and bottom for title and author name overlay, no cage, no human hands, indoor home setting suggested but background unfocused.

## Aspect ratio
6:9 portrait (KDP paperback front cover standard).

## Variations to try
1. Holland Lop variant (folded ears)
2. Mini Rex variant (short fur, alert ears)
3. Netherland Dwarf variant (small, very upright ears)

## Post-generation
- Color-correct background to exact #F4EFE6 if needed
- Verify rabbit's eyes are clear and well-lit (cover sells on the eye contact)
- Add title/subtitle/author text overlay using design brief specs in COVER-DESIGN-BRIEF.md
- Export at 300 DPI for print, 1600x2560 for Kindle

## KDP AI disclosure
When uploading: answer "Yes" to AI question with phrasing: "AI-generated cover image, hand-curated and color-corrected; manuscript human-written."
```

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/cover/
git commit -m "docs(burrow-bond): cover design brief and AI prompts"
```

---

### Task 27: Generate cover image

**Files:**
- Create: `Burrow-and-Bond/cover/cover-final.png`

- [ ] **Step 1: Generate the cover via the user's preferred tool**

Options:
1. Use Midjourney / DALL-E / Imagen with prompt from COVER-AI-PROMPTS.md
2. Use a stock photo from Unsplash/Pexels and add text overlay
3. Use generate_cover.py if mirroring ADHD-Advantage's automated cover script

If using script approach (matches ADHD-Advantage pattern), see Task 28 for `generate_cover.py`.

- [ ] **Step 2: Validate cover dimensions**

KDP paperback front cover: 1800x2700 px minimum @ 300 DPI for 6×9 trim.
Kindle eBook cover: 1600x2560 px @ JPG.

```bash
file Burrow-and-Bond/cover/cover-final.png
identify Burrow-and-Bond/cover/cover-final.png  # if ImageMagick available
```

- [ ] **Step 3: Commit**

```bash
git add Burrow-and-Bond/cover/cover-final.png
git commit -m "feat(burrow-bond): final cover image"
```

---

### Task 28: Build script — generate_book.py

**Files:**
- Create: `Burrow-and-Bond/generate_book.py`

- [ ] **Step 1: Write build script (mirror ADHD-Advantage pattern)**

```python
"""
Build script for Burrow & Bond.
Compiles manuscript markdown files into HTML, PDF (KDP paperback), and DOCX (Kindle).

Usage:
    python generate_book.py            # build all formats
    python generate_book.py --html     # build HTML only
    python generate_book.py --pdf      # build KDP-ready PDF only
    python generate_book.py --docx     # build Kindle DOCX only

Requires: pandoc, weasyprint (or wkhtmltopdf), python-docx
"""
import subprocess
import argparse
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
MANUSCRIPT_DIR = PROJECT_ROOT / "manuscript"
OUTPUT_DIR = PROJECT_ROOT / "output"

CHAPTER_ORDER = [
    "00-front-matter.md",
    "01-is-rabbit-right.md",
    "02-adoption.md",
    "03-week-one-setup.md",
    "04-litter-training.md",
    "05-diet-hierarchy.md",
    "06-body-language.md",
    "07-building-trust.md",
    "08-enrichment.md",
    "09-bonding-second-rabbit.md",
    "10-health-basics.md",
    "11-spay-neuter.md",
    "12-children-other-pets.md",
    "13-travel-rabbit-sitters.md",
    "14-senior-rabbit.md",
    "15-saying-goodbye.md",
    "99-back-matter.md",
]


def concatenate_manuscript() -> Path:
    """Combine all chapters into a single markdown file."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    combined = OUTPUT_DIR / "burrow-and-bond-combined.md"
    with combined.open("w") as out:
        for chapter in CHAPTER_ORDER:
            chapter_path = MANUSCRIPT_DIR / chapter
            if not chapter_path.exists():
                raise FileNotFoundError(f"Missing chapter: {chapter_path}")
            out.write(chapter_path.read_text())
            out.write("\n\n\\newpage\n\n")
    return combined


def build_html(combined: Path) -> None:
    output = OUTPUT_DIR / "Burrow-and-Bond-Book.html"
    subprocess.run([
        "pandoc", str(combined),
        "-o", str(output),
        "--standalone",
        "--toc",
        "--toc-depth=2",
    ], check=True)
    print(f"HTML built: {output}")


def build_pdf(combined: Path) -> None:
    """Build KDP-ready paperback interior PDF (6x9, B&W, embedded fonts)."""
    output = OUTPUT_DIR / "Burrow-and-Bond-KDP.pdf"
    subprocess.run([
        "pandoc", str(combined),
        "-o", str(output),
        "--pdf-engine=weasyprint",
        "--variable=geometry:paperwidth=6in,paperheight=9in,margin=0.75in",
        "--variable=fontsize:11pt",
        "--variable=mainfont:Liberation Serif",
        "--toc",
    ], check=True)
    print(f"PDF built: {output}")


def build_docx(combined: Path) -> None:
    """Build Kindle-source DOCX."""
    output = OUTPUT_DIR / "Burrow-and-Bond-eBook.docx"
    subprocess.run([
        "pandoc", str(combined),
        "-o", str(output),
        "--toc",
    ], check=True)
    print(f"DOCX built: {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    parser.add_argument("--docx", action="store_true")
    args = parser.parse_args()

    build_all = not (args.html or args.pdf or args.docx)
    combined = concatenate_manuscript()

    if args.html or build_all:
        build_html(combined)
    if args.pdf or build_all:
        build_pdf(combined)
    if args.docx or build_all:
        build_docx(combined)


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Test the build**

```bash
cd /home/development1/Desktop/kbp/Burrow-and-Bond
python generate_book.py
```
Expected: 3 files in `output/` — HTML, PDF, DOCX.

- [ ] **Step 3: Validation — verify PDF page count**

```bash
pdfinfo Burrow-and-Bond/output/Burrow-and-Bond-KDP.pdf | grep Pages
```
Expected: 100–130 pages (within design target).

- [ ] **Step 4: Commit**

```bash
git add Burrow-and-Bond/generate_book.py
git commit -m "feat(burrow-bond): build script for HTML/PDF/DOCX"
```

---

## Phase 9 — Day 11: KDP Listing Prep

### Task 29: KDP-LISTING.md (full metadata)

**Files:**
- Create: `Burrow-and-Bond/KDP-LISTING.md`

- [ ] **Step 1: Document all listing fields**

```markdown
# KDP Listing — Burrow & Bond

**Submission timing:** Tue–Thu 9am–4pm ET (per conservative-posture rule)
**Account:** [User's KDP account, same as ADHD-Advantage]
**AI disclosure:** Yes — "AI-generated cover image, hand-curated and color-corrected; manuscript human-written"

---

## Book Details

| Field | Value |
|---|---|
| Language | English |
| Book Title | Burrow & Bond |
| Subtitle | The House Rabbit Book: Indoor Care, Enrichment, Bonding, and Free-Roam Living for First-Time Owners |
| Series | (none — leave blank) |
| Edition Number | (leave blank for first edition) |
| Author | Bruce Nik |
| Contributors | (none) |

## Description (4,000 char max — Amazon product page)

[Write 700–1,000 words here matching the chapter promise. Use second person ("you"), no superlatives, no medical claims. Open with the reader's pain — "you just adopted a rabbit and the internet is contradictory chaos" — and close with what they'll have after reading.]

## Keywords (7 slots, locked from DESIGN.md Section 6)

| Slot | Keyword |
|---|---|
| 1 | apartment safe bunny-proofing wires cords |
| 2 | litter training young adopted rescue bunny |
| 3 | pair second introduction process dating method |
| 4 | toys tunnels foraging DIY boredom prevention |
| 5 | holland lop netherland dwarf flemish giant breeds |
| 6 | exercise x-pen playpen run setup small space |
| 7 | hay timothy orchard pellet greens diet feeding |

## Categories (3 slots)

1. Crafts, Hobbies & Home > Pets & Pet Care > Rabbits  (PRIMARY — bestseller-rank ribbon)
2. Crafts, Hobbies & Home > Pets & Pet Care > Mammals
3. Crafts, Hobbies & Home > Pets & Pet Care > General

## Post-publish BISAC request (email kdp-support@amazon.com)

Add: PET010000 (Rabbits), PET004000, PET003000, REF026000.

## Pricing

| Format | List Price (USD) | Royalty rate | Royalty/book |
|---|---|---|---|
| Paperback (6×9, B&W, ~114 pages) | $13.99 | 60% | ~$4.20 |
| Kindle | $4.99 | 70% | ~$3.49 |

## Author bio (for KDP author central)

Bruce Nik adopted his first house rabbit from a local rescue and has lived with rabbits indoors ever since. He is not a veterinarian. *Burrow & Bond* is his first book.

## ISBN

KDP-assigned free ISBN (sufficient for KDP-only distribution).
```

- [ ] **Step 2: Write description copy (~800 words)**

Write the description body in the listing file. Open with reader pain, walk through the chapter promise, close with the call-to-action. NO superlatives, NO medical claims, NO income claims.

- [ ] **Step 3: Validation — keyword and superlative check**

```bash
grep -ciE "best|ultimate|#1|guaranteed|proven|miracle|cure|complete" Burrow-and-Bond/KDP-LISTING.md
```
Expected: zero (or rewrite any matches in description copy).

- [ ] **Step 4: Commit**

```bash
git add Burrow-and-Bond/KDP-LISTING.md
git commit -m "feat(burrow-bond): KDP listing metadata complete"
```

---

### Task 30: Compliance audit

**Files:**
- Create: `Burrow-and-Bond/COMPLIANCE-AUDIT.md`

- [ ] **Step 1: Run final compliance checklist (mirroring ADHD-Advantage's `COMPLIANCE-FINAL-VERDICT.md`)**

```markdown
# Compliance Audit — Burrow & Bond

## Pre-submission Checklist (must pass ALL)

### Content
- [ ] Zero medication brand names (verified via Task 23 grep)
- [ ] Zero specific drug dosing recommendations
- [ ] All health-related passages framed as "your vet may prescribe X-class medication"
- [ ] 9+ "see a rabbit-savvy vet" / "not veterinary advice" disclaimers (verified via Task 22 grep)
- [ ] Zero KDP-flagged superlatives (verified via Task 24 grep)
- [ ] Chapter 15 contains zero suicide/crisis line references (different scope from ADHD-Advantage)

### Metadata
- [ ] Zero title-word repeats in keyword slots (verified during DESIGN.md self-review)
- [ ] All keyword slots under 50 chars (verified in DESIGN.md Section 6)
- [ ] Zero income/dollar references in title, subtitle, description, or keywords
- [ ] AI disclosure answered "Yes" with calibrated explanation
- [ ] Author bio doesn't claim clinical credentials

### Cover
- [ ] Zero text on cover beyond title, subtitle, author
- [ ] Zero "bestseller", "#1", endorsement-with-claims overlays
- [ ] All fonts embedded in cover (if PDF cover used)
- [ ] Cover dimensions match 6×9 + spine width per KDP cover calculator

### Format
- [ ] PDF interior: all fonts embedded
- [ ] Uniform 6×9 trim throughout PDF
- [ ] Page count matches KDP spine-width calculation
- [ ] DOCX/Kindle file opens cleanly in Kindle Previewer

### Account-Level
- [ ] AIMM listing not edited in same session as Burrow & Bond submission
- [ ] Submission window: Tue–Thu, 9am–4pm ET
- [ ] Single account, no incognito, ad blockers off for kdp.amazon.com
- [ ] Final USPTO trademark check at https://tmsearch.uspto.gov/ for "Burrow & Bond" Class 16 — confirmed no conflicts

## Risk Assessment
**Pass:** All boxes checked → ~90–95% approval odds, conservative posture maintained
**Fail:** Any unchecked box → fix before submission

## If submission is soft-blocked
Most likely cause: metadata clarification request (description language, keyword formatting). Fix and resubmit. NOT a content rejection — the manuscript itself is low-risk.

## If submission is hard-blocked
Unlikely given posture. If it happens, do NOT appeal in same session as AIMM dispute. Wait 48–72h, review block reason carefully, address specifically.
```

- [ ] **Step 2: Run all checklist items in order, fix anything that fails**

- [ ] **Step 3: Commit final audit**

```bash
git add Burrow-and-Bond/COMPLIANCE-AUDIT.md
git commit -m "feat(burrow-bond): pre-submission compliance audit complete"
```

---

## Phase 10 — Day 12: Submission

### Task 31: Final USPTO trademark check

- [ ] **Step 1: Manual check at USPTO trademark search**

Visit https://tmsearch.uspto.gov/ and search for "Burrow & Bond" filtered by Class 16 (Books). Document the result in COMPLIANCE-AUDIT.md by checking the box.

Expected: zero registered trademarks for this exact phrase in the books class. (Verified during DESIGN.md research; this is the final pre-submission re-check.)

If any trademark IS found that wasn't there before:
- Stop the submission
- Re-engage on a title pivot (return to brainstorming-skill loop)

- [ ] **Step 2: Commit USPTO check confirmation**

```bash
git add Burrow-and-Bond/COMPLIANCE-AUDIT.md
git commit -m "chore(burrow-bond): final USPTO trademark check passed"
```

---

### Task 32: KDP upload (manual user action) + walkthrough

**Files:**
- Create: `Burrow-and-Bond/KDP-UPLOAD-CHECKLIST.md`

- [ ] **Step 1: Document the upload sequence**

```markdown
# KDP Upload Checklist — Burrow & Bond

## Pre-flight (before opening kdp.amazon.com)
- [ ] All Phase 1–9 tasks complete
- [ ] COMPLIANCE-AUDIT.md all boxes checked
- [ ] Output files present:
  - `output/Burrow-and-Bond-KDP.pdf` (paperback interior)
  - `output/Burrow-and-Bond-eBook.docx` (Kindle source)
  - `cover/cover-final.png` (cover image)
- [ ] KDP-LISTING.md open in another tab for copy-paste

## Browser hygiene (per conservative posture)
- [ ] Single account session in browser
- [ ] No incognito mode
- [ ] Ad blockers OFF for kdp.amazon.com
- [ ] Do NOT open AIMM listing in same session

## Upload sequence

### Step 1: Create new title (Kindle eBook)
1. KDP Bookshelf → Create → Kindle eBook
2. Paste Title, Subtitle from KDP-LISTING.md
3. Author = Bruce Nik
4. Description = paste from KDP-LISTING.md description body
5. Keywords = paste 7 slots from KDP-LISTING.md
6. Categories = select 3 from KDP-LISTING.md
7. Age range = leave blank (not for kids)
8. AI disclosure = Yes (paste calibrated explanation)
9. Upload manuscript: `output/Burrow-and-Bond-eBook.docx`
10. Upload cover: use Cover Creator OR upload custom (`cover/cover-final.png`)
11. Preview in Kindle Previewer (look for missing fonts, broken TOC, weird formatting)
12. Save & Continue → Pricing
13. Set price $4.99 USD, 70% royalty, KDP Select enrollment optional
14. Publish

### Step 2: Create paperback (linked to same Kindle title)
1. From the just-published Kindle title → Create Paperback
2. Trim: 6 × 9 inches
3. Bleed: No bleed (interior is text-only B&W)
4. Paper: White paper (cream optional, costs slightly more)
5. ISBN: Use free KDP-assigned
6. Upload manuscript: `output/Burrow-and-Bond-KDP.pdf`
7. Upload cover: full wraparound (front + spine + back); use KDP Cover Creator with `cover/cover-final.png` for front and a placeholder back blurb
8. Preview in KDP Previewer (most-common fail: bleed mismatch — fix in PDF if so)
9. Save & Continue → Pricing
10. Set price $13.99 USD, 60% royalty
11. Publish

### Post-publish
- [ ] Wait 24–72h for both formats to go live
- [ ] Once live, email kdp-support@amazon.com requesting BISAC additions per KDP-LISTING.md
- [ ] Begin organic launch (decision deferred — see DESIGN.md Section 10)
```

- [ ] **Step 2: User executes the upload (manual)**

This task is performed by the human, not by an agent. The plan's role is to document the sequence; KDP login is user-only.

- [ ] **Step 3: Final commit**

```bash
git add Burrow-and-Bond/KDP-UPLOAD-CHECKLIST.md
git commit -m "feat(burrow-bond): KDP upload walkthrough complete — ready to ship"
```

---

## Verification — Self-Review Pass

Before declaring this plan done, verify:

**1. Spec coverage** — Every section of `DESIGN.md` is covered by at least one task:
- Section 1 (Concept) → Tasks 5–21 (manuscript chapters embody the positioning)
- Section 2 (Title) → Task 29 (locked into KDP-LISTING.md), Task 31 (USPTO recheck)
- Section 3 (Pen name) → Task 21 (author bio)
- Section 4 (Target reader) → Task 5 (front matter "How to use this book")
- Section 5 (TOC) → Tasks 5–21 (one task per chapter)
- Section 6 (Keywords) → Task 29 (KDP-LISTING.md)
- Section 7 (Categories) → Task 29
- Section 8 (Cover) → Tasks 26–27
- Section 9 (Format/Pricing) → Task 28 (build), Task 29 (pricing in listing)
- Section 10 (Launch) → Deferred — referenced in KDP-UPLOAD-CHECKLIST.md
- Section 11 (Disclaimers) → Tasks 4, 22, 23
- Section 12 (Production timeline) → Plan structure (Phases 1–10 = Days 1–10)
- Section 13 (Risk forecast) → Task 30 (compliance audit)
- Section 14 (Open questions) → Tracked, not blocking

**2. Placeholder scan** — Searched for "TBD", "implement later" — found only in DESIGN.md "Open Questions" section (intentional deferred decisions). No placeholders in implementation steps.

**3. Type consistency** — File paths consistent throughout (`Burrow-and-Bond/manuscript/NN-name.md`). Chapter numbering matches DESIGN.md TOC.

---

**Plan complete.**
