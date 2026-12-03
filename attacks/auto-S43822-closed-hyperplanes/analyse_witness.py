"""Normal vector of the closed k=15 witness of S44900 (4 qubits).

Usage: analyse_witness.py
Prints the unit normal omega of the hyperplane spanned by the 15 states, its
amplitudes, the overlap moduli of omega with all 36720 stabilizer states, the
stabilizer states orthogonal to omega, the Gram spectrum and near-null vector.
"""
import os
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "..", "auto-S43822-product-in-span-bases")
sys.path.insert(0, B)
from check_closed import stabilizer_states  # noqa: E402

AMP = {"0": 0, "+": 1, "-": -1, "i": 1j, "j": -1j}


def load():
    rows = []
    for line in open(os.path.join(B, "witness-k15.txt")):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        v = np.array([AMP[c] for c in line], dtype=complex)
        rows.append(v / np.linalg.norm(v))
    return np.array(rows)


def main():
    A = load()
    k, D = A.shape
    print(f"k={k} D={D}")
    _, sv, Vh = np.linalg.svd(A)
    w = Vh[-1].conj()  # unit normal: A @ w = 0 in the sense <s|omega>... check
    if np.linalg.norm(A.conj() @ w) > 1e-9:
        w = Vh[-1]
    print("residual |<s|omega>| max:", np.abs(A.conj() @ w).max())
    i0 = np.argmax(np.abs(w))
    w = w * np.conj(w[i0]) / abs(w[i0])
    print("omega moduli^2 (x D):", np.round(np.abs(w) ** 2 * D, 4))
    print("omega phases/pi:", np.round(np.angle(w) / np.pi, 4))
    St = stabilizer_states(4)
    ov = np.abs(St.conj() @ w) ** 2
    print("stabilizer states:", len(St))
    print("orthogonal to omega:", int((ov < 1e-12).sum()))
    print("stabilizer fidelity F(omega) =", ov.max())
    c = Counter(np.round(ov, 6))
    print("number of distinct overlap values:", len(c))
    print("smallest nonzero overlaps:", sorted(v for v in c if v > 1e-12)[:8])
    G = A.conj() @ A.T
    ev, V = np.linalg.eigh(G)
    print("Gram eigenvalues:", np.round(ev, 6))
    print("near-null |c|:", np.round(np.abs(V[:, 0]), 4))
    print("Gram |entries| values:", sorted(Counter(np.round(np.abs(G[np.triu_indices(k, 1)]), 6)).items()))
    sup = (np.abs(A) > 1e-9).sum(1)
    print("supports:", sup.tolist())


if __name__ == "__main__":
    main()
