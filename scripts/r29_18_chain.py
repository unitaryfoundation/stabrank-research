#!/usr/bin/env python3
"""Round 29 route 18 (referee of route 11): independent rebuild of the two-strand chain of S0662
(explicit example, m = L+3 base qubits, level k encoded as the integer k in the top bits) and
check of S0826: atoms (M+1, all flats but N_0), 1_{N_0} = u^0 - 1_{F^0_1} - 1_{F^0_2}, Smith
exponents of {flat atoms, u^0} in atom coordinates (all 0 => L_V inside L_S(V^at)), exps of
L_V/L_B, telescoping target t_L, chi_R(t_L) = 2; optional exact a_max(V) by sigma_and_amax.
Usage: uv run --with numpy python scripts/r29_18_chain.py L seed [amax]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction
from r26_04_amax import atoms_of, is_stabilizer, smith_exponents, sigma_and_amax, I4


def build(L, rng):
    m = L + 3
    rb = max(1, L.bit_length())
    n = m + rb
    P = lambda z, k: z | (k << m)
    zb = lambda z, j: (z >> j) & 1

    def st(pts):  # pts: dict point -> sign (+1/-1)
        a = np.full(1 << n, -1, dtype=np.int64)
        for x, s in pts.items():
            a[x] = 0 if s == 1 else 2
        return a
    Z = range(1 << m)
    F = [[z for z in Z if zb(z, 0) == 0 and zb(z, 2) == 0],
         [z for z in Z if zb(z, 0) == 1 and zb(z, 2) == zb(z, 1)]]
    e = {(k, a): rng.choice((1, -1)) for k in range(1, L + 1) for a in (0, 1)}
    pieces = [st({P(z, 0): 1 for z in Z}),
              st({P(z, 0): (-1) ** ((zb(z, 0) & zb(z, 1)) ^ zb(z, 2)) for z in Z})]
    coef = [Fraction(1, 2 ** (L + 1))] * 2
    T, eps = F, {(0, a): 1 for a in (0, 1)}
    for k in range(1, L + 1):
        c = Fraction((-1) ** k, 2 ** (L + 1 - k))
        for a in (0, 1):  # B^{k-1}_a: F^{k-1}_a = T[a] at level k-1, translate 0, sign e^k_a
            d = {P(z, k - 1): eps[(k - 1, a)] for z in T[a]}
            d.update({P(z, k): e[(k, a)] for z in T[a]})
            pieces.append(st(d)); coef.append(c)
        for a in (0, 1):  # u'^k_a = e^k_a (-1)^{z_{k+2}} on T^k_a x k
            pieces.append(st({P(z, k): e[(k, a)] * (-1) ** zb(z, k + 2) for z in T[a]}))
            coef.append(c)
            eps[(k, a)] = e[(k, a)]
        T = [[z for z in T[a] if zb(z, k + 2) == 0] for a in (0, 1)]  # H^k_a = F^k_a
    tL = np.zeros(1 << n, dtype=np.int64)
    for a in (0, 1):
        for z in T[a]:
            tL[P(z, L)] = e[(L, a)]
    return dict(n=n, m=m, pieces=pieces, coef=coef, tL=tL, F0=F, H_L=T, e=e, P=P)


def val(s, x):
    return 0 if s[x] < 0 else complex(*I4[s[x]])


def check(ch, want_amax):
    pc, n, P = ch["pieces"], ch["n"], ch["P"]
    M = len(pc)
    tot = [sum(c * Fraction(int(round(val(s, x).real))) for c, s in zip(ch["coef"], pc))
           for x in range(1 << n)]
    tele = all(tot[x] == int(ch["tL"][x]) for x in range(1 << n)) or \
        all(tot[x] == -int(ch["tL"][x]) for x in range(1 << n))
    atom, sigs = atoms_of(pc)
    nz = [k for k, sg in enumerate(sigs) if any(c >= 0 for c in sg)]
    pts = {k: [x for x in range(1 << n) if atom[x] == k] for k in nz}
    isflat = {k: is_stabilizer(pts[k], {x: 0 for x in pts[k]}) for k in nz}
    nonflat = [k for k in nz if not isflat[k]]
    N0 = set(P(z, 0) for z in range(1 << ch["m"])) - set(P(z, 0) for F in ch["F0"] for z in F)
    n0ok = len(nonflat) == 1 and set(pts[nonflat[0]]) == N0
    col = lambda f: [(int(f(pts[k][0])), 0) for k in nz]  # atom coordinates (real 0/1 vectors)
    cols = [col(lambda x, k=k: 1 if atom[x] == k else 0) for k in nz if isflat[k]]
    cols.append(col(lambda x: 1 if pc[0][x] >= 0 else 0))  # u^0
    ex_at = smith_exponents(cols)
    pcols = [[I4[pc[l][pts[k][0]]] if pc[l][pts[k][0]] >= 0 else (0, 0) for k in nz] for l in range(M)]
    tLatoms = all(len(set(int(ch["tL"][x]) for x in pts[k])) == 1 for k in nz)
    print("L=%d n=%d M=%d: telescoping sum = +-t_L %s; nonzero atoms %d (M+1=%d); non-flat %d, "
          "= N_0 %s; t_L atom-constant %s" % ((len(pc) - 2) // 4, n, M, tele, len(nz), M + 1,
                                              len(nonflat), n0ok, tLatoms))
    print("   Smith exps of {flat atoms, u^0} in atom coords: %s (rank %d)" % (ex_at, len(ex_at)))
    print("   exps of L_V/L_B: %s" % smith_exponents(pcols))
    Zs = [x for x in range(1 << n) if ch["tL"][x] != 0]
    two = all(is_stabilizer([P(z, (len(pc) - 2) // 4) for z in H], {P(z, (len(pc) - 2) // 4): 0 for z in H})
              for H in ch["H_L"])
    print("   supp t_L flat? %s; t_L = sum of two signed flat states H^L_a: %s" %
          (is_stabilizer(Zs, {x: 0 for x in Zs}), two))
    if want_amax:
        out = sigma_and_amax(pc)
        print("   sigma_and_amax: |Sigma|=%d exps=%s a_max=%s" % (out["nsigma"], out["exps"], out["amax"]))


if __name__ == "__main__":
    L, seed = int(sys.argv[1]), int(sys.argv[2])
    check(build(L, random.Random(seed)), "amax" in sys.argv[3:])
