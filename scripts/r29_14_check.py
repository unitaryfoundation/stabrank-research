#!/usr/bin/env python3
"""Round 29 route 14 (referee of route 04): independent exact checks of S0681, S0683, S0684,
S0689 and of the round-28 R_3 tables.  Own builders; only sigma_and_amax / is_stabilizer are
reused from scripts/r26_04_amax.py (conventions of S0100: entry -1 off support, k = i^k).
Point x in F_2^n, x_k = bit k of x.
Usage: uv run --with numpy python scripts/r29_14_check.py r3|r28|v4|had|two_reps|two_all"""
import itertools
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, is_stabilizer  # noqa: E402

UNIT = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
G4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def b(x, k):
    return (x >> k) & 1


def table(n, f, supp=lambda x: True):
    return [(f(x) % 4) if supp(x) else -1 for x in range(1 << n)]


def gauss(s):
    """state -> list of Gaussian integers (re, im)."""
    return [(0, 0) if e < 0 else G4[e] for e in s]


def rank(vecs):
    """exact rank over Q(i) of Gaussian-integer vectors (fraction-free elimination)."""
    rows = [list(v) for v in vecs]
    r, ncol = 0, (len(rows[0]) if rows else 0)
    mul = lambda a, c: (a[0] * c[0] - a[1] * c[1], a[0] * c[1] + a[1] * c[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != (0, 0)), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        p = rows[r][c]
        for i in range(len(rows)):
            if i != r and rows[i][c] != (0, 0):
                f = rows[i][c]
                rows[i] = [(mul(p, a)[0] - mul(f, q)[0], mul(p, a)[1] - mul(f, q)[1])
                           for a, q in zip(rows[i], rows[r])]
        r += 1
    return r


def indep(states):
    out = []
    for s in states:
        if any(e >= 0 for e in s) and rank([gauss(t) for t in out + [s]]) == len(out) + 1:
            out.append(s)
    return out


def restrict(s, n, j, c):
    """restriction to x_j = c, re-indexed on n-1 qubits (bit j deleted)."""
    out = []
    for y in range(1 << (n - 1)):
        x = (y & ((1 << j) - 1)) | (c << j) | ((y >> j) << (j + 1))
        out.append(s[x])
    return out


def amax(states):
    r = sigma_and_amax(states)
    return r["amax"], r["exps"], r["nsigma"], r["K"]


def slices(name, n, states):
    a = amax(states)
    print(name, "n=%d M=%d: amax=%s exps=%s |Sigma|=%d K=%d" % ((n, len(states)) + a))
    for j in range(n):
        out = []
        for c in (0, 1):
            sl = indep([restrict(s, n, j, c) for s in states])
            out.append((len(sl),) + (amax(sl)[:3] if sl else (0, [], 0)))
        print("  qubit %d: slice0 dim=%d amax=%s exps=%s |S|=%d ; slice1 dim=%d amax=%s exps=%s"
              " |S|=%d" % ((j,) + out[0] + out[1]), flush=True)
    return a[0]


def R3_card():
    """S0681 (ii): {1, (-1)^{x0x1+x2}, i^{u3}, i^{u4}}, u3 = 03101201, u4 = 03123021."""
    u3, u4 = [int(c) for c in "03101201"], [int(c) for c in "03123021"]
    return [table(3, lambda x: 0), table(3, lambda x: 2 * (b(x, 0) * b(x, 1) + b(x, 2))),
            table(3, lambda x: u3[x]), table(3, lambda x: u4[x])]


def V4():
    q1 = lambda x: b(x, 0) * b(x, 1) + b(x, 0) * b(x, 2) + b(x, 1) * b(x, 2)
    q2 = lambda x: b(x, 0) + b(x, 0) * b(x, 1) + b(x, 1) * b(x, 3)
    return [table(4, f) for f in (lambda x: 0, lambda x: 2 * q1(x), lambda x: 2 * q2(x),
                                  lambda x: 2 * (q1(x) + q2(x)))]


def V1():
    return [table(2, lambda x: 0), table(2, lambda x: b(x, 0) + 2 * b(x, 1))]


def tensor(s, t, ns):
    """(s x t)(x) with x = xs | (xt << ns)."""
    return [-1 if (s[xs] < 0 or t[xt] < 0) else (s[xs] + t[xt]) % 4
            for xt in range(len(t)) for xs in range(len(s))]


def zclose(states, n, j):
    """Z_j-closure V + Z_j V (states and their Z_j images; independent subset)."""
    zs = [[e if e < 0 or not b(x, j) else (e + 2) % 4 for x, e in enumerate(s)] for s in states]
    return indep(states + zs)


def hadamard(states, n, S):
    """unnormalised H_S applied exactly; each image rescaled to unit values (asserted)."""
    out = []
    for s in states:
        v = gauss(s)
        for j in S:
            w = list(v)
            for x in range(1 << n):
                if not b(x, j):
                    p, q = v[x], v[x | (1 << j)]
                    w[x] = (p[0] + q[0], p[1] + q[1])
                    w[x | (1 << j)] = (p[0] - q[0], p[1] - q[1])
            v = w
        c = next(e for e in v if e != (0, 0))
        t = []
        for e in v:
            if e == (0, 0):
                t.append(-1)
                continue
            k = next(k for k in range(4) if (c[0] * G4[k][0] - c[1] * G4[k][1],
                                             c[0] * G4[k][1] + c[1] * G4[k][0]) == e)
            t.append(k)
        supp = [x for x in range(1 << n) if t[x] >= 0]
        assert is_stabilizer(supp, {x: t[x] for x in supp}), "H_S s not a stabilizer state"
        out.append(t)
    return out


def rays(n):
    """all unnormalised stabilizer rays on n qubits (first support value 1)."""
    N, out = 1 << n, []
    for mask in range(1, 1 << N):
        supp = [x for x in range(N) if (mask >> x) & 1]
        if len(supp) & (len(supp) - 1):
            continue
        for vals in itertools.product(range(4), repeat=len(supp) - 1):
            z = dict(zip(supp, (0,) + vals))
            if is_stabilizer(supp, z):
                out.append([z.get(x, -1) for x in range(N)])
    return out


def two(mode):
    st = rays(2)
    print("rays on 2 qubits:", len(st))
    reps = [[0, -1, -1, -1], [0, 0, -1, -1], [0, 0, 0, 0]]
    for M in (2, 3):
        hist, best = {}, None
        pools = ([(r, [s for s in st if s != r]) for r in reps] if mode == "reps"
                 else [(None, st)])
        for r, pool in pools:
            for comb in itertools.combinations(pool, M if r is None else M - 1):
                sts = list(comb) if r is None else [r] + list(comb)
                if rank([gauss(s) for s in sts]) < M:
                    continue
                a = amax(sts)
                hist[a[0]] = hist.get(a[0], 0) + 1
                if best is None or a[0] > best[0][0]:
                    best = (a, sts)
        print("M=%d histogram %s; a deepest: %s" % (M, dict(sorted(hist.items())), best),
              flush=True)


def main():
    mode = sys.argv[1]
    if mode == "r3":
        R = R3_card()
        slices("R3(card S0681)", 3, R)
        print("R3 x V1 (5 qubits):", amax([tensor(s, t, 3) for t in V1() for s in R]))
        for j in range(3):
            W = zclose(R, 3, j)
            print("  Z_%d-closure of R3: dim %d, %s" % (j, len(W), amax(W)))
    elif mode == "v4":
        V = V4()
        slices("V4", 4, V)
        for j in range(4):
            W = zclose(V, 4, j)
            print("  Z_%d-closure of V4: dim %d, %s" % (j, len(W), amax(W)), flush=True)
    elif mode == "had":
        for name, n, V in (("V4", 4, V4()), ("R3", 3, R3_card())):
            for k in range(n + 1):
                for S in itertools.combinations(range(n), k):
                    print(name, "H_S S=%s:" % (S,), amax(hadamard(V, n, S)), flush=True)
    elif mode in ("two_reps", "two_all"):
        two(mode[4:])
    elif mode == "r28":
        r28()


def r28():
    """Round 28 route 01 Comp 2.1: the beam log prints the second state as table 00020222
    (point order), i.e. (-1)^{e2}, e2 = x0x1+x0x2+x1x2, while the text says (-1)^{x1x2+x3}."""
    e2 = table(3, lambda x: 2 * (b(x, 0) * b(x, 1) + b(x, 0) * b(x, 2) + b(x, 1) * b(x, 2)))
    print("table of (-1)^e2 in point order:", "".join(str(e) for e in e2))
    fams = [("02130213", "02110031"), ("02130011", "02110233"), ("01230123", "01210301")]
    for u3, u4 in fams:
        sts = [table(3, lambda x: 0), e2, [int(c) for c in u3], [int(c) for c in u4]]
        print("log family {1,(-1)^e2,%s,%s}:" % (u3, u4), amax(sts))
    u3, u4 = fams[0]
    for name, (i, j, k) in (("x1,x2,x3=bits0,1,2", (0, 1, 2)), ("bits2,1,0", (2, 1, 0)),
                            ("bits0,2,1", (0, 2, 1)), ("bits1,2,0", (1, 2, 0))):
        q = table(3, lambda x: 2 * (b(x, i) * b(x, j) + b(x, k)))
        sts = [table(3, lambda x: 0), q, [int(c) for c in u3], [int(c) for c in u4]]
        print("text reading (-1)^{x1x2+x3} with %s:" % name, amax(sts))
    # the linear map z0 = x0+x2, z1 = x1+x2, z2 = x2 turns e2 into z0 z1 + z2; transport the
    # tables along it and compare with the card's R_3
    A = lambda x: (b(x, 0) ^ b(x, 2)) | ((b(x, 1) ^ b(x, 2)) << 1) | (b(x, 2) << 2)
    inv = {A(x): x for x in range(8)}
    tr = lambda s: [s[inv[z]] for z in range(8)]
    sts = [tr(table(3, lambda x: 0)), tr(e2), tr([int(c) for c in u3]), tr([int(c) for c in u4])]
    print("transported second state:", "".join(map(str, sts[1])), "tables:",
          "".join(map(str, sts[2])), "".join(map(str, sts[3])), amax(sts))


if __name__ == "__main__":
    main()
