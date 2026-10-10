#!/usr/bin/env python3
"""Absolute-word rate, keyed vs distractor. Gate: |keyed% - distractor%| <= 8 points."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from measure import parse
ABS = re.compile(r'\b(always|never|only|all|none|every|must never|cannot ever)\b', re.I)
k = d = kn = dn = 0
for p in sys.argv[1:]:
    qs, keys = parse(pathlib.Path(p).read_text())
    for n, q in qs.items():
        key = keys.get(n)
        for L, txt in q['opts'].items():
            hit = 1 if ABS.search(txt) else 0
            if L == key: k += hit; kn += 1
            else:        d += hit; dn += 1
kp, dp = k / max(1, kn) * 100, d / max(1, dn) * 100
print(f"absolutes — keyed {kp:.1f}%  distractor {dp:.1f}%  gap {kp-dp:+.1f}pts   gate |gap|<=8")
ok = abs(kp - dp) <= 8
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
