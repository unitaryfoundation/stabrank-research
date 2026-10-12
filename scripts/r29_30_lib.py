#!/usr/bin/env python3
"""Round 29 route 30 (referee of route 23): exact helpers, independent of route 23's code.
Own same-mode chain builder from explicit data (blocks with T, sign eps, u'-values w, parent cell F),
exact enumeration of the 0/1 vectors of V (all 2^K atom patterns, exact membership over Q(i)),
DVR echelon of L_S(V) and e^min(V,t) in the lattice form (S0101).  Reuses r26_04_amax only for
GQ, atoms_of, is_stabilizer, pick_pivot_rows, gq_inverse."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import GQ, atoms_of, is_stabilizer, I4, pick_pivot_rows, gq_inverse


def gv(z):
    """varpi-valuation of a Gaussian rational: v_varpi(z) = v_2(N(z))."""
    if z.iszero():
        return 10 ** 9
    nrm = z.re * z.re + z.im * z.im
    v2 = lambda k: (k & -k).bit_length() - 1
    return v2(nrm.numerator) - v2(nrm.denominator)


def is_flat(S):
    S = set(S)
    if not S or len(S) & (len(S) - 1):
        return False
    x0 = next(iter(S)); lead = {}
    for x in S:
        d = x ^ x0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d; break
    return (1 << len(lead)) == len(S)


class Chain:
    def __init__(self, m, L):
        self.m, self.L = m, L
        self.r = max(1, L.bit_length())
        self.n = m + self.r
        self.B = []

    def enc(self, x, k):
        return x | (k << self.m)

    def add(self, k, T, eps, w, parent=None, F=None):
        b = dict(k=k, T=frozenset(T), eps=eps, w=dict(w), parent=parent,
                 F=frozenset(F) if F is not None else None, kids=[])
        if parent is not None:
            P = self.B[parent]
            assert b['F'] <= self.Z(parent) and len(b['F']) == len(b['T']) and is_flat(b['F'])
            # (i): T = F + c for some c
            assert any(frozenset(x ^ cc for x in b['F']) == b['T'] for cc in range(1 << self.m))
            P['kids'].append(len(self.B))
        assert is_flat(b['T']) and all(abs(v) == 1 for v in b['w'].values())
        self.B.append(b)
        return len(self.B) - 1

    def Z(self, i):
        b = self.B[i]
        return frozenset(x for x in b['T'] if b['w'][x] == b['eps'])

    def N(self, i):
        return self.B[i]['T'] - self.Z(i)

    def check(self):
        """(i), (iii): kids' F partition Z of every block below level L, T's disjoint per level."""
        for i, b in enumerate(self.B):
            if b['k'] < self.L:
                Fs = [self.B[j]['F'] for j in b['kids']]
                assert sum(len(F) for F in Fs) == len(self.Z(i)) and frozenset().union(*Fs) == self.Z(i)
        for k in range(self.L + 1):
            Ts = [b['T'] for b in self.B if b['k'] == k]
            assert sum(len(T) for T in Ts) == len(frozenset().union(*Ts))

    def pieces(self):
        out = []
        for b in self.B:
            k = b['k']
            if b['parent'] is None:
                out.append({self.enc(x, k): 1 for x in b['T']})
            out.append({self.enc(x, k): b['w'][x] for x in b['T']})
            if b['parent'] is not None:
                P = self.B[b['parent']]
                d = {self.enc(x, P['k']): P['eps'] for x in b['F']}
                d.update({self.enc(x, k): b['eps'] for x in b['T']})
                out.append(d)
        return out

    def states(self):
        out = []
        for d in self.pieces():
            s = np.full(1 << self.n, -1, dtype=np.int64)
            for p, v in d.items():
                s[p] = 0 if v == 1 else 2
            out.append(s)
        return out
