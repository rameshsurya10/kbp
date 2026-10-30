"""Generate the Sources list in manuscript/99-back-matter.md.

A source is listed only if the manuscript actually relies on it: its refcache
file name (tools/refcache/index.json "file", without .txt) must appear inside
at least one [VERIFY: ...] tag in manuscript/*.md. Rows fetched only as a
reference corpus or only for fact-checking, and never cited in a VERIFY tag,
are left out. Rows that share a URL are listed once.

Each listed row prints as "Title. URL" under a group heading (FINRA; SEC and
federal regulations; MSRB; IRS and Treasury; other federal and statutory
bodies). Only primary sources may be cited (plan "Accuracy"): a row whose URL
is a secondary or vendor domain (qa/source_domain_check.BRAND_RE) stops the
build. DISPLAY overrides the refcache title where the cache title carries
working notes (fetch method, facts quoted, etc.) that must not print. The block between the SOURCES:BEGIN and SOURCES:END markers is
rewritten; do not hand-edit it.

Usage:
    python3 tools/build_sources.py           # rewrite the block
    python3 tools/build_sources.py --check   # exit 1 if the block is stale
    python3 tools/build_sources.py --list    # print cited and uncited rows
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
INDEX = ROOT / "tools" / "refcache" / "index.json"
BACK = MANUSCRIPT / "99-back-matter.md"
BEGIN = "<!-- SOURCES:BEGIN -->"
END = "<!-- SOURCES:END -->"
VERIFY_RE = re.compile(r"\[VERIFY:[^\]]*\]")

# The secondary/vendor domain pattern is shared with the printed-text gate.
sys.path.insert(0, str(ROOT / "qa"))
from source_domain_check import BRAND_RE  # noqa: E402

# (heading, predicate on the refcache file stem), first match wins. Refcache
# file names start with the issuer (Task 2 Step 5).
GROUPS = [
    ("FINRA rules, notices and guidance", lambda s: s.startswith("finra_")),
    ("SEC rules and federal regulations",
     lambda s: s.startswith(("sec_", "ecfr_", "investor_gov_", "cfr_"))),
    ("Municipal Securities Rulemaking Board", lambda s: s.startswith("msrb_")),
    ("Internal Revenue Service and U.S. Treasury",
     lambda s: s.startswith(("irs_", "treasury_", "treasurydirect_", "ofac_"))),
    ("Other federal and statutory sources", lambda s: True),
]

# Print titles for rows whose cache title carries working notes (fact-check
# flags, facts quoted, fetch notes). Added with the back matter, 2026-10-22.
DISPLAY: dict[str, str] = {
    '_reference_only/finra_sie_content_outline_2024': 'FINRA, SIE Content Outline (2024 edition, superseded)',
    '_reference_only/finra_sie_content_outline_2025_10': 'FINRA, SIE Content Outline (October 2025)',
    'bea_composite_indexes_1980': 'BEA news release, Composite Indexes of Leading, Coincident, and Lagging Indicators',
    'bea_nipa_glossary': 'BEA, Glossary: National Income and Product Accounts',
    'ecfr_12cfr220': '12 CFR Part 220, Regulation T',
    'ecfr_17cfr229_202': "17 CFR 229.202, Regulation S-K Item 202, Description of registrant's securities",
    'ecfr_17cfr230_134': '17 CFR 230.134, Rule 134, Communications not deemed a prospectus',
    'ecfr_17cfr230_145': '17 CFR 230.145, Rule 145, Reclassifications and mergers',
    'ecfr_17cfr230_415': '17 CFR 230.415, Rule 415, Shelf registration',
    'ecfr_17cfr230_433': '17 CFR 230.433, Rule 433, Conditions for free writing prospectuses',
    'ecfr_31cfr501_603': '31 CFR 501.603, Reports of blocked property',
    'fed_designated_fmus': 'Federal Reserve Board, Designated Financial Market Utilities',
    'fincen_history_aml_laws': 'FinCEN, History of Anti-Money Laundering Laws',
    'finra_about': 'FINRA, About FINRA',
    'finra_form_u4': 'FINRA Form U4, Uniform Application for Securities Industry Registration or Transfer',
    'finra_investor_bond_yield': 'FINRA Investor Insights, Bond Yield and Return',
    'finra_investor_bonds': 'FINRA Investor Insights: Bonds',
    'finra_investor_options': 'FINRA Investor Insights, Options',
    'finra_investor_stocks': 'FINRA Investors, Stocks',
    'finra_notice_25_09': 'FINRA Regulatory Notice 25-09',
    'finra_notices_2026_10_22': 'FINRA, Regulatory Notices listing (checked October 22, 2026)',
    'finra_qualification_exams_page': 'FINRA, Qualification Exams page',
    'finra_rule_2360': 'FINRA Rule 2360, Options',
    'finra_sanction_guidelines': 'FINRA Sanction Guidelines',
    'investor_gov_12b1_fees': 'Investor.gov glossary, Distribution and/or Service (12b-1) Fees',
    'investor_gov_adrs': 'Investor.gov glossary, American Depositary Receipts (ADRs)',
    'investor_gov_blue_sky_laws': 'Investor.gov, Blue Sky Laws',
    'investor_gov_bonds': 'Investor.gov, Bonds',
    'investor_gov_breakpoint_discounts': 'Investor.gov glossary, Breakpoint Discounts or Sales Charge Discounts',
    'investor_gov_callable_bonds': 'Investor.gov glossary, Callable or Redeemable Bonds',
    'investor_gov_churning': 'Investor.gov glossary, Churning',
    'investor_gov_convertible_securities': 'Investor.gov glossary, Convertible Securities',
    'investor_gov_cumulative_voting': 'Investor.gov glossary, Cumulative Voting',
    'investor_gov_deferred_sales_charge': 'Investor.gov glossary, Deferred Sales Charge',
    'investor_gov_etf_bulletin': 'Investor.gov, Updated Investor Bulletin: Exchange-Traded Funds (ETFs)',
    'investor_gov_ex_dividend': 'Investor.gov, Ex-Dividend Dates: When Are You Entitled to Stock and Cash Dividends',
    'investor_gov_expense_ratio': 'Investor.gov glossary, Expense Ratio',
    'investor_gov_front_end_load': 'Investor.gov glossary, Front-End Load',
    'investor_gov_insider_trading': 'Investor.gov glossary, Insider Trading',
    'investor_gov_international_investing': 'Investor.gov Investor Bulletin, International Investing',
    'investor_gov_market_manipulation': 'Investor.gov glossary, Market Manipulation',
    'investor_gov_mf_classes_bulletin': 'Investor.gov Updated Investor Bulletin, Mutual Fund Classes',
    'investor_gov_mf_etf_characteristics': 'Investor.gov Investor Bulletin, Characteristics of Mutual Funds and Exchange-Traded Funds',
    'investor_gov_mf_etf_fees_bulletin': 'Investor.gov Investor Bulletin, Mutual Fund and ETF Fees and Expenses',
    'investor_gov_mutual_fund_classes': 'Investor.gov glossary, Mutual Fund Classes',
    'investor_gov_mutual_funds': 'Investor.gov, Mutual Funds',
    'investor_gov_nav': 'Investor.gov glossary, Net Asset Value',
    'investor_gov_primary_market': 'Investor.gov glossary, Primary Market',
    'investor_gov_publicly_traded_cefs': 'Investor.gov, Publicly Traded Closed-End Funds',
    'investor_gov_pump_and_dump': 'Investor.gov, Pump and Dump Schemes',
    'investor_gov_sales_charge': 'Investor.gov glossary, Sales Charge or Sales Load',
    'investor_gov_secondary_market': 'Investor.gov glossary, Secondary Market',
    'investor_gov_state_securities_regulators': 'Investor.gov, State Securities Regulators',
    'investor_gov_stocks': 'Investor.gov, Stocks',
    'investor_gov_surrender_charge': 'Investor.gov glossary, Surrender Charge',
    'investor_gov_uits': 'Investor.gov glossary, Unit Investment Trusts (UITs)',
    'investor_gov_variable_annuities': 'Investor.gov, Variable Annuities',
    'irs_pub_575': 'IRS Publication 575 (2025), Pension and Annuity Income',
    'msrb_about': 'MSRB, About the Municipal Securities Rulemaking Board',
    'msrb_rule_g_11': 'MSRB Rule G-11, Primary Offering Practices',
    'richmondfed_imm_ch01_money_market': 'Federal Reserve Bank of Richmond, Instruments of the Money Market, Ch. 1 The Money Market',
    'richmondfed_imm_ch04_large_cds': 'Federal Reserve Bank of Richmond, Instruments of the Money Market, Ch. 4 Large Negotiable CDs',
    'richmondfed_imm_ch10_bankers_acceptances': 'Federal Reserve Bank of Richmond, Instruments of the Money Market, Ch. 10 Bankers Acceptances',
    'sec_edgar_cumulative_preferred_424b5': 'Issuer prospectus supplement, cumulative redeemable perpetual preferred shares',
    'sec_edgar_mbs_etf_485bpos': 'Fund registration statement, mortgage-backed securities ETF',
    'sec_edgar_mf_prospectus_loi_497': 'SEC EDGAR, mutual fund prospectus (Form 497), January 3, 2025',
    'sec_edgar_noncumulative_preferred_424b5': 'Issuer prospectus supplement, fixed rate noncumulative perpetual preferred stock',
    'sec_edgar_participating_preferred_cod': 'Issuer certificate of designations, Series A Junior Participating Preferred Stock',
    'sec_edgar_va_sai_497': 'SEC EDGAR, Statement of Additional Information (Form 497) for a deferred variable annuity separate account, May 1, 2022',
    'sec_form_n4': 'SEC Form N-4',
    'sec_ib_corporate_bonds': 'SEC Office of Investor Education and Advocacy, Investor Bulletin: What Are Corporate Bonds?',
    'usc_15_77b': '15 U.S.C. 77b, Securities Act Section 2, Definitions',
    'usc_15_77c': '15 U.S.C. 77c, Securities Act of 1933 Section 3 (exempted securities)',
    'usc_15_77d': '15 U.S.C. 77d, Securities Act of 1933 Section 4 (exempted transactions)',
    'usc_15_77e': '15 U.S.C. 77e, Securities Act of 1933 Section 5 (prohibitions before registration)',
    'usc_15_77h': '15 U.S.C. 77h, Securities Act of 1933 Section 8, Taking effect of registration statements',
    'usc_15_77j': '15 U.S.C. 77j, Securities Act of 1933 Section 10 (information required in prospectus)',
    'usc_15_77ooo': '15 U.S.C. 77ooo, Trust Indenture Act Section 315, Duties and responsibility of the trustee',
    'usc_15_77r': '15 U.S.C. 77r, Securities Act of 1933 Section 18, Covered securities',
    'usc_15_77w': '15 U.S.C. 77w, Securities Act Section 23, Unlawful representations',
    'usc_15_78c': '15 U.S.C. 78c, Securities Exchange Act of 1934 Section 3',
    'usc_15_78ccc': '15 U.S.C. 78ccc, SIPA Section 3, Securities Investor Protection Corporation (membership)',
    'usc_15_78ff': '15 U.S.C. 78ff, Penalties',
    'usc_15_78i': '15 U.S.C. 78i, Manipulation of security prices',
    'usc_15_78o': '15 U.S.C. 78o, Registration and regulation of brokers and dealers',
    'usc_15_78o_4': '15 U.S.C. 78o-4, Securities Exchange Act Section 15B, Municipal securities',
    'usc_15_78t_1': '15 U.S.C. 78t-1, Liability to contemporaneous traders for insider trading',
    'usc_15_78u_1': '15 U.S.C. 78u-1, Civil penalties for insider trading',
    'usc_15_80a_17': '15 U.S.C. 80a-17, Investment Company Act Section 17, Transactions of certain affiliated persons and underwriters',
    'usc_15_80a_22': '15 U.S.C. 80a-22, Investment Company Act Section 22, Distribution, redemption, and repurchase of redeemable securities',
    'usc_15_80a_4': '15 U.S.C. 80a-4, Investment Company Act Section 4, Classification of investment companies',
    'usc_15_80a_5': '15 U.S.C. 80a-5, Investment Company Act Section 5, Subclassification of management companies',
    'usc_15_80b_2': '15 U.S.C. 80b-2, Investment Advisers Act Section 202, Definitions (investment adviser)',
    'usc_26_103': '26 U.S.C. 103, Interest on State and local bonds',
    'usc_26_857': '26 U.S.C. 857, Taxation of real estate investment trusts',
}


def cited_text() -> str:
    tags = []
    for md in sorted(MANUSCRIPT.glob("*.md")):
        tags += VERIFY_RE.findall(md.read_text(encoding="utf-8"))
    return "\n".join(tags)


def clean_url(url: str) -> str:
    return url.split()[0]          # drop "(PDF: ...)" style notes after the address


def cited_rows() -> tuple[list[dict], list[dict]]:
    tags = cited_text()
    cited, uncited, seen = [], [], set()
    for row in json.loads(INDEX.read_text(encoding="utf-8")):
        stem = row["file"].removesuffix(".txt")
        if not re.search(rf"(?<![\w-]){re.escape(stem)}(?![\w-])", tags):
            uncited.append(row)
            continue
        url = clean_url(row["url"])
        if BRAND_RE.search(url):
            raise SystemExit(f"{stem}: secondary/vendor source cited in a VERIFY tag ({url}); "
                             "only primary sources clear a tag")
        if url in seen:
            continue
        seen.add(url)
        cited.append({"stem": stem, "title": DISPLAY.get(stem, row["title"]), "url": url})
    return cited, uncited


def group_of(stem: str) -> str:
    return next(name for name, test in GROUPS if test(stem))


def build_block() -> str:
    cited, _ = cited_rows()
    lines = [BEGIN, ""]
    for name, _test in GROUPS:
        rows = sorted((r for r in cited if group_of(r["stem"]) == name), key=lambda r: r["title"].lower())
        if not rows:
            continue
        lines += [f"#### {name}", ""]
        # SEC EDGAR filings are cited only to define a security feature; their URLs identify a
        # real issuer by CIK, and the book never names an issuer, so they print without a link.
        lines += [f"- {r['title']} (SEC EDGAR filing; issuer not named)." if "/Archives/edgar/" in r["url"]
                  else f"- {r['title']}. <{r['url']}>" for r in rows]
        lines.append("")
    lines.append(END)
    return "\n".join(lines)


def main() -> int:
    if "--list" in sys.argv:
        cited, uncited = cited_rows()
        print(f"cited ({len(cited)}):")
        for r in cited:
            print(f"  [{group_of(r['stem'])}] {r['title']}")
        print(f"not cited in any VERIFY tag ({len(uncited)}):")
        for r in uncited:
            print(f"  {r['file']}")
        return 0
    text = BACK.read_text(encoding="utf-8")
    start, stop = text.index(BEGIN), text.index(END) + len(END)
    new = text[:start] + build_block() + text[stop:]
    if "--check" in sys.argv:
        stale = new != text
        print("sources: STALE" if stale else "sources: up to date")
        return 1 if stale else 0
    BACK.write_text(new, encoding="utf-8")
    print(f"sources: wrote {len(cited_rows()[0])} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
