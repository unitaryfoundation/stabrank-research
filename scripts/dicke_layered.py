"""Layered chain psi_m = sum_{j=0}^m (-1)^j |+>^{(x) j} |0>^{(x) (m-j)}  (route D3, R8): exact F, small-rank exclusion,
and upper bounds from the complete-dictionary local search.
  psi_m(x) = sum_{j >= l(x)} (-1)^j 2^{-j/2},  l(x) = index of the highest set bit (0 for x = 0): full support.
Rank-r exclusion by brute force (r = 2, 3): psi in span(s_1..s_r) iff the projection of psi orthogonal to
span(s_1..s_{r-1}) is parallel to the projection of some s_r (vectorised over all stabilizer states s_r).
Run: uv run --with numpy python -u scripts/dicke_layered.py m [--brute r] [--ls kmin kmax restarts]
"""
import sys, time, argparse, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from wstate_common import affine_subspaces, PhaseSpace
from dicke_fidelity import stab_fidelity
from dicke_local_search import search, I4


def psi(m):
    D = 1 << m
    v = np.zeros(D, dtype=np.complex128)
    for x in range(D):
        l = x.bit_length()
        v[x] = sum((-1) ** j * 2 ** (-j / 2) for j in range(l, m + 1))
    return v


def all_states(m):
    """all stabilizer states (mod global phase) as rows of a dense matrix, unit norm."""
    rows = []
    for A in affine_subspaces(m):
        PS = PhaseSpace(A)
        phis = PS.root_phases(use_symmetry=False)          # phi(z=0) = 0
        M = np.zeros((phis.shape[0], 1 << m), dtype=np.complex128)
        M[:, A.pts] = I4[phis.astype(np.int64)] / np.sqrt(1 << A.d)
        rows.append(M)
    return np.concatenate(rows)


def brute(m, r, log):
    S = all_states(m)
    t = psi(m)
    t = t / np.linalg.norm(t)
    log(f"  m={m}: {S.shape[0]} stabilizer states; rank-{r} brute force")
    N = S.shape[0]
    found = 0
    t0 = time.time()
    if r == 1:
        return int((np.abs(S.conj() @ t) > 1 - 1e-9).sum())
    if r == 2:
        for a in range(N):
            s1 = S[a]
            pt = t - s1 * (s1.conj() @ t)
            P = S - np.outer(S @ s1.conj(), s1)
            nrm = np.einsum('ij,ij->i', P, P.conj()).real
            ip = np.abs(P.conj() @ pt) ** 2
            hit = (ip > (np.linalg.norm(pt) ** 2) * nrm - 1e-9) & (nrm > 1e-9) & (np.linalg.norm(pt) > 1e-9)
            found += int(hit.sum())
        return found // 2
    if r == 3:
        for a, b in itertools.combinations(range(N), 2):
            Q, _ = np.linalg.qr(np.stack([S[a], S[b]]).T)
            pt = t - Q @ (Q.conj().T @ t)
            if np.linalg.norm(pt) < 1e-9:
                continue
            P = S - (S @ Q.conj()) @ Q.T
            nrm = np.einsum('ij,ij->i', P, P.conj()).real
            ip = np.abs(P.conj() @ pt) ** 2
            hit = (ip > (np.linalg.norm(pt) ** 2) * nrm - 1e-9) & (nrm > 1e-9)
            found += int(hit.sum())
        return found // 3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int)
    ap.add_argument("--brute", type=int, default=0)
    ap.add_argument("--ls", type=int, nargs=3, default=None)
    ap.add_argument("--noF", action="store_true")
    a = ap.parse_args()
    log = lambda s: print(s, flush=True)
    t0 = time.time()
    v = psi(a.m)
    if not a.noF:
        F = stab_fidelity(v, a.m)
        log(f"m={a.m}: F(psi_m) = {F:.6f}, 1/F = {1/F:.3f}, so chi >= {int(np.ceil(1/F - 1e-9))}  [{time.time()-t0:.0f}s]")
    for r in range(1, a.brute + 1):
        n = brute(a.m, r, log)
        log(f"m={a.m}: rank-{r} decompositions (brute force, unordered): {n}  -> chi {'<=' if n else '>'} {r}  [{time.time()-t0:.0f}s]")
    if a.ls:
        kmin, kmax, restarts = a.ls
        for k in range(kmin, kmax + 1):
            ok = search(a.m, k, restarts, seed=k, log=log, target_vec=v)
            log(f"m={a.m}: local search k={k}: {'FOUND -> chi <= %d' % k if ok else 'nothing'}  [{time.time()-t0:.0f}s]")
            if ok:
                break


if __name__ == "__main__":
    main()
