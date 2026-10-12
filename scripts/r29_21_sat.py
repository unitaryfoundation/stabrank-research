#!/usr/bin/env python3
"""Round 29 route 21 (referee of route 08): independent SAT test of "f is an F_2-sum of R flats".
Public data only (layer indicators on F_2^n).  Written from scratch; imports no project code.

Encoding (variables f[j][x], j < R flat slots, x in F_2^n; var id 1 + j*2^n + x):
 (C) closure: for each slot j and each 3-set {x,y,z} of distinct points:  -f_x v -f_y v -f_z v f_{x^y^z}.
     A set S closed under x+y+z is empty or an affine flat (fix a in S; S+a is closed under +).
     Conversely every flat (points, whole space included) and the empty set satisfy (C).
     So the models are exactly R-tuples of (flat or empty): "sum of <= R flats".
 (P) parity: for each x, XOR_j f[j][x] = f(x), as the 2^(R-1) clauses forbidding wrong parity.
Optional symmetry breaking (each one valid, see the referee file):
 --point      slot 0 is a single point (valid when |supp f| is odd: some flat has odd size).
 --pointW W   slot 0 is the point 1^W 0^(n-W) (valid for S_n-invariant f, after --point; one case).
 --pivot      with --pointW: slot 1 contains x0 = min supp(f + p_W) (x0 is covered an odd number
              of times by slots 1..R-1, so some slot contains it; slots are interchangeable).
Usage: r29_21_sat.py n R w1,w2,.. [--point] [--pointW W] [--pivot] [--solver PATH] [--keep FILE]
Prints SAT/UNSAT; on SAT decodes the model and re-verifies it with an independent flat test.
"""
import itertools, subprocess, sys, time


def flat_test(S, n):
    """independent check: S nonempty and S + a is a linear subspace (closed under xor)."""
    S = set(S)
    if not S:
        return True
    a = min(S)
    T = {s ^ a for s in S}
    return all((u ^ v) in T for u in T for v in T)


def main():
    n, R = int(sys.argv[1]), int(sys.argv[2])
    ws = [int(w) for w in sys.argv[3].split(",")]
    args = sys.argv[4:]
    N = 1 << n
    f = [1 if bin(x).count("1") in ws else 0 for x in range(N)]
    var = lambda j, x: 1 + j * N + x
    cl = []
    for j in range(R):
        for x, y, z in itertools.combinations(range(N), 3):
            cl.append([-var(j, x), -var(j, y), -var(j, z), var(j, x ^ y ^ z)])
    for x in range(N):
        for bits in itertools.product((0, 1), repeat=R):
            if sum(bits) % 2 != f[x]:      # forbid this assignment of (f[j][x])_j
                cl.append([(-var(j, x) if b else var(j, x)) for j, b in enumerate(bits)])
    tag = []
    if "--point" in args:
        assert sum(f) % 2 == 1
        cl.append([var(0, x) for x in range(N)])
        cl += [[-var(0, x), -var(0, y)] for x, y in itertools.combinations(range(N), 2)]
        tag.append("point")
    if "--pointW" in args:
        W = int(args[args.index("--pointW") + 1])
        p = (1 << W) - 1
        cl += [[var(0, x) if x == p else -var(0, x)] for x in range(N)]
        tag.append("pointW=%d" % W)
        if "--pivot" in args:
            h = [f[x] ^ (x == p) for x in range(N)]
            x0 = min(x for x in range(N) if h[x])
            cl.append([var(1, x0)])
            tag.append("pivot x0=%d" % x0)
    solver = args[args.index("--solver") + 1] if "--solver" in args else "kissat"
    cnf = args[args.index("--keep") + 1] if "--keep" in args else "/tmp/r29_21_%d_%d_%s_%d.cnf" % (
        n, R, sys.argv[3].replace(",", "-"), time.time_ns() % 10**6)
    with open(cnf, "w") as fh:
        fh.write("p cnf %d %d\n" % (R * N, len(cl)))
        fh.write("".join(" ".join(map(str, c)) + " 0\n" for c in cl))
    print("n=%d R=%d weights=%s %s: %d vars, %d clauses, cnf %s" % (
        n, R, ws, tag, R * N, len(cl), cnf), flush=True)
    t0 = time.time()
    out = subprocess.run([solver, "-q", cnf], capture_output=True, text=True).stdout
    dt = time.time() - t0
    if "s UNSATISFIABLE" in out:
        print("RESULT UNSAT  (%.1fs)" % dt, flush=True)
        return
    assert "s SATISFIABLE" in out, out[-500:]
    lits = {int(t) for line in out.splitlines() if line.startswith("v") for t in line.split()[1:]}
    slots = [[x for x in range(N) if var(j, x) in lits] for j in range(R)]
    ok = all(flat_test(S, n) for S in slots)
    tot = [sum(x in S for S in slots) % 2 for x in range(N)]
    print("RESULT SAT  (%.1fs)  sizes %s  all flats %s  sum == target %s" % (
        dt, sorted(len(S) for S in slots), ok, tot == f), flush=True)
    if "--lift" in args:  # n = 2k-1, target weight k-1: lift G -> (G x {1}) u ((G+1) x {0})
        ones = N - 1
        big = [[y | N for y in S] + [y ^ ones for y in S] for S in slots if S]
        kk = (n + 1) // 2
        lay = [int(bin(x).count("1") == kk) for x in range(2 * N)]
        acc = [sum(x in set(F) for F in big) % 2 for x in range(2 * N)]
        print("LIFT to delta_{%d,%d}: %d sets, dims %s, all flats %s, sum == layer %s" % (
            n + 1, kk, len(big), sorted(len(F).bit_length() - 1 for F in big),
            all(flat_test(F, n + 1) for F in big), acc == lay), flush=True)


if __name__ == "__main__":
    main()
