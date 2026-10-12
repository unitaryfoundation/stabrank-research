"""r30_18_t1.py -- quick test of r30_18_base on u' (x) u' and a few 3/4-qubit targets."""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_18_lib import comp, tab, canon                  # noqa: E402
from r30_18_base import base_list                        # noqa: E402

AND2 = tab(lambda z: z[0] & z[1], 2)
NAND2 = 1 - AND2
OR2 = tab(lambda z: z[0] | z[1], 2)
XOR2 = tab(lambda z: z[0] ^ z[1], 2)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
t0 = time.time()
if n == 3:
    tests = {"maj3": tab(lambda z: int(sum(z) >= 2), 3), "P3": np.array([0, 1, 1, 1, 0, 0, 0, 0]),
             "P3c": 1 - np.array([0, 1, 1, 1, 0, 0, 0, 0]), "W3": tab(lambda z: int(sum(z) == 1), 3)}
else:
    tests = {"u'xu'": comp(AND2, 2, NAND2, 2).real.astype(int),
             "OR(NAND)": comp(OR2, 2, NAND2, 2).real.astype(int),
             "XOR(AND)": comp(XOR2, 2, AND2, 2).real.astype(int)}
for name, v in tests.items():
    t = np.asarray(v).astype(np.complex128)
    r, decs = base_list(t, n, verbose=True)
    print(name, "chi=%d decs=%d  canon=%d  %.1fs" % (r, len(decs), canon(t, n)[0], time.time() - t0),
          flush=True)
