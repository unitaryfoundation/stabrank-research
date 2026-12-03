"""Search for word lists W in {0,1}^m with small lambda_min(K_W), K(u,v) = mu^d(u,v), mu = 2^-1.5,
scored by e(W) = log(1/lambda_min)/log|W| (WORD_poly asks whether e stays bounded; stars give e -> 1).
Simulated annealing with single-bit flips of single words (words kept distinct). Starts: star, random.
Usage: word_anneal.py m k steps seed"""
import sys, math
import numpy as np

mu = 2 ** -1.5
m, k, steps, seed = map(int, sys.argv[1:5])
rng = np.random.default_rng(seed)

def lam(X):                                            # X: k x m 0/1 array
    D = (X[:, None, :] != X[None, :, :]).sum(-1)
    return np.linalg.eigvalsh(mu ** D)[0]

def run(X, label):
    v = lam(X); best = (v, X.copy()); T0 = 0.3
    for t in range(steps):
        T = T0 * (1 - t / steps) + 1e-3
        Y = X.copy(); i = rng.integers(k); j = rng.integers(m); Y[i, j] ^= 1
        if len({r.tobytes() for r in Y}) < k: continue
        w = lam(Y)
        if w < v or rng.random() < math.exp(-(math.log(w) - math.log(v)) / T):
            X, v = Y, w
            if v < best[0]: best = (v, X.copy())
    v = best[0]
    print(f"m={m} k={k} start={label} lam={v:.6e} lam*k={v*k:.4f} e={math.log(1/v)/math.log(k):.4f}", flush=True)
    return best

star = np.zeros((k, m), dtype=np.int8)
for i in range(1, min(k, m + 1)): star[i, i - 1] = 1
for i in range(m + 1, k): star[i] = rng.integers(0, 2, m)
run(star, "star")
for s in range(2):
    run(rng.integers(0, 2, (k, m)).astype(np.int8), f"random{s}")
