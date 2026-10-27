"""Run the full two-target (E_k, O_k) min-support MILP for W_k with HiGHS.

Usage: uv run python run_ilp.py k [time_limit_s] [threads] [warm_json]

Adds the restriction-lemma cuts (sum of z over words avoiding letter p in
position j >= L_{k-1}, pairs >= L_{k-2}) and warm-starts from the tensor
product of smaller known solutions (or from a JSON list of words).  Writes
results/ilp_k{k}.json.
"""

from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

import hword as H

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")

VAND = {m: tuple(c * m for c in H.LETTERS[: m + 1]) for m in range(1, 6)}


def tensor_words(A: tuple[str, ...], B: tuple[str, ...]) -> list[str]:
    return [a + b for a in A for b in B]


def best_known(k: int) -> list[str]:
    """Best known decomposition of u^{(x)k} assembled from stored results."""
    if k <= 5:
        return list(VAND[k])
    cands: list[list[str]] = []
    for name in (f"best_k{k}.json",):
        path = os.path.join(RES, name)
        if os.path.exists(path):
            cands.append(json.load(open(path))["words"])
    for p in range(1, k // 2 + 1):
        a = best_known(p)
        b = best_known(k - p)
        cands.append(tensor_words(tuple(a), tuple(b)))
    return min(cands, key=len)


def main() -> None:
    k = int(sys.argv[1])
    time_limit = float(sys.argv[2]) if len(sys.argv) > 2 else 3600.0
    threads = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    warm = best_known(k)
    if len(sys.argv) > 4:
        warm = json.load(open(sys.argv[4]))["words"]
    L = H.restriction_lower_bounds(k)
    print(f"k={k}: {6**k} words, lower bound L_k={L[k]}, warm start with {len(warm)} words", flush=True)
    t0 = time.time()
    A = H.word_matrix(k)
    E, O = H.galois_targets(k)
    cuts = H.restriction_cuts(k, L, pairs=(k <= 7))
    print(f"matrix built ({A.nnz} nnz), {len(cuts)} cuts, {time.time()-t0:.0f}s", flush=True)
    r = H.solve_min_support(
        A,
        [E, O],
        cuts=cuts,
        time_limit=time_limit,
        warm_support=H.support_from_words(warm),
        threads=threads,
        verbose=True,
        upper_bound=len(warm),
    )
    words = H.words_from_support(k, r.support)
    rec = {
        "k": k,
        "status": r.status,
        "objective": r.objective,
        "dual_bound": r.lower_bound,
        "combinatorial_lower_bound": L[k],
        "wall": r.wall,
        "max_abs_coef": r.max_abs_coef,
        "words": words,
        "info": {kk: (float(v) if v is not None else None) for kk, v in r.info.items()},
        "warm_start_size": len(warm),
    }
    if words:
        c, res = H.exact_coefs(words, H.u_power(k))
        rec["residual"] = res
    print(json.dumps({kk: v for kk, v in rec.items() if kk != "words"}, indent=1), flush=True)
    print("words:", words, flush=True)
    os.makedirs(RES, exist_ok=True)
    json.dump(rec, open(os.path.join(RES, f"ilp_k{k}.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
