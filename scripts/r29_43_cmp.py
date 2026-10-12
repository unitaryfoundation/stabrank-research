"""Route 43: compare two complete decomposition lists (route 41's JSON vs route 43's JSON):
same set of decompositions (as sets of rays), same coefficients and depths.
Usage: python3 scripts/r29_43_cmp.py A.json B.json
"""
import sys, json
import numpy as np

VAL = np.array([0, 1, 1j, -1, -1j])


def norm_codes(s):
    v = VAL[np.array(s)]
    a = v[np.argmax(np.abs(v) > 0.5)]
    w = v / a
    return tuple(int(np.argmin(np.abs(VAL - z))) for z in w), a


def table(fn):
    B = json.load(open(fn))
    L = B["rank3"] if isinstance(B, dict) else B
    out = {}
    for D in L:
        items = []
        for s, c in zip(D["states"], D["coeffs"]):
            k, a = norm_codes(s)
            items.append((k, c, complex(a)))
        out[frozenset(k for k, _, _ in items)] = (sorted(items), D["depth"])
    return out, (B.get("rank2") if isinstance(B, dict) else None)


A, a2 = table(sys.argv[1])
B, b2 = table(sys.argv[2])
print(f"A: {len(A)} decompositions (rank2 list {a2 if a2 is None else len(a2)}); "
      f"B: {len(B)} (rank2 list {b2 if b2 is None else len(b2)})")
print("same set of decompositions:", set(A) == set(B))
same_c = all(A[k][1] == B[k][1] for k in A if k in B)
print("same depths on common decompositions:", same_c)
ok = all([c for _, c, a in A[k][0]] == [c for _, c, a in B[k][0]]
         for k in A if k in B and all(abs(a - 1) < 1e-9 for _, _, a in A[k][0] + B[k][0]))
print("same coefficient strings (where both lists store normalised states):", ok)
