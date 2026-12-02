"""Constants of 02-positive-model.md (agent B, 2026-12-02); double precision is ample."""
from math import log2

r = 0.46010 * 0.42895
h = -r * log2(r) - (1 - r) * log2(1 - r)
print("rho =", r)
print("h(rho) =", h)
print("h(rho) - rho =", h - r)
print("a_min = (h - rho)/log2 3 =", (h - r) / log2(3))
print("eps coefficient 1/log2 3 =", 1 / log2(3))
print("a_max = 0.02298134/0.056 =", 0.02298134 / 0.056)
print("log2 1/(1-rho) =", -log2(1 - r))
print("tau=1 eps bound 0.02298134-0.014 =", 0.02298134 - 0.014)
