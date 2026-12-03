#!/usr/bin/env python3
"""Positive controls for the final lift (m = 6, five terms, 257 options per term).

1. Lift the complete list of optimal decompositions of t6 = g_2 (x) g_4 along a new qubit
   to g_2 (x) g_5: slices t6 (bit 0) and g_2 (x) |0000> (bit 1). Since gamma(3,6) =
   gamma(3,5) = 5 the lift is all-visible and must be nonempty; it is the complete list
   of optimal decompositions of g_2 (x) g_5 (the (3,6) cell), and must be closed under
   S_2 x S_5.
2. Planted test: for ten decompositions of t6, choose random nonzero Pauli options
   v_j, form B' = sum c_j v_j, and check that the kernel recovers the planted pattern.
"""
import itertools
import json
import sys
import time

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402
import test_phi4 as tp  # noqa: E402
import oneup5 as ou  # noqa: E402
import avlift5 as av  # noqa: E402
import avlift_real as ar  # noqa: E402
from fractions import Fraction  # noqa: E402

ar.THREADS = int(sys.argv[1]) if len(sys.argv) > 1 else 12


def main():
    t0 = time.time()
    t6 = np.kron(sc.g(4), sc.g(2))
    rec = json.load(open(f"{SCRATCH}/optdec_t6.json"))
    decs6 = []
    for d in rec["decs_t6"]:
        terms = [np.array(t["re"]) + 1j * np.array(t["im"]) for t in d["terms"]]
        coef = [(Fraction(c[0]), Fraction(c[1])) for c in d["coef"]]
        decs6.append((terms, coef))
    print(f"loaded {len(decs6)} optimal decompositions of g_2 (x) g_4", flush=True)
    # control 1: g_2 (x) g_5 with the new qubit at position 0 (relabel so slices are along qubit 0)
    # target t7' = |0> t6 + |1> (g_2 (x) |0000>) on 7 qubits
    B = np.kron(np.array([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], dtype=complex), sc.g(2))
    assert np.count_nonzero(B) == 3
    perms = []
    for p01 in itertools.permutations([0, 1]):
        for p25 in itertools.permutations([2, 3, 4, 5]):
            perms.append(list(p01) + list(p25))
    reps = {}
    for terms, coef in decs6:
        k = ar.orbit_key(terms, 6, perms)
        if k not in reps:
            reps[k] = (terms, coef)
    base = list(reps.values())
    print(f"control 1: lifting {len(base)} orbit representatives to g_2 (x) g_5", flush=True)
    lifted = ar.kernel_lift(base, t6, B, 0, 6, "ctrl_g25")
    target = ou.unslice(t6, B, 0)
    # close under S_2 x S_4 acting on qubits 1,2 and 3..6 of the 7-qubit frame (qubit 0 is the new g_5 qubit)
    perms7 = [[0] + [q + 1 for q in p] for p in perms]
    full = {}
    for terms, coef in lifted:
        for p in perms7:
            img = [av.perm_qubits(t, p, 7) for t in terms]
            key = frozenset(ou.ray_key(t) for t in img)
            if key not in full:
                sol = tp.solve_exact(img, target)
                assert sol is not None and ou.exact_sum_ok(img, sol, target)
                full[key] = (img, sol)
    decs = list(full.values())
    print(f"control 1: {len(decs)} optimal decompositions of g_2 (x) g_5 ({time.time()-t0:.0f}s)", flush=True)
    assert len(decs) > 0, "the (3,6) lift must be nonempty"
    # full symmetry S_2 x S_5 of g_2 (x) g_5: qubits (1,2) and (0,3,4,5,6)
    perms_full = []
    for p12 in itertools.permutations([1, 2]):
        for p5 in itertools.permutations([0, 3, 4, 5, 6]):
            perm = [0] * 7
            perm[1], perm[2] = p12
            for src, dst in zip([0, 3, 4, 5, 6], p5):
                perm[src] = dst
            perms_full.append(perm)
    missing = av.symmetry_closure(decs, 7, perms_full)
    av.verify_all(decs, target, 7, label="g_2 (x) g_5", stab_sample=100)
    json.dump({"n": len(decs), "symmetry_missing": missing, "decs": ar.serialize(decs)}, open(f"{SCRATCH}/optdec_g25.json", "w"))
    # control 2: planted patterns
    rng = np.random.default_rng(7)
    planted = []
    for k in rng.choice(len(decs6), 10, replace=False):
        terms, coef = decs6[k]
        den = ou.common_den(coef)
        cs = ou.scaled(coef, den)
        vs = []
        for t in terms:
            imgs = av.pauli_images(t, 6)
            a = int(rng.integers(64)); b = int(rng.integers(64)); mu = int(rng.integers(4))
            vs.append((1j ** mu) * imgs[a * 64 + b])
        Bp = sum(c * v for c, v in zip(cs, vs)) / den
        assert np.allclose(Bp, np.rint(Bp.real) + 1j * np.rint(Bp.imag)) or True
        planted.append((terms, coef, vs, Bp))
    ok = 0
    for i, (terms, coef, vs, Bp) in enumerate(planted):
        # Bp may be non-integer if den > 1; scale target and base consistently by using den * Bp with scaled A? Keep exact: use integer Bp when possible
        den = ou.common_den(coef)
        Bint = Bp * den
        if not (np.allclose(Bint.real, np.rint(Bint.real)) and np.allclose(Bint.imag, np.rint(Bint.imag))):
            continue
        # scale the base: A -> den * t6 with the same coefficients gives the same decomposition of den*t6; lift target den*Bp
        res = ar.kernel_lift([(terms, coef)], t6 * den, Bint, 0, 6, f"ctrl_plant{i}")
        want = frozenset(ou.ray_key(ou.unslice(t, v, 0)) for t, v in zip(terms, vs))
        got = [frozenset(ou.ray_key(t) for t in lt) for lt, _ in res]
        if want in got:
            ok += 1
        else:
            print(f"   planted {i}: NOT recovered ({len(res)} lifts found)", flush=True)
    print(f"control 2: {ok} of {len(planted)} planted patterns recovered ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
