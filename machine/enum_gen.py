# /// script
# requires-python = ">=3.10"
# dependencies = ["python-sat"]
# ///
"""Enumerate ALL weight-<=W families at n=5 in orbit (0,0,e0,e0,e1,e1),
then canonicalize under the residual symmetry group."""
import sys, itertools
sys.argv = ["x", "5", "6"]
import importlib.util
spec = importlib.util.spec_from_file_location("fs", "family_sat.py")
fs = importlib.util.module_from_spec(spec)
fs.__name__ = "fs"
exec(open("family_sat.py").read().split('if __name__')[0], fs.__dict__)

from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType

import os
n = int(os.environ.get("EN", 5)); N = int(os.environ.get("EN_N", 6))
W = int(os.environ.get("EW", 10))
edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
E = len(edges)
ds = tuple(int(t) for t in os.environ.get("EDS", "0 0 1 1 2 2").split())
table = fs.anf_table(n, edges)

# build clauses exactly as solve_config does (reuse via a tweaked copy)
clauses = []
aux = [N * E]
def new_var():
    aux[0] += 1
    return aux[0]
prod_cache = {}
def monomial_lit(vs):
    vs = tuple(sorted(vs))
    if len(vs) == 1: return vs[0]
    if vs not in prod_cache:
        a = new_var()
        for v in vs: clauses.append([-a, v])
        clauses.append([a] + [-v for v in vs])
        prod_cache[vs] = a
    return prod_cache[vs]
def encode_xor(lits, target):
    if not lits:
        if target:
            v = new_var(); clauses.append([v]); clauses.append([-v])
        return
    cur = lits[0]
    for l in lits[1:]:
        y = new_var()
        clauses.append([cur, l, -y]); clauses.append([-cur, -l, -y])
        clauses.append([-cur, l, y]); clauses.append([cur, -l, y])
        cur = y
    clauses.append([cur] if target else [-cur])
full = (1 << n) - 1
for T in range(1 << n):
    if bin(T).count("1") < 2: continue
    target = 1 if T == full else 0
    parity = {}
    for i in range(N):
        for mon in table[(ds[i], T)]:
            key = frozenset(1 + i * E + e for e in mon)
            parity[key] = parity.get(key, 0) ^ 1
    const = parity.pop(frozenset(), 0)
    target ^= const
    encode_xor([monomial_lit(k) for k, p in parity.items() if p], target)
lits = [1 + i * E + e for i in range(N) for e in range(E)]
cnf = CardEnc.atmost(lits=lits, bound=W, top_id=aux[0],
                     encoding=EncType.seqcounter)
clauses.extend(cnf.clauses)

sols = []
with Cadical195(bootstrap_with=clauses) as s:
    while s.solve() and len(sols) < 200000:
        model = set(l for l in s.get_model() if l > 0)
        bits = tuple(frozenset(e for e in range(E)
                     if (1 + i * E + e) in model) for i in range(N))
        sols.append(bits)
        s.add_clause([-(1 + i * E + e) if (1 + i * E + e) in model
                      else (1 + i * E + e)
                      for i in range(N) for e in range(E)])
print(f"total weight<={W} solutions: {len(sols)}")

# canonicalize: coordinate perms fixing {0,1} and {2,3,4}; matrices
# sorted by (diagonal-class, edges)
eidx = {e: i for i, e in enumerate(edges)}
marked = sorted(set(v for d in ds for v in range(n) if (d >> v) & 1))
free = [v for v in range(n) if v not in marked]
def canon(sol):
    best = None
    for pm in itertools.permutations(marked):
        for pf in itertools.permutations(free):
            pi = dict(zip(marked, pm)); pi.update(zip(free, pf))
            # diagonal of matrix i: 0,0,e0,e0,e1,e1 -> class 0,0,1,1,2,2;
            # coordinate perm maps diag e0 -> e_{pi(0)}: relabel classes
            dclass = [0, 0, 1 + pi[0] if False else 0, 0, 0, 0]
            mats = []
            for i in range(N):
                d = ds[i]
                newd = 0 if d == 0 else (1 << pi[d.bit_length() - 1])
                es = frozenset(eidx[tuple(sorted((pi[edges[e][0]],
                                                  pi[edges[e][1]])))]
                               for e in sol[i])
                mats.append((newd, tuple(sorted(es))))
            key = tuple(sorted(mats))
            if best is None or key < best: best = key
    return best

classes = {}
for sol in sols:
    classes.setdefault(canon(sol), []).append(sol)
print(f"symmetry classes: {len(classes)}")
from collections import Counter
print("class sizes:", Counter(len(v) for v in classes.values()))
# print the first few canonical class representatives
for k, (key, group) in enumerate(sorted(classes.items())[:4]):
    print(f"class {k}: orbit size {len(group)}")
    for dmask, es in key:
        print(f"   diag={dmask:05b} edges=" +
              ",".join(f"{edges[e]}" for e in es))
