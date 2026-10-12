#!/usr/bin/env python3
"""Round 29 route 33: referee check of S1140 (route 27).  Rebuilds the tiles G16, G36 from the
tile records of S0312 (read locally from attacks/dicke-program/proofs/; nothing is printed from
them except counts), checks the identity exactly, and computes Sigma, exponents and e_min by
r29_33_core.report (own enumerator + brute-force e_min).  Products by own tensor code.
Usage: r29_33_tiles.py g16 g36 p44 p45
"""
import json
import os
import sys
from fractions import Fraction as Fr

import numpy as np

from r29_33_core import mismatches, report, val_q

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FILES = {"g16": "attacks/dicke-program/proofs/tile_hit_ctrl_G16=K6+pend.json",
         "g36": "attacks/dicke-program/proofs/tile_hit_ctrl_T36=K7^3+f.json"}


def term_state(n, t):
    s = np.full(1 << n, -1, dtype=np.int64)
    k = t["k"]
    x0 = sum(b << i for i, b in enumerate(t["x0"]))
    W = [sum(b << i for i, b in enumerate(w)) for w in t["W"]]
    for y in range(1 << k):
        yb = [(y >> r) & 1 for r in range(k)]
        x = x0
        for r in range(k):
            if yb[r]:
                x ^= W[r]
        ph = sum(t["l"][r] * yb[r] for r in range(k))
        ph += 2 * sum(t["Q"][r][q] * yb[r] * yb[q] for r in range(k) for q in range(r, k))
        assert s[x] == -1
        s[x] = ph % 4
    return s


def tile(name):
    rec = json.load(open(os.path.join(ROOT, FILES[name])))
    n = rec["n"]
    E = {sum(1 << i for i in e) for e in rec["edges"]}
    st = [term_state(n, t) for t in rec["terms"]]
    co = [(Fr(a), Fr(b)) for a, b in rec["coeffs"]]
    return n, st, co, (lambda x: 1 if x in E else 0), len(E)


def product(T1, T2):
    n1, s1, c1, t1, e1 = T1
    n2, s2, c2, t2, e2 = T2
    st, co = [], []
    for a, ca in zip(s1, c1):
        for b, cb in zip(s2, c2):
            s = np.full(1 << (n1 + n2), -1, dtype=np.int64)
            for x2 in np.nonzero(b >= 0)[0]:
                for x1 in np.nonzero(a >= 0)[0]:
                    s[int(x1) | (int(x2) << n1)] = (a[x1] + b[x2]) % 4
            st.append(s)
            co.append((ca[0] * cb[0] - ca[1] * cb[1], ca[0] * cb[1] + ca[1] * cb[0]))
    m1 = (1 << n1) - 1
    return n1 + n2, st, co, (lambda x: t1(x & m1) * t2(x >> n1)), e1 * e2


def run(label, T):
    n, st, co, tg, ne = T
    bad = mismatches(st, co, tg)
    pres = max(0, -min(val_q(c) for c in co))
    print("%s: n=%d pieces=%d target_points=%d mismatches=%d presented_depth=%d" %
          (label, n, len(st), ne, bad, pres), flush=True)
    r = report(st, tg)
    print("   K=%d |Sigma|=%d exps=%s exps_B=%s e_min(brute, %d bases)=%s" %
          (r["K"], r["nsigma"], r["exps"], r["exps_B"], r["nbases"], r["emin"]), flush=True)


if __name__ == "__main__":
    for w in sys.argv[1:]:
        if w in ("g16", "g36"):
            run(w, tile(w))
        elif w == "p44":
            run("G16 x G16", product(tile("g16"), tile("g16")))
        elif w == "p45":
            run("G16 x G36", product(tile("g16"), tile("g36")))
