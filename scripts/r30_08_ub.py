"""r30_08_ub.py -- explicit upper-bound decompositions (witnesses) for symmetric targets.

Operations on decompositions (states, Dc, D), all exact; identical rays are merged:
  glue(a_dec, b_dec)  : |0>a + |1>b on n qubits from decompositions on n-1 qubits;
  pglue(e_dec, o_dec) : the same in the parity coordinates (route file Lemma 1.1(b));
  comb([(sign, dec), ...]) : signed sums (complement: 1 - t_S; t_S = t_{S u T} - t_T).
Witnesses are verified against t_S whenever stored (check)."""
import numpy as np
from math import lcm
from r30_08_lib import tvec, normalise, dkey, check, rkey
from r30_08_lift import back
from r30_08_lib import parity_perm


def merge(states, Dc, D):
    acc = {}
    for s, c in zip(states, Dc):
        k = rkey(s)
        if k in acc:
            acc[k] = (acc[k][0], acc[k][1] + c)
        else:
            acc[k] = (s, c)
    st = [v[0] for v in acc.values() if abs(v[1]) > 0.5]
    cs = [v[1] for v in acc.values() if abs(v[1]) > 0.5]
    return (st, cs, D)


def comb(parts):
    D = 1
    for _, d in parts:
        D = lcm(D, d[2])
    st, cs = [], []
    for sg, (s, c, dd) in parts:
        f = D // dd
        st += list(s)
        cs += [sg * f * z for z in c]
    return merge(st, cs, D)


def glue(da, db):
    D = lcm(da[2], db[2])
    st, cs = [], []
    for (s, c, dd), side in ((da, 0), (db, 1)):
        f = D // dd
        for u, z in zip(s, c):
            zero = np.zeros_like(u)
            st.append(np.concatenate([u, zero] if side == 0 else [zero, u]))
            cs.append(z * f)
    s2, c2 = normalise(st, cs)
    return merge(s2, c2, D)


def pglue(de, do, n):
    g = glue(de, do)
    return back(g, parity_perm(n))


def ones(n):
    return ([np.ones(1 << n, complex)], [complex(1, 0)], 1)


def nterms(d):
    return len(d[0])
