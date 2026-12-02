"""Numerical check of the connected compressed chain (note 01).

Usage: cluster_check.py n L seed [trials]

Builds psi_k, B_k (S40641), connectors Y_k = psi_{k-1} i^{r_k}, the frame
u_k = psi_{k-1}(-1)^{l_k}, z_k = psi_{k-1}(-1)^{r_k}, and reports: rank and
lambda_min of the list Phi+, consecutive overlaps, lambda_min of the frame,
whether span Phi+ = span frame, the largest number of states fixed by one
Pauli (by the shift identity b = A a, checked by brute force on samples).
"""
import sys
import numpy as np


def forms_values(forms, n):
    x = np.arange(2 ** n)
    bits = ((x[:, None] >> np.arange(n)) & 1).astype(np.int64)
    return (bits @ np.array(forms).T) % 2, bits


def phase(coeffs, vals):
    q = (vals @ np.array(coeffs)) % 4
    return (1j) ** q / np.sqrt(vals.shape[0])


def lam_min(vecs):
    g = vecs.conj() @ vecs.T
    return np.linalg.eigvalsh(g)[0]


def run(n, L, rng):
    ell = [rng.integers(0, 2, n) for _ in range(L)]
    r = [rng.integers(0, 2, n) for _ in range(L)]
    forms = ell + r
    vals, bits = forms_values(forms, n)
    lv, rv = vals[:, :L], vals[:, L:]
    def psi(k):
        return (1j) ** (lv[:, :k].sum(1) % 4)
    N = 2 ** n
    one = np.ones(N, complex)
    B = [psi(k - 1) * (-1j) ** lv[:, k - 1] for k in range(1, L + 1)]
    Y = [psi(k - 1) * (1j) ** rv[:, k - 1] for k in range(1, L + 1)]
    u = [one] + [psi(k - 1) * (-1.0) ** lv[:, k - 1] for k in range(1, L + 1)]
    z = [psi(k - 1) * (-1.0) ** rv[:, k - 1] for k in range(1, L + 1)]
    plus = [one]
    for k in range(L):
        plus += [B[k], Y[k]]
    P = np.array(plus) / np.sqrt(N)
    F = np.array(u + z) / np.sqrt(N)
    out = {}
    out["rank_plus"] = np.linalg.matrix_rank(P, tol=1e-9)
    out["lam_plus"] = lam_min(P)
    out["lam_phi"] = lam_min(np.array([one] + B) / np.sqrt(N))
    out["lam_frame"] = lam_min(F)
    out["rank_union"] = np.linalg.matrix_rank(np.vstack([P, F]), tol=1e-9)
    ov = [abs(np.vdot(P[0], P[1]))]
    for i in range(1, 2 * L):
        ov.append(abs(np.vdot(P[i], P[i + 1])))
    out["min_consecutive"] = min(ov)
    # Pauli counts by A = sum of odd-coefficient forms ff^T (mod 2)
    mats = []
    M = np.zeros((n, n), np.int64)
    mats.append(M.copy())  # state 1
    for k in range(L):
        Mk_prev = M.copy()
        M = (M + np.outer(ell[k], ell[k])) % 2
        mats.append(M.copy())  # B_{k+1}
        mats.append((Mk_prev + np.outer(r[k], r[k])) % 2)  # Y_{k+1}
    best = 0
    for a in range(1, 2 ** n):
        av = bits[a]
        imgs = [tuple((Am @ av) % 2) for Am in mats]
        _, counts = np.unique(np.array(imgs), axis=0, return_counts=True)
        best = max(best, counts.max())
    out["max_fixed"] = best
    # brute-force check of the shift identity on random (a, b)
    bad = 0
    for _ in range(40):
        a = rng.integers(1, 2 ** n)
        idx = rng.integers(0, len(plus))
        b = (mats[idx] @ bits[a]) % 2
        f = plus[idx]
        shifted = f[np.arange(N) ^ a] * (-1.0) ** ((bits ^ bits[a]) @ b % 2)
        ratio = shifted / f
        bad += int(np.ptp(np.angle(ratio * ratio[0].conj())) > 1e-9)
    out["shift_identity_failures"] = bad
    return out


def main():
    n, L, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    trials = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rng = np.random.default_rng(seed)
    for t in range(trials):
        o = run(n, L, rng)
        print(f"n={n} L={L} trial={t} " + " ".join(
            f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}"
            for k, v in o.items()), flush=True)


if __name__ == "__main__":
    main()
