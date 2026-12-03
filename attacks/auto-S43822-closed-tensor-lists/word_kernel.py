"""Question WORD: least eigenvalue of principal submatrices of the Hamming kernel K(u,v) = mu^d(u,v) on {0,1}^m.
These are the Gram matrices of word lists over a closed pair with overlap mu (mu = 2^-1.5 for |000>,|+++>).
Compares min lambda over |W| = k with the subcube value (1-mu)^log2(k).
Usage: word_kernel.py m kmin kmax iters seed   (exhaustive when C(2^m,k) <= 20000, else local search)"""
import sys, itertools, math
import numpy as np

mu = 2 ** -1.5
m, kmin, kmax, iters, seed = map(int, sys.argv[1:6])
N = 2 ** m
pts = np.arange(N)
D = np.array([[bin(u ^ v).count("1") for v in pts] for u in pts])
K = mu ** D
lam = lambda W: np.linalg.eigvalsh(K[np.ix_(W, W)])[0]
rng = np.random.default_rng(seed)
for k in range(kmin, kmax + 1):
    sub = (1 - mu) ** math.log2(k)
    if math.comb(N, k) <= 20000:
        best = min((lam(list(W)), W) for W in itertools.combinations(range(N), k))
        how = "exhaustive"
    else:
        best = (2.0, None)
        for start in range(8):
            W = list(rng.choice(N, k, replace=False)); v = lam(W)
            for _ in range(iters):
                C = list(W); C[rng.integers(k)] = int(rng.integers(N))
                if len(set(C)) < k: continue
                w = lam(C)
                if w < v: W, v = C, w
            best = min(best, (v, tuple(sorted(W))))
        how = "local"
    v, W = best
    print(f"m={m} k={k} {how} lam={v:.6f} subcube={sub:.6f} ratio={v/sub:.4f} "
          f"exp={math.log(1/v)/math.log(k):.4f} W={list(W)}", flush=True)
