"""Words the random filler letters must never spell, in any of the 8 directions.

A blocked string is tolerated only where it sits wholly inside one listed puzzle word
(e.g. ASS inside PASSOVER or GRASS), because then it is the Bible word the reader is looking for.
"""

BLOCKLIST: frozenset[str] = frozenset("""
ARSE ASS BASTARD BITCH BOLLOCKS BOOB BOOBS BUTT CRAP CUM CUNT DAMN DICK DILDO DYKE FAG FART FUCK
HOOKER JIZZ KKK NAZI NIGGA NIGGER NUDE ORGY PENIS PISS PORN PRICK PUSSY RAPE SEX SEXY SHAG SHIT
SLUT SPERM SUCK TITS TWAT VAGINA WANK WHORE
""".split())
