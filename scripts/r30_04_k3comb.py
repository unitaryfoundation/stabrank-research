"""r30_04_k3comb.py -- route 04: combination step for k = 3 ancillas, phi = (1,...,1).
Given Sol (tuples valid for every z != 0) with real b-vectors B (|Sol| x NP), choose tau_z in Sol
for z = 1..7 such that every column (b_z(x))_z is W of a 0/1 vector and every
s'_l = sum_z |z> o_{l, tau_z} is a stabilizer state.  Pruning: for each 2-dim subspace U of z-space
already filled, sum_{z in U} (-1)^{z.y} b_z(x) must lie in {0, 4, 8} (4 x a sum of two entries);
s'_l tested on the 4-slice sub-states before the 8-slice test.  Exhaustive.
"""
import itertools
import numpy as np
import r30_04_lib as Lb

PLANES = [(1, 2, 3), (1, 4, 5), (2, 4, 6), (3, 4, 7), (1, 6, 7), (2, 5, 7), (3, 5, 6)]


def plane_ok(c0, b1, b2, b3):
    """b's: arrays (..., NP); checks the four sign patterns of the plane {0, z1, z2, z1+z2}."""
    ok = True
    for s1, s2 in itertools.product((1, -1), repeat=2):
        v = c0 + s1 * b1 + s2 * b2 + s1 * s2 * b3
        ok = ok & np.all((v == 0) | (v == 4) | (v == 8), axis=-1)
    return ok


def stab_ok(S, opts, tup_by_z, zs):
    for l in range(S["M"]):
        re = np.concatenate([S["R"][l]] + [opts[l][0][tup_by_z[z][l]] for z in zs])
        im = np.concatenate([S["I"][l]] + [opts[l][1][tup_by_z[z][l]] for z in zs])
        if not Lb.is_stab(re, im):
            return False
    return True


def combine3(S, opts, c0, Sol, B, cap=3):
    """c0: real array of c; Sol: list of tuples; B: int array (len(Sol), NP).  Returns lifts found."""
    n = len(Sol)
    found = []
    allidx = np.arange(n)
    for i1 in range(n):
        for i2 in range(n):
            ok3 = plane_ok(c0, B[i1], B[i2], B)
            for i3 in allidx[ok3]:
                ch = {1: Sol[i1], 2: Sol[i2], 3: Sol[i3]}
                if not stab_ok(S, opts, ch, (1, 2, 3)):
                    continue
                for i4 in range(n):
                    ok5 = plane_ok(c0, B[i1], B[i4], B)
                    ok6 = plane_ok(c0, B[i2], B[i4], B)
                    ok7 = plane_ok(c0, B[i3], B[i4], B)
                    for i5 in allidx[ok5]:
                        for i6 in allidx[ok6 & plane_ok(c0, B[i3], B[i5], B)]:
                            for i7 in allidx[ok7 & plane_ok(c0, B[i1], B[i6], B) & plane_ok(c0, B[i2], B[i5], B)]:
                                bz = [c0, B[i1], B[i2], B[i3], B[i4], B[i5], B[i6], B[i7]]
                                t = [sum((1 - 2 * Lb.pc(z & y)) * bz[z] for z in range(8)) for y in range(8)]
                                if not all(np.all((v == 0) | (v == 8)) for v in t):
                                    continue
                                full = {1: Sol[i1], 2: Sol[i2], 3: Sol[i3], 4: Sol[i4], 5: Sol[i5], 6: Sol[i6], 7: Sol[i7]}
                                if stab_ok(S, opts, full, range(1, 8)):
                                    found.append(full)
                                    if len(found) >= cap:
                                        return found
    return found
