"""
Task 2, item 4 (classical part), for (t,k)=(1,1):  n=5, N=32,
F(x,y) = (-1)^{ y1 y2 + x (y1 y2 + y3 y4) }   (phase polynomial P, deg P = 3).

Dictionary: ALL classical quadratic phases on F_2^5.  A classical quadratic
polynomial is Q = (10 quadratic monomial bits) + (5 linear bits) + constant;
the constant only flips the global sign, which is absorbed into the complex
coefficient, so the dictionary up to sign is 2^15 = 32768 sign-normalized
(v(0)=+1) vectors in {+-1}^32.

What this script does, exhaustively where feasible:
  A. 1-term: is F = c*v for some dictionary v?           (exhaustive, 32768)
  B. 2-term: is F in span{v1,v2} for some pair?          (exhaustive, all
     C(32768,2) ~ 5.4e8 pairs, via chunked Gram + closed-form 2-column
     least-squares residual)
  C. exhaustive validation of the 3-term impossibility lemma on the small
     analog n=3, F3 = (-1)^{z0 z1 z2}: ALL C(64,3) triples of the 64
     sign-normalized quadratic phases on F_2^3 are tested directly.
  D. heuristics on n=5: orthogonal matching pursuit (OMP) — how many terms
     does greedy need for an exact representation?
  E. F's ordinary Fourier (Walsh) spectrum, for reference.
"""
import numpy as np
from itertools import combinations

# ---------- build F for (t,k)=(1,1): bits z = (x, y1, y2, y3, y4) ----------
n, N = 5, 32
z = np.arange(N)
x  = (z >> 0) & 1
y1 = (z >> 1) & 1; y2 = (z >> 2) & 1
y3 = (z >> 3) & 1; y4 = (z >> 4) & 1
P = (y1 * y2 + x * (y1 * y2 + y3 * y4)) % 2      # cubic phase polynomial
F = (1 - 2 * P).astype(np.int64)                  # +-1 values

# ---------- dictionary: monomial evaluation matrix ----------
pairs = list(combinations(range(n), 2))           # 10 quadratic monomials
mon = np.zeros((N, 15), dtype=np.uint8)           # [pairs | linear]
bits = np.stack([(z >> i) & 1 for i in range(n)], axis=1)
for c_, (i, j) in enumerate(pairs):
    mon[:, c_] = bits[:, i] & bits[:, j]
mon[:, 10:] = bits
params = np.arange(1 << 15)
pbits = ((params[:, None] >> np.arange(15)[None, :]) & 1).astype(np.uint8)  # 32768 x 15
V = (1 - 2 * ((pbits.astype(np.int64) @ mon.T.astype(np.int64)) & 1)).astype(np.int8)
assert np.unique(V, axis=0).shape[0] == 1 << 15   # pairwise distinct
assert np.all(V[:, 0] == 1)                        # sign-normalized: v(0)=+1
D = V.shape[0]
print(f"dictionary: {D} sign-normalized classical quadratic phase vectors in {{+-1}}^32")

# ---------- A. exhaustive 1-term ----------
corr = V.astype(np.int64) @ F                     # <v, F>, exact ints
one_term = np.where(np.abs(corr) == N)[0]
print(f"[A] 1-term: #v with |<v,F>| = 32:  {len(one_term)}  "
      f"(max |corr| = {np.abs(corr).max()} of 32)  => "
      f"{'NO exact 1-term' if len(one_term) == 0 else 'FOUND'}")

# ---------- B. exhaustive 2-term ----------
# residual^2 of projecting F on span{v_i, v_j}:
#   with ||v||^2 = 32, g = <v_i, v_j>, a_i = <F, v_i>:
#   r^2 = 32 - (32(a_i^2 + a_j^2) - 2 g a_i a_j) / (32^2 - g^2)   for |g| < 32.
# Sign-normalized distinct rows => |g| < 32 off-diagonal (v_i != +-v_j).
a = corr.astype(np.float64)
best = np.inf; best_pair = None
chunk = 1024
Vf = V.astype(np.float32)
for lo in range(0, D, chunk):
    hi = min(lo + chunk, D)
    Gc = Vf[lo:hi] @ Vf.T                          # (hi-lo) x D, exact ints in f32
    A_i = a[lo:hi][:, None]; A_j = a[None, :]
    denom = float(N * N) - Gc.astype(np.float64) ** 2
    # mask self/degenerate (|g|=32) — only the diagonal entries
    with np.errstate(divide="ignore", invalid="ignore"):
        r2 = N - (N * (A_i ** 2 + A_j ** 2) - 2 * Gc * A_i * A_j) / denom
    r2[denom < 0.5] = np.inf                       # v_i = +-v_j (diagonal only)
    # restrict to j > global row index to count each unordered pair once
    for irow in range(hi - lo):
        r2[irow, : lo + irow + 1] = np.inf
    m = r2.min()
    if m < best:
        best = m
        idx = np.unravel_index(np.argmin(r2), r2.shape)
        best_pair = (lo + idx[0], idx[1])
print(f"[B] 2-term exhaustive over all C({D},2) = {D*(D-1)//2} pairs: "
      f"min residual^2 = {best:.6f}  (pair {best_pair})")
print(f"    => {'NO exact 2-term decomposition exists' if best > 1e-9 else 'FOUND 2-term!'}")

# ---------- C. exhaustive 3-term validation on n=3 analog ----------
n3, N3 = 3, 8
z3 = np.arange(N3)
b3 = np.stack([(z3 >> i) & 1 for i in range(3)], axis=1)
F3 = (1 - 2 * (b3[:, 0] & b3[:, 1] & b3[:, 2])).astype(np.float64)  # (-1)^{z0 z1 z2}
mon3 = np.zeros((N3, 6), dtype=np.int64)
for c_, (i, j) in enumerate(combinations(range(3), 2)):
    mon3[:, c_] = b3[:, i] & b3[:, j]
mon3[:, 3:] = b3
par3 = np.arange(64)
pb3 = ((par3[:, None] >> np.arange(6)[None, :]) & 1)
V3 = (1 - 2 * ((pb3 @ mon3.T) & 1)).astype(np.float64)              # 64 x 8
assert np.unique(V3, axis=0).shape[0] == 64
min_res = {1: np.inf, 2: np.inf, 3: np.inf}
for s in range(1, 4):
    for comb in combinations(range(64), s):
        A3 = V3[list(comb)].T
        sol, res, rk, _ = np.linalg.lstsq(A3, F3, rcond=None)
        rnorm = np.linalg.norm(A3 @ sol - F3)
        min_res[s] = min(min_res[s], rnorm)
    print(f"[C] n=3 analog, exhaustive over all C(64,{s}) subsets: "
          f"min ||F3 - proj||_2 = {min_res[s]:.6f}")
print(f"    => no 1-, 2-, or 3-term exact decomposition of (-1)^{{z0z1z2}} "
      f"over ALL classical quadratic phases on F_2^3: "
      f"{all(v > 1e-9 for v in min_res.values())}")

# ---------- D. OMP heuristic on n=5 ----------
resid = F.astype(np.float64).copy()
support, Vf64 = [], V.astype(np.float64)
for step in range(8):
    scores = np.abs(Vf64 @ resid)
    jbest = int(np.argmax(scores))
    support.append(jbest)
    A_s = Vf64[support].T
    sol, *_ = np.linalg.lstsq(A_s, F.astype(np.float64), rcond=None)
    resid = F - A_s @ sol
    print(f"[D] OMP step {step+1}: picked param {jbest}, ||resid||_2 = "
          f"{np.linalg.norm(resid):.6f}")
    if np.linalg.norm(resid) < 1e-9:
        print(f"    OMP exact after {step+1} terms; coefficients: "
              f"{np.round(sol, 6)}")
        break

# ---------- E. Walsh spectrum of F ----------
H = np.array([[1]])
for _ in range(n):
    H = np.block([[H, H], [H, -H]])
Fhat = H @ F / N
supp = np.where(np.abs(Fhat) > 1e-12)[0]
print(f"[E] Walsh spectrum: |supp(F^)| = {len(supp)}, values in "
      f"{sorted(set(np.round(Fhat[supp], 4)))}")
