#!/usr/bin/env python3
"""Round 29 route 25: is chi(psi (x) psi) <= 3 on 4 qubits?  (S0374 / S0375 / S0377 at m = 2.)
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_25_gen.py SEED
T in span(s1, s2, s3) (and not in a 2-span) iff, modulo span(T, s1), two rays s2, s3 become
proportional and {s1, s2, s3} has rank 3.  s1 runs over all rays covering a fixed point x0 of supp T.
Keys f = (R h2)/(R h1) of the doubly projected rows, sorted; a group is genuine if the keys
g of the rows projected mod s1 only are not all equal (rank 3); genuine groups re-checked by lstsq."""
import os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_lib import all_states, to_complex, rank2_groups  # noqa: E402

seed = int(sys.argv[1])
rng = np.random.default_rng(seed)
S = to_complex(all_states(4))
h = rng.normal(size=(4, 16)) + 1j * rng.normal(size=(4, 16))


def rank3(T, stop_first):
    x0 = int(np.argmax(np.abs(T)))
    found = 0
    for c, i1 in enumerate(np.nonzero(np.abs(S[:, x0]) > 0.5)[0]):
        s1 = S[i1]
        Q, _ = np.linalg.qr(np.vstack([T, s1]).T)
        R = S - (S @ Q.conj()) @ Q.T
        q = s1 / np.linalg.norm(s1)
        P = S - np.outer(S @ q.conj(), q)
        ok = (np.linalg.norm(R, axis=1) > 1e-8) & (np.linalg.norm(P, axis=1) > 1e-8)
        idx = np.nonzero(ok)[0]
        f = (R[idx] @ h[1]) / (R[idx] @ h[0])
        g = (P[idx] @ h[3]) / (P[idx] @ h[2])
        o = np.lexsort((f.imag, f.real))
        f, g, idx = f[o], g[o], idx[o]
        brk = np.abs(np.diff(f)) > 1e-7 * (1 + np.abs(f[1:]))
        gid = np.concatenate([[0], np.cumsum(brk)])
        starts = np.concatenate([[0], np.nonzero(brk)[0] + 1])
        spread = (np.maximum.reduceat(g.real, starts) - np.minimum.reduceat(g.real, starts)
                  + np.maximum.reduceat(g.imag, starts) - np.minimum.reduceat(g.imag, starts))
        for k in np.nonzero(spread > 1e-6)[0]:
            mem = idx[gid == k]
            gg = g[gid == k]
            a, b = mem[0], mem[int(np.argmax(np.abs(gg - gg[0])))]
            B = np.vstack([s1, S[a], S[b]]).T
            coef = np.linalg.lstsq(B, T, rcond=None)[0]
            if np.linalg.norm(B @ coef - T) < 1e-8 * np.linalg.norm(T):
                found += 1
                if stop_first:
                    return found, c + 1, (int(i1), int(a), int(b)), np.round(coef, 6)
    return found, c + 1, None, None


b = lambda x, j: x >> j & 1
one = np.ones(4)
z = np.array([1j ** b(x, 0) * (-1) ** b(x, 1) for x in range(4)])
t1 = (z - one) / (1 + 1j)
h2 = np.array([1.0 if b(x, 1) else 0 for x in range(4)])
h3 = np.array([(-1.0) ** b(x, 1) if b(x, 0) else 0 for x in range(4)])
t0 = time.time()
cases = [("t1 (x) t1 (control, expect rank 3)", t1, True),
         ("random psi in span(h2,h3), 3 rays (control, expect rank 3)", rng.normal() * h2 + (rng.normal() + 1j) * h3, True)]
cases += [("random psi %d in rigid V1 = span(1, i^x1 (-1)^x2)" % r, (rng.normal() + 1j * rng.normal()) * one
           + (rng.normal() + 1j * rng.normal()) * z, False) for r in range(2)]
for name, psi, stop in cases:
    T = np.kron(psi, psi)
    g2, _ = rank2_groups(T, S)
    res = rank3(T, stop)
    print("%s: rank<=2 spans %d; rank-3 decompositions found %d (after %d first pieces) witness %s coef %s (%.0fs)"
          % (name, len(g2), res[0], res[1], res[2], res[3], time.time() - t0), flush=True)
print("done %.0fs" % (time.time() - t0))
