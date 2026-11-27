#!/usr/bin/env python3
"""outline_coverage.py -- every chapter item points at the heading that teaches it.

Accuracy gate (answers the shelf's top review complaint, carried over from SIE:
questions on material the book never taught). Tag grammar, one per item:

    <!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-section-179 -->

and every teaching section heading carries its outline code(s) and an anchor:

    ## The section 179 deduction (2.5) {#ch08-section-179}
    ## Selling a partnership interest (1.5, 1.6) {#ch03-interest-sale}

EA2-2026 (cloned 2026-11-24 from EA1-2026, itself from EPA608 Book 1).
Outline codes are the book's numbering of the Part 2 content outline in the PSI
Candidate Information Bulletin (tools/refcache/psi_see_cib_12238.txt, bulletin
pp.34-37; EXAM-FACTS.md section 6; PLAN.md section 3): "<domain>.<topic group>",
so "2.5" = domain 2 (Business Tax Preparation), topic group 5 (depreciation).
29 codes in all (OUTLINE_TOPICS). Codes appear in headings only as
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

DOMAINS = ("d1", "d2", "d3")

# The book's outline (PLAN.md section 3), grouped from the PSI Part 2 content outline
# (tools/refcache/psi_see_cib_12238.txt, bulletin pp.34-37). Chapter map in PLAN.md section 4.
OUTLINE_TOPICS = {
    # d1 Business Entities and Considerations (30 scored)
    "1.1": "Business entity types (sole proprietorships, partnerships and qualified joint ventures, corporations, S corporations, LLCs, tax-exempt entities and associations)",
    "1.2": "Default classification and entity elections, employer identification numbers, accounting periods (tax year)",
    "1.3": "Information reporting (Forms W-2, W-4, 1099) and hobby versus business with its loss limits",
    "1.4": "Partnership income, expenses, distributions and flow-through (self-employment income); family partnerships",
    "1.5": "Partner dealings with the partnership (guaranteed payments, property exchanges), contributions of property or services, basis of a partner's interest",
    "1.6": "Partnership formation (agreement, general vs limited partners, capital), disposition of a partner's interest, dissolution (sale, death of a partner)",
    "1.7": "Partnership filing requirements, due dates, penalties, audit notices, cancellation of debt, partnership-level audit and opt-out",
    "1.8": "Corporate filing requirements, due dates, penalties, estimated tax, accumulated earnings tax, corporate minimum tax credit",
    "1.9": "Earnings and profits, shareholder dividends and distributions, special deductions (dividends-received, charitable), liquidations and stock redemptions",
    "1.10": "Forming a corporation (section 351, services for stock, money or property beyond stock, property subject to debt), controlled groups, closely held corporations",
    "1.11": "S corporations (qualifying, election, income and separately stated items, distributions, shareholder basis incl. loan basis, revocation, termination, reinstatement, debt discharge)",
    # d2 Business Tax Preparation (37 scored)
    "2.1": "Gross receipts and other income, cost of goods sold (inventory, uniform capitalization), net income or loss and at-risk limits, cancellation of business debt",
    "2.2": "Officer and employee compensation (deductibility, fringe benefits, family employment, statutory employees, reasonable compensation)",
    "2.3": "Business expenses: rent incl. self-rentals, travel, meals, gifts, vehicles, interest, insurance, taxes, bad debts, home office",
    "2.4": "Employment taxes",
    "2.5": "Depreciation, amortization (start-up and organizational costs), section 179, bonus, depletion, correcting errors, recapture and section 280F, capitalization and repair regulations",
    "2.6": "Qualified business income deduction (SSTBs, calculation, phase-in, UBIA)",
    "2.7": "General business credits (disabled access, research, small employer health care, foreign tax credit) and the net operating loss deduction",
    "2.8": "Business assets: basis, dispositions, like-kind exchanges, converted property, casualties, thefts and condemnations",
    "2.9": "Financial records: business activity codes, year-to-year comparison, income statement, balance sheet, accounting methods and changes (Form 3115)",
    "2.10": "Pass-through activity (K-1, separately stated and nondeductible items), book-tax reconciliation (M-1, M-2, M-3), related-party activity, loans to and from owners",
    "2.11": "Advising: reporting and filing obligations (extensions, penalties, international information returns, Form 1099 series, Form 8300), payment and deposit obligations",
    "2.12": "Advising: recordkeeping, entity selection, commingling, accounting-method advice, property transfers, business life cycle, specified service businesses, worker classification, timing and depreciation planning, ACA compliance",
    # d3 Specialized Returns and Taxpayers (18 scored)
    "3.1": "Trust and estate income tax: trust types, distributable net income and accounting income, exclusions and deductions, fraudulent trusts",
    "3.2": "Trust and estate income allocation (corpus vs income), K-1 items, filing requirements, tax years and penalties",
    "3.3": "Exempt organizations: qualifying and keeping exemption, applying (Forms 1023, 1024), Form 990 series, unrelated business taxable income",
    "3.4": "Retirement plans: employer and employee contributions, reporting, SEP and SIMPLE, prohibited transactions, qualified vs nonqualified, nondiscrimination",
    "3.5": "Farmers: farm income, depreciation, disaster-area provisions, farm rental (Form 4835), Schedule J, Schedule SE and estimated tax",
    "3.6": "Rental property: real estate professionals, commercial vs residential, mixed-use and vacation homes, passive loss limits, rental income and expenses",
}
OUTLINE_CODES = tuple(OUTLINE_TOPICS)
assert len(OUTLINE_CODES) == 29


def code_domain(code: str) -> str:
    """'3.6' -> 'd3'."""
    return "d" + code.split(".", 1)[0]


CHAPTER_FILE = re.compile(r"^(0[2-9]|1[0-3])-.*\.md$")
EXAM_FILE = re.compile(r"^(14|15|16)-.*\.md$")

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
TAG = re.compile(r"<!--\s*TAG:\s*([^>]*?)\s*-->")
# a heading line that defines an anchor; the codes, if any, sit in the last (...) before it
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*\{#([\w:.-]+)[^}]*\}\s*$")
CODE = r"[1-3]\.(?:1[0-2]|[1-9])"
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
        return f"OUTLINE {code} is not a code in the Part 2 outline (PLAN.md section 3)"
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
                    fail(f"{name} heading {{#{a}}}: ({c}) is not a code in the Part 2 outline")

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
