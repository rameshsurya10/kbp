"""Banned claims (spec §2 anti-goals, §5; KDP account posture). Scans manuscript,
built-PDF text, listing, cover text and A+ text."""
from __future__ import annotations

import re

_I = re.IGNORECASE
ALLOWED = [re.compile(r"\bbest used within\b", _I),
           re.compile(r"\b(do not|don't|never) taste (the|any|a) (dry )?mix\b", _I)]
BANNED = [
    (re.compile(r"\b(kitchen[- ])?tested\b", _I), "testing claim"),
    (re.compile(r"\bfoolproof\b|\bguarantee(d|s)?\b|\bproven\b", _I), "promise word"),
    (re.compile(r"\bultimate\b|\bbest\b|\bbestsell(er|ing)\b|#\s?1\b|\bnumber one\b", _I), "superlative"),
    (re.compile(r"\bhealthy\b|\bdetox\b|\bclean eating\b|\bcures?\b|\bweight loss\b", _I), "health claim"),
    (re.compile(r"\b(i am|i'm|we are|as an?)\s+amish\b|\bamish (grandmother|author|woman|family recipes?|community recipes?)\b"
                r"|\bfrom (an|the|our) amish\b", _I), "Amish authorship claim"),
    (re.compile(r"\bedible (cookie )?dough\b|\bno[- ]bake\b|\btaste (the|a|any) (dry )?mix\b|\braw (dough|batter|flour)\b(?! is)", _I),
     "raw-flour use (FDA-FLOUR)"),
    (re.compile(r"\[VERIFY|\bTODO\b|\bTBD\b|placeholder", re.I), "unfinished marker"),
    (re.compile(r"\b(forever|indefinitely)\b|\b(store|stores|stored|shelf|keeps?|lasts?)\b(\W+\w+){0,6}?\W+(for\s+)?years\b"
                r"|\byears\b(\W+\w+){0,6}?\W+(on the shelf|in storage)", _I), "shelf-life overclaim"),
]


def check_claims(text: str, source: str) -> list[str]:
    for a in ALLOWED:
        text = a.sub(" ", text)
    probs = []
    for rx, why in BANNED:
        for m in rx.finditer(text):
            ctx = text[max(0, m.start() - 30): m.end() + 30].replace("\n", " ")
            probs.append(f"{source}: {why}: '{m.group(0)}' … {ctx.strip()} …")
    return probs
