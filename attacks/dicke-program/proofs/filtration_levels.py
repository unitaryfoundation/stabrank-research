"""The pi-adic filtration of the exact Dicke decompositions we hold.

For each decomposition delta_{n,k} = sum_i c_i s_i of Appendix A (terms with
entries in {0, +-1, +-i}, coefficients in Q(i) fitted exactly), the script
computes the pi-adic valuation v_i of every coefficient (pi = 1 + i,
v_pi(c) = v_2(|c|^2)), the depth D = -min_i v_i, and, after absorbing the
fourth root of unity of each unit c_i pi^{-v_i} into the term (so that
c_i pi^{D} = pi^{v_i + D} (1 + O(pi^3))), the sets
    A_i = supp s_i,  H_i = {x in A_i : q_i(x) odd},  Q_i = {x in A_i : B_i(x) = 1}
where s_i(x) = i^{q_i(x)} on A_i and q_i = l_i + 2 B_i with l_i, B_i in {0,1}.
It then checks the level relations over F_2, with I_j = {i : v_i + D = j}:
  level 0:  sum_{I_0} 1_{A_i} = [D = 0] delta
  level 1:  sum_{I_0} 1_{H_i} + sum_{I_1} 1_{A_i} = [D = 1] delta
  level 2:  sum_{I_0} (1_{H_i} + 1_{Q_i}) + e_2(1_{A_i} : I_0)
            + sum_{I_1} 1_{H_i} + sum_{I_2} 1_{A_i} = [D = 2] delta,
e_2 being the sum over pairs of intersections, and prints the sets by their
weight profiles.  Exact arithmetic throughout (Fractions).
"""
import os
import sys
from fractions import Fraction
from itertools import combinations

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import conditioning_of_decompositions as cd  # noqa: E402


def v2(q):
    """2-adic valuation of a nonzero rational."""
    q = Fraction(q)
    v = 0
    num, den = q.numerator, q.denominator
    while num % 2 == 0:
        num //= 2
        v += 1
    while den % 2 == 0:
        den //= 2
        v -= 1
    return v


def vpi(a, b):
    """pi-adic valuation of a + b i, a, b rational, not both zero."""
    return v2(a * a + b * b)


def exact_fit(S, target):
    """Solve sum_i c_i S[:, i] = target exactly over Q(i); S Gaussian integer."""
    N, r = S.shape
    P = [[int(round(S[x, i].real)) for i in range(r)] for x in range(N)]
    Q = [[int(round(S[x, i].imag)) for i in range(r)] for x in range(N)]
    rows, rhs = [], []
    for x in range(N):
        rows.append([Fraction(v) for v in P[x]] + [Fraction(-v) for v in Q[x]])
        rhs.append(Fraction(int(round(target[x].real))))
        rows.append([Fraction(v) for v in Q[x]] + [Fraction(v) for v in P[x]])
        rhs.append(Fraction(int(round(target[x].imag))))
    # Gaussian elimination on the augmented system
    M = [row + [b] for row, b in zip(rows, rhs)]
    ncol = 2 * r
    piv = []
    rr = 0
    for c in range(ncol):
        p = next((i for i in range(rr, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rr], M[p] = M[p], M[rr]
        inv = 1 / M[rr][c]
        M[rr] = [x * inv for x in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    assert len(piv) == ncol, "terms are dependent"
    for i in range(rr, len(M)):
        assert M[i][-1] == 0, "inconsistent system"
    sol = [Fraction(0)] * ncol
    for i, c in enumerate(piv):
        sol[c] = M[i][-1]
    return [(sol[i], sol[r + i]) for i in range(r)]


def gauss_unit_mul(z, zeta):
    """(a + b i) * zeta for zeta in {1, i, -1, -i} given as exponent e."""
    a, b = z
    for _ in range(zeta % 4):
        a, b = -b, a
    return (a, b)


def profile(mask, w, n):
    return tuple(int(np.sum(mask & (w == j))) for j in range(n + 1))


def analyze(name, target, terms):
    N = len(target)
    n = int(np.log2(N))
    w = np.array([bin(i).count("1") for i in range(N)])
    S = np.stack(terms, axis=1)
    coef = exact_fit(S, target)
    vals = [vpi(a, b) for a, b in coef]
    D = -min(vals)
    print(f"\n## {name}: r = {len(terms)}, depth D = {D}")
    levels = {}
    sets = []
    for i, ((a, b), v) in enumerate(zip(coef, vals)):
        # unit u = c_i pi^{-v}: find zeta with u zeta^{-1} = 1 mod pi^3
        # compute u exactly: divide by pi^v (pi^{-1} = (1 - i)/2)
        ua, ub = a, b
        if v >= 0:
            for _ in range(v):
                ua, ub = (ua + ub) / 2, (ub - ua) / 2          # (ua + ub i)(1 - i)/2
        else:
            for _ in range(-v):
                ua, ub = ua - ub, ua + ub                      # times (1 + i)
        zeta = None
        for e in range(4):
            ta, tb = gauss_unit_mul((ua, ub), (-e) % 4)        # u * zeta^{-1}
            if (ta - 1, tb) == (0, 0) or vpi(ta - 1, tb) >= 3:
                zeta = e
                break
        assert zeta is not None
        s = terms[i]
        supp = np.abs(s) > 1e-9
        q = np.zeros(N, dtype=int)
        for x in np.flatnonzero(supp):
            z = s[x] * (1j ** zeta)
            q[x] = int(round(np.angle(z) / (np.pi / 2))) % 4
        ell = (q % 2 == 1) & supp
        B = ((q // 2) % 2 == 1) & supp
        lev = v + D
        levels.setdefault(lev, []).append(i)
        sets.append((supp, ell, B))
        print(f"  term {i}: coefficient {a}{'+' if b >= 0 else ''}{b}i, v_pi = {v}, level {lev}, "
              f"zeta = i^{zeta}, dim {int(round(np.log2(supp.sum())))}; profiles A {profile(supp, w, n)}, "
              f"H {profile(ell, w, n)}, Q {profile(B, w, n)}")
    delta = np.abs(target) > 1e-9
    I0, I1, I2 = (levels.get(j, []) for j in (0, 1, 2))
    lev0 = np.zeros(N, dtype=int)
    for i in I0:
        lev0 ^= sets[i][0].astype(int)
    ok0 = np.array_equal(lev0.astype(bool), delta if D == 0 else np.zeros(N, bool))
    lev1 = np.zeros(N, dtype=int)
    for i in I0:
        lev1 ^= sets[i][1].astype(int)
    for i in I1:
        lev1 ^= sets[i][0].astype(int)
    ok1 = np.array_equal(lev1.astype(bool), delta if D == 1 else np.zeros(N, bool))
    lev2 = np.zeros(N, dtype=int)
    for i in I0:
        lev2 ^= sets[i][1].astype(int) ^ sets[i][2].astype(int)
    for i, j in combinations(I0, 2):
        lev2 ^= (sets[i][0] & sets[j][0]).astype(int)
    for i in I1:
        lev2 ^= sets[i][1].astype(int)
    for i in I2:
        lev2 ^= sets[i][0].astype(int)
    ok2 = np.array_equal(lev2.astype(bool), delta if D == 2 else np.zeros(N, bool))
    print(f"  I_0 = {I0}, I_1 = {I1}, I_2 = {I2}")
    print(f"  level 0 relation holds: {ok0}; level 1: {ok1}; level 2: {ok2}"
          + ("" if D <= 2 else " (D > 2: levels 0-2 must vanish)"))
    print(f"  level-2 left side profile {profile(lev2.astype(bool), w, n)}, target profile {profile(delta, w, n)}")
    return D, ok0 and ok1 and ok2


def main():
    out = []
    for name, (target, terms, label) in cd.dicke_decompositions().items():
        D, ok = analyze(name, target, terms)
        out.append((name, D, ok))
    print("\n| decomposition | depth D | level relations verified |")
    print("|---|---|---|")
    for name, D, ok in out:
        print(f"| {name} | {D} | {ok} |")


if __name__ == "__main__":
    main()
