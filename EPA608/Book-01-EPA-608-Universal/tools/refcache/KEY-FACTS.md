# KEY-FACTS — regulatory numbers and dates for writers (EPA608 Book 1)

Compiled 2026-11-12 from the cached text in this folder (fetched 2026-11-12;
`index.json` gives each row's URL). Every value below was read in the cached
file named in the **Source** column, not recalled. Writers still cite the file
in `[VERIFY: <file stem> (<paragraph>)]` and re-read the passage before keying an
item. Anything not found in the cache is marked **GAP** (see `GAPS.md`).

Two rule sets now cover leak repair. Write every leak-repair item so it is
clear which one applies:

- **40 CFR 82.157** (Clean Air Act section 608): appliances with **50 lb or
  more** of a **class I or class II** refrigerant (CFC/HCFC, or a blend
  containing one). It no longer applies to appliances holding only substitute
  refrigerants (the 2020 rule rescinded that extension).
- **40 CFR 84.106** (AIM Act, the Oct 2024 Emissions Reduction and Reclamation
  rule): from **Jan 1 2026**, appliances with **15 lb or more** of an HFC, or
  of a substitute with **GWP above 53**. It excludes appliances that hold only
  an ozone-depleting refrigerant (those stay under 82.157) and excludes
  **residential and light commercial AC and heat pumps**.
- **The 2024 rule did NOT change the leak-rate percentages.** Both rules use 20 /
  30 / 10 percent. What changed is **which appliances are covered** (HFC and
  high-GWP substitutes, down to 15 lb) plus new automatic-leak-detection,
  reclaim and cylinder rules.
- **Pending, not final:** in May 2026 EPA proposed exempting road and intermodal
  transport refrigeration units from the 84.106 leak-repair rules
  (`hfc_regulatory_actions_err`, `hfc_high_level_refrigerant_fact_sheet_2026`).
  Teach current text and say "EPA has proposed..." only if the item needs it.
  Re-check before upload.

## 1. Leak repair (Type II / Type III, Core context)

| Fact | Value | Source (file, paragraph) | ID |
|---|---|---|---|
| 82.157 applicability | As of Apr 10 2020: full charge **≥ 50 lb** of class I or class II refrigerant; not appliances holding only substitutes | `cfr40_82_157` (a) | R078 |
| 84.106 applicability | **≥ 15 lb** of an HFC or a substitute with GWP > 53; excludes ODS-only appliances and residential/light-commercial AC and heat pumps; applies as of **Jan 1 2026** | `cfr40_84_106` (a)(1)-(4) | R096 |
| Leak-rate thresholds (both rules) | **20%** commercial refrigeration; **30%** industrial process refrigeration; **10%** comfort cooling and all other covered appliances (84.106 adds refrigerated transport to the 10% list) | `cfr40_82_157` (c)(2); `cfr40_84_106` (c)(2) | R078, R096 |
| Repair deadline | **30 days** after refrigerant is added to an appliance over the threshold (**120 days** if an industrial process shutdown is needed) | `cfr40_82_157` (d); `cfr40_84_106` (d) | R078, R096 |
| Who inspects | A certified technician conducts the leak inspection | `cfr40_82_157` (d)(1) | R078 |
| Verification tests | Initial test within the 30/120-day window; follow-up test within **10 days** of a successful initial test (or of reaching normal operating conditions if evacuated) | `cfr40_82_157` (e); `cfr40_84_106` (e) | R078, R096 |
| Repair extensions | Parts unavailable: up to 30 days after delivery, **not to exceed 180 days** (**270** with an industrial process shutdown) from the exceedance; also radiological contamination, other laws | `cfr40_82_157` (f) | R078 |
| Leak inspections after exceedance | Commercial/IPR **≥ 500 lb**: every three months until 4 quarters below threshold; commercial/IPR 50 (82.157) or 15 (84.106) to < 500 lb and comfort cooling/other: once per year until 1 year below threshold | `cfr40_82_157` (g)(1); `cfr40_84_106` (g)(1) | R078, R096 |
| Inspection exceptions | Insulated/inaccessible components, more than **two meters** above a support surface, unsafe to inspect | `cfr40_82_157` (g)(3) | R078 |
| Retrofit or retirement plan | Within **30 days** of the trigger; work finished within **one year** of the plan date (not more than 13 months) unless extended | `cfr40_82_157` (h), (i) | R078 |
| Chronic leakers | Leak **125%** or more of full charge in a calendar year: report to EPA by **March 1** of the next year (82.157: ≥ 50 lb; 84.106: ≥ 15 lb) | `cfr40_82_157` (j); `cfr40_84_106` (j) | R078, R096 |
| Purged refrigerant | Destroyed at **≥ 98%** efficiency is not counted toward the leak rate | `cfr40_82_157` (k) | R078 |
| Leak-repair records | Kept **at least three years**; full-charge records until three years after the appliance is retired | `cfr40_82_157` (l); `cfr40_84_106` (l) | R078, R096 |
| Automatic leak detection | Commercial refrigeration and IPR appliances with **≥ 1,500 lb** of HFC/GWP > 53 refrigerant; alerts at a loss of 50 lb or 10% of full charge (82.157 option) | `cfr40_84_108` (a); `cfr40_82_157` (g)(4)-(5) | R097, R078 |
| Full-charge methods | Four methods (manufacturer, calculation, measurement, established range midpoint) | `cfr40_82_152` "Full charge" | R074 |
| Appliance-type definitions | Commercial refrigeration = retail food and cold storage; comfort cooling = AC in occupied buildings incl. chillers; IPR = industrial processes, ice rinks, power generation | `cfr40_82_152` | R074 |

## 2. Evacuation and recovery (Core, Type II, Type III)

| Fact | Value | Source | ID |
|---|---|---|---|
| Table 1 location | 40 CFR 82.156(a), **Table 1 — Required Levels of Evacuation** (inches of Hg vacuum relative to 29.9 in Hg) | `cfr40_82_156` (a) Table 1 | R077 |
| Very high-pressure | 0 / 0 (equipment before / on-or-after Nov 15 1993) | `cfr40_82_156` Table 1 | R077 |
| High-pressure, < 200 lb | 0 / 0 | same | R077 |
| High-pressure, ≥ 200 lb | 4 / 10 | same | R077 |
| Medium-pressure, < 200 lb | 4 / 10 | same | R077 |
| Medium-pressure, ≥ 200 lb | 4 / 15 | same | R077 |
| Low-pressure | **25 mm Hg absolute** (both columns) | same | R077 |
| Equipment date | **November 15, 1993** splits the Table 1 columns and the small-appliance percentages | `cfr40_82_156` (a), (b) | R077 |
| Small appliances (Type I) | Equipment before Nov 15 1993: recover **80%**; on/after: **90%** if the compressor works, **80%** if it does not; or evacuate to **4 inches of Hg vacuum** | `cfr40_82_156` (b) | R077 |
| Non-major repair (no evacuation to Table 1) | Medium/high/very high: evacuate to **no higher than 0 psig** before opening; low-pressure: **pressurize to no higher than 0 psig** | `cfr40_82_156` (a)(2) area ("0 psig") | R077 |
| Pressurizing low-pressure systems | Refrigerant boiling at or below 85 °F at 29.9 in Hg: no methods that need later purging (e.g., nitrogen); above 85 °F: use heat first, nitrogen only beyond what heat reaches | `cfr40_82_156` | R077 |
| Major repair (definition) | Removal of the compressor, condenser, evaporator or auxiliary heat-exchange coil, or an opening of more than **4 square inches** of flow area for more than **15 minutes** | `cfr40_82_152` | R074 |
| System-dependent recovery limit | Not on appliances with more than **15 lb** unless permanently attached as a pump-out unit | `cfr40_82_156` (e) | R077 |
| Self-contained vs system-dependent | Self-contained works without the appliance's components; system-dependent needs them | `cfr40_82_152` | R074 |
| Pressure classes (at 104 °F, liquid-phase saturation pressure) | Low < **45 psia** (R-11, R-123, R-113, R-245fa); medium 45-170 psia (R-114, R-124, R-12, R-134a, R-500); high 170-355 psia (R-22, R-407A, R-407C, R-410A, R-502); very high > 355 psia or critical temp < 104 °F (R-13, R-23, R-503, R-508A/B) | `cfr40_82_152` | R074 |
| Small appliance (definition) | Fully manufactured, charged and hermetically sealed in a factory with **5 lb or less** of refrigerant (examples in the definition: refrigerators and freezers, medical/industrial research refrigeration, room/window/portable AC, PTHPs, dehumidifiers, under-the-counter ice makers, vending machines...; read the full list in the cache before keying) | `cfr40_82_152` | R074 |
| Disposal of small appliances (final processor) | Recover remaining refrigerant, or verify with a **signed statement** or contract; keep the statements **three years** | `cfr40_82_155` (b) | R076 |
| Recovery-equipment certification | Equipment certified by an EPA-approved testing organization to the Appendix B/C standards | `cfr40_82_158`; `cfr40_82_160` | R079, R080 |
| Test topics: speed-up methods, liquid first, wait for pressure rise, heat oil to **130 °F** (Type III), circulate water, recharge vapor first | EPA lists these as test topics (topic statements, not regulation text) | `epa608_test_topics` (Type 2, Type 3) | R003 |

## 3. Venting, sales, reclaim, records (Core)

| Fact | Value | Source | ID |
|---|---|---|---|
| Venting prohibition | Knowing release of class I/II refrigerants or substitutes during maintenance, service, repair or disposal is prohibited; three permitted releases (de minimis during good-faith recovery, normal operation e.g. leaks and mechanical purging, exempt substitutes) | `epa608_venting`; `cfr40_82_154` (a) | R010, R075 |
| Exempt substitutes | Four hydrocarbon refrigerants exempted from the venting prohibition (final rule linked on the page) | `epa608_venting` | R010 |
| Sales restriction | Class I/II refrigerant and, **starting Jan 1 2018**, non-exempt substitutes sold only to certified Type I/II/III/Universal technicians (or employers of one with proof) | `cfr40_82_154` (c)(1) | R075 |
| Small-can exception | Containers of **2 lb or less** of non-exempt MVAC substitute with a unique fitting and (if made on/after Jan 1 2018) a self-sealing valve may be sold to non-certified buyers | `cfr40_82_154` (c); `epa608_sales_restriction` | R075, R013 |
| 609 vs 608 purchases | 609-certified technicians may not buy refrigerant intended for stationary equipment | `epa608_sales_restriction` | R013 |
| Wholesaler records | Invoices with purchaser name, date, quantity | `epa608_sales_restriction` | R013 |
| Reclaim standard | Reclaimed refrigerant must meet **Appendix A (based on AHRI Standard 700-2016)**, verified per batch | `cfr40_82_164`; `cfr40_82F_appendix_A` | R082, R086 |
| Sale of recovered HFCs (AIM) | Recovered HFC refrigerant may be sold to a new owner only if reclaimed by a certified reclaimer to Appendix A (or other listed exceptions) | `cfr40_84_104` (a) | R095 |
| Reclaimed HFC content | From **Jan 1 2026**: "reclaimed" HFC may contain no more than **15% virgin** HFC by weight; label and records required | `cfr40_84_112` (a)-(d) | R099 |
| Servicing with reclaimed HFCs | From **Jan 1 2029**: supermarket systems, refrigerated transport and automatic commercial ice makers serviced with reclaimed refrigerant | `cfr40_84_112` (e) | R099 |
| Disposable cylinders | From **Jan 1 2028**: used disposable cylinders containing HFCs go for heel removal before discard | `cfr40_84_116` (a) | R101 |
| Technician certificate record | Keep a copy at the place of business until **three years** after no longer working as a technician | `cfr40_82_161` (a)(4) | R081 |
| General recordkeeping term | 82.166 records kept **at least three years** unless stated otherwise | `cfr40_82_166` | R083 |
| Certification does not expire | Credentials do not expire | `epa608_tech_cert_requirements` | R002 |

## 4. Law, phaseouts, penalties (Core)

| Fact | Value | Source | ID |
|---|---|---|---|
| Montreal Protocol | Agreed **1987**; 1992 amendment added HCFC phaseout | `ods_home_ac_r22`; `oz_international_actions` | R072, R060 |
| Class I (CFC) phaseout | Production/import ban **Jan 1 1996** (halons **Jan 1 1994**), with limited exemptions | `ods_phaseout_class_i` | R067 |
| HCFC-22 / R-22 | **2010**: no production/import of HCFC-22 and HCFC-142b except for equipment made before Jan 1 2010; **2020**: no production/import of HCFC-22; after 2020 only recycled, reclaimed or previously produced R-22 services existing equipment | `ods_phaseout_class_ii`; `ods_home_ac_r22` | R068, R072 |
| Other HCFCs | **2015**: no production/import except as refrigerants in equipment made before Jan 1 2020; **2030**: complete HCFC phaseout | `ods_phaseout_class_ii` | R068 |
| Clean Air Act penalty | **$124,426 per day per violation** (42 U.S.C. 7413(b), penalties assessed on or after Jan 8 2025; previous figure $121,275; statutory base $25,000) | `cfr40_19_4` Table 1 | R106 |
| Section 608 statute | 42 U.S.C. 7671g (national recycling and emission reduction program) | `usc42_7671g` | R103 |
| ODP scale | CFC-11 = 1.0; HCFCs 0.01-0.1; HFCs 0 (no chlorine) | `epa608_test_topics` (glossary pop-ups) | R003 |
| AIM Act | Enacted **Dec 27 2020**; EPA phases down HFC production/consumption, manages HFCs (subsection h) and sets technology transitions | `hfc_err_fact_sheet_2024`; `hfc_aim_background` | R038, R030 |
| Technology Transitions (residential/light commercial AC, heat pumps) | GWP limit **700**, compliance date **Jan 1 2025** (manufacture/import); May 2026 final revision lets systems made or imported **before Jan 1 2025** continue to be installed | `hfc_tt_final_rule_fact_sheet_2026`; `hfc_high_level_refrigerant_fact_sheet_2026` | R044, R043 |

## 5. Refrigerants and A2L/A3 (Core C.4)

| Fact | Value | Source | ID |
|---|---|---|---|
| A2L examples (SNAP, residential AC/HP) | HFC-32 (R-32): ODP 0, GWP **675**, **A2L**; R-454B: GWP **470**, A2L; R-452B GWP 700 A2L; R-454A 240; R-454C 150 (all A2L, "acceptable with use conditions") | `snap_residential_ac_heat_pumps` | R049 |
| Safety classes | ASHRAE Standard 34 class names (A1, A2L, A2, A3, B...) are shown on EPA's page only as an image; **name the classes, never reproduce the table** | `snap_refrigerant_safety` (figure alt text) | R048 |
| Refrigerant hazards | Toxicity, flammability, asphyxiation, physical hazards | `snap_refrigerant_safety` | R048 |
| No hydrocarbon retrofits | R-22a/propane etc. not approved for retrofits; propane in home AC is a fire/explosion hazard | `snap_r22a_safety_qa`; `ods_home_ac_r22`; `epa608_test_topics` | R054, R072, R003 |
| Blend compositions | SNAP blend table | `snap_blend_compositions` | R052 |

## 6. Safety, cylinders, shipping (Core C.7)

| Fact | Value | Source | ID |
|---|---|---|---|
| 80% cylinder fill | EPA lists "risks of filling cylinders more than **80 percent** full" as a test topic. **No cached regulation states 80%** as a rule (DOT uses filling-density tables) | `epa608_test_topics` (Core, Safety); `cfr49_173_304a` | R003, R114 |
| Recovery cylinder colors | Gray body, yellow top (test topic); never refill disposable cylinders | `epa608_test_topics` (Core, Safety) | R003 |
| Nitrogen for leak tests | Use nitrogen, never oxygen or compressed air; use a pressure regulator and relief valve | `epa608_test_topics` (Core, Safety) | R003 |
| Shipping labels | Refrigerant identification and DOT classification tag (test topic); general hazmat labeling rule | `epa608_test_topics`; `cfr49_172_400` | R003, R115 |
| Cylinder shipping (DOT) | General requirements for compressed gases in cylinders | `cfr49_173_301`; `cfr49_173_304a` | R113, R114 |
| PPE | Employer hazard assessment and PPE (29 CFR 1910.132), eye/face (1910.133), hand (1910.138) | `cfr29_1910_132/133/138` | R110-R112 |
| Compressed gases (OSHA) | 29 CFR 1910.101 | `cfr29_1910_101` | R109 |
| Equipment-room sensors | ASHRAE 15 oxygen-deprivation sensor with all refrigerants; refrigerant sensor for R-123 (test topics; ASHRAE 15 named only) | `epa608_test_topics` (Type 2/3 Safety) | R003 |
| Asphyxiation, frostbite, cardiac effects | Listed as exposure risks (test topic) | `epa608_test_topics` (Core, Safety) | R003 |

## 7. Exam facts (Ch1 only; EXAM-FACTS.md is the authority)

| Fact | Value | Source | ID |
|---|---|---|---|
| Test structure | 25 Core (Group 1) + 25 per type; Universal = 100; may be taken at once or by combining passing scores | `cfr40_82F_appendix_D` (d) | R091 |
| Passing score | **70%** closed-book Type I/II/III/Universal; Type I mail-in **84%**; mail-in Type I cannot count toward Universal | `cfr40_82F_appendix_D` (a), (e) | R091 |
| Open-book Core | Cannot be used for Universal; Core must be proctored | `epa608_tech_cert_requirements` | R002 |
| Wallet card | Within 30 days of the test | `cfr40_82F_appendix_D` (f) | R091 |

## 8. GAP (not in the cache — do not key items on these without a new tier-1 source)

| Wanted | Status |
|---|---|
| Maximum leak-test pressure for low-pressure centrifugal chillers (Type III topic) | **GAP**: no cached tier-1 text states a psig value (it is an ASHRAE/manufacturer value). Teach "never exceed the maximum test pressure set by the manufacturer/rupture disc" or cut. |
| High-pressure cut-out level of recovery devices used on low-pressure appliances (Type III topic) | **GAP**: value not in cached text |
| Rupture-disc setting on low-pressure chillers | **GAP**: value not in cached text |
| Per-section passing rule for Universal (70% on EACH section?) | **GAP**: Appendix D states 70% for the Universal test; per-section scoring is program practice, not in the cached regulation. Say "confirm with your testing program". |
| Exact HCFC-123 management dates (fact sheet) | **GAP**: `ods_hcfc_123` page too thin (56 words; links to a PDF not cached) |
| Oct 2024 ER&R final rule full text (Federal Register) | **GAP**: federalregister.gov served a bot check; the rule TEXT is covered by 40 CFR Part 84 Subpart C on LII and EPA fact sheets |
| May 2026 FR document 2026-10388 | **GAP**: bot check; covered by EPA's May 2026 fact sheet (proposed TRU exemption only) |
| NIOSH pocket-guide exposure limits for R-12, R-22, phosgene | **GAP**: 403 |
| Cylinder-handling guidance pages (OSHA topic pages, PHMSA) | **GAP**: 403; regulation text (29 CFR / 49 CFR on LII) is cached instead |
| Revised 2027 question bank (A2L/A3 content, ~400 items) | SECONDARY only (EXAM-FACTS §5); no EPA page; word as "reported by the certifying organizations" |
