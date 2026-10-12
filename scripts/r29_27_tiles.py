#!/usr/bin/env python3
"""Round 29 route 27, Section 1: lattice depth of the record tiles of S0312.

tile16: 1_{E(K6 + pendant)} on 7 qubits = 1/2 1_E - 1/2 (-1)^{C(|x|,2)} 1_E + (|e5+e6> - |1^6 0>),
        E = even weight on coordinates 0..5 (x6 = 0).
tile36: 1_{E(K^(3)_7)} + |f> on 8 qubits = 1/2 1_A - 1/2 (-1)^{C(|x|,2)} 1_A + (|f> - |1^7 0>),
        A = odd weight on coordinates 0..6 (x7 = 0), f = e0 + e1 + e7.
Products (layer 4: tile16 x tile16, layer 5: tile16 x tile36) by r26_04_amax.tensor.
Usage: r29_27_tiles.py [tile16] [tile36] [p44] [p45]
"""
import sys
from fractions import Fraction as Fr

from r26_04_amax import make_state, tensor, e2
from r29_27_lib import pc, point_state, check, lattice_report, presented_depth

H = Fr(1, 2)


def tile16():
    n = 7
    E = lambda x: x < 64 and pc(x) % 2 == 0
    st = [make_state(n, E, lambda x: 0), make_state(n, E, lambda x: 2 * e2(x)),
          point_state(n, [(96, 0), (63, 2)])]
    co = [(H, Fr(0)), (-H, Fr(0)), (Fr(1), Fr(0))]
    tgt = lambda x: 1 if ((x < 64 and pc(x) == 2) or x == 96) else 0
    return n, st, co, tgt


def tile36():
    n = 8
    A = lambda x: x < 128 and pc(x) % 2 == 1
    st = [make_state(n, A, lambda x: 0), make_state(n, A, lambda x: 2 * e2(x)),
          point_state(n, [(131, 0), (127, 2)])]
    co = [(H, Fr(0)), (-H, Fr(0)), (Fr(1), Fr(0))]
    tgt = lambda x: 1 if ((x < 128 and pc(x) == 3) or x == 131) else 0
    return n, st, co, tgt


def product(T1, T2):
    n1, s1, c1, t1 = T1
    n2, s2, c2, t2 = T2
    st, co = [], []
    for a, ca in zip(s1, c1):
        for b, cb in zip(s2, c2):
            st.append(tensor(a, b, n2))
            co.append((ca[0] * cb[0] - ca[1] * cb[1], ca[0] * cb[1] + ca[1] * cb[0]))
    mask = (1 << n2) - 1
    return n1 + n2, st, co, (lambda x: t1(x >> n2) * t2(x & mask))


def run(name, T):
    n, st, co, tgt = T
    bad = check(st, co, tgt)
    edges = sum(tgt(x) for x in range(1 << n))
    print("%s: n=%d pieces=%d edges=%d identity_mismatches=%d presented_depth=%d" %
          (name, n, len(st), edges, bad, presented_depth(co)), flush=True)
    assert bad == 0
    r = lattice_report(st, tgt)
    print("   K=%d |Sigma|=%d exps=%s a_max=%s exps_B=%s e_min(V,t)=%s" %
          (r["K"], r["nsigma"], r["exps"], r["amax"], r["exps_B"], r["emin"]), flush=True)


if __name__ == "__main__":
    which = sys.argv[1:] or ["tile16", "tile36"]
    for w in which:
        if w == "tile16":
            run(w, tile16())
        elif w == "tile36":
            run(w, tile36())
        elif w == "p44":
            run("tile16 x tile16 (layer 4)", product(tile16(), tile16()))
        elif w == "p45":
            run("tile16 x tile36 (layer 5)", product(tile16(), tile36()))
