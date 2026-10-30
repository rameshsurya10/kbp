# CONVENTIONS — SIE Exam Study Guide 2027 (SIE Book 1)

Rebuilt 2026-10-22. The original lived in the gitignored ledger
`.superpowers/sdd/2026-10-13-sie-book1/` and was lost in a repo restore (about
2026-10-21). This copy is a **real, tracked file in the book folder**, so it can
no longer disappear with the ledger. It was reconstructed from the plan
(`docs/superpowers/plans/2026-10-13-sie-book1.md`), the spec, `ITEM-FORMAT.md`,
the `qa/` gate docstrings and the approved Ch2–5 manuscripts.

Precedence: **parser > ITEM-FORMAT.md > this file > the plan.** Where this file
quotes a number from the plan, the plan's Global Constraints are the authority.

## 1. Voice, spelling, layout

- **Author:** Elliot Mayfield (shared pen name with PSI Real Estate). Plain,
  adult, second person. Honest about limits ("where a number changes, this book
  dates it and tells you where to check"). No hype, no exclamation marks.
- **US spelling only:** license, defense, center, favor, analyze, check,
  program, behavior, labor, fulfill. Grep the built PDF for -ise/-our/licence.
- **Numbers:** dollars with cents in calculations ($53.00); yields and percents
  to 2 decimals (5.26%); "basis points" spelled out in teaching, "bp" allowed in
  tables. Dates as "March 30, 2026" in prose.
- B&W interior: no color wrappers, no meaning carried by color.
- **Never start a paragraph with `**1. `** (FLASH_RE). Steps are `1. ` lists or
  `**Step 1:**`.

## 2. Exam facts (copy from EXAM-FACTS.md only)

75 scored + 5 pretest = 80 items; 105 minutes; S1 16%/12, S2 44%/33, S3 31%/23,
S4 9%/7; passing score 70, **scaled, not 70% correct**; $100; age 18+; no
sponsorship; valid 4 years. Retakes: print the dated two-version wording from
EXAM-FACTS §5 in Ch1 only.

**Never state:** a raw-score cut, a pass rate, that the SIE alone permits
selling securities, exam-day details not in EXAM-FACTS, or "85 questions / 10
pretest" except as dated history.

## 3. Claims and trademark

- First use in front matter and Ch1: "SIE®", "Securities Industry Essentials®",
  "FINRA®". Plain after that.
- Disclaimer verbatim from EXAM-FACTS §8 on the copyright page, in Ch1, and on
  the back cover.
- Allowed: "follows FINRA's published content outline (October 2025)".
- **Banned:** official, FINRA-approved, FINRA-aligned, endorsed, real/actual exam
  questions, guarantee, pass rate, pass on your first try, #1, best, ultimate,
  proven, **Smart SIE**. No FINRA logo.
- **No investment advice.** Every example is "what the exam expects you to
  know". No buy/sell views, return promises or rising-arrow art.
- Metadata: no dollar/income figures in title, subtitle, keywords or cover. No
  QR codes, no online-only content. Every count on the cover/listing equals the
  built book.

## 4. Sources

**Primary only** clears a tag: finra.org (rulebook, notices, weekly updates),
ecfr.gov, sec.gov / investor.gov, msrb.org, irs.gov, federalreserve.gov (and
regional Fed banks for definitions), treasury.gov / treasurydirect.gov / OFAC,
fincen.gov, sipc.org, fdic.gov, bea.gov / bls.gov, nasaa.org, uscode.house.gov,
theocc.com (fact-check only; nothing from the ODD is copied).

**Never** cleared by: law firms, trade press, prep vendors, Wikipedia,
Investopedia, AARP. Secondary-only facts are hedged in print or cut.

- Cache before citing: `python3 tools/fetch_refcache.py` → `tools/refcache/`
  (+ `index.json`). A tag may only cite a cached file or a primary URL.
- Tag form: `[VERIFY: <refcache stem or file> <section>]` on the same line as
  the claim (teaching sentence or key line), never in a stem or distractor.
- In-transition facts carry a printed date and "check finra.org" (or irs.gov).

### 4b. Calculation annotations

`<!-- calc: <type> k=v ... -> <result> -->`; types and parameters are the
`qa/sie_calc.py` docstring. Rounding: a stated number equals the true value
rounded to the decimals written; % and $ use 2 decimals unless exact. In prose:
`A / B x 100 = C`, then "%" in words (ITEM-FORMAT §1d).

## 5. Brand / secondary-domain list

Mirrors `qa/source_domain_check.py` BRAND_RE; add to both together. Never named
or cited anywhere: Wikipedia, Investopedia, Smart SIE, Kaplan, For Dummies,
Achievable, ExamFX, Securities Training Corp / STC, Knopman, Pass Perfect,
Solomon Exam, Series 7 Guru, Test Prep Books, Mometrix, NS Publications,
Milestone EdSuccess, Northgate Test Prep, ExamCore, Test Ace Academy,
davispolk.com, morganlewis.com, willkie.com, aarp.org.

## 6. Real-issuer grep list (reviewer grep; 0 hits as examples)

No real company, ticker or fund family as an example issuer or investment.
Regulators, exchanges, clearing agencies and statutes named as market
infrastructure (SEC, FINRA, MSRB, Cboe, NYSE, Nasdaq, DTC, NSCC, OCC, SIPC,
FDIC, the Fed) are allowed.

```
grep -nEi "\b(apple|microsoft|amazon|alphabet|google|meta|facebook|tesla|nvidia|berkshire|exxon|chevron|walmart|coca-cola|pepsi|disney|netflix|ibm|intel|jpmorgan|goldman|morgan stanley|citigroup|wells fargo|bank of america|vanguard|fidelity|blackrock|ishares|spdr|schwab|state street|invesco|pimco|t\. rowe|franklin templeton|american funds|berkshire|AAPL|MSFT|AMZN|TSLA|SPY|QQQ|VOO)\b" manuscript/*.md
```

## 7. Figures

Original code-drawn SVG line art in `figures/src/` only; B&W; labels ≥ 7 pt at
placed width; numbered F1–F10 by first reference; placement lines and credit
line exactly as in `figures/SOURCES.md`. Rebuild with
`python3 figures/build_svgs.py`. Every SVG validates as XML.

## 8. Fictional name registry

Fictional names only. Register every new issuer, fund, firm or person here
**before** using it. No name is reused across the two practice exams; chapter
names may not appear in either exam. Reserved for ITEM-FORMAT's example only:
**Quillon Mills Inc.**

| Name | Kind | Used in |
|---|---|---|
| Harbor Ridge Corp. | issuer | Ch5 |

Generic forms ("a customer", "a corporation", "an investor") are preferred and
need no registry row.

## 9. Rule currency (print exactly this, dated)

- **T+1** standard settlement (SEC Rule 15c6-1, compliance May 28, 2024). T+2 only
  as history.
- **Gift limit $300** (FINRA Rule 3220, effective March 30, 2026) and **MSRB G-20
  $300**. No non-cash-comp figures (2310/2320/2341/5110) unless their own primary
  source is fetched.
- **Rule 3290** approved September 15, 2026, effective date TBD: teach 3270/3280;
  one dated box in Ch17. Items must not depend on 3290's status.
- **IRA/RMD/contribution figures** always name their tax year. Publish decision
  2026-10-22 (upload as soon as ready): print the **latest IRS-published** year
  with its year named; re-upload the interior when IRS publishes 2027 figures.

## 10. Items (summary — ITEM-FORMAT.md is the contract)

- 4 options, one key; rationale "Correct: … Why not the others: A …; B …; D …"
  naming a concrete error per distractor.
- Key letters ≈ 25% each per file; max run 2; no repeated 4-window; keyed option
  is the longest in ≤ 35% of items; no lone hedged / two-clause / "generally" key.
- Prefer scenario and application stems; each exam ≥ 40% application/analysis.
- **NO TEXT REUSE** with PSI RE or any source (cross_dupe 0, source_overlap 0,
  shared_runs 7 read by hand).
- Allocation: Ch2 40, Ch3 32, Ch4 24, Ch5 40, Ch6 45, Ch7 30, Ch8 45, Ch9 45,
  Ch10 34, Ch11 25, Ch12 50, Ch13 40, Ch14 32, Ch15 24, Ch16 40, Ch17 54;
  exams 2 × 75 at 12/33/23/7 (part a 6/17/12/3, part b 6/16/11/4). Total 750.

## 11. Process

- No agent `git add` / `git commit` (user commits).
- One writer per file; fix rounds queued.
- Reports never print key letters or key sequences.
- Every chapter and exam gets a blind solve of a keyless copy.
- KDP: user confirms every irreversible step; click nothing on a pricing page
  before the user's explicit Publish OK.
