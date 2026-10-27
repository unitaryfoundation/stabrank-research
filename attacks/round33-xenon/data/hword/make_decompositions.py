"""Write the explicit decompositions (results/decompositions/*.json).

  W_k, k = 1..5:  the Vandermonde solution (pure powers of k+1 rays), exact.
  k = 6, 7, 8:    best known upper bound: a structured solution from
                  results/w6_10word.json if the box search found one, else
                  the tensor product of smaller solutions.
  substitution:   best substitution found (Galois plane at j = 3, cost 3,
                  or the ILP result if it beat it).
"""

from __future__ import annotations

import json
import os

import numpy as np

import hword as H
from substitution import IMAGES, galois_costs

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OUT = os.path.join(RES, "decompositions")


def vandermonde(k: int) -> list[str]:
    return [c * k for c in H.LETTERS[: k + 1]]


def tensor(A: list[str], B: list[str]) -> list[str]:
    return [a + b for a in A for b in B]


def best(k: int, cache: dict[int, tuple[list[str], str]]) -> tuple[list[str], str]:
    if k in cache:
        return cache[k]
    if k <= 5:
        cache[k] = (vandermonde(k), "Vandermonde (exact optimum, W_k = k+1)")
        return cache[k]
    cands: list[tuple[list[str], str]] = []
    p = os.path.join(RES, f"w{k}_10word.json")
    if os.path.exists(p):
        sols = json.load(open(p))
        if sols:
            cands.append((list(sols[0]), "structured search (search_w6_10.py)"))
    p = os.path.join(RES, f"ilp_k{k}.json")
    if os.path.exists(p):
        rec = json.load(open(p))
        if rec.get("words"):
            cands.append((rec["words"], f"HiGHS MILP ({rec['status']})"))
    for a in range(1, k // 2 + 1):
        A, da = best(a, cache)
        B, db = best(k - a, cache)
        cands.append((tensor(A, B), f"tensor product W_{a} x W_{k-a}"))
    cache[k] = min(cands, key=lambda t: len(t[0]))
    return cache[k]


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    cache: dict[int, tuple[list[str], str]] = {}
    for k in range(1, 9):
        words, how = best(k, cache)
        rec = H.decomposition_json(k, words, extra={"how": how, "proof_status": "exact" if k <= 5 else "upper bound"})
        assert rec["residual"] < 1e-10, rec["residual"]
        json.dump(rec, open(os.path.join(OUT, f"W_k{k}.json"), "w"), indent=1)
        print(f"k={k}: {len(words)} words ({how}), residual {rec['residual']:.1e}")
    # best substitution: Galois plane, order 3, cost 3 (unless the ILP did better)
    j = 3
    g = galois_costs(j)
    E, O = H.galois_targets(j)
    sub = {
        "j": j,
        "cost": g["cost"],
        "how": "Galois plane: Phi(a) = E_3, Phi(b) = O_3",
        "x": [[z.real, z.imag] for z in E],
        "y": [[z.real, z.imag] for z in O],
        "images": {},
    }
    for s, (al, be) in IMAGES.items():
        v = al * E + be * O
        words = [w for w, _ in g[s]["expansion"]]
        c, res = H.exact_coefs(words, v)
        sub["images"][s] = {"words": words, "coefs": [[z.real, z.imag] for z in c], "residual": res}
    p = os.path.join(RES, "subst_ilp_j3.json")
    if os.path.exists(p):
        rec = json.load(open(p))
        if rec.get("cost") is not None and rec["cost"] < g["cost"]:
            sub = {kk: rec[kk] for kk in ("j", "cost", "x", "y", "images")}
            sub["how"] = f"HiGHS MILP ({rec['status']})"
    json.dump(sub, open(os.path.join(OUT, f"substitution_j{j}.json"), "w"), indent=1)
    print(f"substitution j={j}: cost {sub['cost']} ({sub['how']})")


if __name__ == "__main__":
    main()
