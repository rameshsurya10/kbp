#!/usr/bin/env python3
"""outline_coverage.py -- every chapter item points at the heading that teaches it.

Accuracy gate (answers the shelf's top review complaint, carried over from SIE:
questions on material the book never taught). Tag grammar, one per item:

    <!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch09-child-tax-credit -->

and every teaching section heading carries its outline code(s) and an anchor:

    ## The child tax credit and credit for other dependents (3.6) {#ch09-child-tax-credit}
    ## Netting gains and losses (2.9, 2.10) {#ch06-netting}

EA1-2026 (cloned 2026-11-17 from EPA608 Book 1, itself from CRCST/CCMA/SIE).
Outline codes are the book's numbering of the Part 1 content outline in the PSI
Candidate Information Bulletin (tools/refcache/psi_see_cib_12238.txt pp.29-33;
EXAM-FACTS.md section 6; PLAN.md section 3): "<domain>.<topic group>", so
"3.6" = domain 3 (Deductions and Credits), topic group 6 (child-related
credits). 46 codes in all (OUTLINE_TOPICS). Codes appear in headings only as
codes; PSI's outline wording is never printed verbatim.

Checks (all BLOCKING):
  - Chapter files (02-13): every item has a tag with OUTLINE and TEACH; the
    TEACH anchor is defined on a heading IN THE SAME FILE; that heading lists
    the item's OUTLINE code. An anchor found only in another file is reported
    with that file's name.
  - Exam files (14-, 15-, 16-): every item carries OUTLINE (TEACH is exempt:
    exam items mix chapters).
  - Every OUTLINE code (on items and headings) is a real code (OUTLINE_CODES),
    and an item's code sits in its own domain (d3 -> 3.n).
  - No anchor is defined twice in the book (pandoc ids must be unique).
Other files (00-, 01-, 99-) are not read.

Usage: python3 qa/outline_coverage.py [manuscript_dir]
Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from pathlib import Path

DOMAINS = ("d1", "d2", "d3", "d4", "d5", "d6")

# The book's outline (PLAN.md section 3), grouped from the PSI Part 1 content outline.
OUTLINE_TOPICS = {
    # d1 Preliminary Work with Taxpayer Data (14 scored)
    "1.1": "Prior-year returns, carryovers and taxpayer identity data (DOB, marital status, IP PIN, ID)",
    "1.2": "Residency and citizenship (resident vs nonresident alien, green card, visas, ITIN)",
    "1.3": "Filing requirements and due dates",
    "1.4": "Filing status",
    "1.5": "Dependency qualification (qualifying child, qualifying relative)",
    "1.6": "Sourcing the return (worldwide income, exclusions, adjustments, standard vs itemized, credits, payments)",
    "1.7": "Prior IRS correspondence and other filings (employment, gift, FBAR/8938 triggers, disaster areas, injured spouse)",
    "1.8": "Kiddie tax",
    "1.9": "ACA (household income, household size, premium tax credit reconciliation)",
    # d2 Income and Assets (17 scored)
    "2.1": "Wages, compensation and constructive receipt",
    "2.2": "Interest, dividends, fund distributions and constructive dividends",
    "2.3": "Other income (personal property rental, gambling, cancellation of debt, scholarships, barter, hobby, alimony, combat pay, recoveries, NOL, illegal income, royalties)",
    "2.4": "Foreign income (treaties, Forms 1116, 2555, 3520, 5471)",
    "2.5": "Passive income and loss, K-1 items, basis and QBI items, PTPs, Forms 1099-MISC/-NEC/-K",
    "2.6": "Retirement plan and IRA distributions (basis, Roth, rollovers, QCDs, excess contributions, early-distribution tax, prohibited transactions, conversions, RMDs, loans, inherited accounts, foreign pensions)",
    "2.7": "Social Security and railroad retirement benefits",
    "2.8": "Basis of property (purchased, gifted, inherited; stock splits and stock dividends)",
    "2.9": "Capital gains and losses (netting, holding period, virtual currency, mark-to-market, options, investor vs trader, nonbusiness bad debts)",
    "2.10": "Dispositions (depreciation recapture, Form 1099-A, home sale exclusion, installment sales, like-kind exchanges)",
    "2.11": "Adjustments to income (SE tax, retirement contributions, HSAs, student loan interest, alimony, military moving, SE health insurance)",
    # d3 Deductions and Credits (17 scored)
    "3.1": "Standard deduction vs itemizing and the overall limit on itemized deductions",
    "3.2": "Medical and dental expenses; taxes paid (SALT cap)",
    "3.3": "Interest, charitable contributions, casualty and theft losses, other itemized deductions, 1040-NR itemized deductions",
    "3.4": "Schedule 1-A deductions (qualified tips, qualified overtime, car loan interest, senior deduction)",
    "3.5": "Qualified business income deduction",
    "3.6": "Child tax credit, credit for other dependents, child and dependent care credit, adoption credit",
    "3.7": "Earned income tax credit (eligibility, due diligence, disallowance)",
    "3.8": "Education credits",
    "3.9": "Foreign tax credit, premium tax credit and other credits",
    # d4 Taxation (15 scored)
    "4.1": "Regular tax computation (brackets, qualified dividend and capital gain rates)",
    "4.2": "Alternative minimum tax and the prior-year minimum tax credit",
    "4.3": "Net investment income tax and Additional Medicare Tax",
    "4.4": "Income in respect of a decedent",
    "4.5": "Self-employment tax, clergy and military",
    "4.6": "Household employees, excess Social Security withholding, uncollected Social Security and Medicare tax",
    "4.7": "Underpayment penalties, interest and other taxes",
    # d5 Advising the Individual Taxpayer (11 scored)
    "5.1": "Reporting obligations, recordkeeping and penalties of perjury",
    "5.2": "Property sales, timing strategies, capital vs ordinary character and carryovers",
    "5.3": "Education planning",
    "5.4": "Estate and retirement planning",
    "5.5": "Marriage, divorce, community property, filing-status trade-offs, injured and innocent spouse",
    "5.6": "Estimated tax planning, refund claims and amended returns",
    # d6 Specialized Returns for Individuals (11 scored)
    "6.1": "Estate tax (gross and taxable estate, unified credit, jointly held property, marital deduction and portability, life insurance and retirement assets)",
    "6.2": "Forms 706 and 1041 filing requirements and due dates",
    "6.3": "Gift tax (annual exclusion, gift-splitting, unified credit, GST, Form 709)",
    "6.4": "International information reporting (FBAR, Forms 8938, 8865, 5471, 3520; penalties)",
}
OUTLINE_CODES = tuple(OUTLINE_TOPICS)
assert len(OUTLINE_CODES) == 46


def code_domain(code: str) -> str:
    """'3.6' -> 'd3'."""
    return "d" + code.split(".", 1)[0]


CHAPTER_FILE = re.compile(r"^(0[2-9]|1[0-3])-.*\.md$")
EXAM_FILE = re.compile(r"^(14|15|16)-.*\.md$")

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
TAG = re.compile(r"<!--\s*TAG:\s*([^>]*?)\s*-->")
# a heading line that defines an anchor; the codes, if any, sit in the last (...) before it
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*\{#([\w:.-]+)[^}]*\}\s*$")
CODE = r"[1-6]\.(?:1[01]|[1-9])"
CODES_IN_HEADING = re.compile(rf"\(\s*({CODE}(?:\s*[,;]\s*{CODE})*)\s*\)\s*$")
COMMENT = re.compile(r"<!--.*?-->", re.S)


def parse_tag(body: str) -> dict:
    """'d3 | OUTLINE: 3.6 | TEACH: x' -> {'section': 'd3', 'OUTLINE': '3.6', 'TEACH': 'x'}."""
    fields = [f.strip() for f in body.split("|")]
    out = {"section": fields[0]}
    for f in fields[1:]:
        if ":" in f:
            k, v = f.split(":", 1)
            out[k.strip().upper()] = v.strip()
    return out


def anchors(text: str) -> dict:
    """anchor -> list of outline codes on its heading ([] if the heading has none)."""
    out = {}
    for line in COMMENT.sub("", text).splitlines():
        m = HEADING.match(line)
        if m:
            c = CODES_IN_HEADING.search(m.group(1))
            out[m.group(2)] = [x.strip() for x in re.split(r"[,;]", c.group(1))] if c else []
    return out


def items(text: str):
    """(q, [tag dicts]) per item; an item's block runs to the next stem."""
    lines = text.splitlines()
    starts = [i for i, ln in enumerate(lines) if STEM.match(ln)]
    for n, i in enumerate(starts):
        block = "\n".join(lines[i:starts[n + 1] if n + 1 < len(starts) else len(lines)])
        yield int(STEM.match(lines[i]).group(1)), [parse_tag(t) for t in TAG.findall(block)]


def code_problem(code: str, section: str) -> str | None:
    if code not in OUTLINE_CODES:
        return f"OUTLINE {code} is not a code in the Part 1 outline (PLAN.md section 3)"
    if section in DOMAINS and code_domain(code) != section:
        return f"OUTLINE {code} is outside domain {section} (domain mismatch)"
    return None


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    mdir = Path(argv[0]) if argv else Path(__file__).resolve().parent.parent / "manuscript"
    files = sorted(p for p in mdir.glob("*.md") if CHAPTER_FILE.match(p.name) or EXAM_FILE.match(p.name))
    texts = {p.name: p.read_text(encoding="utf-8") for p in files}
    book_anchors = {name: anchors(t) for name, t in texts.items() if CHAPTER_FILE.match(name)}
    fails = n_ch = n_ex = 0

    def fail(msg):
        nonlocal fails
        fails += 1
        print(msg)

    seen: dict = {}
    for name, anc in book_anchors.items():
        for a, codes in anc.items():
            if a in seen:
                fail(f"duplicate anchor {{#{a}}} in {seen[a]} and {name}")
            seen.setdefault(a, name)
            for c in codes:
                if c not in OUTLINE_CODES:
                    fail(f"{name} heading {{#{a}}}: ({c}) is not a code in the Part 1 outline")

    for name, text in texts.items():
        exam = bool(EXAM_FILE.match(name))
        for q, tags in items(text):
            n_ex += exam
            n_ch += not exam
            where = f"{name} Q{q}"
            if len(tags) != 1:
                fail(f"{where}: {'no TAG comment' if not tags else 'more than one TAG comment'}")
                continue
            t = tags[0]
            code = t.get("OUTLINE")
            if not code:
                fail(f"{where}: TAG has no OUTLINE code")
            else:
                why = code_problem(code, t["section"])
                if why:
                    fail(f"{where}: {why}")
            if exam:
                continue
            teach = t.get("TEACH")
            if not teach:
                fail(f"{where}: chapter item has no TEACH anchor")
                continue
            own = book_anchors.get(name, {})
            if teach not in own:
                elsewhere = [f for f, anc in book_anchors.items() if teach in anc and f != name]
                fail(f"{where}: TEACH {{#{teach}}} is not a heading in this chapter"
                     + (f" (it is in {', '.join(elsewhere)})" if elsewhere else ""))
            elif code and code not in own[teach]:
                fail(f"{where}: TEACH {{#{teach}}} heading carries "
                     f"({', '.join(own[teach]) or 'no outline code'}), not OUTLINE {code}")

    print(f"outline_coverage: {n_ch} chapter item(s), {n_ex} exam item(s), "
          f"{sum(len(a) for a in book_anchors.values())} anchored heading(s); {fails} finding(s)   gate 0")
    print("RESULT: PASS" if fails == 0 else "RESULT: FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
