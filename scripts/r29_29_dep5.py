"""Round 29 route 29: |I_0| = 5 at depth 2 with five DISTINCT flats (a minimal 5-dependency).
Condition (k = 0): G6 + e2(A_1..A_5) in sum_i Quad(A_i), sum_i 1_{A_i} = 0.
Every point of Lambda_2 lies in >= 2 of the flats (each point lies in 0, 2 or 4 since the sum
is 0, and Lambda_2 must be covered).  S_7 is transitive on Lambda_2, so fix p = y=3 (x = e1+e2):
A1, A2 contain p, A1 up to Stab(p) (orbit reps), A2 any other flat through p, A3 any flat;
then A1+A2+A3 must be a sum A4+A5 of two distinct flats (table T2 of all such sums).
usage: python r29_29_dep5.py build            (writes logs/r29_29_T2.npy, about 2.3 GB)
       python r29_29_dep5.py run PART NPARTS
"""
import sys
import time
import numpy as np
sys.argv = [sys.argv[0], "none", "6"] + sys.argv[1:]
import r29_29_f2d2 as F           # noqa: E402  (M = 6 flats, Quad, echelon, generators)

ARGS = sys.argv[3:]
T2PATH = "logs/r29_29_T2.npy"
PT = 3


def build():
    n = len(F.FLM)
    chunks = []
    for i in range(n - 1):
        chunks.append(F.FLM[i] ^ F.FLM[i + 1:])
        if len(chunks) >= 2000:
            chunks = [np.unique(np.concatenate(chunks))]
    T2 = np.unique(np.concatenate(chunks))
    np.save(T2PATH, T2)
    print(f"T2 built: {len(T2)} sums of two distinct flats", flush=True)


BMPATH = "logs/r29_29_T2bm.npy"
HC = np.uint64(0x9E3779B97F4A7C15)          # multiplicative hash; bitmap of 2^32 byte slots


def slot(x):
    return ((x * HC) >> np.uint64(32)).astype(np.int64)


def build_bitmap():
    """Byte map with bm[slot(x)] = 1 for every x in T2: a one-sided prefilter (a zero slot
    proves x is not in T2; a one slot is then decided exactly by binary search)."""
    T2 = np.load(T2PATH, mmap_mode="r")
    bm = np.zeros(1 << 32, dtype=np.uint8)
    for a in range(0, len(T2), 1 << 25):
        bm[slot(np.asarray(T2[a:a + (1 << 25)]))] = 1
    np.save(BMPATH, bm)
    print(f"bitmap built: {int(bm.sum())} slots set", flush=True)


PAIRPATH = "logs/r29_29_T2pairs_%s.npy"


def build_pairs():
    """All 3.48e8 pairs i < j of flats, sorted by the sum FLM[i] ^ FLM[j]: arrays S, I, J."""
    n = len(F.FLM)
    tot = n * (n - 1) // 2
    S = np.empty(tot, dtype=np.uint64)
    I = np.empty(tot, dtype=np.int32)
    J = np.empty(tot, dtype=np.int32)
    a = 0
    for i in range(n - 1):
        m = n - 1 - i
        S[a:a + m] = F.FLM[i] ^ F.FLM[i + 1:]
        I[a:a + m] = i
        J[a:a + m] = np.arange(i + 1, n, dtype=np.int32)
        a += m
    order = np.argsort(S, kind="stable")
    np.save(PAIRPATH % "S", S[order])
    np.save(PAIRPATH % "I", I[order])
    np.save(PAIRPATH % "J", J[order])
    print(f"pairs built: {tot}", flush=True)


def in_T2(X, T2, bm):
    out = np.zeros(len(X), dtype=bool)
    pos = np.nonzero(bm[slot(X)])[0]
    if len(pos):
        out[pos] = F.member(X[pos], T2)
    return out


def stab_reps():
    """Orbit reps of the flats through PT under the generators of Stab(PT) (permutations of
    {3..7} and the swap of coordinates 1, 2), via union-find."""
    gens = [g for g in F.GENS[2:]] + [F.GENS[0]]   # S_7 gens fixing the edge {1,2} setwise
    idx = [i for i, f in enumerate(F.FL) if (f[0] >> PT) & 1]
    pos = {F.FL[i][0]: i for i in idx}
    par = {i: i for i in idx}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for i in idx:
        for p in gens:
            assert p[PT] == PT
            j = pos[F.img(F.FL[i][0], p)]
            ra, rb = find(i), find(j)
            if ra != rb:
                par[max(ra, rb)] = min(ra, rb)
    return sorted({find(i) for i in idx}), idx


def partners(r):
    """All unordered pairs {A1, A2} of distinct flats with A1 + A2 = 1_F, F = FL[r]: the three
    families of the small-dependency lemma (F split in halves; F a half; type (II))."""
    Fm, a0, bas = F.FL[r]
    d = len(bas)
    pts = F.flat_points(a0, bas)
    out = set()
    shifts = []
    seen = {Fm}
    for v in range(F.NP):                      # parallel cosets F + v != F
        Fv = 0
        for p in pts:
            Fv |= 1 << (p ^ v)
        if Fv not in seen:
            seen.add(Fv)
            shifts.append(v)
    for phi in range(1, 1 << d):
        H0 = F.mask_from(pts, lambda t: F.dot(phi, t) == 0)
        out.add(tuple(sorted((H0, Fm ^ H0))))                  # halves of F
        for v in shifts:
            for c in (0, 1):                                   # type (II)
                C0 = 0
                for t, p in enumerate(pts):
                    if F.dot(phi, t) == c:
                        C0 |= 1 << (p ^ v)
                out.add(tuple(sorted((C0 | H0, C0 | (Fm ^ H0)))))
    for v in shifts:                                           # F a half of F u (F+v)
        Fv = 0
        for p in pts:
            Fv |= 1 << (p ^ v)
        out.add(tuple(sorted((Fm | Fv, Fv))))
    for a, b in out:
        assert a ^ b == Fm and a in F.FIDX and b in F.FIDX and a != b
    return sorted(out)


def test5(key):
    U = 0
    for a in key:
        U |= a
    if F.G6 & ~U:
        return None
    Wspan = []
    for a in key:
        Wspan += F.quad_basis(F.FL[F.FIDX[a]][1], F.FL[F.FIDX[a]][2])
    return F.red_int(F.G6 ^ F.e2(list(key)), F.echelon(Wspan)) == 0


def run_a(part, nparts):
    """Case (a): two members A1, A2 with A1 + A2 = 1_F a flat; then {F, A3, A4, A5} is a
    zero-sum family of four distinct flats.  F over orbit reps, {A3, A4} over pairs."""
    reps, size = F.flat_orbit_reps()
    SF = np.sort(F.FLM)
    t0 = time.time()
    n4 = ncov = ns = 0
    for ir, r in enumerate(reps):
        if ir % nparts != part:
            continue
        Fm = F.FL[r][0]
        P = partners(r)
        for j in range(len(F.FL)):
            A3 = F.FL[j][0]
            if A3 == Fm:
                continue
            X = np.uint64(Fm ^ A3) ^ F.FLM[j + 1:]
            for h in np.nonzero(F.member(X, SF))[0]:
                A4, A5 = int(F.FLM[j + 1 + h]), int(X[h])
                if A4 == Fm or A5 in (Fm, A3, A4) or A5 < max(A3, A4):
                    continue                # each triple once: A5 is its largest mask
                n4 += 1
                U3 = A3 | A4 | A5
                for A1, A2 in P:
                    if F.G6 & ~(U3 | A1 | A2) or {A1, A2} & {A3, A4, A5}:
                        continue
                    ncov += 1
                    if test5(tuple(sorted((A1, A2, A3, A4, A5)))):
                        ns += 1
                        print(f"SURV dep5a {(A1, A2, A3, A4, A5)}", flush=True)
        print(f"F rep {r}: partners {len(P)}, 4-deps {n4}, cover {ncov}, surv {ns} "
              f"({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE dep5a part {part}/{nparts}: 4-deps {n4}, cover {ncov}, surv {ns}", flush=True)


def run_a2(part, nparts):
    """run_a with the sorted pair index: {A4, A5} with A4 + A5 = F + A3 read off directly;
    each triple {A3, A4, A5} kept once (A3 its least mask)."""
    PS = np.load(PAIRPATH % "S", mmap_mode="r")
    PI = np.load(PAIRPATH % "I", mmap_mode="r")
    PJ = np.load(PAIRPATH % "J", mmap_mode="r")
    reps, size = F.flat_orbit_reps()
    t0 = time.time()
    n4 = ncov = ns = 0
    for ir, r in enumerate(reps):
        if ir % nparts != part or r == len(F.FL) - 1:
            continue                    # F = E is done by run_aE
        Fm = F.FL[r][0]
        P = partners(r)
        keys = np.uint64(Fm) ^ F.FLM
        lo = np.searchsorted(PS, keys, "left")
        hi = np.searchsorted(PS, keys, "right")
        for j in np.nonzero(hi > lo)[0]:
            A3 = int(F.FLM[j])
            if A3 == Fm:
                continue
            for q in range(int(lo[j]), int(hi[j])):
                A4, A5 = int(F.FLM[PI[q]]), int(F.FLM[PJ[q]])
                if Fm in (A4, A5) or A3 in (A4, A5) or A3 > min(A4, A5):
                    continue
                n4 += 1
                U3 = A3 | A4 | A5
                for A1, A2 in P:
                    if F.G6 & ~(U3 | A1 | A2) or {A1, A2} & {A3, A4, A5}:
                        continue
                    ncov += 1
                    if test5(tuple(sorted((A1, A2, A3, A4, A5)))):
                        ns += 1
                        print(f"SURV dep5a {(A1, A2, A3, A4, A5)}", flush=True)
        print(f"F rep {r}: partners {len(P)}, 4-deps {n4}, cover {ncov}, surv {ns} "
              f"({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE dep5a2 part {part}/{nparts}: 4-deps {n4}, cover {ncov}, surv {ns}", flush=True)


def run_aE(part, nparts):
    """Case (a) with F = E (all of F_2^6): partners are the 63 pairs of complementary
    hyperplanes; one echelon per 4-dependency, extended by the two hyperplanes' Quad."""
    r = len(F.FL) - 1
    Em = F.FL[r][0]
    P = partners(r)
    deps = F.deps4_containing(Em)
    print(f"F = E: partners {len(P)}, 4-dependencies {len(deps)}", flush=True)
    QB = {}

    def qb(a):
        if a not in QB:
            QB[a] = F.quad_basis(F.FL[F.FIDX[a]][1], F.FL[F.FIDX[a]][2])
        return QB[a]
    ns = 0
    t0 = time.time()
    for n, trip in enumerate(deps):
        if n % nparts != part:
            continue
        B3 = F.echelon(qb(trip[0]) + qb(trip[1]) + qb(trip[2]))
        for A1, A2 in P:
            if {A1, A2} & set(trip):
                continue
            key = (A1, A2) + trip
            B = dict(B3)
            B = F.echelon(list(B.values()) + qb(A1) + qb(A2))
            if F.red_int(F.G6 ^ F.e2(list(key)), B) == 0:
                ns += 1
                print(f"SURV dep5aE {key}", flush=True)
        if n % 2000 == part:
            print(f"dep {n}: surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE dep5aE part {part}/{nparts}: surv {ns}", flush=True)


def run(part, nparts):
    T2 = np.load(T2PATH, mmap_mode="r")
    bm = np.load(BMPATH, mmap_mode="r")
    PS = np.load(PAIRPATH % "S", mmap_mode="r")
    PI = np.load(PAIRPATH % "I", mmap_mode="r")
    PJ = np.load(PAIRPATH % "J", mmap_mode="r")
    SF = np.sort(F.FLM)
    reps, idx = stab_reps()
    print(f"flats through p: {len(idx)}, Stab(p)-orbits: {len(reps)}, T2: {len(T2)}", flush=True)
    t0 = time.time()
    seen = set()
    nhit = n5 = ncov = ns = 0
    for ir, r in enumerate(reps):
        if ir % nparts != part:
            continue
        A1 = F.FL[r][0]
        flat1 = F.member(np.uint64(A1) ^ F.FLM, SF)          # A1 + A3 is a flat
        for jj, j in enumerate(idx):
            if jj % 700 == 0:
                print(f"  rep {r} A2 {jj}: hits {nhit} dep5 {n5} ({time.time() - t0:.0f}s)", flush=True)
            A2 = F.FL[j][0]
            if A2 == A1 or flat1[j]:
                continue                 # A1 + A2 a flat: case (a), done by run_a
            flat2 = F.member(np.uint64(A2) ^ F.FLM, SF)
            X = np.uint64(A1 ^ A2) ^ F.FLM
            hit = np.nonzero(in_T2(X, T2, bm) & ~flat1 & ~flat2)[0]
            nhit += len(hit)
            for h in hit:
                A3 = int(F.FLM[h])
                if A3 in (A1, A2):
                    continue
                P3 = np.uint64(int(X[h]))
                lo = int(np.searchsorted(PS, P3, "left"))
                hi = int(np.searchsorted(PS, P3, "right"))
                assert hi > lo                  # P3 is in T2, so some pair sums to it
                for q in range(lo, hi):
                    A4, A5 = int(F.FLM[PI[q]]), int(F.FLM[PJ[q]])
                    if {A4, A5} & {A1, A2, A3}:
                        continue
                    n5 += 1                     # counted with multiplicity
                    U = A1 | A2 | A3 | A4 | A5
                    if F.G6 & ~U:
                        continue
                    key = tuple(sorted((A1, A2, A3, A4, A5)))
                    if key in seen:
                        continue
                    seen.add(key)
                    ncov += 1
                    Wspan = []
                    for a in key:
                        Wspan += F.quad_basis(F.FL[F.FIDX[a]][1], F.FL[F.FIDX[a]][2])
                    if F.red_int(F.G6 ^ F.e2(list(key)), F.echelon(Wspan)) == 0:
                        ns += 1
                        print(f"SURV dep5 {key}", flush=True)
        print(f"rep {r} done: T2 hits={nhit} dep5={n5} cover={ncov} surv={ns} "
              f"({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE dep5 part {part}/{nparts}: dep5={n5} cover={ncov} surv={ns}", flush=True)


if __name__ == "__main__":
    if ARGS[0] == "build":
        build()
    elif ARGS[0] == "pairs":
        build_pairs()
    elif ARGS[0] == "runa":
        run_a(int(ARGS[1]), int(ARGS[2]))
    elif ARGS[0] == "runa2":
        run_a2(int(ARGS[1]), int(ARGS[2]))
    elif ARGS[0] == "runaE":
        run_aE(int(ARGS[1]), int(ARGS[2]))
    elif ARGS[0] == "partners":          # selftest: brute-force partner count for a few flats
        for r in (0, 100, 3000, 15000, 25000, len(F.FL) - 1):
            Fm = F.FL[r][0]
            SF = set(int(x) for x in F.FLM)
            brute = sum(1 for a in SF if (a ^ Fm) in SF and a < (a ^ Fm))
            print(r, len(F.FL[r][2]), len(partners(r)), brute, flush=True)
    elif ARGS[0] == "bitmap":
        build_bitmap()
        T2 = np.load(T2PATH, mmap_mode="r")
        bm = np.load(BMPATH, mmap_mode="r")
        rng = np.random.default_rng(1)
        X = np.concatenate([np.asarray(T2[rng.integers(0, len(T2), 100000)]),
                            rng.integers(0, 2 ** 63, 100000, dtype=np.uint64),
                            np.uint64(int(F.FLM[5])) ^ F.FLM])
        assert (in_T2(X, T2, bm) == F.member(X, T2)).all()
        print("selftest in_T2 == binary search on", len(X), "keys: OK", flush=True)
    else:
        run(int(ARGS[1]), int(ARGS[2]))
