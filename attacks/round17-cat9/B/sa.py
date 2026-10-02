"""Simulated annealing (BSS-style Pauli-projector moves) for rank-k decompositions in the mixed Young model S_1^a x S_3^b.
state: k terms (pattern, phi).  moves: phi -> (I + sP) phi (random signed Pauli, skipped if 0), or change one block's code.
objective: squared least-squares residual of the normalised target (Hilbert metric).
usage: sa.py blocks k seed nsteps [beta0 beta1] [restarts]"""
import sys, os, time, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
blocks = [int(b) for b in sys.argv[1].split(',')]; t = len(blocks); k, seed, nsteps = int(sys.argv[2]), int(sys.argv[3]), int(float(sys.argv[4]))
b0, b1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (50., 5000.); restarts = int(sys.argv[7]) if len(sys.argv) > 7 else 10**6
rng = np.random.default_rng(seed); t0 = time.time(); lib.ENC['I'] = np.eye(2, dtype=complex)
S = lib.stab_states(t); NS = len(S); N = 1 << t
def key(v):
    nz = np.flatnonzero(np.abs(v) > 1e-9)[0]; return (np.round(v / v[nz], 5) + (0.0 + 0.0j)).tobytes()
KEY = {key(v): i for i, v in enumerate(S)}
PAT = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks])); NP = len(PAT); PIDX = {P: i for i, P in enumerate(PAT)}
sw = np.ones(1)
for b in blocks: sw = np.kron(sw, np.sqrt(lib.MULT) if b == 3 else np.ones(2))
E = np.array([sw[:, None] * lib.enc(P) for P in PAT])
Wg = np.indices(tuple(4 if b == 3 else 2 for b in blocks)).sum(0).ravel(); tgt = sw * lib.w8 ** Wg; tn = np.linalg.norm(tgt); tgt /= tn
idx = np.arange(N); SIGN = np.array([[(-1) ** bin(i & z).count('1') for i in range(N)] for z in range(N)])
PH = np.array([[1j ** bin(x & z).count('1') for z in range(N)] for x in range(N)])       # makes X^x Z^z Hermitian
NB = {}
def neighbour(s, x, z, sg):
    kk = (s, x, z, sg)
    if kk not in NB:
        v = S[s]; pv = np.empty(N, complex); pv[idx ^ x] = SIGN[z] * v; w = v + sg * PH[x, z] * pv
        NB[kk] = KEY[key(w)] if np.abs(w).max() > 1e-9 else -1
    return NB[kk]
def vec(p, s): v = E[p] @ S[s]; return v / np.linalg.norm(v)
def res2(A):
    G = A.conj().T @ A; b = A.conj().T @ tgt
    try: c = np.linalg.solve(G + 1e-12 * np.eye(len(G)), b)
    except np.linalg.LinAlgError: return 1.0
    return max(0.0, 1 - (b.conj() @ c).real)
def log(*a): print(f'[{time.time()-t0:7.0f}s]', *a, flush=True)
best_all = 1.0; S3 = [j for j, b in enumerate(blocks) if b == 3]
for rs in range(restarts):
    cur = [(int(rng.integers(NP)), int(rng.integers(NS))) for _ in range(k)]; A = np.array([vec(p, s) for p, s in cur]).T; r = res2(A); best = r
    for step in range(nsteps):
        beta = b0 * (b1 / b0) ** (step / nsteps); i = int(rng.integers(k)); p, s = cur[i]
        if S3 and rng.random() < 0.15:
            j = S3[int(rng.integers(len(S3)))]; P = list(PAT[p]); P[j] = 'ZXY'[('ZXY'.index(P[j]) + int(rng.integers(1, 3))) % 3]; p2, s2 = PIDX[tuple(P)], s
        else:
            x, z = int(rng.integers(N)), int(rng.integers(N))
            if x == 0 and z == 0: continue
            s2 = neighbour(s, x, z, 1 if rng.random() < 0.5 else -1); p2 = p
            if s2 < 0: continue
        old = A[:, i].copy(); A[:, i] = vec(p2, s2); r2 = res2(A)
        if r2 <= r or rng.random() < np.exp(-beta * (r2 - r)): cur[i] = (p2, s2); r = r2; best = min(best, r)
        else: A[:, i] = old
        if r < 1e-16 * 1e4:
            B = np.array([E[p] @ S[s] for p, s in cur]).T; c = np.linalg.lstsq(B, tgt, rcond=None)[0]; rr = np.linalg.norm(B @ c - tgt)
            if rr < 1e-9:
                log(f'HIT restart {rs} step {step} residual {rr:.2e}', cur)
                np.savez(os.path.join(HERE, f'sahit_b{"".join(map(str, blocks))}_k{k}_s{seed}.npz'), pat=np.array([p for p, s in cur]), phi=np.array([S[s] for p, s in cur]), coef=c * tn); sys.exit()
    best_all = min(best_all, best); log(f'restart {rs}: final res2 {r:.5f}, best {best:.5f} (all restarts {best_all:.5f})')
