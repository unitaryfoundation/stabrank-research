#!/usr/bin/env python3
"""Referee recomputation (round 28 route 06) for route 02 cards S0560, S0561, S0564.
Only the chain *constructor* build_chain of scripts/r28_02_chain.py is reused (to rebuild the
same random chains from seed and trial index); Sigma(V) and all lattice data come from
scripts/r28_06_sigma.py and scripts/r28_06_lattice.py.

Usage:
  python3 r28_06_route02.py genchain          # 5-qubit M=8 example (route 02 Computation 2.2, variant 1), built by hand
  python3 r28_06_route02.py scan L trials seed Mcap maxflats m same|free bias   # all chains of a run
  python3 r28_06_route02.py one  L seed trial m same|free bias [maxflats]        # one chain
  python3 r28_06_route02.py gap                # S0564 example on 4 qubits and its rigid sub-spans
"""
import sys, os, random, itertools
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r28_06_sigma import analyse, sigma_of, to_complex, rank_Q, embed_rows, in_span_exact
from r28_06_lattice import lattice_data


def state_from(n, b, basis, a, Bpairs):
    """piece encoding of scripts/r26_04_search.py: flat b + span(basis), exponent a.y + 2 sum_{(i,j) in Bpairs} y_i y_j."""
    k = len(basis)
    s = np.full(1 << n, -1, dtype=np.int64)
    for y in range(1 << k):
        x = b
        z = 0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
                z += a[j]
        for (i, j) in Bpairs:
            if (y >> i) & 1 and (y >> j) & 1:
                z += 2
        s[x] = z % 4
    return s


def genchain_variant1():
    # 5 qubits: index = y1 + 2 y2 + 4 y3 + 8 y4 + 16 z
    N = 32
    def pt(y1, y2, y3, y4, z):
        return y1 | (y2 << 1) | (y3 << 2) | (y4 << 3) | (z << 4)
    def piece(points_exps):
        s = np.full(N, -1, dtype=np.int64)
        for x, e in points_exps:
            s[x] = e
        return s
    allY = list(itertools.product((0, 1), repeat=4))
    q1 = lambda y: (y[0] * y[1] + y[2] * y[3]) % 2
    q2 = lambda y: (y[0] * y[3] + y[1]) % 2
    u1 = piece([(pt(*y, 0), 0) for y in allY])
    u1p = piece([(pt(*y, 0), 2 * q1(y)) for y in allY])
    F1 = [y for y in allY if y[0] == 0 and y[2] == 0]
    F2 = [y for y in allY if y[0] == 1 and y[1] == 0 and y[2] == 0]
    F3 = [y for y in allY if y[0] == 0 and y[2] == 1 and y[3] == 0]
    B1 = piece([(pt(*y, z), 0) for y in F1 for z in (0, 1)])
    B2 = piece([(pt(*y, z), 0) for y in F2 for z in (0, 1)])
    B3 = piece([(pt(*y, 0), 0) for y in F3])
    Ba = piece([(pt(1, 0, 1, 0, 0), 0), (pt(1, 1, 0, 0, 1), 0)])
    Bb = piece([(pt(1, 1, 1, 1, 0), 0), (pt(1, 1, 0, 1, 1), 2)])
    H = [y for y in allY if y[2] == 0]
    u2p = piece([(pt(*y, 1), 2 * q2(y)) for y in H])
    pieces = [u1, u1p, B1, B2, B3, Ba, Bb, u2p]
    coeffs = [0.25, 0.25, -0.5, -0.5, -0.5, -0.5, -0.5, -0.5]
    return pieces, coeffs


def rigid_subspans(sig):
    """for every independent subset of rays spanning a rigid sub-space (no further ray of V inside),
    return (dimension, a_max)."""
    out = []
    S = len(sig)
    for d in range(2, S):
        for sub in itertools.combinations(range(S), d):
            rows = [sig[j] for j in sub]
            if rank_Q(embed_rows(rows)) != 2 * d:
                continue
            if any(in_span_exact(sig[j], rows) for j in range(S) if j not in sub):
                continue
            ld = lattice_data(rows)
            out.append((d, sub, ld["a_max"], ld["z2_invariants"]))
    return out


def main():
    cmd = sys.argv[1]
    if cmd == "genchain":
        pieces, coeffs = genchain_variant1()
        analyse(pieces, coeffs)
    elif cmd in ("scan", "one"):
        from r28_02_chain import build_chain
        if cmd == "scan":
            L, trials, seed, Mcap, maxflats, m = map(int, sys.argv[2:8])
            same = sys.argv[8] == "same"
            bias = float(sys.argv[9])
            rng = random.Random(seed)
            hist = {}
            for tr in range(trials):
                ch = build_chain(L, rng, m=m, maxflats=maxflats, same_T=same, bias=bias)
                if ch is None or len(ch["states"]) > Mcap:
                    continue
                res = analyse(ch["states"], ch["coeffs"], verbose=False)
                key = (res["M"], res["a_max"])
                hist[key] = hist.get(key, 0) + 1
                print(f"trial {tr}: n={res['n']} M={res['M']} mult={res['mult']} |Sigma|={len(res['sigma'])} "
                      f"a_max={res['a_max']} e_min(V,t)={res['e_min'][0]} structure {ch['info']}", flush=True)
            print("histogram (M, a_max):", dict(sorted(hist.items())))
        else:
            L, seed, trial, m = map(int, sys.argv[2:6])
            same = sys.argv[6] == "same"
            bias = float(sys.argv[7])
            maxflats = int(sys.argv[8]) if len(sys.argv) > 8 else 3
            rng = random.Random(seed)
            for tr in range(trial + 1):
                ch = build_chain(L, rng, m=m, maxflats=maxflats, same_T=same, bias=bias)
            print("structure", ch["info"], "n", ch["n"], "M", len(ch["states"]))
            for s in ch["states"]:
                print("  piece:", "".join(".0123"[int(k) + 1] for k in s))
            res = analyse(ch["states"], ch["coeffs"])
            for e in res["sigma_exps"]:
                print("  ray:  ", "".join(".0123"[int(k) + 1] for k in e))
    elif cmd == "gap":
        n = 4
        spec = [(9, [4, 3], [2, 1], [(0, 1)]),
                (5, [5, 11, 8, 12], [3, 0, 2, 0], [(1, 2), (1, 3)]),
                (2, [6, 3], [0, 1], [(0, 1)]),
                (2, [3, 12, 14, 9], [2, 0, 2, 0], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
                (5, [7, 3], [2, 0], [])]
        pieces = [state_from(n, *sp) for sp in spec]
        res = analyse(pieces)
        for e in res["sigma_exps"]:
            print("  ray:", "".join(".0123"[int(k) + 1] for k in e))
        # cross-check Sigma(V) against the full 4-qubit ray list
        import r28_06_spans as S
        E = S.rays()
        C = S.to_complex(E)
        full = [i for i in range(len(E)) if in_span_exact(C[i], [to_complex(p) for p in pieces])]
        print(f"  cross-check with all 36720 rays: {len(full)} rays of V")
        subs = rigid_subspans(res["sigma"])
        print(f"  rigid ray-spanned sub-spans: {len(subs)}; max a_max = {max(s[2] for s in subs)}")
        for d, sub, am, inv in subs:
            print(f"    dim {d} rays {sub} a_max {am} Z2-inv {inv}")


if __name__ == "__main__":
    main()
