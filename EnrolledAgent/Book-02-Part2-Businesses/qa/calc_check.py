#!/usr/bin/env python3
"""Recompute every stated calculation. Usage: calc_check.py <file.md> [...]

Handles the forms manuscripts actually use:
    A / B = C     A x B = C     (÷ and × too)
C is accepted if it equals the true value, its floor, or its ceiling
(manuscripts legitimately write "8,200 / 30 = 273.33 -> rounded up to 274").

Chained expressions ("1,200 x 60/20 = 1,200 x 3 = 3,600") are SKIPPED, not
flagged: a sub-expression's "=" belongs to the chain, not to that operand pair.
Flagging them produced false positives on known-good text.
"""
import re, sys, math, pathlib

DIV = re.compile(r'([\d,]+(?:\.\d+)?)\s*(?:÷|/)\s*([\d,]+(?:\.\d+)?)\s*=\s*([\d,]+(?:\.\d+)?)')
MUL = re.compile(r'([\d,]+(?:\.\d+)?)\s*(?:×|\bx\b|\*)\s*([\d,]+(?:\.\d+)?)\s*=\s*([\d,]+(?:\.\d+)?)')
OPCH = set('x*/+-÷×(')

def f(s): return float(s.replace(',', ''))

def chained(txt, m):
    """True if this match sits inside a longer arithmetic chain.

    NOTE: "->" is a ROUNDING ARROW, not a trailing minus. An earlier version treated
    its "-" as an operator and silently SKIPPED every calculation written
    "2,400 / 22 = 109.09 -> rounds up to 110" - a silent loss of coverage, which is
    worse than a false positive because nothing reports it.
    """
    before = txt[max(0, m.start() - 3):m.start()].strip()
    after = txt[m.end():m.end() + 3].lstrip()
    if after.startswith(("->", "\u2192")):
        return False
    return bool(before and before[-1] in OPCH) or bool(after and after[0] in OPCH)

def main(paths):
    bad, up, down, exact, total, skipped, rounds = [], 0, 0, 0, 0, 0, 0
    for p in paths:
        name, txt = pathlib.Path(p).name, pathlib.Path(p).read_text()
        for pat, op in ((DIV, '/'), (MUL, '*')):
            for m in pat.finditer(txt):
                if chained(txt, m):
                    skipped += 1; continue
                a, b, c = m.groups()
                if op == '/' and f(b) == 0: continue
                true = f(a) / f(b) if op == '/' else f(a) * f(b)
                got, total = f(c), total + 1
                if   abs(got - true) < 0.005:  exact += 1
                elif got == math.floor(true):  down += 1
                elif got == math.ceil(true):   up += 1
                else: bad.append(f"{name}: {a} {op} {b} = {c}  (true {true:.3f})")
                # If the text states a rounding result, verify it equals ceil(quotient).
                # Occupant load always rounds UP, however small the fraction.
                tail = txt[m.end():m.end() + 90]
                r = re.search(r"(?:->|\u2192)\s*(?:rounds?\s*up\s*to\s*)?\*{0,2}([\d,]+)", tail, re.I)
                if r:
                    rounds += 1
                    stated, want = int(r.group(1).replace(",", "")), math.ceil(true - 1e-9)
                    if stated != want:
                        bad.append(f"{name}: {a} {op} {b} = {c} -> {stated}, ceil is {want}")
    print(f"calculations checked : {total}   gate >0 (a gate matching nothing is not a gate)")
    print(f"  exact as written   : {exact}")
    print(f"  shown floored      : {down}")
    print(f"  shown ceiled       : {up}")
    print(f"  chained, skipped   : {skipped}")
    print(f"  stated round-ups verified vs ceil : {rounds}")
    print(f"mismatches           : {len(bad)}   gate 0")
    for x in bad[:15]: print("   VIOLATION:", x)
    ok = (total > 0 and not bad)
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
