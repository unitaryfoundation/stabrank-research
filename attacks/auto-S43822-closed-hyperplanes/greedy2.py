"""Residual-chasing closed lists (README section 04).

s* = |0^m>; at level d add e = (g (x)|0>_d + rho Z^beta g (x)|1>_d)/sqrt2, g a unit
stabilizer state on qubits 1..d-1 found by hill climbing to maximise
    gain(g) = |<g|r>|^2 / (1 + ||g_perp||^2),
where r = s* - P_E s* is the residual (E = list without s*) and g_perp = g - P_E g.
Then delta = ||r||^2 drops by exactly gain(g). Each e is certified by lemma 02.1
(no enumeration); for d <= verify_max also by streaming every stabilizer state.
LSB convention: qubit j = bit j-1, F_d = [0, 2^d).

Usage: greedy2.py m seed restarts steps [verify_max]
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nested import closedness, phase_table  # noqa: E402

TOL = 1e-9
IPOW = np.array([1, 1j, -1, -1j])


def parity(a):
    p = np.zeros_like(a)
    while np.any(a):
        p ^= a & 1
        a = a >> 1
    return p


def basis(L):
    U, s, _ = np.linalg.svd(np.array(L).T, full_matrices=False)
    return U[:, s > 1e-9]


def state(n, M, a, l, Q):
    j = M.shape[0]
    Y = (np.arange(2 ** j)[:, None] >> np.arange(j)) & 1
    pts = ((Y @ M + a) % 2) @ (1 << np.arange(n))
    if len(np.unique(pts)) < 2 ** j:
        return None
    ex = (Y @ l + 2 * np.einsum("ai,ij,aj->a", Y, Q, Y)) % 4
    return pts, IPOW[ex] / 2 ** (j / 2)


def gain(sv, r, UE):
    pts, val = sv
    ov = np.vdot(val, r[pts])
    perp = 1.0 - (np.linalg.norm(UE[pts].conj().T @ val) ** 2 if UE.shape[1] else 0.0)
    return abs(ov) ** 2 / (1 + perp)


def climb(n, r, UE, rng, steps):
    j = int(rng.integers(1, n + 1))
    while True:
        M, a = rng.integers(2, size=(j, n)), rng.integers(2, size=n)
        l, Q = rng.integers(2, size=j), np.triu(rng.integers(2, size=(j, j)))
        sv = state(n, M, a, l, Q)
        if sv is not None:
            break
    best = gain(sv, r, UE)
    for _ in range(steps):
        M2, a2, l2, Q2 = M.copy(), a.copy(), l.copy(), Q.copy()
        mv = rng.integers(5)
        if j == 0 and mv in (0, 2, 3):
            mv = 4
        if mv == 0:
            M2[rng.integers(j), rng.integers(n)] ^= 1
        elif mv == 1:
            a2[rng.integers(n)] ^= 1
        elif mv == 2:
            l2[rng.integers(j)] ^= 1
        elif mv == 3:
            p, q = sorted(rng.integers(j, size=2))
            Q2[p, q] ^= 1
        else:
            if rng.random() < 0.5 and j > 0:
                k = rng.integers(j)
                M2, l2 = np.delete(M2, k, 0), np.delete(l2, k)
                Q2 = np.delete(np.delete(Q2, k, 0), k, 1)
            elif j < n:
                M2 = np.vstack([M2, rng.integers(2, size=n)])
                l2 = np.append(l2, rng.integers(2))
                Q2 = np.pad(Q2, ((0, 1), (0, 1)))
                Q2[:, -1] = rng.integers(2, size=len(Q2))
        sv2 = state(n, M2, a2, l2, Q2)
        if sv2 is None:
            continue
        g2 = gain(sv2, r, UE)
        if g2 >= best:
            M, a, l, Q, sv, best, j = M2, a2, l2, Q2, sv2, g2, M2.shape[0]
    return best, sv


def admissible(e, U, d):
    h = 2 ** (d - 1)
    e0, e1 = e[:h], e[h:]
    P = lambda W: W - U @ (U.conj().T @ W)
    pe0 = P(e0[:, None])[:, 0]
    if np.linalg.norm(pe0) < 1e-7:
        return False
    x = np.arange(h)
    A0 = np.flatnonzero(np.abs(e0) > TOL)
    lin = A0 ^ A0[0]
    covered = np.zeros(h, bool)
    Zs = 1 - 2 * parity(x[None, :] & x[:, None])
    for t in range(h):
        if covered[t]:
            continue
        covered[t ^ lin] = True
        Te1 = e1[x ^ t]
        for u in IPOW:
            W = (u * Zs * Te1[None, :]).T
            nz = np.linalg.norm(W - e0[:, None], axis=0) > 1e-7
            R = np.linalg.norm(P(W) - pe0[:, None], axis=0)
            if np.any((R < 1e-7) & nz):
                return False
    return True


def main():
    m, seed, restarts, steps = map(int, sys.argv[1:5])
    vmax = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    rng = np.random.default_rng(seed)
    L = [np.array([1.0 + 0j])]  # list on F_0; last element is s*
    for d in range(1, m + 1):
        n = d - 1
        L = [np.concatenate([v, np.zeros(2 ** n - len(v))]) for v in L]
        E, s = L[:-1], L[-1]
        UE = basis(E) if E else np.zeros((2 ** n, 0))
        r = s - UE @ (UE.conj().T @ s)
        U = basis(L)
        cands = [climb(n, r, UE, rng, steps) for _ in range(restarts)] if n else []
        if n == 0:
            cands = [(0.0, (np.array([0]), np.array([1.0 + 0j])))]
        cands.sort(key=lambda c: -c[0])
        found = None
        for gval, (pts, val) in cands[:40]:
            g = np.zeros(2 ** n, dtype=complex)
            g[pts] = val
            e = np.concatenate([g, g]) / np.sqrt(2)
            if admissible(e, U, d):
                found, fg, jg = e, gval, int(np.log2(len(pts)))
                break
        L = [np.concatenate([v, np.zeros(2 ** d - len(v))]) for v in L]
        if found is None:
            print(f"level {d}: no admissible candidate (best gain {cands[0][0]:.4g})", flush=True)
            continue
        L.insert(-1, found)
        A = np.array(L)
        lam = np.linalg.eigvalsh(A.conj() @ A.T)[0]
        UE = basis(L[:-1])
        r = L[-1] - UE @ (UE.conj().T @ L[-1])
        delta = np.linalg.norm(r) ** 2
        k = len(L)
        print(f"level {d}: dim(g)={jg} gain={fg:.4g} k={k} delta={delta:.4g} lambda_min={lam:.4g} "
              f"log2(1/delta)={-np.log2(delta):.3f} exponent={-np.log2(delta) / np.log2(k):.3f}", flush=True)
        if d <= vmax:
            tables = {q: phase_table(q) for q in range(d + 1)}
            inside, margin = closedness(basis(L), d, tables)
            print(f"  streaming check: in-span={inside} list={k} margin={margin:.4g}", flush=True)
        np.save(os.path.join(HERE, f"greedy2-m{d}-s{seed}.npy"), A)


if __name__ == "__main__":
    main()
