"""For a target psi on k qubits, count stabilizer states in each 2-dimensional
subspace P = span(psi, s), s a stabilizer state.

If some P contains 3 pairwise independent stabilizer states then
chi(psi tensor psi) <= 3 by the Sym^2 argument (C3 of the report).
More generally the pair (i,j) of a decomposition is "compatible" if
span(s_i,s_j) holds a third stabilizer state.

usage: prod_span_count.py k            (target g_k)
"""
import sys

import numpy as np

import prod_common as pc
import dtop_common as dc


def main():
    k = int(sys.argv[1])
    psi = pc.g_vec(k)
    psi = psi / np.linalg.norm(psi)
    V = pc.load_all(k)
    N = V.shape[0]
    print(f"k={k}: {N} stabilizer rays", flush=True)
    best = 0
    bestP = None
    for j in range(N):
        B = dc.orthonormal_rows(np.stack([psi, V[j]]))
        if B.shape[0] < 2:
            continue
        R = dc.project_out(V, B)
        inP = np.nonzero(np.linalg.norm(R, axis=1) < 1e-9)[0]
        # count pairwise independent rays
        c = len(inP)
        if c > best:
            best = c
            bestP = (j, inP.copy())
            print(f"  span(psi, {j}) contains {c} stabilizer rays", flush=True)
    print("max stabilizer rays in a 2-dim space through psi:", best)
    if bestP is not None and best >= 3:
        j, inP = bestP
        print("witness indices:", inP[:10])
        for t in inP[:3]:
            s = V[t]
            sup = np.nonzero(np.abs(s) > 1e-12)[0]
            print("   supp", [format(int(x), '0' + str(k) + 'b') for x in sup],
                  "amps", np.round(s[sup] / s[sup[0]], 4))


if __name__ == "__main__":
    main()
