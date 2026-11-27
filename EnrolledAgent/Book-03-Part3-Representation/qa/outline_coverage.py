#!/usr/bin/env python3
"""outline_coverage.py -- every chapter item points at the heading that teaches it.

Accuracy gate (answers the shelf's top review complaint, carried over from SIE:
questions on material the book never taught). Tag grammar, one per item:

    <!-- TAG: d2 | OUTLINE: 2.2 | TEACH: ch06-form-2848 -->

and every teaching section heading carries its outline code(s) and an anchor:

    ## Completing Form 2848 (2.2) {#ch06-form-2848}
    ## Collection due process hearings (3.2, 3.3) {#ch09-cdp}

EA3-2026 (cloned 2026-11-25 from EA2-2026, itself from EA1-2026 and EPA608 Book 1).
Outline codes are the book's numbering of the Part 3 content outline in the PSI
Candidate Information Bulletin (tools/refcache/psi_see_cib_12238.txt, bulletin
pp.38-42; EXAM-FACTS.md section 6; PLAN.md section 3): "<domain>.<topic group>",
so "2.2" = domain 2 (Representation before the IRS), topic group 2 (Form 2848,
Form 8821, CAF). 33 codes in all (OUTLINE_TOPICS). Codes appear in headings only as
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

DOMAINS = ("d1", "d2", "d3", "d4")

# The book's outline (PLAN.md section 3), grouped from the PSI Part 3 content outline
# (tools/refcache/psi_see_cib_12238.txt, bulletin pp.38-42). Chapter map in PLAN.md section 4.
OUTLINE_TOPICS = {
    # d1 Practices and Procedures (26 scored)
    "1.1": "Practice before the IRS: what it is, who may practice (categories of practitioners) and the extent of each one's practice rights",
    "1.2": "Becoming and staying an enrolled agent: requirements, enrollment cycle and renewal, continuing education, PTIN requirements",
    "1.3": "Practitioner duties: information to be furnished to the IRS, omissions or errors, due diligence, prompt disposition, returning client records, refund check negotiation",
    "1.4": "Former IRS employees and disbarred or suspended persons, conflicts of interest, supervisory responsibilities",
    "1.5": "Advertising, solicitation and fee information; fees (contingent, unconscionable)",
    "1.6": "Standards for written advice, tax return positions and preparing returns (covered opinions history)",
    "1.7": "Sanctionable acts, incompetence and disreputable conduct, OPR sanctions and procedure, frivolous submissions",
    "1.8": "Fraudulent transactions (badges of fraud) and taxpayer accuracy penalties (negligence, substantial understatement, valuation misstatements)",
    "1.9": "Return preparer rules and penalties: copy to taxpayer, signing and identifying numbers, copies or lists of returns, employee records (section 6060), due diligence penalties, assessment and appeal of preparer penalties",
    # d2 Representation before the IRS (25 scored)
    "2.1": "Power of attorney: purpose, authority granted, signature authority (assessment extensions, closing agreements), limits on signing returns, durable and other alternate forms",
    "2.2": "Form 2848 completion versus Form 8821, the CAF number, changing, revoking or withdrawing a representative",
    "2.3": "Client privacy and consent to disclose; conference and practice requirements (Publication 216)",
    "2.4": "Building the case: identifying the issues, criminal exposure, competence and time, conflicts in representation, IRS transcripts and e-Services",
    "2.5": "The taxpayer's financial situation: ability to pay, general financial health, third-party research, bankruptcy discharge, Collection Financial Standards",
    "2.6": "Supporting documentation and legal authority (Code and regulations, rulings and procedures, case law, forms and publications, PLRs, IRM, treaties, authoritative vs non-authoritative)",
    "2.7": "Statute of limitations, deadlines and timeliness, post-filing correspondence (math error and underreporter notices)",
    "2.8": "Third-party contacts, FOIA requests, tax avoidance versus evasion, return disclosure statements",
    "2.9": "Taxpayer Advocate Service, taxpayer identity theft, judicial levels beyond EA representation",
    # d3 Specific Areas of Representation (20 scored)
    "3.1": "Paying over time: extension of time to pay (Form 1127), installment agreements, offers in compromise, currently not collectible status",
    "3.2": "Enforced collection: collection notices, the federal tax lien and its notice, levy and seizure, collection summons, collection statute of limitations, passport certification",
    "3.3": "Collection appeals: the Collection Appeals Program and collection due process hearings (Form 12153)",
    "3.4": "The trust fund recovery penalty",
    "3.5": "Account adjustments (abatements, refund offsets), audit reconsideration, representing a decedent",
    "3.6": "Amended returns and claims for refund (Form 1040-X, Form 843) and their effect on the statute of limitations",
    "3.7": "Penalty and interest abatement: penalties subject to abatement, reasonable cause and other bases, interest abatement and recalculation, procedures",
    "3.8": "Audits and examinations: IRS authority, the section 7525 privilege, substantiation, time and place, steps, revenue agent reports and 30-day letters, CP2000 and correspondence audits, taxpayer options, burden of proof",
    "3.9": "Appeals: the right to appeal, requesting Appeals consideration (protests), the enrolled agent at the conference, settlement, the 90-day letter",
    # d4 Filing Process (14 scored)
    "4.1": "Return accuracy: reliance on software, miscalculations and duplicate entries",
    "4.2": "Record maintenance: retention of returns and records, data security (electronic, systems, paper)",
    "4.3": "Becoming an e-file provider (e-Services, EFIN) and the e-file mandate and its exceptions (Form 8948)",
    "4.4": "The electronic return originator: definition, responsibilities and advertising standards",
    "4.5": "IRS e-file compliance: levels of infractions, staying in the program, EFIN revocation appeals",
    "4.6": "E-file signature authorization and supporting documents (Forms 8879, 8453), rejected returns and their resolution (client notice, IP PIN)",
}
OUTLINE_CODES = tuple(OUTLINE_TOPICS)
assert len(OUTLINE_CODES) == 33


def code_domain(code: str) -> str:
    """'3.6' -> 'd3'."""
    return "d" + code.split(".", 1)[0]


CHAPTER_FILE = re.compile(r"^(0[2-9]|1[0-3])-.*\.md$")
EXAM_FILE = re.compile(r"^(14|15|16)-.*\.md$")

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*")
TAG = re.compile(r"<!--\s*TAG:\s*([^>]*?)\s*-->")
# a heading line that defines an anchor; the codes, if any, sit in the last (...) before it
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*\{#([\w:.-]+)[^}]*\}\s*$")
CODE = r"[1-4]\.[1-9]"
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
        return f"OUTLINE {code} is not a code in the Part 3 outline (PLAN.md section 3)"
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
                    fail(f"{name} heading {{#{a}}}: ({c}) is not a code in the Part 3 outline")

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
