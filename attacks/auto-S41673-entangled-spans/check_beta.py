"""Which subsets of (4 top letters) + beta admit a partition certificate (b = 2)?

beta = (|00> + i|11>)/sqrt2, the highest-fidelity entangled 2-qubit letter
(|<beta|T^2>|^2 = 1/2). Prints k(tau, beta) for each top letter tau and the SDP margin
for every subset containing beta.
"""
from itertools import combinations
import numpy as np
from block_search import stab_states, W8, F
from block_cert import margin

S = stab_states(2)
t = np.kron(np.array([1, W8]) / np.sqrt(2), np.array([1, W8]) / np.sqrt(2))
ov = S.conj() @ t
Xi = F ** -2
fid = np.abs(ov) ** 2 / F ** 2
top = [int(a) for a in np.flatnonzero(fid > 1 - 1e-9)]
beta = np.array([1, 0, 0, 1j]) / np.sqrt(2)
bi = int(np.argmax(np.abs(S.conj() @ beta)))
K = (S.conj() @ S.T) / (ov[:, None] * ov.conj()[None, :])
print("beta index", bi, "fid/F^2", fid[bi], "k(beta,beta)", K[bi, bi].real, "Xi", Xi)
for a in top:
    print("top", a, np.round(S[a] * 2, 3), "k(top,beta) =", np.round(K[a, bi], 6))
for s in range(1, 4):
    for T in combinations(top, s):
        L = list(T) + [bi]
        m, w = margin(K[np.ix_(L, L)], Xi)
        print(f"{list(T)} + beta: margin {m:+.4e}")
