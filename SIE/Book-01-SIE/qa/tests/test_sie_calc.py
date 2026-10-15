"""Tests for qa/sie_calc.py (SIE plan Task 2 Step 1; written before the tool).

Grammar under test (CONVENTIONS "Calculation annotations"):

    <!-- calc: <type> k=v k=v ... -> <result> -->

`->` is the result arrow and means "rounded to the precision shown". A result
is accepted when it equals the true value rounded to the number of decimals
written; a % or $ result written with fewer than 2 decimals is accepted only
when the true value is exact at that precision (5.3% for 5.263% is
under-precise and FAILS). The gate also FAILS:
  - any wrong result, unknown type, missing parameter or malformed annotation;
  - a file that holds calculation items but 0 annotations;
  - a "naked" calculation item: a stem that uses the calc lexicon ("current
    yield", "breakeven", ...) with digits in it and no annotation in the item.
"""
import pathlib
import subprocess
import sys

import pytest

TOOL = pathlib.Path(__file__).resolve().parents[1] / "sie_calc.py"
sys.path.insert(0, str(TOOL.parent))


def run(tmp_path, text, name="06-debt-1.md"):
    p = tmp_path / name
    p.write_text(text)
    r = subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def ann(body):
    return f"Worked example.\n\n<!-- calc: {body} -->\n"


# (passing annotation, failing annotation) per type -- plan Step 1 fixtures first
PAIRS = [
    ("current_yield coupon=50 price=950 -> 5.26%", "current_yield coupon=50 price=950 -> 5.00%"),
    ("tax_equivalent_yield muni=3.5 rate=24 -> 4.61%", "tax_equivalent_yield muni=3.5 rate=24 -> 4.40%"),
    ("pop nav=19.00 sc=5 -> $20.00", "pop nav=19.00 sc=5 -> $19.95"),
    ("sales_charge_pct pop=20.00 nav=19.00 -> 5.00%", "sales_charge_pct pop=20.00 nav=19.00 -> 5.26%"),
    ("option_breakeven kind=call strike=50 premium=3 -> $53.00", "option_breakeven kind=call strike=50 premium=3 -> $47.00"),
    ("option_breakeven kind=put strike=50 premium=3 -> $47.00", "option_breakeven kind=put strike=50 premium=3 -> $53.00"),
    ("option_max_gain kind=put position=long strike=40 premium=2 -> $3,800", "option_max_gain kind=put position=long strike=40 premium=2 -> $4,000"),
    ("option_max_gain kind=call position=long strike=40 premium=2 -> unlimited", "option_max_gain kind=call position=long strike=40 premium=2 -> $200"),
    ("option_max_loss kind=call position=long strike=40 premium=2 -> $200", "option_max_loss kind=call position=long strike=40 premium=2 -> unlimited"),
    ("option_max_loss kind=call position=short strike=40 premium=2 -> unlimited", "option_max_loss kind=call position=short strike=40 premium=2 -> $200"),
    ("intrinsic_value kind=call strike=40 market=43.50 -> $3.50", "intrinsic_value kind=call strike=40 market=43.50 -> $0"),
    ("intrinsic_value kind=put strike=40 market=43.50 -> $0", "intrinsic_value kind=put strike=40 market=43.50 -> $3.50"),
    ("split ratio=2:1 price=80 shares=100 basis=60 -> price=$40.00 shares=200 basis=$30.00",
     "split ratio=2:1 price=80 shares=100 basis=60 -> price=$40.00 shares=200 basis=$60.00"),
    ("reverse_split ratio=1:4 price=2.50 shares=400 basis=3 -> price=$10.00 shares=100 basis=$12.00",
     "reverse_split ratio=1:4 price=2.50 shares=400 basis=3 -> price=$10.00 shares=1600 basis=$12.00"),
    ("basis_points bp=25 -> 0.25%", "basis_points bp=25 -> 2.50%"),
    ("basis_points pct=1.5 -> 150bp", "basis_points pct=1.5 -> 15bp"),
    ("total_return buy=40 sell=44 income=1 -> 12.50%", "total_return buy=40 sell=44 income=1 -> 10.00%"),
    ("nominal_yield interest=45 par=1000 -> 4.50%", "nominal_yield interest=45 par=1000 -> 4.74%"),
    ("dividend_yield dividend=1.20 price=48 -> 2.50%", "dividend_yield dividend=1.20 price=48 -> 2.40%"),
    ("nav assets=10,500,000 liabilities=500,000 shares=1,000,000 -> $10.00", "nav assets=10,500,000 liabilities=500,000 shares=1,000,000 -> $10.50"),
    ("breakpoint_savings amount=50000 sc_hi=5.75 sc_lo=4.50 -> $625.00", "breakpoint_savings amount=50000 sc_hi=5.75 sc_lo=4.50 -> $575.00"),
    ("ytm_ytc_rank price=950 par=1000 -> nominal<cy<ytm<ytc", "ytm_ytc_rank price=950 par=1000 -> ytc<ytm<cy<nominal"),
    ("ytm_ytc_rank price=1040 par=1000 -> ytc<ytm<cy<nominal", "ytm_ytc_rank price=1040 par=1000 -> nominal<cy<ytm<ytc"),
    ("ex_date_t1 record=2026-11-12 -> 2026-11-12", "ex_date_t1 record=2026-11-12 -> 2026-11-11"),
    # SIE Task 7 (Ch5 equity): convertible preferred / bonds
    ("conversion_ratio par=100 conv_price=25 -> 4", "conversion_ratio par=100 conv_price=25 -> 5"),
    ("conversion_ratio par=1000 conv_price=40 -> 25", "conversion_ratio par=1000 conv_price=40 -> 40"),
    ("conversion_parity kind=stock convertible=1100 ratio=25 -> $44.00", "conversion_parity kind=stock convertible=1100 ratio=25 -> $40.00"),
    ("conversion_parity kind=convertible stock=30 ratio=4 -> $120.00", "conversion_parity kind=convertible stock=30 ratio=4 -> $100.00"),
]


@pytest.mark.parametrize("good,bad", PAIRS, ids=[p[0].split()[0] + "-" + str(i) for i, p in enumerate(PAIRS)])
def test_each_type_passes_and_fails(tmp_path, good, bad):
    rc, out = run(tmp_path, ann(good))
    assert rc == 0, out
    rc, out = run(tmp_path, ann(bad))
    assert rc == 1 and "MISMATCH" in out, out


def test_every_plan_type_is_implemented():
    import sie_calc
    plan_types = {"current_yield", "nominal_yield", "ytm_ytc_rank", "basis_points", "tax_equivalent_yield",
                  "nav", "pop", "sales_charge_pct", "breakpoint_savings", "option_breakeven",
                  "option_max_gain", "option_max_loss", "intrinsic_value", "split", "reverse_split",
                  "total_return", "dividend_yield", "ex_date_t1"}
    assert plan_types <= set(sie_calc.TYPES)
    tested = {g.split()[0] for g, _ in PAIRS}
    assert plan_types <= tested


def test_rounding_within_stated_precision(tmp_path):
    # 3.5 / 0.76 = 4.6053 -> 4.61 (2 dp) and 4.605 (3 dp) both pass
    assert run(tmp_path, ann("tax_equivalent_yield muni=3.5 rate=24 -> 4.605%"))[0] == 0
    assert run(tmp_path, ann("tax_equivalent_yield muni=3.5 rate=24 -> 4.61%"))[0] == 0
    # rounding the wrong way fails
    assert run(tmp_path, ann("tax_equivalent_yield muni=3.5 rate=24 -> 4.60%"))[0] == 1


def test_under_precise_percent_fails(tmp_path):
    rc, out = run(tmp_path, ann("current_yield coupon=50 price=950 -> 5.3%"))
    assert rc == 1 and "precision" in out.lower(), out


def test_exact_value_may_drop_decimals(tmp_path):
    assert run(tmp_path, ann("current_yield coupon=50 price=1000 -> 5%"))[0] == 0
    assert run(tmp_path, ann("basis_points bp=25 -> 0.25%"))[0] == 0


def test_unknown_type_fails(tmp_path):
    rc, out = run(tmp_path, ann("magic_yield a=1 -> 2%"))
    assert rc == 1 and "magic_yield" in out, out


def test_missing_parameter_fails(tmp_path):
    rc, out = run(tmp_path, ann("current_yield coupon=50 -> 5.26%"))
    assert rc == 1 and "price" in out, out


def test_malformed_annotation_fails(tmp_path):
    rc, out = run(tmp_path, "Example.\n\n<!-- calc: current_yield coupon=50 price=950 5.26% -->\n")
    assert rc == 1 and "malformed" in out.lower(), out


ITEM = """**Q{q}.** {stem}

A. 4.74%
B. 5.00%
C. 5.26%
D. 5.50%

### Answer key
**Q{q}: C** — Correct: 50 / 950 x 100 = 5.26, so the yield is 5.26%. Why not the others: A uses the wrong base; B is the nominal yield; D adds a point.

{ann}<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

"""
CY_STEM = "A bond with a 5% coupon trades at $950. What is its current yield?"


def test_calc_item_with_annotation_passes(tmp_path):
    text = ITEM.format(q=1, stem=CY_STEM, ann="<!-- calc: current_yield coupon=50 price=950 -> 5.26% -->\n")
    rc, out = run(tmp_path, text, "12-trading-settlement.md")
    assert rc == 0, out


def test_file_with_calc_items_but_zero_annotations_fails(tmp_path):
    rc, out = run(tmp_path, ITEM.format(q=1, stem=CY_STEM, ann=""), "12-trading-settlement.md")
    assert rc == 1 and "0 annotations" in out, out


def test_naked_calc_item_fails_even_when_file_has_other_annotations(tmp_path):
    good = ITEM.format(q=1, stem=CY_STEM, ann="<!-- calc: current_yield coupon=50 price=950 -> 5.26% -->\n")
    naked = ITEM.format(q=2, stem="A bond with a 5% coupon trades at $950. Find the current yield.", ann="")
    rc, out = run(tmp_path, good + naked, "12-trading-settlement.md")
    assert rc == 1 and "NAKED" in out and "Q2" in out and "Q1" not in out.split("NAKED")[1], out


def test_lexicon_without_digits_is_not_a_calc_item(tmp_path):
    text = ITEM.format(q=1, stem="Which statement about current yield is accurate?", ann="")
    rc, out = run(tmp_path, text, "06-debt-1.md")
    assert rc == 0, out


def test_settlement_shorthand_alone_is_not_a_calc_item(tmp_path):
    # "T+1" and rule numbers are not calculation digits
    text = ITEM.format(q=1, stem="Under T+1 and Rule 15c6-1, which statement about the ex-dividend date is accurate?", ann="")
    rc, out = run(tmp_path, text, "12-trading-settlement.md")
    assert rc == 0, out


def test_wrong_result_inside_an_item_fails(tmp_path):
    text = ITEM.format(q=4, stem=CY_STEM, ann="<!-- calc: current_yield coupon=50 price=950 -> 5.50% -->\n")
    rc, out = run(tmp_path, text, "12-trading-settlement.md")
    assert rc == 1 and "MISMATCH" in out and "12-trading-settlement.md" in out, out


def test_no_calc_content_passes_and_reports_zero(tmp_path):
    rc, out = run(tmp_path, "# Chapter 2\n\nPlain teaching.\n", "02-regulators-participants.md")
    assert rc == 0 and "0 annotation" in out, out


def test_multiple_files_and_summary(tmp_path):
    a = tmp_path / "06-debt-1.md"
    b = tmp_path / "08-options.md"
    a.write_text(ann("current_yield coupon=50 price=950 -> 5.26%"))
    b.write_text(ann("option_breakeven kind=call strike=50 premium=3 -> $53.00"))
    r = subprocess.run([sys.executable, str(TOOL), str(a), str(b)], capture_output=True, text=True)
    assert r.returncode == 0 and "2 annotation" in r.stdout, r.stdout


def test_ex_date_weekend_record_date_is_prior_business_day(tmp_path):
    # investor_gov_ex_dividend.txt: record date Sunday Mar 15, 2026 -> ex-date Friday Mar 13, 2026
    assert run(tmp_path, ann("ex_date_t1 record=2026-03-15 -> 2026-03-13"))[0] == 0
    assert run(tmp_path, ann("ex_date_t1 record=2026-03-15 -> 2026-03-15"))[0] == 1
    # weekday record date: ex-date is the record date itself (Mon Mar 16, 2026)
    assert run(tmp_path, ann("ex_date_t1 record=2026-03-16 -> 2026-03-16"))[0] == 0


def test_conversion_parity_missing_side_fails(tmp_path):
    # kind=stock needs the convertible's price; kind=convertible needs the stock price
    rc, out = run(tmp_path, ann("conversion_parity kind=stock stock=30 ratio=4 -> $7.50"))
    assert rc == 1 and "convertible" in out, out


def test_conversion_stem_is_a_calc_item(tmp_path):
    stem = "A preferred share with a $100 par value converts at $25. What is its conversion ratio?"
    text = ITEM.format(q=1, stem=stem, ann="")
    rc, out = run(tmp_path, text, "05-equity.md")
    assert rc == 1 and "NAKED" in out, out
    stem2 = "A convertible preferred trades at $120 and converts into 4 shares. What is the parity price of the common?"
    rc, out = run(tmp_path, ITEM.format(q=1, stem=stem2, ann=""), "05-equity.md")
    assert rc == 1 and "NAKED" in out, out
