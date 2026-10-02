"""Swap local search + kicks for rank-k decompositions of T^{3t} in the S_3^t model.
usage: uv run python swap2.py blocks(e.g. 1,3,3) k seed [maxsteps] [npat]   (mixed model S_1^a x S_3^b)      (npat = number of random patterns screened per step, default all)
Metric: true Hilbert metric (grid functions weighted by sqrt multiplicities).  Hits saved to hits_t{t}_k{k}_s{seed}.npz"""
import sys, os, time, numpy as np
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '2')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
blocks = [int(b) for b in sys.argv[1].split(',')]; t = len(blocks); k, seed = int(sys.argv[2]), int(sys.argv[3])
maxsteps = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
rng = np.random.default_rng(seed); t0 = time.time()
S = lib.stab_states(t); NS = len(S); Sc = S.conj().astype(np.complex64)
import itertools
PAT = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks])); NP = len(PAT); npat = int(sys.argv[5]) if len(sys.argv) > 5 else NP
sw = np.ones(1)
for b in blocks: sw = np.kron(sw, np.sqrt(lib.MULT) if b == 3 else np.ones(2))
lib.ENC['I'] = np.eye(2, dtype=complex)
E = np.array([sw[:, None] * lib.enc(P) for P in PAT])                       # (NP, 4^t, 2^t)
Eh = E.conj().transpose(0, 2, 1).astype(np.complex64)
Wg = np.indices(tuple(4 if b == 3 else 2 for b in blocks)).sum(0).ravel(); tgt = sw * lib.w8 ** Wg; tn = np.linalg.norm(tgt); tgt = tgt / tn
NRM = np.array([np.einsum('si,ij,sj->s', S.conj(), E[p].conj().T @ E[p], S).real for p in range(NP)]).astype(np.float32)   # (NP, NS)
def vec(p, s): return E[p] @ S[s]
def log(*a):
    print(f'[{time.time()-t0:7.0f}s]', *a, flush=True)

def resid(cur):
    A = np.array([vec(p, s) for p, s in cur]).T
    c = np.linalg.lstsq(A, tgt, rcond=None)[0]; return np.linalg.norm(A @ c - tgt)

def best_add(others, tabu=(), pats=None, topn=1):
    """best dictionary element to add to `others`; returns list of (score, p, s), and r2 of the others."""
    if others:
        A = np.array([vec(p, s) for p, s in others]).T; Q, R = np.linalg.qr(A)
        Q = Q[:, np.abs(np.diag(R)) > 1e-9]
        r = tgt - Q @ (Q.conj().T @ tgt)
    else: Q = np.zeros((len(tgt), 0), complex); r = tgt.copy()
    M = np.concatenate([r[:, None], Q], 1).astype(np.complex64)
    pats = range(NP) if pats is None else pats; out = []
    for p in pats:
        G = Sc @ (Eh[p] @ M)                                               # (NS, 1+k')
        num = np.abs(G[:, 0]) ** 2; den = NRM[p] - (np.abs(G[:, 1:]) ** 2).sum(1)
        sc = np.where(den > 1e-3 * NRM[p], num / np.maximum(den, 1e-12), -1)
        for (pp, ss) in tabu:
            if pp == p: sc[ss] = -1
        for (pp, ss) in others:
            if pp == p: sc[ss] = -1
        idx = np.argpartition(sc, -topn)[-topn:]
        out += [(float(sc[i]), p, int(i)) for i in idx]
    out.sort(reverse=True); return out[:topn], float(np.linalg.norm(r))

# greedy start (OMP) with a little randomness
cur = []
for j in range(k):
    cand, _ = best_add(cur, topn=5); c = cand[rng.integers(0, min(5, len(cand))) if j < k - 1 and seed else 0]; cur.append((c[1], c[2]))
res = resid(cur); best = res; log(f'blocks={blocks} k={k} seed={seed} dict={NP*NS}: greedy residual {res:.6f}')
step = 0; stall = 0; nkick = 0
while step < maxsteps:
    improved = False
    for i in rng.permutation(k):
        step += 1
        others = cur[:i] + cur[i + 1:]
        pats = None if npat >= NP else rng.choice(NP, npat, replace=False)
        cand, r_o = best_add(others, pats=pats, topn=3)
        for sc, p, s in cand:
            new = others + [(p, s)]; rn = resid(new)
            if rn < res - 1e-10:
                cur, res, improved = new, rn, True; break
        if improved: break
    if res < best - 1e-9:
        best = res; log(f'step {step} kicks {nkick}: residual {res:.8f}')
    if res < 1e-9:
        A = np.array([vec(p, s) for p, s in cur]).T; c = np.linalg.lstsq(A, tgt, rcond=None)[0]
        log('HIT', cur, 'residual', np.linalg.norm(A @ c - tgt))
        np.savez(os.path.join(HERE, f'hits_b{sys.argv[1].replace(",", "")}_k{k}_s{seed}.npz'), pat=np.array([p for p, s in cur]), phi=np.array([S[s] for p, s in cur]), coef=c * tn)
        break
    if not improved:
        nkick += 1; m = int(rng.integers(1, max(2, k // 3) + 1)); TOP = int(os.environ.get('TOP', 8))
        keep = [cur[i] for i in sorted(rng.choice(k, k - m, replace=False))]          # ruin and recreate
        for _ in range(m):
            cand, _r = best_add(keep, topn=TOP); c = cand[int(rng.integers(len(cand)))]; keep.append((c[1], c[2]))
        cur = keep
        res = resid(cur)
        if nkick % 10 == 0: log(f'  kick {nkick} (step {step}), best so far {best:.8f}')
log(f'done: best residual {best:.3e}, steps {step}, kicks {nkick}')
