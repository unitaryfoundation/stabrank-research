#!/usr/bin/env python3
"""Does g_2 (x) g_4 have a four-qubit Clifford-rotated slice of stabilizer rank 5?

Chain: t6 -> (rotate, slice) phi5 -> (rotate, slice) phi4 -> (rotate, slice) phi3.
If chi(phi3) = 4, every four-term decomposition of the rotated phi4 restricts to an
optimal decomposition of phi3 with all terms visible (slice lemma, item 4), and the
other slice of each term is 0 or a fourth root of unity times a Pauli image of the
first slice (33 options on three qubits). So chi(phi4) >= 5 iff no lift of any optimal
decomposition of phi3 solves the second-slice equation; chi(phi4) <= 5 as a slice of
t6. Exact arithmetic throughout (Gaussian integers, Q(i) solves).
"""
import itertools
import json
import sys
import time
from fractions import Fraction

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402

SEED = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 11
N_TRIES = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() and len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
sc.rng = np.random.default_rng(SEED)
rng = sc.rng


def solve_exact(vecs, target):
    """Coefficients in Q(i) with target = sum c_j vecs[j], or None. Assumes the
    vectors are independent (unique solution when it exists)."""
    m = len(target)
    k = len(vecs)
    A = [[sc.to_qi(vecs[j][i]) for j in range(k)] + [sc.to_qi(target[i])] for i in range(m)]
    row = 0
    pivcols = []
    for col in range(k):
        piv = next((r for r in range(row, m) if not sc.qi_zero(A[r][col])), None)
        if piv is None:
            return None
        A[row], A[piv] = A[piv], A[row]
        inv = A[row][col]
        A[row] = [sc.qi_div(x, inv) for x in A[row]]
        for r in range(m):
            if r != row and not sc.qi_zero(A[r][col]):
                f = A[r][col]
                A[r] = [sc.qi_sub(A[r][c], sc.qi_mul(f, A[row][c])) for c in range(k + 1)]
        pivcols.append(col)
        row += 1
    for r in range(row, m):
        if not sc.qi_zero(A[r][k]):
            return None
    return [A[i][k] for i in range(k)]


def rotate_slice(v, n, ngates=None):
    """Random circuit then slice qubit 0; returns (gates, bit, slice)."""
    for _ in range(40):
        gates = sc.random_circuit(n, int(rng.integers(2 * n, 4 * n)) if ngates is None else ngates)
        w = v
        for gt in gates:
            w = sc.apply_gate(w, gt, n)
        s0 = sc.slice_at(w, 0, n, 0)
        s1 = sc.slice_at(w, 0, n, 1)
        bit = 0 if np.count_nonzero(s0) >= np.count_nonzero(s1) else 1
        s = s0 if bit == 0 else s1
        other = s1 if bit == 0 else s0
        if np.count_nonzero(s) < 5:
            continue
        c = sc.content(np.concatenate([s, other]))
        s = s / c
        other = other / c
        if np.max(np.abs(s)) > 64 or np.max(np.abs(other)) > 64:
            continue
        return gates, bit, s, other
    return None


def all_opt4(v, D, procs=4):
    """Every four-term decomposition of v (rank 4): list of (indices, coefficients)."""
    import multiprocessing as mp
    N = len(D)
    Rv = sc.content_rows(sc.residues(np.vstack([v[None, :], D]), 0)[1:])
    h1, has1, _, _ = sc.hash_rows(Rv)
    sc._G.update(Rv=Rv, has1=has1, N=N, D=D)
    decs = []
    cand = 0
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for c3, c4, _ in pool.imap(sc._worker, range(N), chunksize=4):
            if any(sc.in_span_exact([D[a] for a in t], v) for t in c3):
                pool.terminate()
                return None, cand
            for q in c4:
                cand += 1
                sol = solve_exact([D[a] for a in q], v)
                if sol is not None:
                    if any(sc.qi_zero(c) for c in sol):
                        pool.terminate()
                        return None, cand
                    decs.append((tuple(int(a) for a in q), sol))
    return decs, cand


def pauli_options(u, n):
    """The 1 + 4 * 2^n vectors 0 and mu * X^a Z^b u (distinct rays, four phases)."""
    N = 1 << n
    rays = {}
    for a in range(N):
        for b in range(N):
            w = sc.pauli_apply_local(a, b, u, n) if hasattr(sc, "pauli_apply_local") else pauli_apply(a, b, u, n)
            key = ray_key(w)
            if key not in rays:
                rays[key] = w
    opts = [np.zeros(N, dtype=complex)]
    for w in rays.values():
        for mu in (1, 1j, -1, -1j):
            opts.append(mu * w)
    assert len(opts) == 1 + 4 * (1 << n), len(opts)
    return np.array(opts)


def pauli_apply(a, b, w, n):
    N = 1 << n
    out = np.zeros(N, dtype=complex)
    for x in range(N):
        y = x ^ a
        out[x] = (-1) ** bin(b & y).count("1") * w[y]
    return out


def ray_key(w):
    r2, i2, has = sc.canon_arrays(w[None, :])
    return r2.tobytes() + i2.tobytes()


def qi_to_complex(c):
    return complex(c[0], c[1])


def lift_has_solution(dec, D, other, n):
    """Is there a pattern of other slices solving sum_j c_j v_j = other exactly?
    Meet in the middle over the first two and the last two terms (four terms)."""
    idx, coef = dec
    den = 1
    for c in coef:
        den = den * c[0].denominator // np.gcd(den, c[0].denominator)
        den = den * c[1].denominator // np.gcd(den, c[1].denominator)
    cs = [complex(int(c[0] * den), int(c[1] * den)) for c in coef]
    target = other * den
    opts = [pauli_options(D[a], n) for a in idx]
    left = (cs[0] * opts[0])[:, None, :] + (cs[1] * opts[1])[None, :, :]
    left = left.reshape(-1, 1 << n)
    right = target[None, None, :] - (cs[2] * opts[2])[:, None, :] - (cs[3] * opts[3])[None, :, :]
    right = right.reshape(-1, 1 << n)
    lk = {}
    lr = np.rint(left.real).astype(np.int64)
    li = np.rint(left.imag).astype(np.int64)
    for i in range(len(left)):
        lk.setdefault(lr[i].tobytes() + li[i].tobytes(), []).append(i)
    rr = np.rint(right.real).astype(np.int64)
    ri = np.rint(right.imag).astype(np.int64)
    hits = []
    for j in range(len(right)):
        key = rr[j].tobytes() + ri[j].tobytes()
        if key in lk:
            for i in lk[key]:
                hits.append((i, j))
    return hits


def main():
    t_all = time.time()
    D3 = sc.stabilizer_dictionary(3)
    t6 = np.kron(sc.g(4), sc.g(2))
    out = []
    for k in range(N_TRIES):
        r5 = rotate_slice(t6, 6)
        if r5 is None:
            continue
        g6, b6, phi5, _ = r5
        r4 = rotate_slice(phi5, 5)
        if r4 is None:
            continue
        g5, b5, phi4, _ = r4
        print(f"try {k}: phi4 with {np.count_nonzero(phi4)} nonzero entries, max {int(np.max(np.abs(phi4)))}", flush=True)
        # a three-qubit slice of phi4 of rank exactly 4
        found = None
        for attempt in range(8):
            r3 = rotate_slice(phi4, 4)
            if r3 is None:
                continue
            g4, b4, phi3, phi3o = r3
            low, info = sc.rank_at_most_4(phi3, D3)
            if low and info[0] == "rank4":
                found = (g4, b4, phi3, phi3o)
                break
            print(f"   slice attempt {attempt}: {info[0] if low else 'rank5'}", flush=True)
            if not low:
                print("   a RANK-5 three-qubit slice; record it", flush=True)
                out.append({"try": k, "g6": g6, "b6": b6, "g5": g5, "b5": b5, "g4": g4, "b4": b4,
                            "phi3_re": np.rint(phi3.real).astype(int).tolist(),
                            "phi3_im": np.rint(phi3.imag).astype(int).tolist(), "verdict": "phi3 rank 5"})
                break
        if found is None:
            continue
        g4, b4, phi3, phi3o = found
        t0 = time.time()
        decs, cand = all_opt4(phi3, D3)
        if decs is None:
            print("   phi3 has rank 3 after all; next try", flush=True)
            continue
        print(f"   phi3 rank 4: {len(decs)} optimal decompositions from {cand} candidates ({time.time()-t0:.0f}s)", flush=True)
        t0 = time.time()
        nsol = 0
        for dec in decs:
            hits = lift_has_solution(dec, D3, phi3o, 3)
            if hits:
                nsol += 1
                if nsol <= 3:
                    print(f"   lift solution from decomposition {dec[0]}: {len(hits)} patterns", flush=True)
        verdict = "phi4 rank 5" if nsol == 0 else "phi4 rank 4"
        print(f"   {verdict}: {nsol} of {len(decs)} base decompositions lift ({time.time()-t0:.0f}s)", flush=True)
        out.append({"try": k, "g6": g6, "b6": b6, "g5": g5, "b5": b5, "g4": g4, "b4": b4,
                    "phi4_re": np.rint(phi4.real).astype(int).tolist(),
                    "phi4_im": np.rint(phi4.imag).astype(int).tolist(),
                    "n_opt4_phi3": len(decs), "verdict": verdict})
        with open(f"{SCRATCH}/test_phi4_seed{SEED}.json", "w") as fh:
            json.dump(out, fh)
        if verdict == "phi4 rank 5":
            print("   FOUND a four-qubit slice of rank 5", flush=True)
    print(f"done in {time.time()-t_all:.0f}s; verdicts: {[o['verdict'] for o in out]}", flush=True)


if __name__ == "__main__":
    main()
