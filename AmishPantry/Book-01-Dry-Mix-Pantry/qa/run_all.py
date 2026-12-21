"""The pre-upload gate. Prints one line per problem; exit 1 if any.
Everything it needs must exist: recipes, built PDF, listing, cover text, art."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BOOK))

from qa.claims import check_claims          # noqa: E402
from qa.counts import check_counts          # noqa: E402
from qa.spelling import check_spelling      # noqa: E402
from tools.make_art_tracker import MIX_SPOTS  # noqa: E402
from tools.ratio_check import check_book, load_rules  # noqa: E402
from tools.schema import SchemaError, load_recipes    # noqa: E402

PDF = BOOK / "output" / "AmishPantry-Book1-interior.pdf"
LISTING = BOOK / "KDP-LISTING.md"
COVER_TEXT = BOOK / "cover" / "COVER-TEXT.md"


def main() -> int:
    probs: list[str] = []
    try:
        book = load_recipes(sorted((BOOK / "recipes").glob("*.yaml")))
    except SchemaError as e:
        print(f"SCHEMA: {e}")
        return 1
    for rid, ps in check_book(book, load_rules()).items():
        probs += [f"RATIO: {x}" for x in ps]

    texts = {}
    for label, path in (("listing", LISTING), ("cover", COVER_TEXT)):
        if path.exists():
            texts[label] = path.read_text(encoding="utf-8")
        else:
            probs.append(f"MISSING: {path.relative_to(BOOK)}")
    mix_ids = [k.removeprefix("mx-") for k, _, _ in MIX_SPOTS]
    probs += [f"COUNTS: {x}" for x in check_counts(book, texts=texts, art_dir=BOOK / "art" / "raw", mix_art_ids=mix_ids)]

    sources = {f"manuscript/{p.name}": p.read_text(encoding="utf-8") for p in sorted((BOOK / "manuscript").glob("*.md"))}
    if PDF.exists():
        sources["PDF"] = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True).stdout
    else:
        probs.append(f"MISSING: {PDF.relative_to(BOOK)} (run generate_book.py)")
    sources.update(texts)
    for p in sorted((BOOK / "aplus").glob("*.txt")) if (BOOK / "aplus").exists() else []:
        sources[f"aplus/{p.name}"] = p.read_text(encoding="utf-8")
    for src, txt in sources.items():
        probs += [f"CLAIM: {x}" for x in check_claims(txt, src)]
        bad = check_spelling(txt)
        if bad:
            probs.append(f"SPELLING: {src}: {sorted(set(bad))}")

    for x in probs:
        print(x)
    print(f"QA: {len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
