#!/usr/bin/env python3
"""Round 30 route 25: test realisability and a_max of e=6 and e=5 sets for mu_4 M=5.
Run: uv run --with numpy python scripts/r30_25_mu4_M5_realise.py
"""
import itertools
import numpy as np
from r30_25_mu4_M5 import ALL_P, ROW_MAT, MOD2_INT, scan_depth, analyze_Pz_set
from r26_04_amax import sigma_and_amax


def check_e6():
    pz = scan_depth(6)
    pairs = analyze_Pz_set(pz, 6)
    # By Singleton Fibre Theorem, every P subseteq P_z|_W with P mod 2 = W at e=6
    # has at least two singleton fibres over W, so B|_{K x K} = 0, every atom is a flat,
    # and the family factors through F_2^3 with at most 8 atoms!
    # Even simpler: if |P| = 5, all 5 atoms are flats so a_max(V) = 0.
    # What if |P| in {6, 7, 8}? Every atom is STILL a flat!
    # Wait: if EVERY atom of V is a flat, what is a_max(V)??
    print("Checking if EVERY P subseteq P_z|_W at e=6 has a singleton fibre:")
    no_single = 0
    for w_mask, sub_p in pairs:
        w_elems = [s for s in range(16) if (w_mask >> s) & 1]
        fibres = [sum(1 for i in sub_p if MOD2_INT[i] == s) for s in w_elems]
        if min(fibres) > 1:
            no_single += 1
    print("Number of (W, P_z|_W) at e=6 without a singleton fibre:", no_single)


def check_e5_fibres():
    pz = scan_depth(5)
    pairs = analyze_Pz_set(pz, 5)
    # Group by whether min(fibre) == 1 or min(fibre) >= 2
    min1 = [p for p in pairs if min(sum(1 for i in p[1] if MOD2_INT[i] == s)
                                    for s in range(16) if (p[0] >> s) & 1) == 1]
    min2 = [p for p in pairs if min(sum(1 for i in p[1] if MOD2_INT[i] == s)
                                    for s in range(16) if (p[0] >> s) & 1) >= 2]
    print(f"At e=5: {len(min1)} pairs have a singleton fibre; {len(min2)} pairs have all fibres >= 2")
    # For min2, check if for every a in W, (P_z)_a - (P_z)_a contains a common nonzero vector in 2*Z_4^4,
    # or check if P_z|_W contains a Pauli pair (two rows differing by (2,2,..)) or column dependency mod 2!
    for idx, (w_mask, sub_p) in enumerate(min2[:10]):
        pts = [tuple(ALL_P[i]) for i in sub_p]
        print(f"  sample {idx}: dimW={ int(round(np.log2(bin(w_mask).count('1')))) }, |P|={len(pts)}, pts={pts[:6]}...")


if __name__ == "__main__":
    check_e6()
    check_e5_fibres()
