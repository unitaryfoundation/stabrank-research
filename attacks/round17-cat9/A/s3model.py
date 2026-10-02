"""Termwise S_3^b-symmetric model for cat_m, m = 3b + s (s singleton qubits): by route 23 (3.1) every invariant stabilizer
state is (Enc_{P_1} x ... x Enc_{P_b} x I^s) t with t a (b+s)-qubit stabilizer state, P_i in {Z,X,Y}.
Coordinates: orthonormal weight basis of Sym^3 per block (dim 4), so the invariant space has dim 4^b 2^s.
Full-vocabulary heat-bath SA over r slots; cost = least-squares residual.
usage: s3model.py b s r chains moves seed [plant]"""
import sys, os, time, itertools, numpy as np
os.environ.setdefault('OMP_NUM_THREADS', '1')
HERE = os.path.dirname(os.path.abspath(__file__)); CH = 100000

def stab_states(n):
    """all n-qubit stabilizer states (normalised), via affine subspace + quadratic phase enumeration; deduplicated."""
    D = 2 ** n; out = {}
    idx = np.arange(D); bits = np.array([[(x >> (n - 1 - q)) & 1 for q in range(n)] for x in range(D)])
    # subspaces via reduced row echelon bases
    def subspaces(k):
        res = []
        for piv in itertools.combinations(range(n), k):
            free = [[c for c in range(p + 1, n) if c not in piv] for p in piv]
            for vals in itertools.product(*[itertools.product([0, 1], repeat=len(f)) for f in free]):
                B = []
                for p, f, v in zip(piv, free, vals):
                    row = [0] * n; row[p] = 1
                    for c, b in zip(f, v): row[c] = b
                    B.append(row)
                res.append(np.array(B, dtype=int).reshape(k, n))
        return res
    for k in range(n + 1):
        for B in subspaces(k):
            coords = np.array(list(itertools.product([0, 1], repeat=k)), dtype=int).reshape(2 ** k, k)
            pts = (coords @ B) % 2 if k else np.zeros((1, n), int)
            code = pts @ (1 << np.arange(n - 1, -1, -1))
            piv = [int(np.argmax(r)) for r in B]; others = [q for q in range(n) if q not in piv]
            shifts = set()
            for sh in itertools.product([0, 1], repeat=len(others)):
                s = 0
                for q, b in zip(others, sh): s |= b << (n - 1 - q)
                shifts.add(s)
            pairs = list(itertools.combinations(range(k), 2))
            for lin in itertools.product(range(4), repeat=k):
                for qd in itertools.product([0, 1], repeat=len(pairs)):
                    ph = coords @ np.array(lin, dtype=int) if k else np.zeros(1, int)
                    for (a, b), e in zip(pairs, qd): ph = ph + 2 * e * coords[:, a] * coords[:, b]
                    amp = 1j ** (ph % 4)
                    for s in shifts:
                        v = np.zeros(D, complex); v[code ^ s] = amp / np.sqrt(len(code)); out[tuple(np.round(v * 4 * np.sqrt(D)).astype(complex))] = v
    return np.array(list(out.values()))

def enc(P):
    """4x2 isometry Sym-coords <- qubit: |0> -> |p+>^3, |1> -> |p->^3 in the orthonormal weight basis."""
    pm = {'Z': [(1, 0), (0, 1)], 'X': [(1, 1), (1, -1)], 'Y': [(1, 1j), (1, -1j)]}[P]
    cols = []
    for a, b in pm:
        nrm = np.sqrt(abs(a) ** 2 + abs(b) ** 2)
        cols.append([np.sqrt([1, 3, 3, 1][w]) * (a / nrm) ** (3 - w) * (b / nrm) ** w for w in range(4)])
    return np.array(cols).T

def target(b, s):
    dims = [4] * b + [2] * s; v = np.zeros(dims, complex)
    for w in itertools.product(*[range(d) for d in dims]):
        tot = sum(w)
        if tot % 2 == 0: v[w] = 1j ** (tot // 2) * np.prod([np.sqrt([1, 3, 3, 1][x]) for x in w[:b]])
    v = v.reshape(-1); return v / np.linalg.norm(v)

def vocabulary(b, s):
    S = stab_states(b + s); vs = []; big = len(S) * 3 ** b > 200000
    for types in itertools.product('ZXY', repeat=b):
        T = S.reshape([len(S)] + [2] * (b + s))
        for q, P in enumerate(types):
            T = np.moveaxis(np.tensordot(T, enc(P), axes=([q + 1], [1])), -1, q + 1)
        vs.append(T.reshape(len(S), -1).astype(np.complex64 if big else complex))
    V = np.concatenate(vs); del vs
    if big: return V      # Enc_P are isometries, so rows are normalised; no duplicates since Rep_P(3) meet in 0
    V /= np.linalg.norm(V, axis=1)[:, None]
    # dedupe up to phase
    j = np.argmax(np.abs(V) > 1e-9, axis=1); ph = V[np.arange(len(V)), j]; C = V / (ph / np.abs(ph))[:, None]
    _, keep = np.unique(np.round(C * 1e6).view(float).reshape(len(V), -1), axis=0, return_index=True)
    return V[np.sort(keep)]

def anneal(V, psi, r, moves, rng, T0=0.05, T1=0.002):
    N = len(V); cur = list(rng.integers(N, size=r)); best = (9.0, None); Vc = V.conj()
    for it in range(moves):
        T = np.exp(np.log(T0) + (np.log(T1) - np.log(T0)) * it / moves); j = rng.integers(r)
        others = V[[c for i, c in enumerate(cur) if i != j]].T
        Q, R_ = np.linalg.qr(others); Q = Q[:, np.abs(np.diag(R_)) > 1e-9]
        R = psi - Q @ (Q.conj().T @ psi)
        num = np.empty(N); den = np.empty(N); Rc = R.astype(Vc.dtype); Qc = Q.astype(Vc.dtype)
        for a in range(0, N, CH):
            num[a:a + CH] = np.abs(Vc[a:a + CH] @ Rc) ** 2; den[a:a + CH] = 1 - np.sum(np.abs(Vc[a:a + CH] @ Qc) ** 2, axis=1)
        gain = np.where(den > 1e-9, num / np.maximum(den, 1e-9), 0.0)
        en = np.sqrt(np.maximum(np.vdot(R, R).real - gain, 0.0))
        w = np.exp(-(en - en.min()) / T); c = rng.choice(N, p=w / w.sum()); cur[j] = c
        if en[c] < best[0]: best = (en[c], list(cur))
        if en[c] < (1e-7 if V.dtype == np.complex128 else 2e-3): break
    return best

if __name__ == '__main__':
    b, s, r, chains, moves, seed = map(int, sys.argv[1:7]); plant = len(sys.argv) > 7
    t0 = time.time(); V = vocabulary(b, s); V = V.astype(np.complex64) if len(V) > 200000 else V; psi = target(b, s); rng = np.random.default_rng(seed)
    print(f"S_3^{b} x 1^{s} model for cat_{3*b+s}: vocabulary {len(V)} rays in dim {V.shape[1]}, span rank {np.linalg.matrix_rank(V[rng.choice(len(V), min(len(V), 2000), replace=False)], 1e-8)} ({time.time()-t0:.0f}s)", flush=True)
    if plant:   # planted positive control: random real-ish combination of r vocabulary vectors
        pl = rng.choice(len(V), r, replace=False); psi = (rng.normal(size=r) + 1j * rng.normal(size=r)) @ V[pl]; psi /= np.linalg.norm(psi); print('planted', sorted(pl))
    res = []
    for c in range(chains):
        e, cur = anneal(V, psi, r, moves, rng); res.append(e)
        print(f" chain {c}: best residual {e:.5f} ({time.time()-t0:.0f}s)", flush=True)
        if e < (1e-7 if V.dtype == np.complex128 else 2e-3):
            M = V[cur].astype(complex).T; cc = np.linalg.lstsq(M, psi, rcond=None)[0]; print(' float64 recheck residual', np.linalg.norm(M @ cc - psi))
            np.save(os.path.join(HERE, f"S3HIT_b{b}s{s}_r{r}{'_plant' if plant else ''}.npy"), V[cur]); print(' HIT', sorted(cur)); 
            if plant: break
    print(f"RESULT b={b} s={s} r={r}{' plant' if plant else ''}: hits {sum(e < 1e-7 for e in res)}/{len(res)}, floor {min(res):.5f}, {time.time()-t0:.0f}s")
