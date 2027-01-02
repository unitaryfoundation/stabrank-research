"""Extend independent starting supports after the first integer filter."""

import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm

from common import amounts, levels, price, residual, rows, sumvec, v
from four import get4, insert, options, simple


def fits(C, W, k):
    return all(x + y <= k for a, b in zip(C, W) for x, y in zip(a, b))


def choose(P, C, k):
    """Choose one coordinate and a best contraction for each feasible count triple."""
    R = []
    for j, (p, c) in enumerate(zip(P, C)):
        D = []
        for a in options(k, p, c):
            D.append(min((k - x - p[i], k - x, i, a) for i, x in enumerate(a)))
        R.append(((max(x[:2] for x in D), len(D)), j, D))
    return min(R)


def getmode(P, C, k):
    L = []
    for j, (p, c) in enumerate(zip(P, C)):
        R = options(k, tuple(p), c)
        if not R:
            return ()
        for i in range(3):
            if not any(a[i] == k - p[i] for a in R):
                continue
            if sum(p) > 2 * k:
                raise ArithmeticError("overfull")
            L.append(((sum(a[i] != k - p[i] for a in R), len(R), p[i]), j, i))
    return tuple(sorted(L))


def strengthen(k, w, C, P):
    """A price can be increased only after ruling out equality exactly.

    A minimum is independent. None (a cost we did not resolve) is never
    used to increase the price.
    """
    P = [list(p) for p in P]
    done = set()
    while True:
        L = getmode(P, C, k)
        if not L:
            return
        changed = False
        for _, j, i in L:
            l = P[j][i]
            if (j, i, l) in done:
                continue
            done.add((j, i, l))
            T = simple(levels(5, w, j)[i])
            if get4(T, l) == ():
                P[j][i] += 1
                changed = True
                break
        if not changed:
            return tuple(tuple(p) for p in P)


@lru_cache(20000)
def vals4(t, s):
    z = v.solve_projected(v.data(4)[1], t, s)
    assert all(map(any, z)) and sumvec(4, s, z) == t
    d = lcm(*(x.denominator for xy in z for x in xy))
    return d, tuple((int(a * d), int(b * d)) for a, b in z)


def divide4(Y, l, d, a, S):
    V = v.data(4)[1]
    r = (d + 1) % 3
    u = (d + 2) % 3
    for g in S:
        D, z = vals4(Y[d], g)
        base = tuple((x * D, y * D) for x, y in Y[u])
        for B in combinations(range(l), a[r]):
            q = tuple(g[i] for i in B)
            o = tuple(g[i] for i in range(l) if i not in B)
            H = tuple(
                (
                    x + sum(z[h][0] * V[g[h]][b] for h in B),
                    y + sum(z[h][1] * V[g[h]][b] for h in B),
                )
                for b, (x, y) in enumerate(base)
            )
            yield ((q, r), (o, u)), H


@lru_cache(1024)
def more4(h):
    # Compute all allowed redundant 4-words, including repetitions
    V = v.data(4)[1]
    K = v.normals(V, h)
    for_list = []
    for i, t in enumerate(V):
        if any(sum(a * b for a, b in zip(t, w)) for w in K):
            continue
        c = tuple(x for x, y in v.solve_projected(V, tuple(zip(t, t)), h))
        d = lcm(*(x.denominator for x in c))
        B = tuple(int(x * d) for x in c) + (-d,)
        for_list.append((h + (i,), B))
    return for_list


def reduce_line(Z, D):
    i = next(i for i, x in enumerate(D) if x)
    x, y = Z[i]
    T = simple(tuple((D[i] * u - x * q, D[i] * v - y * q) for q, (u, v) in zip(D, Z)))
    d = gcd(*D)
    if D[i] < 0:
        d = -d
    return T, tuple(x // d for x in D)


def isword(D):
    V = v.data(4)[1]
    if D in V:
        return V.index(D)
    E = tuple(-x for x in D)
    if E in V:
        return V.index(E)
    return None


@lru_cache(12000)
def shortcut(W, D):
    u = isword(D)
    assert u is not None
    # Use two distinct points on the line. Any valid 4-set extends to
    # a basis of at least one point, including the direction word.
    sols = set()
    for p in (13, 17):
        Z = tuple((a + D[i] * p, b) for i, (a, b) in enumerate(W))
        B = get4(Z, 5)
        assert B is not None
        for h in B:
            if u in h:
                sols.add(tuple(i for i in h if i != u))
    return sols


def affine(Y, t, L, a, j, C, k):
    """Recover the extra cases with a single dependence on four letters."""
    V = v.data(4)[1]
    r = (t + 1) % 3
    u = (t + 2) % 3
    terms = get4(simple(Y[t]), L - 1)
    assert terms is not None and a[t] == 4
    for h in terms:
        d, co = vals4(Y[t], h)
        for U, F in more4(h):
            if not fits(C[:j] + C[j + 1 :], amounts(4, U), k):
                continue
            for B in combinations(range(L), a[r]):
                q = tuple(U[x] for x in B)
                o = tuple(U[x] for x in range(L) if x not in B)
                if len(set(q)) != len(q) or len(set(o)) != len(o):
                    continue
                E = tuple(x for x in B if x < L - 1)
                Z = tuple(
                    (
                        d * x + sum(co[p][0] * V[U[p]][z] for p in E),
                        d * y + sum(co[p][1] * V[U[p]][z] for p in E),
                    )
                    for z, (x, y) in enumerate(Y[u])
                )
                D = tuple(sum(F[p] * V[U[p]][z] for p in B) for z in range(16))
                # D=0 would give a dependence in the unprojected group.
                if not any(D):
                    continue
                for R in shortcut(*reduce_line(Z, D)):
                    yield insert(((q, r), (o, u), (R, t)), j)


def five(w, k, C, hist):
    # k is globally the largest digit count. The support in the other
    # two groups supplies a second lower bound on projected costs.
    P = []
    for j, c in enumerate(C):
        need = []
        for i, Y in enumerate(levels(5, w, j)):
            p = price(4, Y)
            if p > k:
                return
            need.append(p)
            if sum(max(a, b) for a, b in zip(need, c)) + sum(c[i + 1 :]) > 2 * k:
                return
        P.append(tuple(need))
    hist["three-letter test"] += 1
    P = strengthen(k, w, C, P)
    if P is None:
        return
    hist["four-letter test"] += 1
    (_, j, cases) = choose(P, C, k)
    Y = levels(5, w, j)
    if any(e for e, _, _, _ in cases):
        hist["one extra term"] += 1
    for e, L, t, a in cases:
        assert e <= 1
        S = get4(simple(Y[t]), L)
        assert S is not None
        for R, Z in divide4(Y, L, t, a, S):
            if not fits(C[:j] + C[j + 1 :], amounts(4, R[0][0] + R[1][0]), k):
                continue
            B = get4(simple(Z), a[t])
            assert B is not None
            for T in B:
                yield insert(R + ((T, t),), j)
        if e:
            yield from affine(Y, t, L, a, j, C, k)


def main(n):
    goal = {4: 17, 5: 26}[n]
    seeds = list(rows("four.txt" if n == 4 else "five.txt"))
    C = {}
    hist = Counter()
    with open(f"passes{n}.txt") as f, open(f"raw{n + 1}.txt", "w") as out:
        for idx, line in enumerate(f):
            if idx % 5000 == 4999:
                print("Processed", idx + 1, "splits", dict(hist))
            i, m = map(int, line.split())
            s = seeds[i][0]
            k = goal - len(s)
            if i not in C:
                C[i] = amounts(n, s)
            cap = C[i]
            w = residual(n, seeds[i], m)
            if n == 4:
                L = get4(simple(w), k, cap)
                assert L is not None
            else:
                L = five(w, k, cap, hist)
            h = 3**n
            start = tuple(t + 2 * h * ((m >> u) & 1) for u, t in enumerate(s))
            for B in L:
                if not fits(cap, amounts(n, B), k):
                    continue
                hist["supports"] += 1
                print(*start, *(b + h for b in B), file=out)
    print("Finished", dict(hist))
    if n == 5:
        assert hist["three-letter test"] == 17974 and hist["four-letter test"] == 3565
        assert hist["one extra term"] == 16


if __name__ == "__main__":
    print(
        "Largest support dictionary 80730 x 5 and caches of at most 100000 projected inputs"
    )
    main(int(sys.argv[1]))
