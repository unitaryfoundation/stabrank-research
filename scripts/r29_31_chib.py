#!/usr/bin/env python3
"""Round 29 route 31: exact chi of the level slices of the M = 6 fan vectors on 5 qubits.
chi <= 1 iff the support is a flat.  chi = 2 for a unit-supported non-flat 0/1 vector iff (S0180)
S = A2 minus A1 (A1 in A2, codim >= 2), or S = A1 sym-diff A2 (incomparable flats), or 1_S has
F2-degree exactly 2 on a flat A containing S (same-flat case).  All three are tested by brute force
over all affine flats of F_2^5.  Otherwise chi >= 3, and chi <= 3 is certified by the explicit
cross-leaf decomposition (r29_31_ub).  Also prints m(S) and the frame data (sigma_j, common dirs).
Usage: uv run --with numpy python scripts/r29_31_chib.py data/r29_31_M6.json
"""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_01_stab import flats


def degree2_on(A, S):
    """does 1_S restricted to the flat A have F2-degree <= 2 (as a function of affine coords)?"""
    A = sorted(A)
    x0 = A[0]
    gens, span = [], {0}
    for p in A:
        v = p ^ x0
        if v not in span:
            gens.append(v); span = span | {s ^ v for s in span}
    d = len(gens)
    f = []
    for y in range(1 << d):
        x = x0
        for j in range(d):
            if (y >> j) & 1:
                x ^= gens[j]
        f.append(1 if x in S else 0)
    # Moebius transform -> ANF coefficients
    a = f[:]
    for j in range(d):
        for y in range(1 << d):
            if (y >> j) & 1:
                a[y] ^= a[y ^ (1 << j)]
    return max([bin(y).count("1") for y in range(1 << d) if a[y]] + [0]) <= 2


def chi_le2(S, FL):
    S = frozenset(S)
    if S in FL:
        return "flat"
    for A in FL:
        B = A ^ S
        if B in FL and not (A <= B or B <= A):
            return "X: %d-pt sym-diff %d-pt" % (len(A), len(B))
        if S < A and frozenset(A - S) in FL and len(A) >= 4 * len(A - S):
            return "N"
        if S < A and degree2_on(A, S):
            return "same-flat degree 2 on %d-flat" % len(A)
    return None


if __name__ == "__main__":
    FL = set(frozenset(A) for A in flats(5))
    print("flats of F_2^5:", len(FL))
    data = json.load(open(sys.argv[1]))
    for inst in data:
        m, M = inst["m"], inst["M"]
        for v in inst["vectors"]:
            if v["ub"] < M:
                continue
            S = v["support"]
            a = [p for p in S if p >> m == 0]
            b = [p & 31 for p in S if p >> m == 1]
            ra, rb = chi_le2(a, FL), chi_le2(b, FL)
            mS = max(len(A) for A in FL if A <= frozenset(b))
            print("trial %d: level0 |%d| chi<=2: %s; level1 |%d| chi<=2: %s, largest flat inside %d"
                  % (inst["trial"], len(a), ra, len(b), rb, mS))
