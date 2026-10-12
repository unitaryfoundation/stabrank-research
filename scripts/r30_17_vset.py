#!/usr/bin/env python3
"""Round 30 route 17: the column set V_k = Im(s -> s^k + s) in GF(2^e) of the monomial
o-polynomial t^k (dual hyperoval with P0 = (0,0,1): every column u_1 = y != 0 of U is the
F_q-scaling y^{k/(k-1)} V_k, an F_2-linear image of V_k).  Prints |V_k|, flatness, F2 degree of
1_{V_k} and rho_2(1_{V_k}) (SAT, r30_17_lib.rho2_exact).  Usage: r30_17_vset.py E K HI [TIMEOUT]"""
import sys
import r30_17_lib as L


def main(argv):
    e, k, hi = int(argv[0]), int(argv[1]), int(argv[2])
    tmo = int(argv[3]) if len(argv) > 3 else 600
    q = 1 << e
    V = sorted(set(L.gpow(s, k, e) ^ s if s else 0 for s in range(q)))
    m = sum(1 << v for v in V)
    deg = L.f2_degree([(m >> x) & 1 for x in range(q)], e)
    print("e=%d k=%d |V|=%d flat=%s deg=%d" % (e, k, len(V), L.is_flat_mask(m), deg), flush=True)
    r, st = L.rho2_exact(e, m, hi, tmo)
    print("   rho_2(V) = %s (%s)" % (r, st), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
