import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(QA))
import measure  # noqa: E402


def run(tmp_path, md):
    p = tmp_path / "03-x.md"
    p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "measure.py"), str(p)],
                        capture_output=True, text=True)
    return r.returncode, r.stdout


# --- is_numeric_option() unit shapes -------------------------------------

def test_plain_integer_is_numeric():
    assert measure.is_numeric_option("24")


def test_decimal_is_numeric():
    assert measure.is_numeric_option("0.25")


def test_currency_is_numeric():
    assert measure.is_numeric_option("$1,620")


def test_percent_is_numeric():
    assert measure.is_numeric_option("228%")


def test_bare_fraction_is_numeric():
    assert measure.is_numeric_option("5/8")


def test_decimal_with_parenthetical_fraction_is_numeric():
    assert measure.is_numeric_option("0.625 (5/8)")


def test_decimal_with_parenthetical_mixed_number_is_numeric():
    assert measure.is_numeric_option("1.33 cup (1 1/3)")


def test_number_with_short_unit_word_is_numeric():
    assert measure.is_numeric_option("1 cup")


def test_colon_ratio_is_numeric():
    assert measure.is_numeric_option("3:4")


def test_sentence_is_not_numeric():
    assert not measure.is_numeric_option("Riverbend Medical Center recently failed an audit.")


def test_category_word_is_not_numeric():
    assert not measure.is_numeric_option("Floor 1, east wing")


# --- item-level exemption behavior ----------------------------------------

# The exact shape finding N-1/the controller ruling describes: a numeric item
# where the keyed option happens to be the longest by character count (here,
# because it carries one more digit) must NOT be counted toward the
# keyed-longest length gate at all -- length is not a meaningful tell when
# every option is just a number.
def test_all_numeric_item_excluded_from_length_gate(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 12
    B. 15
    C. 16
    D. 12345

    ### Answer key
    **Q1: D** — rationale text here.
    """)
    assert rc == 0
    assert "numeric-exempt items  : 1" in out
    assert "keyed strictly longest: 0.0%" in out
    assert "RESULT: PASS" in out


# A mixed item -- three numeric options and one explanatory/textual option --
# is exactly the shape where an unusually long option IS a meaningful tell
# (the wordy one stands out), so it must still be counted, not exempted.
def test_mixed_item_still_counted(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 12
    B. 15
    C. 16
    D. None of the above are correct because the calculation was never actually performed

    ### Answer key
    **Q1: D** — rationale text here.
    """)
    assert rc == 1
    assert "numeric-exempt items  : 0" in out
    assert "keyed strictly longest: 100.0%" in out


# A file that mixes an all-numeric item (exempt) with a mixed item (counted)
# must report exactly one exemption and must still evaluate the length gate
# against the one non-exempt item, not silently drop it from the denominator
# entirely (i.e. the percentage denominator excludes exempt items but is not
# zero when a real non-exempt item exists).
def test_exempt_and_counted_items_together(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 12
    B. 15
    C. 16
    D. 12345

    ### Answer key
    **Q1: D** — rationale text here.

    **Q2.** Sample stem two?

    A. 12
    B. 15
    C. 16
    D. None of the above are correct because the calculation was never actually performed

    ### Answer key
    **Q2: D** — rationale text here.
    """)
    assert rc == 1
    assert "numeric-exempt items  : 1" in out
    assert "of 1 non-exempt item(s)" in out
    assert "keyed strictly longest: 100.0%" in out
