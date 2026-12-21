"""Ingredient rules from the spec (§4, §5): what may never go in a jar, which
brand names may never appear, and what forces the short shelf-life band."""
import re

_I = re.IGNORECASE

# Spec §4 "Not allowed" + §5.4 banned practices.
BANNED_PATTERNS: list[re.Pattern] = [
    re.compile(r"freeze[- ]?dried", _I),
    re.compile(r"refried bean (flakes|mix)|instant refried", _I),
    re.compile(r"\bjerky\b", _I),
    re.compile(r"home[- ]?(dried|dehydrated)", _I),
    re.compile(r"dehydrated (meat|beef|chicken|pork|ham|egg)", _I),
]

# Never name a brand (spec anti-goal; KDP account posture).
BRANDS: set[str] = {
    "bisquick", "jiffy", "knorr", "lipton", "mccormick", "hidden valley", "carnation",
    "nestle", "nestlé", "hershey", "kraft", "velveeta", "ball", "presto", "nesco",
    "mylar", "instant pot", "crock-pot", "crockpot", "pyrex", "kerr", "better than bouillon",
}
_BRAND_RE = re.compile(r"\b(" + "|".join(re.escape(b) for b in sorted(BRANDS, key=len, reverse=True)) + r")\b", _I)

# Spec §5.3: fat, whole grain, nuts/seeds, cheese or butter powder → short band.
SHORT_LIFE: list[re.Pattern] = [
    re.compile(r"shortening|\boil\b|lard|butter powder|powdered butter", _I),
    re.compile(r"whole[- ]wheat|whole[- ]grain|wheat germ|graham flour", _I),
    re.compile(r"\bnuts?\b|pecan|walnut|almond|peanut|hazelnut|cashew", _I),
    re.compile(r"\bseeds?\b|flax|chia|sunflower|pumpkin seed|sesame", _I),
    re.compile(r"cheese powder|powdered cheese|dried cheese|cheddar", _I),
    re.compile(r"egg powder|powdered egg|dried whole egg|buttermilk powder|coconut", _I),
]


def banned(item: str) -> bool:
    return any(p.search(item) for p in BANNED_PATTERNS)


def brand(item: str) -> str | None:
    m = _BRAND_RE.search(item)
    return m.group(1) if m else None


def short_life(item: str) -> bool:
    return any(p.search(item) for p in SHORT_LIFE)
