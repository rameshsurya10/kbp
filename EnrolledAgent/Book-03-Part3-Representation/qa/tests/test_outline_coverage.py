"""Tests for qa/outline_coverage.py (EA3-2026; cloned 2026-11-25 from EA2-2026, itself from EA1-2026 and EPA608).

Rule: every chapter item (02-13) carries
`<!-- TAG: <domain> | OUTLINE: code | TEACH: anchor -->`; the anchor exists IN
THE SAME FILE on a heading of the form `## Title (code) {#anchor}`, and that
heading carries the item's code. Exam items (14-, 15-, 16-) are exempt from TEACH
but must carry OUTLINE. Every OUTLINE code must be one of the 33 book outline
codes (1.1-1.9, 2.1-2.9, 3.1-3.9, 4.1-4.6; PLAN.md section 3, grouped from the PSI
Part 3 content outline) and must sit in the item's domain (d3 -> 3.n).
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


HEAD = "# Chapter 10: Refunds\n\n## Claims for refund (3.6) {#ch13-rental}\n\nTeaching.\n\n"
CH9 = "10-tfrp-refunds-abatement.md"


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
    head = "# Chapter 8\n\n## Third-party contacts and the Taxpayer Advocate (2.8, 2.9) {#ch08-tpc}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"08-statutes.md":
                             head + item(1, "d2", "2.8", "ch08-tpc") + item(2, "d2", "2.9", "ch08-tpc")})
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
    text = HEAD.replace("(3.6)", "(4.7)")
    rc, out = run(tmp_path, {CH9: text + item(1, outline="4.7")})
    assert rc == 1 and "4.7" in out, out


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


# Each book code -> phrases from the PSI Part 3 outline lines it groups (PLAN.md section 3).
# Part 3 has no book-added codes: every code maps to PSI lines (BOOK_ADDED is empty).
# Phrases avoid apostrophes (the bulletin mixes straight and curly ones).
LIGATURES = str.maketrans({"\ufb01": "fi", "\ufb00": "ff", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl"})
PSI_LINES = {
    "d1": {"1.1": ["What constitutes practice before the IRS",
                   "Categories of individuals who may practice and extent of practice privileges"],
           "1.2": ["Requirements for Enrolled Agents", "Continuing education requirements",
                   "Enrollment cycle and renewal", "PTIN requirements"],
           "1.3": ["Information to be furnished to the IRS", "Omission or error on return, document, or affidavit",
                   "Due diligence requirements", "Rules for refund check negotiation",
                   "Rules for prompt disposition of matters before the IRS", "records and documents"],
           "1.4": ["Rules for employing or accepting assistance from former IRS employees or disbarred/suspended persons",
                   "Conflict of interest", "Practitioner supervisory responsibilities"],
           "1.5": ["Rules for restrictions on advertising, solicitation and fee information",
                   "Rules regarding fees (e.g., contingent, unconscionable)"],
           "1.6": ["Standards for written advice, covered opinions, tax return positions and preparing returns"],
           "1.7": ["Sanctionable acts", "Incompetence and disreputable conduct",
                   "Sanctions imposed by the Office of Professional Responsibility",
                   "Frivolous submissions (returns and documents)"],
           "1.8": ["Fraudulent transactions (e.g., badges of fraud)",
                   "Types of penalties (e.g., negligence, substantial understatement, overvaluation)"],
           "1.9": ["Assessment and appeal procedures for preparer penalties", "Furnishing a copy of a return to a taxpayer",
                   "Signing returns and furnishing identifying numbers", "Keeping copies or lists of returns prepared",
                   "Employees engaged or employed during a return period", "Preparer due diligence penalties"]},
    "d2": {"2.1": ["Purpose of power of attorney",
                   "Signature authority (e.g., extension of assessment period, closing agreement)",
                   "Authority granted by taxpayer", "Limitations on signing tax returns on behalf of taxpayer",
                   "Alternate forms of power of attorney (durable)"],
           "2.2": ["Proper completion of power of attorney (Form 2848)",
                   "Distinctions between power of attorney (Form 2848) and tax information authorization (Form 8821)",
                   "Requirements to be met when changing or dropping representatives or withdrawal of representative",
                   "Purpose of a Centralized Authorization File (CAF) number"],
           "2.3": ["Rules for client privacy and consent to disclose",
                   "Conference and practice requirements (Publication 216)"],
           "2.4": ["Identification of tax issue(s) with supporting details", "Potential for criminal aspects",
                   "Competence, expertise, and time to handle issue", "Conflict of interest in regards to representation",
                   "Transcripts from IRS (e.g., access to and use of e-services)"],
           "2.5": ["ability to pay the tax", "General financial health", "Third-party research",
                   "Discharge of the tax liability in bankruptcy", "IRS Collection Financial Standards"],
           "2.6": ["Financial documents and expense records",
                   "Legal documents (e.g., birth certificate, divorce decrees, lawsuit settlements)",
                   "Prior and subsequent tax returns", "Business entity supporting documents",
                   "Internal Revenue Code and income tax regulations", "Revenue rulings and revenue procedures",
                   "Case law", "Private letter ruling", "Internal Revenue Manual",
                   "Authoritative versus non-authoritative source material", "Tax treaties"],
           "2.7": ["Statute of limitations",
                   "Post-filing correspondence (e.g., math error notices, under-reporting notices)",
                   "Deadlines and timeliness requirements"],
           "2.8": ["Third-party correspondence (e.g., witness communications, employment records)",
                   "Freedom of Information Act (FOIA) requests", "Tax avoidance vs tax evasion",
                   "Tax return disclosure statements"],
           "2.9": ["Taxpayer Advocate Service", "Taxpayer identity Theft",
                   "Judicial levels of representation beyond the scope of EA representation"]},
    "d3": {"3.1": ["Extension of time to pay (e.g., Form 1127)", "Installment agreements", "Offer in compromise",
                   "Currently Not Collectible"],
           "3.2": ["Collection notice and Notice of Federal Tax Lien", "Levy and seizure of taxpayer",
                   "IRS Collection Summons", "Collections statute of limitations", "Passport revocation"],
           "3.3": ["Collection appeals program", "Collection appeals and due process (e.g., lien, levy, and Form 12153)"],
           "3.4": ["Trust fund recovery penalty"],
           "3.5": ["account (e.g., abatements and refund offsets)", "Requesting an audit reconsideration",
                   "Representing a decedent"],
           "3.6": ["Amended returns and claims for refund (e.g., Form 1040X, Form 843, effect on statute of limitations)"],
           "3.7": ["Penalties subject to abatement", "Basis for having penalties abated or refunded",
                   "Basis for having interest abated or refunded", "Interest recalculation",
                   "Procedures for requesting abatement"],
           "3.8": ["IRS authority to investigate", "Limited practitioner privilege (e.g., IRC section 7525)",
                   "Verification and substantiation of entries on the return",
                   "IRS authority to fix time and place of investigation",
                   "Interpretation and analysis of revenue agent report (RAR)",
                   "Interpretation and analysis of CP-2000 notice and correspondence audits",
                   "Explanations of taxpayer options", "burden of proof"],
           "3.9": ["Right to appeal Revenue Agent findings", "Request for appeals consideration",
                   "Enrolled Agent appearance at appeals conference", "Settlement function of the appeals process",
                   "Issuance of 90-day letter"]},
    "d4": {"4.1": ["Reliance on software", "Miscalculations and recognition of duplicate entries"],
           "4.2": ["Length of time to retain returns and records", "Data security (e.g., electronic, systems, paper)"],
           "4.3": ["Application process to be an e-file provider (e.g., e-services, EFIN)",
                   "E-file mandate and exceptions (Form 8948)"],
           "4.4": ["Advertising standards", "Definition and responsibilities of an ERO"],
           "4.5": ["Levels of infractions", "Compliance requirements to continue in program",
                   "EFIN revocation appeal process"],
           "4.6": ["E-file authorization and supporting documentation (e.g., Form 8879 and Form 8453)",
                   "Rejected returns and resolution (e.g., client notification, IP PIN)"]},
}
BOOK_ADDED: dict[str, str] = {}
DOMAIN_MARKERS = {"d1": "PRACTICES AND PROCEDURES", "d2": "REPRESENTATION BEFORE THE IRS",
                  "d3": "SPECIFIC AREAS OF REPRESENTATION", "d4": "FILING PROCESS"}


def _domain_blocks(text: str) -> dict[str, str]:
    """The cached bulletin's Part 3 outline (pp.38-42), split at the four domain headings."""
    text = text.translate(LIGATURES)
    start = text.index("Special Enrollment Examination: Part 3\n          Examination Content Outline")
    start = text.index(DOMAIN_MARKERS["d1"], start)
    end = text.index("Examination Results", start)
    part = text[start:end]
    pos = {d: part.index(m) for d, m in DOMAIN_MARKERS.items()}
    order = sorted(pos, key=pos.get)
    assert order == list(DOMAIN_MARKERS)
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
    assert len(oc.OUTLINE_CODES) == 33
    counts = {d: sum(1 for c in oc.OUTLINE_CODES if c.split(".")[0] == d) for d in "1234"}
    assert counts == {"1": 9, "2": 9, "3": 9, "4": 6}


def test_code_domain_mapping():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert [oc.code_domain(c) for c in ("1.1", "1.9", "2.9", "3.6", "4.6")] == ["d1", "d1", "d2", "d3", "d4"]
