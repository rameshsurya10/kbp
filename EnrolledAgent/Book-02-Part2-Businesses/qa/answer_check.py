#!/usr/bin/env python3
"""Machine-verify keyed answers on mathematics items. Usage: answer_check.py <file.md> [...]

ASVAB Arithmetic Reasoning and Math Knowledge items are self-contained problems, so the keyed
answer is not a matter of judgement — it is computable. This gate evaluates the expression the
answer key states and confirms it equals the keyed option's value.

Roughly a third of the book becomes provably correct rather than merely reviewed. Nothing in the
CodePass titles could make that claim.

Expected format:
    **Q1.** If a truck travels 246 miles on 12 gallons, what is its average miles per gallon?

    A. 18.5
    B. 20.5
    C. 22.0
    D. 24.5

    ### Answer key
    **Q1: B** — 246 / 12 = 20.5 mpg.
"""
import re, sys, pathlib
from fractions import Fraction

STEM = re.compile(r'^\*\*Q(\d+)\.\*\*', re.M)
OPT  = re.compile(r'^([A-D])\.\s+(.*)$')
KEY  = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$', re.M)
# the computation the key states, e.g. "246 / 12 = 20.5"
# The stated RESULT may be negative. An earlier version required a non-negative result, so a key
# reading "3 * 0 - 6 = -6" matched nothing; authors then worked around it by stating a trivial
# positive step instead, and the gate "verified" that against a coincidental number in the option.
# A gate that measures the wrong quantity is worse than one that measures none.
# Every number must START with a digit: "[\d,]+" alone also matched a bare comma ("Yes, ..."),
# and val(",") raised ValueError, crashing the gate on keyed options with prose commas.
CALC = re.compile(r'(-?\d[\d,]*(?:\.\d+)?(?:\s*[-+*/x×÷^]\s*-?\d[\d,]*(?:\.\d+)?)+)\s*=\s*(-?\d[\d,]*(?:\.\d+)?)')
NUM  = re.compile(r'-?\d[\d,]*(?:\.\d+)?')

def val(s):
    return Fraction(str(s).replace(',', '').strip())

def evaluate(expr):
    e = (expr.replace(',', '').replace('×','*').replace('x','*').replace('÷','/').replace('^','**'))
    if not re.fullmatch(r'-?[\d\.\s()+\-*/]+(\*\*-?[\d\.]+)?', e):
        return None
    try:
        return Fraction(eval(e, {"__builtins__": {}}, {})).limit_denominator(10**6)
    except Exception:
        return None

def rounds_to(got, res):
    """Rounding rule (CONVENTIONS 4b, carried from SIE): a result written WITH d >= 1
    decimals passes when it equals the true value rounded to d decimals
    ("50 / 950 x 100 = 5.26"). A whole-number result must be exact, so
    "7 / 2 = 3" still fails."""
    s = res.replace(',', '').strip()
    if '.' not in s:
        return False
    d = len(s.split('.')[1])
    return abs(got - val(s)) <= Fraction(1, 2 * 10 ** d)


def parse(text):
    lines, qs = text.split('\n'), {}
    starts = [(i, m) for i, l in enumerate(lines) for m in [STEM.match(l)] if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx+1][0] if idx+1 < len(starts) else len(lines)
        opts = {}
        for l in lines[i:end]:
            o = OPT.match(l)
            if o and o.group(1) not in opts:
                opts[o.group(1)] = o.group(2).strip()
        qs[m.group(1)] = opts
    return qs, {a: (b, c) for a, b, c in KEY.findall(text)}

def main(paths):
    checked = ok = 0
    nocalc, bad = [], []
    for p in paths:
        name = pathlib.Path(p).name
        txt = pathlib.Path(p).read_text()
        qs, keys = parse(txt)
        for q, (letter, rationale) in sorted(keys.items(), key=lambda x: int(x[0])):
            opts = qs.get(q)
            if not opts or letter not in opts:
                continue
            ms = CALC.findall(rationale)
            if not ms:
                nocalc.append(f"{name}:Q{q}")
                continue
            checked += 1
            keyed_nums = [val(x) for x in NUM.findall(opts[letter])]
            errs, results = [], []
            # EVERY computation the key states must be arithmetically true. Checking only the first
            # let a key prove a trivial step ("9 / 3 = 3") while a false claim sat in the next
            # clause, unread. 30 keys stated a second computation that nothing ever evaluated.
            for expr, res in ms:
                got = evaluate(expr)
                stated = val(res) if NUM.fullmatch(res.strip()) else None
                if got is None:
                    errs.append(f"could not evaluate '{expr}'")
                elif stated is not None and got != stated and not rounds_to(got, res):
                    errs.append(f"key states {expr} = {res}, true {float(got):g}")
                else:
                    results.append(stated if stated is not None else got)
            # ...and at least one of them must land on the keyed option, or the arithmetic is true
            # but unconnected to the answer it claims to justify.
            if not errs and keyed_nums and not any(
                    abs(float(k - g)) < 1e-6 for g in results for k in keyed_nums):
                errs.append(f"no stated computation reaches option {letter} '{opts[letter][:28]}'")
            if errs:
                bad.extend(f"{name}:Q{q} {e}" for e in errs)
            else:
                ok += 1
    print(f"math items with a stated computation : {checked}   gate >0")
    print(f"  verified correct                   : {ok}")
    print(f"  MISMATCHES                         : {len(bad)}   gate 0")
    for b in bad[:12]: print("   VIOLATION:", b)
    print(f"  keyed items with no computation    : {len(nocalc)}  (non-math items; informational)")
    passed = checked > 0 and not bad
    print("RESULT:", "PASS" if passed else "FAIL")
    return 0 if passed else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
