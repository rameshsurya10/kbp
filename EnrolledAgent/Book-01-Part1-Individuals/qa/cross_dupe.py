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

--also DIR (repeatable; NO-SIBLING-REUSE rule): cross-book mode. Every item in
the named files is compared, with every rule above, against every item in
each DIR (EA1-2026: none yet -- Parts 2 and 3 are planned; earlier note: the pen name Cole
Brandt is shared with the welding / pressure-vessel inspection books, a
different field, so run_all.sh passes no --also). Only
this-book x DIR pairs are compared -- never DIR x DIR, including across two
--also dirs (another book's own duplicates are not this book's gate), and not
this-book x this-book (the plain run covers that).

Silent-pass trap (lesson from the clone source): the item count of EACH --also dir is
printed, and a dir that parses 0 items FAILS the run -- comparing against
nothing must never read as "0 findings".

Item parsing (lesson from the clone source): items are read in file order by
parse_items(), not by measure.parse() (a dict keyed by question number).
A reference book may put several tests in one file, each numbered from Q1,
plus drill items labelled A1/B1; the dict silently kept only the last item of
each number, dropping 270 of one book's 1,114 items. parse_items() starts a new
segment whenever a label's number restarts (labels "file#2:Q1" etc.) and
assigns each "**Q1: B**" key to the segment open at that point.
"""
import re, sys, pathlib, itertools

SAME_KEY_THRESHOLD = 0.20
ANY_THRESHOLD = 0.50
STEM_THRESHOLD = 0.70
MASK_STEM_THRESHOLD = 0.90
MASK_OPT_THRESHOLD = 0.90
MIN_SCENARIO_WORDS = 6
MIN_NUMBERS = 4
NUMBER = re.compile(r'\d[\d,]*(?:\.\d+)?')


ITEM_STEM = re.compile(r'^\*\*([A-Z])(\d+)\.\*\*\s*(.*)$')
ITEM_KEY = re.compile(r'^\*\*([A-Z])(\d+):\s*([A-D])\*\*')
ITEM_OPT = re.compile(r'^([A-D])\.\s+(.*)$')


def parse_items(text):
    """Every item in file order: list of dicts {label, stem, opts, key}.

    A stem is "**Xn.**" with X a capital letter (Q for this book; some
    reference books' drill kits also use A/B). Segment numbering restarts per letter whenever n is not
    greater than the previous n of that letter. A key line "**Xn: L**" belongs
    to the segment of letter X open at that line. Option parsing follows
    measure.parse(): first A-D line wins, wrapped continuation lines join.
    """
    lines = text.split('\n')
    seg, last = {}, {}
    stems = []                      # (line index, letter, number, segment, stem text)
    keys = {}                       # (letter, segment, number) -> key letter
    for i, l in enumerate(lines):
        m = ITEM_STEM.match(l)
        if m:
            x, n = m.group(1), int(m.group(2))
            if x in last and n <= last[x]:
                seg[x] = seg.get(x, 0) + 1
            last[x] = n
            stems.append((i, x, n, seg.get(x, 0), m.group(3).strip()))
            continue
        k = ITEM_KEY.match(l)
        if k:
            x, n = k.group(1), int(k.group(2))
            keys.setdefault((x, seg.get(x, 0), n), k.group(3))
    items = []
    for idx, (i, x, n, sg, stem) in enumerate(stems):
        end = stems[idx + 1][0] if idx + 1 < len(stems) else len(lines)
        opts, cur = {}, None
        for l in lines[i + 1:end]:
            o = ITEM_OPT.match(l)
            if o:
                cur = o.group(1)
                if cur not in opts:
                    opts[cur] = o.group(2).strip()
                else:
                    cur = None
            elif cur and l.strip() and not l.lstrip().startswith(('**', '#', '|', '>')):
                opts[cur] += ' ' + l.strip()
            elif not l.strip():
                cur = None
        items.append({'label': (f"#{sg + 1}:" if sg else ":") + f"{x}{n}",
                      'stem': stem, 'opts': opts, 'key': keys.get((x, sg, n))})
    return items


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
        for q in parse_items(p.read_text()):
            if not q['opts']:
                continue
            fp = fingerprint(q)
            key = q['key']
            key_text = ' '.join(norm_words(q['opts'][key])) if key in q['opts'] else None
            mstem = masked_words(q['stem'])
            mopts = [w for v in sorted(' '.join(masked_words(v)) for v in q['opts'].values())
                     for w in v.split()]
            items.append((f"{p.name}{q['label']}", ' '.join(fp), shingles(fp), key_text,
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
    if '-h' in argv or '--help' in argv:
        print(__doc__)
        return 0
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
        per_dir = [(d, collect([d])) for d in also]
        for d, its in per_dir:
            print(f"also-corpus {d}: {len(its)} items" + ("   <-- 0 items: FAIL (silent-pass trap)" if not its else ""))
        others = [x for _, its in per_dir for x in its]
        tag = lambda x: (f"[also] {x[0]}",) + x[1:]
        pairs = [(a, tag(b)) for a, b in itertools.product(items, others)]
        n_pairs = len(items) * len(others)
        enough = len(items) >= 1 and all(its for _, its in per_dir)
        gate = f"gate >=1 this book and >=1 in EACH --also dir; also-corpus items: {len(others)}"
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
