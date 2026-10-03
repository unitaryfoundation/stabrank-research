"""ctypes wrapper of cpp5/point_filter.cpp: the exact mod-65521 solution count
of one slice equation over all option combinations of r terms with a
coefficient family of kappa <= 2 parameters (NOTES.md 8.15). Build:

    c++ -O3 -march=native -shared -fPIC -o cpp5/libpoint_filter.so cpp5/point_filter.cpp

`count(HM, cover, fam, point, cap)` returns (n_solutions mod p, combos) for
the terms of `cover` at the point (every term with its 65 options at a
fresh offset), with the family's mod-p data; it is a necessary condition
on a cover (its first processed point must have a solution), decided in
C++ at the speed of the dense product.
"""
from __future__ import annotations

import ctypes
import os

import numpy as np

from slice_cover import P1, _independent_columns_mod

HERE = os.path.dirname(os.path.abspath(__file__))
_lib = None


def lib():
    global _lib
    if _lib is None:
        path = os.path.join(HERE, "cpp5", "libpoint_filter.so")
        _lib = ctypes.CDLL(path)
        _lib.point_filter.restype = ctypes.c_int
        _lib.point_filter.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
                                      ctypes.c_void_p, ctypes.c_int64, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_void_p]
    return _lib


def count(HM, cover, fam, point, cap=64, seed=1):
    r = len(cover)
    opts = np.zeros((r, 65, 16), dtype=np.int32)
    for i, u in enumerate(cover):
        o = HM.options(int(u))
        opts[i] = o.m1 % P1
    d0, K1 = fam.parts[0]
    Kv = _independent_columns_mod(K1 % P1, P1) if K1.shape[1] else np.zeros((r, 0), dtype=np.int64)
    kappa = Kv.shape[1]
    if kappa > 2:
        raise ValueError(f"kappa {kappa} > 2")
    d0a = np.ascontiguousarray(d0 % P1, dtype=np.int32)
    Ka = np.ascontiguousarray(Kv % P1, dtype=np.int32) if kappa else np.zeros((r, 1), dtype=np.int32)
    rhs = np.ascontiguousarray(HM.rhs(point)[0] % P1, dtype=np.int32)
    out = np.zeros((cap, r), dtype=np.int32)
    n = np.zeros(1, dtype=np.int64)
    rc = lib().point_filter(r, kappa, opts.ctypes.data, d0a.ctypes.data, Ka.ctypes.data, rhs.ctypes.data,
                            int(cap), int(seed), out.ctypes.data, n.ctypes.data)
    if rc:
        raise RuntimeError(f"point_filter rc {rc}")
    return int(n[0]), out[:min(cap, int(n[0]))]
