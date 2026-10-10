"""Sequence gates for the practice exam, applied per timed section.

The 310-item exam cannot satisfy "no repeated 4-letter key window" as one
sequence (pigeonhole: 307 windows > 4**4 = 256 patterns), and a key run that
straddles two separately timed sections is not an exploitable pattern. So for
09- the whole file is measured with --no-sequence-gates (balance + length
gates), and THIS script re-applies max-run <= 2 and 0 repeated 4-windows to
each section, split at its "## <Section> (N questions, ...)" heading.
Also checks each section's stem count against its heading.
Usage: python3 qa/exam_sections.py manuscript/09-practice-exam.md
"""
import collections, re, sys

SEC = re.compile(r"^## (.+?) \((\d+) questions", re.M)
STEM = re.compile(r"^\*\*Q(\d+)\.\*\*", re.M)
KEY = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*", re.M)

def main(path: str) -> int:
    text = open(path, encoding="utf-8").read()
    keys = {int(q): k for q, k in KEY.findall(text)}
    heads = list(SEC.finditer(text))
    if not heads:
        print("exam_sections: no section headings found"); print("RESULT: FAIL"); return 1
    ok = True
    for i, h in enumerate(heads):
        body = text[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        qs = [int(q) for q in STEM.findall(body)]
        seq = [keys.get(q, "?") for q in qs]
        run = best = 0; prev = None
        for c in seq:
            run = run + 1 if c == prev else 1; prev = c; best = max(best, run)
        wins = collections.Counter(tuple(seq[j:j + 4]) for j in range(len(seq) - 3))
        rep = sum(1 for c in wins.values() if c > 1)
        want = int(h.group(2))
        sec_ok = best <= 2 and rep == 0 and len(qs) == want and "?" not in seq
        ok &= sec_ok
        print(f"{h.group(1)[:38]:38} items {len(qs):3}/{want:<3} max run {best}  rep4 {rep}  "
              f"letters {dict(sorted(collections.Counter(seq).items()))}  {'ok' if sec_ok else 'FAIL'}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
