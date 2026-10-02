"""Complete dictionary of strictly H-invariant stabilizer states, H = S_{a_1} x ... x S_{a_r}, as functions on the weight grid.

Restriction lemma: fixing the bits outside block j, a stabilizer state restricts to a stabilizer state or 0, still S_{a_j}-
invariant; so every grid line in direction j is 0 or (a fourth root of unity times) one of the symmetric stabilizer rays of
a_j qubits (18 for a_j >= 3).  DFS over grid cells with values in {0, 1, i, -1, -i}, pruned by line prefixes, then the exact
stabilizer test on the 2^m vector.  Rays are normalised by first nonzero cell = 1.

usage (from stabrank/): uv run python ../attacks/round15-symmetric/youngdict.py 5 4        -> writes dict_5_4.npy
"""
import sys, os, time, itertools, numpy as np
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import symstab_lib as SL
HERE = os.path.dirname(os.path.abspath(__file__))
VAL = np.array([0, 1, 1j, -1, -1j])


def line_sets(a):
    """allowed full lines (tuples of codes 0..4) for a block of a qubits, and the set of all their prefixes."""
    code = {0: 0, 1: 1, 1j: 2, -1: 3, -1j: 4}
    full = {tuple([0] * (a + 1))}
    for f in SL.classify(a):
        for c in (1, 1j, -1, -1j):
            full.add(tuple(code[complex(np.round(c * v))] for v in f))
    pref = {l[:t] for l in full for t in range(a + 2)}
    return full, pref


def build(blocks, verbose=True):
    t0 = time.time(); r = len(blocks); shape = tuple(a + 1 for a in blocks); m = sum(blocks)
    cells = list(itertools.product(*[range(s) for s in shape])); ncell = len(cells)
    LS = [line_sets(a) for a in blocks]
    mult = {c: int(np.prod([comb(blocks[j], c[j]) for j in range(r)])) for c in cells}
    # vector index -> grid cell
    xs = np.arange(1 << m); offs = np.cumsum([0] + list(blocks)); W = []
    for j in range(r):
        sh = m - offs[j + 1]; mask = (1 << blocks[j]) - 1
        W.append(np.array([bin((x >> sh) & mask).count('1') for x in xs]))
    W = tuple(W)
    F = np.zeros(shape, dtype=np.int8); out = []; leaves = [0]

    def ok(cell):
        for j in range(r):
            idx = list(cell); pre = []
            for t in range(cell[j] + 1): idx[j] = t; pre.append(int(F[tuple(idx)]))
            if tuple(pre) not in LS[j][1]: return False
        return True

    def rec(i, seen_nz):
        if i == ncell:
            if not seen_nz: return
            n = sum(mult[c] for c in cells if F[c])
            if n & (n - 1): return
            leaves[0] += 1
            psi = VAL[F][W]
            if SL.is_stabilizer(psi, m): out.append(VAL[F].copy())
            return
        c = cells[i]
        for v in ((0, 1) if not seen_nz else (0, 1, 2, 3, 4)):
            F[c] = v
            if ok(c): rec(i + 1, seen_nz or v != 0)
        F[c] = 0

    rec(0, False)
    if verbose: print(f'H = {"x".join("S%d" % a for a in blocks)} (m={m}): {leaves[0]} line-consistent candidates, {len(out)} invariant stabilizer rays   ({time.time()-t0:.0f}s)', flush=True)
    return np.array(out)


if __name__ == '__main__':
    blocks = [int(a) for a in sys.argv[1:]]
    D = build(blocks); np.save(os.path.join(HERE, 'dict_' + '_'.join(map(str, blocks)) + '.npy'), D)
