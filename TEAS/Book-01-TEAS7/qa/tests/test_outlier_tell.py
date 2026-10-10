import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]


def run(tmp_path, md):
    p = tmp_path / "03-x.md"
    p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "outlier_tell.py"), str(p)],
                        capture_output=True, text=True)
    return r.returncode, r.stdout


# The exact shape finding I-2 described: a distractor (D) at least 5x the
# median of the other three options, and D is never the key. This is the
# core case the gate exists to catch.
def test_large_never_keyed_distractor_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 720

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 1 and "Q1" in out and " D " in out


# The mirror-image shape: a distractor far SMALLER than the other three
# (<=1/5x the median) is just as much a positional/magnitude tell as one
# that is far larger, and must be flagged the same way.
def test_small_never_keyed_distractor_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 1
    B. 60
    C. 66
    D. 72

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 1 and "Q1" in out and " A " in out


# If the outlier-magnitude option IS the key, it is not a giveaway (a
# correct answer being unusually large or small is just the math, not a
# tell that lets a reader skip the work) and must not be flagged.
def test_outlier_that_is_the_key_not_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 720

    ### Answer key
    **Q1: D** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out


# Four options within a normal spread of each other (no option >=5x or
# <=1/5x the median of the rest) must pass cleanly regardless of which
# letter is keyed.
def test_no_outlier_passes(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 84

    ### Answer key
    **Q1: B** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out


# A ratio exactly at the 5x boundary must be flagged ("at least 5x" per the
# spec, not "more than 5x") -- an off-by-one on the comparison operator
# would silently pass the boundary case straight through.
def test_exact_5x_boundary_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 10
    B. 10
    C. 10
    D. 50

    ### Answer key
    **Q1: A** — rationale text here.
    """)
    assert rc == 1 and "Q1" in out


# A purely textual option (no leading numeric value at all, e.g. a
# lowest-terms ratio comparison) makes a magnitude comparison meaningless;
# the whole item must be skipped rather than crash or false-flag.
def test_non_numeric_options_skipped(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. blue
    B. green
    C. red
    D. yellow

    ### Answer key
    **Q1: A** — rationale text here.
    """)
    assert rc == 0 and "0 finding(s)" in out


# The key-letter distribution diagnostic must appear when (and only when)
# something was flagged, and must name the correct keyed letter.
def test_key_letter_distribution_reported_when_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 720

    ### Answer key
    **Q1: C** — rationale text here.
    """)
    assert rc == 1
    assert "key letter among" in out
    assert "C=1" in out


# Controller ruling (progress.md, Task 5 carry-forward): a TABLE-LOOKUP item
# whose four options are all values shown in a displayed table has a natural
# spread, not a tell. The per-item marker <!-- OUTLIER-OK: table-lookup -->,
# placed anywhere inside that item's block (stem line up to the next stem),
# exempts that item and only that item.
def test_exempt_table_lookup_item_skipped(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** According to the label, how many grams of fiber are in one bar?

    A. 1.5 g
    B. 9 g
    C. 4 g
    D. 29 g

    ### Answer key
    **Q1: C** — rationale text here.

    <!-- OUTLIER-OK: table-lookup -->
    """)
    assert rc == 0 and "0 finding(s)" in out
    assert "exempt" in out and "1" in out


# The marker on one item must not leak to its neighbour: an unmarked item
# with a real outlier in the same file is still flagged.
def test_non_exempt_item_still_flagged(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Table lookup stem?

    A. 1.5 g
    B. 9 g
    C. 4 g
    D. 29 g

    ### Answer key
    **Q1: C** — rationale text here.

    <!-- OUTLIER-OK: table-lookup -->

    **Q2.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 720

    ### Answer key
    **Q2: C** — rationale text here.
    """)
    assert rc == 1 and "Q2" in out and "Q1:" not in out
    assert "1 finding(s)" in out


# A marker with a different reason word is not the ruling's marker and must
# not exempt anything (the exemption is for table lookups only).
def test_marker_with_other_reason_does_not_exempt(tmp_path):
    rc, out = run(tmp_path, """
    **Q1.** Sample stem?

    A. 60
    B. 66
    C. 72
    D. 720

    ### Answer key
    **Q1: C** — rationale text here.

    <!-- OUTLIER-OK: looks-fine -->
    """)
    assert rc == 1 and "Q1" in out
