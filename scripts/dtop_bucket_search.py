"""Excess/bucket search for small stabilizer spanning sets of Sym_m  (route R5, round 6).

Reformulation (Proved).  Let Pi = orthogonal projection onto Sym_m^perp.  For independent stabilizer states
T = {s_1..s_r},  dim(span T cap Sym_m) = |T| - rank(Pi T) =: exc(T), so
      S(m) = min { |T| : exc(T) = m+1 }.
A set of n states whose projections Pi s all lie in a p-dimensional subspace has exc >= n - p.  The symmetric
stabilizer states (Pi s = 0, p = 0) give exc 6 and no more (dim V_m = 6), so one needs exc m-5 more; a "bucket"
of n states on a single RAY of Sym_m^perp contributes n-1.  With B buckets of sizes n_1..n_B,
      |T| = 6 + sum n_j,   exc = 6 + sum (n_j - 1) >= m+1   =>   S(m) <= m+1+B,
so the whole problem is to MINIMISE THE NUMBER OF RAYS, i.e. to find few big buckets whose symmetric parts
span the m-5 directions of Sym_m / V_m.  This script hashes the projected rays of a structured dictionary,
reports the buckets, and assembles + verifies a spanning set.

usage: uv run --with numpy python -u scripts/dtop_bucket_search.py m [nblocks=2] [cap] [--full3]
"""
import itertools, sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import dicke_basis, project_out, ray_hash, weights, log
import dtop_span_search as DS


def main():
    m = int(sys.argv[1])
    nblocks = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else None
    t0 = time.time()
    cache = {b: DS.symmetric_stab(b) for b in range(1, min(m, 5) + 1)}
    for b in range(6, m + 1):
        cache[b] = DS.symmetric_formula(b)
    Dict, descs = DS.dictionary(m, nblocks, cache, cap)
    N = Dict.shape[0]
    print(f"m={m} blocks<={nblocks} cap={cap}: dictionary {N} states ({time.time()-t0:.0f}s)", flush=True)
    B = dicke_basis(m)                       # orthonormal basis of Sym_m
    Sym = (Dict @ B.conj().T)                # (N, m+1) symmetric coordinates
    Perp = Dict - Sym @ B                    # Pi s
    nrm = np.linalg.norm(Perp, axis=1)
    issym = nrm < 1e-9
    print(f"  symmetric states in the dictionary: {int(issym.sum())}", flush=True)
    H = ray_hash(Perp)
    H[issym] = 0
    uh, inv, cnt = np.unique(H, return_inverse=True, return_counts=True)
    order = np.argsort(-cnt)
    print(f"  distinct nonzero rays: {int((uh != 0).sum())}; largest buckets: "
          f"{sorted([int(c) for c in cnt[uh != 0]], reverse=True)[:12]}", flush=True)
    # symmetric-part rank contributed by each bucket (differences s_i - lam_i s_1 are symmetric)
    Vsym = np.linalg.svd(Sym[issym], compute_uv=False) if issym.any() else None
    rV = int((Vsym > 1e-9).sum()) if Vsym is not None else 0
    print(f"  rank of the symmetric part of V_m inside the dictionary: {rV}", flush=True)
    results = []
    for oi in order:
        if uh[oi] == 0 or cnt[oi] < 2:
            continue
        idx = np.flatnonzero(inv == oi)
        P = Perp[idx]
        j = int(np.argmax(np.abs(P[0]) > 1e-9))
        lam = P[:, j] / P[0, j]
        Dif = Sym[idx] - lam[:, None] * Sym[idx[0]]     # symmetric parts of s_i - lam_i s_1
        sv = np.linalg.svd(Dif, compute_uv=False)
        rk = int((sv > 1e-8 * max(1.0, sv[0])).sum())
        results.append((rk, len(idx), oi))
    results.sort(key=lambda t: (-t[0], t[1]))
    print(f"  buckets by new-symmetric-rank: {[(r, n) for (r, n, _) in results[:12]]}", flush=True)
    need = (m + 1) - rV
    print(f"  dim Sym_m = {m+1}, symmetric span rank {rV}, missing directions {need}", flush=True)
    # greedily combine buckets until the missing directions are covered
    chosen, cur = [], np.zeros((0, m + 1), dtype=np.complex128)
    base = Sym[issym]
    def rank_of(M):
        if M.shape[0] == 0:
            return 0
        s = np.linalg.svd(M, compute_uv=False)
        return int((s > 1e-8 * max(1.0, s[0])).sum())
    tot = rank_of(base)
    for (rk, n, oi) in results:
        if tot >= m + 1:
            break
        idx = np.flatnonzero(inv == oi)
        P = Perp[idx]
        j = int(np.argmax(np.abs(P[0]) > 1e-9))
        lam = P[:, j] / P[0, j]
        Dif = Sym[idx] - lam[:, None] * Sym[idx[0]]
        newtot = rank_of(np.concatenate([base, cur, Dif]))
        if newtot > tot:
            chosen.append((oi, n, newtot - tot))
            cur = np.concatenate([cur, Dif])
            tot = newtot
    size = rV + sum(n for (_, n, _) in chosen)
    print(f"  buckets used: {[(n, g) for (_, n, g) in chosen]}; total states {rV} + "
          f"{sum(n for (_, n, _) in chosen)} = {size}; achieved symmetric rank {tot}/{m+1}", flush=True)
    if tot >= m + 1:
        print(f"RESULT m={m}: S(m) <= {size}   log2/m = {np.log2(size)/m:.4f}  [{time.time()-t0:.0f}s]",
              flush=True)
        rows = [Dict[issym][i] for i in range(rV)]
        for (oi, n, _) in chosen:
            rows += [Dict[i] for i in np.flatnonzero(inv == oi)]
        R = np.stack(rows)
        Q, _ = np.linalg.qr(R.conj().T)
        res = max(float(np.linalg.norm(B[k] - Q @ (Q.conj().T @ B[k]))) for k in range(m + 1))
        print(f"  VERIFY: {R.shape[0]} states, max residual of D^m_k against the span = {res:.2e}", flush=True)
    else:
        print(f"RESULT m={m}: buckets insufficient (rank {tot} < {m+1})  [{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
