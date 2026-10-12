"""Round 29 route 42 (referee of route 29): independent re-implementation of the depth-2
F_2 level test of S1182 at (n, 2) for the level-zero pair and for every zero-sum triple.

Points of E = {x in F_2^n : |x| even} are y = (x_1..x_{n-1}) in F_2^m, m = n - 1, as ints;
x_n = parity(y).  The target is G = 1_{|y| in {1,2}} (= delta_{n,2} on E).  A set is an int
bitmask over the 2^m points.  Written independently of scripts/r29_29_*.py: subspaces by
reduced row echelon forms, Quad(A) as 1_A times AMBIENT monomials of degree <= 2, echelon by
lowest pivot, symmetry by the generators (1 2) and (1 2 ... n), triples by brute force (no
use of the small-dependency lemma), k-flat search by plain exhaustion (no pivot trick).
usage: python r29_42_ref.py MODE n k [part nparts] [--toggle=y]
modes: orbits | pair | triple | ctrl344 | partners
"""
import sys
import time
import itertools
import numpy as np

TOG = [int(a.split("=")[1]) for a in sys.argv if a.startswith("--toggle=")]
ARGV = [a for a in sys.argv if not a.startswith("--toggle=")]
MODE = ARGV[1]
N = int(ARGV[2]) if len(ARGV) > 2 else 7
M = N - 1
NP = 1 << M


def pc(x):
    return bin(x).count("1")


G = 0
for _y in range(NP):
    if pc(_y) in (1, 2):
        G |= 1 << _y
for _t in TOG:
    G ^= 1 << _t


def rref_subspaces(m):
    """All subspaces of F_2^m, one reduced row echelon basis each (pivot = top bit)."""
    out = []
    for d in range(m + 1):
        for piv in itertools.combinations(range(m), d):
            free = [[b for b in range(p) if b not in piv] for p in piv]
            for zs in itertools.product(*[range(1 << len(f)) for f in free]):
                basis = []
                for p, f, z in zip(piv, free, zs):
                    v = 1 << p
                    for i, b in enumerate(f):
                        if (z >> i) & 1:
                            v |= 1 << b
                    basis.append(v)
                out.append(basis)
    return out


def span(basis):
    pts = [0]
    for b in basis:
        pts = pts + [p ^ b for p in pts]
    return pts


def all_flats(m):
    subs = rref_subspaces(m)
    fl = []
    for basis in subs:
        pts = span(basis)
        seen = set()
        for a in range(1 << m):
            mk = 0
            for p in pts:
                mk |= 1 << (p ^ a)
            if mk not in seen:
                seen.add(mk)
                fl.append(mk)
    return subs, fl


SUBS, FL = all_flats(M)
FIDX = {f: i for i, f in enumerate(FL)}
FLA = np.array(FL, dtype=np.uint64)


def point_map(perm):
    """perm: list, x-coordinate i -> perm[i] (0-based, n coordinates).  Map on y."""
    out = []
    for y in range(NP):
        x = y | ((pc(y) & 1) << M)
        x2 = 0
        for i in range(N):
            if (x >> i) & 1:
                x2 |= 1 << perm[i]
        assert pc(x2) % 2 == 0
        out.append(x2 & (NP - 1))
    return out


def mask_img(mk, pm):
    out, k = 0, 0
    while mk:
        if mk & 1:
            out |= 1 << pm[k]
        mk >>= 1
        k += 1
    return out


def orbits(idx, perms):
    """Union-find orbits of the flats FL[i], i in idx, under the given permutations."""
    pms = [point_map(p) for p in perms]
    par = {i: i for i in idx}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for i in idx:
        for pm in pms:
            j = FIDX[mask_img(FL[i], pm)]
            ra, rb = find(i), find(j)
            if ra != rb:
                par[max(ra, rb)] = min(ra, rb)
    size = {}
    for i in idx:
        size[find(i)] = size.get(find(i), 0) + 1
    return sorted(size), size


TRANS = [1, 0] + list(range(2, N))              # (1 2)
CYCLE = [(i + 1) % N for i in range(N)]         # (1 2 ... n)
MONO = []                                       # ambient monomials of degree <= 2
for _mon in [()] + [(i,) for i in range(M)] + list(itertools.combinations(range(M), 2)):
    _v = 0
    for _y in range(NP):
        if all((_y >> i) & 1 for i in _mon):
            _v |= 1 << _y
    MONO.append(_v)


def quad(A):
    return [A & mo for mo in MONO]


def basis_of(vecs):
    """Fully reduced echelon basis, pivot = LOWEST set bit: list of (pivot, vec)."""
    B = []
    for v in vecs:
        for p, b in B:
            if (v >> p) & 1:
                v ^= b
        if v:
            p = (v & -v).bit_length() - 1
            B = [(q, b ^ v) if (b >> p) & 1 else (q, b) for q, b in B]
            B.append((p, v))
    return B


def red1(x, B):
    for p, b in B:
        if (x >> p) & 1:
            x ^= b
    return x


def redA(arr, B):
    arr = arr.copy()
    for p, b in B:
        sel = (arr >> np.uint64(p)) & np.uint64(1)
        arr ^= sel * np.uint64(b)
    return arr


def e2(masks):
    c = 0
    for a, b in itertools.combinations(masks, 2):
        c ^= a & b
    return c


def in_span(x, vecs):
    return len(basis_of(vecs + [x])) == len(basis_of(vecs))


def solve(tau, Wvecs, k):
    """Exhaustive: is tau + (sum of <= k flat indicators) in span(Wvecs)?  Returns
    (witness list of flat masks or None, number of distinct reduced flats)."""
    B = basis_of(Wvecs)
    R = redA(FLA, B)
    U = np.unique(np.append(R, np.uint64(0)))

    class Rep:                                # reduced value -> some flat (or 0), lazily
        def __getitem__(self, v):
            if v == 0:
                return 0
            return FL[int(np.nonzero(R == np.uint64(v))[0][0])]

        def __contains__(self, v):
            return v == 0 or bool((R == np.uint64(v)).any())
    rep = Rep()
    t = red1(tau, B)

    def inU(X):
        idx = np.searchsorted(U, X)
        idx[idx >= len(U)] = 0
        return U[idx] == X
    wit = None
    if t == 0:
        wit = []
    elif k >= 1 and t in rep:
        wit = [rep[t]]
    elif k >= 2:
        tt = np.uint64(t)
        h = np.nonzero(inU(tt ^ U))[0]
        if len(h):
            u = int(U[h[0]])
            wit = [rep[u], rep[t ^ u]]
        elif k >= 3:
            for u1 in U:
                h = np.nonzero(inU(tt ^ u1 ^ U))[0]
                if len(h):
                    u2 = int(U[h[0]])
                    wit = [rep[int(u1)], rep[u2], rep[t ^ int(u1) ^ u2]]
                    break
    if wit is not None:                       # unreduced re-check, independent of B
        h = tau
        for f in wit:
            assert f == 0 or f in FIDX
            h ^= f
        assert in_span(h, Wvecs)
    return wit, len(U)


def affine_dim(mk):
    pts = [y for y in range(NP) if (mk >> y) & 1]
    a0, rows = pts[0], []
    for p in pts[1:]:
        v = p ^ a0
        for r in rows:
            v = min(v, v ^ r)
        if v:
            rows.append(v)
            rows.sort(reverse=True)
    return len(rows)


def ttype(a, b, c):
    for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
        if x & y == 0 and x | y == z:
            return "I"
    s = pc(a)
    if pc(b) == s and pc(c) == s and all(pc(x & y) * 2 == s for x, y in ((a, b), (b, c), (a, c))):
        if 1 << affine_dim(a | b | c) == 2 * s:
            return "II"
    return "other"


def parts():
    if len(ARGV) > 5:
        return int(ARGV[4]), int(ARGV[5])
    return 0, 1


def mode_orbits():
    reps, size = orbits(range(len(FL)), [TRANS, CYCLE])
    print(f"n={N}: subspaces {len(SUBS)}, flats {len(FL)}, S_n-orbits {len(reps)}, "
          f"sizes sum {sum(size.values())}", flush=True)
    P = 3                                           # y of e_1 + e_2
    idx = [i for i in range(len(FL)) if (FL[i] >> P) & 1]
    st = [[1, 0] + list(range(2, N)), [0, 1, 3, 2] + list(range(4, N)),
          [0, 1] + [2 + (i + 1) % (N - 2) for i in range(N - 2)]]
    sreps, _s = orbits(idx, st)
    print(f"flats through e1+e2: {len(idx)}, Stab orbits {len(sreps)}", flush=True)
    return reps, size


def mode_pair(k):
    reps, size = orbits(range(len(FL)), [TRANS, CYCLE])
    part, npart = parts()
    ns = 0
    for ir, r in enumerate(reps):
        if ir % npart != part:
            continue
        A = FL[r]
        t0 = time.time()
        wit, nu = solve(G ^ e2([A, A]), quad(A), k)
        ns += wit is not None
        print(f"rep {r} |A|={pc(A)} orbit={size[r]} |U|={nu} surv={wit is not None} "
              f"wit={wit} ({time.time() - t0:.1f}s)", flush=True)
    print(f"DONE pair n={N} k={k} part {part}/{npart}: {ns} surviving reps", flush=True)


def mode_triple(k):
    reps, size = orbits(range(len(FL)), [TRANS, CYCLE])
    part, npart = parts()
    SFL = np.sort(FLA)
    nt = ns = 0
    types = {}
    t0 = time.time()
    for ir, r in enumerate(reps):
        if ir % npart != part:
            continue
        A1 = FL[r]
        X = np.uint64(A1) ^ FLA
        idx = np.searchsorted(SFL, X)
        idx[idx >= len(SFL)] = 0
        seen = set()
        for j in np.nonzero(SFL[idx] == X)[0]:
            A2, A3 = FL[j], int(X[j])
            if A2 == A1 or (min(A2, A3), max(A2, A3)) in seen:
                continue
            seen.add((min(A2, A3), max(A2, A3)))
            ty = ttype(A1, A2, A3)
            types[ty] = types.get(ty, 0) + 1
            nt += 1
            wit, nu = solve(G ^ e2([A1, A2, A3]), quad(A1) + quad(A2) + quad(A3), k)
            if wit is not None:
                ns += 1
                print(f"SURV {ty} {(A1, A2, A3)} wit={wit}", flush=True)
        print(f"rep {r}: triples {len(seen)} total {nt} surv {ns} ({time.time() - t0:.0f}s)",
              flush=True)
    print(f"DONE triple n={N} k={k} part {part}/{npart}: {nt} triples {types}, {ns} surviving",
          flush=True)


def ypt(*coords):
    """y of the 7-bit string with ones at the given 1-based coordinates (even weight)."""
    x = sum(1 << (c - 1) for c in coords)
    assert pc(x) % 2 == 0
    return x & (NP - 1)


def mode_ctrl344():
    """S0344: delta_{7,2} + |e6+e7> = (u_A - v_A)/2 + s1 + s2 + s3, A = {x_2 = 0} in E."""
    assert N == 7
    A = sum(1 << y for y in range(NP) if not (y >> 1) & 1)
    p, q = (1, 3, 4, 5, 6, 7), (2, 3, 4, 5)
    s1 = [ypt(6, 7), ypt(1, 2), ypt(*q), ypt(*p)]
    s2 = [ypt(2, 3), ypt(2, 4), ypt(2, 5), ypt(*q)]
    s3 = [ypt(2, 6), ypt(2, 7)]
    S = [sum(1 << y for y in s) for s in (s1, s2, s3)]
    print("supports are flats:", [s in FIDX for s in S], "A is a flat:", A in FIDX, flush=True)
    tau = G ^ (1 << ypt(6, 7)) ^ e2([A, A])
    print("explicit witness: tau + s1 + s2 + s3 in Quad(A):",
          in_span(tau ^ S[0] ^ S[1] ^ S[2], quad(A)), flush=True)
    wit, nu = solve(tau, quad(A), 3)
    print(f"search with toggled target: surv={wit is not None} wit={wit} |U|={nu}", flush=True)
    wit, nu = solve(G ^ e2([A, A]), quad(A), 3)
    print(f"search with the true target on the same A: surv={wit is not None}", flush=True)


def mode_partners():
    """Check route 29's partners() (r29_29_dep5.py) against brute force on all its reps."""
    sys.argv = [sys.argv[0]]
    sys.path.insert(0, "scripts")
    import r29_29_dep5 as D
    reps, _size = D.F.flat_orbit_reps()
    bad = 0
    for r in reps:
        F = D.F.FL[r][0]
        brute = set()
        for a in FL:
            b = a ^ F
            if b in FIDX and a != b:
                brute.add((min(a, b), max(a, b)))
        theirs = set(D.partners(r))
        bad += brute != theirs
        print(f"rep {r} dim {len(D.F.FL[r][2])}: brute {len(brute)} partners {len(theirs)} "
              f"equal {brute == theirs}", flush=True)
    print(f"DONE partners: {len(reps)} reps, {bad} mismatches", flush=True)


def mode_tcount():
    """All zero-sum triples of distinct flats, by type, against the closed-form counts of the
    type (I) / (II) families: sum over flats of (2^d - 1) and of 4 [d choose 2]_2."""
    SFL = np.sort(FLA)
    tot, types = 0, {}
    for i, A1 in enumerate(FL):
        X = np.uint64(A1) ^ FLA
        idx = np.searchsorted(SFL, X)
        idx[idx >= len(SFL)] = 0
        for j in np.nonzero(SFL[idx] == X)[0]:
            A2, A3 = FL[j], int(X[j])
            if A1 < A2 < A3:
                ty = ttype(A1, A2, A3)
                types[ty] = types.get(ty, 0) + 1
                tot += 1
    cI = cII = 0
    for A in FL:
        d = pc(A).bit_length() - 1
        cI += (1 << d) - 1
        cII += 4 * ((1 << d) - 1) * ((1 << d) - 2) // 6
    print(f"n={N}: zero-sum triples {tot} {types}; closed form I {cI}, II {cII}", flush=True)


def all_triples():
    SFL = np.sort(FLA)
    out = []
    for A1 in FL:
        X = np.uint64(A1) ^ FLA
        idx = np.searchsorted(SFL, X)
        idx[idx >= len(SFL)] = 0
        for j in np.nonzero(SFL[idx] == X)[0]:
            if A1 < FL[j] < int(X[j]):
                out.append((A1, FL[j], int(X[j])))
    return out


def mode_aabb(k):
    """|I_0| = 4 with a repeated support: (A, A, B, B), B = A allowed.  A over S_n-orbit
    reps, B over ALL flats, no support prune: plain exhaustive k-flat test."""
    reps, size = orbits(range(len(FL)), [TRANS, CYCLE])
    part, npart = parts()
    n = ns = 0
    t0 = time.time()
    for ir, r in enumerate(reps):
        if ir % npart != part:
            continue
        A = FL[r]
        QA = quad(A)
        for Bm in FL:
            n += 1
            wit, _nu = solve(G ^ e2([A, A, Bm, Bm]), QA + quad(Bm), k)
            if wit is not None:
                ns += 1
                print(f"SURV A={A} B={Bm} wit={wit}", flush=True)
        print(f"rep {r}: pairs {n} surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE aabb n={N} k={k} part {part}/{npart}: {n} pairs, {ns} surviving", flush=True)


def mode_aa3():
    """|I_0| = 5 = (A, A) + zero-sum triple, k = 0.  Here A runs over S_n-orbit reps and the
    triple over ALL zero-sum triples (route 29 did the opposite).  Necessary: G inside the
    union of the five supports (W and the carry live there)."""
    reps, size = orbits(range(len(FL)), [TRANS, CYCLE])
    part, npart = parts()
    T = all_triples()
    UT = np.array([a | b | c for a, b, c in T], dtype=np.uint64)
    print(f"triples {len(T)}", flush=True)
    nc = ns = 0
    t0 = time.time()
    for ir, r in enumerate(reps):
        if ir % npart != part:
            continue
        A = FL[r]
        need = np.uint64(G & ~A)
        QA = quad(A)
        for h in np.nonzero((UT & need) == need)[0]:
            nc += 1
            fam = [A, A] + list(T[h])
            B = basis_of(QA + quad(T[h][0]) + quad(T[h][1]) + quad(T[h][2]))
            if red1(G ^ e2(fam), B) == 0:
                ns += 1
                print(f"SURV A={A} triple={T[h]}", flush=True)
        print(f"rep {r}: candidates {nc} surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE aa3 n={N} part {part}/{npart}: {nc} candidates, {ns} surviving", flush=True)


if __name__ == "__main__":
    K = int(ARGV[3]) if len(ARGV) > 3 else 0
    if MODE == "tcount":
        mode_tcount()
    elif MODE == "aabb":
        mode_aabb(K)
    elif MODE == "aa3":
        mode_aa3()
    if MODE == "orbits":
        mode_orbits()
    elif MODE == "pair":
        mode_pair(K)
    elif MODE == "triple":
        mode_triple(K)
    elif MODE == "ctrl344":
        mode_ctrl344()
    elif MODE == "partners":
        mode_partners()
