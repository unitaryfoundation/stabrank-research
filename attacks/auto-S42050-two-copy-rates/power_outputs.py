"""All lambda with P_lambda^{(x) l} = (|0>+lambda|1>)^{(x) l} among outputs of stabilizer maps on T^{(x) m}.

A stabilizer map Lambda from m to l qubits has a stabilizer Choi state Psi on m+l qubits, and every
stabilizer Psi gives one (postselected teleportation): Lambda(v) = (<conj v| (x) I) Psi. Since the
conjugate of T^{(x) m} is a Clifford image of T^{(x) m}, the outputs of T^{(x) m} are, up to scalars,
v_y = sum_x omega^{-|x|} Psi(x, y) over all stabilizer states Psi on n = m + l qubits.
Every stabilizer state is, up to a scalar, sum_{u in F2^k} i^{l.u} (-1)^{q(u)} |u G + t>, with G a k x n
row-reduced basis, t a coset representative supported off the pivots, l in F2^k and q a quadratic form
(monomials u_i u_j, i <= j); the count is 2^n prod_{k=1}^n (2^k + 1).
usage: power_outputs.py m l
"""
import sys
import itertools
import numpy as np

m, L = int(sys.argv[1]), int(sys.argv[2])
n = m + L
w8 = np.exp(1j * np.pi / 4)


def rref(n, k):
    for piv in itertools.combinations(range(n), k):
        free = [(i, j) for i in range(k) for j in range(piv[i] + 1, n) if j not in piv]
        for bits in itertools.product((0, 1), repeat=len(free)):
            G = np.zeros((k, n), dtype=np.int64)
            for i in range(k):
                G[i, piv[i]] = 1
            for (i, j), b in zip(free, bits):
                G[i, j] = b
            yield G, [j for j in range(n) if j not in piv]


ylen = 2 ** L
ywt = np.array([bin(y).count("1") for y in range(ylen)])
lams, nstates = {}, 0
for k in range(n + 1):
    U = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64).reshape(2 ** k, k)
    mono = [(i, j) for i in range(k) for j in range(i, k)]
    Mon = np.array([[u[i] * u[j] for (i, j) in mono] for u in U], dtype=np.int64).reshape(2 ** k, len(mono))
    Qb = np.array(list(itertools.product((0, 1), repeat=len(mono))), dtype=np.int64).reshape(2 ** len(mono), len(mono))
    sign = 1 - 2 * ((Mon @ Qb.T) % 2)                       # (2^k, #q)
    Lb = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64).reshape(2 ** k, k)
    ipow = (1j) ** ((U @ Lb.T) % 4)                         # (2^k, #l)
    for G, nonpiv in rref(n, k):
        for tb in itertools.product((0, 1), repeat=len(nonpiv)):
            t = np.zeros(n, dtype=np.int64)
            t[nonpiv] = tb
            X = (U @ G + t) % 2
            win = w8 ** (-X[:, :m].sum(axis=1))
            yidx = X[:, m:] @ (2 ** np.arange(L - 1, -1, -1))
            A = np.zeros((2 ** k, ylen), dtype=complex)
            A[np.arange(2 ** k), yidx] = win
            for li in range(ipow.shape[1]):
                V = (sign * ipow[:, li:li + 1]).T @ A           # (#q, ylen)
                nstates += V.shape[0]
                v0 = V[:, 0]
                ok = np.abs(v0) > 1e-9
                if not ok.any():
                    continue
                Vk, v0k = V[ok], v0[ok]
                lam = Vk[:, 1] / v0k                            # y = 0..01
                pred = v0k[:, None] * lam[:, None] ** ywt[None, :]
                good = np.all(np.abs(Vk - pred) < 1e-8 * (1 + np.abs(Vk)), axis=1)
                for z in np.round(lam[good], 7):
                    key = (float(z.real) + 0.0, float(z.imag) + 0.0)
                    lams[key] = lams.get(key, 0) + 1
expect = 2 ** n * np.prod([2 ** j + 1 for j in range(1, n + 1)])
print(f"m={m} l={L}: {nstates} stabilizer states enumerated (expected {expect})")
r2 = np.sqrt(2)
known = [(z, "stab") for z in (0, 1, -1, 1j, -1j)]
for z in [w8, w8 ** 3, w8 ** 5, w8 ** 7] + [s * a for s in (1, -1, 1j, -1j) for a in (r2 - 1, r2 + 1)]:
    known.append((complex(z), "T-type"))
# merge 7-decimal keys that lie within 1e-6 of each other (one true value split at a rounding
# boundary); distinct true values are at least 1/(2*16^n) > 1e-6 apart for n <= 5
merged = []                                             # [value, hits]
for key in sorted(lams, key=lambda q: (abs(complex(*q)), q)):
    z = complex(*key)
    for rec in merged:
        if abs(rec[0] - z) < 1e-6:
            rec[1] += lams[key]
            break
    else:
        merged.append([z, lams[key]])
print(f"{len(lams)} rounded keys, {len(merged)} values after merging within 1e-6")
cls = {}
for z, hits in merged:
    c = next((name for v, name in known if abs(v - z) < 1e-6), "NEW")
    cls[c] = cls.get(c, 0) + 1
    if c == "NEW":
        print(f"  NEW lambda = {z:.7f}  |lambda| = {abs(z):.7f}  hits {hits}")
print("distinct lambda by class:", cls)
