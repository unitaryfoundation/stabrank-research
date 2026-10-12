#!/usr/bin/env python3
"""Round 29 route 27: rebuild a character-family decomposition found by r29_27_cf.py and verify it
EXACTLY (Gaussian rationals at every point), then compute Sigma(V), a_max, e_min(V, t).

Input: a log file and a line index (the k-th line starting with 'BEST '), or '-' plus a JSON string.
mode layer: target 1_{Lambda_2} on m qubits.  mode tile: target 1_{E(G)} (+ one pendant edge
on the spare coordinate m-1 when the number of extras is odd); G = weight-2 points in C-cells.
Pieces: (-1)^{sigma . Phi} 1_A for sigma in supp ghat (coefficient ghat(sigma)), then the
nonzero residual points paired into two-point states (coefficient 1).
Usage: r29_27_verify.py LOG K [amax]    or    r29_27_verify.py - 'JSON' [amax]
"""
import json
import sys
from fractions import Fraction as Fr

import numpy as np

from r29_27_lib import pc, point_state, check, lattice_report, presented_depth, evaluate


def load(argv):
    if argv[0] == "-":
        return json.loads(argv[1])
    lines = [l[5:] for l in open(argv[0]) if l.startswith("BEST ")]
    return json.loads(lines[int(argv[1])])


def build(rec):
    st, info, mode = rec["state"], rec["info"], rec["mode"]
    m, d, j = st["m"], st["d"], st["j"]
    pts = []
    for y in range(1 << d):
        x = st["x0"]
        for r, w in enumerate(st["rows"]):
            if (y >> r) & 1:
                x ^= w
        pts.append(x)
    assert len(set(pts)) == len(pts)
    Q = [np.array(q) for q in st["Q"]]

    def qv(t, x):
        b = np.array([(x >> a) & 1 for a in range(m)])
        return int((b @ Q[t] @ b + st["c"][t]) % 2)
    cell = {x: sum(qv(t, x) << t for t in range(j)) for x in pts}
    C = [c for c in range(1 << j) if (info["mask"] >> c) & 1]
    states, coeffs = [], []
    for sg in range(1 << j):
        S = sum((-1) ** bin(sg & c).count("1") for c in C)
        if S:
            s = np.full(1 << m, -1, dtype=np.int64)
            for x in pts:
                s[x] = 2 * (bin(sg & cell[x]).count("1") % 2)
            states.append(s)
            coeffs.append((Fr(S, 1 << j), Fr(0)))
    inC = {x for x in pts if cell[x] in C}
    G = {x for x in inC if pc(x) == 2}
    extras = [x for x in inC if pc(x) != 2]
    if mode == "layer":
        T = {x for x in range(1 << m) if pc(x) == 2}
    else:
        T = set(G)
        if len(extras) % 2:
            T.add((1 << (m - 1)) | 1)
    val = evaluate(states, coeffs)
    resid = [(x, (1 if x in T else 0) - val[x][0]) for x in range(1 << m)
             if (1 if x in T else 0) != val[x][0] or val[x][1] != 0]
    for x, r in resid:
        assert r in (1, -1) and val[x][1] == 0, "residual not +-1"
    for i in range(0, len(resid) - 1, 2):
        (p1, r1), (p2, r2) = resid[i], resid[i + 1]
        states.append(point_state(m, [(p1, 0 if r1 == 1 else 2), (p2, 0 if r2 == 1 else 2)]))
        coeffs.append((Fr(1), Fr(0)))
    if len(resid) % 2:
        p1, r1 = resid[-1]
        states.append(point_state(m, [(p1, 0 if r1 == 1 else 2)]))
        coeffs.append((Fr(1), Fr(0)))
    return m, states, coeffs, (lambda x: 1 if x in T else 0), len(T)


if __name__ == "__main__":
    rec = load(sys.argv[1:3])
    m, states, coeffs, tgt, nT = build(rec)
    bad = check(states, coeffs, tgt)
    print("mode=%s m=%d pieces=%d target_points=%d mismatches=%d presented_depth=%d rate=%s" % (
        rec["mode"], m, len(states), nT, bad, presented_depth(coeffs), Fr(len(states), nT)), flush=True)
    assert bad == 0
    if len(sys.argv) > 3 and sys.argv[3] == "amax":
        r = lattice_report(states, tgt)
        print("   K=%d |Sigma|=%d exps=%s a_max=%s exps_B=%s e_min(V,t)=%s" % (
            r["K"], r["nsigma"], r["exps"], r["amax"], r["exps_B"], r["emin"]), flush=True)
