#!/usr/bin/env python3
"""Round 30 route 15: exponent of L_V in the cell closure and in the n-free half-sum closure
(Prop 2.2 of attacks/round30-structure/15-multiplicity-form.md), against 2 ceil(log2 mu).
A state is (A, kap, lam, q): A a frozenset (flat), tau = i^kap * i^lam(x) * (-1)^q(x).
Usage:  r30_15_fam.py rand N M MU TRIALS SEED   |   r30_15_fam.py tower M_BLOCKS
"""
import itertools
import math
import random
import sys

import numpy as np

from r30_15_zi import MOD, lattice_exponent

PH = [(1, 0), (0, 1), (MOD - 1, 0), (0, MOD - 1)]


def par(x):
    return bin(x).count("1") & 1


def span(vs, a=0):
    S = {a}
    for v in vs:
        S |= {s ^ v for s in S}
    return frozenset(S)


def rand_state(rnd, n, A):
    lam = (rnd.randrange(1 << n), rnd.randrange(2)) if rnd.random() < 0.5 else (0, 0)
    Q = [(i, j) for i in range(n) for j in range(i + 1, n) if rnd.random() < 0.35]
    return (A, rnd.randrange(4), lam, (Q, rnd.randrange(1 << n)))


def lamv(st, x):
    return par(x & st[2][0]) ^ st[2][1]


def qv(st, x):
    Q, lin = st[3]
    return (sum((x >> i) & (x >> j) & 1 for i, j in Q) + par(x & lin)) & 1


def vec(n, A, k_of_x):
    return [PH[k_of_x(x) % 4] if x in A else (0, 0) for x in range(1 << n)]


def state_vec(n, st):
    return vec(n, st[0], lambda x: st[1] + lamv(st, x) + 2 * qv(st, x))


def closures(n, fam, mu):
    inter = {}
    for k in range(1, mu + 1):
        for T in itertools.combinations(range(len(fam)), k):
            S = frozenset.intersection(*[fam[l][0] for l in T])
            if S:
                inter[T] = S
    cell = [state_vec(n, (inter[T],) + fam[l][1:]) for T in inter for l in T]
    half = {}
    for T2, S2 in inter.items():
        for k in range(1, len(T2) + 1):
            for T in itertools.combinations(T2, k):
                for a in itertools.product((0, 1), repeat=k):
                    F = frozenset(x for x in S2 if all(lamv(fam[l], x) == a[c] for c, l in enumerate(T)))
                    if not F:
                        continue
                    for r in range(k + 1):
                        for Sb in itertools.combinations(T, r):
                            v = vec(n, F, lambda x: 2 * sum(qv(fam[l], x) for l in Sb))
                            half[tuple(map(tuple, v))] = v
    return inter, cell, list(half.values())


def rank(cols):
    M = np.array([[complex(*[c if c < MOD // 2 else c - MOD for c in z]) for z in col] for col in cols])
    return np.linalg.matrix_rank(M)


def rand_family(rnd, n, M, mu, same=0.3):
    fam, cnt, tries = [], [0] * (1 << n), 0
    while len(fam) < M and tries < 5000:
        tries += 1
        if fam and rnd.random() < same:  # reuse a support: same-flat pairs carry Fourier depth
            A = rnd.choice(fam)[0]
        else:
            d = rnd.randrange(2, n + 1)
            A = span([rnd.randrange(1, 1 << n) for _ in range(d)], rnd.randrange(1 << n))
        if all(cnt[x] < mu for x in A):
            st = rand_state(rnd, n, A)
            if rank([state_vec(n, s) for s in fam + [st]]) == len(fam) + 1:
                fam.append(st)
                for x in A:
                    cnt[x] += 1
    return fam, max(cnt)


def run_rand(n, M, mu, trials, seed):
    rnd = random.Random(seed)
    worst = {}
    for tr in range(trials):
        fam, muB = rand_family(rnd, n, M, mu)
        B = [state_vec(n, s) for s in fam]
        inter, cell, half = closures(n, fam, muB)
        eB = lattice_exponent(B, B)
        eC = lattice_exponent(B, B + cell)
        eH = lattice_exponent(B, B + half)
        lg = 2 * math.ceil(math.log2(muB)) if muB > 1 else 0
        print("trial %3d  M=%d mu=%d N=%3d  e_B=%s  e_cell=%s (%d)  e_half=%s (%d)  2ceil(log2 mu)=%d"
              % (tr, len(fam), muB, len(inter), eB, eC, len(cell), eH, len(half), lg), flush=True)
        assert eH is not None and eH <= 2 * muB, "Prop 2.2 violated"
        w = worst.setdefault(muB, [0, 0, 0])
        w[0], w[1], w[2] = max(w[0], eB), max(w[1], eC), max(w[2], eH)
    for m in sorted(worst):
        print("mu=%d: max e_B=%d, max e_cell=%d, max e_half=%d" % ((m,) + tuple(worst[m])))


def run_tower(m):
    n = 4 * m
    qb = lambda y: ((y & 1) & (y >> 1)) ^ (((y >> 2) & 1) & (y >> 3) & 1)  # noqa: E731
    B = []
    for S in itertools.product((0, 1), repeat=m):
        B.append([PH[2 * (sum(S[j] * qb((x >> 4 * j) & 15) for j in range(m)) % 2)]
                  for x in range(1 << n)])
    print("tower of %d sieve pairs (4 bits each): M=%d, exponent of L_V/L_B = %s (expect %d)"
          % (m, len(B), lattice_exponent(B, B), 2 * m))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "rand":
        run_rand(*(int(x) for x in a[1:6]))
    else:
        run_tower(int(a[1]))
