"""Brute-force check: is t_m = 1_{|y|<=1} on F_2^m in the span of two stabilizer states?  (chi(W_{m+1}) <= 2 ?)
Enumerates ALL pairs of the N_m stabilizer states (N_3 = 1080, N_4 = 36720) with the existing enumerator
check_certificate_barrier.stabilizer_states.  Vectorised over v for each u:
  t in span(u,v)  <=>  (t - <u,t>u) parallel to (v - <u,v>u).
Also reports, for m = 3, all rank-2 decompositions found (count) as a sanity check of the m=3 identity (F1).
Run: uv run --with numpy python scripts/wstate_rank2_bruteforce.py [m]
"""
import sys, time, math
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_certificate_barrier import stabilizer_states


def target(m):
    D = 1 << m
    t = np.zeros(D, dtype=np.complex128)
    t[0] = 1
    for i in range(m):
        t[1 << i] = 1
    return t


def main(m):
    t0 = time.time()
    S = stabilizer_states(m).astype(np.complex128)  # (N, D), normalised rows
    N, D = S.shape
    t = target(m)
    print(f"m = {m}: {N} stabilizer states, D = {D}   [{time.time()-t0:.1f}s]")
    # rank 1?
    ov = np.abs(S.conj() @ t) ** 2
    print(f"  rank 1: max |<s,t>|^2 / |t|^2 = {ov.max()/np.vdot(t,t).real:.6f}  (1 would mean t is a stabilizer state)")
    found = 0
    examples = []
    St = S.conj() @ t                     # <u, t>
    G_t = np.vdot(t, t).real
    for a in range(N):
        u = S[a]
        r = t - St[a] * u                  # residual of t after projecting out u
        rn = np.vdot(r, r).real
        Vu = S @ u.conj()                  # <v, u>... we need <u, v> = sum u* v: use S @ u.conj() = <u,v> row-wise
        Vp = S - Vu[:, None] * u[None, :]  # residual of each v
        Vn = np.einsum('ij,ij->i', Vp, Vp.conj()).real
        ip = np.abs(Vp.conj() @ r) ** 2
        par = np.abs(ip - Vn * rn) < 1e-9 * max(1.0, rn)
        par &= Vn > 1e-9
        par[:a + 1] = False
        if par.any():
            found += int(par.sum())
            for b in np.nonzero(par)[0][:3]:
                if len(examples) < 5:
                    examples.append((a, int(b)))
        if a % 5000 == 0:
            print(f"    u index {a}/{N}, pairs found so far {found}  [{time.time()-t0:.1f}s]")
    print(f"  rank 2: number of unordered pairs (u,v) with t in span(u,v): {found}   [{time.time()-t0:.1f}s]")
    for (a, b) in examples:
        # solve for coefficients
        M = np.stack([S[a], S[b]], axis=1)
        c, res, rk, sv = np.linalg.lstsq(M, t, rcond=None)
        print(f"    example: u={a}, v={b}, coefficients {np.round(c, 4)}, residual {np.linalg.norm(M @ c - t):.2e}")
        print(f"      supp u = {np.nonzero(np.abs(S[a])>1e-9)[0].tolist()}, supp v = {np.nonzero(np.abs(S[b])>1e-9)[0].tolist()}")
    return found


if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    main(m)
