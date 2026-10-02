"""Write known rank-9 mu_8-phased decompositions of cat_9 as mu8hb seed files (parity picture g_8, canonical t_j + phase class e_j)."""
import os, numpy as np
from common import *
from lemmaP import cat6_terms, glue, wt
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE, 'seeds'), exist_ok=True)

def to_parity(s9):
    """cat picture (9 qubits) -> parity picture g_8: s'(y) = s(y, p(y))."""
    return np.array([s9[(y << 1) | (wt(y) & 1)] for y in range(256)])

def canon(v):
    j = np.argmax(np.abs(v) > 1e-9); a = np.angle(v[j]) / (np.pi / 4); e = int(np.round(a)); assert abs(a - e) < 1e-7
    t = v / (abs(v[j]) * np.exp(1j * np.pi / 4 * e)); t = t / np.linalg.norm(t); return t, e % 4

def write(fn, vs):
    vs = [v for v in vs if np.linalg.norm(v) > 1e-12]
    psi = g(8); assert np.linalg.norm(sum(vs) - psi) < 1e-9, np.linalg.norm(sum(vs) - psi)
    with open(fn, 'wb') as f:
        f.write(np.array([8, len(vs)], np.int32).tobytes())
        for v in vs:
            t, e = canon(v); f.write(np.array([e], np.int32).tobytes()); f.write(t.astype(np.complex128).tobytes())
    print(fn, len(vs), 'slots')

c6 = cat6_terms(); c5 = [t.reshape(-1, 2)[:, 0] for t in c6]
write(os.path.join(HERE, 'seeds', 'qpg.bin'), [to_parity(glue(u, 6, v, 5)) for u in c6 for v in c5])
for f in ['HITS_g8_r9_pZZZIIIII_prod.npy', 'HITS_g8_r9_pZZZZIIII_prod.npy']:
    H = np.load(os.path.join(HERE, f))
    for k, h in enumerate(H):
        M = np.array(h).T; c = np.linalg.lstsq(M, g(8), rcond=None)[0]
        write(os.path.join(HERE, 'seeds', f"{f[5:21]}_{k}.bin"), [ci * t for ci, t in zip(c, h)])
