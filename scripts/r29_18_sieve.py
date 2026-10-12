#!/usr/bin/env python3
"""Round 29 route 18 (referee of route 11): independent checks of S0822/S0824 (ladder, sieve).
(1) ladder for 1_{|x|=1 mod 4} on n qubits, built from q(z) = e_2(z) on the odd coset
    x = (z, 1+|z|), by my own symplectic reduction on the coefficient matrix; identity checked
    exactly, every term tested with r26_04_amax.is_stabilizer.
(2) rho_2 <= 2 test by full enumeration of the flats of F_2^k (k <= 7): sieve target (r = 3),
    random quadratics of half-rank 3 on F_2^6, F_2^7, and a positive control.
(3) the rank-2 formula u = (1-w)/varpi of S0823 checked pointwise.
Usage: uv run --with numpy python scripts/r29_18_sieve.py n trials seed
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import is_stabilizer


def par(c, y):
    return bin(c & y).count("1") & 1


def reduce_quadratic(Q, Lv, c, k):
    """q(z) = sum_{i<j} Q[i][j] z_i z_j + Lv.z + c.  Returns list of (a, b) linear forms and affine
    remainder (lin, const) with q = sum a_j b_j + lin.z + const."""
    Q = [row[:] for row in Q]
    pairs = []
    while True:
        Bm = [[Q[min(i, j)][max(i, j)] if i != j else 0 for j in range(k)] for i in range(k)]
        hit = [(i, j) for i in range(k) for j in range(i + 1, k) if Bm[i][j]]
        if not hit:
            break
        i, j = hit[0]
        a = [Bm[t][j] for t in range(k)]  # a(z) = B(z, e_j)
        b = [Bm[t][i] for t in range(k)]  # b(z) = B(z, e_i)
        for s in range(k):
            for t in range(k):
                if a[s] and b[t]:
                    if s == t:
                        Lv ^= 1 << s
                    else:
                        Q[min(s, t)][max(s, t)] ^= 1
        pairs.append((sum(a[t] << t for t in range(k)), sum(b[t] << t for t in range(k))))
    return pairs, Lv, c


def ladder_terms(pairs, Lv, c0, cval, k):
    """terms (support list, sign exponent in Z4) with sum = 1_{q = cval} on F_2^k."""
    ps = [lambda z, a=a, b=b: par(a, z) & par(b, z) for a, b in pairs]
    ps.append(lambda z: par(Lv, z) ^ c0 ^ cval ^ 1)
    terms = []
    for j in range(len(ps)):
        sup = [z for z in range(1 << k) if ps[j](z)]
        sgn = {z: 2 * (sum(p(z) for p in ps[j + 1:]) & 1) for z in sup}
        terms.append((sup, sgn))
    return terms


def sieve(n):
    k = n - 1
    Q = [[1 if i < j else 0 for j in range(k)] for i in range(k)]  # e_2(z); see Section 9
    pairs, Lv, c0 = reduce_quadratic(Q, 0, 0, k)
    terms = ladder_terms(pairs, Lv, c0, 0, k)
    emb = lambda z: z | ((1 ^ (bin(z).count("1") & 1)) << k)  # x = (z, 1 + |z|)
    tot = [0] * (1 << n)
    allstab = True
    nz = 0
    for sup, sgn in terms:
        if not sup:
            continue
        nz += 1
        X = [emb(z) for z in sup]
        allstab &= is_stabilizer(X, {emb(z): sgn[z] for z in sup})
        for z in sup:
            tot[emb(z)] += 1 if sgn[z] == 0 else -1
    target = [1 if bin(x).count("1") % 4 == 1 else 0 for x in range(1 << n)]
    print("sieve n=%d: half-rank r=%d (floor((n-1)/2)=%d), nonzero ladder terms %d, identity %s, "
          "all terms stabilizer %s" % (n, len(pairs), (n - 1) // 2, nz, tot == target, allstab))
    return target


def all_flats(k):
    """set of bitmasks (bit x set iff x in F) of all nonempty affine flats of F_2^k."""
    out = set()
    for d in range(k + 1):
        for piv in itertools.combinations(range(k), d):
            free = [[t for t in range(p) if t not in piv] for p in piv]
            for bits in itertools.product(*[range(1 << len(f)) for f in free]):
                basis = []
                for p, f, bb in zip(piv, free, bits):
                    basis.append((1 << p) | sum(((bb >> u) & 1) << t for u, t in enumerate(f)))
                S = [0]
                for v in basis:
                    S = S + [s ^ v for s in S]
                nonpiv = [t for t in range(k) if t not in piv]
                for cb in range(1 << len(nonpiv)):
                    x = sum(((cb >> u) & 1) << t for u, t in enumerate(nonpiv))
                    out.add(sum(1 << (x ^ s) for s in S))
    return out


def rho2_le2(g, flats):
    """True iff the F_2-function with support mask g is a sum of at most 2 flat indicators."""
    if g == 0 or g in flats:
        return True
    return any((g ^ F) in flats for F in flats)


def mask(f, k):
    return sum(1 << z for z in range(1 << k) if f(z))


def rank2_formula():
    """S0823 case (ii): (1 - w)/varpi = -i 1_{lam=1} + (1-i) i^lam 1_{q=1}, w = i^lam (-1)^q."""
    bad = 0
    for lam, q in itertools.product((0, 1), repeat=2):
        w = (1j) ** lam * (-1) ** q
        lhs = (1 - w) / (1 + 1j)
        rhs = -1j * lam + (1 - 1j) * (1j) ** lam * q
        bad += abs(lhs - rhs) > 1e-12
    print("rank-2 formula (S0823 case ii), 4 value pairs (lam, q): mismatches %d" % bad)


if __name__ == "__main__":
    n, trials, seed = (int(a) for a in sys.argv[1:4])
    rng = random.Random(seed)
    for nn in range(5, n + 1):
        sieve(nn)
    rank2_formula()
    for k in (6, 7):
        fl = all_flats(k)
        print("F_2^%d: %d nonempty flats" % (k, len(fl)), flush=True)
        if k == 7:
            t2 = mask(lambda x: bin(x).count("1") % 4 == 1, 7)
            print("  sieve target n=7 (r=3): rho_2 <= 2 ? %s" % rho2_le2(t2, fl))
        e2z = mask(lambda z: (bin(z).count("1") * (bin(z).count("1") - 1) // 2) % 2 == 0, 6)
        if k == 6:
            print("  1_{e_2(z)=0} on F_2^6 (r=3): rho_2 <= 2 ? %s" % rho2_le2(e2z, fl))
        hits = 0
        for _ in range(trials):
            A = list(range(k)); rng.shuffle(A)  # q = sum of 3 products of independent coords
            lin, c = rng.randrange(1 << k), rng.randrange(2)
            f = lambda z: (sum(((z >> A[2*j]) & (z >> A[2*j+1]) & 1) for j in range(3))
                           + par(lin & sum(1 << A[t] for t in range(6, k)), z) + c) % 2 == 1
            hits += rho2_le2(mask(f, k), fl)
        F1, F2 = rng.sample(sorted(fl), 2)
        print("  %d random half-rank-3 quadric level sets: rho_2 <= 2 in %d; control F1+F2: %s"
              % (trials, hits, rho2_le2(F1 ^ F2, fl)), flush=True)
