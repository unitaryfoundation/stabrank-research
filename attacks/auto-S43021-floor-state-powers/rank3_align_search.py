"""Search rank-3 vectors on n=5 qubits with small aligned fidelity a(f) (agent A, run 9).

a(f) = max_m F_m(f). By Lemma 11 of arXiv:1808.00128, F_1, F_2, F_3 <= F_0. On 5 qubits,
F_4 = (1 + max_P |<P>|)/8 (rank-16 stabilizer projectors are (I +- P)/2) and F_5 = 2^{-5/2}.
So a(f) = max(F_0, (1 + pmax)/8, 2^{-5/2}). Degree ratio = log2(1/a) / log2(3).

usage: rank3_align_search.py SAMPLES TOP SEED
"""
import sys
import numpy as np
from scipy.optimize import minimize
from stab_tools import Stab, pauli_max

N5 = 5


def aligned(S, f):
    F0, arg = S.fidelity(f)
    F4 = (1 + pauli_max(f)) / 8
    return max(F0, F4, 2 ** -2.5), F0, F4, arg


def witness(G, grid=48):
    """max over |y_i|=1, y_1=1 of y^* G^{-1} y; returns (value, best y)."""
    Gi = np.linalg.inv(G)
    th = np.exp(2j * np.pi * np.arange(grid) / grid)
    best, by = -1, None
    for a in th:
        y = np.stack([np.ones(grid), np.full(grid, a), th], axis=1)  # (grid, 3)
        v = np.einsum("gi,ij,gj->g", y.conj(), Gi, y).real
        j = int(np.argmax(v))
        if v[j] > best:
            best, by = v[j], y[j]
    return best, by


def main():
    samples, top, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    maxov = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    rng = np.random.default_rng(seed)
    S = Stab(N5)
    zero = np.zeros(2 ** N5, dtype=complex)
    zero[0] = 1
    # pool: states with 0 in support, k >= 1
    pool = [(k, a) for k in range(1, N5 + 1) for a in range(S.aff[k].shape[0])
            if maxov < 0.2 or 0 in S.aff[k][a]]
    cand = []
    for _ in range(samples):
        sts = [zero]
        for _ in range(2):
            k, a = pool[rng.integers(len(pool))]
            p = rng.integers(S.ph[k].shape[0])
            sts.append(S.state(k, a, p))
        M = np.stack(sts, axis=1)
        G = M.conj().T @ M
        if np.linalg.matrix_rank(G, tol=1e-9) < 3:
            continue
        if np.abs(G - np.eye(3)).max() > maxov + 1e-9:
            continue
        val, y = witness(G)
        cand.append((1.0 / val, M, G, y))
    cand.sort(key=lambda c: c[0])
    print(f"sampled={len(cand)} best witness bounds: {[round(c[0], 4) for c in cand[:10]]}", flush=True)
    cand = cand[:20 * top]
    scored = []
    for c in cand:
        a0 = np.linalg.solve(c[2], c[3])
        scored.append((aligned(S, c[1] @ a0)[0], c))
    scored.sort(key=lambda s: s[0])
    print(f"start objective, best: {[round(s[0], 4) for s in scored[:10]]}", flush=True)
    cand = [s[1] for s in scored]
    results = []
    for W, M, G, y in cand[:top]:
        a0 = np.linalg.solve(G, y)
        a0 = a0 / a0[0]

        def obj(x):
            a = np.array([1, x[0] + 1j * x[1], x[2] + 1j * x[3]])
            return aligned(S, M @ a)[0]

        x0 = [a0[1].real, a0[1].imag, a0[2].real, a0[2].imag]
        r = minimize(obj, x0, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 400})
        a = np.array([1, r.x[0] + 1j * r.x[1], r.x[2] + 1j * r.x[3]])
        A, F0, F4, arg = aligned(S, M @ a)
        ratio = np.log2(1 / A) / np.log2(3)
        results.append((A, F0, F4, W, ratio, np.round(G, 4), np.round(a, 5)))
        print(f"W={W:.4f} a={A:.5f} F0={F0:.5f} F4={F4:.5f} ratio={ratio:.4f}", flush=True)
    results.sort(key=lambda r: r[0])
    print("BEST", results[0][:5], flush=True)
    print("Gram\n", results[0][5], "\ncoeffs", results[0][6], flush=True)


if __name__ == "__main__":
    main()
