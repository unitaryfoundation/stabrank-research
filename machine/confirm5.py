# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "sympy"]
# ///
"""Exact confirmation of excl5 survivors: does F_4 lie in the span of
the 5 terms with ALL coefficients nonzero? Numeric prefilter, then
exact linear algebra over Q(omega_8) on anything that passes.
Usage: confirm5.py <shard> <nshards>"""
import sys, numpy as np, sympy as sp
from itertools import product
shard, nsh = int(sys.argv[1]), int(sys.argv[2])
E4 = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
P4 = list(product([0,1],repeat=4))
def decode(tid):
    d = tid & 15; l = (tid>>4) & 15; c = (tid>>8) & 63
    return d, l, c
def numval(tid, z):
    d,l,c = decode(tid)
    de = sum(((d>>v)&1)*z[v] for v in range(4))
    ex = sum(((l>>v)&1)*z[v] for v in range(4)) + \
         sum(((c>>k)&1)*z[a]*z[b] for k,(a,b) in enumerate(E4))
    return (1j)**de * (-1.0)**ex
I8 = sp.exp(sp.pi*sp.I/4)
def symval(tid, z):
    d,l,c = decode(tid)
    de = sum(((d>>v)&1)*z[v] for v in range(4))
    ex = sum(((l>>v)&1)*z[v] for v in range(4)) + \
         sum(((c>>k)&1)*z[a]*z[b] for k,(a,b) in enumerate(E4))
    return sp.I**de * (-1)**ex
bn = np.array([np.exp(1j*np.pi*sum(z)/4) for z in P4])
bs = sp.Matrix([I8**sum(z) for z in P4])
# VALIDATION: restrictions of each survivor must be census members
# under THIS program's decoder. Catches any encoding drift from excl5.
def t3id_local(tid, j):
    d,l,c = decode(tid)
    keep = [v for v in range(4) if v != j]
    d3 = sum(((d>>keep[v])&1)<<v for v in range(3))
    l3 = sum(((l>>keep[v])&1)<<v for v in range(3))
    E3 = [(0,1),(0,2),(1,2)]
    c3 = 0
    for e,(x,y) in enumerate(E3):
        a,b = keep[x], keep[y]
        c3 |= ((c>>E4.index((min(a,b),max(a,b))))&1)<<e
    return d3*64 + l3*8 + c3
cen5 = set()
for ln in open("c5census.txt"):
    if ln.startswith("HIT"):
        cen5.add(tuple(sorted(int(x) for x in
                              ln.split("(")[1].strip(")\n").split(","))))
cen4 = set()
for ln in open("t4census.txt"):
    cen4.add(tuple(sorted(int(x) for x in ln.strip().strip("()").split(","))))

rows = []
for line in open("e5all.txt"):
    if line.startswith("SURV "):
        rows.append([int(x) for x in line.split()[1:6]])
print(f"survivors to check: {len(rows)}", flush=True)
badval = 0
for sup in rows[:200]:
    for j in range(4):
        r = tuple(sorted(t3id_local(t, j) for t in sup))
        ok = r in cen5
        if not ok:
            u = sorted(set(r))
            ok = len(u) == 4 and tuple(u) in cen4
        if not ok: badval += 1
print(f"VALIDATION: restriction-membership failures {badval} of 800", flush=True)
if badval:
    print("ENCODING MISMATCH with excl5 - aborting"); sys.exit(2)
npass = 0; nexact = 0
for i, sup in enumerate(rows):
    if i % nsh != shard: continue
    A = np.array([[numval(t, z) for t in sup] for z in P4])
    c, *_ = np.linalg.lstsq(A, bn, rcond=None)
    if np.linalg.norm(A @ c - bn) > 1e-7: continue
    if np.any(np.abs(c) < 1e-9): continue
    npass += 1
    M = sp.Matrix([[symval(t, z) for t in sup] for z in P4])
    sol = sp.linsolve((M, bs))
    if sol == sp.EmptySet: continue
    v = list(sol)[0]
    if any((not x.free_symbols) and sp.simplify(x) == 0 for x in v): continue
    nexact += 1
    print("EXACT 5-TERM DECOMPOSITION OF F_4:", sup, flush=True)
    print("   coeffs:", [sp.nsimplify(sp.simplify(x)) for x in v], flush=True)
print(f"shard {shard} DONE: numeric-pass {npass}, exact {nexact}")
