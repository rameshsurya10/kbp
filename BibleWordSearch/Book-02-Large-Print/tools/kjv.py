"""Look up King James Version passages so every puzzle word can be checked against the text it cites.

The text file is the public-domain KJV in JSON (66 books in canonical order, each a list of chapters,
each a list of verse strings; `{word}` marks the translators' italics). It lives in data/kjv/ and is
read once per process.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

KJV_PATH = Path(__file__).resolve().parent.parent / "data" / "kjv" / "en_kjv.json"

BOOKS: tuple[str, ...] = (
    "Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "Ruth",
    "1 Samuel", "2 Samuel", "1 Kings", "2 Kings", "1 Chronicles", "2 Chronicles", "Ezra", "Nehemiah",
    "Esther", "Job", "Psalms", "Proverbs", "Ecclesiastes", "Song of Solomon", "Isaiah", "Jeremiah",
    "Lamentations", "Ezekiel", "Daniel", "Hosea", "Joel", "Amos", "Obadiah", "Jonah", "Micah", "Nahum",
    "Habakkuk", "Zephaniah", "Haggai", "Zechariah", "Malachi",
    "Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians", "2 Corinthians", "Galatians",
    "Ephesians", "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians", "1 Timothy",
    "2 Timothy", "Titus", "Philemon", "Hebrews", "James", "1 Peter", "2 Peter", "1 John", "2 John",
    "3 John", "Jude", "Revelation",
)
ALIASES = {"Psalm": "Psalms"}
GOSPELS = ("Matthew", "Mark", "Luke", "John")          # the book tells the Gospel story in story order

_REF = re.compile(r"^(?P<book>(?:[1-3] )?[A-Z][a-z]+(?: of [A-Z][a-z]+| [A-Z][a-z]+)*) "
                  r"(?P<first>\d+)(?:–(?P<last>\d+))?$")

Bible = dict[str, list[list[str]]]


def parse_reference(ref: str) -> tuple[str, int, int]:
    """'1 Samuel 1–3' -> ('1 Samuel', 1, 3); 'Psalm 19' -> ('Psalms', 19, 19)."""
    m = _REF.match(ref)
    book = ALIASES.get(m["book"], m["book"]) if m else None
    if book not in BOOKS:
        raise ValueError(f"not a Bible reference: {ref!r}")
    first = int(m["first"])
    return book, first, int(m["last"] or first)


def book_rank(ref: str) -> int:
    book = parse_reference(ref)[0]
    return BOOKS.index(GOSPELS[0] if book in GOSPELS else book)


def load(path: Path = KJV_PATH) -> Bible:
    books = json.loads(path.read_text(encoding="utf-8-sig"))
    if len(books) != len(BOOKS):
        raise ValueError(f"{path}: expected {len(BOOKS)} books, found {len(books)}")
    return {name: b["chapters"] for name, b in zip(BOOKS, books)}


@lru_cache(maxsize=1)
def _default() -> Bible:
    return load()


BREAK = "|"                      # marks a verse end or clause punctuation: no puzzle word may span it
MARGIN_NOTE = "\u2026:"          # the data appends translators' margin notes after this mark


def passage_words(ref: str, bible: Bible | None = None) -> list[str]:
    """Every word of the cited chapters in order, upper case, as printed: hyphenated names stay whole
    (BETH-EL), the ae ligature becomes AE, possessive 's is dropped, italics braces and margin notes are
    removed, and BREAK stands wherever a verse ends or the text has . , ; : ? ! or brackets."""
    book, first, last = parse_reference(ref)
    chapters = (bible or _default())[book]
    if not 1 <= first <= last <= len(chapters):
        raise ValueError(f"{ref!r}: {book} has {len(chapters)} chapters")
    words: list[str] = []
    for verse in (v for ch in chapters[first - 1:last] for v in ch):
        text = verse.split(MARGIN_NOTE)[0].upper().replace("\u00c6", "AE").replace("\u2019", "'")
        text = re.sub(r"'S\b", "", text).replace("'", "")
        for tok in re.findall(r"[A-Z]+(?:-[A-Z]+)*|[.,;:?!()]", text):
            words.append(BREAK if not tok[0].isalpha() else tok)
        words.append(BREAK)
    return words


def phrase_in(word: str, text: list[str]) -> bool:
    """True when the puzzle word occurs in the passage as whole printed words, in order, inside one clause.
    A hyphenated name counts only whole (BETHEL from Beth-el, never BETH); a phrase may also read a
    hyphenated word as separate words (BURNT OFFERING from burnt-offering)."""
    parts = word.split()
    n = len(parts)
    joined = [tok.replace("-", "") for tok in text]
    split = [p for tok in text for p in tok.split("-")]
    streams = (joined, split) if n > 1 else (joined,)
    return any(st[i:i + n] == parts for st in streams for i in range(len(st) - n + 1))
