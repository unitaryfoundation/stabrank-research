"""Exhaustive search over one-loss postselected images.

Canonical form (REPORT.md, Lemma 1): every postselected map, on a fixed
input psi, agrees up to a Clifford unitary, a nonzero scalar and a fixed
stabilizer tensor factor with a stabilizer-code projector Pi_G psi, where
G is an abelian group of signed Pauli operators commuting with Stab(psi)
and meeting +-Stab(psi) only in the identity.  The nullity drops by at
least rank(G).  So an output of nullity nu(psi) - 1 is, up to Clifford
equivalence and stabilizer factors, (1 + eps Q) psi / 2 for one signed
Hermitian Pauli Q commuting with Stab(psi).

A Clifford equivalence preserves the Pauli spectrum {|<P>|^2 : P}, and
tensoring with a stabilizer state on r qubits repeats every value 2^r
times and adds zeros.  This script compares spectra as multisets, which
is a necessary condition; any hit would then need an explicit Clifford.

Run: nice -n 19 env OMP_NUM_THREADS=2 uv run --with numpy python one_loss_search.py
"""
import itertools
import os
import sys
import time

import numpy as np

W8 = np.exp(1j * np.pi / 4)


def popcount_table(n):
    return np.array([bin(x).count("1") for x in range(1 << n)])


def walsh(n):
    xs = np.arange(1 << n)
    return (-1.0) ** popcount_table(n)[xs[:, None] & xs[None, :]]


def xor_table(n):
    xs = np.arange(1 << n)
    return xs[:, None] ^ xs[None, :]


def spectrum(phi, n, Wm, XT, PC):
    """Sorted multiset of |<phi|X^a Z^b|phi>|^2 over all a, b, phi unit."""
    U = np.conj(phi)[None, :] * phi[XT]  # U[a, x] = conj(phi(x)) phi(x^a)
    S = np.abs(U @ Wm) ** 2  # S[a, b]
    return np.sort(S.ravel())


def apply_pauli(psi, a, b, n, PC):
    """X^a Z^b psi as a function: (X^a Z^b psi)(x) = (-1)^{b.(x+a)} psi(x+a)."""
    xs = np.arange(1 << n)
    out = psi[xs ^ a] * ((-1.0) ** PC[b & (xs ^ a)])
    return out


def hermitian_phase(a, b, PC):
    # X^a Z^b squares to (-1)^{a.b}; multiply by i^{a.b} to make it Hermitian.
    return 1j ** PC[a & b]


def kron_all(vs):
    out = np.array([1.0 + 0j])
    for v in vs:
        out = np.kron(out, v)
    return out


T1 = np.array([1.0, W8]) / np.sqrt(2)
K0 = np.array([1.0, 0.0])
PLUS = np.array([1.0, 1.0]) / np.sqrt(2)


def dicke(n, k):
    v = np.zeros(1 << n)
    for x in range(1 << n):
        if bin(x).count("1") == k:
            v[x] = 1.0
    return v


def ccz():
    v = np.ones(8)
    v[7] = -1.0
    return v / np.sqrt(8)


def normalize(v):
    return v / np.linalg.norm(v)


def target_spectrum(j, r, cache={}):
    key = (j, r)
    if key not in cache:
        n = j + r
        phi = kron_all([T1] * j + [K0] * r)
        cache[key] = spectrum(phi, n, walsh(n), xor_table(n), popcount_table(n))
    return cache[key]


def stabilizer_group_generators(psi, n, PC, tol=1e-9):
    """All (a, b, phase) with X^a Z^b psi = phase psi, phase a 4th root of unity."""
    gens = []
    nrm = np.vdot(psi, psi)
    for a in range(1 << n):
        for b in range(1 << n):
            v = apply_pauli(psi, a, b, n, PC)
            ov = np.vdot(psi, v) / nrm
            if abs(abs(ov) - 1) < tol and np.linalg.norm(v - ov * psi) < tol:
                gens.append((a, b, ov))
    return gens


def commutes(a1, b1, a2, b2, PC):
    return (PC[a1 & b2] + PC[a2 & b1]) % 2 == 0


def one_loss_search(psi, n, j, r, label, restrict=None, report_hits=5):
    """Search eps, Q with (1 + eps Q) psi / 2 having the spectrum of T^j x stab_r."""
    psi = normalize(psi)
    PC = popcount_table(n)
    Wm = walsh(n)
    XT = xor_table(n)
    stab = stabilizer_group_generators(psi, n, PC)
    stab_ab = {(a, b) for (a, b, _) in stab}
    tgt = target_spectrum(j, r)
    assert j + r == n, (j, r, n)
    t0 = time.time()
    tried = 0
    hits = []
    for a in range(1 << n):
        for b in range(1 << n):
            if (a, b) in stab_ab:
                continue
            if not all(commutes(a, b, sa, sb, PC) for (sa, sb, _) in stab):
                continue
            if restrict is not None and not restrict(a, b):
                continue
            Qpsi = hermitian_phase(a, b, PC) * apply_pauli(psi, a, b, n, PC)
            for eps in (1.0, -1.0):
                phi = (psi + eps * Qpsi) / 2
                nr = np.linalg.norm(phi)
                if nr < 1e-9:
                    continue
                phi = phi / nr
                tried += 1
                sp = spectrum(phi, n, Wm, XT, PC)
                if np.max(np.abs(sp - tgt)) < 1e-7:
                    hits.append((a, b, eps, nr * nr))
    dt = time.time() - t0
    print(f"[{label}] n={n} target T^{j} x stab_{r}: {tried} candidate projections, "
          f"{len(hits)} spectrum matches, {dt:.1f}s")
    for h in hits[:report_hits]:
        a, b, eps, p = h
        print(f"    a={a:0{n}b} b={b:0{n}b} eps={eps:+.0f} acceptance={p:.4f}")
    sys.stdout.flush()
    return hits


def lossless_compare(psi, n, j, r, label):
    psi = normalize(psi)
    PC = popcount_table(n)
    sp = spectrum(psi, n, walsh(n), xor_table(n), PC)
    tgt = target_spectrum(j, r)
    same = np.max(np.abs(sp - tgt)) < 1e-7
    stab = stabilizer_group_generators(psi, n, PC)
    nu = n - int(round(np.log2(len(stab))))
    print(f"[{label}] n={n} nullity={nu}; spectrum equals T^{j} x stab_{r}: {same}")
    nz = sp[sp > 1e-9]
    vals, counts = np.unique(np.round(nz, 6), return_counts=True)
    print("    nonzero spectrum values (value: multiplicity):",
          ", ".join(f"{v:g}: {c}" for v, c in zip(vals, counts)))
    sys.stdout.flush()
    return same


def two_loss_search(psi, n, j, r, label, max_pairs=None):
    """Pairs of commuting Paulis; output nullity nu - 2 (or less)."""
    psi = normalize(psi)
    PC = popcount_table(n)
    Wm = walsh(n)
    XT = xor_table(n)
    stab = stabilizer_group_generators(psi, n, PC)
    stab_ab = {(a, b) for (a, b, _) in stab}
    tgt = target_spectrum(j, r)
    cands = [(a, b) for a in range(1 << n) for b in range(1 << n)
             if (a, b) not in stab_ab and (a, b) != (0, 0)
             and all(commutes(a, b, sa, sb, PC) for (sa, sb, _) in stab)]
    t0 = time.time()
    tried = 0
    hits = []
    Q1cache = {}
    for i, (a1, b1) in enumerate(cands):
        Q1 = hermitian_phase(a1, b1, PC) * apply_pauli(psi, a1, b1, n, PC)
        for (a2, b2) in cands[i + 1:]:
            if not commutes(a1, b1, a2, b2, PC):
                continue
            if (a1 ^ a2, b1 ^ b2) in stab_ab:
                continue
            Q2 = hermitian_phase(a2, b2, PC) * apply_pauli(psi, a2, b2, n, PC)
            for e1 in (1.0, -1.0):
                phi1 = (psi + e1 * Q1) / 2
                if np.linalg.norm(phi1) < 1e-9:
                    continue
                Q2phi1 = hermitian_phase(a2, b2, PC) * apply_pauli(phi1, a2, b2, n, PC)
                for e2 in (1.0, -1.0):
                    phi = (phi1 + e2 * Q2phi1) / 2
                    nr = np.linalg.norm(phi)
                    if nr < 1e-9:
                        continue
                    phi = phi / nr
                    tried += 1
                    sp = spectrum(phi, n, Wm, XT, PC)
                    if np.max(np.abs(sp - tgt)) < 1e-7:
                        hits.append((a1, b1, e1, a2, b2, e2, nr * nr))
        if max_pairs and tried > max_pairs:
            break
    dt = time.time() - t0
    print(f"[{label}] n={n} target T^{j} x stab_{r}: {tried} candidate rank-2 projections, "
          f"{len(hits)} spectrum matches, {dt:.1f}s")
    for h in hits[:5]:
        a1, b1, e1, a2, b2, e2, p = h
        print(f"    Q1=({a1:0{n}b},{b1:0{n}b},{e1:+.0f}) Q2=({a2:0{n}b},{b2:0{n}b},{e2:+.0f}) acc={p:.4f}")
    sys.stdout.flush()
    return hits


def generic_one_loss(psi, n, tgt, label, report_hits=3):
    psi = normalize(psi)
    PC = popcount_table(n)
    Wm, XT = walsh(n), xor_table(n)
    stab = stabilizer_group_generators(psi, n, PC)
    stab_ab = {(a, b) for (a, b, _) in stab}
    t0 = time.time()
    tried = 0
    hits = []
    for a in range(1 << n):
        for b in range(1 << n):
            if (a, b) in stab_ab:
                continue
            if not all(commutes(a, b, sa, sb, PC) for (sa, sb, _) in stab):
                continue
            Qpsi = hermitian_phase(a, b, PC) * apply_pauli(psi, a, b, n, PC)
            for eps in (1.0, -1.0):
                phi = (psi + eps * Qpsi) / 2
                nr = np.linalg.norm(phi)
                if nr < 1e-9:
                    continue
                tried += 1
                sp = spectrum(phi / nr, n, Wm, XT, PC)
                if np.max(np.abs(sp - tgt)) < 1e-7:
                    hits.append((a, b, eps, nr * nr))
    print(f"[{label}] n={n}: {tried} candidate projections, {len(hits)} spectrum matches, "
          f"{time.time() - t0:.1f}s")
    for a, b, eps, p in hits[:report_hits]:
        print(f"    a={a:0{n}b} b={b:0{n}b} eps={eps:+.0f} acceptance={p:.4f}")
    sys.stdout.flush()
    return hits


def generic_two_loss(psi, n, tgt, label, report_hits=3):
    psi = normalize(psi)
    PC = popcount_table(n)
    Wm, XT = walsh(n), xor_table(n)
    stab = stabilizer_group_generators(psi, n, PC)
    stab_ab = {(a, b) for (a, b, _) in stab}
    cands = [(a, b) for a in range(1 << n) for b in range(1 << n)
             if (a, b) not in stab_ab
             and all(commutes(a, b, sa, sb, PC) for (sa, sb, _) in stab)]
    t0 = time.time()
    tried = 0
    hits = []
    for i, (a1, b1) in enumerate(cands):
        Q1 = hermitian_phase(a1, b1, PC) * apply_pauli(psi, a1, b1, n, PC)
        for (a2, b2) in cands[i + 1:]:
            if not commutes(a1, b1, a2, b2, PC):
                continue
            if (a1 ^ a2, b1 ^ b2) in stab_ab:
                continue
            for e1 in (1.0, -1.0):
                phi1 = (psi + e1 * Q1) / 2
                if np.linalg.norm(phi1) < 1e-9:
                    continue
                Q2phi1 = hermitian_phase(a2, b2, PC) * apply_pauli(phi1, a2, b2, n, PC)
                for e2 in (1.0, -1.0):
                    phi = (phi1 + e2 * Q2phi1) / 2
                    nr = np.linalg.norm(phi)
                    if nr < 1e-9:
                        continue
                    tried += 1
                    sp = spectrum(phi / nr, n, Wm, XT, PC)
                    if np.max(np.abs(sp - tgt)) < 1e-7:
                        hits.append((a1, b1, e1, a2, b2, e2, nr * nr))
    print(f"[{label}] n={n}: {tried} candidate rank-2 projections, {len(hits)} spectrum matches, "
          f"{time.time() - t0:.0f}s")
    for a1, b1, e1, a2, b2, e2, p in hits[:report_hits]:
        print(f"    Q1=({a1:0{n}b},{b1:0{n}b},{e1:+.0f}) Q2=({a2:0{n}b},{b2:0{n}b},{e2:+.0f}) acc={p:.4f}")
    sys.stdout.flush()
    return hits


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    w6 = dicke(6, 1) - dicke(6, 5)
    C = ccz()

    if which in ("all", "sanity"):
        # Known conversions must be found.
        one_loss_search(np.kron(C, T1), 4, 3, 1, "sanity CCZ x T -> T^3 x stab_1")
        # w6 -> CCZ x stab: compare spectrum with CCZ x stab_3 instead of T^j.
        psi = normalize(w6)
        PC = popcount_table(6)
        Wm, XT = walsh(6), xor_table(6)
        tgt = spectrum(kron_all([C, K0, K0, K0]), 6, Wm, XT, PC)
        found = 0
        for a in range(64):
            for b in range(64):
                if PC[a] % 2 or PC[b] % 2:
                    continue
                if (a, b) in ((0, 0), (63, 0), (0, 63), (63, 63)):
                    continue
                Qpsi = hermitian_phase(a, b, PC) * apply_pauli(psi, a, b, 6, PC)
                for eps in (1.0, -1.0):
                    phi = (psi + eps * Qpsi) / 2
                    if np.linalg.norm(phi) < 1e-9:
                        continue
                    sp = spectrum(normalize(phi), 6, Wm, XT, PC)
                    if np.max(np.abs(sp - tgt)) < 1e-7:
                        found += 1
        print(f"[sanity w6 -> CCZ x stab_3] one-loss spectrum matches: {found}")
        # T^4 -> CCZ x stab_1 (the four-T postselected Toffoli).
        psi = kron_all([T1] * 4)
        PC = popcount_table(4)
        Wm, XT = walsh(4), xor_table(4)
        tgt = spectrum(kron_all([C, K0]), 4, Wm, XT, PC)
        found = 0
        for a in range(16):
            for b in range(16):
                if (a, b) == (0, 0):
                    continue
                Qpsi = hermitian_phase(a, b, PC) * apply_pauli(psi, a, b, 4, PC)
                for eps in (1.0, -1.0):
                    phi = (psi + eps * Qpsi) / 2
                    if np.linalg.norm(phi) < 1e-9:
                        continue
                    sp = spectrum(normalize(phi), 4, Wm, XT, PC)
                    if np.max(np.abs(sp - tgt)) < 1e-7:
                        found += 1
        print(f"[sanity T^4 -> CCZ x stab_1] one-loss spectrum matches: {found}")
        sys.stdout.flush()

    if which in ("all", "lossless"):
        lossless_compare(np.kron(w6, T1), 7, 5, 2, "lossless w6 x T vs T^5 x stab_2")
        lossless_compare(np.kron(np.kron(w6, T1), T1), 8, 6, 2, "lossless w6 x T^2 vs T^6 x stab_2")
        lossless_compare(np.kron(C, T1), 4, 4, 0, "lossless CCZ x T vs T^4")
        lossless_compare(kron_all([T1] * 3), 3, 3, 0, "T^3 spectrum")
        lossless_compare(C, 3, 3, 0, "CCZ vs T^3")
        lossless_compare(w6, 6, 4, 2, "w6 vs T^4 x stab_2")

    if which in ("all", "w6"):
        one_loss_search(np.kron(w6, T1), 7, 4, 3, "w6 x T -> T^4 x stab_3")
        one_loss_search(kron_all([w6, T1, T1]), 8, 5, 3, "w6 x T^2 -> T^5 x stab_3")

    if which in ("all", "ccz2"):
        one_loss_search(kron_all([C, C, T1]), 7, 6, 1, "CCZ^2 x T -> T^6 x stab_1")
        one_loss_search(kron_all([C, C, T1, T1]), 8, 7, 1, "CCZ^2 x T^2 -> T^7 x stab_1")

    if which in ("all", "dicke"):
        # Minimal T-count of small Dicke layers under postselected preparation.
        # Input T^t padded with |0>, output d_{n,k} padded with |0>, on
        # N = max(n, t) qubits; losses = t - nullity(d_{n,k}).
        def dicke_case(n, k, t, losses):
            N = max(n, t)
            psi = kron_all([T1] * t + [K0] * (N - t))
            tgt_state = normalize(kron_all([dicke(n, k)] + [K0] * (N - n)))
            PC = popcount_table(N)
            Wm, XT = walsh(N), xor_table(N)
            tgt = spectrum(tgt_state, N, Wm, XT, PC)
            label = f"dicke d({n},{k}) from T^{t}, {losses} loss(es)"
            if losses == 0:
                sp = spectrum(psi, N, Wm, XT, PC)
                print(f"[{label}] spectrum match: {np.max(np.abs(sp - tgt)) < 1e-7}")
                sys.stdout.flush()
            elif losses == 1:
                generic_one_loss(psi, N, tgt, label)
            else:
                generic_two_loss(psi, N, tgt, label)

        dicke_case(3, 1, 2, 0)
        dicke_case(3, 1, 3, 1)
        dicke_case(4, 2, 2, 0)
        dicke_case(4, 2, 3, 1)
        dicke_case(4, 2, 4, 2)
        dicke_case(4, 1, 3, 0)
        dicke_case(4, 1, 4, 1)
        dicke_case(4, 1, 5, 2)
        dicke_case(6, 3, 4, 0)
        dicke_case(6, 3, 5, 1)
        dicke_case(5, 2, 4, 0)
        dicke_case(5, 2, 5, 1)
        dicke_case(5, 1, 5, 1)


if __name__ == "__main__":
    main()
