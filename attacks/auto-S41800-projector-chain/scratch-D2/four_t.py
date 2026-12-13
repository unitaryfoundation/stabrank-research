# Referee D2: the four-T CCZ gadget of S47907, exact state-vector check.
# Qubits: 0 = x, 1 = y, 2 = w (data, each |+>), 3 = ancilla |+>, 4..7 = T states.
# 32 branches: four injection outcomes and the X-outcome of the ancilla.
import cmath
import itertools
import random

Z8 = cmath.exp(1j * cmath.pi / 4)
N = 8

# phase identity on all inputs
for a in (0, 1):
    for x in (0, 1):
        for y in (0, 1):
            assert a - (a ^ x) - (a ^ y) + (a ^ x ^ y) == (-2 + 4 * a) * x * y
print("phase identity a-(a+x)-(a+y)+(a+x+y) = (-2+4a)xy on all 8 inputs")
# ancilla after H and S is |xy> with no residual phase
for x in (0, 1):
    for y in (0, 1):
        v = [Z8 ** ((-2 + 4 * a) * x * y) / 2 ** 0.5 for a in (0, 1)]
        hv = [(v[0] + v[1]) / 2 ** 0.5, (v[0] - v[1]) / 2 ** 0.5]
        sv = [hv[0], 1j * hv[1]]
        want = [0, 1] if x * y else [1, 0]
        assert all(abs(p - q) < 1e-12 for p, q in zip(sv, want)), (x, y, sv)
print("ancilla becomes |xy> exactly (amplitude 1, no phase)")


def cnot(st, c, t):
    out = [0j] * len(st)
    for i, v in enumerate(st):
        out[i ^ (1 << t) if i >> c & 1 else i] = v
    return out


def ph(st, q, p):
    return [v * p if i >> q & 1 else v for i, v in enumerate(st)]


def had(st, q):
    out = [0j] * len(st)
    r = 2 ** -0.5
    for i, v in enumerate(st):
        if i >> q & 1:
            out[i ^ (1 << q)] += v * r
            out[i] -= v * r
        else:
            out[i] += v * r
            out[i ^ (1 << q)] += v * r
    return out


def cz(st, p, q):
    return [-v if (i >> p & 1) and (i >> q & 1) else v for i, v in enumerate(st)]


def proj(st, q, o):
    return [v if (i >> q & 1) == o else 0j for i, v in enumerate(st)]


def inject(st, tq, mq, o, dagger):
    st = cnot(st, tq, mq)
    st = proj(st, mq, o)
    if o == 1:
        st = ph(st, tq, 1j)
    if dagger:
        st = ph(st, tq, -1j)
    return st


def branch(magic, outs):
    """magic: 16 amplitudes on qubits 4..7; outs: (o1..o4, o5)."""
    st = [0j] * (1 << N)
    for i in range(1 << N):
        st[i] = magic[i >> 4] / 4.0
    st = inject(st, 3, 4, outs[0], False)       # T on a
    st = cnot(st, 0, 3)
    st = inject(st, 3, 5, outs[1], True)        # T^dag on a+x
    st = cnot(st, 1, 3)
    st = inject(st, 3, 6, outs[2], False)       # T on a+x+y
    st = cnot(st, 0, 3)
    st = inject(st, 3, 7, outs[3], True)        # T^dag on a+y
    st = cnot(st, 1, 3)
    st = had(st, 3)
    st = ph(st, 3, 1j)
    st = cz(st, 3, 2)
    st = had(st, 3)
    st = proj(st, 3, outs[4])
    if outs[4] == 1:
        st = cz(st, 0, 1)
    base = (outs[4] << 3) | sum(outs[k] << (4 + k) for k in range(4))
    return [st[base | l] for l in range(8)]


T4 = [Z8 ** bin(i).count("1") / 4.0 for i in range(16)]
ccz = [(-1) ** ((l & 1) * (l >> 1 & 1) * (l >> 2 & 1)) / 8 ** 0.5 for l in range(8)]
tot = 0.0
gam = {}
for outs in itertools.product((0, 1), repeat=5):
    v = branch(T4, outs)
    g = sum(v[l] * ccz[l] for l in range(8))        # ccz real
    res = sum(abs(v[l] - g * ccz[l]) ** 2 for l in range(8))
    assert res < 1e-24, (outs, res)
    gam[outs] = g
    tot += abs(g) ** 2
print("all 32 branches give gamma_b * CCZ|+++>; |gamma_b|^2 values:",
      sorted({round(abs(g) ** 2, 12) for g in gam.values()}), " sum =", round(tot, 12))
assert abs(tot - 1) < 1e-12

# instrument: sum_b K_b^dag K_b = identity on the magic register
cols = []
for e in range(16):
    basis = [1.0 if i == e else 0.0 for i in range(16)]
    col = []
    for outs in itertools.product((0, 1), repeat=5):
        col.extend(branch(basis, outs))
    cols.append(col)
maxdev = 0.0
for e in range(16):
    for f in range(16):
        ip = sum(x.conjugate() * y for x, y in zip(cols[e], cols[f]))
        maxdev = max(maxdev, abs(ip - (1 if e == f else 0)))
print("sum_b K_b^dag K_b = Id on the 4 magic qubits: max deviation", maxdev)
assert maxdev < 1e-12

# branch selection on a random perturbation
random.seed(3)
worst = 0.0
for trial in range(200):
    noise = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(16)]
    nn = sum(abs(x) ** 2 for x in noise) ** 0.5
    delta = random.choice([0.01, 0.3, 0.9, 0.999])
    g = [T4[i] + delta * noise[i] / nn for i in range(16)]
    best = None
    s2 = 0.0
    for outs in itertools.product((0, 1), repeat=5):
        v = branch(g, outs)
        err2 = sum(abs(v[l] - gam[outs] * ccz[l]) ** 2 for l in range(8))
        s2 += err2
        ratio = (err2 ** 0.5) / abs(gam[outs]) / delta
        best = ratio if best is None else min(best, ratio)
    assert abs(s2 - delta ** 2) < 1e-10
    worst = max(worst, best)
print("200 random approximants: sum of squared branch errors = delta^2;"
      " best branch error / delta, worst case:", round(worst, 6))
assert worst <= 1 + 1e-9
print("ALL OK")
