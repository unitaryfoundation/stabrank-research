"""Corner ansatz in J-coordinates: find h with u_c - h proportional to a stabilizer state for every corner c in {0,1}^t
(cost 2^t + chi(h)).  u_0 = x, u_1 = y'.  usage: corner.py t"""
import sys, itertools, numpy as np, lib, time
t = int(sys.argv[1]); t0 = time.time()
tt = np.sqrt(2) - 1; x = np.array([1, -1j * tt]); y = np.array([-tt, -1j])
S = lib.stab_states(t); Sn = S / np.linalg.norm(S, axis=1)[:, None]
def u(c):
    v = np.ones(1, complex)
    for b in c: v = np.kron(v, y if b else x)
    return v
C = list(itertools.product([0, 1], repeat=t)); U = {c: u(c) for c in C}
# sanity: J-form of the model reproduces t=1:  x - h ~ |0>, y' - h ~ |1>
sols = []
for si in range(len(S)):
    s = Sn[si]; lamsets = None
    for c in C[1:]:
        v = U[c] - U[C[0]]                       # need v + lam s = mu s'
        vp = v - s * np.vdot(s, v); Sp = Sn - np.outer(Sn @ s.conj(), s)        # components orthogonal to s
        nv = np.linalg.norm(vp); ns = np.linalg.norm(Sp, axis=1)
        ok = np.flatnonzero((ns > 1e-9) & (np.abs(np.abs(Sp @ vp.conj()) - nv * ns) < 1e-9 * max(1, nv)))
        lam = set()
        for j in ok:
            mu = np.vdot(Sp[j], vp) / ns[j] ** 2; l = np.vdot(s, mu * Sn[j] - v); lam.add(complex(np.round(l, 9)))
        if nv < 1e-9: lam = None                  # any lam works (not expected)
        lamsets = lam if lamsets is None else (lamsets & lam if lam is not None else lamsets)
        if not lamsets: break
    if lamsets:
        for l in lamsets: sols.append((si, l))
print(f't={t}: {len(sols)} (sigma_0, lambda) solutions of the corner ansatz  ({time.time()-t0:.0f}s)')
hs = {}
for si, l in sols:
    h = U[C[0]] + l * Sn[si]; hs[np.round(h, 7).tobytes()] = h       # h = u_0 - (-l s)
print('distinct h:', len(hs))
np.save(f'corner_h_t{t}.npy', np.array(list(hs.values())))
