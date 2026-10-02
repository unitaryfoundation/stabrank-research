"""S(m) by deflation-greedy cluster search (route R5, round 6).

Uses S(m) = min{|T| : |T| - rank(Pi T) = m+1}, Pi = projection onto Sym_m^perp.  A cluster is a set T whose
projections span a p-dimensional U; it yields |T| - p symmetric vectors, so the cost of g new symmetric
directions from one cluster is g + p states, and  S(m) <= 6 + (m-5) + p = m+1+p  once a p-dimensional U
carries enough members.  The algorithm grows U one dimension at a time: after deflating by the current U,
states whose remaining residual lies on a COMMON RAY are exactly the states that join the cluster when that
ray is adjoined, so one ray-hash per step ranks every candidate direction at once.

usage: uv run --with numpy python -u scripts/dtop_cluster.py m [tmax=2] [sketch=64] [maxp=8]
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
    keep, basis = [], np.zeros((0, M.shape[1]), np.complex128)
    for i in range(M.shape[0]):
        cand = np.concatenate([basis, M[i][None, :]])
        if rank_of(cand, tol) > basis.shape[0]:
            keep.append(i); basis = cand
    return keep


def main():
    m = int(sys.argv[1])
    tmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    r = int(sys.argv[3]) if len(sys.argv) > 3 else 64
    maxp = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    t0 = time.time()
    Bd = dicke_basis(m)
    rng = np.random.default_rng(12345)
    G = (rng.standard_normal((1 << m, r)) + 1j * rng.standard_normal((1 << m, r))) / np.sqrt(2 * r)
    XS, SY = [], []
    n = 0
    for V, P in iter_family(m, tmax):
        S = V @ Bd.conj().T
        XS.append((V - S @ Bd) @ G)
        SY.append(S)
        n += V.shape[0]
    X = np.concatenate(XS); SY = np.concatenate(SY)
    print(f"m={m} tmax={tmax} sketch={r}: family {n} states ({time.time()-t0:.0f}s)", flush=True)
    symmask = np.linalg.norm(X, axis=1) < 1e-9
    ksel = indep_subset(SY[np.flatnonzero(symmask)])
    symsel = [int(np.flatnonzero(symmask)[i]) for i in ksel]
    base = SY[symsel]
    need = (m + 1) - len(symsel)
    print(f"  symmetric members {int(symmask.sum())}, independent {len(symsel)}; missing directions {need}",
          flush=True)
    U = np.zeros((0, r), np.complex128)
    cluster = []
    for step in range(1, maxp + 1):
        Y = X - (X @ U.conj().T) @ U if U.shape[0] else X
        nrm = np.linalg.norm(Y, axis=1)
        H = ray_hash(Y)
        H[nrm < 1e-7] = 0
        uh, inv, cnt = np.unique(H, return_inverse=True, return_counts=True)
        cand = sorted([(int(cnt[i]), int(i)) for i in range(len(uh)) if uh[i] != 0], reverse=True)[:60]
        best = None
        for (sz, oi) in cand:
            idx = np.flatnonzero(inv == oi)
            T = np.array(sorted(set(cluster) | set(int(i) for i in idx)))
            M = X[T]
            p = rank_of(M)
            u_, s_, vh_ = np.linalg.svd(M, full_matrices=True)
            ns = u_[:, p:]                                 # left null space: sum_i c_i Pi s_i = 0
            if ns.shape[1] == 0:
                continue
            W = ns.conj().T @ SY[T]
            g = rank_of(np.concatenate([base, W])) - len(symsel)
            if best is None or g > best[0] or (g == best[0] and len(T) < len(best[1])):
                best = (g, T, oi, p)
        if best is None:
            break
        g, T, oi, p = best
        idx = np.flatnonzero(inv == oi)
        yb = Y[idx[0]] / np.linalg.norm(Y[idx[0]])
        U = np.concatenate([U, yb[None, :]])
        cluster = sorted(set(cluster) | set(int(i) for i in idx))
        print(f"  step {step}: dim U = {U.shape[0]}, cluster {len(cluster)} states, rank(Pi T) = {p}, "
              f"new symmetric directions {g}/{need}  [{time.time()-t0:.0f}s]", flush=True)
        if g >= need:
            # minimal subset: p + need states from the cluster
            T = np.array(cluster)
            M = X[T]
            sel = []
            cur = np.zeros((0, m + 1), np.complex128)
            got = 0
            order = list(range(len(T)))
            for i in order:
                sel.append(i)
                Ms = M[sel]
                pp = rank_of(Ms)
                if len(sel) - pp > got:
                    u_, s_, _ = np.linalg.svd(Ms, full_matrices=True)
                    ns = u_[:, pp:]
                    W = ns.conj().T @ SY[T[sel]]
                    gg = rank_of(np.concatenate([base, W])) - len(symsel)
                    if gg > got:
                        got = gg
                    else:
                        sel.pop()
                else:
                    sel.pop()
                if got >= need:
                    break
            states = symsel + [int(T[i]) for i in sel]
            size = len(states)
            print(f"RESULT m={m}: S(m) <= {size}   log2/m = {np.log2(size)/m:.4f}  "
                  f"(6 symmetric + {len(sel)} cluster states, dim U = {U.shape[0]})  "
                  f"[{time.time()-t0:.0f}s]", flush=True)
            want = set(states)
            rows, k = [], 0
            for V, P in iter_family(m, tmax):
                for i in range(V.shape[0]):
                    if k + i in want:
                        rows.append(V[i])
                k += V.shape[0]
            R = np.stack(rows)
            stab = all(is_stabilizer(R[i], m) for i in range(R.shape[0]))
            Q, _ = np.linalg.qr(R.conj().T)
            res = max(float(np.linalg.norm(Bd[j] - Q @ (Q.conj().T @ Bd[j]))) for j in range(m + 1))
            print(f"  VERIFY: {R.shape[0]} states, rank {rank_of(R)}, all stabilizer = {stab}, "
                  f"max residual of D^m_k = {res:.2e}", flush=True)
            return
    print(f"RESULT m={m}: not enough directions after dim U = {U.shape[0]}", flush=True)


if __name__ == "__main__":
    main()
