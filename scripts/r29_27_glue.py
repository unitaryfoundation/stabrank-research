#!/usr/bin/env python3
"""Round 29 route 27, Section 3: deep decompositions of 1_{Lambda_2} by gluing a deep gadget into a
flat R that meets the layer in exactly the gadget's target, all other pieces avoiding R.

Gadgets (on F_2^a, pushed forward by an affine injection phi: F_2^a -> R):
  V4   : span(1, (-1)^q1, (-1)^q2, (-1)^(q1+q2)) on 4 qubits (S0940), target a cell of (q1, q2);
  chainL: the two-strand chain of S0662 (example: m = L+3, q0 = x0x1 + x2, levels in binary on
          r = ceil(log2(L+1)) extra coordinates), target the level-L set Z_L (two lines).
Convention of r26_04_amax: state = int array, -1 off support, k = exponent of i.
"""
from fractions import Fraction as Fr

import numpy as np

from r29_27_lib import pc


def bits(x, k):
    return [(x >> i) & 1 for i in range(k)]


# ------------------------------------------------------------------ affine embedding
def span_rank(vs):
    lead = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in lead:
                v ^= lead[h]
            else:
                lead[h] = v
                break
    return len(lead)


def embedding(a, src, dst, dirR, x0R=None):
    """affine injection phi: F_2^a -> F_2^n with phi(src[i]) = dst[i]; src, dst affinely
    independent lists of equal length; the other basis images are taken from dirR (a list of
    vectors spanning the direction space of R).  Returns phi as a dict (all 2^a points)."""
    basis_s = [s ^ src[0] for s in src[1:]]
    basis_d = [d ^ dst[0] for d in dst[1:]]
    assert span_rank(basis_s) == len(basis_s) and span_rank(basis_d) == len(basis_d)
    for i in range(a):
        e = 1 << i
        if span_rank(basis_s + [e]) > len(basis_s):
            basis_s.append(e)
            for w in dirR:
                if span_rank(basis_d + [w]) > len(basis_d):
                    basis_d.append(w)
                    break
            else:
                raise ValueError("R too small")
    assert len(basis_s) == a == len(basis_d)
    # solve: y - src0 = sum_j lam_j basis_s[j]  ->  phi(y) = dst0 + sum_j lam_j basis_d[j]
    phi = {}
    for lam in range(1 << a):
        s, d = src[0], dst[0]
        for j in range(a):
            if (lam >> j) & 1:
                s ^= basis_s[j]
                d ^= basis_d[j]
        phi[s] = d
    assert len(phi) == 1 << a and len(set(phi.values())) == 1 << a
    return phi


def push(state_a, phi, n):
    s = np.full(1 << n, -1, dtype=np.int64)
    for y, v in enumerate(state_a):
        if v >= 0:
            s[phi[y]] = v
    return s


# ------------------------------------------------------------------ V4 gadget (S0940)
def v4():
    def q1(x):
        b = bits(x, 4)
        return (b[0] * b[1] + b[0] * b[2] + b[1] * b[2]) % 2

    def q2(x):
        b = bits(x, 4)
        return (b[0] + b[0] * b[1] + b[1] * b[3]) % 2
    cells = {}
    for x in range(16):
        cells.setdefault((q1(x), q2(x)), []).append(x)
    return q1, q2, cells


def v4_gadget(cell):
    """pieces (-1)^{s1 q1 + s2 q2} on F_2^4 with coefficients giving 1_{cell}."""
    q1, q2, _ = v4()
    states, coeffs = [], []
    for s1 in (0, 1):
        for s2 in (0, 1):
            states.append(np.array([2 * ((s1 * q1(x) + s2 * q2(x)) % 2) for x in range(16)],
                                   dtype=np.int64))
            sgn = (-1) ** ((s1 * cell[0] + s2 * cell[1]) % 2)
            coeffs.append((Fr(sgn, 4), Fr(0)))
    return 4, states, coeffs


# ------------------------------------------------------------------ two-strand chain (S0662)
def chain_gadget(L):
    """S0662 example with all signs +1; returns (a, states, coeffs, Z_L points) with
    sum coeffs*states = 1_{Z_L x L} (checked by the caller)."""
    m = L + 3
    r = max(1, (L).bit_length())
    a = m + r
    P = lambda x, k: x | (k << m)
    full = np.full(1 << a, -1, dtype=np.int64)

    def st(points_vals):
        s = full.copy()
        for p, v in points_vals:
            s[p] = v % 4
        return s
    b = lambda x, i: (x >> i) & 1
    F0 = [[x for x in range(1 << m) if b(x, 0) == 0 and b(x, 2) == 0],
          [x for x in range(1 << m) if b(x, 0) == 1 and b(x, 2) == b(x, 1)]]
    q0 = lambda x: (b(x, 0) * b(x, 1) + b(x, 2)) % 2
    c = lambda k: Fr((-1) ** k) * Fr(2) ** (k - L - 1)
    states = [st([(P(x, 0), 0) for x in range(1 << m)]),
              st([(P(x, 0), 2 * q0(x)) for x in range(1 << m)])]
    coeffs = [c(0), c(0)]
    T = F0
    for k in range(1, L + 1):
        for a_ in (0, 1):  # B^{k-1}_a: level k-1 part (+1) and level k part (+1)
            states.append(st([(P(x, k - 1), 0) for x in T[a_]] + [(P(x, k), 0) for x in T[a_]]))
            coeffs.append(c(k))
        for a_ in (0, 1):  # u'^k_a = (-1)^{x_{k+2}} on T^k_a x k
            states.append(st([(P(x, k), 2 * b(x, k + 2)) for x in T[a_]]))
            coeffs.append(c(k))
        T = [[x for x in T[a_] if b(x, k + 2) == 0] for a_ in (0, 1)]
    Z = [P(x, L) for x in T[0] + T[1]]
    sgn = (-1) ** L  # the telescoped sum is (-1)^L 1_{Z_L x L} (sign of S0562)
    return a, states, [(sgn * cc, Fr(0)) for cc in coeffs], Z


# ------------------------------------------------------------------ shallow layer pieces
def parity_layer(n, coords, base=0):
    """pieces for 1_{Lambda_2 on coords} + base (base: fixed bits outside coords), |coords| = 5, 6:
    1/2 1_E - 1/2 (-1)^{C(|x|,2)} 1_E (- |1^6> if 6 coords).  E = even weight on coords."""
    cs = list(coords)
    pts = []
    for y in range(1 << len(cs)):
        if pc(y) % 2 == 0:
            x = base
            for i, cc in enumerate(cs):
                if (y >> i) & 1:
                    x |= 1 << cc
            pts.append((x, pc(y)))
    s1 = np.full(1 << n, -1, dtype=np.int64)
    s2 = s1.copy()
    for x, w in pts:
        s1[x] = 0
        s2[x] = 2 * ((w * (w - 1) // 2) % 2)
    states, coeffs = [s1, s2], [(Fr(1, 2), Fr(0)), (Fr(-1, 2), Fr(0))]
    if len(cs) == 6:
        s3 = np.full(1 << n, -1, dtype=np.int64)
        s3[base | sum(1 << cc for cc in cs)] = 0
        states.append(s3)
        coeffs.append((Fr(-1), Fr(0)))
    return states, coeffs


def glued(n, gadget, star, avoid):
    """n qubits; deep gadget in R = {x_{n-1} = 1, sum_{i in star} x_i = 1} with target the points
    e_{n-1} + e_i (i in star); shallow part: 1_{Lambda_2(n-1)} x |0> (pieces from `avoid`, a function
    returning (states, coeffs) on n qubits supported in x_{n-1} = 0) plus the remaining points
    e_{n-1} + e_i (i not in star) in pairs (supported in {x_{n-1} = 1, sum_star = 0})."""
    top = 1 << (n - 1)
    tgt_pts = [top | (1 << i) for i in star]
    dirR = [(1 << i) ^ (1 << star[0]) for i in range(n - 1) if i != star[0]] + \
           [1 << i for i in range(n - 1) if i not in star]
    dirR = [w for w in dirR if pc(w & sum(1 << i for i in star)) % 2 == 0]
    if gadget == "v4":
        _, _, cells = v4()
        cell = [c for c, pts in sorted(cells.items()) if len(pts) == len(star) and
                span_rank([p ^ pts[0] for p in pts[1:]]) == len(pts) - 1][0]
        a, gst, gco = v4_gadget(cell)
        src = cells[cell]
    else:
        a, gst, gco, src = chain_gadget(int(gadget[5:]))
    phi = embedding(a, src, tgt_pts, dirR)
    states = [push(s, phi, n) for s in gst]
    coeffs = list(gco)
    s0, c0 = avoid(n)
    rest = [top | (1 << i) for i in range(n - 1) if i not in star]
    s1, c1 = points_pairs(n, rest)
    return states + s0 + s1, coeffs + c0 + c1


def shallow_lower(n):
    """1_{Lambda_2} on coordinates 0..n-2 (x_{n-1} = 0), for n - 1 = 5, 6, 7, 8."""
    m = n - 1
    if m in (5, 6):
        return parity_layer(n, range(m))
    st, co = shallow_rec(n, m)
    return st, co


def shallow_rec(n, m):
    """1_{Lambda_2(m)} on coords 0..m-1: D^6_2 on coords 0..5 plus W-pairs on each extra coord."""
    st, co = parity_layer(n, range(6))
    for j in range(6, m):
        s, c = points_pairs(n, [(1 << j) | (1 << i) for i in range(j)])
        st, co = st + s, co + c
    return st, co


def points_pairs(n, pts):
    """1_{pts} by two-point states (and one point mass if |pts| odd)."""
    states = []
    for i in range(0, len(pts), 2):
        s = np.full(1 << n, -1, dtype=np.int64)
        for p in pts[i:i + 2]:
            s[p] = 0
        states.append(s)
    return states, [(Fr(1), Fr(0))] * len(states)


CONFIGS = {  # name: (n, gadget, star)
    "v4n6": (6, "v4", [0, 1, 2, 3, 4]),
    "v4n7": (7, "v4", [0, 1, 2, 3, 4]),
    "v4n8": (8, "v4", [0, 1, 2, 3, 4]),
    "v4n7s3": (7, "v4", [0, 1, 2]),
    "chain1n7": (7, "chain1", [0, 1, 2, 3]),
    "chain2n9": (9, "chain2", [0, 1, 2, 3]),
    "chain3n10": (10, "chain3", [0, 1, 2, 3]),
}

if __name__ == "__main__":
    import sys
    from r29_27_lib import check, lattice_report, presented_depth
    args = sys.argv[1:]
    full = "amax" in args
    for name in [x for x in args if x != "amax"]:
        if name == "gadgets":
            _, _, cells = v4()
            for c, pts in sorted(cells.items()):
                a, st, co = v4_gadget(c)
                tg = (lambda x, P=set(pts): 1 if x in P else 0)
                assert check(st, co, tg) == 0
                r = lattice_report(st, tg)
                print("V4 cell %s size %d affine-rank %d: |Sigma|=%d exps=%s e_min=%s" % (
                    c, len(pts), span_rank([p ^ pts[0] for p in pts[1:]]), r["nsigma"],
                    r["exps"], r["emin"]), flush=True)
            for L in (1, 2, 3):
                a, st, co, Z = chain_gadget(L)
                tg = (lambda x, P=set(Z): 1 if x in P else 0)
                bad = check(st, co, tg)
                msg = "chain L=%d a=%d M=%d identity_mismatches=%d presented=%d Z-affine-rank=%d" % (
                    L, a, len(st), bad, presented_depth(co), span_rank([p ^ Z[0] for p in Z[1:]]))
                if L <= 2 and full:
                    r = lattice_report(st, tg)
                    msg += " |Sigma|=%d exps=%s e_min=%s" % (r["nsigma"], r["exps"], r["emin"])
                print(msg, flush=True)
            continue
        n, gad, star = CONFIGS[name]
        st, co = glued(n, gad, star, shallow_lower)
        tg = lambda x: 1 if pc(x) == 2 else 0
        bad = check(st, co, tg)
        print("%s: n=%d M=%d identity_mismatches=%d presented_depth=%d" % (
            name, n, len(st), bad, presented_depth(co)), flush=True)
        assert bad == 0
        if full:
            r = lattice_report(st, tg)
            print("   K=%d |Sigma|=%d exps=%s a_max=%s e_min(V,t)=%s" % (
                r["K"], r["nsigma"], r["exps"], r["amax"], r["emin"]), flush=True)
