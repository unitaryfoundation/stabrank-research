"""Numerical checks of the statements of REPORT.md on explicit decompositions of
psi_{3,b} that are larger than the enumerated cells: the block decomposition of
psi_{3,3l} (2l + ceil(l/2) terms), the pairing (product) decomposition (2 ceil(b/2)
terms), and an entangled variant of the pairing decomposition (terms
|e_1 f_j> + |e_2 f_j'>, without L-local X symmetry). For each: exact identity, the
partition of the terms into T_pt, T_X, T_E, the row count, inequalities (i), (ii),
(iii) of Theorem 5, the pigeonhole bound of Proposition 4 against the true maximum
number of terms annihilated by an L-local projection, and the cap of Proposition 1
against the true drop of every L-local projection with nonzero X-part.
Largest array: 2^15 x 10 complex128 = 5 MiB.
"""
import itertools, math, json, os
import numpy as np

PC = np.array([bin(k).count("1") for k in range(1 << 15)])


def ket(n, x):
    v = np.zeros(1 << n, complex); v[x] = 1
    return v


def psi(b):
    n = 3 + b
    v = np.zeros(1 << n, complex)
    for i in range(3):
        for j in range(b):
            v[(1 << i) | (1 << (3 + j))] = 1
    return v


def odd3():
    u = np.zeros(8, complex); w = np.zeros(8, complex); p = np.zeros(8, complex)
    for x in (1, 2, 4):
        u[x] = 1; w[x] = 1
    u[7] = 1; w[7] = -1; p[7] = 1
    return u, w, p


def embed_R(vec, cols, b):
    """Vector on len(cols) qubits -> b qubits of R, zeros elsewhere."""
    out = np.zeros(1 << b, complex)
    for x in range(len(vec)):
        if vec[x] != 0:
            y = sum(((x >> t) & 1) << c for t, c in enumerate(cols))
            out[y] = vec[x]
    return out


def block(l):
    b = 3 * l
    u, w, p = odd3()
    terms = []
    for j in range(l):
        cols = [3 * j, 3 * j + 1, 3 * j + 2]
        terms.append(0.5 * np.kron(embed_R(u, cols, b), u))
        terms.append(0.5 * np.kron(embed_R(w, cols, b), w))
    # |111> (x) sum_j |111 on block j>: pair the blocks
    for j in range(0, l, 2):
        r = embed_R(p, [3 * j, 3 * j + 1, 3 * j + 2], b)
        if j + 1 < l:
            r = r + embed_R(p, [3 * j + 3, 3 * j + 4, 3 * j + 5], b)
        terms.append(-np.kron(r, p))
    return b, terms


def pairing(b, entangled=False):
    e = [ket(3, 1 << i) for i in range(3)]
    f = [ket(b, 1 << j) for j in range(b)]
    terms = []
    for j in range(0, b, 2):
        r = f[j] + (f[j + 1] if j + 1 < b else 0)
        terms.append(np.kron(r, e[2]))
        if entangled and j + 1 < b:
            terms.append(np.kron(f[j], e[0]) + np.kron(f[j + 1], e[1]))
            terms.append(np.kron(f[j + 1], e[0]) + np.kron(f[j], e[1]))
        else:
            terms.append(np.kron(r, e[0] + e[1]))
    return b, terms


def L_local_classes():
    """Representatives (u, v) of the 12 classes of L-local Paulis with u != 0 of even
    weight, modulo Z_L (v and v + 111)."""
    out = []
    for u in (3, 5, 6):
        for v in (0, 1, 2, 4):
            out.append((u, v))
    return out


def analyse(name, b, terms):
    n = 3 + b
    N = 1 << n
    x = np.arange(N)
    assert np.max(np.abs(sum(terms) - psi(b))) < 1e-12
    M = np.stack(terms, axis=1)
    r = M.shape[1]
    assert np.linalg.matrix_rank(M, tol=1e-9) == r
    B = math.ceil(b / 2)
    # classification
    kills = {}
    Lpts, inX = [], []
    for k in range(r):
        supp = np.flatnonzero(np.abs(M[:, k]) > 1e-12)
        Lpts.append(len(set(int(s) & 7 for s in supp)))
        hasX = False
        for (u, v) in L_local_classes():
            w = (1j) ** (PC[u & v] % 4) * (1 - 2 * (PC[x & v] & 1)) * M[x ^ u, k]
            lam = w[supp[0]] / M[supp[0], k]
            if np.max(np.abs(w - lam * M[:, k])) < 1e-9:
                hasX = True
                eta = int(round(lam.real))
                assert abs(lam - eta) < 1e-9 and eta in (1, -1)
                kills.setdefault((u, v, -eta), []).append(k)
        inX.append(hasX)
    nx = sum(inX)
    npt = sum(c == 1 for c in Lpts)
    ny = r - nx - npt
    assert all(not (inX[k] and Lpts[k] == 1) for k in range(r))
    # rows
    rows = []
    for i in range(3):
        rows.append(sum(1 for k in range(r) if np.max(np.abs(M[(x & 7) == (1 << i), k])) > 1e-12))
    assert min(rows) >= B, "row count violated"
    # (i), (ii), (iii)
    assert r >= 3 * B - 2 * (nx + ny)
    assert r >= B + math.ceil(nx / 24)
    assert 49 * r >= 51 * B - 2 * ny
    # pigeonhole and Proposition 1 over the L-local projections
    maxkill = max((len(v) for v in kills.values()), default=0)
    assert maxkill >= math.ceil(nx / 24)
    maxdrop = 0
    for (u, v) in L_local_classes():
        QM = ((1j) ** (PC[u & v] % 4) * (1 - 2 * (PC[x & v] & 1)))[:, None] * M[x ^ u, :]
        for eps in (1, -1):
            drop = r - np.linalg.matrix_rank((M + eps * QM) / 2, tol=1e-9)
            assert drop <= r - B, "Proposition 1 violated"
            maxdrop = max(maxdrop, int(drop))
    rec = {"family": name, "b": b, "terms": r, "ceil_b_2": B, "T_pt": npt, "T_X": nx, "T_E": ny, "rows": rows,
           "max_L_local_kill": maxkill, "pigeonhole_bound": math.ceil(nx / 24), "max_L_local_drop": maxdrop,
           "cap_terms_minus_ceil_b_2": r - B, "bound_iii": (51 * B - 2 * ny) / 49}
    print(rec, flush=True)
    return rec


if __name__ == "__main__":
    out = []
    for l in (1, 2, 3, 4):
        out.append(analyse("block", *block(l)))
    for b in (2, 3, 4, 5, 6, 8, 10):
        out.append(analyse("pairing", *pairing(b)))
    for b in (2, 4, 6, 8):
        out.append(analyse("pairing, entangled variant", *pairing(b, True)))
    # the differences Delta_R(3, b) = gamma(3, b) - gamma(3, b - 2) at the known cells
    g3 = {1: 2, 2: 2, 3: 3, 4: 4, 5: 5, 6: 5}
    dR = {b: g3[b] - g3[b - 2] for b in (3, 4, 5, 6)}
    dL = {b: g3[b] - math.ceil(b / 2) for b in (3, 4, 5, 6)}
    assert all(v in (1, 2) for v in dR.values())
    print("Delta_R(3,b):", dR, " Delta_L(3,b):", dL)
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump({"families": out, "Delta_R": dR, "Delta_L": dL}, open(os.path.join(here, "check_props.json"), "w"), indent=1)
    print("all checks passed; written check_props.json")
