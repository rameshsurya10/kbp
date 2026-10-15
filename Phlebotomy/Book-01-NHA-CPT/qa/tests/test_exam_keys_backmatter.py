"""Exam answer keys print in the back matter, not after the exam (Task 1 ruling).

Spec section 6: "The exam keys are in the back matter, so the exams can be
taken cold." generate_book.py lifts each 09-/10- key out at build time and
emits it at the start of the 99- back matter under an h1
"Answers and Explanations: Practice Exam N", inside ::: {.answers} (9.5 pt).
The source files keep their keys (measure.py reads them there).
"""
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK))
import generate_book as gb  # noqa: E402


def exam(n, keys):
    out = [f"# Practice Exam {n}", "", f"## Practice Exam {n} (100 questions, 100 minutes)", ""]
    for i, k in enumerate(keys, 1):
        out += [f"**Q{i}.** Exam {n} stem {i}?", "", "A. a", "B. b", "C. c", "D. d", "",
                "### Answer key", f"**Q{i}: {k}** — Exam {n} rationale {i}.", "", "<!-- TAG: d1 -->", ""]
    return "\n".join(out)


CHAPTER = ("# Chapter 2: Core Knowledge\n\nTeaching.\n\n**Q1.** Ch stem?\n\nA. a\nB. b\nC. c\nD. d\n\n"
           "### Answer key\n**Q1: C** — Chapter rationale.\n\n<!-- TAG: core -->\n")


def build(tmp_path, monkeypatch, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    monkeypatch.setattr(gb, "MANUSCRIPT_DIR", m)
    return gb.combine_manuscript(sorted(files))


def test_exam_keys_move_to_start_of_back_matter(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {
        "02-core-knowledge.md": CHAPTER,
        "09-practice-exam-1.md": exam(1, "AB"),
        "10-practice-exam-2.md": exam(2, "CD"),
        "99-back-matter.md": "# Quick Reference\n\nBack matter text.\n",
    })
    h1 = md.index("# Answers and Explanations: Practice Exam 1")
    h2 = md.index("# Answers and Explanations: Practice Exam 2")
    back = md.index("# Quick Reference")
    exam2_body = md.index("Exam 2 stem 2?")
    assert exam2_body < h1 < h2 < back
    # every exam key sits after its heading, none is left inside the exam
    assert h1 < md.index("Exam 1 rationale 2.") < h2
    assert h2 < md.index("Exam 2 rationale 2.") < back
    # chapter keys stay at the chapter end
    assert md.index("Chapter rationale.") < md.index("Exam 1 stem 1?")
    # 9.5 pt answers wrapper around each relocated exam key block
    assert md.count("::: {.answers}") == 3
    # the exam section heading is not echoed as a divider in the key block
    assert "#### Practice Exam 1 (100 questions" not in md


def test_without_back_matter_keys_go_to_the_end(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {"09-practice-exam-1.md": exam(1, "AB")})
    assert md.index("Exam 1 stem 2?") < md.index("# Answers and Explanations: Practice Exam 1")
    assert md.rstrip().endswith(":::")


def test_fallback_flag_restores_hesi_behavior(tmp_path, monkeypatch):
    monkeypatch.setattr(gb, "EXAM_KEYS_TO_BACK_MATTER", False)
    md = build(tmp_path, monkeypatch, {
        "09-practice-exam-1.md": exam(1, "AB"),
        "99-back-matter.md": "# Quick Reference\n",
    })
    assert "Answers and Explanations: Practice Exam" not in md
    assert md.index("Exam 1 rationale 2.") < md.index("# Quick Reference")


def test_source_files_untouched(tmp_path, monkeypatch):
    text = exam(1, "AB")
    build(tmp_path, monkeypatch, {"09-practice-exam-1.md": text, "99-back-matter.md": "# Back\n"})
    assert (tmp_path / "manuscript" / "09-practice-exam-1.md").read_text() == text


def test_file_patterns():
    assert gb.TEACHING_CHAPTER_FILE.match("02-core-knowledge.md")
    assert gb.TEACHING_CHAPTER_FILE.match("08-processing.md")
    for f in ("00-front-matter.md", "01-exam-decoded.md", "09-practice-exam-1.md",
              "10-practice-exam-2.md", "99-back-matter.md"):
        assert not gb.TEACHING_CHAPTER_FILE.match(f), f
    for f in ("09-practice-exam-1.md", "10-practice-exam-2.md"):
        assert gb.EXAM_KEYED_FILE.match(f) and gb.PRACTICE_TEST_FILE.match(f)
    assert not gb.EXAM_KEYED_FILE.match("08-processing.md")
    assert gb.SLUG == "NHACPT" and gb.PAGE_COUNT == 242


def test_relocated_exam_keys_carry_domain_label(tmp_path, monkeypatch):
    text = exam(1, "AB").replace("<!-- TAG: d1 -->", "<!-- TAG: d5 -->", 1)
    md = build(tmp_path, monkeypatch, {"09-practice-exam-1.md": text,
                                       "99-back-matter.md": "# Glossary\n\nx\n"})
    assert "**Q1: A** *(Processing)* —" in md
    assert "**Q2: B** *(Safety and Compliance)* —" in md


def test_chapter_keys_have_no_domain_label(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {"02-core-knowledge.md": CHAPTER})
    assert "*(" not in md.split("Chapter rationale")[0].split("**Q1: C**")[1]
