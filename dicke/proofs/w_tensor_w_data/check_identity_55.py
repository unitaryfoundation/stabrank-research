"""Exact check of the seven-term identity for delta_{5,1} (x) delta_{5,1} (Theorem thm:55 of
w_tensor_w.tex), built from the formula rather than from the annealed vectors."""
import numpy as np, itertools
n = 10; N = 1 << n
def vec(points):
    v = np.zeros(N, dtype=int)
    for (x, y), s in points.items():
        v[int(x, 2) << 5 | int(y, 2)] += s
    return v
def bstr(S, m=5):
    return ''.join('1' if i in S else '0' for i in range(1, m + 1))
A, P, B, Q = {1, 3, 4}, {2, 5}, {1, 2, 5}, {3, 4}
def odd_strings(S):
    return [bstr(set(T)) for k in (1, 3) for T in itertools.combinations(sorted(S), k)]
def uw(S):
    u = {x: 1 for x in odd_strings(S)}
    w = {x: (-1 if x.count('1') == 3 else 1) for x in odd_strings(S)}
    return u, w
uA, wA = uw(A); uB, wB = uw(B)
def tens(f, g):
    return {(x, y): f[x] * g[y] for x in f for y in g}
pP = {bstr({2}): 1, bstr({5}): 1}; pQ = {bstr({3}): 1, bstr({4}): 1}
eA, fB, one = bstr(A), bstr(B), bstr({1, 2, 3, 4, 5})
def coords(x, y):
    al = 1 if x in (eA, one) else 0; be = 1 if x in (bstr({5}), one) else 0
    ga = 1 if y in (fB, one) else 0; de = 1 if y in (bstr({4}), one) else 0
    return al, be, ga, de
X = [bstr({2}), bstr({5}), eA, one]; Y = [bstr({3}), bstr({4}), fB, one]
tp = {(x, y): (-1) ** (lambda a, b, g, d: a + a * b + a * g)(*coords(x, y)) for x in X for y in Y}
tm = {(x, y): (-1) ** (lambda a, b, g, d: a + a * g + g * d)(*coords(x, y)) for x in X for y in Y}
total = np.zeros(N)
for f, c in [(tens(uA, wB), 0.5), (tens(wA, uB), 0.5), (tens(pP, wB), 1), (tens(uA, pQ), 1),
             (tp, 0.5), (tm, 0.5), ({(one, one): 1}, 1)]:
    total = total + c * vec(f)
psi = vec({(bstr({i}), bstr({j})): 1 for i in range(1, 6) for j in range(1, 6)})
print("identity holds exactly:", np.array_equal(total, psi))
