"""Periodic-word universes: words with w[j] = w[j+p] (period p dividing k).

The third k=6 solution (dihedral ansatz) consists of period-2 words only.
This script reports, for (k, p) pairs, whether the 6^p periodic words span
u^{(x)k}, writes the spanning pools to results/pools/periodic_k{k}_p{p}.json,
and for tiny pools runs greedy minimisation.  Linear algebra only.
"""

from __future__ import annotations

import itertools
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_ansatz  # noqa: E402
import core  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "pools")


def periodic_words(k: int, p: int) -> list[str]:
    reps = k // p
    return ["".join(t) * reps for t in itertools.product(core.LETTERS, repeat=p)]


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    pairs = [(4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (9, 3), (10, 2), (10, 5), (12, 2), (12, 3), (12, 4), (12, 6)]
    for k, p in pairs:
        if 6**p > 8000:
            continue
        words = periodic_words(k, p)
        tgt = core.u_power(k)
        ok = core.spans(words, tgt)
        msg = f"k={k} p={p}: {len(words)} periodic words, spans={ok}"
        if ok:
            with open(os.path.join(OUT, f"periodic_k{k}_p{p}.json"), "w") as f:
                json.dump({"k": k, "words": words, "spec": f"periodic p={p}"}, f)
            if len(words) <= 40:
                msg += f", greedy minimal {len(block_ansatz.greedy_min(words, tgt))}"
        print(msg, flush=True)


if __name__ == "__main__":
    main()
