"""T^7 as 5 units: analysis of the exact top vocabulary (13056 pair rays, dumped by `NU_DUMP=... nu_exact2 7 5 top ...`).
  1. span check: is T^7 in the span of the whole vocabulary?
  2. compatibility graph: units i, j can coexist in a 5-unit decomposition only if every non-identity element of
     G_i cap G_j (agreement subgroups) has nu(A_P) <= 3, i.e. lies in the 3-cheap set C3 (classes +ZZ, +XX, +Z^6).
Run from stabrank/:  uv run python ../attacks/round13-pairs/t7_top.py
Writes $RANK_DATA_DIR/t7_top_{groups,adj}.npy for the search scripts."""
import os, sys, time, itertools, numpy as np
D = os.environ.get('RANK_DATA_DIR', os.path.expanduser('~/.cache/analytic_rank/rankdata')).rstrip('/') + '/'
n = 7; d = 1 << n; w = np.exp(1j * np.pi / 4); t0 = time.time()
V = np.fromfile(D + 't7_topvocab.bin', dtype=np.complex128).reshape(-1, d); N = len(V)
V = V / np.linalg.norm(V, axis=1)[:, None]
pcnt = np.array([bin(x).count('1') for x in range(d)]); psi = w ** pcnt / np.sqrt(d)
print(f'vocabulary {V.shape}', flush=True)

# ---- 1. span check
sv = np.linalg.svd(V, compute_uv=False); rank = int((sv > 1e-9 * sv[0]).sum())
c, *_ = np.linalg.lstsq(V.T, psi, rcond=None); res = np.linalg.norm(V.T @ c - psi)
print(f'1. rank of the vocabulary = {rank} / {d};  residual of T^7 against the full span = {res:.2e}', flush=True)


# ---- signed Paulis (conventions of nu_exact.cpp: char i <-> bit n-1-i; sidx = ((x<<n | z) << 1) | (s<0))
def parse(s):
    sg = -1 if s[0] == '-' else 1; x = z = 0
    for i, ch in enumerate(s[1:]):
        b = n - 1 - i
        if ch in 'XY': x |= 1 << b
        if ch in 'ZY': z |= 1 << b
    return x, z, sg
pc = lambda v: bin(v).count('1')
def smul(p, q):
    e = (pc(p[0] & p[1]) + pc(q[0] & q[1]) + 2 * pc(p[1] & q[0]) - pc((p[0] ^ q[0]) & (p[1] ^ q[1]))) % 4
    assert e % 2 == 0
    return (p[0] ^ q[0], p[1] ^ q[1], p[2] * q[2] * (1 if e == 0 else -1))
sidx = lambda p: (((p[0] << n) | p[1]) << 1) | (1 if p[2] < 0 else 0)
def group(gens):
    G = [(0, 0, 1)]
    for g in gens: G = G + [smul(h, g) for h in G]
    return G

lines = open(D + 't7_topvocab.txt').read().splitlines(); assert len(lines) == N
groups = np.zeros((N, 63), dtype=np.int32); cache = {}
for i, ln in enumerate(lines):
    key = ln.split('|')[0]
    if key not in cache:
        gens = [parse(tk) for tk in key.split()[1:]]; G = group(gens); assert len(G) == 64
        cache[key] = sorted(sidx(p) for p in G[1:])
    groups[i] = cache[key]
np.save(D + 't7_top_groups.npy', groups)
print(f'   {len(cache)} distinct agreement subgroups ({time.time()-t0:.0f}s)', flush=True)

# ---- 2. compatibility graph.  C3 = exact 3-cheap set (dumped by `NU_DUMP=$D/t7_C3 nu_exact2 7 5 top +IIIIIZZ +IIIIIXX +IZZZZZZ`)
C3 = np.fromfile(D + 't7_C3.cheap', dtype=np.uint8).astype(bool); print(f'2. |C3| = {C3.sum()}', flush=True)
bad = ~C3                                              # elements that may NOT lie in an intersection
M = np.zeros((N, 2 << (2 * n)), dtype=bool); M[np.arange(N)[:, None], groups] = True
Mb = np.packbits(M[:, bad], axis=1)                    # only the non-C3 elements matter
del M
print(f'   bitsets {Mb.shape} ({time.time()-t0:.0f}s)', flush=True)
adj = np.zeros((N, N), dtype=bool)
CH = 16                                                # chunk: CH * N * W bytes of intermediates (16 -> 0.85 GB)
for a in range(0, N, CH):
    blk = Mb[a:a + CH]
    inter = (blk[:, None, :] & Mb[None, :, :]).any(axis=2)
    adj[a:a + CH] = ~inter
np.fill_diagonal(adj, False)
deg = adj.sum(1); print(f'   compatible pairs: {adj.sum()//2} of {N*(N-1)//2} ({adj.sum()/N/(N-1):.3%});  degree min/median/max = {deg.min()}/{int(np.median(deg))}/{deg.max()}  ({time.time()-t0:.0f}s)', flush=True)
np.save(D + 't7_top_adj.npy', np.packbits(adj, axis=1))
