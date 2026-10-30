"""Tests for qa/domain_mix.py (CCMA Book 1; ported 2026-10-28 from SIE's
test_section_mix.py).

Rules under test (PLAN.md "Item allocation", EXAM-FACTS.md section 5):
  - each practice exam (17-, 18-) is tagged EXACTLY at the 150-item CCMA split
    d1 15, d2 8, d3a 14, d3b 28, d3c 15, d3d 9, d3e 12, d3f 6, d4 12, d5 12,
    d6 12, d7 7;
  - every exam item carries one domain tag; a missing or unknown tag fails;
  - the extended comment `<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-x -->`
    is parsed (the domain is the first field);
  - chapter files 02-16 report their counts against the allocation table and
    fail on a count mismatch only with --strict;
  - a chapter item tagged for another chapter's domain always fails;
  - --part checks one exam draft half: "-a" (Q1-75) and "-b" (Q76-150).
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "domain_mix.py"
EXAM_MIX = {"d1": 15, "d2": 8, "d3a": 14, "d3b": 28, "d3c": 15, "d3d": 9, "d3e": 12, "d3f": 6,
            "d4": 12, "d5": 12, "d6": 12, "d7": 7}
ALLOC = {
    "02-health-care-systems-terminology.md": ("d1", 30), "03-pharmacology-nutrition-psychology.md": ("d1", 30),
    "04-anatomy-physiology-disease.md": ("d2", 32), "05-intake-vital-signs.md": ("d3a", 56),
    "06-exam-room-procedures.md": ("d3b", 40), "07-medication-administration.md": ("d3b", 44),
    "08-emergencies-orders-ehr.md": ("d3b", 28), "09-infection-control-safety.md": ("d3c", 60),
    "10-poct-laboratory.md": ("d3d", 36), "11-phlebotomy.md": ("d3e", 48), "12-ekg.md": ("d3f", 24),
    "13-care-coordination-education.md": ("d4", 48), "14-administrative-assisting.md": ("d5", 48),
    "15-communication-customer-service.md": ("d6", 48), "16-law-ethics.md": ("d7", 28),
}


def item(q, tag, extended=True):
    out = (f"**Q{q}.** Stem {q}?\n\nA. a{q}\nB. b{q}\nC. c{q}\nD. d{q}\n\n"
           f"### Answer key\n**Q{q}: A** — rationale.\n\n")
    if tag is not None:
        out += (f"<!-- TAG: {tag} | OUTLINE: 3A4 | TEACH: ch05-x -->\n\n" if extended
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
    return (f"# Practice Exam {n}\n\n## Practice Exam {n} (150 questions, 150 minutes)\n\n"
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
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": exam_file(EXAM_MIX)}))
    assert rc == 0, out
    assert "17-practice-exam-1.md" in out and "PASS" in out


def test_exam_off_by_one_fails(tmp_path):
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": exam_file(dict(EXAM_MIX, d3a=15, d3b=27))}))
    assert rc == 1, out
    assert "d3a 15/14" in out and "d3b 27/28" in out


def test_exam_missing_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d7=6)) + item(150, None)
    rc, out = run(mdir(tmp_path, {"18-practice-exam-2.md": text}))
    assert rc == 1 and "Q150" in out and "missing" in out.lower(), out


def test_exam_unknown_tag_fails(tmp_path):
    text = exam_file(dict(EXAM_MIX, d7=6)) + item(150, "d3g")
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": text}))
    assert rc == 1 and "Q150" in out and "d3g" in out, out


def test_exam_two_tags_on_one_item_fails(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d7 |", "<!-- TAG: d6 -->\n<!-- TAG: d7 |", 1)
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": text}))
    assert rc == 1, out


def test_plain_and_extended_tags_both_parse(tmp_path):
    text = exam_file(EXAM_MIX).replace("<!-- TAG: d1 | OUTLINE: 3A4 | TEACH: ch05-x -->", "<!-- TAG: d1 -->")
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": text}))
    assert rc == 0, out


def test_both_exams_checked(tmp_path):
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": exam_file(EXAM_MIX, 1),
                                  "18-practice-exam-2.md": exam_file(dict(EXAM_MIX, d3e=11, d3f=7), 2)}))
    assert rc == 1 and "18-practice-exam-2.md" in out and "d3e 11/12" in out, out


def test_chapter_counts_reported_not_failed_without_strict(tmp_path):
    m = mdir(tmp_path, {"02-health-care-systems-terminology.md": "# Chapter 2\n\n" + items({"d1": 3}),
                        "11-phlebotomy.md": "# Chapter 11\n\n" + items({"d3e": 5})})
    rc, out = run(m)
    assert rc == 0, out
    assert "d1 3/30" in out and "d3e 5/48" in out


def test_chapter_mismatch_fails_with_strict(tmp_path):
    m = mdir(tmp_path, {"02-health-care-systems-terminology.md": "# Chapter 2\n\n" + items({"d1": 3})})
    rc, out = run(m, "--strict")
    assert rc == 1, out


def test_full_allocation_passes_strict(tmp_path):
    files = {name: "# Chapter\n\n" + items({tag: n}) for name, (tag, n) in ALLOC.items()}
    files["17-practice-exam-1.md"] = exam_file(EXAM_MIX, 1)
    files["18-practice-exam-2.md"] = exam_file(EXAM_MIX, 2)
    rc, out = run(mdir(tmp_path, files), "--strict")
    assert rc == 0, out
    assert "600 chapter" in out and "900" in out
    assert "d1 60/60" in out and "d3b 112/112" in out and "d3f 24/24" in out and "d7 28/28" in out


def test_strict_fails_when_a_chapter_file_is_missing(tmp_path):
    rc, out = run(mdir(tmp_path, {"17-practice-exam-1.md": exam_file(EXAM_MIX, 1)}), "--strict")
    assert rc == 1, out


def test_chapter_wrong_domain_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"09-infection-control-safety.md": "# Chapter 9\n\n" + items({"d3c": 4}) + item(5, "d3e")})
    rc, out = run(m)
    assert rc == 1 and "Q5" in out and "d3e" in out, out


def test_chapter_missing_tag_always_fails(tmp_path):
    m = mdir(tmp_path, {"16-law-ethics.md": "# Chapter 16\n\n" + items({"d7": 2}) + item(3, None)})
    rc, out = run(m)
    assert rc == 1 and "Q3" in out, out


def test_items_in_front_or_back_matter_fail(tmp_path):
    m = mdir(tmp_path, {"01-exam-decoded.md": "# Chapter 1\n\n" + item(1, "d1")})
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
    p.write_text(items({"d1": 3}))
    rc, out = run("--part", p)
    assert rc == 1 and "-a" in out, out


def test_halves_sum_to_the_exam_mix_and_chapters_are_4x():
    sys.path.insert(0, str(TOOL.parent))
    import domain_mix as dm
    assert {k: dm.PART_MIX["a"][k] + dm.PART_MIX["b"][k] for k in dm.DOMAINS} == dm.EXAM_MIX == EXAM_MIX
    assert sum(dm.PART_MIX["a"].values()) == sum(dm.PART_MIX["b"].values()) == 75
    assert dm.CHAPTER_TOTAL == 600 and dm.BOOK_TOTAL == 900
    assert all(dm.SECTION_TARGET[d] == 4 * EXAM_MIX[d] for d in dm.DOMAINS)
    assert {p: (t, n) for p, (t, n) in dm.CHAPTERS.items()} == {k[:2]: v for k, v in ALLOC.items()}


def test_empty_manuscript_does_not_crash(tmp_path):
    rc, out = run(mdir(tmp_path, {"00-front-matter.md": "# Title\n"}))
    assert rc == 0 and "0 exam" in out.lower(), out
