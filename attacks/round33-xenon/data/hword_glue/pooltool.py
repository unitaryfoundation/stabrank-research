"""Pool file utilities.

  pooltool.py add <pool.json> <decomposition.json> [...]   add supports (creates the pool if missing)
  pooltool.py show <pool.json>                              size histogram
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter


def main() -> None:
    cmd = sys.argv[1]
    path = sys.argv[2]
    if os.path.exists(path):
        with open(path) as f:
            data = json.load(f)
    else:
        data = {"k": None, "note": "", "supports": []}
    if cmd == "add":
        seen = {tuple(sorted(s)) for s in data["supports"]}
        for p in sys.argv[3:]:
            with open(p) as f:
                rec = json.load(f)
            key = tuple(sorted(rec["words"]))
            data["k"] = rec["k"]
            if key not in seen:
                seen.add(key)
                data["supports"].insert(0, list(key))
                print("added", os.path.basename(p), len(key), "words")
        with open(path, "w") as f:
            json.dump(data, f)
    print(path, "k =", data["k"], "supports:", dict(sorted(Counter(len(s) for s in data["supports"]).items())))


if __name__ == "__main__":
    main()
