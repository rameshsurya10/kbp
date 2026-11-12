import sys
"""Tests for strip_verify.strip_verify_tags (whitespace handling)."""
import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("sv", ROOT / "strip_verify.py")
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)


def test_adjacent_tags_leave_single_space():
    t = "**Q1: A** — [VERIFY: OpenStax A&P 2e 2.3] [VERIFY: OpenStax Chemistry 2e 12.2] A decomposition."
    assert sv.strip_verify_tags(t) == ("**Q1: A** — A decomposition.", 2)


def test_tags_at_line_end_leave_no_trailing_space():
    out, n = sv.strip_verify_tags("is basic. [VERIFY: a] [VERIFY: b]\nNext line")
    assert out == "is basic.\nNext line" and n == 2


def test_option_lines_not_merged():
    assert sv.strip_verify_tags("B. inspectors [VERIFY]\nC. Welders")[0] == "B. inspectors\nC. Welders"


def test_mid_sentence_and_before_period():
    assert sv.strip_verify_tags("word [VERIFY x] word")[0] == "word word"
    assert sv.strip_verify_tags("end [VERIFY].")[0] == "end."


def test_expected_totals_are_epa608_800():
    # 500 chapter items (02-11) + 3 x 100-item Universal practice exams (12, 13, 14); no flashcards
    assert sv.EXPECTED_TOTALS == {"stems": 800, "keys": 800, "flash": 0}
    import pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
    import domain_mix
    assert sv.EXPECTED_TOTALS["stems"] == domain_mix.BOOK_TOTAL
