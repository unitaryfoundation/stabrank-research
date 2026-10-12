#!/usr/bin/env python3
"""Round 29 route 46: independent re-check of S1325 (one-ancilla lifts of V_4, S0940).
Lift menus are NOT taken from S1329: every stabilizer ray s~ on 5 qubits (ancilla = last bit,
support dim >= 4, own enumerator r29_46_lib) with s~(.,0) + phi1 s~(.,1) = sigma s_l is found by
brute force.  Then for every cell vector c with values in {a + phi1 b : a, b in {0,1}} and depth
e = -min v(beta_l) >= 3, all 4-tuples of menu entries with t~ = sum_l beta_l s~_l / sigma_l in
{0,1}^32 are counted (exact Gaussian integers, meet in the middle keyed on the y = 0 slice).
Usage: python scripts/r29_46_v4lift.py [mindepth]"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_46_lib import state_chunks, vpi, MU4

EPS = 1e-9
X = np.array(list(itertools.product([0, 1], repeat=4)))
x0, x1, x2, x3 = X.T
q1 = (x0 * x1 + x0 * x2 + x1 * x2) % 2
q2 = (x0 + x0 * x1 + x1 * x3) % 2
S = np.array([np.ones(16), (-1.0) ** q1, (-1.0) ** q2, (-1.0) ** (q1 + q2)])
CELL = 2 * q1 + q2
REP = [int(np.nonzero(CELL == k)[0][0]) for k in range(4)]
H = S[:, REP].astype(int)                     # H[l, cell] = value of s_l on the cell


def menus(phi1):
    out = [[] for _ in range(4)]
    for St in state_chunks(5, [4, 5]):
        T = St.reshape(-1, 16, 2)
        P = T[:, :, 0] + phi1 * T[:, :, 1]
        for l in range(4):
            sig = P[:, 0] / S[l][0]
            ok = (np.abs(sig) > EPS) & np.all(np.abs(P - sig[:, None] * S[l][None, :]) < EPS, axis=1)
            for t, sg in zip(T[ok], sig[ok]):
                out[l].append((t, complex(round(sg.real), round(sg.imag))))
    return out


def ints(v):
    r = np.round(v.real).astype(np.int64); i = np.round(v.imag).astype(np.int64)
    assert np.all(np.abs(v - (r + 1j * i)) < EPS)
    return np.concatenate([r, i])


def depth(c):
    hc = H @ np.array(c, dtype=complex)        # = 4 beta
    vs = [vpi(round(z.real), round(z.imag)) for z in hc]
    vs = [v for v in vs if v is not None]
    return 4 - min(vs) if vs else 0, hc


def search(c, phi1, men):
    e, hc = depth(c)
    cx = np.array([c[k] for k in CELL], dtype=complex)
    allowed = [[a for a in (0, 1) if abs((cx[x] - a) / phi1) < EPS or abs((cx[x] - a) / phi1 - 1) < EPS]
               for x in range(16)]
    det = [x for x in range(16) if len(allowed[x]) == 1]
    free = [x for x in range(16) if len(allowed[x]) == 2]
    tgt = np.zeros(16, dtype=complex)
    for x in det:
        tgt[x] = 16 * allowed[x][0]
    # 16 beta_l s~_l / sigma_l, y = 0 slice (and full vector for the record)
    W = [[(ints(4 * hc[l] * t[:, 0] / sg), ints(4 * hc[l] * t.reshape(-1) / sg)) for (t, sg) in men[l]]
         for l in range(4)]
    D = np.array(det + [16 + x for x in det])
    table = {}
    for i, (u0, f0) in enumerate(W[0]):
        for j, (u1, f1) in enumerate(W[1]):
            table.setdefault((u0 + u1)[D].tobytes(), []).append((i, j))
    tg = ints(tgt)[D]
    hits = []
    for k, (u2, f2) in enumerate(W[2]):
        for m, (u3, f3) in enumerate(W[3]):
            for (i, j) in table.get((tg - (u2 + u3)[D]).tobytes(), []):
                a = (W[0][i][0] + W[1][j][0] + u2 + u3)
                if all(a[x] in (0, 16) and a[16 + x] == 0 for x in free):
                    hits.append((i, j, k, m))
    return e, hits, W


def graph_form(tv):
    """True if t~(x,y) = c0(x) [y = h(x)] for a 0/1 c0 and an affine (or constant) h on F_2^4,
    i.e. t~ is a Clifford image of |0> c0, so chi(t~) = chi(c0) <= 3 (S0589)."""
    a, b = tv[0::2], tv[1::2]
    if np.any(a * b):
        return False
    c0 = a + b
    for w in itertools.product([0, 1], repeat=5):
        h = (X @ np.array(w[:4]) + w[4]) % 2
        if np.all(a == c0 * (h == 0)) and np.all(b == c0 * (h == 1)):
            return True
    return False


if __name__ == "__main__":
    mind = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for phi1 in MU4:
        men = menus(phi1)
        hist = [{} for _ in range(4)]
        for l in range(4):
            for _, sg in men[l]:
                h = vpi(sg.real, sg.imag); hist[l][h] = hist[l].get(h, 0) + 1
        print("phi1=%s menu sizes %s, v(sigma) histograms %s" %
              (phi1, [len(m) for m in men], hist), flush=True)
        vals = sorted({a + phi1 * b for a in (0, 1) for b in (0, 1)}, key=lambda z: (z.real, z.imag))
        tried = found = 0
        for c in itertools.product(vals, repeat=4):
            e, hc = depth(c)
            if e < mind:
                continue
            tried += 1
            e, hits, W = search(c, phi1, men)
            if not hits:
                continue
            found += 1
            tvs = {}
            for (i, j, k, m) in hits:
                f = W[0][i][1] + W[1][j][1] + W[2][k][1] + W[3][m][1]
                tv = (f[:32] + 1j * f[32:]) / 16
                tvs[tuple(np.round(tv.real).astype(int))] = tv.real
            ng = sum(1 for tv in tvs.values() if not graph_form(np.round(tv).astype(int)))
            prod = [[bool(np.all(np.abs(np.abs(t) - 1) < EPS)) and
                     abs(abs(np.vdot(t[:, 0], S[l])) - 16) < EPS and abs(abs(np.vdot(t[:, 1], S[l])) - 16) < EPS
                     for (t, sg) in men[l]] for l in range(4)]
            npr = sum(1 for (i, j, k, m) in hits if prod[0][i] and prod[1][j] and prod[2][k] and prod[3][m])
            cs = tuple(complex(z) for z in c)
            print("LIFT phi1=%s c=%s depth=%d 4-tuples=%d product-type=%d distinct t~=%d non-graph-form t~=%d"
                  % (phi1, cs, e, len(hits), npr, len(tvs), ng), flush=True)
        print("phi1=%s: %d vectors of depth >= %d tried, %d liftable" % (phi1, tried, mind, found), flush=True)
