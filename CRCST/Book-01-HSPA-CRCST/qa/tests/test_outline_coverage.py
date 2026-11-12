"""Tests for qa/outline_coverage.py (CRCST Book 1; ported 2026-11-03 from CCMA).

Rule: every chapter item (02-14) carries
`<!-- TAG: sN | OUTLINE: code | TEACH: anchor -->`; the anchor exists IN THE
SAME FILE on a heading of the form `## Title (code) {#anchor}`, and that
heading carries the item's code. Exam items (15-, 16-) are exempt from TEACH
but must carry OUTLINE. Every OUTLINE code must be a real CRCST content-outline
code (section.roman.letter) and must sit in the item's section (s4 -> 4.*).
"""
import pathlib
import re
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "outline_coverage.py"
OUTLINE_TXT = TOOL.parents[1] / "tools" / "refcache" / "_hspa_pdfs" / "hspa_crcst_content_outline_2023.txt"


def item(q, tag="s4", outline="4.III.A", teach="ch11-bowie-dick"):
    parts = [f"TAG: {tag}"]
    if outline is not None:
        parts.append(f"OUTLINE: {outline}")
    if teach is not None:
        parts.append(f"TEACH: {teach}")
    return (f"**Q{q}.** Stem {q}?\n\nA. a\nB. b\nC. c\nD. d\n\n### Answer key\n**Q{q}: A** — rationale.\n\n"
            f"<!-- {' | '.join(parts)} -->\n\n")


HEAD = "# Chapter 11: Monitoring\n\n## The Bowie-Dick test (4.III.A) {#ch11-bowie-dick}\n\nTeaching.\n\n"
CH11 = "11-monitoring-release-recalls.md"


def run(tmp_path, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_anchor_present_with_matching_code_passes(tmp_path):
    rc, out = run(tmp_path, {CH11: HEAD + item(1) + item(2)})
    assert rc == 0, out
    assert "2 chapter item" in out


def test_missing_anchor_fails(tmp_path):
    rc, out = run(tmp_path, {CH11: HEAD + item(1, teach="ch08-nowhere")})
    assert rc == 1 and "Q1" in out and "ch08-nowhere" in out, out


def test_anchor_with_wrong_outline_code_fails(tmp_path):
    text = HEAD.replace("(4.III.A)", "(4.III.B)")
    rc, out = run(tmp_path, {CH11: text + item(1)})
    assert rc == 1 and "Q1" in out and "4.III.B" in out, out


def test_anchor_heading_without_any_code_fails(tmp_path):
    text = HEAD.replace(" (4.III.A)", "")
    rc, out = run(tmp_path, {CH11: text + item(1)})
    assert rc == 1 and "Q1" in out, out


def test_anchor_in_a_different_chapter_fails(tmp_path):
    other = "# Chapter 9\n\n## Gravity cycles (4.IV.E) {#ch09-gravity}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {CH11: HEAD + item(1, outline="4.III.A", teach="ch09-gravity"),
                             "09-steam-sterilization.md": other + item(1, "s4", "4.IV.E", "ch09-gravity")})
    assert rc == 1 and f"{CH11} Q1" in out and "09-steam-sterilization.md" in out, out


def test_chapter_item_missing_teach_fails(tmp_path):
    rc, out = run(tmp_path, {CH11: HEAD + item(1, teach=None)})
    assert rc == 1 and "TEACH" in out, out


def test_chapter_item_missing_outline_fails(tmp_path):
    rc, out = run(tmp_path, {CH11: HEAD + item(1, outline=None)})
    assert rc == 1 and "OUTLINE" in out, out


def test_untagged_chapter_item_fails(tmp_path):
    text = HEAD + item(1).replace("<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-bowie-dick -->", "")
    rc, out = run(tmp_path, {CH11: text})
    assert rc == 1 and "Q1" in out, out


def test_heading_with_two_codes_covers_both(tmp_path):
    head = "# Chapter 6\n\n## Spaulding and disinfectant classes (2.VI.B, 2.VI.C) {#ch06-spaulding}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"06-disinfection.md":
                             head + item(1, "s2", "2.VI.B", "ch06-spaulding") + item(2, "s2", "2.VI.C", "ch06-spaulding")})
    assert rc == 0, out


def test_exam_item_exempt_from_teach(tmp_path):
    exam = "# Practice Exam 1\n\n## Practice Exam 1 (150 questions, 180 minutes)\n\n" + item(1, teach=None)
    rc, out = run(tmp_path, {"15-practice-exam-1.md": exam})
    assert rc == 0 and "1 exam item" in out, out


def test_exam_item_must_carry_outline(tmp_path):
    exam = "# Practice Exam 2\n\n" + item(7, outline=None, teach=None)
    rc, out = run(tmp_path, {"16-practice-exam-2.md": exam})
    assert rc == 1 and "Q7" in out and "OUTLINE" in out, out


def test_unknown_outline_code_fails(tmp_path):
    text = HEAD.replace("(4.III.A)", "(4.III.C)")
    rc, out = run(tmp_path, {CH11: text + item(1, outline="4.III.C")})
    assert rc == 1 and "4.III.C" in out, out


def test_outline_code_in_the_wrong_section_fails(tmp_path):
    head = HEAD.replace("(4.III.A)", "(2.VI.B)")
    rc, out = run(tmp_path, {CH11: head + item(1, tag="s4", outline="2.VI.B")})
    assert rc == 1 and "domain" in out.lower(), out


def test_duplicate_anchor_across_files_fails(tmp_path):
    rc, out = run(tmp_path, {CH11: HEAD + item(1),
                             "10-low-temperature-sterilization.md": HEAD.replace("Chapter 11", "Chapter 10") + item(1)})
    assert rc == 1 and "duplicate" in out.lower(), out


def test_front_and_back_matter_ignored(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Title\n", "01-exam-decoded.md": "# Chapter 1\n",
                             "99-back-matter.md": "# Glossary\n"})
    assert rc == 0 and "0 chapter item" in out, out


def _outline_codes_from_text(text: str) -> set[str]:
    """Walk the cached S1 text: SECTION n headers, roman topic lines, lettered sub-topics."""
    codes, sec, roman = set(), None, None
    for line in text.splitlines():
        m = re.match(r"^SECTION (\d):", line.strip())
        if m:
            sec, roman = int(m.group(1)), None
            continue
        m = re.match(r"^\s?([IVX]+)\.\s+[A-Z]{2}", line)  # topic lines: column 0, CAPS
        if m and sec:
            roman = m.group(1)
            continue
        m = re.match(r"^\s+([A-I])\.\s", line)
        if m and sec and roman:
            codes.add(f"{sec}.{roman}.{m.group(1)}")
    return codes


def test_known_codes_match_the_saved_outline():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    text = OUTLINE_TXT.read_text(encoding="utf-8")
    assert _outline_codes_from_text(text) == set(oc.OUTLINE_CODES)
    assert len(oc.OUTLINE_CODES) == 143
    assert {"1.I.D", "2.V.I", "3.IV.G", "4.IX.C", "5.V.F", "6.V.D", "7.III.B"} <= set(oc.OUTLINE_CODES)


def test_code_domain_mapping():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert [oc.code_domain(c) for c in ("1.I.A", "2.VI.B", "4.III.A", "7.III.B")] == ["s1", "s2", "s4", "s7"]
