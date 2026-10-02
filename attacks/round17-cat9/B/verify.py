"""Exact-ish verification of a hit file on the full 2^n space: every term is a stabilizer state (Pauli-group test: exactly 2^n
Paulis with |<P>| = 1, all others 0) and sum_i c_i term_i = T^{(x)n} to 1e-12.   usage: verify.py hits.npz blocks"""
import sys, itertools, numpy as np, lib
f = np.load(sys.argv[1]); blocks = [int(b) for b in sys.argv[2].split(',')]; n = sum(blocks); lib.ENC['I'] = np.eye(2, dtype=complex)
PATS = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks]))
pats = [tuple(p) if isinstance(p, str) else PATS[int(p)] for p in f['pat'].tolist()]
bits = np.array(list(itertools.product([0, 1], repeat=n))); pos = np.cumsum([0] + blocks)
wts = [bits[:, pos[j]:pos[j + 1]].sum(1) for j in range(len(blocks))]
shape = tuple(4 if b == 3 else 2 for b in blocks); gidx = np.ravel_multi_index(wts, shape)
T = lib.w8 ** bits.sum(1); tot = np.zeros(2 ** n, complex); ok = True
def fast_stab(v):
    """stabilizer test via the Pauli spectrum using Walsh-Hadamard transforms: for each x, <v| X^x Z^z |v> for all z."""
    v = v / np.linalg.norm(v); N = len(v); cnt = 0; idx = np.arange(N)
    for x in range(N):
        a = v.conj()[idx ^ x] * v                    # sum_i conj(v[i^x]) (-1)^{z.i} v[i]
        h = a.copy(); step = 1
        while step < N:
            h = h.reshape(-1, 2, step); h = np.stack([h[:, 0] + h[:, 1], h[:, 0] - h[:, 1]], 1).reshape(-1); step *= 2
        m = np.abs(h); one = np.abs(m - 1) < 1e-9; zero = m < 1e-9
        if not np.all(one | zero): return False
        cnt += one.sum()
    return cnt == N
for P, phi, c in zip(pats, f['phi'], f['coef']):
    g = lib.enc(P) @ phi; full = g[gidx]; s = fast_stab(full); ok &= bool(s); tot += c * full
err = np.abs(tot - T).max()
print(f'{sys.argv[1]}: n={n}, {len(pats)} terms, all stabilizer: {ok}, max |sum - T^n| = {err:.2e}, grid check = {np.abs(sum(c * (lib.enc(P) @ phi) for P, phi, c in zip(pats, f["phi"], f["coef"])) - lib.w8 ** np.indices(shape).sum(0).ravel()).max():.2e}')
