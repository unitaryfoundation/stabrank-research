"""Nested-level lists: |0^m> plus, for each level d = 3..m, w orthonormal
full-support stabilizer states on the first d qubits (zero elsewhere), all
pairwise orthogonal. Then lambda_min(G) = 1 - sqrt(1 - delta) with
delta = 1 - sum_e |<e|0^m>|^2 = 1 - sum_d w 2^-d.

Closedness is checked against ALL m-qubit stabilizer states, streamed by
support (affine subspace) and phase (i^{l.y} (-1)^{q(y)}), never stored.

Usage: nested.py m w seed tries
"""
import itertools
import sys

import numpy as np

TOL = 1e-9


def phase_table(r):
    """Exponents mod 4 of all phase functions on F_2^r: rows = (l, Q)."""
    Y = np.array(list(itertools.product([0, 1], repeat=r)), dtype=np.int64)
    if r == 0:
        return np.zeros((1, 1), dtype=np.int8)
    feats = [Y[:, i] for i in range(r)]
    feats += [2 * Y[:, i] * Y[:, j] for i in range(r) for j in range(i, r)]
    F = np.stack(feats, 1)  # 2^r x f
    f = F.shape[1]
    C = np.array(list(itertools.product([0, 1], repeat=f)), dtype=np.int64)
    return (C @ F.T % 4).astype(np.int8)  # N x 2^r


def subspaces(n, r):
    """RREF bases of r-dim subspaces of F_2^n, as (pivots, rows)."""
    for piv in itertools.combinations(range(n), r):
        free = [(i, c) for i in range(r) for c in range(piv[i] + 1, n) if c not in piv]
        for bits in itertools.product([0, 1], repeat=len(free)):
            M = np.zeros((r, n), dtype=np.int64)
            for i in range(r):
                M[i, piv[i]] = 1
            for (i, c), b in zip(free, bits):
                M[i, c] = b
            yield piv, M


def stream_supports(n):
    """Yield (r, list of point indices) for every affine subspace of F_2^n."""
    w = 1 << np.arange(n - 1, -1, -1)
    for r in range(n + 1):
        for piv, M in subspaces(n, r):
            if r:
                Y = np.array(list(itertools.product([0, 1], repeat=r)), dtype=np.int64)
                pts = (Y @ M) % 2
            else:
                pts = np.zeros((1, n), dtype=np.int64)
            nonpiv = [c for c in range(n) if c not in piv]
            for bits in itertools.product([0, 1], repeat=len(nonpiv)):
                a = np.zeros(n, dtype=np.int64)
                a[nonpiv] = bits
                yield r, ((pts + a) % 2) @ w


def closedness(Q, n, tables):
    """Count stabilizer states within TOL of span(Q) (Q: D x K orthonormal)."""
    inside, margin, total = 0, np.inf, 0
    IPOW = np.array([1, 1j, -1, -1j], dtype=np.complex128)
    for r, idx in stream_supports(n):
        E = tables[r]
        total += len(E)
        M = Q[idx, :].conj()  # 2^r x K
        amp = 2.0 ** (-r / 2)
        for s in range(0, len(E), 1 << 15):
            P = IPOW[E[s:s + (1 << 15)]] * amp  # chunk x 2^r
            proj = np.sum(np.abs(P @ M) ** 2, 1)
            res = np.sqrt(np.maximum(1 - proj, 0))
            inside += int((res < 1e-6).sum())
            out = res[res >= 1e-6]
            if out.size:
                margin = min(margin, out.min())
    print("stabilizer states streamed:", total, flush=True)
    return inside, margin


def full_support_state(d, n, rng, tables):
    row = tables[d][rng.integers(len(tables[d]))]
    v = np.zeros(2 ** n, dtype=np.complex128)
    # first d qubits are the most significant bits; others zero
    v[(np.arange(2 ** d) << (n - d))] = np.array([1, 1j, -1, -1j])[row] * 2.0 ** (-d / 2)
    return v


def build(m, pattern, rng, tables, tries):
    E = []
    for d, w in zip(range(3, m + 1), pattern):
        got = 0
        for _ in range(tries):
            v = full_support_state(d, m, rng, tables)
            if all(abs(np.vdot(e, v)) < TOL for e in E):
                E.append(v)
                got += 1
                if got == w:
                    break
        if got < w:
            return None
    return E


def main():
    m = int(sys.argv[1])
    pattern = [int(t) for t in sys.argv[2].split(",")]
    seed, tries, attempts = map(int, sys.argv[3:6])
    out = sys.argv[6] if len(sys.argv) > 6 else None
    rng = np.random.default_rng(seed)
    tables = {r: phase_table(r) for r in range(m + 1)}
    print("phase table sizes:", {r: t.shape for r, t in tables.items()}, flush=True)
    for att in range(attempts):
        E = build(m, pattern, rng, tables, tries)
        if E is None:
            print("construction failed")
            continue
        s = np.zeros(2 ** m, dtype=np.complex128)
        s[0] = 1
        L = np.array(E + [s])
        U, _, _ = np.linalg.svd(L.T, full_matrices=False)
        inside, margin = closedness(U, m, tables)
        lam = np.linalg.eigvalsh(L.conj() @ L.T)[0]
        print(f"attempt {att}: k={len(L)} lambda_min={lam:.6g} in-span={inside} margin={margin:.4g}", flush=True)
        if inside == len(L):
            if out:
                np.save(out, L)
            break
    else:
        print("no closed list found")
        return
    delta = 1 - sum(abs(np.vdot(e, s)) ** 2 for e in E)
    k = len(L)
    print(f"CLOSED m={m} pattern={pattern} k={k} delta={delta:.6g} lambda_min={lam:.6g} "
          f"log2(1/lam)={-np.log2(lam):.3f} exponent={-np.log2(lam) / np.log2(k):.3f}", flush=True)


if __name__ == "__main__":
    main()
