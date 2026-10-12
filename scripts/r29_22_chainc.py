"""r29_22_chainc.py -- the lift chain of r29_22_chain.py with the lift step done by the C
program r29_22_liftc (NPROC processes per level); every C match is re-verified exactly here
(sum_j Dc_j v_j == D b over Z[i]) before it is kept.  Same input/output pickles.
Usage: python scripts/r29_22_chainc.py IN.pkl OUTPREFIX NPROC f1 f2 ...
"""
import sys, time, pickle, subprocess, os
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, 'scripts')
from r29_22_lib import wvec, rkey, to_code, gi
from r29_22_chain import spaninfo, check


def write_input(fn, decs, b):
    n = len(b).bit_length() - 1
    with open(fn, 'w') as f:
        f.write("%d %d\n" % (n, len(decs)))
        f.write(" ".join(str(int(round(z.real))) for z in b) + "\n")
        for rays, Dc, D in decs:
            co = [c for z in list(Dc) + [D] for c in gi(complex(z))]
            f.write(" ".join(str(c) for c in co) + "\n")
            for r in rays:
                f.write(" ".join(str(int(c)) for c in to_code(r)) + "\n")


_PCT = {}


def orbit_vec(u, a, z, m):
    N = len(u)
    y = np.arange(N)
    if m < 0:
        return np.zeros(N, complex)
    if N not in _PCT:
        _PCT[N] = np.array([bin(i).count('1') & 1 for i in range(N)])
    par = _PCT[N][z & y]
    return (1j ** m) * (1 - 2 * par) * u[y ^ a]


def run_level(decs, b, tag, nproc, exe=os.environ.get('R22_EXE', 'scripts/r29_22_liftc')):
    fin = "logs/%s_in.txt" % tag
    write_input(fin, decs, b)
    procs = []
    for k in range(nproc):
        fo = open("logs/%s_%d.out" % (tag, k), 'w')
        fe = open("logs/%s_%d.err" % (tag, k), 'w')
        procs.append(subprocess.Popen([exe, fin, str(k), str(nproc)], stdout=fo, stderr=fe))
    for p in procs:
        assert p.wait() == 0, "liftc failed"
    out, nmatch, nbad = {}, 0, 0
    for k in range(nproc):
        for line in open("logs/%s_%d.out" % (tag, k)):
            p = [int(x) for x in line.split()]
            di = p[0]
            rays, Dc, D = decs[di]
            vs = [orbit_vec(rays[j], p[1 + 3 * j], p[2 + 3 * j], p[3 + 3 * j]) for j in range(4)]
            nmatch += 1
            tot = sum(c * v for c, v in zip(Dc, vs))
            if not np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), D * b):
                nbad += 1
                continue
            new = [np.concatenate([u, v]) for u, v in zip(rays, vs)]
            out.setdefault(di, {}).setdefault(frozenset(rkey(s) for s in new), (new, Dc, D))
    return out, nmatch, nbad


def lift_level(decs, fac_old, b, tag, nproc, log):
    """lift orbit representatives only, then expand by the bit symmetry (new bit fixed)."""
    reps, members = orbits(decs, fac_old)
    log("   %d decompositions in %d orbits under the bit symmetry" % (len(decs), len(reps)))
    by, nmatch, nbad = run_level([decs[i] for i in reps], b, tag, nproc)
    n0 = len(fac_old)
    out = {}
    for i, (r, p) in enumerate(members):
        q = p + [n0]
        for d in by.get(r, {}).values():
            e = apply_dec(d, q) if q != list(range(n0 + 1)) else d
            out.setdefault(dkey(e), e)
    return list(out.values()), nmatch, nbad


def idxmap(p):
    """index map of the bit permutation p (bit j -> bit p[j])."""
    n = len(p)
    xs = np.arange(2 ** n)
    out = np.zeros_like(xs)
    for j in range(n):
        out |= ((xs >> j) & 1) << p[j]
    return out


def apply_dec(dec, p):
    from r29_22_lib import ray_norm
    rays, Dc, D = dec
    im = idxmap(p)
    nr, nc = [], []
    for r, c in zip(rays, Dc):
        v = np.zeros_like(r)
        v[im] = r
        v, lam = ray_norm(v)
        nr.append(np.rint(v.real) + 1j * np.rint(v.imag))
        nc.append(complex(c) * lam)
    return (nr, nc, D)


def dkey(dec):
    return frozenset(rkey(s) for s in dec[0])


def orbits(decs, fac):
    """orbits under transpositions of bits inside each factor; returns (reps, members) with
    members[i] = (rep position, bit permutation p with decs[i] = p . decs[rep])."""
    n = len(fac)
    gens = []
    for f in set(fac):
        bits = [j for j in range(n) if fac[j] == f]
        for a, b in zip(bits, bits[1:]):
            s = list(range(n)); s[a], s[b] = b, a
            gens.append(s)
    index = {dkey(d): i for i, d in enumerate(decs)}
    keep = [s for s in gens if all(dkey(apply_dec(d, s)) in index for d in decs)]
    print("   bit transpositions preserving the list: %d of %d" % (len(keep), len(gens)), flush=True)
    gens = keep
    members = [None] * len(decs)
    reps = []
    for i in range(len(decs)):
        if members[i] is not None:
            continue
        r = len(reps)
        reps.append(i)
        members[i] = (r, list(range(n)))
        queue = [i]
        while queue:
            j = queue.pop()
            pj = members[j][1]
            for s in gens:
                k = index.get(dkey(apply_dec(decs[j], s)))
                assert k is not None, "list not closed under the bit symmetry"
                if members[k] is None:
                    members[k] = (r, [s[pj[x]] for x in range(n)])
                    queue.append(k)
    return reps, members


if __name__ == '__main__':
    t0 = time.time()
    log = lambda s: print(s, "time %.0fs" % (time.time() - t0), flush=True)
    inp, prefix, nproc = sys.argv[1], sys.argv[2], int(sys.argv[3])
    newf = [int(z) for z in sys.argv[4:]]
    dat = pickle.load(open(inp, 'rb'))
    decs, fac = dat['decs'], list(dat.get('fac', [0, 0, 1, 1, 1]))
    for step, f in enumerate(newf):
        t_old = wvec(fac)
        fac = fac + [f]
        t = wvec(fac)
        assert np.array_equal(t[:len(t_old)], t_old)
        b = t[len(t_old):]
        k, l = fac.count(0), fac.count(1)
        decs, nmatch, nbad = lift_level(decs, fac[:-1], b, "%s_lift_%d_%d" % (os.path.basename(prefix), k, l), nproc, log)
        for d in decs:
            check(d, t)
        log("level (%d,%d): %d hash matches, %d rejected exactly, %d decompositions" % (k, l, nmatch, nbad, len(decs)))
        if os.environ.get('R22_SPANS') == 'last' and step < len(newf) - 1:
            with open("%s_%d_%d.pkl" % (prefix, k, l), 'wb') as fo:
                pickle.dump(dict(decs=decs, fac=fac, spans=None), fo)
            log("level (%d,%d) %d qubits: decompositions %d (spans not computed)" % (k, l, len(fac), len(decs)))
            continue
        with Pool(nproc) as pool:
            info = pool.map(spaninfo, [(d, t) for d in decs], chunksize=4)
        spans = {}
        for key, val in info:
            spans.setdefault(key, val)
        from collections import Counter
        cnt = Counter(v[:3] for v in spans.values())
        log("level (%d,%d) %d qubits: decompositions %d spans %d; (|Sigma|,a_max,e): %s; e_min(t) = %s"
            % (k, l, len(fac), len(decs), len(spans), sorted(cnt.items()),
               min(v[2] for v in spans.values()) if spans else None))
        with open("%s_%d_%d.pkl" % (prefix, k, l), 'wb') as fo:
            pickle.dump(dict(decs=decs, fac=fac, spans=spans), fo)
    log("done")
