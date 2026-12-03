#!/usr/bin/env python3
"""Diagnose the 33 decompositions of phi_1 that the one-up lift missed in control 2.

Reference list: optimal decompositions of phi_1 = (H' g_2) (x) w' by the paper's route,
the all-visible lift of the 41,349 optimal decompositions of its rank-4 slice
phi_2 = (2|0> + |1>) (x) w' along qubit 1 (expected 11,520 distinct).
One-up list: control 2's rotation (S0 H0 S0 S2 S2 H3), slice along qubit 0.
"""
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

ROT = [("S", 0), ("H", 0), ("S", 0), ("S", 2), ("S", 2), ("H", 3)]


def lift4(dec, D, other, bit, m):
    """All lifts of a four-term base decomposition (indices, coefficients) along qubit 0."""
    idx, coef = dec
    den = ou.common_den(coef)
    cs = ou.scaled(coef, den)
    target = other * den
    opts = [tp.pauli_options(D[a], m) for a in idx]
    K = len(opts[0])
    left = ((cs[0] * opts[0])[:, None, :] + (cs[1] * opts[1])[None, :, :]).reshape(-1, 1 << m)
    right = (target[None, None, :] - (cs[2] * opts[2])[:, None, :] - (cs[3] * opts[3])[None, :, :]).reshape(-1, 1 << m)
    hL, reL, imL = ou.int_hash(left)
    hR, reR, imR = ou.int_hash(right)
    table = {}
    for i, x in enumerate(hL):
        table.setdefault(int(x), []).append(i)
    out = []
    for j in np.flatnonzero(np.isin(hR, hL)):
        for i in table.get(int(hR[j]), []):
            if np.array_equal(reL[i], reR[j]) and np.array_equal(imL[i], imR[j]):
                i0, i1 = divmod(int(i), K)
                i2, i3 = divmod(int(j), K)
                pat = [i0, i1, i2, i3]
                out.append(([ou.unslice(D[idx[t]], opts[t][pat[t]], bit) for t in range(4)], coef))
    return out


def main():
    t0 = time.time()
    g2 = sc.g(2)
    hg2 = sc.apply_1q(g2, sc.H2, 1, 2)
    wp = np.array([1 - 1j, 1, 1, 0], dtype=complex)
    phi1 = np.kron(wp, hg2)
    D3 = sc.stabilizer_dictionary(3)
    # slice along qubit 1: move qubit 1 to position 0
    v = np.swapaxes(phi1.reshape([2] * 4), sc.ax(1, 4), sc.ax(0, 4)).reshape(-1)
    A = sc.slice_at(v, 0, 4, 0)
    B = sc.slice_at(v, 0, 4, 1)
    print("phi_2 slice:", np.rint(A.real).astype(int).tolist(), np.rint(A.imag).astype(int).tolist(), flush=True)
    opt4, _ = tp.all_opt4(A, D3)
    print(f"optimal decompositions of phi_2: {len(opt4)} (expected 41349) ({time.time()-t0:.0f}s)", flush=True)
    ref = []
    for dec in opt4:
        ref.extend(lift4(dec, D3, B, 0, 3))
    ref = av.dedupe(ref)
    print(f"reference list of phi_1 (swapped frame): {len(ref)} (expected 11520) ({time.time()-t0:.0f}s)", flush=True)
    av.verify_all(ref, v, 4, label="reference", check_stab=False)
    # map reference terms to control 2's frame: undo the swap, apply ROT
    def to_ctrl(t):
        u = np.swapaxes(t.reshape([2] * 4), sc.ax(1, 4), sc.ax(0, 4)).reshape(-1)
        return av.apply_gates(u, ROT, 4)
    ref_keys = {}
    for terms, coef in ref:
        ref_keys[frozenset(ou.ray_key(to_ctrl(t)) for t in terms)] = terms
    # one-up in control 2's frame
    vr = av.apply_gates(phi1, ROT, 4)
    vr = vr / sc.content(vr)
    A2 = sc.slice_at(vr, 0, 4, 0)
    B2 = sc.slice_at(vr, 0, 4, 1)
    low, info = sc.rank_at_most_4(A2, D3)
    print("control frame slice rank:", info[0] if low else "rank5", flush=True)
    opt = ou.opt_list(A2, D3, 3)
    decr = ou.dec_list(A2, D3, 4)
    Dn = ou.Dict3(4)
    found, phi = ou.one_up(A2, B2, 0, opt, decr, 3, 4, Dnext=Dn)
    one_keys = {frozenset(ou.ray_key(t) for t in terms): (terms, case) for terms, coef, case in found}
    print(f"one-up list: {len(one_keys)}; reference: {len(ref_keys)} ({time.time()-t0:.0f}s)", flush=True)
    missing = [k for k in ref_keys if k not in one_keys]
    extra = [k for k in one_keys if k not in ref_keys]
    print(f"missing from one-up: {len(missing)}; not in reference: {len(extra)}", flush=True)
    # structure of the missing ones in the control frame
    for n, k in enumerate(missing[:40]):
        terms = [to_ctrl(t) for t in ref_keys[k]]
        us = [sc.slice_at(t, 0, 4, 0) for t in terms]
        vs = [sc.slice_at(t, 0, 4, 1) for t in terms]
        nz = [int(np.any(np.abs(u) > 0.5)) for u in us]
        U = np.array([u for u in us if np.any(np.abs(u) > 0.5)])
        rk = np.linalg.matrix_rank(U) if len(U) else 0
        rays = len(set(ou.ray_key(u) for u in us if np.any(np.abs(u) > 0.5)))
        in_dict = [ou.Dict3(3).index_of_ray(u) is not None if np.any(np.abs(u) > 0.5) else None for u in us] if n == 0 else None
        print(f"   missing {n}: visible {nz}, distinct visible rays {rays}, span rank {rk}" + (f", visible slices in dictionary {in_dict}" if in_dict is not None else ""), flush=True)
    json.dump({"missing": [[{"re": np.rint(to_ctrl(t).real).astype(int).tolist(), "im": np.rint(to_ctrl(t).imag).astype(int).tolist()} for t in ref_keys[k]] for k in missing]},
              open(f"{SCRATCH}/diag_control2_missing.json", "w"))


if __name__ == "__main__":
    main()
