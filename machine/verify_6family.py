# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy"]
# ///
"""Independent check of the 6-family at n=5 (sympy integer determinants).

Checks: each matrix symmetric; matrices pairwise distinct; and
sum_i det(M_i + diag x) mod 2 == 1 for all 32 x in F2^5.
"""
import itertools
import sympy as sp

ROWS = [
    ["01111", "10010", "10011", "11101", "10110"],
    ["00000", "00100", "01011", "00101", "00110"],
    ["10010", "00001", "00010", "10101", "01010"],
    ["10100", "00000", "10010", "00101", "00010"],
    ["00000", "01010", "00000", "01001", "00010"],
    ["01001", "11101", "01000", "00001", "11010"],
]

mats = [sp.Matrix([[int(c) for c in row] for row in m]) for m in ROWS]

for k, M in enumerate(mats):
    assert M == M.T, f"M{k+1} not symmetric"
for a, b in itertools.combinations(range(6), 2):
    assert mats[a] != mats[b], f"M{a+1} == M{b+1}"

bad = 0
for x in itertools.product([0, 1], repeat=5):
    t = sum(int((M + sp.diag(*x)).det()) % 2 for M in mats) % 2
    if t != 1:
        bad += 1
        print(f"FAIL at x={x}: sum = {t}")
print("6-family VERIFIED (all 32 x)" if bad == 0 else f"{bad} failures")
