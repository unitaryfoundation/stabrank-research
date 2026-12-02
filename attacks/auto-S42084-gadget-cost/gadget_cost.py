"""Affine cost of supports of postselected-Clifford images of |T>^k.

Every such image has amplitudes F(phi(z)) with phi affine and
  F(a, nu) = sum_{u in F_2^d} omega^{|a + E u|} i^{l.u} (-1)^{q(u) + nu.u},
a in F_2^k, nu in F_2^d, E a k x d basis of a subspace D of F_2^k, l in {0,1}^d,
q a quadratic form without linear part (README section 01).
Zero test is exact: the sum is sum_e c_e omega^e, zero iff c_e = c_{e+4}, e < 4.
For a zero set Z in F_2^n (n = k + d) and g not in Z, the affine cost c_g is the
least codimension of an affine subspace through g avoiding Z, i.e. the least
number of linear functionals f_i with: every w in W = Z + g has some f_i(w) = 1.
c_g <= c iff some f_1..f_{c-1} leave R = W minus their 1-sets with 0 not in aff(R).
Usage: gadget_cost.py kmax
"""
import itertools
import sys


def popcount(x):
    return bin(x).count("1")


def subspaces(k, d):
    seen = set()
    for vecs in itertools.combinations(range(1, 1 << k), d):
        span = {0}
        for v in vecs:
            span |= {s ^ v for s in span}
        if len(span) != 1 << d:
            continue
        key = frozenset(span)
        if key not in seen:
            seen.add(key)
            yield list(vecs)


def zero_set(k, E, l, qpairs):
    d = len(E)
    n = k + d
    zs = []
    us = list(range(1 << d))
    Eu = []
    for u in us:
        x = 0
        for j in range(d):
            if u >> j & 1:
                x ^= E[j]
        Eu.append(x)
    base = []
    for u in us:
        lu = sum((u >> j) & (l >> j) & 1 for j in range(d))
        qu = sum((u >> i) & (u >> j) & 1 for (i, j) in qpairs) & 1
        base.append((2 * lu + 4 * qu) % 8)
    for a in range(1 << k):
        for nu in range(1 << d):
            c = [0] * 8
            for u in us:
                e = (popcount(a ^ Eu[u]) + base[u] + 4 * (popcount(nu & u) & 1)) % 8
                c[e] += 1
            if all(c[e] == c[e + 4] for e in range(4)):
                zs.append(a | (nu << k))
    return n, frozenset(zs)


def zero_in_aff(R):
    """True iff 0 lies in the affine hull of the nonempty set R of vectors."""
    R = list(R)
    r0 = R[0]
    basis = []  # (pivot bit, vector) over F_2
    def reduce(v):
        for p, b in basis:
            if v >> p & 1:
                v ^= b
        return v
    for r in R[1:]:
        v = reduce(r ^ r0)
        if v:
            p = v.bit_length() - 1
            basis.append((p, v))
            basis.sort(reverse=True)
    return reduce(r0) == 0


def cost_at(g, Z, n, cmax=3):
    W = [z ^ g for z in Z]
    if not W:
        return 0
    def ok(R, depth):  # can depth functionals cover R?
        if not R:
            return True
        if depth == 0:
            return False
        if depth == 1:
            return not zero_in_aff(R)
        for f in range(1, 1 << n):
            if ok([w for w in R if not popcount(w & f) & 1], depth - 1):
                return True
        return False
    for c in range(1, cmax + 1):
        if ok(W, c):
            return c
    return cmax + 1


def main(kmax):
    for k in range(1, kmax + 1):
        best = {}
        nF = 0
        for d in range(0, k + 1):
            pairs = list(itertools.combinations(range(d), 2))
            for E in subspaces(k, d):
                for l in range(1 << d):
                    for qm in range(1 << len(pairs)):
                        qpairs = [p for i, p in enumerate(pairs) if qm >> i & 1]
                        n, Z = zero_set(k, E, l, qpairs)
                        nF += 1
                        best.setdefault((n, Z), (E, l, qpairs))
        cmax_k = 0
        nonaff = 0
        witness = None
        for (n, Z), data in best.items():
            if len(Z) == 1 << n:
                continue  # empty support: no gadget
            if not Z or zero_in_aff_closed(Z):
                c = 1 if Z else 0
            else:
                nonaff += 1
                c = max(cost_at(g, Z, n) for g in range(1 << n) if g not in Z)
            if c > cmax_k:
                cmax_k, witness = c, (n, sorted(Z), data)
        print(f"k={k}: {nF} functions, {len(best)} distinct zero sets, "
              f"{nonaff} non-affine, max affine cost {cmax_k}, witness {witness}")
        sys.stdout.flush()


def zero_in_aff_closed(Z):
    """True iff the nonempty set Z is an affine subspace."""
    Z = set(Z)
    if len(Z) & (len(Z) - 1):
        return False
    z0 = next(iter(Z))
    return all((x ^ y ^ z0) in Z for x in Z for y in Z)


if __name__ == "__main__":
    main(int(sys.argv[1]))
