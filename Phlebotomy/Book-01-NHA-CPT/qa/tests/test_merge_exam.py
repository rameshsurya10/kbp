"""Tests for tools/merge_exam.py (--exam 1|2): two drafted halves -> one exam file.

Part a is drafted as Q1-50, part b as Q51-100; the merge renumbers nothing,
writes one h1 "Practice Exam N" and one section heading
"## Practice Exam N (100 questions, 100 minutes)", and drops any headings or
drafting notes the drafts carry.
"""
import pathlib
import re
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[2] / "tools" / "merge_exam.py"


def part(first, last, heading=True):
    out = ["<!-- drafting-notes: part draft, Task 12 -->", ""]
    if heading:
        out += ["# Practice Exam draft", "", "## Part (50 questions)", ""]
    for i in range(first, last + 1):
        out += [f"**Q{i}.** Stem {i}?", "", "A. a", "B. b", "C. c", "D. d", "",
                "### Answer key", f"**Q{i}: A** — rationale.", "", "<!-- TAG: d1 -->", ""]
    return "\n".join(out)


def run(tmp_path, exam, a, b):
    d = tmp_path / "drafts"
    d.mkdir()
    (d / f"exam{exam}-a.md").write_text(a)
    (d / f"exam{exam}-b.md").write_text(b)
    out = tmp_path / "out.md"
    r = subprocess.run([sys.executable, str(TOOL), "--exam", str(exam), "--drafts", str(d), "--out", str(out)],
                       capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout, (out.read_text() if out.exists() else "")


def test_merge_exam_1(tmp_path):
    rc, out, text = run(tmp_path, 1, part(1, 50), part(51, 100))
    assert rc == 0, out
    assert len(re.findall(r"^# ", text, re.M)) == 1 and text.startswith("# Practice Exam 1\n")
    assert re.findall(r"^## .*$", text, re.M) == ["## Practice Exam 1 (100 questions, 100 minutes)"]
    stems = [int(n) for n in re.findall(r"^\*\*Q(\d+)\.\*\*", text, re.M)]
    assert stems == list(range(1, 101))
    assert "part draft, Task 12" not in text          # the drafts' own notes are stripped


def test_merge_exam_2_heading(tmp_path):
    rc, out, text = run(tmp_path, 2, part(1, 50, heading=False), part(51, 100, heading=False))
    assert rc == 0, out
    assert "## Practice Exam 2 (100 questions, 100 minutes)" in text


def test_part_b_must_continue_numbering(tmp_path):
    rc, out, _ = run(tmp_path, 1, part(1, 50), part(1, 50))
    assert rc == 1, out


def test_wrong_total_fails(tmp_path):
    rc, out, _ = run(tmp_path, 1, part(1, 50), part(51, 99))
    assert rc == 1, out
