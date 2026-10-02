#!/usr/bin/env python3
"""Lift a spanning set of Sym_{a+q} on the profile (1^a, Q) to a spanning set of
Sym_{5a+q} on the profile (5^a, Q) with 3^a times as many terms.

Five-qubit identity (proofs/spanning_search/RESULTS.md, Note 2e).  With
u(x) = |0> + x|1>, the Clifford isometries
    W_1 = H^{(x)5} V H,  W_2 = K_5 H^{(x)5} V H,  W_3 = V
(V the repetition encoder |e> -> |eeeee>, K_5 the product of all CZ gates)
and the Paulis L_1 = X, L_2 = XZ, L_3 = Z,
    sum_j x^j delta_{5,j} = f_1(x) W_1 L_1 u(x) + f_2(x) W_2 L_2 u(x) + f_3(x) W_3 L_3 u(x),
    f_1 = (x/2)(1 + x^2),  f_2 = (x/2)(1 - x^2),  f_3 = 1 - x^4.
Tensoring over a five-blocks and extracting the coefficient of x^k shows that
every Dicke indicator of 5a + q qubits lies in
    sum_{p in [3]^a} (W_p L_p (x) I) Sym_{a+q},
so if s_1, ..., s_r span Sym_{a+q} then the 3^a r stabilizer states
(W_p L_p (x) I) s_i span Sym_{5a+q}.

In the certificate term format, a size-one block j with linear coefficient
a_j carries the amplitude i^{a_j z_j}.  The lift of block j in sector p_j is
  p_j = 3: mode tied (z_j = w_j / 5), everything else unchanged;
  p_j = 1: mode free, quadratic c_j = a_j mod 2 (since i^{a w} (-1)^{a C(w,2)}
           = i^{a (w mod 2)}), everything else unchanged;
  p_j = 2: mode free, quadratic c_j = (a_j + 1) mod 2 (the extra K_5 phase).
The Pauli L_p acts first on the size-one block: Z adds 2 to a_j; X flips the
right-hand side of every parity equation containing j, negates a_j, and adds
2 e_jl to a_l for every cross term (j, l, e_jl) (the identity
2e(1 - z_j) z_l = 2e z_l - 2e z_j z_l mod 4).

Usage: lift.py SMALL.json --five 3 [--out candidates/candidate_m18_r216_lift.json]
The first `--five` blocks of SMALL.json must have size one.
"""
import argparse
import copy
import itertools
import json
import sys
from math import log2
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from block_atoms import term_vector_from_json, weight_rows, targets  # noqa: E402
from search import exact_spanning_filter  # noqa: E402

HERE = Path(__file__).resolve().parent


def pauli_x(term, j):
    t = copy.deepcopy(term)
    t["parity_equations"] = [[mask, rhs ^ 1 if (mask >> j) & 1 else rhs] for mask, rhs in t["parity_equations"]]
    t["linear"][j] = (-t["linear"][j]) % 4
    for jj, ll, e in t["cross"]:
        if e:
            if jj == j:
                t["linear"][ll] = (t["linear"][ll] + 2) % 4
            elif ll == j:
                t["linear"][jj] = (t["linear"][jj] + 2) % 4
    if t.get("freeze", [-1] * len(t["linear"]))[j] != -1:
        t["freeze"][j] ^= 1
    return t


def pauli_z(term, j):
    t = copy.deepcopy(term)
    t["linear"][j] = (t["linear"][j] + 2) % 4
    return t


def lift_term(term, sectors):
    """sectors: tuple p in [3]^a for the first a blocks (which have size one)."""
    t = copy.deepcopy(term)
    for j, p in enumerate(sectors):
        if p == 1:
            t = pauli_x(t, j)
        elif p == 2:
            t = pauli_x(pauli_z(t, j), j)
        else:
            t = pauli_z(t, j)
    for j, p in enumerate(sectors):
        if p == 3:
            t["modes"][j] = "tied"
            t["quadratic"][j] = 0
        else:
            t["modes"][j] = "free"
            t["quadratic"][j] = (t["linear"][j] + (1 if p == 2 else 0)) % 2
    return t


def lift(cert, a):
    profile = list(cert["profile"])
    assert all(b == 1 for b in profile[:a]), "the first a blocks must have size one"
    new_profile = [5] * a + profile[a:]
    terms = []
    for p in itertools.product((1, 2, 3), repeat=a):
        for term in cert["terms"]:
            terms.append(lift_term(term, p))
    return dict(n=sum(new_profile), profile=new_profile, terms=terms,
                provenance=dict(method="sector lift of a (1^a,Q) spanning set (proofs/spanning_search/lift.py)",
                                source=str(cert.get("source", "")), a=a, small_profile=profile,
                                small_size=len(cert["terms"])))


def grid_check(obj):
    profile = obj["profile"]
    rows = weight_rows(profile)
    codes = np.stack([term_vector_from_json(profile, t, rows) for t in obj["terms"]], axis=1)
    cx = bool(np.any((codes == 1) | (codes == 3)))
    D = targets(profile, rows).astype(np.int64)
    return exact_spanning_filter(codes, D, cx)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("small", type=Path)
    ap.add_argument("--five", type=int, required=True)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    cert = json.loads(args.small.read_text())
    cert["source"] = args.small.name
    obj = lift(cert, args.five)
    rank, spans = grid_check(obj)
    m, r = obj["n"], len(obj["terms"])
    obj["provenance"]["grid_rank"] = rank
    obj["provenance"]["grid_spanning_filter"] = spans
    out = args.out or HERE / "candidates" / f"candidate_m{m}_r{r}_lift.json"
    out.write_text(json.dumps(obj, indent=1) + "\n")
    print(json.dumps(dict(m=m, profile=obj["profile"], r=r, ratio=round(log2(r) / m, 5), grid_rank=rank,
                          grid_spanning=spans, file=str(out))))
    if not spans or rank != r:
        sys.exit(1)


if __name__ == "__main__":
    main()
