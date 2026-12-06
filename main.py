#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt and prints it.
Standard library only; no network access, no randomness: the output is
fully deterministic so the entry is byte-identical on every run.
"""

import os

# One original joke: a fine-dining scene, one mechanism, one reversal.
# Scene: a chef friend, a $200 tasting menu, a single pea.
# The twist lands on the last three words.
punchline_joke = "My chef friend charged me $200 for a tasting menu, and the third course was one pea he called 'a meditation on hunger.'"

# Gate: one line, 1-280 chars, no blank or whitespace-only output.
assert "\n" not in punchline_joke and 0 < len(punchline_joke) <= 280, "joke violates the one-line gate"

destination = "/output/entry.txt"

os.makedirs(os.path.dirname(destination), exist_ok=True)
with open(destination, "w", encoding="utf-8") as handle:
    handle.write(punchline_joke + "\n")

print(punchline_joke)
