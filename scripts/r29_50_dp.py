#!/usr/bin/env python3
"""Round 29 route 50: independent re-run of S1545 (route 47 Computed 4.1/4.2).
Usage: python scripts/r29_50_dp.py m L seed trials DSET [nsample]
  DSET: 1 | i | phi:c0,c1,c2,c3 (phi(y) = i^c_y).  Enumerates V cap D^atoms (zero excluded),
  exact depth, the edge-scheme bound, and checks nsample explicit decompositions exactly."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_50_lib as lib
import r29_50_dec as dec


def dset(spec):
    phi = {"1": [(1, 0), (1, 0)], "i": [(1, 0), (0, 1)]}.get(spec)
    if phi is None:
        phi = [lib.GV[int(c)] for c in spec.split(":")[1].split(",")]
    D = set()
    for b in itertools.product((0, 1), repeat=len(phi)):
        D.add((sum(p[0] * x for p, x in zip(phi, b)), sum(p[1] * x for p, x in zip(phi, b))))
    return sorted(D)


def enumerate_V(atoms, L, w, D):
    """all atom vectors with values in D satisfying w.c = 0, as arrays (re, im) of shape (N, K)."""
    K = len(atoms)
    sa = [[0] + list(range(3, 3 + 2 * L)), [1] + list(range(3 + 2 * L, 3 + 4 * L))]
    Dr = np.array([d[0] for d in D]); Di = np.array([d[1] for d in D])
    tups = np.array(list(itertools.product(range(len(D)), repeat=2 * L + 1)), dtype=np.int64)
    keys = []
    for a in (0, 1):
        wa = np.array([w[x] for x in sa[a]])
        keys.append((Dr[tups] @ wa, Di[tups] @ wa))
    out_r, out_i = [], []
    for g in range(len(D)):
        kg = (w[2] * D[g][0], w[2] * D[g][1])
        idx2 = {}
        for j, kk in enumerate(zip(keys[1][0].tolist(), keys[1][1].tolist())):
            idx2.setdefault(kk, []).append(j)
        I1, I2 = [], []
        for j, kk in enumerate(zip(keys[0][0].tolist(), keys[0][1].tolist())):
            for j2 in idx2.get((-kk[0] - kg[0], -kk[1] - kg[1]), ()):
                I1.append(j); I2.append(j2)
        I1, I2 = np.array(I1, dtype=np.int64), np.array(I2, dtype=np.int64)
        cr = np.zeros((len(I1), K), dtype=np.int64); ci = np.zeros_like(cr)
        cr[:, sa[0]] = Dr[tups[I1]]; ci[:, sa[0]] = Di[tups[I1]]
        cr[:, sa[1]] = Dr[tups[I2]]; ci[:, sa[1]] = Di[tups[I2]]
        cr[:, 2] = D[g][0]; ci[:, 2] = D[g][1]
        out_r.append(cr); out_i.append(ci)
    cr, ci = np.vstack(out_r), np.vstack(out_i)
    nz = (cr != 0).any(1) | (ci != 0).any(1)
    cr, ci = cr[nz], ci[nz]
    assert ((cr @ np.array(w)) == 0).all() and ((ci @ np.array(w)) == 0).all()
    return cr, ci, sa


def depths(cr, ci, rows, Ninv, den):
    xr, xi = cr[:, rows] @ Ninv.T, ci[:, rows] @ Ninv.T
    v = lib.gvv(xr, xi) - 2 * int(lib.v2v(np.array([den]))[0])
    return np.maximum(0, -v.min(1))


if __name__ == "__main__":
    m, L, seed, trials = map(int, sys.argv[1:5])
    D = dset(sys.argv[5])
    ns = int(sys.argv[6]) if len(sys.argv) > 6 else 200
    print("D =", D, flush=True)
    for t, ch in enumerate(lib.chains(m, L, seed, trials)):
        atoms, L_ = lib.cells(ch)
        P = lib.piece_matrix(ch, atoms)
        w = lib.relation(P)
        rows, Ninv, den = lib.coords(P, w)
        cr, ci, sa = enumerate_V(atoms, L, w, D)
        e = depths(cr, ci, rows, Ninv, den)
        ub = dec.bounds(cr, ci, sa, L)
        M = len(P[0])
        hist = {}
        for a, b in zip(e.tolist(), ub.tolist()):
            hist[(a, b)] = hist.get((a, b), 0) + 1
        print("chain %d n=%d M=%d K=%d w=%s |V cap D|=%d max depth %d, max UB %d, UB>=M: %d"
              % (t + 1, ch["n"], M, len(atoms), w, len(e), e.max(), ub.max(), int((ub >= M).sum())))
        print("  hist", dict(sorted(hist.items())), flush=True)
        dec.check_sample(ch, atoms, cr, ci, sa, L, ub, ns, M, random.Random(seed))
