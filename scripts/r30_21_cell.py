#!/usr/bin/env python3
"""Round 30 route 21 (referee of route 15): independent recomputation of S1909.
L_V by my own varpi-saturation (exact Z[i] arithmetic, atom coordinates); inclusion
varpi^e L_V in L_G tested by equal index sums of r26_04_amax.smith_exponents (not route 15's zi.py).
Usage: r30_21_cell.py chain L SEED ZERO   |   r30_21_cell.py tower m"""
import itertools, random, sys
from r26_04_amax import smith_exponents, gmul
from r29_03_halving import build

I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def saturate(cols):
    """cols: independent columns (Gaussian ints). Returns a basis of the saturation in Z[i]^K."""
    B = [list(c) for c in cols]
    M = len(B)
    while True:
        # rows mod varpi over F2: (a+b) mod 2
        mat = [[(B[j][i][0] + B[j][i][1]) & 1 for j in range(M)] for i in range(len(B[0]))]
        ker = None  # find a nonzero a in F2^M with mat a = 0 (Gaussian elimination)
        piv, rows = {}, []
        for i, r in enumerate(mat):
            rows.append(int("".join(map(str, r[::-1])), 2) if M else 0)
        basis = {}  # leading bit -> (row value)
        for r in rows:
            for hb in sorted(basis, reverse=True):
                if r >> hb & 1:
                    r ^= basis[hb]
            if r:
                basis[r.bit_length() - 1] = r
        if len(basis) == M:
            return B
        # reduced echelon to get a kernel vector
        lead = sorted(basis)
        for hb in lead:
            for h2 in lead:
                if h2 != hb and basis[h2] >> hb & 1:
                    basis[h2] ^= basis[hb]
        free = next(j for j in range(M) if j not in basis)
        a = [0] * M
        a[free] = 1
        for hb, r in basis.items():
            if r >> free & 1:
                a[hb] = 1
        w = [(0, 0)] * len(B[0])
        for j in range(M):
            if a[j]:
                w = [(x[0] + y[0], x[1] + y[1]) for x, y in zip(w, B[j])]
        assert all((x + y) % 2 == 0 for x, y in w)
        B[free] = [((x + y) // 2, (y - x) // 2) for x, y in w]  # w / varpi


def incl_exp(LV, G, emax=40):
    base = sum(smith_exponents(G))
    for e in range(emax):
        sc = [[z for z in c] for c in LV]
        for _ in range(e):
            sc = [[gmul((1, 1), z) for z in c] for c in sc]
        if sum(smith_exponents(G + sc)) == base:
            return e
    return None


def atoms(states):
    sig = {}
    for x in range(len(states[0])):
        s = tuple(int(st[x]) for st in states)
        if any(c >= 0 for c in s):
            sig.setdefault(s, len(sig))
    return list(sig)


def run(states, label):
    sigs = atoms(states)
    M = len(states)
    col = lambda f: [f(s) for s in sigs]  # noqa: E731
    B = [col(lambda s, l=l: I4[s[l]] if s[l] >= 0 else (0, 0)) for l in range(M)]
    mu = max(sum(1 for c in s if c >= 0) for s in sigs)
    inter = []
    for k in range(1, mu + 1):
        for T in itertools.combinations(range(M), k):
            if any(all(s[l] >= 0 for l in T) for s in sigs):
                inter.append(T)
    cellT = lambda maxk: [col(lambda s, l=l, T=T: I4[s[l]] if all(s[j] >= 0 for j in T) else (0, 0))  # noqa
                          for T in inter if len(T) <= maxk for l in T]
    LV = saturate(B)
    idx = sum(smith_exponents(B))
    eB = incl_exp(LV, B)
    e2 = incl_exp(LV, B + cellT(2))
    eC = incl_exp(LV, B + cellT(mu))
    print("%s: K=%d atoms M=%d mu=%d N=%d  log index [L_V:L_B]=%d  e_B=%s  e_cell2=%s  e_cell=%s"
          % (label, len(sigs), M, mu, len(inter), idx, eB, e2, eC), flush=True)


def main():
    a = sys.argv[1:]
    if a[0] == "chain":
        L, seed, zero = int(a[1]), int(a[2]), int(a[3])
        rng = random.Random(seed)
        ch = None
        while ch is None:
            ch = build(L + 3, L, rng, bool(zero))
        run(list(ch["states"]), "chain L=%d n=%d" % (L, ch["n"]))
    else:
        m = int(a[1])
        qb = lambda y: ((y & 1) & (y >> 1)) ^ (((y >> 2) & 1) & (y >> 3) & 1)  # noqa: E731
        st = [[2 * (sum(S[j] * qb((x >> 4 * j) & 15) for j in range(m)) % 2) for x in range(1 << 4 * m)]
              for S in itertools.product((0, 1), repeat=m)]
        run(st, "tower m=%d" % m)


if __name__ == "__main__":
    main()
