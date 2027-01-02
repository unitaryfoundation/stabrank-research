"""All independent four-letter expansions needed for the lift.

We choose a coordinate and a digit such that removing it has at most
one term more than the proved minimum. In the one-term case we also
enumerate supports with a single dependence, including duplicate words.
"""

from functools import lru_cache
from itertools import combinations
from math import gcd, lcm

from common import Q, fixed, levels, linehits, norm, v, weight3


def simple(W):
    t = norm(W)
    g = gcd(*(a for p in t for a in p)) or 1
    return tuple((x // g, y // g) for x, y in t)


def insert(groups, j):
    f = 3**j
    return tuple(sorted((b // f * 3 + d) * f + b % f for R, d in groups for b in R))


@lru_cache(4000)
def options(k, p, cap):
    return tuple(c for c in v.choices(k, p) if all(a + b <= k for a, b in zip(c, cap)))


@lru_cache(40000)
def inv3(s):
    V = v.data(3)[1]
    k = len(s)
    a, b = v.elimination([V[i] + tuple(int(i == j) for j in s) for i in s])
    d = lcm(*(abs(t[p]) for t, p in zip(a, b)))
    return d, tuple(
        tuple((p, t[j] * (d // t[p])) for t, p in zip(a, b) if t[j])
        for j in range(8, 8 + k)
    )


@lru_cache(50000)
def coeff3(w, k):
    if not k:
        return [((), 1, ())] if not any(map(any, w)) else []
    if not any(map(any, w)):
        return []
    if k > 5:
        raise ArithmeticError(k)
    out = []
    for s in v.hits(w, k):
        d, adj = inv3(s)
        a = tuple(
            (sum(w[p][0] * a for p, a in e), sum(w[p][1] * a for p, a in e))
            for e in adj
        )
        if all(map(any, a)):
            out.append((s, d, a))
    return out


def sub(v0, k):
    D = gcd(*(t for row in v0 for t in row)) or 1
    if D > 1:
        v0 = tuple((x // D, y // D) for x, y in v0)
    return coeff3(v0, k)


def which(P, C, k):
    """Return a usable coordinate and (excess, size, digit, counts) in every case."""
    res = []
    for j, (p, c) in enumerate(zip(P, C)):
        modes = []
        for a in v.choices(k, p):
            if any(x + y > k for x, y in zip(c, a)):
                continue
            opts = [
                (k - x - p[i], k - x, i)
                for i, x in enumerate(a)
                if k - x <= 5 and x <= 5
            ]
            if not opts:
                break
            e, l, i = min(opts)
            if e > 1:
                break
            modes.append((e, l, i, a))
        else:
            res.append(((sum(e for e, l, i, a in modes), len(modes)), j, modes))
    return min(res) if res else None


@lru_cache(2048)
def extras(b):
    data = v.data(3)[1]
    if not b:
        return []
    w = v.normals(data, b)
    assert w is not None
    D = []
    for j, h in enumerate(data):
        if any(sum(a * t for a, t in zip(h, u)) for u in w):
            continue
        r = b + (j,)
        u = tuple(x for x, y in v.solve_projected(data, tuple(zip(h, h)), b)) + (Q(-1),)
        D.append((r, u))
    return D


def recover(w, p, c, k, j):
    V = v.data(3)[1]
    A = levels(4, w, j)
    for e, l, i, X in which([p], [c], k)[2]:
        r = (i + 1) % 3
        u = (i + 2) % 3
        assert l == k - X[i] and e <= 1
        J = X[r]
        for h, d, t in coeff3(A[i], l):
            for L in combinations(range(l), J):
                B = tuple(h[x] for x in L)
                C = tuple(h[x] for x in range(l) if x not in L)
                Z = tuple(
                    (
                        x * d + sum(t[o][0] * V[h[o]][b] for o in L),
                        y * d + sum(t[o][1] * V[h[o]][b] for o in L),
                    )
                    for b, (x, y) in enumerate(A[u])
                )
                for D, F, _ in sub(Z, X[i]):
                    yield ((B, r), (C, u), (D, i)), False
        if e:
            # Reduce a dependent projection to a minimum basis, then
            # restore every word of its span. The coefficients vary along
            # one line, which must intersect the last group's span uniquely.
            for h, d, t in coeff3(A[i], l - 1):
                for g, line in extras(h):
                    for L in combinations(range(l), J):
                        B = tuple(g[x] for x in L)
                        C = tuple(g[x] for x in range(l) if x not in L)
                        if len(set(B)) != len(B) or len(set(C)) != len(C):
                            continue
                        Y = tuple(o for o in L if o != l - 1)
                        Z = tuple(
                            (
                                x * d + sum(t[o][0] * V[g[o]][b] for o in Y),
                                y * d + sum(t[o][1] * V[g[o]][b] for o in Y),
                            )
                            for b, (x, y) in enumerate(A[u])
                        )
                        D0 = tuple(
                            sum(line[o] * V[g[o]][b] for o in L) for b in range(8)
                        )
                        for D in linehits(Z, D0, X[i]):
                            yield ((B, r), (C, u), (D, i)), True


zero4 = ((0, 0, 0),) * 4


@lru_cache(16000)
def get4(W, k, cap=zero4):
    """None means undecided, never an empty list of possible expansions."""
    if not any(map(any, W)):
        return () if k else ((),)
    if k <= 0:
        return ()
    P = []
    for u in range(4):
        p = tuple(weight3(x) for x in levels(4, W, u))
        if max(p) > k or sum(p) > 2 * k or not options(k, p, cap[u]):
            return ()
        P.append(p)
    q = which(P, cap, k)
    if not q:
        return None
    _, j, _ = q
    out = []
    for h, dep in recover(W, P[j], cap[j], k, j):
        L = insert(h, j)
        if dep and fixed(4, W, L) is None:
            continue
        out.append(L)
    return tuple(sorted(set(out)))
