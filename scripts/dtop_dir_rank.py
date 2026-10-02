"""Cost of ONE missing symmetric direction: min |T| with  w in span(T) + V_m,  w = D^m_k - D^m_{k+4}.

S(m) <= 6 + sum_k cost(w_k) over a basis w_1..w_{m-5} of Sym_m / V_m (the 6 symmetric stabilizer states
spanning V_m are shared), and states found for one direction often serve several, so this is an upper bound
on S(m) that decouples the problem.  Greedy (OMP on the residual orthogonal to the current span) over the
block-phase family, with random restarts and a prune pass.

usage: uv run --with numpy python -u scripts/dtop_dir_rank.py m [tmax=2] [restarts=6] [kmax]
"""
import sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import dicke_basis, weights
from dtop_blockphase import iter_family
from dicke_common import is_stabilizer


def orth(M, tol=1e-9):
    if M.shape[0] == 0:
        return M
    Q, R = np.linalg.qr(M.conj().T)
    d = np.abs(np.diag(R))
    return Q[:, d > tol * max(1.0, d.max())].conj().T


def main():
    m = int(sys.argv[1])
    tmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    t0 = time.time()
    Bd = dicke_basis(m)
    w = weights(m)
    D = []
    for V, P in iter_family(m, tmax):
        D.append(V)
    Dict = np.concatenate(D)
    N = Dict.shape[0]
    Sym = Dict @ Bd.conj().T
    perp_n = np.linalg.norm(Dict - Sym @ Bd, axis=1)
    symidx = np.flatnonzero(perp_n < 1e-9)
    # independent symmetric states spanning V_m
    sel, basis = [], np.zeros((0, 1 << m), np.complex128)
    for i in symidx:
        cand = np.concatenate([basis, Dict[i][None, :]])
        if np.linalg.matrix_rank(cand, tol=1e-9) > basis.shape[0]:
            sel.append(int(i)); basis = cand
    V0 = orth(Dict[sel])
    print(f"m={m} tmax={tmax}: family {N}, V_m spanned by {len(sel)} symmetric states "
          f"({time.time()-t0:.0f}s)", flush=True)
    rng = np.random.default_rng(7)
    total = 0
    allsets = []
    for k in range(1, m - 4):
        tgt = (w == k).astype(np.complex128) / np.sqrt(np.sum(w == k)) \
              - (w == k + 4).astype(np.complex128) / np.sqrt(np.sum(w == k + 4))
        best = None
        for rs in range(restarts):
            cur = list(sel)
            Q = V0.copy()
            picked = []
            for it in range(12):
                res = tgt - Q.conj().T @ (Q @ tgt) if Q.shape[0] else tgt
                nr = np.linalg.norm(res)
                if nr < 1e-8:
                    break
                C = Dict @ res.conj()
                sp = Dict - (Dict @ Q.conj().T) @ Q
                den = np.linalg.norm(sp, axis=1) ** 2
                score = np.abs(C) ** 2 / np.maximum(den, 1e-12)
                score[den < 1e-9] = -1
                if rs > 0:
                    top = np.argsort(-score)[: 3 + rs]
                    j = int(top[rng.integers(len(top))])
                else:
                    j = int(np.argmax(score))
                picked.append(j)
                Q = orth(np.concatenate([Q, Dict[j][None, :]]))
            res = tgt - Q.conj().T @ (Q @ tgt)
            if np.linalg.norm(res) < 1e-8:
                # prune
                keep = list(picked)
                for j in list(keep):
                    trial = [x for x in keep if x != j]
                    Qt = orth(np.concatenate([V0] + [Dict[x][None, :] for x in trial])) if trial else V0
                    if np.linalg.norm(tgt - Qt.conj().T @ (Qt @ tgt)) < 1e-8:
                        keep = trial
                if best is None or len(keep) < len(best):
                    best = keep
        if best is None:
            print(f"  direction k={k}: NOT reached in {restarts} restarts", flush=True)
            return
        total += len(best)
        allsets.append(best)
        print(f"  direction k={k} (D^{m}_{k} - D^{m}_{k+4}): cost {len(best)}  [{time.time()-t0:.0f}s]",
              flush=True)
    union = sorted(set(sel) | set(j for s in allsets for j in s))
    R = Dict[union]
    stab = all(is_stabilizer(R[i], m) for i in range(R.shape[0]))
    Q, _ = np.linalg.qr(R.conj().T)
    resmax = max(float(np.linalg.norm(Bd[j] - Q @ (Q.conj().T @ Bd[j]))) for j in range(m + 1))
    size = len(union)
    print(f"RESULT m={m}: S(m) <= {size} = {len(sel)} + {total} (union {size})   "
          f"log2/m = {np.log2(size)/m:.4f}", flush=True)
    print(f"  VERIFY: {R.shape[0]} states, all stabilizer = {stab}, max residual of D^m_k = {resmax:.2e} "
          f"[{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
