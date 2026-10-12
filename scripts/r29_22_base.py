"""r29_22_base.py -- all 4-term decompositions of t5 = u' (x) u (5 qubits; bits 0,1 = u',
bits 2,3,4 = u, sliced qubit = bit 4), t5 = [a | b], a = u' (x) u', b = u' (x) delta_00, by S0373:
pieces (u_j | v_j), u_j, v_j in {0} u stabilizer, v_j in {0} u mu P u_j when u_j != 0.
  A1: three nonzero u_j (an optimal decomposition of a, S0583) + a piece (0 | v_4);
  A2: four nonzero u_j in a rigid 3-span (one ray repeated);
  A3: four independent u_j (candidates from r29_22_u4.c, made exact here).
Usage: python scripts/r29_22_base.py OUT.pkl [A3-candidate files...]
"""
import sys, time, itertools, pickle, math
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, exact_rank
from r28_03_lift import coefficients
from r29_22_lib import lift, wvec, ray_norm, rkey, pauli_orbit, orbit_value

T5 = wvec([0, 0, 1, 1, 1])
A4, B4 = T5[:16], T5[16:]
U1 = np.array([1, 1, 1, 0], complex)
assert np.array_equal(A4, np.kron(U1, U1)) and np.array_equal(B4, np.kron([1, 0, 0, 0], U1))
Z16 = np.zeros(16, complex)


def full_orbit(u):
    O = pauli_orbit(u)
    return [Z16] + [(1j ** m) * O[k] for k in range(len(O)) for m in range(4)]


def proj_key(v):
    """exact projective key of a nonzero Gaussian-integer vector (canonical primitive form)."""
    from r26_01_stab import canon
    return canon(v[None, :])[0].tobytes()


def is_ray_multiple(r, raykeys):
    """if r = lam * s for a stabilizer ray s: return (lam, s) else None."""
    if not (np.abs(r) > 0.5).any():
        return None
    s, lam = ray_norm(r)
    sr = np.rint(s.real) + 1j * np.rint(s.imag)
    if not np.allclose(s, sr):
        return None
    k = rkey(sr)
    return (lam, sr) if k in raykeys else None


def optimal_decs(S4):
    """the two 3-term decompositions of a (S0583) as (rays, Dc, D)."""
    xs = np.arange(16)
    b = lambda j: (xs >> j) & 1
    g1 = (-1.0) ** (b(0) * b(1) + b(2) * b(3)) + 0j
    g2 = (-1.0) ** (b(0) * b(1)) + 0j
    g3 = (-1.0) ** (b(2) * b(3)) + 0j
    d = np.zeros(16, complex); d[15] = 1
    out = []
    for rays in ([np.ones(16, complex), g1, d], [g2, g3, d]):
        D, Dc = coefficients(rays, A4)
        out.append((rays, Dc, D))
    return out


from fractions import Fraction as F


def gq(z):
    return (F(int(round(z.real))), F(int(round(z.imag))))


def gq_div(x, y):
    """Gaussian-integer complex x / y as a pair of Fractions."""
    xr, xi = gq(x)
    yr, yi = gq(y)
    n = yr * yr + yi * yi
    return ((xr * yr + xi * yi) / n, (xi * yr - xr * yi) / n)


def qdiv(x, y):
    """(Fraction pair) x / (Gaussian-integer complex) y."""
    xr, xi = x
    yr, yi = gq(y)
    n = yr * yr + yi * yi
    return ((xr * yr + xi * yi) / n, (xi * yr - xr * yi) / n)


def make_dec(states, coeffs):
    """states: unit/zero complex vectors; coeffs: pairs of Fractions.  Returns (rays, Dc, D)
    with D a positive integer, Dc Gaussian ints (complex), rays normalised."""
    rays, cs = [], []
    for s, (cr, ci) in zip(states, coeffs):
        r, lam = ray_norm(s)           # s = lam * r, lam a unit
        lr, li = gq(lam)
        cs.append((cr * lr - ci * li, cr * li + ci * lr))
        rays.append(np.rint(r.real) + 1j * np.rint(r.imag))
    D = 1
    for cr, ci in cs:
        for q in (cr, ci):
            D = D * q.denominator // math.gcd(D, q.denominator)
    Dc = [complex(int(cr * D), int(ci * D)) for cr, ci in cs]
    return rays, Dc, int(D)


def check_dec(dec, t):
    rays, Dc, D = dec
    tot = sum(c * s for c, s in zip(Dc, rays))
    assert np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), D * t), "bad decomposition"
    assert exact_rank(rays) == len(rays)


def case_A1(raykeys):
    out = []
    for rays, Dc, D in optimal_decs(None):
        Os = [np.array(full_orbit(u)) for u in rays]
        for i1, v1 in enumerate(Os[0]):
            part = D * B4 - Dc[0] * v1
            for i2, v2 in enumerate(Os[1]):
                p2 = part - Dc[1] * v2
                R = p2[None, :] - Dc[2] * Os[2]
                for i3 in range(len(Os[2])):
                    hit = is_ray_multiple(R[i3], raykeys)
                    if hit is None:
                        continue
                    lam, v4 = hit
                    vs = [v1, v2, Os[2][i3]]
                    st = [np.concatenate([u, v]) for u, v in zip(rays, vs)] + [np.concatenate([Z16, v4])]
                    co = [gq_div(c, D) for c in Dc]
                    co.append(gq_div(lam, D))
                    out.append(make_dec(st, co))
    return out


def exact_spans_from_candidates(files, S4, index_of):
    """exact 4-dim stabilizer-spanned U containing a from the mod-p candidate lines."""
    from r28_03_spans import residual
    from r29_22_lib import depth
    found = {}
    ncand = 0
    for fn in files:
        for line in open(fn):
            p = [int(z) for z in line.split()]
            if len(p) < 3:
                continue
            ncand += 1
            s1, s2, m, mem = p[0], p[1], p[2], p[3:]
            K = residual(S4[mem], np.array([A4, S4[s1], S4[s2]]))
            nz = K.any(axis=1)
            zero = [mem[i] for i in range(len(mem)) if not nz[i]]
            groups = {}
            for i in range(len(mem)):
                if nz[i]:
                    groups.setdefault(K[i].tobytes(), []).append(mem[i])
            for cls in groups.values():
                if len(cls) < 2:
                    continue
                rows = zero + cls
                if exact_rank([S4[i] for i in rows]) != 4:
                    continue
                basis = []
                for i in rows:
                    if exact_rank([S4[j] for j in basis + [i]]) == len(basis) + 1:
                        basis.append(i)
                res = depth([S4[i] for i in basis], A4)
                from r29_22_lib import sigma_vectors
                sig = frozenset(index_of[rkey(v)] for v in sigma_vectors(res[4], res[5]))
                found[sig] = res[:4]
    return found, ncand


def decs_of_span(sig, S4):
    """4-term decompositions of a inside U (all coefficients nonzero)."""
    out = []
    for quad in itertools.combinations(sorted(sig), 4):
        rows = [S4[i] for i in quad]
        if exact_rank(rows) < 4:
            continue
        D, Dc = coefficients(rows, A4)
        if all(abs(c) > 0.5 for c in Dc):
            out.append((rows, Dc, D))
    return out


def verify_span(sig, S4, index_of):
    """exact check that the candidate set is Sigma(U) of a 4-dim U containing a."""
    from r29_22_lib import depth, sigma_vectors
    sig = sorted(sig)
    basis = []
    for i in sig:
        if exact_rank([S4[j] for j in basis + [i]]) == len(basis) + 1:
            basis.append(i)
    if len(basis) != 4 or exact_rank([S4[i] for i in basis] + [A4]) != 4:
        return None
    res = depth([S4[i] for i in basis], A4)
    exact = frozenset(index_of[rkey(v)] for v in sigma_vectors(res[4], res[5]))
    return exact, res[:4]


_S4 = None
_RK = None


def _verify(s):
    return verify_span(s, _S4, _RK)


def _lift_span(sig):
    out = []
    for rows, Dc, D in decs_of_span(sig, _S4):
        for vs in lift(rows, Dc, D, B4):
            st = [np.concatenate([u, v]) for u, v in zip(rows, vs)]
            out.append(make_dec(st, [gq_div(c, D) for c in Dc]))
    return out


def case_A3(files, S4, perms, log, nproc=1):
    global _S4
    _S4 = S4
    raykeys = {rkey(S4[i]): i for i in range(len(S4))}
    cands, nl = set(), 0
    for fn in files:
        for line in open(fn):
            p = [int(z) for z in line.split()]
            if len(p) > 3:
                nl += 1
                cands.add(frozenset(p[3:]))
    canon = lambda s: min(tuple(sorted(int(P[i]) for i in s)) for P in perms)
    reps = {canon(s) for s in cands}
    log("A3: %d candidate lines, %d distinct sets, %d H-orbits" % (nl, len(cands), len(reps)))
    found = {}
    from multiprocessing import Pool
    global _RK
    _RK = raykeys
    with Pool(nproc) as pool:
        ver = pool.map(_verify, sorted(reps), chunksize=4)
    for s, v in zip(sorted(reps), ver):
        assert v is not None and v[0] == frozenset(s), "candidate is not an exact Sigma(U)"
        found[frozenset(s)] = v[1]
    full = {frozenset(int(P[i]) for i in s) for s in found for P in perms}
    log("A3: all %d orbit reps verified exactly; %d spans after expansion by H" % (len(found), len(full)))
    with Pool(nproc) as pool:
        res = pool.map(_lift_span, sorted(full, key=sorted), chunksize=8)
    out = [d for lst in res for d in lst]
    log("A3: %d lifts" % len(out))
    return out, found, full


def single_decs(kmax):
    """2-term decompositions of w_2 .. w_kmax (r29_22_single), as dict k -> list."""
    from r29_22_single import lift_all
    S2 = enum_stab(2)
    w2 = wvec([0, 0])
    decs = []
    for i, j in itertools.combinations(range(len(S2)), 2):
        if exact_rank([S2[i], S2[j]]) == 2 and exact_rank([S2[i], S2[j], w2]) == 2:
            D, Dc = coefficients([S2[i], S2[j]], w2)
            if all(abs(c) > 0.5 for c in Dc):
                decs.append(([S2[i], S2[j]], Dc, D))
    out = {2: decs}
    for k in range(3, kmax + 1):
        t = wvec([0] * k)
        decs = lift_all(decs, t[2 ** (k - 1):])
        out[k] = decs
    return out


def product_keys(d1, d2):
    """keys of the product decompositions (first factor on the low bits)."""
    keys = set()
    for r1, _, _ in d1:
        for r2, _, _ in d2:
            keys.add(frozenset(rkey(ray_norm(np.kron(y, x))[0]) for x in r1 for y in r2))
    return keys


def dec_key(dec):
    return frozenset(rkey(s) for s in dec[0])


def case_A2():
    """D b = sum_{k != m} Dc_k v_k + Dc_m v'' + lam (v' - v''), lam not in {0, Dc_m}."""
    out = []
    for rays, Dc, D in optimal_decs(None):
        Os = [np.array(full_orbit(u)) for u in rays]
        for m in range(3):
            k1, k2 = [k for k in range(3) if k != m]
            Om = Os[m]
            for i2, vpp in enumerate(Om):
                dirs = {}
                for i1, vp in enumerate(Om):
                    if i1 != i2:
                        dirs.setdefault(proj_key(vp - vpp), []).append(i1)
                for ia, va in enumerate(Os[k1]):
                    base = D * B4 - Dc[k1] * va - Dc[m] * vpp
                    for ib, vb in enumerate(Os[k2]):
                        r = base - Dc[k2] * vb
                        if not (np.abs(r) > 0.5).any():
                            continue
                        for i1 in dirs.get(proj_key(r), []):
                            d = Om[i1] - vpp
                            c = int(np.argmax(np.abs(d) > 0.5))
                            lr, li = gq_div(r[c], d[c])
                            lam = complex(lr, li)
                            assert np.allclose(lam * d, r)
                            if abs(lam - Dc[m]) < 1e-9:
                                continue
                            st = [np.concatenate([rays[k1], va]), np.concatenate([rays[k2], vb]),
                                  np.concatenate([rays[m], vpp]), np.concatenate([rays[m], Om[i1]])]
                            cm = gq(Dc[m])
                            co = [gq_div(Dc[k1], D), gq_div(Dc[k2], D),
                                  qdiv((cm[0] - lr, cm[1] - li), D), qdiv((lr, li), D)]
                            out.append(make_dec(st, co))
    return out


if __name__ == '__main__':
    t0 = time.time()
    log = lambda s: print(s, "time %.0fs" % (time.time() - t0), flush=True)
    args = sys.argv[1:]
    nproc = 1
    if '--nproc' in args:
        k = args.index('--nproc')
        nproc = int(args[k + 1])
        args = args[:k] + args[k + 2:]
    outfile, files = args[0], args[1:]
    S4 = enum_stab(4)
    raykeys = {rkey(S4[i]): i for i in range(len(S4))}
    allc = {}
    for name, decs in (("A1", case_A1(raykeys)), ("A2", case_A2())):
        for d in decs:
            check_dec(d, T5)
            allc.setdefault(dec_key(d), (name, d))
        log("%s: %d decompositions (%d distinct so far)" % (name, len(decs), len(allc)))
    found = full = None
    if files:
        from r29_22_prep import group_perms
        perms, _, _ = group_perms(S4, A4)
        decs, found, full = case_A3(files, S4, perms, log, nproc)
        for d in decs:
            check_dec(d, T5)
            allc.setdefault(dec_key(d), ("A3", d))
        log("A3: %d decompositions (%d distinct in total)" % (len(decs), len(allc)))
    sd = single_decs(3)
    pk = product_keys(sd[2], sd[3])
    log("product decompositions w2 (x) w3: %d, all found: %s" % (len(pk), pk <= set(allc)))
    from collections import Counter
    log("by case: %s" % sorted(Counter(v[0] for v in allc.values()).items()))
    with open(outfile, 'wb') as f:
        pickle.dump(dict(decs=[v[1] for v in allc.values()], cases=[v[0] for v in allc.values()],
                         a3_found=found, a3_full=full), f)
    log("saved %s" % outfile)
