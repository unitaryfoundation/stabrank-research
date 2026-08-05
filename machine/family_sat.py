# /// script
# requires-python = ">=3.10"
# dependencies = ["python-sat"]
# ///
"""SAT search for N-families in the r(n) system.

An N-family is symmetric M_1..M_N in F2^{n x n} with
sum_i det(M_i + diag x) = 1 for every x in F2^n, equivalently
sum_i det((M_i)_T) = [T = [n]] for every T subseteq [n].

Encoding is derived purely by interpolation: for each diagonal value d
and each subset T, the ANF of m -> det over F2 of the symmetric matrix
with diagonal d and off-diagonal entries m, restricted to T, is computed
by a Moebius transform over edge subsets. No hand-derived determinant
formulas are used. Any SAT model is re-verified against the original
definition (all 2^n values of x) before being reported.

Usage:
  family_sat.py n N            # enumerate diagonal configs in-process
  family_sat.py n N orbitfile  # read canonical diagonal tuples from file
"""
import sys
import itertools
from pysat.solvers import Cadical195


def det_f2(rows, k):
    r = list(rows)
    for c in range(k):
        piv = -1
        for i in range(c, k):
            if (r[i] >> c) & 1:
                piv = i
                break
        if piv < 0:
            return 0
        r[c], r[piv] = r[piv], r[c]
        for i in range(k):
            if i != c and (r[i] >> c) & 1:
                r[i] ^= r[c]
    return 1


def build_rows(n, dmask, edge_bits, edges):
    rows = [0] * n
    for v in range(n):
        rows[v] |= ((dmask >> v) & 1) << v
    for e, (a, b) in enumerate(edges):
        if (edge_bits >> e) & 1:
            rows[a] |= 1 << b
            rows[b] |= 1 << a
    return rows


def minor(rows, T, n):
    idx = [v for v in range(n) if (T >> v) & 1]
    k = len(idx)
    sub = []
    for i in idx:
        r = 0
        for j, vj in enumerate(idx):
            r |= ((rows[i] >> vj) & 1) << j
        sub.append(r)
    return det_f2(sub, k)


def anf_table(n, edges):
    """anf[(d, T)] = list of edge-index frozensets whose monomials appear."""
    table = {}
    subsets = [T for T in range(1 << n) if bin(T).count("1") >= 2]
    for T in subsets:
        eT = [e for e, (a, b) in enumerate(edges)
              if (T >> a) & 1 and (T >> b) & 1]
        k = len(eT)
        for d in range(1 << n):
            vals = []
            for s in range(1 << k):
                bits = 0
                for j in range(k):
                    if (s >> j) & 1:
                        bits |= 1 << eT[j]
                vals.append(minor(build_rows(n, d, bits, edges), T, n))
            # Moebius transform to ANF coefficients
            a = list(vals)
            for j in range(k):
                for s in range(1 << k):
                    if (s >> j) & 1:
                        a[s] ^= a[s ^ (1 << j)]
            mons = [frozenset(eT[j] for j in range(k) if (s >> j) & 1)
                    for s in range(1 << k) if a[s]]
            table[(d, T)] = mons
    return table


def solve_config(n, N, ds, edges, table):
    E = len(edges)
    full = (1 << n) - 1
    nv = N * E

    def xvar(i, e):
        return 1 + i * E + e

    clauses = []
    aux = [nv]                      # last used var id, boxed

    def new_var():
        aux[0] += 1
        return aux[0]

    prod_cache = {}

    def monomial_lit(vs):
        vs = tuple(sorted(vs))
        if len(vs) == 1:
            return vs[0]
        if vs not in prod_cache:
            a = new_var()
            for v in vs:
                clauses.append([-a, v])
            clauses.append([a] + [-v for v in vs])
            prod_cache[vs] = a
        return prod_cache[vs]

    def encode_xor(lits, target):
        # XOR of lits == target
        if not lits:
            if target:
                v = new_var()        # contradiction: v and not-v
                clauses.append([v])
                clauses.append([-v])
            return
        cur = lits[0]
        for l in lits[1:]:
            y = new_var()
            a, b = cur, l
            clauses.append([a, b, -y])
            clauses.append([-a, -b, -y])
            clauses.append([-a, b, y])
            clauses.append([a, -b, y])
            cur = y
        clauses.append([cur] if target else [-cur])

    for T in range(1 << n):
        if bin(T).count("1") < 2:
            continue
        target = 1 if T == full else 0
        parity = {}                  # frozenset of global var ids -> parity
        for i in range(N):
            for mon in table[(ds[i], T)]:
                key = frozenset(xvar(i, e) for e in mon)
                parity[key] = parity.get(key, 0) ^ 1
        const = parity.pop(frozenset(), 0)
        target ^= const
        lits = [monomial_lit(k) for k, p in parity.items() if p]
        encode_xor(lits, target)

    if MAXW is not None:
        from pysat.card import CardEnc, EncType
        lits = [1 + i * E + e for i in range(N) for e in range(E)]
        cnf = CardEnc.atmost(lits=lits, bound=MAXW,
                             top_id=aux[0], encoding=EncType.seqcounter)
        clauses.extend(cnf.clauses)
        aux[0] = max(aux[0], cnf.nv)
    with Cadical195(bootstrap_with=clauses) as s:
        if BUDGET:
            s.conf_budget(BUDGET)
            res = s.solve_limited()
        else:
            res = s.solve()
        if res is None:
            return "UNKNOWN"
        if not res:
            return None
        model = set(l for l in s.get_model() if l > 0)
        fam = []
        for i in range(N):
            bits = 0
            for e in range(E):
                if xvar(i, e) in model:
                    bits |= 1 << e
            fam.append(build_rows(n, ds[i], bits, edges))
        return fam


def verify_family(n, fam):
    """Check the original definition on all 2^n diagonal arguments."""
    for x in range(1 << n):
        t = 0
        for rows in fam:
            shifted = [rows[v] ^ (((x >> v) & 1) << v) for v in range(n)]
            t ^= det_f2(shifted, n)
        if t != 1:
            return False
    return True


def load_anf_file(path, n, edges):
    """Load a table produced by anfgen.c; verify a sample against the
    in-process interpolation before trusting it."""
    raw = {}
    with open(path) as f:
        for line in f:
            parts = line.split()
            d, T, cnt = int(parts[0]), int(parts[1]), int(parts[2])
            mons = []
            for tok in parts[3:3 + cnt]:
                g = int(tok)
                mons.append(frozenset(e for e in range(len(edges))
                                      if (g >> e) & 1))
            raw[(d, T)] = mons

    class Table:
        def __getitem__(self, key):
            d, T = key
            return raw[(d & T, T)]
    # spot check against direct evaluation on random assignments
    import random
    rng = random.Random(7)
    for _ in range(200):
        T = rng.randrange(1 << n)
        if bin(T).count("1") < 2:
            continue
        d = rng.randrange(1 << n)
        bits = rng.randrange(1 << len(edges))
        direct = minor(build_rows(n, d & T, bits, edges), T, n)
        acc = 0
        for mon in raw[(d & T, T)]:
            if all((bits >> e) & 1 for e in mon):
                acc ^= 1
        assert acc == direct, f"table mismatch at d={d} T={T}"
    return Table()


BUDGET = 0
MAXW = None


def main():
    global BUDGET, MAXW
    if "--maxweight" in sys.argv:
        i = sys.argv.index("--maxweight")
        MAXW = int(sys.argv[i + 1])
        del sys.argv[i:i + 2]
    if "--budget" in sys.argv:
        i = sys.argv.index("--budget")
        BUDGET = int(sys.argv[i + 1])
        del sys.argv[i:i + 2]
    n, N = int(sys.argv[1]), int(sys.argv[2])
    edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
    tfile = None
    if "--table" in sys.argv:
        i = sys.argv.index("--table")
        tfile = sys.argv[i + 1]
        del sys.argv[i:i + 2]
    table = load_anf_file(tfile, n, edges) if tfile else anf_table(n, edges)
    if len(sys.argv) > 3:
        configs = []
        with open(sys.argv[3]) as f:
            for line in f:
                configs.append(tuple(int(t) for t in line.split()))
    else:
        freeN = N - 2
        configs = []
        for tup in itertools.product(range(1 << n), repeat=freeN):
            x = 0
            for v in tup:
                x ^= v
            configs.append((0,) + tup + (x,))
    sat = 0
    unknown = 0
    for ci, ds in enumerate(configs):
        fam = solve_config(n, N, ds, edges, table)
        if fam == "UNKNOWN":
            unknown += 1
            print(f"UNKNOWN (budget) ds={ds}", file=sys.stderr)
            fam = None
        elif fam is not None:
            if not verify_family(n, fam):
                print(f"ENCODING BUG: model fails direct check, ds={ds}")
                sys.exit(1)
            sat += 1
            print(f"SAT ds={ds}")
            for i, rows in enumerate(fam):
                print(f"  M{i+1}: " + " ".join(format(r, f"0{n}b")[::-1]
                                               for r in rows))
            sys.stdout.flush()
            if len(sys.argv) <= 4:
                print(f"family found after {ci+1}/{len(configs)} configs")
                sys.exit(0)
        if (ci + 1) % 500 == 0:
            print(f"  ...{ci+1}/{len(configs)} configs, {sat} SAT",
                  file=sys.stderr)
    print(f"n={n} N={N}: {len(configs)} configs, {sat} SAT, "
          f"{unknown} unknown -> "
          f"{'family exists' if sat else 'no family found'}")


if __name__ == "__main__":
    main()
