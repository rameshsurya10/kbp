"""One command for recipe writers: schema + ratios + banned claims + US spelling.

    python3 -m tools.check_recipes recipes/03-baking.yaml [--expect 30] [--chapter baking]
Exit 0 only when the file is clean. (Composes tested checks; Task 10 helper.)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

from qa.claims import check_claims
from qa.spelling import check_spelling
from tools.ratio_check import check_book, load_rules
from tools.schema import SchemaError, load_recipes

BOOK = Path(__file__).resolve().parent.parent


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--expect", type=int, help="exact number of records expected in the file(s)")
    ap.add_argument("--chapter", help="every mix must have this chapter")
    ap.add_argument("--with-mixes", action="store_true", help="also load all other recipes/*.yaml (for jar meals)")
    a = ap.parse_args(argv)
    files = [Path(f) for f in a.files]
    load = files + ([p for p in sorted((BOOK / "recipes").glob("*.yaml")) if p.resolve() not in {f.resolve() for f in files}]
                    if a.with_mixes else [])
    probs = []
    try:
        book = load_recipes(load)
    except SchemaError as e:
        print(f"SCHEMA:\n{e}")
        return 1
    own_ids = {r["id"] for f in files for r in (yaml.safe_load(f.read_text(encoding="utf-8")) or [])}
    own = [r for r in [*book.mixes, *book.meals] if r.id in own_ids]
    for rid, ps in check_book(book, load_rules()).items():
        if rid in own_ids:
            probs += [f"RATIO: {p}" for p in ps]
    if a.expect is not None and len(own) != a.expect:
        probs.append(f"COUNT: {len(own)} records, expected exactly {a.expect}")
    if a.chapter:
        probs += [f"CHAPTER: {m.id} has chapter '{m.chapter}'" for m in book.mixes if m.id in own_ids and m.chapter != a.chapter]
    for f in files:
        txt = f.read_text(encoding="utf-8")
        probs += [f"CLAIM: {p}" for p in check_claims(txt, f.name)]
        bad = check_spelling(txt)
        if bad:
            probs.append(f"SPELLING: {f.name}: {sorted(set(bad))}")
    for p in probs:
        print(p)
    print(f"check: {len(own)} records, {len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
