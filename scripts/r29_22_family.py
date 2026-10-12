"""r29_22_family.py -- secondary task: the 5-qubit 0/1 targets t_b = [a | b], a = u' (x) u'
(bits 0..3), b in {0,1}^16 (bit 4 = 1), up to the AGL-stabiliser G of supp(a) (|G| = 72).
By S0373 and the case split of r29_22_base.py (valid for every b, since chi(a) = 3):
chi(t_b) = 3 iff an optimal decomposition of a lifts to b; otherwise every 4-term
decomposition is of type A1, A2 or A3 (A3 = lifts of the decompositions of a inside the
complete list of 4-dim spans U, from the base pickle, done in C for all b at once).
For every b with chi(t_b) = 4: all rank-attaining spans, their (|Sigma|, a_max, e).
Usage: python scripts/r29_22_family.py BASE.pkl OUTPREFIX NPROC
"""
import sys, time, pickle, itertools, subprocess
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, canon
from r29_22_lib import rkey, ray_norm, depth, span_key, to_code, gi
from r29_22_base import (optimal_decs, full_orbit, make_dec, gq_div, gq, qdiv, A4, Z16,
                         decs_of_span)
from r28_03_n4 import full_agl

S4 = None
RAYK = None


def b_classes():
    pts = set(int(x) for x in np.nonzero(np.abs(A4) > 0.5)[0])
    G = [g for g in full_agl() if {g[x] for x in pts} == pts]
    seen = np.zeros(1 << 16, bool)
    reps = []
    for m in range(1 << 16):
        if seen[m]:
            continue
        reps.append(m)
        for g in G:
            mm = 0
            for x in range(16):
                if (m >> x) & 1:
                    mm |= 1 << g[x]
            seen[mm] = True
    return reps


def bvec(m):
    return np.array([(m >> x) & 1 for x in range(16)], complex)


def sums3():
    """for both optimal decompositions: all 65^3 vectors sum_j Dc_j v_j (rows) and the index triples."""
    out = []
    for rays, Dc, D in optimal_decs(None):
        Os = [np.array(full_orbit(u)) for u in rays]
        A = (Dc[0] * Os[0])[:, None, None, :] + (Dc[1] * Os[1])[None, :, None, :] + (Dc[2] * Os[2])[None, None, :, :]
        out.append((rays, Dc, D, Os, A.reshape(-1, 16)))
    return out


def ray_multiple_rows(R):
    """indices i with R[i] = lam * ray, lam != 0; returns list of (i, lam, ray)."""
    nz = np.abs(R) > 0.5
    has = nz.any(axis=1)
    f = np.argmax(nz, axis=1)
    piv = R[np.arange(len(R)), f]
    piv[~has] = 1
    Q = R / piv[:, None]
    ok = has & np.all((np.abs(Q) < 1e-9) | (np.abs(np.abs(Q) - 1) < 1e-9), axis=1)
    Qr = np.rint(Q.real) + 1j * np.rint(Q.imag)
    ok &= np.all(np.abs(Q - Qr) < 1e-9, axis=1)
    out = []
    for i in np.nonzero(ok)[0]:
        if rkey(Qr[i]) in RAYK:
            out.append((int(i), complex(piv[i]), Qr[i]))
    return out


_W = np.random.default_rng(5).integers(1, 2 ** 61, size=32, dtype=np.int64)


def hkeys(R):
    """int64 hashes of the exact projective classes of the rows of R (zero rows -> 0)."""
    C = canon(R)
    with np.errstate(over='ignore'):
        return (C * _W[None, :]).sum(axis=1)


def a2_tables(S3):
    """per (decomposition, repeated index m): data for the A2 test."""
    tabs = []
    for rays, Dc, D, Os, _ in S3:
        for m in range(3):
            k1, k2 = [k for k in range(3) if k != m]
            Om = Os[m]
            dk = []
            for i2 in range(len(Om)):
                d = Om[np.arange(len(Om)) != i2] - Om[i2]
                dk.append(hkeys(d) ^ np.int64(i2 * 1000003))
            part = (Dc[k1] * Os[k1])[:, None, None, :] + (Dc[k2] * Os[k2])[None, :, None, :] + (Dc[m] * Om)[None, None, :, :]
            tabs.append((rays, Dc, D, Os, m, k1, k2, np.sort(np.concatenate(dk)), part.reshape(-1, 16)))
    return tabs


def a3_all_b(a3decs, bmasks, tag, nproc):
    """lifts of every A3 decomposition of a to every target b (C, multi mode); returns
    dict bi -> list of decompositions of t_b (exactly verified)."""
    from r29_22_chainc import orbit_vec
    fin = "logs/%s_in.txt" % tag
    with open(fin, 'w') as f:
        f.write("4 %d %d\n" % (len(a3decs), len(bmasks)))
        for m in bmasks:
            f.write(" ".join(str((m >> x) & 1) for x in range(16)) + "\n")
        for rays, Dc, D in a3decs:
            f.write(" ".join(str(c) for z in list(Dc) + [D] for c in gi(complex(z))) + "\n")
            for r in rays:
                f.write(" ".join(str(int(c)) for c in to_code(r)) + "\n")
    procs = [subprocess.Popen(["scripts/r29_22_liftc", fin, str(k), str(nproc), "multi"],
                              stdout=open("logs/%s_%d.out" % (tag, k), 'w'),
                              stderr=open("logs/%s_%d.err" % (tag, k), 'w')) for k in range(nproc)]
    for p in procs:
        assert p.wait() == 0
    out, nbad = {}, 0
    for k in range(nproc):
        for line in open("logs/%s_%d.out" % (tag, k)):
            p = [int(x) for x in line.split()]
            bi, di = p[0], p[1]
            rays, Dc, D = a3decs[di]
            vs = [orbit_vec(rays[j], p[2 + 3 * j], p[3 + 3 * j], p[4 + 3 * j]) for j in range(4)]
            tot = sum(c * v for c, v in zip(Dc, vs))
            if not np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), D * bvec(bmasks[bi])):
                nbad += 1
                continue
            st = [np.concatenate([u, v]) for u, v in zip(rays, vs)]
            out.setdefault(bi, []).append(make_dec(st, [gq_div(c, D) for c in Dc]))
    return out, nbad


_G = {}


def per_b(args):
    bi, m, a3 = args
    b = bvec(m)
    t = np.concatenate([A4, b])
    decs = decs_A1_A2(b, _G['S3'], _G['tabs']) + a3
    uniq = {}
    for d in decs:
        tot = sum(c * s for c, s in zip(d[1], d[0]))
        assert np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), d[2] * t)
        uniq.setdefault(frozenset(rkey(s) for s in d[0]), d)
    spans = {}
    for d in uniq.values():
        res = depth(d[0], t)
        spans.setdefault(span_key(res[4], res[5]), res[:3])
    return bi, m, len(uniq), sorted(spans.values())


def _decs(sig):
    return decs_of_span(sig, S4)


def main():
    global S4, RAYK
    t0 = time.time()
    log = lambda s: print(s, "time %.0fs" % (time.time() - t0), flush=True)
    base, prefix, nproc = sys.argv[1], sys.argv[2], int(sys.argv[3])
    S4 = enum_stab(4)
    RAYK = {rkey(S4[i]) for i in range(len(S4))}
    dat = pickle.load(open(base, 'rb'))
    with Pool(nproc) as pool:
        lst = pool.map(_decs, sorted(dat['a3_full'], key=sorted), chunksize=16)
    a3decs = [d for l in lst for d in l]
    log("A3 decompositions of a (4 independent rays, all coefficients nonzero): %d" % len(a3decs))
    bm = b_classes()
    log("b classes under G: %d" % len(bm))
    S3 = sums3()
    chi3 = set()
    for rays, Dc, D, Os, A in S3:
        Q = A / D
        ok = np.all((np.abs(Q) < 1e-9) | (np.abs(Q - 1) < 1e-9), axis=1)
        for row in Q[ok]:
            chi3.add(sum(1 << x for x in range(16) if abs(row[x] - 1) < 1e-9))
    todo = [(i, m) for i, m in enumerate(bm) if m not in chi3 and m != 0]
    log("b with chi(t_b) = 3: %d classes; to examine: %d" % (sum(m in chi3 for m in bm), len(todo)))
    a3, nbad = a3_all_b(a3decs, [m for _, m in todo], "%s_a3" % prefix.split('/')[-1], nproc)
    log("A3 lifts to all b: %d targets hit, %d hash matches rejected" % (len(a3), nbad))
    _G['S3'], _G['tabs'] = S3, a2_tables(S3)
    with Pool(nproc) as pool:
        res = pool.map(per_b, [(k, m, a3.get(k, [])) for k, (_, m) in enumerate(todo)], chunksize=4)
    pickle.dump(res, open(prefix + "_family.pkl", 'wb'))
    from collections import Counter
    four = [r for r in res if r[2] > 0]
    log("chi(t_b) = 4: %d classes; no 4-term decomposition (chi >= 5): %d" % (len(four), len(res) - len(four)))
    log("e_min(t_b) distribution: %s" % sorted(Counter(min(s[2] for s in r[3]) for r in four).items()))
    log("max over spans of e_min(V,t_b): %s" % sorted(Counter(max(s[2] for s in r[3]) for r in four).items()))
    log("a_max over all spans: %s" % sorted(Counter(s[1] for r in four for s in r[3]).items()))
    for r in four:
        if min(s[2] for s in r[3]) >= 2:
            log("  deep target b=%d: %d decompositions, spans %s" % (r[1], r[2], r[3]))
    log("done")


def decs_A1_A2(b, S3, tabs):
    out = []
    for rays, Dc, D, Os, A in S3:
        for i, lam, v4 in ray_multiple_rows(D * b - A):
            i1, i2, i3 = np.unravel_index(i, (65, 65, 65))
            vs = [Os[0][i1], Os[1][i2], Os[2][i3]]
            st = [np.concatenate([u, v]) for u, v in zip(rays, vs)] + [np.concatenate([Z16, v4])]
            out.append(make_dec(st, [gq_div(c, D) for c in Dc] + [gq_div(lam, D)]))
    for rays, Dc, D, Os, m, k1, k2, dkeys, part in tabs:
        R = D * b - part
        idx = np.arange(len(R)) % 65
        K = hkeys(R) ^ (idx.astype(np.int64) * 1000003)
        nzr = np.abs(R).max(axis=1) > 0.5
        for i in np.nonzero(np.isin(K, dkeys) & nzr)[0]:
            ia, ib, i2 = np.unravel_index(i, (65, 65, 65))
            r, vpp = R[i], Os[m][i2]
            for i1 in range(65):
                if i1 == i2:
                    continue
                d = Os[m][i1] - vpp
                c = int(np.argmax(np.abs(d) > 0.5))
                lr, li = gq_div(r[c], d[c])
                lam = complex(lr, li)
                if not np.allclose(lam * d, r) or abs(lam - Dc[m]) < 1e-9:
                    continue
                st = [np.concatenate([rays[k1], Os[k1][ia]]), np.concatenate([rays[k2], Os[k2][ib]]),
                      np.concatenate([rays[m], vpp]), np.concatenate([rays[m], Os[m][i1]])]
                cm = gq(Dc[m])
                co = [gq_div(Dc[k1], D), gq_div(Dc[k2], D), qdiv((cm[0] - lr, cm[1] - li), D), qdiv((lr, li), D)]
                out.append(make_dec(st, co))
    return out


if __name__ == '__main__':
    main()
