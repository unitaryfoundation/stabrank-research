"""Partition certificates for b-qubit letter sets (SDP), block sector method.

L admits a certificate if k|_L - sum_P w_P E_P is PSD for weights w_P >= 0 with
sum_P w_P = Xi = F^(-b), P over all set partitions of L, E_P(a,c) = [a ~_P c].
We maximise the margin m with k|_L - sum w_P E_P >= m I.

usage: block_cert.py b mode
  mode top+1 : L = (top letters) + one more letter, for every other letter
  mode top+2 : L = (top letters) + two entangled letters of fidelity >= 1/2 F^b ... F^b
"""
import sys
from itertools import combinations
import numpy as np
import cvxpy as cp
from block_search import stab_states, W8, F
from block_sector import is_product


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def margin(Kl, Xi):
    n = len(Kl)
    Ps = list(partitions(list(range(n))))
    Es = []
    for P in Ps:
        E = np.zeros((n, n))
        for c in P:
            E[np.ix_(c, c)] = 1
        Es.append(E)
    w = cp.Variable(len(Es), nonneg=True)
    m = cp.Variable()
    Kr, Ki = np.real(Kl), np.imag(Kl)
    M = sum(w[i] * Es[i] for i in range(len(Es)))
    # Hermitian PSD via real 2n x 2n embedding
    big = cp.bmat([[Kr - M - m * np.eye(n), -Ki], [Ki, Kr - M - m * np.eye(n)]])
    prob = cp.Problem(cp.Maximize(m), [big >> 0, cp.sum(w) == Xi])
    prob.solve()
    return m.value, {tuple(map(tuple, Ps[i])): w.value[i] for i in range(len(Es)) if w.value[i] > 1e-6}


def main():
    b, mode = int(sys.argv[1]), sys.argv[2]
    S = stab_states(b)
    t = np.array([1.0 + 0j])
    for _ in range(b):
        t = np.kron(t, np.array([1, W8]) / np.sqrt(2))
    ov = S.conj() @ t
    good = np.flatnonzero(np.abs(ov) > 1e-9)
    S, ov = S[good], ov[good]
    Xi = F ** (-b)
    K = (S.conj() @ S.T) / (ov[:, None] * ov.conj()[None, :])
    fid = np.abs(ov) ** 2 / F ** b
    prod = np.array([is_product(v, b) for v in S])
    top = list(np.flatnonzero(fid > 1 - 1e-9))
    m0, w0 = margin(K[np.ix_(top, top)], Xi)
    print(f"b={b} top letters {top}: margin {m0:.4e}")
    others = [a for a in range(len(S)) if a not in top]
    if mode == "top+1":
        for a in sorted(others, key=lambda a: -fid[a]):
            L = top + [a]
            m, w = margin(K[np.ix_(L, L)], Xi)
            tag = "prod" if prod[a] else "ENT "
            print(f"{tag} letter {a} fid/F^b {fid[a]:.4f} margin {m:+.4e}",
                  np.round(S[a] * np.sqrt(2) ** b, 3), flush=True)
    else:
        ent = [a for a in others if not prod[a] and fid[a] > 0.5]
        for a, c in combinations(ent, 2):
            L = top + [a, c]
            m, _ = margin(K[np.ix_(L, L)], Xi)
            print(f"ENT pair {a},{c} fid {fid[a]:.3f},{fid[c]:.3f} margin {m:+.4e}", flush=True)


if __name__ == "__main__":
    main()
