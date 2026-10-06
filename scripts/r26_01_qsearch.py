"""r26_01_qsearch.py -- search for cheap real decompositions of quadric Hadamard
targets Q = 1_Z, Z = {q1 = q2 = 0} on F_2^6 (S0170, d = 2, d' = 6), where q1, q2,
q1 + q2 have alternating rank 6.  Tests, for every choice of linear terms and
constants, whether 1_Z = sum of at most 3 terms +-1_A (A affine flats) of the shapes
  1_{A1} - 1_D + 1_{Z \ A1},  D = A1 \ Z empty / a flat / a disjoint union of 2 flats,
(which contains: Z a disjoint union of <= 3 flats; Z = A1 u A2 with A1 n A2 a flat).

Usage: python3 scripts/r26_01_qsearch.py PENCIL   (PENCIL = f8 | seed integer)
"""
import sys, itertools
import numpy as np

n = 6


def popcount(m):
    return bin(m).count("1")


# all affine flats of F_2^6 as 64-bit masks
def all_flats():
    subs = {1}  # mask of {0}
    frontier = [1]
    while frontier:
        new = []
        for S in frontier:
            pts = [p for p in range(64) if (S >> p) & 1]
            for v in range(64):
                if (S >> v) & 1:
                    continue
                T = S
                for p in pts:
                    T |= 1 << (p ^ v)
                if T not in subs:
                    subs.add(T)
                    new.append(T)
        frontier = new
    flats = set()
    for S in subs:
        pts = [p for p in range(64) if (S >> p) & 1]
        for c in range(64):
            m = 0
            for p in pts:
                m |= 1 << (p ^ c)
            flats.add(m)
    return sorted(flats)


FL = all_flats()
FLSET = set(FL)
assert len(FL) == 26387, len(FL)
FLA = np.array(FL, dtype=np.uint64)


def is_flat(m):
    return m in FLSET


def bits(x):
    return np.array([(x >> j) & 1 for j in range(n)])


def quad_matrix_rank(U):
    A = (U + U.T) % 2
    M = A.copy()
    r = 0
    for c in range(n):
        piv = [i for i in range(r, n) if M[i, c]]
        if not piv:
            continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        for i in range(n):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
    return r


def pencil(arg):
    if arg == 'f8':
        # F_8 = F_2[a]/(a^3+a+1); F_2^6 = F_8^2 via (u,v); q_alpha(u,v) = Tr(alpha*u*v)
        def mul(x, y):
            r = 0
            for i in range(3):
                if (y >> i) & 1:
                    r ^= x << i
            for d in (4, 3):
                if (r >> d) & 1:
                    r ^= 0b1011 << (d - 3)
            return r

        def tr(x):
            return (x ^ mul(x, x) ^ mul(mul(x, x), mul(x, x))) & 1  # trace lands in F_2

        def qa(alpha):
            vals = np.zeros(64, np.int64)
            for x in range(64):
                u, v = x & 7, x >> 3
                vals[x] = tr(mul(alpha, mul(u, v)))
            return vals
        return qa(1), qa(2)          # alpha = 1 and alpha = a
    rng = np.random.default_rng(int(arg))
    while True:
        U1 = np.triu(rng.integers(0, 2, (6, 6)), 1)
        U2 = np.triu(rng.integers(0, 2, (6, 6)), 1)
        if min(quad_matrix_rank(U1), quad_matrix_rank(U2), quad_matrix_rank((U1 + U2) % 2)) == 6:
            break
    q1 = np.array([int(bits(x) @ U1 @ bits(x)) % 2 for x in range(64)])
    q2 = np.array([int(bits(x) @ U2 @ bits(x)) % 2 for x in range(64)])
    return q1, q2


def check_rank6(q):
    # alternating form B(x,y) = q(x+y)+q(x)+q(y)+q(0); rank via matrix on basis
    B = np.array([[(q[(1 << i) ^ (1 << j)] + q[1 << i] + q[1 << j] + q[0]) % 2 if i != j else 0
                   for j in range(n)] for i in range(n)])
    M = B.copy(); r = 0
    for c in range(n):
        piv = [i for i in range(r, n) if M[i, c]]
        if not piv:
            continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        for i in range(n):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
    return r


q1, q2 = pencil(sys.argv[1])
print("alternating ranks:", check_rank6(q1), check_rank6(q2), check_rank6((q1 + q2) % 2))
lin = np.array([[(x >> j) & 1 for j in range(n)] for x in range(64)])
hits = []
sizes = {}
for a in itertools.product([0, 1], repeat=n + 1):
    l1 = (lin @ np.array(a[:n]) + a[n]) % 2
    for b in itertools.product([0, 1], repeat=n + 1):
        l2 = (lin @ np.array(b[:n]) + b[n]) % 2
        Zv = ((q1 + l1) % 2 == 0) & ((q2 + l2) % 2 == 0)
        Z = sum(1 << int(x) for x in np.nonzero(Zv)[0])
        sizes[popcount(Z)] = sizes.get(popcount(Z), 0) + 1
        Zu = np.uint64(Z)
        inside = [int(f) for f in FLA[(FLA & ~Zu) == 0]]
        found = None
        # shape S1: 1_Z = 1_{A1} - 1_D + 1_out, D = A1 \ Z, out = Z \ A1, each a flat or empty
        out = Zu & ~FLA
        D = FLA & ~Zu
        okout = (out == 0) | np.isin(out, FLA)
        okD = (D == 0) | np.isin(D, FLA)
        terms = 1 + (out != 0).astype(int) + (D != 0).astype(int)
        good = np.nonzero(okout & okD & (terms <= 3))[0]
        if len(good):
            k = good[0]
            found = ('S1', int(FLA[k]), int(D[k]), int(out[k]), int(terms[k]))
        else:
            # shape S2: Z = A1 u A2 (u A3) with flats inside Z:
            #   A1 u A2 = Z (3 terms with the intersection flat), or A1, A2, A3 disjoint
            big = [f for f in inside if popcount(f) >= 4]
            for A1 in big:
                for A2 in inside:
                    rest = Z & ~(A1 | A2)
                    if rest == 0:
                        found = ('S2-union', A1, A2, 0, 3 if A1 & A2 else 2)
                        break
                    if (A1 & A2) == 0 and is_flat(rest):
                        found = ('S2-disjoint', A1, A2, rest, 3)
                        break
                if found:
                    break
        if found:
            hits.append((a, b, popcount(Z), found))
print("|Z| distribution over linear terms:", sizes)
print("number of (l1,l2) with a <=3-term real decomposition:", len(hits))
for h in hits[:10]:
    print("  l1 =", h[0], "l2 =", h[1], "|Z| =", h[2], "shape:", h[3][0], "masks:", [hex(v) for v in h[3][1:4]], "terms", h[3][4])
