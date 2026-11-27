"""Tests for qa/outline_coverage.py (EA1-2026; cloned 2026-11-17 from EPA608).

Rule: every chapter item (02-13) carries
`<!-- TAG: <domain> | OUTLINE: code | TEACH: anchor -->`; the anchor exists IN
THE SAME FILE on a heading of the form `## Title (code) {#anchor}`, and that
heading carries the item's code. Exam items (14-, 15-, 16-) are exempt from TEACH
but must carry OUTLINE. Every OUTLINE code must be one of the 46 book outline
codes (1.1-1.9, 2.1-2.11, 3.1-3.9, 4.1-4.7, 5.1-5.6, 6.1-6.4; PLAN.md section 3,
grouped from the PSI Part 1 content outline) and must sit in the item's domain
(d3 -> 3.n).
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "outline_coverage.py"
TOPICS_TXT = TOOL.parents[1] / "tools" / "refcache" / "psi_see_cib_12238.txt"


def item(q, tag="d3", outline="3.6", teach="ch09-ctc"):
    parts = [f"TAG: {tag}"]
    if outline is not None:
        parts.append(f"OUTLINE: {outline}")
    if teach is not None:
        parts.append(f"TEACH: {teach}")
    return (f"**Q{q}.** Stem {q}?\n\nA. a\nB. b\nC. c\nD. d\n\n### Answer key\n**Q{q}: A** — rationale.\n\n"
            f"<!-- {' | '.join(parts)} -->\n\n")


HEAD = "# Chapter 9: Credits\n\n## The child tax credit (3.6) {#ch09-ctc}\n\nTeaching.\n\n"
CH9 = "09-credits.md"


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
    rc, out = run(tmp_path, {CH9: HEAD + item(1, teach="ch08-nowhere")})
    assert rc == 1 and "Q1" in out and "ch08-nowhere" in out, out


def test_anchor_with_wrong_outline_code_fails(tmp_path):
    text = HEAD.replace("(3.6)", "(3.7)")
    rc, out = run(tmp_path, {CH9: text + item(1)})
    assert rc == 1 and "Q1" in out and "3.7" in out, out


def test_anchor_heading_without_any_code_fails(tmp_path):
    text = HEAD.replace(" (3.6)", "")
    rc, out = run(tmp_path, {CH9: text + item(1)})
    assert rc == 1 and "Q1" in out, out


def test_anchor_in_a_different_chapter_fails(tmp_path):
    other = "# Chapter 10\n\n## Tax rates (4.1) {#ch10-rates}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {CH9: HEAD + item(1, outline="3.6", teach="ch10-rates"),
                             "10-taxation.md": other + item(1, "d4", "4.1", "ch10-rates")})
    assert rc == 1 and f"{CH9} Q1" in out and "10-taxation.md" in out, out


def test_chapter_item_missing_teach_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, teach=None)})
    assert rc == 1 and "TEACH" in out, out


def test_chapter_item_missing_outline_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, outline=None)})
    assert rc == 1 and "OUTLINE" in out, out


def test_untagged_chapter_item_fails(tmp_path):
    text = HEAD + item(1).replace("<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch09-ctc -->", "")
    rc, out = run(tmp_path, {CH9: text})
    assert rc == 1 and "Q1" in out, out


def test_heading_with_two_codes_covers_both(tmp_path):
    head = "# Chapter 6\n\n## Netting gains and losses (2.9, 2.10) {#ch06-netting}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"06-property.md":
                             head + item(1, "d2", "2.9", "ch06-netting") + item(2, "d2", "2.10", "ch06-netting")})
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
    text = HEAD.replace("(3.6)", "(3.10)")
    rc, out = run(tmp_path, {CH9: text + item(1, outline="3.10")})
    assert rc == 1 and "3.10" in out, out


def test_outline_code_in_the_wrong_section_fails(tmp_path):
    head = HEAD.replace("(3.6)", "(4.2)")
    rc, out = run(tmp_path, {CH9: head + item(1, tag="d3", outline="4.2")})
    assert rc == 1 and "domain" in out.lower(), out


def test_duplicate_anchor_across_files_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1),
                             "10-taxation.md": HEAD.replace("Chapter 9", "Chapter 10") + item(1)})
    assert rc == 1 and "duplicate" in out.lower(), out


def test_front_and_back_matter_ignored(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Title\n", "01-exam-decoded.md": "# Chapter 1\n",
                             "99-back-matter.md": "# Glossary\n"})
    assert rc == 0 and "0 chapter item" in out, out


# Each book code -> phrases from the PSI Part 1 outline lines it groups (PLAN.md section 3).
# Book-added codes (no PSI line, because the outline predates the topic) are listed in
# BOOK_ADDED and must stay the only unmapped codes.
PSI_LINES = {
    "d1": {"1.1": ["Use of prior years' returns", "Taxpayer personal information"],
           "1.2": ["Residency status and/or citizenship"], "1.3": ["Filing requirements and due date"],
           "1.4": ["Taxpayer filing status"], "1.5": ["Qualifications for dependency"],
           "1.6": ["Sources of worldwide taxable", "Sources of applicable credits", "Sources of tax payments"],
           "1.7": ["Previous IRS correspondence", "Additional required returns", "Special filing requirements",
                   "Foreign account and asset reporting"],
           "1.8": ["Kiddie"], "1.9": ["ACA requirements"]},
    "d2": {"2.1": ["Taxability of wages", "Constructive receipt"], "2.2": ["Interest Income", "Dividends and other",
           "Constructive dividends"],
           "2.3": ["Personal property rental", "Gambling income", "cancellation of debt", "Other income",
                   "Royalties", "State/local income tax refund"],
           "2.4": ["foreign income"], "2.5": ["Passive income and loss", "Pass-through income",
                                              "1099 MISC, 1099 NEC, 1099 K", "Publicly traded partnerships"],
           "2.6": ["Basis in a traditional IRA", "Required minimum distributions", "Loans from qualified plans",
                   "Inherited retirement accounts", "Foreign pensions"],
           "2.7": ["Social Security and Railroad Retirement"],
           "2.8": ["Basis of assets", "Basis of stock after stock splits"],
           "2.9": ["Capital gains and losses", "Options", "Non-business bad debts", "Investor versus trader"],
           "2.10": ["depreciation recapture", "Sale of a personal residence", "Installment sales", "Like-kind exchange"],
           "2.11": ["Retirement contribution limits", "Health savings accounts", "Other adjustments to income",
                    "Self-Employed Health Insurance"]},
    "d3": {"3.1": ["Other itemized deductions"], "3.2": ["Medical, dental", "Various taxes"],
           "3.3": ["Interest expense", "Charitable contributions", "casualty and theft", "Form 1040-NR"],
           "3.5": ["Qualified Business Income (QBI) deduction"],
           "3.6": ["Child and dependent care credit", "Child tax credit", "Adoption credits"],
           "3.7": ["Earned income tax credit"], "3.8": ["Education credits"],
           "3.9": ["Foreign tax credit", "ACA premium tax credit", "Other credits"]},
    "d4": {"4.1": ["Taxation"], "4.2": ["Alternative minimum tax"],
           "4.3": ["Net investment income tax", "Additional Medicare tax"], "4.4": ["Income in respect of decedent"],
           "4.5": ["Self-employment tax", "clergy", "military"],
           "4.6": ["Household employees", "Excess Social Security withholding", "Uncollected Social Security"],
           "4.7": ["Underpayment penalties", "Other taxes"]},
    "d5": {"5.1": ["Reporting obligations", "Penalty of perjury"],
           "5.2": ["Property sales", "carryovers", "timing of income", "Character of transaction"],
           "5.3": ["Education planning"], "5.4": ["Estate planning", "Retirement planning"],
           "5.5": ["Marriage and divorce", "Injured spouse", "Innocent spouse", "MFJ/MFS/HOH"],
           "5.6": ["Estimated tax and penalty avoidance", "claim for refund"]},
    "d6": {"6.1": ["Gross estate", "Jointly held property", "Marital deduction", "Life insurance, IRAs"],
           "6.2": ["Form 706: Form 1041"], "6.3": ["Gift-splitting", "Annual exclusion", "Form 709"],
           "6.4": ["FBAR, Form 8938, Form 8865", "Covered accounts", "Potential penalties"]},
}
# 3.4 (Schedule 1-A: tips, overtime, car loan interest, senior deduction) is new law
# (P.L. 119-21) that the current PSI outline lists no line for; the book files it under
# Deductions and Credits. Re-check against the 2027-28 outline (EXAM-FACTS section 5).
BOOK_ADDED = {"3.4": "d3"}
DOMAIN_MARKERS = {"d1": "PRELIMINARY WORK AND TAXPAYER DATA", "d2": "INCOME ANDASSETS",
                  "d3": "DEDUCTIONS AND CREDITS", "d4": "TAXATION", "d5": "ADVISING THE INDIVIDUAL TAXPAYER",
                  "d6": "SPECIALIZED RETURNS FOR INDIVIDUALS"}
LIGATURES = str.maketrans({"\ufb01": "fi", "\ufb00": "ff", "\ufb02": "fl"})


def _domain_blocks(text: str) -> dict[str, str]:
    """The cached bulletin's Part 1 outline (pp.29-32), split at the six domain headings."""
    text = text.translate(LIGATURES)
    start = text.index("Special Enrollment Examination: Part 1\n")
    start = text.index(DOMAIN_MARKERS["d1"], start)
    end = text.index("Special Enrollment Examination: Part 2", start) if "Special Enrollment Examination: Part 2" in text[start:] else len(text)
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
    for code, dom in BOOK_ADDED.items():
        assert oc.code_domain(code) == dom
    for dom, codes in PSI_LINES.items():
        for code, phrases in codes.items():
            assert oc.code_domain(code) == dom
            for ph in phrases:
                assert ph.lower() in blocks[dom].lower(), f"{code}: PSI line {ph!r} not in the cached {dom} outline"


def test_known_codes():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert len(oc.OUTLINE_CODES) == 46
    counts = {d: sum(1 for c in oc.OUTLINE_CODES if c.split(".")[0] == d) for d in "123456"}
    assert counts == {"1": 9, "2": 11, "3": 9, "4": 7, "5": 6, "6": 4}


def test_code_domain_mapping():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert [oc.code_domain(c) for c in ("1.1", "2.11", "3.4", "6.4")] == ["d1", "d2", "d3", "d6"]
