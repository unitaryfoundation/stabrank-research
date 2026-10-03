"""Stabilizer rays in the span of a decomposition, exactly.

For a list of decompositions (terms as Gaussian-integer vectors on n qubits, n <= 5), count
and list the dictionary states lying in the complex span of the terms, beyond the terms
themselves. The test is exact: an integer basis of the annihilator of the span (rows k with
k . t = 0 for every term t, computed by Gaussian elimination over Q(i)) is applied to the
code matrix of the whole dictionary; a state w lies in the span iff K w = 0. Products are
formed in float64 on integers far below 2^53, so they are exact.

Usage: spans.py LIST.json [--reps] -> results/spans_<list>.json
The record carries, per decomposition, the number of extra rays and the extra rays as
code vectors (entries in {0, 1, i, -1, -i} by the integers 0..4).
"""
import sys, os, json, time
from fractions import Fraction
import numpy as np
import sr
import g3b
from stabdict import TOL

RESULTS = os.path.join(sr.HERE, "results")


def decode_all(D):
    """All states of the dictionary D as an int8 code matrix (K, N): 0 for zero, 1 + q for i^q."""
    N = 1 << D.n
    K = D.size
    codes = np.zeros((K, N), dtype=np.int8)
    for j in range(N):
        if j < 16:
            codes[:, j] = ((D.lo >> np.uint64(3 * j)) & np.uint64(7)).astype(np.int8)
        else:
            codes[:, j] = ((D.hi >> np.uint64(3 * (j - 16))) & np.uint64(7)).astype(np.int8)
    return codes


def codes_to_reim(codes):
    """int8 codes -> (re, im) int8 arrays with entries in {-1, 0, 1}."""
    re = np.zeros(codes.shape, dtype=np.int8)
    im = np.zeros(codes.shape, dtype=np.int8)
    re[codes == 1] = 1
    im[codes == 2] = 1
    re[codes == 3] = -1
    im[codes == 4] = -1
    return re, im


def gauss_int(v):
    """complex vector with (near) Gaussian-integer entries -> list of (Fraction re, Fraction im)."""
    vr = np.rint(v.real).astype(np.int64)
    vi = np.rint(v.imag).astype(np.int64)
    assert np.max(np.abs(vr + 1j * vi - v)) < 1e-9
    return vr, vi


def annihilator(terms):
    """Integer basis (rows) of {k : sum_x k_x t_x = 0 for all terms t} over Q(i), as a pair of
    int64 arrays (Kr, Ki) of shape (N - r, N). Exact elimination with Fractions on the real
    representation of Q(i)."""
    r = len(terms)
    N = len(terms[0])
    # the kernel of the r x N matrix M (rows = terms) over Q(i): solve M k = 0
    M = []
    for t in terms:
        tr, ti = gauss_int(t)
        M.append([(Fraction(int(a)), Fraction(int(b))) for a, b in zip(tr, ti)])
    # row reduce over Q(i)
    def cmul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def cinv(a):
        d = a[0] * a[0] + a[1] * a[1]
        return (a[0] / d, -a[1] / d)

    def csub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    rows = [list(row) for row in M]
    piv_cols = []
    rr = 0
    for c in range(N):
        s = next((i for i in range(rr, r) if rows[i][c] != (0, 0)), None)
        if s is None:
            continue
        rows[rr], rows[s] = rows[s], rows[rr]
        inv = cinv(rows[rr][c])
        rows[rr] = [cmul(inv, x) for x in rows[rr]]
        for i in range(r):
            if i != rr and rows[i][c] != (0, 0):
                f = rows[i][c]
                rows[i] = [csub(x, cmul(f, y)) for x, y in zip(rows[i], rows[rr])]
        piv_cols.append(c)
        rr += 1
        if rr == r:
            break
    assert rr == r, "terms are dependent"
    free = [c for c in range(N) if c not in piv_cols]
    Kr = np.zeros((len(free), N), dtype=np.int64)
    Ki = np.zeros((len(free), N), dtype=np.int64)
    for q, fc in enumerate(free):
        # k_fc = 1, k_pc = -rows[i][fc] for pivot i
        vec = [(Fraction(0), Fraction(0))] * N
        vec[fc] = (Fraction(1), Fraction(0))
        for i, pc in enumerate(piv_cols):
            vec[pc] = (-rows[i][fc][0], -rows[i][fc][1])
        den = 1
        for a, b in vec:
            den = den * a.denominator // np.gcd(den, a.denominator)
            den = den * b.denominator // np.gcd(den, b.denominator)
        Kr[q] = [int(a * den) for a, b in vec]
        Ki[q] = [int(b * den) for a, b in vec]
    return Kr, Ki


def rays_in_span(terms, Wr, Wi):
    """Boolean mask over the dictionary rows (Wr, Wi as float64 (K, N)): state in span(terms)."""
    Kr, Ki = annihilator(terms)
    Kr = Kr.astype(np.float64)
    Ki = Ki.astype(np.float64)
    assert np.max(np.abs(Kr)) < 1e6 and np.max(np.abs(Ki)) < 1e6
    Pr = Wr @ Kr.T - Wi @ Ki.T
    Pi = Wr @ Ki.T + Wi @ Kr.T
    return ~((Pr != 0).any(axis=1) | (Pi != 0).any(axis=1))


def load_terms(path):
    """Decompositions as lists of complex term vectors (coefficients irrelevant here)."""
    rec = json.load(open(path))
    out = []
    for d in rec["decompositions"]:
        if isinstance(d, dict):
            out.append([np.array(re_, dtype=float) + 1j * np.array(im_, dtype=float) for re_, im_ in d["terms"]])
        else:
            out.append([g3b.vec_from_record(t) for t in d])
    return rec, out


def normalize_terms(terms):
    return [sr.normalize_ray(t).astype(complex) for t in terms]


def main(path, reps_only=False):
    rec, decs = load_terms(path)
    n = int(round(np.log2(len(decs[0][0]))))
    D = g3b.get_dict(n)
    t0 = time.time()
    codes = decode_all(D)
    Wr, Wi = codes_to_reim(codes)
    Wr = Wr.astype(np.float64)
    Wi = Wi.astype(np.float64)
    print(f"{os.path.basename(path)}: {len(decs)} decompositions on {n} qubits, dictionary {D.size} decoded "
          f"({time.time() - t0:.1f}s)", flush=True)
    hist = {}
    extras = []
    for di, terms in enumerate(decs):
        T = normalize_terms(terms)
        mask = rays_in_span(T, Wr, Wi)
        idx = np.flatnonzero(mask)
        # remove the terms themselves
        tcodes = set()
        for t in T:
            c, ok, z = D.normalize_codes(t[None, :])
            tcodes.add(tuple(int(x) for x in c[0]))
        extra = [i for i in idx if tuple(int(x) for x in codes[i]) not in tcodes]
        assert len(idx) - len(extra) == len(T), (len(idx), len(extra), len(T))
        hist[len(extra)] = hist.get(len(extra), 0) + 1
        extras.append([[int(x) for x in codes[i]] for i in extra])
        if (di + 1) % 500 == 0:
            print(f"  {di + 1}/{len(decs)} done, histogram of extra rays {dict(sorted(hist.items()))} "
                  f"({time.time() - t0:.0f}s)", flush=True)
    out = {"list": os.path.basename(path), "list_sha256": rec.get("sha256"), "n": n, "count": len(decs),
           "histogram_extra_rays": {str(k): v for k, v in sorted(hist.items())}, "extra_rays": extras,
           "seconds": round(time.time() - t0, 1)}
    out["sha256"] = sr.sha(out)
    fn = os.path.join(RESULTS, f"spans_{os.path.basename(path).replace('.json', '')}.json")
    with open(fn, "w") as f:
        json.dump(out, f)
    print(f"histogram of extra rays in span: {dict(sorted(hist.items()))}; written {os.path.basename(fn)} "
          f"sha256 {out['sha256'][:16]} ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main(sys.argv[1])
