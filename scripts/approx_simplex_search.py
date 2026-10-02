"""Search for sublinear approximations of W_n over a rich dictionary of simplex-type
stabilizer states: uniform on A_I = {odd-weight x supported in I}, |I|=b, with all
real quadratic phase patterns (+-1).  Local search for the best r-subset."""
import sys, itertools, numpy as np

def dictionary(n, bmax):
    D = 1 << n
    out = []
    for b in range(1, bmax+1):
        m = b-1
        pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
        Y = np.array(list(itertools.product([0,1], repeat=m)), dtype=np.int8) if m else np.zeros((1,0),np.int8)
        for I in itertools.combinations(range(n), b):
            # x = e_{I[-1]} + sum y_k (e_{I[k]} + e_{I[-1]})
            idx = np.zeros(len(Y), dtype=np.int64)
            for r_, y in enumerate(Y):
                x = 1 << I[-1]
                for k in range(m):
                    if y[k]: x ^= (1 << I[k]) | (1 << I[-1])
                idx[r_] = x
            for lin in itertools.product([0,1], repeat=m):
                for qu in itertools.product([0,1], repeat=len(pairs)):
                    e = (Y @ np.array(lin, dtype=np.int64)) % 2
                    for t,(i,j) in enumerate(pairs):
                        if qu[t]: e = (e + Y[:,i]*Y[:,j]) % 2
                    v = np.zeros(D); v[idx] = (1-2*e)*2.0**(-m/2)
                    out.append(v)
    return np.array(out)

def best_subset(S, W, r, restarts=25, seed=0):
    rng = np.random.default_rng(seed); N = S.shape[0]; best=0.0; bi=None
    for t in range(restarts):
        idx = [] if t==0 else list(rng.choice(N, r, replace=False))
        while len(idx) < r:
            Q = np.linalg.qr(S[idx].T)[0] if idx else np.zeros((S.shape[1],0))
            Wr = W - Q @ (Q.T @ W); R = S - (S @ Q) @ Q.T
            nr = np.linalg.norm(R, axis=1); g = nr > 1e-7
            sc = np.zeros(N); sc[g] = (R[g] @ Wr)**2 / nr[g]**2
            idx.append(int(np.argmax(sc)))
        cur = float(np.sum((np.linalg.qr(S[idx].T)[0].T @ W)**2))
        for _ in range(20):
            imp = False
            for p in range(r):
                base = [idx[q] for q in range(r) if q != p]
                Q = np.linalg.qr(S[base].T)[0] if base else np.zeros((S.shape[1],0))
                b0 = float(np.sum((Q.T @ W)**2)) if base else 0.0
                Wr = W - Q @ (Q.T @ W); R = S - (S @ Q) @ Q.T
                nr = np.linalg.norm(R, axis=1); g = nr > 1e-7
                sc = np.zeros(N); sc[g] = (R[g] @ Wr)**2 / nr[g]**2
                j = int(np.argmax(sc))
                if b0 + sc[j] > cur + 1e-12: idx[p], cur, imp = j, b0+sc[j], True
            if not imp: break
        if cur > best: best, bi = cur, list(idx)
    return best, bi

if __name__ == "__main__":
    n = int(sys.argv[1]); bmax = int(sys.argv[2]); rmax = int(sys.argv[3])
    S = dictionary(n, bmax)
    W = np.zeros(1 << n); 
    for i in range(n): W[1 << i] = 1
    W /= np.sqrt(n)
    print(f"n={n} dictionary {S.shape[0]} states (b<={bmax}, real phases)", flush=True)
    for r in range(1, rmax+1):
        v, idx = best_subset(S, W, r, seed=r)
        print(f"  n={n} r={r}: F_r={v:.6f}  err^2={1-v:.6f}  delta={np.sqrt(max(0,1-v)):.4f}", flush=True)
