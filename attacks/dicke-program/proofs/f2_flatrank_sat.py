"""SAT encoding: is a given f: F_2^n -> F_2 a sum (mod 2) of exactly r nonempty
affine flats?  Each flat is {x : M x = b} with M in reduced row echelon form
(unique representation), flats strictly lex-ordered.  Uses kissat."""
import sys, subprocess, itertools, os, time

class CNF:
    def __init__(self):
        self.nv = 0; self.cl = []
    def var(self):
        self.nv += 1; return self.nv
    def add(self, *lits): self.cl.append(list(lits))
    def xor_chain(self, lits, out=None):
        """returns variable equal to XOR of lits (lits may include constants via None?)."""
        assert lits
        cur = lits[0]
        for a in lits[1:]:
            t = self.var()
            # t = cur xor a
            self.add(-t, cur, a); self.add(-t, -cur, -a); self.add(t, -cur, a); self.add(t, cur, -a)
            cur = t
        if out is not None:
            self.add(-out, cur); self.add(out, -cur)
        return cur
    def and_gate(self, lits):
        t = self.var()
        for a in lits: self.add(-t, a)
        self.add(t, *[-a for a in lits])
        return t
    def write(self, path):
        with open(path, 'w') as fh:
            fh.write(f"p cnf {self.nv} {len(self.cl)}\n")
            fh.write("\n".join(" ".join(map(str, c)) + " 0" for c in self.cl) + "\n")

def encode(n, target, r, distinct=True):
    """target: dict/list of length 2^n with 0/1 values (index = bitmask)."""
    C = CNF()
    M = [[[C.var() for l in range(n)] for k in range(n)] for j in range(r)]
    b = [[C.var() for k in range(n)] for j in range(r)]
    TRUE = C.var(); C.add(TRUE)
    for j in range(r):
        # nz[k] = OR_l M[k][l]
        nz = []
        for k in range(n):
            t = C.var(); nz.append(t)
            for l in range(n): C.add(t, -M[j][k][l])
            C.add(-t, *M[j][k])
            C.add(t, -b[j][k])            # zero row => b = 0
        for k in range(n - 1):
            C.add(nz[k], -nz[k + 1])      # nonzero rows first
        # lead[k][l]
        lead = [[None] * n for _ in range(n)]
        for k in range(n):
            for l in range(n):
                t = C.var(); lead[k][l] = t
                C.add(-t, M[j][k][l])
                for lp in range(l): C.add(-t, -M[j][k][lp])
                C.add(t, -M[j][k][l], *[M[j][k][lp] for lp in range(l)])
                # RREF: pivot column zero elsewhere
                for kp in range(n):
                    if kp != k: C.add(-t, -M[j][kp][l])
                # pivots increasing: row k+1 has zeros at columns <= l
                if k + 1 < n:
                    for lp in range(l + 1):
                        C.add(-t, -M[j][k + 1][lp])
    # membership
    N = 1 << n
    In = [[None] * N for _ in range(r)]
    for j in range(r):
        for x in range(N):
            Es = []
            for k in range(n):
                lits = [M[j][k][l] for l in range(n) if (x >> l) & 1] + [b[j][k]]
                t = C.xor_chain(lits)          # t = (sum M_kl x_l) xor b_k ; want t = 0
                Es.append(-t)
            In[j][x] = C.and_gate(Es)
    for x in range(N):
        t = C.xor_chain([In[j][x] for j in range(r)])
        C.add(t if target[x] else -t)
    # strict lex order of (b_j, M_j) vectors between consecutive flats
    if distinct:
        def vec(j):
            return b[j] + [M[j][k][l] for k in range(n) for l in range(n)]
        for j in range(r - 1):
            u, v = vec(j), vec(j + 1)
            # u < v lexicographically: standard encoding with eq-prefix vars
            L = len(u)
            eq = [C.var() for _ in range(L + 1)]   # eq[i]: u[:i] == v[:i]
            C.add(eq[0])
            for i in range(L):
                # eq[i+1] <-> eq[i] and (u[i] == v[i])
                C.add(-eq[i + 1], eq[i]); C.add(-eq[i + 1], -u[i], v[i]); C.add(-eq[i + 1], u[i], -v[i])
                C.add(eq[i + 1], -eq[i], u[i], v[i]); C.add(eq[i + 1], -eq[i], -u[i], -v[i])
                # eq[i] and u[i]=1 => v[i]=1  (u <= v at first difference)
                C.add(-eq[i], -u[i], v[i])
            C.add(-eq[L])  # not all equal
    return C, M, b

def decode(n, r, M, b, model):
    val = lambda v: model[v]
    flats = []
    N = 1 << n
    for j in range(r):
        pts = []
        for x in range(N):
            ok = True
            for k in range(n):
                s = sum(val(M[j][k][l]) for l in range(n) if (x >> l) & 1) % 2
                if s != val(b[j][k]): ok = False; break
            if ok: pts.append(x)
        flats.append(pts)
    return flats

def solve(n, target, r, tag, timeout=900, distinct=True):
    d = os.path.dirname(os.path.abspath(__file__))
    C, M, b = encode(n, target, r, distinct)
    path = f"{d}/{tag}_r{r}.cnf"
    C.write(path)
    t0 = time.time()
    try:
        out = subprocess.run(["nice", "-n", "19", "kissat", "-q", path], capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return "TIMEOUT", None, time.time() - t0
    dt = time.time() - t0
    if "s UNSATISFIABLE" in out: return "UNSAT", None, dt
    if "s SATISFIABLE" in out:
        model = {}
        for line in out.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    v = int(tok)
                    if v != 0: model[abs(v)] = 1 if v > 0 else 0
        flats = decode(n, r, M, b, model)
        # verify
        N = 1 << n
        acc = [0] * N
        for F in flats:
            for x in F: acc[x] ^= 1
        assert all(acc[x] == target[x] for x in range(N)), "verification failed"
        return "SAT", flats, dt
    return "UNKNOWN", out, dt

def dicke(n, k):
    return [1 if bin(x).count("1") == k else 0 for x in range(1 << n)]

if __name__ == "__main__":
    n, k, r = map(int, sys.argv[1:4])
    res, flats, dt = solve(n, dicke(n, k), r, f"d{n}{k}")
    print(n, k, r, res, f"{dt:.1f}s")
    if flats:
        for F in flats:
            print(len(F), [format(x, f"0{n}b")[::-1] for x in F])
