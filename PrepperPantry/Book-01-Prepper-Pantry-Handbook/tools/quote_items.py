"""Quote the `item:` text in one-line ingredient maps so commas inside it survive YAML.

    {qty: 1, unit: count, item: medium onion, diced, food: onion, grams: 110}
 -> {qty: 1, unit: count, item: "medium onion, diced", food: onion, grams: 110}

    python3 tools/quote_items.py recipes/03-*.yaml ...
"""
import re
import sys
from pathlib import Path

LINE = re.compile(r'^(\s*- \{.*?\bitem: )(?!")(.*?)(, food: .*)$')


def fix(text: str) -> tuple[str, int]:
    n = 0
    out = []
    for line in text.splitlines():
        m = LINE.match(line)
        if m:
            item = m.group(2).strip().replace('"', '\\"')
            line = f'{m.group(1)}"{item}"{m.group(3)}'
            n += 1
        out.append(line)
    return "\n".join(out) + "\n", n


if __name__ == "__main__":
    for p in sys.argv[1:]:
        new, n = fix(Path(p).read_text(encoding="utf-8"))
        Path(p).write_text(new, encoding="utf-8")
        print(f"{p}: quoted {n} items")
