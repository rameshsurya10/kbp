#!/usr/bin/env python3
"""Assemble 3 simulated exams from the reserve pool (no item used in teaching chapters)."""
import sys, re, collections, hashlib, glob
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from assemble import parse_chapter, emit_chapter, Chapter
from remap import remap, post_fix, debrand

BASE = Path("/home/development1/Desktop/kbp/WeldPass-CWI")
OUT  = Path(__file__).parent / "manuscript"
A=("Book-01-Fundamentals","manuscript","A"); B=("Book-02-Practical","manuscript-publish","B"); C=("Book-03-CodeNav","manuscript-publish","C")

POOL = {
 "Fundamentals": [(A,"21-practice-exam-1.md"),(A,"22-practice-exam-2.md"),(A,"23-practice-exam-3.md"),
                  (A,"04b-mixed-review-1.md"),(A,"06b-mixed-review-2.md"),(A,"08b-mixed-review-3.md")],
 "Practical":    [(B,"21-sim-exam-1.md"),(B,"22-sim-exam-2.md"),(B,"23-sim-exam-3.md"),
                  (B,"04b-mixed-review-1.md"),(B,"06b-mixed-review-2.md")],
 "Code":         [(C,"21-sim-exam-d11.md"),(C,"22-sim-exam-api1104.md"),
                  (C,"05b-mixed-review-1.md"),(C,"12b-mixed-review-2.md"),(C,"15b-mixed-review-3.md")],
}
PER_EXAM = {"Fundamentals":27,"Practical":23,"Code":20}   # 70 per exam
N_EXAMS = 3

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
    """Every item already used in a teaching chapter -- exams must avoid all of them."""
    fps = set()
    for f in sorted(glob.glob(str(OUT / "*.md"))):
        n = Path(f).name
        if n.startswith(("00", "99")) or "sim-exam" in n:
            continue
        s = Path(f).read_text(encoding="utf-8")
        for m in re.finditer(r"^\*\*Q\d+\.(.*?)(?=^\*\*Q\d+[.:]|^#{1,6}\s|\Z)", s, re.S | re.M):
            fps.add(fingerprint(m.group(1)))
    return fps


def load(group):
    out=[]
    for (bk,src,tag),fn in POOL[group]:
        for it in parse_chapter(BASE/bk/src/fn, book=tag).items:
            out.append(it)
    return out

def deal(items, n_exams, per):
    """Round-robin by answer letter so each exam gets a balanced, disjoint slice."""
    by=collections.defaultdict(list)
    for it in items: by[it.letter].append(it)
    exams=[[] for _ in range(n_exams)]
    i=0
    while any(len(e)<per for e in exams):
        for L in "ABCD":
            if not by[L]: continue
            e=min(range(n_exams), key=lambda k:(len(exams[k]), k))
            if len(exams[e])>=per: continue
            exams[e].append(by[L].pop(0))
        i+=1
        if i>2000: break
    return exams

def main():
    banned = teaching_fingerprints()
    print(f"  teaching fingerprints to avoid: {len(banned)}")
    pools = {}
    dropped = 0
    # Transform BEFORE fingerprinting. teaching_fingerprints() reads the already
    # remapped/debranded chapters in OUT, so fingerprinting raw reserve stems
    # compared two different stages and let through items that only become
    # identical after remap/debrand (e.g. the WPS definition). `seen` is shared
    # across groups so an item cannot repeat between Fundamentals/Practical/Code.
    dang_all = []
    seen = set()
    for g in POOL:
        clean = []
        for it in load(g):
            it.stem = debrand(post_fix(remap(it.stem, it.book, dang_all), it.book))
            it.key = debrand(post_fix(remap(it.key, it.book, dang_all), it.book))
            fp = fingerprint(it.stem)
            if fp in banned or fp in seen:
                dropped += 1
                continue
            seen.add(fp)
            clean.append(it)
        pools[g] = clean
        print(f"  {g:<14} pool {len(clean)} usable (need {PER_EXAM[g]*N_EXAMS})")
    print(f"  dropped {dropped} duplicate/overlapping reserve items")
    built={g:deal(pools[g],N_EXAMS,PER_EXAM[g]) for g in POOL}
    used=set(); xrefs=collections.Counter()
    for n in range(N_EXAMS):
        items=[]
        for g in ("Fundamentals","Practical","Code"):
            items += built[g][n]
        dang=dang_all
        for it in items:
            # stems are already transformed at pool time, so this fingerprint is
            # directly comparable with `banned` and across exams
            key=fingerprint(it.stem)
            assert key not in used, "ITEM REUSED ACROSS EXAMS"
            assert key not in banned, "EXAM ITEM DUPLICATES A TEACHING ITEM"
            used.add(key)
        for b,n,_ in dang: xrefs[f"{b}{n}"]+=1
        ch=Chapter(path=Path("synthetic"), prose=(
            f"\\newpage\n\n# Simulated Exam {n+1}\n\n"
            f"Seventy items, timed. Give yourself 2 hours 20 minutes and work straight through "
            f"without checking answers. Mark anything you guess — a guessed correct answer is a "
            f"gap, not a win. Score yourself only after finishing.\n"),
            drill_hdr=f"## Simulated Exam {n+1} — Questions")
        num=31+n+1
        txt=emit_chapter(ch, items, heading=None)
        (OUT/f"{num:02d}-sim-exam-{n+1}.md").write_text(txt, encoding="utf-8")
        sp=collections.Counter(i.letter for i in items)
        print(f"  Exam {n+1}: {len(items)} items   A{sp['A']} B{sp['B']} C{sp['C']} D{sp['D']}")
    print(f"\n  total exam items: {len(used)}  (all unique across the 3 exams ✓)")
    if xrefs: print(f"  ⚠ cross-references to 'Chapter N' inside exam items: {dict(xrefs)}")

if __name__=="__main__": main()
