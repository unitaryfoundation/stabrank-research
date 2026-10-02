"""Structure of the h=6 constant-weight family (route 53): fibres of x -> {j : f_j(x)=0}, ranks, weights."""
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ptcap_verify import parse  # noqa: E402

fams = parse(sys.argv[1])
for hdr, fam in fams:
    h = len(fam[0][0])
    N = 1 << h
    fs = []
    for a, b in fam[1:]:
        tab = []
        for x in range(N):
            bits = [(x >> s) & 1 for s in range(h)]
            v = sum((a[s] // 2) * bits[s] for s in range(h)) + sum(bits[s] * bits[t] for s, t in b)
            tab.append(v % 2)
        fs.append((a, b, tab))
    m = len(fs)
    print(hdr)
    for a, b, tab in fs:
        B = [[0] * h for _ in range(h)]
        for s, t in b:
            B[s][t] ^= 1
            B[t][s] ^= 1
        # F_2 rank
        rows = [sum(B[i][j] << j for j in range(h)) for i in range(h)]
        rk, basis = 0, []
        for r in rows:
            for bv in basis:
                r = min(r, r ^ bv)
            if r:
                basis.append(r)
        print(f"  f: weight {sum(tab)}, alt-rank {len(basis)}")
    fib = Counter()
    for x in range(1, N):
        Z = tuple(j for j in range(m) if fs[j][2][x] == 0)
        fib[Z] += 1
    print("  fibre sizes over zero-sets:", sorted(fib.items(), key=lambda kv: kv[0]))
    # linear structure: is each fibre U {0} a subspace?
    for Z in fib:
        pts = [x for x in range(1, N) if tuple(j for j in range(m) if fs[j][2][x] == 0) == Z]
        S = set(pts) | {0}
        closed = all((u ^ v) in S for u in S for v in S)
        print(f"   Z={Z}: {len(pts)} pts, fibre+0 is subspace: {closed}")
