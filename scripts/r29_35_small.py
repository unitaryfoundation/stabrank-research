"""Route 35 self-tests and the n = 2 case.
usage: uv run --with numpy python scripts/r29_35_small.py
"""
import sys
from r29_35_lib import *


def main():
    for n in (1, 2, 3):
        print("n=%d stabilizer states: %d" % (n, len(all_stab(n))), flush=True)
    # Lemma 1.1: t^- = C_1 t^+ with C = X S^dagger on qubit 0 (most significant bit)
    for n in (1, 2, 3, 5):
        tp, tm = tpm(n)
        N = 1 << n
        hi = 1 << (n - 1)
        ok = True
        for x in range(N):
            # (C_1 t^+)(x) = (S^dag t^+)(x ^ hi);  S^dag multiplies by -i when qubit 0 is 1
            y = x ^ hi
            val = tp[y] * (GQ(0, -1) if (y & hi) else GQ(1))
            ok &= (val - tm[x]).iszero()
        print("Lemma 1.1 t^- = C_1 t^+  n=%d:" % n, ok)
    # Prop 1.2(b) cross-check of v_pi on random Gaussian rationals
    import random
    random.seed(1)
    bad = 0
    for _ in range(3000):
        a = GQ(Fraction(random.randint(-40, 40), 2 ** random.randint(0, 5)),
               Fraction(random.randint(-40, 40), 2 ** random.randint(0, 5)))
        b = GQ(Fraction(random.randint(-40, 40), 2 ** random.randint(0, 5)),
               Fraction(random.randint(-40, 40), 2 ** random.randint(0, 5)))
        if a.iszero() and b.iszero():
            continue
        bad += vpi_pair(a, b) != vpi_norm(zfrom_pair(a, b))
    print("v_pi formula vs norm, 3000 random pairs, mismatches:", bad)
    print("v_pi(2) =", vpi_norm([Fraction(2), 0, 0, 0]), " v_pi(1+i) =", vpi_norm([Fraction(1), 0, Fraction(1), 0]),
          " v_pi(1-w) =", vpi_norm([Fraction(1), Fraction(-1), 0, 0]))
    # n = 2: the unique optimal decomposition t = (|00> + i|11>) + w (|01> + |10>)
    s1 = np.array([0, -1, -1, 1]); s2 = np.array([-1, 0, 0, -1])
    rep, rays = span_report([s1, s2], 2)
    print("n=2:", rep)


if __name__ == "__main__":
    main()
