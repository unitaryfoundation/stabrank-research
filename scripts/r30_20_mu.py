"""r30_20_mu.py -- round 30 route 20 (referee of route 16): independent multiplicity check.

Own code; route 08 pickles and the private witness files are used as DATA only.
  r30_20_mu.py pkl LEVEL.pkl N S      S = comma list of weights, e.g. 2 or 0,1,3,4,5
  r30_20_mu.py wit CELL [CELL ...]    witnesses parsed by r29_06_layer (LAPTOP ONLY, numbers only)
Per decomposition: own stabilizer test (affine support, Z4 Moebius degree <= 2, even quadratic
part), exact Gaussian identity, rank (independence), v_varpi = v_2(norm), and m(x), m_W(x).
"""
import sys, os, pickle
from fractions import Fraction
from math import lcm
from collections import Counter
import numpy as np

E4 = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}


def v2(m):
    m, c = abs(m), 0
    while m % 2 == 0:
        m, c = m // 2, c + 1
    return c


def vpi(a, b):              # v_varpi(a+bi) = v_2(a^2+b^2), varpi the unique prime over 2
    return v2(a * a + b * b)


def is_stab(ex, n):
    """ex: dict point -> Z4 exponent on the support."""
    supp = sorted(ex)
    a, basis, span = supp[0], [], {0}
    for p in supp:
        if (p ^ a) not in span:
            basis.append(p ^ a)
            span |= {s ^ p ^ a for s in span}
    if {a ^ s for s in span} != set(supp):
        return False
    d = len(basis)
    c = []
    for y in range(1 << d):
        x = a
        for j in range(d):
            if y >> j & 1:
                x ^= basis[j]
        c.append(ex[x])
    for j in range(d):
        for y in range(1 << d):
            if y >> j & 1:
                c[y] = (c[y] - c[y ^ (1 << j)]) % 4
    for y in range(1 << d):
        w = bin(y).count("1")
        if (w >= 3 and c[y]) or (w == 2 and c[y] % 2):
            return False
    return True


def analyse(n, exps, coeffs, tvec):
    """exps: list of dicts point->Z4; coeffs: list of (re, im) Fractions; tvec: 0/1 target."""
    assert all(is_stab(ex, n) for ex in exps)
    L = lcm(*[c.denominator for z in coeffs for c in z])
    G = [(int(re * L), int(im * L)) for re, im in coeffs]
    acc = [[0, 0] for _ in range(1 << n)]
    for (a, b), ex in zip(G, exps):
        for x, e in ex.items():
            u, w = [(1, 0), (0, 1), (-1, 0), (0, -1)][e]
            acc[x][0] += a * u - b * w
            acc[x][1] += a * w + b * u
    assert all(acc[x] == [L * int(tvec[x]), 0] for x in range(1 << n)), "identity fails"
    A = np.zeros((len(exps), 1 << n), dtype=complex)
    for r, ex in enumerate(exps):
        for x, e in ex.items():
            A[r, x] = 1j ** e
    rank = np.linalg.matrix_rank(A)
    vals = [vpi(a, b) - 2 * v2(L) if (a or b) else 99 for a, b in G]
    S = np.array([[x in ex for x in range(1 << n)] for ex in exps], dtype=np.int64)
    deep = np.array([v < 0 for v in vals])
    m = S.sum(axis=0)
    mW = S[deep].sum(axis=0) if deep.any() else np.zeros(1 << n, dtype=np.int64)
    return dict(M=len(exps), rank=int(rank), e=max([0] + [-v for v in vals]), m=m, mW=mW,
                vals=vals, A=A, S=S)


def gint(z):
    a, b = int(round(z.real)), int(round(z.imag))
    assert abs(z - complex(a, b)) < 1e-9
    return a, b


def summary(r, lay, pc):
    m, mW = r["m"], r["mW"]
    return (r["e"], int(m.max()), int(mW.max()), int(m[lay].max()), int(mW[lay].max()),
            int((mW > 2).sum()))


def run_pkl(fn, n, S):
    lvl = pickle.load(open(fn, "rb"))
    d = None
    for key, val in lvl.items():
        ks = key
        if isinstance(key, tuple) and len(key) == 2 and isinstance(key[0], int):
            if key[0] != n:
                continue
            ks = key[1]
        if frozenset(ks) == S:
            d = val
    pc = np.array([bin(x).count("1") for x in range(1 << n)])
    t = np.isin(pc, sorted(S)).astype(int)
    lay = t == 1
    decs = d.get("decs") or []
    print("n=%d S=%s complete=%s ndecs=%d" % (n, sorted(S), bool(decs), len(decs)))
    hist, rows, tiles = Counter(), [], 0
    for states, Dc, D in decs:
        exps = [{x: E4[gint(s[x])] for x in range(1 << n) if abs(s[x]) > 0.5} for s in states]
        co = [(Fraction(gint(c)[0], D), Fraction(gint(c)[1], D)) for c in Dc]
        r = analyse(n, exps, co, t)
        assert r["rank"] == r["M"], "dependent pieces"
        hist[summary(r, lay, pc)] += 1
        rows.append(r["A"])
        if r["m"].max() == 1:      # multiplicity one: pieces inside the target, coefficient*phase = 1
            assert all(set(ex) <= set(np.nonzero(lay)[0].tolist()) for ex in exps)
            tiles += 1
    print("  (e, mu, mu_W, mu_L, mu_WL, #mW>2) histogram:", dict(sorted(hist.items())))
    print("  mu=1 decompositions (all inside target):", tiles,
          " rank of union of all pieces:", int(np.linalg.matrix_rank(np.vstack(rows))),
          " chi:", decs and len(decs[0][0]))


def run_wit(names):
    import r29_06_layer as R
    for nm in names:
        k, path = R.CELLS[nm]
        path = os.path.join(R.ROOT, path)
        n, terms, coeffs = (R.parse_json if path.endswith(".json") else R.parse_lean)(path)
        exps = []
        for tm in terms:
            s = R.term_vector(n, *tm)
            exps.append({x: int(s[x]) for x in range(1 << n) if s[x] >= 0})
        pc = np.array([bin(x).count("1") for x in range(1 << n)])
        r = analyse(n, exps, coeffs, (pc == k).astype(int))
        lay = pc == k
        sm = summary(r, lay, pc)
        print("%-6s n=%d k=%d M=%d rank=%d (e, mu, mu_W, mu_L, mu_WL, #mW>2)=%s" %
              (nm, n, k, r["M"], r["rank"], sm), " mW hist", dict(Counter(r["mW"].tolist())),
              " weights mW>2:", sorted(pc[r["mW"] > 2].tolist()),
              " deep dims:", sorted(int(r["S"][j].sum()).bit_length() - 1
                                    for j, v in enumerate(r["vals"]) if v < 0))


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if sys.argv[1] == "pkl":
        run_pkl(sys.argv[2], int(sys.argv[3]), frozenset(int(z) for z in sys.argv[4].split(",")))
    else:
        run_wit(sys.argv[2:])
