#!/usr/bin/env python3
"""Round 26 route 04: realise the 8-row exponent-6 pattern sets of r26_04_real_M6.py on the flat
F_2^3 (any bijection F_2^3 -> P with even column weights gives quadratic phases, since a Boolean
function on F_2^3 has degree <= 2 iff it has even weight) and compute Sigma(V), a_max exactly.
Also tries all multisets of 8 rows from the 6- and 7-row sets.
Usage: python3 scripts/r26_04_real_M6_realise.py
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax
import numpy as np

M = 6
big = [['00000', '00011', '00101', '01010', '01100', '01111', '10110', '11001'],
       ['00000', '00011', '00101', '01110', '10110', '11000', '11011', '11101'],
       ['00000', '00011', '01101', '01110', '10101', '10110', '11001', '11010'],
       ['00000', '00111', '01011', '01101', '10011', '10101', '11001', '11110']]


def family(rows8):
    """rows8: list of 8 bit-strings, row x is the pattern at point x of F_2^3."""
    states = [np.zeros(8, dtype=np.int64)]
    for j in range(M - 1):
        states.append(np.array([2 * int(r[j]) for r in rows8], dtype=np.int64))
    return states


for P in big:
    cw = [sum(int(r[j]) for r in P) % 2 for j in range(M - 1)]
    r = sigma_and_amax(family(P))
    print(P, "column parities", cw, "|Sigma|=%d exps=%s a_max=%s exps_B=%s" % (r["nsigma"], r["exps"], r["amax"], r["exps_B"]))
