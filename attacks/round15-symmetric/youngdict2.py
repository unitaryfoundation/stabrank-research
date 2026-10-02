"""Faster complete dictionary of strictly H-invariant stabilizer states (H = S_{a_1} x ... x S_{a_r}) on the weight grid.

Recursive in the number of blocks.  Write a state by the weight w of the last block: slices F_0, .., F_c on the rest-grid.
Necessary conditions (all from "restricting a stabilizer state to a subcube gives a stabilizer state or 0"):
  (a) every slice is 0 or a fourth root of unity times an element of the rest-dictionary;
  (b) consecutive nonzero slices are the two halves of a stabilizer state split by one qubit, so (three-types lemma) they are
      Pauli-related: equal support size and Hilbert overlap 0 or 1 (in modulus, normalised);
  (c) every line in the direction of the last block is an allowed line (0 or mu_4 x one of the symmetric rays of c qubits).
DFS over w with (a)-(c), then the exact stabilizer test on the 2^m vector.  Rays normalised by first nonzero cell = 1.

usage (from stabrank/): uv run python ../attacks/round15-symmetric/youngdict2.py 5 3 1      -> dict_5_3_1.npy
"""
import sys, os, time, itertools, numpy as np
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import symstab_lib as SL
VAL = np.array([0, 1, 1j, -1, -1j]); CODE = {0: 0, 1: 1, 1j: 2, -1: 3, -1j: 4}
MUL = np.zeros((5, 5), dtype=np.int8)                       # code of the product of two code values
for p in range(1, 5):
    for q in range(1, 5): MUL[p, q] = (p - 1 + q - 1) % 4 + 1


def is_stab_fast(psi, m):
    sup = np.flatnonzero(np.abs(psi) > 0.5); n = len(sup)
    if n == 0 or n & (n - 1): return False
    v = int(sup[0]); coords = {0: 0}; basis = []
    for a in (sup ^ v).tolist():
        if a not in coords:
            bit = 1 << len(basis); basis.append(a)
            for s, y in list(coords.items()): coords[s ^ a] = y | bit
    if len(coords) != n or any((int(x) ^ v) not in coords for x in sup): return False
    j = len(basis); ph = np.round(np.angle(psi[sup] / psi[v]) / (np.pi / 2)).astype(int) % 4
    Y = np.array([coords[int(x) ^ v] for x in sup]); B = (Y[:, None] >> np.arange(j)) & 1          # n x j bit matrix
    pos = {int(y): t for t, y in enumerate(Y)}
    c = np.array([ph[pos[1 << p]] for p in range(j)]); Dm = np.zeros((j, j), dtype=int)
    for p in range(j):
        for q in range(p + 1, j):
            e = (ph[pos[(1 << p) | (1 << q)]] - c[p] - c[q]) % 4
            if e & 1: return False
            Dm[p, q] = e // 2
    pred = (B @ c + 2 * np.einsum('np,pq,nq->n', B, Dm, B)) % 4
    return bool(np.all(pred == ph))


def line_set(a):
    full = {tuple([0] * (a + 1))}
    for f in SL.classify(a):
        for cph in (1, 1j, -1, -1j): full.add(tuple(CODE[complex(np.round(cph * v))] for v in f))
    return sorted(full)


def build(blocks, verbose=True, cache={}):
    blocks = tuple(blocks)
    if blocks in cache: return cache[blocks]
    f = os.path.join(HERE, 'dict_' + '_'.join(map(str, blocks)) + '.npy')
    if os.path.exists(f) and not (os.environ.get('FORCE') and len(blocks) == int(os.environ['FORCE'])): cache[blocks] = np.load(f); return cache[blocks]
    t0 = time.time(); r = len(blocks); m = sum(blocks)
    if r == 1:
        D = np.array(SL.classify(blocks[0])); cache[blocks] = D; return D
    rest = blocks[:-1]; c = blocks[-1]; R = build(rest, verbose); shape_r = tuple(a + 1 for a in rest); G = int(np.prod(shape_r))
    Rc = np.array([[CODE[complex(np.round(v))] for v in F.ravel()] for F in R], dtype=np.int8)       # codes, |R| x G
    mult = np.array([int(np.prod([comb(rest[j], cell[j]) for j in range(len(rest))])) for cell in itertools.product(*[range(s) for s in shape_r])])
    size = ((Rc > 0) * mult).sum(1); Rv = VAL[Rc]; nrm = np.sqrt((np.abs(Rv) ** 2 * mult).sum(1))
    Gram = np.abs((Rv.conj() * mult) @ Rv.T) / np.outer(nrm, nrm)
    compat = (size[:, None] == size[None, :]) & ((Gram < 1e-9) | (Gram > 1 - 1e-9))                   # (b), on dictionary indices
    # options for a slice: 0 (index -1) or (i, phase)
    lines = line_set(c); nl = len(lines)
    LM = np.zeros((c + 1, 5, nl), dtype=bool)
    for li, l in enumerate(lines):
        for t in range(c + 1): LM[t, l[t], li] = True
    # vector index -> (rest cell, w_last)
    xs = np.arange(1 << m); cell_of = np.zeros(1 << m, dtype=int); offs = np.cumsum([0] + list(blocks)); strides = np.cumprod((1,) + shape_r[::-1])[::-1][1:]
    for j in range(len(rest)):
        sh = m - offs[j + 1]; mask = (1 << rest[j]) - 1
        cell_of += strides[j] * np.array([bin((x >> sh) & mask).count('1') for x in xs])
    wl = np.array([bin(x & ((1 << c) - 1)).count('1') for x in xs])
    out = {}; stats = {'leaves': 0}
    PH = [np.where(Rc > 0, MUL[np.maximum(Rc, 1), p], 0).astype(np.int8) for p in range(1, 5)]        # Rc times phase code p

    def rec(t, slices, masks, last_idx, seen_nz):
        if t == c + 1:
            if not seen_nz: return
            Fc = np.stack(slices, axis=1)                                                             # G x (c+1) codes
            n = int(((Fc > 0) * mult[:, None] * np.array([comb(c, w) for w in range(c + 1)])[None, :]).sum())
            if n & (n - 1): return
            stats['leaves'] += 1
            psi = VAL[Fc[cell_of, wl]]
            if is_stab_fast(psi, m): out[Fc.tobytes()] = VAL[Fc].reshape(shape_r + (c + 1,))
            return
        # zero slice
        mk = masks & LM[t, 0][None, :]
        if mk.any(axis=1).all(): rec(t + 1, slices + [np.zeros(G, dtype=np.int8)], mk, None, seen_nz)   # (b) only links consecutive nonzero slices
        cand = np.arange(len(R)) if last_idx is None else np.flatnonzero(compat[last_idx])
        for p in ((0,) if not seen_nz else (0, 1, 2, 3)):
            codes = PH[p][cand]                                                                       # |cand| x G
            if not seen_nz:
                # first nonzero slice: its first nonzero cell must be 1 -> true for dictionary elements with phase code 1
                pass
            mk_all = masks[None, :, :] & LM[t][codes]                                                 # |cand| x G x nl
            good = mk_all.any(axis=2).all(axis=1)
            for ci in np.flatnonzero(good):
                rec(t + 1, slices + [codes[ci]], mk_all[ci], int(cand[ci]), True)

    rec(0, [], np.ones((G, nl), dtype=bool), None, False)
    D = np.array(list(out.values()))
    if verbose: print(f'H = {"x".join("S%d" % a for a in blocks)} (m={m}): rest dictionary {len(R)}, {stats["leaves"]} candidates tested, {len(D)} invariant stabilizer rays   ({time.time()-t0:.0f}s)', flush=True)
    np.save(f, D); cache[blocks] = D; return D


if __name__ == '__main__':
    build([int(a) for a in sys.argv[1:]])
