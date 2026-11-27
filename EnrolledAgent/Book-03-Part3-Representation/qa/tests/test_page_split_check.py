import sys, pathlib
QA = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(QA))
from page_split_check import check_pages, in_scope, content_lines

HDR = "                     Practice Exam 1"


def page(*body, num="195"):
    return "\n".join([HDR, ""] + list(body) + ["", f"            {num}"])


def item(n, lines_between=()):
    return [f"Q{n}. Stem text for question {n}?", *lines_between,
            "A. one", "B. two", "C. three", "D. four", ""]


def test_clean_pages_pass():
    pages = [page(*item(24), *item(25)), page(*item(26), *item(27), num="196")]
    assert check_pages(pages) == []


def test_task10_n1_stem_split_is_flagged():
    # The real N-1 shape: Q28's stem starts at the foot of p.195 and its
    # remaining stem text and options sit at the top of p.196.
    p195 = page(*item(27), "Q28. A notice posted at the Oak and 5th stop reads: ...",
                "5th. All other trips ... must reach")
    p196 = page("the Community College by 8:40 a.m. ... which trip?",
                "A. Trip 1", "B. Trip 2", "C. Trip 3", "D. Trip 4", "",
                *item(29), num="196")
    f = check_pages([p195, p196], first_page=195)
    assert any("p195: Q28 is split" in x for x in f)


def test_stem_alone_with_options_overleaf_is_flagged():
    p1 = page(*item(10), "Q11. Which option is correct?")
    p2 = page("A. w", "B. x", "C. y", "D. z", "", *item(12), num="196")
    f = check_pages([p1, p2], first_page=195)
    assert any("Q11 is split" in x for x in f)
    assert any("p196: page begins mid-item" in x for x in f)


def test_options_split_between_c_and_d_is_flagged():
    p1 = page(*item(10), "Q11. Which option is correct?", "A. w", "B. x", "C. y")
    p2 = page("D. z", "", *item(12), num="196")
    f = check_pages([p1, p2], first_page=195)
    assert any("Q11 is split" in x for x in f)
    assert any("begins mid-item" in x for x in f)


def test_passage_continuation_at_top_is_allowed():
    p1 = page(*item(5), "Passage 3 — The county bookmobile",
              "When the library opened in 1931, it had one building and")
    p2 = page("most farm families lived far away. The truck carried books.",
              "", *item(6), num="196")
    assert check_pages([p1, p2]) == []


def test_lead_in_paragraph_between_stem_and_options_is_one_item():
    p = page(*item(130, lines_between=("___ Washing with soap removes germs.",)))
    assert check_pages([p]) == []


def test_answer_key_and_non_test_pages_are_out_of_scope():
    key = "\n".join([HDR, "Q28: B — The schedule alone points to Trip 3", "  219"])
    other = "\n".join(["Chapter 7: Mixed Review", "Q5. Stem?", "A. a", "  180"])
    assert not in_scope(content_lines(key))
    assert not in_scope(content_lines(other))
    assert check_pages([key, other]) == []


def test_build_wraps_every_practice_test_item():
    sys.path.insert(0, str(QA.parent))
    import generate_book as g
    md = ("### Passage\n\nShared passage text.\n\n"
          "**Q1.** S?\n\nA. a\nB. b\nC. c\nD. d\n\n"
          "**Q2.** T?\n\n___ lead-in paragraph.\n\nA. a\nB. b\nC. c\nD. d\n")
    out, n = g.wrap_test_items(md)
    assert n == 2
    assert out.count("::: {.test-item}") == 2
    # the shared passage stays outside every wrapper
    assert out.index("Shared passage text.") < out.index("::: {.test-item}")
    # the lead-in paragraph is inside Q2's wrapper, before its options
    q2 = out.split("::: {.test-item}")[2]
    assert "___ lead-in paragraph." in q2 and "D. d" in q2
    assert g.PRACTICE_TEST_FILE.match("14-practice-exam-1.md")
    assert g.PRACTICE_TEST_FILE.match("15-practice-exam-2.md")
    assert g.PRACTICE_TEST_FILE.match("16-practice-exam-3.md")
    assert not g.PRACTICE_TEST_FILE.match("09-type-ii-leaks-repair.md")
    assert not g.PRACTICE_TEST_FILE.match("13-estate-gift-international.md")


def test_cli_rejects_non_pdf_path(tmp_path):
    import subprocess, sys, pathlib
    tool = pathlib.Path(__file__).resolve().parents[1] / "page_split_check.py"
    for arg in (str(tmp_path), str(tmp_path / "missing.pdf")):
        r = subprocess.run([sys.executable, str(tool), arg], capture_output=True, text=True)
        assert r.returncode == 2 and "is not a PDF file" in r.stdout


def test_defaults_point_at_this_book():
    import page_split_check as psc
    assert psc.DEFAULT_PDF.name == "EA3-2026-KDP.pdf"
    assert psc.HEADER.search("Practice Exam 2")
    # the key pages after each exam ("Answers and Explanations: Practice Exam 1")
    # carry "Qn:" lines, never "Qn." stems, so they stay out of scope
    key = "\n".join(["Answers and Explanations: Practice Exam 1", "Q1: B — rationale", "  240"])
    assert not psc.in_scope(psc.content_lines(key))
    assert psc.HEADER.pattern == "Practice Exam"
