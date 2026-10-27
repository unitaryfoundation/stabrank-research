"""Unpack a results tarball fetched from the box over experiments/crossletters.

    uv run --extra challenge python experiments/crossletters/box/unpack_results.py /path/results.tgz
"""

from __future__ import annotations

import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
X = os.path.dirname(HERE)


def main(argv):
    with tarfile.open(argv[1]) as tar:
        members = [m for m in tar.getmembers()
                   if not m.name.endswith(".npz") and ".." not in m.name and not m.name.startswith("/")]
        # filter='data' (Python >= 3.12) refuses symlinks and hard links that
        # would redirect writes outside X; added 2026-10-27 in the ledger copy
        tar.extractall(X, members=members, filter="data")
        print(f"extracted {len(members)} entries into {X}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
