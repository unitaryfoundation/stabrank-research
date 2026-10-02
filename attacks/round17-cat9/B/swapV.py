"""Swap local search for the SPAN RANK sigma of a subspace: least k such that k dictionary elements of the model S_1^a x S_3^b
span V = C^2 (x) G, where the first block (a plain qubit) is the free qubit and G = omega^{w} is the target of the remaining blocks.
(Transport lemma, B-s3-young.md: f(a,b) >= sigma_{a+1,b-1}.)   Objective: ||(I - P_span) Q_V||_F  (Q_V orthonormal basis of V).
usage: uv run python swapV.py blocks(first must be 1, e.g. 1,1,1,3) k seed [maxsteps]      hits -> hitsV_b<blocks>_k<k>_s<seed>.npz"""
import sys, os, time, itertools, numpy as np
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '2')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
blocks = [int(b) for b in sys.argv[1].split(',')]; assert blocks[0] == 1; t = len(blocks); k, seed = int(sys.argv[2]), int(sys.argv[3])
maxsteps = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
rng = np.random.default_rng(seed); t0 = time.time()
S = lib.stab_states(t); NS = len(S); Sc = S.conj().astype(np.complex64)
PAT = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks])); NP = len(PAT)
sw = np.ones(1)
for b in blocks: sw = np.kron(sw, np.sqrt(lib.MULT) if b == 3 else np.ones(2))
lib.ENC['I'] = np.eye(2, dtype=complex)
E = np.array([sw[:, None] * lib.enc(P) for P in PAT]); Eh = E.conj().transpose(0, 2, 1).astype(np.complex64)
shape = tuple(4 if b == 3 else 2 for b in blocks)
Wr = np.indices(shape).sum(0) - np.indices(shape)[0]                     # weight of the rest (first qubit excluded)
G = (lib.w8 ** Wr); V = np.stack([(np.indices(shape)[0] == j) * G for j in (0, 1)], -1).reshape(-1, 2) * sw[:, None]
QV = np.linalg.qr(V)[0]
NRM = np.array([np.einsum('si,ij,sj->s', S.conj(), E[p].conj().T @ E[p], S).real for p in range(NP)]).astype(np.float32)
def vec(p, s): return E[p] @ S[s]
def log(*a): print(f'[{time.time()-t0:7.0f}s]', *a, flush=True)
def resid(cur):
    A = np.array([vec(p, s) for p, s in cur]).T; Q, R = np.linalg.qr(A); Q = Q[:, np.abs(np.diag(R)) > 1e-10]
    return np.linalg.norm(QV - Q @ (Q.conj().T @ QV))
def best_add(others, topn=3):
    if others:
        A = np.array([vec(p, s) for p, s in others]).T; Q, R = np.linalg.qr(A); Q = Q[:, np.abs(np.diag(R)) > 1e-9]
    else: Q = np.zeros((len(QV), 0), complex)
    Rm = QV - Q @ (Q.conj().T @ QV); m = Rm.shape[1]
    M = np.concatenate([Rm, Q], 1).astype(np.complex64); out = []
    for p in range(NP):
        Gm = Sc @ (Eh[p] @ M)
        num = (np.abs(Gm[:, :m]) ** 2).sum(1); den = NRM[p] - (np.abs(Gm[:, m:]) ** 2).sum(1)
        sc = np.where(den > 1e-3 * NRM[p], num / np.maximum(den, 1e-12), -1)
        for (pp, ss) in others:
            if pp == p: sc[ss] = -1
        idx = np.argpartition(sc, -topn)[-topn:]; out += [(float(sc[i]), p, int(i)) for i in idx]
    out.sort(reverse=True); return out[:topn]
cur = []
for j in range(k):
    cand = best_add(cur, topn=5); c = cand[rng.integers(0, min(5, len(cand))) if j < k - 1 and seed else 0]; cur.append((c[1], c[2]))
res = resid(cur); best = res; log(f'blocks={blocks} k={k} seed={seed} dict={NP*NS} dimV=2: greedy residual {res:.6f}')
step = 0; nkick = 0
while step < maxsteps:
    improved = False
    for i in rng.permutation(k):
        step += 1; others = cur[:i] + cur[i + 1:]
        for sc, p, s in best_add(others):
            new = others + [(p, s)]; rn = resid(new)
            if rn < res - 1e-10: cur, res, improved = new, rn, True; break
        if improved: break
    if res < best - 1e-9: best = res; log(f'step {step} kicks {nkick}: residual {res:.8f}')
    if res < 1e-9:
        log('HIT', cur); np.savez(os.path.join(HERE, f'hitsV_b{sys.argv[1].replace(",", "")}_k{k}_s{seed}.npz'), pat=np.array([p for p, s in cur]), phi=np.array([S[s] for p, s in cur])); break
    if not improved:
        nkick += 1; mm = int(rng.integers(2, max(3, k // 4) + 1))
        for i in rng.choice(k, mm, replace=False): cur[i] = (int(rng.integers(NP)), int(rng.integers(NS)))
        res = resid(cur)
        if nkick % 20 == 0: log(f'  kick {nkick} (step {step}), best so far {best:.8f}')
log(f'done: best residual {best:.3e}, steps {step}, kicks {nkick}')
