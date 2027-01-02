"""Rational support utilities. Indices of digit positions go from right to left."""

import sys
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import lcm
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import verify_25 as a
import verify_face as v

if not __debug__:
    raise RuntimeError("Run without Python optimization flags.")


def write(name, n, supports):
    with open(name, "w") as f:
        for s in supports:
            c = absrep(n, s)
            assert c
            d = lcm(*(q.denominator for p in c for q in p))
            print(
                len(s),
                d,
                *(x for j, (u, w) in zip(s, c) for x in (j, int(u * d), int(w * d))),
                file=f,
            )


def rows(file):
    with open(file) as f:
        for line in f:
            t = list(map(int, line.split()))
            k, d = t[:2]
            assert len(t) == 2 + 3 * k
            yield tuple(t[2::3]), tuple(zip(t[3::3], t[4::3])), d


def read_plain(file):
    with open(file) as f:
        return [tuple(map(int, line.split())) for line in f]


def plain(file, R):
    with open(file, "w") as f:
        for s in R:
            print(*s, file=f)


def amounts(n, s):
    W = [v.data(n)[0][w] for w in s]
    return tuple(
        tuple(sum(a[j] == i for a in W) for i in range(3)) for j in reversed(range(n))
    )


def residual(n, row, mask):
    s, c, d = row
    y = tuple(
        (a * d, b * d) for a, b in (v.zp(1 + i.bit_count()) for i in range(1 << n))
    )
    P = [i for i in range(len(s)) if mask >> i & 1]
    return v.vdiff(y, a.sumvec(n, [s[i] for i in P], [c[i] for i in P]))


@lru_cache(None)
def param(n, r):
    # R is a support with one redundant word and no higher redundancy
    V = v.data(n)[1]
    for i, u in enumerate(r):
        s = tuple(j for j in r if j != u)
        if v.elimination([V[j] for j in s]) is None:
            continue
        part = list(v.solve_projected(V, tuple(v.data(n)[2]), s))
        b = [x for x, y in v.solve_projected(V, tuple(zip(V[u], V[u])), s)]
        assert a.sumvec(n, s, part) == tuple(v.data(n)[2])
        part.insert(i, (0, 0))
        b.insert(i, Q(-1))
        assert all(not any(j) for j in a.sumvec(n, r, [(x, 0) for x in b]))
        return tuple(part), tuple(b)
    raise ArithmeticError("not single")


def linehits(r, h, k):
    # r + h t = B. r is a vector of complex pairs, h real, t complex pair.
    if not any(h):
        return
    H, L = v.dictionary(k)
    seen = 0
    by = {}
    possible = (1 << len(H)) - 1
    for row, mask in L:
        if not (mask & possible):
            continue
        z = sum(u * t for u, t in zip(row, h))
        a, b = [sum(x * y[g] for x, y in zip(row, r)) for g in (0, 1)]
        if not z:
            if a or b:
                possible &= ~mask
        else:
            t = (-Q(a, z), -Q(b, z))
            same = by.get(t, 0)
            possible &= ~(seen & mask & ~same)
            by[t] = same | mask
            seen |= mask
        if not possible:
            return
    possible &= seen
    while possible:
        x = possible & -possible
        yield H[x.bit_length() - 1]
        possible ^= x


def absrep(n, r):
    # Return None for any infeasible support, including zero-coefficient extensions
    B = v.data(n)[1]
    t = v.data(n)[2]
    g = v.elimination([B[i] for i in r])
    if g is None:
        return
    S = v.solve_projected(B, t, r)
    if all(map(any, S)) and a.sumvec(n, r, S) == tuple(t):
        return tuple(S)


def closures(n, s):
    d = v.data(n)[1]
    A = [d[i] + tuple(int(l == r) for l in range(len(s))) for r, i in enumerate(s)]
    R, I = v.elimination(A)
    assert max(I) < 1 << n
    F = len(d[0])
    mult = lcm(*(abs(a[i]) for a, i in zip(R, I)))
    T = defaultdict(list)
    closed = []
    o = {}
    for j, x in enumerate(d):
        if j in s:
            continue
        a = [y * mult for y in x] + [0] * len(s)
        for r, i in zip(R, I):
            b = x[i] * (mult // r[i])
            if b:
                a = [t - z * b for t, z in zip(a, r)]
        h = next((t for t in a[:F] if t), None)
        o[j] = tuple(Q(-z, mult) for z in a[F:])
        if h is None:
            closed.append(j)
        else:
            T[tuple(Q(z, h) for z in a[:F])].append((j, h))
    pairs = []
    for group in T.values():
        for (j, h), (k, g) in combinations(group, 2):
            H = [(a * g - b * h) for a, b in zip(o[j], o[k])]
            piv = {l: x for l, x in zip(s, H) if x}
            piv[j] = -g
            piv[k] = h
            pairs.append(piv)
    return {j: {**{i: a for i, a in zip(s, o[j]) if a}, j: -1} for j in closed}, pairs


def dependent(n, S, T):
    # For representations with two extra terms. All projectively possible
    # 1-nullity supports extending a minimum support or one extra.
    L = set()
    for s in S:
        D, G = closures(n, s)
        if D:
            raise ArithmeticError("not closed")
        for relation in G:
            L.add(v.canonical(n, tuple(set(s) | set(relation))))
    for s in T:
        D, G = closures(n, s)
        for x in D:
            L.add(v.canonical(n, tuple(s) + (x,)))
    return sorted(L)


# Re-export the exact three-letter tests to the other stages.
fixed, levels, norm = a.fixed, a.levels, a.norm
weight3, price, sumvec = a.weight3, a.price, a.sumvec
