#!/usr/bin/env python3
"""Round 29 route 11: atom closure of the two-strand sign chains of route 03 (S0662, S0663).
For each instance built by scripts/r29_03_halving.py: compute the atoms of V (classes of equal
nonzero signature), test which atoms are flats, and test that every non-flat atom N has an
integral expression 1_N = u^{-1}(s - sum_{a != N} s(a) 1_a) through a piece s whose other atoms
are flats.  If so, V^at = span{1_a} (dim = #atoms) contains V and L_V is inside L_S(V^at): the
relaxed lattice exponent of V is 0 at dimension #atoms.
Usage: uv run --with numpy python scripts/r29_11_twostrand.py Lmax trials seed [amax]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_03_halving import build, is_flat, analyse


def atoms(states):
    S = np.stack(states, axis=1)
    cls = {}
    for x in range(S.shape[0]):
        sig = tuple(S[x])
        if all(c < 0 for c in sig):
            continue
        cls.setdefault(sig, []).append(x)
    return cls


def check(ch):
    st = ch["states"]
    cls = atoms(st)
    flat = {sig: is_flat(pts) for sig, pts in cls.items()}
    bad = [sig for sig in cls if not flat[sig]]
    ok = []
    for N in bad:
        good = False
        for l, s in enumerate(st):
            if N[l] < 0:
                continue
            others = [sig for sig in cls if sig[l] >= 0 and sig != N]
            if all(flat[o] for o in others):
                good = True
                break
        ok.append(good)
    return len(st), len(cls), len(bad), all(ok), [len(cls[N]) for N in bad]


if __name__ == "__main__":
    Lmax, trials, seed = (int(a) for a in sys.argv[1:4])
    want_amax = "amax" in sys.argv[4:]
    zero = "rand" not in sys.argv[4:]
    rng = random.Random(seed)
    for L in range(2, Lmax + 1):
        done = 0
        for tr in range(trials * 20):
            ch = build(L + 3, L, rng, zero)
            if ch is None:
                continue
            M, K, nb, ok, sizes = check(ch)
            line = "L=%d n=%d M=%d atoms=%d nonflat=%d sizes=%s integral_via_piece=%s" % (
                L, ch["n"], M, K, nb, sizes, ok)
            if want_amax and L <= 3:
                line += " a_max(V)=%s" % analyse(ch, False)["amax"]
            print(line, flush=True)
            done += 1
            if done >= trials:
                break
