# Referee D2: toy analogue of the S47910 code facts on the rational function
# field (genus 0): E = polynomials of degree <= d, Q = infinity,
# d = s + t - 1 (so d - s - t = -1 = 2g - 1), P = 3d + 1.
# Checks (i) weights sigma, (ii) rejection of supports of size <= t,
# (iii) acceptance probability <= (q-1)^(-t) for larger supports (exact counts).
import itertools
import sys


def make_field(m, modulus):
    q = 1 << m

    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & q:
                a ^= modulus
        return r
    inv = {}
    for a in range(1, q):
        for b in range(1, q):
            if mul(a, b) == 1:
                inv[a] = b
    assert len(inv) == q - 1
    return q, mul, inv


def rank(rows, mul, inv):
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = inv[rows[rk][c]]
        rows[rk] = [mul(iv, v) for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [v ^ mul(f, w) for v, w in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def solve(Amat, bvec, mul, inv):
    n = len(Amat)
    M = [list(Amat[i]) + [bvec[i]] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c])
        M[c], M[piv] = M[piv], M[c]
        iv = inv[M[c][c]]
        M[c] = [mul(iv, v) for v in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [v ^ mul(f, w) for v, w in zip(M[i], M[c])]
    return [M[i][n] for i in range(n)]


def run(m, modulus, s, t):
    q, mul, inv = make_field(m, modulus)
    d = s + t - 1
    P = 3 * d + 1
    assert s + P <= q, "not enough points"
    S = list(range(s))
    B = list(range(s, s + P))

    def pw(a, e):
        r = 1
        for _ in range(e):
            r = mul(r, a)
        return r

    def ev(poly, a):
        r = 0
        for c in reversed(poly):
            r = mul(r, a) ^ c
        return r
    # (i) weights: sum_B sigma_j j^e = sum_S j^e for e = 0..3d
    Amat = [[pw(j, e) for j in B] for e in range(3 * d + 1)]
    bvec = [0] * (3 * d + 1)
    for e in range(3 * d + 1):
        for j in S:
            bvec[e] ^= pw(j, e)
    sigma = solve(Amat, bvec, mul, inv)
    nzero = sum(1 for x in sigma if x == 0)
    # verify on all monomial triples of E^3
    for e1 in range(d + 1):
        for e2 in range(d + 1):
            for e3 in range(d + 1):
                lhs = 0
                for j, sg in zip(B, sigma):
                    lhs ^= mul(sg, pw(j, e1 + e2 + e3))
                rhs = 0
                for j in S:
                    rhs ^= pw(j, e1 + e2 + e3)
                assert lhs == rhs
    # U = multiples of prod_{p in S}(X - p) of degree <= d ; basis mS * X^i
    mS = [1]
    for p in S:
        new = [0] * (len(mS) + 1)
        for i, c in enumerate(mS):
            new[i + 1] ^= c
            new[i] ^= mul(c, p)
        mS = new
    Ubasis = [[0] * i + mS for i in range(d - s + 1)]
    G = [[ev(f, j) for j in B] for f in Ubasis]   # generator matrix of ev_B(U)
    for f in Ubasis:
        assert all(ev(f, p) == 0 for p in S)
    kU = rank(G, mul, inv)
    # any t columns of G are onto K^t
    for cols in itertools.combinations(range(P), t):
        assert rank([[row[c] for c in cols] for row in G], mul, inv) == t
    # exact-support counts of the dual code by inclusion-exclusion
    # #{c in dual, supp(c) subset T} = q^(|T| - rank(G restricted to T))
    sub = {}
    for mask in range(1 << P):
        cols = [c for c in range(P) if mask >> c & 1]
        rk = rank([[row[c] for c in cols] for row in G], mul, inv) if cols else 0
        sub[mask] = q ** (len(cols) - rk)
    worst = {}
    for mask in range(1, 1 << P):
        w = bin(mask).count("1")
        # Moebius inversion over submasks
        tot = 0
        sm = mask
        while True:
            sign = -1 if (w - bin(sm).count("1")) & 1 else 1
            tot += sign * sub[sm]
            if sm == 0:
                break
            sm = (sm - 1) & mask
        if w <= t:
            assert tot == 0, ("accepted small support", mask)
        else:
            assert tot * (q - 1) ** t <= (q - 1) ** w, ("bound fails", mask, tot)
        key = w
        ratio = tot / (q - 1) ** w
        worst[key] = max(worst.get(key, 0.0), ratio)
    print(f"q={q} s={s} t={t} d={d} P={P}: dim_K U={kU}, zero weights={nzero}")
    print("   sigma =", sigma)
    print("   max acceptance probability by support size (bound %.6g):"
          % ((q - 1) ** (-t)))
    print("   ", {w: round(v, 8) for w, v in sorted(worst.items())})
    sys.stdout.flush()


run(3, 0b1011, 1, 1)      # F_8
run(3, 0b1011, 1, 2)      # F_8, uses all 8 finite points
run(4, 0b10011, 1, 2)     # F_16
run(4, 0b10011, 2, 2)     # F_16
run(4, 0b10011, 1, 3)     # F_16
run(4, 0b10011, 2, 3)     # F_16, s+P = 15
print("ALL OK")
