"""Which small states are postselected-Clifford images of |T>^k?

psi(z) = sum_x omega^{|x|} S(x, z) for a stabilizer state S on k + n qubits (x first).
Every postselected Clifford image of |T>^{(x)k} has this form (ancilla postselection
contracts S with a stabilizer bra, which is again stabilizer or zero).
Usage: stab_contract.py k target            -- is psi proportional to the target?
       stab_contract.py k target support    -- is the nonzero set of psi exactly the
                                               target's support (any weights)?
targets: three (|00>+|01>+|10>), ccz, and (|a,b,ab>), w3 (B(3,1) uniform), tt (control).
Nonzero psi(z) are sums of <= 2^k eighth roots of unity, of modulus >= 2^-k (norm in
Q(zeta_8)), so the support threshold 0.03 is exact for k <= 3.
"""
import itertools
import sys

import numpy as np

OMEGA = np.exp(1j * np.pi / 4)
PHASE = np.array([1, 1j, -1, -1j], dtype=np.complex64)


def subspaces(n):
    """Yield (offset, generator rows) for every affine subspace of F_2^n (RREF gens)."""
    for d in range(n + 1):
        for pivots in itertools.combinations(range(n), d):
            free = [[j for j in range(n) if j > p and j not in pivots] for p in pivots]
            nfree = sum(len(f) for f in free)
            nonpiv = [j for j in range(n) if j not in pivots]
            for bits in itertools.product((0, 1), repeat=nfree):
                G = np.zeros((d, n), dtype=np.int64)
                it = iter(bits)
                for r, p in enumerate(pivots):
                    G[r, p] = 1
                    for j in free[r]:
                        G[r, j] = next(it)
                for obits in itertools.product((0, 1), repeat=len(nonpiv)):
                    x0 = np.zeros(n, dtype=np.int64)
                    x0[nonpiv] = obits
                    yield x0, G


def arr(rows, width):
    rows = [list(r) for r in rows]
    return np.array(rows, dtype=np.int64).reshape(len(rows), width)


def states(n):
    """Yield blocks of stabilizer states on n qubits as arrays (count, 2^n), complex."""
    pw = 1 << np.arange(n)[::-1]
    for x0, G in subspaces(n):
        d = G.shape[0]
        U = arr(itertools.product((0, 1), repeat=d), d)
        idx = ((U @ G + x0) % 2) @ pw
        pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
        quad = arr(([u[i] * u[j] for (i, j) in pairs] for u in U), len(pairs))
        Qs = arr(itertools.product((0, 1), repeat=len(pairs)), len(pairs))
        Cs = arr(itertools.product(range(4), repeat=d), d)
        CU = (Cs @ U.T) % 4
        QU = (2 * (Qs @ quad.T)) % 4
        step = max(1, (1 << 18) // len(Cs))
        for s in range(0, len(Qs), step):
            # phase exponent in units of i: c.u + 2 q(u)
            e = (CU[:, None, :] + QU[None, s:s + step, :]).reshape(-1, len(U)) % 4
            V = np.zeros((e.shape[0], 1 << n), dtype=np.complex64)
            V[:, idx] = PHASE[e]
            yield V


def target(name):
    if name == "three":
        return np.array([1, 1, 1, 0], dtype=complex), 2
    if name == "tt":  # positive control: |T>|T> itself
        t = np.array([1, OMEGA])
        return np.kron(t, t), 2
    if name == "w3":
        v = np.zeros(8, dtype=complex)
        v[[0, 1, 2, 4]] = 1
        return v, 3
    if name in ("ccz", "and"):
        v = np.zeros(8, dtype=complex)
        for z in range(8):
            a, b, c = (z >> 2) & 1, (z >> 1) & 1, z & 1
            if name == "ccz":
                v[z] = (-1) ** (a & b & c)
            elif c == (a & b):
                v[z] = 1
        return v, 3
    raise SystemExit("unknown target")


def main():
    k, name = int(sys.argv[1]), sys.argv[2]
    support = len(sys.argv) > 3 and sys.argv[3] == "support"
    tgt, n = target(name)
    tgt = tgt / np.linalg.norm(tgt)
    tx = np.array([OMEGA ** bin(x).count("1") for x in range(1 << k)], dtype=np.complex64)
    tgt = tgt.astype(np.complex64)
    supp = np.abs(tgt) > 0
    total = hits = 0
    best = 0.0
    lo_max, hi_min = 0.0, 1e9  # largest "zero" and smallest "nonzero" |psi(z)|
    patterns = set()
    for V in states(k + n):
        psi = np.einsum("x,sxz->sz", tx, V.reshape(-1, 1 << k, 1 << n))
        nr = np.linalg.norm(psi, axis=1)
        ok = nr > 1e-4
        if support:
            # psi(z) is a sum of <= 2^k eighth roots of unity: 0 or >= 2^-k in modulus
            ab = np.abs(psi)
            nz = ab > 0.03
            if (~nz).any():
                lo_max = max(lo_max, float(ab[~nz].max()))
            if nz.any():
                hi_min = min(hi_min, float(ab[nz].min()))
            hit = (nz == supp[None, :]).all(axis=1) & ok
            hits += int(hit.sum())
            for row in psi[hit][:64]:  # distinct normalised weight patterns
                w = row[supp] / row[supp][0]
                patterns.add(tuple(np.round(w, 4).tolist()))
            total += V.shape[0]
            continue
        ov = np.abs(psi[ok] @ tgt.conj()) / nr[ok]
        total += V.shape[0]
        if ov.size:
            best = max(best, float(ov.max()))
            hits += int((ov > 1 - 1e-5).sum())
    if support:
        print(f"k={k} target={name} mode=support states={total} support_hits={hits} "
              f"max_zero={lo_max:.3e} min_nonzero={hi_min:.6f}")
        mods = sorted({tuple(round(abs(c), 3) for c in p) for p in patterns})
        print(f"sampled_patterns={len(patterns)} modulus_patterns={mods[:20]}")
        for p in sorted(patterns, key=lambda p: [abs(c) for c in p])[:8]:
            print("example", [complex(round(c.real, 4), round(c.imag, 4)) for c in p])
        return
    print(f"k={k} target={name} states={total} best_overlap={best:.12f} exact_hits={hits}")


if __name__ == "__main__":
    main()
