"""Extend a closed base list by one level state per qubit, with support of
dimension d - 2 at level d, and certify closedness by the general-support
level lemma (README, section 02); for m <= 6 also by streaming all stabilizer
states.

Convention: qubit j is bit j-1 (least significant first), so the face
F_d = {x : x_j = 0 for j > d} is the index range [0, 2^d) and the half
x_d = 1 of F_d is [2^{d-1}, 2^d). Closedness is invariant under qubit
permutations, so the streaming check of nested.py applies unchanged.

Level lemma (general support). V = span(list) inside F_{d-1}, closed. Add a
stabilizer state e with support A (linear, A not inside x_d = 0). Write e_0, e_1
for its restrictions to x_d = 0 and x_d = 1 (both as functions on F_2^{d-1}).
Then V + Ce is closed (its stabilizer rays are the list's and e) iff
  e_0 not in V, and  u Z^b T_t e_1 - e_0  not in V  whenever it is nonzero,
for u in {1,i,-1,-i}, b, t in F_2^{d-1}, where (T_t f)(x) = f(x + t).

Usage: tail2.py base.npy n_base m seed tries [verify]
base.npy: MSB convention of nested.py, last row |0...0>.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nested import closedness, phase_table  # noqa: E402

TOL = 1e-9
IPOW = np.array([1, 1j, -1, -1j])


def bitrev_perm(n):
    i = np.arange(2 ** n)
    r = np.zeros_like(i)
    for b in range(n):
        r |= ((i >> b) & 1) << (n - 1 - b)
    return r


def parity(a):
    p = np.zeros_like(a)
    while np.any(a):
        p ^= a & 1
        a = a >> 1
    return p


def basis(L):
    U, s, _ = np.linalg.svd(np.array(L).T, full_matrices=False)
    return U[:, s > 1e-9]


def random_state(d, j, rng, quad=True):
    """Stabilizer state with linear support of dim j in F_2^d, not inside x_d = 0.
    quad=False: real linear phase (-1)^{l.y} only."""
    while True:
        M = rng.integers(2, size=(j, d))
        if np.linalg.matrix_rank(M) < j:  # rank over R; recheck over F_2 below
            continue
        Y = (np.arange(2 ** j)[:, None] >> np.arange(j)) & 1
        pts = (Y @ M) % 2 @ (1 << np.arange(d))
        if len(set(pts.tolist())) == 2 ** j and np.any(pts >> (d - 1)):
            break
    l = rng.integers(2, size=j)
    Q = np.triu(rng.integers(2, size=(j, j)))
    if not quad:
        Q = np.diag(l)
        l = np.zeros(j, dtype=int)
    ex = (Y @ l + 2 * np.einsum("ai,ij,aj->a", Y, Q, Y)) % 4
    v = np.zeros(2 ** d, dtype=complex)
    v[pts] = IPOW[ex] / 2 ** (j / 2)
    return v


def admissible(e, U, d):
    """General-support level lemma test against V = span(U) in F_{d-1}."""
    h = 2 ** (d - 1)
    e0, e1 = e[:h], e[h:]
    P = lambda W: W - U @ (U.conj().T @ W)
    if np.linalg.norm(P(e0[:, None])) < 1e-7:
        return False
    x = np.arange(h)
    pe0 = P(e0[:, None])[:, 0]
    Zs = 1 - 2 * parity(x[None, :] & x[:, None])  # rows b, cols x
    for t in range(h):
        Te1 = e1[x ^ t]
        if not np.any(np.abs(Te1) > TOL):
            continue
        for u in IPOW:
            W = (u * Zs * Te1[None, :]).T  # h x h, columns over b
            nz = np.linalg.norm(W - e0[:, None], axis=0) > 1e-7
            R = np.linalg.norm(P(W) - pe0[:, None], axis=0)
            if np.any((R < 1e-7) & nz):
                return False
    return True


def main():
    path, nb, m, seed, tries = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    verify = len(sys.argv) > 6
    rng = np.random.default_rng(seed)
    B = np.load(path)[:, bitrev_perm(nb)]
    L = [v for v in B]  # last row = |0..0>
    for d in range(nb + 1, m + 1):
        L = [np.concatenate([v, np.zeros(2 ** (d - 1) - len(v))]) for v in L]
        U = basis(L)
        found, northo = None, 0
        for _ in range(tries):
            e = random_state(d, d - 2, rng)
            if any(abs(np.vdot(v, e[:len(v)])) > TOL for v in L[:-1]):
                continue
            northo += 1
            if admissible(e, U, d):
                found = e
                break
        if found is None:
            print(f"level {d}: no admissible state in {tries} tries ({northo} orthogonal)", flush=True)
            return
        L = [np.concatenate([v, np.zeros(2 ** d - len(v))]) for v in L]
        L.insert(-1, found)
        A = np.array(L)
        lam = np.linalg.eigvalsh(A.conj() @ A.T)[0]
        delta = 1 - sum(abs(v[0]) ** 2 for v in L[:-1])
        k = len(L)
        print(f"level {d}: k={k} delta={delta:.6g} lambda_min={lam:.6g} "
              f"log2(1/lam)={-np.log2(lam):.3f} exponent={-np.log2(lam) / np.log2(k):.3f}", flush=True)
        if verify and d <= 6:
            tables = {r: phase_table(r) for r in range(d + 1)}
            Uq = basis(L)
            inside, margin = closedness(Uq, d, tables)
            print(f"  streaming check d={d}: in-span={inside} (list {k}) margin={margin:.4g}", flush=True)
        np.save(os.path.join(HERE, f"tail-m{d}.npy"), A)


if __name__ == "__main__":
    main()
