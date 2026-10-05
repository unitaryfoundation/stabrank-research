#!/usr/bin/env python3
"""Round 26 route 03: exact checks for invariant sub-webs (S0209).

Part A  bent pair on n=6: t = 1_{q=0}, q = x1x2+x3x4+x5x6.
        |S|, affine hull, largest flat inside S, and: no non-identity Pauli
        X^a Z^b leaves V0 = span(1, (-1)^q) invariant.
Part B  bent pair on n=4: t = 1_{x1x2+x3x4=1} has the depth-0 decomposition
        (-1)^{x3x4} 1_{x1=x2=1} + 1_{x3=x4=1}.
Part C  sieve target t2 = 1_{|x|=1 mod 4}: for which Paulis P are both
        Pi_{+P} t2 and Pi_{-P} t2 nonzero multiples of stabilizer states
        (a 'split' of a rank-2 decomposition)? Full search over all Hermitian
        Paulis for n <= 8, special translations for n <= 12.
Part D  sieve pair at n = 0 mod 4: X^{(n)} fixes 1_odd and negates (-1)^{e2} 1_odd.
Part E  largest flat inside S = {|x| = 1 mod 4} for n = 6..10.

All arithmetic is exact: integer / Gaussian-integer arrays (numpy int64,
Gaussian integers stored as pairs re, im).
"""
import itertools
import numpy as np


def pts(n):
    return np.array(list(itertools.product([0, 1], repeat=n)), dtype=np.int64)


def idx(x):
    # x: array (..., n) of bits -> integer index, first coordinate most significant
    n = x.shape[-1]
    w = 1 << np.arange(n - 1, -1, -1)
    return (x * w).sum(-1)


def flats_inside(Sset, n, maxdim=None):
    """Return list (by dimension) of the number of affine flats inside S and the max dim."""
    S = sorted(Sset)
    level = {frozenset([x]) for x in S}
    counts = [len(level)]
    d = 0
    while level:
        new = set()
        for F in level:
            x0 = min(F)
            for y in S:
                if y in F:
                    continue
                u = x0 ^ y
                G = F | frozenset(z ^ u for z in F)
                if len(G) == 2 * len(F) and G <= Sset:
                    new.add(frozenset(G))
        if not new:
            break
        level = new
        d += 1
        counts.append(len(level))
        if maxdim is not None and d >= maxdim:
            break
    return d, counts


def is_flat(supp):
    """supp: sorted list of ints. True iff an affine flat."""
    m = len(supp)
    if m == 0 or (m & (m - 1)) != 0:
        return False
    x0 = supp[0]
    s = set(supp)
    D = [x0 ^ y for y in supp]
    Ds = set(D)
    for u in D:
        for v in D:
            if (u ^ v) not in Ds:
                return False
    return True


def is_stab_multiple(re, im, n):
    """(re, im): Gaussian-integer vector of length 2^n. True iff it is a nonzero
    scalar multiple of a mu_4-valued Clifford phase on an affine flat."""
    nz = np.nonzero((re != 0) | (im != 0))[0]
    if len(nz) == 0:
        return False
    supp = [int(z) for z in nz]
    if not is_flat(supp):
        return False
    mod = re[nz] ** 2 + im[nz] ** 2
    if not np.all(mod == mod[0]):
        return False
    x0 = supp[0]
    # g(x) = f(x)/f(x0) must lie in mu_4: f(x) * conj(f(x0)) / |f(x0)|^2
    a0, b0 = int(re[x0]), int(im[x0])
    N0 = a0 * a0 + b0 * b0
    g = {}
    for x in supp:
        a, b = int(re[x]), int(im[x])
        gr, gi = a * a0 + b * b0, b * a0 - a * b0
        if gr % N0 or gi % N0:
            return False
        gr //= N0
        gi //= N0
        if (gr, gi) == (1, 0):
            k = 0
        elif (gr, gi) == (0, 1):
            k = 1
        elif (gr, gi) == (-1, 0):
            k = 2
        elif (gr, gi) == (0, -1):
            k = 3
        else:
            return False
        g[x ^ x0] = k  # keyed by direction vector
    # basis of the direction space
    D = sorted(g.keys())
    basis = []
    span = {0}
    for u in D:
        if u not in span:
            basis.append(u)
            span = span | {s ^ u for s in span}
    d = len(basis)
    lam = [g[u] for u in basis]
    qq = {}
    for i in range(d):
        for j in range(i + 1, d):
            diff = (g[basis[i] ^ basis[j]] - lam[i] - lam[j]) % 4
            if diff % 2:
                return False
            qq[(i, j)] = diff // 2
    for y in itertools.product([0, 1], repeat=d):
        u = 0
        for i in range(d):
            if y[i]:
                u ^= basis[i]
        Q = sum(lam[i] * y[i] for i in range(d))
        Q += 2 * sum(qq[(i, j)] * y[i] * y[j] for i in range(d) for j in range(i + 1, d))
        if Q % 4 != g[u]:
            return False
    return True


def partA():
    print("=== Part A: bent pair, n=6, q=x1x2+x3x4+x5x6, S={q=0}")
    n = 6
    X = pts(n)
    q = (X[:, 0] * X[:, 1] + X[:, 2] * X[:, 3] + X[:, 4] * X[:, 5]) % 2
    one = np.ones(2 ** n, dtype=np.int64)
    sq = 1 - 2 * q
    t2x = one + sq  # = 2 t
    S = set(int(i) for i in np.nonzero(q == 0)[0])
    assert np.all(t2x == 2 * (q == 0)), "2t = 1 + (-1)^q failed"
    print("|S| =", len(S), " (power of 2?)", (len(S) & (len(S) - 1)) == 0)
    # affine hull of S
    x0 = min(S)
    span = {0}
    for y in S:
        u = x0 ^ y
        if u not in span:
            span = span | {s ^ u for s in span}
    print("dim aff(S) =", int(np.log2(len(span))))
    d, counts = flats_inside(S, n)
    print("largest flat inside S has dim", d, "; flats per dim", counts)
    print("depth-0 needs a flat of size >= |S|/4 =", len(S) / 4, "; largest is", 2 ** d)
    # invariance test over all X^a Z^b
    i0 = int(np.nonzero(q == 0)[0][0])
    i1 = int(np.nonzero(q == 1)[0][0])

    def in_V0(v):
        a2 = v[i0] + v[i1]  # 2 alpha
        b2 = v[i0] - v[i1]  # 2 beta
        return np.all(2 * v == a2 * one + b2 * sq)

    inv = []
    for a in range(2 ** n):
        abits = X[a]
        perm = idx(X ^ abits)  # x -> x+a
        for b in range(2 ** n):
            bbits = X[b]
            sgn = 1 - 2 * (((X ^ abits) @ bbits) % 2)  # (-1)^{b.(x+a)}
            P1 = sgn * one[perm]
            Pq = sgn * sq[perm]
            if in_V0(P1) and in_V0(Pq):
                inv.append((a, b))
    print("Paulis X^a Z^b with P V0 = V0:", inv)


def partB():
    print("=== Part B: bent pair, n=4, t=1_{x1x2+x3x4=1}")
    X = pts(4)
    q = (X[:, 0] * X[:, 1] + X[:, 2] * X[:, 3]) % 2
    t = q.copy()
    r1 = (1 - 2 * (X[:, 2] * X[:, 3])) * (X[:, 0] * X[:, 1])
    r2 = X[:, 2] * X[:, 3]
    print("t == (-1)^{x3x4} 1_{x1=x2=1} + 1_{x3=x4=1}:", bool(np.all(t == r1 + r2)))
    print("|supp t| =", int(t.sum()))


def sieve(n):
    X = pts(n)
    w = X.sum(1)
    t2 = (w % 4 == 1).astype(np.int64)
    return X, w, t2


def partC(nmax_full=8, nmax_special=12):
    print("=== Part C: splits of the sieve target t2 = 1_{|x|=1 mod 4}")
    for n in range(4, nmax_special + 1):
        X, w, t2 = sieve(n)
        N = 2 ** n
        Sidx = t2.astype(bool)
        special = []
        for a in range(1, N):
            perm = idx(X ^ X[a])
            Sa = t2[perm].astype(bool)  # indicator of S + a
            inter = np.any(Sidx & Sa)
            sym = np.any(Sidx ^ Sa)
            if (not inter) or (not sym):
                special.append(a)
        odd = [a for a in range(1, N) if X[a].sum() % 2 == 1]
        evens = sorted(set(special) - set(odd))
        assert set(odd) <= set(special)
        full = n <= nmax_full
        avals = list(range(N)) if full else [0] + evens + odd[:4]
        splits = []
        for a in avals:
            abits = X[a]
            perm = idx(X ^ abits)
            ta = t2[perm]
            for b in range(N):
                bbits = X[b]
                sgn = 1 - 2 * (((X ^ abits) @ bbits) % 2)
                ab = int(abits @ bbits) % 2
                for c in (ab, ab + 2):  # i^c X^a Z^b Hermitian iff c = a.b mod 2
                    # P t2 = i^c sgn * t2(x+a); store as Gaussian integers
                    base = sgn * ta
                    if c % 4 == 0:
                        pr, pi = base, 0 * base
                    elif c % 4 == 1:
                        pr, pi = 0 * base, base
                    elif c % 4 == 2:
                        pr, pi = -base, 0 * base
                    else:
                        pr, pi = 0 * base, -base
                    ok = True
                    for s in (1, -1):
                        fr = t2 + s * pr
                        fi = s * pi
                        if not is_stab_multiple(fr, fi, n):
                            ok = False
                            break
                    if ok:
                        splits.append((a, b, c))
        tag = "all Paulis" if full else "a in {0} + special even + 4 odd"
        print(f"n={n}: |S|={int(t2.sum())}, special even a = {evens}, searched {tag}; splits found: {len(splits)}",
              ("e.g. " + str(splits[:4])) if splits else "")


def partD():
    print("=== Part D: sieve pair eigen-signs under X^(n)")
    for n in range(4, 13):
        X, w, t2 = sieve(n)
        odd = (w % 2 == 1).astype(np.int64)
        e2 = (w * (w - 1) // 2) % 2
        s1 = odd
        s2 = (1 - 2 * e2) * odd
        perm = idx(X ^ 1)
        Xs1 = s1[perm]
        Xs2 = s2[perm]
        sign1 = "+" if np.all(Xs1 == s1) else ("-" if np.all(Xs1 == -s1) else "none")
        sign2 = "+" if np.all(Xs2 == s2) else ("-" if np.all(Xs2 == -s2) else "none")
        ip = int((s1 * s2).sum())
        print(f"n={n}: X^(n) s1: {sign1}, X^(n) s2: {sign2}, <s1,s2> = {ip}")


def partE():
    print("=== Part E: largest flat inside S = {|x| = 1 mod 4}")
    for n in range(5, 9):
        X, w, t2 = sieve(n)
        S = set(int(i) for i in np.nonzero(t2)[0])
        d, counts = flats_inside(S, n)
        bound = -(-(n - 1) // 2)
        print(f"n={n}: |S|={len(S)}, largest flat dim {d} (isotropic bound {bound}); two flats can cover S only if |S| <= {2 * 2 ** d}")


if __name__ == "__main__":
    partA()
    partB()
    partD()
    partE()
    partC()
