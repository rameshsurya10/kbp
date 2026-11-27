# Cross-book shared-run scan: longest consecutive word runs (HTML comments excluded) shared with a reference manuscript dir.
# Usage: python3 qa/shared_runs.py N file.md [file.md ...] REF_DIR   (target: 0 runs >= 7 apart from stock exam stems)
# REF_DIR may be a manuscript dir (*.md) or the refcache (*.txt, read recursively incl. _reference_only/).
# EA3-2026: run against the refcache (IRC, Circular 230, IRM, IRS publications/pages, PSI bulletin) AND against ../Book-01-Part1-Individuals/manuscript-publish and ../Book-02-Part2-Businesses/manuscript-publish (siblings, same pen name). MANDATORY in every content task's verify step and review.
import re,sys,glob
def words(p):
    t=open(p).read(); t=re.sub(r'<!--.*?-->','',t,flags=re.S); t=re.sub(r'\[VERIFY[^\]]*\]',' ',t)
    t=re.sub(r'^\*Figure:.*\*\s*$',' ',t,flags=re.M); t=re.sub(r'!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?',r' \1 ',t)  # drop credit lines + image paths; keep caption text
    return re.findall(r"[a-z0-9']+",t.lower())
N=int(sys.argv[1]); targets=sys.argv[2:-1]; refdir=sys.argv[-1]
ref={}
refs=sorted(glob.glob(refdir+'/*.md'))+sorted(glob.glob(refdir+'/**/*.txt',recursive=True))
if not refs: sys.exit(f'shared_runs: no .md or .txt files in {refdir} -- refusing to report 0 runs against nothing')
for f in refs:
    w=words(f)
    for i in range(len(w)-N+1): ref.setdefault(tuple(w[i:i+N]),f.split('/')[-1])
for h in targets:
    w=words(h); i=0; hits=[]
    while i<=len(w)-N:
        if tuple(w[i:i+N]) in ref:
            j=i+N
            while j<len(w) and tuple(w[j-N+1:j+1]) in ref: j+=1
            hits.append((j-i,' '.join(w[i:j]),ref[tuple(w[i:i+N])])); i=j
        else: i+=1
    print(f"== {h.split('/')[-1]}: {len(hits)} runs >= {N}")
    for n,s,f in sorted(hits,reverse=True): print(f"  {n:2d} [{f}] {s}")
