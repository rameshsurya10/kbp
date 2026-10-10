#!/usr/bin/env python3
"""Structural + gameability metrics. Usage: measure.py <file.md> [...]
Run PER FILE for run-length/window gates (see plan Task 2)."""
import re, sys, collections, pathlib

STEM = re.compile(r'^\*\*Q(\d+)\.\*\*\s*(.*)$', re.M)
KEY  = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*', re.M)
OPT  = re.compile(r'^([A-D])\.\s+(.*)$')

# Controller ruling (progress.md, fix round 2, 03-math.md): on an all-numeric
# item, character length is not a meaningful tell -- a bigger number just has
# more digits, which teaches nothing about correctness. Forcing the
# keyed-longest gate on those items first produced a magnitude tell (I-2) and
# then, when that was fixed, a padded-trailing-zero precision tell (N-1).
# So: an item is exempt from the keyed-longest length gate when ALL FOUR
# options are numeric. "Numeric" per the ruling: an optional $ or sign, a
# number (commas, decimals and fractions allowed -- including a mixed number
# or a parenthetical alternate form like "0.625 (5/8)"), then an optional
# short unit word or a %. A colon ratio ("3:4") also counts as numeric. Any
# option that is not this shape (an explanatory phrase, a category name, a
# sentence) makes the WHOLE item non-exempt, so the item still gets the full
# gate -- mixing one wordy option in with three numbers is exactly the shape
# where a length tell IS meaningful (the odd one out is a giveaway).
_NUM_UNIT = re.compile(r'^[+-]?\$?\d[\d,]*(?:\.\d+)?%?(?:/\d+)?$')
_PAREN_INNER = re.compile(r'^-?\d+(?:\.\d+)?(?:\s+\d+/\d+)?$|^-?\d+/\d+$')
_UNIT_WORD = re.compile(r'^[a-zA-Z°]+$')
_RATIO = re.compile(r'^\d+:\d+$')


def is_numeric_option(text):
    """True if `text` is a bare number/fraction/ratio, optionally with a
    leading $ or sign, a trailing % or one short unit word, and/or a
    trailing parenthetical alternate numeric form -- see the ruling above."""
    s = text.strip()
    if _RATIO.match(s):
        return True
    m = re.search(r'\s*\(([^()]*)\)\s*$', s)
    if m:
        if not _PAREN_INNER.match(m.group(1).strip()):
            return False
        s = s[:m.start()].rstrip()
    words = s.split()
    if len(words) >= 2 and _UNIT_WORD.match(words[-1]):
        candidate = ' '.join(words[:-1])
        if _NUM_UNIT.match(candidate):
            s = candidate
    return bool(_NUM_UNIT.match(s))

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

def report(paths, no_sequence_gates=False):
    tot_q = tot_key = 0
    letters = collections.Counter()
    seq, longest_hits, margin_hits, bad_opts, missing = [], 0, 0, [], []
    exempt_numeric = 0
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
            if all(is_numeric_option(v) for v in q['opts'].values()):
                exempt_numeric += 1
                continue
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
    if no_sequence_gates:
        # Reserve-pool exemption: run-length and repeated-4-window gates are skipped
        # here by request, not weakened. See qa/run_all.sh for the full rationale
        # (pigeonhole: 355-item pool has only 228 viable max-run<=2 windows, and the
        # pool is never sat by a candidate -- build_exams.py draws mock exams from it,
        # and THOSE generated exams are gated, which is where the exploit risk lives).
        print(f"max run               : {best}        gate SKIPPED (reserve pool)")
        print(f"repeated 4-windows    : {rep4}        gate SKIPPED (reserve pool)")
    else:
        print(f"max run               : {best}        gate <=2")
        print(f"repeated 4-windows    : {rep4}        gate 0")
    length_n = (n - exempt_numeric) or 1
    print(f"numeric-exempt items  : {exempt_numeric}   (all four options numeric -- length gate does not apply)")
    print(f"keyed strictly longest: {longest_hits/length_n*100:.1f}%   gate <=35%   (of {length_n} non-exempt item(s))")
    print(f"  ...at >10% margin   : {margin_hits/length_n*100:.1f}%   gate <=27%")
    print(f"options != ABCD       : {len(bad_opts)} {bad_opts[:3]}")
    print(f"missing keys          : {len(missing)} {missing[:3]}")
    seq_ok = no_sequence_gates or (best <= 2 and rep4 == 0)
    ok = (seq_ok and longest_hits/length_n*100 <= 35
          and margin_hits/length_n*100 <= 27 and not bad_opts and not missing)
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == '__main__':
    args = sys.argv[1:]
    no_seq = '--no-sequence-gates' in args
    if no_seq:
        args = [a for a in args if a != '--no-sequence-gates']
    sys.exit(report(args, no_sequence_gates=no_seq))
