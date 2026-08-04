# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy"]
# ///
"""Independent sympy check of the 6-family at n=6 (zero diagonals)."""
import itertools
import sympy as sp

ROWS = [
    ["000010", "000011", "000110", "001001", "111000", "010100"],
    ["011111", "101000", "110110", "101000", "101000", "100000"],
    ["000001", "000100", "000101", "011000", "000000", "101000"],
    ["000000", "000010", "000010", "000000", "011000", "000000"],
    ["011000", "101001", "110000", "000001", "000001", "010110"],
    ["000100", "000100", "000111", "111000", "001001", "001010"],
]
mats = [sp.Matrix([[int(c) for c in row] for row in m]) for m in ROWS]
for k, M in enumerate(mats):
    assert M == M.T, f"M{k+1} not symmetric"
    assert all(M[i, i] == 0 for i in range(6)), f"M{k+1} diag nonzero"
for a, b in itertools.combinations(range(6), 2):
    assert mats[a] != mats[b]
bad = 0
for x in itertools.product([0, 1], repeat=6):
    t = sum(int((M + sp.diag(*x)).det()) % 2 for M in mats) % 2
    if t != 1:
        bad += 1
print("n=6 6-family VERIFIED (all 64 x)" if not bad else f"{bad} FAILURES")
