"""Verify explicit rank-3 decompositions of graph tiles Psi_G = sum_{ij in E} delta_{e_i+e_j}, on the FULL
v-qubit space (no reduction), with dicke_common.is_stabilizer on every term.

Tile K6+pendant: vertices 1..7, E = K_6 on {2,...,7} together with the edge {1,7}; |E| = 16, chi <= 3.
  Psi_E = (1/2) 1_A - (1/2)(-1)^{e_2} 1_A + ( delta_{e_1+e_7} - delta_{1_{{2..7}}} ),
  A = V_even({2,...,7}) (dim 5).  The first two terms are the mod-4 sieve of K_6 and sum to
  1_{{|x_S| = 2}} + delta_{1_S} with S = {2,...,7}; the third has the two-point support
  {e_1+e_7, 1_S}, which is an affine line, with amplitudes (+1,-1): a stabilizer state.
usage: uv run --with numpy python scripts/dicke_tile_verify.py
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dicke_common import is_stabilizer, weights

v = 7
D = 1 << v
S = list(range(1, 7))            # qubit indices 1..6 = vertices 2..7 ; vertex 1 is qubit 0
x = np.arange(D)
wS = np.zeros(D, dtype=np.int64)
for i in S:
    wS += (x >> i) & 1
inA = (wS % 2 == 0) & (((x >> 0) & 1) == 0)     # V_even on S, qubit 0 = 0
e2 = (wS * (wS - 1) // 2) % 2
t0 = 0.5 * inA.astype(np.complex128)
t1 = -0.5 * ((-1.0) ** e2) * inA
p_edge = (1 << 0) | (1 << 6)                    # e_1 + e_7  (vertex 1 and vertex 7)
p_full = sum(1 << i for i in S)                 # 1_{{2..7}}
t2 = np.zeros(D, dtype=np.complex128)
t2[p_edge] = 1.0
t2[p_full] = -1.0
w = weights(v)
E = [(i, j) for i in range(1, 8) for j in range(i + 1, 8) if (i >= 2 or j == 7)]
tgt = np.zeros(D, dtype=np.complex128)
for (i, j) in E:
    tgt[(1 << (i - 1)) | (1 << (j - 1))] = 1.0
terms = [t0, t1, t2]
print(f"|E| = {len(E)}  edges = {E}")
print(f"residual = {np.linalg.norm(sum(terms) - tgt):.2e}")
print(f"support of target inside weight-2 strings: {bool((np.abs(tgt) > 1e-12)[w != 2].sum() == 0)}")
for k, t in enumerate(terms):
    supp = int((np.abs(t) > 1e-12).sum())
    print(f"  term {k}: |supp| = {supp:3d}  is_stabilizer = {is_stabilizer(t, v)}")
print(f"chi <= {len(terms)}, efficiency = {len(E)}/{len(terms)} = {len(E)/len(terms):.4f}, "
      f"c* <= {len(terms)/(2*len(E)):.6f}")
