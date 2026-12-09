"""Minimum of Psi_2 over the span of an S40641 compressed chain (run 137, S43108).

Psi_2(f) = 2^-n sum_{a,b} |<f|X^a Z^b|f>|^4, computed exactly by a Walsh-Hadamard
transform of g_a(x) = conj f(x) f(x+a) for every shift a.

Usage: chain_psi2.py n L restarts seed
Largest array: 2^n x 2^n complex128 (16 MiB at n = 10).
"""
import sys

import numpy as np
from scipy.optimize import minimize


def wht_rows(m, n):
    """Unnormalised Walsh-Hadamard transform along axis 1 of an (N, N) array."""
    N = m.shape[0]
    v = m.reshape((N,) + (2,) * n)
    for ax in range(1, n + 1):
        a = np.take(v, 0, axis=ax)
        b = np.take(v, 1, axis=ax)
        v = np.stack((a + b, a - b), axis=ax)
    return v.reshape(N, N)


def psi2(f, n):
    N = 1 << n
    f = f / np.linalg.norm(f)
    idx = np.arange(N)
    shifts = idx[:, None] ^ idx[None, :]          # row a, column x -> x ^ a
    g = np.conj(f)[None, :] * f[shifts]
    w = wht_rows(g, n)                            # <f|X^a Z^b|f> up to sign
    return float(np.sum(np.abs(w) ** 4)) / N


def chain(n, L, rng):
    """Phases 1, B_1, ..., B_L of S40641 as unit vectors on n qubits."""
    N = 1 << n
    x = (np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1
    ells = rng.integers(0, 2, size=(L, n))
    lx = (x @ ells.T) % 2                         # lx[x, j] = ell_j(x)
    psi = np.ones(N, dtype=complex)
    out = [np.ones(N, dtype=complex)]
    for k in range(L):
        out.append(psi * (-1j) ** lx[:, k])
        psi = psi * (1j) ** lx[:, k]
    return np.array(out) / np.sqrt(N), ells


def main():
    n, L, restarts, seed = (int(a) for a in sys.argv[1:5])
    rng = np.random.default_rng(seed)
    phases, ells = chain(n, L, rng)
    s = L + 1
    print(f"n={n} L={L} s={s} array {(1 << n) ** 2 * 16 / 2**20:.0f} MiB", flush=True)
    # sanity checks: a stabilizer state and T^n
    assert abs(psi2(phases[0], n) - 1) < 1e-9
    t = np.array([1, np.exp(1j * np.pi / 4)]) / np.sqrt(2)
    tn = t
    for _ in range(n - 1):
        tn = np.kron(tn, t)
    assert abs(psi2(tn, n) - 0.75 ** n) < 1e-9
    G = phases.conj() @ phases.T
    print(f"lambda_min(G) = {np.linalg.eigvalsh(G).min():.3e}", flush=True)

    def obj(p):
        c = p[:s] + 1j * p[s:]
        return psi2(c @ phases, n)

    best = (2.0, None)
    for r in range(restarts):
        p0 = rng.normal(size=2 * s)
        res = minimize(obj, p0, method="L-BFGS-B", options={"maxiter": 200})
        if res.fun < best[0]:
            best = (res.fun, res.x)
        print(f"restart {r}: Psi2 = {res.fun:.6f}  best = {best[0]:.6f}", flush=True)
    v = best[0]
    print(f"FINAL n={n} s={s} min Psi2 = {v:.6f}  log2(1/Psi2)/log2(s) = "
          f"{np.log2(1 / v) / np.log2(s):.4f}  s^-5 = {s ** -5.0:.3e}", flush=True)


if __name__ == "__main__":
    main()
