#!/usr/bin/env python3
"""Round 29 route 19: a one-strand sign chain (S0562) with a non-free top atom (Conjecture B3.5).

m = 4 base bits x1..x4 (bits 0..3), one level bit (bit 4), L = 1, n = 5, M = 6.
Level 0: T^0 = F_2^4, q^0 = x1 x4, Z_0 = {x1=0} u {x1=1,x4=0} = F^0_1 u F^0_2, c_j = 0, e_j = +1.
Level 1: T^1_1 = {x1=0} with q = x2 x3 + x4 (half-rank 1, balanced), T^1_2 = {x1=1,x4=0}, q = 0.
Prints: atoms + route 11 classification, exact Sigma/a_max of V, the depth of the target
t = -1_{Z_1 x 1} in V, and a_max of V' = V + the two ladder states of 1_{x1=0, q=1} at level 1.
Usage: uv run --with numpy python scripts/r29_19_chain.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import make_state, sigma_and_amax, smith_exponents, atoms_of, I4, bit
from r29_11_atoms import classify

n = 5
b = lambda x, j: bit(x, j - 1)          # x_j, j = 1..4
lev = lambda x: bit(x, 4)
st = lambda sup, ph: make_state(n, sup, ph)
u0 = st(lambda x: lev(x) == 0, lambda x: 0)
u0p = st(lambda x: lev(x) == 0, lambda x: 2 * (b(x, 1) & b(x, 4)))
B1 = st(lambda x: b(x, 1) == 0, lambda x: 0)
B2 = st(lambda x: b(x, 1) == 1 and b(x, 4) == 0, lambda x: 0)
U11 = st(lambda x: lev(x) == 1 and b(x, 1) == 0, lambda x: 2 * ((b(x, 2) & b(x, 3)) ^ b(x, 4)))
U12 = st(lambda x: lev(x) == 1 and b(x, 1) == 1 and b(x, 4) == 0, lambda x: 0)
V = [u0, u0p, B1, B2, U11, U12]
lad = [st(lambda x: lev(x) == 1 and b(x, 1) == 0 and b(x, 2) == 1 and b(x, 3) == 1,
          lambda x: 2 * b(x, 4)),
       st(lambda x: lev(x) == 1 and b(x, 1) == 0 and b(x, 4) == 1, lambda x: 0)]


def tval(x):  # the chain sum 1/4 (u0+u0') - 1/2 (B1+B2+U11+U12) = -1_{Z_1 x 1}
    if lev(x) == 0:
        return 0
    if b(x, 1) == 1:
        return -1 if b(x, 4) == 0 else 0
    return -1 if ((b(x, 2) & b(x, 3)) ^ b(x, 4)) == 0 else 0


def chain_sum_ok():
    from fractions import Fraction as Fr
    co = [Fr(1, 4), Fr(1, 4), Fr(-1, 2), Fr(-1, 2), Fr(-1, 2), Fr(-1, 2)]
    for x in range(1 << n):
        re = sum(c * I4[s[x]][0] for c, s in zip(co, V) if s[x] >= 0)
        im = sum(c * I4[s[x]][1] for c, s in zip(co, V) if s[x] >= 0)
        if (re, im) != (tval(x), 0):
            return False
    return True


def depth_of_target(states):
    out = sigma_and_amax(states, return_sigma=True)
    atom, sig = out["atom"], out["sigma"]
    K = out["K"]
    tcol = [(0, 0)] * K
    for x in range(1 << n):
        tcol[atom[x]] = (tval(x), 0)
    base = sum(smith_exponents(sig))
    for e in range(0, 8):
        sc = (1 << (e // 2))
        col = [(a * sc, c * sc) for a, c in tcol]
        if e % 2:
            col = [(a - c, a + c) for a, c in col]   # times varpi = 1 + i
        if sum(smith_exponents(sig + [col])) == base:
            return out, e
    return out, None


print("chain sum equals -1_{Z_1 x 1}:", chain_sum_ok())
print("classify(V):", classify(V))
o, e = depth_of_target(V)
print("V : M=%d atoms=%d |Sigma|=%d exps=%s a_max=%s exps_B=%s; e_min(V,t)=%s"
      % (o["M"], o["K"], o["nsigma"], o["exps"], o["amax"], o["exps_B"], e))
o2, e2 = depth_of_target(V + lad[1:])  # lad[0] = 1_{q=1} - lad[1] lies in V + lad[1]
print("V': M=%d atoms=%d |Sigma|=%d exps=%s a_max=%s; e_min(V',t)=%s"
      % (o2["M"], o2["K"], o2["nsigma"], o2["exps"], o2["amax"], e2))
