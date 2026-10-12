"""Route 41 (round 29): carries of optimal decompositions of t_{3,j} and their F2 degrees.

For a decomposition t = sum b_l s_l of depth e >= 1 (S0164): g = varpi^e b, J_j = {v(g_l) = j},
W_j = {v(g_l) <= j}, carries c_j = varpi^{-(j+1)} sum_{W_j} g_l s_l (j < e).  Reports, per
decomposition, the depth profile (valuations of the b_l), the support sizes of the terms, and
the F2-degree (ANF) of the shadow cbar_j = c_j mod varpi of every carry and of t itself.
Usage: uv run --with numpy python scripts/r29_41_carries.py FILE.json [MAX]
"""
import sys, json
from fractions import Fraction as Fr

VALS = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)]


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gpow_pi(k):
    z = (Fr(1), Fr(0))
    base = (Fr(1), Fr(1)) if k >= 0 else (Fr(1, 2), Fr(-1, 2))
    for _ in range(abs(k)):
        z = gmul(z, base)
    return z


def vpi(c):
    nrm = c[0] * c[0] + c[1] * c[1]
    if nrm == 0:
        return 10 ** 9
    num, den, v = nrm.numerator, nrm.denominator, 0
    while num % 2 == 0:
        num //= 2; v += 1
    while den % 2 == 0:
        den //= 2; v -= 1
    return v


def mod_pi(z):
    """z in R (odd denominators): residue mod varpi = parity of re+im of the numerator."""
    d = z[0].denominator * z[1].denominator
    a, b = z[0] * d, z[1] * d                     # Gaussian integer, d odd
    assert d % 2 == 1 and a.denominator == 1 and b.denominator == 1, "not integral"
    return int(a + b) % 2


def anf_degree(f, n):
    a = f[:]
    for j in range(n):
        for x in range(1 << n):
            if (x >> j) & 1:
                a[x] ^= a[x ^ (1 << j)]
    return max((bin(x).count("1") for x in range(1 << n) if a[x]), default=-1)


def parse(cs):
    a, b = cs[:-1].rsplit("+", 1)
    return (Fr(a), Fr(b))


def analyse(D):
    st = [[(Fr(VALS[c][0]), Fr(VALS[c][1])) for c in s] for s in D["states"]]
    b = [parse(c) for c in D["coeffs"]]
    N = len(st[0]); n = N.bit_length() - 1
    vs = [vpi(c) for c in b]
    e = max(0, -min(vs))
    g = [gmul(gpow_pi(e), c) for c in b]
    vg = [vpi(c) for c in g]
    out = {"vals": vs, "sizes": [sum(1 for z in s if z != (0, 0)) for s in st], "carry_deg": []}
    for j in range(e):
        W = [l for l in range(len(g)) if vg[l] <= j]
        sc = gpow_pi(-(j + 1))
        cj = []
        for x in range(N):
            z = (Fr(0), Fr(0))
            for l in W:
                w = gmul(g[l], st[l][x]); z = (z[0] + w[0], z[1] + w[1])
            cj.append(mod_pi(gmul(sc, z)))
        out["carry_deg"].append(anf_degree(cj, n))
    return out


if __name__ == "__main__":
    L = json.load(open(sys.argv[1]))
    L = L["rank3"] if isinstance(L, dict) else L
    mx = int(sys.argv[2]) if len(sys.argv) > 2 else len(L)
    prof = {}
    for D in L[:mx]:
        r = analyse(D)
        key = (tuple(sorted(r["vals"])), tuple(r["carry_deg"]))
        prof[key] = prof.get(key, 0) + 1
    for (vals, cd), cnt in sorted(prof.items()):
        print(f"valuations {vals}  carry shadow degrees {cd}  count {cnt}")
