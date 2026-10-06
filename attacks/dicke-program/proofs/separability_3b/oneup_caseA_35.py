"""Case A of the one-up trichotomy (../structured_rank/oneup.py) from (3,4) to (3,5), on a
sample of orbit representatives of the complete (3,4) list: all five-term decompositions
of g_2 (x) g_4 consisting of a lift of the given four-term decomposition of g_2 (x) g_3
(each term's other slice is 0 or mu P u_j) and one term invisible in the base slice,
|1>_p (x) v with v = phi_1 - sum_j c_j v_j a stabilizer ray. Exhaustive over the
129^4 lift patterns of each sampled base decomposition: the support of v is a flat, so it
is the whole space or lies in an affine hyperplane; the patterns are found by meet in the
middle on the coordinates outside each of the 62 hyperplanes, and for full support on
the phase equations v_x = i^{q(x)} v_0 over the 512 quadratic forms q on three coordinates
(integer arithmetic), then the exact stabilizer test on the candidates.

Usage: oneup_caseA_35.py STEP WORKERS [TIME_BUDGET_SECONDS]
  sample = the orbits of largest c = 1/3 plus every STEP-th other orbit.
Writes seeds35_caseA.json. Largest array: chunk x K^2 x 32 int32, printed at start.
"""
import sys, os, json, time
import numpy as np
from multiprocessing import Pool
import sep
from sep import sr, slice_bit, unslice, dec_key, record_dec, exact_scaled, lifts_int, Paulis
import g3b



def pow2(k):
    return (k > 0) & ((k & (k - 1)) == 0)


def flats(m):
    """Indicator rows of the affine hyperplanes of F_2^m. Every flat of dimension < m lies
    in one of them, so a vector supported on a proper flat vanishes outside one."""
    x = np.arange(1 << m)
    rows = []
    for lam in range(1, 1 << m):
        par = sep.PC[x & lam] & 1
        rows.append(par == 0)
        rows.append(par == 1)
    return np.array(rows)


_FL = {}


def case_A(args):
    """v = den phi_1 - (sum of four lifts) must be a stabilizer ray. Its support is a flat
    F: for every affine hyperplane, meet in the middle on a linear hash of the
    coordinates outside it (which must cancel exactly); full support is handled through the
    Z_4-quadratic phase of a stabilizer vector. Candidates are verified exactly."""
    oi, terms = args[:2]
    tname, P_BIT = args[2:] if len(args) > 2 else ("gg_2_4", 5)
    t0 = time.time()
    phi, n = g3b.target(tname)
    NS = 1 << (n - 1)
    if n not in _FL:
        _FL[n] = flats(n - 1)
    inF = _FL[n]
    phi0, phi1 = slice_bit(phi, n, P_BIT)
    T, co, den, scaled = exact_scaled(terms, phi0)
    P = Paulis(n - 1)
    Ls = [lifts_int(P, t) for t in scaled]
    Li = [(np.rint(L.real).astype(np.int64), np.rint(L.imag).astype(np.int64)) for L in Ls]
    tgt = den * phi1
    tr, ti = np.rint(tgt.real).astype(np.int64), np.rint(tgt.imag).astype(np.int64)
    k = [len(L) for L in Ls]
    r = len(scaled)
    h = r // 2

    def sums(parts, c):
        acc = np.zeros((1, NS), dtype=np.int64)
        for q in parts:
            acc = (acc[:, None, :] + Li[q][c][None, :, :]).reshape(-1, NS)
        return acc
    lr, li = sums(range(h), 0), sums(range(h), 1)
    rr, ri = sums(range(h, r), 0), sums(range(h, r), 1)
    rng = np.random.default_rng(11)
    ra = rng.integers(-(1 << 62), 1 << 62, size=NS, dtype=np.int64)
    rb = rng.integers(-(1 << 62), 1 << 62, size=NS, dtype=np.int64)
    pairs = set()
    cl = lr * ra[None, :] + li * rb[None, :]
    cr = rr * ra[None, :] + ri * rb[None, :]
    ct = tr * ra + ti * rb
    for f in range(len(inF)):
        out = ~inF[f]
        hl = cl[:, out].sum(axis=1)
        need = ct[out].sum() - cr[:, out].sum(axis=1)
        order = np.argsort(hl, kind="stable")
        ls = hl[order]
        lo = np.searchsorted(ls, need, side="left")
        hi = np.searchsorted(ls, need, side="right")
        cnt = hi - lo
        js = np.flatnonzero(cnt)
        inn = np.flatnonzero(inF[f])
        # expand the matches in blocks and keep those whose residual has equal nonzero
        # moduli on a support of size a power of two (necessary for a stabilizer ray)
        BL = 4096
        for c0 in range(0, len(js), BL):
            jb = js[c0:c0 + BL]
            jj = np.repeat(jb, cnt[jb])
            off = np.arange(len(jj)) - np.repeat(np.cumsum(cnt[jb]) - cnt[jb], cnt[jb])
            ii = order[np.repeat(lo[jb], cnt[jb]) + off]
            for d0 in range(0, len(ii), 1 << 18):
                i2, j2 = ii[d0:d0 + (1 << 18)], jj[d0:d0 + (1 << 18)]
                vr = tr[None, inn] - lr[i2][:, inn] - rr[j2][:, inn]
                vi = ti[None, inn] - li[i2][:, inn] - ri[j2][:, inn]
                a2 = vr * vr + vi * vi
                nnz = np.count_nonzero(a2, axis=1)
                ok = pow2(nnz) & (a2.sum(axis=1) == nnz * a2.max(axis=1))
                for q in np.flatnonzero(ok):
                    pairs.add((int(i2[q]), int(j2[q])))
    # full support: v_x = i^{q(x)} v_{x0} on a three-dimensional subcube, q a Z_4-quadratic
    # form; for each of the 512 forms, meet in the middle on the seven linear equations
    def rot(re, im):
        return [(re, im), (-im, re), (-re, -im), (im, -re)]         # i^k (re + i im)
    # the equations are imposed on a three-dimensional coordinate subcube x0 + <e_i, e_j,
    # e_k>; pairs whose residual vanishes on the whole subcube satisfy them for every
    # form, so choose the subcube with the fewest such pairs
    import itertools as _it
    mq = n - 1
    best = None
    for free in _it.combinations(range(mq), 3):
        rest = [q for q in range(mq) if q not in free]
        for fix in range(1 << len(rest)):
            x0 = sum(((fix >> t) & 1) << q for t, q in enumerate(rest))
            cube = np.array([x0 + sum(((y >> t) & 1) << free[t] for t in range(3)) for y in range(8)])
            hl0 = (lr[:, cube] * ra[cube] + li[:, cube] * rb[cube]).sum(axis=1)
            nd0 = int((tr[cube] * ra[cube] + ti[cube] * rb[cube]).sum()) - \
                (rr[:, cube] * ra[cube] + ri[:, cube] * rb[cube]).sum(axis=1)
            ls0 = np.sort(hl0)
            z = int((np.searchsorted(ls0, nd0, side="right") - np.searchsorted(ls0, nd0, side="left")).sum())
            if best is None or z < best[0]:
                best = (z, cube)
    cube = best[1]
    c0 = int(cube[0])
    xs = cube[1:]                                   # xs[y - 1] = point with cube coordinates y
    baseL = (lr[:, xs] * ra[xs] + li[:, xs] * rb[xs]).sum(axis=1)
    baseR = (rr[:, xs] * ra[xs] + ri[:, xs] * rb[xs]).sum(axis=1)
    baseT = int((tr[xs] * ra[xs] + ti[xs] * rb[xs]).sum())
    with np.errstate(over="ignore"):
        RL = [[re * ra[x] + im * rb[x] for x in xs] for re, im in rot(lr[:, c0], li[:, c0])]
        RR = [[re * ra[x] + im * rb[x] for x in xs] for re, im in rot(rr[:, c0], ri[:, c0])]
        RT = [[np.int64(re) * ra[x] + np.int64(im) * rb[x] for x in xs] for re, im in rot(tr[c0], ti[c0])]
        for l1 in range(4):
            for l2 in range(4):
                for l3 in range(4):
                    for bb in range(8):
                        b12, b13, b23 = bb & 1, (bb >> 1) & 1, (bb >> 2) & 1
                        ks = []
                        for x in range(1, 8):
                            x1, x2, x3 = x & 1, (x >> 1) & 1, (x >> 2) & 1
                            ks.append((l1 * x1 + l2 * x2 + l3 * x3
                                       + 2 * (b12 * x1 * x2 + b13 * x1 * x3 + b23 * x2 * x3)) % 4)
                        hl = baseL.copy(); hr = baseR.copy(); ht = np.int64(baseT)
                        for q, kq in enumerate(ks):
                            hl -= RL[kq][q]; hr -= RR[kq][q]; ht = ht - RT[kq][q]
                        need = ht - hr
                        order = np.argsort(hl, kind="stable")
                        ls = hl[order]
                        lo = np.searchsorted(ls, need, side="left")
                        hi = np.searchsorted(ls, need, side="right")
                        cnt = hi - lo
                        js = np.flatnonzero(cnt)
                        if len(js) == 0:
                            continue
                        jj = np.repeat(js, cnt[js])
                        off = np.arange(len(jj)) - np.repeat(np.cumsum(cnt[js]) - cnt[js], cnt[js])
                        ii = order[np.repeat(lo[js], cnt[js]) + off]
                        for d0 in range(0, len(ii), 1 << 18):
                            i2, j2 = ii[d0:d0 + (1 << 18)], jj[d0:d0 + (1 << 18)]
                            vr = tr[None, :] - lr[i2] - rr[j2]
                            vi = ti[None, :] - li[i2] - ri[j2]
                            a2 = vr * vr + vi * vi
                            ok = (a2.min(axis=1) > 0) & (a2.min(axis=1) == a2.max(axis=1))
                            for q in np.flatnonzero(ok):
                                pairs.add((int(i2[q]), int(j2[q])))
    found = {}
    for i, j in pairs:
        v = ((tr - lr[i] - rr[j]) + 1j * (ti - li[i] - ri[j])).astype(complex)
        if np.max(np.abs(v)) < 0.5 or not sr.is_stabilizer_vector(v):
            continue
        il = np.unravel_index(i, tuple(k[:h]))
        jr = np.unravel_index(j, tuple(k[h:]))
        sel = list(il) + list(jr)
        full = [unslice(s, Ls[q][sel[q]], n, P_BIT) / den for q, s in enumerate(scaled)]
        full.append(unslice(np.zeros(NS, complex), v, n, P_BIT) / den)
        assert np.max(np.abs(sum(full) - phi)) < 1e-9
        if not all(sr.is_stabilizer_vector(x) for x in full):
            continue
        if np.linalg.matrix_rank(np.array(full).T, tol=1e-7) < r + 1:
            continue
        found.setdefault(dec_key(full), full)
    return oi, k, (len(pairs), best[0]), list(found.values()), time.time() - t0


def main():
    step, workers = int(sys.argv[1]), int(sys.argv[2])
    budget = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
    rec, decs = sep.load_list(os.path.join(sr.RESULTS, "oneup_gg_2_3.json"))
    A = json.load(open(os.path.join(sr.RESULTS, "analysis_psi34.json")))
    tight = [r for r in A["rows"] if r["drops"]["largest_c"] == "1/3"]
    rest = [r for r in A["rows"] if r["drops"]["largest_c"] != "1/3"][::step]
    sample = tight + rest
    print(f"largest array: 129^2 x 32 int64 = {129 * 129 * 32 * 8 / 2 ** 20:.0f} MiB per worker, "
          f"{workers} workers; sample {len(sample)} of {len(A['rows'])} orbits "
          f"({len(tight)} with largest c = 1/3)", flush=True)
    t0 = time.time()
    phi, n = g3b.target("gg_2_4")
    out, done = [], []
    with Pool(workers) as pool:
        jobs = [(r["orbit"], decs[r["representative"]]) for r in sample]
        for oi, k, cands, found, secs in pool.imap_unordered(case_A, jobs):
            done.append(oi)
            for full in found:
                d = record_dec(full, phi)
                d["base_orbit"] = oi
                out.append(d)
            print(f"  base orbit {oi}: lifts per term {k}, {cands[0]} candidates, {cands[1]} subcube-null pairs, {len(found)} decompositions, "
                  f"{secs:.0f}s; total {len(out)} ({time.time() - t0:.0f}s, {len(done)}/{len(sample)})", flush=True)
            if time.time() - t0 > budget:
                print("time budget reached, stopping", flush=True)
                pool.terminate()
                break
    res = {"target": "gg_2_4", "slice_bit": 5, "complete": False, "case": "A",
           "base_list_sha256": rec.get("sha256"), "sampled_base_orbits": sorted(done), "step": step,
           "count": len(out), "decompositions": out, "seconds": round(time.time() - t0, 1)}
    res["sha256"] = sep.sha(res)
    json.dump(res, open(os.path.join(sep.HERE, "seeds35_caseA.json"), "w"))
    print(f"written seeds35_caseA.json: {len(out)} decompositions from {len(done)} base orbits, "
          f"sha256 {res['sha256'][:16]}")


if __name__ == "__main__":
    main()
