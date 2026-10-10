#!/usr/bin/env python3
"""nec_tag_check.py — every NEC location citation must carry a [VERIFY ...] tag
on the same line, so strip_verify.py can never publish an unverified value.
--legacy also flags 2023-only load-calc numbers (Article 220) outside Chapter 2."""
import re, sys, pathlib

# NEC citation patterns:
# 1. Table XXX.X (ampacity tables, etc.)
# 2. Articles NNN and NNN (plural form)
# 3. Article NNN (singular, including Article 220 for legacy check)
# 4. Chapter 9, Table N (single/double-digit table for conduit/tubing)
# 5. Bare XXX.X but NOT arithmetic values (lookahead blocks units/operators; Python code checks preceding context)
NEC_LOC = re.compile(
    r'\b(?:'
    r'Table\s+\d{3}\.\d+|'
    r'Articles\s+\d{3}\s+and\s+\d{3}|'
    r'Article\s+\d{3}|'
    r'Chapter\s+9,?\s+Table\s+\d{1,2}|'
    # Bare section like 250.66, 310.15: lookbehind blocks immediate =×x/ chars/digits;
    # lookahead blocks trailing units (A, V, amperes) and operators. Preceded whitespace OK
    # — arithmetic context (e.g. "x 125.5", "2,400 ft² x 3 VA") is caught by Python logic.
    r'(?<![=×x/\d])\d{3}\.\d+(?:\([A-Z0-9]+\))*(?![\s]*(?:[AVW]|amp|amps|ampere|amperes|volt|volts|ohm|ohms|VA|kW|kVA|hp|ft|%|in²|in\.²|mm²|[xX×/÷=+\-]))'
    r')'
)
TAG = re.compile(r'\[[^\]]*VERIFY[^\]]*\]', re.I)
# Pattern to find bare \d{3}\.\d+ citations for context-aware filtering
BARE_CITATION = re.compile(r'(?<![=×x/\d])\d{3}\.\d+(?:\([A-Z0-9]+\))*(?![\s]*(?:[AVW]|amp|amps|ampere|amperes|volt|volts|ohm|ohms|VA|kW|kVA|hp|ft|%|in²|in\.²|mm²|[xX×/÷=+\-]))')

def is_arithmetic_context(line, match_pos, match_text):
    """
    Determine if a bare NNN.N citation is in arithmetic context (not a prose NEC reference).

    Rule: arithmetic ONLY IF:
    (a) The next token (after optional spaces/symbols) is a unit: A, V, VA, W, kW, kVA, hp, ft, ft², %,
        amp, amps, ampere, amperes, volt, volts, ohm, ohms, Ω; OR
    (b) The nearest non-space char immediately BEFORE the citation is x × * / ÷ = + − -; OR
    (c) The nearest non-space char immediately AFTER the citation (after any closing paren) is x × * / ÷ = + − -.

    Commas, letters, opening parens, and line start NEVER indicate arithmetic.
    """
    units = r'(?:A|V|VA|W|kW|kVA|hp|ft|ft²|%|amp|amps|ampere|amperes|volt|volts|ohm|ohms|Ω)\b'
    operators = set('x×*÷/=+−-')

    # Rule (a): Check if next token (after spaces) is a unit
    # Find where the match ends, accounting for optional closing parens
    match_end = match_pos + len(match_text)
    after_match = line[match_end:].lstrip()
    if after_match and re.match(units, after_match, re.I):
        return True

    # Rule (b): Check nearest non-space char immediately BEFORE the match
    # (the regex already excludes =×x/\d directly before, so only spaces can precede)
    before_pos = match_pos - 1
    while before_pos >= 0 and line[before_pos].isspace():
        before_pos -= 1
    if before_pos >= 0 and line[before_pos] in operators:
        return True

    # Rule (c): Check nearest non-space char immediately AFTER the match (after any closing paren)
    # Skip past any closing parens that are part of the citation (like 310.15(B)(1))
    after_pos = match_end
    while after_pos < len(line) and line[after_pos] == ')':
        after_pos += 1
    # Now skip spaces
    while after_pos < len(line) and line[after_pos].isspace():
        after_pos += 1
    if after_pos < len(line) and line[after_pos] in operators:
        return True

    return False

def main(argv):
    legacy = '--legacy' in argv
    files = [a for a in argv if not a.startswith('--')]
    bad = 0
    for f in files:
        name = pathlib.Path(f).name
        for i, line in enumerate(pathlib.Path(f).read_text().splitlines(), 1):
            # Check for untagged NEC citations
            for match in NEC_LOC.finditer(line):
                if TAG.search(line):
                    # Line has a tag, but tag might not be on the same line as this specific match
                    continue
                # For bare citations, check arithmetic context
                match_text = match.group()
                if re.match(r'\d{3}\.\d+', match_text):  # It's a bare citation, not Table/Article/Chapter 9
                    if is_arithmetic_context(line, match.start(), match_text):
                        continue  # Skip arithmetic, don't flag
                print(f"{name}:{i}: NEC citation without [VERIFY] tag"); bad += 1

            # Legacy check: flag Article 220 (with or without subsection) outside Chapter 2
            # Check both within and outside VERIFY tags for stale numbering
            if legacy and not name.startswith('02-'):
                if re.search(r'\bArticle\s+220\b', line):
                    print(f"{name}:{i}: legacy 2023 Article 220 number outside Chapter 2"); bad += 1
                elif re.search(r'\b220\.\d+', line):
                    print(f"{name}:{i}: legacy 2023 Article 220 number outside Chapter 2"); bad += 1
    print(f"nec_tag_check: {bad} finding(s)")
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
