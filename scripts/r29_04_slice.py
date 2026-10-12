#!/usr/bin/env python3
"""Round 29 route 04: slicing costs.  For a stabilizer span V on n qubits and each qubit j,
compute a_max(V), a_max(pi_0 V), a_max(pi_1 V) exactly (sigma_and_amax of r26_04_amax) and the
lower bound a_max(V) - max_c a_max(pi_c V) for the slicing cost c_j(V).
Usage: uv run --with numpy python scripts/r29_04_slice.py NAME   (NAME in V4, V2_4, V2_5, V1V2)"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, GQ, I4  # noqa: E402


def bit(x, j):
    return (x >> j) & 1


def popc(x):
    return bin(x).count("1")


def phase_state(n, f, supp=lambda x: True):
    """f: point -> Z4 exponent; supp: point -> bool."""
    return [(f(x) % 4) if supp(x) else -1 for x in range(1 << n)]


def val(e):
    return GQ(0) if e < 0 else GQ(*I4[e])


def rank_gq(vecs):
    rows = [[val(e) for e in v] for v in vecs]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if not rows[i][c].iszero()), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = rows[r][c].inv()
        rows[r] = [a * iv for a in rows[r]]
        for i in range(len(rows)):
            if i != r and not rows[i][c].iszero():
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def independent_subset(states):
    out = []
    for s in states:
        if all(e < 0 for e in s):
            continue
        if rank_gq(out + [s]) == len(out) + 1:
            out.append(s)
    return out


def slice_state(s, n, j, c):
    """restriction to x_j = c, as a state on n-1 qubits (bit j removed)."""
    out = []
    for y in range(1 << (n - 1)):
        lo = y & ((1 << j) - 1)
        hi = y >> j
        x = lo | (c << j) | (hi << (j + 1))
        out.append(s[x])
    return out


def tensor(s, t, n_s):
    """(s tensor t)(x) with x = x_s | (x_t << n_s)."""
    out = []
    for xt in range(len(t)):
        for xs in range(len(s)):
            a, b = s[xs], t[xt]
            out.append(-1 if (a < 0 or b < 0) else (a + b) % 4)
    return out


def V4():
    q1 = lambda x: bit(x, 0) * bit(x, 1) + bit(x, 0) * bit(x, 2) + bit(x, 1) * bit(x, 2)
    q2 = lambda x: bit(x, 0) + bit(x, 0) * bit(x, 1) + bit(x, 1) * bit(x, 3)
    fs = [lambda x: 0, lambda x: 2 * q1(x), lambda x: 2 * q2(x), lambda x: 2 * (q1(x) + q2(x))]
    return 4, [phase_state(4, f) for f in fs]


def V2(n0):
    odd = lambda x: popc(x) % 2 == 1
    e2 = lambda x: (popc(x) * (popc(x) - 1) // 2) % 2
    return n0, [phase_state(n0, lambda x: 0, odd), phase_state(n0, lambda x: 2 * e2(x), odd)]


def V1():
    return 2, [phase_state(2, lambda x: 0), phase_state(2, lambda x: bit(x, 0) + 2 * bit(x, 1))]


def R3(conv):
    """round 28 route 01 Comp 2.1: {1, (-1)^{x1x2+x3}, i^{u3}, i^{u4}}, tables 02130213, 02110031
    (point order x = 0..7).  conv 'a': x1,x2,x3 = bits 0,1,2; conv 'b': x1,x2,x3 = bits 2,1,0."""
    order = {"a": (0, 1, 2), "b": (2, 1, 0), "c": (0, 2, 1)}[conv]
    b = lambda x, k: bit(x, order[k - 1])
    u3 = [int(c) for c in "02130213"]
    u4 = [int(c) for c in "02110031"]
    return 3, [phase_state(3, lambda x: 0),
               phase_state(3, lambda x: 2 * (b(x, 1) * b(x, 2) + b(x, 3))),
               phase_state(3, lambda x: u3[x]), phase_state(3, lambda x: u4[x])]


def R3x():
    """explicit 3-qubit record found by scripts/r29_04_r3.py 3000 1 (x_k = bit k):
    {1, (-1)^{x0x1+x2}, i^{u3}, i^{u4}}, u3 = 03101201, u4 = 03123021; exps [0,1,2,3], rigid."""
    u3 = [int(c) for c in "03101201"]
    u4 = [int(c) for c in "03123021"]
    return 3, [phase_state(3, lambda x: 0),
               phase_state(3, lambda x: 2 * (bit(x, 0) * bit(x, 1) + bit(x, 2))),
               phase_state(3, lambda x: u3[x]), phase_state(3, lambda x: u4[x])]


def prod(A, B):
    (na, sa), (nb, sb) = A, B
    return na + nb, [tensor(s, t, na) for t in sb for s in sa]


def build(name):
    if name == "V4":
        return V4()
    if name.startswith("V2_"):
        return V2(int(name[3:]))
    if name == "V1":
        return V1()
    if name == "V1V2":
        return prod(V1(), V2(4))
    if name == "V4V1":
        return prod(V4(), V1())
    if name in ("R3a", "R3b", "R3c"):
        return R3(name[2])
    if name == "R3x":
        return R3x()
    if name.startswith("TS"):
        from r29_04_twostrand import two_strand
        return two_strand(int(name[2:]))
    if name == "R3xV1":
        return prod(R3x(), V1())
    if name == "R3xR3x":
        return prod(R3x(), R3x())
    raise ValueError(name)


def report(n, states, label):
    r = sigma_and_amax(states)
    print(label, "n=%d M=%d K=%d |Sigma|=%d exps=%s amax=%s" %
          (n, r["M"], r["K"], r["nsigma"], r["exps"], r["amax"]), flush=True)
    return r["amax"]


def main():
    name = sys.argv[1]
    n, states = build(name)
    a = report(n, states, name)
    if len(sys.argv) > 2 and sys.argv[2] == "noslice":
        return
    for j in range(n):
        vals = []
        for c in (0, 1):
            sl = independent_subset([slice_state(s, n, j, c) for s in states])
            vals.append(report(n - 1, sl, "  qubit %d slice %d:" % (j, c)) if sl else 0)
        print("  qubit %d: max slice amax %d, cost lower bound %d" % (j, max(vals), a - max(vals)))


if __name__ == "__main__":
    main()
