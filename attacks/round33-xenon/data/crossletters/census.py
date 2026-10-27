"""Census of block-permutation-invariant stabilizer states (2026-10-15).

Setting. Split n qubits into blocks (4+4 or 5+5) and let G = S_{n1} x S_{n2}
permute the qubits inside each block. Every vector of Sym^{n1} (x) Sym^{n2}
is G-invariant, so a stabilizer state lying in a dictionary subspace of
Sym^{n1} (x) Sym^{n2} (V_4 (x) V_4 on 8 qubits, Sym^5 (x) Sym^5 on 10) is a
G-invariant stabilizer state. This script enumerates every stabilizer state
on n qubits that is G-invariant up to a global phase, then filters to the
exactly invariant ones and to the dictionary subspace.

Enumeration. A stabilizer state is i^{phi(y)} on an affine flat x0 + y W of
F_2^n, with phi(y) = l.y + 2 q(y) mod 4 (l in Z_4^k, q an F_2 quadratic
form). The flat is G-invariant iff W is a G-invariant subspace and g x0 - x0
lies in W for every generator g; the invariant subspaces are found by
closing {0} under "add the G-orbit of a vector", as in
research/constructions/cyclic_symmetric.py. On an invariant flat each
generator acts on the coordinates y by an affine map T_g(y) = y A_g + b_g,
and the state is invariant up to the phase i^{c_g} iff
phi(T_g y) = phi(y) + c_g for all y. Reducing mod 2 forces the odd part l0
of l to satisfy l0.(y A_g + b_g) = l0.y + c_g (mod 2), which is checked by
brute force over the 2^k candidates for l0; for each surviving l0 the
remaining unknowns (the F_2 quadratic part and the even part of l, packed
as one F_2 quadratic polynomial psi, plus the even part of each c_g) obey
an F_2-linear system, solved by Gaussian elimination and enumerated over
its null space. Every state is confirmed by to_witness.term_from_vector,
the repository's exact stabilizer test.

Output. results/census_<tag>.json with every state as a witness term plus
flags: exact (c_g = 0 for all g), in_dict (lies in the dictionary subspace),
product (block-1 state tensor block-2 state), and the character otherwise.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/census.py --case 8
    uv run --extra challenge python experiments/crossletters/census.py --case 10
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))

from to_witness import term_from_vector, NotStabilizer  # noqa: E402

RESULTS = os.path.join(HERE, "results")
TOL = 1e-9
W8 = np.exp(1j * np.pi / 4)


# ------------------------------------------------------------- indexing ---
# Basis index x of an n-qubit computational state: qubit j is bit (n-1-j),
# i.e. the string is read most significant bit first (verifier order).

def bit(x, j, n):
    return (x >> (n - 1 - j)) & 1


def weight(x):
    return bin(x).count("1")


def perm_index_table(perm, n):
    """tbl[x] = index of the string with bit j moved to position perm[j]."""
    tbl = np.zeros(1 << n, dtype=np.int64)
    for x in range(1 << n):
        y = 0
        for j in range(n):
            if bit(x, j, n):
                y |= 1 << (n - 1 - perm[j])
        tbl[x] = y
    return tbl


def block_generators(blocks, n):
    """Adjacent transpositions inside each block, as index tables."""
    gens = []
    for blk in blocks:
        for a, b in zip(blk[:-1], blk[1:]):
            perm = list(range(n))
            perm[a], perm[b] = b, a
            gens.append(perm_index_table(perm, n))
    return gens


def group_orbits(gens, n):
    """Orbits of the group on basis indices."""
    size = 1 << n
    seen = np.zeros(size, dtype=bool)
    orbs = []
    for x in range(size):
        if seen[x]:
            continue
        orb, stack = [], [x]
        seen[x] = True
        while stack:
            u = stack.pop()
            orb.append(u)
            for g in gens:
                v = int(g[u])
                if not seen[v]:
                    seen[v] = True
                    stack.append(v)
        orbs.append(sorted(orb))
    return orbs


def vector_orbit(v, gens):
    orb, stack = {v}, [v]
    while stack:
        u = stack.pop()
        for g in gens:
            w = int(g[u])
            if w not in orb:
                orb.add(w)
                stack.append(w)
    return orb


# ------------------------------------------------------ F_2 linear algebra ---

def reduce_basis(vectors):
    """Echelon basis (ints, distinct leading bits) of the span of `vectors`."""
    basis = {}  # leading bit -> vector
    for v in vectors:
        while v:
            lead = v.bit_length() - 1
            if lead in basis:
                v ^= basis[lead]
            else:
                basis[lead] = v
                break
    # Fully reduce so that each basis vector is the unique one with its lead.
    leads = sorted(basis, reverse=True)
    for i, lb in enumerate(leads):
        for lb2 in leads[:i]:
            if (basis[lb2] >> lb) & 1:
                basis[lb2] ^= basis[lb]
    return [basis[lb] for lb in sorted(basis, reverse=True)]


def reduce_vector(x, basis):
    """Canonical representative of x modulo span(basis) (basis reduced)."""
    for b in basis:
        lead = b.bit_length() - 1
        if (x >> lead) & 1:
            x ^= b
    return x


def coords(x, basis):
    """Bitmask over the basis rows expressing x in span(basis), or None."""
    c = 0
    for i, b in enumerate(basis):
        lead = b.bit_length() - 1
        if (x >> lead) & 1:
            x ^= b
            c |= 1 << i
    return c if x == 0 else None


def span_set(basis):
    out = {0}
    for b in basis:
        out |= {s ^ b for s in out}
    return frozenset(out)


def invariant_subspaces(gens, n):
    """Every G-invariant subspace of F_2^n, as reduced bases."""
    reps = sorted(min(vector_orbit(v, gens)) for v in range(1, 1 << n))
    reps = sorted(set(reps))
    found = {(): frozenset([0])}
    frontier = [()]
    while frontier:
        basis = frontier.pop()
        W = found[basis]
        for v in reps:
            if v in W:
                continue
            gens_v = list(W) + sorted(vector_orbit(v, gens))
            b2 = tuple(reduce_basis(gens_v))
            if b2 not in found:
                found[b2] = span_set(list(b2))
                frontier.append(b2)
    return sorted(found, key=lambda b: (len(b), b))


def invariant_cosets(basis, gens, n):
    """Coset representatives x0 (reduced mod W) with g x0 - x0 in W for all g."""
    seen, out = set(), []
    for x0 in range(1 << n):
        r = reduce_vector(x0, basis)
        if r in seen:
            continue
        seen.add(r)
        if all(reduce_vector(int(g[r]), basis) == r for g in gens):
            out.append(r)
    return out


def f2_solve(A, rhs):
    """All solutions of A x = rhs over F_2 (A: rows x cols uint8). Returns
    (particular, nullspace basis) or None if inconsistent."""
    A = np.asarray(A, dtype=np.uint8) % 2
    rhs = np.asarray(rhs, dtype=np.uint8) % 2
    rows, cols = A.shape
    M = np.concatenate([A, rhs[:, None]], axis=1)
    pivots = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.flatnonzero(M[r:, c])
        if nz.size == 0:
            continue
        s = r + int(nz[0])
        if s != r:
            M[[r, s]] = M[[s, r]]
        hit = np.flatnonzero(M[:, c])
        hit = hit[hit != r]
        if hit.size:
            M[hit] ^= M[r]
        pivots.append(c)
        r += 1
    if r < rows and np.any(M[r:, cols]):
        return None
    x = np.zeros(cols, dtype=np.uint8)
    for i, c in enumerate(pivots):
        x[c] = M[i, cols]
    free = [c for c in range(cols) if c not in set(pivots)]
    null = []
    for f in free:
        v = np.zeros(cols, dtype=np.uint8)
        v[f] = 1
        for i, c in enumerate(pivots):
            v[c] = M[i, f]
        null.append(v)
    return x, null


# ------------------------------------------- invariant states on one flat ---

def monomials(k):
    """Column layout of an F_2 quadratic polynomial on F_2^k: y_i, then y_i y_j."""
    ys = np.arange(1 << k, dtype=np.int64)
    cols = [(ys >> i) & 1 for i in range(k)]
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    cols += [((ys >> i) & 1) & ((ys >> j) & 1) for i, j in pairs]
    return np.stack(cols, axis=1).astype(np.uint8) if cols else np.zeros((1 << k, 0), np.uint8)


def flat_states(basis, x0, gens, n):
    """Every stabilizer state on the flat x0 + span(basis) that is invariant
    up to phase under every generator, as (vector, character tuple)."""
    k = len(basis)
    def point(y):
        x = x0
        for i, b in enumerate(basis):
            if (y >> i) & 1:
                x ^= b
        return x

    pts = np.array([point(y) for y in range(1 << k)], dtype=np.int64)
    pos = {int(p): y for y, p in enumerate(pts)}
    T = [np.array([pos[int(g[int(p)])] for p in pts], dtype=np.int64) for g in gens]
    ys = np.arange(1 << k, dtype=np.int64)
    Mon = monomials(k)
    nvar = Mon.shape[1]
    r = len(gens)
    popc = np.array([weight(int(y)) for y in ys], dtype=np.int64)
    out = []
    for l0 in range(1 << k):
        lin = np.array([weight(int(y) & l0) for y in ys], dtype=np.int64)
        # mod-2 invariance of the odd part fixes the odd part of each c_g
        c1 = []
        ok = True
        for Tg in T:
            d = (lin[Tg] - lin) % 2
            if np.any(d != d[0]):
                ok = False
                break
            c1.append(int(d[0]))
        if not ok:
            continue
        A_rows, rhs_rows = [], []
        for gi, Tg in enumerate(T):
            dg = ((lin[Tg] - lin - c1[gi]) // 2) % 2
            A = np.zeros(((1 << k), nvar + r), dtype=np.uint8)
            A[:, :nvar] = Mon[Tg] ^ Mon
            A[:, nvar + gi] = 1
            A_rows.append(A)
            rhs_rows.append(dg.astype(np.uint8))
        sol = f2_solve(np.concatenate(A_rows), np.concatenate(rhs_rows))
        if sol is None:
            continue
        part, null = sol
        for bits in itertools.product((0, 1), repeat=len(null)):
            x = part.copy()
            for bsel, nv in zip(bits, null):
                if bsel:
                    x ^= nv
            psi = (Mon @ x[:nvar].astype(np.int64)) % 2
            phi = (lin + 2 * psi) % 4
            char = tuple((c1[gi] + 2 * int(x[nvar + gi])) % 4 for gi in range(r))
            v = np.zeros(1 << n, dtype=complex)
            v[pts] = 1j ** phi
            out.append((v, char))
    return out


# --------------------------------------------------------- dictionaries ---

def dicke(n, m):
    v = np.zeros(1 << n, dtype=complex)
    for x in range(1 << n):
        if weight(x) == m:
            v[x] = 1
    return v


def letters_v4():
    """The eight stabilizer letters of V_4 (block of four qubits)."""
    w = [dicke(4, m) for m in range(5)]
    S_i = w[0] + 1j * w[4]
    E_m = w[0] - w[2] + w[4]
    O_p = w[1] + w[3]
    O_m = w[1] - w[3]
    out = {"S_i": S_i, "E-": E_m, "O+": O_p, "O-": O_m}
    for name, eta in (("1", 1), ("-1", -1), ("i", 1j), ("-i", -1j)):
        out[f"M_{name}"] = E_m + eta * O_m
    return out


def basis_v4():
    L = letters_v4()
    return [L["S_i"], L["E-"], L["O+"], L["O-"]]


def letters_sym5():
    """The 18 stabilizer letters of Sym^5, in three orthogonal planes."""
    w = [dicke(5, m) for m in range(6)]
    planes = {
        "A": (w[0], w[5], "w0", "w5"),
        "B": (w[0] + w[2] + w[4], w[1] + w[3] + w[5], "E+", "O+"),
        "C": (w[0] - w[2] + w[4], w[1] - w[3] + w[5], "E-", "O-"),
    }
    out = {}
    for pl, (a, b, na, nb) in planes.items():
        out[f"{pl}:{na}"] = a
        out[f"{pl}:{nb}"] = b
        for name, eta in (("1", 1), ("-1", -1), ("i", 1j), ("-i", -1j)):
            out[f"{pl}:{na}+({name}){nb}"] = a + eta * b
    return out


def basis_sym5():
    return [dicke(5, m) for m in range(6)]


def h_target(n):
    """Unnormalized |H>^n = sum_x w^{|x|} |x>."""
    return np.array([W8 ** weight(x) for x in range(1 << n)])


def galois_split(n):
    """E_n and O_n with |H>^n = E_n + w O_n, both Gaussian-integer vectors."""
    E = np.zeros(1 << n, dtype=complex)
    O = np.zeros(1 << n, dtype=complex)
    for x in range(1 << n):
        m = weight(x)
        if m % 2 == 0:
            E[x] = 1j ** (m // 2)
        else:
            O[x] = 1j ** ((m - 1) // 2)
    return E, O


def orthonormal(vectors):
    A = np.column_stack(vectors)
    Q, R = np.linalg.qr(A)
    rank = int(np.sum(np.abs(np.diag(R)) > 1e-9))
    assert rank == A.shape[1], "dictionary basis is dependent"
    return Q


def in_subspace(v, Q):
    res = v - Q @ (Q.conj().T @ v)
    return np.linalg.norm(res) <= 1e-8 * max(1.0, np.linalg.norm(v))


def is_product(v, n1, n2):
    M = v.reshape(1 << n1, 1 << n2)
    s = np.linalg.svd(M, compute_uv=False)
    return s[1] <= 1e-9 * s[0]


def proj_key(v):
    """Projective fingerprint of a vector (first nonzero entry normalized)."""
    nz = np.flatnonzero(np.abs(v) > 1e-9)
    u = v / v[nz[0]]
    return tuple(np.round(u, 6).view(np.float64).tolist())


def bitstring(x, n):
    return "".join(str(bit(x, j, n)) for j in range(n))


# ---------------------------------------------------------------- cases ---

CASES = {
    "8": dict(n=8, blocks=[[0, 1, 2, 3], [4, 5, 6, 7]], n1=4, n2=4),
    "10": dict(n=10, blocks=[[0, 1, 2, 3, 4], [5, 6, 7, 8, 9]], n1=5, n2=5),
}


def dictionary(case):
    if case == "8":
        B = basis_v4()
        letters = letters_v4()
    else:
        B = basis_sym5()
        letters = letters_sym5()
    kron_basis = [np.kron(a, b) for a in B for b in B]
    names, prods = [], []
    for na, a in letters.items():
        for nb, b in letters.items():
            names.append(f"{na} (x) {nb}")
            prods.append(np.kron(a, b))
    return orthonormal(kron_basis), letters, names, prods


def check_single_block_letters(case):
    """Every single-block letter is a stabilizer state and the single-block
    target is in the span of the letters' plane basis."""
    if case == "8":
        letters, n1 = letters_v4(), 4
        B = basis_v4()
        t = h_target(4)
        c, res, *_ = np.linalg.lstsq(np.column_stack(B), t, rcond=None)
        assert np.linalg.norm(np.column_stack(B) @ c - t) < 1e-9
        want = np.array([1 + 1j, -1j, 1j / np.sqrt(2), 1 / np.sqrt(2)])
        ratio = c / want
        assert np.allclose(ratio, ratio[0]), (c, want)
        print(f"  |H>^4 = {ratio[0]:.4f} * [(1+i) S_i - i E- + (i/sqrt2) O+ + (1/sqrt2) O-]")
    else:
        letters, n1 = letters_sym5(), 5
        B = basis_sym5()
        t = h_target(5)
        c, *_ = np.linalg.lstsq(np.column_stack(B), t, rcond=None)
        assert np.linalg.norm(np.column_stack(B) @ c - t) < 1e-9
    for name, v in letters.items():
        try:
            term_from_vector(v, 2, n1)
        except NotStabilizer as exc:
            raise AssertionError(f"letter {name} is not a stabilizer state: {exc}")
    print(f"  all {len(letters)} single-block letters confirmed stabilizer")


def run(case, verbose=True):
    cfg = CASES[case]
    n, blocks, n1, n2 = cfg["n"], cfg["blocks"], cfg["n1"], cfg["n2"]
    t0 = time.time()
    gens = block_generators(blocks, n)
    orbs = group_orbits(gens, n)
    print(f"case {case}: n={n}, blocks={blocks}, {len(gens)} generators, "
          f"{len(orbs)} orbits on basis states")
    check_single_block_letters(case)
    Qd, letters1, prod_names, prods = dictionary(case)
    print(f"  dictionary subspace dim {Qd.shape[1]}, {len(prods)} product letters")

    subs = invariant_subspaces(gens, n)
    t1 = time.time()
    print(f"  {len(subs)} invariant subspaces ({t1 - t0:.1f}s): "
          f"dims {sorted(len(b) for b in subs)}")
    flats = []
    for basis in subs:
        for x0 in invariant_cosets(list(basis), gens, n):
            flats.append((list(basis), x0))
    print(f"  {len(flats)} invariant flats")

    states = []
    seen = set()
    per_k = {}
    for basis, x0 in flats:
        k = len(basis)
        found = flat_states(basis, x0, gens, n)
        for v, char in found:
            key = proj_key(v)
            if key in seen:
                continue
            seen.add(key)
            # Sanity: invariance up to the claimed phase.
            for g, c in zip(gens, char):
                assert np.allclose(v[g], v * (1j ** c)), "invariance check failed"
            try:
                term = term_from_vector(v, 2, n)
            except NotStabilizer as exc:
                raise AssertionError(f"enumerated state fails the stabilizer test: {exc}")
            exact = all(c == 0 for c in char)
            rec = {
                "k": k, "x0": bitstring(x0, n), "W": [bitstring(b, n) for b in basis],
                "term": term, "char": list(char), "exact": exact,
                "in_dict": bool(exact and in_subspace(v, Qd)),
                "product": bool(is_product(v, n1, n2)),
            }
            states.append((v, rec))
            per_k[k] = per_k.get(k, 0) + 1
    t2 = time.time()
    n_exact = sum(r["exact"] for _, r in states)
    n_dict = sum(r["in_dict"] for _, r in states)
    n_dict_prod = sum(r["in_dict"] and r["product"] for _, r in states)
    n_exact_prod = sum(r["exact"] and r["product"] for _, r in states)
    print(f"  {len(states)} G-invariant-up-to-phase stabilizer states ({t2 - t1:.1f}s); "
          f"by k: {dict(sorted(per_k.items()))}")
    print(f"  {n_exact} exactly invariant (in Sym^{n1} (x) Sym^{n2}), of which "
          f"{n_exact_prod} products")
    print(f"  {n_dict} inside the dictionary subspace, of which {n_dict_prod} products "
          f"and {n_dict - n_dict_prod} cross letters")

    # Cross-check 1: every product letter is in the census and flagged in_dict.
    keys = {proj_key(v): i for i, (v, _) in enumerate(states)}
    missing = [nm for nm, p in zip(prod_names, prods) if proj_key(p) not in keys]
    assert not missing, f"product letters missing from the census: {missing[:5]}"
    bad = [nm for nm, p in zip(prod_names, prods)
           if not (states[keys[proj_key(p)]][1]["in_dict"] and states[keys[proj_key(p)]][1]["product"])]
    assert not bad, f"product letters not flagged in_dict/product: {bad[:5]}"
    print(f"  cross-check: all {len(prods)} product letters found and flagged")
    # Record which census entries are the named products.
    for nm, p in zip(prod_names, prods):
        states[keys[proj_key(p)]][1]["product_name"] = nm

    # Cross-check 2: parity projections of products that are stabilizer states.
    zpar = np.array([(-1) ** weight(x) for x in range(1 << n)])
    n_par, n_par_found, n_par_dict = 0, 0, 0
    for nm, p in zip(prod_names, prods):
        for sgn in (1, -1):
            q = p * (1 + sgn * zpar) / 2
            if np.linalg.norm(q) < 1e-9:
                continue
            try:
                term_from_vector(q, 2, n)
            except NotStabilizer:
                continue
            n_par += 1
            kq = proj_key(q)
            if kq in keys:
                n_par_found += 1
                if states[keys[kq]][1]["in_dict"]:
                    n_par_dict += 1
    print(f"  cross-check: {n_par} nonzero parity projections (I +/- Z^n)/2 of products "
          f"are stabilizer states; {n_par_found} found in the census, {n_par_dict} in the dictionary")
    assert n_par == n_par_found

    os.makedirs(RESULTS, exist_ok=True)
    out = {
        "case": case, "n": n, "blocks": blocks, "dict_dim": int(Qd.shape[1]),
        "n_invariant_subspaces": len(subs), "n_invariant_flats": len(flats),
        "n_states_up_to_phase": len(states), "n_exact": n_exact,
        "n_exact_product": n_exact_prod, "n_dict": n_dict, "n_dict_product": n_dict_prod,
        "n_parity_proj_stabilizer": n_par, "n_parity_proj_in_dict": n_par_dict,
        "time_s": round(t2 - t0, 2),
        "states": [r for _, r in states],
    }
    path = os.path.join(RESULTS, f"census_{case}.json")
    with open(path, "w") as f:
        json.dump(out, f)
    print(f"  written {path}")
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", choices=sorted(CASES), required=True)
    a = ap.parse_args(argv[1:])
    run(a.case)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
