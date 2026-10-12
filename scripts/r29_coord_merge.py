#!/usr/bin/env python3
"""Round 29 coordinator: copy proposed cards from attacks/round29-depth/cards-NN/ into ledger/cards/.

Usage: uv run python scripts/r29_coord_merge.py [attacks/roundNN-name] cards-01 [cards-03 ...]
The optional first argument names the round folder (default attacks/round29-depth).
Refuses to overwrite an existing ledger card with a different id prefix collision; skips SETTLES.md.
"""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "attacks", "round29-depth")
DST = os.path.join(ROOT, "ledger", "cards")


def main():
    global SRC
    if sys.argv[1:] and sys.argv[1].startswith("attacks/"):
        SRC = os.path.join(ROOT, sys.argv.pop(1))
    stray = os.path.join(DST, "SETTLES.md")
    if os.path.exists(stray):
        os.remove(stray)
        print("removed stray", stray)
    def is_card(f):
        return len(f) > 6 and f[0] == "S" and f[1:5].isdigit() and f[5] == "-" and f.endswith(".md")

    existing = {f.split("-")[0]: f for f in os.listdir(DST) if is_card(f)}
    for folder in sys.argv[1:]:
        d = os.path.join(SRC, folder)
        for f in sorted(os.listdir(d)):
            if not is_card(f):
                print("skip", folder, f)
                continue
            cid = f.split("-")[0]
            if cid in existing and existing[cid] != f:
                print("COLLISION", folder, f, "vs", existing[cid])
                continue
            shutil.copy2(os.path.join(d, f), os.path.join(DST, f))
            existing[cid] = f
            print("copied", folder, f)


if __name__ == "__main__":
    main()
