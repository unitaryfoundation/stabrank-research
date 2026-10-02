"""Exact rank-2 test for a target vector v on n qubits by projection-ray hashing.

v = a s + b t  (s,t stabilizer)  iff  the projections of s and t onto v^perp are
proportional (and neither s nor t is itself proportional to v).  We hash the canonical
ray of P_{v^perp}(s) over ALL stabilizer states, so the test is exhaustive.

usage: uv run --with numpy python scripts/dtop_rank2.py TARGET [n]
TARGETS: dicke_red n k   -> D^n_k reduced to n-1 qubits via the parity CNOT map
         ball1 n         -> 1_{|x|<=1} = delta_0 + W_n
         dicke n k       -> D^n_k itself
         weights n k1,k2,... -> 1_{|x| in set}
"""
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import (iter_stab_chunks, num_stab, project_out, ray_hash, state_by_id,
                         log, weights)


def target(args):
    kind = args[0]
    if kind == "dicke_red":
        n, k = int(args[1]), int(args[2])
        m = n - 1
        w = weights(m)
        # x_n = k mod 2 + sum(y) mod 2 ... weight-k strings: |y| = k (x_n=0) or |y| = k-1 (x_n=1)
        v = ((w == k) | (w == k - 1)).astype(np.complex128)
        return v, m, f"D^{n}_{k} reduced: 1_{{|y| in {{{k-1},{k}}}}} on {m} qubits"
    if kind == "ball1":
        n = int(args[1])
        w = weights(n)
        return (w <= 1).astype(np.complex128), n, f"1_{{|x|<=1}} on {n} qubits"
    if kind == "dicke":
        n, k = int(args[1]), int(args[2])
        return (weights(n) == k).astype(np.complex128), n, f"D^{n}_{k}"
    if kind == "wsigned":
        n = int(args[1])
        ks = [int(t) for t in args[2].split(",")]
        ls = [int(t) for t in args[3].split(",")]
        w = weights(n)
        v = np.isin(w, ks).astype(np.complex128) - np.isin(w, ls).astype(np.complex128)
        return v, n, f"1_{{|x| in {ks}}} - 1_{{|x| in {ls}}} on {n} qubits"
    if kind == "weights":
        n = int(args[1])
        ks = [int(t) for t in args[2].split(",")]
        w = weights(n)
        return np.isin(w, ks).astype(np.complex128), n, f"1_{{|x| in {ks}}} on {n} qubits"
    raise ValueError(kind)


def main():
    v, n, desc = target(sys.argv[1:])
    import os
    d = "attacks/round6/logs" if os.path.isdir("attacks/round6/logs") else "attacks/round5-Dtop/logs"
    fh = open(d + "/rank2_" + "_".join(sys.argv[1:]).replace(",", "-") + ".log", "a")
    log(f"=== rank-2 test for {desc}; {num_stab(n)} states", fh)
    Q = (v / np.linalg.norm(v))[None, :]
    t0 = time.time()
    hashes = []
    for V, ids in iter_stab_chunks(n):
        hashes.append(ray_hash(project_out(V, Q)))
    hashes = np.concatenate(hashes)
    log(f"enumerated in {time.time()-t0:.0f}s", fh)
    if (hashes == 0).any():
        log("RESULT: rank 1 (target is a stabilizer state)", fh)
        return
    uh, cnt = np.unique(hashes, return_counts=True)
    coll = uh[cnt >= 2]
    log(f"distinct rays {len(uh)}, colliding buckets {len(coll)}, max bucket {cnt.max()}", fh)
    if len(coll) == 0:
        log("RESULT: rank > 2 (no pair of stabilizer states spans the target)", fh)
        return
    member_ids = np.nonzero(np.isin(hashes, coll))[0]
    states = state_by_id(n, member_ids)
    hmem = hashes[member_ids]
    found = 0
    for hval in coll:
        mem = member_ids[hmem == hval]
        s, t = states[int(mem[0])], states[int(mem[1])]
        A = np.stack([s, t]).T
        coef, *_ = np.linalg.lstsq(A, v, rcond=None)
        res = np.linalg.norm(A @ coef - v)
        if res < 1e-8:
            found += 1
            if found <= 3:
                w = weights(n)
                log(f"decomposition (residual {res:.1e}): coef={np.round(coef,4)}", fh)
                for u in (s, t):
                    supp = np.abs(u) > 1e-9
                    hist = [int((supp & (w == k)).sum()) for k in range(n + 1)]
                    pts = np.nonzero(supp)[0]
                    ph = np.round(np.angle(u[supp]) / (np.pi / 2)).astype(int) % 4
                    log(f"   |supp|={int(supp.sum())} hist={hist} pts={pts.tolist()[:16]} i^phase={ph.tolist()[:16]}", fh)
    log(f"RESULT: rank {'2' if found else '>2'} ({found} valid decompositions among {len(coll)} buckets)", fh)


if __name__ == "__main__":
    main()
