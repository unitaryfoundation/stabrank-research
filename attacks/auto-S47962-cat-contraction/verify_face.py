"""Exact minimum word counts in Bevins's three-letter face-state alphabet.

Python 3.10+, no dependencies.  Words are in ternary order on a,b,-c.
Each target coefficient pair (x,y) means x+y*z with z*z=z-1.
See FACE_RANK.md for the reduction from arbitrary supports.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def zp(e):
    return ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))[e % 6]


def mul(u, v):
    a, b = u
    c, d = v
    return a * c - b * d, a * d + b * c + b * d


def conj(u):
    return u[0] + u[1], -u[1]


@lru_cache(None)
def data(n):
    words = list(product(range(3), repeat=n))
    letters = ((1, 0), (0, 1), (-1, -1))
    vectors = [
        tuple(prod(letters[x][b] for x, b in zip(w, u)) for u in product(range(2), repeat=n))
        for w in words
    ]
    target = [zp(i.bit_count()) for i in range(2**n)]
    return words, vectors, target


def num(w):
    y = 0
    for k in w:
        y = 3 * y + k
    return y


def elimination(cols):
    # Scaled Gauss-Jordan without division. Limit coefficient growth only
    # when necessary by dividing the common gcd of a row.
    from math import gcd

    A = [list(r) for r in cols]
    order = []
    for i in range(len(A)):
        p = next((j for j, x in enumerate(A[i]) if x), None)
        if p is None:
            return None
        u = A[i][p]
        for j, row in enumerate(A):
            if i != j and row[p]:
                v = row[p]
                s = [u * a - v * b for a, b in zip(row, A[i])]
                g = gcd(*s)
                A[j] = [a // g for a in s] if g > 1 else s
        order.append(p)
    return A, order


@lru_cache(1024)
def solution(n, s):
    _, vectors, target = data(n)
    # Append the real and z parts as additional columns. Every pivot must
    # lie in a dictionary column. Zero tails test exact membership.
    rows = list(zip(*[vectors[i] for i in s]))
    A = [list(u + t) for u, t in zip(rows, target)]
    k = len(s)
    for i in range(k):
        p = next((j for j in range(i, len(A)) if A[j][i]), None)
        if p is None:
            return None
        A[p], A[i] = A[i], A[p]
        row = A[i]
        for j in range(i + 1, len(A)):
            if A[j][i]:
                v = A[j][i]
                r = A[j]
                for l in range(i, k + 2):
                    r[l] = row[i] * r[l] - v * row[l]
    if any(x[-1] or x[-2] for x in A[k:]):
        return None
    X = []
    for i in reversed(range(k)):
        r = A[i]
        u = tuple(
            Fraction(r[k + j] - sum(r[l] * X[k - 1 - l][j] for l in range(i + 1, k)), r[i])
            for j in range(2)
        )
        X.append(u)
    check(all(x.denominator == 1 for u in X for x in u), "integral coefficients")
    return tuple((int(a), int(b)) for a, b in reversed(X))


@lru_cache(None)
def transformations(n):
    w = data(n)[0]
    minus = [num(-x % 3 for x in t) for t in w]
    diff = [[num((a - b) % 3 for a, b in zip(t, r)) for t in w] for r in w]
    table = [[num(t[j] for j in p) for t in w] for p in permutations(range(n))]
    pairs = [[] for t in w]
    minimal = []
    for i, t in enumerate(w):
        m = num(sorted(t))
        minimal.append(m)
        pairs[i] = [r for r in table if r[i] == m]
    return minus, diff, table, pairs, minimal


def canonical(n, s):
    # Choose the first two image words as 0 and the smallest achievable
    # nonzero word. Only permutations attaining that minimum matter.
    minus, diff, table, pairs, minimal = transformations(n)
    best = 3**n
    options = []
    for var in (s, tuple(minus[j] for j in s)):
        for i in var:
            row = tuple(diff[i][j] for j in var)
            for k in row:
                if k and minimal[k] <= best:
                    if minimal[k] < best:
                        options.clear()
                        best = minimal[k]
                    options.append((row, pairs[k]))
    return min(tuple(sorted(t[i] for i in row)) for row, hits in options for t in hits)


def three():
    # Every smaller independent solution can be extended to six columns.
    hits = 0
    reps = set()
    for s in combinations(range(1, 27), 5):
        s = (0,) + s
        x = solution(3, s)
        if x is not None:
            check(all(map(any, x)), "smaller solution at length 3")
            hits += 1
            reps.add(canonical(3, s))
    check((hits, len(reps)) == (186, 9), "length 3")
    print("Length 3:", hits, "anchored solutions,", len(reps), "orbits")
    return sorted(reps)


def normals(vectors, s):
    b = elimination([vectors[i] for i in s])
    if b is None:
        return None
    A, piv = b
    from math import lcm, gcd

    den = lcm(*(row[j] for row, j in zip(A, piv)))
    out = []
    for i in range(len(A[0])):
        if i in piv:
            continue
        v = [0] * len(A[0])
        v[i] = den
        for row, j in zip(A, piv):
            v[j] = -row[i] * (den // row[j])
        g = gcd(*v)
        out.append(tuple(z // g for z in v))
    return out


def both(n, S):
    # Permit the first support to be fixed using translations and
    # coordinate permutations only. Those operations are complex linear.
    words = data(n)[0]
    return set(S) | {tuple(sorted(num(-x % 3 for x in words[i]) for i in s)) for s in S}


def four(S):
    S = both(3, S)
    _, vectors, target = data(3)
    out = {9: set(), 10: set()}
    for k in (3, 4):
        cases = []
        tests = []
        for s in S:
            x = solution(3, s)
            for j in range(6 - k, k + 1):
                for idx in combinations(range(6), j):
                    a = tuple(u for h, u in enumerate(s) if h not in idx)
                    c = tuple(s[h] for h in idx)
                    # A-C=target, so C has coefficients -x. B=z*target+C.
                    rhs = [mul(t, zp(1)) for t in target]
                    tests.append(
                        [
                            tuple(
                                u[l] - sum(x[h][l] * vectors[s[h]][i] for h in idx)
                                for i, u in enumerate(rhs)
                            )
                            for l in range(2)
                        ]
                    )
                    cases.append((a, c))

        @lru_cache(None)
        def passing(v):
            return sum(
                1 << i
                for i, Q in enumerate(tests)
                if all(sum(a * b for a, b in zip(v, w)) == 0 for w in Q)
            )

        for b in combinations(range(27), k):
            ns = normals(vectors, b)
            if ns is None:
                continue
            good = (1 << len(cases)) - 1
            for row in ns:
                good &= passing(row)
                if not good:
                    break
            while good:
                low = good & -good
                a, c = cases[low.bit_length() - 1]
                good -= low
                basis = a + tuple(27 + y for y in b) + tuple(54 + y for y in c)
                h = solution(4, basis)
                check(h is not None, "length 4 solve")
                if all(map(any, h)):
                    out[k + 6].add(canonical(4, basis))
    check([len(out[k]) for k in (9, 10)] == [4, 96], "length 4")
    return out


def score(x):
    return sum(int(a in (zp(0), zp(2), zp(4))) - int(a in (zp(1), zp(3), zp(5))) for a in x)


def matches(n, s, t, least):
    u, v = solution(n, s), solution(n, t)
    minus, diff, table, _, _ = transformations(n)
    words = data(n)[0]
    # The phase for a shift can be computed before the permutation,
    # since its coordinate sum modulo 3 is independent of that permutation.
    for sign in (1, -1):
        r = t if sign == 1 else tuple(minus[j] for j in t)
        pairs = []
        for i, a in zip(s, u):
            for j, b in zip(r, v):
                d = sum(words[i]) - sum(words[j])
                h = mul(zp(1 + 2 * d), b) if sign > 0 else mul(zp(1 + 2 * d - n), conj(b))
                if a == h:
                    pairs.append((i, j))
        for T in table:
            cnt = Counter(diff[T[j]][i] for i, j in pairs)
            for h, m in cnt.items():
                if m >= least:
                    add = diff[minus[h]]
                    yield m, tuple(add[T[j]] for j in r)


def five(L):
    A, B = L[9], L[10]
    for s in A:
        check(score(solution(4, s)) == 9, "all nine signs")
        check_closed(4, s)
    H = Counter(score(solution(4, s)) for s in B)
    check(H == {6: 61, 3: 26, 0: 9}, "sign histogram")
    print("Length 4:", len(A), "nine-word orbits and", len(B), "ten-word orbits", dict(H))
    for s, t in product(both(4, A), B):
        check(not list(matches(4, s, t, 4)), "four matches in 9 and 10")
    Z = [s for s in B if not score(solution(4, s))]
    sols = set()
    for s, t in product(both(4, Z), Z):
        for m, x in matches(4, s, t, 4):
            c = set(s) & set(x)
            if m != 5 or len(c) != 5:
                continue
            b = tuple(set(s) - c) + tuple(81 + y for y in set(x) - c) + tuple(162 + y for y in c)
            h = solution(5, b)
            if h is not None and all(map(any, h)):
                sols.add(canonical(5, b))
    check(len(sols) == 1, "length 5")
    print("Length 5: one orbit of size-15 supports")
    return sols.pop()


def check_closed(n, s):
    V = data(n)[1]
    for i in set(range(3**n)) - set(s):
        check(elimination([V[j] for j in (*s, i)]) is not None, "closed minimum")


def allcases(four_orbits):
    vv = data(4)[1]
    rhs = [mul(t, zp(1)) for t in data(4)[2]]
    for k in (7, 6):
        for s in both(4, four_orbits[16 - k]):
            x = solution(4, s)
            for j in range(16 - 2 * k, (16 - k) // 2 + 1):
                for idx in combinations(range(len(s)), j):
                    a = tuple(u for h, u in enumerate(s) if h not in idx)
                    c = tuple(s[h] for h in idx)
                    yield (
                        k,
                        s,
                        a,
                        c,
                        [
                            tuple(
                                u[l] - sum(x[h][l] * vv[s[h]][i] for h in idx)
                                for i, u in enumerate(rhs)
                            )
                            for l in range(2)
                        ],
                    )


# k is the number of words in B. The three entries of p are lower
# bounds for the costs of contracting B at a slot against each letter.
def choices(k, p):
    return list(
        (i, j, k - i - j)
        for i in range(k + 1)
        for j in range(k - i + 1)
        if all(k - n >= r for r, n in zip(p, (i, j, k - i - j)))
    )


def minmax(k, p):
    # Worst size of the smallest tight contraction among possible counts.
    return max(min((r for r, n in zip(p, c) if r == k - n), default=99) for c in choices(k, p))


def vdiff(u, v):
    return tuple((a - c, b - d) for (a, b), (c, d) in zip(u, v))


def unionvec(s, x):
    vs = data(3)[1]
    return tuple(
        tuple(sum(vs[i][j] * q[h] for i, q in zip(s, x)) for h in range(2)) for j in range(8)
    )


def project(v, j):
    idx = [i for i in range(16) if not i & (1 << j)]
    x = tuple(v[i] for i in idx)
    y = tuple(v[i + (1 << j)] for i in idx)
    return x, y


def project3(v, j):
    x, y = project(v, j)
    return y, x, vdiff(x, y)


def solve_projected(vs, t, s):
    # hits() already established independence and membership.
    # Carry an identity matrix through Gauss-Jordan elimination.
    F = elimination([vs[i] + tuple(int(h == j) for h in range(len(s))) for j, i in enumerate(s)])
    A, piv = F
    return tuple(
        tuple(
            sum(Fraction(t[p][h] * u[len(t) + i], u[p]) for u, p in zip(A, piv)) for h in range(2)
        )
        for i in range(len(s))
    )


@lru_cache(5)
def dictionary(k):
    # For each normal vector store a bitset of the bases it tests.
    V = data(3)[1]
    H = []
    d = {}
    for s in combinations(range(27), k):
        ns = normals(V, s)
        if ns is not None:
            i = len(H)
            H.append(s)
            for v in ns:
                d[v] = d.get(v, 0) | (1 << i)
    return H, sorted(d.items(), key=lambda pair: -pair[1].bit_count())


@lru_cache(100000)
def good(v, k):
    H, d = dictionary(k)
    m = (1 << len(H)) - 1
    for u, z in d:
        if not (m & z):
            continue
        if any(sum(a * b[i] for a, b in zip(u, v)) for i in (0, 1)):
            m &= ~z
            if not m:
                return 0
    return m


def hits(v, k):
    H, d = dictionary(k)
    m = good(v, k)
    while m:
        b = m & -m
        yield H[b.bit_length() - 1]
        m ^= b


def extend(s, counts, k, v, j):
    # Fix a tight contraction killing letter d, then recover group d from
    # a second contraction. Positions j run from least significant to most.
    n = min((k - h, d) for d, h in enumerate(counts) if k - h == s[d])
    check(0 < n[0] <= 4, "tight direction")
    r, d = n
    x, y = project(v, j)
    left = (d + 1) % 3
    right = (d + 2) % 3
    zero = ((0, 0),) * 8
    groups = (x, y, zero)
    target = vdiff(groups[left], groups[right])
    alt = vdiff(groups[d], groups[right])
    for h in hits(target, r):
        coeff = solve_projected(data(3)[1], target, h)
        check(coeff and all(map(any, coeff)), "minimal projection")
        for L in combinations(range(r), counts[left]):
            others = tuple(i for i in range(r) if i not in L)
            a = [h[i] for i in L]
            c = [h[i] for i in others]
            diff = unionvec(c, [coeff[i] for i in others])
            rem = vdiff(alt, diff)

            def insert(x, t):
                f = 3**j
                return (x // f * 3 + t) * f + x % f

            check(0 < counts[d] <= 4, "residual width")
            for b in hits(rem, counts[d]):
                yield tuple(insert(x, t) for t, l in ((d, b), (left, a), (right, c)) for x in l)


def pivots(n, b):
    # Change either of two terms that share a tail to the missing letter.
    for i in range(n):
        f = 3**i
        W = {}
        for r in b:
            W.setdefault(r - r // f % 3 * f, []).append(r)
        for t, q in W.items():
            if len(q) == 2:
                w = 3 * t + 3 * f - sum(q)
                for u in q:
                    yield tuple((w if j == u else j) for j in b)


@lru_cache(100000)
def price(v):
    if not any(map(any, v)):
        return 0
    return next((k for k in range(1, 5) if good(v, k)), 5)


def sixteen(four_orbits):
    tested = 0
    kept = 0
    found = set()
    for k, s, a, c, r in allcases(four_orbits):
        tested += 1
        v = tuple(zip(*r))
        p = []
        for j in range(4):
            t = tuple(price(u) for u in project3(v, j))
            if sum(t) > 2 * k:
                break
            p.append(t)
        if len(p) < 4:
            continue
        kept += 1
        _, j = min((minmax(k, t), j) for j, t in enumerate(p))
        for cnt in choices(k, p[j]):
            for b in extend(p[j], cnt, k, v, j):
                basis = a + tuple(y + 81 for y in b) + tuple(y + 162 for y in c)
                h = solution(5, basis)
                if h is not None and all(map(any, h)):
                    found.add(canonical(5, basis))
    print("Length 5:", kept, "of", tested, "cases survive the contraction tests")
    check((kept, tested, len(found)) == (1812, 90180, 43), "size-16 orbits")
    for s in list(found):
        for u in pivots(5, s):
            x = solution(5, u)
            if x is not None and all(map(any, x)):
                check(canonical(5, u) in found, "other supports from pivot")
    print("Length 5:", len(found), "size-16 orbits, closed under pivots")
    return found


def six(A, B, r):
    out = set()
    for s, t in product(both(5, A), B):
        for m, y in matches(5, s, t, r):
            c = set(s) & set(y)
            # At the cutoff every matching in fact has exactly r common
            # words with compatible coefficients and no other intersection.
            check(m == r == len(c), "maximum matching")
            b = tuple(set(s) - c) + tuple(243 + w for w in set(y) - c) + tuple(486 + w for w in c)
            co = solution(6, b)
            check(co and all(map(any, co)), "size 24")
            out.add(canonical(6, b))
    return out


def patterns(A):
    for s in A:
        check(not list(pivots(6, s)), "no distance-one pair")
        x = solution(6, s)
        W = [data(6)[0][w] for w, t in zip(s, x) if score([t]) == -1]
        check(score(x) == -18 and len(W) == 18, "18 negative units")
        for j, k in combinations(range(6), 2):
            check(
                Counter((v[j], v[k]) for v in W)
                == Counter({p: 2 for p in product(range(3), repeat=2)}),
                "orthogonal array on the 18 units",
            )


def main():
    D = four(three())
    s = five(D)
    check_closed(5, s)
    A = six([s], [s], 6)
    check(len(A) == 1, "six matches")
    print("Minimum word counts:", 2, 3, 6, 9, 15, 24)
    M = sixteen(D)
    B = six([s], M, 7)
    C = six(M, M, 8)
    check(len(B) == 1 and len(C) == 3 and A | B <= C, "length-6 orbits")
    patterns(C)
    print("Length 6:", len(C), "size-24 orbits. Each has an OA(18,6,3,2) on its negative units.")
    print("Length 7: at least 38 words, by the two-column argument in FACE_RANK.md")


if __name__ == "__main__":
    main()
