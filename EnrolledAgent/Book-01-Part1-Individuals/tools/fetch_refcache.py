#!/usr/bin/env python3
"""Fetch the Enrolled Agent Part 1 (TY2026) primary-source refcache (EA1 Book 1 scaffold, 2026-11-17).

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
add("p6079", "IRS Pub 6079 (Rev. 5-2026), AFTR Course Outline for 2026 individual returns - FINAL",
    PDF + "p6079.pdf", r"2026", copy="refcache/p6079.txt")

# ---- 1. Internal Revenue Code (Title 26) via LII -----------------------------------------------
IRC = [
    ("1", "Tax imposed"), ("2", "Definitions and special rules (surviving spouse, head of household)"),
    ("21", "Expenses for household and dependent care services"), ("23", "Adoption expenses"),
    ("24", "Child tax credit"), ("25A", "American Opportunity and Lifetime Learning credits"),
    ("25B", "Elective deferrals and IRA contributions by certain individuals (saver's credit)"),
    ("25C", "Energy efficient home improvement credit"), ("25D", "Residential clean energy credit"),
    ("32", "Earned income"), ("36B", "Refundable credit for coverage under a qualified health plan"),
    ("55", "Alternative minimum tax imposed"), ("56", "Adjustments in computing AMTI"),
    ("57", "Items of tax preference"), ("58", "Denial of certain losses (AMT)"), ("59", "Other definitions and special rules (AMT)"),
    ("61", "Gross income defined"), ("62", "Adjusted gross income defined"), ("63", "Taxable income defined"),
    ("67", "2-percent floor on miscellaneous itemized deductions"), ("68", "Overall limitation on itemized deductions"),
    ("72", "Annuities; certain proceeds of endowment and life insurance contracts"),
    ("86", "Social security and tier 1 railroad retirement benefits"),
    ("101", "Certain death benefits"), ("102", "Gifts and inheritances"), ("104", "Compensation for injuries or sickness"),
    ("108", "Income from discharge of indebtedness"), ("117", "Qualified scholarships"),
    ("119", "Meals or lodging furnished for the convenience of the employer"),
    ("121", "Exclusion of gain from sale of principal residence"), ("125", "Cafeteria plans"),
    ("127", "Educational assistance programs"), ("129", "Dependent care assistance programs"),
    ("132", "Certain fringe benefits"), ("135", "Income from United States savings bonds used to pay higher education tuition and fees"),
    ("137", "Adoption assistance programs"), ("139", "Disaster relief payments"),
    ("151", "Allowance of deductions for personal exemptions"), ("152", "Dependent defined"),
    ("163", "Interest"), ("164", "Taxes"), ("165", "Losses"), ("170", "Charitable, etc., contributions and gifts"),
    ("199A", "Qualified business income"), ("213", "Medical, dental, etc., expenses"),
    ("219", "Retirement savings"), ("221", "Interest on education loans"), ("223", "Health savings accounts"),
    ("224", "Qualified tips (P.L. 119-21)"), ("225", "Qualified overtime compensation (P.L. 119-21)"),
    ("530A", "Trump accounts (P.L. 119-21)"), ("529", "Qualified tuition programs"),
    ("911", "Citizens or residents of the United States living abroad"),
    ("1001", "Determination of amount of and recognition of gain or loss"), ("1011", "Adjusted basis for determining gain or loss"),
    ("1012", "Basis of property-cost"), ("1014", "Basis of property acquired from a decedent"),
    ("1015", "Basis of property acquired by gifts and transfers in trust"), ("1016", "Adjustments to basis"),
    ("1211", "Limitation on capital losses"), ("1212", "Capital loss carrybacks and carryovers"),
    ("1221", "Capital asset defined"), ("1222", "Other terms relating to capital gains and losses"),
    ("1223", "Holding period of property"), ("1401", "Rate of tax (self-employment income)"),
    ("1402", "Definitions (self-employment income)"), ("1411", "Imposition of tax (net investment income)"),
    ("2001", "Imposition and rate of estate tax"), ("2010", "Unified credit against estate tax"),
    ("2056", "Bequests, etc., to surviving spouse"), ("2503", "Taxable gifts"), ("2513", "Gift by husband or wife to third party"),
    ("3101", "Rate of tax (FICA employee; Additional Medicare Tax)"), ("6012", "Persons required to make returns of income"),
    ("6013", "Joint returns of income tax by husband and wife"), ("6015", "Relief from joint and several liability on joint return"),
    ("6017", "Self-employment tax returns"), ("6038D", "Information with respect to foreign financial assets"),
    ("6072", "Time for filing income tax returns"), ("6654", "Failure by individual to pay estimated income tax"),
]
for sec, name in IRC:
    # §6017 is a single undivided paragraph (no "(a)"), so its check is on its subject instead.
    add(f"usc26_{sec.lower()}", f"26 U.S.C. §{sec}, {name} (LII)", LIIU + sec,
        r"self-employment" if sec == "6017" else r"\(a\)", licence=LII)

add("pl119_21", "Public Law 119-21, 139 Stat. 72 (July 4, 2025), the 2025 reconciliation act (govinfo HTML)",
    "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm", r"SEC\. 70201", min_words=10000)
add("cfr31_1010_350", "31 CFR 1010.350, Reports of foreign financial accounts (FBAR) (LII)",
    "https://www.law.cornell.edu/cfr/text/31/1010.350", r"foreign financial account", licence=LII)
add("cfr31_1010_306", "31 CFR 1010.306, Filing of reports (FBAR $10,000 aggregate threshold and due date) (LII)",
    "https://www.law.cornell.edu/cfr/text/31/1010.306", r"\$10,000", licence=LII)
add("cfr26_1_6038d_2", "26 CFR 1.6038D-2, Requirement to report specified foreign financial assets (8938 thresholds) (LII)",
    "https://www.law.cornell.edu/cfr/text/26/1.6038D-2", r"\$50,000", licence=LII)

# ---- 2. Revenue procedures, notices, news releases --------------------------------------------
add("rp_2025_19", "Rev. Proc. 2025-19 (2026 HSA / HDHP limits) - FINAL", DROP + "rp-25-19.pdf", r"2026")
add("notice_2025_67", "Notice 2025-67 (2026 retirement-plan cost-of-living limits, saver's credit AGI tiers) - FINAL",
    DROP + "n-25-67.pdf", r"2026", min_words=300)
add("notice_2026_10", "Notice 2026-10 (2026 standard mileage rates) - FINAL", DROP + "n-26-10.pdf", r"[Mm]ileage")
add("irs_obbb_individuals", "IRS, Working Families Tax Cuts (One Big Beautiful Bill) provisions: individuals and workers",
    IRS + "newsroom/one-big-beautiful-bill-provisions-individuals-and-workers", r"[Tt]ips")
add("irs_ir_2025_111", "IRS, IR-2025-111: 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500",
    IRS + "newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500", r"24,500")
add("irs_ctc", "IRS, Child Tax Credit (credits and deductions page)", IRS + "credits-deductions/individuals/child-tax-credit", r"[Cc]hild")
add("irs_ir_2026_135", "IRS, IR-2026-135: permanent charitable deduction for non-itemizers begins for returns filed next year",
    IRS + "newsroom/irs-reminder-permanent-charitable-contribution-deduction-begins-for-returns-filed-next-year-for-taxpayers-who-do-not-itemize",
    r"[Cc]haritable")
add("irs_energy_credits_faq", "IRS, FAQs for modification of sections 25C, 25D, 25E, 30C, 30D, 45L, 45W and 179D under P.L. 119-21",
    IRS + "newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb",
    r"25D")
add("irs_fbar_compare", "IRS, Comparison of Form 8938 and FBAR requirements",
    IRS + "businesses/comparison-of-form-8938-and-fbar-requirements", r"8938")
add("ssa_cbb", "SSA, Contribution and Benefit Base (Social Security wage base by year)",
    "https://www.ssa.gov/oact/cola/cbb.html", r"2026")

# ---- 3. Publications (edition year in the title) ----------------------------------------------
PUBS = [
    ("p17_2025", "p17.pdf", "Pub 17, Your Federal Income Tax (2025) - PRIOR-YEAR edition: unchanged rules only"),
    ("p501", "p501.pdf", "Pub 501, Dependents, Standard Deduction, and Filing Information (2025) - PRIOR-YEAR"),
    ("p596", "p596.pdf", "Pub 596, Earned Income Credit (2025) - PRIOR-YEAR"),
    ("p970", "p970.pdf", "Pub 970, Tax Benefits for Education (2025) - PRIOR-YEAR"),
    ("p590a", "p590a.pdf", "Pub 590-A, Contributions to IRAs (2025) - PRIOR-YEAR"),
    ("p590b", "p590b.pdf", "Pub 590-B, Distributions from IRAs (2025) - PRIOR-YEAR"),
    ("p969", "p969.pdf", "Pub 969, HSAs and Other Tax-Favored Health Plans (2025) - PRIOR-YEAR"),
    ("p525", "p525.pdf", "Pub 525, Taxable and Nontaxable Income (2025) - PRIOR-YEAR"),
    ("p505", "p505.pdf", "Pub 505, Tax Withholding and Estimated Tax (2026) - FINAL"),
    ("p523", "p523.pdf", "Pub 523, Selling Your Home (2025) - PRIOR-YEAR"),
    ("p550", "p550.pdf", "Pub 550, Investment Income and Expenses (2025) - PRIOR-YEAR"),
    ("p559", "p559.pdf", "Pub 559, Survivors, Executors, and Administrators (2025) - PRIOR-YEAR"),
    ("p555", "p555.pdf", "Pub 555, Community Property (Rev. 2024) - PRIOR-YEAR"),
]
for stem, fn, title in PUBS:
    add(stem, "IRS " + title, PDF + fn, r"[Pp]ublication|Pub", min_words=1000)
add("p525_2026_draft", "IRS Pub 525 (2026) DRAFT - not final; cite only with a DRAFT-FORM note", DFT + "p525--dft.pdf", r"2026", min_words=1000)

# ---- 4. Forms and instructions ----------------------------------------------------------------
FORMS = [
    ("f1040_2026_draft", DFT + "f1040--dft.pdf", "Form 1040 (2026) DRAFT"),
    ("f1040s1a_2026_draft", DFT + "f1040s1a--dft.pdf", "Schedule 1-A (Form 1040) DRAFT, Additional Deductions (tax year not legible in the text layer; dollar figures match 2026 statute)"),
    ("f1040sa_2026_draft", DFT + "f1040sa--dft.pdf", "Schedule A (Form 1040) DRAFT, Itemized Deductions (TY2026: line 5e prints the 2026 $40,400 cap and $505,000 threshold)"),
    ("i1040gi_2025_draft", DFT + "i1040gi--dft.pdf", "Instructions for Form 1040 (2025) DRAFT dated Feb 25 2026 - TY2025, NOT the 2026 instructions (the irs-dft file had not rolled to 2026 on 2026-11-17)"),
    ("i1040sca_2025_draft", DFT + "i1040sca--dft.pdf", "Instructions for Schedule A (2025) DRAFT - TY2025, NOT the 2026 instructions (irs-dft file not yet rolled to 2026 on 2026-11-17)"),
    ("i2441_2026_draft", DFT + "i2441--dft.pdf", "Instructions for Form 2441 (2026) DRAFT (child and dependent care credit)"),
    ("f1040s1a", PDF + "f1040s1a.pdf", "Schedule 1-A (Form 1040) (2025) FINAL, PRIOR-YEAR form"),
    ("i1040gi", PDF + "i1040gi.pdf", "Instructions for Form 1040 (2025) FINAL, PRIOR-YEAR"),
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
