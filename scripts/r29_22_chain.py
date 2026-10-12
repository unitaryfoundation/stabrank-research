"""r29_22_chain.py -- lift all 4-term decompositions of w_k (x) w_l one qubit at a time
(S0373(4)): the decompositions of [a | b] are exactly the lifts of those of a when chi(a) =
chi([a|b]) = 4.  Bit j of the index belongs to factor FAC[j] (0 = first, 1 = second).
Input: pickle with 'decs' (list of (rays, Dc, D)) and 'fac'; the start is r29_22_base.py's
output with fac = [0,0,1,1,1].  Output: one pickle per level, spans with (|Sigma|, a_max,
e_min(V,t), exps) and e_min(t) = min over spans.
Usage: python scripts/r29_22_chain.py IN.pkl OUTPREFIX NPROC f1 f2 ...   (factor of each new bit)
"""
import sys, time, pickle
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, 'scripts')
from r29_22_lib import lift, wvec, rkey, ray_norm, depth, span_key

_B = None


def _init(b):
    global _B
    _B = b


def work(dec):
    rays, Dc, D = dec
    out = []
    for vs in lift(rays, Dc, D, _B):
        new = [np.concatenate([u, v]) for u, v in zip(rays, vs)]
        out.append((new, Dc, D))
    return out


def spaninfo(dec_and_t):
    dec, t = dec_and_t
    res = depth(dec[0], t)
    return span_key(res[4], res[5]), res[:4]


def check(dec, t):
    rays, Dc, D = dec
    tot = sum(c * s for c, s in zip(Dc, rays))
    assert np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), D * t)


if __name__ == '__main__':
    t0 = time.time()
    log = lambda s: print(s, "time %.0fs" % (time.time() - t0), flush=True)
    inp, prefix, nproc = sys.argv[1], sys.argv[2], int(sys.argv[3])
    newf = [int(z) for z in sys.argv[4:]]
    dat = pickle.load(open(inp, 'rb'))
    decs, fac = dat['decs'], list(dat.get('fac', [0, 0, 1, 1, 1]))
    for f in newf:
        t_old = wvec(fac)
        fac = fac + [f]
        t = wvec(fac)
        assert np.array_equal(t[:len(t_old)], t_old)
        b = t[len(t_old):]
        with Pool(nproc, initializer=_init, initargs=(b,)) as pool:
            res = pool.map(work, decs, chunksize=1)
        uniq = {}
        for lst in res:
            for d in lst:
                uniq.setdefault(frozenset(rkey(s) for s in d[0]), d)
        decs = list(uniq.values())
        for d in decs:
            check(d, t)
        k, l = fac.count(0), fac.count(1)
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
