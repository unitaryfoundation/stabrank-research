"""Sector certificates for b-qubit letter sets (block version of S42043 / S42044).

For b-qubit stabilizer letters a with t_a = <a|T^b> != 0 let
  k(a,c) = <a|c> / (<a|T^b> <T^b|c>),   Xi = xi^b = F^(-b).
A set L is admissible if k|_L - q J - (Xi - q) I is PSD for some q in [0, Xi].
Prints, for each size s, how many s-sets are admissible, how many of them contain an
entangled letter, and examples. Uses block_search.stab_states.

usage: block_sector.py b smax [examples]
"""
import sys
from itertools import combinations
import numpy as np
from block_search import stab_states, W8, F


def is_product(v, b):
    """True if the b-qubit vector is a product state (all bipartitions rank 1)."""
    s = v.reshape([2] * b)
    for q in range(b):
        M = np.moveaxis(s, q, 0).reshape(2, -1)
        if np.linalg.svd(M, compute_uv=False)[1] > 1e-9:
            return False
    return True


def best_margin(Kl, Xi, grid=401):
    """max over q in [0, Xi] of lambda_min(Kl - qJ - (Xi-q)I); concave in q."""
    n = len(Kl)
    J = np.ones((n, n))
    I = np.eye(n)
    lo, hi = 0.0, Xi
    for _ in range(60):                      # ternary search on a concave function
        a = lo + (hi - lo) / 3
        c = hi - (hi - lo) / 3
        fa = np.linalg.eigvalsh(Kl - a * J - (Xi - a) * I)[0]
        fc = np.linalg.eigvalsh(Kl - c * J - (Xi - c) * I)[0]
        if fa < fc:
            lo = a
        else:
            hi = c
    q = (lo + hi) / 2
    return np.linalg.eigvalsh(Kl - q * J - (Xi - q) * I)[0], q


def main():
    b, smax = int(sys.argv[1]), int(sys.argv[2])
    nex = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    S = stab_states(b)
    t = np.array([1.0 + 0j])
    for _ in range(b):
        t = np.kron(t, np.array([1, W8]) / np.sqrt(2))
    ov = S.conj() @ t
    good = np.flatnonzero(np.abs(ov) > 1e-9)
    S, ov = S[good], ov[good]
    Xi = F ** (-b)
    K = (S.conj() @ S.T) / (ov[:, None] * ov.conj()[None, :])
    prod = np.array([is_product(v, b) for v in S])
    fid = np.abs(ov) ** 2 / F ** b
    print(f"b={b}: {len(S)} letters with t != 0 ({prod.sum()} product), Xi={Xi:.4f}")
    for s in range(2, smax + 1):
        tot = adm = ent = 0
        ex = []
        for L in combinations(range(len(S)), s):
            L = list(L)
            tot += 1
            m, q = best_margin(K[np.ix_(L, L)], Xi)
            if m >= -1e-10:
                adm += 1
                if not prod[L].all():
                    ent += 1
                    if len(ex) < nex:
                        ex.append((L, q, m))
        print(f"size {s}: {tot} sets, {adm} admissible, {ent} with an entangled letter")
        for L, q, m in ex:
            print("  ", L, "fid/F^b", np.round(fid[L], 4), f"q={q:.4f} margin={m:.2e}")
            for a in L:
                print("     ", np.round(S[a] * np.sqrt(2) ** b, 3))


if __name__ == "__main__":
    main()
