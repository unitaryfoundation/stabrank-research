"""Signed Lagrangians (stabilizer groups of 5-qubit states) all of whose elements are allowed.
allowed (Q, sigma)  <=>  projector Pi_{-sigma Q} psi is cheap (rank <= 4), or not yet proven non-cheap (mode 'sound').
usage: lb_vocab.py a b c optimistic|sound"""
import sys, os, pickle, time, itertools, numpy as np
a, b, c = map(int, sys.argv[1:4]); mode = sys.argv[4]; n = 5; D = 32
HERE = os.path.dirname(os.path.abspath(__file__))
st = pickle.load(open(os.path.join(HERE, f"lb_{a}{b}{c}_step1.pkl"), 'rb'))
ex = os.path.join(HERE, f"lb_{a}{b}{c}_exact.pkl"); exact = pickle.load(open(ex, 'rb')) if os.path.exists(ex) else {}
pc = [bin(i).count('1') for i in range(D)]
def parse(nm):
    x = z = 0
    for q, ch in enumerate(nm):
        bit = 1 << (n - 1 - q)
        if ch in 'XY': x |= bit
        if ch in 'ZY': z |= bit
    return x, z
allowed = set(); unknown = 0
for nm, res in st.items():
    x, z = parse(nm)
    for eps, r in res.items():
        status = 'cheap' if r is not None else exact.get((nm, eps), 'unknown')     # exact: 'cheap' | 'noncheap' | 'unknown'
        if status == 'unknown': unknown += 1
        if status == 'cheap' or (status == 'unknown' and mode == 'sound'): allowed.add((x, z, -eps))
print(f"mode {mode}: {len(allowed)} allowed signed Paulis ({unknown} still unknown)", flush=True)
def mul(g, h):
    (x1, z1, s1), (x2, z2, s2) = g, h; x3, z3 = x1 ^ x2, z1 ^ z2
    e = (pc[x1 & z1] + pc[x2 & z2] - pc[x3 & z3] + 2 * pc[z1 & x2]) % 4
    return (x3, z3, s1 * s2 * (1 if e == 0 else -1)), e
def commute(g, h): return (pc[g[0] & h[1]] + pc[g[1] & h[0]]) % 2 == 0
al = sorted(allowed); index = {g: i for i, g in enumerate(al)}; groups = []; t0 = time.time()
def extend(group, start):
    if len(group) == D: groups.append(frozenset(group)); return
    for i in range(start, len(al)):
        g = al[i]
        if g in group or any(not commute(g, h) for h in group): continue
        new = []; ok = True
        for h in group:
            r, e = mul(h, g)
            if e % 2 or (r[0] or r[1]) and r not in allowed: ok = False; break
            if (r[0], r[1]) == (0, 0) and r[2] != 1: ok = False; break
            new.append(r)
        if not ok or min(index[x] for x in new if (x[0] or x[1])) < i: continue
        extend(group | set(new), i + 1)
extend({(0, 0, 1)}, 0)
print(f"vocabulary: {len(groups)} signed Lagrangians inside the allowed set  ({time.time()-t0:.0f}s)", flush=True)
pickle.dump(groups, open(os.path.join(HERE, f"lb_{a}{b}{c}_vocab_{mode}.pkl"), 'wb'))
