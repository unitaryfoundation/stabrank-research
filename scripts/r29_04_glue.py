#!/usr/bin/env python3
"""Round 29 route 04: gluing along a new qubit.  Given a basis u_1..u_M of a span U on n qubits,
form V = span{u_l (x) delta_0 + mu_l P_l u_l (x) delta_1} on n+1 qubits (P_l Pauli, mu_l in mu_4,
or the second slice 0), and compute a_max(V) exactly.  By S0373 every stabilizer state of n+1
qubits whose slices are both nonzero has this form, so these are all spans whose rays straddle.
Random sampling; P_1 = I, mu_1 = 1 w.l.o.g. (controlled Paulis are monomial Cliffords).
Usage: uv run --with numpy python scripts/r29_04_glue.py BASE TRIALS SEED [PZERO]"""
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax  # noqa: E402
from r29_04_slice import build, popc  # noqa: E402


def pauli(u, n, alpha, z, mu):
    """(mu X^alpha Z^z u)(x) = mu (-1)^{z.x} u(x xor alpha)."""
    out = []
    for x in range(1 << n):
        e = u[x ^ alpha]
        out.append(-1 if e < 0 else (e + 2 * (popc(z & x) % 2) + mu) % 4)
    return out


def glue(us, vs):
    return [u + v for u, v in zip(us, vs)]  # x_n = 0 block then x_n = 1 block


def main():
    base, trials, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    pzero = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
    rng = random.Random(seed)
    n, us = build(base)
    zero = [-1] * (1 << n)
    hist = {}
    best = None
    for _ in range(trials):
        vs, desc = [], []
        for l, u in enumerate(us):
            if l > 0 and rng.random() < pzero:
                vs.append(zero)
                desc.append("0")
                continue
            a, z, mu = (0, 0, 0) if l == 0 else (rng.randrange(1 << n), rng.randrange(1 << n),
                                                 rng.randrange(4))
            vs.append(pauli(u, n, a, z, mu))
            desc.append("X%dZ%di%d" % (a, z, mu))
        try:
            r = sigma_and_amax(glue(us, vs))
        except ValueError:
            continue
        hist[r["amax"]] = hist.get(r["amax"], 0) + 1
        if best is None or r["amax"] > best[0]:
            best = (r["amax"], r["exps"], r["nsigma"], r["K"], desc)
    print("base", base, "n+1 =", n + 1, "M =", len(us), "trials", trials, "seed", seed)
    print("histogram amax:", dict(sorted(hist.items())))
    print("best:", best)


if __name__ == "__main__":
    main()
