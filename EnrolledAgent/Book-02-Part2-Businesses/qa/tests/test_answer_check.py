"""Tests for qa/answer_check.py rounding (ported from SIE Task 2; found while checking the
ITEM-FORMAT worked example).

SIE yields are rounded to 2 decimals (CONVENTIONS 4b). The gate used to demand
exact equality, so a correct "50 / 950 x 100 = 5.26" could never pass. Now a
stated result written WITH decimals passes when it equals the true value
rounded to those decimals; a whole-number result must still be exact (so
"7 / 2 = 3" stays a failure). Percent keys are written "A / B x 100 = C";
"1.20 / 40 = 3.00" (a ratio claimed as a percent) fails.
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "answer_check.py"


def run(tmp_path, rationale, opts=("4.74%", "5.00%", "5.26%", "5.50%"), key="C"):
    text = ("**Q1.** A bond pays $50 a year and trades at $950. What is its current yield?\n\n"
            + "\n".join(f"{L}. {o}" for L, o in zip("ABCD", opts))
            + f"\n\n### Answer key\n**Q1: {key}** — Correct: {rationale} Why not the others: A x; B y; D z.\n")
    p = tmp_path / "12-trading-settlement.md"
    p.write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_rounded_percent_within_stated_decimals_passes(tmp_path):
    rc, out = run(tmp_path, "50 / 950 x 100 = 5.26, so the yield is 5.26%.")
    assert rc == 0, out


def test_rounded_wrong_way_fails(tmp_path):
    rc, out = run(tmp_path, "50 / 950 x 100 = 5.27, so the yield is 5.27%.",
                  opts=("4.74%", "5.00%", "5.27%", "5.50%"))
    assert rc == 1, out


def test_whole_number_result_must_be_exact(tmp_path):
    rc, out = run(tmp_path, "7 / 2 = 3 shares.", opts=("2", "3", "4", "5"), key="B")
    assert rc == 1, out


def test_ratio_written_as_percent_fails(tmp_path):
    rc, out = run(tmp_path, "1.20 / 40 = 3.00, so 3.00%.", opts=("0.75%", "1.20%", "3.00%", "30.00%"))
    assert rc == 1, out


def test_exact_percent_form_passes(tmp_path):
    rc, out = run(tmp_path, "1.20 / 40 x 100 = 3.00, so the yield is 3.00%.",
                  opts=("0.75%", "1.20%", "3.00%", "30.00%"))
    assert rc == 0, out


def test_rounded_result_must_still_reach_the_key(tmp_path):
    rc, out = run(tmp_path, "50 / 950 x 100 = 5.26, so the yield is 5.26%.", key="D")
    assert rc == 1 and "no stated computation reaches" in out, out
