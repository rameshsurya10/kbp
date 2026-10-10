#!/usr/bin/env python3
"""cross_dupe.py -- flags duplicate and near-duplicate ITEMS across every
manuscript file, including the files intra_overlap.py deliberately skips
(the mixed review and the practice tests, which are exactly where a copied
item would slip through).

Why this exists (Task 9 review, finding I1): Chapter 7 Q13 was a paraphrase
of Chapter 5 Q28 -- the same red x white -> pink cross, the same question and
the same four options. intra_overlap.py excludes mixed-review/practice-test
files by design (they re-cover teaching material), so nothing caught it.
This gate compares ITEMS, not whole chapters, so re-covering a topic is fine
but re-using an item is not.

Fingerprint per item: the stem plus its four options SORTED (so a reshuffled
copy still matches), lowercased, punctuation stripped. Similarity: Jaccard
index over word 3-shingles of that fingerprint.

  - EXACT        : identical fingerprints                          -> flagged
  - NEAR (same answer) : the keyed option's text is identical AND
                   Jaccard >= SAME_KEY_THRESHOLD (0.20)            -> flagged
  - NEAR (any)   : Jaccard >= ANY_THRESHOLD (0.50) AND the stems alone
                   have Jaccard >= STEM_THRESHOLD (0.70), whatever the key
                   -> flagged (a copy whose answer was edited keeps its stem)

Why the keyed answer matters: a duplicate item tests the same fact and lands
on the same answer. Two legitimately different items can share a lot of text
-- e.g. Ch5 Q58/Q59 ask for the independent and then the dependent variable of
one experiment over the same four options (Jaccard 0.38) -- but they have
different correct answers. Plain Jaccard cannot separate that pair from the
I1 copy (0.29), so the same-answer condition is what makes the gate precise.

Threshold calibration (measured on this book at Task 9 fix round 1, all 500
items, 124,750 pairs):
  - I1 copy (Ch7 Q13 vs Ch5 Q28, same key "Incomplete dominance"): 0.29
  - highest OTHER same-key pair: 0.14 (Ch3 Q78 vs Q84, two different
    geometry problems that both come to 36)
  - highest pair of any kind after the fix: 0.38 (Ch5 Q58/Q59, above)
So 0.20 (same key) sits between 0.14 and 0.29. The any-key rule also needs
near-identical stems: an IV/DV pair that uses the SAME four options differs
only in one stem word (stem Jaccard 0.45) and must pass, while a copy whose
answer was edited keeps its stem (stem Jaccard ~1.0) and must fail.

Two further rules (Task 9 fix round 2, task-9-rereview.md) target copies
that change the NUMBERS:

  - NUMBER-SWAP : every number in the stem and options is masked to one
                  token ("125" and "3.5" both become num). Flag when
                    masked-stem Jaccard    >= MASK_STEM_THRESHOLD (0.90)
                    masked-options Jaccard >= MASK_OPT_THRESHOLD  (0.90)
                    the stem has >= MIN_SCENARIO_WORDS (6) non-number words
                  whatever the answer.
  - SAME NUMBERS, SAME ANSWER : the multiset of numbers in stem + options
                  is identical (at least MIN_NUMBERS = 4 of them) and the
                  keyed text is the same -- a reworded copy that kept every
                  number, which the Jaccard rules can miss when the rewording
                  is heavy.

Why the masked-stem rule needs the two extra conditions (measured on this
book, 500 items): the masked-stem condition ALONE flagged 72 real pairs, none
of them copies --
  - 49 generic stem frames whose content lives in the passage or in the
    options ("Which sentence is punctuated correctly?" x21 pairs, "What is
    the primary purpose of this passage?" x10, ...). Their masked options are
    different sentences, so the masked-options condition clears them.
  - 23 bare-drill pairs ("What is 3/8 + 1/4?" vs "What is 5/6 - 1/3?",
    "Solve for x: 3x = 36." vs "Solve for x: 2x + 3x = 45.", "Find the mean
    of: ..."). Masking erases the numbers, and normalization erases the
    operators, so the stems look identical and all-numeric options mask
    identically too. In a bare drill the numbers ARE the question, so a
    different set of numbers is a different item, not a copy. The scenario
    floor clears them: a drill frame has 2-4 non-number words ("what is",
    "solve for x", "find the mean of"), while a worded problem such as the
    pump-rate item has 14+.
Probe results (the reviewer's 3 sets, rebuilt in the tests): each (d)
number-swap scores masked-stem 1.00 and masked-options 1.00 and is flagged;
each (c) different-quantity variant scores masked-stem 0.50-0.71 and is not.
Book result with every rule on: 0 findings.

A pair is compared across files AND within one file (two copies of an item
inside a single chapter are just as bad).

Usage: cross_dupe.py [--top N] [--also DIR ...] <file.md | dir> [...]
Gate: 0 findings.

--also DIR (repeatable; NO-TEAS-REUSE rule): cross-book mode. Every item in
the named files is compared, with every rule above, against every item in
DIR (e.g. ../../TEAS/Book-01-TEAS7/manuscript). Only this-book x DIR pairs
are compared -- never DIR x DIR (another book's own duplicates are not this
book's gate) and not this-book x this-book (the plain run covers that).
"""
import re, sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from measure import parse

SAME_KEY_THRESHOLD = 0.20
ANY_THRESHOLD = 0.50
STEM_THRESHOLD = 0.70
MASK_STEM_THRESHOLD = 0.90
MASK_OPT_THRESHOLD = 0.90
MIN_SCENARIO_WORDS = 6
MIN_NUMBERS = 4
NUMBER = re.compile(r'\d[\d,]*(?:\.\d+)?')


def norm_words(text):
    return re.sub(r'[^a-z0-9 ]+', ' ', text.lower()).split()


def masked_words(text):
    """Normalized words with every number replaced by the single token num."""
    return norm_words(NUMBER.sub(' num ', text))


def numbers_of(item):
    """Sorted list of every number in the stem and the options."""
    text = item['stem'] + ' ' + ' '.join(item['opts'].values())
    return sorted(m.group(0).replace(',', '') for m in NUMBER.finditer(text))


def fingerprint(item):
    """Normalized word list: stem, then the four options sorted."""
    opts = sorted(' '.join(norm_words(v)) for v in item['opts'].values())
    return norm_words(item['stem']) + ' '.join(opts).split()


def shingles(words, n=3):
    if len(words) < n:
        return {tuple(words)} if words else set()
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def collect(args):
    paths = []
    for a in args:
        p = pathlib.Path(a)
        paths.extend(sorted(p.glob('*.md')) if p.is_dir() else [p])
    items = []
    for p in paths:
        qs, keys = parse(p.read_text())
        for n, q in sorted(qs.items()):
            if not q['opts']:
                continue
            fp = fingerprint(q)
            key = keys.get(n)
            key_text = ' '.join(norm_words(q['opts'][key])) if key in q['opts'] else None
            mstem = masked_words(q['stem'])
            mopts = [w for v in sorted(' '.join(masked_words(v)) for v in q['opts'].values())
                     for w in v.split()]
            items.append((f"{p.name}:Q{n}", ' '.join(fp), shingles(fp), key_text,
                          shingles(norm_words(q['stem'])),
                          shingles(mstem), shingles(mopts),
                          sum(1 for w in mstem if w != 'num'), numbers_of(q)))
    return items


def classify(A, B):
    """Return (finding or None, jaccard, same_key) for one pair of items."""
    ia, fa, sa, ka, ta, msa, moa, wa, na = A
    ib, fb, sb, kb, tb, msb, mob, wb, nb = B
    if fa == fb:
        return f"EXACT  {ia} <-> {ib}", 1.0, ka is not None and ka == kb
    j = jaccard(sa, sb)
    same_key = ka is not None and ka == kb
    if j >= ANY_THRESHOLD and jaccard(ta, tb) >= STEM_THRESHOLD:
        return f"NEAR {j:.2f}  {ia} <-> {ib}", j, same_key
    if same_key and j >= SAME_KEY_THRESHOLD:
        return f"NEAR {j:.2f} (same keyed answer)  {ia} <-> {ib}", j, same_key
    if (min(wa, wb) >= MIN_SCENARIO_WORDS
            and jaccard(msa, msb) >= MASK_STEM_THRESHOLD
            and jaccard(moa, mob) >= MASK_OPT_THRESHOLD):
        return (f"NUMBER-SWAP (masked stem {jaccard(msa, msb):.2f}, "
                f"masked options {jaccard(moa, mob):.2f})  {ia} <-> {ib}"), j, same_key
    if same_key and len(na) >= MIN_NUMBERS and na == nb:
        return f"SAME NUMBERS AND ANSWER  {ia} <-> {ib}", j, same_key
    return None, j, same_key


def main(argv):
    top, args, also = 0, [], []
    it = iter(argv)
    for a in it:
        if a == '--top':
            top = int(next(it))
        elif a == '--also':
            also.append(next(it))
        else:
            args.append(a)
    items = collect(args or ['manuscript'])
    if also:
        # Cross-book mode: this book's items against another book's items only.
        # Within-book pairs are the plain run's job; the other book's own pairs
        # are never compared.
        for d in also:
            if not pathlib.Path(d).exists():
                raise SystemExit(f"cross_dupe: --also path not found: {d}")
        others = collect(also)
        tag = lambda x: (f"[also] {x[0]}",) + x[1:]
        pairs = [(a, tag(b)) for a, b in itertools.product(items, others)]
        n_pairs = len(items) * len(others)
        enough = len(items) >= 1 and len(others) >= 1
        gate = f"gate >=1 each side; also-corpus items: {len(others)}"
    else:
        pairs = itertools.combinations(items, 2)
        n_pairs = len(items) * (len(items) - 1) // 2
        enough = len(items) > 1
        gate = "gate >1"
    bad, scored = [], []
    for A, B in pairs:
        finding, j, same_key = classify(A, B)
        if top and not (finding or '').startswith('EXACT'):
            scored.append((j, A[0], B[0], same_key))
        if finding:
            bad.append(finding)
    print(f"items fingerprinted : {len(items)}   {gate}")
    print(f"pairs compared      : {n_pairs}")
    if top:
        for j, a, b, sk in sorted(scored, reverse=True)[:top]:
            print(f"   top {j:.2f}{' same-key' if sk else ''}  {a} <-> {b}")
    for b in bad:
        print("   DUPLICATE:", b)
    print(f"cross_dupe: {len(bad)} finding(s)   thresholds: same-key {SAME_KEY_THRESHOLD}, any {ANY_THRESHOLD} with stem {STEM_THRESHOLD}, "
          f"number-swap masked stem/options {MASK_STEM_THRESHOLD}/{MASK_OPT_THRESHOLD} (stem >= {MIN_SCENARIO_WORDS} words)")
    ok = enough and not bad
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
