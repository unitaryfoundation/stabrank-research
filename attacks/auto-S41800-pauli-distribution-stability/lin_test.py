"""Linearity test on D = {I,X,Y}^n under the T-weighted triple distribution mu.

mu: per qubit (P_j, Q_j, R_j) is (I,I,I) w.p. 1/4, and each of (I,a,a), (a,I,a), (a,a,I), a in {X,Y},
w.p. 1/8.  Marginals are p = (1/2, 1/4, 1/4).  For s: D -> {+1,-1}:
  eps(s) = Pr_mu[s(P) s(Q) s(R) = -1],   dist(s) = min over characters chi of Pr_p[s != chi],
characters chi_Q(P) = prod_j c_j(P_j) with c_j one of the four sign patterns (s_I, s_X, s_Y) = (1, +-1, +-1).
Prints max dist/eps over all s for n = 2 (exhaustive) and a local search for n = 3, 4.
"""
import itertools
import sys

import numpy as np


def triples(n):
    one = [((0, 0, 0), 0.25)]
    for a in (1, 2):
        one += [((0, a, a), 0.125), ((a, 0, a), 0.125), ((a, a, 0), 0.125)]
    idx, wts = [], []
    for combo in itertools.product(one, repeat=n):
        p = q = r = 0
        w = 1.0
        for (a, b, c), wt in combo:
            p, q, r, w = 3 * p + a, 3 * q + b, 3 * r + c, w * wt
        idx.append((p, q, r))
        wts.append(w)
    return np.array(idx), np.array(wts)


def marg(n):
    pm = np.array([1.0])
    for _ in range(n):
        pm = np.kron(pm, np.array([0.5, 0.25, 0.25]))
    return pm


def characters(n):
    one = [np.array([1, sx, sy]) for sx in (1, -1) for sy in (1, -1)]
    out = []
    for combo in itertools.product(one, repeat=n):
        v = np.array([1])
        for c in combo:
            v = np.kron(v, c)
        out.append(v)
    return np.array(out)


def measures(s, tri, tw, pm, chars):
    eps = tw[s[tri[:, 0]] * s[tri[:, 1]] * s[tri[:, 2]] < 0].sum()
    agree = chars @ (pm * s)
    dist = (1 - agree.max()) / 2
    return eps, dist


def ratio(s, data):
    eps, dist = measures(s, *data)
    return dist / eps if eps > 1e-12 else (0.0 if dist < 1e-12 else np.inf)


def main(seed):
    rng = np.random.default_rng(seed)
    n = 2
    data = (*triples(n), marg(n), characters(n))
    best = 0.0
    for bits in itertools.product((1, -1), repeat=3 ** n):
        best = max(best, ratio(np.array(bits), data))
    print(f"n=2 exhaustive: max dist/eps = {best:.4f}", flush=True)
    for n, restarts, steps in ((3, 200, 3000), (4, 60, 4000)):
        data = (*triples(n), marg(n), characters(n))
        N = 3 ** n
        best, beste = 0.0, None
        for _ in range(restarts):
            s = data[3][rng.integers(len(data[3]))].copy()
            k = rng.integers(1, max(2, N // 4))
            s[rng.choice(N, size=k, replace=False)] *= -1
            r = ratio(s, data)
            for _ in range(steps):
                t = s.copy()
                t[rng.integers(N)] *= -1
                rt = ratio(t, data)
                if rt >= r:
                    s, r = t, rt
            if r > best:
                best, beste = r, measures(s, *data)[:2]
        print(f"n={n} local search: max dist/eps = {best:.4f} (eps, dist) = {beste}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
