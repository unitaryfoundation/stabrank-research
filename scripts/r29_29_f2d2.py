"""Round 29 route 29: F_2 level relations of a depth-2 five-term decomposition of D^7_2.

Coordinates: E (even-weight strings of F_2^7) = F_2^6 via y = (x_1..x_6); delta-bar = G6 =
indicator of |y| in {1,2}.  For a family of top-class supports A_i (i in I_0) the condition
(level relations (0)-(2) of S0346, added as in S0347) is
    G6 + C + F_1 + ... + F_k  in  W = sum_{i in I_0} Quad(A_i),   k = 5 - |I_0|,
C = sum over pairs of 1_{A_i cap A_k}, F_m flats or empty, Quad(A) = functions supported on A
of degree <= 2 on A.  We test it exactly in the quotient F_2^64 / W.
usage: python r29_29_f2d2.py MODE [args]   (modes: pair, typeI, typeII, aabb, aa3)
"""
import sys
import time
import numpy as np
from r29_29_lib import flats, flat_points, popc, members

M = int(sys.argv[2]) if len(sys.argv) > 2 else 6     # target D^{M+1}_2
NP = 1 << M
G6 = 0
for y in range(NP):
    if popc(y) in (1, 2):
        G6 |= 1 << y
for _a in sys.argv:                   # control: --toggle=P flips point P of the target
    if _a.startswith("--toggle="):
        G6 ^= 1 << int(_a.split("=")[1])
sys.argv = [_a for _a in sys.argv if not _a.startswith("--toggle=")]
FL = flats(M)                     # (mask, a0, basis)
FLM = np.array([f[0] for f in FL], dtype=np.uint64)
FIDX = {f[0]: i for i, f in enumerate(FL)}


def gens():
    """Point permutations generating S_7 acting on E = F_2^6."""
    out = []
    for k in range(M - 1):
        p = []
        for y in range(NP):
            a, b = (y >> k) & 1, (y >> (k + 1)) & 1
            z = y & ~((1 << k) | (1 << (k + 1)))
            p.append(z | (b << k) | (a << (k + 1)))
        out.append(p)
    p = []
    for y in range(NP):                # swap coordinate 6 with x_7 = parity
        z = y & ~(1 << (M - 1))
        p.append(z | ((popc(y) & 1) << (M - 1)))
    out.append(p)
    return out


GENS = gens()


def img(mask, p):
    out = 0
    for y in members(mask):
        out |= 1 << p[y]
    return out


def flat_orbit_reps():
    """Union-find over the generator images: one representative (least index) per orbit."""
    par = list(range(len(FL)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for i, f in enumerate(FL):
        for p in GENS:
            j = FIDX[img(f[0], p)]
            ra, rb = find(i), find(j)
            if ra != rb:
                par[max(ra, rb)] = min(ra, rb)
    reps = sorted({find(i) for i in range(len(FL))})
    size = {}
    for i in range(len(FL)):
        size[find(i)] = size.get(find(i), 0) + 1
    return reps, size


def quad_basis(a0, basis):
    """Basis of Quad(A): 1_A times the monomials of degree <= 2 in affine coordinates."""
    pts = flat_points(a0, basis)
    d = len(basis)
    mons = [()] + [(k,) for k in range(d)] + [(k, l) for k in range(d) for l in range(k + 1, d)]
    out = []
    for mon in mons:
        v = 0
        for t, p in enumerate(pts):
            if all((t >> k) & 1 for k in mon):
                v |= 1 << p
        out.append(v)
    return out


def echelon(vecs):
    """Fully reduced echelon basis {pivot_bit: vec} of the F_2-span of vecs."""
    B = {}
    for v in vecs:
        for pb in sorted(B, reverse=True):
            if (v >> pb) & 1:
                v ^= B[pb]
        if v:
            pb = v.bit_length() - 1
            for q in list(B):
                if (B[q] >> pb) & 1:
                    B[q] ^= v
            B[pb] = v
    return B


def red_int(x, B):
    for pb, v in B.items():
        if (x >> pb) & 1:
            x ^= v
    return x


def red_arr(arr, B):
    arr = arr.copy()
    for pb, v in B.items():
        sel = ((arr >> np.uint64(pb)) & np.uint64(1)).astype(bool)
        arr[sel] ^= np.uint64(v)
    return arr


def member(X, Rs):
    idx = np.searchsorted(Rs, X)
    idx[idx >= len(Rs)] = 0
    return Rs[idx] == X


def solve(tau, B, k, pivot=None):
    """Is red(tau) a sum of <= k reduced flats?  Returns a witness list of flat masks or None.
    pivot: a point that must lie in one of the flats (used only when k = 3)."""
    redF = red_arr(FLM, B)
    Rs = np.unique(np.append(redF, np.uint64(0)))
    t = np.uint64(red_int(tau, B))
    rep = {}
    for i in range(len(FL) - 1, -1, -1):
        rep[int(redF[i])] = int(FLM[i])
    rep[0] = 0
    if k == 0:
        return [] if t == 0 else None
    if k == 1:
        return [rep[int(t)]] if member(np.array([t]), Rs)[0] else None
    if k == 2:
        hit = np.nonzero(member(t ^ Rs, Rs))[0]
        if len(hit) == 0:
            return None
        r1 = int(Rs[hit[0]])
        return [rep[r1], rep[int(t) ^ r1]]
    cand = Rs if pivot is None else np.unique(redF[(FLM >> np.uint64(pivot)) & np.uint64(1) == 1])
    for r1 in cand:
        hit = np.nonzero(member(t ^ r1 ^ Rs, Rs))[0]
        if len(hit):
            r2 = int(Rs[hit[0]])
            return [rep[int(r1)], rep[r2], rep[int(t) ^ int(r1) ^ r2]]
    return None


def check(tau, B, wit):
    """Independent re-check of a witness: tau + sum of the flats lies in W."""
    h = tau
    for f in wit:
        assert f == 0 or f in FIDX
        h ^= f
    return red_int(h, B) == 0


def mode_pair(k):
    """|I_0| = 2: A_1 = A_2 = A, C = 1_A, W = Quad(A), k extra flats."""
    reps, size = flat_orbit_reps()
    print(f"M={M} flats={len(FL)} orbits={len(reps)} k={k}", flush=True)
    nsurv = 0
    for r in reps:
        A, a0, bas = FL[r]
        B = echelon(quad_basis(a0, bas))
        tau = G6 ^ A
        out = G6 & ~A
        pivot = (out & -out).bit_length() - 1 if out else None
        t0 = time.time()
        w = solve(tau, B, k, pivot)
        ok = w is not None and check(tau, B, w)
        if w is not None:
            nsurv += 1
            assert ok
        print(f"A dim={len(bas)} a0={a0} basis={bas} orbit={size[r]} survives={w is not None} "
              f"wit={w} ({time.time() - t0:.1f}s)", flush=True)
    print(f"DONE pair M={M} k={k}: {nsurv} surviving orbits of {len(reps)}", flush=True)


def tsets(a0, bas):
    """Points of the flat with their t-coordinates; quad spanning set of a t-defined subset."""
    return flat_points(a0, bas)


def quad_sub(pts, d, pred):
    """Spanning set of Quad(B) for B = {pts[t] : pred(t)} (an affine subflat of the flat)."""
    mons = [()] + [(k,) for k in range(d)] + [(k, l) for k in range(d) for l in range(k + 1, d)]
    out = []
    for mon in mons:
        v = 0
        for t, p in enumerate(pts):
            if pred(t) and all((t >> k) & 1 for k in mon):
                v |= 1 << p
        out.append(v)
    return out


def dot(a, b):
    return popc(a & b) & 1


def triple_configs():
    """One family per (orbit rep of the big flat, internal data): type (I) and (II) triples.
    Yields (label, list of three flat masks, union mask, spanning set of W, carry C)."""
    reps, size = flat_orbit_reps()
    for r in reps:
        A1, a0, bas = FL[r]
        d = len(bas)
        pts = tsets(a0, bas)
        for phi in range(1, 1 << d):             # type (I): A1 = A2 + A3 (halves)
            sub = [mask_from(pts, lambda t, c=c: dot(phi, t) == c) for c in (0, 1)]
            W = (quad_sub(pts, d, lambda t: dot(phi, t) == 0) + quad_sub(pts, d, lambda t: dot(phi, t) == 1))
            yield (("I", r, phi), [A1] + sub, A1, W, sub[0] ^ sub[1])
        seen = set()
        for p1 in range(1, 1 << d):              # type (II): P = A1 of dim >= 2
            for p2 in range(p1 + 1, 1 << d):
                S = frozenset((p1, p2, p1 ^ p2))
                if S in seen:
                    continue
                seen.add(S)
                for lab in range(4):            # values of (p1, p2) on the excluded coset C3
                    c3 = (lab & 1, lab >> 1)
                    psis = [(p1, c3[0]), (p2, c3[1]), (p1 ^ p2, c3[0] ^ c3[1])]
                    Bs, W = [], []
                    for psi, val in psis:
                        pr = (lambda t, psi=psi, val=val: dot(psi, t) != val)
                        Bs.append(mask_from(pts, pr))
                        W += quad_sub(pts, d, pr)
                    C3 = mask_from(pts, lambda t: dot(p1, t) == c3[0] and dot(p2, t) == c3[1])
                    yield (("II", r, p1, p2, lab), Bs, A1 & ~C3, W, A1 ^ C3)


def mask_from(pts, pred):
    v = 0
    for t, p in enumerate(pts):
        if pred(t):
            v |= 1 << p
    return v


def mode_triple(k):
    """|I_0| = 3 (types I, II): G6 + C + (k flats) in W."""
    n = ns = 0
    for lab, Bs, U, Wspan, C in triple_configs():
        B = echelon(Wspan)
        tau = G6 ^ C
        w = solve(tau, B, k)
        n += 1
        if w is not None:
            assert check(tau, B, w)
            ns += 1
            print(f"SURV {lab} supports={Bs} wit={w}", flush=True)
    print(f"DONE triple M={M} k={k}: {ns} surviving configurations of {n}", flush=True)


FULL = (1 << NP) - 1


def exact_in(h, Wspan):
    return red_int(h, echelon(Wspan)) == 0


def mode_aabb():
    """|I_0| = 4, supports (A, A, B, B) (B = A allowed): C = 1_A + 1_B (B = A: C = 0),
    W = Quad(A) + Quad(B), one extra flat or none.  Prune: outside A u B, G6 = F."""
    reps, size = flat_orbit_reps()
    n = ns = 0
    for r in reps:
        A, a0, bas = FL[r]
        QA = quad_basis(a0, bas)
        for j, (Bm, b0, bbas) in enumerate(FL):
            n += 1
            out = FULL & ~(A | Bm)
            need = G6 & out
            sel = (FLM & np.uint64(out)) == np.uint64(need)
            cands = [int(x) for x in FLM[sel]] + ([0] if need == 0 else [])
            if not cands:
                continue
            Wspan = QA + quad_basis(b0, bbas)
            C = 0 if Bm == A else A ^ Bm
            for F in cands:
                if exact_in(G6 ^ C ^ F, Wspan):
                    ns += 1
                    print(f"SURV A={A} (rep {r}) B={Bm} F={F}", flush=True)
                    break
    print(f"DONE aabb M={M}: {ns} surviving (A,B) of {n}", flush=True)


def mode_aa3():
    """|I_0| = 5, supports (A, A, B1, B2, B3) with a type (I)/(II) triple: no extra flat,
    G6 + 1_A + C_T in Quad(A) + W_T.  Prune: Lambda_2 inside A u U_T."""
    n = ns = 0
    for lab, Bs, U, WT, CT in triple_configs():
        n += 1
        need = G6 & ~U
        sel = (FLM & np.uint64(need)) == np.uint64(need)
        for i in np.nonzero(sel)[0]:
            A, a0, bas = FL[i]
            if exact_in(G6 ^ A ^ CT, WT + quad_basis(a0, bas)):
                ns += 1
                print(f"SURV {lab} triple={Bs} A={A}", flush=True)
    print(f"DONE aa3 M={M}: {ns} surviving of {n} triple configurations", flush=True)


def mode_aabbb(part, nparts):
    """Faster aabb: one echelon per (A, B), candidates reduced modulo it; split by rep."""
    reps, size = flat_orbit_reps()
    QB = [quad_basis(a0, bas) for (_m, a0, bas) in FL]
    n = ns = nc = 0
    t0 = time.time()
    for ir, r in enumerate(reps):
        if ir % nparts != part:
            continue
        A = FL[r][0]
        for j, (Bm, b0, bbas) in enumerate(FL):
            n += 1
            out = FULL & ~(A | Bm)
            need = G6 & out
            sel = (FLM & np.uint64(out)) == np.uint64(need)
            cands = [int(x) for x in FLM[sel]] + ([0] if need == 0 else [])
            if not cands:
                continue
            B = echelon(QB[r] + QB[j])
            C = 0 if Bm == A else A ^ Bm
            nc += len(cands)
            for F in cands:
                if red_int(G6 ^ C ^ F, B) == 0:
                    ns += 1
                    print(f"SURV A={A} (rep {r}) B={Bm} F={F}", flush=True)
                    break
        print(f"rep {r}: pairs {n}, candidates {nc}, surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE aabbb part {part}/{nparts} M={M}: {ns} surviving (A,B), {nc} candidates", flush=True)


def mode_aabb_one(r):
    """(A, A, B, B) for one representative A = FL[r] (used for A = E, where the support prune
    is void): all flats reduced at once modulo Quad(A) + Quad(B), for every flat B."""
    A, a0, bas = FL[r]
    QA = quad_basis(a0, bas)
    ns = 0
    t0 = time.time()
    for j, (Bm, b0, bbas) in enumerate(FL):
        B = echelon(QA + quad_basis(b0, bbas))
        C = 0 if Bm == A else A ^ Bm
        tgt = red_int(G6 ^ C, B)
        if tgt == 0 or bool((red_arr(FLM, B) == np.uint64(tgt)).any()):
            ns += 1
            print(f"SURV A={A} (rep {r}) B={Bm}", flush=True)
        if j % 2000 == 0:
            print(f"B {j}: surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE aabb_one rep {r} M={M}: {ns} surviving B of {len(FL)}", flush=True)


def deps4_containing(A1):
    """All unordered {A2, A3, A4} of distinct flats != A1 with A1 + A2 + A3 + A4 = 0."""
    SF = np.sort(FLM)
    out = set()
    for j in range(len(FL)):
        A2 = FL[j][0]
        if A2 == A1:
            continue
        X = np.uint64(A1 ^ A2) ^ FLM[j + 1:]
        for h in np.nonzero(member(X, SF))[0]:
            A3, A4 = int(FLM[j + 1 + h]), int(X[h])
            if A3 != A1 and A4 not in (A1, A2, A3):
                out.add(tuple(sorted((A2, A3, A4))))
    return sorted(out)


def mode_dep4_one(r, part, nparts):
    """Minimal 4-dependencies containing FL[r] (for r = E, where the support prune is void):
    every candidate extra flat tested at once by reducing all flats modulo W."""
    A1 = FL[r][0]
    QB = {}
    deps = deps4_containing(A1)
    print(f"4-dependencies containing rep {r}: {len(deps)}", flush=True)
    ns = 0
    t0 = time.time()
    for n, trip in enumerate(deps):
        if n % nparts != part:
            continue
        key = (A1,) + trip
        Wspan = []
        for a in key:
            if a not in QB:
                QB[a] = quad_basis(FL[FIDX[a]][1], FL[FIDX[a]][2])
            Wspan += QB[a]
        B = echelon(Wspan)
        tgt = red_int(G6 ^ e2(list(key)), B)
        U = A1 | trip[0] | trip[1] | trip[2]
        out = FULL & ~U
        sel = (FLM & np.uint64(out)) == np.uint64(G6 & out)
        fast = (tgt == 0 and G6 & out == 0) or bool((red_arr(FLM[sel], B) == np.uint64(tgt)).any())
        if M <= 4:                        # cross-check against the slow candidate loop
            cands = [int(x) for x in FLM[sel]] + ([0] if G6 & out == 0 else [])
            slow = any(red_int(G6 ^ e2(list(key)) ^ F, B) == 0 for F in cands)
            assert slow == fast
        if fast:
            ns += 1
            print(f"SURV dep4 {key}", flush=True)
        if n % 5000 == part:
            print(f"dep {n}: surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE dep4_one rep {r} part {part}/{nparts}: {ns} surviving", flush=True)


def mode_aa3b(part, nparts):
    """Faster aa3: echelon of W_T once per configuration, Quad(A) reduced modulo it."""
    QB = [quad_basis(a0, bas) for (_m, a0, bas) in FL]
    n = ns = nc = 0
    t0 = time.time()
    for lab, Bs, U, WT, CT in triple_configs():
        n += 1
        if n % nparts != part:
            continue
        need = G6 & ~U
        sel = np.nonzero((FLM & np.uint64(need)) == np.uint64(need))[0]
        if len(sel) == 0:
            continue
        BT = echelon(WT)
        for i in sel:
            A = FL[i][0]
            nc += 1
            tgt = red_int(G6 ^ A ^ CT, BT)
            if tgt == 0 or red_int(tgt, echelon([red_int(v, BT) for v in QB[i]])) == 0:
                ns += 1
                print(f"SURV {lab} triple={Bs} A={A}", flush=True)
        if n % 500 == part:
            print(f"config {n}: candidates {nc}, surv {ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE aa3b part {part}/{nparts} M={M}: {ns} surviving, {nc} candidates", flush=True)


def e2(masks):
    c = 0
    for a in range(len(masks)):
        for b in range(a + 1, len(masks)):
            c ^= masks[a] & masks[b]
    return c


def mode_dep4(part, nparts):
    """|I_0| = 4, four distinct flats with sum 0 (automatically a minimal dependency), one
    extra flat or none.  A1 runs over orbit reps (those with index = part mod nparts),
    {A2, A3} over unordered pairs of other flats, A4 = A1 + A2 + A3 must be a flat."""
    reps, size = flat_orbit_reps()
    SF = np.sort(FLM)
    n4 = nprune = ns = 0
    seen = set()
    t0 = time.time()
    for ir, r in enumerate(reps):
        if ir % nparts != part:
            continue
        A1 = FL[r][0]
        for j in range(len(FL)):
            A2 = FL[j][0]
            if A2 == A1:
                continue
            X = np.uint64(A1 ^ A2) ^ FLM[j + 1:]
            hit = np.nonzero(member(X, SF))[0]
            for h in hit:
                A3 = int(FLM[j + 1 + h])
                A4 = int(X[h])
                if A3 == A1 or A4 in (A1, A2, A3):
                    continue
                key = tuple(sorted((A1, A2, A3, A4)))
                if key in seen:
                    continue
                seen.add(key)
                n4 += 1
                U = A1 | A2 | A3 | A4
                out = FULL & ~U
                need = G6 & out
                sel = (FLM & np.uint64(out)) == np.uint64(need)
                cands = [int(x) for x in FLM[sel]] + ([0] if need == 0 else [])
                if not cands:
                    continue
                nprune += 1
                Wspan = []
                for a in key:
                    a0, bas = FL[FIDX[a]][1], FL[FIDX[a]][2]
                    Wspan += quad_basis(a0, bas)
                B = echelon(Wspan)
                C = e2(list(key))
                for F in cands:
                    if red_int(G6 ^ C ^ F, B) == 0:
                        ns += 1
                        print(f"SURV dep4 {key} F={F}", flush=True)
                        break
        print(f"rep {r} done: dep4={n4} pruned-survivors={nprune} surv={ns} ({time.time() - t0:.0f}s)", flush=True)
    print(f"DONE dep4 part {part}/{nparts}: {n4} dependencies, {nprune} pass support, {ns} survive", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    k = int(sys.argv[3]) if len(sys.argv) > 3 else None
    if mode == "pair":
        mode_pair(3 if k is None else k)
    if mode == "triple":
        mode_triple(2 if k is None else k)
    if mode == "aabb":
        mode_aabb()
    if mode == "aa3":
        mode_aa3()
    if mode == "dep4":
        mode_dep4(int(sys.argv[3]), int(sys.argv[4]))
    if mode == "aa3b":
        mode_aa3b(int(sys.argv[3]), int(sys.argv[4]))
    if mode == "aabbb":
        mode_aabbb(int(sys.argv[3]), int(sys.argv[4]))
    if mode == "dep4_one":
        r = len(FL) - 1 if int(sys.argv[3]) < 0 else int(sys.argv[3])
        mode_dep4_one(r, int(sys.argv[4]), int(sys.argv[5]))
    if mode == "aabb_one":
        mode_aabb_one(len(FL) - 1 if int(sys.argv[3]) < 0 else int(sys.argv[3]))
