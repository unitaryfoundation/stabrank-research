#!/usr/bin/env python3
"""Exact interpolation of sparse quadratic-phase functions.

Implementation of paper/interp-note.tex ("subspace Gauss spectroscopy").
Recovers f = sum_i c_i (-1)^{q_i(z)} on F_2^n exactly from evaluation
queries, for separated, bounded-restricted-rank representations.

All arithmetic is exact integers (rational coefficients are handled by
scaling to a common denominator).  No external dependencies.

Owner sanctioned numerics for this task (2026-08-12), lifting the
standing no-scripts directive for this implementation.

v3 design (informed by two failed runs, see session log):
 * subspaces = k coordinate vectors + fixed fingerprint core (dim 4) +
   fresh vectors; the fingerprint (term restricted to the fixed core)
   matches terms across all subspaces of either kind;
 * block subspaces harvest C(k,2) matrix entries at once; a chase pass
   revisits (term, pair) holes with dedicated pair subspaces;
 * classes failing as one Gauss cloud fall back to singleton
   (character) extraction; exact divisibility/+-c/quadratic checks make
   wrong attempts self-rejecting;
 * outer rounds peel recovered terms and re-run on the residual, which
   resolves systematic cloud collisions (e.g. terms whose linear part
   lies in their form's image, putting 0 in every cloud).
"""

import random

# ---------------------------------------------------------------- quadratics


class Quad:
    """q(z) = sum_{(i,j) in M} z_i z_j + l.z (mod 2), zero constant term."""

    __slots__ = ("n", "M", "l")

    def __init__(self, n, M, l):
        self.n = n
        self.M = frozenset((min(i, j), max(i, j)) for (i, j) in M)
        self.l = l

    def ev(self, z):
        v = bin(self.l & z).count("1") & 1
        for (i, j) in self.M:
            v ^= ((z >> i) & 1) & ((z >> j) & 1)
        return v

    def phase(self, z):
        return -1 if self.ev(z) else 1

    def key(self):
        return (self.M, self.l)

    def __repr__(self):
        terms = [f"z{i}z{j}" for (i, j) in sorted(self.M)]
        terms += [f"z{i}" for i in range(self.n) if (self.l >> i) & 1]
        return "+".join(terms) if terms else "0"


# ------------------------------------------------------------------- oracle


class Oracle:
    def __init__(self, terms):
        self.terms = terms
        self.cache = {}
        self.raw_queries = 0

    def query(self, z):
        self.raw_queries += 1
        if z not in self.cache:
            self.cache[z] = sum(c * q.phase(z) for (c, q) in self.terms)
        return self.cache[z]

    @property
    def distinct_queries(self):
        return len(self.cache)


class ResidualOracle:
    def __init__(self, base, recovered):
        self.base = base
        self.recovered = list(recovered)

    def query(self, z):
        return self.base.query(z) - sum(
            c * q.phase(z) for (c, q) in self.recovered)


# ------------------------------------------------------- F2 linear algebra


def f2_rank(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def f2_span_basis(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return basis


def enumerate_span(basis):
    pts = [0]
    for b in basis:
        pts += [p ^ b for p in pts]
    return pts


# ---------------------------------------------------------------- transform


def wht(vals):
    a = list(vals)
    h, m = 1, len(a)
    while h < m:
        for i in range(0, m, h * 2):
            for j in range(i, i + h):
                x, y = a[j], a[j + h]
                a[j], a[j + h] = x + y, x - y
        h *= 2
    return a


# ------------------------------------------------------------ per-subspace

FDIM = 4          # fingerprint core dimension (fixed across all subspaces)


def _try_cloud(spec, coset, size):
    """Attempt to read one term from a candidate spectral coset."""
    cs = set(coset)
    ghat = [spec[xi] if xi in cs else 0 for xi in range(size)]
    gscaled = wht(ghat)
    if any(g % size for g in gscaled):
        return None
    g = [gs // size for gs in gscaled]
    c = g[0]
    if c == 0:
        return None
    if any(x not in (c, -c) for x in g):
        return None
    qbits = [0 if gx == c else 1 for gx in g]
    d = size.bit_length() - 1
    # quadratic-ness via ANF (Moebius transform): no monomial of degree >= 3
    anf = list(qbits)
    h = 1
    while h < size:
        for i in range(0, size, h * 2):
            for j in range(i, i + h):
                anf[j + h] ^= anf[j]
        h *= 2
    for x in range(size):
        if anf[x] and bin(x).count("1") >= 3:
            return None
    return (c, tuple(qbits))


def analyse_subspace(oracle, basis):
    """Restrict, transform, and extract terms from clean Gauss clouds."""
    d = len(basis)
    size = 1 << d

    # enumerate points in Gray-code order: one XOR per step
    zs = [0] * size
    g_prev = 0
    z = 0
    for t_ in range(1, size):
        g = t_ ^ (t_ >> 1)
        z ^= basis[(g ^ g_prev).bit_length() - 1]
        g_prev = g
        zs[g] = z
    vals = [oracle.query(zs[x]) for x in range(size)]
    spec = wht(vals)

    classes = {}
    for xi, v in enumerate(spec):
        if v != 0:
            classes.setdefault(abs(v), []).append(xi)

    found = []
    claimed = set()
    for absv in sorted(classes, reverse=True):
        pts = [p for p in classes[absv] if p not in claimed]
        if not pts:
            continue
        p0 = pts[0]
        sp = f2_span_basis([p ^ p0 for p in pts])
        coset = [p0 ^ s for s in enumerate_span(sp)]
        ptset = set(pts)
        holes = [p for p in coset if p not in ptset]
        extra = ptset - set(coset)
        if not extra and len(holes) == 0:
            t = _try_cloud(spec, coset, size)
            if t is not None:
                found.append(t)
                claimed.update(coset)
                continue
        if not extra and 1 <= len(holes) <= 4:
            # punctured coset (overlap collisions): true values at holes
            # are +-absv; search sign assignments -- exactness self-rejects
            # wrong guesses.
            done = False
            for mask in range(1 << len(holes)):
                spec2 = list(spec)
                for t_, h in enumerate(holes):
                    spec2[h] = absv if (mask >> t_) & 1 else -absv
                t = _try_cloud(spec2, coset, size)
                if t is not None:
                    found.append(t)
                    claimed.update(p for p in coset if p not in holes)
                    done = True
                    break
            if done:
                continue
        for p in pts:                       # singleton (character) fallback
            t = _try_cloud(spec, [p], size)
            if t is not None:
                found.append(t)
                claimed.add(p)
    return found


# --------------------------------------------------------------- main solve


def _analyse_coords(oracle, coords, fcore, d, rng, n, tries):
    """Analyse span(e_S, fcore, fresh...) a few times; return
    dict fingerprint -> qbits (local coords: e_S first, fcore next)."""
    k = len(coords)
    nfresh = d - k - FDIM
    out = {}
    stall = 0
    for _ in range(tries):
        fresh = [rng.getrandbits(n) for _ in range(nfresh)]
        basis = [1 << i for i in coords] + fcore + fresh
        if f2_rank(basis) != d:
            continue
        new = False
        for (c, qbits) in analyse_subspace(oracle, basis):
            fp = (c, tuple(qbits[y << k] for y in range(1 << FDIM)))
            if fp not in out:
                out[fp] = qbits
                new = True
        stall = 0 if new else stall + 1
        if stall >= 2:
            break
    return out


def _solve_round(oracle, n, d, rng, blocksize=None, tries=10):
    """One recovery round; returns assembled (c, Quad) terms."""
    k = blocksize if blocksize is not None else max(2, d - FDIM - 1)
    while True:
        fcore = [rng.getrandbits(n) for _ in range(FDIM)]
        if f2_rank(fcore) == FDIM and all(
            f2_rank([1 << i, 1 << j] + fcore) == FDIM + 2
            for i in range(n) for j in range(i + 1, n)
        ):
            break

    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    # ---- pass 1: random k-blocks covering all pairs
    uncovered = set(pairs)
    entries = {}      # fp -> {(i,j): (mij, li, lj)}
    lvals = {}        # fp -> {i: li}
    attest = {}       # fp -> number of blocks where seen
    nblocks = 0
    guard = 0
    while uncovered and guard < 20 * len(pairs):
        guard += 1
        i, j = rng.choice(list(uncovered))
        rest = [t for t in range(n) if t not in (i, j)]
        block = [i, j] + rng.sample(rest, k - 2)
        got = _analyse_coords(oracle, block, fcore, d, rng, n, tries)
        nblocks += 1
        for fp, qbits in got.items():
            attest[fp] = attest.get(fp, 0) + 1
        for fp, qbits in got.items():
            e = entries.setdefault(fp, {})
            lv = lvals.setdefault(fp, {})
            for a in range(k):
                lv.setdefault(block[a], qbits[1 << a])
            for a in range(k):
                for b in range(a + 1, k):
                    ii, jj = block[a], block[b]
                    la, lb = qbits[1 << a], qbits[1 << b]
                    mij = qbits[(1 << a) ^ (1 << b)] ^ la ^ lb
                    if ii > jj:
                        ii, jj, la, lb = jj, ii, lb, la
                    e.setdefault((ii, jj), (mij, la, lb))
        for a in range(k):
            for b in range(a + 1, k):
                uncovered.discard((min(block[a], block[b]),
                                   max(block[a], block[b])))

    # ---- pass 2: chase (fp, pair) holes with dedicated pair subspaces,
    # but only for well-attested fingerprints (phantom local terms --
    # e.g. 2^d-divisible collision points read as characters -- appear in
    # few blocks; real terms appear in nearly all).
    thresh = max(2, nblocks // 3)
    for fp in list(entries):
        if attest.get(fp, 0) < thresh:
            continue
        holes = [p for p in pairs if p not in entries[fp]]
        if len(holes) > len(pairs) // 2:
            continue
        for (i, j) in holes:
            got = _analyse_coords(oracle, [i, j], fcore, d, rng, n,
                                  tries=2 * tries)
            if fp in got:
                qbits = got[fp]
                li, lj = qbits[1], qbits[2]
                mij = qbits[3] ^ li ^ lj
                entries[fp][(i, j)] = (mij, li, lj)
                lvals[fp].setdefault(i, li)
                lvals[fp].setdefault(j, lj)

    # ---- assembly
    out = []
    for fp, e in entries.items():
        if len(e) != len(pairs):
            continue
        c = fp[0]
        ok = True
        for (i, j), (mij, li, lj) in e.items():
            if lvals[fp].get(i) != li or lvals[fp].get(j) != lj:
                ok = False
                break
        if not ok:
            continue
        l = 0
        for i, v in lvals[fp].items():
            if v:
                l |= 1 << i
        M = {(i, j) for (i, j), (mij, li, lj) in e.items() if mij}
        out.append((c, Quad(n, M, l)))
    return out


def interpolate(oracle, n, d, seed=0, rounds=5, verbose=False):
    rng = random.Random(seed)
    recovered = []
    for rnd in range(rounds):
        cur = ResidualOracle(oracle, recovered) if recovered else oracle
        if all(cur.query(rng.getrandbits(n)) == 0 for _ in range(48)):
            return recovered
        new = _solve_round(cur, n, d, rng)
        if not new:
            raise RuntimeError("round produced no terms (raise d?)")
        recovered += new
        if verbose:
            print(f"  round {rnd}: +{len(new)} term(s)")
    test = ResidualOracle(oracle, recovered)
    for _ in range(200):
        if test.query(rng.getrandbits(n)) != 0:
            raise RuntimeError("failed to converge; residual nonzero")
    return recovered


# -------------------------------------------------------------------- tests


def check(name, oracle, n, d, expect_terms=None, seed=1):
    print(f"== {name} (n={n}, d={d}) ==")
    out = interpolate(oracle, n, d, seed=seed)
    got = sorted((c, q.key()) for (c, q) in out)
    print(f"   recovered {len(out)} term(s):")
    for (c, q) in sorted(out, key=lambda t: -abs(t[0])):
        print(f"     {c:+d} * (-1)^({q})")
    rng = random.Random(99)
    for _ in range(500):
        z = rng.getrandbits(n)
        lhs = oracle.query(z)
        rhs = sum(c * q.phase(z) for (c, q) in out)
        assert lhs == rhs, "functional verification FAILED"
    print("   functional verification: exact on 500 random points  OK")
    if expect_terms is not None:
        want = sorted((c, q.key()) for (c, q) in expect_terms)
        assert got == want, f"terms differ from expected!\n{got}\n{want}"
        print("   term-list match with expected representation      OK")
    q_used = oracle.distinct_queries
    full = 1 << n
    print(f"   distinct oracle queries: {q_used}   "
          f"(full space: {full}; saving x{full / max(q_used,1):.1f})")
    print()


def main():
    rng = random.Random(7)

    # -- T1: separated low-rank instance, n = 22, N = 4 -----------------
    # linear parts chosen OFF the forms' images (generic clouds).
    n = 20
    terms = [
        (3,  Quad(n, {(0, 1), (2, 3)},   (1 << 16) | (1 << 19))),
        (-5, Quad(n, {(4, 5), (6, 7)},   (1 << 19))),
        (7,  Quad(n, {(8, 9), (10, 11)}, (1 << 18) | (1 << 16))),
        (11, Quad(n, {(12, 13), (14, 15)}, (1 << 16) | (1 << 17))),
    ]
    check("T1 separated low-rank, N=4", Oracle(terms), n, d=10,
          expect_terms=terms)

    # -- T1b: degenerate clouds (linear parts INSIDE the images) --------
    # all clouds pass through 0; peeling rounds must resolve it.
    n = 20
    terms_b = [
        (3,  Quad(n, {(0, 1), (2, 3)}, (1 << 2) | (1 << 3))),
        (-5, Quad(n, {(4, 5), (6, 7)}, (1 << 6) | (1 << 7))),
        (7,  Quad(n, {(8, 9), (10, 11)}, 0)),
    ]
    check("T1b degenerate collided clouds, N=3", Oracle(terms_b), n, d=10,
          expect_terms=terms_b)

    # -- T2: the W4-ambiguous cluster instance ---------------------------
    # f = (-1)^{z0 z1} + (-1)^{z0 + z0 z1} == 1 + (-1)^{z0} pointwise.
    n = 8
    hidden = [
        (1, Quad(n, {(0, 1)}, 0)),
        (1, Quad(n, {(0, 1)}, 1)),
    ]
    canonical = [
        (1, Quad(n, set(), 0)),
        (1, Quad(n, set(), 1)),
    ]
    check("T2 ambiguous cluster -> canonical form", Oracle(hidden), n, d=7,
          expect_terms=canonical)

    # -- T3: random low-rank stress --------------------------------------
    n = 16
    for trial in range(5):
        used = list(range(n))
        rng.shuffle(used)
        terms = []
        coeffs = rng.sample([3, -5, 7, -11, 13, -17, 19], 3)
        for t in range(3):
            block = used[5 * t: 5 * t + 5]
            M = {(min(block[0], block[1]), max(block[0], block[1])),
                 (min(block[2], block[3]), max(block[2], block[3]))}
            l = 1 << block[4]
            terms.append((coeffs[t], Quad(n, M, l)))
        check(f"T3.{trial} random disjoint-block, N=3", Oracle(terms), n,
              d=9, expect_terms=terms, seed=trial + 10)

    # -- T4: large-n showcase: query savings become dramatic ------------
    n = 28
    terms = [
        (3,  Quad(n, {(0, 1), (2, 3)}, (1 << 24))),
        (-5, Quad(n, {(9, 10), (11, 12)}, (1 << 25) | (1 << 26))),
        (7,  Quad(n, {(18, 19), (20, 21)}, (1 << 27))),
    ]
    check("T4 large-n showcase, N=3", Oracle(terms), n, d=9,
          expect_terms=terms)

    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
