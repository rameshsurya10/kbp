"""Tests for qa/outline_coverage.py (CCMA Book 1; ported 2026-10-28 from SIE).

Rule: every chapter item (02-16) carries
`<!-- TAG: dX | OUTLINE: code | TEACH: anchor -->`; the anchor exists IN THE
SAME FILE on a heading of the form `## Title (code) {#anchor}`, and that
heading carries the item's code. Exam items (17-, 18-) are exempt from TEACH
but must carry OUTLINE. Every OUTLINE code must be a real NHA CCMA test-plan
code and must sit in the item's domain (d3a -> 3A1..3A7).
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "outline_coverage.py"
OUTLINE_TXT = TOOL.parents[1] / "CCMA_Test_Plan_2026-10-28.txt"


def item(q, tag="d3a", outline="3A4", teach="ch05-blood-pressure"):
    parts = [f"TAG: {tag}"]
    if outline is not None:
        parts.append(f"OUTLINE: {outline}")
    if teach is not None:
        parts.append(f"TEACH: {teach}")
    return (f"**Q{q}.** Stem {q}?\n\nA. a\nB. b\nC. c\nD. d\n\n### Answer key\n**Q{q}: A** — rationale.\n\n"
            f"<!-- {' | '.join(parts)} -->\n\n")


HEAD = "# Chapter 5: Intake and Vital Signs\n\n## Blood pressure (3A4) {#ch05-blood-pressure}\n\nTeaching.\n\n"


def run(tmp_path, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_anchor_present_with_matching_code_passes(tmp_path):
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": HEAD + item(1) + item(2)})
    assert rc == 0, out
    assert "2 chapter item" in out


def test_missing_anchor_fails(tmp_path):
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": HEAD + item(1, teach="ch08-nowhere")})
    assert rc == 1 and "Q1" in out and "ch08-nowhere" in out, out


def test_anchor_with_wrong_outline_code_fails(tmp_path):
    text = HEAD.replace("(3A4)", "(3A5)")
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": text + item(1)})
    assert rc == 1 and "Q1" in out and "3A5" in out, out


def test_anchor_heading_without_any_code_fails(tmp_path):
    text = HEAD.replace(" (3A4)", "")
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": text + item(1)})
    assert rc == 1 and "Q1" in out, out


def test_anchor_in_a_different_chapter_fails(tmp_path):
    other = "# Chapter 6\n\n## Sterile field (3B2) {#ch06-sterile-field}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": HEAD + item(1, outline="3A4", teach="ch06-sterile-field"),
                             "06-exam-room-procedures.md": other + item(1, "d3b", "3B2", "ch06-sterile-field")})
    assert rc == 1 and "05-intake-vital-signs.md Q1" in out and "06-exam-room-procedures.md" in out, out


def test_chapter_item_missing_teach_fails(tmp_path):
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": HEAD + item(1, teach=None)})
    assert rc == 1 and "TEACH" in out, out


def test_chapter_item_missing_outline_fails(tmp_path):
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": HEAD + item(1, outline=None)})
    assert rc == 1 and "OUTLINE" in out, out


def test_untagged_chapter_item_fails(tmp_path):
    text = HEAD + item(1).replace("<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->", "")
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": text})
    assert rc == 1 and "Q1" in out, out


def test_heading_with_two_codes_covers_both(tmp_path):
    head = "# Chapter 3\n\n## Drug references and dosage math (1C, 1D) {#ch03-dosage}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"03-pharmacology-nutrition-psychology.md":
                             head + item(1, "d1", "1C", "ch03-dosage") + item(2, "d1", "1D", "ch03-dosage")})
    assert rc == 0, out


def test_exam_item_exempt_from_teach(tmp_path):
    exam = "# Practice Exam 1\n\n## Practice Exam 1 (150 questions, 150 minutes)\n\n" + item(1, teach=None)
    rc, out = run(tmp_path, {"17-practice-exam-1.md": exam})
    assert rc == 0 and "1 exam item" in out, out


def test_exam_item_must_carry_outline(tmp_path):
    exam = "# Practice Exam 2\n\n" + item(7, outline=None, teach=None)
    rc, out = run(tmp_path, {"18-practice-exam-2.md": exam})
    assert rc == 1 and "Q7" in out and "OUTLINE" in out, out


def test_unknown_outline_code_fails(tmp_path):
    text = HEAD.replace("(3A4)", "(3A8)")
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": text + item(1, outline="3A8")})
    assert rc == 1 and "3A8" in out, out


def test_outline_code_in_the_wrong_section_fails(tmp_path):
    head = HEAD.replace("(3A4)", "(3B5)")
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": head + item(1, tag="d3a", outline="3B5")})
    assert rc == 1 and "domain" in out.lower(), out


def test_duplicate_anchor_across_files_fails(tmp_path):
    rc, out = run(tmp_path, {"05-intake-vital-signs.md": HEAD + item(1),
                             "06-exam-room-procedures.md": HEAD.replace("Chapter 5", "Chapter 6") + item(1)})
    assert rc == 1 and "duplicate" in out.lower(), out


def test_front_and_back_matter_ignored(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Title\n", "01-exam-decoded.md": "# Chapter 1\n",
                             "99-back-matter.md": "# Glossary\n"})
    assert rc == 0 and "0 chapter item" in out, out


def test_known_codes_match_the_saved_outline():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    import re
    text = OUTLINE_TXT.read_text(encoding="utf-8")
    in_plan = set(re.findall(r"\b([2-7][A-Z]\d{0,2})\.\s", text))          # task codes 2A..7G
    assert in_plan == {c for c in oc.OUTLINE_CODES if not c.startswith("1")}
    for letter in "ABCDE":                                                    # Domain 1 knowledge areas
        assert re.search(rf"^\s+{letter}\. ", text, re.M), letter
    assert len(oc.OUTLINE_CODES) == 127 and {"1E", "3B21", "3E15", "5V", "6M", "7G"} <= set(oc.OUTLINE_CODES)


def test_code_domain_mapping():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    assert [oc.code_domain(c) for c in ("1C", "2B", "3A4", "3F7", "4J", "7G")] == ["d1", "d2", "d3a", "d3f", "d4", "d7"]
