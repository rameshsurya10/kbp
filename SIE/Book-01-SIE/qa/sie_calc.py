#!/usr/bin/env python3
"""sie_calc.py -- recompute every SIE calculation annotation (SIE plan Task 2).

Every worked example and every calculation item carries one annotation:

    <!-- calc: <type> k=v k=v ... -> <result> -->

`->` is the result arrow (never `-->` inside the comment) and means "rounded to
the precision shown". Values may carry $, % and thousands commas. A result is
one value ("5.26%", "$53.00", "150bp", "unlimited", a date, a ranking) or, for
split / reverse_split, k=v pairs ("price=$40.00 shares=200 basis=$30.00").

Types and parameters (CONVENTIONS "Calculation annotations"):
    current_yield        coupon (annual $ interest) price                 -> %
    nominal_yield        interest par                                     -> %
    ytm_ytc_rank         price par                -> e.g. nominal<cy<ytm<ytc (direction only)
    basis_points         bp -> %   |   pct -> bp
    tax_equivalent_yield muni (%) rate (bracket %)                        -> %
    nav                  assets liabilities shares                        -> $ per share
    pop                  nav sc (sales charge % of POP)                   -> $
    sales_charge_pct     pop nav                                          -> % of POP
    breakpoint_savings   amount sc_hi sc_lo (%)                           -> $
    option_breakeven     kind=call|put strike premium                     -> $ per share
    option_max_gain      kind position=long|short strike premium [contracts=1 mult=100] -> $ | unlimited
    option_max_loss      (same)                                           -> $ | unlimited
    intrinsic_value      kind strike market                               -> $ per share
    split                ratio=new:old (new > old) price shares basis     -> price= shares= basis=
    reverse_split        ratio=new:old (new < old) price shares basis     -> price= shares= basis=
    total_return         buy sell income                                  -> %
    dividend_yield       dividend (annual) price                          -> %
    ex_date_t1           record (YYYY-MM-DD)  -> ex-date (= record date under T+1; prior business day if a weekend)
    conversion_ratio     par conv_price                                   -> shares (count)
    conversion_parity    kind=stock convertible ratio  -> $ parity price of the common (convertible / ratio)
                         kind=convertible stock ratio  -> $ parity price of the convertible (stock x ratio)

Rounding: a stated number passes when it equals the true value rounded to the
decimals written (half a unit in the last place). A % or $ result written with
fewer than PRECISION (2) decimals passes only when the true value is exact at
that precision -- "5.3%" for 5.263% is under-precise; "5%" for exactly 5% is fine.

The gate also FAILS on:
  - an unknown type, a missing parameter, or a malformed annotation (a
    "calc:" comment that does not parse);
  - a NAKED calculation item: an item whose stem uses the calc lexicon
    (LEXICON) and contains a number (after removing "T+1"-style shorthand and
    rule numbers) but whose block carries no annotation;
  - a file that holds calculation items but 0 annotations.

Usage: python3 qa/sie_calc.py manuscript/*.md
Exit 0 = PASS, 1 = FAIL.
"""
import datetime as dt
import math
import re
import sys
from pathlib import Path

PRECISION = 2                       # yields to 2 decimals, dollars to cents
ANNOT = re.compile(r"<!--\s*calc:(.*?)-->", re.S)
BODY = re.compile(r"^\s*([a-z0-9_]+)((?:\s+[a-z_]+=\S+)*)\s+->\s+(.+?)\s*$", re.S)
STEM = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$")
OPT = re.compile(r"^([A-D])\.\s+(.*)$")
LEXICON = re.compile(
    r"current yield|nominal yield|coupon yield|yield to (?:maturity|call)|\bytm\b|\bytc\b|basis points?"
    r"|tax[- ]equivalent|net asset value|\bnav\b|public offering price|\bpop\b|sales charge|breakpoint"
    r"|break-?even|maximum (?:gain|loss)|max(?:imum)? (?:gain|loss)|intrinsic value|\bsplits?\b"
    r"|total return|dividend yield|ex-?dividend|\bex-date\b"
    r"|conversion (?:ratio|price|value)|\bparity\b", re.I)
# Digits that are not calculation inputs: settlement shorthand, rule and form numbers, outline codes.
NOT_CALC_DIGITS = re.compile(
    r"\bT\s*\+\s*\d\b|\b(?:Rule|Rules|Regulation|Reg\.?|Section|Form|Series|G)-?\s*\d[\w.()-]*"
    r"|\b\d+[a-z]-\d+\b|\b\d{1,2}\.\d\.\d\b", re.I)
NUM = re.compile(r"^\$?(-?[\d,]*\.?\d+)\s*(%|bp)?$", re.I)


class CalcError(Exception):
    pass


def num(params: dict, key: str) -> float:
    if key not in params:
        raise CalcError(f"missing parameter {key!r}")
    m = NUM.match(params[key].strip())
    if not m:
        raise CalcError(f"parameter {key}={params[key]!r} is not a number")
    return float(m.group(1).replace(",", ""))


def word(params: dict, key: str, allowed: tuple) -> str:
    if key not in params:
        raise CalcError(f"missing parameter {key!r}")
    v = params[key].lower()
    if v not in allowed:
        raise CalcError(f"{key}={v!r} must be one of {allowed}")
    return v


def ratio(params: dict) -> tuple[float, float]:
    if "ratio" not in params:
        raise CalcError("missing parameter 'ratio'")
    m = re.match(r"^(\d+(?:\.\d+)?):(\d+(?:\.\d+)?)$", params["ratio"])
    if not m:
        raise CalcError(f"ratio={params['ratio']!r} must be new:old, e.g. 2:1")
    return float(m.group(1)), float(m.group(2))


# Each compute function returns ("pct"|"usd"|"bp"|"count", value), "unlimited",
# a ranking string, a date string, or a dict of named results.
def _pct(v):
    return ("pct", v)


def _usd(v):
    return ("usd", v)


def current_yield(p):
    return _pct(num(p, "coupon") / num(p, "price") * 100)


def nominal_yield(p):
    return _pct(num(p, "interest") / num(p, "par") * 100)


def ytm_ytc_rank(p):
    price, par = num(p, "price"), num(p, "par")
    if math.isclose(price, par):
        return "nominal=cy=ytm=ytc"
    return "nominal<cy<ytm<ytc" if price < par else "ytc<ytm<cy<nominal"


def basis_points(p):
    if "bp" in p:
        return _pct(num(p, "bp") / 100)
    return ("bp", num(p, "pct") * 100)


def tax_equivalent_yield(p):
    return _pct(num(p, "muni") / (1 - num(p, "rate") / 100))


def nav(p):
    return _usd((num(p, "assets") - num(p, "liabilities")) / num(p, "shares"))


def pop(p):
    return _usd(num(p, "nav") / (1 - num(p, "sc") / 100))


def sales_charge_pct(p):
    pp, n = num(p, "pop"), num(p, "nav")
    return _pct((pp - n) / pp * 100)


def breakpoint_savings(p):
    return _usd(num(p, "amount") * (num(p, "sc_hi") - num(p, "sc_lo")) / 100)


def option_breakeven(p):
    kind = word(p, "kind", ("call", "put"))
    s, prem = num(p, "strike"), num(p, "premium")
    return _usd(s + prem if kind == "call" else s - prem)


def _contract(p):
    return (num(p, "contracts") if "contracts" in p else 1) * (num(p, "mult") if "mult" in p else 100)


def option_max_gain(p):
    kind = word(p, "kind", ("call", "put"))
    pos = word(p, "position", ("long", "short"))
    s, prem, k = num(p, "strike"), num(p, "premium"), _contract(p)
    if pos == "short":
        return _usd(prem * k)
    return "unlimited" if kind == "call" else _usd((s - prem) * k)


def option_max_loss(p):
    kind = word(p, "kind", ("call", "put"))
    pos = word(p, "position", ("long", "short"))
    s, prem, k = num(p, "strike"), num(p, "premium"), _contract(p)
    if pos == "long":
        return _usd(prem * k)
    return "unlimited" if kind == "call" else _usd((s - prem) * k)


def intrinsic_value(p):
    kind = word(p, "kind", ("call", "put"))
    s, mkt = num(p, "strike"), num(p, "market")
    return _usd(max(0.0, mkt - s) if kind == "call" else max(0.0, s - mkt))


def _split(p, forward: bool):
    new, old = ratio(p)
    if forward and not new > old:
        raise CalcError(f"split ratio {p['ratio']} must be new:old with new > old (use reverse_split)")
    if not forward and not new < old:
        raise CalcError(f"reverse_split ratio {p['ratio']} must be new:old with new < old (use split)")
    f = new / old
    return {"price": _usd(num(p, "price") / f), "shares": ("count", num(p, "shares") * f),
            "basis": _usd(num(p, "basis") / f)}


def split(p):
    return _split(p, True)


def reverse_split(p):
    return _split(p, False)


def total_return(p):
    buy = num(p, "buy")
    return _pct((num(p, "sell") - buy + num(p, "income")) / buy * 100)


def dividend_yield(p):
    return _pct(num(p, "dividend") / num(p, "price") * 100)


def conversion_ratio(p):
    return ("count", num(p, "par") / num(p, "conv_price"))


def conversion_parity(p):
    kind = word(p, "kind", ("stock", "convertible"))
    if kind == "stock":
        return _usd(num(p, "convertible") / num(p, "ratio"))
    return _usd(num(p, "stock") * num(p, "ratio"))


def ex_date_t1(p):
    if "record" not in p:
        raise CalcError("missing parameter 'record'")
    try:
        d = dt.date.fromisoformat(p["record"])
    except ValueError:
        raise CalcError(f"record={p['record']!r} must be a YYYY-MM-DD date")
    # Under T+1 the ex-date is the record date, or the business day before it
    # when the record date is not a business day (investor_gov_ex_dividend.txt).
    # Weekends only: market holidays and the special rule for dividends of 25%
    # or more of the stock's value are not modeled -- do not annotate those.
    while d.weekday() >= 5:
        d -= dt.timedelta(days=1)
    return d.isoformat()


TYPES = {f.__name__: f for f in (
    current_yield, nominal_yield, ytm_ytc_rank, basis_points, tax_equivalent_yield, nav, pop,
    sales_charge_pct, breakpoint_savings, option_breakeven, option_max_gain, option_max_loss,
    intrinsic_value, split, reverse_split, total_return, dividend_yield, ex_date_t1,
    conversion_ratio, conversion_parity)}


def parse_number(s: str):
    """'$3,800' -> ('usd', 3800.0, 0); '5.26%' -> ('pct', 5.26, 2); '150bp' -> ('bp', 150.0, 0)."""
    s = s.strip()
    m = NUM.match(s)
    if not m:
        return None
    raw = m.group(1).replace(",", "")
    decimals = len(raw.split(".")[1]) if "." in raw else 0
    unit = "usd" if s.startswith("$") else ("pct" if m.group(2) == "%" else ("bp" if m.group(2) else "count"))
    return unit, float(raw), decimals


def check_value(true, stated: str) -> str | None:
    """None if `stated` matches the computed `true` value, else a reason."""
    if isinstance(true, str):
        if "<" in true or "=" in true:                            # a ranking
            canon = stated.replace(" ", "").lower()
            if ">" in canon:                                     # allow the descending form
                canon = "<".join(reversed(canon.split(">")))
            return None if canon == true else f"expected {true}"
        return None if stated.strip().lower() == true else f"expected {true}"
    unit, value = true
    got = parse_number(stated)
    if got is None:
        return f"result {stated!r} is not a number"
    g_unit, g_val, dec = got
    if g_unit != unit and not (unit == "count" and g_unit == "count"):
        return f"result {stated!r} has the wrong unit (expected {unit})"
    if abs(g_val - value) > 0.5 * 10 ** -dec + 1e-9:
        return f"expected {value:.4f}"
    if unit in ("pct", "usd") and dec < PRECISION and abs(round(value, dec) - value) > 1e-9:
        return f"under-precise: {stated!r} for {value:.4f} (write {PRECISION} decimals; precision rule)"
    return None


def evaluate(body: str) -> list[str]:
    """Problems with one annotation body ([] = PASS)."""
    m = BODY.match(body)
    if not m:
        return [f"malformed annotation: 'calc:{body.strip()}' (want: type k=v ... -> result)"]
    typ, params_s, result = m.group(1), m.group(2), m.group(3)
    if typ not in TYPES:
        return [f"unknown calc type {typ!r}"]
    params = dict(kv.split("=", 1) for kv in params_s.split())
    try:
        true = TYPES[typ](params)
    except CalcError as e:
        return [f"{typ}: {e}"]
    if isinstance(true, dict):
        stated = dict(kv.split("=", 1) for kv in result.split() if "=" in kv)
        if not stated or len(stated) != len(result.split()):
            return [f"{typ}: result must be k=v pairs from {sorted(true)}"]
        probs = []
        for k, v in stated.items():
            if k not in true:
                probs.append(f"{typ}: unknown result field {k!r}")
                continue
            why = check_value(true[k], v)
            if why:
                probs.append(f"MISMATCH {typ} {k}={v}: {why}")
        return probs
    why = check_value(true, result)
    if why:
        return [("" if why.startswith("under-precise") else "MISMATCH ") + f"{typ} -> {result}: {why}"]
    return []


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def item_blocks(text: str):
    """(q, stem + options text, block text) for every item, in file order."""
    lines = text.splitlines()
    starts = [i for i, ln in enumerate(lines) if STEM.match(ln)]
    for n, i in enumerate(starts):
        block = lines[i:starts[n + 1] if n + 1 < len(starts) else len(lines)]
        stem = STEM.match(lines[i]).group(2)
        opts = " ".join(OPT.match(ln).group(2) for ln in block if OPT.match(ln))
        yield int(STEM.match(lines[i]).group(1)), stem, opts, "\n".join(block)


def is_calc_item(stem: str) -> bool:
    return bool(LEXICON.search(stem)) and bool(re.search(r"\d", NOT_CALC_DIGITS.sub(" ", stem)))


def check_file(path: Path) -> tuple[int, int, int]:
    """Return (annotations, calc items, failures) for one file, printing findings."""
    text = path.read_text(encoding="utf-8")
    fails = 0
    annots = list(ANNOT.finditer(text))
    for m in annots:
        for prob in evaluate(m.group(1)):
            fails += 1
            print(f"{'' if prob.startswith('MISMATCH') else 'FAIL '}{prob}  ({path.name}:{line_of(text, m.start())})")
    calc_items = 0
    for q, stem, _opts, block in item_blocks(text):
        if is_calc_item(stem):
            calc_items += 1
            if not ANNOT.search(block):
                fails += 1
                print(f"NAKED {path.name} Q{q}: calculation stem with no calc annotation: {stem[:90]}")
    if calc_items and not annots:
        fails += 1
        print(f"FAIL {path.name}: {calc_items} calculation item(s) but 0 annotations")
    return len(annots), calc_items, fails


def main(argv: list[str]) -> int:
    if not argv or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0 if argv else 2
    tot_a = tot_c = tot_f = 0
    for name in argv:
        a, c, f = check_file(Path(name))
        tot_a, tot_c, tot_f = tot_a + a, tot_c + c, tot_f + f
    print(f"sie_calc: {tot_a} annotation(s) recomputed, {tot_c} calculation item(s), {tot_f} failure(s)   gate 0")
    print("RESULT: PASS" if tot_f == 0 else "RESULT: FAIL")
    return 1 if tot_f else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
