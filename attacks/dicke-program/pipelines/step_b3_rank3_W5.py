"""Every rank-3 decomposition of W_5 up to Sym(W_5), by the pivot search
over one dictionary state per symmetry orbit (366 pivots of 2423520).

    step_b3_rank3_W5.py [first_pivot last_pivot]

Appends the index triples found for pivots in [first, last) to
data/decs_W5_rank3_idx.txt, so the work can be split across capped runs.
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
from slice_lift import decompositions_with_pivot  # noqa: E402

OUT = os.path.join(dl.HERE, "data")
a = int(sys.argv[1]) if len(sys.argv) > 1 else 0
b = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
t0 = time.time()
D = dl.load_dictionary(5)
psi = dl.dicke(5, 1)
reps = np.load(os.path.join(OUT, "reps_W5.npz"))["reps"]
b = min(b, len(reps))
print(f"W_5 rank 3: pivots {a}..{b - 1} of {len(reps)}", flush=True)
found = set()
with open(os.path.join(OUT, "decs_W5_rank3_idx.txt"), "a") as f:
    for m in range(a, b):
        t = time.time()
        i = int(reps[m])
        decs = decompositions_with_pivot(psi, D, i, 3)
        for cols in decs:
            if cols not in found:
                found.add(cols)
                f.write(" ".join(map(str, cols)) + "\n")
        f.flush()
        if m % 20 == 0 or decs:
            print(f"  pivot {m} (state {i}): {len(decs)} decompositions, {time.time() - t:.1f}s, "
                  f"total so far {len(found)}", flush=True)
print(f"done pivots {a}..{b - 1}: {len(found)} decompositions, {time.time() - t0:.0f}s")
