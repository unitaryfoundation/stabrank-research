"""For a stored decomposition of W_a x W_b, compute for every Hermitian Pauli
Q = X^u Z^v (u with even weight on each side) and both signs the drop
r - dim span{Pi^eps_Q s_k}, and report the maximum."""
import sys, os, itertools, time
import numpy as np
from stabtools import *
D = "/Users/vincent.russo/Projects/genesis/dicke/proofs/w_tensor_w_data"
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
n = a + b; N = 1 << n
terms = load_npz(os.path.join(D, f))
T = [canonical(t) for t in terms]
co = fit_coeffs_exact(T, target(a, b))
T = [T[k] for k in range(len(T)) if co[k] != (0, 0)]
r = len(T)
M = np.stack([t.astype(complex) for t in T], axis=1)  # N x r
B = ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
pc = B.sum(1)
def pauli_apply(Mat, u, v):
    # (X^u Z^v) |x> = (-1)^{v.x} |x+u>, applied to each column
    sign = 1 - 2 * ((B @ B[v]) & 1)
    # phase so that Hermitian: theta = i^{|u&v|}
    theta = (1j) ** (popcount(u & v) % 4)
    out = np.empty_like(Mat)
    out[np.arange(N) ^ u, :] = (sign[:, None] * Mat)
    return theta * out
best = (0,)
t0 = time.time()
counts = {}
maskL = ((1 << a) - 1) << b; maskR = (1 << b) - 1
for u in range(N):
    if popcount(u & maskL) % 2 or popcount(u & maskR) % 2:
        continue
    for v in range(N):
        if u == 0 and v == 0:
            continue
        QM = pauli_apply(M, u, v)
        for eps in (1, -1):
            P = (M + eps * QM) / 2
            rk = np.linalg.matrix_rank(P, tol=1e-8)
            drop = r - rk
            counts[drop] = counts.get(drop, 0) + 1
            if drop > best[0]:
                best = (drop, bits(u, n), bits(v, n), eps)
print(f"{f}: r={r}, drop histogram {dict(sorted(counts.items()))}, best {best}, {time.time()-t0:.0f}s")
