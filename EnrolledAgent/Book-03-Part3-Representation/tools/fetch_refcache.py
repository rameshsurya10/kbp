#!/usr/bin/env python3
"""Fetch the Enrolled Agent Part 3 (Representation, Practices and Procedures, TY2026) primary-source refcache
(EA3 scaffold, 2026-11-25; source list re-written for practice, procedure and penalties; machinery cloned
from EA2 Book 2, itself from EA1 Book 1, 2026-11-17).

Ported from EPA608/Book-01-EPA-608-Universal/tools/fetch_refcache.py (itself from CRCST/CCMA).
One .txt per source, line 1 = "<URL>\tfetched YYYY-MM-DD", then the page text; index.json holds one
row per file {id, file, title, url, licence, fetched, status, words}. `id` is a stable row number
(R001, R002, ...): a file keeps the id it already has in index.json, and a new file gets the next
unused number, so ids never shift. Writers cite the FILE stem in [VERIFY: stem (section)] tags.

Stem prefixes (tools/build_sources.py groups on them):
  usc26_<sec>    Internal Revenue Code section (Cornell LII mirror of the OLRC text; uscode.house.gov
                 was in a "temporary format" on 2026-11-17 and returned 404 for section views)
  pl119_21       Public Law 119-21 (govinfo), the 2025 reconciliation act
  usc31_ / usc5_ / usc11_  other U.S. Code titles via LII (Treasury practice authority, FOIA, bankruptcy)
  cfr31_10_* / cfr26_* / cfr16_*  regulations via LII (31 CFR Part 10 = Treasury Circular 230)
  irm_<part>_<chapter>_<section>  Internal Revenue Manual sections (irs.gov/irm)
  rp_* / notice_*    Revenue Procedures / Notices (irs.gov/pub/irs-drop)
  p<num>         IRS publications; a prior-year edition carries its year (p17_2025)
  f<form> / i<form>  forms / instructions; titles say DRAFT or FINAL and the tax year
  irs_<slug>     irs.gov web pages;  ssa_<slug> SSA pages;  psi_<slug> PSI bulletin
Rows with `copy` are copied from the book-root refcache/ (already fetched at Gate 0), not refetched.

Access policy: requests identify themselves honestly (USER_AGENT). No browser impersonation, no
alternate headers on retry, no mirrors of a blocked page. A 401/403/429/503, a bot-check page, or a
page that does not match `expect` is NOT written: the row stays in index.json with status
"GAP: <reason>". The script never retries a blocked URL another way.

Usage (from the book dir):
    python3 tools/fetch_refcache.py tools/refcache                 # fetch every source
    python3 tools/fetch_refcache.py tools/refcache FILE_STEM ...    # refetch only these
"""
import datetime
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from bs4 import BeautifulSoup

USER_AGENT = "kbp-refcache/1.0 (study-guide source cache; honest client)"
TIMEOUT = 90
PAUSE = 1.0
GOV = "US government work (public domain); paraphrase only, never copied"
LII = "US Code text via Cornell LII (public domain text; LII formatting); paraphrase only"
BOT = re.compile(r"(?i)captcha|are you a robot|unblock|access denied|request rejected|bot (?:check|detection)|"
                 r"verify you are human|enable javascript and cookies")
BOOK = Path(__file__).resolve().parents[1]
LIIU = "https://www.law.cornell.edu/uscode/text/26/"
PDF = "https://www.irs.gov/pub/irs-pdf/"
DFT = "https://www.irs.gov/pub/irs-dft/"
DROP = "https://www.irs.gov/pub/irs-drop/"
IRS = "https://www.irs.gov/"

SOURCES: list[dict] = []


def add(file, title, url, expect=r".", licence=GOV, min_words=60, copy=None):
    SOURCES.append(dict(file=file, title=title, url=url, expect=expect, licence=licence,
                        min_words=min_words, copy=copy))


# ---- 0. Gate-0 documents already in the book-root refcache/ (copied, not refetched) ----------
add("psi_see_cib_12238", "PSI, Candidate Information Bulletin: IRS Enrolled Agent Special Enrollment Examination (rev. Oct 9 2026)",
    "https://test-takers.psigov.us/api/content/bulletin/12238", r"Enrolled", copy="refcache/PSI-IRS-SEE-CIB-12238.txt")
add("rp_2025_32", "Rev. Proc. 2025-32 (2026 inflation adjustments, reflecting P.L. 119-21) - FINAL",
    DROP + "rp-25-32.pdf", r"2026", copy="refcache/rp-25-32.txt")

# ---- 1. Internal Revenue Code (Title 26) via LII: the Part 3 (procedure, practice, penalties) sections
IRC = [
    ("6001", "Notice or regulations requiring records, statements, and special returns"),
    ("6011", "General requirement of return, statement, or list (incl. (e)(3) preparer e-file mandate)"),
    ("6015", "Relief from joint and several liability on joint return"),
    ("6020", "Returns prepared for or executed by Secretary"),
    ("6060", "Information returns of tax return preparers"), ("6061", "Signing of returns and other documents"),
    ("6065", "Verification of returns"), ("6072", "Time for filing income tax returns"),
    ("6081", "Extension of time for filing returns"),
    ("6103", "Confidentiality and disclosure of returns and return information"),
    ("6107", "Tax return preparer must furnish copy of return to taxpayer and must retain a copy or list"),
    ("6109", "Identifying numbers"), ("6151", "Time and place for paying tax shown on returns"),
    ("6159", "Agreements for payment of tax liability in installments"), ("6161", "Extension of time for paying tax"),
    ("6201", "Assessment authority"), ("6203", "Method of assessment"),
    ("6211", "Definition of a deficiency"), ("6212", "Notice of deficiency"),
    ("6213", "Restrictions applicable to deficiencies; petition to Tax Court"),
    ("6303", "Notice and demand for tax"), ("6306", "Qualified tax collection contracts"),
    ("6320", "Notice and opportunity for hearing upon filing of notice of lien"),
    ("6321", "Lien for taxes"), ("6322", "Period of lien"), ("6323", "Validity and priority against certain persons"),
    ("6325", "Release of lien or discharge of property"), ("6326", "Administrative appeal of liens"),
    ("6330", "Notice and opportunity for hearing before levy"), ("6331", "Levy and distraint"),
    ("6332", "Surrender of property subject to levy"), ("6334", "Property exempt from levy"),
    ("6335", "Sale of seized property"), ("6343", "Authority to release levy and return property"),
    ("6401", "Amounts treated as overpayments"), ("6402", "Authority to make credits or refunds (offsets)"),
    ("6404", "Abatements (incl. interest abatement)"),
    ("6501", "Limitations on assessment and collection"), ("6502", "Collection after assessment"),
    ("6503", "Suspension of running of period of limitation"), ("6511", "Limitations on credit or refund"),
    ("6513", "Time return deemed filed and tax considered paid"), ("6532", "Periods of limitation on suits"),
    ("6601", "Interest on underpayment, nonpayment, or extensions of time for payment, of tax"),
    ("6611", "Interest on overpayments"), ("6621", "Determination of rate of interest"),
    ("6651", "Failure to file tax return or to pay tax"), ("6654", "Failure by individual to pay estimated income tax"),
    ("6662", "Imposition of accuracy-related penalty on underpayments"), ("6663", "Imposition of fraud penalty"),
    ("6664", "Definitions and special rules (reasonable cause exception)"),
    ("6672", "Failure to collect and pay over tax, or attempt to evade or defeat tax (TFRP)"),
    ("6676", "Erroneous claim for refund or credit"),
    ("6694", "Understatement of taxpayer's liability by tax return preparer"),
    ("6695", "Other assessable penalties with respect to the preparation of tax returns for other persons"),
    ("6696", "Rules applicable with respect to sections 6694, 6695, and 6695A"),
    ("6700", "Promoting abusive tax shelters, etc."), ("6701", "Penalties for aiding and abetting understatement of tax liability"),
    ("6702", "Frivolous tax submissions"), ("6713", "Disclosure or use of information by preparers of returns"),
    ("7121", "Closing agreements"), ("7122", "Compromises"), ("7123", "Appeals dispute resolution procedures"),
    ("7201", "Attempt to evade or defeat tax"), ("7203", "Willful failure to file return, supply information, or pay tax"),
    ("7206", "Fraud and false statements"), ("7207", "Fraudulent returns, statements, or other documents"),
    ("7212", "Attempts to interfere with administration of internal revenue laws"),
    ("7216", "Disclosure or use of information by preparers of returns (criminal)"),
    ("7345", "Revocation or denial of passport in case of certain tax delinquencies"),
    ("7407", "Action to enjoin tax return preparers"),
    ("7430", "Awarding of costs and certain fees"), ("7452", "Representation of parties (Tax Court)"),
    ("7463", "Disputes involving $50,000 or less (small tax case procedure)"),
    ("7491", "Burden of proof"), ("7502", "Timely mailing treated as timely filing and paying"),
    ("7503", "Time for performance of acts where last day falls on Saturday, Sunday, or legal holiday"),
    ("7508A", "Authority to postpone certain deadlines by reason of Presidentially declared disaster"),
    ("7521", "Procedures involving taxpayer interviews"),
    ("7525", "Confidentiality privileges relating to taxpayer communications"),
    ("7602", "Examination of books and witnesses (incl. (c) third-party contacts)"),
    ("7603", "Service of summons"), ("7604", "Enforcement of summons"),
    ("7605", "Time and place of examination"), ("7609", "Special procedures for third-party summonses"),
    ("7623", "Expenses of detection of underpayments and fraud, etc. (whistleblower awards)"),
    ("7701", "Definitions (incl. (a)(36) tax return preparer)"),
    ("7803", "Commissioner of Internal Revenue; other officials (Taxpayer Bill of Rights, Independent Office of Appeals)"),
    ("7811", "Taxpayer Assistance Orders"),
]
# Sections written as one undivided paragraph (no "(a)") are checked on their subject instead.
# (Corrected 2026-11-25 after the first run: these five are not blocks, their LII text simply has no "(a)".)
UNDIVIDED: dict[str, str] = {"6203": r"assessment", "6321": r"lien", "7206": r"(?i)felony", "7207": r"(?i)fraudulent",
                             "7503": r"(?i)saturday"}
for sec, name in IRC:
    add(f"usc26_{sec.lower()}", f"26 U.S.C. §{sec}, {name} (LII)", LIIU + sec,
        UNDIVIDED.get(sec, r"\(a\)"), licence=LII, min_words=30 if sec in UNDIVIDED else 60)

# Other titles of the U.S. Code (LII): Treasury practice authority, FOIA, bankruptcy discharge of taxes.
add("usc31_330", "31 U.S.C. §330, Practice before the Department (authority for Circular 230) (LII)",
    "https://www.law.cornell.edu/uscode/text/31/330", r"\(a\)", licence=LII)
add("usc5_552", "5 U.S.C. §552, Public information; agency rules, opinions, orders, records, and proceedings (FOIA) (LII)",
    "https://www.law.cornell.edu/uscode/text/5/552", r"\(a\)", licence=LII)
add("usc11_507", "11 U.S.C. §507, Priorities (incl. (a)(8) priority tax claims) (LII)",
    "https://www.law.cornell.edu/uscode/text/11/507", r"\(a\)", licence=LII)
add("usc11_523", "11 U.S.C. §523, Exceptions to discharge (incl. (a)(1) taxes) (LII)",
    "https://www.law.cornell.edu/uscode/text/11/523", r"\(a\)", licence=LII)

# ---- 1b. Treasury Department Circular No. 230 = 31 CFR Part 10 (current text via LII), every section
C230 = ["10.0", "10.1", "10.2", "10.3", "10.4", "10.5", "10.6", "10.7", "10.8", "10.9"] + \
    [f"10.{n}" for n in range(20, 39)] + [f"10.{n}" for n in range(50, 54)] + \
    [f"10.{n}" for n in range(60, 83)] + [f"10.{n}" for n in range(90, 94)]
for sec in C230:
    add(f"cfr31_{sec.replace('.', '_')}", f"31 CFR §{sec} (Treasury Department Circular No. 230) (LII, current eCFR text)",
        f"https://www.law.cornell.edu/cfr/text/31/{sec}", r"(?i)practitioner|practice|enrolled|internal revenue|section|§",
        licence=LII, min_words=25)
add("pcir230", "IRS Publication 230, Treasury Department Circular No. 230 (Rev. 6-2014), the IRS's printed edition of 31 CFR Part 10",
    PDF + "pcir230.pdf", r"Circular", min_words=5000)

# ---- 1c. Treasury regulations (26 CFR) and the FTC Safeguards Rule via LII ------------------------
REGS = [
    ("cfr26_1_6012_1", "26/1.6012-1", "26 CFR 1.6012-1, Individuals required to make returns of income (incl. (a)(5) signing by an agent)"),
    ("cfr26_1_6109_2", "26/1.6109-2", "26 CFR 1.6109-2, Tax return preparers furnishing identifying numbers (PTIN)"),
    ("cfr26_301_6011_7", "26/301.6011-7", "26 CFR 301.6011-7, Specified tax return preparers required to file individual income tax returns electronically"),
    ("cfr26_1_6107_1", "26/1.6107-1", "26 CFR 1.6107-1, Tax return preparer must furnish copy of return to taxpayer and must retain a copy or record"),
    ("cfr26_1_6060_1", "26/1.6060-1", "26 CFR 1.6060-1, Reporting requirements for tax return preparers"),
    ("cfr26_1_6694_1", "26/1.6694-1", "26 CFR 1.6694-1, Section 6694 penalties applicable to tax return preparers"),
    ("cfr26_1_6694_2", "26/1.6694-2", "26 CFR 1.6694-2, Penalty for understatement due to an unreasonable position"),
    ("cfr26_1_6694_3", "26/1.6694-3", "26 CFR 1.6694-3, Penalty for understatement due to willful, reckless, or intentional conduct"),
    ("cfr26_1_6694_4", "26/1.6694-4", "26 CFR 1.6694-4, Extension of period of collection when preparer pays 15 percent of a penalty"),
    ("cfr26_1_6695_1", "26/1.6695-1", "26 CFR 1.6695-1, Other assessable penalties with respect to the preparation of tax returns for other persons"),
    ("cfr26_1_6695_2", "26/1.6695-2", "26 CFR 1.6695-2, Tax return preparer due diligence requirements for certain returns and claims"),
    ("cfr26_301_7701_15", "26/301.7701-15", "26 CFR 301.7701-15, Tax return preparer"),
    ("cfr26_301_7216_1", "26/301.7216-1", "26 CFR 301.7216-1, Penalty for disclosure or use of tax return information"),
    ("cfr26_301_7216_2", "26/301.7216-2", "26 CFR 301.7216-2, Permissible disclosures or uses without consent of the taxpayer"),
    ("cfr26_301_7216_3", "26/301.7216-3", "26 CFR 301.7216-3, Disclosure or use permitted only with the taxpayer's consent"),
    ("cfr26_301_6103_c_1", "26/301.6103(c)-1", "26 CFR 301.6103(c)-1, Disclosure of returns and return information to designee of taxpayer"),
    ("cfr26_1_6662_3", "26/1.6662-3", "26 CFR 1.6662-3, Negligence or disregard of rules or regulations"),
    ("cfr26_1_6662_4", "26/1.6662-4", "26 CFR 1.6662-4, Substantial understatement of income tax"),
    ("cfr26_1_6664_4", "26/1.6664-4", "26 CFR 1.6664-4, Reasonable cause and good faith exception to section 6662 penalties"),
    ("cfr26_301_6159_1", "26/301.6159-1", "26 CFR 301.6159-1, Agreements for payment of tax liabilities in installments"),
    ("cfr26_301_7122_1", "26/301.7122-1", "26 CFR 301.7122-1, Compromises"),
    ("cfr26_301_6320_1", "26/301.6320-1", "26 CFR 301.6320-1, Notice and opportunity for hearing upon filing of notice of Federal tax lien"),
    ("cfr26_301_6330_1", "26/301.6330-1", "26 CFR 301.6330-1, Notice and opportunity for hearing prior to levy"),
    ("cfr26_301_6402_2", "26/301.6402-2", "26 CFR 301.6402-2, Claims for credit or refund"),
    ("cfr26_301_6404_2", "26/301.6404-2", "26 CFR 301.6404-2, Abatement of interest"),
    ("cfr26_301_6651_1", "26/301.6651-1", "26 CFR 301.6651-1, Failure to file tax return or to pay tax (reasonable cause)"),
    ("cfr26_1_6001_1", "26/1.6001-1", "26 CFR 1.6001-1, Records"),
    ("cfr26_601_501", "26/601.501", "26 CFR 601.501, Scope of rules; definitions (Conference and Practice Requirements)"),
    ("cfr26_601_502", "26/601.502", "26 CFR 601.502, Recognized representative"),
    ("cfr26_601_503", "26/601.503", "26 CFR 601.503, Requirements of power of attorney, signatures, fiduciaries and Commissioner's authority to substitute other requirements"),
    ("cfr26_601_504", "26/601.504", "26 CFR 601.504, Requirements for filing power of attorney"),
    ("cfr26_601_505", "26/601.505", "26 CFR 601.505, Revocation, change in representation and substitution or delegation of representative"),
    ("cfr26_601_506", "26/601.506", "26 CFR 601.506, Notices to be given to recognized representative; direct contact rule; tax information authorizations"),
    ("cfr26_601_507", "26/601.507", "26 CFR 601.507, Evidence required to substantiate facts alleged by a recognized representative"),
    ("cfr26_601_508", "26/601.508", "26 CFR 601.508, Dispute between recognized representatives of a taxpayer"),
    ("cfr26_601_509", "26/601.509", "26 CFR 601.509, Power of attorney not required in cases docketed in the Tax Court"),
    ("cfr16_314_4", "16/314.4", "16 CFR 314.4, Elements (FTC Safeguards Rule information security program)"),
]
for stem, path, title in REGS:
    add(stem, title + " (LII)", "https://www.law.cornell.edu/cfr/text/" + path, r"\(a\)|\(1\)|§", licence=LII, min_words=40)

# ---- 2. Revenue procedures, notices, other agency pages ---------------------------------------
add("rp_2014_42", "Rev. Proc. 2014-42, Annual Filing Season Program (record of completion; limited practice rights)",
    DROP + "rp-14-42.pdf", r"(?i)annual filing season", min_words=500)
add("rp_2012_18", "Rev. Proc. 2012-18, Ex parte communications between Appeals and other IRS functions",
    DROP + "rp-12-18.pdf", r"(?i)ex parte", min_words=500)

# ---- 2b. irs.gov web pages --------------------------------------------------------------------
SBSE = IRS + "businesses/small-businesses-self-employed/"
PAGES = [
    ("irs_become_ea", IRS + "tax-professionals/enrolled-agents/become-an-enrolled-agent", "IRS, Become an enrolled agent", r"(?i)enrolled agent"),
    ("irs_ea_faq", IRS + "tax-professionals/enrolled-agents/enrolled-agents-frequently-asked-questions", "IRS, Enrolled agents: Frequently asked questions", r"(?i)enrolled agent"),
    ("irs_ptin_req", IRS + "tax-professionals/ptin-requirements-for-tax-return-preparers", "IRS, PTIN requirements for tax return preparers", r"PTIN"),
    ("irs_afsp", IRS + "tax-professionals/annual-filing-season-program", "IRS, Annual Filing Season Program", r"(?i)annual filing season"),
    ("irs_efile_provider", IRS + "e-file-providers/become-an-authorized-e-file-provider", "IRS, Become an authorized e-file provider", r"(?i)e-file"),   # URL corrected (first URL 404)
    ("irs_eservices", IRS + "tax-professionals/e-services-online-tools-for-tax-professionals", "IRS, e-Services: online tools for tax professionals", r"(?i)e-services"),
    ("irs_cfs", SBSE + "collection-financial-standards", "IRS, Collection Financial Standards", r"(?i)financial standards"),
    ("irs_cfs_national", SBSE + "national-standards-food-clothing-and-other-items", "IRS, Collection Financial Standards: National Standards (food, clothing and other items)", r"(?i)national standards"),
    ("irs_cfs_health", SBSE + "national-standards-out-of-pocket-health-care", "IRS, Collection Financial Standards: out-of-pocket health care", r"(?i)health care"),
    ("irs_cfs_housing", SBSE + "local-standards-housing-and-utilities", "IRS, Collection Financial Standards: Local Standards (housing and utilities)", r"(?i)housing"),
    ("irs_cfs_transport", SBSE + "local-standards-transportation", "IRS, Collection Financial Standards: Local Standards (transportation)", r"(?i)transportation"),
    ("irs_passport", SBSE + "revocation-or-denial-of-passport-in-cases-of-certain-unpaid-taxes", "IRS, Revocation or denial of passport in cases of certain unpaid taxes", r"(?i)passport"),
    ("irs_interest_rates", IRS + "payments/quarterly-interest-rates", "IRS, Quarterly interest rates", r"(?i)interest"),
    ("irs_fta", IRS + "payments/penalty-relief-due-to-first-time-abate-or-other-administrative-waiver", "IRS, Administrative penalty relief (first-time abate)", r"(?i)first.time"),   # URL corrected (first URL 404)
    ("irs_reasonable_cause", IRS + "payments/penalty-relief-due-to-reasonable-cause", "IRS, Penalty relief for reasonable cause", r"(?i)reasonable cause"),   # URL corrected (first URL 404)
    ("irs_payment_plans", IRS + "payments/payment-plans-installment-agreements", "IRS, Payment plans; installment agreements", r"(?i)payment plan"),
    ("irs_oic", IRS + "payments/offer-in-compromise", "IRS, Offer in compromise", r"(?i)offer in compromise"),
    ("irs_ip_pin", IRS + "identity-theft-fraud-scams/get-an-identity-protection-pin", "IRS, Get an identity protection PIN (IP PIN)", r"(?i)IP PIN"),
    ("irs_tbor", IRS + "taxpayer-bill-of-rights", "IRS, Taxpayer Bill of Rights", r"(?i)right to"),
    ("irs_foia", IRS + "privacy-disclosure/irs-freedom-of-information", "IRS, IRS Freedom of Information", r"(?i)freedom of information"),
    ("irs_keep_records", SBSE + "how-long-should-i-keep-records", "IRS, How long should I keep records?", r"(?i)keep"),   # added 2026-11-25 (Ch12 lane, merged from _pending)
    ("irs_cp2000", IRS + "individuals/understanding-your-cp2000-series-notice", "IRS, Understanding your CP2000 series notice", r"(?i)CP2000"),   # added 2026-11-26 (exam fix pass, merged from _pending)
]
for stem, url, title, expect in PAGES:
    add(stem, title, url, expect, min_words=150)

# ---- 2c. Internal Revenue Manual sections (URL form as served: some carry an "r" revision suffix)
IRM = [
    ("irm_1_2_1", "part1/irm_01-002-001", "IRM 1.2.1, Servicewide policy statements"),
    ("irm_3_42_10", "part3/irm_03-042-010r", "IRM 3.42.10, Authorized IRS e-file providers"),
    ("irm_4_10_4", "part4/irm_04-010-004", "IRM 4.10.4, Examination of income"),
    ("irm_4_10_7", "part4/irm_04-010-007", "IRM 4.10.7, Issue resolution (incl. weight of legal authorities)"),
    ("irm_4_10_8", "part4/irm_04-010-008r", "IRM 4.10.8, Report writing (revenue agent reports, 30-day letters)"),
    ("irm_4_13_1", "part4/irm_04-013-001r", "IRM 4.13.1, Audit reconsideration"),
    ("irm_5_1_12", "part5/irm_05-001-012r", "IRM 5.1.12, Cooperating with outside parties (collection)"),
    ("irm_5_1_19", "part5/irm_05-001-019", "IRM 5.1.19, Collection statute expiration"),
    ("irm_5_6_1", "part5/irm_05-006-001", "IRM 5.6.1, Collateral agreements and security type collateral"),
    ("irm_5_7_3", "part5/irm_05-007-003r", "IRM 5.7.3, Establishing responsibility and willfulness for the trust fund recovery penalty"),
    ("irm_5_7_4", "part5/irm_05-007-004r", "IRM 5.7.4, Investigation and recommendation of the trust fund recovery penalty"),
    ("irm_5_8_1", "part5/irm_05-008-001", "IRM 5.8.1, Offer in compromise: overview"),
    ("irm_5_8_4", "part5/irm_05-008-004", "IRM 5.8.4, Offer in compromise: investigation"),
    ("irm_5_9_1", "part5/irm_05-009-001r", "IRM 5.9.1, Bankruptcy and other insolvencies: overview"),
    ("irm_5_11_1", "part5/irm_05-011-001", "IRM 5.11.1, Notice of levy and seizure: preliminary actions"),
    ("irm_5_12_1", "part5/irm_05-012-001", "IRM 5.12.1, Federal tax liens: filing notices of lien"),
    ("irm_5_14_1", "part5/irm_05-014-001r", "IRM 5.14.1, Installment agreements: securing"),
    ("irm_5_15_1", "part5/irm_05-015-001", "IRM 5.15.1, Financial analysis handbook"),
    ("irm_5_16_1", "part5/irm_05-016-001r", "IRM 5.16.1, Currently not collectible"),
    ("irm_5_19_1", "part5/irm_05-019-001r", "IRM 5.19.1, Balance due"),
    ("irm_8_6_1", "part8/irm_08-006-001r", "IRM 8.6.1, Appeals: conference and issue resolution"),
    ("irm_8_7_1", "part8/irm_08-007-001", "IRM 8.7.1, Appeals: technical and procedural guidelines"),
    ("irm_8_22_4", "part8/irm_08-022-004", "IRM 8.22.4, Collection due process appeal program"),
    ("irm_8_24_1", "part8/irm_08-024-001", "IRM 8.24.1, Collection Appeals Program"),
    ("irm_13_1_7", "part13/irm_13-001-007", "IRM 13.1.7, Taxpayer Advocate Service case criteria"),
    ("irm_20_1_1", "part20/irm_20-001-001r", "IRM 20.1.1, Penalty relief: introduction (incl. first-time abate, reasonable cause)"),
    ("irm_20_2_7", "part20/irm_20-002-007r", "IRM 20.2.7, Interest: abatement and suspension of underpayment interest"),
    ("irm_21_3_7", "part21/irm_21-003-007r", "IRM 21.3.7, Processing third-party authorizations onto the CAF"),
    ("irm_21_5_3", "part21/irm_21-005-003r", "IRM 21.5.3, General claims procedures"),
    ("irm_25_6_1", "part25/irm_25-006-001r", "IRM 25.6.1, Statute of limitations processes and procedures"),
    ("irm_25_23_1", "part25/irm_25-023-001", "IRM 25.23.1, Identity protection and victim assistance: overview"),
    ("irm_25_25_1", "part25/irm_25-025-001r", "IRM 25.25.1, Return integrity verification program"),
]
for stem, path, title in IRM:
    add(stem, title + " (title as listed; section heading read in the cached text)", IRS + "irm/" + path,
        r"(?i)internal revenue manual|IRM|\d+\.\d+\.\d+", min_words=500)

# ---- 3. Publications (edition year read from the cached text) ---------------------------------
PUBS = [
    ("p1", "p1.pdf", "Pub 1, Your Rights as a Taxpayer"),
    ("p5", "p5.pdf", "Pub 5, Your Appeal Rights and How To Prepare a Protest If You Disagree"),
    ("p216", "p216.pdf", "Pub 216, Conference and Practice Requirements"),
    ("p556", "p556.pdf", "Pub 556, Examination of Returns, Appeal Rights, and Claims for Refund"),
    ("p594", "p594.pdf", "Pub 594, The IRS Collection Process"),
    ("p783", "p783.pdf", "Pub 783, Instructions on How to Apply for Certificate of Discharge of Property From Federal Tax Lien"),
    ("p908", "p908.pdf", "Pub 908, Bankruptcy Tax Guide"),
    ("p947", "p947.pdf", "Pub 947, Practice Before the IRS and Power of Attorney"),
    ("p971", "p971.pdf", "Pub 971, Innocent Spouse Relief"),
    ("p1035", "p1035.pdf", "Pub 1035, Extending the Tax Assessment Period"),
    ("p1345", "p1345.pdf", "Pub 1345, Handbook for Authorized IRS e-file Providers of Individual Income Tax Returns"),
    ("p1546", "p1546.pdf", "Pub 1546, The Taxpayer Advocate Service"),
    ("p1660", "p1660.pdf", "Pub 1660, Collection Appeal Rights"),
    ("p3112", "p3112.pdf", "Pub 3112, IRS e-file Application and Participation"),
    ("p3498", "p3498.pdf", "Pub 3498, The Examination Process"),
    ("p3498a", "p3498a.pdf", "Pub 3498-A, The Examination Process (Examinations by Mail)"),
    ("p4557", "p4557.pdf", "Pub 4557, Safeguarding Taxpayer Data"),
    ("p5027", "p5027.pdf", "Pub 5027, Identity Theft Information for Taxpayers"),
    ("p5708", "p5708.pdf", "Pub 5708, Creating a Written Information Security Plan for your Tax & Accounting Practice"),
]
for stem, fn, title in PUBS:
    add(stem, "IRS " + title + " - edition read from the cached text", PDF + fn, r"(?i)publication|pub", min_words=300)

# ---- 4. Forms and instructions (revision date read from the cached text) -----------------------
FORMS = [
    ("f2848", "Form 2848, Power of Attorney and Declaration of Representative"),
    ("i2848", "Instructions for Form 2848"),
    ("f8821", "Form 8821, Tax Information Authorization"), ("i8821", "Instructions for Form 8821"),
    ("f56", "Form 56, Notice Concerning Fiduciary Relationship"),
    ("f656b", "Form 656-B, Offer in Compromise Booklet (Forms 656 and 433-A (OIC))"),
    ("f433a", "Form 433-A, Collection Information Statement for Wage Earners and Self-Employed Individuals"),
    ("f433f", "Form 433-F, Collection Information Statement"),
    ("f9465", "Form 9465, Installment Agreement Request"), ("i9465", "Instructions for Form 9465"),
    ("f1127", "Form 1127, Application for Extension of Time for Payment of Tax Due to Undue Hardship"),
    ("f12153", "Form 12153, Request for a Collection Due Process or Equivalent Hearing"),
    ("f9423", "Form 9423, Collection Appeal Request"),
    ("f12203", "Form 12203, Request for Appeals Review"),
    ("f843", "Form 843, Claim for Refund and Request for Abatement"), ("i843", "Instructions for Form 843"),
    ("f1040x", "Form 1040-X, Amended U.S. Individual Income Tax Return"), ("i1040x", "Instructions for Form 1040-X"),
    ("f1310", "Form 1310, Statement of Person Claiming Refund Due a Deceased Taxpayer"),
    ("f872", "Form 872, Consent to Extend the Time to Assess Tax"),
    ("f911", "Form 911, Request for Taxpayer Advocate Service Assistance"),
    ("f14039", "Form 14039, Identity Theft Affidavit"),
    ("f8857", "Form 8857, Request for Innocent Spouse Relief"), ("i8857", "Instructions for Form 8857"),
    ("f8275", "Form 8275, Disclosure Statement"), ("i8275", "Instructions for Form 8275"),
    ("f8948", "Form 8948, Preparer Explanation for Not Filing Electronically"),
    ("f8879", "Form 8879, IRS e-file Signature Authorization"),
    ("f8453", "Form 8453, U.S. Individual Income Tax Transmittal for an IRS e-file Return"),
    ("f8867", "Form 8867, Paid Preparer's Due Diligence Checklist"), ("i8867", "Instructions for Form 8867"),
    ("f23", "Form 23, Application for Enrollment to Practice Before the Internal Revenue Service"),
    ("f8554", "Form 8554, Application for Renewal of Enrollment to Practice Before the Internal Revenue Service"),
]
for stem, title in FORMS:
    add(stem, "IRS " + title + " - revision read from the cached text", PDF + stem + ".pdf",
        r"(?i)form|instructions", min_words=150)


def to_text(raw: bytes, ctype: str, url: str) -> str:
    if url.lower().endswith(".pdf") or "pdf" in ctype:
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(raw)
            f.flush()
            return subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True, text=True).stdout
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["script", "style", "noscript", "nav", "header", "footer", "form", "svg", "button"]):
        t.decompose()
    node = (soup.find("div", id="tab_default_1") or soup.find("main") or soup.find("article")
            or soup.find("div", id="main-content") or soup.body or soup)
    for img in node.find_all("img"):
        if img.get("alt"):
            img.replace_with(f"[Figure text: {img['alt']}]")
    lines = [re.sub(r"[ \t ]+", " ", ln).strip() for ln in node.get_text("\n").splitlines()]
    out, blank = [], False
    for ln in lines:
        if not ln:
            if not blank:
                out.append("")
            blank = True
            continue
        out.append(ln)
        blank = False
    return "\n".join(out).strip() + "\n"


def fetch(url: str) -> tuple[int, str, bytes]:
    with tempfile.NamedTemporaryFile() as body, tempfile.NamedTemporaryFile(mode="r") as hdr:
        p = subprocess.run(["curl", "-sL", "--max-redirs", "8", "--max-time", str(TIMEOUT), "-A", USER_AGENT,
                            "-D", hdr.name, "-o", body.name, "-w", "%{http_code}", url], capture_output=True, text=True)
        if p.returncode == 47:
            return -47, "", b""          # too many redirects (redirect loop)
        code = int(p.stdout.strip() or 0)
        heads = Path(hdr.name).read_text(errors="replace").lower()
        ctype = (re.findall(r"content-type:\s*([^\r\n;]+)", heads) or [""])[-1]
        return code, ctype, Path(body.name).read_bytes()


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    only = set(argv[1:])
    today = datetime.date.today().isoformat()
    idx_path = out / "index.json"
    old = {r["file"]: r for r in json.loads(idx_path.read_text())} if idx_path.exists() else {}
    rows, gaps = [], []
    ids = {f: r["id"] for f, r in old.items() if r.get("id")}
    next_id = max((int(i[1:]) for i in ids.values()), default=0)
    for s in SOURCES:
        name = s["file"] + ".txt"
        if name not in ids:
            next_id += 1
            ids[name] = f"R{next_id:03d}"
        row = dict(id=ids[name], file=name, title=s["title"], url=s["url"], licence=s["licence"])
        if only and s["file"] not in only:
            prev = old.get(name)
            rows.append({**row, **{k: prev[k] for k in ("fetched", "status", "words") if prev and k in prev}}
                        if prev else {**row, "fetched": "", "status": "NOT FETCHED", "words": 0})
            continue
        if s["copy"]:
            src = BOOK / s["copy"]
            text = src.read_text(encoding="utf-8", errors="replace")
            (out / name).write_text(f"{s['url']}\tfetched 2026-11-17\n{text}", encoding="utf-8")
            words = len(text.split())
            print(f"COPY {row['id']} {s['file']}: {words} words")
            rows.append({**row, "fetched": "2026-11-17", "status": "cached (copied from book refcache/)", "words": words})
            continue
        time.sleep(PAUSE)
        try:
            code, ctype, raw = fetch(s["url"])
        except (OSError, ValueError) as e:
            code, ctype, raw = 0, "", b""
            print("ERR", s["file"], e)
        reason = None
        if code == -47:
            reason = "redirect loop (not circumvented)"
        elif code in (401, 403, 429, 503):
            reason = f"HTTP {code} (blocked; not retried another way)"
        elif code != 200:
            reason = f"HTTP {code}"
        text = ""
        if not reason:
            text = to_text(raw, ctype, s["url"])
            words = len(text.split())
            if BOT.search(text[:3000]) and words < 400:
                reason = "bot-check / unblock page (not circumvented)"
            elif not re.search(s["expect"], text):
                reason = f"page did not match expected content /{s['expect']}/ (wrong page or error page)"
            elif words < s["min_words"]:
                reason = f"only {words} words (below {s['min_words']})"
        if reason:
            print(f"GAP  {row['id']} {s['file']}: {reason}")
            gaps.append((row["id"], s["file"], s["url"], reason))
            (out / name).unlink(missing_ok=True)
            rows.append({**row, "fetched": today, "status": f"GAP: {reason}", "words": 0})
            continue
        (out / name).write_text(f"{s['url']}\tfetched {today}\n{text}", encoding="utf-8")
        words = len(text.split())
        print(f"OK   {row['id']} {s['file']}: {words} words")
        rows.append({**row, "fetched": today, "status": "cached", "words": words})
    rows.sort(key=lambda r: r["id"])
    idx_path.write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{sum(r['status'].startswith('cached') for r in rows)} cached, {len(gaps)} gap(s) this run; index: {idx_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
