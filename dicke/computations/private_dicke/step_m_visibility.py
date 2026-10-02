"""How many terms of a known decomposition are visible at the base point 000
along each triple of qubits: the distribution over the 1622 rank-4
decompositions of W_7 from stage 0, of the maximum over triples of the
number of terms nonzero at 000, and whether the hidden terms are first
visible at weight-1 points."""
import glob
import itertools
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
from stabrank_verify import stabilizer_vector  # noqa: E402

t0 = time.time()
decs = []
for fn in sorted(glob.glob(os.path.join(dl.HERE, "data", "stage0_W7_*_hits.json"))):
    decs += json.load(open(fn))
n, n1 = 7, 3
maxvis = {}
first_visible = {"weight1": 0, "weight2": 0, "weight3": 0}
fixed_to_one = 0
for dec in decs:
    terms = [np.array([complex(x) for x in stabilizer_vector(t, 2, n)]) for t in dec]
    # does some term have a coordinate fixed to 1?
    f1 = False
    for v in terms:
        supp = np.flatnonzero(np.abs(v) > 1e-9)
        bits = np.array([[(s >> (n - 1 - j)) & 1 for j in range(n)] for s in supp])
        if np.any(bits.min(axis=0) == 1):
            f1 = True
    fixed_to_one += f1
    best = 0
    for S in itertools.combinations(range(n), n1):
        perm = list(S) + [q for q in range(n) if q not in S]
        vis = 0
        for v in terms:
            sl = v.reshape([2] * n).transpose(perm).reshape(1 << n1, -1)
            present = [x for x in range(1 << n1) if np.linalg.norm(sl[x]) > 1e-9]
            if 0 in present:
                vis += 1
            else:
                w = min(bin(x).count("1") for x in present)
                first_visible[f"weight{w}"] += 1
        best = max(best, vis)
    maxvis[best] = maxvis.get(best, 0) + 1
print(f"{len(decs)} rank-4 decompositions of W_7 (stage 0 hits): {fixed_to_one} have a term with a coordinate fixed to 1")
print(f"maximum over triples of the number of terms visible at 000: {dict(sorted(maxvis.items()))}")
print(f"hidden terms (over all triples) first visible at weight: {first_visible}")
print(f"total {time.time() - t0:.0f}s")
