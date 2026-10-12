#!/usr/bin/env python3
"""Round 30 route 06: lower bounds for rho_2(g), g a quadric product, by restriction to flats.

rho_2(g|_A) <= rho_2(g) for every flat A (route 19, Lemma 2.4: a flat meets A in a flat or not
at all).  For every orbit representative A of dimension DIM (scripts/r30_06_orbits.py; up to the
symmetry group of g the restrictions to the flats of one orbit are affinely equivalent, so the
representatives suffice) the restricted target on F_2^DIM (coordinates t -> a + sum t_k b_k) is
tested for 'rho_2 <= r' for r = RMIN..RMAX by the complete encoding of scripts/r30_06_sat.py
(encode: between 1 and r distinct flats, flat 0 through the least support point, the rest a
used prefix, strictly lex-ordered).  Prints, per representative, the first r that is SAT (the
exact rho_2 of the restriction, decoded and re-verified) or 'UNSAT up to RMAX' / TIMEOUT.
Usage: r30_06_restrict.py REPS DIM RMIN RMAX JOBS TIMEOUT B1:c1 [B2:c2 ...]
"""
import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, "scripts")
import r30_06_lib as F  # noqa: E402
import r30_06_sat as S  # noqa: E402


def restricted(g, a, rows):
    d = len(rows)
    pts = []
    for t in range(1 << d):
        x = a
        for k in range(d):
            if t >> k & 1:
                x ^= rows[k]
        pts.append(x)
    return d, [g[x] for x in pts]


def start(rep, d, tgt, r):
    x0 = min(x for x in range(1 << d) if tgt[x])
    C, inn = S.encode(d, tgt, r, 0, x0)
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    C.dump(path)
    fo = tempfile.TemporaryFile(mode="w+")
    proc = subprocess.Popen(F.SOLVER + [path], stdout=fo, stderr=subprocess.DEVNULL)
    return dict(rep=rep, d=d, tgt=tgt, r=r, path=path, inn=inn, proc=proc, out=fo, t0=time.time())


def collect(job, kill):
    if kill:
        job["proc"].kill()
    job["proc"].wait()
    os.remove(job["path"])
    if kill:
        return "TIMEOUT", None
    job["out"].seek(0)
    out = job["out"].read()
    if "s UNSATISFIABLE" in out:
        return "UNSAT", None
    model = set()
    for line in out.splitlines():
        if line.startswith("v "):
            model.update(int(t) for t in line[2:].split() if int(t) > 0)
    d = job["d"]
    fl = [[x for x in range(1 << d) if job["inn"][j][x] in model] for j in range(job["r"])]
    fl = [G for G in fl if G]
    acc = [0] * (1 << d)
    for G in fl:
        assert F.is_flat(G)
        for x in G:
            acc[x] ^= 1
    assert acc == job["tgt"], "decoded solution fails"
    return "SAT", fl


def main(argv):
    reps_file, dim, rmin, rmax, jobs, timeout = argv[0], *(int(a) for a in argv[1:6])
    n, g = F.target(argv[6:])
    todo = []
    for i, line in enumerate(open(reps_file)):
        head = line.split("|")[0].split()
        d, a, rows = int(head[0]), int(head[1]), [int(v) for v in head[2:]]
        if d != dim:
            continue
        dd, tgt = restricted(g, a, rows)
        if any(tgt):
            todo.append((i, dd, tgt, rmin))
    print("target %s, restrictions to the %d representatives of dimension %d with nonzero "
          "restriction; rho_2 tested for r = %d..%d" % (argv[6:], len(todo), dim, rmin, rmax),
          flush=True)
    t0, running, best = time.time(), [], {}
    while todo or running:
        while todo and len(running) < jobs:
            running.append(start(*todo.pop(0)))
        time.sleep(0.05)
        for job in list(running):
            late = time.time() - job["t0"] > timeout
            if job["proc"].poll() is None and not late:
                continue
            running.remove(job)
            res, fl = collect(job, job["proc"].poll() is None)
            rep, r = job["rep"], job["r"]
            print("  rep %d (|supp| %d): r = %d %s  %.1fs  [elapsed %.0fs]" %
                  (rep, sum(job["tgt"]), r, res, time.time() - job["t0"], time.time() - t0),
                  flush=True)
            if res == "UNSAT" and r < rmax:
                todo.insert(0, (rep, job["d"], job["tgt"], r + 1))
            elif res == "UNSAT":
                best[rep] = "> %d" % rmax
            elif res == "SAT":
                best[rep] = ("= %d" if r > rmin or rmin == 1 else "<= %d") % r
                F.show(job["d"], fl)
            else:
                best[rep] = "> %d (TIMEOUT at %d)" % (r - 1, r)
    print("summary rho_2(g|_A):", ", ".join("rep %d %s" % kv for kv in sorted(best.items())),
          flush=True)
    print("done  %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
