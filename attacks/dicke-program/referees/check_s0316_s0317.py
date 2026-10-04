"""Referee checks for ledger cards S0316 and S0317 (see referee-S0316-S0317.md).

Run through the watchdog:
    uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 \
        attacks/dicke-program/referees/check_s0316_s0317.py

Everything is on n <= 4 qubits (1,080 stabilizer states at n = 3, 36,720 at
n = 4).  The dictionary is generated here by closing |0^n> under H, S, CNOT;
it shares no code with the dictionaries of the proof pointers.

Part A (S0316).  For targets phi with a Hermitian Pauli symmetry P, list all
optimal decompositions by exhaustive search over the dictionary and test
P s = +-s on every term.  Also test chi(Pi_Q^eps phi) = chi(phi) for every Q
anticommuting with P, on the n = 3 targets.
Part B (S0317).  Lower bounds 2 and 3 on small weighted instances, after the
CNOT reduction of Note 6e, eq. (reduce), and the gamma |0^m> variant.
"""
import itertools
import sys

import numpy as np

rng = np.random.default_rng(20261003)
TOL = 1e-9


# ---------------------------------------------------------------- dictionary
def gates(n):
    N = 1 << n
    idx = np.arange(N)
    out = []
    for q in range(n):
        bit = 1 << (n - 1 - q)
        out.append(("H", bit))
        out.append(("S", bit))
    for c in range(n):
        for t in range(n):
            if c != t:
                out.append(("CX", (1 << (n - 1 - c), 1 << (n - 1 - t))))
    return idx, out


def apply(g, v, idx):
    kind, arg = g
    if kind == "H":
        lo = v[idx & ~arg]
        hi = v[idx | arg]
        return np.where(idx & arg, lo - hi, lo + hi)
    if kind == "S":
        return np.where(idx & arg, 1j * v, v)
    c, t = arg
    return v[np.where(idx & c, idx ^ t, idx)]


def canon(v):
    k = np.flatnonzero(np.abs(v) > 0.5)[0]
    w = v / v[k]
    return np.round(w.real).astype(np.int8) + 1j * np.round(w.imag).astype(np.int8)


def dictionary(n):
    """All n-qubit stabilizer states, first nonzero entry 1, entries in {0,+-1,+-i}."""
    idx, gs = gates(n)
    v0 = np.zeros(1 << n, dtype=complex)
    v0[0] = 1
    seen = {v0.tobytes(): v0}
    frontier = [v0]
    while frontier:
        new = []
        for v in frontier:
            for g in gs:
                w = canon(apply(g, v, idx))
                key = w.tobytes()
                if key not in seen:
                    seen[key] = w
                    new.append(w)
        frontier = new
    return np.array(list(seen.values()), dtype=complex)


# ---------------------------------------------------------------- Pauli
def pauli(s):
    m = {"I": np.eye(2), "X": np.array([[0, 1], [1, 0]]),
         "Y": np.array([[0, -1j], [1j, 0]]), "Z": np.diag([1, -1])}
    out = np.array([[1.0 + 0j]])
    for ch in s:
        out = np.kron(out, m[ch])
    return out


def all_paulis(n):
    return ["".join(t) for t in itertools.product("IXYZ", repeat=n)]


def is_eigen(P, s):
    w = P @ s
    return np.allclose(w, s, atol=1e-9) or np.allclose(w, -s, atol=1e-9)


# ---------------------------------------------------------------- searches
def in_span(vecs, phi):
    A = np.array(vecs).T
    c, *_ = np.linalg.lstsq(A, phi, rcond=None)
    return np.linalg.norm(A @ c - phi) < 1e-8 * max(1.0, np.linalg.norm(phi))


def is_stab(S, phi):
    b = S.conj() @ phi
    Nn = np.sum(np.abs(S) ** 2, axis=1)
    return bool(np.any(np.abs(np.abs(b) ** 2 - Nn * np.vdot(phi, phi).real) < TOL))


def pairs(S, phi, chunk=256):
    """All i < k with phi in span(s_i, s_k)."""
    M = len(S)
    Nn = np.sum(np.abs(S) ** 2, axis=1)
    b = S.conj() @ phi
    n2 = np.vdot(phi, phi).real
    hits = []
    for a in range(0, M, chunk):
        ii = np.arange(a, min(M, a + chunk))
        G = S.conj() @ S[ii].T                      # G[k, i] = <s_k, s_i>
        num = b[:, None] - G * (b[ii] / Nn[ii])[None, :]
        sk = Nn[:, None] - np.abs(G) ** 2 / Nn[ii][None, :]
        ph = n2 - np.abs(b[ii]) ** 2 / Nn[ii]
        ok = (np.abs(np.abs(num) ** 2 - sk * ph[None, :]) < TOL) & (sk > TOL)
        for k, col in zip(*np.nonzero(ok)):
            i = ii[col]
            if i < k and in_span([S[i], S[k]], phi):
                hits.append((int(i), int(k)))
    return hits


def triples(S, phi):
    """All i < j < k with phi in span(s_i, s_j, s_k) (n = 3 only)."""
    M = len(S)
    Nn = np.sum(np.abs(S) ** 2, axis=1)
    hits = []
    kk, jj = np.meshgrid(np.arange(M), np.arange(M), indexing="ij")
    upper = kk > jj
    for i in range(M):
        si = S[i]
        S1 = S - np.outer(S @ si.conj(), si) / Nn[i]
        p1 = phi - np.vdot(si, phi) * si / Nn[i]
        G = S1.conj() @ S1.T                        # G[k, j] = <s'_k, s'_j>
        b = S1.conj() @ p1
        d = G.diagonal().real.copy()
        good = d > TOL
        dj = np.where(good, d, 1.0)
        num = b[:, None] - G * (b / dj)[None, :]
        sk = d[:, None] - np.abs(G) ** 2 / dj[None, :]
        ph = np.vdot(p1, p1).real - np.abs(b) ** 2 / dj
        ok = (np.abs(np.abs(num) ** 2 - sk * ph[None, :]) < TOL) & (sk > TOL)
        ok &= upper & good[None, :] & (jj > i)
        for k, j in zip(*np.nonzero(ok)):
            if in_span([S[i], S[j], S[k]], phi):
                hits.append((i, int(j), int(k)))
    return hits


def report(name, S, phi, syms, rank):
    """List all rank-term decompositions; test every term against every symmetry."""
    assert not is_stab(S, phi), name
    if rank == 2:
        decs = pairs(S, phi)
    else:
        assert not pairs(S, phi), name + ": chi <= 2"
        decs = triples(S, phi)
    bad = 0
    for dec in decs:
        for t in dec:
            for P in syms:
                if not is_eigen(P, S[t]):
                    bad += 1
    print(f"  {name}: chi = {rank}, optimal decompositions = {len(decs)}, "
          f"(term, symmetry) pairs violating P s = +-s: {bad}", flush=True)
    return len(decs), bad


def eig_states(S, P, lam):
    return np.array([s for s in S if np.allclose(P @ s, lam * s, atol=1e-9)])


def cw(k):
    return rng.normal(size=k) + 1j * rng.normal(size=k)


def basis(n, strings):
    v = np.zeros(1 << n, dtype=complex)
    for s in strings:
        v[int(s, 2)] = 1
    return v


def main():
    total_bad = 0
    S2, S3, S4 = dictionary(2), dictionary(3), dictionary(4)
    print("dictionary sizes", len(S2), len(S3), len(S4), flush=True)
    assert (len(S2), len(S3), len(S4)) == (60, 1080, 36720)

    print("Part A: S0316, complete lists of optimal decompositions")
    # A0: optimality is needed (the card's example).
    v = basis(2, ["11"])
    assert in_span([basis(2, ["00", "11"]), basis(2, ["00"])], v)
    print("  |11> = (|00>+|11>) - |00>: two terms, first is not a Z_1 eigenvector:",
          not is_eigen(pauli("ZI"), basis(2, ["00", "11"])))

    # A1: n = 2, generic vector in each eigenspace of ZZ and of XY.
    for name, lam in (("ZZ", 1), ("ZZ", -1), ("XY", 1), ("XY", -1)):
        P = pauli(name)
        E = eig_states(S2, P, lam)
        phi = cw(2) @ E[rng.choice(len(E), 2, replace=False)]
        _, bad = report(f"n=2 generic in {name} = {lam:+d}", S2, phi, [P], 2)
        total_bad += bad

    # A2: n = 3 rank-2 targets.
    w3 = basis(3, ["100", "010", "001"])
    ZZZ = pauli("ZZZ")
    _, bad = report("W_3, P = ZZZ (-1)", S3, w3, [ZZZ], 2); total_bad += bad
    a = cw(3)
    w3w = a[0] * basis(3, ["100"]) + a[1] * basis(3, ["010"]) + a[2] * basis(3, ["001"])
    # random weights: no two-term decomposition exists, chi = 3 (the three basis vectors)
    _, bad = report("weighted W_3 (random weights), P = ZZZ (-1)", S3, w3w, [ZZZ], 3)
    total_bad += bad
    # A3: n = 3 rank-3 targets planted inside an eigenspace, all triples listed.
    for name, lam in (("ZZZ", -1), ("ZZZ", 1), ("XYZ", -1), ("XXI", 1), ("IIZ", -1), ("YYY", 1)):
        P = pauli(name)
        E = eig_states(S3, P, lam)
        for trial in range(2):
            while True:
                phi = cw(3) @ E[rng.choice(len(E), 3, replace=False)]
                if not is_stab(S3, phi) and not pairs(S3, phi):
                    break
            _, bad = report(f"n=3 planted rank 3 in {name} = {lam:+d}, trial {trial}",
                            S3, phi, [P], 3)
            total_bad += bad
            # first claim of the lemma: chi(Pi_Q^eps phi) = 3 for Q anticommuting with P
            cnt = 0
            for q in all_paulis(3):
                Q = pauli(q)
                if np.allclose(P @ Q, -Q @ P):
                    for eps in (1, -1):
                        proj = (phi + eps * Q @ phi) / 2
                        assert not is_stab(S3, proj) and not pairs(S3, proj), (name, q, eps)
                        cnt += 1
            print(f"    chi(Pi_Q^eps phi) > 2 for all {cnt} pairs (Q, eps), Q anticommuting with P")
    # same first-claim test on W_3 (chi = 2: the projection is not a stabilizer ray)
    cnt = 0
    for q in all_paulis(3):
        Q = pauli(q)
        if np.allclose(ZZZ @ Q, -Q @ ZZZ):
            for eps in (1, -1):
                assert not is_stab(S3, (w3 + eps * Q @ w3) / 2), (q, eps)
                cnt += 1
    print(f"  W_3: Pi_Q^eps W_3 is not a stabilizer ray for all {cnt} pairs (Q, eps)")

    # A4: n = 4 rank-2 targets.
    Z4 = pauli("ZZZZ")
    w4 = basis(4, ["1000", "0100", "0010", "0001"])
    _, bad = report("W_4, P = ZZZZ (-1)", S4, w4, [Z4], 2); total_bad += bad
    psi13 = basis(4, ["1100", "1010", "1001"])
    _, bad = report("psi_{1,3} = |1> W_3, P = Z_L, Z_R", S4, psi13,
                    [pauli("ZIII"), pauli("IZZZ")], 2); total_bad += bad
    d42 = basis(4, ["1100", "1010", "1001", "0110", "0101", "0011"])
    _, bad = report("D^4_2, P = ZZZZ (+1), XXXX (+1)", S4, d42,
                    [Z4, pauli("XXXX")], 2); total_bad += bad
    for name, lam in (("ZZZZ", -1), ("XYZI", -1), ("YYXX", 1)):
        P = pauli(name)
        E = eig_states(S4, P, lam)
        while True:
            phi = cw(2) @ E[rng.choice(len(E), 2, replace=False)]
            if not is_stab(S4, phi):
                break
        _, bad = report(f"n=4 planted rank 2 in {name} = {lam:+d}", S4, phi, [P], 2)
        total_bad += bad

    print("Part B: S0317, small weighted instances")
    # B1: weighted psi_{3,3} reduced to 4 qubits (y_L, y_R in {10, 01, 00}): bound 3.
    lab = ["10", "01", "00"]
    for trial in range(3):
        al = cw(9).reshape(3, 3)
        phi = sum(al[i, j] * basis(4, [lab[i] + lab[j]]) for i in range(3) for j in range(3))
        ok = (not is_stab(S4, phi)) and (not pairs(S4, phi))
        print(f"  weighted psi_(3,3), random weights, trial {trial}: chi >= 3: {ok}")
        assert ok
    phi = sum(basis(4, [lab[i] + lab[j]]) for i in range(3) for j in range(3))
    assert not is_stab(S4, phi) and not pairs(S4, phi)
    print("  psi_(3,3) unweighted: chi >= 3: True")
    # B2: weighted W_5 reduced to 4 qubits (e_1..e_4 and 0000): bound 3.
    for trial in range(3):
        al = cw(5)
        phi = sum(al[i] * basis(4, [s]) for i, s in
                  enumerate(["1000", "0100", "0010", "0001", "0000"]))
        ok = (not is_stab(S4, phi)) and (not pairs(S4, phi))
        print(f"  weighted W_5, random weights, trial {trial}: chi >= 3: {ok}")
        assert ok
    # B3: gamma |0^m> + weighted W_m, m = 3, 4: bound 2 (not a stabilizer ray),
    #     including weights chosen to make the vector as flat as possible.
    for m, Sm in ((3, S3), (4, S4)):
        es = ["".join("1" if i == j else "0" for i in range(m)) for j in range(m)]
        for trial in range(200):
            al = cw(m + 1) if trial else np.ones(m + 1)
            if trial % 2:
                al = rng.choice([1, -1, 1j, -1j], size=m + 1)
            phi = al[m] * basis(m, ["0" * m]) + sum(al[i] * basis(m, [es[i]]) for i in range(m))
            assert not is_stab(Sm, phi), (m, al)
        print(f"  gamma |0^{m}> + sum alpha_i e_i, 200 weightings incl. all unit-phase patterns "
              f"sampled: never a stabilizer ray (chi >= 2)")
    # B4: the bound against the known exact values.
    ceil2 = lambda x: (x + 1) // 2
    known = {(3, 3): 3, (3, 4): 4, (4, 4): 4, (3, 5): 5, (3, 6): 5}
    for b in range(1, 12):
        known[(1, b)] = ceil2(b)
        known[(2, b)] = ceil2(b)
    for (a, b), g in sorted(known.items()):
        assert ceil2(a) + ceil2(b) - 1 <= g, (a, b)
    print("  ceil(a/2) + ceil(b/2) - 1 <= gamma(a,b) at all", len(known), "known cells; tight at",
          sorted(k for k, g in known.items() if ceil2(k[0]) + ceil2(k[1]) - 1 == g and k[1] <= 4))

    print("TOTAL violations of S0316:", total_bad)
    return total_bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
