#!/usr/bin/env python3
"""Scan Clifford-rotated slice chains of t6 = g_2 (x) g_4 for a three-qubit slice of
stabilizer rank 5.

Why: gamma(4,5) in {5, 6} is decided by the complete list of optimal (five-term)
decompositions of g_2 (x) g_4 (six qubits, rank 5) followed by one all-visible lift to
g_3 (x) g_4. That list is cheap if some chain of three slices, each taken after a Clifford
rotation, keeps the rank at 5 down to three qubits: then the list is three all-visible
lifts of the optimal decompositions of a three-qubit vector (1080 states). Chains of
single-qubit stabilizer contractions cannot keep rank 5 (product bound), so the scan
uses entangling random Clifford circuits.

Exactness: gates are integer matrices (H unnormalized, S, CNOT), vectors stay in Z[i]
up to a global scalar; the rank test excludes ranks 1 to 4 by exact residue arithmetic
and confirms every candidate by an exact solve over Q(i).

Qubit q is bit q of the index (qubit 0 least significant). g_2 sits on qubits 0, 1 and
g_4 on qubits 2 to 5.
"""
import itertools
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
from stabdict3 import stabilizer_dictionary, canon_arrays  # noqa: E402

SEED = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1
N_CHAINS = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() and len(sys.argv) > 1 and sys.argv[1].isdigit() else 8
rng = np.random.default_rng(SEED)
HV = {}


def hv(m):
    if m not in HV:
        r = np.random.default_rng(777 + m)
        HV[m] = (r.integers(-(1 << 62), 1 << 62, size=m, dtype=np.int64),
                 r.integers(-(1 << 62), 1 << 62, size=m, dtype=np.int64))
    return HV[m]


# ---------------------------------------------------------------- vectors and gates
def g(s):
    v = np.zeros(1 << s, dtype=complex)
    v[0] = 1
    for j in range(s):
        v[1 << j] = 1
    return v


def ax(q, n):
    return n - 1 - q


H2 = np.array([[1, 1], [1, -1]], dtype=complex)
S2 = np.array([[1, 0], [0, 1j]], dtype=complex)
SD2 = np.array([[1, 0], [0, -1j]], dtype=complex)


def apply_1q(v, M, q, n):
    w = v.reshape([2] * n)
    w = np.moveaxis(w, ax(q, n), 0)
    w = np.tensordot(M, w, axes=([1], [0]))
    w = np.moveaxis(w, 0, ax(q, n))
    return w.reshape(-1)


def apply_cnot(v, c, t, n):
    w = v.reshape([2] * n).copy()
    idx = [slice(None)] * n
    idx[ax(c, n)] = 1
    sub = w[tuple(idx)]
    at = ax(t, n) - (1 if ax(t, n) > ax(c, n) else 0)
    w[tuple(idx)] = np.flip(sub, axis=at)
    return w.reshape(-1)


def apply_gate(v, gate, n):
    kind = gate[0]
    if kind == "H":
        return apply_1q(v, H2, gate[1], n)
    if kind == "S":
        return apply_1q(v, S2, gate[1], n)
    if kind == "Sd":
        return apply_1q(v, SD2, gate[1], n)
    if kind == "CX":
        return apply_cnot(v, gate[1], gate[2], n)
    raise ValueError(kind)


def slice_at(v, q, n, bit):
    w = v.reshape([2] * n)
    idx = [slice(None)] * n
    idx[ax(q, n)] = bit
    return w[tuple(idx)].reshape(-1)


def content(v):
    re = np.rint(v.real).astype(np.int64)
    im = np.rint(v.imag).astype(np.int64)
    gg = np.gcd.reduce(np.concatenate([np.abs(re), np.abs(im)]))
    return int(gg) if gg else 1


def gaussian(v):
    return np.allclose(v.real, np.rint(v.real)) and np.allclose(v.imag, np.rint(v.imag))


def random_circuit(n, ngates):
    gates = []
    for _ in range(ngates):
        r = rng.random()
        if r < 0.4:
            gates.append(("H", int(rng.integers(n))))
        elif r < 0.6:
            gates.append(("S" if rng.random() < 0.5 else "Sd", int(rng.integers(n))))
        else:
            c, t = rng.choice(n, size=2, replace=False)
            gates.append(("CX", int(c), int(t)))
    return gates


def run_chain(t6):
    """Three levels: rotate by a random circuit, slice qubit 0. Returns the chain
    description and the three-qubit vector (Gaussian integers, content 1)."""
    v = t6.copy()
    n = 6
    chain = []
    for level in range(3):
        for attempt in range(20):
            gates = random_circuit(n, int(rng.integers(2 * n, 4 * n)))
            w = v
            for gt in gates:
                w = apply_gate(w, gt, n)
            assert gaussian(w)
            s0 = slice_at(w, 0, n, 0)
            s1 = slice_at(w, 0, n, 1)
            bit = 0 if np.count_nonzero(s0) >= np.count_nonzero(s1) else 1
            s = s0 if bit == 0 else s1
            if np.count_nonzero(s) < 5:
                continue
            s = s / content(s)
            if np.max(np.abs(s)) > 64:
                continue
            chain.append({"n": n, "gates": gates, "bit": bit})
            v = s
            n -= 1
            break
        else:
            return None, None
    return chain, v


# ---------------------------------------------------------------- exact rank test
def to_qi(z):
    return (Fraction(int(round(z.real))), Fraction(int(round(z.imag))))


def qi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qi_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qi_div(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def qi_zero(a):
    return a[0] == 0 and a[1] == 0


def in_span_exact(vecs, target):
    """Is target in the Q(i)-span of vecs (list of complex Gaussian-integer arrays)?
    Gaussian elimination over Q(i) on the augmented system."""
    m = len(target)
    k = len(vecs)
    A = [[to_qi(vecs[j][i]) for j in range(k)] + [to_qi(target[i])] for i in range(m)]
    row = 0
    pivots = []
    for col in range(k):
        piv = None
        for r in range(row, m):
            if not qi_zero(A[r][col]):
                piv = r
                break
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv = A[row][col]
        A[row] = [qi_div(x, inv) for x in A[row]]
        for r in range(m):
            if r != row and not qi_zero(A[r][col]):
                f = A[r][col]
                A[r] = [qi_sub(A[r][c], qi_mul(f, A[row][c])) for c in range(k + 1)]
        pivots.append(col)
        row += 1
    # consistent iff no row has zeros in the first k columns and nonzero last column
    for r in range(row, m):
        if not qi_zero(A[r][k]):
            return False
    return True


def residues(R, pivot_row):
    """Residues of the rows of R modulo the row pivot_row (nonzero): exact
    l * R[s] - R[s][q] * R[pivot], q the first nonzero coordinate of the pivot."""
    p = R[pivot_row]
    nz = np.flatnonzero((np.rint(p.real) != 0) | (np.rint(p.imag) != 0))
    q = nz[0]
    return p[q] * R - np.outer(R[:, q], p)


def hash_rows(R):
    r2, i2, has = canon_arrays(R)
    a, b = hv(R.shape[1])
    h = r2 @ a + i2 @ b
    return h, has, r2, i2


def content_rows(R):
    """Divide each row of a Gaussian-integer complex array by the gcd of its parts."""
    re = np.rint(R.real).astype(np.int64)
    im = np.rint(R.imag).astype(np.int64)
    gg = np.gcd.reduce(np.concatenate([np.abs(re), np.abs(im)], axis=1), axis=1)
    gg[gg == 0] = 1
    return (re // gg[:, None]) + 1j * (im // gg[:, None])


_G = {}


def _worker(s1):
    """Rank-3 and rank-4 witnesses with smallest index s1.

    A triple {s1, a, b} with v in its span and s1, a, b independent has parallel
    nonzero residues of a and b modulo span(v, s1) and non-parallel residues modulo
    span(s1); a dependent triple containing v in its span reduces to a pair. Likewise
    a quadruple {s1, s2, s3, s4} with v in its span and independent terms has
    parallel nonzero residues of s3, s4 modulo span(v, s1, s2) and non-parallel
    nonzero residues modulo span(s1, s2). Dependent sets are dropped here, so the
    candidates are the witnesses, up to hash collisions removed by the exact solve."""
    Rv, has1, N, D = _G["Rv"], _G["has1"], _G["N"], _G["D"]
    if not has1[s1]:
        return [], [], 0
    later = np.arange(s1 + 1, N)
    R2 = content_rows(residues(Rv, s1))[later]           # mod span(v, s1)
    R20 = content_rows(residues(D, s1))[later]           # mod span(s1)
    h2, has2, _, _ = hash_rows(R2)
    _, has20, r20, i20 = hash_rows(R20)
    c3 = []
    o = np.argsort(h2, kind="stable")
    hs2 = h2[o]
    dmask = (hs2[1:] == hs2[:-1]) & has2[o][1:] & has2[o][:-1]
    for d in np.flatnonzero(dmask):
        a, b = int(o[d]), int(o[d + 1])
        if has20[a] and has20[b] and not (np.array_equal(r20[a], r20[b]) and np.array_equal(i20[a], i20[b])):
            c3.append((s1, int(later[a]), int(later[b])))
    idx2 = np.flatnonzero(has2 & has20)
    c4 = []
    if len(idx2) < 2:
        return c3, c4, 0
    L = len(later)
    jj = np.arange(L)[None, :]
    CH = 96
    for c0 in range(0, len(idx2), CH):
        sub = idx2[c0:c0 + CH]
        P = R2[sub]
        pnz = (np.rint(P.real) != 0) | (np.rint(P.imag) != 0)
        qcol = np.argmax(pnz, axis=1)
        lead = P[np.arange(len(P)), qcol]
        C = R2[:, qcol].T
        R3 = lead[:, None, None] * R2[None, :, :] - C[:, :, None] * P[:, None, :]
        m, _, w = R3.shape
        assert np.max(np.abs(R3.real)) < 2 ** 30 and np.max(np.abs(R3.imag)) < 2 ** 30
        h3, has3, _, _ = hash_rows(R3.reshape(m * L, w))
        del R3
        P0 = R20[sub]
        p0nz = (np.rint(P0.real) != 0) | (np.rint(P0.imag) != 0)
        q0 = np.argmax(p0nz, axis=1)
        lead0 = P0[np.arange(len(P0)), q0]
        C0 = R20[:, q0].T
        R30 = lead0[:, None, None] * R20[None, :, :] - C0[:, :, None] * P0[:, None, :]
        assert np.max(np.abs(R30.real)) < 2 ** 30 and np.max(np.abs(R30.imag)) < 2 ** 30
        _, has30, r30, i30 = hash_rows(R30.reshape(m * L, w))
        del R30
        h3 = h3.reshape(m, L)
        has3 = has3.reshape(m, L)
        has30 = has30.reshape(m, L)
        r30 = r30.reshape(m, L, w)
        i30 = i30.reshape(m, L, w)
        valid = has3 & (jj > sub[:, None])
        sentinel = np.iinfo(np.int64).min + np.arange(m, dtype=np.int64)[:, None]
        h3 = np.where(valid, h3, sentinel)
        hs3 = np.sort(h3, axis=1)
        dups = (hs3[:, 1:] == hs3[:, :-1]) & (hs3[:, 1:] != sentinel)
        for i in np.flatnonzero(dups.any(axis=1)):
            vals = hs3[i][np.flatnonzero(dups[i])]
            for val in np.unique(vals):
                js = [int(x) for x in np.flatnonzero((h3[i] == val) & valid[i])]
                for a, b in itertools.combinations(js, 2):
                    if not (has30[i, a] and has30[i, b]):
                        continue
                    if np.array_equal(r30[i, a], r30[i, b]) and np.array_equal(i30[i, a], i30[i, b]):
                        continue
                    c4.append((s1, int(later[sub[i]]), int(later[a]), int(later[b])))
    return c3, c4, int(len(idx2))


def rank_at_most_4(v, D, verbose=False, procs=4):
    """Exact decision: does v lie in the span of at most four dictionary rays?
    Returns (True, witness) or (False, stats)."""
    import multiprocessing as mp
    N = len(D)
    t0 = time.time()
    hv_, hasv, _, _ = hash_rows(v[None, :])
    hD, hasD, _, _ = hash_rows(D)
    for s in np.flatnonzero(hD == hv_[0]):
        if in_span_exact([D[s]], v):
            return True, ("rank1", [int(s)])
    Rv = content_rows(residues(np.vstack([v[None, :], D]), 0)[1:])
    h1, has1, _, _ = hash_rows(Rv)
    order = np.argsort(h1, kind="stable")
    hs = h1[order]
    dup = np.flatnonzero((hs[1:] == hs[:-1]) & has1[order][1:] & has1[order][:-1])
    for d in dup:
        a, b = int(order[d]), int(order[d + 1])
        if in_span_exact([D[a], D[b]], v):
            return True, ("rank2", [a, b])
    _G.update(Rv=Rv, has1=has1, N=N, D=D)
    cand3 = cand4 = pairs = 0
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for c3, c4, np2 in pool.imap(_worker, range(N), chunksize=4):
            pairs += np2
            for s1, a, b in c3:
                cand3 += 1
                if in_span_exact([D[s1], D[a], D[b]], v):
                    pool.terminate()
                    return True, ("rank3", [s1, a, b])
            for s1, s2, s3, s4 in c4:
                cand4 += 1
                if in_span_exact([D[s1], D[s2], D[s3], D[s4]], v):
                    pool.terminate()
                    return True, ("rank4", [s1, s2, s3, s4])
    return False, {"pairs": pairs, "cand3": cand3, "cand4": cand4, "secs": round(time.time() - t0, 1)}


def controls(D):
    """Known ranks on three qubits: a stabilizer state (1), W_3 (2), g_3 = |000> + W_3
    (2, as chi(W_4)), the paper's phi_2 = (2|0> + |1>) (x) ((1-i)|00> + |01> + |10>) (4),
    and |T>^3 scaled (3)."""
    out = {}
    v = D[17].copy()
    out["stabilizer"] = rank_at_most_4(v, D)[1][0]
    w3 = np.zeros(8, dtype=complex)
    for j in range(3):
        w3[1 << j] = 1
    out["W3"] = rank_at_most_4(w3, D)[1][0]
    g3 = g(3)
    out["g3"] = rank_at_most_4(g3, D)[1][0]
    a = np.array([2, 1], dtype=complex)
    wp = np.array([1 - 1j, 1, 1, 0], dtype=complex)
    phi2 = np.kron(wp, a)  # a on qubit 0, wp on qubits 1, 2
    out["phi2_paper"] = rank_at_most_4(phi2, D)[1][0]
    phi2b = np.kron(a, wp)
    out["phi2_paper_swapped"] = rank_at_most_4(phi2b, D)[1][0]
    return out


def main():
    t_all = time.time()
    D = stabilizer_dictionary(3)
    assert len(D) == 1080
    print(f"dictionary: {len(D)} three-qubit states", flush=True)
    print("controls:", controls(D), flush=True)
    t6 = np.kron(g(4), g(2))
    assert np.count_nonzero(t6) == 15
    results = []
    found = 0
    for k in range(N_CHAINS):
        chain, v3 = run_chain(t6)
        if chain is None:
            print(f"chain {k}: no usable slice", flush=True)
            continue
        nz = int(np.count_nonzero(v3))
        mx = int(np.max(np.abs(v3)))
        print(f"chain {k}: three-qubit slice with {nz} nonzero entries, max |entry| {mx}: {np.rint(v3.real).astype(int).tolist()} + i {np.rint(v3.imag).astype(int).tolist()}", flush=True)
        low, info = rank_at_most_4(v3, D, verbose=False)
        if low:
            print(f"   rank <= 4: witness {info}", flush=True)
            verdict = info[0]
        else:
            print(f"   RANK 5 (ranks 1 to 4 excluded exactly): {info}", flush=True)
            verdict = "rank5"
            found += 1
        results.append({"chain": chain, "v3_re": np.rint(v3.real).astype(int).tolist(),
                        "v3_im": np.rint(v3.imag).astype(int).tolist(), "verdict": verdict,
                        "info": info if not low else [info[0], [int(x) for x in info[1]]]})
        with open(f"{SCRATCH}/scan_g24_chain_seed{SEED}.json", "w") as fh:
            json.dump({"seed": SEED, "results": results}, fh)
    print(f"done: {found} rank-5 chains of {len(results)} tested in {time.time()-t_all:.0f}s", flush=True)


if __name__ == "__main__":
    main()
