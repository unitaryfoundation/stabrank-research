"""
Task 2, item 4 (nonclassical part), for (t,k)=(1,1):  n=5, N=32.

Full frank_3 dictionary: phases e(Q) with Q a (possibly nonclassical)
polynomial of degree <= 2 on F_2^5, values in (1/4)Z/Z.  Standard form
(Tao-Ziegler representation, constant absorbed into the coefficient):

    Q(z) = sum_i n_i |z_i| / 4  +  sum_{i<j} m_ij |z_i||z_j| / 2   (mod 1),
    n_i in Z_4,  m_ij in Z_2,   |.| : F_2 -> {0,1} c Z.

=> 4^5 * 2^10 = 2^20 = 1,048,576 distinct phase vectors in {1,i,-1,-i}^32,
all normalized v(0)=1 (so also pairwise distinct up to scalar).

EXHAUSTIVE 1- and 2-term search.  Key reduction (proved in the report):
F = c1 e(Q1) + c2 e(Q2)  (c1,c2 != 0, Q1 != Q2)
  <=>  exists v1 = e(Q1) in D and w = e(Q2-Q1) in D\\{1} with
       G := F * conj(v1) = c1 + c2 w  pointwise.
Since the affine map u -> c1 + c2*u (c2 != 0) is injective, the level-set
partition of w equals that of G, and the number of distinct values k
satisfies k = k(G) = k(w).  k=1 => F is 1-term; k=4 => w takes all of mu_4,
so the 4 distinct points c1 + c2*mu_4 form a square contained in mu_4,
forcing c1 = 0, i.e. again a 1-term.  Hence (given the 1-term search fails)
it suffices to scan all v1 with k(G) in {2,3} and hash-match level-set
partitions against all dictionary rows w, then solve the (overdetermined)
affine system on class representatives.  This is a COMPLETE search.

Also: OMP heuristic over the full 2^20 nonclassical dictionary.
"""
import numpy as np
from itertools import combinations

n, N = 5, 32
z = np.arange(N)
bits = np.stack([(z >> i) & 1 for i in range(n)], axis=1).astype(np.int64)  # 32 x 5
x, y1, y2, y3, y4 = (bits[:, i] for i in range(5))
P = (y1 * y2 + x * (y1 * y2 + y3 * y4)) % 2
fexp = (2 * P).astype(np.uint8)                    # F = i^fexp, values +-1
F = (1j ** fexp.astype(np.float64)).real.astype(np.int64)  # +-1

# ---------- exponent matrix E: 2^20 x 32, entries in Z_4, v = i^E ----------
pairsQ = list(combinations(range(n), 2))
monQ = np.stack([bits[:, i] * bits[:, j] for (i, j) in pairsQ], axis=1)  # 32 x 10
a_idx = np.arange(1 << 10)                          # n-digit part: 4^5 = 1024
ndig = np.stack([(a_idx >> (2 * i)) & 3 for i in range(5)], axis=1)      # 1024 x 5
En = ((ndig @ bits.T) % 4).astype(np.uint8)         # 1024 x 32
b_idx = np.arange(1 << 10)
mbits = ((b_idx[:, None] >> np.arange(10)[None, :]) & 1)
Em = ((2 * (mbits @ monQ.T)) % 4).astype(np.uint8)  # 1024 x 32
E = ((En[:, None, :] + Em[None, :, :]) % 4).reshape(1 << 20, 32)  # row v=a*1024+b
Dsz = E.shape[0]
print(f"nonclassical dictionary: {Dsz} = 2^20 phase vectors in mu_4^32 (v(0)=1)")

POP4 = np.array([bin(i).count('1') for i in range(16)], dtype=np.uint8)

def canon(M, chunk=1 << 18):
    """canonical level-set-partition key (uint64) + #distinct values, per row"""
    R = M.shape[0]
    keys = np.empty(R, dtype=np.uint64)
    kk = np.empty(R, dtype=np.uint8)
    w64 = (np.uint64(1) << (2 * np.arange(32, dtype=np.uint64)))[None, :]
    for lo in range(0, R, chunk):
        Mc = M[lo:lo + chunk]
        Rc = Mc.shape[0]
        fo = np.full((Rc, 4), 99, dtype=np.int64)
        for v in range(4):
            eq = Mc == v
            fo[:, v] = np.where(eq.any(axis=1), eq.argmax(axis=1), 99)
        order = np.argsort(fo, axis=1, kind="stable")
        ranks = np.empty((Rc, 4), dtype=np.uint8)
        np.put_along_axis(ranks, order,
                          np.broadcast_to(np.arange(4, dtype=np.uint8), (Rc, 4)).copy(),
                          axis=1)
        new = np.take_along_axis(ranks, Mc.astype(np.intp), axis=1)     # Rc x 32
        keys[lo:lo + chunk] = (new.astype(np.uint64) * w64).sum(axis=1, dtype=np.uint64)
        pres = np.bitwise_or.reduce(np.left_shift(np.uint8(1), Mc), axis=1)
        kk[lo:lo + chunk] = POP4[pres]
    return keys, kk

G = ((fexp[None, :] + 4 - E) % 4).astype(np.uint8)   # exponents of G = F * conj(v1)

keyE, kE = canon(E)
keyG, kG = canon(G)

# ---------- 1-term ----------
n1 = int((kG == 1).sum())
print(f"[1-term] #Q with F*conj(e(Q)) constant: {n1}  => "
      f"{'NO exact 1-term over full nonclassical dictionary' if n1 == 0 else 'FOUND'}")

# ---------- 2-term (complete search per the reduction above) ----------
maskE = (kE >= 2) & (kE <= 3)
maskG = (kG >= 2) & (kG <= 3)
print(f"[2-term] dictionary rows w with k(w) in {{2,3}}: {int(maskE.sum())}; "
      f"candidates v1 with k(G) in {{2,3}}: {int(maskG.sum())}")
dictE = {}
for i in np.where(maskE)[0]:
    dictE.setdefault(int(keyE[i]), []).append(int(i))

I4 = np.array([1, 1j, -1, -1j])
found = []
n_partition_matches = 0
idxG = np.where(maskG)[0]
# quick numpy prefilter: which candidate keys occur among dictionary keys at all
keyE_sorted = np.sort(keyE[maskE])
hit = idxG[np.searchsorted(keyE_sorted, keyG[idxG]) < len(keyE_sorted)]
hit = [i for i in hit
       if np.searchsorted(keyE_sorted, keyG[i]) < len(keyE_sorted)
       and keyE_sorted[np.searchsorted(keyE_sorted, keyG[i])] == keyG[i]]
print(f"[2-term] candidates whose level-set partition occurs in the dictionary: "
      f"{len(hit)}")
for i in hit:
    grow = G[i]
    kloc = kG[i]
    # first-occurrence positions of the classes, in order
    seen, ppos = set(), []
    for p in range(32):
        if grow[p] not in seen:
            seen.add(grow[p]); ppos.append(p)
    gvals = I4[grow[list(ppos)]]
    for wrow_idx in dictE.get(int(keyG[i]), []):
        n_partition_matches += 1
        uvals = I4[E[wrow_idx][list(ppos)]]
        # affine system  g_j = c1 + c2 u_j ;  entries are Gaussian integers,
        # float arithmetic on them is exact at this scale
        c2 = (gvals[0] - gvals[1]) / (uvals[0] - uvals[1])
        c1 = gvals[0] - c2 * uvals[0]
        if kloc == 3 and abs(c1 + c2 * uvals[2] - gvals[2]) > 1e-9:
            continue
        if abs(c1) < 1e-12 or abs(c2) < 1e-12:
            continue  # degenerates to 1-term (already excluded)
        found.append((int(i), int(wrow_idx), complex(c1), complex(c2)))
print(f"[2-term] partition matches examined: {n_partition_matches}; "
      f"exact 2-term decompositions found: {len(found)}")
if found:
    for rec in found[:10]:
        print("   FOUND:", rec)
else:
    print("   => NO exact 2-term decomposition over the FULL nonclassical "
          "quadratic dictionary (complete search)  =>  frank_3(F) >= 3")

# ---------- OMP heuristic over the full nonclassical dictionary ----------
resid = F.astype(np.complex128).copy()
support = []
IPOW = np.array([1, 1j, -1, -1j], dtype=np.complex128)
def all_corr(res):
    out = np.empty(Dsz, dtype=np.complex128)
    ch = 1 << 17
    for lo in range(0, Dsz, ch):
        W = IPOW[E[lo:lo + ch]]                    # chunk x 32 complex
        out[lo:lo + ch] = W.conj() @ res
    return out
for step in range(8):
    scores = np.abs(all_corr(resid))
    if support:
        scores[support] = -1
    jbest = int(np.argmax(scores))
    support.append(jbest)
    A_s = IPOW[E[support]].T                        # 32 x s
    sol, *_ = np.linalg.lstsq(A_s, F.astype(np.complex128), rcond=None)
    resid = F - A_s @ sol
    print(f"[OMP-nc] step {step+1}: row {jbest} "
          f"(a={jbest // 1024}, b={jbest % 1024}), ||resid|| = "
          f"{np.linalg.norm(resid):.6f}")
    if np.linalg.norm(resid) < 1e-9:
        print(f"   OMP exact after {step+1} nonclassical terms; "
              f"coeffs: {np.round(sol, 6)}")
        break
