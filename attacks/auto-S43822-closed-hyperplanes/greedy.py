"""Greedy one-state-per-level closed lists: s* = |0^m> plus, for d = 3..m, one
stabilizer state e_d on the face F_d whose support is a linear subspace A_d of
dimension j_d >= 3 not inside x_d = 0, all e_d pairwise orthogonal. Then
delta = 1 - sum_d 2^{-j_d} bounds the in-span fidelity: F(W) <= delta.

Each e_d is certified by the general-support level lemma (tail2.py, README
section 02); for d <= verify_max the whole list is also checked by streaming
every stabilizer state (nested.closedness). LSB convention as in tail2.py.

Usage: greedy.py m seed tries [verify_max]
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nested import closedness, phase_table  # noqa: E402
from tail2 import basis, parity, random_state  # noqa: E402

TOL = 1e-9
IPOW = np.array([1, 1j, -1, -1j])


def admissible(e, U, d):
    h = 2 ** (d - 1)
    e0, e1 = e[:h], e[h:]
    P = lambda W: W - U @ (U.conj().T @ W)
    pe0 = P(e0[:, None])[:, 0]
    if np.linalg.norm(pe0) < 1e-7:
        return False
    x = np.arange(h)
    A0 = np.flatnonzero(np.abs(e0) > TOL)
    covered = np.zeros(h, bool)
    Zs = 1 - 2 * parity(x[None, :] & x[:, None])
    for t in range(h):
        if covered[t]:
            continue
        covered[t ^ A0] = True
        Te1 = e1[x ^ t]
        for u in IPOW:
            W = (u * Zs * Te1[None, :]).T
            nz = np.linalg.norm(W - e0[:, None], axis=0) > 1e-7
            R = np.linalg.norm(P(W) - pe0[:, None], axis=0)
            if np.any((R < 1e-7) & nz):
                return False
    return True


def main():
    m, seed, tries = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    vmax = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    quad = not (len(sys.argv) > 5 and sys.argv[5] == "linear")
    rng = np.random.default_rng(seed)
    s = np.zeros(4, dtype=complex)
    s[0] = 1
    L = [s]  # last element is s*
    for d in range(3, m + 1):
        L = [np.concatenate([v, np.zeros(2 ** (d - 1) - len(v))]) for v in L]
        U = basis(L)
        found = None
        for j in range(3, d + 1):
            northo = 0
            for _ in range(tries):
                e = random_state(d, j, rng, quad)
                if any(abs(np.vdot(v, e[:len(v)])) > TOL for v in L[:-1]):
                    continue
                northo += 1
                if admissible(e, U, d):
                    found = e
                    break
            if found is not None:
                break
            print(f"  level {d} j={j}: {northo} orthogonal of {tries}, none admissible", flush=True)
        L = [np.concatenate([v, np.zeros(2 ** d - len(v))]) for v in L]
        if found is None:
            print(f"level {d}: nothing admissible", flush=True)
            continue
        L.insert(-1, found)
        A = np.array(L)
        lam = np.linalg.eigvalsh(A.conj() @ A.T)[0]
        delta = 1 - sum(abs(v[0]) ** 2 for v in L[:-1])
        k = len(L)
        print(f"level {d}: j={j} k={k} delta={delta:.6g} lambda_min={lam:.6g} "
              f"log2(1/delta)={-np.log2(delta):.3f} exponent(delta)={-np.log2(delta) / np.log2(k):.3f}", flush=True)
        if d <= vmax:
            tables = {r: phase_table(r) for r in range(d + 1)}
            inside, margin = closedness(basis(L), d, tables)
            print(f"  streaming check: in-span={inside} list={k} margin={margin:.4g}", flush=True)
        np.save(os.path.join(HERE, f"greedy-m{d}-s{seed}.npy"), A)


if __name__ == "__main__":
    main()
