#!/usr/bin/env python3
"""Round 29 route 33: own construction of the S1142 glued instances (independent of route 27's
r29_27_glue.py).  chain1: the S0662 example at L = 1 (m = 4 base bits 0..3, level bit 4, all
signs +1, coefficients c_k = (-1)^k 2^(k-L-1), total (-1)^L 1_{Z_1 x 1}); v4: V4 of S0940 with its
5-point cell.  glue(n, kind): gadget pushed into R = {x_{n-1} = 1, sum_{i in star} x_i = 1},
1_{Lambda_2} on {x_{n-1} = 0} by the parity pair (+ |1^6>), leftover points in pairs."""
from fractions import Fraction as Fr

import numpy as np

from r29_33_build import pc, pt_state, char_family, residual_pairs, poly, layer2


def chain_gadget():
    b = lambda x, i: (x >> i) & 1
    lev = lambda x, k: x | (k << 4)
    F = [[x for x in range(16) if b(x, 0) == 0 and b(x, 2) == 0],
         [x for x in range(16) if b(x, 0) == 1 and b(x, 2) == b(x, 1)]]
    q0 = lambda x: (b(x, 0) * b(x, 1) + b(x, 2)) % 2
    st = [pt_state(5, [(lev(x, 0), 0) for x in range(16)]),
          pt_state(5, [(lev(x, 0), 2 * q0(x)) for x in range(16)])]
    co = [Fr(1, 4), Fr(1, 4)]
    for a in (0, 1):     # B^0_a = 1_{F_a x 0} + 1_{F_a x 1}
        st.append(pt_state(5, [(lev(x, 0), 0) for x in F[a]] + [(lev(x, 1), 0) for x in F[a]]))
        co.append(Fr(-1, 2))
    for a in (0, 1):     # u'^1_a = (-1)^{x_3} 1_{F_a x 1}
        st.append(pt_state(5, [(lev(x, 1), 2 * b(x, 3)) for x in F[a]]))
        co.append(Fr(-1, 2))
    Z = [lev(x, 1) for a in (0, 1) for x in F[a] if b(x, 3) == 0]
    # sum = (-1)^1 1_{Z x 1}: negate the coefficients to get +1_{Z x 1}
    return 5, st, [(-c, Fr(0)) for c in co], Z


def v4_gadget():
    qs = [poly([(0, 1), (0, 2), (1, 2)], 0), poly([(0,), (0, 1), (1, 3)], 0)]
    cells = {}
    for x in range(16):
        cells.setdefault((qs[0](x), qs[1](x)), []).append(x)
    cell = [c for c, P in sorted(cells.items()) if len(P) == 5 and rank([p ^ P[0] for p in P]) == 4]
    st, co = char_family(4, list(range(16)), qs, [cell[0]])
    return 4, st, co, cells[cell[0]]


def rank(vs):
    lead = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h not in lead:
                lead[h] = v
                break
            v ^= lead[h]
    return len(lead)


def embed(a, src, dst, extra):
    """affine injection F_2^a -> F_2^n with src[i] -> dst[i]; free directions -> extra."""
    bs, bd = [s ^ src[0] for s in src[1:]], [d ^ dst[0] for d in dst[1:]]
    assert rank(bs) == len(bs) == rank(bd)
    for i in range(a):
        if rank(bs + [1 << i]) > len(bs):
            w = next(w for w in extra if rank(bd + [w]) > len(bd))
            bs.append(1 << i)
            bd.append(w)
    phi = {}
    for lam in range(1 << a):
        s, d = src[0], dst[0]
        for j in range(a):
            if (lam >> j) & 1:
                s, d = s ^ bs[j], d ^ bd[j]
        phi[s] = d
    assert len(phi) == len(set(phi.values())) == 1 << a
    return phi


def glue(n, kind):
    a, gst, gco, src = chain_gadget() if kind == "chain1" else v4_gadget()
    star = list(range(len(src)))
    top = 1 << (n - 1)
    dst = [top | (1 << i) for i in star]
    extra = [1 << i for i in range(n - 1) if i not in star] + [(1 << i) ^ 1 for i in star[1:]]
    phi = embed(a, src, dst, extra)
    R = [x for x in range(1 << n) if (x >> (n - 1)) & 1 and pc(x & sum(1 << i for i in star)) % 2]
    assert set(phi.values()) <= set(R) and {x for x in R if pc(x) == 2} == set(dst)
    st = []
    for s in gst:
        t = np.full(1 << n, -1, dtype=np.int64)
        for y in range(1 << a):
            t[phi[y]] = s[y]
        st.append(t)
    co = list(gco)
    E = [x for x in range(1 << (n - 1)) if pc(x) % 2 == 0]       # x_{n-1} = 0
    st += [pt_state(n, [(x, 0) for x in E]), pt_state(n, [(x, 2 * ((pc(x) * (pc(x) - 1) // 2) % 2))
                                                          for x in E])]
    co += [(Fr(1, 2), Fr(0)), (Fr(-1, 2), Fr(0))]
    if n - 1 == 6:
        st.append(pt_state(n, [((1 << 6) - 1, 0)]))
        co.append((Fr(-1), Fr(0)))
    st, co, res = residual_pairs(n, st, co, layer2)
    assert all(x >> (n - 1) and x not in R for x, _ in res)
    return n, st, co, layer2
