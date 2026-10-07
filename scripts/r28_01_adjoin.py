#!/usr/bin/env python3
"""Round 28 route 01: adjoining a stabilizer state to a deep span, and products with a factor that
has Pauli pairs.  Exact a_max for
  (a) V2 x V2 (8 qubits, M=4, a_max=4) + s, s = s1 x s2 a product of two 4-qubit states supported
      inside the odd flat, plus the s with support meeting odd x odd otherwise (random sample);
  (b) V1 x V2 (6 qubits, M=4, a_max=3) + s, s = s1 x s2, s1 any 2-qubit state, s2 inside odd;
  (c) V2 x W, W = span(1, (-1)^{y1}, (-1)^{y2}) (two Pauli pairs), M=6 on 6 qubits, and
      V2 x span(1, i^{y1}(-1)^{y2}, (-1)^{y1}) (M=6), V2 x span(1,(-1)^{y1},(-1)^{y2},(-1)^{y1+y2}).
Usage: python scripts/r28_01_adjoin.py samples seed
"""
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_01_lib import all_states, state_of, sigma_and_amax, make_state, tensor, popcount, bit, e2

samples, seed = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
odd = lambda x: popcount(x) % 2 == 1
V2 = [make_state(4, odd, lambda x: 0), make_state(4, odd, lambda x: 2 * e2(x))]
V1 = [make_state(2, lambda x: True, lambda x: 0), make_state(2, lambda x: True, lambda x: bit(x, 0) + 2 * bit(x, 1))]
V22 = [tensor(a, b, 4) for a in V2 for b in V2]
V12 = [tensor(a, b, 4) for a in V1 for b in V2]
# 4-qubit states inside the odd flat, and all 4-qubit states / 2-qubit states
in_odd = [state_of(4, b, bs, a, B) for (b, bs, a, B) in all_states(4) if all(odd(x) for x in range(16) if state_of(4, b, bs, a, B)[x] >= 0)]
two_q = [state_of(2, b, bs, a, B) for (b, bs, a, B) in all_states(2)]
print("states inside odd: %d, two-qubit states: %d (%.0fs)" % (len(in_odd), len(two_q), time.time() - t0), flush=True)


def run(label, base, extras):
    hist, best = {}, (-1, None)
    for s in extras:
        try:
            r = sigma_and_amax(base + [s])
        except ValueError:
            continue
        if r["amax"] is None:
            continue
        k = (r["amax"], tuple(r["exps"]), r["nsigma"])
        hist[k] = hist.get(k, 0) + 1
        if r["amax"] > best[0]:
            best = (r["amax"], s)
    print(label, "tested", sum(hist.values()), "(%.0fs)" % (time.time() - t0))
    for k in sorted(hist, reverse=True)[:6]:
        print("    a_max=%d exps=%s |Sigma|=%d : %d" % (k[0], list(k[1]), k[2], hist[k]))
    return best


ext_a = [tensor(in_odd[rng.randrange(len(in_odd))], in_odd[rng.randrange(len(in_odd))], 4) for _ in range(samples)]
run("(a) V2xV2 + s1 x s2 (both inside odd):", V22, ext_a)
# (a') the only candidates with congruence depth k0 = 1 (route file Lemma 3.2): s = i^lambda (-1)^q 1_{odd x odd}
# with lambda a non-constant affine function; random Clifford phases on the 6-flat odd x odd of F_2^8
OO = [x for x in range(256) if odd(x >> 4) and odd(x & 15)]
b0 = OO[0]
basis = []
lead = {}
for x in OO:
    d = x ^ b0
    while d:
        hb = d.bit_length() - 1
        if hb in lead:
            d ^= lead[hb]
        else:
            lead[hb] = d; basis.append(x ^ b0); break
assert len(basis) == 6
ext_a2 = []
for _ in range(samples):
    a = [rng.randrange(4) for _ in range(6)]
    if all(v % 2 == 0 for v in a):
        a[rng.randrange(6)] += 1
    ext_a2.append(state_of(8, b0, basis, a, [rng.randrange(2) for _ in range(15)]))
run("(a') V2xV2 + i^lambda(-1)^q 1_{odd x odd}, lambda non-constant:", V22, ext_a2)
ext_b = [tensor(two_q[rng.randrange(60)], in_odd[rng.randrange(len(in_odd))], 4) for _ in range(samples)]
run("(b) V1xV2 + s1 x s2:", V12, ext_b)
Wa = [make_state(2, lambda y: True, lambda y: 0), make_state(2, lambda y: True, lambda y: 2 * bit(y, 0)), make_state(2, lambda y: True, lambda y: 2 * bit(y, 1))]
Wb = [Wa[0], make_state(2, lambda y: True, lambda y: bit(y, 0) + 2 * bit(y, 1)), Wa[1]]
Wc = Wa + [make_state(2, lambda y: True, lambda y: 2 * (bit(y, 0) + bit(y, 1)))]
for lab, W in (("(c) V2 x span(1,(-1)^y1,(-1)^y2)", Wa), ("(c) V2 x span(1,i^y1(-1)^y2,(-1)^y1)", Wb), ("(c) V2 x Q(i)^4", Wc)):
    r = sigma_and_amax([tensor(a, b, 2) for a in V2 for b in W])
    print(lab, "M=%d a_max=%s exps=%s |Sigma|=%d K=%d" % (r["M"], r["amax"], r["exps"], r["nsigma"], r["K"]))
# (d) sub-spans of the sieve cube V2 x V2 x V2 (12 qubits): one, two, three characters removed
V222 = [tensor(a, b, 8) for a in V2 for b in V22]
for drop in ((7,), (0,), (6, 7), (5, 6, 7)):
    r = sigma_and_amax([s for k, s in enumerate(V222) if k not in drop])
    print("(d) sieve cube minus %s: M=%d K=%d |Sigma|=%d exps=%s a_max=%s" % (drop, r["M"], r["K"], r["nsigma"], r["exps"], r["amax"]))
print("done %.0fs" % (time.time() - t0))
