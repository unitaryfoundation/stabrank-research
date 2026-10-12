#!/usr/bin/env python3
"""Round 29 route 08: exact F2 flat rank rho_2(f) = least r with f = sum of r flat indicators (mod 2).

Public data only (layer indicators and their hyperplane restrictions).  SAT encoding solved by
kissat (subprocess).  Flat j = {x : R_j x = b_j}, R_j an n x n matrix in reduced row echelon
form (zero rows last, zero row => b = 0, so the flat is nonempty and has a unique
representation); flats strictly lex-ordered (distinct).  An UNSAT answer at every r <= r0 proves
rho_2(f) > r0; a SAT answer is decoded and re-verified pointwise.
Optional symmetry breaking for layers: --point W forces flat 0 to be the point 1^W 0^(n-W).

Usage:
  r29_08_f2rank.py layer N K RMIN RMAX [--point W] [--timeout S]
  r29_08_f2rank.py hyp N K A B RMIN RMAX   (restriction of delta_{N,K} to a.x = B, a = 1^A 0^(N-A))
"""
import os
import subprocess
import sys
import tempfile
import time


SOLVER = ["kissat", "-q"]
NATIVE_XOR = False  # True with cryptominisat5: XOR constraints as native 'x' clauses


class CNF:
    def __init__(self):
        self.nv, self.cl, self.xl = 0, [], []

    def var(self):
        self.nv += 1
        return self.nv

    def add(self, *lits):
        self.cl.append(lits)

    def xor(self, lits):
        """fresh variable equal to the XOR of lits (len >= 1)."""
        if NATIVE_XOR and len(lits) > 1:
            t = self.var()
            self.xl.append([-t] + list(lits))  # t + sum lits = 0, i.e. (-t) + sum lits = 1
            return t
        cur = lits[0]
        for a in lits[1:]:
            t = self.var()
            self.add(-t, cur, a)
            self.add(-t, -cur, -a)
            self.add(t, -cur, a)
            self.add(t, cur, -a)
            cur = t
        return cur

    def conj(self, lits):
        t = self.var()
        for a in lits:
            self.add(-t, a)
        self.add(t, *[-a for a in lits])
        return t

    def dump(self, path):
        with open(path, "w") as fh:
            fh.write("p cnf %d %d\n" % (self.nv, len(self.cl) + len(self.xl)))
            for c in self.cl:
                fh.write(" ".join(map(str, c)) + " 0\n")
            for c in self.xl:
                fh.write("x" + " ".join(map(str, c)) + " 0\n")


def rref_flat(C, n):
    """variables R[k][l], b[k] with RREF constraints; returns (R, b)."""
    R = [[C.var() for _ in range(n)] for _ in range(n)]
    b = [C.var() for _ in range(n)]
    nz = []
    for k in range(n):
        t = C.var()
        nz.append(t)
        for l in range(n):
            C.add(t, -R[k][l])
        C.add(-t, *R[k])
        C.add(t, -b[k])
    for k in range(n - 1):
        C.add(nz[k], -nz[k + 1])
    for k in range(n):
        for l in range(n):
            p = C.var()  # p: the leading 1 of row k is in column l
            C.add(-p, R[k][l])
            for m in range(l):
                C.add(-p, -R[k][m])
            C.add(p, -R[k][l], *[R[k][m] for m in range(l)])
            for kk in range(n):
                if kk != k:
                    C.add(-p, -R[kk][l])
            if k + 1 < n:
                for m in range(l + 1):
                    C.add(-p, -R[k + 1][m])
    C.last_nz = nz  # nz[k]: row k nonzero; the codimension is the number of nonzero rows
    return R, b


def lex_less(C, u, v):
    """u < v lexicographically (lists of variables)."""
    eq = [C.var() for _ in range(len(u) + 1)]
    C.add(eq[0])
    for i in range(len(u)):
        C.add(-eq[i + 1], eq[i])
        C.add(-eq[i + 1], -u[i], v[i])
        C.add(-eq[i + 1], u[i], -v[i])
        C.add(eq[i + 1], -eq[i], u[i], v[i])
        C.add(eq[i + 1], -eq[i], -u[i], -v[i])
        C.add(-eq[i], -u[i], v[i])
    C.add(-eq[len(u)])


def encode(n, target, r, point=None, codims=None):
    """codims (optional): codimension of each flat; then lex order only within equal codims."""
    C = CNF()
    flats, nzs = [], []
    for _ in range(r):
        flats.append(rref_flat(C, n))
        nzs.append(C.last_nz)
    if codims is not None:
        for j, c in enumerate(codims):
            for k in range(n):
                C.add(nzs[j][k] if k < c else -nzs[j][k])
    N = 1 << n
    inn = [[None] * N for _ in range(r)]
    for j, (R, b) in enumerate(flats):
        for x in range(N):
            eqs = [-C.xor([R[k][l] for l in range(n) if (x >> l) & 1] + [b[k]]) for k in range(n)]
            inn[j][x] = C.conj(eqs)
    for x in range(N):
        t = C.xor([inn[j][x] for j in range(r)])
        C.add(t if target[x] else -t)
    first = 0
    if point is not None:  # flat 0 is the single point p
        for x in range(N):
            C.add(inn[0][x] if x == point else -inn[0][x])
        first = 1
    for j in range(first, r - 1):
        if codims is not None and codims[j] != codims[j + 1]:
            continue
        (R1, b1), (R2, b2) = flats[j], flats[j + 1]
        lex_less(C, b1 + [v for row in R1 for v in row], b2 + [v for row in R2 for v in row])
    return C, inn


def solve(n, target, r, point=None, timeout=None, codims=None):
    C, inn = encode(n, target, r, point, codims)
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    C.dump(path)
    t0 = time.time()
    try:
        out = subprocess.run(SOLVER + [path], capture_output=True, text=True,
                             timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        os.remove(path)
        return "TIMEOUT", None, time.time() - t0
    os.remove(path)
    dt = time.time() - t0
    if "s UNSATISFIABLE" in out:
        return "UNSAT", None, dt
    assert "s SATISFIABLE" in out, out[:200]
    model = set()
    for line in out.splitlines():
        if line.startswith("v "):
            model.update(int(t) for t in line[2:].split() if int(t) > 0)
    N = 1 << n
    fl = [[x for x in range(N) if inn[j][x] in model] for j in range(r)]
    acc = [0] * N
    for F in fl:
        assert is_flat(F)
        for x in F:
            acc[x] ^= 1
    assert acc == [int(t) for t in target], "decoded solution fails"
    return "SAT", fl, dt


def is_flat(F):
    if not F or len(F) & (len(F) - 1):
        return False
    S, x0 = set(F), F[0]
    return all((a ^ b ^ x0) in S for a in F for b in F)


def layer(n, k):
    return [1 if bin(x).count("1") == k else 0 for x in range(1 << n)]


def hyp_restriction(n, k, A, B):
    """delta_{n,k} restricted to x_0 + ... + x_{A-1} = B, coordinates x_1..x_{n-1} (x_0 solved)."""
    out = []
    for y in range(1 << (n - 1)):
        x = y << 1
        x0 = (B + bin(x & ((1 << A) - 1)).count("1")) & 1
        out.append(1 if bin(x | x0).count("1") == k else 0)
    return out


def show(n, fl):
    for F in sorted(fl, key=len):
        print("   dim %d  %s" % (len(F).bit_length() - 1,
                                 " ".join(format(x, "0%db" % n)[::-1] for x in sorted(F))))


def lift(K, fl):
    """flats G of F_2^(2K-1) summing to delta_{2K-1,K-1}  ->  flats (G x {1}) u ((G+1) x {0}) of
    F_2^(2K) summing to delta_{2K,K}; verified pointwise."""
    m = 2 * K - 1
    ones = (1 << m) - 1
    out = [sorted([y | (1 << m) for y in G] + [y ^ ones for y in G]) for G in fl]
    acc = [0] * (1 << (m + 1))
    for F in out:
        assert is_flat(F)
        for x in F:
            acc[x] ^= 1
    assert acc == layer(m + 1, K)
    return out


def _cube(job):
    n, tgt, r, W, prof, timeout = job
    res, fl, dt = solve(n, tgt, r, (1 << W) - 1, timeout, [n] + list(prof))
    return W, prof, res, fl, dt


def cubes(n, r, weights, jobs, timeout):
    """exhaustive cube split for an odd-support target: flat 0 = a point 1^W 0^(n-W) (all W, up to
    S_n), flats 1..r-1 with prescribed codimensions, non-increasing, an even number of them points.
    Every decomposition into r distinct flats lies in exactly one cube (up to S_n)."""
    import itertools
    from multiprocessing import Pool
    tgt = [1 if bin(x).count("1") in weights else 0 for x in range(1 << n)]
    assert sum(tgt) % 2 == 1
    profs = [p for p in itertools.combinations_with_replacement(range(n, -1, -1), r - 1)
             if sum(1 for c in p if c == n) % 2 == 0]
    work = [(n, tgt, r, W, p, timeout) for W in range(n + 1) for p in profs]
    print("cubes: %d (weights 0..%d x %d codim profiles)" % (len(work), n, len(profs)), flush=True)
    tally = {}
    with Pool(jobs) as pool:
        for W, prof, res, fl, dt in pool.imap_unordered(_cube, work):
            tally[res] = tally.get(res, 0) + 1
            if res != "UNSAT" or dt > 60:
                print("  W=%d codims=%s: %s %.1fs" % (W, list(prof), res, dt), flush=True)
            if fl:
                show(n, fl)
    print("tally:", tally, flush=True)


def main(argv):
    global SOLVER, NATIVE_XOR
    opts = {"--point": None, "--timeout": None}
    args = []
    it = iter(argv)
    for a in it:
        if a == "--cms":
            SOLVER, NATIVE_XOR = ["cryptominisat5", "--verb", "0"], True
        elif a in opts:
            opts[a] = int(next(it))
        else:
            args.append(a)
    mode = args[0]
    nums = [int(a) for a in args[1:]]
    if mode == "cubes":  # cubes N R JOBS W1 W2 ...
        cubes(nums[0], nums[1], nums[3:], nums[2], opts["--timeout"])
        return
    if mode == "layer":
        n, k, rmin, rmax = nums
        tgt, dim = layer(n, k), n
    elif mode == "weights":  # weights N RMIN RMAX W1 W2 ... : indicator of |x| in {W1, W2, ...}
        n, rmin, rmax = nums[:3]
        tgt, dim = [1 if bin(x).count("1") in nums[3:] else 0 for x in range(1 << n)], n
        nums = nums[:1] + nums[3:] + [rmin, rmax]
    elif mode == "hyp":
        n, k, A, B, rmin, rmax = nums
        tgt, dim = hyp_restriction(n, k, A, B), n - 1
    elif mode in ("pts", "ptsw"):  # flat 0 = the point 1^W 0^(n-W), every W (odd support: one exists)
        if mode == "pts":
            n, k, r = nums
            tgt = layer(n, k)
        else:  # ptsw N R W1 W2 ...: target |x| in {W1, W2, ...}
            n, r, k = nums[0], nums[1], nums[2:]
            tgt = [1 if bin(x).count("1") in k else 0 for x in range(1 << n)]
        assert sum(tgt) % 2 == 1, "needs odd |support| (then some flat is a point)"
        for W in range(n + 1):
            res, fl, dt = solve(n, tgt, r, (1 << W) - 1, opts["--timeout"])
            print("  n=%d target weights %s, r = %d, point of weight %d: %s  %.1fs" % (n, k, r, W, res, dt),
                  flush=True)
            if fl:
                show(n, fl)
        return
    elif mode == "lift":
        (K,) = nums
        res, fl, dt = solve(2 * K - 1, layer(2 * K - 1, K - 1), 5 if K == 4 else K)
        print("delta_{%d,%d}:" % (2 * K - 1, K - 1), res, "%.1fs" % dt)
        if fl:
            show(2 * K - 1, fl)
            print("lifted to delta_{%d,%d}: verified, %d flats" % (2 * K, K, len(lift(K, fl))))
            show(2 * K, lift(K, fl))
        return
    pt = None if opts["--point"] is None else (1 << opts["--point"]) - 1
    print("target %s %s: |support| = %d, point = %s" % (mode, nums[:-2], sum(tgt), pt), flush=True)
    for r in range(rmin, rmax + 1):
        res, fl, dt = solve(dim, tgt, r, pt, opts["--timeout"])
        print("  r = %d: %s  %.1fs" % (r, res, dt), flush=True)
        if res == "SAT":
            show(dim, fl)
            break
        if res == "TIMEOUT":
            break


if __name__ == "__main__":
    main(sys.argv[1:])
