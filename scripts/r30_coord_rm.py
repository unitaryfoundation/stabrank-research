#!/usr/bin/env python3
"""Coordinator helper: remove stale draft files under attacks/ (agents cannot delete files).

Usage: uv run python scripts/r30_coord_rm.py attacks/round30-structure/cards-08/S1763-old.md [...]
Refuses paths outside attacks/ and paths inside ledger/.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    for rel in sys.argv[1:]:
        if not rel.startswith("attacks/") or "/ledger/" in rel:
            print("refused", rel)
            continue
        p = os.path.join(ROOT, rel)
        if os.path.isfile(p):
            os.remove(p)
            print("removed", rel)
        else:
            print("missing", rel)


if __name__ == "__main__":
    main()
