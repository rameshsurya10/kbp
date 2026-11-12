"""Tests for qa/domain_mix.py (CRCST Book 1; ported 2026-11-03 from CCMA's
test_domain_mix.py).

Rules under test (PLAN.md section 2, EXAM-FACTS.md section 4):
  - each practice exam (15-, 16-) is tagged EXACTLY at the 150-item CRCST split
    s1 22, s2 32, s3 32, s4 32, s5 13, s6 7, s7 12;
  - every exam item carries one section tag; a missing or unknown tag fails;
  - a zero-item exam stub is PENDING (passes) unless --strict;
  - the extended comment `<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-x -->`
    is parsed (the section is the first field);
  - chapter files 02-14 report their counts against the allocation table and
    fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's section always fails;
  - --part checks one exam draft half: "-a" (Q1-75) and "-b" (Q76-150).
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "domain_mix.py"
EXAM_MIX = {"s1": 22, "s2": 32, "s3": 32, "s4": 32, "s5": 13, "s6": 7, "s7": 12}
ALLOC = {
    "02-department-workflow-safety.md": ("s1", 45), "03-standards-records-quality.md": ("s1", 45),
    "04-microbiology-infection-prevention.md": ("s2", 42), "05-cleaning-decontamination.md": ("s2", 54),
    "06-disinfection.md": ("s2", 30), "07-instruments-inspection.md": ("s3", 54),
    "08-assembly-packaging-labeling.md": ("s3", 72), "09-steam-sterilization.md": ("s4", 54),
    "10-low-temperature-sterilization.md": ("s4", 30), "11-monitoring-release-recalls.md": ("s4", 42),
    "12-storage-distribution-inventory.md": ("s5", 54), "13-patient-care-equipment.md": ("s6", 30),
    "14-communication-professional.md": ("s7", 48),
}


def item(q, tag, extended=True):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += (f"<!-- TAG: {tag} | OUTLINE: 4.III.A | TEACH: ch11-x -->\n\n" if extended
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
    return (f"# Practice Exam {n}\n\n## Practice Exam {n} (150 questions, 180 minutes)\n\n"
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
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": exam_file(EXAM_MIX)}))
    assert rc == 0, out
    assert "15-practice-exam-1.md" in out and "PASS" in out


def test_exam_off_by_one_fails(tmp_path):
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": exam_file(dict(EXAM_MIX, s1=23, s2=31))}))
    assert rc == 1, out
    assert "s1 23/22" in out and "s2 31/32" in out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, s7=11)) + item(150, None)
    rc, out = run(mdir(tmp_path, {"16-practice-exam-2.md": text}))
    assert rc == 1 and "Q150" in out and "missing" in out.lower(), out


def test_exam_unknown_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, s7=11)) + item(150, "s8")
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": text}))
    assert rc == 1 and "Q150" in out and "s8" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: s7 |", "<!-- TAG: s6 -->\n<!-- TAG: s7 |", 1)
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": text}))
    assert rc == 1, out


def test_plain_and_extended_tags_both_parse(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: s1 | OUTLINE: 4.III.A | TEACH: ch11-x -->", "<!-- TAG: s1 -->")
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": text}))
    assert rc == 0, out


def test_both_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "16-practice-exam-2.md": exam_file(dict(EXAM_MIX, s5=12, s6=8), 2)}))
    assert rc == 1 and "16-practice-exam-2.md" in out and "s5 12/13" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-department-workflow-safety.md": "# Chapter 2\n\n" + items({"s1": 3}),
                        "11-monitoring-release-recalls.md": "# Chapter 11\n\n" + items({"s4": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "s1 3/45" in out and "s4 5/42" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-department-workflow-safety.md": "# Chapter 2\n\n" + items({"s1": 3})})
    rc, out = run(m, "--strict")
    assert rc == 1, out


def test_full_allocation_passes_strict(tmp_path):
    files = {name: "# Chapter\n\n" + items({tag: n}) for name, (tag, n) in ALLOC.items()}
    files["15-practice-exam-1.md"] = exam_file(EXAM_MIX, 1)
    files["16-practice-exam-2.md"] = exam_file(EXAM_MIX, 2)
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 0, out
    assert "600 chapter" in out and "900" in out
    assert "s1 90/90" in out and "s3 126/126" in out and "s6 30/30" in out and "s7 48/48" in out


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    rc, out = run(mdir(tmp_path, {"15-practice-exam-1.md": exam_file(EXAM_MIX, 1)}), "--strict")
    assert rc == 1, out


def test_chapter_wrong_domain_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"09-steam-sterilization.md": "# Chapter 9\n\n" + items({"s4": 4}) + item(5, "s2")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "s2" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"14-communication-professional.md": "# Chapter 14\n\n" + items({"s7": 2}) + item(3, None)})
    rc, out = run(m)
    assert rc == 1 and "Q3" in out, out


def test_items_in_front_or_back_matter_fail(tmp_path):
    m = mdir(tmp_path, {"01-exam-decoded.md": "# Chapter 1\n\n" + item(1, "s1")})
    rc, out = run(m)
    assert rc == 1 and "01-exam-decoded.md" in out, out


def test_part_mode_uses_the_half_from_the_filename(tmp_path):
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    a = tmp_path / "exam1-a.md"
    b = tmp_path / "exam1-b.md"
    a.write_text(items(dm.PART_MIX["a"]))
    b.write_text(items(dm.PART_MIX["b"], start=76))
    rc, out = run("--part", a, b)
    assert rc == 0, out
    b.write_text(items(dm.PART_MIX["a"], start=76))      # the a-half mix in a b-file fails
    rc, out = run("--part", b)
    assert rc == 1, out


def test_part_mode_rejects_a_file_with_no_half_suffix(tmp_path):
    p = tmp_path / "exam1.md"
    p.write_text(items({"s1": 3}))
    rc, out = run("--part", p)
    assert rc == 1 and "-a" in out, out


def test_halves_sum_to_the_exam_mix_and_chapters_follow_s1_weights():
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    assert {k: dm.PART_MIX["a"][k] + dm.PART_MIX["b"][k] for k in dm.DOMAINS} == dm.EXAM_MIX == EXAM_MIX
    assert sum(dm.PART_MIX["a"].values()) == sum(dm.PART_MIX["b"].values()) == 75
    assert dm.CHAPTER_TOTAL == 600 and dm.BOOK_TOTAL == 900
    assert dm.SECTION_TARGET == {"s1": 90, "s2": 126, "s3": 126, "s4": 126, "s5": 54, "s6": 30, "s7": 48}
    assert {p: (t, n) for p, (t, n) in dm.CHAPTERS.items()} == {k[:2]: v for k, v in ALLOC.items()}


def test_empty_manuscript_does_not_crash(tmp_path):
    rc, out = run(mdir(tmp_path, {"00-front-matter.md": "# Title\n"}))
    assert rc == 0 and "0 exam" in out.lower(), out


def test_zero_item_exam_stub_is_pending_unless_strict(tmp_path):
    m = mdir(tmp_path, {"15-practice-exam-1.md": "# Practice Exam 1\n\n<!-- drafting-notes: stub -->\n"})
    rc, out = run(m)
    assert rc == 0 and "PENDING" in out, out
    rc, out = run(m, "--strict")
    assert rc == 1, out
