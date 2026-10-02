"""R16: search for a small set of stabilizer states whose span contains Sym_m,
over the 2-block dictionary of r16_common (products of symmetric stabilizer states on
the two blocks of an arbitrary bipartition, with optional cross term (-1)^{n1 n2} and
optional global parity restriction).

Greedy on the SUBSPACE criterion (round 6's): the gain of an atom a is
||W^* a||^2 / ||a||^2 where W is an orthonormal basis of P_{span(S)^perp} Sym_m, so
atoms already inside span(S) score 0 and atoms whose residual lies inside the missing
symmetric directions score 1.  Then prune, then drop-k local search.

usage: uv run --with numpy python scripts/r16_span.py m iters seed [out.npz] [seedfile]
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2, dicke_onb, onb


def defect(A, T):
    """(dim of Sym not yet spanned, orthonormal basis W of the missing part)."""
    if len(A) == 0:
        return T.shape[0], T.copy()
    Q = onb(np.asarray(A))
    R = T - (T @ Q.conj().T) @ Q
    W = onb(R, tol=1e-9)
    return W.shape[0], W


def scores(D, W, jitter, rng):
    """score[b1][ki,bi] = sum_j |<a,W_j>|^2 / ||a||^2."""
    out = None
    for j in range(W.shape[0]):
        c = D.corr(W[j])
        if out is None:
            out = {b: np.abs(v) ** 2 for b, v in c.items()}
        else:
            for b in out:
                out[b] += np.abs(c[b]) ** 2
    if jitter:
        for b in out:
            out[b] *= 1.0 + jitter * rng.standard_normal(out[b].shape)
    return out


def best_atom(sc, banned):
    bb, bk, bi, bv = None, None, None, -1.0
    for b, M in sc.items():
        f = M.copy()
        for (b2, k2, i2) in banned:
            if b2 == b:
                f[k2, i2] = -1.0
        j = int(np.argmax(f))
        k, i = divmod(j, f.shape[1])
        if f[k, i] > bv:
            bb, bk, bi, bv = b, k, i, float(f[k, i])
    return (bb, bk, bi), bv


def complete(D, T, S, vecs, rng, jitter=0.0, cap=400):
    S, vecs = list(S), list(vecs)
    for _ in range(cap):
        d, W = defect(vecs, T)
        if d == 0:
            return S, vecs
        sc = scores(D, W, jitter, rng)
        a, val = best_atom(sc, set(S))
        if val <= 1e-12:
            return None, None
        S.append(a)
        vecs.append(D.atom(*a))
    return None, None


def prune(D, T, S, vecs):
    S, vecs = list(S), list(vecs)
    changed = True
    while changed:
        changed = False
        for j in range(len(S) - 1, -1, -1):
            rest = vecs[:j] + vecs[j + 1:]
            if defect(rest, T)[0] == 0:
                S.pop(j)
                vecs.pop(j)
                changed = True
    return S, vecs


def main():
    m = int(sys.argv[1])
    iters = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    out = sys.argv[4] if len(sys.argv) > 4 else f"/tmp/r16_m{m}.npz"
    seedfile = sys.argv[5] if len(sys.argv) > 5 else None
    t0 = time.time()
    D = Dict2(m)
    T = dicke_onb(m)
    print(f"m={m} dict counts (kernels, subsets) per b1: {D.counts}  total {D.total}", flush=True)
    rng = np.random.default_rng(seed)
    if seedfile:
        z = np.load(seedfile, allow_pickle=True)
        S = [tuple(int(t) for t in a) for a in z["ids"]]
        vecs = [D.atom(*a) for a in S]
        print(f"seeded with {len(S)} atoms, defect {defect(vecs, T)[0]}", flush=True)
    else:
        S, vecs = complete(D, T, [], [], rng)
        print(f"cold greedy: {len(S)} ({time.time()-t0:.0f}s)", flush=True)
    S, vecs = prune(D, T, S, vecs)
    best, bestv = S, vecs
    print(f"after prune: {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
          f"({time.time()-t0:.0f}s)", flush=True)
    np.savez(out, ids=np.array(best), vecs=np.array(bestv))
    for it in range(iters):
        k = int(rng.integers(2, 6))
        k = min(k, len(best) - 1)
        drop = rng.choice(len(best), size=k, replace=False)
        keep = [best[i] for i in range(len(best)) if i not in drop]
        keepv = [bestv[i] for i in range(len(best)) if i not in drop]
        jit = 0.0 if it % 3 == 0 else 0.3
        S2, v2 = complete(D, T, keep, keepv, rng, jitter=jit, cap=k + 8)
        if S2 is None:
            continue
        S2, v2 = prune(D, T, S2, v2)
        if len(S2) < len(best):
            best, bestv = S2, v2
            np.savez(out, ids=np.array(best), vecs=np.array(bestv))
            print(f"  it {it}: improved to {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if it % 25 == 0:
            print(f"  it {it} best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
    print(f"RESULT m={m} S(m) <= {len(best)}  log2/m={math.log2(len(best))/m:.5f}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
