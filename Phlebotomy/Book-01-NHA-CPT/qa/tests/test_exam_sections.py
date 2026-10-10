"""Tests for qa/exam_sections.py, single-section 100-item exams (Task 1).

Each exam file (09-, 10-) has exactly ONE timed section heading,
"## Practice Exam N (100 questions, 100 minutes)", so the sequence gates
(max run <= 2, 0 repeated 4-letter windows) apply to the whole 100-key
sequence. 97 windows < 256 patterns, so no pigeonhole exemption is needed.
"""
import re
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "exam_sections.py"


def good_keys(n=100):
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


def exam(keys, heading="## Practice Exam 1 (100 questions, 100 minutes)", h1="# Practice Exam 1"):
    out = [h1, "", heading, ""]
    for i, k in enumerate(keys, 1):
        out += [f"**Q{i}.** Stem {i}?", "", f"A. a{i}", f"B. b{i}", f"C. c{i}", f"D. d{i}", "",
                "### Answer key", f"**Q{i}: {k}** — rationale.", "", "<!-- TAG: d1 -->", ""]
    return "\n".join(out)


def run(tmp_path, text, name="09-practice-exam-1.md"):
    p = tmp_path / name
    p.write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_good_100_item_exam_passes(tmp_path):
    rc, out = run(tmp_path, exam(good_keys()))
    assert rc == 0, out
    assert "100/100" in out


def test_run_of_three_fails(tmp_path):
    k = good_keys()
    k[50:53] = ["D", "D", "D"]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1 and re.search(r"max run [3-9]", out), out


def test_repeated_window_fails(tmp_path):
    k = good_keys()
    k[60:64] = k[10:14]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1, out


def test_item_count_must_match_heading(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(99)))
    assert rc == 1 and "99/100" in out, out


def test_heading_must_say_100(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(50), heading="## Practice Exam 1 (50 questions, 50 minutes)"))
    assert rc == 1, out


def test_exactly_one_section_heading(tmp_path):
    text = exam(good_keys()).replace("**Q51.**", "## Part B (50 questions, 50 minutes)\n\n**Q51.**")
    rc, out = run(tmp_path, text)
    assert rc == 1 and "one section heading" in out, out


def test_h1_must_name_the_practice_exam(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), h1="# Chapter 9"))
    assert rc == 1 and "Practice Exam" in out, out


def test_exam_number_must_match_file(tmp_path):
    text = exam(good_keys(), heading="## Practice Exam 1 (100 questions, 100 minutes)", h1="# Practice Exam 1")
    rc, out = run(tmp_path, text, name="10-practice-exam-2.md")
    assert rc == 1, out
