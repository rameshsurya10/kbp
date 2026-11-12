"""Each practice exam's answer key prints on a new page right after that exam.

CRCST Book 1 (ported 2026-11-03 from CCMA; SIE ruling 2026-10-13: keys after
each exam, not the clone source's back-matter relocation). At build time
generate_book.py lifts the keys out of each 15-/16- exam and prints them right
after the exam under an h1 "Answers and Explanations: Practice Exam N" (an h1
always starts a new page), inside ::: {.answers} (9.5 pt). Each key carries
the item's exam section, read from the extended TAG comment
(<!-- TAG: sN | OUTLINE: code -->). The source files keep their keys.
"""
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK))
import generate_book as gb  # noqa: E402


def exam(n, keys, tag="s3"):
    out = [f"# Practice Exam {n}", "", f"## Practice Exam {n} (150 questions, 180 minutes)", ""]
    for i, k in enumerate(keys, 1):
        out += [f"**Q{i}.** Exam {n} stem {i}?", "", "A. a", "B. b", "C. c", "D. d", "",
                "### Answer key", f"**Q{i}: {k}** — Exam {n} rationale {i}.", "",
                f"<!-- TAG: {tag} | OUTLINE: 3.V.C -->", ""]
    return "\n".join(out)


CHAPTER = ("# Chapter 2: The SP Department\n\n## One-way workflow (1.II.B) {#ch02-workflow}\n\nTeaching.\n\n"
           "**Q1.** Ch stem?\n\nA. a\nB. b\nC. c\nD. d\n\n"
           "### Answer key\n**Q1: C** — Chapter rationale.\n\n"
           "<!-- TAG: s1 | OUTLINE: 1.II.B | TEACH: ch02-workflow -->\n")


def build(tmp_path, monkeypatch, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    monkeypatch.setattr(gb, "MANUSCRIPT_DIR", m)
    return gb.combine_manuscript(sorted(files))


def test_each_key_follows_its_own_exam(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {
        "02-department-workflow-safety.md": CHAPTER,
        "15-practice-exam-1.md": exam(1, "AB"),
        "16-practice-exam-2.md": exam(2, "CD"),
        "99-back-matter.md": "# Numbers to Know\n\nBack matter text.\n",
    })
    k1 = md.index("\n# Answers and Explanations: Practice Exam 1")
    k2 = md.index("\n# Answers and Explanations: Practice Exam 2")
    back = md.index("# Numbers to Know")
    assert md.index("Exam 1 stem 2?") < k1 < md.index("Exam 1 rationale 2.") < md.index("Exam 2 stem 1?")
    assert md.index("Exam 2 stem 2?") < k2 < md.index("Exam 2 rationale 2.") < back
    # chapter keys stay at the chapter end
    assert md.index("Chapter rationale.") < md.index("Exam 1 stem 1?")
    # 9.5 pt answers wrapper: one per chapter, one per exam key
    assert md.count("::: {.answers}") == 3
    # the lone exam section heading is not echoed as a divider in the key block
    assert "#### Practice Exam 1 (75 questions" not in md


def test_key_heading_is_h1_so_it_starts_a_new_page(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {"15-practice-exam-1.md": exam(1, "AB")})
    line = next(l for l in md.split("\n") if "Answers and Explanations: Practice Exam 1" in l)
    assert line.startswith("# ")
    assert md.rstrip().endswith(":::")


def test_exam_keys_carry_section_label_from_extended_tag(tmp_path, monkeypatch):
    text = exam(1, "AB").replace("TAG: s3 |", "TAG: s7 |", 1)
    md = build(tmp_path, monkeypatch, {"15-practice-exam-1.md": text})
    assert "**Q1: A** *(Professional Development and Human Relation Skills)* —" in md
    assert "**Q2: B** *(Preparation and Packaging)* —" in md


def test_item_tag_reads_section_from_extended_comment():
    assert gb.ITEM_TAG.search("<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-bowie-dick -->").group(1) == "s4"
    assert gb.ITEM_TAG.search("<!-- TAG: s1 -->").group(1) == "s1"
    sys.path.insert(0, str(BOOK / "qa"))
    import domain_mix
    assert set(gb.EXAM_SECTION_LABELS) == set(domain_mix.DOMAINS)


def test_chapter_keys_have_no_section_label(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {"02-department-workflow-safety.md": CHAPTER})
    assert "*(" not in md.split("Chapter rationale")[0].split("**Q1: C**")[1]


def test_source_files_untouched(tmp_path, monkeypatch):
    text = exam(1, "AB")
    build(tmp_path, monkeypatch, {"15-practice-exam-1.md": text, "99-back-matter.md": "# Back\n"})
    assert (tmp_path / "manuscript" / "15-practice-exam-1.md").read_text() == text


def test_file_patterns():
    for n in range(2, 15):
        assert gb.TEACHING_CHAPTER_FILE.match(f"{n:02d}-x.md"), n
    for f in ("00-front-matter.md", "01-exam-decoded.md", "15-practice-exam-1.md",
              "16-practice-exam-2.md", "99-back-matter.md"):
        assert not gb.TEACHING_CHAPTER_FILE.match(f), f
    for f in ("15-practice-exam-1.md", "16-practice-exam-2.md"):
        assert gb.EXAM_KEYED_FILE.match(f) and gb.PRACTICE_TEST_FILE.match(f)
    for f in ("14-communication-professional.md", "09-steam-sterilization.md", "11-monitoring-release-recalls.md"):
        assert not gb.EXAM_KEYED_FILE.match(f) and not gb.PRACTICE_TEST_FILE.match(f), f


def test_planned_files_match_plan():
    assert gb.PLANNED_FILES == sorted(gb.PLANNED_FILES)
    assert len(gb.PLANNED_FILES) == 18
    assert gb.PLANNED_FILES[-3:] == ["15-practice-exam-1.md", "16-practice-exam-2.md", "99-back-matter.md"]


def test_book_constants():
    assert gb.TITLE == "CRCST Exam Study Guide 2027"
    assert gb.SUBTITLE == ("900 Practice Questions, 2 Full-Length Practice Exams and Plain-English "
                           "Sterile Processing Review for the HSPA Certified Registered Central "
                           "Service Technician Exam")
    assert gb.AUTHOR == "Leah Brennan"
    assert gb.SLUG == "CRCST2027" and gb.PAGE_COUNT == 352   # final build, pdfinfo 2026-11-03
    sys.path.insert(0, str(BOOK / "qa"))
    import domain_mix
    assert gb.SUBTITLE.startswith(f"{domain_mix.BOOK_TOTAL} Practice Questions")


def test_print_cost_is_black_and_white():
    assert round(gb.print_cost(400), 2) == 7.80
    assert round(gb.print_cost(430), 2) == 8.31


def test_royalty_matches_plan():
    # proposed price $39.99 at 60% minus print cost -> $16.19 at 400 pp (PLAN.md section 1), $14.83 at 480 pp (ceiling)
    assert round(gb.royalty(400), 2) == 16.19
    assert round(gb.royalty(480), 2) == 14.83
