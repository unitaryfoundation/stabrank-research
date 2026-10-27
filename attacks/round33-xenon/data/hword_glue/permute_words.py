"""Apply a qubit permutation to a decomposition file (new position j takes old
position perm[j]); the result is verified and saved.

  permute_words.py in.json out.json 0,2,4,6,1,3,5,7      explicit permutation
  permute_words.py in.json out.json periodic:p           periodic (period p) order -> block order:
                                                         new word = old positions j, j+p, j+2p, ... for j = 0..p-1
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402


def main() -> None:
    src, dst, spec = sys.argv[1:4]
    with open(src) as f:
        rec = json.load(f)
    k = int(rec["k"])
    if spec.startswith("periodic:"):
        p = int(spec[9:])
        perm = [j + p * r for j in range(p) for r in range(k // p)]
    else:
        perm = [int(x) for x in spec.split(",")]
    assert sorted(perm) == list(range(k))
    words = core.act_perm(rec["words"], perm)
    assert core.spans(words, core.u_power(k))
    core.save_json(dst, core.decomposition_record(k, words, {"method": rec.get("method", "") + f" permuted {perm}"}))
    print(dst, k, len(words), "words; first:", words[:3])


if __name__ == "__main__":
    main()
