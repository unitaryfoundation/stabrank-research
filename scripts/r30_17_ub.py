#!/usr/bin/env python3
"""Round 30 route 17: is rho_2(1_U) <= R for the dual-hyperoval cover (o-polynomial NAME on
GF(2^E), special point P0)?  One kissat instance (route 06 encoder via r30_17_lib.rho2_le), the
SAT answer decoded and verified pointwise.  Usage: r30_17_ub.py E NAME P0 R TIMEOUT"""
import sys
import time
import r30_17_lib as L
import r30_17_hyper as Hy


def main(argv):
    e, name, i0, R, tmo = int(argv[0]), argv[1], int(argv[2]), int(argv[3]), int(argv[4])
    f = Hy.opoly(e, name)
    assert Hy.is_opoly(f, e)
    pieces = Hy.cover(f, e, i0)
    U = L.check_exact_cover(pieces)
    assert U is not None
    t0 = time.time()
    st, fl = L.rho2_le(2 * e, U, R, tmo)
    dims = sorted(len(G).bit_length() - 1 for G in fl) if fl else None
    print("e=%d %s P0=%d K=%d: rho_2 <= %d ? %s  (%.0fs) dims %s" %
          (e, name, i0, len(pieces), R, st, time.time() - t0, dims), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
