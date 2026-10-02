#!/usr/bin/env python3
"""Negative controls for verify_independent.py.

Each control is a vector or a certificate that must be rejected.  The
script exits nonzero if any control is accepted.
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_independent import (expand_term, is_stabilizer_vector,  # noqa: E402
                                spanning_test, verify_file)

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(HERE, "..", "spanning_certificates")


def bits(n):
    x = np.arange(1 << n, dtype=np.int64)
    return [(x >> b) & 1 for b in range(n)]


def vec(n, re, im=None):
    re = np.asarray(re, dtype=np.int64)
    im = np.zeros_like(re) if im is None else np.asarray(im, dtype=np.int64)
    return re, im


failures = []


def expect(name, ok, want):
    status = "ok" if ok == want else "WRONG"
    if ok != want:
        failures.append(name)
    print("%-55s accepted=%-5s expected=%-5s %s" % (name, ok, want, status))


n = 4
b = bits(n)
x0, x1, x2, x3 = b

# positives: GHZ, |+>^n, graph state, S-phased state, i^{x0} (-1)^{x1 x2}
ghz = np.zeros(1 << n, dtype=np.int64); ghz[0] = 1; ghz[(1 << n) - 1] = 1
expect("GHZ", is_stabilizer_vector(*vec(n, ghz))[0], True)
expect("|+>^n", is_stabilizer_vector(*vec(n, np.ones(1 << n)))[0], True)
expect("graph state (-1)^{x0x1+x1x2+x2x3}",
       is_stabilizer_vector(*vec(n, (-1) ** (x0 * x1 + x1 * x2 + x2 * x3)))[0], True)
ph = (x0 + 2 * x1 + 3 * x3 + 2 * x1 * x2) % 4
re = np.where(ph == 0, 1, np.where(ph == 2, -1, 0)); im = np.where(ph == 1, 1, np.where(ph == 3, -1, 0))
expect("i^{x0+2x1+3x3} (-1)^{x1x2}", is_stabilizer_vector(*vec(n, re, im))[0], True)
# scaled by a global Gaussian integer 2+3i
expect("global scalar (2+3i)", is_stabilizer_vector(*vec(n, 2 * re - 3 * im, 3 * re + 2 * im))[0], True)
# affine support x0 + x1 = 1 with a quadratic phase
sup = (x0 + x1) % 2 == 1
expect("affine support x0+x1=1, phase (-1)^{x2x3}",
       is_stabilizer_vector(*vec(n, np.where(sup, (-1) ** (x2 * x3), 0)))[0], True)

# negatives
cubic = (-1) ** (x0 * x1 * x2)
expect("cubic phase (-1)^{x0x1x2}", is_stabilizer_vector(*vec(n, cubic))[0], False)
ph = (x0 * x1) % 4  # i^{x0 x1}: odd mixed Z_4 term
re = np.where(ph == 0, 1, np.where(ph == 2, -1, 0)); im = np.where(ph == 1, 1, np.where(ph == 3, -1, 0))
expect("odd mixed term i^{x0x1}", is_stabilizer_vector(*vec(n, re, im))[0], False)
w = np.zeros(1 << n, dtype=np.int64); w[1] = w[2] = w[4] = 1  # three points, not affine
expect("three-point support (W state)", is_stabilizer_vector(*vec(n, w))[0], False)
w = np.zeros(1 << n, dtype=np.int64); w[0] = w[1] = w[2] = w[4] = 1  # four points, 2^2 but not affine
expect("four points {0,1,2,4} (power of two, not affine)", is_stabilizer_vector(*vec(n, w))[0], False)
mag = np.ones(1 << n, dtype=np.int64); mag[3] = 2
expect("unequal magnitudes", is_stabilizer_vector(*vec(n, mag))[0], False)
ph = (x0 * x1) % 4
re = np.where(ph == 0, 1, 0); im = np.where(ph == 1, 1, 0)
re[5] = 1; im[5] = 1  # entry 1+i on the support
expect("entry 1+i among units", is_stabilizer_vector(*vec(n, re, im))[0], False)
expect("Dicke delta_{4,2}", is_stabilizer_vector(*vec(n, (x0 + x1 + x2 + x3 == 2).astype(int)))[0], False)

# spanning negatives: drop one vector from the 7-qubit certificate; replace
# one vector by a duplicate (rank must drop and some layer must fail)
cert = json.load(open(os.path.join(CERTS, "certificate_m7_r12_real.json")))
nn, prof = cert["n"], cert["profile"]
full = [expand_term(nn, prof, t) for t in cert["terms"]]
res = spanning_test(nn, [a for a, _ in full], [b_ for _, b_ in full])
expect("m=7 full certificate spans", res["all_spanned"], True)
for drop in range(len(full)):
    sub = full[:drop] + full[drop + 1:]
    res = spanning_test(nn, [a for a, _ in sub], [b_ for _, b_ in sub])
    expect("m=7 certificate minus vector %d spans" % (drop + 1), res["all_spanned"], False)
dup = full[:-1] + [full[0]]
res = spanning_test(nn, [a for a, _ in dup], [b_ for _, b_ in dup])
expect("m=7 with duplicated vector: rank 11", res["rank"] == 11, True)
expect("m=7 with duplicated vector spans", res["all_spanned"], False)

# a complex certificate with one phase bit flipped
cert = json.load(open(os.path.join(CERTS, "certificate_m7_r12.json")))
cert["terms"][3]["linear"][0] = (cert["terms"][3]["linear"][0] + 1) % 4
full = [expand_term(cert["n"], cert["profile"], t) for t in cert["terms"]]
res = spanning_test(cert["n"], [a for a, _ in full], [b_ for _, b_ in full])
expect("m=7 complex certificate with a flipped phase spans", res["all_spanned"], False)

# the verifier on a deliberately corrupted file written to a temp location
import tempfile  # noqa: E402
cert = json.load(open(os.path.join(CERTS, "certificate_m8_r15_real.json")))
cert["terms"] = cert["terms"][:-1]
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
    json.dump(cert, fh)
    tmp = fh.name
out = verify_file(tmp)
os.unlink(tmp)
expect("m=8 certificate minus last vector: verdict", out["verdict"] != "FAILED", False)

print()
if failures:
    print("CONTROL FAILURES:", failures)
    sys.exit(1)
print("all negative and positive controls behave as expected")
