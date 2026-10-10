# OpenStax reference cache (NOT book content)

Plain text of every numbered section of OpenStax *Anatomy and Physiology 2e* (ap/),
*Biology 2e* (bio/) and *Chemistry 2e* (chem/), fetched 2026-09-30 from
`openstax.org/apps/archive/20260604.144757`. `index.json` maps `book:section` to
the section's openstax.org URL.

These books are CC BY-NC-SA 4.0 (NonCommercial). The text is kept here only as a
fact-check reference and as the comparison corpus for `qa/source_overlap.py`,
which fails the build gates if any manuscript line shares a run of 12 or more
words with it. Nothing here is built into the book: `generate_book.py` reads only
`manuscript/*.md`.
