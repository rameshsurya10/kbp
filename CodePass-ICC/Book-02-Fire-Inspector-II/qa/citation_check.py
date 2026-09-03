#!/usr/bin/env python3
"""Citation gate. Usage: citation_check.py <file.md> [...]

Book 1 shipped three reference-metadata defects that its QA harness could not detect,
because that harness measured answer quality, gameability, arithmetic and copyright but
never "is the thing we point at actually there?". This gate closes that hole.

Two hard checks:

  1. NONEXISTENT CHAPTER - a cited IFC/IBC chapter number that does not exist.
     Chapter maps are GENERATED in qa/_code_chapters.py from the codes.iccsafe.org
     tables of contents. Never hand-type them: a hand-typed table truncated at Ch. 50
     produced 15 false positives against Book 1, whose hazmat citations were correct.

  2. AMBIGUOUS JOINT CH.1 CITATION - the real defect class. The 2024 IFC and IBC share
     Chapter 1 section numbers only up to 105; from 106 onward they diverge:

         topic                    IFC   IBC
         construction documents   106   107
         means of appeals         112   113
         violations               113   114
         stop work order          114   -

     So a joint "IFC/IBC Ch. 1, Sec. NNN" citation above 105 is always wrong for one of
     the two codes. Book 1 shipped these carrying IBC numbers. Write both explicitly:
     "(IFC Sec. 106; IBC Sec. 107)".

An earlier version of this gate also fuzzy-matched cited chapters against their official
titles. It produced 142 advisories on Book 1, essentially all false - prose legitimately
paraphrases a title. A gate nobody reads is worse than no gate, so that check was removed.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _code_chapters import IFC, IBC

CITE = re.compile(r"\b(IFC|IBC)\s*(?:20\d\d\s*)?Ch(?:apter|\.)?\s*(\d{1,2})\b", re.I)
# "IFC/IBC ... Ch. 1 ... Sec. NNN"  or  "IFC/IBC Sec. NNN"
JOINT = re.compile(r"IFC\s*/\s*IBC[^.\n]{0,80}?Sec(?:tion|\.)?\s*(\d{3})", re.I)

def main(paths):
    bad_ch, joint, total = [], [], 0
    for p in paths:
        name, txt = pathlib.Path(p).name, pathlib.Path(p).read_text()
        for m in CITE.finditer(txt):
            code, num = m.group(1).upper(), int(m.group(2))
            total += 1
            table = IFC if code == "IFC" else IBC
            if num not in table:
                bad_ch.append(f"{name}: {code} Ch. {num} does not exist")
        for m in JOINT.finditer(txt):
            sec = int(m.group(1))
            if sec <= 105:
                continue
            # If the section number is individually prefixed with a specific code
            # ("(IFC Section 106; IBC Section 107)") it is already disambiguated - not a defect.
            lead = txt[max(0, m.start(1) - 14):m.start(1)]
            if re.search(r"\b(IFC|IBC)\b", lead, re.I):
                continue
            # A chapter may legitimately QUOTE the bad form to teach against it
            # ("'IFC/IBC Chapter 1, Section 113' is not a citation..."). Skip a match
            # introduced by an explicit negation cue - but only that, so a real
            # ambiguous citation still fails.
            ctx = txt[max(0, m.start() - 160):m.end() + 80].lower()
            if re.search(r"never write|not a citation|is wrong|anti-pattern|do not write", ctx):
                continue
            joint.append(f"{name}: joint 'IFC/IBC ... Sec. {sec}' - codes diverge above 105; "
                         f"name both explicitly")
    print(f"chapter citations checked      : {total}")
    print(f"nonexistent chapters           : {len(bad_ch)}   gate 0")
    for e in bad_ch[:15]: print("   ERROR :", e)
    print(f"ambiguous joint Ch.1 citations : {len(joint)}   gate 0")
    for e in joint[:15]: print("   ERROR :", e)
    fail = bool(bad_ch or joint)
    print("RESULT:", "FAIL" if fail else "PASS")
    return 1 if fail else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
