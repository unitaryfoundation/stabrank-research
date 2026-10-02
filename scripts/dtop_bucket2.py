"""S(m) by the excess/bucket reformulation over the block-phase family (route R5, round 6).

Proved reformulation: with Pi = projection onto Sym_m^perp, for stabilizer states T,
    dim(span T cap Sym_m) = |T| - rank(Pi T),   so   S(m) = min{|T| : |T| - rank(Pi T) = m+1}.
A "bucket" = states whose projections Pi s lie on ONE ray.  From a bucket, using a pivot s_0 and k further
states gives k symmetric vectors s_i - lam_i s_0 at a cost of k+1 states.  Symmetric members (Pi s = 0) cost
1 state per direction but span only V_m (dim 6).  Hence  S(m) <= 6 + sum_j (g_j + 1) = m+1+B  with B buckets
supplying g_j new directions each.  Minimise the NUMBER of buckets.

usage: uv run --with numpy python -u scripts/dtop_bucket2.py m [tmax=2]
"""
import sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import dicke_basis, ray_hash
from dtop_blockphase import iter_family
from dicke_common import is_stabilizer


def rank_of(M, tol=1e-8):
    if M.shape[0] == 0:
        return 0
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * max(1.0, s[0])).sum())


def indep_subset(M, tol=1e-8):
    """Greedy maximal independent subset of the rows of M; returns the list of row indices."""
    keep, basis = [], np.zeros((0, M.shape[1]), np.complex128)
    for i in range(M.shape[0]):
        cand = np.concatenate([basis, M[i][None, :]])
        if rank_of(cand, tol) > basis.shape[0]:
            keep.append(i); basis = cand
    return keep


def main():
    m = int(sys.argv[1])
    tmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    t0 = time.time()
    B = dicke_basis(m)
    HS, SY, PV = [], [], []
    n = 0
    for V, P in iter_family(m, tmax):
        S = V @ B.conj().T
        Perp = V - S @ B
        nz = np.abs(Perp) > 1e-9
        h = ray_hash(Perp)
        anynz = nz.any(1)
        h[~anynz] = 0
        j = np.argmax(nz, 1)
        pv = Perp[np.arange(len(j)), j]
        pv[~anynz] = 0.0
        HS.append(h); SY.append(S); PV.append(pv)
        n += V.shape[0]
    H = np.concatenate(HS); SY = np.concatenate(SY); PV = np.concatenate(PV)
    print(f"m={m} tmax={tmax}: family {n} states ({time.time()-t0:.0f}s)", flush=True)
    sym_idx = np.flatnonzero(H == 0)
    keep = indep_subset(SY[sym_idx])
    symsel = [int(sym_idx[i]) for i in keep]
    base = SY[symsel]
    rV = len(symsel)
    print(f"  symmetric members {len(sym_idx)}; independent ones used: {rV} (= dim V_m)", flush=True)
    uh, inv, cnt = np.unique(H, return_inverse=True, return_counts=True)
    big = sorted([(int(cnt[i]), int(i)) for i in range(len(uh)) if uh[i] != 0 and cnt[i] >= 2], reverse=True)
    print(f"  nonzero rays {sum(1 for i in range(len(uh)) if uh[i]!=0)}; buckets of size>=2: {len(big)}; "
          f"largest {[b[0] for b in big[:10]]}", flush=True)
    chosen_states, cur = list(symsel), np.zeros((0, m + 1), np.complex128)
    tot = rV
    used = set()
    while tot < m + 1:
        best = None
        for (sz, oi) in big:
            if oi in used:
                continue
            idx = np.flatnonzero(inv == oi)
            lam = PV[idx] / PV[idx[0]]
            Dif = SY[idx] - lam[:, None] * SY[idx[0]][None, :]
            g = rank_of(np.concatenate([base, cur, Dif])) - tot
            if g > 0 and (best is None or g > best[0] or (g == best[0] and sz < best[1])):
                best = (g, sz, oi, idx, Dif)
        if best is None:
            break
        g, sz, oi, idx, Dif = best
        used.add(oi)
        # minimal sub-bucket: pivot + g further states realising the g new directions
        picked, cur2 = [], cur
        for i in range(1, len(idx)):
            t2 = rank_of(np.concatenate([base, cur2, Dif[i][None, :]]))
            if t2 > tot + len(picked):
                picked.append(i); cur2 = np.concatenate([cur2, Dif[i][None, :]])
            if len(picked) == g:
                break
        cur = cur2
        tot += len(picked)
        chosen_states += [int(idx[0])] + [int(idx[i]) for i in picked]
        print(f"    + bucket (size {sz}): used {len(picked)+1} states for {len(picked)} directions; "
              f"rank {tot}/{m+1}", flush=True)
    size = len(chosen_states)
    if tot < m + 1:
        print(f"RESULT m={m}: buckets insufficient (rank {tot} < {m+1}); partial size {size}", flush=True)
        return
    print(f"RESULT m={m}: S(m) <= {size}   log2/m = {np.log2(size)/m:.4f}  [{time.time()-t0:.0f}s]", flush=True)
    want = set(chosen_states)
    rows, k = [], 0
    for V, P in iter_family(m, tmax):
        for i in range(V.shape[0]):
            if k + i in want:
                rows.append(V[i])
        k += V.shape[0]
    R = np.stack(rows)
    stab = all(is_stabilizer(R[i], m) for i in range(R.shape[0]))
    Q, _ = np.linalg.qr(R.conj().T)
    res = max(float(np.linalg.norm(B[j] - Q @ (Q.conj().T @ B[j]))) for j in range(m + 1))
    print(f"  VERIFY: {R.shape[0]} states, rank {rank_of(R)}, all stabilizer = {stab}, "
          f"max residual of D^m_k = {res:.2e}", flush=True)


if __name__ == "__main__":
    main()
