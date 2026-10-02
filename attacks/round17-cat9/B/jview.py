"""print a hit in J-coordinates: code pattern in {0,1,*}^t and the logical stabilizer state (with coefficient)."""
import sys, numpy as np, lib
f = np.load(sys.argv[1]); pat, phi, coef = f['pat'], f['phi'], f['coef']; import itertools
blocks = [int(b) for b in sys.argv[2].split(',')]; PAT = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks]))
Hp = np.array([[1, 1], [1, -1]], complex); Sp = np.array([[1, 1j], [1, -1j]], complex); M = Sp @ Hp / 4
L = {'I': np.eye(2), 'X': np.eye(2), 'Y': np.linalg.inv(M), 'Z': np.sqrt(2) / 4 * Hp * np.sqrt(2)}   # J Enc_Z phi = (|0>+|1>) x (1/4) H' phi * ... (scale irrelevant per term)
np.set_printoptions(precision=4, suppress=True, linewidth=200)
for p, v, c in sorted(zip(pat, phi, coef), key=lambda z: z[0]):
    U = np.ones((1, 1), complex)
    for l in PAT[p]: U = np.kron(U, L[l])
    h = c * (U @ v); code = ''.join({'I': '.', 'X': '0', 'Y': '1', 'Z': '*'}[l] for l in PAT[p])
    nz = np.flatnonzero(np.abs(h) > 1e-9)[0]
    print(code, 'amp', np.round(h[nz], 4), 'state', np.round(h / h[nz], 4))
