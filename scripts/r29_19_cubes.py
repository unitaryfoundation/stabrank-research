#!/usr/bin/env python3
"""Round 29 route 19: rho_2 of quadric products by a complete cube split (laptop, kissat).

Exactly-r test: g = sum of r distinct flats.  Fix x0 = the least point of supp g; x0 lies in an odd
number of the flats, so WLOG flat 0 contains x0 (no ordering on flat 0).  Flats 1..r-1 carry a
prescribed non-increasing codimension profile, lex-ordered within equal codimensions (route 08's
encoder, scripts/r29_08_f2rank.py).  Cubes = (codim of flat 0) x (profiles); every decomposition
lies in some cube, so all-UNSAT proves rho_2 > r (minimal decompositions have distinct flats, and
an UNSAT at every r' <= r is needed: run RMIN = 1).
Usage: r29_19_cubes.py RMIN RMAX JOBS TIMEOUT B1:c1 [B2:c2 ...]
"""
import itertools
import os
import subprocess
import sys
import tempfile
import time
from multiprocessing import Pool

sys.path.insert(0, "scripts")
import r29_08_f2rank as F  # noqa: E402
import r29_19_f2prod as P  # noqa: E402


def encode(n, target, r, x0, c0, prof):
    C = F.CNF()
    flats, nzs = [], []
    for _ in range(r):
        flats.append(F.rref_flat(C, n))
        nzs.append(C.last_nz)
    for j, c in enumerate([c0] + list(prof)):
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
    C.add(inn[0][x0])
    for j in range(1, r - 1):
        if prof[j - 1] == prof[j]:
            (R1, b1), (R2, b2) = flats[j], flats[j + 1]
            F.lex_less(C, b1 + [v for row in R1 for v in row], b2 + [v for row in R2 for v in row])
    return C, inn


def run(job):
    n, tgt, r, x0, c0, prof, timeout = job
    C, inn = encode(n, tgt, r, x0, c0, prof)
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    C.dump(path)
    t0 = time.time()
    try:
        out = subprocess.run(F.SOLVER + [path], capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        os.remove(path)
        return c0, prof, "TIMEOUT", None, time.time() - t0
    os.remove(path)
    if "s UNSATISFIABLE" in out:
        return c0, prof, "UNSAT", None, time.time() - t0
    model = set()
    for line in out.splitlines():
        if line.startswith("v "):
            model.update(int(t) for t in line[2:].split() if int(t) > 0)
    fl = [[x for x in range(1 << n) if inn[j][x] in model] for j in range(r)]
    acc = [0] * (1 << n)
    for G in fl:
        assert F.is_flat(G)
        for x in G:
            acc[x] ^= 1
    assert acc == [int(t) for t in tgt], "decoded solution fails"
    return c0, prof, "SAT", fl, time.time() - t0


def main(argv):
    rmin, rmax, jobs, timeout = (int(a) for a in argv[:4])
    specs = argv[4:]
    n, tgt = P.target(specs)
    x0 = min(x for x in range(1 << n) if tgt[x])
    print("blocks %s: n = %d, |supp| = %d, x0 = %d" % (specs, n, sum(tgt), x0), flush=True)
    for r in range(rmin, rmax + 1):
        work = [(n, tgt, r, x0, c0, p, timeout) for c0 in range(n + 1)
                for p in itertools.combinations_with_replacement(range(n, -1, -1), r - 1)]
        t0, tally, sat = time.time(), {}, None
        with Pool(jobs) as pool:
            for c0, prof, res, fl, dt in pool.imap_unordered(run, work):
                tally[res] = tally.get(res, 0) + 1
                if res == "TIMEOUT":
                    print("    cube c0=%d prof=%s TIMEOUT" % (c0, list(prof)), flush=True)
                if res == "SAT":
                    sat = (c0, prof, fl)
                    pool.terminate()
                    break
        print("  r = %d: %d cubes, %s  %.1fs" % (r, len(work), tally, time.time() - t0), flush=True)
        if sat:
            print("  SAT in cube c0=%d prof=%s (verified):" % (sat[0], list(sat[1])), flush=True)
            F.show(n, sat[2])
            return


if __name__ == "__main__":
    main(sys.argv[1:])
