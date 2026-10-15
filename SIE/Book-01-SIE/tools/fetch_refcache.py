#!/usr/bin/env python3
"""Fetch the SIE primary-source refcache (SIE Task 2 Step 5). Phlebotomy conventions:
one .txt per source, line 1 = "<URL>\tfetched YYYY-MM-DD", plus index.json rows
{file, title, url, fetched, licence, words}. Each source carries an `expect`
regex; a fetched page that does not match it (error page, captcha, wrong rule)
is NOT written and is reported.

Usage (from the book dir):
    python3 tools/fetch_refcache.py tools/refcache                 # fetch every source
    python3 tools/fetch_refcache.py tools/refcache FILE_STEM ...    # refetch only these
finra.org rate-limits (HTTP 429): FINRA requests are spaced and retried with
backoff, so a full run takes several minutes. sec.gov refuses browser-style
user agents, so a declared tool user agent is used there. Add a source with
add(file, title, url, expect_regex, licence) and re-run with its stem.
Primary sources only (CONVENTIONS section 4); never a competitor or the FINRA
practice test. Used again at the Dec 7 lock-week re-check (Task 21)."""
import datetime, json, re, subprocess, sys, tempfile, time
from pathlib import Path
from bs4 import BeautifulSoup

if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    print(__doc__); sys.exit(0)
OUT = Path(sys.argv[1])
TODAY = datetime.date.today().isoformat()
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"
GOV = "US government work (public domain); paraphrase only, never copied"
FINRA = "(c) FINRA; reference corpus only, paraphrase and cite by rule number, never copied"
MSRB = "(c) MSRB; reference corpus only, paraphrase and cite by rule number, never copied"
SIPC = "(c) SIPC; fact-check and paraphrase only, never copied"
OCC_FACT = "fact-check only; nothing copied"
ECFR = "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/"

def ecfr(title, section=None, part=None, subpart=None):
    if section:
        return (f"https://www.ecfr.gov/current/title-{title}/section-{section}",
                f"{ECFR}title-{title}?part={section.split('.')[0]}&section={section}")
    q = f"part={part}" + (f"&subpart={subpart}" if subpart else "")
    human = f"https://www.ecfr.gov/current/title-{title}/part-{part}" + (f"/subpart-{subpart}" if subpart else "")
    return human, f"{ECFR}title-{title}?{q}"

FR = "https://www.finra.org/rules-guidance/rulebooks/finra-rules/"
S = []
def add(file, title, url, expect, licence, fetch=None, sub="", min=120):
    S.append(dict(file=file, title=title, url=url, fetch=fetch or url, expect=expect, licence=licence, sub=sub, min=min))

# ---- FINRA rules -----------------------------------------------------------
rules = {
    "1210": ("Registration Requirements", r"1210"), "2010": ("Standards of Commercial Honor and Principles of Trade", r"high standards"),
    "2020": ("Use of Manipulative, Deceptive or Other Fraudulent Devices", r"manipulative"),
    "2090": ("Know Your Customer", r"essential facts"), "2111": ("Suitability", r"suitab"),
    "2165": ("Financial Exploitation of Specified Adults", r"[Ss]pecified [Aa]dult"),
    "2210": ("Communications with the Public", r"[Rr]etail [Cc]ommunication"),
    "2241": ("Research Analysts and Research Reports", r"[Rr]esearch [Aa]nalyst"),
    "2310": ("Direct Participation Programs", r"[Nn]on-[Cc]ash"), "2320": ("Variable Contracts of an Insurance Company", r"[Nn]on-[Cc]ash"),
    "2341": ("Investment Company Securities", r"[Nn]on-[Cc]ash"), "5110": ("Corporate Financing Rule", r"[Nn]on-[Cc]ash"),
    "3110": ("Supervision", r"[Ss]upervis"), "3220": ("Influencing or Rewarding Employees of Others", r"\$300"),
    "3240": ("Borrowing From or Lending to Customers", r"[Ll]ending"), "3270": ("Outside Business Activities of Registered Persons", r"[Oo]utside"),
    "3280": ("Private Securities Transactions of an Associated Person", r"[Pp]rivate [Ss]ecurities"),
    "3310": ("Anti-Money Laundering Compliance Program", r"[Aa]nti-[Mm]oney"), "4210": ("Margin Requirements", r"[Dd]ay[- ]?[Tt]rad"),
    "4370": ("Business Continuity Plans and Emergency Contact Information", r"[Bb]usiness [Cc]ontinuity"),
    "4511": ("General Requirements (books and records)", r"6 years|six years"), "4512": ("Customer Account Information", r"[Tt]rusted [Cc]ontact"),
    "4530": ("Reporting Requirements", r"30 calendar days|written customer complaint"),
    "5130": ("Restrictions on the Purchase and Sale of Initial Equity Public Offerings", r"[Rr]estricted [Pp]erson"),
    "5270": ("Front Running of Block Transactions", r"[Bb]lock [Tt]ransaction"),
}
for n, (t, ex) in rules.items():
    add(f"finra_rule_{n}", f"FINRA Rule {n}, {t}", FR + n, ex, FINRA)
add("finra_sr_2026_014", "FINRA rule filing SR-FINRA-2026-014 (Rule 1210 waiting periods)",
    "https://www.finra.org/sites/default/files/2026-06/SR-FINRA-2026-014.pdf", r"1210", FINRA)
add("finra_weekly_2026_07_01", "FINRA Key Topics weekly update, July 1, 2026 (exam retake waiting periods)",
    "https://www.finra.org/compliance-tools/weekly-archive/07012026", r"[Ww]aiting", FINRA)
add("finra_weekly_2026_09_16", "FINRA weekly update, September 16, 2026 (Rule 3290 outside activities)",
    "https://www.finra.org/compliance-tools/weekly-archive/09162026", r"3290", FINRA)
add("finra_weekly_2026_02_18", "FINRA weekly update, February 18, 2026 (gift limit increased to $300)",
    "https://www.finra.org/compliance-tools/weekly-archive/02182026", r"\$300", FINRA)
add("finra_notice_26_05", "FINRA Regulatory Notice 26-05, Gifts Rule amendments (Rule 3220)",
    "https://www.finra.org/sites/default/files/2026-02/Regulatory-Notice-26-05.pdf", r"3220.*|\$300", FINRA)
add("finra_sie_exam_page", "FINRA, Securities Industry Essentials (SIE) Exam page",
    "https://www.finra.org/registration-exams-ce/qualification-exams/securities-industry-essentials-exam", r"1 hour and 45 minutes|Passing Score", FINRA)
add("finra_sie_faq", "FINRA, SIE and Exam Restructuring FAQ",
    "https://www.finra.org/registration-exams-ce/qualification-exams/sie-and-exam-restructuring-faq", r"four years", FINRA)
add("finra_gifts_key_topic", "FINRA Key Topic, Gifts, Gratuities and Non-Cash Compensation",
    "https://www.finra.org/rules-guidance/key-topics/gifts-gratuities-and-non-cash-compensation", r"[Gg]ift", FINRA)

add("finra_rule_1240", "FINRA Rule 1240, Continuing Education Requirements", FR + "1240", r"Regulatory Element", FINRA)
add("finra_bylaws_art_v_sec2_application", "FINRA By-Laws, Article V, Section 2, Application for Registration (keeping Form U4 current)",
    "https://www.finra.org/rules-guidance/rulebooks/corporate-organization/application-registration", r"30 days", FINRA)
add("finra_bylaws_art_v_sec3_termination", "FINRA By-Laws, Article V, Section 3, Notification by Member of Termination (Form U5)",
    "https://www.finra.org/rules-guidance/rulebooks/corporate-organization/notification-member-corporation-and-associated", r"30 days", FINRA)
add("finra_notice_25_09", "FINRA Regulatory Notice 25-09 (Form U5 filing and delivery)",
    "https://www.finra.org/sites/default/files/2025-08/regulatory-notice-25-09.pdf", r"U5", FINRA)
add("usc_15_78c", "15 U.S.C. 78c (2023 ed., govinfo), Securities Exchange Act of 1934 Section 3 (definitions, incl. 3(a)(39) statutory disqualification)",
    "https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78c.htm",
    r"statutory disqualification", GOV)
add("sec_reg_sp_2024_fact_sheet", "SEC fact sheet, Regulation S-P amendments (Release 34-100155)",
    "https://www.sec.gov/files/34-100155-fact-sheet.pdf", r"Regulation S-P", GOV)

add("finra_notice_26_10", "FINRA Regulatory Notice 26-10, Intraday margin standards replace the day trading margin requirements (Rule 4210)",
    "https://www.finra.org/sites/default/files/2026-04/Regulatory-Notice-26-10.pdf", r"June 4, 2026", FINRA)
add("finra_notice_26_11", "FINRA Regulatory Notice 26-11, Updated Rule 4210 interpretations (intraday margin)",
    "https://www.finra.org/rules-guidance/notices/26-11", r"[Ii]ntraday", FINRA)
add("finra_weekly_2026_04_15", "FINRA weekly update, April 15, 2026 (new intraday margin standards replace day trading margin requirements)",
    "https://www.finra.org/compliance-tools/weekly-archive/04152026", r"[Ii]ntraday", FINRA)
add("finra_investor_intraday_margin", "FINRA Investor Insights, Understanding the New Intraday Margin Requirements",
    "https://www.finra.org/investors/insights/intraday-margin-requirements", r"[Ii]ntraday margin deficit", FINRA)

# ---- SEC / eCFR ------------------------------------------------------------
for sec, title, ex in [
    ("240.15c6-1", "17 CFR 240.15c6-1, Settlement cycle (T+1)", r"first business day|one business day"),
    ("240.15l-1", "17 CFR 240.15l-1, Regulation Best Interest", r"best interest"),
    ("240.17a-14", "17 CFR 240.17a-14, Form CRS", r"Form CRS"),
    ("240.17a-3", "17 CFR 240.17a-3, Records to be made by brokers and dealers", r"blotter|record"),
    ("240.17a-4", "17 CFR 240.17a-4, Records to be preserved by brokers and dealers", r"(six|three) years"),
    ("230.144", "17 CFR 230.144, Rule 144 (restricted and control securities)", r"holding period|six months"),
    ("230.501", "17 CFR 230.501, Regulation D definitions (accredited investor)", r"\$1,000,000|\$200,000"),
    ("230.502", "17 CFR 230.502, Regulation D general conditions", r"[Ii]ntegration|general solicitation"),
    ("230.503", "17 CFR 230.503, Form D filing", r"Form D"),
    ("230.504", "17 CFR 230.504, Regulation D small offerings exemption", r"\$10,000,000"),
    ("230.506", "17 CFR 230.506, Regulation D Rule 506 exemption", r"accredited"),
    ("1010.311", "31 CFR 1010.311, Currency transaction reports (filing obligations)", r"\$10,000"),
    ("1023.320", "31 CFR 1023.320, Suspicious activity reports by brokers or dealers", r"\$5,000"),
]:
    t = "31" if sec.startswith("10") else "17"
    human, api = ecfr(t, section=sec)
    add(f"ecfr_{t}cfr{sec.replace('.', '_').replace('-', '_')}", title, human, r".", GOV, fetch=api, sub=ex,
        min=60 if sec == "1010.311" else 120)
human, api = ecfr("17", part="248", subpart="A")
add("ecfr_17cfr248_subpart_a", "17 CFR Part 248 Subpart A, Regulation S-P (privacy and safeguarding)", human, r"privacy notice|[Ss]afeguard", GOV, fetch=api)
human, api = ecfr("12", part="220")
add("ecfr_12cfr220", "12 CFR Part 220, Regulation T (credit by brokers and dealers)", human, r"50 percent", GOV, fetch=api)
add("sec_t1_investor_bulletin", "SEC/Investor.gov, New \"T+1\" Settlement Cycle: What Investors Need to Know (Investor Bulletin)",
    "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin", r"May 28, 2024", GOV)
add("sec_t1_fact_sheet", "SEC fact sheet, Reducing Risk in Clearance and Settlement (Release 34-96930)",
    "https://www.sec.gov/files/34-96930-fact-sheet_0.pdf", r"T\+1", GOV)
add("sec_notice_34_105885", "SEC notice of filing, SR-FINRA-2026-014 (Release 34-105885)",
    "https://www.sec.gov/files/rules/sro/finra/2026/34-105885.pdf", r"1210", GOV)

# ---- MSRB ------------------------------------------------------------------
MR = "https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-"
add("msrb_rule_g_20", "MSRB Rule G-20, Gifts, Gratuities, Non-Cash Compensation and Expenses of Issuance", MR + "G-20", r"G-20", MSRB)
add("msrb_notice_2026_04", "MSRB Notice 2026-04 (Rule G-20 gift limit)",
    "https://www.msrb.org/sites/default/files/2026-05/MSRB%20Notice%202026-04.pdf", r"\$300", MSRB)
add("msrb_rule_g_37", "MSRB Rule G-37, Political Contributions and Prohibitions on Municipal Securities Business", MR + "G-37", r"\$250", MSRB)
add("msrb_rule_g_15", "MSRB Rule G-15, Confirmation, Clearance, Settlement and Other Uniform Practice Requirements", MR + "G-15", r"[Cc]onfirm", MSRB)
add("msrb_rule_g_17", "MSRB Rule G-17, Conduct of Municipal Securities and Municipal Advisory Activities", MR + "G-17", r"deal fairly", MSRB)

# ---- IRS -------------------------------------------------------------------
add("irs_pub_590a", "IRS Publication 590-A, Contributions to Individual Retirement Arrangements (IRAs)", "https://www.irs.gov/publications/p590a", r"590-A", GOV)
add("irs_pub_590b", "IRS Publication 590-B, Distributions from Individual Retirement Arrangements (IRAs)", "https://www.irs.gov/publications/p590b", r"590-B", GOV)
add("irs_ir_2025_111_2026_limits", "IRS news release IR-2025-111, 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500",
    "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500", r"\$7,500", GOV)
add("irs_rmd_topic", "IRS, Retirement topics: Required minimum distributions (RMDs)",
    "https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds", r"73", GOV)
add("irs_ira_contribution_limits", "IRS, Retirement topics: IRA contribution limits",
    "https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-ira-contribution-limits", r"\$7,", GOV)
add("irs_able_accounts", "IRS, ABLE accounts: tax benefit for people with disabilities",
    "https://www.irs.gov/government-entities/federal-state-local-governments/able-accounts-tax-benefit-for-people-with-disabilities", r"ABLE", GOV)
add("irs_529_plans_qa", "IRS, 529 plans: Questions and answers",
    "https://www.irs.gov/newsroom/529-plans-questions-and-answers", r"529", GOV)

# ---- other federal / statutory --------------------------------------------
add("fincen_ctr_faq", "FinCEN, Frequently Asked Questions Regarding the FinCEN Currency Transaction Report (CTR)",
    "https://www.fincen.gov/resources/frequently-asked-questions-regarding-fincen-currency-transaction-report-ctr", r"\$10,000", GOV)
add("fincen_sar_faq_2025_10", "FinCEN, SAR Frequently Asked Questions (October 2025)",
    "https://www.fincen.gov/system/files/2025-10/SAR-FAQs-October-2025.pdf", r"SAR", GOV)
add("ofac_faq_91_lists", "OFAC FAQ 91, What lists does OFAC maintain?", "https://ofac.treasury.gov/faqs/91", r"SDN", GOV)
add("ofac_sanctions_list_service", "OFAC, Sanctions List Service", "https://ofac.treasury.gov/sanctions-list-service", r"SDN|Specially Designated", GOV)
add("sipc_what_sipc_protects", "SIPC, What SIPC Protects", "https://www.sipc.org/for-investors/what-sipc-protects", r"\$500,000", SIPC)
add("fed_open_market_operations", "Federal Reserve Board, Open Market Operations", "https://www.federalreserve.gov/monetarypolicy/openmarket.htm", r"federal funds", GOV)
IG = "https://www.investor.gov/introduction-investing/investing-basics/"
add("investor_gov_ex_dividend", "Investor.gov, Ex-Dividend Dates: When Are You Entitled to Stock and Cash Dividends (fact-check only)",
    IG + "glossary/ex-dividend-dates-when-are-you-entitled-stock-and", r"[Rr]ecord date", GOV)
add("investor_gov_bonds", "Investor.gov, Bonds (fact-check only)",
    IG + "investment-products/bonds-or-fixed-income-products/bonds", r"[Ii]nterest rate", GOV)
add("investor_gov_breakpoint_discounts", "Investor.gov glossary, Breakpoint Discounts or Sales Charge Discounts (fact-check only)",
    IG + "glossary/breakpoint-discounts", r"[Bb]reakpoint", GOV, min=80)
add("investor_gov_sales_charge", "Investor.gov glossary, Sales Charge or Sales Load (fact-check only)",
    IG + "glossary/sales-charge-or-load", r"[Ss]ales [Ll]oad|[Ss]ales [Cc]harge", GOV, min=30)

# ---- Ch5 equity (SIE Task 7, 2026-10-13) ----------------------------------
human, api = ecfr("17", section="229.202")
add("ecfr_17cfr229_202", "17 CFR 229.202, Regulation S-K Item 202, Description of registrant's securities (dividend, conversion, redemption, voting, liquidation, preemption; warrants and rights; depositary receipts)",
    human, r".", GOV, fetch=api, sub=r"cumulative")
add("finra_rule_11840", "FINRA Rule 11840, Rights and Warrants", FR + "11840", r"stock purchase warrants", FINRA)
add("sec_adr_investor_bulletin", "SEC Office of Investor Education and Advocacy, Investor Bulletin: American Depositary Receipts (August 2012)",
    "https://www.sec.gov/investor/alerts/adr-bulletin.pdf", r"depositary bank", GOV)
add("investor_gov_adrs", "Investor.gov glossary, American Depositary Receipts (ADRs) (fact-check only)",
    IG + "glossary/american-depositary-receipts-adrs", r"ADR", GOV, min=60)
add("investor_gov_convertible_securities", "Investor.gov glossary, Convertible Securities (fact-check only)",
    IG + "glossary/convertible-securities", r"convertible", GOV)
add("investor_gov_cumulative_voting", "Investor.gov glossary, Cumulative Voting (fact-check only)",
    IG + "glossary/cumulative-voting", r"statutory", GOV, min=60)
add("investor_gov_restricted_securities", "Investor.gov glossary, Restricted Securities (fact-check only)",
    IG + "glossary/restricted-securities", r"Rule 144", GOV)
add("investor_gov_callable_bonds", "Investor.gov glossary, Callable or Redeemable Bonds (fact-check only)",
    IG + "glossary/callable-or-redeemable-bonds", r"call price", GOV)
add("finra_investor_stocks", "FINRA Investors, Stocks (types of stock: common, preferred, classes)",
    "https://www.finra.org/investors/investing/investment-products/stocks", r"Preferred Stock", FINRA)
add("finra_investor_bankruptcy_shareholders", "FINRA Investor Insights, What a Corporate Bankruptcy Means for Shareholders (2021-11-16)",
    "https://www.finra.org/investors/insights/what-corporate-bankruptcy-means-shareholders", r"Preferred stockholders", FINRA)
add("finra_investor_spac_warrants", "FINRA Investor Insights, SPAC Warrants: 5 Tips to Avoid Missed Opportunities",
    "https://www.finra.org/investors/insights/spac-warrants-5-tips", r"warrant", FINRA)

# ---- reference-only corpus -------------------------------------------------
add("_reference_only/finra_sie_content_outline_2025_10", "FINRA SIE Content Outline (October 2025) -- REFERENCE CORPUS ONLY, never cited or transcribed",
    "https://www.finra.org/sites/default/files/2025-10/SIE_Content_Outline.pdf", r"80 items|75 scored", "(c) FINRA; reference corpus only")
add("_reference_only/finra_sie_content_outline_2024", "FINRA SIE Content Outline (2024; the former 85-item exam) -- REFERENCE CORPUS ONLY, cited only for the dated 85-item history",
    "https://www.finra.org/sites/default/files/SIE_Content_Outline.pdf", r"85 items|10 unscored", "(c) FINRA; reference corpus only")
add("finra_qualification_exams_page", "FINRA, Qualification Exams (exam list; Series 63/65/66 shown as NASAA exams)",
    "https://www.finra.org/registration-exams-ce/qualification-exams", r"Qualification Exams", FINRA)

def html_text(raw: bytes) -> str:
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["script", "style", "noscript", "nav", "header", "footer", "aside", "form", "svg", "button"]):
        t.decompose()
    root = soup.find("main") or soup.find("article") or soup.body or soup
    text = root.get_text("\n")
    lines = [re.sub(r"[ \t\xa0]+", " ", l).strip() for l in text.splitlines()]
    out, blank = [], 0
    for l in lines:
        if not l:
            blank += 1
            if blank == 1: out.append("")
        else:
            blank = 0; out.append(l)
    return "\n".join(out).strip() + "\n"

SEC_UA = "Mozilla/5.0 (compatible; refcache/1.0; +https://example.org)"

def fetch(url: str) -> tuple[bytes, str]:
    ua = SEC_UA if "sec.gov" in url else UA
    for attempt in range(6):
        if "finra.org" in url:
            time.sleep(6 + 20 * attempt)          # finra.org rate-limits (HTTP 429)
        r = subprocess.run(["curl", "-sS", "-L", "-m", "60", "-A", ua, "-w", "\n%{http_code} %{content_type}", url],
                           capture_output=True)
        body, _, meta = r.stdout.rpartition(b"\n")
        code, _, ctype = meta.decode().partition(" ")
        if code == "200":
            return body, ctype
        if code != "429":
            break
    raise RuntimeError(f"HTTP {code}")

def to_text(body: bytes, ctype: str, url: str) -> str:
    if "pdf" in ctype or url.lower().endswith(".pdf") or body[:5] == b"%PDF-":
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(body); f.flush()
            return subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True, text=True).stdout
    return html_text(body)

index, failed = [], []
only = set(sys.argv[2:])
old = {r["file"]: r for r in json.loads((OUT / "index.json").read_text())} if (OUT / "index.json").exists() else {}
for s in S:
    if only and s["file"] not in only:
        if s["file"] + ".txt" in old: index.append(old[s["file"] + ".txt"])
        continue
    try:
        body, ctype = fetch(s["fetch"])
        text = to_text(body, ctype, s["fetch"])
        if not re.search(s["expect"], text) or (s["sub"] and not re.search(s["sub"], text)):
            raise RuntimeError(f"expected /{s['sub'] or s['expect']}/ not found ({len(text.split())} words)")
        if len(text.split()) < s.get("min", 120):
            raise RuntimeError(f"only {len(text.split())} words")
    except Exception as e:
        failed.append((s["file"], s["fetch"], str(e))); print("FAIL", s["file"], e); continue
    path = OUT / f"{s['file']}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{s['url']}\tfetched {TODAY}\n{text}", encoding="utf-8")
    index.append(dict(file=f"{s['file']}.txt", title=s["title"], url=s["url"], fetched=TODAY,
                      licence=s["licence"], words=len(text.split())))
    print("ok  ", s["file"], len(text.split()))
(OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")
print(f"{len(index)} cached, {len(failed)} failed")
for f in failed: print("FAILED", *f)
