"""Triples of D-qubit stabilizer states (D = 3, 4) with s1 = |0...0>, no pair at
distance 1 (overlap^2 = 1/2), and common code = whole space (no common stabilizer).
Reports the smallest Gram eigenvalue by overlap type and Bargmann phase.
Usage: triples.py D
"""
import sys
import itertools
import numpy as np

D = int(sys.argv[1])
N = 2**D
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
S = np.diag([1, 1j])


def op1(g, q):
    return np.kron(np.kron(np.eye(2**q), g), np.eye(2 ** (D - q - 1)))


def cz(q, r):
    d = np.ones(N, dtype=complex)
    for x in range(N):
        if (x >> (D - 1 - q)) & 1 and (x >> (D - 1 - r)) & 1:
            d[x] = -1
    return np.diag(d)


gates = [op1(H, q) for q in range(D)] + [op1(S, q) for q in range(D)]
gates += [cz(q, r) for q in range(D) for r in range(q + 1, D)]


def key(v):
    i = np.flatnonzero(np.abs(v) > 1e-9)[0]
    w = v * np.exp(-1j * np.angle(v[i]))
    return tuple(np.round(w.real, 6)) + tuple(np.round(w.imag, 6))


start = np.zeros(N, dtype=complex)
start[0] = 1
seen = {key(start): start}
frontier = [start]
while frontier:
    nxt = []
    for v in frontier:
        for g in gates:
            w = g @ v
            k = key(w)
            if k not in seen:
                seen[k] = w
                nxt.append(w)
    frontier = nxt
St = np.array(list(seen.values()))
print("stabilizer states:", len(St), flush=True)

# Pauli group elements to test common stabilizers
P1 = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
paulis = []
for idx in itertools.product(range(4), repeat=D):
    if any(idx):
        m = np.array([[1.0]])
        for i in idx:
            m = np.kron(m, P1[i])
        paulis.append(m)

ov = np.abs(St.conj() @ St[0]) ** 2
cand = [i for i in range(len(St)) if abs(ov[i] - 0.5) > 1e-6 and ov[i] < 1 - 1e-6]
print("candidates for s2, s3:", len(cand), flush=True)
C = St[cand]
G = C.conj() @ C.T
res = {}
for a in range(len(cand)):
    for b in range(a + 1, len(cand)):
        g12, g13, g23 = C[a][0], C[b][0], G[a, b]  # <s1|s2> = conj(s2[0])...
        g12 = np.conj(C[a][0])
        g13 = np.conj(C[b][0])
        if abs(abs(g23) ** 2 - 0.5) < 1e-6 or abs(g23) > 1 - 1e-6:
            continue
        Gm = np.array([[1, g12, g13], [np.conj(g12), 1, g23], [np.conj(g13), np.conj(g23), 1]])
        lam = np.linalg.eigvalsh(Gm)[0]
        if lam < 1e-9:
            continue
        bar = g12 * g23 * np.conj(g13)
        typ = (round(abs(g12) ** 2, 4), round(abs(g13) ** 2, 4), round(abs(g23) ** 2, 4),
               round(float(np.angle(bar) / (np.pi / 4))) % 8 if abs(bar) > 1e-9 else None)
        typ = tuple(sorted(typ[:3])) + (typ[3],)
        if typ in res and lam >= res[typ] - 1e-9:
            continue
        trio = [St[0], C[a], C[b]]
        common = any(all(abs(np.vdot(s, p @ s) - 1) < 1e-6 for s in trio) for p in paulis)
        if common:
            continue
        res[typ] = lam
for t in sorted(res, key=lambda t: res[t]):
    print(t, round(res[t], 5))
print("DONE")
