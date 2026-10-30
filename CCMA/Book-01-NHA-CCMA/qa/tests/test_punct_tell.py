import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]


def run(tmp_path, md):
    p = tmp_path / "02-x.md"
    p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "punct_tell.py"), str(p)],
                        capture_output=True, text=True)
    return r.returncode, r.stdout


# Fix round 1, finding 1 (reviewer, task-4-review.md): Q16/Q17/Q58/Q64 each
# had the keyed option as the ONLY one of the four ending in a period, an
# answer leak spotted by the blind-solve reviewer even though the content
# itself was correct in all 105/105 items. This test reproduces that exact
# shape directly: keyed option (B) ends in a period, the other three do not.
def test_keyed_only_option_ending_in_period_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. First option
    B. Second option.
    C. Third option
    D. Fourth option

    ### Answer key
    **Q1: B** — rationale text here.
    """)
    assert rc == 1 and "Q1" in out and "ONLY option ending in" in out


# The mirror-image shape: three options end in a period and the keyed one is
# the lone holdout without one -- equally an answer leak, just in the other
# direction, and equally in scope per the fix-round instruction ("or the
# only one NOT ending in .").
def test_keyed_only_option_not_ending_in_period_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. First option.
    B. Second option
    C. Third option.
    D. Fourth option.

    ### Answer key
    **Q1: B** — rationale text here.
    """)
    assert rc == 1 and "Q1" in out and "ONLY option NOT ending in" in out


# Symmetric case: all four options share the same trailing punctuation (or
# lack of it). No option is uniquely different, so nothing should be
# flagged, whether or not any of them happen to end in a period.
def test_symmetric_punctuation_passes(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. First option.
    B. Second option.
    C. Third option.
    D. Fourth option.

    ### Answer key
    **Q1: B** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out


# A 2-2 split is not "the ONLY option" either way -- two end in a period and
# two do not, so no single option stands out as different. This must not be
# flagged even though the keyed option happens to end in a period, since it
# shares that trait with one other option.
def test_two_two_split_not_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. First option.
    B. Second option.
    C. Third option
    D. Fourth option

    ### Answer key
    **Q1: B** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out
