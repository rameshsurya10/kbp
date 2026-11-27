"""Tests for qa/fig_credit_check.py.

SIE ruling (plan "Figures"): every figure in this book is original code-drawn
SVG line art. No stock, CC-licensed or AI art. So the only accepted credit
line is "*Figure: original illustration by the author.*"; any other credit
(a stock library, a CC license, OpenStax) is rejected as "not original".
"""
import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]


def run(tmp_path, md, sources):
    (tmp_path / "SOURCES.md").write_text(textwrap.dedent(sources))
    p = tmp_path / "04-x.md"; p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "fig_credit_check.py"), str(p),
                        "--sources", str(tmp_path / "SOURCES.md")], capture_output=True, text=True)
    return r.returncode, r.stdout


SRC = "| f01-yield.svg | original | F1 | n/a | author, all rights reserved | no |\n"


def test_original_svg_with_original_credit_passes(tmp_path):
    rc, out = run(tmp_path, """
    ![Figure F1. Yield and price](../figures/src/f01-yield.svg)
    *Figure: original illustration by the author.*
    """, SRC)
    assert rc == 0, out


def test_missing_credit_flagged(tmp_path):
    rc, out = run(tmp_path, """
    ![Yield](../figures/src/f01-yield.svg)

    Bond prices and yields move in opposite directions.
    """, SRC)
    assert rc == 1 and "credit" in out


def test_missing_sources_entry_flagged(tmp_path):
    rc, out = run(tmp_path, """
    ![Options](../figures/src/f02-options.svg)
    *Figure: original illustration by the author.*
    """, SRC)
    assert rc == 1 and "SOURCES" in out


def test_stock_or_cc_credit_rejected(tmp_path):
    for credit in ("*Figure: Example Stock Library, CC BY 4.0*",
                   "*Figure: OpenStax, Principles of Economics 3e, CC BY 4.0, openstax.org*"):
        rc, out = run(tmp_path, f"""
        ![Yield](../figures/src/f01-yield.svg)

        {credit}
        """, SRC)
        assert rc == 1 and "not original" in out and "missing credit line" not in out, out


def test_html_img_tag_missing_credit_flagged(tmp_path):
    rc, out = run(tmp_path, """
    <img src="../figures/src/f01-yield.svg" width="300" alt="Yield">

    Some unrelated prose that is not a credit line.
    """, SRC)
    assert rc == 1 and "credit" in out


def test_markdown_title_syntax_not_captured_as_filename(tmp_path):
    rc, out = run(tmp_path, '''
    ![Yield](../figures/src/f01-yield.svg "Yield and price")

    *Figure: original illustration by the author.*
    ''', SRC)
    assert rc == 0, out
