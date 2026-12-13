"""Referee D1: the four-T CCZ gadget of S47907 as an instrument (M = 1).

Qubits: 0,1,2 = data x,y,z (start |+>), 3 = ancilla a (start |+>),
4..7 = magic inputs.  The instrument acts on the magic register (16 dims);
branch label = (o1,o2,o3,o4, ox): four injection outcomes and the X outcome.
Checks: sum_b K_b^dag K_b = 1 on the magic register; K_b T^4 = gamma_b c_1
with |gamma_b|^2 = 1/32; phase identity.  Pure Python.
"""
import cmath
import itertools
import math

NQ = 8
DIM = 1 << NQ
ZETA = cmath.exp(1j * math.pi / 4)
R2 = 1 / math.sqrt(2)


def bit(i, q):
    return (i >> q) & 1


def cnot(v, c, t):
    w = [0j] * DIM
    for i, a in enumerate(v):
        if a:
            w[i ^ (bit(i, c) << t)] += a
    return w


def cz(v, p, q):
    return [-a if bit(i, p) and bit(i, q) else a for i, a in enumerate(v)]


def diag(v, q, ph):
    return [a * ph if bit(i, q) else a for i, a in enumerate(v)]


def had(v, q):
    w = [0j] * DIM
    for i, a in enumerate(v):
        if a:
            j = i ^ (1 << q)
            if bit(i, q):
                w[j] += a * R2
                w[i] -= a * R2
            else:
                w[i] += a * R2
                w[j] += a * R2
    return w


def proj(v, q, o):
    """project qubit q on |o> (unnormalised)."""
    return [a if bit(i, q) == o else 0j for i, a in enumerate(v)]


def inject(v, q, m, o, dagger):
    """T (or T^dagger = S^dagger T) on q from magic qubit m, outcome o."""
    v = cnot(v, q, m)
    v = proj(v, m, o)
    if o:
        v = diag(v, q, 1j)
    if dagger:
        v = diag(v, q, -1j)
    return v


def branch(magic_index, outs, ox):
    # data and ancilla in |+>, magic register in the basis state magic_index
    v = [0j] * DIM
    for low in range(16):
        v[low | (magic_index << 4)] = 0.25
    x, y, z, a = 0, 1, 2, 3
    v = inject(v, a, 4, outs[0], False)          # zeta^(a)
    v = cnot(v, x, a)
    v = inject(v, a, 5, outs[1], True)           # zeta^(-(a+x))
    v = cnot(v, x, a)
    v = cnot(v, y, a)
    v = inject(v, a, 6, outs[2], True)           # zeta^(-(a+y))
    v = cnot(v, x, a)
    v = inject(v, a, 7, outs[3], False)          # zeta^(a+x+y)
    v = cnot(v, x, a)
    v = cnot(v, y, a)
    v = had(v, a)
    v = diag(v, a, 1j)                           # ancilla now |xy>
    v = cz(v, a, z)
    v = had(v, a)
    v = proj(v, a, ox)
    if ox:
        v = cz(v, x, y)
    # read the 3-qubit output: measured qubits sit in fixed basis states
    tail = ox | (outs[0] << 1) | (outs[1] << 2) | (outs[2] << 3) | (outs[3] << 4)
    out = [v[d | (tail << 3)] for d in range(8)]
    rest = sum(abs(v[i]) ** 2 for i in range(DIM) if (i >> 3) != tail)
    assert rest < 1e-24
    return out


# phase identity on all inputs
ok = all(b - (b ^ x) - (b ^ y) + (b ^ x ^ y) == (-2 + 4 * b) * x * y
         for b in (0, 1) for x in (0, 1) for y in (0, 1))
print("phase identity on 8 inputs:", ok)

c1 = [(-1) ** (bit(d, 0) & bit(d, 1) & bit(d, 2)) / math.sqrt(8) for d in range(8)]
tvec = [ZETA ** bin(mi).count("1") / 4 for mi in range(16)]

gram = [[0j] * 16 for _ in range(16)]
worst = 0.0
gsum = 0.0
gset = set()
for outs in itertools.product((0, 1), repeat=4):
    for ox in (0, 1):
        K = [branch(mi, outs, ox) for mi in range(16)]     # K[mi][d]
        for p in range(16):
            for q in range(16):
                gram[p][q] += sum(K[p][d].conjugate() * K[q][d] for d in range(8))
        img = [sum(tvec[mi] * K[mi][d] for mi in range(16)) for d in range(8)]
        gamma = sum(c1[d] * img[d] for d in range(8))
        resid = math.sqrt(sum(abs(img[d] - gamma * c1[d]) ** 2 for d in range(8)))
        worst = max(worst, resid)
        gsum += abs(gamma) ** 2
        gset.add(round(abs(gamma) ** 2, 12))
dev = max(abs(gram[p][q] - (1 if p == q else 0)) for p in range(16) for q in range(16))
print("max |sum_b K_b^dag K_b - 1| entry:", dev)
print("max over 32 branches of |K_b T^4 - gamma_b c_1|:", worst)
print("sum_b |gamma_b|^2:", gsum, " distinct |gamma_b|^2:", sorted(gset), " 1/32 =", 1 / 32)
