"""Round 30 route 07: profile lifts at a coordinate side of t = 1_{Lambda_2} (7 qubits, on E).

Sliced coordinate x_7; y = (x_1..x_6); side 0 = even y (target D^6_2), side 1 = odd y (W_6).
A 5-term decomposition with two terms inside one side restricts on the other side to an
optimal decomposition (slice lemma S0373): its three terms are lifted to the first side as
mu P s (P a 6-qubit Pauli moving the parity, mu in mu_4) or 0, and the residual
R = target - sum c_j lift_j must have stabilizer rank <= 2.  This script enumerates the lift
triples up to S_6 x conjugation and decides chi(R) <= 2 EXACTLY by the double quotient over all
2,423,520 states of the side (R in span(s, s') iff [s'] ~ [s] in C^32 / span(R)).
usage: python3 r30_07_e0.py e0 PART NPARTS   (lift the unique D^6_2 decomposition to side 1)
       python3 r30_07_e0.py e1 PART NPARTS   (lift each optimal W_6 decomposition to side 0;
                                              needs logs/r30_07_rank3_64_1_all.json)
"""
import sys
import os
import json
import time
import itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_stab import stab_states                       # noqa: E402
from r29_41_exact import solve, depth, cstr, g as gq      # noqa: E402
from r29_41_rank3 import canon                            # noqa: E402
import r30_07_lib as L                                    # noqa: E402

MODE, PART, NPART = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
pc = L.pc
G7 = L.G6.astype(np.complex128)                           # target on y = 0..63
EVEN = [y for y in range(64) if pc(y) % 2 == 0]
ODD = [y for y in range(64) if pc(y) % 2 == 1]


def pauli(alpha, z, s):
    """(X^alpha Z^z s)(y) = (-1)^{z.(y+alpha)} s(y+alpha) on F_2^6."""
    out = np.zeros(64, dtype=np.complex128)
    for y in range(64):
        out[y] = (-1) ** pc(z & (y ^ alpha)) * s[y ^ alpha]
    return out


def norm1(v):
    nz = np.nonzero(np.abs(v) > 1e-9)[0]
    return v / v[nz[0]]


def lift_options(s, target_side):
    """Distinct normalised Pauli images of s with support on target_side (parity 0/1)."""
    seen, out = set(), []
    for alpha in range(64):
        if pc(alpha) % 2 != 1:
            continue
        for z in range(64):
            v = norm1(pauli(alpha, z, s))
            key = tuple(np.round(v, 6).tolist())
            if key not in seen:
                seen.add(key)
                out.append(v)
    opts = [np.zeros(64, dtype=np.complex128)]
    for v in out:
        for mu in (1, 1j, -1, -1j):
            opts.append(mu * v)
    return opts


def vpi_int(re, im):
    """pi-adic valuation of Gaussian integers (arrays); 99 for 0."""
    n = re.astype(np.int64) ** 2 + im.astype(np.int64) ** 2
    v = np.full(n.shape, 99, dtype=np.int64)
    nz = n != 0
    m = n.copy()
    m[~nz] = 1
    cnt = np.zeros(n.shape, dtype=np.int64)
    for _ in range(40):
        ev = (m % 2 == 0) & nz
        if not ev.any():
            break
        cnt += ev
        m = np.where(ev, m // 2, m)
    v[nz] = cnt[nz]
    return v


def anf_deg_le2(bits, nv=5):
    """bits: (K, 32) 0/1 truth tables on F_2^nv (entries t < 2^nv); True iff deg ANF <= 2."""
    a = bits.astype(np.uint8).copy()
    for k in range(nv):
        step = 1 << k
        idx = np.arange(32)
        hi = idx[(idx & step) != 0]
        a[:, hi] ^= a[:, hi ^ step]
    deg = np.array([pc(z) for z in range(32)])
    return ~np.any(a[:, deg >= 3] != 0, axis=1)


def anf_deg_le(bits, nv, k):
    """bits: (K, 32) truth tables on F_2^nv (entries t < 2^nv); True iff deg ANF <= k."""
    a = bits.astype(np.uint8).copy()
    idx = np.arange(32)
    for b in range(nv):
        hi = idx[(idx & (1 << b)) != 0]
        a[:, hi] ^= a[:, hi ^ (1 << b)]
    deg = np.array([pc(z) for z in range(32)])
    return ~np.any(a[:, deg > k] != 0, axis=1)


def support_filter(R2, sv=2):
    """Necessary conditions of Cor. 4.2 / S1624(a) on R = c4 U1 + c5 U2 (same flat A):
    with A0 = aff(supp R) (inside A): A0 minus supp R = A0 cap {q = q0} has degree <= 3 on
    A0, and N2 = {v(R) = -2} has degree <= 2 on A0.  R2 = 2^2-unit-free scaling, v(R2) = v(R)+2."""
    re = np.rint(R2.real).astype(np.int64)
    im = np.rint(R2.imag).astype(np.int64)
    assert np.allclose(re + 1j * im, R2)
    v = vpi_int(re, im)
    n2, supp = (v == sv - 2), (v < 99)                  # v(R2) = v(R) + sv
    keep = np.zeros(len(R2), dtype=bool)
    w32 = (1 << np.arange(32, dtype=np.int64))
    smask = (supp.astype(np.int64) * w32).sum(axis=1)
    order = np.argsort(smask, kind="stable")
    so = smask[order]
    for rows in np.split(order, np.nonzero(np.diff(so))[0] + 1):
        sm = int(smask[rows[0]])
        if sm == 0:
            continue
        p0, basis = aff_hull([z for z in range(32) if (sm >> z) & 1])
        d = len(basis)
        chart = []
        for t in range(1 << d):
            y = p0
            for kk in range(d):
                if (t >> kk) & 1:
                    y ^= basis[kk]
            chart.append(y)
        hole = np.zeros((1, 32), dtype=np.uint8)
        hole[0, :1 << d] = [0 if (sm >> y) & 1 else 1 for y in chart]
        if not anf_deg_le(hole, d, 3)[0]:
            continue
        f = np.zeros((len(rows), 32), dtype=np.uint8)
        f[:, :1 << d] = n2[rows][:, chart]
        keep[rows] = anf_deg_le(f, d, 2)
    return keep


def quartic_filter(R2):
    """R = U1 (c4 + c5 i^q) on A with U1 in mu_4: R^4 takes at most 4 distinct values on A,
    so at most 4 distinct nonzero values on supp R.  R2 = scale * R (Gaussian integers)."""
    re = np.rint(R2.real).astype(np.int64)
    im = np.rint(R2.imag).astype(np.int64)
    z2r, z2i = re * re - im * im, 2 * re * im
    z4r, z4i = z2r * z2r - z2i * z2i, 2 * z2r * z2i
    code = z4r * (1 << 31) + z4i
    code[(re == 0) & (im == 0)] = np.iinfo(np.int64).min        # zero entries: one class
    s = np.sort(code, axis=1)
    distinct = 1 + (np.diff(s, axis=1) != 0).sum(axis=1)
    haszero = (s[:, 0] == np.iinfo(np.int64).min)
    return (distinct - haszero) <= 4


def is_flat_mask(m):
    pts = [z for z in range(32) if (m >> z) & 1]
    if not pts or len(pts) & (len(pts) - 1):
        return False
    s = {p ^ pts[0] for p in pts}
    return all((a ^ b) in s for a in s for b in s)


def structure_filter(R2, sv):
    """[[S1624]](a) at D = 3 or 4 for R = c4 U1 + c5 U2 on one flat A (Cor. 4.2), v(R) >= -2:
    D=4: q even; N2={v=-2}=G nonempty with R^4 constant on it; T={v>=-1, R!=0}={q=2}
         with R^4 constant, and T nonempty forces supp R = A, a flat.
    D=3: N2={v=-2}={q odd} empty or a flat with R^4 taking <= 2 values; N1={v=-1}=G with R^4
         constant; N0={v>=0, R!=0}={q=2} with R^4 constant, nonempty forces supp R a flat."""
    re = np.rint(R2.real).astype(np.int64)
    im = np.rint(R2.imag).astype(np.int64)
    v = vpi_int(re, im) - sv
    z2r, z2i = re * re - im * im, 2 * re * im
    code = (z2r * z2r - z2i * z2i) * (1 << 31) + 2 * z2r * z2i
    supp = (re != 0) | (im != 0)
    BIG = np.iinfo(np.int64).max

    def nvals(mask):                                   # number of distinct codes on mask (<=2 cap)
        a = np.where(mask, code, BIG).min(axis=1)
        b = np.where(mask, code, -BIG).max(axis=1)
        c = np.where(mask & (code != a[:, None]) & (code != b[:, None]), 1, 0).sum(axis=1)
        return np.where(~mask.any(axis=1), 0, np.where(a == b, 1, np.where(c > 0, 3, 2)))
    w32 = (1 << np.arange(32, dtype=np.int64))
    mk = lambda M: (M.astype(np.int64) * w32).sum(axis=1)   # noqa: E731
    n2, n1, n0 = supp & (v == -2), supp & (v == -1), supp & (v >= 0)
    sm, m2 = mk(supp), mk(n2)
    flat_cache = {}

    def flat(m):
        if m not in flat_cache:
            flat_cache[m] = is_flat_mask(int(m))
        return flat_cache[m]
    k2, k1, k0 = nvals(n2), nvals(n1), nvals(n0)
    t4 = n1 | n0
    kt = nvals(t4)
    out = np.zeros(len(R2), dtype=bool)
    for r in range(len(R2)):
        ok4 = k2[r] == 1 and kt[r] <= 1 and (not t4[r].any() or flat(sm[r]))
        ok3 = (k2[r] <= 2 and (m2[r] == 0 or flat(m2[r])) and k1[r] <= 1 and k0[r] <= 1
               and (not n0[r].any() or flat(sm[r])))
        out[r] = ok4 or ok3
    return out


def aff_hull(points):
    p0, basis, span = points[0], [], {0}
    for p in points[1:]:
        v = p ^ p0
        if v not in span:
            basis.append(v)
            span |= {s ^ v for s in span}
    return p0, basis


def filt_one(n2, supp):
    """N2 (set of chart points) must be a quadric level set of the flat A = aff(supp)."""
    p0, basis = aff_hull(sorted(supp))
    d = len(basis)
    coords = {}
    for t in range(1 << d):
        y = p0
        for k in range(d):
            if (t >> k) & 1:
                y ^= basis[k]
        coords[y] = t
    f = np.zeros((1, 32), dtype=np.uint8)
    for x in n2:
        f[0, coords[x]] = 1
    return bool(anf_deg_le2(f, d)[0])       # degree in affine coordinates of A (d <= 5)


def residuals(T, coeffs, opts):
    """All R = T - sum_j c_j o_j, o_j in opts[j] (arrays (n_j, 32)); returns (K,32), index."""
    R = T[None, None, None, :] - coeffs[0] * opts[0][:, None, None, :] \
        - coeffs[1] * opts[1][None, :, None, :] - coeffs[2] * opts[2][None, None, :, :]
    shp = R.shape[:3]
    return R.reshape(-1, 32), shp


def valuation_filter(R2):
    """R2 = scale * R with Gaussian-integer entries and scale = 2^2 * unit-free odd part, so
    v(R) = v(R2) - 2 when the odd part is a unit (caller guarantees).  Keep rows whose set
    N2 = {v(R) = -2} = {v(R2) = 0} is a quadric level set of aff(supp R)."""
    re = np.rint(R2.real).astype(np.int64)
    im = np.rint(R2.imag).astype(np.int64)
    assert np.allclose(re + 1j * im, R2)
    v = vpi_int(re, im)
    n2 = (v == 0)
    supp = v < 99
    full = supp.all(axis=1)
    keep = np.zeros(len(R2), dtype=bool)
    w32 = (1 << np.arange(32, dtype=np.int64))
    smask = (supp.astype(np.int64) * w32).sum(axis=1)
    order = np.argsort(smask, kind="stable")
    so = smask[order]
    for rows in np.split(order, np.nonzero(np.diff(so))[0] + 1):
        sm = int(smask[rows[0]])
        if sm == 0:
            continue
        pts = [z for z in range(32) if (int(sm) >> z) & 1]
        p0, basis = aff_hull(pts)
        d = len(basis)
        chart = []
        for t in range(1 << d):
            y = p0
            for k in range(d):
                if (t >> k) & 1:
                    y ^= basis[k]
            chart.append(y)
        f = np.zeros((len(rows), 32), dtype=np.uint8)
        f[:, :1 << d] = n2[rows][:, chart]
        keep[rows] = anf_deg_le2(f, d)
    return keep, int(full.sum())


def rank2_pairs(S, Rv):
    """Exact: all (b, c) with Rv in span(S[b], S[c]) (b < c), and all b with S[b] ~ Rv.
    Rv Gaussian-integer vector (complex128)."""
    p = int(np.nonzero(np.abs(Rv) > 0.5)[0][0])
    Tm = Rv[p] * S - S[:, p][:, None] * Rv[None, :]
    M, nz = canon(Tm)
    ones = [int(b) for b in np.nonzero(~nz)[0]]
    rng = np.random.default_rng(7)
    hv = rng.integers(-2**62, 2**62, size=M.shape[1], dtype=np.int64)
    h = M @ hv
    live = np.nonzero(nz)[0]
    order = live[np.argsort(h[live], kind="stable")]
    hs = h[order]
    pairs = []
    for grp in np.split(order, np.nonzero(np.diff(hs))[0] + 1):
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                b, c = int(grp[i]), int(grp[j])
                if np.array_equal(M[b], M[c]):
                    if solve([S[b], S[c]], Rv) is not None:
                        pairs.append((b, c))
    return ones, pairs


def group_y():
    """S_6 on the bits of y (fixes parity, x_7), as point maps y -> g(y)."""
    out = []
    for perm in itertools.permutations(range(6)):
        out.append([sum(((y >> i) & 1) << perm[i] for i in range(6)) for y in range(64)])
    return out


def vkey(v):
    return tuple(np.round(v, 6).tolist())


def orbit_reps(opts_y, src, cs):
    """Indices r (into the flattened triple array) of orbit representatives of lift triples
    under the subgroup of S_6 x conj that maps the source decomposition to itself termwise
    (checked).  opts_y[j]: list of 64-vectors."""
    n = [len(o) for o in opts_y]
    idx = [{vkey(v): i for i, v in enumerate(o)} for o in opts_y]
    best = np.arange(n[0] * n[1] * n[2], dtype=np.int64)
    I, J, K = np.unravel_index(best, tuple(n))
    used = 0
    for gm in group_y():
        for cj in (False, True):
            def act(v):
                w = np.zeros(64, dtype=np.complex128)
                w[gm] = v
                return np.conj(w) if cj else w
            if not all(np.allclose(act(s), s) for s in src):
                continue
            m = [np.array([idx[j][vkey(act(v))] for v in opts_y[j]]) for j in range(3)]
            used += 1
            key = (m[0][I] * n[1] + m[1][J]) * n[2] + m[2][K]
            np.minimum(best, key, out=best)
    reps = np.nonzero(best == np.arange(len(best)))[0]
    return reps, used


PR = 1000000009                                          # prime, = 1 mod 4


def _sqrtm1():
    for gg in range(2, 100):
        c = pow(gg, (PR - 1) // 4, PR)
        if c * c % PR == PR - 1:
            return c


IM = _sqrtm1()


def to_mod(Z):
    re = np.rint(Z.real).astype(np.int64) % PR
    im = np.rint(Z.imag).astype(np.int64) % PR
    return (re + IM * im) % PR


def inv_mod(a):
    res = np.ones_like(a)
    base = a.copy()
    e = PR - 2
    while e:
        if e & 1:
            res = res * base % PR
        base = base * base % PR
        e >>= 1
    return res


def rank2_pairs_mod(S, Smod, Rv):
    """As rank2_pairs, but classes are compared modulo the prime PR (necessary for a true
    pair, since all ratios have small Gaussian-integer denominators), then every candidate is
    re-solved exactly over Q(i).  Rv: Gaussian-integer vector."""
    Rm = to_mod(Rv)
    p = int(np.nonzero(Rm)[0][0])
    T = (Rm[p] * Smod - Smod[:, p][:, None] * Rm[None, :]) % PR
    nzm = T != 0
    has = nzm.any(axis=1)
    f = T[np.arange(len(T)), np.argmax(nzm, axis=1)]
    f[~has] = 1
    Tn = T * inv_mod(f)[:, None] % PR
    ones = [int(b) for b in np.nonzero(~has)[0] if solve([S[b]], Rv) is not None]
    hv = np.random.default_rng(7).integers(1, 2**62, size=32, dtype=np.int64).astype(np.uint64)
    h = (Tn.astype(np.uint64) * hv[None, :]).sum(axis=1)
    live = np.nonzero(has)[0]
    order = live[np.argsort(h[live], kind="stable")]
    hs = h[order]
    pairs = []
    dup = np.nonzero(hs[1:] == hs[:-1])[0]          # only groups of size >= 2 are visited
    starts = sorted(set(int(k) for k in dup if k == 0 or hs[k - 1] != hs[k]))
    for st in starts:
        en = st + 1
        while en < len(hs) and hs[en] == hs[st]:
            en += 1
        grp = order[st:en]
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                b, c = int(grp[i]), int(grp[j])
                if np.array_equal(Tn[b], Tn[c]) and solve([S[b], S[c]], Rv) is not None:
                    pairs.append((b, c))
    return ones, pairs


P2 = 469762049                                           # prime 7*2^26+1, = 1 mod 4
IM2 = next(c for c in (pow(g_, (P2 - 1) // 4, P2) for g_ in range(2, 100))
           if c * c % P2 == P2 - 1)


def to_mod2(Z):
    re = np.rint(Z.real).astype(np.int64) % P2
    im = np.rint(Z.imag).astype(np.int64) % P2
    return (re + IM2 * im) % P2


def rank2_pairs_fast(S, Smod2, Rv, seed=11):
    """Necessary-condition hashing with three random functionals phi_k vanishing on Rv (mod
    P2): a pair with Rv in span(s, s') has proportional (phi_1, phi_2, phi_3)-images.  States
    with zero image are handed to the 32-dimensional test.  Every candidate is re-solved
    exactly over Q(i).  Returns (ones, pairs) like rank2_pairs."""
    Rm = to_mod2(Rv)
    p = int(np.nonzero(Rm)[0][0])
    rng = np.random.default_rng(seed)
    Phi = rng.integers(0, P2, size=(32, 3), dtype=np.int64)
    # make phi_k(Rv) = 0 by adjusting coordinate p
    corr = (Rm @ Phi) % P2                                # entries < 2^63 (32 * P2^2)
    invp = pow(int(Rm[p]), P2 - 2, P2)
    Phi[p, :] = (Phi[p, :] - corr * invp) % P2
    assert np.all((Rm @ Phi) % P2 == 0)
    Fv = (Smod2 @ Phi) % P2                               # (N, 3)
    zero = ~Fv.any(axis=1)
    fi = np.argmax(Fv != 0, axis=1)
    f = Fv[np.arange(len(Fv)), fi]
    f[zero] = 1
    inv = np.ones_like(f)
    base, e = f.copy(), P2 - 2
    while e:
        if e & 1:
            inv = inv * base % P2
        base = base * base % P2
        e >>= 1
    Fn = Fv * inv[:, None] % P2
    key = (fi.astype(np.uint64) << np.uint64(60)) ^ (Fn[:, 0].astype(np.uint64) << np.uint64(30)) \
        ^ Fn[:, 1].astype(np.uint64) ^ (Fn[:, 2].astype(np.uint64) * np.uint64(0x9E3779B97F4A7C15))
    live = np.nonzero(~zero)[0]
    order = live[np.argsort(key[live], kind="stable")]
    pairs = []
    for grp in L.dup_groups(order, key[order]):
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                b, c = int(grp[i]), int(grp[j])
                if np.array_equal(Fn[b], Fn[c]) and solve([S[b], S[c]], Rv) is not None:
                    pairs.append((b, c))
    zs = np.nonzero(zero)[0]
    ones = []
    if len(zs):
        o2, p2 = rank2_pairs_mod(S[zs], to_mod(S[zs]), Rv)
        ones = [int(zs[b]) for b in o2]
        pairs += [(int(zs[b]), int(zs[c])) for b, c in p2]
        # a zero-image state paired with a nonzero-image one is impossible: s' = lam s + mu R
        # with phi(s) = 0 forces phi(s') = 0
    return ones, pairs


def sources():
    """Yields (label, source states on y (list of 64-vectors), coeffs, target side parity)."""
    if MODE in ("e0", "ctrl"):
        u6 = np.array([1.0 if pc(y) % 2 == 0 else 0 for y in range(64)], dtype=np.complex128)
        s2 = [(pc(y) * (pc(y) - 1) // 2) % 2 for y in range(64)]
        v6 = np.array([(-1.0) ** s2[y] if pc(y) % 2 == 0 else 0 for y in range(64)],
                      dtype=np.complex128)
        d = np.zeros(64, dtype=np.complex128)
        d[63] = 1
        yield "D62", [u6, v6, d], [0.5, -0.5, -1.0], 1, 2
    else:
        data = json.load(open("logs/r30_07_w6.json"))
        val = np.array([0, 1, 1j, -1, -1j])
        sel = os.environ.get("R07_DECS")
        for k, dec in enumerate(data["decompositions"]):
            if sel and k not in [int(a) for a in sel.split(",")]:
                continue
            sts = [val[np.array(code)].astype(np.complex128) for code in dec["states"]]
            from fractions import Fraction as Fr
            from math import lcm
            cs, den = [], 1
            for c in dec["coeffs"]:
                a, b = c.split("+")
                fa, fb = Fr(a), Fr(b[:-1])
                den = lcm(den, fa.denominator, fb.denominator)
                cs.append(float(fa) + 1j * float(fb))
            if dec["depth"] == 0:
                print(f"W6dec{k}: depth 0, excluded by valuations (route file Sec. 5)",
                      flush=True)
                continue
            yield f"W6dec{k}", sts, cs, 0, den


def main():
    t0 = time.time()
    S = None
    for lab, src, cs, side, scale in sources():
        pts = L.side_points(64, side)
        T = G7[pts]
        opts_y = [lift_options(s, side) for s in src]
        O = [np.array([v[pts] for v in o]) for o in opts_y]
        if MODE == "ctrl":                     # plant a same-flat depth-3 pair at lifts (5,70,3)
            z0 = np.array([z & 1 for z in range(32)])
            c4 = 1 / (2 * (1 + 1j))
            planted = c4 * (np.ones(32) + 1j ** z0)
            T = cs[0] * O[0][5] + cs[1] * O[1][70] + cs[2] * O[2][3] + planted
        R, shp = residuals(T, cs, O)
        if MODE == "ctrl":
            r0 = np.ravel_multi_index((5, 70, 3), shp)
            keep, _ = valuation_filter(2 * R[[r0]])
            print("control: planted residual passes the valuation filter:", bool(keep[0]),
                  "support:", bool(support_filter(2 * R[[r0]], 2)[0]), "quartic:",
                  bool(quartic_filter(2 * R[[r0]])[0]), "structure:",
                  bool(structure_filter(2 * R[[r0]], 2)[0]), flush=True)
            # a D = 4 planted pair: R = c (1 + (-1)^{z0 z1}), c = 1/4
            q2 = np.array([(z & 1) * ((z >> 1) & 1) for z in range(32)])
            P4 = 0.25 * (np.ones(32) + (-1.0) ** q2)
            print("control: D=4 plant passes support/quartic/structure:",
                  bool(support_filter(2 * P4[None, :], 2)[0]), bool(quartic_filter(2 * P4[None, :])[0]),
                  bool(structure_filter(2 * P4[None, :] + 0j, 2)[0]), flush=True)
            S0 = stab_states(5)
            ones, pairs = rank2_pairs(S0, 2 * R[r0])
            print("control: exact rank-2 test finds", len(ones), "rank-1 and", len(pairs),
                  "pairs", pairs[:5], flush=True)
            tt = time.time()
            o2, p2 = rank2_pairs_mod(S0, to_mod(S0), 2 * R[r0])
            print("control: modular test finds", len(o2), "rank-1 and", len(p2), "pairs; same:",
                  sorted(p2) == sorted(pairs), f"({time.time() - tt:.1f}s)", flush=True)
            S02 = to_mod2(S0)
            tt = time.time()
            o3, p3 = rank2_pairs_fast(S0, S02, 2 * R[r0])
            print("control: fast test finds", len(o3), "rank-1 and", len(p3), "pairs; same:",
                  sorted(p3) == sorted(pairs), f"({time.time() - tt:.1f}s)", flush=True)
            # rank-1 and rank-2 planted: a single state, and halves of a state
            for Rv in (2 * S0[123456], S0[2000000] + (1 + 1j) * S0[77]):
                a, b = rank2_pairs_mod(S0, to_mod(S0), Rv)
                c, d = rank2_pairs_fast(S0, S02, Rv)
                print(f"  planted: modular {len(a)},{len(b)} fast {len(c)},{len(d)} same "
                      f"{sorted(a) == sorted(c) and sorted(b) == sorted(d)}", flush=True)
            return
        surv, used = orbit_reps(opts_y, src, cs)
        nrep = len(surv)
        sv = 0
        while scale % (2 ** (sv // 2 + 1)) == 0:
            sv += 2                                   # v_pi(scale) = 2 v_2(scale)
        if not os.environ.get("R07_NOFILTER"):
            surv = surv[support_filter(scale * R[surv], sv)]
            n1 = len(surv)
            surv = surv[quartic_filter(scale * R[surv])]
            n2_ = len(surv)
            surv = surv[structure_filter(scale * R[surv], sv)]
            print(f"{lab}: support filter {n1}, quartic filter {n2_}, structure filter "
                  f"{len(surv)}", flush=True)
        print(f"{lab}: options {[len(o) for o in O]} residuals {len(R)}; symmetry elements "
              f"used {used}, orbit representatives {nrep}, pass support filter {len(surv)} "
              f"({time.time() - t0:.0f}s)", flush=True)
        if os.environ.get("R07_COUNTONLY"):
            continue
        mine = surv[PART::NPART]
        if len(mine) and S is None:
            S = L_states(side)
            Smod2 = to_mod2(S)
            w32 = (1 << np.arange(32, dtype=np.int64))
            SUPP = ((np.abs(S) > 0.5).astype(np.int64) * w32).sum(axis=1)
        for ir, r in enumerate(mine):
            if ir % 50 == 0:
                print(f"  {lab} test {ir}/{len(mine)} ({time.time() - t0:.0f}s)", flush=True)
            # Cor. 4.2: the two inside terms lie on ONE flat A containing supp(R)
            sR = int(((np.abs(R[r]) > 1e-9).astype(np.int64) * w32).sum())
            if sR == 0:
                print(f"HIT {lab} zero residual at {r}", flush=True)
                continue
            if os.environ.get("R07_GENERAL"):
                sR = 0                                     # general rank-2 test, no restriction
            sel = np.nonzero((SUPP & sR) == sR)[0]
            Rv = scale * R[r]
            assert np.allclose(Rv, np.round(Rv.real) + 1j * np.round(Rv.imag))
            Rv = np.round(Rv.real) + 1j * np.round(Rv.imag)
            ones, pairs = rank2_pairs_fast(S[sel], Smod2[sel], Rv)
            ones = [int(sel[b]) for b in ones]
            pairs = [(int(sel[b]), int(sel[c])) for b, c in pairs]
            ijk = np.unravel_index(r, shp)
            if ones or pairs:
                print(f"HIT {lab} lifts {tuple(int(a) for a in ijk)} ones {ones} pairs {pairs}",
                      flush=True)
        print(f"{lab}: part {PART}/{NPART} tested {len(mine)} ({time.time() - t0:.0f}s)",
              flush=True)
    print(f"DONE {MODE} part {PART}/{NPART} ({time.time() - t0:.0f}s)", flush=True)


def L_states(side):
    return stab_states(5)                                  # chart coordinates of the side


if __name__ == "__main__":
    main()

