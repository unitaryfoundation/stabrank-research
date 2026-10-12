"""Route 48: the full basis-depth distribution of the 18-ray T^5 span (route 35's code, unchanged),
to check the claim that all 3375 bases have pi-depth 2 (route 35's `show` prints only the minimum).
usage (watchdog): scripts/r29_48_t5dist.py
"""
import numpy as np
import r29_35_big as B
from r29_35_lib import span_report

st = B.recursion([np.array([0, -1]), np.array([-1, 0])], 1)
rep, rays = span_report(st, 5)
print("nrays", rep["nrays"], "nbases", rep["nbases"], "exps", rep["exps"], "emin", rep["emin"])
print("distinct (d, e+, e-, lattice-maximal) over all bases:", rep["dist"], flush=True)
