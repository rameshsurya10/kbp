"""Tests for qa/domain_mix.py (EA3-2026; cloned 2026-11-25 from EA2-2026's
test_domain_mix.py, itself from EA1-2026's and EPA608's).

Rules under test (PLAN.md section 2, EXAM-FACTS.md section 6):
  - each practice exam (14-, 15-, 16-) is tagged EXACTLY at the book's 100-item
    split d1 31, d2 29, d3 24, d4 16 (the 85 scored weights 26/25/20/14 scaled
    to 100), printed in domain order (Q1-31 d1, Q32-60 d2, Q61-84 d3, Q85-100 d4);
  - every exam item carries one domain tag; a missing or unknown tag fails;
  - an item outside its domain's question range fails;
  - a zero-item exam stub is PENDING (passes) unless --strict;
  - the extended comment `<!-- TAG: d2 | OUTLINE: 2.5 | TEACH: ch08-x -->`
    is parsed (the domain is the first field);
  - chapter files 02-13 report their counts against the allocation table and
    fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's domain always fails;
  - --part checks one exam drafting lane: "-d1" ... "-d4".
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "domain_mix.py"
EXAM_MIX = {"d1": 31, "d2": 29, "d3": 24, "d4": 16}
RANGES = {"d1": 1, "d2": 32, "d3": 61, "d4": 85}
ALLOC = {
    "02-practice-before-the-irs.md": ("d1", 36), "03-practitioner-duties.md": ("d1", 38),
    "04-advertising-fees-standards.md": ("d1", 36), "05-sanctions-preparer-penalties.md": ("d1", 43),
    "06-powers-of-attorney-disclosure.md": ("d2", 50), "07-building-the-case.md": ("d2", 50),
    "08-statutes-deadlines-taxpayer-rights.md": ("d2", 47),
    "09-collection.md": ("d3", 46), "10-tfrp-refunds-abatement.md": ("d3", 36), "11-audits-appeals.md": ("d3", 36),
    "12-accuracy-records-security.md": ("d4", 30), "13-irs-e-file.md": ("d4", 52),
}


def item(q, tag, extended=True):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += (f"<!-- TAG: {tag} | OUTLINE: 2.2 | TEACH: ch06-x -->\n\n" if extended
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
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(dict(EXAM_MIX, d1=32, d2=28))}))
    assert rc == 1, out
    assert "d1 32/31" in out and "d2 28/29" in out


def test_item_outside_its_section_range_fails(tmp_path):
    # Right counts, but a d2 item sits at Q31 and a d1 item at Q32.
    swapped = (items({"d1": 30}) + item(31, "d2") + item(32, "d1") + items({"d2": 28}, start=33)
               + items({"d3": EXAM_MIX["d3"]}, start=RANGES["d3"])
               + items({"d4": EXAM_MIX["d4"]}, start=RANGES["d4"]))
    head = "# Practice Exam 1\n\n## Practice Exam 1 (100 questions)\n\n"
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": head + swapped}))
    assert rc == 1 and "Q31" in out and "Q32" in out and "outside its exam range" in out, out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d4=15)) + item(100, None)
    rc, out = run(mdir(tmp_path, {"15-practice-exam-2.md": text}))
    assert rc == 1 and "Q100" in out and "missing" in out.lower(), out


def test_exam_unknown_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d4=15)) + item(100, "d5")
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": text}))
    assert rc == 1 and "Q100" in out and "d5" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d4 |", "<!-- TAG: d2 -->\n<!-- TAG: d4 |", 1)
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": text}))
    assert rc == 1, out


def test_plain_and_extended_tags_both_parse(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d1 | OUTLINE: 2.2 | TEACH: ch06-x -->", "<!-- TAG: d1 -->")
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": text}))
    assert rc == 0, out


def test_all_three_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "15-practice-exam-2.md": exam_file(EXAM_MIX, 2),
                                  "16-practice-exam-3.md": exam_file(dict(EXAM_MIX, d2=28, d3=25), 3)}))
    assert rc == 1 and "16-practice-exam-3.md" in out and "d2 28/29" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-practice-before-the-irs.md": "# Chapter 2\n\n" + items({"d1": 3}),
                        "13-irs-e-file.md": "# Chapter 13\n\n" + items({"d4": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "d1 3/153" in out and "d4 5/82" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-practice-before-the-irs.md": "# Chapter 2\n\n" + items({"d1": 3})})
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
    assert "d1 153/153" in out and "d2 147/147" in out and "d3 118/118" in out and "d4 82/82" in out


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    rc, out = run(mdir(tmp_path, {"14-practice-exam-1.md": exam_file(EXAM_MIX, 1)}), "--strict")
    assert rc == 1, out


def test_chapter_wrong_domain_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"09-collection.md": "# Chapter 9\n\n" + items({"d3": 4}) + item(5, "d2")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "d2" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"08-statutes-deadlines-taxpayer-rights.md": "# Chapter 8\n\n" + items({"d2": 2}) + item(3, None)})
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
    bad.write_text(items({"d2": 24}, start=61))          # d2 items in the d3 lane fail
    rc, out = run("--part", bad)
    assert rc == 1, out
    wrong_range = tmp_path / "exam3-d2.md"
    wrong_range.write_text(items({"d2": 29}, start=1))   # d2 lane numbered Q1-29 fails (range Q32-60)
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
    assert dm.SECTION_RANGE == {"d1": (1, 31), "d2": (32, 60), "d3": (61, 84), "d4": (85, 100)}
    assert dm.REAL_SCORED == {"d1": 26, "d2": 25, "d3": 20, "d4": 14}
    assert dm.CHAPTER_TOTAL == 500 and dm.BOOK_TOTAL == 800
    assert dm.SECTION_TARGET == {"d1": 153, "d2": 147, "d3": 118, "d4": 82}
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


def _largest_remainder(weights, total):
    """Hamilton (largest-remainder) apportionment of `total` by `weights`."""
    quota = {k: total * w / sum(weights.values()) for k, w in weights.items()}
    out = {k: int(q) for k, q in quota.items()}
    for k in sorted(quota, key=lambda k: quota[k] - out[k], reverse=True)[:total - sum(out.values())]:
        out[k] += 1
    return out


def test_exam_and_chapter_splits_are_largest_remainder_roundings_of_the_real_weights():
    """PLAN.md section 2: 26/25/20/14 of 85 -> 31/29/24/16 of 100 and 153/147/118/82 of 500."""
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    assert _largest_remainder(dm.REAL_SCORED, 100) == dm.EXAM_MIX
    assert _largest_remainder(dm.REAL_SCORED, 500) == dm.SECTION_PLAN
