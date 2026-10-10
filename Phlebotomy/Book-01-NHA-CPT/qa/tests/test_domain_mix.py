"""Tests for qa/domain_mix.py (written first, Task 2 Step 1).

Rules under test (plan Task 2, spec section 6):
  - each practice exam (09-, 10-) is tagged EXACTLY 26/20/28/12/14 (d1..d5);
  - every exam item carries one d1..d5 tag: a missing tag or a `core` tag fails;
  - chapter files 02-08 report their counts against the allocation table
    (02 = 30 core, 03 = 109 d1, 04 = 84 d2, 05 = 58 d3, 06 = 60 d3,
    07 = 50 d4, 08 = 59 d5) and fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's domain always fails;
  - --part checks one exam draft half at 13/10/14/6/7.
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "domain_mix.py"
EXAM_MIX = {"d1": 26, "d2": 20, "d3": 28, "d4": 12, "d5": 14}


def item(q, tag):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += f"<!-- TAG: {tag} -->\n\n"
    return out


def items(mix, start=1):
    out, q = [], start
    for tag, n in mix.items():
        for _ in range(n):
            out.append(item(q, tag))
            q += 1
    return "".join(out)


def exam_file(mix, n=1):
    return (f"# Practice Exam {n}\n\n## Practice Exam {n} (100 questions, 100 minutes)\n\n"
            + items(mix))


def run(*args):
    r = subprocess.run([sys.executable, str(TOOL), *map(str, args)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def mdir(tmp_path, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    return m


def test_exam_exact_mix_passes(tmp_path):
    rc, out = run(mdir(tmp_path, {"09-practice-exam-1.md": exam_file(EXAM_MIX)}))
    assert rc == 0, out
    assert "09-practice-exam-1.md" in out and "PASS" in out


def test_exam_off_by_one_fails(tmp_path):
    bad = dict(EXAM_MIX, d1=27, d2=19)
    rc, out = run(mdir(tmp_path, {"09-practice-exam-1.md": exam_file(bad)}))
    assert rc == 1, out
    assert "d1 27/26" in out and "d2 19/20" in out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d5=13)) + item(100, None)
    rc, out = run(mdir(tmp_path, {"10-practice-exam-2.md": text}))
    assert rc == 1 and "Q100" in out and "missing" in out.lower(), out


def test_exam_core_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d5=13)) + item(100, "core")
    rc, out = run(mdir(tmp_path, {"09-practice-exam-1.md": text}))
    assert rc == 1 and "Q100" in out and "core" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d5 -->", "<!-- TAG: d5 -->\n<!-- TAG: d4 -->", 1)
    rc, out = run(mdir(tmp_path, {"09-practice-exam-1.md": text}))
    assert rc == 1, out


def test_both_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"09-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "10-practice-exam-2.md": exam_file(dict(EXAM_MIX, d3=27, d4=13), 2)}))
    assert rc == 1 and "10-practice-exam-2.md" in out and "d3 27/28" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-core-knowledge.md": "# Chapter 2\n\n" + items({"core": 3}),
                        "03-safety-compliance.md": "# Chapter 3\n\n" + items({"d1": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "02-core-knowledge.md" in out and "core 3/30" in out
    assert "03-safety-compliance.md" in out and "d1 5/109" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-core-knowledge.md": "# Chapter 2\n\n" + items({"core": 3})})
    rc, out = run(m, "--strict")
    assert rc == 1, out


def test_full_allocation_passes_strict(tmp_path):
    alloc = {"02-core-knowledge.md": {"core": 30}, "03-safety-compliance.md": {"d1": 109},
             "04-patient-preparation.md": {"d2": 84}, "05-equipment-tubes-order.md": {"d3": 58},
             "06-draw-capillary-complications.md": {"d3": 60}, "07-special-collections-poct.md": {"d4": 50},
             "08-processing.md": {"d5": 59}}
    files = {name: "# Chapter\n\n" + items(mix) for name, mix in alloc.items()}
    files["09-practice-exam-1.md"] = exam_file(EXAM_MIX, 1)
    files["10-practice-exam-2.md"] = exam_file(EXAM_MIX, 2)
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 0, out
    assert "650" in out


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    files = {"09-practice-exam-1.md": exam_file(EXAM_MIX, 1)}
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 1, out


def test_chapter_wrong_domain_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"03-safety-compliance.md": "# Chapter 3\n\n" + items({"d1": 4}) + item(5, "d2")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "d2" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"04-patient-preparation.md": "# Chapter 4\n\n" + items({"d2": 2}) + item(3, None)})
    rc, out = run(m)
    assert rc == 1 and "Q3" in out, out


def test_items_in_front_or_back_matter_fail(tmp_path):
    m = mdir(tmp_path, {"01-exam-decoded.md": "# Chapter 1\n\n" + item(1, "d1")})
    rc, out = run(m)
    assert rc == 1 and "01-exam-decoded.md" in out, out


def test_part_mode_checks_half_exam(tmp_path):
    half = {"d1": 13, "d2": 10, "d3": 14, "d4": 6, "d5": 7}
    p = tmp_path / "exam1-a.md"
    p.write_text(items(half))
    rc, out = run("--part", p)
    assert rc == 0, out
    p.write_text(items(dict(half, d1=14, d2=9)))
    rc, out = run("--part", p)
    assert rc == 1, out


def test_empty_manuscript_does_not_crash(tmp_path):
    rc, out = run(mdir(tmp_path, {"00-front-matter.md": "# Title\n"}))
    assert rc == 0 and "0 exam" in out.lower(), out
