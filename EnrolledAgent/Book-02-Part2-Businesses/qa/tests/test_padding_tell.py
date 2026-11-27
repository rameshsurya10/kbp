import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]


def run(tmp_path, md):
    p = tmp_path / "03-x.md"
    p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "padding_tell.py"), str(p)],
                        capture_output=True, text=True)
    return r.returncode, r.stdout


# The exact shape finding N-1 described: a distractor with an artificial
# trailing zero after the decimal point ("24.0") that adds no precision.
def test_padded_plain_decimal_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 18
    B. 24.0
    C. 27
    D. 30

    ### Answer key
    **Q1: A** — rationale text here.
    """)
    assert rc == 1 and "Q1" in out and "option B" in out


# A three-decimal-place currency value ("$16.250") is not natural money
# formatting (cents only go to two decimals), so the trailing zero there
# must still be flagged even though it starts with $.
def test_padded_three_decimal_currency_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. $16.250
    B. $16.80
    C. $17.50
    D. $18.90

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 1 and "option A" in out


# A one-decimal-place currency value ("$16.0") is not natural cents
# formatting either and must be flagged.
def test_padded_one_decimal_currency_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. $12
    B. $16.0
    C. $20
    D. $24

    ### Answer key
    **Q1: A** — rationale text here.
    """)
    assert rc == 1 and "option B" in out


# Ordinary two-decimal-place currency ("$16.20") is how money is always
# written and must NOT be flagged, even though it ends in a zero.
def test_natural_two_decimal_currency_passes(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. $16.20
    B. $16.80
    C. $17.50
    D. $18.90

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out


# A fraction's own decimal equivalent that happens to be exact (e.g. "0.625"
# for 5/8) is natural precision, not padding, and must not be flagged.
def test_natural_decimal_not_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 0.33 (1/3)
    B. 0.5 (1/2)
    C. 0.625 (5/8)
    D. 0.875 (7/8)

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out


# Plain integers with no decimal point at all never trigger this gate.
def test_plain_integers_not_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 84

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out
