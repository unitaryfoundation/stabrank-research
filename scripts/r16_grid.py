"""R16: the block-grid search.  Fix ONE ordered partition of [m] into blocks of sizes
(b_1,...,b_t).  Every stabilizer state invariant under S_{b_1} x ... x S_{b_t} is a function of
the block weights (n_1,...,n_t), i.e. a vector in the grid C^{prod(b_j+1)}, and the map
{invariant functions on F_2^m} -> {functions on the grid} is a linear isomorphism.  Hence

    a family of such states spans Sym_m  <=>  their grid vectors span the grid image of Sym_m,

and the whole problem lives in dimension prod(b_j+1) instead of 2^m.  With blocks of size 5
(the largest size for which the symmetric stabilizer states span Sym_b) the grid is 6^t, so
m = 5t is reachable for t = 2,3,4 (grid 36, 216, 1296) while 2^m is 2^10, 2^15, 2^20.

Geometry: we weight the grid by the multiplicities mu(n) = prod C(b_j, n_j), i.e. work with
sqrt(mu) * v, so norms and projections agree with those of C^{2^m}.

usage:
  uv run --with numpy python scripts/r16_grid.py "5,5,5" seconds seed out.npz [cap] [seedfile]
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import onb
from r16_mb import mb_kernels


def defect(A, T):
    if len(A) == 0:
        return T.shape[0], T.copy()
    Q = onb(np.asarray(A))
    R = T - (T @ Q.conj().T) @ Q
    W = onb(R, tol=1e-9)
    return W.shape[0], W


def complete(D, T, S, rng, jitter=0.0, cap=400):
    """D: (n_atoms, G) rows normalised.  S: list of atom indices."""
    S = list(S)
    for _ in range(cap):
        d, W = defect(D[S], T)
        if d == 0:
            return S
        sc = np.sum(np.abs(W @ D.conj().T) ** 2, axis=0)
        if jitter:
            sc = sc * (1.0 + jitter * rng.standard_normal(sc.shape))
        sc[S] = -1.0
        j = int(np.argmax(sc))
        if sc[j] <= 1e-12:
            return None
        S.append(j)
    return None


def prune(D, T, S):
    S = list(S)
    changed = True
    while changed:
        changed = False
        for j in range(len(S) - 1, -1, -1):
            rest = S[:j] + S[j + 1:]
            if defect(D[rest], T)[0] == 0:
                S = rest
                changed = True
    return S


def main():
    prof = tuple(int(t) for t in sys.argv[1].split(","))
    budget = float(sys.argv[2])
    seed = int(sys.argv[3])
    out = sys.argv[4]
    cap = int(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != "-" else None
    seedfile = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] != "-" else None
    m = sum(prof)
    t0 = time.time()
    K, kd, shape = mb_kernels(prof, None, cross="all", cap=cap, seed=seed)
    G = int(np.prod(shape))
    idx = np.indices(shape).reshape(len(shape), -1)
    mult = np.ones(G)
    for j, b in enumerate(prof):
        mult = mult * np.array([math.comb(b, int(n)) for n in idx[j]])
    sq = np.sqrt(mult)
    D = K * sq[None, :]
    nz = np.linalg.norm(D, axis=1)
    keep = np.flatnonzero(nz > 1e-9)
    K = K[keep]
    D = D[keep]
    D = D / np.linalg.norm(D, axis=1)[:, None]
    tot = idx.sum(axis=0)
    T = np.array([(tot == k) * sq for k in range(m + 1)], dtype=np.complex128)
    T = T / np.linalg.norm(T, axis=1)[:, None]
    print(f"profile {prof}  m={m}  grid {shape} ({G})  atoms {D.shape[0]}  target dim "
          f"{T.shape[0]}  ({time.time()-t0:.1f}s)", flush=True)
    rng = np.random.default_rng(seed)
    if seedfile:
        S = list(np.load(seedfile)["sel"])
    else:
        S = complete(D, T, [], rng, jitter=0.2)
    S = prune(D, T, S)
    best = list(S)
    np.savez(out, sel=np.arange(len(best)), K=K[np.array(best)], prof=np.array(prof))
    print(f"start {len(best)}  log2/m={math.log2(len(best))/m:.5f}", flush=True)
    cur = list(best)
    it, since = 0, 0
    while time.time() - t0 < budget:
        it += 1
        kmax = max(3, min(max(10, len(cur) // 6), len(cur) // 2))
        if rng.random() < 0.1:
            kmax = max(3, len(cur) // 2)
        k = min(int(rng.integers(2, kmax + 1)), len(cur) - 1)
        drop = set(rng.choice(len(cur), size=k, replace=False).tolist())
        keep = [cur[i] for i in range(len(cur)) if i not in drop]
        S = complete(D, T, keep, rng,
                     jitter=0.0 if it % 4 == 0 else float(rng.uniform(0.05, 0.8)),
                     cap=k + 14)
        since += 1
        if S is None:
            continue
        S = prune(D, T, S)
        if len(S) <= len(cur) or (len(S) == len(cur) + 1 and rng.random() < 0.03):
            cur = S
        if len(S) < len(best):
            best = list(S)
            since = 0
            np.savez(out, sel=np.arange(len(best)), K=K[np.array(best)], prof=np.array(prof))
            print(f"  it {it}: BEST {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if since > 300:
            cur = list(best)
            since = 0
        if it % 500 == 0:
            print(f"  it {it} cur {len(cur)} best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
    print(f"RESULT profile {prof} m={m}: S(m) <= {len(best)}  "
          f"log2/m={math.log2(len(best))/m:.5f}  iters={it}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
