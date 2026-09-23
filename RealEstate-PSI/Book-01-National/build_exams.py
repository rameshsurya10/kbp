#!/usr/bin/env python3
"""Assemble the four 80-item mock exams from the reserve pool.

Usage:
    python3 build_exams.py              # build manuscript/30..33-mock-exam-N.md (+ mock-exam-map.tsv)
    python3 build_exams.py --selftest   # validate the handover detector against known cases, then exit
    python3 build_exams.py --neardup N  # print the N most similar reserve pairs (paraphrase audit aid)

Source: manuscript/20-reserve-pool.md, READ ONLY. This script never writes to the pool or
to any teaching chapter. Every draw is deterministic (fixed SEED), so a rebuild reproduces the
same four files byte for byte.

What it enforces, and exits non-zero on failing:
  1. Per-exam topic mix exactly PER_EXAM (the PSI national outline weighting over 80 items),
     selected by each item's <!-- TAG: ... --> comment; every tag must parse to a known key.
  2. No reserve item on two exams (checked by pool number AND by stem fingerprint).
  3. No exam item shares a stem fingerprint with a teaching-chapter item.
  4. Sequence gates on every exam, met by ORDERING items, never by shuffling options (each
     rationale names wrong paths by letter, so a shuffle would corrupt it): max run of one
     key letter <= 2, and zero repeated 4-letter key windows.
  5. No-co-draw pairs (two items testing one proposition never share an exam).
  6. Within-exam handover: no rationale pre-states the key of an item that comes LATER. Flags
     come from a rare-token detector (class Detector; validated by --selftest); every flag raised inside an
     assembled exam must have been triaged into HANDOVER_ORDER (genuine: the receiver is
     placed first) or HANDOVER_BENIGN (shared vocabulary only). An untriaged flag fails.
  7. Topic interleaving: no two adjacent items share a topic, and every topic's running count
     stays within SPREAD_BAND of its proportional share at every position.
  8. Candidate-facing output: no [VERIFY] tag and no HTML comment survives into an exam file.
"""
import collections
import hashlib
import itertools
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANUSCRIPT = ROOT / "manuscript"
POOL = MANUSCRIPT / "20-reserve-pool.md"
MAP_FILE = ROOT / "mock-exam-map.tsv"
EXAM_FILE = "{num:02d}-mock-exam-{n}.md"
FIRST_EXAM_NUMBER = 30

PER_EXAM = {"Contracts": 15, "Agency": 10, "Practice": 10, "Ownership": 8,
            "Financing": 7, "Valuation": 6, "Disclosures": 6, "Transfer": 5,
            "Calculations": 5, "LandUse": 4, "PropertyMgmt": 4}   # = 80
N_EXAMS = 4
LETTERS = "ABCD"
SEED = 20260922
MAX_RUN = 2
WINDOW = 4
SPREAD_BAND = 1.5          # max |placed - proportional share| for any topic at any position
ASSIGN_ITERS = 60000       # annealing steps for the item-to-exam assignment
ORDER_RESTARTS = 400       # randomised restarts for the ordering search
ORDER_NODE_LIMIT = 50000   # backtracking nodes per restart
JITTER = 0.6               # randomness in the topic-lag ordering heuristic

TOPIC_CODE = {"Contracts": "CON", "Agency": "AGY", "Practice": "PRA", "Ownership": "OWN",
              "Financing": "FIN", "Valuation": "VAL", "Disclosures": "DIS", "Transfer": "TRN",
              "Calculations": "CAL", "LandUse": "LUC", "PropertyMgmt": "PM"}

# ---------------------------------------------------------------------------------------------
# No-co-draw pairs (reserve pool numbers). Only reserve-reserve pairs constrain these exams,
# because the exams draw from the pool alone; chapter-reserve pairs (e.g. Q9/R1129,
# Q102/R1135, Q12/R1051, Q28/R1514) cannot co-occur on a reserve-only exam and are not listed.
# The two pairs dissolved by retargeting (Q23/R1714, Q105/R1233) were chapter-reserve pairs.
# ---------------------------------------------------------------------------------------------
NO_CO_DRAW_LISTED = [
    # task-5b-B-audit.md "COUNTERPART PAIRS" A, from the authors' reports (11)
    (1711, 1715), (1719, 1720),                                    # 3h
    (1906, 1912), (1902, 1903),                                    # 3i
    (2007, 2016), (2008, 2010), (2011, 2012), (2014, 2015),        # 3j
    (2006, 2013), (2003, 2005),                                    # 3j
    (2006, 1312),                                                  # progress.md (3j review)
    # audit, high risk (14)
    (1041, 1407), (1059, 1407), (1041, 1059), (1136, 1226), (1132, 1217), (1511, 1523),
    (1108, 1110), (1105, 1115), (1211, 1429), (1220, 1222), (1140, 1604), (1524, 1812),
    (1403, 1709), (1010, 1101),
    # audit, lower risk (11)
    (1138, 1222), (1142, 1604), (1815, 1816), (1326, 1332), (1008, 1702),
    (1052, 1129), (1314, 1402), (1241, 1618), (1525, 1810), (1136, 1137), (1520, 1526),
]
# Found by this task's paraphrase-level audit (TF-IDF cosine over stem + key + rationale,
# plus key-option similarity, top ~225 pairs read by hand), or by the handover detector
# where the handover runs both ways (so no ordering can fix it).
NO_CO_DRAW_NEW = [
    (1105, 1113), (1113, 1115),   # obedience: a lawful client instruction is carried out
    (1132, 1133), (1133, 1217),   # broker answers for affiliated licensees / supervision
    (1108, 1122), (1110, 1122),   # R1122's rationale defines dual agency, R1108/R1110 key on it
    (1122, 1123),                 # when a dual-agency disclosure is (not) triggered
    (1702, 1703),                 # a deed without value received is open to attack
    (1516, 1517),                 # adjust the comparable toward the subject (R1516 states R1517's rule)
    (1500, 1508),                 # cost is not value; contribution is what the market pays
    (1404, 1405),                 # tax lien outranks the mortgage <-> why lenders escrow taxes (both ways)
    (1117, 1131),                 # accounting survives the end of the agency
    (1704, 1705),                 # a trustee's / sheriff's deed carries no title covenants
    (1027, 1029), (1027, 1030),   # waiver of a condition or a deadline by conduct
    (1242, 1603),                 # red-flag discipline: observe, disclose, route to an expert
    (1055, 1056),                 # buyer-agreement compensation owed on the agreement's terms
    (1009, 1010), (1009, 1101),   # all three keyed on ratification (R1010/R1101 is an audit pair)
]

# ---------------------------------------------------------------------------------------------
# Handover triage. Key = (giver, receiver): the giver's rationale (or stem) contains rare
# tokens from the receiver's key. Genuine one-way handovers are fixed by ORDER: the receiver
# is placed before the giver. Benign flags are shared vocabulary without a shared proposition.
# ---------------------------------------------------------------------------------------------
HANDOVER_ORDER = {
    (1239, 1606): "R1239's rationale lists 'housing built in 1978 or later' among the exclusions",
    (1606, 1608): "R1606's wrong-path note says children matter only in elderly/disabled housing",
    (1100, 1010): "R1100's wrong-path note defines ratification, R1010's key",
    (1010, 1041): "R1010's wrong-path note defines novation as substituting a party, R1041's key",
    (1005, 1135): "R1005's wrong-path note: notice to an agent is imputed to the principal",
    (1223, 1220): "R1223's wrong-path note: a restraint needs concerted action between competitors",
    (1305, 1713): "R1305's wrong-path note: a remainder follows the natural end of the prior estate",
}
HANDOVER_BENIGN = {}


# ---------------------------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------------------------
STEM_RE = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$")
OPT_RE = re.compile(r"^([A-D])\.\s+(.*)$")
KEY_RE = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$")
TAG_RE = re.compile(r"^<!-- TAG: (\S+) -->$")


class Item:
    __slots__ = ("n", "stem", "opts", "key", "rat", "tag")

    def __init__(self, n, stem, opts, key, rat, tag):
        self.n, self.stem, self.opts, self.key, self.rat, self.tag = n, stem, opts, key, rat, tag


def fail(msg):
    print(f"BUILD FAILED: {msg}")
    sys.exit(1)


def parse_pool():
    lines = POOL.read_text(encoding="utf-8").split("\n")
    starts = [i for i, l in enumerate(lines) if STEM_RE.match(l)]
    items = {}
    for k, i in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(lines)
        block = lines[i:end]
        n = int(STEM_RE.match(block[0]).group(1))
        stem = STEM_RE.match(block[0]).group(2).strip()
        opts, keys, tags = {}, [], []
        for l in block[1:]:
            if OPT_RE.match(l):
                letter, text = OPT_RE.match(l).groups()
                if letter in opts:
                    fail(f"R{n}: option {letter} appears twice")
                opts[letter] = text.strip()
            elif KEY_RE.match(l):
                keys.append(KEY_RE.match(l))
            elif l.startswith("<!--"):
                t = TAG_RE.match(l.strip())
                if not t:
                    fail(f"R{n}: unparseable comment line {l!r}")
                tags.append(t.group(1))
            elif l.strip() and not l.startswith(("#", "\\newpage")):
                fail(f"R{n}: unexpected line inside item {l[:60]!r}")
        if set(opts) != set(LETTERS):
            fail(f"R{n}: options are {sorted(opts)}, not A-D")
        if len(keys) != 1 or int(keys[0].group(1)) != n:
            fail(f"R{n}: expected exactly one key line numbered {n}")
        if len(tags) != 1 or tags[0] not in PER_EXAM:
            fail(f"R{n}: expected exactly one known TAG, found {tags}")
        if n in items:
            fail(f"R{n}: duplicate pool number")
        items[n] = Item(n, stem, opts, keys[0].group(2), keys[0].group(3).strip(), tags[0])
    raw = POOL.read_text(encoding="utf-8")
    if len(re.findall(r"<!-- TAG:", raw)) != len(items):
        fail("TAG comment count differs from item count")
    return items


def fingerprint(stem_text: str) -> str:
    """Normalised fingerprint of a question stem, so near-identical wording collides."""
    # Cut at the first answer option FIRST. `stem` carries its options, and the
    # same question is reused across books with the options shuffled, so hashing
    # them made identical questions fingerprint differently and slip past both
    # the teaching ban list and the cross-exam assert. Must happen before the
    # split() below collapses the newlines the options are anchored on.
    t = re.split(r"\n\s*[A-D][.)]\s", stem_text)[0]
    t = " ".join(t.split())
    t = re.sub(r"^\*\*Q\d+\.(?:\s*\([^)]*\))?\*\*", "", t)
    t = t.lstrip("* ").lower().replace("weldpass", "").replace("woir", "pir")
    # keep digits: "1/4 in" vs "3/8 in" are DIFFERENT questions, not duplicates
    core = re.sub(r"[^a-z0-9/. ]", "", " ".join(t.split()[:30]))
    return hashlib.md5(core.encode()).hexdigest()


def teaching_fingerprints():
    """Every item in a teaching chapter -- exam items must avoid all of them."""
    fps = set()
    for f in sorted(MANUSCRIPT.glob("*.md")):
        n = f.name
        if n.startswith(("00", "99")) or n == POOL.name or "mock-exam" in n:
            continue
        s = f.read_text(encoding="utf-8")
        for m in re.finditer(r"^\*\*Q\d+\.(.*?)(?=^\*\*Q\d+[.:]|^#{1,6}\s|\Z)", s, re.S | re.M):
            fps.add(fingerprint(m.group(1)))
    return fps


# ---------------------------------------------------------------------------------------------
# Handover detector (rare-token)
# ---------------------------------------------------------------------------------------------
STOP = set("""the a an of to and or in on for is are be by with that this which as at from it its
not no was were has have had what who whom whose when where most best likely under does do can may
must would should than then there their they them his her he she if but any all each such into only
also more less one two after before about other others own same because while whether either nor
being been so how why very usually ordinarily generally commonly often rather instead than itself
wrong paths answer""".split())
def norm(word):
    """Light stemmer: enough to merge tax/taxes, child/children, reside/resides."""
    w = word.lower().strip("'")
    if w.endswith("'s"):
        w = w[:-2]
    if w.isdigit() or "," in w:
        return w
    irregular = {"children": "child", "women": "woman", "men": "man"}
    if w in irregular:
        return irregular[w]
    for suf, rep in (("ies", "y"), ("ing", ""), ("ed", ""), ("ly", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: -len(suf)] + rep
            break
    else:
        if w.endswith(("ses", "xes", "zes", "ches", "shes")) and len(w) > 4:
            w = w[:-2]
        elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
            w = w[:-1]
    if w.endswith("e") and len(w) > 4:
        w = w[:-1]
    return w


def tokens(text):
    return [norm(w) for w in re.findall(r"[A-Za-z]+|\d+(?:,\d{3})*(?:\.\d+)?", text)
            if w.lower() not in STOP and (len(w) > 2 or w[0].isdigit())]


def bigrams(toks):
    return set(zip(toks, toks[1:]))


class Detector:
    """Flags (giver, receiver) when the giver's text contains tokens that are (a) in the
    receiver's KEY option, (b) absent from the receiver's stem and distractors, so they
    discriminate the key rather than restate the question, and (c) rare across the pool.
    Score = sum of idf over matched tokens (+ rare key bigrams); flag at >= SCORE_MIN.
    Blind spot (validated in --selftest): paraphrase with no shared rare word."""
    SCORE_MIN = 7.0   # two or more matched key words: summed idf needed (df over ~1,360 items)
    TERM_MIN = 4.0    # one matched word: idf needed (df <= ~25) ...
    MAX_DF = 90       # tokens commoner than this carry no signal
    TERM_DF = 30      # ...and it must be one of the key's rare words (df <= TERM_DF)
    TERM_KEY = 2      # ...of which the key has at most this many, i.e. the key is a TERM

    def __init__(self, items):
        self.items = items
        # Rarity is measured over EVERY item in the book (teaching chapters + pool), not the
        # pool alone: in 359 items ordinary words ("different", "prior") look rare and raised
        # most of the noise; across ~1,360 items they do not, while term words stay rare.
        docs = [tokens(it.stem + " " + " ".join(it.opts.values()) + " " + it.rat)
                for it in items.values()]
        for f in sorted(MANUSCRIPT.glob("*.md")):
            if f.name == POOL.name or "mock-exam" in f.name or f.name.startswith(("00", "99")):
                continue
            txt = f.read_text(encoding="utf-8")
            for m in re.finditer(r"^\*\*Q\d+\.\*\*(.*?)(?=^\*\*Q\d+\.\*\*|\Z)", txt, re.S | re.M):
                docs.append(tokens(re.sub(r"<!--.*?-->", " ", m.group(1), flags=re.S)))
        self.N = len(docs)
        self.df = collections.Counter(t for d in docs for t in set(d))
        self.disc, self.rat_t, self.stem_t = {}, {}, {}
        for n, it in items.items():
            rest = set(tokens(it.stem))
            for l in LETTERS:
                if l != it.key:
                    rest |= set(tokens(it.opts[l]))
            self.disc[n] = {t for t in tokens(it.opts[it.key])
                            if t not in rest and self.df[t] <= self.MAX_DF}
            self.rat_t[n] = set(tokens(it.rat))
            self.stem_t[n] = set(tokens(it.stem))

    def idf(self, t):
        return math.log(self.N / self.df[t])

    def _match(self, giver_t, recv):
        hit = sorted(self.disc[recv] & giver_t, key=lambda t: self.df[t])
        score = sum(self.idf(t) for t in hit)
        if len(hit) >= 2:
            return (hit, round(score, 2)) if score >= self.SCORE_MIN else None
        if not hit or score < self.TERM_MIN:
            return None
        # A single shared word is usually coincidence (validated: most one-word flags are
        # homonyms or shared vocabulary). It counts only when the key is a TERM, i.e. that
        # word is one of at most TERM_KEY rare words carrying the key (e.g. "novation").
        rare = [t for t in self.disc[recv] if self.df[t] <= self.TERM_DF]
        if hit[0] in rare and len(rare) <= self.TERM_KEY:
            return hit, round(score, 2)
        return None

    def flags(self, giver, recv):
        out = []
        m = self._match(self.rat_t[giver], recv)
        if m:
            out.append(("rationale", m))
        m = self._match(self.stem_t[giver], recv)
        if m:
            out.append(("stem", m))
        return out

    def exam_flags(self, members):
        """All flags among a set of items, in both directions (ordering is decided later)."""
        res = []
        for g, r in itertools.permutations(members, 2):
            for kind, m in self.flags(g, r):
                res.append((g, r, kind, m))
        return res


# ---------------------------------------------------------------------------------------------
# Assignment of items to exams
# ---------------------------------------------------------------------------------------------
def opt_lengths(it):
    return {l: len(v) for l, v in it.opts.items()}


def longest(it):
    L = opt_lengths(it)
    return L[it.key] == max(L.values())


def longest_margin(it):
    L = opt_lengths(it)
    others = max(v for l, v in L.items() if l != it.key)
    return L[it.key] == max(L.values()) and others and (L[it.key] - others) / others > 0.10


def shortest(it):
    L = opt_lengths(it)
    return L[it.key] < min(v for l, v in L.items() if l != it.key)


FLAG_WEIGHT = 40   # soft penalty per co-drawn, untriaged handover-flag pair
LONGEST_BAND = (20.0, 27.0)    # per-exam % keyed strictly longest (measure.py's definition)
SHORTEST_BAND = (18.0, 26.0)   # per-exam % keyed strictly shortest


def exam_cost(members, items, soft=None):
    c = collections.Counter(items[n].key for n in members)
    target = len(members) / 4
    cost = sum((c[l] - target) ** 2 for l in LETTERS) * 10
    lp = sum(longest(items[n]) for n in members) / len(members) * 100
    mp = sum(longest_margin(items[n]) for n in members) / len(members) * 100
    sp = sum(shortest(items[n]) for n in members) / len(members) * 100
    # keep both length tails near chance (pool: 23.4% longest, 20.6% shortest); a tail far
    # BELOW chance is a cue too ("never pick the longest"), so penalise both directions
    band = lambda v, lo, hi: (max(0.0, lo - v) + max(0.0, v - hi)) ** 2
    cost += band(lp, *LONGEST_BAND) + band(sp, *SHORTEST_BAND) + max(0.0, mp - 12) ** 2
    if soft:
        ms = set(members)
        cost += FLAG_WEIGHT * sum(len(soft.get(n, set()) & ms) for n in members) / 2
    return cost


def assign(items, pairs, rng, soft=None):
    """Anneal a disjoint 4-way draw: exact PER_EXAM per topic, co-draw pairs never together,
    and (softly) as few untriaged handover-flag pairs on one exam as possible."""
    partner = collections.defaultdict(set)
    for a, b in pairs:
        partner[a].add(b)
        partner[b].add(a)
    by_topic = collections.defaultdict(list)
    for n, it in items.items():
        by_topic[it.tag].append(n)
    where = {}

    def ok(n, e):
        return e < 0 or all(where.get(p) != e for p in partner[n])

    # greedy random start with retries
    for _ in range(500):
        where.clear()
        good = True
        for t in sorted(by_topic):
            pool = sorted(by_topic[t])
            rng.shuffle(pool)
            slots = [e for e in range(N_EXAMS) for _ in range(PER_EXAM[t])]
            for n in pool:
                placed = False
                for idx, e in enumerate(slots):
                    if ok(n, e):
                        where[n] = e
                        slots.pop(idx)
                        placed = True
                        break
                if not placed:
                    where[n] = -1
            if slots:
                good = False
                break
        if good:
            break
    else:
        fail("could not find an initial assignment honouring the no-co-draw pairs")

    def members(e):
        return [n for n, x in where.items() if x == e]

    costs = [exam_cost(members(e), items, soft) for e in range(N_EXAMS)]
    temp = 5.0
    topics = sorted(by_topic)
    for step in range(ASSIGN_ITERS):
        t = rng.choice(topics)
        a, b = rng.sample(by_topic[t], 2)
        ea, eb = where[a], where[b]
        if ea == eb:
            continue
        where[a], where[b] = eb, ea
        if not (ok(a, eb) and ok(b, ea)):
            where[a], where[b] = ea, eb
            continue
        touched = [e for e in (ea, eb) if e >= 0]
        new = {e: exam_cost(members(e), items, soft) for e in touched}
        delta = sum(new[e] - costs[e] for e in touched)
        if delta <= 0 or rng.random() < math.exp(-delta / temp):
            for e in touched:
                costs[e] = new[e]
        else:
            where[a], where[b] = ea, eb
        temp = max(0.01, temp * 0.9997)
    return [sorted(members(e)) for e in range(N_EXAMS)]


# ---------------------------------------------------------------------------------------------
# Ordering search
# ---------------------------------------------------------------------------------------------
def topic_sequence(members, items, rng):
    """Phase 1: a topic pattern with no two adjacent topics equal and every topic's running
    count within SPREAD_BAND of its proportional share. Randomised greedy with restarts."""
    total = len(members)
    need = collections.Counter(items[n].tag for n in members)
    share = {t: need[t] / total for t in need}
    for _ in range(2000):
        seq, placed = [], collections.Counter()
        for pos in range(total):
            opts = []
            for t in need:
                if placed[t] >= need[t] or (seq and seq[-1] == t):
                    continue
                placed[t] += 1
                if all(abs(placed[u] - (pos + 1) * share[u]) <= SPREAD_BAND for u in need):
                    opts.append(t)
                placed[t] -= 1
            if not opts:
                break
            # most-behind topic first, with jitter so the four exams do not share one pattern
            t = min(opts, key=lambda u: placed[u] - (pos + 1) * share[u] + rng.random() * JITTER)
            seq.append(t)
            placed[t] += 1
        if len(seq) == total:
            return seq
    fail("no topic pattern satisfies the interleaving band")


def order_exam(members, items, must_precede, rng):
    """Phase 2: fill the topic pattern with items so that the key letters meet the sequence
    gates. Branches on the LETTER (at most 4 ways per slot), which is what makes the search
    small; items sharing topic+letter are interchangeable except for handover precedence,
    so among them the one others must follow is placed first."""
    mset = set(members)
    # precedence binds only when both items are on this exam
    must_precede = {n: {p for p in ps if p in mset} for n, ps in must_precede.items() if n in mset}
    blockers = collections.Counter(p for n in members for p in must_precede.get(n, ()))
    for _restart in range(ORDER_RESTARTS):
        pattern = topic_sequence(members, items, rng)
        bucket = collections.defaultdict(list)          # (topic, letter) -> items
        for n in members:
            bucket[(items[n].tag, items[n].key)].append(n)
        for v in bucket.values():
            rng.shuffle(v)
            v.sort(key=lambda n: -blockers[n])           # receivers first
        seq, letters, windows, placed = [], [], set(), set()
        nodes = [0]

        def pick(t, l):
            for n in bucket[(t, l)]:
                if n not in placed and all(p in placed for p in must_precede.get(n, ())):
                    return n
            return None

        def dfs(pos):
            if pos == len(pattern):
                return True
            nodes[0] += 1
            if nodes[0] > ORDER_NODE_LIMIT:
                return False
            t = pattern[pos]
            ls = list(LETTERS)
            rng.shuffle(ls)
            for l in ls:
                if len(letters) >= MAX_RUN and all(x == l for x in letters[-MAX_RUN:]):
                    continue
                w = tuple(letters[-(WINDOW - 1):] + [l]) if len(letters) >= WINDOW - 1 else None
                if w and w in windows:
                    continue
                n = pick(t, l)
                if n is None:
                    continue
                seq.append(n); letters.append(l); placed.add(n)
                if w:
                    windows.add(w)
                if dfs(pos + 1):
                    return True
                if w:
                    windows.discard(w)
                seq.pop(); letters.pop(); placed.discard(n)
            return False

        if dfs(0):
            return seq
    fail("ordering search exhausted its restarts")


# ---------------------------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------------------------
def render(n_exam, seq, items):
    out = ["\\newpage", "", f"# Mock Exam {n_exam}", "",
           "Eighty questions, weighted across the eleven topics the way the national content "
           "outline weights them. None of these questions appears anywhere else in this book.", "",
           "Sit it as the real thing. Set a timer for the time your own state's candidate "
           "bulletin allows for the national portion (the Colorado bulletin, for example, allows "
           "120 minutes). Work straight through without looking anything up, and work the "
           "arithmetic without a calculator or scratch paper. Mark every question you guess: a "
           "guessed right answer is a gap, not a win. Check your answers only when you have "
           "finished, and use the topic table after the answer key to see where your misses "
           "cluster.", "",
           f"## Mock Exam {n_exam}: Questions", ""]
    for q, n in enumerate(seq, 1):
        it = items[n]
        out += [f"**Q{q}.** {it.stem}", ""]
        out += [f"{l}. {it.opts[l]}" for l in LETTERS]
        out.append("")
    out += ["\\newpage", "", f"## Mock Exam {n_exam}: Answer key", ""]
    for q, n in enumerate(seq, 1):
        it = items[n]
        out += [f"**Q{q}: {it.key}** — {it.rat}", ""]
    out += [f"## Mock Exam {n_exam}: Score by topic", "",
            "| Topic | Questions | Items |", "|---|---|---|"]
    names = {"Contracts": "Contracts", "Agency": "Agency", "Practice": "Practice of Real Estate",
             "Ownership": "Property Ownership", "Financing": "Financing",
             "Valuation": "Valuation and Market Analysis", "Disclosures": "Property Disclosures",
             "Transfer": "Transfer of Title", "Calculations": "Real Estate Calculations",
             "LandUse": "Land Use Controls", "PropertyMgmt": "Property Management"}
    for t in PER_EXAM:
        qs = [f"Q{q}" for q, n in enumerate(seq, 1) if items[n].tag == t]
        out.append(f"| {names[t]} | {len(qs)} | {', '.join(qs)} |")
    out.append("")
    return "\n".join(out)


def seq_stats(seq, items):
    letters = [items[n].key for n in seq]
    run = best = 1
    for a, b in zip(letters, letters[1:]):
        run = run + 1 if a == b else 1
        best = max(best, run)
    wins = collections.Counter(tuple(letters[i:i + WINDOW]) for i in range(len(letters) - WINDOW + 1))
    return best, sum(1 for c in wins.values() if c > 1), collections.Counter(letters)


# ---------------------------------------------------------------------------------------------
# Self-test of the handover detector against known cases
# ---------------------------------------------------------------------------------------------
KNOWN_HANDOVERS = [
    # (giver, receiver, why) -- built into a test exam; the detector must flag each one
    (1239, 1606, "list-enumerating rationale (lead-rule exclusions) vs an item keyed on one member"),
    (1407, 1059, "stem names 'novation', R1059's key (audit pair R1059/R1407)"),
    (1404, 1405, "rationale: an unpaid tax lien 'can outrank the mortgage' -> R1405's key"),
]
KNOWN_PARAPHRASE = [
    # genuine handovers found by READING, with no shared rare word; the detector is expected
    # to miss these, which is why they are hand-listed in HANDOVER_ORDER / NO_CO_DRAW_NEW
    (1606, 1608, "wrong-path note: a child's age matters only in elderly/disabled housing"),
    (1405, 1404, "rationale restates R1404's STEM ('why lenders escrow for taxes'), not its key"),
]
KNOWN_CLEAN = [(1000, 1800), (1301, 2002)]   # unrelated pairs that must NOT flag


def selftest(items, det):
    print("handover detector self-test")
    members = sorted({x for g, r, _ in KNOWN_HANDOVERS + KNOWN_PARAPHRASE for x in (g, r)}
                     | {x for p in KNOWN_CLEAN for x in p})
    flags = det.exam_flags(members)
    found = {(g, r) for g, r, _, _ in flags}
    ok = True
    for g, r, why in KNOWN_HANDOVERS:
        hit = (g, r) in found
        ok &= hit
        detail = [f"{k}:{m}" for gg, rr, k, m in flags if (gg, rr) == (g, r)]
        print(f"  {'CAUGHT' if hit else 'MISSED'}  R{g} -> R{r}  ({why}) {detail}")
    for g, r, why in KNOWN_PARAPHRASE:
        hit = (g, r) in found
        print(f"  {'caught' if hit else 'missed (expected: paraphrase)'}  R{g} -> R{r}  ({why})")
    for a, b in KNOWN_CLEAN:
        hit = (a, b) in found or (b, a) in found
        ok &= not hit
        print(f"  {'FALSE+' if hit else 'clean '}  R{a} / R{b}")
    print(f"  total flags among the {len(members)} test items: {len(flags)}")
    for g, r, k, m in flags:
        print(f"    R{g} -> R{r} [{k}] {m}")
    print("SELFTEST:", "PASS" if ok else "FAIL")
    return ok


def neardup(items, top):
    docs = {n: tokens(it.stem + " " + it.opts[it.key] + " " + it.rat.split("Wrong paths")[0])
            for n, it in items.items()}
    df = collections.Counter(t for d in docs.values() for t in set(d))
    N = len(docs)

    def vec(d):
        c = collections.Counter(d)
        v = {w: (1 + math.log(x)) * math.log(N / df[w]) for w, x in c.items()}
        nr = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / nr for w, x in v.items()}
    V = {n: vec(d) for n, d in docs.items()}
    res = sorted(((sum(x * V[b].get(w, 0) for w, x in V[a].items()), a, b)
                  for a, b in itertools.combinations(sorted(items), 2)), reverse=True)
    known = {tuple(sorted(p)) for p in NO_CO_DRAW_LISTED + NO_CO_DRAW_NEW}
    for s, a, b in res[:top]:
        print(f"{s:.3f}  R{a}/R{b}  [{items[a].tag}/{items[b].tag}]{'  (listed)' if (a, b) in known else ''}")


# ---------------------------------------------------------------------------------------------
def main(argv):
    items = parse_pool()
    counts = collections.Counter(it.tag for it in items.values())
    print(f"pool: {len(items)} items, every TAG parsed to one of {len(PER_EXAM)} keys")
    for t in PER_EXAM:
        need = PER_EXAM[t] * N_EXAMS
        print(f"  {t:<13} pool {counts[t]:>3}  need {need:>3}  spare {counts[t] - need}")
        if counts[t] < need:
            fail(f"topic {t} has {counts[t]} items, needs {need}")
    if sum(PER_EXAM.values()) != 80:
        fail("PER_EXAM does not sum to 80")

    det = Detector(items)
    if "--selftest" in argv:
        return 0 if selftest(items, det) else 1
    if "--neardup" in argv:
        neardup(items, int(argv[argv.index("--neardup") + 1]))
        return 0

    for a, b in NO_CO_DRAW_LISTED + NO_CO_DRAW_NEW:
        if a not in items or b not in items:
            fail(f"no-co-draw pair R{a}/R{b} names an item not in the pool")
    pairs = {tuple(sorted(p)) for p in NO_CO_DRAW_LISTED + NO_CO_DRAW_NEW}
    print(f"no-co-draw pairs enforced: {len(pairs)} "
          f"({len(set(map(tuple, map(sorted, NO_CO_DRAW_LISTED))))} listed + "
          f"{len(set(map(tuple, map(sorted, NO_CO_DRAW_NEW))))} new)")

    banned = teaching_fingerprints()
    print(f"teaching-chapter stem fingerprints to avoid: {len(banned)}")
    pool_fp = collections.Counter(fingerprint(it.stem) for it in items.values())
    if any(c > 1 for c in pool_fp.values()):
        fail("two reserve items share a stem fingerprint")

    if not selftest(items, det):
        fail("handover detector self-test failed; do not trust it")

    soft = collections.defaultdict(set)
    for g, r, _k, _m in det.exam_flags(sorted(items)):
        if (g, r) not in HANDOVER_ORDER and (g, r) not in HANDOVER_BENIGN:
            soft[g].add(r)
            soft[r].add(g)
    print(f"handover-flag pairs pool-wide (untriaged, avoided softly): "
          f"{sum(len(v) for v in soft.values()) // 2}")
    rng = random.Random(SEED)
    exams = assign(items, pairs, rng, soft)

    must_precede = collections.defaultdict(set)
    for (giver, recv) in HANDOVER_ORDER:
        must_precede[giver].add(recv)          # receiver first, then the giver

    untriaged = []
    for e, members in enumerate(exams):
        for g, r, kind, m in det.exam_flags(members):
            if (g, r) in HANDOVER_ORDER or (g, r) in HANDOVER_BENIGN:
                continue
            untriaged.append((e + 1, g, r, kind, m))
    if untriaged:
        print(f"UNTRIAGED handover flags: {len(untriaged)}")
        for e, g, r, kind, m in untriaged:
            it_g, it_r = items[g], items[r]
            print(f"  exam {e}: R{g} -> R{r} [{kind}] tokens={m[0]} score={m[1]}")
            print(f"      giver {kind}: {(it_g.rat if kind == 'rationale' else it_g.stem)[:220]}")
            print(f"      receiver stem: {it_r.stem[:160]}")
            print(f"      receiver key {it_r.key}: {it_r.opts[it_r.key][:160]}")
        fail("triage every flag into HANDOVER_ORDER or HANDOVER_BENIGN")

    used_n, used_fp, rows = set(), set(), ["exam\tq\tpool\ttopic\tkey"]
    for e, members in enumerate(exams):
        c = collections.Counter(items[n].tag for n in members)
        if dict(c) != {t: v for t, v in PER_EXAM.items()}:
            fail(f"exam {e + 1} topic mix {dict(c)} != PER_EXAM")
        for a, b in pairs:
            if a in members and b in members:
                fail(f"exam {e + 1} co-draws R{a} and R{b}")
        for n in members:
            fp = fingerprint(items[n].stem)
            if n in used_n or fp in used_fp:
                fail(f"R{n} REUSED ACROSS EXAMS")
            if fp in banned:
                fail(f"R{n} DUPLICATES A TEACHING ITEM")
            used_n.add(n); used_fp.add(fp)

        seq = order_exam(members, items, must_precede, rng)
        pos = {n: i for i, n in enumerate(seq)}
        for giver, recv in HANDOVER_ORDER:
            if giver in pos and recv in pos and pos[recv] > pos[giver]:
                fail(f"exam {e + 1}: R{giver}'s rationale pre-states later R{recv}")
        for i in range(1, len(seq)):
            if items[seq[i]].tag == items[seq[i - 1]].tag:
                fail(f"exam {e + 1}: adjacent same-topic items at Q{i}/Q{i + 1}")
        best, rep, lc = seq_stats(seq, items)
        if best > MAX_RUN or rep:
            fail(f"exam {e + 1}: max run {best}, repeated windows {rep}")

        text = render(e + 1, seq, items)
        if "[VERIFY" in text or "<!--" in text:
            fail(f"exam {e + 1}: a [VERIFY] tag or HTML comment reached candidate-facing output")
        path = MANUSCRIPT / EXAM_FILE.format(num=FIRST_EXAM_NUMBER + e, n=e + 1)
        path.write_text(text, encoding="utf-8")
        for q, n in enumerate(seq, 1):
            rows.append(f"{e + 1}\t{q}\tR{n}\t{items[n].tag}\t{items[n].key}")
        k = len(seq)
        lp = sum(longest(items[n]) for n in seq) / k * 100
        mp = sum(longest_margin(items[n]) for n in seq) / k * 100
        sp = sum(shortest(items[n]) for n in seq) / k * 100
        print(f"exam {e + 1}: {k} items -> {path.name}")
        print(f"  letters {' '.join(f'{l}={lc[l]}' for l in LETTERS)}   max run {best}   "
              f"repeated 4-windows {rep}")
        print(f"  keyed strictly longest {lp:.1f}%  (>10% margin {mp:.1f}%)   "
              f"keyed strictly shortest {sp:.1f}%")
        print(f"  topic sequence Q1-Q20: {' '.join(TOPIC_CODE[items[n].tag] for n in seq[:20])}")
        ho = [(g, r) for g, r in HANDOVER_ORDER if g in pos and r in pos]
        if ho:
            print(f"  ordered handovers on this exam: {', '.join(f'R{r}(Q{pos[r]+1}) before R{g}(Q{pos[g]+1})' for g, r in ho)}")
    MAP_FILE.write_text("\n".join(rows) + "\n", encoding="utf-8")
    left = sorted(set(items) - used_n)
    print(f"distinct reserve items used: {len(used_n)}   left over: {len(left)}")
    print(f"map written: {MAP_FILE.name}")
    print("BUILD: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
