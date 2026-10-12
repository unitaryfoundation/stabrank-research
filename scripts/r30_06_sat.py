#!/usr/bin/env python3
"""Round 30 route 06: is rho_2(g) <= RMAX for a quadric product g (blocks as in r29_19_f2prod.py)?

Complete case split by symmetry.  Take a minimal decomposition g = sum of rho <= RMAX distinct
flats and let F0 be one of maximal dimension d0.  Some h in H (the target's affine symmetry group,
scripts/r30_06_orbits.py) maps F0 to an orbit representative; h preserves g.  So WLOG F0 is a
representative, and g + 1_{F0} is a sum of rho - 1 <= RMAX - 1 distinct flats, each of codim
>= n - d0.  The least point x1 of supp(g + F0) lies in an odd number of them: flat 1 contains x1
(always used), flats 2.. are optional (used prefix) and strictly lex ordered (route 08's encoder,
scripts/r29_08_f2rank.py).  All representatives UNSAT proves rho_2(g) > RMAX.  A representative is
skipped only if RMAX * 2^d0 < |supp g| (then the flats cannot cover the support).  SAT answers are
decoded and re-verified pointwise.
Usage: r30_06_sat.py REPS RMAX JOBS TIMEOUT B1:c1 [B2:c2 ...] [--only i,j,...]
"""
import os
import subprocess
import sys
import tempfile
import time
from multiprocessing import Pool

sys.path.insert(0, "scripts")
import r30_06_lib as F  # noqa: E402  (copies of r29_08_f2rank / r29_19_f2prod pieces)

P = F


def points(rows, a):
    S = [a]
    for r in rows:
        S = S + [s ^ r for s in S]
    return S


def lex_less_if(C, u, v, cond):
    eq = [C.var() for _ in range(len(u) + 1)]
    C.add(-cond, eq[0])
    for i in range(len(u)):
        C.add(-cond, -eq[i + 1], eq[i])
        C.add(-cond, -eq[i + 1], -u[i], v[i])
        C.add(-cond, -eq[i + 1], u[i], -v[i])
        C.add(-cond, eq[i + 1], -eq[i], u[i], v[i])
        C.add(-cond, eq[i + 1], -eq[i], -u[i], -v[i])
        C.add(-cond, -eq[i], -u[i], v[i])
    C.add(-cond, -eq[len(u)])


def encode(n, tgt, k, c0, x1):
    C = F.CNF()
    flats, nzs, used = [], [], []
    for j in range(k):
        flats.append(F.rref_flat(C, n))
        nzs.append(C.last_nz)
        used.append(C.var())
    C.add(used[0])
    vecs = [b + [v for row in R for v in row] for R, b in flats]
    for j in range(k):
        for v in vecs[j]:
            C.add(used[j], -v)
        for kk in range(c0):
            C.add(-used[j], nzs[j][kk])
        if j + 1 < k:
            C.add(-used[j + 1], used[j])
    N = 1 << n
    inn = [[None] * N for _ in range(k)]
    for j, (R, b) in enumerate(flats):
        for x in range(N):
            eqs = [-C.xor([R[kk][l] for l in range(n) if (x >> l) & 1] + [b[kk]]) for kk in range(n)]
            inn[j][x] = C.conj(eqs + [used[j]])
    for x in range(N):
        t = C.xor([inn[j][x] for j in range(k)])
        C.add(t if tgt[x] else -t)
    C.add(inn[0][x1])
    for j in range(1, k - 1):
        lex_less_if(C, vecs[j], vecs[j + 1], used[j + 1])
    return C, inn


def encode_cube(n, tgt, codims, x1):
    """cube of the --split mode: exactly len(codims) further flats, flat 0 of this list through x1
    with codim codims[0]; the rest with the prescribed non-increasing codims, lex-ordered within
    equal codims (route 19's cube split, scripts/r29_19_cubes.py)."""
    C = F.CNF()
    k = len(codims)
    flats, vecs = [], []
    for j in range(k):
        flats.append(F.rref_flat(C, n))
        for kk in range(n):
            C.add(C.last_nz[kk] if kk < codims[j] else -C.last_nz[kk])
        R, b = flats[-1]
        vecs.append(b + [v for row in R for v in row])
    N = 1 << n
    inn = [[None] * N for _ in range(k)]
    for j, (R, b) in enumerate(flats):
        for x in range(N):
            eqs = [-C.xor([R[kk][l] for l in range(n) if (x >> l) & 1] + [b[kk]]) for kk in range(n)]
            inn[j][x] = C.conj(eqs)
    ts = [C.xor([inn[j][x] for j in range(k)]) for x in range(N)]
    if tgt is not None:
        for x in range(N):
            C.add(ts[x] if tgt[x] else -ts[x])
        C.add(inn[0][x1])
    C.ts = ts
    for j in range(1, k - 1):
        if codims[j] == codims[j + 1]:
            on = C.var()
            C.add(on)
            lex_less_if(C, vecs[j], vecs[j + 1], on)
    return C, inn


_TEMPLATE = {}
_CACHE = {}
CACHED = True  # assemble cube CNFs from cached per-slot blocks (False: build per profile)
MERGED = True  # cubes = sorted codim multisets of all further flats, x1 in one of them
SLOT, KMAX = 10000, 8  # variable layout: flat slot j uses ids in [1 + j*SLOT, (j+1)*SLOT]


def _text(cl):
    return "".join(" ".join(map(str, c)) + " 0\n" for c in cl)


def _block(n, j, c):
    """clauses of flat slot j with codim c (same variable ids for every c)."""
    key = ("blk", n, j, c)
    if key not in _CACHE:
        C = F.CNF()
        C.nv = j * SLOT
        R, b = F.rref_flat(C, n)
        for kk in range(n):
            C.add(C.last_nz[kk] if kk < c else -C.last_nz[kk])
        inn = [C.conj([-C.xor([R[kk][l] for l in range(n) if (x >> l) & 1] + [b[kk]])
                       for kk in range(n)]) for x in range(1 << n)]
        assert C.nv <= (j + 1) * SLOT
        _CACHE[key] = (_text(C.cl), len(C.cl), inn, b + [v for row in R for v in row])
    return _CACHE[key]


def _points(n, k):
    key = ("pts", n, k)
    if key not in _CACHE:
        C = F.CNF()
        C.nv = KMAX * SLOT
        inns = [_block(n, j, 0)[2] for j in range(k)]
        ts = [C.xor([inns[j][x] for j in range(k)]) for x in range(1 << n)]
        assert C.nv <= KMAX * SLOT + 5000
        _CACHE[key] = (_text(C.cl), len(C.cl), ts)
    return _CACHE[key]


def _lex(n, j):
    key = ("lex", n, j)
    if key not in _CACHE:
        C = F.CNF()
        C.nv = KMAX * SLOT + 5000 + j * 500
        on = C.var()
        C.add(on)
        lex_less_if(C, _block(n, j, 0)[3], _block(n, j + 1, 0)[3], on)
        assert C.nv <= KMAX * SLOT + 5000 + (j + 1) * 500
        _CACHE[key] = (_text(C.cl), len(C.cl))
    return _CACHE[key]


def cube_file(n, tgt, codims, x1):
    """the cube CNF of encode_cube, assembled from cached blocks; returns (path, inn)."""
    k = len(codims)
    parts = [_block(n, j, codims[j]) for j in range(k)]
    pts = _points(n, k)
    lexs = [_lex(n, j) for j in range(1, k - 1) if codims[j] == codims[j + 1]]
    if MERGED:  # sorted profile for all flats: some flat contains x1, lex within equal codims
        lexs = [_lex(n, j) for j in range(0, k - 1) if codims[j] == codims[j + 1]]
    units = ["%d 0\n" % (pts[2][x] if tgt[x] else -pts[2][x]) for x in range(1 << n)]
    if MERGED:
        units.append(" ".join(str(p[2][x1]) for p in parts) + " 0\n")
    else:
        units.append("%d 0\n" % parts[0][2][x1])
    ncl = sum(p[1] for p in parts) + pts[1] + sum(lx[1] for lx in lexs) + len(units)
    fd, path = tempfile.mkstemp(suffix=".cnf")
    with os.fdopen(fd, "w") as fh:
        fh.write("p cnf %d %d\n" % (KMAX * SLOT + 5000 + KMAX * 500, ncl))
        for p in parts:
            fh.write(p[0])
        fh.write(pts[0])
        for lx in lexs:
            fh.write(lx[0])
        fh.write("".join(units))
    return path, [p[2] for p in parts]


def derivative_ok(dims):
    """4:0 x 4:0 only.  For a subspace H of F_2^8 the k-th derivative along H maps 1_F to
    1_{F+H} if H meets dir F trivially and to 0 otherwise, so D_H g is a sum of flats of the
    same dimensions <= 8 - dim H, which must cover supp(D_H g)/H.  With u in X, P a symplectic
    plane of X, v in Y, Q' a symplectic plane of Y (q nondegenerate): H = <(u,0)>: 40 points,
    dims <= 7; H = P x 0: 1 (x) g on F_2^6, 40 points and rho_2 >= 3, dims <= 6; H = P x <v>:
    16 points, dims <= 5; H = P x Q': the constant 1 on F_2^4, 16 points, dims <= 4."""
    def mass(top):
        return sum(1 << d for d in dims if d <= top)
    return (mass(7) >= 40 and mass(6) >= 40 and sum(1 for d in dims if d <= 6) >= 3
            and mass(5) >= 16 and mass(4) >= 16)


def cube_profiles(n, d0, rmax, supp, qsize):
    """codim lists (c1; c2 >= c3 >= ...) for the flats after F0, pruned by three necessary
    conditions on the dimensions d of all flats: sum 2^d >= |supp| (cover), sum min(qsize, 2^d)
    >= 3 qsize (each of the qsize slices y in Q meets >= 3 flats, rho_2 of a block being 3;
    used only for 4:0 x 4:0), and an even number of points (sum of sizes = |supp| mod 2)."""
    import itertools
    out = []
    if MERGED:  # one non-increasing codim multiset for all rmax - 1 >= k >= 1 further flats
        for k in range(1, rmax):
            for prof in itertools.combinations_with_replacement(range(n, n - d0 - 1, -1), k):
                dims = [d0] + [n - c for c in prof]
                if sum(1 << d for d in dims) < supp:
                    continue
                if qsize and sum(min(qsize, 1 << d) for d in dims) < 3 * qsize:
                    continue
                if qsize and not derivative_ok(dims):
                    continue
                if (sum(1 for d in dims if d == 0) - supp) % 2:
                    continue
                out.append(list(prof))
        return out
    for m in range(0, rmax - 1):
        for c1 in range(n - d0, n + 1):
            for rest in itertools.combinations_with_replacement(range(n, n - d0 - 1, -1), m):
                dims = [d0, n - c1] + [n - c for c in rest]
                if sum(1 << d for d in dims) < supp:
                    continue
                if qsize and sum(min(qsize, 1 << d) for d in dims) < 3 * qsize:
                    continue
                if qsize and not derivative_ok(dims):
                    continue
                if (sum(1 for d in dims if d == 0) - supp) % 2:
                    continue
                out.append([c1] + list(rest))
    return out


def run(job):
    if job[0] == "cube":
        _, idx, n, g, F0, codims = job[:6]
        tgt = list(g)
        for x in F0:
            tgt[x] ^= 1
        x1 = min(x for x in range(1 << n) if tgt[x])
        if CACHED:
            return cube_file(n, tgt, codims, x1)
        key = (n, tuple(codims))
        if _TEMPLATE.get("key") != key:  # target-free clause body, reused across representatives
            C, inn = encode_cube(n, None, codims, x1)
            body = "".join(" ".join(map(str, c)) + " 0\n" for c in C.cl)
            _TEMPLATE.clear()
            _TEMPLATE.update(key=key, body=body, nv=C.nv, ncl=len(C.cl), inn=inn, ts=C.ts)
        T = _TEMPLATE
        units = ["%d 0\n" % (T["ts"][x] if tgt[x] else -T["ts"][x]) for x in range(1 << n)]
        units.append("%d 0\n" % T["inn"][0][x1])
        fd, path = tempfile.mkstemp(suffix=".cnf")
        with os.fdopen(fd, "w") as fh:
            fh.write("p cnf %d %d\n" % (T["nv"], T["ncl"] + len(units)))
            fh.write(T["body"])
            fh.write("".join(units))
        return path, T["inn"]
    idx, n, g, F0, k, c0, timeout = job
    tgt = list(g)
    for x in F0:
        tgt[x] ^= 1
    x1 = min(x for x in range(1 << n) if tgt[x])
    C, inn = encode(n, tgt, k, c0, x1)
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    C.dump(path)
    return path, inn


def start(job):
    """write the CNF and start kissat (one process per running instance, no worker pool)."""
    path, inn = run(job)
    fo = tempfile.TemporaryFile(mode="w+")
    proc = subprocess.Popen(F.SOLVER + [path], stdout=fo, stderr=subprocess.DEVNULL)
    return {"job": job, "path": path, "inn": inn, "proc": proc, "out": fo, "t0": time.time()}


def finish(r, kill=False):
    """collect a finished (or kill a timed-out) instance."""
    job = r["job"]
    if job[0] == "cube":
        idx, n, g, F0, k = job[1], job[2], job[3], job[4], len(job[5])
    else:
        idx, n, g, F0, k = job[:5]
    dt = time.time() - r["t0"]
    if kill:
        r["proc"].kill()
    r["proc"].wait()
    os.remove(r["path"])
    if kill:
        return idx, "TIMEOUT", None, dt
    r["out"].seek(0)
    out = r["out"].read()
    if "s UNSATISFIABLE" in out:
        return idx, "UNSAT", None, dt
    assert "s SATISFIABLE" in out, out[:200]
    inn = r["inn"]
    model = set()
    for line in out.splitlines():
        if line.startswith("v "):
            model.update(int(t) for t in line[2:].split() if int(t) > 0)
    fl = [sorted(F0)] + [[x for x in range(1 << n) if inn[j][x] in model] for j in range(k)]
    fl = [G for G in fl if G]
    acc = [0] * (1 << n)
    for G in fl:
        assert F.is_flat(G) and len(G) <= len(F0)
        for x in G:
            acc[x] ^= 1
    assert acc == list(g), "decoded solution fails"
    return idx, "SAT", fl, dt


def main(argv):
    only = None
    if "--only" in argv:
        k = argv.index("--only")
        only = set(int(a) for a in argv[k + 1].split(","))
        argv = argv[:k] + argv[k + 2:]
    split = "--split" in argv
    argv = [a for a in argv if a != "--split"]
    part = None
    if "--part" in argv:
        k = argv.index("--part")
        part = tuple(int(v) for v in argv[k + 1].split("/"))
        argv = argv[:k] + argv[k + 2:]
    reps_file, rmax, jobs, timeout = argv[0], int(argv[1]), int(argv[2]), int(argv[3])
    n, g = P.target(argv[4:])
    qsize = 10 if argv[4:] == ["4:0", "4:0"] else 0  # slice-count pruning (4:0 x 4:0 only)
    supp = sum(g)
    reps = []
    for line in open(reps_file):
        head = line.split("|")[0].split()
        d, a, rows = int(head[0]), int(head[1]), [int(v) for v in head[2:]]
        reps.append((d, points(rows, a)))
    print("target %s: n = %d, |supp| = %d; %d representatives; rho_2 <= %d?" %
          (argv[4:], n, supp, len(reps), rmax), flush=True)
    work, skipped = [], 0
    for i, (d, F0) in enumerate(reps):
        if only is not None and i not in only:
            continue
        if rmax * (1 << d) < supp:
            skipped += 1
            continue
        if split:
            for cod in cube_profiles(n, d, rmax, supp, qsize):
                work.append(("cube", i, n, tuple(g), F0, cod, timeout))
        else:
            work.append((i, n, tuple(g), F0, rmax - 1, n - d, timeout))
    if split:  # group cubes by profile so the clause template is built once per profile
        work.sort(key=lambda j: (len(j[5]), j[5], j[1]))
    if part is not None:  # --part I/N: the I-th of N contiguous chunks (for 4-hour jobs)
        i, m = part
        L = len(work)
        work = work[L * i // m:L * (i + 1) // m]
        print("  part %d/%d: cubes %d..%d of %d" % (i, m, L * i // m, L * (i + 1) // m - 1, L),
              flush=True)
    print("  %d instances, %d representatives skipped by the size bound" % (len(work), skipped),
          flush=True)
    t0, tally, running, todo, found = time.time(), {}, [], list(work), False
    while (todo or running) and not found:
        while todo and len(running) < jobs:
            running.append(start(todo.pop(0)))
        time.sleep(0.05)
        for r in list(running):
            late = time.time() - r["t0"] > timeout
            if r["proc"].poll() is None and not late:
                continue
            running.remove(r)
            idx, res, fl, dt = finish(r, kill=r["proc"].poll() is None)
            tally[res] = tally.get(res, 0) + 1
            cod = r["job"][5] if r["job"][0] == "cube" else ""
            if res != "UNSAT" or dt > 60 or not split:
                print("  rep %d (dim %d) %s: %s  %.1fs   [elapsed %.0fs, tally %s]" %
                      (idx, reps[idx][0], cod, res, dt, time.time() - t0, tally), flush=True)
            elif sum(tally.values()) % 200 == 0:
                print("  ... %d done [elapsed %.0fs, tally %s]" %
                      (sum(tally.values()), time.time() - t0, tally), flush=True)
            if res == "SAT":
                print("  SAT, verified decomposition with %d flats:" % len(fl), flush=True)
                F.show(n, fl)
                found = True
                break
    for r in running:
        finish(r, kill=True)
    print("done: %s  %.0fs" % (tally, time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
