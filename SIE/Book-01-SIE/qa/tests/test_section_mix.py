"""Tests for qa/section_mix.py (renamed from the clone source's domain_mix.py;
written first, SIE plan Task 1 Step 4).

Rules under test (plan "Item allocation"):
  - each practice exam (18-, 19-) is tagged EXACTLY 12/33/23/7 (s1..s4);
  - every exam item carries one s1..s4 tag; a missing or unknown tag fails;
  - the extended comment `<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-x -->`
    is parsed (the section is the first field);
  - chapter files 02-17 report their counts against the allocation table and
    fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's section always fails;
  - --part checks one exam draft half: "-a" files (Q1-38) at 6/17/12/3,
    "-b" files (Q39-75) at 6/16/11/4.
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "section_mix.py"
EXAM_MIX = {"s1": 12, "s2": 33, "s3": 23, "s4": 7}
PART_A = {"s1": 6, "s2": 17, "s3": 12, "s4": 3}
PART_B = {"s1": 6, "s2": 16, "s3": 11, "s4": 4}
ALLOC = {
    "02-regulators-participants.md": ("s1", 40), "03-market-structure-offerings.md": ("s1", 32),
    "04-economic-factors.md": ("s1", 24), "05-equity.md": ("s2", 40), "06-debt-1.md": ("s2", 45),
    "07-municipal.md": ("s2", 30), "08-options.md": ("s2", 45), "09-packaged-products.md": ("s2", 45),
    "10-other-products.md": ("s2", 34), "11-investment-risks.md": ("s2", 25),
    "12-trading-settlement.md": ("s3", 50), "13-accounts.md": ("s3", 40),
    "14-aml-records-privacy.md": ("s3", 32), "15-communications-best-interest.md": ("s3", 24),
    "16-prohibited-activities.md": ("s3", 40), "17-registration-conduct.md": ("s4", 54),
}


def item(q, tag, extended=True):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += (f"<!-- TAG: {tag} | OUTLINE: 1.1 | TEACH: ch02-x -->\n\n" if extended
                else f"<!-- TAG: {tag} -->\n\n")
    return out


def items(mix, start=1):
    out, q = [], start
    for tag, n in mix.items():
        for _ in range(n):
            out.append(item(q, tag))
            q += 1
    return "".join(out)


def exam_file(mix, n=1):
    return (f"# Practice Exam {n}\n\n## Practice Exam {n} (75 questions, 105 minutes)\n\n"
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
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": exam_file(EXAM_MIX)}))
    assert rc == 0, out
    assert "18-practice-exam-1.md" in out and "PASS" in out


def test_exam_off_by_one_fails(tmp_path):
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": exam_file(dict(EXAM_MIX, s1=13, s2=32))}))
    assert rc == 1, out
    assert "s1 13/12" in out and "s2 32/33" in out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, s4=6)) + item(75, None)
    rc, out = run(mdir(tmp_path, {"19-practice-exam-2.md": text}))
    assert rc == 1 and "Q75" in out and "missing" in out.lower(), out


def test_exam_unknown_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, s4=6)) + item(75, "x9")
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": text}))
    assert rc == 1 and "Q75" in out and "x9" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: s4 |", "<!-- TAG: s3 -->\n<!-- TAG: s4 |", 1)
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": text}))
    assert rc == 1, out


def test_plain_and_extended_tags_both_parse(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: s1 | OUTLINE: 1.1 | TEACH: ch02-x -->", "<!-- TAG: s1 -->")
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": text}))
    assert rc == 0, out


def test_both_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "19-practice-exam-2.md": exam_file(dict(EXAM_MIX, s3=22, s4=8), 2)}))
    assert rc == 1 and "19-practice-exam-2.md" in out and "s3 22/23" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-regulators-participants.md": "# Chapter 2\n\n" + items({"s1": 3}),
                        "08-options.md": "# Chapter 8\n\n" + items({"s2": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "02-regulators-participants.md" in out and "s1 3/40" in out
    assert "08-options.md" in out and "s2 5/45" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-regulators-participants.md": "# Chapter 2\n\n" + items({"s1": 3})})
    rc, out = run(m, "--strict")
    assert rc == 1, out


def test_full_allocation_passes_strict(tmp_path):
    files = {name: "# Chapter\n\n" + items({tag: n}) for name, (tag, n) in ALLOC.items()}
    files["18-practice-exam-1.md"] = exam_file(EXAM_MIX, 1)
    files["19-practice-exam-2.md"] = exam_file(EXAM_MIX, 2)
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 0, out
    assert "600 chapter" in out and "750" in out
    assert "s1 96/96" in out and "s2 264/264" in out and "s3 186/186" in out and "s4 54/54" in out


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    rc, out = run(mdir(tmp_path, {"18-practice-exam-1.md": exam_file(EXAM_MIX, 1)}), "--strict")
    assert rc == 1, out


def test_chapter_wrong_section_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"13-accounts.md": "# Chapter 13\n\n" + items({"s3": 4}) + item(5, "s2")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "s2" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"17-registration-conduct.md": "# Chapter 17\n\n" + items({"s4": 2}) + item(3, None)})
    rc, out = run(m)
    assert rc == 1 and "Q3" in out, out


def test_items_in_front_or_back_matter_fail(tmp_path):
    m = mdir(tmp_path, {"01-sie-decoded.md": "# Chapter 1\n\n" + item(1, "s1")})
    rc, out = run(m)
    assert rc == 1 and "01-sie-decoded.md" in out, out


def test_part_mode_uses_the_half_from_the_filename(tmp_path):
    a = tmp_path / "exam1-a.md"
    b = tmp_path / "exam1-b.md"
    a.write_text(items(PART_A))
    b.write_text(items(PART_B, start=39))
    rc, out = run("--part", a, b)
    assert rc == 0, out
    # the a-half mix in a b-file fails
    b.write_text(items(PART_A, start=39))
    rc, out = run("--part", b)
    assert rc == 1, out


def test_part_mode_rejects_a_file_with_no_half_suffix(tmp_path):
    p = tmp_path / "exam1.md"
    p.write_text(items(PART_A))
    rc, out = run("--part", p)
    assert rc == 1 and "-a" in out, out


def test_halves_sum_to_the_exam_mix():
    sys.path.insert(0, str(TOOL.parent))
    import section_mix as sm
    assert {k: sm.PART_MIX["a"][k] + sm.PART_MIX["b"][k] for k in sm.SECTIONS} == sm.EXAM_MIX == EXAM_MIX


def test_empty_manuscript_does_not_crash(tmp_path):
    rc, out = run(mdir(tmp_path, {"00-front-matter.md": "# Title\n"}))
    assert rc == 0 and "0 exam" in out.lower(), out
