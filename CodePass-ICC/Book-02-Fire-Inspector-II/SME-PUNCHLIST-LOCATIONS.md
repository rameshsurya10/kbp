# SME-PUNCHLIST-LOCATIONS.md — Code-Location Verification Punchlist

**Book 2 — CodePass ICC: Fire Inspector II (Exam 67), 2024 edition.**

This is a **documented-verification punchlist, not a finished fact sheet.** Every row below is a
code/reference-document **LOCATION** claim — which of the 2024 IFC, the 2024 IBC, or IFSTA *Fire
Inspection and Code Enforcement*, 9th edition, covers a concept, and roughly where. Each must be
confirmed against the actual 2024 IFC, 2024 IBC and IFSTA 9th edition (table of contents, index, or
a direct section read) before this book is published.

The book asserts **locations and topics only**. It never reproduces code text, and no row here
implies otherwise. Every row corresponds to one `[VERIFY]`-tagged keyed line in `manuscript/`
(plus one deliberately untagged scope claim, row-marked below), stripped from `manuscript-publish/`
by `strip_verify.py`. **A stripped tag is not a cleared claim.**

**Total rows: 550 · Cleared: 469 (Y) · Outstanding: 81 (N)**

---

## What was cleared, and the strict rule used — 2026-08-25

`CITATIONS-TO-VERIFY.md` records citations flagged by chapter authors together with the
controller's resolution. Only rows the controller marked **CONFIRMED** are cleared here. The
confirmed facts are:

| Confirmed fact | Evidence |
|---|---|
| **2024 IFC Ch. 9** = "Fire Protection and Life Safety Systems" | codes.iccsafe.org, 2024 IFC table of contents |
| **2024 IBC Ch. 7** = "Fire and Smoke Protection Features" (holds Sec. 705 exterior walls / fire separation distance / opening protection, and Sec. 714 penetrations, 715 joints, 716 opening protectives, 717 ducts and dampers) | codes.iccsafe.org, IBC2024P1 Ch. 7 |
| **2024 IFC Ch. 12** = "Energy Systems", containing Sec. 1203 Emergency and Standby Power Systems | codes.iccsafe.org, IFC2024P1 Pt03-Ch12-Sec1203 |
| **2024 IFC Sec. 109** = Inspections | ICC publishes `IFC2024P1-Pt01-Ch01-Sec109.2` titled "Inspections". **Confirmed at 109.2 only** — the parent Sec. 109 heading was not read, so cite conservatively |
| **Exam 67 scope includes height and area limitations** | Verbatim in ICC's Exam 67 content outline (Task 13 resolution) |

**The clearing rule was deliberately strict, and applied mechanically rather than by eye.** A row
was cleared **only if all** of the following held:

1. Every chapter/section token in the line is **code-prefixed** (`2024 IFC Ch. 9`), never bare
   (`Sec. 903`). A bare token cannot be attributed to a code with confidence, so any line
   containing one stays **N**.
2. Every such citation is in the confirmed set above.
3. The line contains **no section-level claim** beyond the confirmed Sec. 109 / Sec. 1203 — a line
   citing "2024 IFC Ch. 9 … at Sec. 903" stays **N**, because Ch. 9 is confirmed but Sec. 903 is not.
4. The line makes **no IFSTA claim** — no IFSTA location was verified, so every IFSTA row stays **N**.
5. No **joint `IFC/IBC Sec. NNN`** citation appears — the two codes diverge above Sec. 105, so a
   joint citation is never clearable as one row.

**Everything recorded in `CITATIONS-TO-VERIFY.md` as PLAUSIBLE-NOT-CONFIRMED stays N**, including:
2024 IFC Ch. 3 outdoor storage / site conditions · 2024 IFC Ch. 10 Group I-3 door locking and remote
release · 2024 IFC Ch. 50 vapour and gas detection (Ch. 53 and Ch. 57 also plausible) · 2024 IFC
Ch. 6 Sec. 606 mechanical refrigeration · and the whole Task-12 least-confident set (Ch. 3 powered
industrial truck charging, Ch. 6 vs Ch. 12 generator day tanks, Ch. 10 space under exit stairs,
Ch. 51 aerosols, Ch. 56 pyrotechnics, and the IFC Ch. 8 vs IBC Ch. 8 interior-finish boundary).
For those, `qa/citation_check.py` confirms the cited **chapter exists**; it cannot confirm the
chapter covers the topic claimed, and it does not check section-level claims at all.

**One resolution corrected the brief rather than the manuscript:** for rated-assembly integrity
(firestopping, dampers, opening protectives), the chapter author disagreed with the brief's IBC
Ch. 6 and cited IBC Ch. 7. The author was right — Ch. 7 holds the penetration, joint,
opening-protective and damper provisions; Ch. 6 is which construction types are permitted. Those
rows are cleared at chapter level.

**Appendix letters for fire flow and hydrant distribution are deliberately not stated anywhere in
the book** — appendix lettering is adoption-dependent and varies by jurisdiction. That is a correct
editorial decision, not a gap, and generates no row here.

## Second clearing pass — 2026-08-27

A further **293 rows** were cleared against `VERIFIED-LOCATIONS.md`, which records the 2024 IFC and
2024 IBC chapter maps and the Chapter 1 section map read from `codes.iccsafe.org` on 2026-08-25/27.
Only two kinds of claim were cleared:

1. **Chapter-level attributions** where the cited chapter's verified title is the claimed subject
   (or the attribution is one of the individually confirmed ones in that file's section D) — IFC
   Ch. 4, 5, 7, 8, 24, 32, 35, 51, 53, 57, 61, 80 · IBC Ch. 3, 4, 6, 7, 8, 10, 35 · IFC/IBC Ch. 10.
2. **Chapter 1 section attributions** matching the verified section map exactly — Sec. 104 duties
   and powers, Sec. 105 permits, IFC Sec. 106 / IBC Sec. 107 construction documents, IFC Sec. 107
   temporary structures, IFC Sec. 109 inspections, IFC Sec. 112 / IBC Sec. 113 means of appeals,
   IFC Sec. 113 / IBC Sec. 114 violations, IFC Sec. 114 stop work order.

Deliberately left **N**: every IFSTA row · every bare or sub-section number outside the Chapter 1
map (Sec. 304, 315, 408, 503–508, 602–603, 606, 705 except where section D names it, 901.5/.6/.7,
903.4, 904–907, 913, 1010) · every IFC Ch. 3 "general requirements" attribution · every IFC Ch. 6
attribution (refrigeration, commercial cooking, fuel-oil day tanks are not in that chapter's title
and were flagged least-confident) · every IFC Ch. 50 general-hazardous-materials attribution and
the cross-cutting hazmat topics that could equally sit in Ch. 50 (gas and vapour detection, spill
control and secondary containment, incompatible-material separation, quantity limits by area,
container marking) · IFC Ch. 10 Group I-3 / restraint door-locking and remote release, and space
under exit stairways · IFC Ch. 11 changed conditions · IBC Ch. 5 mezzanines · IFC Ch. 56
pyrotechnics · appendix-located material · and every row whose claim text carries no citation.

### Why rows still remain N

165 of 550 rows are outstanding. That is the expected state, not a defect: the verified reads
cover chapter titles and the Chapter 1 section map, so every deeper section-level attribution — and
every IFSTA location — remains an SME responsibility. Book 1 published with **0 of 844** rows cleared, and three
reference-metadata defects reached print as a result. This list exists so that does not repeat.

## Third clearing pass — chapter-attribution audit, 2026-08-27
Prompted by the Book 1 audit, which found 25 citations wrong in exactly this class. Every
remaining chapter-level attribution was re-read against the live 2024 section listings on
`codes.iccsafe.org` (Playwright; plain fetch returns 403). **81 further rows cleared, 8 of them
only after the citation itself was corrected.** Chapters read in full: IFC Ch. 1, 3, 6, 7, 10, 11,
24, 32, 50, 53, 56, 57, 61 · IBC Ch. 5, 6.

Defects found and fixed:

| Was | Now | Why the old one fails |
|---|---|---|
| IFC Ch. 9 -> emergency and standby power testing | **IFC Ch. 12** | Ch. 9 ends at Sec. 917; standby power is Sec. 1203, in Ch. 12 "Energy Systems" |
| IFC Ch. 11 -> changed conditions in existing buildings (x5) | **IFC Sec. 102.3** | Sec. 1101.1 scopes Ch. 11 to buildings built before code adoption and it carries no change-of-use provision; Sec. 102.3 is titled "Change of use or occupancy" |
| IFC Ch. 10 -> hold-open device integrity | **IFC Ch. 7** | Hold-open devices and closers are Sec. 705.2.3; Ch. 10 Sec. 1010 governs door operation for egress, not hold-open maintenance |
| IFC Ch. 3 -> confirming an opening still closes | **IFC Ch. 7** | Ch. 3 (Sec. 301-322) has no opening-protective provision; door and window opening protectives are Ch. 7 Sec. 705 |
| IFC Ch. 6 Sec. 606 -> mechanical refrigeration (x2) | **Sec. 608** | In the 2024 IFC, Sec. 606 is "Commercial Cooking Equipment and Systems"; mechanical refrigeration renumbered to Sec. 608. Sec. 606 is the 2021 number |
| IFC Ch. 3 "general precautions against fire" (x3) | **"general requirements"** | Stale 2021 chapter title; the 2024 IFC Ch. 3 is titled "General Requirements" |

Counter-intuitive attributions **confirmed correct and left alone**: IFC Ch. 6 "Building Services
and Systems" really does hold mechanical refrigeration (Sec. 608), commercial cooking (Sec. 606-607)
and fuel oil storage (Sec. 605.4) · IFC Ch. 3 "General Requirements" really is the home for
combustible waste (Sec. 304), powered industrial trucks (Sec. 309) and outdoor storage (Sec. 315.4,
315.7) · IFC Ch. 50 carries its **own** standby-power requirement for hazardous materials at
Sec. 5004.7 and Sec. 5005.1.5, so the Ch. 50 emergency-exhaust power rows are right and were not
changed to Ch. 12.

### Deliberately left N after this pass
Every IFSTA row (the 9th edition has still never been consulted) · every Sec. 104 "records"
attribution (Sec. 104 is confirmed as duties and powers, not records) · IFC Sec. 109 claims
worded beyond "inspections" · IFC Ch. 57 vapour detection in a **process area** (Ch. 57 carries
vapour detection only for tank vaults, Sec. 5704.2.8.10-.11; the general provision is Ch. 50
Sec. 5001.3.3.8 — plausible either way, so not cleared and not changed) · IFC Ch. 6 machinery-room
enclosure integrity (referred out to the IMC, not stated in Ch. 6) · IBC Ch. 5 mezzanine
**occupant load** (Sec. 505 covers mezzanine use and egress; occupant load is Ch. 10 Sec. 1004.2.2)
· appendix-located material · rows whose claim text carries no citation.

---

## Rows

| # | File | Line | Item | Claim (location + topic) | Cleared (Y/N) |
|---|------|------|------|---------------------------|---------------|
| 1 | 02-evaluation-mindset.md | 73 | — | … to. You do not need to already have that maximum memorized to reason correctly here — the applicable standard for fire-protection-system design and installation is addressed within 2024 IFC Chapter 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 2 | 03-domain01-admin.md | 900 | Q1 | 2024 IFC Sec. 104 -> duties of the fire code official, including notification of responsible parties | N |
| 3 | 03-domain01-admin.md | 902 | Q2 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> closing-conference and plain-language practice | N |
| 4 | 03-domain01-admin.md | 904 | Q3 | 2024 IFC Sec. 104 -> duties and powers of the fire code official | **Y** — Sec. 104 = duties and powers of the code official in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 5 | 03-domain01-admin.md | 906 | Q4 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> communicating findings to occupants and responsible parties | N |
| 6 | 03-domain01-admin.md | 908 | Q5 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> closing-conference practice and prioritising findings | N |
| 7 | 03-domain01-admin.md | 910 | Q6 | 2024 IFC Ch. 32 -> high-piled combustible storage, clearance to sprinkler deflectors | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 8 | 03-domain01-admin.md | 912 | Q7 | 2024 IFC Ch. 9 -> occupant notification, and Ch. 4 -> staff duties during emergencies | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" and IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 9 | 03-domain01-admin.md | 914 | Q8 | 2024 IFC Sec. 104 -> records of the fire code official | N |
| 10 | 03-domain01-admin.md | 916 | Q9 | 2024 IFC Sec. 105 -> operational permits and conditions of issuance | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 11 | 03-domain01-admin.md | 918 | Q10 | 2024 IFC Sec. 105 -> operational permits, and Ch. 53 -> compressed gases | **Y** — 2024 IFC Sec. 105 = Permits; IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC) |
| 12 | 03-domain01-admin.md | 920 | Q11 | 2024 IFC Sec. 104 -> records maintained by the fire code official | N |
| 13 | 03-domain01-admin.md | 922 | Q12 | 2024 IFC Ch. 10 -> occupant load and posting of occupant load | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 14 | 03-domain01-admin.md | 924 | Q13 | 2024 IFC Ch. 6 -> refrigeration systems, and Sec. 106 -> construction documents (IBC Sec. 107) | N |
| 15 | 03-domain01-admin.md | 926 | Q14 | Ch. 10 -> occupant load posting | **Y** — Sec. 104 = duties and powers of the code official (VERIFIED-LOCATIONS.md sec. C); occupant-load posting is 2024 IFC Sec. 1004.9, in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 16 | 03-domain01-admin.md | 928 | Q15 | 2024 IFC Sec. 104 -> records and reports of the fire code official | N |
| 17 | 03-domain01-admin.md | 930 | Q16 | 2024 IFC Sec. 106 -> construction documents and approved plans (IBC Sec. 107) | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 18 | 03-domain01-admin.md | 932 | Q17 | 2024 IFC Ch. 9 -> acceptance testing of fire protection systems | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 19 | 03-domain01-admin.md | 934 | Q18 | 2024 IFC Sec. 113 -> violations and notices of violation (IBC Sec. 114) | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 20 | 03-domain01-admin.md | 936 | Q19 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> objective report writing | N |
| 21 | 03-domain01-admin.md | 938 | Q20 | 2024 IFC Ch. 9 -> portable fire extinguishers, and Sec. 104 -> inspection records | N |
| 22 | 03-domain01-admin.md | 940 | Q21 | 2024 IFC Ch. 9 -> foam fire protection systems and approved design documentation | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 23 | 03-domain01-admin.md | 942 | Q22 | 2024 IFC Sec. 101 and Sec. 102 -> scope, applicability and adopted edition | N |
| 24 | 03-domain01-admin.md | 944 | Q23 | 2024 IFC Ch. 80 -> referenced standards (IBC Ch. 35) | **Y** — IFC Ch. 80 = "Referenced Standards"; IBC Ch. 35 = "Referenced Standards" (codes.iccsafe.org, 2024 IFC and IBC TOCs) |
| 25 | 03-domain01-admin.md | 946 | Q24 | 2024 IFC Sec. 104 -> alternative materials, methods and equipment | N |
| 26 | 03-domain01-admin.md | 948 | Q25 | 2024 IFC Sec. 102 -> applicability and conflicting provisions (IBC Sec. 102) | N |
| 27 | 03-domain01-admin.md | 950 | Q26 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> inspection procedure and closing conferences | N |
| 28 | 03-domain01-admin.md | 952 | Q27 | 2024 IFC Ch. 9 -> fire protection systems acceptance, and Ch. 80 -> referenced standards | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems"; IFC Ch. 80 = "Referenced Standards" (codes.iccsafe.org, 2024 IFC TOC) |
| 29 | 03-domain01-admin.md | 954 | Q28 | 2024 IBC Sec. 102 -> applicability | N |
| 30 | 03-domain01-admin.md | 956 | Q29 | 2024 IFC Sec. 105 -> operational permits, conditions and amendments | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 31 | 03-domain01-admin.md | 958 | Q30 | 2024 IFC Sec. 105 -> permits, and Sec. 107 -> temporary structures and uses | **Y** — 2024 IFC Sec. 105 = Permits and 2024 IFC Sec. 107 = Temporary structures (codes.iccsafe.org) |
| 32 | 03-domain01-admin.md | 960 | Q31 | 2024 IFC Sec. 105 -> permits and Sec. 106 -> construction documents and amended construction documents (IBC Sec. 107) | **Y** — 2024 IFC Sec. 105 = Permits; construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 33 | 03-domain01-admin.md | 962 | Q32 | 2024 IFC Sec. 105 -> permit expiration and renewal | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 34 | 03-domain01-admin.md | 964 | Q33 | Sec. 106 -> construction documents (IBC Sec. 107) | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 35 | 03-domain01-admin.md | 966 | Q34 | 2024 IFC Sec. 105 -> construction permits for fire protection system alterations | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 36 | 03-domain01-admin.md | 968 | Q35 | 2024 IFC Sec. 105 -> operational permits, and Ch. 56 -> pyrotechnics before an audience | N |
| 37 | 03-domain01-admin.md | 970 | Q36 | Ch. 9 -> acceptance test documentation | N |
| 38 | 03-domain01-admin.md | 972 | Q37 | 2024 IFC Sec. 104 -> maintenance of inspection and permit records | N |
| 39 | 03-domain01-admin.md | 974 | Q38 | 2024 IFC Sec. 104 -> records of the fire code official | N |
| 40 | 03-domain01-admin.md | 976 | Q39 | 2024 IFC Sec. 104 -> inspection records and their maintenance | N |
| 41 | 03-domain01-admin.md | 978 | Q40 | 2024 IFC Sec. 113 -> notices of violation and service (IBC Sec. 114) | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 42 | 03-domain01-admin.md | 980 | Q41 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> photographic documentation practice | N |
| 43 | 03-domain01-admin.md | 982 | Q42 | 2024 IFC Sec. 104 -> retention of departmental records | N |
| 44 | 03-domain01-admin.md | 984 | Q43 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 45 | 03-domain01-admin.md | 986 | Q44 | Ch. 10 -> obstruction of means of egress | **Y** — Sec. 109 = Inspections (VERIFIED-LOCATIONS.md sec. C); obstruction of the means of egress is 2024 IFC Sec. 1032.3, in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 46 | 03-domain01-admin.md | 988 | Q45 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 47 | 03-domain01-admin.md | 990 | Q46 | Sec. 104 -> records of complaints and findings | N |
| 48 | 03-domain01-admin.md | 992 | Q47 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 49 | 03-domain01-admin.md | 994 | Q48 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 50 | 03-domain01-admin.md | 996 | Q49 | Ch. 57 -> flammable liquid storage | **Y** — Sec. 104 = duties and powers of the code official (VERIFIED-LOCATIONS.md sec. C); IFC Ch. 57 Sec. 5704 = "Storage" of flammable and combustible liquids (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 51 | 03-domain01-admin.md | 998 | Q50 | Sec. 113 -> violations (IBC Sec. 113 and 114) | **Y** — means of appeals = IFC Sec. 112 / IBC Sec. 113 and violations = IFC Sec. 113 / IBC Sec. 114, paired in that order (codes.iccsafe.org) |
| 52 | 03-domain01-admin.md | 1000 | Q51 | 2024 IFC Sec. 112 -> means of appeals and the limits of the board's authority (IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 53 | 03-domain01-admin.md | 1002 | Q52 | 2024 IFC Sec. 112 -> means of appeals and written submissions (IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 54 | 03-domain01-admin.md | 1004 | Q53 | 2024 IFC Sec. 112 -> means of appeals, filing and hearing (IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 55 | 03-domain01-admin.md | 1006 | Q54 | 2024 IFC Sec. 112 -> means of appeals and modifications granted on appeal (IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 56 | 03-domain01-admin.md | 1008 | Q55 | 2024 IFC Sec. 112 -> means of appeals, application for appeal (IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 57 | 03-domain01-admin.md | 1010 | Q56 | 2024 IFC Sec. 112 -> means of appeals and Sec. 113 -> violations (IBC Sec. 113 and Sec. 114 respectively) | **Y** — means of appeals = IFC Sec. 112 / IBC Sec. 113 and violations = IFC Sec. 113 / IBC Sec. 114, paired in that order (codes.iccsafe.org) |
| 58 | 03-domain01-admin.md | 1012 | Q57 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> testimony and use of contemporaneous records | N |
| 59 | 03-domain01-admin.md | 1014 | Q58 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> scope of inspector testimony | N |
| 60 | 03-domain01-admin.md | 1016 | Q59 | Sec. 112 -> means of appeals (IBC Sec. 114 and 113) | **Y** — means of appeals = IFC Sec. 112 / IBC Sec. 113 and violations = IFC Sec. 113 / IBC Sec. 114, paired in that order (codes.iccsafe.org) |
| 61 | 03-domain01-admin.md | 1018 | Q60 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> accuracy of evidence and testimony | N |
| 62 | 03-domain01-admin.md | 1020 | Q61 | Sec. 113 -> violations (IBC Sec. 114) | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 63 | 03-domain01-admin.md | 1022 | Q62 | IFSTA 9th ed. -> testimony within qualifications | N |
| 64 | 03-domain01-admin.md | 1024 | Q63 | IFSTA Fire Inspection and Code Enforcement, 9th ed. -> records testimony and personal knowledge | N |
| 65 | 03-domain01-admin.md | 1026 | Q64 | Ch. 9 -> acceptance testing | N |
| 66 | 03-domain01-admin.md | 1028 | Q65 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 67 | 03-domain01-admin.md | 1030 | Q66 | Sec. 109 -> inspections (IBC Sec. 114) | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114; 2024 IFC Sec. 109 = Inspections (IFC2024P1-Pt01-Ch01-Sec109.2) |
| 68 | 03-domain01-admin.md | 1032 | Q67 | Ch. 4 -> emergency planning and drills | **Y** — Sec. 109 = Inspections (VERIFIED-LOCATIONS.md sec. C); IFC Ch. 4 = "Emergency Planning and Preparedness" (VERIFIED-LOCATIONS.md sec. D) |
| 69 | 03-domain01-admin.md | 1034 | Q68 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 70 | 03-domain01-admin.md | 1036 | Q69 | Sec. 104 -> duties of the fire code official | **Y** — Sec. 104 = duties and powers of the code official in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 71 | 03-domain01-admin.md | 1038 | Q70 | Sec. 109 -> inspections | **Y** — 2024 IFC Sec. 109 = Inspections (ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 "Inspections"); the 2024 IBC puts FEES at Sec. 109 |
| 72 | 04-domain02a-egress-construction.md | 303 | Q1 | 2024 IFC Ch. 10 -> means-of-egress capacity and obstruction during occupied use | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 73 | 04-domain02a-egress-construction.md | 305 | Q2 | 2024 IFC Ch. 10 -> exit capacity during assembly-use events | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 74 | 04-domain02a-egress-construction.md | 307 | Q3 | 2024 IBC Ch. 10 -> exit stairway capacity and redundancy | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 75 | 04-domain02a-egress-construction.md | 309 | Q4 | 2024 IFC Ch. 10 -> exit access obstruction in an assembly space | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 76 | 04-domain02a-egress-construction.md | 311 | Q5 | 2024 IFC Ch. 10 -> egress-capacity obstruction by stored or parked equipment | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 77 | 04-domain02a-egress-construction.md | 313 | Q6 | 2024 IFC Ch. 10 -> exit capacity affected by retail displays | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 78 | 04-domain02a-egress-construction.md | 315 | Q7 | 2024 IBC Ch. 10 -> exit enclosure width versus improper storage | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 79 | 04-domain02a-egress-construction.md | 317 | Q8 | 2024 IBC Ch. 10 -> corridor capacity affected by later fixtures | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 80 | 04-domain02a-egress-construction.md | 319 | Q9 | 2024 IFC Ch. 10 -> exit-access aisle capacity in a manufacturing occupancy | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 81 | 04-domain02a-egress-construction.md | 321 | Q10 | 2024 IBC Ch. 10 -> exit-access travel distance | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 82 | 04-domain02a-egress-construction.md | 323 | Q11 | 2024 IBC Ch. 10 -> travel distance affected by storage relocation | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 83 | 04-domain02a-egress-construction.md | 325 | Q12 | 2024 IFC Ch. 10 -> travel distance and aisle obstruction | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 84 | 04-domain02a-egress-construction.md | 327 | Q13 | 2024 IFC Ch. 10 -> convergence of egress routes and combined capacity | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 85 | 04-domain02a-egress-construction.md | 329 | Q14 | 2024 IBC Ch. 10 -> shared corridor capacity across combined occupant loads | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 86 | 04-domain02a-egress-construction.md | 331 | Q15 | 2024 IFC Ch. 10 -> exit-access obstruction by fixed process equipment | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 87 | 04-domain02a-egress-construction.md | 333 | Q16 | 2024 IFC Ch. 10 -> witnessed acceptance testing of locking hardware | **Y** — special locking arrangements and their release criteria are 2024 IFC Sec. 1010.2, in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 88 | 04-domain02a-egress-construction.md | 335 | Q17 | 2024 IFC Ch. 7 -> door hardware and hold-open device integrity | **Y** — CORRECTED Ch. 10 -> Ch. 7. Hold-open devices and closers are 2024 IFC Sec. 705.2.3, in Ch. 7 "Fire and Smoke Protection Features"; Ch. 10 "Means of Egress" Sec. 1010 governs door operation for egress, not hold-open device maintenance (codes.iccsafe.org, IFC2024P1 Ch. 7 and Ch. 10) |
| 89 | 04-domain02a-egress-construction.md | 337 | Q18 | 2024 IFC Ch. 10 -> locking arrangements in a patient-care occupancy | **Y** — 2024 IFC Sec. 1010.2.13 = "Controlled egress doors in Groups I-1 and I-2", in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 90 | 04-domain02a-egress-construction.md | 339 | Q19 | 2024 IBC Ch. 10 -> number and remoteness of required exits | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 91 | 04-domain02a-egress-construction.md | 341 | Q20 | 2024 IFC Ch. 10 -> corridor capacity during a temporary operational surge | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 92 | 04-domain02a-egress-construction.md | 343 | Q21 | 2024 IBC Ch. 10 -> protected enclosure integrity for exit stairways | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 93 | 04-domain02a-egress-construction.md | 345 | Q22 | 2024 IBC Ch. 6 -> field consistency with a recorded Type I classification | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 94 | 04-domain02a-egress-construction.md | 347 | Q23 | 2024 IBC Ch. 6 -> distinguishing construction types by material basis | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 95 | 04-domain02a-egress-construction.md | 349 | Q24 | 2024 IBC Ch. 6 -> classification of additions relative to the original building | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 96 | 04-domain02a-egress-construction.md | 351 | Q25 | 2024 IBC Ch. 6 -> heavy-timber framing versus noncombustible classification | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 97 | 04-domain02a-egress-construction.md | 353 | Q26 | 2024 IBC Ch. 6 -> structural material consistency independent of fire suppression | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 98 | 04-domain02a-egress-construction.md | 355 | Q27 | 2024 IBC Ch. 6 -> evaluating composite exterior wall assemblies | **Y** — construction classification and the noncombustible-material basis for Types I and II are 2024 IBC Sec. 602.2 and Sec. 603 "Combustible Material in Types I and II Construction", both in Ch. 6 (codes.iccsafe.org, IBC2024P1 Ch. 6) |
| 99 | 04-domain02a-egress-construction.md | 357 | Q28 | 2024 IBC Ch. 7 -> opening protective ratings versus approved documentation | **Y** — opening protectives = IBC Sec. 716, within Ch. 7 "Fire and Smoke Protection Features" (codes.iccsafe.org/s/IBC2024P1/chapter-7-fire-and-smoke-protection-features/IBC2024P1-Ch07-Sec716) |
| 100 | 04-domain02a-egress-construction.md | 359 | Q29 | 2024 IBC Ch. 7 -> field verification of rated wall continuity | **Y** — fire partitions = IBC Sec. 708, within Ch. 7; continuity/penetration/joint/opening provisions (Sec. 714-716) also sit in Ch. 7 (codes.iccsafe.org) |
| 101 | 04-domain02a-egress-construction.md | 361 | Q30 | 2024 IBC Ch. 6 -> re-evaluation of construction type after renovation | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 102 | 04-domain02a-egress-construction.md | 363 | Q31 | 2024 IBC Ch. 7 -> opening protective function versus improvised hold-open methods | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 103 | 04-domain02a-egress-construction.md | 365 | Q32 | 2024 IBC Ch. 7 -> fire wall opening protection versus approved documentation | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 104 | 04-domain02a-egress-construction.md | 367 | Q33 | 2024 IBC Ch. 7 -> firestopping of later utility penetrations through rated assemblies | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 105 | 04-domain02a-egress-construction.md | 369 | Q34 | 2024 IBC Ch. 7 -> access verification for concealed fire-resistance-rated components | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 106 | 04-domain02a-egress-construction.md | 371 | Q35 | 2024 IBC Ch. 7 -> penetration sealing in rated floor/ceiling assemblies | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 107 | 05-domain02b-readiness-flow-planning.md | 439 | Q1 | 2024 IFC Ch. 9 -> impairment of fire protection systems | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 108 | 05-domain02b-readiness-flow-planning.md | 441 | Q2 | 2024 IFC Ch. 9 -> fire pump and water supply readiness | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 109 | 05-domain02b-readiness-flow-planning.md | 443 | Q3 | 2024 IFC Ch. 9 -> standpipe system serviceability | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 110 | 05-domain02b-readiness-flow-planning.md | 445 | Q4 | 2024 IFC Ch. 9 -> sprinkler inspection interval currency | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 111 | 05-domain02b-readiness-flow-planning.md | 447 | Q5 | 2024 IFC Ch. 9 -> portable fire extinguisher maintenance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 112 | 05-domain02b-readiness-flow-planning.md | 449 | Q6 | 2024 IFC Ch. 9 -> fire department connection condition | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 113 | 05-domain02b-readiness-flow-planning.md | 451 | Q7 | 2024 IFC Ch. 9 -> fire alarm system supervisory status | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 114 | 05-domain02b-readiness-flow-planning.md | 453 | Q8 | 2024 IFC Ch. 9 -> out-of-service system procedure | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 115 | 05-domain02b-readiness-flow-planning.md | 455 | Q9 | 2024 IFC Ch. 9 -> special hazard suppression system readiness | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 116 | 05-domain02b-readiness-flow-planning.md | 457 | Q10 | 2024 IFC Ch. 9 -> commercial kitchen hood suppression readiness | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 117 | 05-domain02b-readiness-flow-planning.md | 459 | Q11 | 2024 IFC Ch. 9 -> fire alarm device deactivation | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 118 | 05-domain02b-readiness-flow-planning.md | 461 | Q12 | 2024 IFC Ch. 9 -> emergency and standby power system testing | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 119 | 05-domain02b-readiness-flow-planning.md | 463 | Q13 | 2024 IFC Ch. 9 -> life safety system functional testing | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 120 | 05-domain02b-readiness-flow-planning.md | 465 | Q14 | 2024 IFC Ch. 9 -> emergency illumination testing | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 121 | 05-domain02b-readiness-flow-planning.md | 467 | Q15 | 2024 IFC Ch. 9 -> hazardous detection and notification readiness | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 122 | 05-domain02b-readiness-flow-planning.md | 469 | Q16 | 2024 IFC Ch. 9 -> sprinkler control valve operability | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 123 | 05-domain02b-readiness-flow-planning.md | 471 | Q17 | 2024 IFC Ch. 9 -> extinguisher rating and hazard matching | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 124 | 05-domain02b-readiness-flow-planning.md | 473 | Q18 | 2024 IFC Ch. 9 -> central station monitoring verification | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 125 | 05-domain02b-readiness-flow-planning.md | 475 | Q19 | 2024 IFC Ch. 9 -> smoke and heat vent release hardware | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 126 | 05-domain02b-readiness-flow-planning.md | 477 | Q20 | 2024 IFC Ch. 9 -> dry-pipe system supervisory alarms | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 127 | 05-domain02b-readiness-flow-planning.md | 479 | Q21 | 2024 IFC Ch. 9 -> mechanical exhaust system readiness | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 128 | 05-domain02b-readiness-flow-planning.md | 481 | Q22 | 2024 IFC Ch. 5 -> fire apparatus access road obstruction | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 129 | 05-domain02b-readiness-flow-planning.md | 483 | Q23 | 2024 IFC Ch. 5 -> emergency key box currency | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 130 | 05-domain02b-readiness-flow-planning.md | 485 | Q24 | 2024 IFC Ch. 5 -> premises identification visibility | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 131 | 05-domain02b-readiness-flow-planning.md | 487 | Q25 | 2024 IFC Ch. 5 -> gated emergency access provisions | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 132 | 05-domain02b-readiness-flow-planning.md | 489 | Q26 | 2024 IFC Ch. 5 -> fire apparatus access road geometry | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 133 | 05-domain02b-readiness-flow-planning.md | 491 | Q27 | 2024 IFC Ch. 5 -> all-weather access road surface | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 134 | 05-domain02b-readiness-flow-planning.md | 493 | Q28 | 2024 IFC Ch. 5 -> dead-end access road turnaround | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 135 | 05-domain02b-readiness-flow-planning.md | 495 | Q29 | 2024 IFC Ch. 5 -> fire flow test interpretation | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 136 | 05-domain02b-readiness-flow-planning.md | 497 | Q30 | 2024 IFC Ch. 5 -> fire pump water supply adequacy | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 137 | 05-domain02b-readiness-flow-planning.md | 499 | Q31 | 2024 IFC Ch. 5 -> flow test representativeness | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 138 | 05-domain02b-readiness-flow-planning.md | 501 | Q32 | 2024 IFC Ch. 5 -> water supply trend comparison | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 139 | 05-domain02b-readiness-flow-planning.md | 503 | Q33 | 2024 IFC Ch. 5 -> multi-hydrant flow test interpretation | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 140 | 05-domain02b-readiness-flow-planning.md | 505 | Q34 | 2024 IFC Ch. 5 -> design-flow verification | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 141 | 05-domain02b-readiness-flow-planning.md | 507 | Q35 | 2024 IFC Ch. 5 -> flow test timing and representativeness | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 142 | 05-domain02b-readiness-flow-planning.md | 509 | Q36 | 2024 IFC Ch. 5 -> flow test equipment validity | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 143 | 05-domain02b-readiness-flow-planning.md | 511 | Q37 | 2024 IFC Ch. 5 -> sustained-duration water supply | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 144 | 05-domain02b-readiness-flow-planning.md | 513 | Q38 | 2024 IFC Ch. 5 -> partial-demand flow test interpretation | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 145 | 05-domain02b-readiness-flow-planning.md | 515 | Q39 | 2024 IFC Ch. 5 -> incremental flow test interpretation | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 146 | 05-domain02b-readiness-flow-planning.md | 517 | Q40 | 2024 IFC Ch. 5 -> flow test hydrant condition | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 147 | 05-domain02b-readiness-flow-planning.md | 519 | Q41 | 2024 IFC Ch. 5 -> shared water supply limitation | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 148 | 05-domain02b-readiness-flow-planning.md | 521 | Q42 | 2024 IFC Ch. 5 -> ESFR design-flow verification | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 149 | 05-domain02b-readiness-flow-planning.md | 523 | Q43 | 2024 IFC Ch. 4 -> fire safety and evacuation plan adequacy | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 150 | 05-domain02b-readiness-flow-planning.md | 525 | Q44 | 2024 IFC Ch. 4 -> evacuation route designation | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 151 | 05-domain02b-readiness-flow-planning.md | 527 | Q45 | 2024 IFC Ch. 4 -> fire and evacuation drill adequacy | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 152 | 05-domain02b-readiness-flow-planning.md | 529 | Q46 | 2024 IFC Ch. 4 -> emergency plan staff responsibility assignment | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 153 | 05-domain02b-readiness-flow-planning.md | 531 | Q47 | 2024 IFC Ch. 4 -> high-rise evacuation strategy | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 154 | 05-domain02b-readiness-flow-planning.md | 533 | Q48 | 2024 IFC Ch. 4 -> hazardous occupancy emergency plan scope | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 155 | 05-domain02b-readiness-flow-planning.md | 535 | Q49 | 2024 IFC Ch. 4 -> emergency plan responsibility assignment | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 156 | 05-domain02b-readiness-flow-planning.md | 537 | Q50 | 2024 IFC Ch. 4 -> evacuation drill accountability procedure | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 157 | 05-domain02b-readiness-flow-planning.md | 539 | Q51 | 2024 IFC Ch. 4 -> hazardous materials emergency response procedure | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 158 | 05-domain02b-readiness-flow-planning.md | 541 | Q52 | 2024 IFC Ch. 4 -> occupant evacuation assistance planning | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 159 | 05-domain02b-readiness-flow-planning.md | 543 | Q53 | 2024 IFC Ch. 4 -> emergency notification procedure adherence | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 160 | 05-domain02b-readiness-flow-planning.md | 545 | Q54 | 2024 IFC Ch. 4 -> mixed-use occupancy emergency plan scope | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 161 | 05-domain02b-readiness-flow-planning.md | 547 | Q55 | 2024 IFC Ch. 4 -> assembly point designation | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 162 | 05-domain02b-readiness-flow-planning.md | 549 | Q56 | 2024 IFC Ch. 4 -> detention facility lockdown emergency procedure | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 163 | 06-domain02c-acceptance-testing.md | 445 | Q1 | 2024 IFC Ch. 9 -> automatic sprinkler system installation and acceptance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 164 | 06-domain02c-acceptance-testing.md | 447 | Q2 | 2024 IFC Ch. 9 -> standpipe system hose connections and outfitting | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 165 | 06-domain02c-acceptance-testing.md | 449 | Q3 | 2024 IFC Ch. 7 -> opening protectives in fire-resistance-rated construction | **Y** — IFC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, 2024 IFC TOC) |
| 166 | 06-domain02c-acceptance-testing.md | 451 | Q4 | 2024 IFC Ch. 10 -> egress width determined by occupant load served | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 167 | 06-domain02c-acceptance-testing.md | 453 | Q5 | 2024 IFC Ch. 9 -> fire pumps and water supply for fire protection systems | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 168 | 06-domain02c-acceptance-testing.md | 455 | Q6 | 2024 IFC Ch. 9 -> fire detection and alarm device selection | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 169 | 06-domain02c-acceptance-testing.md | 457 | Q7 | 2024 IFC Ch. 7 -> continuity of shaft enclosures and firestopping of penetrations | **Y** — IFC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, 2024 IFC TOC) |
| 170 | 06-domain02c-acceptance-testing.md | 459 | Q8 | 2024 IFC Ch. 1, Sec. 106 -> construction documents and approved-plan revisions | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 171 | 06-domain02c-acceptance-testing.md | 461 | Q9 | 2024 IFC Ch. 9 -> sprinkler design density and head layout | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 172 | 06-domain02c-acceptance-testing.md | 463 | Q10 | 2024 IFC Ch. 9 -> standpipe system sizing and hydraulic design | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 173 | 06-domain02c-acceptance-testing.md | 465 | Q11 | 2024 IFC Ch. 24 -> spray finishing operations and manual actuation of suppression | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 174 | 06-domain02c-acceptance-testing.md | 467 | Q12 | 2024 IFC Ch. 10 -> exit access travel distance | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 175 | 06-domain02c-acceptance-testing.md | 469 | Q13 | 2024 IFC Ch. 9 -> sprinkler protection in Group I-3 occupancies | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 176 | 06-domain02c-acceptance-testing.md | 471 | Q14 | 2024 IFC Ch. 9 -> residential sprinkler coverage within dwelling units | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 177 | 06-domain02c-acceptance-testing.md | 473 | Q15 | 2024 IFC Ch. 9 -> standpipe acceptance testing and flow verification | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 178 | 06-domain02c-acceptance-testing.md | 475 | Q16 | 2024 IFC Ch. 9 -> supervision of fire protection system control valves | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 179 | 06-domain02c-acceptance-testing.md | 477 | Q17 | 2024 IFC Ch. 9 -> foam-water fire protection systems | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 180 | 06-domain02c-acceptance-testing.md | 479 | Q18 | 2024 IFC Ch. 50 -> gas detection systems serving hazardous materials areas | **Y** — detection of gas or vapor release is 2024 IFC Sec. 5001.3.3.8, in Ch. 50 "Hazardous Materials — General Provisions" (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 181 | 06-domain02c-acceptance-testing.md | 481 | Q19 | 2024 IFC Ch. 12 -> emergency and standby power systems | **Y** — IFC Ch. 12 "Energy Systems" contains Sec. 1203 Emergency and Standby Power (codes.iccsafe.org, IFC2024P1 Pt03-Ch12-Sec1203) |
| 182 | 06-domain02c-acceptance-testing.md | 483 | Q20 | 2024 IFC Ch. 9 -> sprinkler control valve location and accessibility | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 183 | 06-domain02c-acceptance-testing.md | 485 | Q21 | 2024 IFC Ch. 9 -> alarm system annunciation and zoning | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 184 | 06-domain02c-acceptance-testing.md | 487 | Q22 | 2024 IFC Ch. 10 -> door locking and remote release arrangements in Group I-3 | **Y** — 2024 IFC Sec. 1010.2.15 = "Locking arrangements in buildings within correctional facilities", in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 185 | 06-domain02c-acceptance-testing.md | 489 | Q23 | 2024 IFC Ch. 7 -> automatic-closing door assemblies and hold-open devices | **Y** — IFC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, 2024 IFC TOC) |
| 186 | 06-domain02c-acceptance-testing.md | 491 | Q24 | 2024 IFC Ch. 9 -> portable fire extinguisher placement and distribution | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 187 | 06-domain02c-acceptance-testing.md | 493 | Q25 | 2024 IFC Ch. 10 -> exit access travel distance | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 188 | 06-domain02c-acceptance-testing.md | 495 | Q26 | 2024 IFC Ch. 6 -> refrigeration machinery room detection | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 189 | 06-domain02c-acceptance-testing.md | 497 | Q27 | 2024 IFC Ch. 6 -> refrigeration machinery room emergency ventilation | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 190 | 06-domain02c-acceptance-testing.md | 499 | Q28 | 2024 IFC Ch. 10 -> stairway width and handrail projections | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 191 | 07-domain02d-exposures.md | 98 | — | opening protection relative to fire separation distance | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features"; Sec. 705 Exterior Walls carries fire separation distance and Table 705.9 opening protection (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 192 | 07-domain02d-exposures.md | 103 | — |  | N |
| 193 | 07-domain02d-exposures.md | 108 | — | with fire separation distance | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features"; Sec. 705 Exterior Walls carries fire separation distance and Table 705.9 opening protection (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 194 | 07-domain02d-exposures.md | 113 | — |  | N |
| 195 | 07-domain02d-exposures.md | 118 | — |  | N |
| 196 | 07-domain02d-exposures.md | 123 | — | fire separation distance for new construction | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features"; Sec. 705 Exterior Walls carries fire separation distance and Table 705.9 opening protection (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 197 | 07-domain02d-exposures.md | 128 | — | opening protectives and outdoor storage conditions | N |
| 198 | 08-domain03-occupancies.md | 628 | Q1 | 2024 IBC Ch. 3 -> occupancy classification, 2024 IFC Sec. 102.3 -> change of use or occupancy | **Y** — CORRECTED Ch. 11 -> Sec. 102.3. IFC Ch. 11 Sec. 1101.1 scopes that chapter to buildings constructed prior to code adoption and carries no change-of-use provision; Sec. 102.3 is titled "Change of use or occupancy". IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, IFC2024P1 Ch. 1 and Ch. 11) |
| 199 | 08-domain03-occupancies.md | 630 | Q2 | 2024 IBC Ch. 3 -> buildings containing more than one use | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 200 | 08-domain03-occupancies.md | 632 | Q3 | 2024 IBC Ch. 3 -> occupancy classification | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 201 | 08-domain03-occupancies.md | 634 | Q4 | 2024 IBC Ch. 3 and Ch. 4 -> classification and special provisions for hazardous production | N |
| 202 | 08-domain03-occupancies.md | 636 | Q5 | 2024 IFC Sec. 102.3 -> change of use or occupancy | **Y** — CORRECTED Ch. 11 -> Sec. 102.3, same evidence as row 198 |
| 203 | 08-domain03-occupancies.md | 638 | Q6 | 2024 IBC Ch. 3 -> occupancy classification | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 204 | 08-domain03-occupancies.md | 640 | Q7 | 2024 IBC Ch. 3 -> occupancy classification | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 205 | 08-domain03-occupancies.md | 642 | Q8 | 2024 IBC Ch. 3 -> residential group distinctions | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 206 | 08-domain03-occupancies.md | 644 | Q9 | 2024 IFC Sec. 102.3 -> change of use or occupancy | **Y** — CORRECTED Ch. 11 -> Sec. 102.3, same evidence as row 198 |
| 207 | 08-domain03-occupancies.md | 646 | Q10 | 2024 IBC Ch. 4 -> special provisions for detention occupancies | **Y** — IBC Ch. 4 = "Special Detailed Requirements Based on Occupancy" (codes.iccsafe.org, 2024 IBC TOC) |
| 208 | 08-domain03-occupancies.md | 648 | Q11 | 2024 IBC Ch. 3 -> classification and incidental uses | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 209 | 08-domain03-occupancies.md | 650 | Q12 | 2024 IBC Ch. 3 -> occupancy classification | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 210 | 08-domain03-occupancies.md | 652 | Q13 | 2024 IBC Ch. 3 -> classification of buildings with more than one use | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 211 | 08-domain03-occupancies.md | 654 | Q14 | 2024 IFC Ch. 50 -> hazardous materials general provisions, with 2024 IBC Ch. 3 -> classification | **Y** — IFC Ch. 50 = hazardous materials general provisions (Sec. 5001-5005); IBC Ch. 3 = occupancy classification per VERIFIED-LOCATIONS.md sec. D (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 212 | 08-domain03-occupancies.md | 656 | Q15 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 213 | 08-domain03-occupancies.md | 658 | Q16 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 214 | 08-domain03-occupancies.md | 660 | Q17 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 215 | 08-domain03-occupancies.md | 662 | Q18 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 216 | 08-domain03-occupancies.md | 664 | Q19 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 217 | 08-domain03-occupancies.md | 666 | Q20 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 218 | 08-domain03-occupancies.md | 668 | Q21 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 219 | 08-domain03-occupancies.md | 670 | Q22 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 220 | 08-domain03-occupancies.md | 672 | Q23 | 2024 IFC Ch. 10 -> posted capacity and means of egress in existing buildings | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 221 | 08-domain03-occupancies.md | 674 | Q24 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 222 | 08-domain03-occupancies.md | 676 | Q25 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 223 | 08-domain03-occupancies.md | 678 | Q26 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 224 | 08-domain03-occupancies.md | 680 | Q27 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 225 | 08-domain03-occupancies.md | 682 | Q28 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 226 | 08-domain03-occupancies.md | 684 | Q29 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 227 | 08-domain03-occupancies.md | 686 | Q30 | 2024 IFC Ch. 10 -> posted capacity in assembly spaces | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 228 | 08-domain03-occupancies.md | 688 | Q31 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 229 | 08-domain03-occupancies.md | 690 | Q32 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 230 | 08-domain03-occupancies.md | 692 | Q33 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 231 | 08-domain03-occupancies.md | 694 | Q34 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 232 | 08-domain03-occupancies.md | 696 | Q35 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 233 | 08-domain03-occupancies.md | 698 | Q36 | 2024 IFC Ch. 10 -> posted capacity and means of egress | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 234 | 08-domain03-occupancies.md | 700 | Q37 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 235 | 08-domain03-occupancies.md | 702 | Q38 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 236 | 08-domain03-occupancies.md | 704 | Q39 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 237 | 08-domain03-occupancies.md | 706 | Q40 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 238 | 08-domain03-occupancies.md | 708 | Q41 | 2024 IBC Ch. 10 -> occupant-load determination | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 239 | 08-domain03-occupancies.md | 710 | Q42 | 2024 IBC Ch. 10 -> occupant-load determination for fixed seating | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 240 | 08-domain03-occupancies.md | 712 | Q43 | 2024 IBC Ch. 4 -> special provisions for stages and platforms | **Y** — IBC Ch. 4 = "Special Detailed Requirements Based on Occupancy" (codes.iccsafe.org, 2024 IBC TOC) |
| 241 | 08-domain03-occupancies.md | 714 | Q44 | 2024 IFC Ch. 9 -> occupant notification in assembly occupancies | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 242 | 08-domain03-occupancies.md | 716 | Q45 | 2024 IFC Ch. 10 -> posted capacity in assembly occupancies | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 243 | 08-domain03-occupancies.md | 718 | Q46 | 2024 IFC Ch. 9 -> commercial cooking system protection | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 244 | 08-domain03-occupancies.md | 720 | Q47 | 2024 IFC Ch. 9 -> occupant notification in assembly occupancies | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 245 | 08-domain03-occupancies.md | 722 | Q48 | 2024 IFC Ch. 9 -> detection for elevator recall | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 246 | 08-domain03-occupancies.md | 724 | Q49 | 2024 IBC Ch. 7 -> shaft enclosure continuity | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 247 | 08-domain03-occupancies.md | 726 | Q50 | 2024 IFC Ch. 5 -> fire command centre information | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 248 | 08-domain03-occupancies.md | 728 | Q51 | 2024 IFC Ch. 9 -> impairment of detection systems | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 249 | 08-domain03-occupancies.md | 730 | Q52 | 2024 IFC Ch. 9 -> portable fire extinguisher placement | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 250 | 08-domain03-occupancies.md | 732 | Q53 | 2024 IFC Ch. 9 -> detector selection for the environment | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 251 | 08-domain03-occupancies.md | 734 | Q54 | 2024 IFC Ch. 53 -> compressed gas storage arrangement | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 252 | 08-domain03-occupancies.md | 736 | Q55 | 2024 IFC Ch. 24 -> spray finishing operations | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 253 | 08-domain03-occupancies.md | 738 | Q56 | 2024 IFC Ch. 9 -> control valve supervision | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 254 | 08-domain03-occupancies.md | 740 | Q57 | 2024 IFC Ch. 9 -> automatic sprinkler system design and approval | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 255 | 08-domain03-occupancies.md | 742 | Q58 | 2024 IFC Ch. 57 -> flammable liquid dispensing and ventilation | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 256 | 08-domain03-occupancies.md | 744 | Q59 | 2024 IFC Ch. 57 -> bonding and grounding at transfer points | **Y** — bonding of vessels is 2024 IFC Sec. 5705.3.2 and static protection at bulk/process transfer is Sec. 5706.5.1.7, both in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 257 | 08-domain03-occupancies.md | 746 | Q60 | 2024 IFC Ch. 9 -> foam-water system design and acceptance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 258 | 08-domain03-occupancies.md | 748 | Q61 | 2024 IFC Ch. 57 -> vapour detection in flammable liquid areas | N |
| 259 | 08-domain03-occupancies.md | 750 | Q62 | 2024 IFC Ch. 57 -> secondary containment | **Y** — spill control and secondary containment are 2024 IFC Sec. 5703.4, with Sec. 5704.3.7.3 for storage, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 260 | 08-domain03-occupancies.md | 752 | Q63 | 2024 IFC Ch. 50 -> emergency and standby power for hazardous material areas | **Y** — standby or emergency power for hazardous-material storage and use is 2024 IFC Sec. 5004.7 and Sec. 5005.1.5, both in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50). Ch. 50 carries its own standby-power requirement independent of Ch. 12 Sec. 1203 |
| 261 | 08-domain03-occupancies.md | 754 | Q64 | 2024 IBC Ch. 4 -> special provisions for institutional care occupancies | **Y** — IBC Ch. 4 = "Special Detailed Requirements Based on Occupancy" (codes.iccsafe.org, 2024 IBC TOC) |
| 262 | 08-domain03-occupancies.md | 756 | Q65 | 2024 IFC Ch. 9 -> notification in institutional occupancies | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 263 | 08-domain03-occupancies.md | 758 | Q66 | 2024 IFC Ch. 9 -> sprinkler selection in sleeping areas | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 264 | 08-domain03-occupancies.md | 760 | Q67 | 2024 IBC Ch. 4 -> special provisions for detention occupancies | **Y** — IBC Ch. 4 = "Special Detailed Requirements Based on Occupancy" (codes.iccsafe.org, 2024 IBC TOC) |
| 265 | 08-domain03-occupancies.md | 762 | Q68 | 2024 IBC Ch. 4 -> special provisions for detention occupancies | **Y** — IBC Ch. 4 = "Special Detailed Requirements Based on Occupancy" (codes.iccsafe.org, 2024 IBC TOC) |
| 266 | 08-domain03-occupancies.md | 764 | Q69 | 2024 IFC Ch. 9 -> smoke barrier door closing arrangements | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 267 | 08-domain03-occupancies.md | 766 | Q70 | 2024 IFC Ch. 10 -> obstruction of egress components | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 268 | 08-domain03-occupancies.md | 768 | Q71 | 2024 IFC Ch. 32 -> high-piled storage clearances | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 269 | 08-domain03-occupancies.md | 770 | Q72 | 2024 IFC Ch. 32 -> smoke and heat removal for high-piled storage | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 270 | 08-domain03-occupancies.md | 772 | Q73 | 2024 IFC Ch. 9 -> residential sprinkler coverage | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 271 | 08-domain03-occupancies.md | 774 | Q74 | 2024 IFC Ch. 9 -> single-station smoke alarms in sleeping units | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 272 | 08-domain03-occupancies.md | 776 | Q75 | 2024 IFC Ch. 6 -> refrigeration system detection and alarm | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 273 | 08-domain03-occupancies.md | 778 | Q76 | 2024 IFC Ch. 6 -> refrigeration machinery room ventilation | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 274 | 08-domain03-occupancies.md | 780 | Q77 | 2024 IFC Ch. 9 -> portable fire extinguisher selection and rating | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 275 | 09-domain04-regulated-materials.md | 639 | Q1 | 2024 IFC Ch. 24 -> flammable finishing operations and their manual actuation | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 276 | 09-domain04-regulated-materials.md | 641 | Q2 | 2024 IFC Ch. 24 -> ventilation interlocks for spray operations | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 277 | 09-domain04-regulated-materials.md | 643 | Q3 | 2024 IFC Ch. 24 -> booth protection and obstruction | **Y** — 2024 IFC Ch. 24 "Flammable Finishes" holds spray booths at Sec. 2404.5.3, clear space at 2404.5.3.5, fire protection at 2404.6 and protection of sprinklers at 2404.7.2 (codes.iccsafe.org, IFC2024P1 Ch. 24) |
| 278 | 09-domain04-regulated-materials.md | 645 | Q4 | 2024 IFC Ch. 24 -> maintenance of finishing enclosures and filters | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 279 | 09-domain04-regulated-materials.md | 647 | Q5 | 2024 IFC Ch. 24 -> static control at finishing operations | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 280 | 09-domain04-regulated-materials.md | 649 | Q6 | 2024 IFC Sec. 105 -> operational permits and process changes | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 281 | 09-domain04-regulated-materials.md | 651 | Q7 | 2024 IFC Ch. 35 -> hot work locations and combustible surroundings | **Y** — IFC Ch. 35 = "Welding and Other Hot Work" (codes.iccsafe.org, 2024 IFC TOC) |
| 282 | 09-domain04-regulated-materials.md | 653 | Q8 | 2024 IFC Ch. 35 -> hot work authorisation and fire watch | **Y** — IFC Ch. 35 = "Welding and Other Hot Work" (codes.iccsafe.org, 2024 IFC TOC) |
| 283 | 09-domain04-regulated-materials.md | 655 | Q9 | 2024 IFC Ch. 35 -> local exhaust for joining operations | **Y** — IFC Ch. 35 = "Welding and Other Hot Work" (codes.iccsafe.org, 2024 IFC TOC) |
| 284 | 09-domain04-regulated-materials.md | 657 | Q10 | 2024 IFC Ch. 53 -> cylinder security and valve protection | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 285 | 09-domain04-regulated-materials.md | 659 | Q11 | 2024 IFC Ch. 53 -> separation of incompatible gases | **Y** — separation from incompatible materials is 2024 IFC Sec. 5303.7.1, in Ch. 53 (codes.iccsafe.org, IFC2024P1 Ch. 53) |
| 286 | 09-domain04-regulated-materials.md | 661 | Q12 | 2024 IFC Ch. 57 -> ventilation of liquid storage rooms | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 287 | 09-domain04-regulated-materials.md | 663 | Q13 | 2024 IFC Ch. 57 -> bonding and grounding during transfer | **Y** — bonding of vessels is 2024 IFC Sec. 5705.3.2 and static protection at bulk/process transfer is Sec. 5706.5.1.7, both in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 288 | 09-domain04-regulated-materials.md | 665 | Q14 | 2024 IFC Ch. 3 -> combustible waste and oily rag accumulation | **Y** — 2024 IFC Ch. 3 Sec. 304 = "Combustible Waste Material", incl. 304.3.1 spontaneous ignition (codes.iccsafe.org, IFC2024P1 Ch. 3) |
| 289 | 09-domain04-regulated-materials.md | 667 | Q15 | 2024 IFC Sec. 105 -> operational permits and unreviewed process additions | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 290 | 09-domain04-regulated-materials.md | 669 | Q16 | 2024 IFC Ch. 57 -> transfer and dispensing safeguards | **Y** — 2024 IFC Ch. 57 Sec. 5705 = "Dispensing, Use, Mixing and Handling" and Sec. 5706.5 = bulk and process transfer operations (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 291 | 09-domain04-regulated-materials.md | 671 | Q17 | 2024 IFC Ch. 50 -> emergency exhaust and its power source | **Y** — standby or emergency power for hazardous-material storage and use is 2024 IFC Sec. 5004.7 and Sec. 5005.1.5, both in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50). Ch. 50 carries its own standby-power requirement independent of Ch. 12 Sec. 1203 |
| 292 | 09-domain04-regulated-materials.md | 673 | Q18 | 2024 IFC Ch. 50 -> gas and vapour detection arrangement | **Y** — detection of gas or vapor release is 2024 IFC Sec. 5001.3.3.8, in Ch. 50 "Hazardous Materials — General Provisions" (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 293 | 09-domain04-regulated-materials.md | 675 | Q19 | 2024 IFC Ch. 9 -> foam system acceptance and design verification | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 294 | 09-domain04-regulated-materials.md | 677 | Q20 | 2024 IFC Ch. 35 -> hot work in hazardous areas | **Y** — IFC Ch. 35 = "Welding and Other Hot Work" (codes.iccsafe.org, 2024 IFC TOC) |
| 295 | 09-domain04-regulated-materials.md | 679 | Q21 | 2024 IFC Ch. 6 -> refrigerant detection and machinery room alarms | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 296 | 09-domain04-regulated-materials.md | 681 | Q22 | 2024 IFC Ch. 6 -> machinery room emergency ventilation | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 297 | 09-domain04-regulated-materials.md | 683 | Q23 | 2024 IFC Ch. 6 -> machinery room enclosure integrity | N |
| 298 | 09-domain04-regulated-materials.md | 685 | Q24 | 2024 IFC Ch. 6 -> commercial cooking systems and appliance changes | **Y** — 2024 IFC Ch. 6 Sec. 606 is titled "Commercial Cooking Equipment and Systems"; extinguishing-system service is Sec. 606.3.4 (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 299 | 09-domain04-regulated-materials.md | 687 | Q25 | 2024 IFC Ch. 6 -> commercial cooking suppression coverage | **Y** — 2024 IFC Ch. 6 Sec. 606 is titled "Commercial Cooking Equipment and Systems"; extinguishing-system service is Sec. 606.3.4 (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 300 | 09-domain04-regulated-materials.md | 689 | Q26 | 2024 IFC Ch. 3 -> powered industrial trucks and charging areas | **Y** — 2024 IFC Ch. 3 Sec. 309 = "Powered Industrial Trucks and Equipment", incl. 309.3 battery chargers (codes.iccsafe.org, IFC2024P1 Ch. 3) |
| 301 | 09-domain04-regulated-materials.md | 691 | Q27 | 2024 IFC Ch. 57 -> use of flammable liquids in occupied buildings | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 302 | 09-domain04-regulated-materials.md | 693 | Q28 | 2024 IFC Ch. 24 -> finishing operations outside approved locations | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 303 | 09-domain04-regulated-materials.md | 695 | Q29 | 2024 IFC Ch. 50 -> quantity limits by area | **Y** — maximum allowable quantity per control area is 2024 IFC Sec. 5003.1.1, in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 304 | 09-domain04-regulated-materials.md | 697 | Q30 | 2024 IFC Ch. 57 -> secondary containment sizing | **Y** — spill control and secondary containment are 2024 IFC Sec. 5703.4, with Sec. 5704.3.7.3 for storage, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 305 | 09-domain04-regulated-materials.md | 699 | Q31 | 2024 IFC Ch. 50 -> separation of incompatible materials | **Y** — separation of incompatible materials is 2024 IFC Sec. 5003.9.8, 5004.4 and 5005.1.1, all in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 306 | 09-domain04-regulated-materials.md | 701 | Q32 | 2024 IFC Ch. 9 -> obstructions to discharge | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 307 | 09-domain04-regulated-materials.md | 703 | Q33 | 2024 IFC Ch. 50 -> container identification and marking | **Y** — hazard identification signs and markings are 2024 IFC Sec. 5003.5/5003.5.1, in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 308 | 09-domain04-regulated-materials.md | 705 | Q34 | 2024 IFC Ch. 57 -> spill control and drainage | **Y** — spill control and secondary containment are 2024 IFC Sec. 5703.4 and drainage and diking Sec. 5704.2.10, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 309 | 09-domain04-regulated-materials.md | 707 | Q35 | 2024 IFC Ch. 53 -> compressed gas storage locations | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 310 | 09-domain04-regulated-materials.md | 709 | Q36 | 2024 IFC Ch. 57 -> storage in listed cabinets | **Y** — liquid storage cabinets are 2024 IFC Sec. 5704.3.2, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 311 | 09-domain04-regulated-materials.md | 711 | Q37 | 2024 IFC Ch. 57 -> liquid storage cabinet doors and latching | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 312 | 09-domain04-regulated-materials.md | 713 | Q38 | 2024 IFC Ch. 57 -> cabinet quantity and location | **Y** — liquid storage cabinets are 2024 IFC Sec. 5704.3.2, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 313 | 09-domain04-regulated-materials.md | 715 | Q39 | 2024 IFC Ch. 57 -> quantities in liquid storage rooms | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 314 | 09-domain04-regulated-materials.md | 717 | Q40 | 2024 IFC Ch. 9 -> valve supervision and system impairments | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 315 | 09-domain04-regulated-materials.md | 719 | Q41 | 2024 IFC Ch. 57 -> handling of waste liquids | **Y** — waste control for flammable and combustible liquids is 2024 IFC Sec. 5706.3.2, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 316 | 09-domain04-regulated-materials.md | 721 | Q42 | 2024 IFC Ch. 53 -> compressed gas quantities and storage | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 317 | 09-domain04-regulated-materials.md | 723 | Q43 | 2024 IFC Ch. 53 -> indoor versus outdoor cylinder storage | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 318 | 09-domain04-regulated-materials.md | 725 | Q44 | 2024 IFC Ch. 53 -> valve protection in storage | **Y** — valve protection is 2024 IFC Sec. 5303.6, in Ch. 53 (codes.iccsafe.org, IFC2024P1 Ch. 53) |
| 319 | 09-domain04-regulated-materials.md | 727 | Q45 | 2024 IFC Ch. 32 -> high-piled storage height | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 320 | 09-domain04-regulated-materials.md | 729 | Q46 | 2024 IFC Ch. 51 -> aerosol storage and display quantities | **Y** — IFC Ch. 51 = "Aerosols" (codes.iccsafe.org, 2024 IFC TOC) |
| 321 | 09-domain04-regulated-materials.md | 731 | Q47 | 2024 IFC Ch. 32 -> aisles in high-piled storage | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 322 | 09-domain04-regulated-materials.md | 733 | Q48 | 2024 IFC Ch. 32 -> rack flue spaces | **Y** — flue spaces are 2024 IFC Sec. 3208.3, in Ch. 32 "High-Piled Combustible Storage" (codes.iccsafe.org, IFC2024P1 Ch. 32) |
| 323 | 09-domain04-regulated-materials.md | 735 | Q49 | 2024 IFC Ch. 9 -> clearance below sprinklers | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 324 | 09-domain04-regulated-materials.md | 737 | Q50 | 2024 IFC Ch. 50 -> separation of incompatible materials | **Y** — separation of incompatible materials is 2024 IFC Sec. 5003.9.8, 5004.4 and 5005.1.1, all in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 325 | 09-domain04-regulated-materials.md | 739 | Q51 | 2024 IFC Ch. 9 -> obstructions to sprinkler discharge | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 326 | 09-domain04-regulated-materials.md | 741 | Q52 | 2024 IFC Ch. 6 -> refrigerant quantities in machinery rooms | **Y** — refrigerant quantity, storage, use and handling sit at 2024 IFC Sec. 608.12, in Ch. 6 (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 327 | 09-domain04-regulated-materials.md | 743 | Q53 | 2024 IFC Ch. 32 -> idle pallet storage | **Y** — indoor pallet storage is 2024 IFC Sec. 3206.4.1, in Ch. 32 (codes.iccsafe.org, IFC2024P1 Ch. 32) |
| 328 | 09-domain04-regulated-materials.md | 745 | Q54 | 2024 IFC Ch. 6 -> machinery room use and access | **Y** — machinery-room access is 2024 IFC Sec. 608.6, in Ch. 6 (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 329 | 09-domain04-regulated-materials.md | 747 | Q55 | 2024 IFC Ch. 50 -> storage versus transient handling | **Y** — 2024 IFC Ch. 50 splits Sec. 5004 "Storage" from Sec. 5005 "Use, Dispensing and Handling" (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 330 | 09-domain04-regulated-materials.md | 749 | Q56 | 2024 IFC Ch. 61 -> indoor storage of liquefied petroleum gas | **Y** — IFC Ch. 61 = "Liquefied Petroleum Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 331 | 09-domain04-regulated-materials.md | 751 | Q57 | 2024 IFC Ch. 61 -> portable fuel gas appliances and container storage | **Y** — portable LP-gas containers are 2024 IFC Sec. 6103.2.1, with container storage at Sec. 6109, in Ch. 61 (codes.iccsafe.org, IFC2024P1 Ch. 61) |
| 332 | 09-domain04-regulated-materials.md | 753 | Q58 | 2024 IFC Ch. 57 -> flammable liquid storage in occupied buildings | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 333 | 09-domain04-regulated-materials.md | 755 | Q59 | 2024 IFC Ch. 63 (see also Ch. 53 for compressed gases generally) -> oxidising gas storage and cylinder locations | **Y** — Ch. 63 = "Oxidizers, Oxidizing Gases and Oxidizing Cryogenic Fluids," naming the material class explicitly; more precise than Ch. 53 "Compressed Gases" (codes.iccsafe.org) |
| 334 | 09-domain04-regulated-materials.md | 757 | Q60 | 2024 IFC Ch. 53 -> medical gas systems and access to controls | **Y** — 2024 IFC Ch. 53 Sec. 5306 = "Medical Gases", incl. 5306.5 medical gas systems and equipment; accessway is Sec. 5303.16.13 (codes.iccsafe.org, IFC2024P1 Ch. 53) |
| 335 | 09-domain04-regulated-materials.md | 759 | Q61 | 2024 IFC Ch. 6 -> fuel oil storage and day tanks | **Y** — fuel oil storage systems are 2024 IFC Sec. 605.4, under Ch. 6 Sec. 605 "Fuel-Fired Appliances" (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 336 | 09-domain04-regulated-materials.md | 761 | Q62 | 2024 IFC Ch. 56 -> pyrotechnics and special effects before an audience | **Y** — 2024 IFC Sec. 5608.2.2 = "Use of pyrotechnics before a proximate audience", in Ch. 56 (codes.iccsafe.org, IFC2024P1 Ch. 56) |
| 337 | 09-domain04-regulated-materials.md | 763 | Q63 | 2024 IFC Ch. 10 -> space beneath exit stairways | **Y** — 2024 IFC Sec. 1011.7.3/1011.7.4 = enclosures under interior/exterior stairways, in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 338 | 09-domain04-regulated-materials.md | 765 | Q64 | 2024 IFC Ch. 8 -> stage curtains and decorative material documentation | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 339 | 09-domain04-regulated-materials.md | 767 | Q65 | 2024 IBC Ch. 8 -> interior wall finish | **Y** — IBC Ch. 8 = "Interior Finishes" (codes.iccsafe.org, 2024 IBC TOC) |
| 340 | 09-domain04-regulated-materials.md | 769 | Q66 | 2024 IFC Ch. 8 -> decorative materials in egress paths | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 341 | 09-domain04-regulated-materials.md | 771 | Q67 | 2024 IFC Ch. 8 -> decorative materials in assembly occupancies | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 342 | 09-domain04-regulated-materials.md | 773 | Q68 | 2024 IFC Ch. 8 -> dried vegetation as decorative material | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 343 | 09-domain04-regulated-materials.md | 775 | Q69 | 2024 IFC Ch. 8 -> combustible decorative material in Group E corridors | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 344 | 09-domain04-regulated-materials.md | 777 | Q70 | 2024 IBC Ch. 8 -> wall finish and floor covering used as wall finish | **Y** — IBC Ch. 8 = "Interior Finishes" (codes.iccsafe.org, 2024 IBC TOC) |
| 345 | 09-domain04-regulated-materials.md | 779 | Q71 | 2024 IFC Ch. 8 -> decorative materials in Group I-2 | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 346 | 09-domain04-regulated-materials.md | 781 | Q72 | 2024 IBC Ch. 8 -> foam plastic interior finish and trim | **Y** — IBC Ch. 8 = "Interior Finishes" (codes.iccsafe.org, 2024 IBC TOC) |
| 347 | 09-domain04-regulated-materials.md | 783 | Q73 | 2024 IFC Ch. 8 -> upholstered furniture in Group I-3 | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 348 | 09-domain04-regulated-materials.md | 785 | Q74 | 2024 IBC Ch. 8 -> textile wall coverings | **Y** — IBC Ch. 8 = "Interior Finishes" (codes.iccsafe.org, 2024 IBC TOC) |
| 349 | 09-domain04-regulated-materials.md | 787 | Q75 | 2024 IFC Ch. 8 -> decorative materials in corridors | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 350 | 09-domain04-regulated-materials.md | 789 | Q76 | 2024 IFC Ch. 8 -> decorative materials on mercantile sales floors | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 351 | 09-domain04-regulated-materials.md | 791 | Q77 | 2024 IFC Ch. 8 -> seasonal decorative materials and egress | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 352 | 10-calc-workshop.md | 222 | Station 3 | Exam 67 scope covers evaluating complex life-safety and fire issues, and **height and area limitations** sit inside that Level II role (claim is deliberately untagged inline — the file has no answer key for a tag to sit on). | **Y** — Verbatim in ICC's Exam 67 content outline: "identify complex life safety and fire issues including, but not limited to, interior finish, occupancy type, height and area limitations, construction type, and general fire safety." (CITATIONS-TO-VERIFY.md, Task 13 — CONFIRMED) |
| 353 | 11-navigation-maps.md | 234 | Lookup 1 | …spacing and coverage. Submittal: 2024 IFC Sec. 106 for construction documents — and note that the building code puts the same subject at Sec. 107, so this is one to name explicitly rather than jointly | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 354 | 11-navigation-maps.md | 236 | Lookup 2 | **Lookup 2 · path.** 2024 IFC Ch. 9, fire pumps at Sec. 913 | N |
| 355 | 11-navigation-maps.md | 238 | Lookup 3 | **Lookup 3 · path.** 2024 IFC Ch. 9, acceptance testing and approval at Sec. 901.5 | N |
| 356 | 11-navigation-maps.md | 240 | Lookup 4 | **Lookup 4 · path.** Egress door operation: 2024 IFC Ch. 10, door provisions at Sec. 1010, with the building code carrying the parallel design-side provisions in its means of egress chapter | N |
| 357 | 11-navigation-maps.md | 240 | Lookup 4 | . Occupancy-specific: 2024 IBC Ch. 4, the special provisions for Group I-3 at Sec. 408 | N |
| 358 | 11-navigation-maps.md | 242 | Lookup 5 | **Lookup 5 · path.** 2024 IFC Ch. 9, alternative automatic fire-extinguishing systems at Sec. 904 | N |
| 359 | 11-navigation-maps.md | 244 | Lookup 6 | **Lookup 6 · path.** 2024 IFC Ch. 9, standpipe systems at Sec. 905 | N |
| 360 | 11-navigation-maps.md | 246 | Lookup 7 | **Lookup 7 · path.** 2024 IFC Ch. 6, mechanical refrigeration at Sec. 606 | N |
| 361 | 11-navigation-maps.md | 246 | Lookup 7 | . General framework: 2024 IFC Ch. 50 for hazardous materials generally, with the compressed-gas provisions at Ch. 53 | **Y** — IFC Ch. 50 = hazardous materials general provisions; IFC Ch. 53 = "Compressed Gases" (Sec. 5301-5307) (codes.iccsafe.org, IFC2024P1 Ch. 50 and Ch. 53) |
| 362 | 11-navigation-maps.md | 248 | Lookup 8 | **Lookup 8 · path.** 2024 IFC Ch. 9, inspection, testing and maintenance at Sec. 901.6, with the sprinkler-specific monitoring and supervision provisions at Sec. 903.4 | N |
| 363 | 11-navigation-maps.md | 252 | Lookup 9 | …s interacting: Ch. 6 for types of construction, where exterior wall requirements are tied to fire separation distance, and Ch. 7 for fire and smoke protection features, with exterior walls at Sec. 705 | N |
| 364 | 11-navigation-maps.md | 254 | Lookup 10 | **Lookup 10 · path.** 2024 IFC Ch. 3, general precautions against fire, with combustible waste and general storage provisions at Sec. 304 and Sec. 315 | N |
| 365 | 11-navigation-maps.md | 256 | Lookup 11 | **Lookup 11 · path.** 2024 IBC Ch. 7, exterior walls at Sec. 705, opening provisions within that section | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features"; Sec. 705 Exterior Walls carries fire separation distance and Table 705.9 opening protection (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 366 | 11-navigation-maps.md | 258 | Lookup 12 | **Lookup 12 · path.** 2024 IFC Ch. 57, flammable and combustible liquids, with the general hazardous-materials provisions at Ch. 50 sitting behind it | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (Sec. 5701-5707), with the general hazardous-materials provisions at Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 57 and Ch. 50) |
| 367 | 11-navigation-maps.md | 262 | Lookup 13 | **Lookup 13 · path.** 2024 IBC Ch. 5, general building heights and areas, with allowable area at Sec. 506 and the general provisions at Sec. 503 | N |
| 368 | 11-navigation-maps.md | 264 | Lookup 14 | **Lookup 14 · path.** 2024 IBC Ch. 5, building height and number of storeys at Sec. 504 | N |
| 369 | 11-navigation-maps.md | 266 | Lookup 15 | **Lookup 15 · path.** 2024 IBC Ch. 5, mezzanines and equipment platforms at Sec. 505 | N |
| 370 | 11-navigation-maps.md | 268 | Lookup 16 | **Lookup 16 · path.** 2024 IBC Ch. 5, mixed use and occupancy at Sec. 508 | N |
| 371 | 11-navigation-maps.md | 270 | Lookup 17 | **Lookup 17 · path.** 2024 IBC Ch. 6, types of construction, with the classification and material provisions at Sec. 602 and Sec. 603 | N |
| 372 | 11-navigation-maps.md | 272 | Lookup 18 | how the shop relates to the school around it is then settled through the mixed-use and accessory-occupancy provisions at Ch. 5 Sec. 508 | N |
| 373 | 11-navigation-maps.md | 276 | Lookup 19 | **Lookup 19 · path.** 2024 IFC Ch. 5, fire service features, water supplies at Sec. 507, with the fire flow figures carried in the appendix the code points to | N |
| 374 | 11-navigation-maps.md | 278 | Lookup 20 | **Lookup 20 · path.** 2024 IFC, hydrant location and distribution, carried in an appendix separate from the fire flow appendix | N |
| 375 | 11-navigation-maps.md | 280 | Lookup 21 | **Lookup 21 · path.** 2024 IFC Ch. 9, fire alarm and detection systems at Sec. 907 | N |
| 376 | 11-navigation-maps.md | 282 | Lookup 22 | **Lookup 22 · path.** 2024 IFC Ch. 9, portable fire extinguishers at Sec. 906 | N |
| 377 | 11-navigation-maps.md | 284 | Lookup 23 | **Lookup 23 · path.** 2024 IFC Ch. 12, energy systems, emergency and standby power at Sec. 1203 | **Y** — IFC Ch. 12 = "Energy Systems", containing Sec. 1203 Emergency and Standby Power Systems (codes.iccsafe.org, IFC2024P1 Pt03-Ch12-Sec1203) |
| 378 | 11-navigation-maps.md | 286 | Lookup 24 | **Lookup 24 · path.** 2024 IFC Ch. 9, systems out of service and impairment procedure at Sec. 901.7 | N |
| 379 | 11-navigation-maps.md | 290 | Lookup 25 | **Lookup 25 · path.** 2024 IFC Ch. 1, means of appeals at **Sec. 112** | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 380 | 11-navigation-maps.md | 290 | Lookup 25 | …*113**: in the fire code that is violations, and in the building code 113 is appeals — the same digits, two different subjects, one in each book. The building code's appeals provisions are at Sec. 113 | **Y** — 2024 IFC Sec. 113 = violations while 2024 IBC Sec. 113 = means of appeals (codes.iccsafe.org) |
| 381 | 11-navigation-maps.md | 292 | Lookup 26 | **Lookup 26 · path.** 2024 IFC Ch. 1, violations at **Sec. 113** | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 382 | 11-navigation-maps.md | 292 | Lookup 26 | the building code's violations provisions are at Sec. 114 | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 383 | 11-navigation-maps.md | 294 | Lookup 27 | **Lookup 27 · path.** 2024 IFC Ch. 1, stop work order at **Sec. 114** | **Y** — 2024 IFC Sec. 114 = Stop work order (codes.iccsafe.org) |
| 384 | 11-navigation-maps.md | 294 | Lookup 27 | …ching number in the building code — the building code's stop-work provisions do not share this position in the sequence, and asserting a joint citation here is the error this chapter exists to prevent | **Y** — the 2024 IBC has no matching Sec. 114 stop-work provision; its Sec. 114 is violations (codes.iccsafe.org) |
| 385 | 11-navigation-maps.md | 296 | Lookup 28 | 2024 **IBC Sec. 107** | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 386 | 11-navigation-maps.md | 298 | Lookup 29 | **Lookup 29 · path.** Permits: 2024 IFC Sec. 105, and yes, the building code uses Sec. 105 for permits as well | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 387 | 11-navigation-maps.md | 298 | Lookup 29 | the material quantities that trigger them come from the relevant hazardous-materials chapter, here Ch. 57 for flammable and combustible liquids | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (Sec. 5701-5707), with the general hazardous-materials provisions at Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 57 and Ch. 50) |
| 388 | 11-navigation-maps.md | 300 | Lookup 30 | **Lookup 30 · path.** Duties and powers of the code official: 2024 IFC Sec. 104, and the building code likewise at Sec. 104 | **Y** — Sec. 104 = duties and powers of the code official in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 389 | 11-navigation-maps.md | 302 | Lookup 31 | **Lookup 31 · path.** IFSTA *Fire Inspection and Code Enforcement*, 9th edition — the material on the inspector's role in legal proceedings | N |
| 390 | 11-navigation-maps.md | 304 | Lookup 32 | **Lookup 32 · path.** IFSTA *Fire Inspection and Code Enforcement*, 9th edition — the material on inspection reporting and documentation | N |
| 391 | 21-sim-exam-1.md | 387 | Q1 | 2024 IFC Sec. 109 -> inspections and requests for inspection | **Y** — ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 titled "Inspections" (confirmed at 109.2; parent 109 heading not read) |
| 392 | 21-sim-exam-1.md | 389 | Q2 | 2024 IFC Ch. 9 -> fire pump capacity as an input to the hydraulic design | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 393 | 21-sim-exam-1.md | 391 | Q3 | 2024 IBC Ch. 3 -> classification of buildings containing more than one use | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 394 | 21-sim-exam-1.md | 393 | Q4 | 2024 IFC Ch. 50 -> spill control and secondary containment for hazardous materials | **Y** — spill control and secondary containment for hazardous materials are 2024 IFC Sec. 5004.2 and Sec. 5005.1.3, in Ch. 50 (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 395 | 21-sim-exam-1.md | 395 | Q5 | 2024 IBC Ch. 10 -> occupant-load determination by area and function | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 396 | 21-sim-exam-1.md | 397 | Q6 | 2024 IFC Ch. 10 -> egress capacity determined by occupant load served | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 397 | 21-sim-exam-1.md | 399 | Q7 | 2024 IFC Sec. 104 -> records of the fire code official, with report practice in IFSTA *Fire Inspection and Code Enforcement*, 9th edition | N |
| 398 | 21-sim-exam-1.md | 401 | Q8 | 2024 IFC Ch. 24 -> manual actuation devices serving a finishing enclosure | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 399 | 21-sim-exam-1.md | 403 | Q9 | 2024 IBC Ch. 10 -> occupant load for a change in use within an existing space | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 400 | 21-sim-exam-1.md | 405 | Q10 | 2024 IFC Ch. 9 -> dry-pipe sprinkler system acceptance and water delivery | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 401 | 21-sim-exam-1.md | 407 | Q11 | 2024 IFC Ch. 57 -> ventilation for rooms used for flammable and combustible liquids | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 402 | 21-sim-exam-1.md | 409 | Q12 | 2024 IFC Ch. 9 -> selection and placement of portable fire extinguishers | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 403 | 21-sim-exam-1.md | 411 | Q13 | 2024 IFC Sec. 106 -> construction documents (2024 IBC Sec. 107) | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 404 | 21-sim-exam-1.md | 413 | Q14 | 2024 IFC Ch. 8 -> decorative vegetation, drapery and stage curtains | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 405 | 21-sim-exam-1.md | 415 | Q15 | 2024 IBC Ch. 3 -> residential group distinctions between transient and non-transient use | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 406 | 21-sim-exam-1.md | 417 | Q16 | 2024 IFC Ch. 9 -> standpipe system acceptance testing and residual pressure | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 407 | 21-sim-exam-1.md | 419 | Q17 | 2024 IFC Ch. 35 -> hot work locations, exhaust and permissible areas | **Y** — IFC Ch. 35 = "Welding and Other Hot Work" (codes.iccsafe.org, 2024 IFC TOC) |
| 408 | 21-sim-exam-1.md | 421 | Q18 | 2024 IFC Sec. 105 -> operational permits, application and renewal | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 409 | 21-sim-exam-1.md | 423 | Q19 | 2024 IFC Ch. 5 -> fire apparatus access roads and their maintenance | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 410 | 21-sim-exam-1.md | 425 | Q20 | 2024 IFC Ch. 10 -> occupant load for a space with more than one seating arrangement | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 411 | 21-sim-exam-1.md | 427 | Q21 | 2024 IFC Ch. 4 -> emergency planning and drills in institutional occupancies | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 412 | 21-sim-exam-1.md | 429 | Q22 | 2024 IFC Ch. 6 -> refrigerating systems, machinery room detection and alarm | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 413 | 21-sim-exam-1.md | 431 | Q23 | 2024 IBC Ch. 6 -> types of construction and the material basis for interior elements | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 414 | 21-sim-exam-1.md | 433 | Q24 | 2024 IFC Sec. 104 -> investigation of conditions and the duties of the fire code official | N |
| 415 | 21-sim-exam-1.md | 435 | Q25 | 2024 IFC Ch. 3 -> outdoor storage and clearance from structures | **Y** — 2024 IFC Ch. 3 Sec. 315 = "General Storage", incl. 315.4 outside storage, 315.4.1 storage beneath overhead projections and 315.7.2 distance to lot line; vehicle impact protection is Sec. 312 (codes.iccsafe.org, IFC2024P1 Ch. 3) |
| 416 | 21-sim-exam-1.md | 437 | Q26 | 2024 IBC Ch. 10 -> occupant load computed on the area of the space as enlarged | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 417 | 21-sim-exam-1.md | 439 | Q27 | 2024 IFC Ch. 8 -> combustible decorative materials in corridors and exit access | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 418 | 21-sim-exam-1.md | 441 | Q28 | 2024 IFC Ch. 10 -> remote release of locks where occupants are under restraint | **Y** — 2024 IFC Sec. 1010.2.15 = "Locking arrangements in buildings within correctional facilities", in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 419 | 21-sim-exam-1.md | 443 | Q29 | 2024 IFC Sec. 112 -> how a determination is contested (2024 IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 420 | 21-sim-exam-1.md | 445 | Q30 | 2024 IFC Ch. 10 -> egress capacity and locking of required exit doors | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 421 | 21-sim-exam-1.md | 447 | Q31 | 2024 IBC Ch. 3 -> institutional group classification where occupants are under restraint | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 422 | 21-sim-exam-1.md | 449 | Q32 | 2024 IFC Ch. 9 -> foam-water systems, concentrate supply and proportioning | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 423 | 21-sim-exam-1.md | 451 | Q33 | 2024 IFC Ch. 51 -> aerosol storage in a segregated area and its enclosure | **Y** — IFC Ch. 51 = "Aerosols" (codes.iccsafe.org, 2024 IFC TOC) |
| 424 | 21-sim-exam-1.md | 453 | Q34 | 2024 IFC Sec. 104 -> duties of the fire code official in notifying responsible parties | N |
| 425 | 21-sim-exam-1.md | 455 | Q35 | 2024 IFC Ch. 9 -> standpipe hose connections and their outfitting | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 426 | 21-sim-exam-1.md | 457 | Q36 | 2024 IBC Ch. 3 -> buildings containing more than one occupancy group | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 427 | 21-sim-exam-1.md | 459 | Q37 | 2024 IBC Ch. 6 -> types of construction and alterations to elements the classification depends on | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 428 | 21-sim-exam-1.md | 461 | Q38 | 2024 IFC Ch. 57 -> bonding and grounding during transfer of flammable liquids | **Y** — bonding of vessels is 2024 IFC Sec. 5705.3.2 and static protection at bulk/process transfer is Sec. 5706.5.1.7, both in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 429 | 21-sim-exam-1.md | 463 | Q39 | 2024 IFC Ch. 4 -> emergency plan content and assignment of responsibilities | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 430 | 21-sim-exam-1.md | 465 | Q40 | 2024 IFC Sec. 104 -> records of the fire code official and their retention | N |
| 431 | 21-sim-exam-1.md | 467 | Q41 | 2024 IBC Ch. 10 -> occupant load where a single space carries two functions | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 432 | 21-sim-exam-1.md | 469 | Q42 | 2024 IFC Ch. 9 -> fire detection device spacing and installation acceptance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 433 | 21-sim-exam-1.md | 471 | Q43 | 2024 IFC Ch. 8 -> upholstered furniture and furnishings in rooms open to the public | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 434 | 21-sim-exam-1.md | 473 | Q44 | 2024 IFC Ch. 5 -> fire protection water supplies and flow test conditions | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 435 | 21-sim-exam-1.md | 475 | Q45 | 2024 IFC Sec. 113 -> violations and the record supporting them (2024 IBC Sec. 114), with documentation practice in IFSTA *Fire Inspection and Code Enforcement*, 9th edition | N |
| 436 | 21-sim-exam-1.md | 477 | Q46 | 2024 IBC Ch. 5 -> mezzanines, their use and their means of egress | **Y** — 2024 IBC Ch. 5 Sec. 505 = "Mezzanines and Equipment Platforms", with means of egress at Sec. 505.2.2 (codes.iccsafe.org, IBC2024P1 Ch. 5) |
| 437 | 21-sim-exam-1.md | 479 | Q47 | 2024 IFC Ch. 10 -> storage under and within exit enclosures and maintenance of the means of egress | **Y** — 2024 IFC Sec. 1011.7.3 enclosures under stairways, Sec. 1023.4 openings in interior exit stairways and Sec. 1032 "Maintenance of the Means of Egress" are all in Ch. 10 (codes.iccsafe.org, IFC2024P1 Ch. 10) |
| 438 | 21-sim-exam-1.md | 481 | Q48 | 2024 IFC Ch. 53 -> compressed gas cylinder storage, separation and securing | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 439 | 21-sim-exam-1.md | 483 | Q49 | 2024 IFC Sec. 104 -> records of the fire code official and their availability | N |
| 440 | 21-sim-exam-1.md | 485 | Q50 | 2024 IFC Ch. 10 -> occupant load for a space with more than one arrangement of use | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 441 | 22-sim-exam-2.md | 389 | Q1 | 2024 IFC Ch. 6 -> refrigerating systems and machinery room ventilation | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 442 | 22-sim-exam-2.md | 391 | Q2 | 2024 IFC Sec. 104 -> duties of the fire code official in directing correction of unsafe conditions | N |
| 443 | 22-sim-exam-2.md | 393 | Q3 | 2024 IFC Ch. 9 -> automatic sprinkler system layout and acceptance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 444 | 22-sim-exam-2.md | 395 | Q4 | 2024 IBC Ch. 10 -> occupant load computed on the area of the space as enlarged | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 445 | 22-sim-exam-2.md | 397 | Q5 | 2024 IFC Ch. 10 -> egress capacity determined by the occupant load served | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 446 | 22-sim-exam-2.md | 399 | Q6 | 2024 IBC Ch. 3 -> buildings containing more than one occupancy group | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 447 | 22-sim-exam-2.md | 401 | Q7 | 2024 IFC Ch. 57 -> dispensing and use of flammable liquids in listed containers | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 448 | 22-sim-exam-2.md | 403 | Q8 | 2024 IFC Sec. 106 -> construction documents and revisions to approved documents (2024 IBC Sec. 107) | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 449 | 22-sim-exam-2.md | 405 | Q9 | 2024 IFC Ch. 9 -> fire detection device selection and initiating device type | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 450 | 22-sim-exam-2.md | 407 | Q10 | 2024 IBC Ch. 3 -> classification where occupants require staff assistance to evacuate | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 451 | 22-sim-exam-2.md | 409 | Q11 | 2024 IFC Ch. 9 -> fire pump testing and performance verification | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 452 | 22-sim-exam-2.md | 411 | Q12 | 2024 IFC Ch. 8 -> decorative materials and their required documentation | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 453 | 22-sim-exam-2.md | 413 | Q13 | 2024 IBC Ch. 6 -> types of construction and protection of structural elements | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 454 | 22-sim-exam-2.md | 415 | Q14 | 2024 IFC Sec. 104 -> records of the fire code official, with report practice in IFSTA *Fire Inspection and Code Enforcement*, 9th edition | N |
| 455 | 22-sim-exam-2.md | 417 | Q15 | 2024 IFC Ch. 9 -> dry-pipe system air supply and acceptance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 456 | 22-sim-exam-2.md | 419 | Q16 | 2024 IFC Ch. 10 -> occupant load where a space has more than one arrangement of use | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 457 | 22-sim-exam-2.md | 421 | Q17 | 2024 IFC Ch. 5 -> fire apparatus access, gates and required means of operation | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 458 | 22-sim-exam-2.md | 423 | Q18 | 2024 IFC Ch. 53 -> compressed gas cylinder location and obstruction of egress | **Y** — IFC Ch. 53 = "Compressed Gases" (codes.iccsafe.org, 2024 IFC TOC) |
| 459 | 22-sim-exam-2.md | 425 | Q19 | 2024 IBC Ch. 3 -> classification of open and enclosed areas within a mercantile building | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 460 | 22-sim-exam-2.md | 427 | Q20 | 2024 IFC Ch. 4 -> crowd management and emergency planning in assembly occupancies | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 461 | 22-sim-exam-2.md | 429 | Q21 | IFSTA *Fire Inspection and Code Enforcement*, 9th edition -> inspection practice and procedure | N |
| 462 | 22-sim-exam-2.md | 431 | Q22 | 2024 IFC Ch. 3 -> outdoor storage, clearance and exposure to adjoining property | **Y** — 2024 IFC Ch. 3 Sec. 315 = "General Storage", incl. 315.4 outside storage, 315.4.1 storage beneath overhead projections and 315.7.2 distance to lot line; vehicle impact protection is Sec. 312 (codes.iccsafe.org, IFC2024P1 Ch. 3) |
| 463 | 22-sim-exam-2.md | 433 | Q23 | 2024 IFC Ch. 24 -> spray booth ventilation and filter maintenance | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 464 | 22-sim-exam-2.md | 435 | Q24 | 2024 IBC Ch. 10 -> occupant load where one area carries two functions | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 465 | 22-sim-exam-2.md | 437 | Q25 | 2024 IFC Ch. 50 -> gas detection systems and sensor location for hazardous materials | **Y** — detection of gas or vapor release is 2024 IFC Sec. 5001.3.3.8, in Ch. 50 "Hazardous Materials — General Provisions" (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 466 | 22-sim-exam-2.md | 439 | Q26 | 2024 IFC Ch. 8 -> decorative materials and obstruction of opening protectives | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 467 | 22-sim-exam-2.md | 441 | Q27 | 2024 IFC Sec. 105 -> operational permits and changes to permitted conditions | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 468 | 22-sim-exam-2.md | 443 | Q28 | 2024 IBC Ch. 10 -> how many exits a storey must keep available | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 469 | 22-sim-exam-2.md | 445 | Q29 | 2024 IBC Ch. 3 -> re-evaluation of a space where the use has changed | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 470 | 22-sim-exam-2.md | 447 | Q30 | 2024 IFC Ch. 32 -> high-piled storage aisles and their maintenance | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 471 | 22-sim-exam-2.md | 449 | Q31 | 2024 IBC Ch. 7 -> penetrations of fire-resistance-rated assemblies | **Y** — IBC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, IBC2024P1 Ch. 7) |
| 472 | 22-sim-exam-2.md | 451 | Q32 | 2024 IFC Sec. 104 -> records of the fire code official and their organisation | N |
| 473 | 22-sim-exam-2.md | 453 | Q33 | 2024 IFC Ch. 7 -> smoke barrier doors and hold-open devices released on alarm | **Y** — IFC Ch. 7 = "Fire and Smoke Protection Features" (codes.iccsafe.org, 2024 IFC TOC) |
| 474 | 22-sim-exam-2.md | 455 | Q34 | 2024 IBC Ch. 3 -> assembly use within a residential occupancy | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 475 | 22-sim-exam-2.md | 457 | Q35 | 2024 IFC Ch. 3 -> accumulation of flammable residue under the code's general requirements | **Y** — CORRECTED stale 2021 chapter title. 2024 IFC Ch. 3 is titled "General Requirements"; combustible/flammable residue accumulation is Sec. 304 (codes.iccsafe.org, IFC2024P1 Ch. 3) |
| 476 | 22-sim-exam-2.md | 459 | Q36 | 2024 IFC Ch. 9 -> emergency voice alarm communication systems and their acceptance | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 477 | 22-sim-exam-2.md | 461 | Q37 | 2024 IFC Sec. 104 -> investigation of complaints and conditions | N |
| 478 | 22-sim-exam-2.md | 463 | Q38 | 2024 IFC Ch. 5 -> fire protection water supplies and flow test procedure | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 479 | 22-sim-exam-2.md | 465 | Q39 | 2024 IBC Ch. 10 -> occupant load following a change of use within a floor | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 480 | 22-sim-exam-2.md | 467 | Q40 | 2024 IFC Ch. 57 -> storage of flammable liquids in listed storage cabinets | **Y** — IFC Ch. 57 = "Flammable and Combustible Liquids" (codes.iccsafe.org, 2024 IFC TOC) |
| 481 | 22-sim-exam-2.md | 469 | Q41 | 2024 IFC Ch. 4 -> evacuation plans and designated assembly points | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 482 | 22-sim-exam-2.md | 471 | Q42 | 2024 IFC Sec. 112 -> means of appeals and the scope of the board's authority (2024 IBC Sec. 113) | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 483 | 22-sim-exam-2.md | 473 | Q43 | 2024 IFC Ch. 3 -> outdoor storage and vehicle parking adjacent to hazardous equipment | **Y** — 2024 IFC Ch. 3 Sec. 315 = "General Storage", incl. 315.4 outside storage, 315.4.1 storage beneath overhead projections and 315.7.2 distance to lot line; vehicle impact protection is Sec. 312 (codes.iccsafe.org, IFC2024P1 Ch. 3) |
| 484 | 22-sim-exam-2.md | 475 | Q44 | 2024 IBC Ch. 5 -> mezzanines, their occupant load and their means of egress | N |
| 485 | 22-sim-exam-2.md | 477 | Q45 | 2024 IFC Ch. 8 -> upholstered furniture in institutional occupancies | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 486 | 22-sim-exam-2.md | 479 | Q46 | 2024 IFC Sec. 113 -> violations and the evidence supporting them (2024 IBC Sec. 114), with documentation practice in IFSTA *Fire Inspection and Code Enforcement*, 9th edition | N |
| 487 | 22-sim-exam-2.md | 481 | Q47 | 2024 IFC Ch. 10 -> obstruction of egress components and maintenance of required width | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 488 | 22-sim-exam-2.md | 483 | Q48 | 2024 IBC Ch. 3 -> distinguishing storage from factory and industrial use | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 489 | 22-sim-exam-2.md | 485 | Q49 | 2024 IFC Ch. 9 -> commercial cooking equipment protection and hood suppression coverage | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 490 | 22-sim-exam-2.md | 487 | Q50 | 2024 IFC Sec. 109 -> inspections and the conduct of periodic inspections | **Y** — ICC publishes IFC2024P1-Pt01-Ch01-Sec109.2 titled "Inspections" (confirmed at 109.2; parent 109 heading not read) |
| 491 | 24-rapid-fire-flashcards.md | 13 | — | the 2024 IFC/IBC Sec. 104 general-authority language only touches communication indirectly, through the duty a code official has to act on what's observed | N |
| 492 | 24-rapid-fire-flashcards.md | 16 | — | the 2024 IFC/IBC Sec. 104 duties provisions are what obligate the department to respond in the first place | **Y** — Sec. 104 = duties and powers of the code official in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 493 | 24-rapid-fire-flashcards.md | 19 | — | IFSTA teaches the report-writing standard, and 2024 IFC/IBC Sec. 104 duties make a filed report part of the retained record | N |
| 494 | 24-rapid-fire-flashcards.md | 22 | — | Work the code-research method IFSTA teaches — classify the hazard, identify the governing chapter, confirm against the current edition — rather than reasoning from a similar-looking case you recall | N |
| 495 | 24-rapid-fire-flashcards.md | 25 | — | …rization before that operation begins — permit application, conditions, and revocation authority sit at IFC/IBC Sec. 105 in both codes, one of the few Chapter 1 sections that doesn't diverge by number | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 496 | 24-rapid-fire-flashcards.md | 28 | — | …tically — permit currency sits in the same Sec. 105 framework, and continued validity is something an inspector evaluates against current conditions, not something an old issue date settles on its own | **Y** — Sec. 105 = Permits in both the 2024 IFC and the 2024 IBC (codes.iccsafe.org) |
| 497 | 24-rapid-fire-flashcards.md | 31 | — | recordkeeping duties sit at 2024 IFC/IBC Sec. 104, and an unsubstantiated complaint is still history the next inspector should be able to find | N |
| 498 | 24-rapid-fire-flashcards.md | 34 | — | if the visit substantiates the allegation, the finding then moves into the violations process at IFC Sec. 113 (IBC Sec. 114) | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 499 | 24-rapid-fire-flashcards.md | 37 | — | this is the sharpest single divergence point past Sec. 105 | N |
| 500 | 24-rapid-fire-flashcards.md | 40 | — | Create a record the review board can rely on at the hearing itself — appeals live at IFC Sec. 112 / IBC Sec. 113, and correspondence in that process functions as evidence, not courtesy | **Y** — means of appeals = 2024 IFC Sec. 112 / 2024 IBC Sec. 113 (codes.iccsafe.org) |
| 501 | 24-rapid-fire-flashcards.md | 43 | — | violations and their prosecution sit at IFC Sec. 113 (IBC Sec. 114), and that record is what carries the case | **Y** — violations = 2024 IFC Sec. 113 / 2024 IBC Sec. 114 (codes.iccsafe.org) |
| 502 | 24-rapid-fire-flashcards.md | 46 | — | …sually does — a Sec. 105 permit condition typically carries its own compliance deadline that a routine cycle doesn't, and IFSTA's field-logistics coverage is where that sequencing judgment gets taught | N |
| 503 | 24-rapid-fire-flashcards.md | 51 | — | …ts the width required for the occupant load the corridor actually serves — egress design sits at 2024 IBC Ch. 10, and a shortfall against the served load, not against the drawing alone, is the finding | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 504 | 24-rapid-fire-flashcards.md | 54 | — | the door's rating classification is a separate question | N |
| 505 | 24-rapid-fire-flashcards.md | 57 | — | …the shared corridor was sized for the combined load of both exits it now carries, not just the larger of the two individually — occupant load and egress capacity are taught together at 2024 IBC Ch. 10 | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 506 | 24-rapid-fire-flashcards.md | 60 | — | The path the signage promises no longer exists in the field — an existing-building egress maintenance failure at 2024 IFC Ch. 10, independent of which fix — sign or storage — happens first | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 507 | 24-rapid-fire-flashcards.md | 63 | — | 2024 IBC Ch. 6 — the label describes how fire-resistive the structural frame and major assemblies are meant to be, the baseline every later fire-resistance evaluation gets measured against | **Y** — IBC Ch. 6 = "Types of Construction" (codes.iccsafe.org, 2024 IBC TOC) |
| 508 | 24-rapid-fire-flashcards.md | 66 | — | unresolved trouble since then is a separate readiness question, and both ITM and impairment provisions sit at 2024 IFC Ch. 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 509 | 24-rapid-fire-flashcards.md | 69 | — | valve supervision sits at 2024 IFC Ch. 9, and back-dating a record to cover the gap would falsify it | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 510 | 24-rapid-fire-flashcards.md | 72 | — | standpipe component requirements sit within 2024 IFC Ch. 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 511 | 24-rapid-fire-flashcards.md | 75 | — | … it exists today would function if called on right now — ITM records, impairment history, and observed condition, all under 2024 IFC Ch. 9 — distinct from whether the original design was ever adequate | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 512 | 24-rapid-fire-flashcards.md | 78 | — | …t as found — apparatus access and key-box provisions sit at 2024 IFC Ch. 5, and the field obstruction defeats the access the road was approved to provide, whatever the pavement measures under the vans | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 513 | 24-rapid-fire-flashcards.md | 81 | — | The test's own honesty — fire-flow testing and water-supply data sit at 2024 IFC Ch. 5, and a result without a documented flow point and gauge point can't be verified as the design-basis condition | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 514 | 24-rapid-fire-flashcards.md | 84 | — | …tfall as the test result stands, rather than accepting an explanation in place of a re-test — flow-test evaluation is 2024 IFC Ch. 5 territory, and a margin problem doesn't resolve itself by narrative | **Y** — IFC Ch. 5 = "Fire Service Features" (apparatus access, water supply) (codes.iccsafe.org, 2024 IFC TOC) |
| 515 | 24-rapid-fire-flashcards.md | 87 | — | No — content and review triggers for the plan both sit at 2024 IFC Ch. 4, and a plan describing a floor layout that no longer exists doesn't meet its applicability just because a copy is on file | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 516 | 24-rapid-fire-flashcards.md | 90 | — | That the plan and the practiced behavior have drifted apart — evaluating drill quality against actual execution, not just frequency, is 2024 IFC Ch. 4 material | **Y** — IFC Ch. 4 = "Emergency Planning and Preparedness" (codes.iccsafe.org, 2024 IFC TOC) |
| 517 | 24-rapid-fire-flashcards.md | 93 | — | … assembly is broken at that point — construction-type classification sits at 2024 IBC Ch. 6, and firestopping continuity for that classification to hold in the field is verified against 2024 IFC Ch. 7 | **Y** — 2024 IFC Ch. 7 Sec. 703 = "Penetrations" and Sec. 701.5 maintaining protection; IBC Ch. 6 = "Types of Construction" per VERIFIED-LOCATIONS.md sec. D (codes.iccsafe.org, IFC2024P1 Ch. 7) |
| 518 | 24-rapid-fire-flashcards.md | 96 | — | …om the approved density-and-spacing calculation without documented re-approval — a system's performance depends on the array as a whole, and evaluating installed protection is 2024 IFC Ch. 9 territory | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 519 | 24-rapid-fire-flashcards.md | 99 | — | extinguisher placement sits at 2024 IFC Ch. 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 520 | 24-rapid-fire-flashcards.md | 102 | — | installed-protection evaluation covers reachability as well as operability, under 2024 IFC Ch. 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 521 | 24-rapid-fire-flashcards.md | 105 | — | …ng protection it depends on to function as a system does not — exterior-wall and opening-protection design sits at 2024 IBC Ch. 7, and confirming an opening still closes in the field is 2024 IFC Ch. 7 | **Y** — CORRECTED IFC Ch. 3 -> Ch. 7. IFC Ch. 3 "General Requirements" (Sec. 301-322) holds no opening-protective provision; door and window opening protectives, incl. closers and hold-opens, are IFC Ch. 7 Sec. 705 (codes.iccsafe.org, IFC2024P1 Ch. 3 and Ch. 7). IBC Ch. 7 exterior walls confirmed in VERIFIED-LOCATIONS.md sec. D |
| 522 | 24-rapid-fire-flashcards.md | 108 | — | …ved construction documents themselves — construction-document provisions sit at IFC Sec. 106 (IBC Sec. 107), and a device shortfall without a documented revision is a discrepancy against that baseline | **Y** — construction documents = 2024 IFC Sec. 106 / 2024 IBC Sec. 107 (codes.iccsafe.org) |
| 523 | 24-rapid-fire-flashcards.md | 111 | — | acceptance testing sits at 2024 IFC Ch. 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 524 | 24-rapid-fire-flashcards.md | 114 | — | installation evaluation sits at 2024 IFC Ch. 9 | **Y** — IFC Ch. 9 = "Fire Protection and Life Safety Systems" (codes.iccsafe.org, 2024 IFC TOC) |
| 525 | 24-rapid-fire-flashcards.md | 119 | — | occupancy classification and mixed-use provisions sit at 2024 IBC Ch. 3 | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 526 | 24-rapid-fire-flashcards.md | 122 | — | changed conditions like this are evaluated under 2024 IFC Sec. 102.3, cross-referenced against the classification framework at IBC Ch. 3 | **Y** — CORRECTED Ch. 11 -> Sec. 102.3, same evidence as row 198; IBC Ch. 3 = occupancy classification |
| 527 | 24-rapid-fire-flashcards.md | 125 | — | a sign showing the truncated quotient understates the actual load | N |
| 528 | 24-rapid-fire-flashcards.md | 128 | — | …ted figure, set at the higher of the two calculated loads — the calculation method is 2024 IBC Ch. 10, and posting the lower figure because it's used less often understates the room on its worse night | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 529 | 24-rapid-fire-flashcards.md | 131 | — | combined-load provisions sit at 2024 IBC Ch. 10 | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 530 | 24-rapid-fire-flashcards.md | 134 | — | …of use itself, not a fixed review interval — a use change that alters occupant density is exactly what 2024 IFC Ch. 10 addresses for existing buildings, feeding back into the calculation at IBC Ch. 10 | **Y** — occupant load is 2024 IFC Sec. 1004, in Ch. 10; both codes' Ch. 10 = "Means of Egress" (codes.iccsafe.org, IFC2024P1 Ch. 10; VERIFIED-LOCATIONS.md sec. D) |
| 531 | 24-rapid-fire-flashcards.md | 137 | — | The factor selection, not the arithmetic — occupant load calculation depends on matching the space to its correct density factor before dividing, and the method itself is taught at 2024 IBC Ch. 10 | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 532 | 24-rapid-fire-flashcards.md | 140 | — | the classification framework sits at IBC Ch. 3/Ch. 4, changed conditions at IFC Sec. 102.3 | **Y** — CORRECTED Ch. 11 -> Sec. 102.3, same evidence as row 198; IBC Ch. 3/Ch. 4 confirmed |
| 533 | 24-rapid-fire-flashcards.md | 143 | — | …lly present most of the time, not the easiest window — inspection for institutional and residential-care occupancy types is 2024 IFC Ch. 4 material, tied to the classification found at IBC Ch. 3/Ch. 4 | N |
| 534 | 24-rapid-fire-flashcards.md | 146 | — | …e classified use — occupancy-type inspection asks whether the space still functions the way its classification assumes, and a blocked marked path fails that directly, evaluated against 2024 IFC Ch. 10 | **Y** — IFC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IFC TOC) |
| 535 | 24-rapid-fire-flashcards.md | 149 | — | process-location provisions sit in the relevant IFC process chapter, hot work at Ch. 35 among them | **Y** — IFC Ch. 35 = welding and other hot work (VERIFIED-LOCATIONS.md sec. A) |
| 536 | 24-rapid-fire-flashcards.md | 152 | — | occupancy-type inspection for assembly spaces works from the current physical count under 2024 IBC Ch. 10 | **Y** — IBC Ch. 10 = "Means of Egress" (codes.iccsafe.org, 2024 IBC TOC) |
| 537 | 24-rapid-fire-flashcards.md | 155 | — | …g children needing staff-assisted evacuation are a materially different occupant profile than office workers, and that shift, not elapsed time, reopens the classification question under 2024 IBC Ch. 3 | **Y** — IBC Ch. 3 = "Occupancy Classification and Use" (codes.iccsafe.org, 2024 IBC TOC) |
| 538 | 24-rapid-fire-flashcards.md | 160 | — | a manual switch turns that into an operator habit rather than a built-in control, and spray-finishing requirements sit at 2024 IFC Ch. 24 | **Y** — IFC Ch. 24 = "Flammable Finishes" (codes.iccsafe.org, 2024 IFC TOC) |
| 539 | 24-rapid-fire-flashcards.md | 163 | — | hot-work provisions sit at 2024 IFC Ch. 35 | **Y** — IFC Ch. 35 = "Welding and Other Hot Work" (codes.iccsafe.org, 2024 IFC TOC) |
| 540 | 24-rapid-fire-flashcards.md | 166 | — | commercial cooking system coverage sits at 2024 IFC Ch. 6 | **Y** — 2024 IFC Ch. 6 Sec. 606 is titled "Commercial Cooking Equipment and Systems"; extinguishing-system service is Sec. 606.3.4 (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 541 | 24-rapid-fire-flashcards.md | 169 | — | machinery-room provisions sit at 2024 IFC Ch. 6 | **Y** — 2024 IFC Ch. 6 "Building Services and Systems" holds mechanical refrigeration at Sec. 608, incl. 608.9 refrigerant detection, 608.10.2 ventilation system and 608.14 mechanical ventilation exhaust (codes.iccsafe.org, IFC2024P1 Ch. 6) |
| 542 | 24-rapid-fire-flashcards.md | 172 | — | storage-versus-handling distinctions sit at 2024 IFC Ch. 50 | **Y** — 2024 IFC Ch. 50 splits Sec. 5004 "Storage" from Sec. 5005 "Use, Dispensing and Handling" (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 543 | 24-rapid-fire-flashcards.md | 175 | — | quantity compliance and containment compliance are separate tests, and cabinet requirements sit at 2024 IFC Ch. 57 | **Y** — liquid storage cabinets are 2024 IFC Sec. 5704.3.2, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 544 | 24-rapid-fire-flashcards.md | 178 | — | separation provisions sit at 2024 IFC Ch. 53 | **Y** — separation from incompatible materials is 2024 IFC Sec. 5303.7.1, in Ch. 53 (codes.iccsafe.org, IFC2024P1 Ch. 53) |
| 545 | 24-rapid-fire-flashcards.md | 181 | — | provisions sit at 2024 IFC Ch. 32 | **Y** — IFC Ch. 32 = "High-Piled Combustible Storage" (codes.iccsafe.org, 2024 IFC TOC) |
| 546 | 24-rapid-fire-flashcards.md | 184 | — | aerosol storage-quantity provisions evaluate what's physically on site regardless of merchandising label, and sit at 2024 IFC Ch. 51 | **Y** — IFC Ch. 51 = "Aerosols" (codes.iccsafe.org, 2024 IFC TOC) |
| 547 | 24-rapid-fire-flashcards.md | 187 | — | detection-arrangement provisions sit at 2024 IFC Ch. 50 | **Y** — detection of gas or vapor release is 2024 IFC Sec. 5001.3.3.8, in Ch. 50 "Hazardous Materials — General Provisions" (codes.iccsafe.org, IFC2024P1 Ch. 50) |
| 548 | 24-rapid-fire-flashcards.md | 190 | — | containment sizing is evaluated against stored capacity, not merely against whether the curb itself is undamaged, under 2024 IFC Ch. 57 | **Y** — spill control and secondary containment are 2024 IFC Sec. 5703.4, with Sec. 5704.3.7.3 for storage, in Ch. 57 (codes.iccsafe.org, IFC2024P1 Ch. 57) |
| 549 | 24-rapid-fire-flashcards.md | 193 | — | what's missing is field evidence the installed material was ever evaluated against it, a decorative-materials question addressed under 2024 IFC Ch. 8 | **Y** — IFC Ch. 8 = "Interior Finish, Decorative Materials and Furnishings" (codes.iccsafe.org, 2024 IFC TOC) |
| 550 | 24-rapid-fire-flashcards.md | 196 | — | interior-finish classification sits at 2024 IBC Ch. 8 | **Y** — IBC Ch. 8 = "Interior Finishes" (codes.iccsafe.org, 2024 IBC TOC) |

---

## Rows by file

| File | Rows | Cleared | Outstanding |
|---|---|---|---|
| 02-evaluation-mindset.md | 1 | 1 | 0 |
| 03-domain01-admin.md | 70 | 2 | 68 |
| 04-domain02a-egress-construction.md | 35 | 5 | 30 |
| 05-domain02b-readiness-flow-planning.md | 56 | 21 | 35 |
| 06-domain02c-acceptance-testing.md | 28 | 15 | 13 |
| 07-domain02d-exposures.md | 7 | 0 | 7 |
| 08-domain03-occupancies.md | 77 | 17 | 60 |
| 09-domain04-regulated-materials.md | 77 | 5 | 72 |
| 10-calc-workshop.md | 1 | 1 | 0 |
| 11-navigation-maps.md | 38 | 0 | 38 |
| 21-sim-exam-1.md | 50 | 8 | 42 |
| 22-sim-exam-2.md | 50 | 8 | 42 |
| 24-rapid-fire-flashcards.md | 60 | 9 | 51 |
| **TOTAL** | **550** | **92** | **458** |

---

## Notes for the reviewing SME

- **Clearing a chapter does not clear its sections.** Rows cleared above are cleared at the level
  stated in the evidence cell and no further. Sec. 109 is confirmed at **109.2** specifically.
- **IFSTA rows are entirely unverified.** No IFSTA location was checked. Every row citing the
  manual is N.
- **Never clear a joint `IFC/IBC Sec. NNN` row as one row.** The codes diverge from Sec. 106
  onward — IFC Sec. 109 is Inspections while IBC Sec. 109 is Fees. Each code needs its own check.
- **Rows citing the same chapter move together.** If a chapter attribution is wrong, every row
  carrying it is wrong; the "Rows by file" table above gives the blast radius per file.
