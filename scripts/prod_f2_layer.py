"""rho_2 of the weight-k layer indicator on F_2^n (R3's F_2 question), by the
same exhaustive XOR branch-and-bound as prod_f2.py.

usage: prod_f2_layer.py n k rmax
"""
import sys
import time

from prod_f2 import affine_masks, search


def layer(n, k):
    m = 0
    for x in range(1 << n):
        if bin(x).count("1") == k:
            m |= 1 << x
    return m


def main():
    n, k, rmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    f = layer(n, k)
    aff = affine_masks(n)
    aff_set = set(m for _, m in aff)
    by_point = [[] for _ in range(1 << n)]
    for _, m in aff:
        mm = m
        while mm:
            b = mm & -mm
            by_point[b.bit_length() - 1].append(m)
            mm ^= b
    print(f"n={n} k={k}: |supp|={bin(f).count('1')}, {len(aff)} affine subspaces", flush=True)
    for r in range(1, rmax + 1):
        t0 = time.time()
        res = search(f, r, by_point, aff_set, [])
        print(f"rho_2 <= {r}: {'YES' if res else 'no'}  [{time.time()-t0:.0f}s]", flush=True)
        if res:
            chk = 0
            for m in res:
                chk ^= m
            print("  verified:", chk == f, flush=True)
            break


if __name__ == "__main__":
    main()
