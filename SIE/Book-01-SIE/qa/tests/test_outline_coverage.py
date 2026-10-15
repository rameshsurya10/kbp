"""Tests for qa/outline_coverage.py (SIE plan Task 2 Step 1; written before the tool).

Rule (plan "Accuracy", spec §6.6): every chapter item (02-17) carries
`<!-- TAG: sN | OUTLINE: x.y.z | TEACH: anchor -->`; the anchor exists IN THE
SAME FILE on a heading of the form `## Title (x.y.z) {#anchor}`, and that
heading carries the item's outline code. Exam items (18-, 19-) are exempt from
TEACH but must carry OUTLINE. Every OUTLINE code must be a real outline code
and must sit in the item's section (s2 -> 2.x).
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "outline_coverage.py"
OUTLINE_TXT = TOOL.parents[1] / "SIE_Content_Outline_2025-10.txt"


def item(q, tag="s2", outline="2.1.3", teach="ch08-breakeven"):
    parts = [f"TAG: {tag}"]
    if outline is not None:
        parts.append(f"OUTLINE: {outline}")
    if teach is not None:
        parts.append(f"TEACH: {teach}")
    return (f"**Q{q}.** Stem {q}?\n\nA. a\nB. b\nC. c\nD. d\n\n### Answer key\n**Q{q}: A** — rationale.\n\n"
            f"<!-- {' | '.join(parts)} -->\n\n")


HEAD = "# Chapter 8: Options\n\n## Breakeven, maximum gain and maximum loss (2.1.3) {#ch08-breakeven}\n\nTeaching.\n\n"


def run(tmp_path, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_anchor_present_with_matching_code_passes(tmp_path):
    rc, out = run(tmp_path, {"08-options.md": HEAD + item(1) + item(2)})
    assert rc == 0, out
    assert "2 chapter item" in out


def test_missing_anchor_fails(tmp_path):
    rc, out = run(tmp_path, {"08-options.md": HEAD + item(1, teach="ch08-nowhere")})
    assert rc == 1 and "Q1" in out and "ch08-nowhere" in out, out


def test_anchor_with_wrong_outline_code_fails(tmp_path):
    text = HEAD.replace("(2.1.3)", "(2.1.4)")
    rc, out = run(tmp_path, {"08-options.md": text + item(1)})
    assert rc == 1 and "Q1" in out and "2.1.4" in out, out


def test_anchor_heading_without_any_code_fails(tmp_path):
    text = HEAD.replace(" (2.1.3)", "")
    rc, out = run(tmp_path, {"08-options.md": text + item(1)})
    assert rc == 1 and "Q1" in out, out


def test_anchor_in_a_different_chapter_fails(tmp_path):
    other = "# Chapter 9\n\n## Share classes (2.1.4) {#ch09-classes}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"08-options.md": HEAD + item(1, outline="2.1.4", teach="ch09-classes"),
                             "09-packaged-products.md": other + item(1, outline="2.1.4", teach="ch09-classes")})
    assert rc == 1 and "08-options.md Q1" in out and "09-packaged-products.md" in out, out


def test_chapter_item_missing_teach_fails(tmp_path):
    rc, out = run(tmp_path, {"08-options.md": HEAD + item(1, teach=None)})
    assert rc == 1 and "TEACH" in out, out


def test_chapter_item_missing_outline_fails(tmp_path):
    rc, out = run(tmp_path, {"08-options.md": HEAD + item(1, outline=None)})
    assert rc == 1 and "OUTLINE" in out, out


def test_untagged_chapter_item_fails(tmp_path):
    text = HEAD + item(1).replace("<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->", "")
    rc, out = run(tmp_path, {"08-options.md": text})
    assert rc == 1 and "Q1" in out, out


def test_heading_with_two_codes_covers_both(tmp_path):
    head = "# Chapter 3\n\n## Offerings and the primary market (1.2.1, 1.4) {#ch03-offerings}\n\nTeaching.\n\n"
    rc, out = run(tmp_path, {"03-market-structure-offerings.md":
                             head + item(1, "s1", "1.2.1", "ch03-offerings") + item(2, "s1", "1.4", "ch03-offerings")})
    assert rc == 0, out


def test_exam_item_exempt_from_teach(tmp_path):
    exam = "# Practice Exam 1\n\n## Practice Exam 1 (75 questions, 105 minutes)\n\n" + item(1, teach=None)
    rc, out = run(tmp_path, {"18-practice-exam-1.md": exam})
    assert rc == 0 and "1 exam item" in out, out


def test_exam_item_must_carry_outline(tmp_path):
    exam = "# Practice Exam 2\n\n" + item(7, outline=None, teach=None)
    rc, out = run(tmp_path, {"19-practice-exam-2.md": exam})
    assert rc == 1 and "Q7" in out and "OUTLINE" in out, out


def test_unknown_outline_code_fails(tmp_path):
    text = HEAD.replace("(2.1.3)", "(2.1.33)")
    rc, out = run(tmp_path, {"08-options.md": text + item(1, outline="2.1.33")})
    assert rc == 1 and "2.1.33" in out, out


def test_outline_code_in_the_wrong_section_fails(tmp_path):
    head = HEAD.replace("(2.1.3)", "(3.1.2)")
    rc, out = run(tmp_path, {"08-options.md": head + item(1, tag="s2", outline="3.1.2")})
    assert rc == 1 and "section" in out.lower(), out


def test_duplicate_anchor_across_files_fails(tmp_path):
    rc, out = run(tmp_path, {"08-options.md": HEAD + item(1),
                             "09-packaged-products.md": HEAD.replace("Chapter 8", "Chapter 9") + item(1)})
    assert rc == 1 and "duplicate" in out.lower(), out


def test_front_and_back_matter_ignored(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Title\n", "01-sie-decoded.md": "# Chapter 1\n",
                             "99-back-matter.md": "# Glossary\n"})
    assert rc == 0 and "0 chapter item" in out, out


def test_known_codes_match_the_saved_outline():
    sys.path.insert(0, str(TOOL.parent))
    import outline_coverage as oc
    text = OUTLINE_TXT.read_text(encoding="utf-8")
    for code in oc.OUTLINE_CODES:
        assert f"\n{code} " in text or f"\n{code}\t" in text, code
    assert {"1.4", "2.1.9", "3.2.5", "4.2.2"} <= set(oc.OUTLINE_CODES)
