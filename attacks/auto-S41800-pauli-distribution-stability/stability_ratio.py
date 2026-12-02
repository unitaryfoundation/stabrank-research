"""Search sup (1 - F_max(f)) / (1 - BC(f)) and sup (1 - F_max(f)) / TV(Xi_f, Xi_T).

Uses setup/bc/fmax from bc_vs_fidelity.py. Hill climbing from random states and from
perturbations of T^n, for n = 1..4. Prints the best ratios and the BC, F_max, TV at the maximiser.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bc_vs_fidelity import bc, fmax, setup  # noqa: E402


def tv(f, P, w, n):
    ev = np.einsum("i,pij,j->p", f.conj(), P, f).real
    xi_f_noz = ev ** 2 / 2 ** n
    xi_t = w ** 2 / 2 ** n
    mass_z = 1.0 - xi_f_noz.sum()
    return 0.5 * (np.abs(xi_f_noz - xi_t).sum() + mass_z)


def stats(f, P, w, imgs, n):
    f = f / np.linalg.norm(f)
    return bc(f, P, w, n), fmax(f, imgs), tv(f, P, w, n)


def climb(obj, f, rng, steps, scale0):
    d = f.size
    g = obj(f)
    scale = scale0
    for _ in range(steps):
        h = f + scale * (rng.normal(size=d) + 1j * rng.normal(size=d))
        gh = obj(h)
        if gh > g:
            f, g = h, gh
        else:
            scale *= 0.995
        if scale < 1e-5:
            scale = scale0
    return g, f / np.linalg.norm(f)


def run(n, rng, restarts, steps):
    P, w, imgs = setup(n)
    Tn = imgs[0]
    d = 2 ** n
    results = {}
    for name, which in (("BC", 0), ("TV", 2)):
        def obj(f, which=which):
            b, F, t = stats(f, P, w, imgs, n)
            den = (1 - b) if which == 0 else t
            return (1 - F) / max(den, 1e-12) if (1 - F) > 1e-9 else 0.0
        best = (-1, None)
        for r in range(restarts):
            if r % 2 == 0:
                f = rng.normal(size=d) + 1j * rng.normal(size=d)
                sc = 0.3
            else:
                eps = 10 ** rng.uniform(-3, -0.5)
                f = Tn + eps * (rng.normal(size=d) + 1j * rng.normal(size=d))
                sc = eps
            g, f = climb(obj, f, rng, steps, sc)
            if g > best[0]:
                best = (g, f)
        b, F, t = stats(best[1], P, w, imgs, n)
        results[name] = (best[0], b, F, t)
        print(f"n={n} sup (1-Fmax)/{name}-deficit = {best[0]:.4f} at BC={b:.5f} Fmax={F:.5f} TV={t:.5f}", flush=True)
    return results


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    for n, R, S in ((1, 10, 800), (2, 30, 2500), (3, 20, 2500), (4, 8, 2500)):
        run(n, rng, R, S)
