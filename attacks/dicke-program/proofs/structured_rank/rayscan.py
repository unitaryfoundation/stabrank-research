"""ctypes wrapper of librayscan.so (rayscan.cpp): exact stabilizer-ray scans against the
dictionary of stabdict.py. Falls back to the numpy implementation of slicedec.is_ray when
the library is absent. Build: `c++ -O3 -march=native -shared -fPIC -std=c++17 -o
librayscan.so rayscan.cpp` in this directory.
"""
import os, ctypes
import numpy as np
import slicedec as S

HERE = os.path.dirname(os.path.abspath(__file__))
_LIB = None


def lib():
    global _LIB
    if _LIB is None:
        path = os.path.join(HERE, "librayscan.so")
        if not os.path.exists(path):
            return None
        L = ctypes.CDLL(path)
        u64 = ctypes.POINTER(ctypes.c_uint64)
        i64 = ctypes.POINTER(ctypes.c_int64)
        L.is_ray.restype = None
        L.is_ray.argtypes = [ctypes.c_int64, ctypes.c_int, i64, i64, u64, u64, u64, ctypes.c_int64,
                             ctypes.POINTER(ctypes.c_uint8)]
        L.scan_pairs.restype = ctypes.c_int64
        L.scan_pairs.argtypes = [ctypes.c_int, i64, i64, ctypes.c_int64, i64, i64, ctypes.c_int64, i64, i64,
                                 u64, u64, u64, ctypes.c_int64, ctypes.c_int64, i64, i64]
        L.scan_triples.restype = ctypes.c_int64
        L.scan_triples.argtypes = [ctypes.c_int, i64, i64, ctypes.c_int64, i64, i64, ctypes.c_int64, i64, i64,
                                   ctypes.c_int64, i64, i64, u64, u64, u64, ctypes.c_int64, ctypes.c_int64, i64, i64, i64]
        L.scan_prop.restype = ctypes.c_int64
        L.scan_prop.argtypes = [ctypes.c_int, ctypes.c_int64, i64, i64, i64, i64, ctypes.c_int64, i64, i64, i64, i64,
                                ctypes.c_int64, i64, i64]
        _LIB = L
    return _LIB


def available():
    return lib() is not None


def _split(V):
    V = np.ascontiguousarray(np.atleast_2d(V))
    re = np.ascontiguousarray(np.rint(V.real).astype(np.int64))
    im = np.ascontiguousarray(np.rint(V.imag).astype(np.int64))
    return re, im


def _dict(n):
    D = S.get_dict(n)
    u64 = ctypes.POINTER(ctypes.c_uint64)
    h = np.ascontiguousarray(D.h); hi = np.ascontiguousarray(D.hi); lo = np.ascontiguousarray(D.lo)
    return (h.ctypes.data_as(u64), hi.ctypes.data_as(u64), lo.ctypes.data_as(u64), ctypes.c_int64(D.size), (h, hi, lo))


def is_ray(V, n):
    L = lib()
    if L is None:
        return S.is_ray(V, n)
    re, im = _split(V)
    K, N = re.shape
    out = np.zeros(K, dtype=np.uint8)
    dh, dhi, dlo, dsize, keep = _dict(n)
    i64 = ctypes.POINTER(ctypes.c_int64)
    L.is_ray(K, N, re.ctypes.data_as(i64), im.ctypes.data_as(i64), dh, dhi, dlo, dsize,
             out.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)))
    return out.astype(bool)


def scan_pairs(target, A, B, n, max_out=1 << 22):
    """All (i, j) with target - A[i] - B[j] a stabilizer ray (exact)."""
    L = lib()
    i64 = ctypes.POINTER(ctypes.c_int64)
    tre, tim = _split(target)
    Are, Aim = _split(A); Bre, Bim = _split(B)
    N = tre.shape[1]
    if L is None:
        out = []
        for i in range(len(Are)):
            R = (tre[0] - Are[i])[None, :] - Bre + 1j * ((tim[0] - Aim[i])[None, :] - Bim)
            for j in np.flatnonzero(S.is_ray(R, n)):
                out.append((i, int(j)))
        return out
    oi = np.zeros(max_out, dtype=np.int64); oj = np.zeros(max_out, dtype=np.int64)
    dh, dhi, dlo, dsize, keep = _dict(n)
    cnt = L.scan_pairs(N, tre.ctypes.data_as(i64), tim.ctypes.data_as(i64), len(Are), Are.ctypes.data_as(i64),
                       Aim.ctypes.data_as(i64), len(Bre), Bre.ctypes.data_as(i64), Bim.ctypes.data_as(i64),
                       dh, dhi, dlo, dsize, max_out, oi.ctypes.data_as(i64), oj.ctypes.data_as(i64))
    assert cnt <= max_out, "scan_pairs overflow"
    return list(zip(oi[:cnt].tolist(), oj[:cnt].tolist()))


def scan_triples(target, F2, F3, F4, n, max_out=1 << 22):
    """All (i2, i3, i4) with target - F2[i2] - F3[i3] - F4[i4] a stabilizer ray (exact)."""
    L = lib()
    i64 = ctypes.POINTER(ctypes.c_int64)
    tre, tim = _split(target)
    A = [_split(F) for F in (F2, F3, F4)]
    N = tre.shape[1]
    if L is None:
        out = []
        for i2 in range(len(A[0][0])):
            t2 = (tre[0] - A[0][0][i2]) + 1j * (tim[0] - A[0][1][i2])
            for i3, i4 in scan_pairs(t2, F3, F4, n):
                out.append((i2, i3, i4))
        return out
    o = [np.zeros(max_out, dtype=np.int64) for _ in range(3)]
    dh, dhi, dlo, dsize, keep = _dict(n)
    cnt = L.scan_triples(N, tre.ctypes.data_as(i64), tim.ctypes.data_as(i64),
                         len(A[0][0]), A[0][0].ctypes.data_as(i64), A[0][1].ctypes.data_as(i64),
                         len(A[1][0]), A[1][0].ctypes.data_as(i64), A[1][1].ctypes.data_as(i64),
                         len(A[2][0]), A[2][0].ctypes.data_as(i64), A[2][1].ctypes.data_as(i64),
                         dh, dhi, dlo, dsize, max_out, *[x.ctypes.data_as(i64) for x in o])
    assert cnt <= max_out, "scan_triples overflow"
    return list(zip(*[x[:cnt].tolist() for x in o]))


def scan_prop(uL, dL, uR, dR, max_out=1 << 22):
    """All (i, j) with uL[i] + uR[j] proportional to dL[i] + dR[j] (nonzero, exact)."""
    L = lib()
    i64 = ctypes.POINTER(ctypes.c_int64)
    A = [_split(X) for X in (uL, dL, uR, dR)]
    N = A[0][0].shape[1]
    if L is None:
        out = []
        for i in range(len(A[0][0])):
            u = (A[0][0][i] + A[2][0]) + 1j * (A[0][1][i] + A[2][1])
            d = (A[1][0][i] + A[3][0]) + 1j * (A[1][1][i] + A[3][1])
            good, _, _ = S.proportional_exact(u, d)
            good &= (np.abs(u) > 0.5).any(axis=1)
            for j in np.flatnonzero(good):
                out.append((i, int(j)))
        return out
    oi = np.zeros(max_out, dtype=np.int64); oj = np.zeros(max_out, dtype=np.int64)
    cnt = L.scan_prop(N, len(A[0][0]), A[0][0].ctypes.data_as(i64), A[0][1].ctypes.data_as(i64),
                      A[1][0].ctypes.data_as(i64), A[1][1].ctypes.data_as(i64),
                      len(A[2][0]), A[2][0].ctypes.data_as(i64), A[2][1].ctypes.data_as(i64),
                      A[3][0].ctypes.data_as(i64), A[3][1].ctypes.data_as(i64),
                      max_out, oi.ctypes.data_as(i64), oj.ctypes.data_as(i64))
    assert cnt <= max_out, "scan_prop overflow"
    return list(zip(oi[:cnt].tolist(), oj[:cnt].tolist()))


if __name__ == "__main__":
    import time, sys
    sys.argv = ["x"]
    rng = np.random.default_rng(0)
    for n in (4, 5):
        re, im = S.states(n)
        idx = rng.integers(0, len(re), size=20000)
        V = (re[idx].astype(float) + 1j * im[idx].astype(float)) * (3 - 2j)
        W = V.copy()
        for r in range(0, len(W), 2):
            j = int(rng.choice(np.flatnonzero(np.abs(W[r]) > 0.5)))
            W[r, j] *= 1j if r % 4 else (1 + 1j)
        t = time.time(); a = is_ray(W, n); ta = time.time() - t
        t = time.time(); b = S.is_ray(W, n); tb = time.time() - t
        print(f"n={n}: C++ {ta:.3f}s vs numpy {tb:.3f}s on 20000 rows, agree={bool((a == b).all())}, rays {int(a.sum())}")
        # pair scan against numpy
        u = (re[idx[0]].astype(float) + 1j * im[idx[0]].astype(float))
        A = S.lifts(u, n)[:40]; B = S.lifts(S.normalize_ray(re[idx[1]].astype(float) + 1j * im[idx[1]].astype(float)), n)[:40]
        target = A[3] + B[5] + u
        t = time.time(); p = scan_pairs(target, A, B, n); tp = time.time() - t
        ref = []
        for i in range(len(A)):
            R = (target - A[i])[None, :] - B
            for j in np.flatnonzero(S.is_ray(R, n)):
                ref.append((i, int(j)))
        print(f"  scan_pairs: {len(p)} hits in {tp:.4f}s, agrees with numpy: {sorted(p) == sorted(ref)}")
        t = time.time(); q = scan_triples(target, A, B, A, n); tq = time.time() - t
        print(f"  scan_triples: {len(A) ** 2 * len(B)} residuals, {len(q)} hits, {tq:.3f}s = {len(A) ** 2 * len(B) / tq / 1e6:.1f} M tests/s")
    # proportionality scan against numpy on planted rows
    rng = np.random.default_rng(3)
    N = 16
    uL = rng.integers(-2, 3, size=(300, N)) + 1j * rng.integers(-2, 3, size=(300, N))
    dL = rng.integers(-2, 3, size=(300, N)) + 1j * rng.integers(-2, 3, size=(300, N))
    uR = rng.integers(-2, 3, size=(200, N)) + 1j * rng.integers(-2, 3, size=(200, N))
    dR = rng.integers(-2, 3, size=(200, N)) + 1j * rng.integers(-2, 3, size=(200, N))
    # plant: row 5 of the left and row 7 of the right proportional with ratio (2 - i)
    dR[7] = -dL[5] + (1 + 1j) * uL[5] * 0 + rng.integers(-1, 2, size=N)
    uR[7] = (2 - 1j) * (dL[5] + dR[7]) - uL[5]
    t = time.time(); got = scan_prop(uL, dL, uR, dR); tg = time.time() - t
    ref = []
    for i in range(300):
        u = uL[i][None, :] + uR; d = dL[i][None, :] + dR
        good, _, _ = S.proportional_exact(u, d)
        good &= (np.abs(u) > 0.5).any(axis=1)
        ref += [(i, int(j)) for j in np.flatnonzero(good)]
    print(f"scan_prop: {len(got)} hits in {tg:.4f}s, planted (5, 7) found: {(5, 7) in got}, agrees with numpy: {sorted(got) == sorted(ref)}")
