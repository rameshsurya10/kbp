"""Tests for qa/domain_mix.py (EA1-2026; cloned 2026-11-17 from EPA608's
test_domain_mix.py).

Rules under test (PLAN.md section 2, EXAM-FACTS.md section 6):
  - each practice exam (14-, 15-, 16-) is tagged EXACTLY at the book's 100-item
    split d1 16, d2 20, d3 20, d4 18, d5 13, d6 13 (the 85 scored weights
    14/17/17/15/11/11 scaled to 100), printed in domain order
    (Q1-16 d1, Q17-36 d2, Q37-56 d3, Q57-74 d4, Q75-87 d5, Q88-100 d6);
  - every exam item carries one domain tag; a missing or unknown tag fails;
  - an item outside its domain's question range fails;
  - a zero-item exam stub is PENDING (passes) unless --strict;
  - the extended comment `<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch09-x -->`
    is parsed (the domain is the first field);
  - chapter files 02-13 report their counts against the allocation table and
    fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's domain always fails;
  - --part checks one exam drafting lane: "-d1" ... "-d6".
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "domain_mix.py"
EXAM_MIX = {"d1": 16, "d2": 20, "d3": 20, "d4": 18, "d5": 13, "d6": 13}
RANGES = {"d1": 1, "d2": 17, "d3": 37, "d4": 57, "d5": 75, "d6": 88}
ALLOC = {
    "02-taxpayer-data-filing-status.md": ("d1", 44), "03-dependents-other-filings.md": ("d1", 38),
    "04-income.md": ("d2", 36), "05-retirement-income-adjustments.md": ("d2", 38),
    "06-property-basis-gains.md": ("d2", 26), "07-standard-itemized-deductions.md": ("d3", 40),
    "08-schedule-1a-qbi.md": ("d3", 16), "09-credits.md": ("d3", 44),
    "10-tax-computation-amt-niit.md": ("d4", 44), "11-se-employment-taxes-penalties.md": ("d4", 44),
    "12-advising.md": ("d5", 65), "13-estate-gift-international.md": ("d6", 65),
}


def item(q, tag, extended=True):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += (f"<!-- TAG: {tag} | OUTLINE: 3.6 | TEACH: ch09-x -->\n\n" if extended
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
    return (f"# Practice Exam {n}\n\n## Practice Exam {n} (100 questions)\n\n"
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
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(EXAM_MIX)}))
    assert rc == 0, out
    assert "14-practice-exam-1.md" in out and "PASS" in out


def test_exam_off_by_one_fails(tmp_path):
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(dict(EXAM_MIX, d1=17, d2=19))}))
    assert rc == 1, out
    assert "d1 17/16" in out and "d2 19/20" in out


def test_item_outside_its_section_range_fails(tmp_path):
    # Right counts, but a d2 item sits at Q16 and a d1 item at Q17.
    swapped = (items({"d1": 15}) + item(16, "d2") + item(17, "d1") + items({"d2": 19}, start=18)
               + "".join(items({d: EXAM_MIX[d]}, start=RANGES[d]) for d in ("d3", "d4", "d5", "d6")))
    head = "# Practice Exam 1\n\n## Practice Exam 1 (100 questions)\n\n"
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": head + swapped}))
    assert rc == 1 and "Q16" in out and "Q17" in out and "outside its exam range" in out, out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d6=12)) + item(100, None)
    rc, out = run(mdir(tmp_path, {"15-practice-exam-2.md": text}))
    assert rc == 1 and "Q100" in out and "missing" in out.lower(), out


def test_exam_unknown_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d6=12)) + item(100, "d7")
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": text}))
    assert rc == 1 and "Q100" in out and "d7" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d6 |", "<!-- TAG: d5 -->\n<!-- TAG: d6 |", 1)
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": text}))
    assert rc == 1, out


def test_plain_and_extended_tags_both_parse(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d1 | OUTLINE: 3.6 | TEACH: ch09-x -->", "<!-- TAG: d1 -->")
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": text}))
    assert rc == 0, out


def test_all_three_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "15-practice-exam-2.md": exam_file(EXAM_MIX, 2),
                                  "16-practice-exam-3.md": exam_file(dict(EXAM_MIX, d5=12, d6=14), 3)}))
    assert rc == 1 and "16-practice-exam-3.md" in out and "d5 12/13" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-taxpayer-data-filing-status.md": "# Chapter 2\n\n" + items({"d1": 3}),
                        "13-estate-gift-international.md": "# Chapter 13\n\n" + items({"d6": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "d1 3/44" in out and "d6 5/65" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-taxpayer-data-filing-status.md": "# Chapter 2\n\n" + items({"d1": 3})})
    rc, out = run(m, "--strict")
    assert rc == 1, out


def test_full_allocation_passes_strict(tmp_path):
    files = {name: "# Chapter\n\n" + items({tag: n}) for name, (tag, n) in ALLOC.items()}
    files["14-practice-exam-1.md"] = exam_file(EXAM_MIX, 1)
    files["15-practice-exam-2.md"] = exam_file(EXAM_MIX, 2)
    files["16-practice-exam-3.md"] = exam_file(EXAM_MIX, 3)
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 0, out
    assert "500 chapter" in out and "800" in out
    assert ("d1 82/82" in out and "d2 100/100" in out and "d3 100/100" in out and "d4 88/88" in out
            and "d5 65/65" in out and "d6 65/65" in out)


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(EXAM_MIX, 1)}), "--strict")
    assert rc == 1, out


def test_chapter_wrong_domain_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"09-credits.md": "# Chapter 9\n\n" + items({"d3": 4}) + item(5, "d4")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "d4" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"08-schedule-1a-qbi.md": "# Chapter 8\n\n" + items({"d3": 2}) + item(3, None)})
    rc, out = run(m)
    assert rc == 1 and "Q3" in out, out


def test_items_in_front_or_back_matter_fail(tmp_path):
    m = mdir(tmp_path, {"01-exam-decoded.md": "# Chapter 1\n\n" + item(1, "d1")})
    rc, out = run(m)
    assert rc == 1 and "01-exam-decoded.md" in out, out


def test_part_mode_uses_the_lane_from_the_filename(tmp_path):
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    paths = []
    for lane, start in RANGES.items():
        p = tmp_path / f"exam1-{lane}.md"
        p.write_text(items({lane: dm.PART_MIX[lane][lane]}, start=start))
        paths.append(p)
    rc, out = run("--part", *paths)
    assert rc == 0, out
    bad = tmp_path / "exam2-d3.md"
    bad.write_text(items({"d2": 20}, start=37))          # d2 items in the d3 lane fail
    rc, out = run("--part", bad)
    assert rc == 1, out
    wrong_range = tmp_path / "exam3-d2.md"
    wrong_range.write_text(items({"d2": 20}, start=1))   # d2 lane numbered Q1-20 fails (range Q17-36)
    rc, out = run("--part", wrong_range)
    assert rc == 1 and "outside its exam range" in out, out


def test_part_mode_rejects_a_file_with_no_lane_suffix(tmp_path):
    p = tmp_path / "exam1.md"
    p.write_text(items({"d1": 3}))
    rc, out = run("--part", p)
    assert rc == 1 and "-d1" in out, out


def test_lanes_sum_to_the_exam_mix_and_chapters_follow_the_plan():
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    assert {k: sum(dm.PART_MIX[p][k] for p in dm.PART_MIX) for k in dm.DOMAINS} == dm.EXAM_MIX == EXAM_MIX
    assert {p: sum(m.values()) for p, m in dm.PART_MIX.items()} == EXAM_MIX
    assert dm.SECTION_RANGE == {"d1": (1, 16), "d2": (17, 36), "d3": (37, 56), "d4": (57, 74),
                                "d5": (75, 87), "d6": (88, 100)}
    assert dm.REAL_SCORED == {"d1": 14, "d2": 17, "d3": 17, "d4": 15, "d5": 11, "d6": 11}
    assert dm.CHAPTER_TOTAL == 500 and dm.BOOK_TOTAL == 800
    assert dm.SECTION_TARGET == {"d1": 82, "d2": 100, "d3": 100, "d4": 88, "d5": 65, "d6": 65}
    assert set(dm.EXAM_TARGET) == {"14", "15", "16"}
    assert {p: (t, n) for p, (t, n) in dm.CHAPTERS.items()} == {k[:2]: v for k, v in ALLOC.items()}


def test_empty_manuscript_does_not_crash(tmp_path):
    rc, out = run(mdir(tmp_path, {"00-front-matter.md": "# Title\n"}))
    assert rc == 0 and "0 exam" in out.lower(), out


def test_zero_item_exam_stub_is_pending_unless_strict(tmp_path):
    m = mdir(tmp_path, {"14-practice-exam-1.md": "# Practice Exam 1\n\n<!-- drafting-notes: stub -->\n"})
    rc, out = run(m)
    assert rc == 0 and "PENDING" in out, out
    rc, out = run(m, "--strict")
    assert rc == 1, out
