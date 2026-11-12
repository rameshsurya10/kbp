"""Tests for qa/outline_coverage.py (EPA608 Book 1; ported 2026-11-12 from CRCST).

Rule: every chapter item (02-11) carries
`<!-- TAG: <section> | OUTLINE: code | TEACH: anchor -->`; the anchor exists IN
THE SAME FILE on a heading of the form `## Title (code) {#anchor}`, and that
heading carries the item's code. Exam items (12-, 13-, 14-) are exempt from TEACH
but must carry OUTLINE. Every OUTLINE code must be one of the 24 book outline
codes (C.1-C.7, I.1-I.4, II.1-II.6, III.1-III.7; PLAN.md section 3, grouped from
EPA's Test Topics page) and must sit in the item's section (t2 -> II.n).
"""
import pathlib
import re
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "outline_coverage.py"
TOPICS_TXT = TOOL.parents[1] / "tools" / "refcache" / "epa608_test_topics.txt"


def item(q, tag="t2", outline="II.2", teach="ch09-leak-rates"):
    parts = [f"TAG: {tag}"]
    if outline is not None:
        parts.append(f"OUTLINE: {outline}")
    if teach is not None:
        parts.append(f"TEACH: {teach}")
    return (f"**Q{q}.** Stem {q}?\n\nA. a\nB. b\nC. c\nD. d\n\n### Answer key\n**Q{q}: A** — rationale.\n\n"
            f"<!-- {' | '.join(parts)} -->\n\n")


HEAD = "# Chapter 9: Type II leaks\n\n## Leak-rate thresholds (II.2) {#ch09-leak-rates}\n\nTeaching.\n\n"
CH9 = "09-type-ii-leaks-repair.md"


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
    text = HEAD.replace("(II.2)", "(II.1)")
    rc, out = run(tmp_path, {CH9: text + item(1)})
    assert rc == 1 and "Q1" in out and "II.1" in out, out


def test_anchor_heading_without_any_code_fails(tmp_path):
    text = HEAD.replace(" (II.2)", "")
    rc, out = run(tmp_path, {CH9: text + item(1)})
    assert rc == 1 and "Q1" in out, out


def test_anchor_in_a_different_chapter_fails(tmp_path):
    other = "# Chapter 10\n\n## Liquid first (II.3) {#ch10-liquid-first}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {CH9: HEAD + item(1, outline="II.2", teach="ch10-liquid-first"),
                             "10-type-ii-recovery-safety.md": other + item(1, "t2", "II.3", "ch10-liquid-first")})
    assert rc == 1 and f"{CH9} Q1" in out and "10-type-ii-recovery-safety.md" in out, out


def test_chapter_item_missing_teach_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, teach=None)})
    assert rc == 1 and "TEACH" in out, out


def test_chapter_item_missing_outline_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1, outline=None)})
    assert rc == 1 and "OUTLINE" in out, out


def test_untagged_chapter_item_fails(tmp_path):
    text = HEAD + item(1).replace("<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rates -->", "")
    rc, out = run(tmp_path, {CH9: text})
    assert rc == 1 and "Q1" in out, out


def test_heading_with_two_codes_covers_both(tmp_path):
    head = "# Chapter 6\n\n## The three Rs and recovery speed (C.6, C.5) {#ch06-three-rs}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"06-recovery-evacuation.md":
                             head + item(1, "core", "C.6", "ch06-three-rs") + item(2, "core", "C.5", "ch06-three-rs")})
    assert rc == 0, out


def test_exam_item_exempt_from_teach(tmp_path):
    exam = "# Universal Practice Exam 1\n\n## Universal Practice Exam 1 (100 questions)\n\n" + item(1, teach=None)
    rc, out = run(tmp_path, {"12-practice-exam-1.md": exam})
    assert rc == 0 and "1 exam item" in out, out


def test_exam_item_must_carry_outline(tmp_path):
    exam = "# Universal Practice Exam 3\n\n" + item(7, outline=None, teach=None)
    rc, out = run(tmp_path, {"14-practice-exam-3.md": exam})
    assert rc == 1 and "Q7" in out and "OUTLINE" in out, out


def test_unknown_outline_code_fails(tmp_path):
    text = HEAD.replace("(II.2)", "(II.7)")
    rc, out = run(tmp_path, {CH9: text + item(1, outline="II.7")})
    assert rc == 1 and "II.7" in out, out


def test_outline_code_in_the_wrong_section_fails(tmp_path):
    head = HEAD.replace("(II.2)", "(III.2)")
    rc, out = run(tmp_path, {CH9: head + item(1, tag="t2", outline="III.2")})
    assert rc == 1 and "domain" in out.lower(), out


def test_duplicate_anchor_across_files_fails(tmp_path):
    rc, out = run(tmp_path, {CH9: HEAD + item(1),
                             "10-type-ii-recovery-safety.md": HEAD.replace("Chapter 9", "Chapter 10") + item(1)})
    assert rc == 1 and "duplicate" in out.lower(), out


def test_front_and_back_matter_ignored(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Title\n", "01-exam-decoded.md": "# Chapter 1\n",
                             "99-back-matter.md": "# Glossary\n"})
    assert rc == 0 and "0 chapter item" in out, out


# Each book code -> the EPA Test Topics heading(s) it groups (PLAN.md section 3).
EPA_HEADINGS = {
    "core": {"C.1": ["Environmental Impacts"], "C.2": ["Clean Air Act and Montreal Protocol"],
             "C.3": ["Section 608 Regulations"], "C.4": ["Substitute Refrigerants and oils"],
             "C.5": ["Refrigeration", "Leak Detection"],
             "C.6": ["Three R Definitions", "Recovery Techniques", "Dehydration Evacuation"],
             "C.7": ["Safety", "Shipping"]},
    "t1": {"I.1": ["Recovery Requirements"], "I.2": ["Recovery Requirements"],
           "I.3": ["Recovery Techniques"], "I.4": ["Safety"]},
    "t2": {"II.1": ["Leak Detection"], "II.2": ["Leak repair requirements"], "II.3": ["Recovery Techniques"],
           "II.4": ["Recovery Requirements"], "II.5": ["Refrigeration"], "II.6": ["Safety"]},
    "t3": {"III.1": ["Leak Detection"], "III.2": ["Leak repair requirements"], "III.3": ["Recovery Techniques"],
           "III.4": ["Recharging Techniques"], "III.5": ["Recovery Requirements"], "III.6": ["Refrigeration"],
           "III.7": ["Safety"]},
}
SECTION_MARKERS = {"core": "Core", "t1": "Type 1 (Small Appliances)", "t2": "Type 2 (High-Pressure)",
                   "t3": "Type 3 (Low-pressure)"}


def _section_blocks(text: str) -> dict[str, list[str]]:
    """Lines of the cached Test Topics page, split at the four section headings.
    Each heading also appears once in the page's "On this page" list, so the
    LAST occurrence of each is the section heading."""
    lines = [ln.strip() for ln in text.splitlines()]
    starts = {k: max(i for i, ln in enumerate(lines) if ln == m) for k, m in SECTION_MARKERS.items()}
    order = sorted(starts, key=starts.get)
    return {k: lines[starts[k]:(starts[order[n + 1]] if n + 1 < len(order) else len(lines))]
            for n, k in enumerate(order)}


def test_every_code_maps_to_an_epa_heading_in_its_section():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    blocks = _section_blocks(TOPICS_TXT.read_text(encoding="utf-8"))
    mapped = {c for sec in EPA_HEADINGS.values() for c in sec}
    assert mapped == set(oc.OUTLINE_CODES)
    for sec, codes in EPA_HEADINGS.items():
        for code, heads in codes.items():
            assert oc.code_domain(code) == sec
            for h in heads:
                assert h in blocks[sec], f"{code}: EPA heading {h!r} not in the cached {sec} topics"


def test_known_codes():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert len(oc.OUTLINE_CODES) == 24
    counts = {p: sum(1 for c in oc.OUTLINE_CODES if c.split(".")[0] == p) for p in ("C", "I", "II", "III")}
    assert counts == {"C": 7, "I": 4, "II": 6, "III": 7}


def test_code_domain_mapping():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert [oc.code_domain(c) for c in ("C.1", "I.4", "II.2", "III.7")] == ["core", "t1", "t2", "t3"]
