"""Greedy + prune + swap search for small stabilizer spanning sets of Sym_m (or of a
target vector) over a structured dictionary: tensor products of symmetric stabilizer
states on the blocks of a 2- or 3-block partition of [m] (all partitions).

usage: uv run --with numpy python scripts/dtop_span_search.py m [blocks=2] [restarts=5] [target]
  target: 'sym' (default) or 'dicke k' / 'weights k1,k2'
"""
import itertools
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dtop_common import (all_stab, dicke_basis, orthonormal_rows, project_out, rank, log,
                         weights)


def symmetric_stab(b):
    """All symmetric stabilizer states on b qubits (rows), from the full enumeration (b<=5)."""
    V, _ = all_stab(b)
    B = dicke_basis(b)
    W = project_out(V, B)
    sym = np.abs(W).max(axis=1) < 1e-9
    return V[sym]


def ray_key(v):
    j = int(np.argmax(np.abs(v) > 1e-9))
    u = v / v[j] * 1e6
    return tuple(np.rint(u.real).astype(np.int64).tolist() + np.rint(u.imag).astype(np.int64).tolist())


def kron_rows(A, Bm):
    return np.einsum("ia,jb->ijab", A, Bm).reshape(A.shape[0] * Bm.shape[0], -1)


def dictionary(m, nblocks, cache, cap=None):
    """Rows: products of symmetric stabilizer states over set partitions into <= nblocks blocks;
    for 3 blocks, the first block has size <= cap (default m)."""
    if cap is None:
        cap = m
    rows, descs = [], []
    seen = set()
    qubits = list(range(m))
    parts = []
    if nblocks >= 1:
        parts.append([tuple(qubits)])
    if nblocks >= 2:
        for r in range(1, min(cap, m // 2) + 1):
            for B in itertools.combinations(qubits, r):
                C = tuple(q for q in qubits if q not in B)
                if r == m - r and B > C:
                    continue
                parts.append([B, C])
    if nblocks >= 3:
        seen_parts = set()
        for r1 in range(1, min(cap, m - 2) + 1):
            for B1 in itertools.combinations(qubits, r1):
                rest = [q for q in qubits if q not in B1]
                for r2 in range(1, len(rest)):
                    for B2 in itertools.combinations(rest, r2):
                        B3 = tuple(q for q in rest if q not in B2)
                        key = tuple(sorted([B1, B2, B3]))
                        if key in seen_parts:
                            continue
                        seen_parts.add(key)
                        parts.append(list(key))
    for P in parts:
        facs = [cache[len(Bk)] for Bk in P]
        combo = facs[0]
        for f in facs[1:]:
            combo = kron_rows(combo, f)
        order = [q for Bk in P for q in Bk]
        # product position j carries qubit order[j]
        ys = np.zeros(2 ** m, dtype=np.int64)
        for x in range(2 ** m):
            y = 0
            for j in range(m):
                y = (y << 1) | ((x >> (m - 1 - order[j])) & 1)
            ys[x] = y
        combo_m = combo[:, ys]
        for r in range(combo_m.shape[0]):
            v = combo_m[r]
            key = ray_key(v)
            if key in seen:
                continue
            seen.add(key)
            rows.append(v)
            descs.append(P)
    return np.stack(rows), descs


def greedy(Dict, T, S0=()):
    """Add dictionary states maximising Frobenius overlap tr(P_T P_S) until T subset span(S)."""
    S = list(S0)
    Q = orthonormal_rows(Dict[S]) if S else np.zeros((0, Dict.shape[1]), dtype=np.complex128)
    while True:
        R = project_out(Dict, Q)
        nr = np.linalg.norm(R, axis=1)
        gain = np.linalg.norm(R @ T.conj().T, axis=1) ** 2 / np.maximum(nr, 1e-12) ** 2
        gain[nr < 1e-9] = -1
        j = int(np.argmax(gain))
        S.append(j)
        Q = np.concatenate([Q, (R[j] / nr[j])[None, :]])
        if np.abs(project_out(T, Q)).max() < 1e-8:
            return S


def contains(Dict, S, T):
    Q = orthonormal_rows(Dict[S])
    return np.abs(project_out(T, Q)).max() < 1e-8


def prune(Dict, S, T):
    S = list(S)
    changed = True
    while changed:
        changed = False
        for j in list(S):
            S2 = [k for k in S if k != j]
            if contains(Dict, S2, T):
                S = S2
                changed = True
    return S


def swap_search(Dict, S, T, rng, rounds, log_fn):
    """Try removing two states and adding one from the dictionary (or one-for-one swaps then prune)."""
    best = list(S)
    for _ in range(rounds):
        S = list(best)
        rng.shuffle(S)
        # remove 2, then greedy-complete
        drop = S[:2]
        keep = S[2:]
        Q = orthonormal_rows(Dict[keep])
        R = project_out(Dict, Q)
        nr = np.linalg.norm(R, axis=1)
        gain = np.linalg.norm(R @ T.conj().T, axis=1) ** 2 / np.maximum(nr, 1e-12) ** 2
        gain[nr < 1e-9] = -1
        for j in np.argsort(-gain)[:20]:
            S2 = keep + [int(j)]
            if contains(Dict, S2, T):
                best = prune(Dict, S2, T)
                log_fn(f"  improved to {len(best)}")
                break
    return best


def main():
    m = int(sys.argv[1])
    nblocks = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    tkind = sys.argv[4] if len(sys.argv) > 4 else "sym"
    cap = int(sys.argv[5]) if len(sys.argv) > 5 else None
    fh = open(f"attacks/round5-Dtop/logs/span_search_m{m}_b{nblocks}_{tkind.replace(',', '-').replace(' ', '')}.log", "a")
    t0 = time.time()
    cache = {b: symmetric_stab(b) for b in range(1, min(m, 5) + 1)}
    if m > 5:
        # symmetric stabilizer states on b>5 qubits: same 18 families; build from formulas
        for b in range(6, m + 1):
            cache[b] = symmetric_formula(b)
    Dict, descs = dictionary(m, nblocks, cache, cap)
    log(f"m={m} blocks<={nblocks} cap={cap}: dictionary {Dict.shape[0]} states ({time.time()-t0:.0f}s)", fh)
    if tkind == "sym":
        T = dicke_basis(m)
    elif tkind.startswith("dicke"):
        k = int(tkind.split()[1])
        v = (weights(m) == k).astype(np.complex128)
        T = (v / np.linalg.norm(v))[None, :]
    else:
        ks = [int(t) for t in tkind.split()[1].split(",")]
        v = np.isin(weights(m), ks).astype(np.complex128)
        T = (v / np.linalg.norm(v))[None, :]
    rng = np.random.default_rng(0)
    best = None
    for r in range(restarts):
        S0 = [] if r == 0 else rng.choice(Dict.shape[0], size=3, replace=False).tolist()
        S = greedy(Dict, T, S0)
        S = prune(Dict, S, T)
        log(f"restart {r}: greedy+prune size {len(S)}", fh)
        S = swap_search(Dict, S, T, rng, 40, lambda s: log(s, fh))
        if best is None or len(S) < len(best):
            best = S
        log(f"restart {r}: size {len(S)} (best {len(best)}) {time.time()-t0:.0f}s", fh)
    log(f"RESULT m={m} target={tkind}: {len(best)} states", fh)
    w = weights(m)
    for j in best:
        v = Dict[j]
        supp = np.abs(v) > 1e-9
        hist = [int((supp & (w == k)).sum()) for k in range(m + 1)]
        log(f"  blocks={descs[j]} |supp|={int(supp.sum())} hist={hist}", fh)


def symmetric_formula(b):
    """The symmetric stabilizer states on b qubits: phases (|0>+i^a|1>)^b, their parity parts,
    delta_0, delta_1, GHZ-type, and parity-restricted GHZ-type combos; verified against enumeration for b<=5."""
    w = weights(b)
    out = []
    e2 = (w * (w - 1) // 2) % 2
    for a in range(4):
        v = (1j ** a) ** w
        out.append(v)
        out.append(v * (-1.0) ** e2)
        out.append(v * (w % 2 == 0))
        out.append(v * (w % 2 == 1))
    out.append((w == 0).astype(complex))
    out.append((w == b).astype(complex))
    for a in range(4):
        out.append((w == 0) + (1j ** a) * (w == b))
    # dedupe rays
    seen, rows = set(), []
    for v in out:
        key = ray_key(v)
        if key not in seen:
            seen.add(key)
            rows.append(v / np.linalg.norm(v))
    return np.stack(rows)


if __name__ == "__main__":
    main()
