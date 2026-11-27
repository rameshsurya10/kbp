"""Tests for qa/outline_coverage.py (EA2-2026; cloned 2026-11-24 from EA1-2026, itself from EPA608).

Rule: every chapter item (02-13) carries
`<!-- TAG: <domain> | OUTLINE: code | TEACH: anchor -->`; the anchor exists IN
THE SAME FILE on a heading of the form `## Title (code) {#anchor}`, and that
heading carries the item's code. Exam items (14-, 15-, 16-) are exempt from TEACH
but must carry OUTLINE. Every OUTLINE code must be one of the 29 book outline
codes (1.1-1.11, 2.1-2.12, 3.1-3.6; PLAN.md section 3, grouped from the PSI
Part 2 content outline) and must sit in the item's domain (d3 -> 3.n).
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "outline_coverage.py"
TOPICS_TXT = TOOL.parents[1] / "tools" / "refcache" / "psi_see_cib_12238.txt"


def item(q, tag="d3", outline="3.6", teach="ch13-rental"):
    parts = [f"TAG: {tag}"]
    if outline is not None:
        parts.append(f"OUTLINE: {outline}")
    if teach is not None:
        parts.append(f"TEACH: {teach}")
    return (f"**Q{q}.** Stem {q}?\n\nA. a\nB. b\nC. c\nD. d\n\n### Answer key\n**Q{q}: A** — rationale.\n\n"
            f"<!-- {' | '.join(parts)} -->\n\n")


HEAD = "# Chapter 13: Rentals\n\n## Passive rental losses (3.6) {#ch13-rental}\n\nTeaching.\n\n"
CH9 = "13-retirement-plans-farmers-rentals.md"


def run(tmp_path, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_anchor_present_with_matching_code_passes(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1) + item(2)})
    assert rc == 0, out
    assert "2 chapter item" in out


def test_missing_anchor_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, teach="ch12-nowhere")})
    assert rc == 1 and "Q1" in out and "ch12-nowhere" in out, out


def test_anchor_with_wrong_outline_code_fails(tmp_path):
    text = HEAD.replace("(3.6)", "(3.5)")
    rc, out = run(tmp_path, {CH9: text + item(1)})
    assert rc == 1 and "Q1" in out and "3.5" in out, out


def test_anchor_heading_without_any_code_fails(tmp_path):
    text = HEAD.replace(" (3.6)", "")
    rc, out = run(tmp_path, {CH9: text + item(1)})
    assert rc == 1 and "Q1" in out, out


def test_anchor_in_a_different_chapter_fails(tmp_path):
    other = "# Chapter 12\n\n## Trust types (3.1) {#ch12-trusts}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {CH9: HEAD + item(1, outline="3.6", teach="ch12-trusts"),
                             "12-trusts.md": other + item(1, "d3", "3.1", "ch12-trusts")})
    assert rc == 1 and f"{CH9} Q1" in out and "12-trusts.md" in out, out


def test_chapter_item_missing_teach_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, teach=None)})
    assert rc == 1 and "TEACH" in out, out


def test_chapter_item_missing_outline_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, outline=None)})
    assert rc == 1 and "OUTLINE" in out, out


def test_untagged_chapter_item_fails(tmp_path):
    text = HEAD + item(1).replace("<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental -->", "")
    rc, out = run(tmp_path, {CH9: text})
    assert rc == 1 and "Q1" in out, out


def test_heading_with_two_codes_covers_both(tmp_path):
    head = "# Chapter 10\n\n## K-1 items and the M-1 (2.9, 2.10) {#ch10-k1}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"10-qbi.md":
                             head + item(1, "d2", "2.9", "ch10-k1") + item(2, "d2", "2.10", "ch10-k1")})
    assert rc == 0, out


def test_exam_item_exempt_from_teach(tmp_path):
    exam = "# Practice Exam 1\n\n## Practice Exam 1 (100 questions)\n\n" + item(1, teach=None)
    rc, out = run(tmp_path, {"14-practice-exam-1.md": exam})
    assert rc == 0 and "1 exam item" in out, out


def test_exam_item_must_carry_outline(tmp_path):
    exam = "# Practice Exam 3\n\n" + item(7, outline=None, teach=None)
    rc, out = run(tmp_path, {"16-practice-exam-3.md": exam})
    assert rc == 1 and "Q7" in out and "OUTLINE" in out, out


def test_unknown_outline_code_fails(tmp_path):
    text = HEAD.replace("(3.6)", "(3.7)")
    rc, out = run(tmp_path, {CH9: text + item(1, outline="3.7")})
    assert rc == 1 and "3.7" in out, out


def test_outline_code_in_the_wrong_section_fails(tmp_path):
    head = HEAD.replace("(3.6)", "(2.5)")
    rc, out = run(tmp_path, {CH9: head + item(1, tag="d3", outline="2.5")})
    assert rc == 1 and "domain" in out.lower(), out


def test_duplicate_anchor_across_files_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1),
                             "12-trusts.md": HEAD.replace("Chapter 13", "Chapter 12") + item(1)})
    assert rc == 1 and "duplicate" in out.lower(), out


def test_front_and_back_matter_ignored(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Title\n", "01-exam-decoded.md": "# Chapter 1\n",
                             "99-back-matter.md": "# Glossary\n"})
    assert rc == 0 and "0 chapter item" in out, out


# Each book code -> phrases from the PSI Part 2 outline lines it groups (PLAN.md section 3).
# Part 2 has no book-added codes: every code maps to PSI lines (BOOK_ADDED is empty).
LIGATURES = str.maketrans({"\ufb01": "fi", "\ufb00": "ff", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl"})
PSI_LINES = {
    "d1": {"1.1": ["Sole proprietorships", "Partnerships and qualified joint ventures", "S corporations", "LLCs",
                   "Tax-exempt entities and associations"],
           "1.2": ["Entity type default classifications and elections", "Employer identification number",
                   "Accounting periods (tax year)"],
           "1.3": ["Reporting requirements (e.g., Forms W-2, W-4, Form 1099)", "Hobby versus business determination"],
           "1.4": ["Partnership income, expenses, distributions, and flow-through", "Family partnerships"],
           "1.5": ["dealings with partnership", "Contribution of property and/or services to a partnership",
                   "Basis of partner"],
           "1.6": ["Disposition of partner", "Partnership formation", "Dissolution of partnership"],
           "1.7": ["Filing requirements, due dates, penalties, and audit notice requirements",
                   "Partnership cancellation of debt", "Partnership level audit and opt-out"],
           "1.8": ["Filing requirements, due dates, and penalties", "Accumulated earnings tax", "Estimated tax payments",
                   "Corporate minimum tax credit"],
           "1.9": ["Earnings and profits", "Shareholder dividends, distributions", "dividends received deductions",
                   "Liquidations and stock redemptions"],
           "1.10": ["Forming a corporation", "Services rendered to a corporation in return for stock",
                    "IRC section 351 exchange", "Transfer of property subject to indebtedness", "Controlled groups",
                    "Closely held corporations"],
           "1.11": ["Requirements to qualify", "Election procedure", "Income, expenses and separately stated items",
                    "Revocation, termination and reinstatement", "Debt discharge"]},
    "d2": {"2.1": ["Gross receipts and other income", "Cost of goods sold", "Net income/loss and at-risk limitations",
                   "Cancellation of business debt"],
           "2.2": ["compensation (e.g., deductibility, fringe benefits", "statutory employee"],
           "2.3": ["Business rental deduction, including self-rentals", "Business bad debts",
                   "Business travel, meals, and gift expenses", "Vehicle use and expenses", "Interest expense",
                   "Insurance expense", "Home office"],
           "2.4": ["Employment taxes"],
           "2.5": ["IRC section 179", "bonus", "Capitalization and repair regulations", "Depreciation recovery"],
           "2.6": ["Qualified business income (QBI)"],
           "2.7": ["general business credits", "Net operating loss deduction"],
           "2.8": ["Basis of assets", "Disposition of property or assets", "Like kind exchange", "Converted property",
                   "Casualties, thefts, and condemnations"],
           "2.9": ["Income statement", "Balance sheet", "Method of accounting and changes", "Proper business type"],
           "2.10": ["Pass-through activity", "Reconciliation of tax versus books", "Related party activity",
                    "Loans to and from owners"],
           "2.11": ["Reporting and filing obligations", "Payments and deposit obligations"],
           "2.12": ["Record-keeping requirements", "Selection of business entity", "Comingling",
                    "Advice on accounting methods", "Transfer of property in or out of the business",
                    "Life cycle of the business", "Worker classification", "Deductions and credits for tax planning",
                    "ACA compliance"]},
    "d3": {"3.1": ["Trust types", "Distributable net income and accounting income", "Fraudulent trusts"],
           "3.2": ["corpus versus income", "items reported on the K-1", "Filing requirements, tax years, and penalties"],
           "3.3": ["Qualifying for and maintaining tax-exempt status", "Applying for IRS tax-exempt status",
                   "Form 990 series", "Unrelated business taxable income"],
           "3.4": ["Employer and employee contributions", "Plans for self-employed persons", "Prohibited transactions",
                   "Non-discrimination rules"],
           "3.5": ["Farm income", "Depreciation for farmers", "Disaster-area provisions", "Farm rental",
                   "Farm tax computation"],
           "3.6": ["Real estate professional", "Commercial rentals versus residential rentals",
                   "Mixed used property/vacation home", "Passive loss limitation", "Rental income", "Rental expenses"]},
}
BOOK_ADDED: dict[str, str] = {}
DOMAIN_MARKERS = {"d1": "BUSINESS ENTITIES AND CONSIDERATIONS", "d2": "BUSINESS TAX PREPARATION",
                  "d3": "SPECIALIZED RETURNS AND TAXPAYERS"}


def _domain_blocks(text: str) -> dict[str, str]:
    """The cached bulletin's Part 2 outline (pp.34-38), split at the three domain headings."""
    text = text.translate(LIGATURES)
    start = text.index("Special Enrollment Examination: Part 2\n          Examination Content Outline")
    start = text.index(DOMAIN_MARKERS["d1"], start)
    end = text.index("Special Enrollment Examination: Part 3", start)
    part = text[start:end]
    pos = {d: part.index(m) for d, m in DOMAIN_MARKERS.items()}
    order = sorted(pos, key=pos.get)
    return {d: part[pos[d]:(pos[order[n + 1]] if n + 1 < len(order) else len(part))] for n, d in enumerate(order)}


def test_every_code_maps_to_a_psi_outline_line_in_its_domain():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    blocks = _domain_blocks(TOPICS_TXT.read_text(encoding="utf-8"))
    mapped = {c for dom in PSI_LINES.values() for c in dom}
    assert mapped | set(BOOK_ADDED) == set(oc.OUTLINE_CODES)
    assert not mapped & set(BOOK_ADDED)
    for dom, codes in PSI_LINES.items():
        for code, phrases in codes.items():
            assert oc.code_domain(code) == dom
            for ph in phrases:
                assert ph.lower() in " ".join(blocks[dom].split()).lower(), \
                    f"{code}: PSI line {ph!r} not in the cached {dom} outline"


def test_known_codes():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert len(oc.OUTLINE_CODES) == 29
    counts = {d: sum(1 for c in oc.OUTLINE_CODES if c.split(".")[0] == d) for d in "123"}
    assert counts == {"1": 11, "2": 12, "3": 6}


def test_code_domain_mapping():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert [oc.code_domain(c) for c in ("1.1", "1.11", "2.12", "3.6")] == ["d1", "d1", "d2", "d3"]
