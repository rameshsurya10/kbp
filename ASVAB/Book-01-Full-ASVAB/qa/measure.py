#!/usr/bin/env python3
"""Structural + gameability metrics. Usage: measure.py <file.md> [...]
Run PER FILE for run-length/window gates (see plan Task 2)."""
import re, sys, collections, pathlib

STEM = re.compile(r'^\*\*Q(\d+)\.\*\*\s*(.*)$', re.M)
KEY  = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*', re.M)
OPT  = re.compile(r'^([A-D])\.\s+(.*)$')

def parse(text):
    qs, lines = {}, text.split('\n')
    starts = [(i, m) for i, l in enumerate(lines) for m in [STEM.match(l)] if m]
    for idx, (i, m) in enumerate(starts):
        end = starts[idx+1][0] if idx+1 < len(starts) else len(lines)
        opts, cur = {}, None
        for l in lines[i:end]:
            o = OPT.match(l)
            if o:
                cur = o.group(1)
                if cur not in opts:
                    opts[cur] = o.group(2).strip()
                else:
                    cur = None
            elif cur and l.strip() and not l.lstrip().startswith(('**', '#', '|', '>')):
                # a wrapped continuation of the current option: join it, or every length
                # metric is computed on a truncated string
                opts[cur] += ' ' + l.strip()
            elif not l.strip():
                cur = None
        qs[int(m.group(1))] = {'stem': m.group(2).strip(), 'opts': opts}
    return qs, {int(a): b for a, b in KEY.findall(text)}

def report(paths):
    tot_q = tot_key = 0
    letters = collections.Counter()
    seq, longest_hits, margin_hits, bad_opts, missing = [], 0, 0, [], []
    for p in paths:
        t = pathlib.Path(p).read_text()
        qs, keys = parse(t)
        tot_q += len(qs); tot_key += len(keys)
        for n, q in sorted(qs.items()):
            if set(q['opts']) != set('ABCD'):
                bad_opts.append(f"{pathlib.Path(p).name}:Q{n}"); continue
            k = keys.get(n)
            if not k:
                missing.append(f"{pathlib.Path(p).name}:Q{n}"); continue
            letters[k] += 1; seq.append(k)
            L = {l: len(v) for l, v in q['opts'].items()}
            if L[k] == max(L.values()):
                longest_hits += 1
                others = max(v for l, v in L.items() if l != k)
                if others and (L[k] - others) / others > 0.10:
                    margin_hits += 1
    run = best = 1
    for a, b in zip(seq, seq[1:]):
        run = run + 1 if a == b else 1
        best = max(best, run)
    wins = collections.Counter(tuple(seq[i:i+4]) for i in range(len(seq)-3))
    rep4 = sum(1 for _, c in wins.items() if c > 1)
    n = sum(letters.values()) or 1
    print(f"stems={tot_q} keys={tot_key} scored={n}")
    print("letters: " + "  ".join(f"{l}={letters[l]} ({letters[l]/n*100:.1f}%)" for l in 'ABCD'))
    print(f"max run               : {best}        gate <=2")
    print(f"repeated 4-windows    : {rep4}        gate 0")
    print(f"keyed strictly longest: {longest_hits/n*100:.1f}%   gate <=35%")
    print(f"  ...at >10% margin   : {margin_hits/n*100:.1f}%   gate <=27%")
    print(f"options != ABCD       : {len(bad_opts)} {bad_opts[:3]}")
    print(f"missing keys          : {len(missing)} {missing[:3]}")
    ok = (best <= 2 and rep4 == 0 and longest_hits/n*100 <= 35
          and margin_hits/n*100 <= 27 and not bad_opts and not missing)
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(report(sys.argv[1:]))
