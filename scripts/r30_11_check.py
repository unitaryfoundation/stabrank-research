"""Round 30 route 11 (referee of route 05): independent checks for S1701, S1702, S1709.

Usage: uv run --with numpy python scripts/r30_11_check.py
(1) covering radius of RM(3,6) from scratch: syndromes against the 22 monomials of degree <= 2
    (the dual RM(2,6)); S_w = syndromes of point sets of size <= w; S_8 = S_4 + S_4 and
    S_7 = S_4 + S_3 by XOR-convolution (own Walsh-Hadamard code).
(2) deg_{1/8}(f1) = 3 and deg_{1/16}(f2) = 4 for the two rank-2 examples of S1709.
(3) S1701 step constant: l1 weight of (1, c conj(zeta))/sqrt2 over two adjacent equatorial axes.
(4) S1702: least n with delta_j (sqrt6 - sqrt2)^n >= sqrt(delta_j), and >= 1.
No imports from route 05 or route 44 code.
"""
import itertools
import numpy as np

N = 64
MONO = [T for k in range(3) for T in itertools.combinations(range(6), k)]
assert len(MONO) == 22
P = np.array([sum((1 << i) for i, T in enumerate(MONO) if all((p >> t) & 1 for t in T))
              for p in range(N)], dtype=np.int64)
SIZE = 1 << 22


def setarr(idx):
    a = np.zeros(SIZE, dtype=bool)
    a[np.asarray(idx, dtype=np.int64)] = True
    return a


def wht(v):
    a = v.astype(np.float64)
    h = 1
    while h < SIZE:
        a = a.reshape(-1, 2, h)
        a = np.concatenate([a[:, :1, :] + a[:, 1:, :], a[:, :1, :] - a[:, 1:, :]], axis=1).reshape(-1)
        h *= 2
    return a


def sumset(A, B):
    return wht(wht(A) * wht(B)) / SIZE > 0.5


S1 = setarr(np.concatenate([[0], P]))
pairs = (P[:, None] ^ P[None, :]).ravel()
S2 = setarr(np.concatenate([[0], P, pairs]))
i2 = np.nonzero(S2)[0]
S3 = setarr((i2[:, None] ^ P[None, :]).ravel()) | S2
S4 = setarr((i2[:, None] ^ i2[None, :]).ravel())
S7, S8 = sumset(S4, S3), sumset(S4, S4)
print(f"(1) |S_<=4| = {S4.sum()}, |S_<=7| = {S7.sum()}, |S_<=8| = {S8.sum()} of {SIZE}; "
      f"covering radius of RM(3,6) = {8 if S8.all() and not S7.all() else 'NOT 8'}; "
      f"cosets of min weight 8: {(S8 & ~S7).sum()}", flush=True)


def mask(pred):
    return sum(1 << p for p in range(N) if pred([(p >> i) & 1 for i in range(6)]))


def syn(m):
    s = 0
    for p in range(N):
        if (m >> p) & 1:
            s ^= int(P[p])
    return s


f1 = mask(lambda x: x[0] == 0 and (x[1] * x[2] + x[3] * x[4]) % 2 == 0)
f2 = mask(lambda x: x[0] == 0 and x[1] == 0 and (x[2] * x[3] + x[4] * x[5]) % 2 == 1)
words = np.zeros(1, dtype=np.uint64)
for T in MONO:
    m = mask(lambda x, T=T: all(x[t] for t in T))
    words = np.concatenate([words, words ^ np.uint64(m)])
TAB = np.array([bin(b).count("1") for b in range(256)], dtype=np.uint8)
d1 = int(TAB[(words ^ np.uint64(f1)).view(np.uint8).reshape(-1, 8)].sum(axis=1).min())
s2 = syn(f2)
w2 = next(w for w, S in ((0, None), (1, S1), (2, S2), (3, S3), (4, S4), (5, None), (6, None))
          if (w == 0 and s2 == 0) or (S is not None and S[s2])
          or (w == 5 and S3[s2 ^ i2].any()) or (w == 6 and S3[s2 ^ np.nonzero(S3)[0]].any()))
print(f"(2) |f1| = {bin(f1).count('1')}, dist(f1, RM(2,6)) = {d1} (> 8 means deg_1/8 = 3); "
      f"|f2| = {bin(f2).count('1')}, dist(f2, RM(3,6)) = {w2} (> 4 means deg_1/16 = 4)", flush=True)

# (3) S1701: theta = (1, c conj(zeta))/sqrt2 written over the two adjacent normalised equatorial
# stabilizer vectors (1, i^a)/sqrt2, (1, i^(a+1))/sqrt2; l1 weight vs sqrt(2F).
zeta = np.exp(2j * np.pi / 3)
F = (2 + np.sqrt(3)) / 4
for c in (1, 1j, -1, -1j):
    w = c * np.conj(zeta)
    best = None
    for a in range(4):
        M = np.array([[1, 1], [1j ** a, 1j ** (a + 1)]]) / np.sqrt(2)
        lam = np.linalg.solve(M, np.array([1, w]) / np.sqrt(2))
        W = abs(lam).sum()
        best = W if best is None or W < best else best
    print(f"(3) c={c}: best two-axis l1 weight {best:.6f}; 1/sqrt2+(sqrt3-1)/2 = "
          f"{1 / np.sqrt(2) + (np.sqrt(3) - 1) / 2:.6f}; sqrt(2F) = {np.sqrt(2 * F):.6f}", flush=True)
one = [abs(1 + np.conj(1j ** m) * zeta) ** 2 / 4 for m in range(4)]
print(f"(3) one-qubit equatorial fidelities {np.round(one, 6)}, |0>,|1>: 0.5; F = {F:.6f}", flush=True)

# (4) S1702: thresholds, exact delta_j
r = np.sqrt(6) - np.sqrt(2)
print(f"(4) sqrt6-sqrt2 = {r:.6f}, squared {r * r:.6f}, 8-4sqrt3 = {8 - 4 * np.sqrt(3):.6f}, "
      f"1/F = {1 / F:.6f}", flush=True)
for j in range(3):
    first_sqrt = first_one = None
    for n in range(1, 80):
        Sj = (2 ** n + 2 * np.real(np.conj(zeta) ** j * (1 + zeta) ** n)) / 3
        d = Sj / 2 ** n
        if first_sqrt is None and d * r ** n >= np.sqrt(d):
            first_sqrt = n
        if first_one is None and d * r ** n >= 1:
            first_one = n
    print(f"(4) j={j}: delta_j r^n >= sqrt(delta_j) from n = {first_sqrt}; >= 1 from n = {first_one}",
          flush=True)
