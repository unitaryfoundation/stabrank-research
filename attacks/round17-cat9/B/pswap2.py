"""Profile-restricted swap search with an explicit profile: n_P terms with code pattern P (P runs over the S_3-block patterns in
lib order Z,X,Y (x) ...; S_1 blocks carry the letter I), only the logical stabilizer states move.
usage: pswap2.py blocks profile seed maxsteps       e.g.  pswap2.py 1,1,3,3 112112112 1 30000      (digits, row-major)
Hits -> phit2_b<blocks>_<profile>_s<seed>.npz (pat as strings, phi, coef), verify with verify.py."""
import sys, os, time, itertools, numpy as np
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
blocks = [int(b) for b in sys.argv[1].split(',')]; t = len(blocks); prof = [int(c) for c in sys.argv[2]]; seed, maxsteps = int(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed); t0 = time.time(); lib.ENC['I'] = np.eye(2, dtype=complex)
S = lib.stab_states(t); NS = len(S); Sc = S.conj()
ALL = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks])); assert len(prof) == len(ALL)
PAT = [P for P, n in zip(ALL, prof) for _ in range(n)]; k = len(PAT)
sw = np.ones(1)
for b in blocks: sw = np.kron(sw, np.sqrt(lib.MULT) if b == 3 else np.ones(2))
E = [sw[:, None] * lib.enc(P) for P in PAT]; Eh = [e.conj().T for e in E]
NRM = [np.einsum('si,ij,sj->s', Sc, Eh[i] @ E[i], S).real for i in range(k)]
Wg = np.indices(tuple(4 if b == 3 else 2 for b in blocks)).sum(0).ravel(); tgt = sw * lib.w8 ** Wg; tn = np.linalg.norm(tgt); tgt /= tn
def resid(cur):
    A = np.array([E[i] @ S[s] for i, s in enumerate(cur)]).T; c = np.linalg.lstsq(A, tgt, rcond=None)[0]; return np.linalg.norm(A @ c - tgt), c
cur = [int(rng.integers(NS)) for _ in range(k)]; res, _ = resid(cur); best = res; step = 0; nk = 0
while step < maxsteps:
    improved = False
    for i in rng.permutation(k):
        step += 1
        A = np.array([E[j] @ S[s] for j, s in enumerate(cur) if j != i]).T; Q, R = np.linalg.qr(A); Q = Q[:, np.abs(np.diag(R)) > 1e-9]
        r = tgt - Q @ (Q.conj().T @ tgt); G = Sc @ (Eh[i] @ np.concatenate([r[:, None], Q], 1))
        den = NRM[i] - (np.abs(G[:, 1:]) ** 2).sum(1); sc = np.where(den > 1e-6 * NRM[i], np.abs(G[:, 0]) ** 2 / np.maximum(den, 1e-12), -1); sc[cur[i]] = -1
        s = int(np.argmax(sc)); new = cur[:i] + [s] + cur[i + 1:]; rn, _ = resid(new)
        if rn < res - 1e-10: cur, res, improved = new, rn, True; break
    if res < best - 1e-9: best = res
    if res < 1e-9:
        r_, c = resid(cur); print(f'[{time.time()-t0:.0f}s] HIT profile {sys.argv[2]} k={k} residual {r_:.2e} steps {step}', flush=True)
        np.savez(os.path.join(HERE, f'phit2_b{"".join(map(str, blocks))}_{sys.argv[2]}_s{seed}.npz'), pat=np.array([''.join(P) for P in PAT]), phi=S[cur], coef=c * tn); break
    if not improved:
        nk += 1
        for i in rng.choice(k, int(rng.integers(1, max(2, k // 4) + 1)), replace=False): cur[i] = int(rng.integers(NS))
        res, _ = resid(cur)
print(f'[{time.time()-t0:.0f}s] done profile {sys.argv[2]} k={k} seed {seed}: best residual {best:.3e} steps {step} kicks {nk}', flush=True)
