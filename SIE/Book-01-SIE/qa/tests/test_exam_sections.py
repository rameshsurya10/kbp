"""Tests for qa/exam_sections.py, single-section 75-item exams (SIE Task 1).

Each exam file (18-, 19-) has exactly ONE timed section heading,
"## Practice Exam N (75 questions, 105 minutes)", so the sequence gates
(max run <= 2, 0 repeated 4-letter windows) apply to the whole 75-key
sequence. 72 windows < 256 patterns, so no pigeonhole exemption is needed.
"""
import re
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "exam_sections.py"


def good_keys(n=75):
    """A max-run-1 sequence with no repeated 4-window (depth-first search)."""
    seq = list("ABCA")
    seen = {tuple(seq)}

    def extend():
        if len(seq) >= n:
            return True
        for c in "ABCD":
            w = tuple(seq[-3:] + [c])
            if c != seq[-1] and w not in seen:
                seen.add(w)
                seq.append(c)
                if extend():
                    return True
                seq.pop()
                seen.discard(w)
        return False

    assert extend(), "fixture generator found no sequence"
    return seq[:n]


def exam(keys, heading="## Practice Exam 1 (75 questions, 105 minutes)", h1="# Practice Exam 1"):
    out = [h1, "", heading, ""]
    for i, k in enumerate(keys, 1):
        out += [f"**Q{i}.** Stem {i}?", "", f"A. a{i}", f"B. b{i}", f"C. c{i}", f"D. d{i}", "",
                "### Answer key", f"**Q{i}: {k}** — rationale.", "", "<!-- TAG: s2 | OUTLINE: 2.1.3 -->", ""]
    return "\n".join(out)


def run(tmp_path, text, name="18-practice-exam-1.md"):
    p = tmp_path / name
    p.write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_good_75_item_exam_passes(tmp_path):
    rc, out = run(tmp_path, exam(good_keys()))
    assert rc == 0, out
    assert "75/75" in out


def test_run_of_three_fails(tmp_path):
    k = good_keys()
    k[40:43] = ["D", "D", "D"]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1 and re.search(r"max run [3-9]", out), out


def test_repeated_window_fails(tmp_path):
    k = good_keys()
    k[60:64] = k[10:14]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1, out


def test_item_count_must_match_heading(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(74)))
    assert rc == 1 and "74/75" in out, out


def test_heading_must_say_75(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(50), heading="## Practice Exam 1 (50 questions, 70 minutes)"))
    assert rc == 1, out


def test_heading_must_say_105_minutes(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), heading="## Practice Exam 1 (75 questions, 100 minutes)"))
    assert rc == 1 and "105" in out, out


def test_exactly_one_section_heading(tmp_path):
    text = exam(good_keys()).replace("**Q39.**", "## Part B (37 questions, 52 minutes)\n\n**Q39.**")
    rc, out = run(tmp_path, text)
    assert rc == 1 and "one section heading" in out, out


def test_h1_must_name_the_practice_exam(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), h1="# Chapter 18"))
    assert rc == 1 and "Practice Exam" in out, out


def test_exam_number_must_match_file(tmp_path):
    text = exam(good_keys(), heading="## Practice Exam 1 (75 questions, 105 minutes)", h1="# Practice Exam 1")
    rc, out = run(tmp_path, text, name="19-practice-exam-2.md")
    assert rc == 1, out
