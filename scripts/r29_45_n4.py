"""Route 45: independent re-run of S1487 / S0589 on n = 3, 4 qubits.

Usage: uv run --with numpy python scripts/r29_45_n4.py N
AGL(N,2) classes of subsets (union of generator images), chi decided exactly:
chi = 1 iff the set is a flat; chi <= 2 iff f - a s is proportional to a stabilizer state for
some state s and some a in a finite candidate set C (complete: if f = a s + b t with t having
two support points x, y then a (w s(y) - s(x)) = w f(y) - f(x), w = t(x)/t(y) in mu_4, and
the degenerate cases force a = 1/s(x) or rank 1).  Otherwise chi = 3 (S0589: chi <= 3).
deg_eps = least d with Hamming distance to RM(d, N) at most eps 2^N.
"""
import sys
import itertools
import numpy as np
from r29_45_lib import all_states, all_flats, span

n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
N = 2 ** n
POP = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.int64)
masks = np.arange(2 ** N, dtype=np.int64)

# ---- AGL classes: translations and transvections x_i += x_j generate AGL(n, 2)
gens = [[p ^ (1 << k) for p in range(N)] for k in range(n)]
gens += [[p ^ (((p >> j) & 1) << i) for p in range(N)] for i in range(n) for j in range(n) if i != j]
imgs = []
for g in gens:  # every generator is an involution on points, hence on subsets
    img = np.zeros_like(masks)
    for p in range(N):
        img |= ((masks >> p) & 1) << g[p]
    imgs.append(img)
lab = masks.copy()
while True:  # min-label propagation to a fixed point = orbit minimum
    new = lab.copy()
    for img in imgs:
        new = np.minimum(new, new[img])
    if np.array_equal(new, lab):
        break
    lab = new
reps = sorted(set(lab.tolist()))
print(f"n={n}: {len(reps)} AGL classes")

# ---- degrees: distances to RM(d, n) for d <= n - 2; RM(n-1) = even weight; RM(n) = all
wt = POP[masks]
dist = [np.minimum(wt, N - wt)]
for d in range(1, n - 1):
    mons = [sum(1 << p for p in range(N) if all((p >> t) & 1 for t in T))
            for k in range(d + 1) for T in itertools.combinations(range(n), k)]
    words = np.array(span(mons), dtype=np.int64)
    dd = np.full(2 ** N, N, dtype=np.int64)
    for a0 in range(0, 2 ** N, 1024):
        dd[a0:a0 + 1024] = POP[masks[a0:a0 + 1024, None] ^ words[None, :]].min(axis=1)
    dist.append(dd)
dist.append(wt % 2)
dist.append(np.zeros_like(wt))
EPS = (1 / 16, 1 / 8, 1 / 4)
degeps = [np.argmax(np.array([dist[d] <= e * N for d in range(n + 1)]), axis=0) for e in EPS]
exact = np.argmax(np.array([dist[d] == 0 for d in range(n + 1)]), axis=0)
for D in degeps + [exact]:
    assert np.array_equal(D, D[lab]), "deg_eps not AGL invariant"

# ---- chi
states = all_states(n)
print("stabilizer states:", len(states))
U = np.array([1, 1j, -1, -1j])
SM = np.array([np.where(e >= 0, U[e % 4], 0) for e in states])
keys = {tuple(e) for e in states}
flats = {sum(1 << (x0 ^ v) for v in span(B)) for x0, B in all_flats(n)}
vals = [0, 1, 1j, -1, -1j]
C = set()
for fx, fy, sx, sy, w in itertools.product((0, 1), (0, 1), vals, vals, U):
    den = w * sy - sx
    if abs(den) > 1e-9 and abs(w * fy - fx) > 1e-9:
        a = (w * fy - fx) / den
        C.add((round(a.real, 9), round(a.imag, 9)))
C = [complex(*c) for c in C]
print("candidate coefficients:", len(C))


def is_stab_rows(G):
    nz = np.abs(G) > 1e-9
    first = np.argmax(nz, axis=1)
    ok = nz.any(axis=1)
    Gn = G / np.where(ok, G[np.arange(len(G)), first], 1)[:, None]
    ang = np.round(np.angle(Gn) / (np.pi / 2)).astype(int) % 4
    good = ok & np.all(~nz | (np.abs(Gn - U[ang]) < 1e-9), axis=1)
    for r in np.nonzero(good)[0]:
        if tuple(np.where(nz[r], ang[r], -1)) in keys:
            return True
    return False


def chi(mask):
    if mask == 0:
        return 0
    if mask in flats:
        return 1
    f = np.array([(mask >> p) & 1 for p in range(N)], dtype=complex)
    return 2 if any(is_stab_rows(f[None, :] - a * SM) for a in C) else 3


rows = []
for r in reps:
    if r == 0:
        continue
    c = chi(r)
    rows.append((c, int(wt[r]), int(exact[r]), [int(D[r]) for D in degeps], r))
    print(f"S={r:#06x} |S|={int(wt[r]):2d} chi={c} deg={int(exact[r])} deg_eps(1/16,1/8,1/4)="
          f"{[int(D[r]) for D in degeps]}")
for c in (1, 2, 3):
    sel = [x for x in rows if x[0] == c]
    if sel:
        print(f"chi={c}: {len(sel)} classes, sizes {sorted(x[1] for x in sel)}, max deg "
              f"{max(x[2] for x in sel)}, max deg_eps {[max(x[3][k] for x in sel) for k in range(3)]}")
