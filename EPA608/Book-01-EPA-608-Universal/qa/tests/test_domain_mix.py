"""Tests for qa/domain_mix.py (EPA608 Book 1; ported 2026-11-12 from CRCST's
test_domain_mix.py).

Rules under test (PLAN.md section 2, EXAM-FACTS.md section 3):
  - each Universal practice exam (12-, 13-, 14-) is tagged EXACTLY at the real
    100-item split core 25, t1 25, t2 25, t3 25, printed in section order
    (Q1-25 core, Q26-50 t1, Q51-75 t2, Q76-100 t3);
  - every exam item carries one section tag; a missing or unknown tag fails;
  - an item outside its section's question range fails;
  - a zero-item exam stub is PENDING (passes) unless --strict;
  - the extended comment `<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-x -->`
    is parsed (the section is the first field);
  - chapter files 02-11 report their counts against the allocation table and
    fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's section always fails;
  - --part checks one exam drafting lane: "-core", "-t1", "-t2", "-t3".
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "domain_mix.py"
EXAM_MIX = {"core": 25, "t1": 25, "t2": 25, "t3": 25}
ALLOC = {
    "02-ozone-climate-law.md": ("core", 40), "03-section-608-rules.md": ("core", 40),
    "04-refrigerants-oils-a2l.md": ("core", 40), "05-cycle-gauges-leaks.md": ("core", 30),
    "06-recovery-evacuation.md": ("core", 25), "07-safety-cylinders-shipping.md": ("core", 25),
    "08-type-i-small-appliances.md": ("t1", 80), "09-type-ii-leaks-repair.md": ("t2", 70),
    "10-type-ii-recovery-safety.md": ("t2", 70), "11-type-iii-low-pressure.md": ("t3", 80),
}


def item(q, tag, extended=True):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += (f"<!-- TAG: {tag} | OUTLINE: II.2 | TEACH: ch09-x -->\n\n" if extended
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
    return (f"# Universal Practice Exam {n}\n\n## Universal Practice Exam {n} (100 questions)\n\n"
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
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": exam_file(EXAM_MIX)}))
    assert rc == 0, out
    assert "12-practice-exam-1.md" in out and "PASS" in out


def test_exam_off_by_one_fails(tmp_path):
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": exam_file(dict(EXAM_MIX, core=26, t1=24))}))
    assert rc == 1, out
    assert "core 26/25" in out and "t1 24/25" in out


def test_item_outside_its_section_range_fails(tmp_path):
    # Right counts (25 each), but a t1 item sits at Q25 and a core item at Q26.
    swapped = (items({"core": 24}) + item(25, "t1") + item(26, "core") + items({"t1": 24}, start=27)
               + items({"t2": 25}, start=51) + items({"t3": 25}, start=76))
    head = "# Universal Practice Exam 1\n\n## Universal Practice Exam 1 (100 questions)\n\n"
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": head + swapped}))
    assert rc == 1 and "Q25" in out and "Q26" in out and "outside its exam range" in out, out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, t3=24)) + item(100, None)
    rc, out = run(mdir(tmp_path, {"13-practice-exam-2.md": text}))
    assert rc == 1 and "Q100" in out and "missing" in out.lower(), out


def test_exam_unknown_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, t3=24)) + item(100, "t4")
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": text}))
    assert rc == 1 and "Q100" in out and "t4" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: t3 |", "<!-- TAG: t2 -->\n<!-- TAG: t3 |", 1)
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": text}))
    assert rc == 1, out


def test_plain_and_extended_tags_both_parse(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: core | OUTLINE: II.2 | TEACH: ch09-x -->", "<!-- TAG: core -->")
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": text}))
    assert rc == 0, out


def test_all_three_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "13-practice-exam-2.md": exam_file(EXAM_MIX, 2),
                                  "14-practice-exam-3.md": exam_file(dict(EXAM_MIX, t2=24, t3=26), 3)}))
    assert rc == 1 and "14-practice-exam-3.md" in out and "t2 24/25" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-ozone-climate-law.md": "# Chapter 2\n\n" + items({"core": 3}),
                        "11-type-iii-low-pressure.md": "# Chapter 11\n\n" + items({"t3": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "core 3/40" in out and "t3 5/80" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-ozone-climate-law.md": "# Chapter 2\n\n" + items({"core": 3})})
    rc, out = run(m, "--strict")
    assert rc == 1, out


def test_full_allocation_passes_strict(tmp_path):
    files = {name: "# Chapter\n\n" + items({tag: n}) for name, (tag, n) in ALLOC.items()}
    files["12-practice-exam-1.md"] = exam_file(EXAM_MIX, 1)
    files["13-practice-exam-2.md"] = exam_file(EXAM_MIX, 2)
    files["14-practice-exam-3.md"] = exam_file(EXAM_MIX, 3)
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 0, out
    assert "500 chapter" in out and "800" in out
    assert "core 200/200" in out and "t1 80/80" in out and "t2 140/140" in out and "t3 80/80" in out


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    rc, out = run(mdir(tmp_path, {"12-practice-exam-1.md": exam_file(EXAM_MIX, 1)}), "--strict")
    assert rc == 1, out


def test_chapter_wrong_domain_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"09-type-ii-leaks-repair.md": "# Chapter 9\n\n" + items({"t2": 4}) + item(5, "t3")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "t3" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"08-type-i-small-appliances.md": "# Chapter 8\n\n" + items({"t1": 2}) + item(3, None)})
    rc, out = run(m)
    assert rc == 1 and "Q3" in out, out


def test_items_in_front_or_back_matter_fail(tmp_path):
    m = mdir(tmp_path, {"01-exam-decoded.md": "# Chapter 1\n\n" + item(1, "core")})
    rc, out = run(m)
    assert rc == 1 and "01-exam-decoded.md" in out, out


def test_part_mode_uses_the_lane_from_the_filename(tmp_path):
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    paths = []
    for lane, start in (("core", 1), ("t1", 26), ("t2", 51), ("t3", 76)):
        p = tmp_path / f"exam1-{lane}.md"
        p.write_text(items({lane: dm.PART_MIX[lane][lane]}, start=start))
        paths.append(p)
    rc, out = run("--part", *paths)
    assert rc == 0, out
    bad = tmp_path / "exam2-t2.md"
    bad.write_text(items({"t1": 25}, start=51))          # t1 items in the t2 lane fail
    rc, out = run("--part", bad)
    assert rc == 1, out
    wrong_range = tmp_path / "exam3-t1.md"
    wrong_range.write_text(items({"t1": 25}, start=1))   # t1 lane numbered Q1-25 fails (range Q26-50)
    rc, out = run("--part", wrong_range)
    assert rc == 1 and "outside its exam range" in out, out


def test_part_mode_rejects_a_file_with_no_lane_suffix(tmp_path):
    p = tmp_path / "exam1.md"
    p.write_text(items({"core": 3}))
    rc, out = run("--part", p)
    assert rc == 1 and "-core" in out, out


def test_lanes_sum_to_the_exam_mix_and_chapters_follow_the_plan():
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    assert {k: sum(dm.PART_MIX[p][k] for p in dm.PART_MIX) for k in dm.DOMAINS} == dm.EXAM_MIX == EXAM_MIX
    assert all(sum(m.values()) == 25 for m in dm.PART_MIX.values())
    assert dm.SECTION_RANGE == {"core": (1, 25), "t1": (26, 50), "t2": (51, 75), "t3": (76, 100)}
    assert dm.CHAPTER_TOTAL == 500 and dm.BOOK_TOTAL == 800
    assert dm.SECTION_TARGET == {"core": 200, "t1": 80, "t2": 140, "t3": 80}
    assert set(dm.EXAM_TARGET) == {"12", "13", "14"}
    assert {p: (t, n) for p, (t, n) in dm.CHAPTERS.items()} == {k[:2]: v for k, v in ALLOC.items()}


def test_empty_manuscript_does_not_crash(tmp_path):
    rc, out = run(mdir(tmp_path, {"00-front-matter.md": "# Title\n"}))
    assert rc == 0 and "0 exam" in out.lower(), out


def test_zero_item_exam_stub_is_pending_unless_strict(tmp_path):
    m = mdir(tmp_path, {"12-practice-exam-1.md": "# Universal Practice Exam 1\n\n<!-- drafting-notes: stub -->\n"})
    rc, out = run(m)
    assert rc == 0 and "PENDING" in out, out
    rc, out = run(m, "--strict")
    assert rc == 1, out
