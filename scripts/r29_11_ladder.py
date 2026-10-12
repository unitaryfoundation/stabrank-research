#!/usr/bin/env python3
"""Round 29 route 11: the ladder identity (11-enlargement.md Theorem B5.1).
For a quadratic q on F_2^k, write q = l0 + sum_j a_j b_j (symplectic reduction: pick u, w with
B(u,w) = 1, a(x) = B(x,w), b(x) = B(x,u), q <- q + a b), put p_j = a_j b_j, s_j = p_j + ... + p_r,
and check exactly that 1_{q=1} = sum_j (-1)^{s_{j+1} + l0} 1_{p_j = 1} + 1_{l0 = 1}, every term a
stabilizer state (flat support, quadratic sign).  Tests: the sieve target 1_{|x| = 1 mod 4} on the
odd coset of F_2^n (n = 5..12) and random quadratics.
Usage: uv run --with numpy python scripts/r29_11_ladder.py nmax trials seed
"""
import sys, random
import numpy as np


def bits(y, k):
    return [(y >> j) & 1 for j in range(k)]


def lin(c, y):
    return bin(c & y).count("1") & 1


def ladder(q, k):
    N = 1 << k
    q = q.copy()
    pairs = []
    while True:
        Bm = [[0 if i == j else q[(1 << i) | (1 << j)] ^ q[1 << i] ^ q[1 << j] ^ q[0] for j in range(k)] for i in range(k)]
        hit = [(i, j) for i in range(k) for j in range(k) if Bm[i][j]]
        if not hit:
            break
        i, j = hit[0]
        aw = sum(Bm[t][j] << t for t in range(k))  # a(x) = B(x, e_j)
        bu = sum(Bm[t][i] << t for t in range(k))  # b(x) = B(x, e_i)
        p = np.array([lin(aw, y) & lin(bu, y) for y in range(N)], dtype=np.int64)
        pairs.append(p)
        q ^= p
    l0 = q  # affine remainder
    terms = [np.where(l0 == 1, 1, 0)]  # 1_{l0 = 1}
    s = l0.copy()
    for p in reversed(pairs):
        terms.append(np.where(p == 1, 1 - 2 * s, 0))  # (-1)^{s_{j+1} + l0} 1_{p_j = 1}
        s = s ^ p
    return pairs, terms


def is_flat(S):
    S = list(S)
    if not S or len(S) & (len(S) - 1):
        return False
    p0 = S[0]
    span = {0}
    for x in S:
        d = x ^ p0
        if d not in span:
            span |= {z ^ d for z in span}
    return len(span) == len(S)


def check(q, k):
    pairs, terms = ladder(q, k)
    tot = sum(terms)
    ok = np.array_equal(tot, (q == 1).astype(np.int64))
    nz = [t for t in terms if np.any(t)]
    stab = all(is_flat(np.nonzero(t)[0]) for t in nz)  # sign is (-1)^{quadratic} by construction
    return ok, stab, len(pairs), len(nz)


if __name__ == "__main__":
    nmax, trials, seed = (int(a) for a in sys.argv[1:4])
    rng = random.Random(seed)
    for n in range(5, nmax + 1):
        k = n - 1  # odd coset: x = (z, 1 + |z|)
        q = np.zeros(1 << k, dtype=np.int64)
        for z in range(1 << k):
            w = bin(z).count("1") + (1 - bin(z).count("1") % 2)
            q[z] = 1 if w % 4 == 1 else 0  # q = 1 exactly on the sieve target
        ok, stab, r, nt = check(q, k)
        print("sieve n=%d: identity %s, terms stabilizer %s, r=%d (floor((n-1)/2)=%d), terms=%d" % (n, ok, stab, r, (n - 1) // 2, nt))
    bad = 0
    for _ in range(trials):
        k = rng.randrange(2, 10)
        Q = {(i, j): rng.randrange(2) for i in range(k) for j in range(i + 1, k)}
        a, c = rng.randrange(1 << k), rng.randrange(2)
        q = np.array([(c + lin(a, y) + sum(v for (i, j), v in Q.items() if (y >> i) & (y >> j) & 1)) % 2 for y in range(1 << k)], dtype=np.int64)
        ok, stab, r, nt = check(q, k)
        bad += (not ok) or (not stab)
    print("random quadratics: %d trials, failures %d" % (trials, bad))
