"""Verify a mu8sa hit file: stabilizer test per term, least squares (real mu_8 or complex), map parity picture -> cat_{n+1},
mu_8 test, and for odd n+1 the Lemma P lift to cat_{n+2}. usage: verify_bin.py file.bin [real|complex] [save.npy]"""
import sys, numpy as np
from common import *
from lemmaP import to_full, lift, mu8_phase

def load(fn):
    raw = open(fn, 'rb').read(); n, r = np.frombuffer(raw[:8], np.int32); D = 2 ** n; off = 8; ts, es = [], []
    for _ in range(r):
        es.append(int(np.frombuffer(raw[off:off + 4], np.int32)[0])); off += 4
        ts.append(np.frombuffer(raw[off:off + 16 * D], np.complex128).copy()); off += 16 * D
    return int(n), ts, es

def check(fn, mode='real', save=None):
    n, ts, es = load(fn); psi = g(n); r = len(ts)
    stab = all(is_stabilizer(t) for t in ts)
    if mode == 'real':
        ws = [np.exp(1j * np.pi / 4 * e) * t for e, t in zip(es, ts)]
        M = np.array(ws).T; Rm = np.vstack([M.real, M.imag]); x = np.linalg.lstsq(Rm, np.concatenate([psi.real, psi.imag]), rcond=None)[0]
        vs = [xi * w for xi, w in zip(x, ws)]
    else:
        M = np.array(ts).T; c = np.linalg.lstsq(M, psi, rcond=None)[0]; vs = [ci * t for ci, t in zip(c, ts)]
    err = np.linalg.norm(sum(vs) - psi)
    full = [to_full(v) for v in vs]; m = n + 1; e2 = np.linalg.norm(sum(full) - cat_full(m))
    mu8 = [mu8_phase(v) for v in full if np.linalg.norm(v) > 1e-12]
    print(f"{fn}: n={n} r={r} terms stabilizer {stab}; |sum - g_n| = {err:.2e}; |sum - cat_{m}| = {e2:.2e}; nonzero terms {len(mu8)}; mu_8-phased {sum(i[1] for i in mu8)}")
    ok = stab and e2 < 1e-10
    if ok and all(i[1] for i in mu8) and m % 2 == 1:
        Ls = [lift(v, m) for v in full if np.linalg.norm(v) > 1e-12]
        e3 = np.linalg.norm(sum(Ls) - cat_full(m + 1)); st = all(is_stabilizer(l) for l in Ls)
        print(f"   Lemma P lift: {len(Ls)} terms, all stabilizer {st}, |sum - cat_{m+1}| = {e3:.2e}  => chi(cat_{m+1}) <= {len(Ls)}: {st and e3 < 1e-10}")
        if save: np.save(save, np.array(Ls)); print('   saved', save)
    elif ok and save: np.save(save, np.array(full)); print('   saved', save)
    return ok

if __name__ == '__main__':
    check(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'real', sys.argv[3] if len(sys.argv) > 3 else None)
