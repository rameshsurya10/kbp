#!/usr/bin/env python3
"""Blind-solve helper (controller tool; copied from the SIE build, 2026-10-29).

  blind.py strip <manuscript.md> <out.md>        stems + options only (no keys, rationales, tags, teaching)
  blind.py grade <manuscript.md> <answers.json>  prints agreement and only the item NUMBERS that disagree

answers.json is the solver's output: {"1": "B", "2": "D", ...}. Key letters are never printed.
"""
import json
import re
import sys

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$")
OPT = re.compile(r"^([A-D])\.\s+(.*)$")
KEY = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*")


def items(path):
    out, cur = [], None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        m = STEM.match(line)
        if m:
            cur = {"n": m.group(1), "stem": m.group(2), "opts": []}
            out.append(cur)
            continue
        if cur is not None and len(cur["opts"]) < 4 and OPT.match(line):
            cur["opts"].append(line)
            continue
        if not line.strip() and cur is not None and len(cur["opts"]) == 4:
            cur = None
    return out


def keys(path):
    return {m.group(1): m.group(2) for line in open(path, encoding="utf-8") if (m := KEY.match(line))}


def main(argv):
    if len(argv) != 4 or argv[1] not in ("strip", "grade"):
        print(__doc__)
        return 2
    if argv[1] == "strip":
        with open(argv[3], "w", encoding="utf-8") as f:
            for it in items(argv[2]):
                f.write(f"Q{it['n']}. {it['stem']}\n" + "\n".join(it["opts"]) + "\n\n")
        print("wrote", argv[3])
        return 0
    k, a = keys(argv[2]), json.load(open(argv[3]))
    bad = [n for n in k if a.get(n) != k[n]]
    print(f"{len(k) - len(bad)}/{len(k)} agree; disagree on Q: {', '.join(bad) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
