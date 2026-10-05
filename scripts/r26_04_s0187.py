#!/usr/bin/env python3
"""Round 26 route 04, part A: ground truth for S0187 (least M with a_max >= 3).
Usage: python3 scripts/r26_04_s0187.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import *


def show(name, states):
    r = sigma_and_amax(states)
    print("%-48s M=%d K=%d |Sigma|=%d exps=%s a_max=%s exps_B=%s" %
          (name, r["M"], r["K"], r["nsigma"], r["exps"], r["amax"], r["exps_B"]))
    return r


# base spans
V1 = [make_state(2, lambda x: True, lambda x: 0),
      make_state(2, lambda x: True, lambda x: bit(x, 0) + 2 * bit(x, 1))]
V2 = [make_state(4, lambda x: popcount(x) % 2 == 1, lambda x: 0),
      make_state(4, lambda x: popcount(x) % 2 == 1, lambda x: 2 * e2(x))]
q4 = lambda x: (bit(x, 0) * bit(x, 1) + bit(x, 2) * bit(x, 3)) % 2
P4 = [make_state(4, lambda x: True, lambda x: 0),
      make_state(4, lambda x: True, lambda x: 2 * q4(x))]

show("V1 (2 qubits)", V1)
show("V2 = sieve pair, n0=4", V2)
show("P4 = span(1,(-1)^{x1x2+x3x4}) (4 qubits)", P4)
show("V1 x V1 (4 qubits)", [tensor(a, b, 2) for a in V1 for b in V1])
show("V1 x V2 (6 qubits)", [tensor(a, b, 4) for a in V1 for b in V2])
show("V2 x V2 = sieve tower square (8 qubits)", [tensor(a, b, 4) for a in V2 for b in V2])
show("P4 x P4 (8 qubits)", [tensor(a, b, 4) for a in P4 for b in P4])
