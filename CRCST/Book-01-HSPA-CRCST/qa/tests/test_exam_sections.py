"""Tests for qa/exam_sections.py, single-section 150-item exams (CRCST Book 1;
ported 2026-11-03 from CCMA).

Each exam file (15-, 16-) has exactly ONE timed section heading,
"## Practice Exam N (150 questions, 180 minutes)", so the sequence gates
(max run <= 2, 0 repeated 4-letter windows) apply to the whole 150-key
sequence. 147 windows < 256 patterns, so no pigeonhole exemption is needed
(but a max-run-1 sequence has only 4 x 3^3 = 108 distinct windows, so the
fixture allows runs of 2).
"""
import re
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "exam_sections.py"


def good_keys(n=150):
    """A max-run-2 sequence with no repeated 4-window (depth-first search)."""
    seq = list("ABCA")
    seen = {tuple(seq)}

    def extend():
        if len(seq) >= n:
            return True
        for c in "ABCD":
            w = tuple(seq[-3:] + [c])
            if not (c == seq[-1] == seq[-2]) and w not in seen:
                seen.add(w)
                seq.append(c)
                if extend():
                    return True
                seq.pop()
                seen.discard(w)
        return False

    assert extend(), "fixture generator found no sequence"
    return seq[:n]


def exam(keys, heading="## Practice Exam 1 (150 questions, 180 minutes)", h1="# Practice Exam 1"):
    out = [h1, "", heading, ""]
    for i, k in enumerate(keys, 1):
        out += [f"**Q{i}.** Stem {i}?", "", f"A. a{i}", f"B. b{i}", f"C. c{i}", f"D. d{i}", "",
                "### Answer key", f"**Q{i}: {k}** — rationale.", "", "<!-- TAG: s4 | OUTLINE: 4.III.A -->", ""]
    return "\n".join(out)


def run(tmp_path, text, name="15-practice-exam-1.md"):
    p = tmp_path / name
    p.write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_good_150_item_exam_passes(tmp_path):
    rc, out = run(tmp_path, exam(good_keys()))
    assert rc == 0, out
    assert "150/150" in out


def test_run_of_three_fails(tmp_path):
    k = good_keys()
    k[100:103] = ["D", "D", "D"]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1 and re.search(r"max run [3-9]", out), out


def test_repeated_window_fails(tmp_path):
    k = good_keys()
    k[120:124] = k[10:14]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1, out


def test_item_count_must_match_heading(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(149)))
    assert rc == 1 and "149/150" in out, out


def test_heading_must_say_150(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(75), heading="## Practice Exam 1 (75 questions, 180 minutes)"))
    assert rc == 1, out


def test_heading_must_say_180_minutes(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), heading="## Practice Exam 1 (150 questions, 150 minutes)"))
    assert rc == 1 and "150" in out and "180" in out, out


def test_exactly_one_section_heading(tmp_path):
    text = exam(good_keys()).replace("**Q76.**", "## Part B (75 questions, 75 minutes)\n\n**Q76.**")
    rc, out = run(tmp_path, text)
    assert rc == 1 and "one section heading" in out, out


def test_h1_must_name_the_practice_exam(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), h1="# Chapter 15"))
    assert rc == 1 and "Practice Exam" in out, out


def test_exam_number_must_match_file(tmp_path):
    text = exam(good_keys(), heading="## Practice Exam 1 (150 questions, 180 minutes)", h1="# Practice Exam 1")
    rc, out = run(tmp_path, text, name="16-practice-exam-2.md")
    assert rc == 1, out


def test_zero_item_stub_is_pending(tmp_path):
    rc, out = run(tmp_path, "# Practice Exam 1\n\n<!-- drafting-notes: stub -->\n")
    assert rc == 0 and "PENDING" in out, out


def test_zero_item_stub_fails_with_strict(tmp_path):
    p = tmp_path / "15-practice-exam-1.md"
    p.write_text("# Practice Exam 1\n")
    r = subprocess.run([sys.executable, str(TOOL), "--strict", str(p)], capture_output=True, text=True)
    assert r.returncode == 1, r.stdout
