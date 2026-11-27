#!/usr/bin/env python3
"""Fetch the Enrolled Agent Part 2 (Businesses, TY2026) primary-source refcache (EA2 scaffold, 2026-11-24;
source list re-written for business tax; machinery cloned from EA1 Book 1, 2026-11-17).

Ported from EPA608/Book-01-EPA-608-Universal/tools/fetch_refcache.py (itself from CRCST/CCMA).
One .txt per source, line 1 = "<URL>\tfetched YYYY-MM-DD", then the page text; index.json holds one
row per file {id, file, title, url, licence, fetched, status, words}. `id` is a stable row number
(R001, R002, ...): a file keeps the id it already has in index.json, and a new file gets the next
unused number, so ids never shift. Writers cite the FILE stem in [VERIFY: stem (section)] tags.

Stem prefixes (tools/build_sources.py groups on them):
  usc26_<sec>    Internal Revenue Code section (Cornell LII mirror of the OLRC text; uscode.house.gov
                 was in a "temporary format" on 2026-11-17 and returned 404 for section views)
  pl119_21       Public Law 119-21 (govinfo), the 2025 reconciliation act
  cfr31_* / cfr26_*  regulations via LII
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

# ---- 1. Internal Revenue Code (Title 26) via LII: the Part 2 (business) sections ---------------
IRC = [
    ("1", "Tax imposed (incl. estates and trusts rate schedule)"), ("11", "Tax imposed (corporations)"),
    ("38", "General business credit"), ("41", "Credit for increasing research activities"),
    ("44", "Expenditures to provide access to disabled individuals"), ("45R", "Employee health insurance expenses of small employers"),
    ("61", "Gross income defined"), ("108", "Income from discharge of indebtedness"),
    ("132", "Certain fringe benefits"), ("162", "Trade or business expenses"), ("163", "Interest (incl. section 163(j))"),
    ("164", "Taxes"), ("165", "Losses"), ("166", "Bad debts"), ("167", "Depreciation"),
    ("168", "Accelerated cost recovery system (incl. bonus, section 168(k))"), ("170", "Charitable contributions (corporate limits)"),
    ("172", "Net operating loss deduction"), ("174", "Amortization of research and experimental expenditures"),
    ("174A", "Domestic research or experimental expenditures (P.L. 119-21)"),
    ("179", "Election to expense certain depreciable business assets"), ("183", "Activities not engaged in for profit"),
    ("195", "Start-up expenditures"), ("199A", "Qualified business income"), ("243", "Dividends received by corporations"),
    ("248", "Organizational expenditures"), ("263", "Capital expenditures"), ("263A", "Capitalization and inclusion in inventory costs"),
    ("267", "Losses, expenses, and interest with respect to transactions between related taxpayers"),
    ("274", "Disallowance of certain entertainment, etc., expenses"), ("280A", "Business use of home, rental of vacation homes"),
    ("280F", "Limitation on depreciation for luxury automobiles"), ("301", "Distributions of property"),
    ("302", "Distributions in redemption of stock"), ("312", "Effect on earnings and profits"), ("316", "Dividend defined"),
    ("331", "Gain or loss to shareholders in corporate liquidations"), ("336", "Gain or loss recognized on property distributed in complete liquidation"),
    ("351", "Transfer to corporation controlled by transferor"), ("357", "Assumption of liability"),
    ("358", "Basis to distributees"), ("362", "Basis to corporations"), ("401", "Qualified pension, profit-sharing, and stock bonus plans"),
    ("404", "Deduction for contributions of an employer to an employees' trust or annuity plan"),
    ("408", "Individual retirement accounts (SEP and SIMPLE IRAs)"), ("415", "Limitations on benefits and contribution under qualified plans"),
    ("441", "Period for computation of taxable income"), ("446", "General rule for methods of accounting"),
    ("448", "Limitation on use of cash method of accounting"), ("461", "General rule for taxable year of deduction (incl. 461(l))"),
    ("465", "Deductions limited to amount at risk"), ("469", "Passive activity losses and credits limited"),
    ("471", "General rule for inventories"), ("481", "Adjustments required by changes in method of accounting"),
    ("501", "Exemption from tax on corporations, certain trusts, etc."), ("511", "Imposition of tax on unrelated business income of charitable, etc., organizations"),
    ("512", "Unrelated business taxable income"), ("513", "Unrelated trade or business"),
    ("531", "Imposition of accumulated earnings tax"), ("535", "Accumulated taxable income"),
    ("641", "Imposition of tax (estates and trusts)"), ("642", "Special rules for credits and deductions (estates and trusts)"),
    ("643", "Definitions applicable to subparts A, B, C, and D (DNI)"), ("651", "Deduction for trusts distributing current income only"),
    ("661", "Deduction for estates and trusts accumulating income or distributing corpus"),
    ("671", "Trust income, deductions, and credits attributable to grantors and others as substantial owners"),
    ("701", "Partners, not partnership, subject to tax"), ("702", "Income and credits of partner"), ("703", "Partnership computations"),
    ("704", "Partner's distributive share"), ("705", "Determination of basis of partner's interest"),
    ("706", "Taxable years of partner and partnership"), ("707", "Transactions between partner and partnership"),
    ("721", "Nonrecognition of gain or loss on contribution"), ("722", "Basis of contributing partner's interest"),
    ("723", "Basis of property contributed to partnership"), ("731", "Extent of recognition of gain or loss on distribution"),
    ("732", "Basis of distributed property other than money"), ("741", "Recognition and character of gain or loss on sale or exchange"),
    ("751", "Unrealized receivables and inventory items"), ("752", "Treatment of certain liabilities"),
    ("754", "Manner of electing optional adjustment to basis of partnership property"),
    ("1031", "Exchange of real property held for productive use or investment"), ("1033", "Involuntary conversions"),
    ("1231", "Property used in the trade or business and involuntary conversions"),
    ("1245", "Gain from dispositions of certain depreciable property"), ("1250", "Gain from dispositions of certain depreciable realty"),
    ("1361", "S corporation defined"), ("1362", "Election; revocation; termination"), ("1363", "Effect of election on corporation"),
    ("1366", "Pass-thru of items to shareholders"), ("1367", "Adjustments to basis of stock of shareholders, etc."),
    ("1368", "Distributions"), ("1374", "Tax imposed on certain built-in gains"), ("1375", "Tax imposed when passive investment income of corporation having accumulated earnings and profits exceeds 25 percent of gross receipts"),
    ("1402", "Definitions (self-employment income)"), ("1563", "Definitions and special rules (controlled groups)"),
    ("3101", "Rate of tax (FICA employee)"), ("3111", "Rate of tax (FICA employer)"), ("3121", "Definitions (employment taxes)"),
    ("3301", "Rate of tax (FUTA)"), ("4975", "Tax on prohibited transactions"),
    ("6031", "Return of partnership income"), ("6041", "Information at source (Form 1099 threshold)"),
    ("6041A", "Returns regarding payments of remuneration for services and direct sales"),
    ("6050W", "Returns relating to payments made in settlement of payment card and third party network transactions"), ("6033", "Returns by exempt organizations"), ("6050I", "Returns relating to cash received in trade or business"),
    ("6221", "Determination at partnership level"), ("6652", "Failure to file certain information returns, registration statements, etc."),
    ("6656", "Failure to make deposit of taxes"), ("6698", "Failure to file partnership return"),
    ("6699", "Failure to file S corporation return"), ("6721", "Failure to file correct information returns"),
    ("7701", "Definitions"),
]
# Sections written as one undivided paragraph (no "(a)") are checked on their subject instead.
UNDIVIDED = {"671": r"grantor", "701": r"partner", "722": r"contribution", "723": r"contribut",
             "741": r"sale or exchange", "754": r"election"}
for sec, name in IRC:
    add(f"usc26_{sec.lower()}", f"26 U.S.C. §{sec}, {name} (LII)", LIIU + sec,
        UNDIVIDED.get(sec, r"\(a\)"), licence=LII, min_words=30 if sec in UNDIVIDED else 60)   # §701 is one sentence

add("pl119_21", "Public Law 119-21, 139 Stat. 72 (July 4, 2025), the 2025 reconciliation act (govinfo HTML)",
    "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm", r"SEC\. 70201", min_words=10000)
add("cfr26_301_7701_3", "26 CFR 301.7701-3, Classification of certain business entities (check-the-box) (LII)",
    "https://www.law.cornell.edu/cfr/text/26/301.7701-3", r"[Ee]ligible entity", licence=LII)

# ---- 2. Revenue procedures, notices, other agency pages ---------------------------------------
add("notice_2025_67", "Notice 2025-67 (2026 retirement-plan cost-of-living limits) - FINAL",
    DROP + "n-25-67.pdf", r"2026", min_words=300)
add("notice_2026_10", "Notice 2026-10 (2026 standard mileage rates) - FINAL", DROP + "n-26-10.pdf", r"[Mm]ileage")
add("ssa_cbb", "SSA, Contribution and Benefit Base (Social Security wage base by year)",
    "https://www.ssa.gov/oact/cola/cbb.html", r"2026")
add("irs_obbb_business", "IRS, One Big Beautiful Bill provisions (business provisions page)",
    IRS + "newsroom/one-big-beautiful-bill-provisions", r"(?i)business")

# ---- 3. Publications (edition year in the title) ----------------------------------------------
PUBS = [
    ("p15", "p15.pdf", "Pub 15 (Circular E), Employer's Tax Guide - edition year read from the cached text"),
    ("p15b", "p15b.pdf", "Pub 15-B, Employer's Tax Guide to Fringe Benefits - edition year read from the cached text"),
    ("p334", "p334.pdf", "Pub 334, Tax Guide for Small Business - edition year read from the cached text"),
    ("p463", "p463.pdf", "Pub 463, Travel, Gift, and Car Expenses - edition year read from the cached text"),
    ("p538", "p538.pdf", "Pub 538, Accounting Periods and Methods - edition year read from the cached text"),
    ("p541", "p541.pdf", "Pub 541, Partnerships - edition year read from the cached text"),
    ("p542", "p542.pdf", "Pub 542, Corporations - edition year read from the cached text"),
    ("p544", "p544.pdf", "Pub 544, Sales and Other Dispositions of Assets - edition year read from the cached text"),
    ("p551", "p551.pdf", "Pub 551, Basis of Assets - edition year read from the cached text"),
    ("p547", "p547.pdf", "Pub 547, Casualties, Disasters, and Thefts - edition year read from the cached text"),
    ("p560", "p560.pdf", "Pub 560, Retirement Plans for Small Business - edition year read from the cached text"),
    ("p225", "p225.pdf", "Pub 225, Farmer's Tax Guide - edition year read from the cached text"),
    ("p527", "p527.pdf", "Pub 527, Residential Rental Property - edition year read from the cached text"),
    ("p925", "p925.pdf", "Pub 925, Passive Activity and At-Risk Rules - edition year read from the cached text"),
    ("p946", "p946.pdf", "Pub 946, How To Depreciate Property - edition year read from the cached text"),
    ("p557", "p557.pdf", "Pub 557, Tax-Exempt Status for Your Organization - edition year read from the cached text"),
    ("p598", "p598.pdf", "Pub 598, Tax on Unrelated Business Income of Exempt Organizations - edition year read from the cached text"),
    ("p587", "p587.pdf", "Pub 587, Business Use of Your Home - edition year read from the cached text"),
    ("p583", "p583.pdf", "Pub 583, Starting a Business and Keeping Records - edition year read from the cached text"),
]
for stem, fn, title in PUBS:
    add(stem, "IRS " + title, PDF + fn, r"[Pp]ublication|Pub", min_words=1000)

# ---- 4. Instructions (edition year read from the cached text) ---------------------------------
FORMS = [
    ("i1065", PDF + "i1065.pdf", "Instructions for Form 1065"),
    ("i1120", PDF + "i1120.pdf", "Instructions for Form 1120"),
    ("i1120s", PDF + "i1120s.pdf", "Instructions for Form 1120-S"),
    ("i1041", PDF + "i1041.pdf", "Instructions for Form 1041 and Schedules A, B, G, J, and K-1"),
    ("i4562", PDF + "i4562.pdf", "Instructions for Form 4562"),
    ("i990", PDF + "i990.pdf", "Instructions for Form 990"),
    ("i8995", PDF + "i8995.pdf", "Instructions for Form 8995"),
    ("i3115", PDF + "i3115.pdf", "Instructions for Form 3115"),
    ("i1099gi", PDF + "i1099gi.pdf", "General Instructions for Certain Information Returns"),
    ("i941", PDF + "i941.pdf", "Instructions for Form 941"),
]
for stem, url, title in FORMS:
    add(stem, "IRS " + title, url, r"(?i)form|schedule|instructions", min_words=200)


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
