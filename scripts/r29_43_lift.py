"""Route 43: independent slice-lemma lift (S0373 item 4) of complete optimal-decomposition lists
of t_{3,j} from n = 4 (lists from r29_43_enum.py, both mod 0 and mod 1 computed directly) to
n = 7, plus exact checks of route 41's explicit upper-bound identities at n = 6, 7.
New qubit = top bit: slice x_new = 0 is t^(n)_{3,j}, slice 1 is t^(n)_{3,j-1}.
Usage: uv run --with numpy python scripts/r29_43_lift.py MOD0.json MOD1.json
"""
import sys, json
from fractions import Fraction as Fr
import numpy as np
from r29_43_common import key, normalise, depth

VAL = np.array([0, 1, 1j, -1, -1j])


def tgt(n, j):
    w = np.array([bin(x).count("1") for x in range(1 << n)])
    return (w % 3 == j % 3).astype(complex)


def pc(s):
    a, b = s[:-1].rsplit("+", 1)
    return (Fr(a), Fr(b))


def paulis(u, n):
    xs = np.arange(1 << n)
    SG = np.array([[(-1) ** bin(z & x).count("1") for x in xs] for z in xs])
    out = {}
    for a in range(1 << n):
        M = SG * u[xs ^ a][None, :]
        for v in M:
            for mu in (1, 1j, -1, -1j):
                out[key(mu * v)] = mu * v
    return [np.zeros(1 << n, complex)] + list(out.values())


def lift(D, n, other, base_is_1):
    us, cs = D["u"], D["c"]
    den = 1
    for c in cs:
        den = np.lcm(np.lcm(den, c[0].denominator), c[1].denominator)
    cz = [complex(int(c[0] * den), int(c[1] * den)) for c in cs]
    V = [np.array(paulis(u, n)) for u in us]
    look = {}
    for k, v in enumerate(V[2]):
        look.setdefault(key(cz[2] * v), []).append(k)
    res = []
    for i0, v0 in enumerate(V[0]):
        R = den * other - cz[0] * v0 - cz[1] * V[1]
        for i1 in range(len(V[1])):
            for i2 in look.get(key(R[i1]), []):
                vs = (v0, V[1][i1], V[2][i2])
                full = [np.concatenate([v, u] if base_is_1 else [u, v]) for u, v in zip(us, vs)]
                res.append({"u": full, "c": cs})
    return res


def dkey(D):
    return frozenset(key(normalise(s)) for s in D["u"])


def load(fn):
    B = json.load(open(fn))
    assert B["rank2"] == []
    return [{"u": [VAL[np.array(s)] for s in D["states"]], "c": [pc(c) for c in D["coeffs"]]}
            for D in B["rank3"]]


if __name__ == "__main__":
    lists = {(4, 0): load(sys.argv[1]), (4, 1): load(sys.argv[2])}
    print("base:", {k: len(v) for k, v in lists.items()}, flush=True)
    for n in range(4, 7):
        for j in (0, 1, 2):
            s0, s1 = tgt(n, j), tgt(n, j - 1)
            got = {}
            for side, bk, other in ((0, (n, j), s1), (1, (n, (j - 1) % 3), s0)):
                if bk in lists:
                    got[side] = [L for D in lists[bk] for L in lift(D, n, other, side == 1)]
            if not got:
                print(f"n={n+1} j={j}: no rank-3 slice list"); continue
            ks = {sd: set(map(dkey, L)) for sd, L in got.items()}
            cross = (ks[0] == ks[1]) if len(ks) == 2 else None
            out = next(iter(got.values()))
            T = np.concatenate([s0, s1])
            for D in out:   # exact re-check of every lifted decomposition
                assert all(np.all(np.isin(np.round(u, 9), VAL)) for u in D["u"])
                acc = sum(complex(float(c[0]), float(c[1])) * u for c, u in zip(D["c"], D["u"]))
                assert np.allclose(acc, T)
            ds = sorted(set(depth(D["c"]) for D in out))
            print(f"n={n+1} j={j}: sides {sorted(got)}, {len(out)} lifts ({len(set(map(dkey, out)))}"
                  f" distinct), cross-check {cross}, depths {ds}", flush=True)
            if out:
                lists[(n + 1, j)] = out
    # route 41's explicit upper bounds (Computation 4.3 (b)): exact vector identities
    for n, j, res in ((7, 0, 3), (6, 1, 0)):
        N = 1 << n; xs = np.arange(N); w = np.array([bin(x).count("1") for x in xs])
        par = w % 2; e2 = (w * (w - 1) // 2) % 2
        coset = (par == res % 2).astype(float)
        sgn = 1 if (res % 4) in (0, 1) else -1     # 1/2(1_c + s (-1)^e2 1_c) = 1_{w = res mod 4}
        sieve = 0.5 * (coset + sgn * (-1.0) ** e2 * coset)
        assert np.allclose(sieve, (w % 4 == res).astype(float))
        e = lambda S: np.isin(xs, S).astype(float)
        if n == 7:   # X^7 (W_7 - |0> + |1>) as pieces 1_{e_{2i-1}, e_{2i}}, (1_{e7} - 1_0), |1^7>
            pieces = [e([1, 2]), e([4, 8]), e([16, 32]), e([64]) - e([0]), e([N - 1])]
            rest = sum(p[xs ^ (N - 1)] for p in pieces)
        else:        # W_6 - |0> as 1_{e1,e2} + 1_{e3,e4} + 1_{e5} + (1_{e6} - 1_0)
            pieces = [e([1, 2]), e([4, 8]), e([16]), e([32]) - e([0])]
            rest = sum(pieces)
        assert np.allclose(sieve + rest, tgt(n, j))
        print(f"upper bound identity t^({n})_(3,{j}) = sieve (2 terms) + {len(pieces)} flat pieces: OK")
