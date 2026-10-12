"""Route 28 (round 29): case-insensitive keyword search in ledger/INDEX.md.

Usage: uv run --with numpy python scripts/r29_28_find.py WORD [WORD ...]
       uv run --with numpy python scripts/r29_28_find.py --ids S0110 S0060
Prints every INDEX line containing any of the words (truncated to 220 chars);
with --ids, only the rows whose first cell is one of the given ids.
"""
import sys

args = sys.argv[1:]
ids = args and args[0] == "--ids"
words = [w.lower() for w in (args[1:] if ids else args)]
with open("ledger/INDEX.md", encoding="utf-8") as f:
    for line in f:
        low = line.lower()
        if ids:
            if any(low.startswith("| [[" + w + "-") for w in words):
                print(line.rstrip()[:260])
        elif any(w in low for w in words):
            print(line.rstrip()[:220])
