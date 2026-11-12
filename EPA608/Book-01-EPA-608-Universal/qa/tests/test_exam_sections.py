"""Tests for qa/exam_sections.py, 100-item Universal practice exams (EPA608 Book 1;
ported 2026-11-12 from CRCST).

Each exam file (12-, 13-, 14-) has exactly ONE "## Universal Practice Exam N
(100 questions)" heading (no minutes: EPA states no time limit) and the four
h3 section dividers in order, each directly before Q1 / Q26 / Q51 / Q76. The
sequence gates (max run <= 2, 0 repeated 4-letter windows) apply to the whole
100-key sequence (97 windows < 256 patterns, so no pigeonhole exemption; a
max-run-1 sequence has only 108 distinct windows, so the fixture allows runs of 2).
"""
import re
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "exam_sections.py"
DIVIDERS = {1: "### Section 1: Core (Questions 1-25)", 26: "### Section 2: Type I (Questions 26-50)",
            51: "### Section 3: Type II (Questions 51-75)", 76: "### Section 4: Type III (Questions 76-100)"}
TAGS = {1: "core | OUTLINE: C.1", 26: "t1 | OUTLINE: I.1", 51: "t2 | OUTLINE: II.2", 76: "t3 | OUTLINE: III.1"}


def good_keys(n=100):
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


def exam(keys, heading="## Universal Practice Exam 1 (100 questions)", h1="# Universal Practice Exam 1",
         dividers=True):
    out = [h1, "", heading, ""]
    tag = TAGS[1]
    for i, k in enumerate(keys, 1):
        if i in DIVIDERS:
            tag = TAGS[i]
            if dividers:
                out += [DIVIDERS[i], ""]
        out += [f"**Q{i}.** Stem {i}?", "", f"A. a{i}", f"B. b{i}", f"C. c{i}", f"D. d{i}", "",
                "### Answer key", f"**Q{i}: {k}** — rationale.", "", f"<!-- TAG: {tag} -->", ""]
    return "\n".join(out)


def run(tmp_path, text, name="12-practice-exam-1.md"):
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
    k[60:63] = ["D", "D", "D"]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1 and re.search(r"max run [3-9]", out), out


def test_repeated_window_fails(tmp_path):
    k = good_keys()
    k[80:84] = k[10:14]
    rc, out = run(tmp_path, exam(k))
    assert rc == 1, out


def test_item_count_must_match_heading(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(99)))
    assert rc == 1 and "99/100" in out, out


def test_heading_must_say_100(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(50), heading="## Universal Practice Exam 1 (50 questions)"))
    assert rc == 1, out


def test_heading_with_minutes_is_rejected(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), heading="## Universal Practice Exam 1 (100 questions, 120 minutes)"))
    assert rc == 1 and "no minutes" in out, out


def test_exactly_one_exam_heading(tmp_path):
    text = exam(good_keys()).replace("**Q51.**", "## Part B (50 questions)\n\n**Q51.**")
    rc, out = run(tmp_path, text)
    assert rc == 1 and "one section heading" in out, out


def test_section_dividers_required(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), dividers=False))
    assert rc == 1 and "section dividers" in out, out


def test_divider_must_sit_before_its_first_question(tmp_path):
    text = exam(good_keys()).replace("### Section 3: Type II (Questions 51-75)\n\n**Q51.**",
                                     "**Q51.**", 1).replace("**Q52.**", "### Section 3: Type II (Questions 51-75)\n\n**Q52.**", 1)
    rc, out = run(tmp_path, text)
    assert rc == 1 and "Q51" in out, out


def test_h1_must_name_the_practice_exam(tmp_path):
    rc, out = run(tmp_path, exam(good_keys(), h1="# Chapter 12"))
    assert rc == 1 and "Practice Exam" in out, out


def test_exam_number_must_match_file(tmp_path):
    rc, out = run(tmp_path, exam(good_keys()), name="13-practice-exam-2.md")
    assert rc == 1, out


def test_third_exam_file_is_known(tmp_path):
    text = exam(good_keys(), heading="## Universal Practice Exam 3 (100 questions)", h1="# Universal Practice Exam 3")
    rc, out = run(tmp_path, text, name="14-practice-exam-3.md")
    assert rc == 0, out


def test_zero_item_stub_is_pending(tmp_path):
    rc, out = run(tmp_path, "# Universal Practice Exam 1\n\n<!-- drafting-notes: stub -->\n")
    assert rc == 0 and "PENDING" in out, out


def test_zero_item_stub_fails_with_strict(tmp_path):
    p = tmp_path / "12-practice-exam-1.md"
    p.write_text("# Universal Practice Exam 1\n")
    r = subprocess.run([sys.executable, str(TOOL), "--strict", str(p)], capture_output=True, text=True)
    assert r.returncode == 1, r.stdout
