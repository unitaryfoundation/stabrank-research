"""Exact re-verification of a full-support hit of the free-weight search.

Rebuilds each canonical term with the public verifier's stabilizer_vector
(sympy, exact), computes the intersection of the span with the layer
subspace over Q(i) by sympy's nullspace, prints a basis of the intersection
restricted to the layer (the family of admissible weight vectors), the
forced-zero coordinates (none for a full-support hit), and checks whether
the family contains a vector of constant modulus on the layer, in
particular the Dicke indicator itself.  Usage: verify_free_hit.py [index]
(index of the full-support hit in free_weights_hits.jsonl, default 0)."""
import json
import os
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
VC = os.environ.get(
    "STABRANK_VC",
    "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank/"
    "bb73a0d2-4d61-4c23-89a3-1ac7c4c104f7/scratchpad/vc")
sys.path.insert(0, VC)
from stabrank_verify import stabilizer_vector  # noqa: E402


def main():
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    hits = [json.loads(l) for l in open(os.path.join(HERE, "free_weights_hits.jsonl"))]
    full = [h for h in hits if h.get("full_support")]
    h = full[idx]
    n, k, r = h["n"], h["k"], h["r"]
    N = 1 << n
    cols = []
    for t in h["terms"]:
        v = stabilizer_vector(t, 2, n) * sp.sqrt(2 ** t["k"])   # primitive, entries 0, +-1, +-i
        cols.append(v)
    S = sp.Matrix.hstack(*cols)
    S = S.applyfunc(sp.nsimplify)
    weight = [bin(x).count("1") for x in range(N)]
    layer = [x for x in range(N) if weight[x] == k]
    off = [x for x in range(N) if weight[x] != k]
    Soff = S.extract(off, list(range(r)))
    K = Soff.nullspace()
    print(f"n={n} k={k} r={r}; term dimensions {[t['k'] for t in h['terms']]}; dim K = {len(K)}")
    SL = S.extract(layer, list(range(r)))
    basis = [sp.simplify(SL * c) for c in K]
    for b, c in zip(basis, K):
        print("coefficients", list(c), "\n  layer values", [sp.simplify(z) for z in b])
    forced = [format(x, f"0{n}b") for j, x in enumerate(layer) if all(b[j] == 0 for b in basis)]
    print("forced-zero layer coordinates:", forced)
    # exact check that every basis vector vanishes off the layer
    for c in K:
        assert (Soff * c).applyfunc(sp.simplify) == sp.zeros(len(off), 1)
    # constant modulus?  Search lam*b1 + mu*b2 with all |.| equal.
    if len(K) == 2:
        lam, mu = sp.symbols("lam mu")
        v = [sp.expand(lam * basis[0][j] + mu * basis[1][j]) for j in range(len(layer))]
        # entries are linear forms a_j lam + b_j mu; constant modulus for all j
        # forces the ratio mu/lam to make every |a_j + b_j t| equal (t = mu/lam)
        t = sp.symbols("t")
        forms = list({sp.simplify(z.subs({lam: 1, mu: t})) for z in v})
        print("distinct linear forms in t = mu/lam on the layer:", forms)
        eqs = [sp.Eq(sp.Abs(forms[0]) ** 2, sp.Abs(f) ** 2) for f in forms[1:]]
        print("constant-modulus condition:", eqs)
        # test the Dicke indicator directly
        one = sp.Matrix([1] * len(layer))
        sol = sp.linsolve((sp.Matrix.hstack(*basis), one), lam, mu)
        print("delta_{n,k} in the intersection:", sol)
        # generic real/complex solve for t with |a_j + b_j t| all equal
        tr, ti = sp.symbols("tr ti", real=True)
        eqs2 = [sp.expand(sp.Abs(forms[0].subs(t, tr + sp.I * ti)) ** 2 - sp.Abs(f.subs(t, tr + sp.I * ti)) ** 2) for f in forms[1:]]
        print("constant-modulus solutions t:", sp.solve(eqs2, [tr, ti], dict=True))


if __name__ == "__main__":
    main()
