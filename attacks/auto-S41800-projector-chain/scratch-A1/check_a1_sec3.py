"""Referee A1, check 2: Section 3. Gate-level M_h on c_k, its normalisation and operator norm,
the error bounds before (3) and (3) itself under complex noise of norm 2^(-3k).
Run: uv run python scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41800-projector-chain/scratch-A1/check_a1_sec3.py
"""
import math, random
from a1lib import build, par

def M(c, j, f):
    """f: dict (x,y,z)->amp on 3k qubits. Returns dict (row, bucket)->amp on (k,k,ell) qubits, gate by gate."""
    k, K, r, D, sigma, hs, hv = [c[t] for t in "k K r D sigma hs hv".split()]
    g = {}                                   # project z against 2^(-r/2) sum_d sigma(d) <d|
    for (x, y, z), amp in f.items():
        if z in sigma: g[(x, y)] = g.get((x, y), 0) + amp*sigma[z]*2**(-r/2)
    st = {(x, y, x, y): amp for (x, y), amp in g.items()}                # CNOT copy into the work register
    st = {(x, y, wx, wy, hv(hs[j], wx+(wy << k))): amp for (x, y, wx, wy), amp in st.items()}   # hash
    g2 = {}                                  # postselect the 2k work qubits against <+|^(2k)
    for (x, y, wx, wy, v), amp in st.items(): g2[(x, y, v)] = g2.get((x, y, v), 0) + amp*2**(-k)
    out = {}                                 # Hadamards on y, CNOT y->x, reorder to (b, b+x)
    for (x, y, v), amp in g2.items():
        for b in range(K):
            key = (b+((b ^ x) << k), v)
            out[key] = out.get(key, 0) + amp*(-1)**par(b & y)*2**(-k/2)
    return out

def norm(dct): return math.sqrt(sum(abs(v)**2 for v in dct.values()))
def diff(p, q): return {t: p.get(t, 0)-q.get(t, 0) for t in set(p) | set(q)}

def run(k, gens, trials=5):
    c = build(k, gens); N, K, r, D, Bell, Sd, Sec, sigma = [c[t] for t in "N K r D Bell Sd Sec sigma".split()]
    ell, J, hs, hv, assign = [c[t] for t in "ell J hs hv assign".split()]
    ck = {(x, y, z): (-1)**par(x & y & z)*2**(-1.5*k) for x in range(K) for y in range(K) for z in range(K)}
    V = []
    for j in range(J):
        Vj = {}
        for a in Sec:
            for i in range(N):
                if Bell[i][a]: Vj[(i, hv(hs[j], a))] = Vj.get((i, hv(hs[j], a)), 0) + Bell[i][a]*2**(-k/2)
        V.append(Vj)
        Mc = M(c, j, ck)
        assert norm(diff(Mc, {t: v*2**((r-5*k)/2) for t, v in Vj.items()})) < 1e-12, "M_h c_k normalisation"
    # operator norm of M_h by power iteration on M^dagger M (M is real here)
    cols = {t: M(c, 0, {t: 1.0}) for t in ck}
    v = {t: random.gauss(0, 1) for t in ck}
    for _ in range(40):
        w = {}
        for t, vt in v.items():
            for s, a in cols[t].items(): w[s] = w.get(s, 0) + a*vt
        v2 = {t: sum(a*w.get(s, 0) for s, a in cols[t].items()) for t in ck}
        lam = norm(v2)/norm(v); nv = norm(v2); v = {t: x/nv for t, x in v2.items()}
    print(f"k={k} r={r}: M_h c_k = 2^((r-5k)/2) V_h ok for all {J} hashes; ||M_h||_op ~ {math.sqrt(lam):.6f}, 2^-k = {2.0**-k}")
    U = {(i, a): Bell[i][a]*2**(-k/2) for i in range(N) for a in Sec if Bell[i][a]}
    worst = 0.0; e = J*2**(-(k+r)/2)
    for _ in range(trials):
        eta = {t: complex(random.gauss(0, 1), random.gauss(0, 1)) for t in ck}
        sc = 2**(-3*k)/norm(eta); f = {t: ck[t]+sc*eta[t] for t in ck}
        Uh = {}
        for j in range(J):
            Vh = {t: v*2**((5*k-r)/2) for t, v in M(c, j, f).items()}
            assert norm(diff(Vh, V[j])) <= 2**(-(k+r)/2)*(1+1e-9)
            inv = {hv(hs[j], a): a for a in Sec if assign[a] == j}        # decoder L_h
            for (i, bkt), amp in Vh.items():
                if bkt in inv: Uh[(i, inv[bkt])] = Uh.get((i, inv[bkt]), 0) + amp
        assert norm(diff(Uh, U)) <= e*(1+1e-9)
        rows = {}
        for (i, a), amp in Uh.items(): rows.setdefault(a, []).append((i, amp))
        X = {}                                                             # 2^r Uh Uh^t (plain transpose)
        for a, lst in rows.items():
            for i, p in lst:
                for i2, q in lst: X[(i, i2)] = X.get((i, i2), 0) + 2**r*p*q
        for dd in D:
            if dd:
                for i in range(N):
                    for i2 in range(N):
                        if Sd[dd][i][i2]: X[(i, i2)] = X.get((i, i2), 0) - sigma[dd]
        err = norm(diff(X, {(i, i): 1 for i in range(N)}))
        assert err <= 2**r*(2*e+e*e)*(1+1e-9); worst = max(worst, err)
    print(f"   noise 2^(-3k): max ||X-Y||_F = {worst:.3e} <= 2^r(2e+e^2) = {2**r*(2*e+e*e):.3e}; ||Y||_F = {2**k}")

random.seed(7)
run(2, [0b11]); run(3, [0b111]); run(3, [0b011, 0b110], trials=3)
