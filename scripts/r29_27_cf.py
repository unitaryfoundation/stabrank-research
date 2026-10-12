#!/usr/bin/env python3
"""Round 29 route 27, Section 2: simulated annealing over single-flat character-family tiles.

A flat A = {x0 + y W : y in F_2^d} inside F_2^m (m = graph vertices), j real quadratics
q_t(y) = sum_{a<=b} Q_t[a,b] y_a y_b + c_t on F_2^d, cell(y) = (q_1(y),...,q_j(y)).  For a set
C of cells, 1_{cell in C} 1_A = sum_sigma ghat(sigma) (-1)^{sigma . Phi} 1_A with
|supp ghat| pieces and presented depth max_sigma 2(j - v_2(2^j ghat(sigma))).
Weight-2 points of A in C-cells are edges (graph G on the m vertices), all other points of A
in C-cells are extras.  Costs (upper bounds, verified exactly later by r29_27_verify.py):
  mode tile : pieces = P + ceil(X/2), edges = E + (X mod 2)   (pairs; one pendant edge)
              objective = pieces / edges (record to beat: 3/16)
  mode layer: target 1_{Lambda_2} on m qubits, Y = C(m,2) - E missing edges,
              pieces = P + ceil((X + Y)/2)   objective = pieces
Only cell sets C with presented depth >= MINDEPTH are scored.
Usage: r29_27_cf.py MODE m d j iters restarts seed MINDEPTH
"""
import json
import math
import sys

import numpy as np


def subset_table(j):
    """for every nonempty C subset of F_2^j (bitmask over 2^j cells): (mask bits, P, depth)."""
    ncell = 1 << j
    out = []
    for mask in range(1, 1 << ncell):
        cells = [c for c in range(ncell) if (mask >> c) & 1]
        P, dep = 0, 0
        for sg in range(ncell):
            S = sum((-1) ** bin(sg & c).count("1") for c in cells)
            if S:
                P += 1
                v = (S & -S).bit_length() - 1
                dep = max(dep, 2 * (j - v))
        out.append((mask, P, dep))
    bits = np.array([[(mask >> c) & 1 for c in range(ncell)] for mask, _, _ in out], dtype=np.int64)
    P = np.array([p for _, p, _ in out], dtype=np.int64)
    D = np.array([d for _, _, d in out], dtype=np.int64)
    return out, bits, P, D


class State:
    def __init__(self, m, d, j, rng):
        self.m, self.d, self.j, self.rng = m, d, j, rng
        self.Y = np.array([[(y >> a) & 1 for a in range(d)] for y in range(1 << d)], dtype=np.int64)
        while True:
            self.rows = [int(rng.integers(1, 1 << m)) for _ in range(d)]
            if self.rank(self.rows) == d:
                break
        self.x0 = int(rng.integers(0, 1 << m))
        self.Q = [np.triu(rng.integers(0, 2, (m, m))) for _ in range(j)]  # x-coordinates
        self.c = [int(rng.integers(0, 2)) for _ in range(j)]
        self.refresh()

    @staticmethod
    def rank(rows):
        lead, r = {}, 0
        for v in rows:
            while v:
                h = v.bit_length() - 1
                if h in lead:
                    v ^= lead[h]
                else:
                    lead[h] = v
                    r += 1
                    break
        return r

    def refresh(self):
        X = np.full(1 << self.d, self.x0, dtype=np.int64)
        for a, w in enumerate(self.rows):
            X ^= self.Y[:, a] * w
        self.X = X
        if not hasattr(self, "PC"):
            self.PC = np.array([bin(v).count("1") for v in range(1 << self.m)], dtype=np.int64)
        self.edge = (self.PC[X] == 2).astype(np.int64)
        self.requad()

    def requad(self):
        self.B = (self.X[:, None] >> np.arange(self.m)) & 1
        self.q = [(((self.B @ Q) * self.B).sum(1) + c) % 2 for Q, c in zip(self.Q, self.c)]

    def stats(self):
        cell = np.zeros(1 << self.d, dtype=np.int64)
        for t, qt in enumerate(self.q):
            cell |= qt << t
        nc = 1 << self.j
        a = np.bincount(cell, weights=self.edge, minlength=nc).astype(np.int64)
        tot = np.bincount(cell, minlength=nc).astype(np.int64)
        return a, tot - a

    def move(self):
        """random move; returns an undo closure."""
        rng, d = self.rng, self.d
        if getattr(self, "fixed", False) or rng.random() < 0.65:
            t = int(rng.integers(self.j))
            old = self.q[t].copy()
            if rng.random() < 0.08:
                self.c[t] ^= 1
                self.q[t] ^= 1
                def undo():
                    self.c[t] ^= 1
                    self.q[t] = old
                return undo
            a, b = sorted(int(v) for v in rng.integers(0, self.m, 2))
            self.Q[t][a, b] ^= 1
            self.q[t] = self.q[t] ^ (self.B[:, a] & self.B[:, b])
            def undo():
                self.Q[t][a, b] ^= 1
                self.q[t] = old
            return undo
        oldx0, oldrows = self.x0, list(self.rows)
        if rng.random() < 0.3:
            self.x0 ^= 1 << int(rng.integers(self.m))
        else:
            r = int(rng.integers(d))
            while True:
                self.rows[r] = oldrows[r] ^ int(rng.integers(1, 1 << self.m))
                if self.rank(self.rows) == d:
                    break
        oldX, olde, oldB, oldq = self.X, self.edge, self.B, self.q
        self.refresh_points()
        self.requad()
        def undo():
            self.x0, self.rows, self.X, self.edge = oldx0, oldrows, oldX, olde
            self.B, self.q = oldB, oldq
        return undo

    def refresh_points(self):
        X = np.full(1 << self.d, self.x0, dtype=np.int64)
        for a, w in enumerate(self.rows):
            X ^= self.Y[:, a] * w
        self.X = X
        self.edge = (self.PC[X] == 2).astype(np.int64)

    def dump(self):
        return dict(m=self.m, d=self.d, j=self.j, x0=self.x0, rows=list(self.rows),
                    Q=[Q.tolist() for Q in self.Q], c=list(self.c))


def score(st, tab, mode, mindepth):
    """best (objective, info) over admissible cell sets."""
    out, bits, P, D = tab
    a, b = st.stats()
    E, X = bits @ a, bits @ b
    ok = (D >= mindepth) & bool(((a + b) > 0).all())  # empty cell: characters dependent
    if mode == "tile":
        pieces = P + (X + 1) // 2
        edges = E + (X % 2)
        ok = ok & (E >= 1)
        obj = np.where(ok, pieces / np.maximum(edges, 1) - 1e-6 * edges, 9.0)
    else:
        Yv = st.m * (st.m - 1) // 2 - E
        pieces = P + (X + Yv + 1) // 2
        obj = np.where(ok, pieces.astype(float), 1e9)
    i = int(np.argmin(obj))
    return float(obj[i]), dict(mask=out[i][0], P=int(P[i]), depth=int(D[i]), E=int(E[i]),
                               X=int(X[i]), pieces=int(pieces[i]))


def anneal(mode, m, d, j, iters, seed, mindepth, T0, T1, afix="rand"):
    rng = np.random.default_rng(seed)
    st = State(m, d, j, rng)
    if afix in ("E", "F"):  # A = even-weight vectors on d+1 coords, or all of F_2^d
        st.x0 = 0
        st.rows = [1 | (1 << (i + 1)) for i in range(d)] if afix == "E" else [1 << i for i in range(d)]
        st.fixed = True
        st.refresh()
    tab = subset_table(j)
    cur, info = score(st, tab, mode, mindepth)
    best = (cur, info, st.dump())
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        undo = st.move()
        new, ninfo = score(st, tab, mode, mindepth)
        if new <= cur or rng.random() < math.exp(-(new - cur) / T):
            cur, info = new, ninfo
            if cur < best[0] - 1e-12:
                best = (cur, info, st.dump())
        else:
            undo()
    return best


if __name__ == "__main__":
    mode, m, d, j, iters, restarts, seed, mindepth = sys.argv[1:9]
    afix = sys.argv[9] if len(sys.argv) > 9 else "rand"
    m, d, j, iters, restarts, seed, mindepth = map(int, (m, d, j, iters, restarts, seed, mindepth))
    T0, T1 = (0.05, 0.0005) if mode == "tile" else (2.0, 0.05)
    glob = None
    for r in range(restarts):
        b = anneal(mode, m, d, j, iters, seed * 1000 + r, mindepth, T0, T1, afix)
        print("restart %d obj=%.5f %s" % (r, b[0], b[1]), flush=True)
        if glob is None or b[0] < glob[0]:
            glob = b
            print("BEST " + json.dumps(dict(mode=mode, obj=b[0], info=b[1], state=b[2])), flush=True)
