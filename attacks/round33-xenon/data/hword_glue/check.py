"""Independent checker: re-verify every decomposition JSON in results/.

For each file: rebuild u^{(x)k} from the words and the stored coefficients
(tolerance 1e-10), re-fit E_k and O_k, print the word count and the column
multiplicity profile, and compare with the restriction-lemma lower bound.
"""

from __future__ import annotations

import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import poolilp  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def check_file(path: str) -> tuple[bool, str]:
    with open(path) as f:
        rec = json.load(f)
    k = int(rec["k"])
    words = rec["words"]
    assert all(len(w) == k and set(w) <= set(core.LETTERS) for w in words), "bad word"
    assert len(set(words)) == len(words), "duplicate words"
    coefs = [complex(a, b) for a, b in rec["coefs"]]
    res = core.check_decomposition(words, coefs, k)
    E, O = core.galois_targets(k)
    _, resE = core.fit(words, E)
    _, resO = core.fit(words, O)
    ok = res < 1e-10 and resE < 1e-10 and resO < 1e-10
    prof = core.multiplicity_profile(words)
    maxmult = max(max(r) for r in prof)
    msg = (
        f"{os.path.basename(path)}: k={k} n={len(words)} residual={res:.1e} E/O={resE:.1e}/{resO:.1e} "
        f"lower={poolilp.lower_bound(k)} max column multiplicity={maxmult} "
        f"max|coef|={max(abs(c) for c in coefs):.3f} {'OK' if ok else 'FAIL'}"
    )
    return ok, msg


def main() -> None:
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, "results", "best_k*.json")))
    allok = True
    for p in paths:
        ok, msg = check_file(p)
        print(msg)
        allok &= ok
    print("ALL OK" if allok else "SOME FAILED")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
