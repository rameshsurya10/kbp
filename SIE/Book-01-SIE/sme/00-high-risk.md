# High-risk rows (cross file for tools/merge_sme.py)

Seeded in SIE Task 2 (2026-10-13) from EXAM-FACTS §5-7 and spec §6.2. These
are the facts most likely to be wrong in a live finance book: in-transition
rules, dollar thresholds, ages and day counts. **There is no hired SME**: each
row is cleared from the cited PRIMARY refcache file, hedged in print, or the
claim is cut. Every row is re-checked at the Dec 7 lock week (Task 21).

How to use:
- Rows start as `SME` (open): the book text does not exist yet. When a chapter
  prints the claim, the chapter's ledger row points here; the source-verification
  agent (Task 20) fills `file:line` with every printed location, re-reads the
  cited passage, and sets the result (Y / FETCHED-Y / CHANGED / HEDGED).
- "Primary" names the refcache file (tools/refcache/) to read first. A row
  marked *(gap)* has no cached primary yet: fetch one into the refcache before
  any chapter prints the claim, or hedge or cut it.
- Values in the claim column are what Gate 0 research found; they are
  **claims to verify, not facts to copy**.
- Never print a key letter here.

## 1. High-risk seeded rows

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | (seed) EXAM-FACTS §6 | FINRA Rule 3220 gift limit $300 per person per year, effective Mar 30, 2026 | finra_rule_3220.txt; finra_notice_26_05.txt; finra_weekly_2026_02_18.txt (https://www.finra.org/rules-guidance/notices/26-05) | SME | teach $300; $100 only as dated history |
| 2 | (seed) EXAM-FACTS §6 | Non-cash comp rules 2310/2320/2341/5110 aligned to $300 | finra_notice_26_05.txt (conforming changes); finra_rule_2310/2320/2341/5110.txt | SME | state no non-cash figure unless that rule's own text shows it |
| 3 | (seed) EXAM-FACTS §6 | MSRB G-20 gift limit $300; operative Jun 1, 2026 (FINRA-member dealers), Dec 1, 2026 (municipal advisors, bank dealers) | msrb_notice_2026_04.txt; msrb_rule_g_20.txt | SME | both dates passed by launch; print the dates anyway |
| 4 | (seed) EXAM-FACTS §6 | Rule 3290 approved Sept 15, 2026; effective date not yet announced; outline cites 3270/3280 | finra_weekly_2026_09_16.txt; finra_rule_3270.txt; finra_rule_3280.txt | SME | dated box in Ch17 only; HEDGED expected; recheck at lock week |
| 5 | (seed) EXAM-FACTS §5 | SIE retake waits now 30 / 30 / 180 days (3rd+ failure within 2 years) | finra_sie_faq.txt; finra_rule_1210.txt | SME | Ch1 only, dated |
| 6 | (seed) EXAM-FACTS §5 | Amended 15 / 15 / 60-day waits filed (SR-FINRA-2026-014) but not yet in effect | finra_sr_2026_014.txt; finra_weekly_2026_07_01.txt; sec_notice_34_105885.txt | SME | HEDGED expected ("until FINRA announces the start date …") |
| 7 | (seed) EXAM-FACTS §6 | Standard settlement T+1 (Rule 15c6-1), compliance May 28, 2024 | ecfr_17cfr240_15c6_1.txt; sec_t1_investor_bulletin.txt; sec_t1_fact_sheet.txt | SME | T+2 only as dated history |
| 8 | (seed) spec §6.2 | T+1 exceptions (e.g. parties' express agreement; certain firm-commitment offerings; exempt securities) | ecfr_17cfr240_15c6_1.txt paragraphs (a)-(c) | SME | teach only what 15c6-1 itself says |
| 9 | (seed) spec §6.2 | Under T+1 the ex-dividend date is the record date (same business day) | investor_gov_ex_dividend.txt; sec_t1_investor_bulletin.txt | SME | also drives sie_calc ex_date_t1; weekend record date -> prior business day (investor_gov_ex_dividend.txt l.6); a dividend of 25%+ of the stock's value follows a special rule (l.38): do not teach it as the general case |
| 10 | (seed) EXAM-FACTS §6 | IRA contribution limit $7,500 for tax year 2026 | irs_ir_2025_111_2026_limits.txt; irs_ira_contribution_limits.txt | SME | printed tax year decided at lock week (2027 limits ~Nov 2026) |
| 11 | (seed) EXAM-FACTS §6 | IRA catch-up (age 50+) $1,100 for tax year 2026 | irs_ir_2025_111_2026_limits.txt | SME | name the tax year |
| 12 | (seed) EXAM-FACTS §6 | RMDs begin at age 73 | irs_rmd_topic.txt; irs_pub_590b.txt | SME | check the printed age against the birth-year rule |
| 13 | (seed) spec §6.2 | SIPC protects up to $500,000 per customer, including up to $250,000 cash | sipc_what_sipc_protects.txt | SME | |
| 14 | (seed) spec §6.2 | Currency transaction report for cash over $10,000 in one business day (aggregated) | ecfr_31cfr1010_311.txt; fincen_ctr_faq.txt | SME | |
| 15 | (seed) spec §6.2 | Broker-dealer SAR threshold $5,000 | ecfr_31cfr1023_320.txt; fincen_sar_faq_2025_10.txt | SME | |
| 16 | (seed) spec §6.2 | Reg T initial margin 50% | ecfr_12cfr220.txt (§220.12 supplement) | SME | |
| 17 | (seed) spec §6.2 | FINRA margin minimums: $2,000 minimum equity; 25% maintenance on long positions | finra_rule_4210.txt | SME | |
| 18 | (seed) spec §6.2 | Pattern day trader minimum equity $25,000 | finra_notice_26_10.txt l.26 'pattern day trader and the $25,000 pattern day trader minimum' (replaced); finra_rule_4210.txt (current text has intraday margin (a)(17)-(19), (d)(2), no PDT section; 'Amended by SR-FINRA-2025-017 eff. June 4, 2026'); finra_weekly_2026_04_15.txt; finra_investor_intraday_margin.txt | HEDGED | Task 2 FINDING: the PDT designation and $25,000 minimum were REPLACED by intraday margin standards eff. Jun 4, 2026, optional phase-in to Oct 20, 2027 (Notice 26-10 l.12, l.37-38). The Oct 2025 outline predates this. Controller ruling needed on how Ch13 teaches margin/day trading | <!-- controller ruling 2026-10-13: teach as in-transition, dated; no item keys on the figure -->
| 19 | (seed) spec §6.2 | Record retention: 6 years / 3 years by record type; first 2 years easily accessible | ecfr_17cfr240_17a_4.txt; finra_rule_4511.txt | SME | name the record type with each period |
| 20 | (seed) spec §6.2 | Written complaints and reportable events: 30 calendar days; quarterly complaint statistics | finra_rule_4530.txt | SME | |
| 21 | (seed) spec §6.2 | MSRB G-37 de minimis $250 per election (contributor entitled to vote) | msrb_rule_g_37.txt | SME | two-year ban on municipal securities business |
| 22 | (seed) spec §6.2 | 529 plan figures (qualified expenses, K-12 limit, gift-tax treatment of contributions) | irs_529_plans_qa.txt | SME | K-12 limit changed by 2025 legislation: name the year or omit the figure |
| 23 | (seed) spec §6.2 | ABLE account figures (annual contribution limit, age-of-onset rule) | irs_able_accounts.txt | SME | age-of-onset rule changes in 2026: name the year |
| 24 | (seed) spec §6.2 | Rule 144 holding period: 6 months (reporting issuer) / 1 year (non-reporting) | ecfr_17cfr230_144.txt (d) | SME | |
| 25 | (seed) spec §6.2 | Rule 144 volume limit: greater of 1% of outstanding or 4-week average weekly volume | ecfr_17cfr230_144.txt (e) | SME | |
| 26 | (seed) spec §6.2 | Form 144 notice: over 5,000 shares or $50,000 in 3 months | ecfr_17cfr230_144.txt (h) | SME | |
| 27 | (seed) spec §6.2 | Accredited investor: $1 million net worth excluding primary residence; $200,000 / $300,000 income | ecfr_17cfr230_501.txt (a) | SME | |
| 28 | (seed) spec §6.2 | Rule 5130 de minimis: restricted persons' beneficial interest ≤ 10% | finra_rule_5130.txt | SME | |
| 29 | (seed) EXAM-FACTS §2 | 80 items: 75 scored + 5 unscored pretest | _reference_only/finra_sie_content_outline_2025_10.txt (outline is citable; ruling) | SME | never "85 / 10" except dated history |
| 30 | (seed) EXAM-FACTS §2 | Time 1 hour 45 minutes (105 min) | finra_sie_exam_page.txt; outline | SME | |
| 31 | (seed) EXAM-FACTS §2 | Passing score 70, scaled and equated (not 70% correct) | finra_sie_exam_page.txt; finra_sie_faq.txt | SME | never convert to a raw score |
| 32 | (seed) EXAM-FACTS §4 | Fee $100; age 18+; no sponsorship; test center or online; valid 4 years | finra_sie_exam_page.txt; finra_sie_faq.txt | SME | |
| 33 | (seed) EXAM-FACTS §6 | Reg S-P amendments: compliance Dec 3, 2025 (larger entities), Jun 3, 2026 (smaller) | sec_reg_sp_2024_fact_sheet.txt; ecfr_17cfr248_subpart_a.txt (current text) | SME | fetch the SEC adopting release or hedge; outline depth only |
| 34 | (seed) spec §6.2 | Rule 2165 temporary hold on disbursements: 15 business days, extendable by 10 | finra_rule_2165.txt | SME | |
| 35 | (seed) spec §6.2 | CE Regulatory Element annually; Firm Element | finra_rule_1240.txt | SME | |
| 36 | (seed) spec §6.2 | Form U4 amendments within 30 days; Form U5 within 30 days of termination | finra_bylaws_art_v_sec2_application.txt; finra_bylaws_art_v_sec3_termination.txt; finra_notice_25_09.txt | SME | |
| 37 | (seed) spec §6.2 | Statutory disqualification: 10-year lookback for certain convictions (Exchange Act §3(a)(39)) | usc_15_78c.txt (2023 ed.) | SME | |

## 2. Notes

- Rows 33 and 35-37 were gaps at seeding; their primary sources were fetched
  in Task 2 (Rule 1240, By-Laws Art. V §§2-3, Notice 25-09, 15 U.S.C. 78c,
  the SEC Reg S-P fact sheet).
- Row 18 (ESCALATE): see the Task 2 finding in CONVENTIONS (rule-currency list). Add Rule 4210 to the EXAM-FACTS §9 lock-week list.
- Row 33: EXAM-FACTS sourced the Reg S-P compliance dates to a law firm, which
  never clears a row; clear them from the SEC fact sheet now cached, or print no date.
