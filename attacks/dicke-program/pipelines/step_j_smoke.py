"""Smoke test of dicke_cover: geometries, admissible groups, orbit counts on
the 4-qubit dictionary, the complete 2-cover lists, and one matcher run on
a planted base (the rank-6 D(7,2) witness at an all-visible base is the
real control, step_k)."""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402

t0 = time.time()
D4 = dl.load_dictionary(4)
print(f"4-qubit dictionary: {D4.shape[1]} states, {time.time() - t0:.1f}s")
for (n, k, n1) in [(7, 2, 3), (7, 1, 3), (6, 1, 2), (6, 2, 2), (7, 2, 1), (7, 1, 1)]:
    geom = dc.Geometry(n, k, n1)
    print(f"\n{geom.label()} along {n1} qubits: slices " +
          ", ".join(f"{x:0{n1}b} -> {geom.slice_label(x)}" for x in range(geom.P)))
    gens = dc.admissible_generators(geom, verbose=True)
    if geom.n2 == 4:
        for x0 in range(geom.P):
            if not geom.table[x0].any():
                continue
            t = time.time()
            E = dc.DickeCoverEnumerator(geom, x0, D=D4, gens=gens)
            print(f"  x0 = {x0:0{n1}b} ({geom.slice_label(x0)}): {E.info['orbits']} pivot orbits, "
                  f"{time.time() - t:.1f}s")
            if x0 == 0 and n1 >= 2:
                t = time.time()
                c2 = E.covers2()
                print(f"    full 2-covers: {len(c2)} (complete list), {time.time() - t:.1f}s")
print(f"\ntotal {time.time() - t0:.0f}s")
