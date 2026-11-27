"""Each practice exam's answer key prints on a new page right after that exam.

EA2-2026 (cloned 2026-11-24 from EA1-2026, itself from EPA608; SIE ruling 2026-10-13: keys after
each exam). At build time generate_book.py lifts the keys out of each 14-/15-/16-
exam and prints them right after the exam under an h1 "Answers and Explanations:
Practice Exam N" (an h1 always starts a new page), inside ::: {.answers}
(9.5 pt). Each key carries the item's Part 1 domain, read from the extended TAG
comment (<!-- TAG: d3 | OUTLINE: code -->). The source files keep their keys.
"""
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK))
import generate_book as gb  # noqa: E402


def exam(n, keys, tag="d1"):
    out = [f"# Practice Exam {n}", "", f"## Practice Exam {n} (100 questions)", "",
           "### Section 1: Business Entities and Considerations (Questions 1-35)", ""]
    for i, k in enumerate(keys, 1):
        out += [f"**Q{i}.** Exam {n} stem {i}?", "", "A. a", "B. b", "C. c", "D. d", "",
                "### Answer key", f"**Q{i}: {k}** — Exam {n} rationale {i}.", "",
                f"<!-- TAG: {tag} | OUTLINE: 1.4 -->", ""]
    return "\n".join(out)


CHAPTER = ("# Chapter 2: Business Entities\n\n## Entity classification (1.2) {#ch02-classification}\n\nTeaching.\n\n"
           "**Q1.** Ch stem?\n\nA. a\nB. b\nC. c\nD. d\n\n"
           "### Answer key\n**Q1: C** — Chapter rationale.\n\n"
           "<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-classification -->\n")


def build(tmp_path, monkeypatch, files):
    m = tmp_path / "manuscript"
    m.mkdir()
    for name, text in files.items():
        (m / name).write_text(text)
    monkeypatch.setattr(gb, "MANUSCRIPT_DIR", m)
    return gb.combine_manuscript(sorted(files))


def test_each_key_follows_its_own_exam(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {
        "02-entities-classification-reporting.md": CHAPTER,
        "14-practice-exam-1.md": exam(1, "AB"),
        "15-practice-exam-2.md": exam(2, "CD"),
        "99-back-matter.md": "# Key 2026 Numbers\n\nBack matter text.\n",
    })
    k1 = md.index("\n# Answers and Explanations: Practice Exam 1")
    k2 = md.index("\n# Answers and Explanations: Practice Exam 2")
    back = md.index("# Key 2026 Numbers")
    assert md.index("Exam 1 stem 2?") < k1 < md.index("Exam 1 rationale 2.") < md.index("Exam 2 stem 1?")
    assert md.index("Exam 2 stem 2?") < k2 < md.index("Exam 2 rationale 2.") < back
    # chapter keys stay at the chapter end
    assert md.index("Chapter rationale.") < md.index("Exam 1 stem 1?")
    # 9.5 pt answers wrapper: one per chapter, one per exam key
    assert md.count("::: {.answers}") == 3
    # the lone exam section heading is not echoed as a divider in the key block
    assert "#### Practice Exam 1 (100 questions" not in md
    # the h3 section dividers stay in the exam body and are not key groups
    assert ("#### Section 1" not in md
            and "### Section 1: Business Entities and Considerations (Questions 1-35)" in md)


def test_key_heading_is_h1_so_it_starts_a_new_page(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {"14-practice-exam-1.md": exam(1, "AB")})
    line = next(l for l in md.split("\n") if "Answers and Explanations: Practice Exam 1" in l)
    assert line.startswith("# ")
    assert md.rstrip().endswith(":::")


def test_exam_keys_carry_section_label_from_extended_tag(tmp_path, monkeypatch):
    text = exam(1, "AB").replace("TAG: d1 |", "TAG: d3 |", 1)
    md = build(tmp_path, monkeypatch, {"14-practice-exam-1.md": text})
    assert "**Q1: A** *(Specialized Returns and Taxpayers)* —" in md
    assert "**Q2: B** *(Business Entities and Considerations)* —" in md


def test_item_tag_reads_section_from_extended_comment():
    assert gb.ITEM_TAG.search("<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch09-ctc -->").group(1) == "d3"
    assert gb.ITEM_TAG.search("<!-- TAG: d1 -->").group(1) == "d1"
    sys.path.insert(0, str(BOOK / "qa"))
    import domain_mix
    assert gb.EXAM_SECTION_LABELS == domain_mix.SECTION_NAMES


def test_chapter_keys_have_no_section_label(tmp_path, monkeypatch):
    md = build(tmp_path, monkeypatch, {"02-taxpayer-data-filing-status.md": CHAPTER})
    assert "*(" not in md.split("Chapter rationale")[0].split("**Q1: C**")[1]


def test_source_files_untouched(tmp_path, monkeypatch):
    text = exam(1, "AB")
    build(tmp_path, monkeypatch, {"14-practice-exam-1.md": text, "99-back-matter.md": "# Back\n"})
    assert (tmp_path / "manuscript" / "14-practice-exam-1.md").read_text() == text


def test_file_patterns():
    for n in range(2, 14):
        assert gb.TEACHING_CHAPTER_FILE.match(f"{n:02d}-x.md"), n
    for f in ("00-front-matter.md", "01-exam-decoded.md", "14-practice-exam-1.md",
              "15-practice-exam-2.md", "16-practice-exam-3.md", "99-back-matter.md"):
        assert not gb.TEACHING_CHAPTER_FILE.match(f), f
    for f in ("14-practice-exam-1.md", "15-practice-exam-2.md", "16-practice-exam-3.md"):
        assert gb.EXAM_KEYED_FILE.match(f) and gb.PRACTICE_TEST_FILE.match(f)
    for f in ("13-retirement-plans-farmers-rentals.md", "12-trusts-estates-exempt-orgs.md", "02-entities-classification-reporting.md"):
        assert not gb.EXAM_KEYED_FILE.match(f) and not gb.PRACTICE_TEST_FILE.match(f), f


def test_planned_files_match_plan():
    assert gb.PLANNED_FILES == sorted(gb.PLANNED_FILES)
    assert len(gb.PLANNED_FILES) == 18
    assert gb.PLANNED_FILES[-4:] == ["14-practice-exam-1.md", "15-practice-exam-2.md",
                                     "16-practice-exam-3.md", "99-back-matter.md"]
    assert sorted(p.name for p in (BOOK / "manuscript").glob("*.md")) == gb.PLANNED_FILES


def test_book_constants():
    assert gb.TITLE == "Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses"
    assert gb.TITLE.startswith("Enrolled Agent (EA) Exam") and "IRS" not in gb.TITLE   # 31 U.S.C. 333
    assert gb.SUBTITLE == ("800 Practice Questions, 3 Full-Length 100-Question Practice Exams and "
                           "Plain-English Review of Tax Year 2026 Business Tax Law")
    assert len(gb.TITLE) + len(gb.SUBTITLE) <= 200
    assert gb.AUTHOR == "Claire Ashby" and (gb.AUTHOR_FIRST, gb.AUTHOR_LAST) == ("Claire", "Ashby")
    assert gb.SLUG == "EA2-2026"
    assert gb.PAGE_COUNT == 338   # final build, pdfinfo 2026-11-24
    assert gb.PAGE_COUNT_PLACEHOLDER == 360
    assert gb.PAGE_COUNT_PLACEHOLDER == 360
    assert gb.PAGE_COUNT <= gb.PAGE_CEILING == 450
    sys.path.insert(0, str(BOOK / "qa"))
    import domain_mix
    assert gb.SUBTITLE.startswith(f"{domain_mix.BOOK_TOTAL} Practice Questions")


def test_print_cost_is_black_and_white():
    assert round(gb.print_cost(400), 2) == 7.80
    assert round(gb.print_cost(430), 2) == 8.31


def test_royalty_matches_plan():
    # price $39.99 (user, 2026-11-24) at 60% minus print cost -> $16.87 at 360 pp (PLAN.md section 1),
    # $15.34 at 450 pp (ceiling); the $34.99 alternative gives $13.87 at 360 pp.
    assert gb.LIST_PRICE == 39.99
    assert round(gb.royalty(360), 2) == 16.87
    assert round(gb.royalty(450), 2) == 15.34
    assert round(gb.royalty(360, 34.99), 2) == 13.87


def test_real_exams_keep_every_answer_key_heading():
    """Regression 2026-11-12: merge_exam.py stripped "### Answer key", so every exam
    key printed right under its question. Each real exam must keep one heading per item.
    EA2-2026 scaffold: a zero-item exam stub is skipped; once an exam holds items it
    must hold 100 stems and 100 headings (tools/merge_exam.py is also unit-tested in
    test_exam_tools.py::test_merge_keeps_every_answer_key_heading)."""
    import re
    paths = sorted((BOOK / "manuscript").glob("1[456]-*.md"))
    assert len(paths) == 3
    for path in paths:
        text = path.read_text(encoding="utf-8")
        stems = len(re.findall(r"^\*\*Q\d+\.\*\*", text, re.M))
        heads = len(re.findall(r"^#{2,4}\s+Answer key\s*$", text, re.M))
        if stems == 0:
            continue          # scaffold stub
        assert stems == heads == 100, f"{path.name}: {stems} stems, {heads} answer-key headings"
