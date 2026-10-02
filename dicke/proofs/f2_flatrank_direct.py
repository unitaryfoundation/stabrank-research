"""Direct encoding: one variable per flat of F_2^n, XOR constraints per point, at most r flats.
usage: python direct.py <name> <args...> <r> <timeout>"""
import sys, itertools, subprocess, time, os
from f2_flatrank_targets import target
from f2_flatrank_sat import CNF

def rref_subspaces(n, d):
    for pivots in itertools.combinations(range(n), d):
        free = [[c for c in range(p + 1, n) if c not in pivots] for p in pivots]
        nfree = sum(len(f) for f in free)
        for bits in itertools.product((0, 1), repeat=nfree):
            rows, t = [], 0
            for i, p in enumerate(pivots):
                v = 1 << p
                for c in free[i]:
                    if bits[t]: v |= 1 << c
                    t += 1
                rows.append(v)
            yield rows

def flats(n):
    N = 1 << n
    out = []
    for d in range(n + 1):
        for rows in rref_subspaces(n, d):
            V = [0]
            for v in rows: V = V + [x ^ v for x in V]
            seen = set()
            for x0 in range(N):
                key = min(x0 ^ v for v in V)
                if key in seen: continue
                seen.add(key)
                out.append(sorted(x0 ^ v for v in V))
    return out

def main():
    name = sys.argv[1]; nums = list(map(int, sys.argv[2:]))
    r, cap = nums[-2], nums[-1]
    n, tgt = target(name, nums[:-2])
    F = flats(n)
    C = CNF()
    y = [C.var() for _ in F]
    N = 1 << n
    by_pt = [[] for _ in range(N)]
    for i, A in enumerate(F):
        for x in A: by_pt[x].append(y[i])
    for x in range(N):
        t = C.xor_chain(by_pt[x])
        C.add(t if tgt[x] else -t)
    # cardinality <= r via sequential counter
    m = len(y)
    s = [[C.var() for _ in range(r)] for _ in range(m)]
    for i in range(m):
        C.add(-y[i], s[i][0])
        if i > 0:
            for j in range(r):
                C.add(-s[i-1][j], s[i][j])
            for j in range(1, r):
                C.add(-y[i], -s[i-1][j-1], s[i][j])
            C.add(-y[i], -s[i-1][r-1])
    path = f"direct_{name}_{'_'.join(map(str, nums[:-2]))}_r{r}.cnf"
    C.write(path)
    t0 = time.time()
    try:
        out = subprocess.run(["nice", "-n", "19", "kissat", "-q", path], capture_output=True, text=True, timeout=cap).stdout
    except subprocess.TimeoutExpired:
        print(name, nums[:-2], "r <=", r, "TIMEOUT", f"{time.time()-t0:.0f}s", flush=True); return
    dt = time.time() - t0
    if "s UNSATISFIABLE" in out:
        print(name, nums[:-2], "r <=", r, "UNSAT", f"{dt:.0f}s", flush=True); return
    model = {}
    for line in out.splitlines():
        if line.startswith("v "):
            for tok in line[2:].split():
                v = int(tok)
                if v: model[abs(v)] = v > 0
    chosen = [F[i] for i in range(m) if model.get(y[i])]
    acc = [0] * N
    for A in chosen:
        for x in A: acc[x] ^= 1
    assert acc == list(tgt)
    print(name, nums[:-2], "r <=", r, "SAT", len(chosen), "flats", f"{dt:.0f}s", flush=True)
    for A in chosen:
        print("  dim", len(A).bit_length() - 1, [format(x, f"0{n}b")[::-1] for x in A])

main()
