"""One-line entry for a make.fun bounty.

Writes the entry line to /output/entry.txt. Deterministic: fixed text,
no randomness, no network, no time.
"""

import os

ENTRY = 'The world ends Tuesday, March 14, 2028 — the apocalypse picked Pi Day, because even the end of the world loves dessert.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
