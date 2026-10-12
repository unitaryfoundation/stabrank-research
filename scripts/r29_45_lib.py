"""Route 45 (round 29, referee of route 44): independent helpers.

Points of F_2^n are ints p in [0, 2^n); coordinate k is (p >> k) & 1.
A stabilizer state is unnormalised: values in {0} u mu_4, stored as an int exponent
array e (e[p] = -1 off the support, e[p] in {0,1,2,3} meaning i^e on the support).
Generation: affine flat x0 + span(b_1..b_d), phase i^{sum c_j y_j} (-1)^{q(y)} in the
parameters y (c in {0,1}^d, q any quadratic with linear part); written independently
of the route 44 scripts.
"""
import itertools
import random
import numpy as np


def span(basis):
    s = [0]
    for b in basis:
        s = s + [v ^ b for v in s]
    return s


def all_flats(n):
    """All affine flats of F_2^n as (offset, basis) with distinct point sets."""
    seen, out = set(), []
    for d in range(n + 1):
        for B in itertools.combinations(range(1, 2 ** n), d):
            S = span(B)
            if len(set(S)) != 2 ** d:
                continue
            for x0 in range(2 ** n):
                key = frozenset(x0 ^ v for v in S)
                if key not in seen:
                    seen.add(key)
                    out.append((x0, list(B)))
    return out


def phases(d):
    """All exponent functions y -> sum c_j y_j + 2 q(y) mod 4 on F_2^d (as lists)."""
    pairs = [(j, k) for j in range(d) for k in range(j + 1, d)]
    for c in itertools.product((0, 1), repeat=d):
        for lin in itertools.product((0, 1), repeat=d):
            for qq in itertools.product((0, 1), repeat=len(pairs)):
                e = []
                for y in range(2 ** d):
                    yb = [(y >> j) & 1 for j in range(d)]
                    v = sum(c[j] * yb[j] for j in range(d)) + 2 * sum(lin[j] * yb[j] for j in range(d))
                    v += 2 * sum(qq[t] * yb[j] * yb[k] for t, (j, k) in enumerate(pairs))
                    e.append(v % 4)
                yield e


def state_from(n, x0, B, e):
    out = -np.ones(2 ** n, dtype=np.int64)
    for y in range(2 ** len(B)):
        p = x0
        for j in range(len(B)):
            if (y >> j) & 1:
                p ^= B[j]
        out[p] = e[y]
    return out


def all_states(n):
    """All stabilizer states up to global mu_4 phase (exponent arrays), deduplicated."""
    seen, out = set(), []
    for x0, B in all_flats(n):
        for e in phases(len(B)):
            s = state_from(n, x0, B, e)
            sup = np.nonzero(s >= 0)[0]
            key = tuple(np.where(s >= 0, (s - s[sup[0]]) % 4, -1))
            if key not in seen:
                seen.add(key)
                out.append(np.array(key, dtype=np.int64))
    return out


def random_state(n, rng):
    """Random stabilizer state: random flat of random dimension, random phase."""
    while True:
        d = rng.randrange(n + 1)
        B = [rng.randrange(1, 2 ** n) for _ in range(d)]
        if len(set(span(B))) == 2 ** d:
            break
    pairs = [(j, k) for j in range(d) for k in range(j + 1, d)]
    c = [rng.randrange(2) for _ in range(d)]
    lin = [rng.randrange(2) for _ in range(d)]
    qq = [rng.randrange(2) for _ in pairs]
    e = []
    for y in range(2 ** d):
        yb = [(y >> j) & 1 for j in range(d)]
        v = sum(c[j] * yb[j] + 2 * lin[j] * yb[j] for j in range(d))
        v += 2 * sum(qq[t] * yb[j] * yb[k] for t, (j, k) in enumerate(pairs))
        e.append(v % 4)
    return state_from(n, rng.randrange(2 ** n), B, e), n - d
