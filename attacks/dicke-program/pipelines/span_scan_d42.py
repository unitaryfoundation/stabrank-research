"""Elements of the four-qubit dictionary in the span of each two-term cover
of delta_{4,2} (Appendix G, class B: the dependency among four distinct
visible slices is one-dimensional because every two-dimensional span of a
two-term cover holds at most three dictionary states).

    python span_scan_d42.py

For each of the six two-term covers (data/degenerate_D72.json, covers2),
every one of the 36,720 states is tested by the exact rank over Q(i) of the
16 x 3 Gaussian-integer matrix (sympy), and the spans are compared as
exact row-reduced forms. Expected: the span of u_{4,0} and v_{4,0}
(indices 1285 and 21746), shared with the covers through |0^4> + |1^4>
(index 167), holds exactly these three states; the other three spans hold
their two generators only.
"""
import json
import os
import sys

import numpy as np
import sympy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402


def gauss_vec(E, i):
    v = E.C[:, i]
    nz = np.flatnonzero(np.abs(v) > 1e-9)[0]
    v = v / v[nz]
    return [sympy.Integer(int(round(x.real))) + sympy.I * sympy.Integer(int(round(x.imag))) for x in v]


def main():
    E = dc.DickeCoverEnumerator(dc.Geometry(7, 2, 3), 0, D=dl.load_dictionary(4))
    deg = json.load(open(os.path.join(HERE, "data", "degenerate_D72.json")))
    covers2 = [tuple(c) for c in deg["covers2"]]
    spans = {}
    ok = True
    for T in covers2:
        a, b = gauss_vec(E, T[0]), gauss_vec(E, T[1])
        M2 = sympy.Matrix([a, b]).T
        assert M2.rank() == 2
        hits = []
        for i in range(E.N):
            if sympy.Matrix([a, b, gauss_vec(E, i)]).T.rank() == 2:
                hits.append(i)
        key = str(M2.T.rref()[0])
        spans.setdefault(key, []).append(T)
        print(f"cover {T}: {len(hits)} dictionary states in the span: {hits}")
        ok &= len(hits) <= 3
    print(f"{len(spans)} distinct spans; covers by span: {list(spans.values())}")
    print("SPAN SCAN PASSED: every span holds at most three states" if ok else "SPAN SCAN FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
