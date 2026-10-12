"""Route 48: exact sanity counts for the stabilizer test is_stab and for the norm valuation.
usage: uv run --with numpy python scripts/r29_48_sanity.py
"""
import itertools
from r29_48_la import *


def normed(code):
    nz = [x for x, c in enumerate(code) if c >= 0]
    return bool(nz) and code[nz[0]] == 0


c2 = sum(1 for c in itertools.product(range(-1, 4), repeat=4) if normed(c) and is_stab(c))
c3 = sum(1 for c in itertools.product(range(4), repeat=7) if is_stab((0,) + c))
print("n=2 stabilizer states found by is_stab over all patterns:", c2, "(known 60)")
print("n=3 full-support stabilizer states:", c3, "(4^3 * 2^3 = 512)")
pi = sub(ONE, W)
print("v_pi(2), v_pi(1+i), v_pi(1-w), v_pi(1+w):", vpi(scal(Fr(2), ONE)), vpi(add(ONE, I_)), vpi(pi), vpi(add(ONE, W)))
