"""US spelling gate (memory feedback_us_spelling_default): British spellings in a US book."""
from __future__ import annotations

import re

BRITISH = ["colour", "flavour", "favourite", "centre", "litre", "metre", "grey", "mould", "programme",
           "licence", "organise", "organised", "realise", "recognise", "labelled", "labelling",
           "savoury", "honour", "neighbour", "fibre", "practise", "aluminium", "catalogue", "storey"]
_RX = re.compile(r"\b(" + "|".join(BRITISH) + r")\b", re.IGNORECASE)


def check_spelling(text: str) -> list[str]:
    return [m.group(1).lower() for m in _RX.finditer(text)]
