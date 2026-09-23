#!/usr/bin/env python3
"""Build the CWI Complete (Ray Mercer) manuscript from the three WeldPass books."""
import sys, re, collections, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from assemble import parse_chapter, emit_chapter
from remap import remap, post_fix, debrand, renumber_sections, cross_section_fix

BASE = Path("/home/development1/Desktop/kbp/WeldPass-CWI")
OUT  = Path(__file__).parent / "manuscript"
STATIC = Path(__file__).parent / "static"   # hand-written front/back matter, never generated
A = ("Book-01-Fundamentals", "manuscript", "A")
B = ("Book-02-Practical", "manuscript-publish", "B")
C = ("Book-03-CodeNav", "manuscript-publish", "C")

# (src, file, keep, new chapter number, new title)
PLAN = [
 (A,"02-inspectors-job.md",           15,1,"The Inspector's Job, Duties, and Ethics"),
 (A,"03-welding-processes.md",        18,2,"Welding Processes You Must Recognize"),
 (A,"04-metallurgy-heat.md",          18,3,"Metallurgy and Heat Effects"),
 (A,"05-joints-symbols.md",           25,4,"Joints, Welds, and Welding Symbols"),
 (A,"06-discontinuities-defects.md",  25,5,"Discontinuities and Defects"),
 (A,"07-destructive-testing.md",      14,6,"Destructive Testing"),
 (A,"08-nondestructive-testing.md",   25,7,"Nondestructive Testing"),
 (A,"09-wps-pqr-qualification.md",    25,8,"WPS, PQR, and Qualification"),
 (A,"10-documents-records.md",        10,9,"Documents and Records"),
 (A,"11-fabrication-math.md",         25,10,"Fabrication Math — Worked Calculations"),
 (A,"12-safety.md",                   10,11,"Safety in the Inspector's Workspace"),
 (B,"02-inspection-tools.md",         22,12,"Inspection Tools and Their Limits"),
 (B,"03-reading-replicas.md",         28,13,"Reading Weld Replicas"),
 (B,"04-dimensional-measurement.md",  28,14,"Dimensional Measurement"),
 (B,"05-working-the-spec.md",         22,15,"Working the Specification"),
 (B,"06-report-forms.md",             18,16,"Inspection Report Forms"),
 (B,"07-specimen-scenarios.md",       55,17,"Specimen Scenarios"),
 (B,"08-traps-and-timing.md",         12,18,"Traps and Timing"),
 (C,"02-code-anatomy.md",             22,19,"The Anatomy of a Code Book"),
 (C,"03-tab-and-index.md",            22,20,"Tabbing and Indexing Your Code"),
 (C,"04-tables-and-figures.md",       22,21,"Reading Tables and Figures"),
 (C,"05-find-the-clause-method.md",   25,22,"The Find-the-Clause Method"),
 (C,"06-which-code-decision.md",      12,23,"Which Code Are You Sitting?"),
 (C,"10-d11-structure-map.md",        26,24,"AWS D1.1 — Structure Map"),
 (C,"11-d11-lookups-traps.md",        30,25,"AWS D1.1 — Lookups and Traps"),
 (C,"12-d11-nav-drills.md",           40,26,"AWS D1.1 — Navigation Drills"),
 (C,"13-api1104-structure-map.md",    22,27,"API 1104 — Structure Map"),
 (C,"14-api1104-lookups-traps.md",    26,28,"API 1104 — Lookups and Traps"),
 (C,"15-api1104-nav-drills.md",       38,29,"API 1104 — Navigation Drills"),
]
# verbatim assets (no drill items)
ASSETS = [(B,"20-sample-spec-book.md",30,"Sample Specification Book"),
          (C,"20-practice-clause-set.md",31,"Practice Clause Set")]
# reserve pool -> simulated exams
RESERVE = [(A,"21-practice-exam-1.md"),(A,"22-practice-exam-2.md"),(A,"23-practice-exam-3.md"),
           (A,"04b-mixed-review-1.md"),(A,"06b-mixed-review-2.md"),(A,"08b-mixed-review-3.md"),
           (B,"21-sim-exam-1.md"),(B,"22-sim-exam-2.md"),(B,"23-sim-exam-3.md"),
           (B,"04b-mixed-review-1.md"),(B,"06b-mixed-review-2.md"),
           (C,"21-sim-exam-d11.md"),(C,"22-sim-exam-api1104.md"),
           (C,"05b-mixed-review-1.md"),(C,"12b-mixed-review-2.md"),(C,"15b-mixed-review-3.md")]


def fingerprint(stem_text: str) -> str:
    t = " ".join(stem_text.split())
    t = re.sub(r"^\*\*Q\d+\.(?:\s*\([^)]*\))?\*\*", "", t)
    t = t.lstrip("* ").lower().replace("weldpass", "").replace("woir", "pir")
    # keep digits: "1/4 in" vs "3/8 in" are DIFFERENT questions, not duplicates
    core = re.sub(r"[^a-z0-9/. ]", "", " ".join(t.split()[:30]))
    return hashlib.md5(core.encode()).hexdigest()


def pick(items, n, banned=None):
    """Even spread across the chapter, then rebalance answer letters."""
    if banned is not None:                      # drop items already used elsewhere
        items = [i for i in items if fingerprint(i.stem) not in banned]
    if n >= len(items):
        return list(items)
    idx = [round(i * (len(items) - 1) / (n - 1)) for i in range(n)] if n > 1 else [0]
    chosen = [items[i] for i in sorted(set(idx))]
    pool = [it for it in items if it not in chosen]
    # swap to even out A/B/C/D
    for _ in range(60):
        c = collections.Counter(i.letter for i in chosen)
        if not c: break
        hi, lo = max(c, key=c.get), min("ABCD", key=lambda L: c.get(L, 0))
        if c[hi] - c.get(lo, 0) <= 1: break
        cand = next((p for p in pool if p.letter == lo), None)
        drop = next((x for x in chosen if x.letter == hi), None)
        if not cand or not drop: break
        chosen[chosen.index(drop)] = cand; pool.remove(cand); pool.append(drop)
    # a chapter must not repeat a stem internally either
    out, seen = [], set()
    for it in sorted(chosen, key=lambda i: i.num):
        fp = fingerprint(it.stem)
        if fp in seen:
            continue
        seen.add(fp); out.append(it)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.md"): f.unlink()
    import shutil
    for f in sorted(STATIC.glob("*.md")):
        shutil.copy2(f, OUT / f.name)
    total = 0; rows = []
    dangling = []
    used_fp = set()
    for (bk, src, tag), fn, keep, num, title in PLAN:
        ch = parse_chapter(BASE / bk / src / fn, book=tag)
        sel = pick(ch.items, keep, banned=used_fp)
        used_fp.update(fingerprint(i.stem) for i in sel)
        old_ch = int(re.match(r"(\d+)", fn).group(1))
        text = emit_chapter(ch, sel, heading=f"# Chapter {num} · {title}")
        text = renumber_sections(text, old_ch, num)
        text = cross_section_fix(debrand(post_fix(remap(text, tag, dangling), tag)), tag)
        (OUT / f"{num:02d}-{fn}").write_text("\\newpage\n\n" + text, encoding="utf-8")
        spread = collections.Counter(i.letter for i in sel)
        rows.append((f"Ch{num:02d} {title[:34]}", ch.n_items, len(sel),
                     "".join(f"{L}{spread.get(L,0)} " for L in "ABCD")))
        total += len(sel)
    for (bk, src, tag), fn, num, title in ASSETS:
        ch = parse_chapter(BASE / bk / src / fn, book=tag)
        (OUT / f"{num:02d}-{fn}").write_text(
            "\\newpage\n\n" + cross_section_fix(debrand(post_fix(remap(
                renumber_sections(emit_chapter(ch, [], heading=f"# Chapter {num} · {title}"),
                                  int(re.match(r"(\d+)", fn).group(1)), num),
                tag, dangling), tag)), tag), encoding="utf-8")
        rows.append((f"Ch{num:02d} {title[:34]} (asset)", 0, 0, "—"))
    print(f"{'CHAPTER':<42}{'SRC':>5}{'KEEP':>6}   LETTER SPREAD")
    print("-"*78)
    for r in rows: print(f"{r[0]:<42}{r[1]:>5}{r[2]:>6}   {r[3]}")
    print("-"*78)
    print(f"{'TEACHING ITEMS TOTAL':<42}{'':>5}{total:>6}")
    pool = sum(parse_chapter(BASE/bk/src/fn).n_items for (bk,src,tag),fn in RESERVE)
    print(f"{'RESERVE POOL (for simulated exams)':<42}{'':>5}{pool:>6}")
    if dangling:
        import collections as _c
        print("\n  DANGLING refs to dropped source chapters:", dict(_c.Counter(f"{b}{n}" for b,n,_ in dangling)))
    else:
        print("\n  ✓ no dangling chapter references")

if __name__ == "__main__":
    main()
