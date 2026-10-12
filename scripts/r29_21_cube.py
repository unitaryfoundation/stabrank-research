#!/usr/bin/env python3
"""Round 29 route 21 (referee of route 08): cube-and-conquer proof that g = 1_{|y| in WS} on F_2^n
is not a sum of R flats over F_2.  Public data only.  Imports no project code.

Split (each step valid; see the referee file):
 1. |supp g| odd => some flat of the sum is a point (flats of dim >= 1 have even size).
 2. g is S_n-invariant and S_n is transitive on each weight class => WLOG that point is p_W = 1^W0^(n-W).
 3. h = g + p_W is a sum of R-1 flats; x0 = min supp h is covered an odd number of times, so WLOG the
    next flat is x0 + D for a linear subspace D (all subspaces; with --orbits one per orbit of the
    permutations fixing p_W and x0, which fix h).
 4. h + 1_{x0+D} must be a sum of <= R-2 flats: decided by the SAT encoding of r29_21_sat.py
    (closure clauses: a set closed under x+y+z is empty or a flat; parity clauses), solver kissat.
    --sb adds: slot 0 contains min supp of the residual, slots 1.. are lex non-increasing.
Residual 0 is reported as a (smaller) decomposition.  SAT models are decoded and re-verified.
Usage: r29_21_cube.py n R WS JOBS [W ...] [--sb] [--orbits] [--sample K SEED]
"""
import itertools, os, subprocess, sys, tempfile, time
from multiprocessing import Pool

KISSAT = os.path.expanduser("~/kissat-src/build/kissat")


def all_subspaces(n):
    """all linear subspaces of F_2^n as frozensets, by closure growth (independent of RREF)."""
    N = 1 << n
    seen, layer = {frozenset([0])}, [frozenset([0])]
    while layer:
        nxt = []
        for S in layer:
            for v in range(1, N):
                if v not in S:
                    T = frozenset(S | {s ^ v for s in S})
                    if T not in seen:
                        seen.add(T)
                        nxt.append(T)
        layer = nxt
    return sorted(seen, key=lambda S: (len(S), sorted(S)))


def closure_cnf(n, R, sb=False):
    """closure clauses; with sb also slot j >=_lex slot j+1 for 1 <= j < R-1 (point order x = 0..N-1;
    e[i] = 'equal on positions < i' is forced true on equal prefixes, and e[i] -> not(a_i=0, b_i=1))."""
    N = 1 << n
    var = lambda j, x: 1 + j * N + x
    out = []
    for j in range(R):
        for x, y, z in itertools.combinations(range(N), 3):
            out.append("-%d -%d -%d %d 0\n" % (var(j, x), var(j, y), var(j, z), var(j, x ^ y ^ z)))
    nv = R * N
    if sb:
        for j in range(1, R - 1):
            e = [nv + 1 + i for i in range(N + 1)]
            nv += N + 1
            out.append("%d 0\n" % e[0])
            for i in range(N):
                a, b = var(j, i), var(j + 1, i)
                out.append("-%d %d -%d 0\n" % (e[i], a, b))
                out.append("%d -%d %d %d 0\n" % (e[i + 1], e[i], a, b))
                out.append("%d -%d -%d -%d 0\n" % (e[i + 1], e[i], a, b))
    return "".join(out), len(out), nv


def flat_ok(S):
    S = set(S)
    if not S:
        return True
    a = min(S)
    T = {s ^ a for s in S}
    return all((u ^ v) in T for u in T for v in T)


def solve(job):
    n, R, h, tag = job
    N = 1 << n
    if not any(h):
        return tag, "ZERO", 0.0
    var = lambda j, x: 1 + j * N + x
    par = []
    for x in range(N):
        for bits in itertools.product((0, 1), repeat=R):
            if sum(bits) % 2 != h[x]:
                par.append(" ".join(str(-var(j, x) if b else var(j, x)) for j, b in enumerate(bits)) + " 0\n")
    if SB:  # slot 0 contains x1 = min supp h (x1 is covered an odd number of times; slots symmetric)
        par.append("%d 0\n" % var(0, min(x for x in range(N) if h[x])))
    fd, path = tempfile.mkstemp(suffix=".cnf")
    with os.fdopen(fd, "w") as fh:
        fh.write("p cnf %d %d\n" % (NV, NCL + len(par)))
        fh.write(CL)
        fh.write("".join(par))
    t0 = time.time()
    out = subprocess.run([KISSAT, "-q"] + KOPTS + [path], capture_output=True, text=True).stdout
    os.remove(path)
    dt = time.time() - t0
    if "s UNSATISFIABLE" in out:
        return tag, "UNSAT", dt
    assert "s SATISFIABLE" in out, out[-300:]
    lits = {int(t) for line in out.splitlines() if line.startswith("v") for t in line.split()[1:]}
    slots = [[x for x in range(N) if var(j, x) in lits] for j in range(R)]
    ok = all(flat_ok(S) for S in slots) and all(
        sum(x in S for S in slots) % 2 == h[x] for x in range(N))
    return tag, "SAT verified=%s %s" % (ok, slots), dt


SB = "--sb" in sys.argv
KOPTS = ["--unsat"] if "--unsat" in sys.argv else []   # kissat configuration preset only


def main():
    global CL, NCL, NV
    n, R, JOBS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[4])
    ws = [int(w) for w in sys.argv[3].split(",")]
    rest = [a for a in sys.argv[5:] if a not in ("--sb", "--orbits", "--unsat")]
    sample = None
    if "--sample" in rest:  # cross-check mode: a random sample of K cubes (not a proof)
        i = rest.index("--sample")
        sample, seed = int(rest[i + 1]), int(rest[i + 2])
        rest = rest[:i] + rest[i + 3:]
    Ws = [int(w) for w in rest] or list(range(n + 1))
    N = 1 << n
    g = [int(bin(x).count("1") in ws) for x in range(N)]
    assert sum(g) % 2 == 1
    t0 = time.time()
    subs = all_subspaces(n)
    print("n=%d R=%d weights %s: %d subspaces (Gaussian binomial sum), W cases %s" % (
        n, R, ws, len(subs), Ws), flush=True)
    CL, NCL, NV = closure_cnf(n, R - 2, SB)
    jobs = []
    for W in Ws:
        p = (1 << W) - 1
        h = [g[x] ^ (x == p) for x in range(N)]
        x0 = min(x for x in range(N) if h[x])
        reps = range(len(subs))
        if "--orbits" in sys.argv:
            # H = coordinate permutations fixing p_W and x0; h is H-invariant, so a decomposition
            # through x0 + D exists iff one through x0 + sigma(D) does: keep one D per H-orbit.
            perm = lambda s, y: sum(1 << s[j] for j in range(n) if (y >> j) & 1)
            H = [s for s in itertools.permutations(range(n)) if perm(s, p) == p and perm(s, x0) == x0]
            canon = lambda D: min(tuple(sorted(perm(s, d) for d in D)) for s in H)
            seen, reps = set(), []
            for i, D in enumerate(subs):
                c = canon(D)
                if c not in seen:
                    seen.add(c)
                    reps.append(i)
            print("  W=%d: |H| = %d, %d orbit representatives" % (W, len(H), len(reps)), flush=True)
        for i in reps:
            D = subs[i]
            F = {x0 ^ d for d in D}
            jobs.append((n, R - 2, [h[x] ^ (x in F) for x in range(N)], (W, x0, i, len(D))))
    if sample:
        import random
        random.Random(seed).shuffle(jobs)
        jobs = jobs[:sample]
    print("cubes: %d (setup %.0fs)" % (len(jobs), time.time() - t0), flush=True)
    tally, worst, done = {}, 0.0, 0
    with Pool(JOBS) as pool:
        for tag, res, dt in pool.imap_unordered(solve, jobs, chunksize=1):
            done += 1
            key = res.split()[0]
            tally[key] = tally.get(key, 0) + 1
            worst = max(worst, dt)
            if key != "UNSAT":
                print("  HIT", tag, res, flush=True)
            elif sample:
                print("  cube (W, x0, subspace index, |D|) = %s: UNSAT %.1fs" % (tag, dt), flush=True)
            if done % 100 == 0:
                print("  %d/%d  %s  max cube %.1fs  elapsed %.0fs" % (
                    done, len(jobs), tally, worst, time.time() - t0), flush=True)
    print("DONE: %s over %d cubes, max cube %.1fs, %.0fs" % (tally, len(jobs), worst,
                                                          time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
