"""Route 44: exact F2-degree of symmetric 0/1 functions via Lucas (a_k = sum_{j subset k} f(j) mod 2).

Usage: uv run --with numpy python scripts/r29_44_symdeg.py NMAX
Prints, for n <= NMAX: deg of t_{3,j} (j = 0,1,2), of maj_n = [|x| >= ceil(n/2)], of the
binary digit functions [bit b of |x|], and of the layers [|x| = k] (max over k).
"""
import sys


def symdeg(h, n):
    deg = -1
    for k in range(n + 1):
        a = 0
        for j in range(k + 1):
            if j & k == j:
                a ^= h(j) & 1
        if a:
            deg = k
    return deg


NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
worst_mod3 = 0
for n in range(1, NMAX + 1):
    d3 = [symdeg(lambda w, j=j: int(w % 3 == j), n) for j in range(3)]
    dm = symdeg(lambda w: int(2 * w >= n), n)
    dig = [symdeg(lambda w, b=b: (w >> b) & 1, n) for b in range(n.bit_length())]
    worst_mod3 = max(worst_mod3, n - min(d3))
    print(f"n={n:3d} deg t3=(%s) n-min=%d maj=%d digits=%s" % (
        ",".join(map(str, d3)), n - min(d3), dm, dig))
print("max over n of n - min_j deg t_{3,j}:", worst_mod3)
