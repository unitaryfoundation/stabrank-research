"""S(m): stabilizer spanning sets of the symmetric subspace Sym_m.

Facts used (see attacks/round5-Dtop/01-computation.md):
* S(m) = m+1 iff the symmetric stabilizer states span Sym_m (dim V_m = m+1).
* S(m) = m+2 iff there is a ray rho in Sym^perp such that the stabilizer states
  s with s in Sym + C rho ("bucket" of rho) satisfy span(bucket) cap Sym + V_m = Sym.
  (With r = m+2 states, k non-symmetric ones, the span N of the k must contain a
  (k-1)-dim symmetric subspace, so N projects onto a single ray of Sym^perp.)
This script enumerates all stabilizer states, hashes the canonical ray of the
projection onto Sym^perp, and analyses the buckets.

usage: uv run --with numpy python scripts/dtop_sym_span.py m [chunk]
"""
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import (dicke_basis, iter_stab_chunks, num_stab, project_out, ray_hash,
                         rank, state_by_id, orthonormal_rows, log, weights)


def main():
    m = int(sys.argv[1])
    chunk = int(sys.argv[2]) if len(sys.argv) > 2 else 1 << 17
    fh = open(f"attacks/round5-Dtop/logs/sym_span_m{m}.log", "a")
    log(f"=== S({m}) analysis: {num_stab(m)} stabilizer states, chunk={chunk}", fh)
    B = dicke_basis(m)                     # (m+1, 2^m) orthonormal
    t0 = time.time()
    hashes, ids_all = [], []
    n_sym, sym_states = 0, []
    total = 0
    for V, ids in iter_stab_chunks(m, chunk=chunk):
        W = project_out(V, B)
        h = ray_hash(W)
        z = h == 0
        if z.any():
            sym_states.append(V[z])
            n_sym += int(z.sum())
        hashes.append(h)
        total += len(h)
        if total % (1 << 24) < len(h):
            log(f"  {total}/{num_stab(m)} states, {time.time()-t0:.0f}s", fh)
    hashes = np.concatenate(hashes)
    S = np.concatenate(sym_states)
    dimV = rank(S @ B.conj().T)
    log(f"enumerated {total} states in {time.time()-t0:.0f}s; symmetric states: {n_sym}, dim V_m = {dimV}", fh)
    # which weight functions g(|x|) are in V_m: basis of V_m in Dicke coordinates
    Vc = orthonormal_rows(S @ B.conj().T)
    log("V_m basis (Dicke coords, rounded):", fh)
    for row in Vc:
        log("   " + np.array2string(np.round(row, 3), max_line_width=200), fh)
    if dimV == m + 1:
        log(f"RESULT: S({m}) = {m+1} (symmetric stabilizer states span Sym_m)", fh)
        return
    # buckets
    hz = hashes[hashes != 0]
    uh, cnt = np.unique(hz, return_counts=True)
    coll = uh[cnt >= 2]
    log(f"nonzero rays: {len(uh)} distinct among {len(hz)} states; buckets with >=2 states: {len(coll)}; "
        f"max bucket size {cnt.max() if len(cnt) else 0}", fh)
    if len(coll) == 0:
        log(f"RESULT: S({m}) >= {m+3}  (no two non-symmetric states have proportional Sym^perp projections)"
            if dimV < m + 1 else f"RESULT: S({m}) = {m+1}", fh)
        return
    # members of colliding buckets
    member_ids = ids_all_of(hashes, coll)
    log(f"states in colliding buckets: {len(member_ids)}", fh)
    states = state_by_id(m, member_ids)
    # group by hash
    idx_of = {int(i): k for k, i in enumerate(member_ids)}
    hmem = hashes[member_ids]
    best = None
    w = weights(m)
    ok_buckets = 0
    for hval in coll:
        mem = member_ids[hmem == hval]
        Vb = np.stack([states[int(i)] for i in mem])
        Wb = project_out(Vb, B)
        # symmetric part of span(Vb): differences s_i - lam_i s_1 with lam = ratio of projections
        j = int(np.argmax(np.abs(Wb[0]) > 1e-9))
        lam = Wb[:, j] / Wb[0, j]
        Ub = Vb[1:] - lam[1:, None] * Vb[0]
        assert np.abs(project_out(Ub, B)).max() < 1e-7
        Uc = Ub @ B.conj().T                          # Dicke coordinates
        dU = rank(Uc)
        dUV = rank(np.concatenate([Uc, Vc]))
        if dUV == m + 1:
            ok_buckets += 1
            if best is None or len(mem) < len(best[0]):
                best = (mem, Uc, dU)
    log(f"buckets whose symmetric part completes V_m to Sym_m: {ok_buckets}", fh)
    if best is not None:
        mem, Uc, dU = best
        log(f"RESULT: S({m}) = {m+2}.  bucket size {len(mem)}, dim(span cap Sym) = {dU}", fh)
        log("  symmetric part, rows in Dicke coordinates (weight 0..m):", fh)
        for row in orthonormal_rows(Uc):
            log("   " + np.array2string(np.round(row, 3), max_line_width=200), fh)
        log("  bucket members (support size, weight-histogram of support):", fh)
        for i in mem[:12]:
            v = states[int(i)]
            supp = np.abs(v) > 1e-9
            hist = [int((supp & (w == k)).sum()) for k in range(m + 1)]
            log(f"   id={int(i)} |supp|={int(supp.sum())} hist={hist}", fh)
    else:
        # report the best partial buckets
        log(f"RESULT: S({m}) >= {m+3} (no single bucket completes Sym_m); largest bucket sizes: "
            f"{sorted(cnt, reverse=True)[:10]}", fh)


def ids_all_of(hashes, coll):
    mask = np.isin(hashes, coll)
    return np.nonzero(mask)[0].astype(np.int64)


if __name__ == "__main__":
    main()
