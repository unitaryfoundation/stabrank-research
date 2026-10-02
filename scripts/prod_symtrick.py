"""Symmetrisation trick: if psi = a u + b v with u, v stabilizer, then
     psi (x) psi = 2 a^2 u(x)u + 2 b^2 v(x)v - (a u - b v)(x)(a u - b v),
so chi(psi (x) psi) <= 2 + chi(a u - b v)^2, and <= 3 as soon as  a u - b v  is itself a
stabilizer state (rank 1).  Search all rank-2 decompositions of a target on k qubits and test.
usage: uv run --with numpy python scripts/prod_symtrick.py k [target=g]
"""
import sys, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import all_stab, weights
from dicke_common import is_stabilizer

k = int(sys.argv[1])
kind = sys.argv[2] if len(sys.argv) > 2 else "g"
w = weights(k)
psi = (w <= 1).astype(np.complex128) if kind == "g" else (w == int(kind)).astype(np.complex128)
V, ids = all_stab(k)
print(f"k={k} target={kind}: {len(V)} stabilizer states, |supp psi|={int((np.abs(psi)>1e-9).sum())}", flush=True)
D = 1 << k
# candidate pairs: psi in span(u,v).  Brute force over pairs is fine for k <= 3 (1080 states).
found = []
N = len(V)
supp = np.abs(V) > 1e-9
for i in range(N):
    u = V[i]
    # solve psi = a u + b v  =>  (psi - a u) parallel to v.  Instead: for each j>i least squares.
    for j in range(i + 1, N):
        M = np.stack([u, V[j]], 1)
        c, *_ = np.linalg.lstsq(M, psi, rcond=None)
        if np.linalg.norm(M @ c - psi) > 1e-9 or abs(c[0]) < 1e-9 or abs(c[1]) < 1e-9:
            continue
        d = c[0] * u - c[1] * V[j]
        if is_stabilizer(d, k):
            found.append((i, j, c))
print(f"rank-2 decompositions with (a u - b v) stabilizer: {len(found)}", flush=True)
for (i, j, c) in found[:3]:
    u, v = V[i], V[j]
    d = c[0] * u - c[1] * v
    lhs = np.kron(psi, psi)
    rhs = 2 * c[0] ** 2 * np.kron(u, u) + 2 * c[1] ** 2 * np.kron(v, v) - np.kron(d, d)
    ok = all(is_stabilizer(t, k) for t in (u, v, d))
    print(f"  u=id{ids[i]} v=id{ids[j]} coef={np.round(c,4)} residual={np.linalg.norm(lhs-rhs):.1e} "
          f"all-stab={ok} supports={int(supp[i].sum())},{int(supp[j].sum())},{int((np.abs(d)>1e-9).sum())}")
