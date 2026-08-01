"""
Exhaustive 1-, 2-, 3-term search for the n=3 analog
    F3 = (-1)^{z0 z1 z2}  on  F_2^3   (8 points)
over the FULL nonclassical quadratic dictionary
    Q(z) = sum_i n_i |z_i|/4 + sum_{i<j} m_ij z_i z_j / 2,  n_i in Z4, m in Z2
=> 4^3 * 2^3 = 512 phase vectors in mu_4^8 (all with v(0)=1).

Why this matters: an exhaustive 3-term search on the (t,k)=(1,1) case (n=5,
2^20 atoms) is infeasible, but F3 is the minimal genuinely-cubic +-1 phase;
if even F3 admitted a 3-term nonclassical decomposition, the tightness of the
r^2 construction would be in doubt.  This search is COMPLETE for n=3.

Method for triples (complete reduction): F3 = c1 v1 + c2 v2 + c3 v3
(c_i != 0, v_i distinct)  <=>  exists v1 in D and distinct w2, w3 in D\{1}:
    G := F3 * conj(v1) = c1 * 1 + c2 w2 + c3 w3 .
Writing bar(.) for the projection orthogonal to the constant vector 1, this
says bar(G) = c2 bar(w2) + c3 bar(w3) (c1 is then determined by the means).
With c3 != 0 this implies bar(w3) in span{bar(G), bar(w2)} with a nonzero
bar(G)-coefficient; conversely any such w3 yields a representation.  So for
every (v1, w2) we test ALL w3 at once by projecting onto span{bar(G),bar(w2)}.
Any numerical hit (tolerance 1e-8) would be re-verified exactly; residual
statistics are reported.
"""
import numpy as np
from itertools import combinations

n, N = 3, 8
z = np.arange(N)
bits = np.stack([(z >> i) & 1 for i in range(n)], axis=1).astype(np.int64)
F = (1 - 2 * (bits[:, 0] & bits[:, 1] & bits[:, 2])).astype(np.complex128)

pairsQ = list(combinations(range(n), 2))
monQ = np.stack([bits[:, i] * bits[:, j] for (i, j) in pairsQ], axis=1)  # 8 x 3
a_idx = np.arange(4 ** 3)
ndig = np.stack([(a_idx >> (2 * i)) & 3 for i in range(3)], axis=1)
En = (ndig @ bits.T) % 4
b_idx = np.arange(2 ** 3)
mbits = ((b_idx[:, None] >> np.arange(3)[None, :]) & 1)
Em = (2 * (mbits @ monQ.T)) % 4
E = ((En[:, None, :] + Em[None, :, :]) % 4).reshape(512, 8).astype(np.uint8)
IPOW = np.array([1, 1j, -1, -1j], dtype=np.complex128)
V = IPOW[E]                                   # 512 x 8, all rows have v(0)=1
assert np.unique(E, axis=0).shape[0] == 512
Dsz = 512
print(f"n=3 nonclassical dictionary: {Dsz} phase vectors in mu_4^8")

# ---------- 1-term ----------
corr = V.conj() @ F
one = np.where(np.isclose(np.abs(corr), N))[0]
print(f"[1-term] exact matches: {len(one)}  (max |corr| = {np.abs(corr).max():.4f} of 8)")

# ---------- 2-term exhaustive (all C(512,2) pairs, closed form) ----------
best2 = np.inf
normF2 = np.vdot(F, F).real
for i in range(Dsz):
    vi = V[i]
    g = V.conj() @ vi                          # <v_j, v_i>
    ai, aj = corr[i], corr
    denom = float(N * N) - np.abs(g) ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        # residual^2 of F on span{v_i, v_j}
        num = (N * (np.abs(ai) ** 2 + np.abs(aj) ** 2)
               - 2 * np.real(np.conj(ai) * g * aj))
        r2 = normF2 - num / denom
    r2 = np.where(denom > 0.5, r2, np.inf)     # exclude v_j = scalar * v_i
    r2[i] = np.inf
    m = r2.min()
    if m < best2:
        best2 = m
print(f"[2-term] exhaustive: min residual^2 over all pairs = {best2:.8f}  "
      f"=> {'NO exact 2-term' if best2 > 1e-9 else 'FOUND'}")

# ---------- 3-term exhaustive via the (v1, w2) reduction ----------
ones = np.ones(N) / np.sqrt(N)
Vbar = V - (V @ ones.conj())[:, None] * ones[None, :]     # projections _|_ 1
Vbar_norm2 = np.einsum('ij,ij->i', Vbar.conj(), Vbar).real
nonconst = np.where(Vbar_norm2 > 1e-12)[0]                # exclude w = 1
hits = []
min_gap = np.inf
for i1 in range(Dsz):                                     # v1
    G = F * V[i1].conj()
    Gbar = G - (G @ ones.conj()) * ones
    ng = np.vdot(Gbar, Gbar).real
    if ng < 1e-12:        # G constant => 1-term; none exist
        continue
    e1 = Gbar / np.sqrt(ng)
    for i2 in nonconst:                                   # w2
        w2b = Vbar[i2]
        p = np.vdot(e1, w2b)
        u = w2b - p * e1
        nu = np.vdot(u, u).real
        if nu < 1e-12:
            continue      # bar(w2) parallel to bar(G): 2-term territory (none)
        e2 = u / np.sqrt(nu)
        # distances of all bar(w3) to span{e1, e2}
        c1s = Vbar.conj() @ e1.conj()                     # careful with convention
        # use explicit inner products <e, w> = e^* w
        ip1 = Vbar @ e1.conj()
        ip2 = Vbar @ e2.conj()
        dist2 = Vbar_norm2 - np.abs(ip1) ** 2 - np.abs(ip2) ** 2
        dist2[i2] = np.inf                                # w3 != w2
        dist2[Vbar_norm2 < 1e-12] = np.inf                # w3 != const
        # require nonzero bar(G)-coefficient: coefficient t of e1 after removing
        # the w2-direction; simplest: candidate w3 with dist ~ 0, then check
        cand = np.where(dist2 < 1e-8)[0]
        gap = dist2.min()
        if gap < min_gap and np.isfinite(gap):
            min_gap = gap
        for i3 in cand:
            # solve bar(G) = c2 bar(w2) + c3 bar(w3) by least squares, verify
            A = np.stack([Vbar[i2], Vbar[i3]], axis=1)
            sol, *_ = np.linalg.lstsq(A, Gbar, rcond=None)
            if np.linalg.norm(A @ sol - Gbar) < 1e-8 and min(np.abs(sol)) > 1e-9:
                hits.append((i1, i2, i3, sol.copy()))
print(f"[3-term] exhaustive over all (v1, w2) pairs "
      f"({Dsz} x {len(nonconst)} = {Dsz * len(nonconst)} planes, "
      f"each tested against all w3):")
print(f"         representations found (before nonzero-coeff filtering "
      f"of c1): {len(hits)}")
if hits:
    verified = []
    for (i1, i2, i3, sol) in hits:
        # reconstruct full decomposition F = c1 v1 + c2 v1w2 + c3 v1w3
        G = F * V[i1].conj()
        w2v, w3v = V[i2], V[i3]
        A = np.stack([np.ones(N, dtype=np.complex128), w2v, w3v], axis=1)
        c, *_ = np.linalg.lstsq(A, G, rcond=None)
        if (np.linalg.norm(A @ c - G) < 1e-8 and min(np.abs(c)) > 1e-9):
            verified.append((i1, i2, i3, c))
    print(f"         with ALL THREE coefficients nonzero: {len(verified)}")
    for rec in verified[:5]:
        print("         3-TERM FOUND:", rec)
    if not verified:
        print("         (all hits degenerate: c1 = 0, i.e. 2-term forms — "
              "but 2-term was already excluded, so these are spurious)")
else:
    print(f"         => NO exact 3-term decomposition of (-1)^{{z0z1z2}} over "
          f"the full nonclassical quadratic dictionary on F_2^3")
print(f"[3-term] smallest distance^2 of any admissible bar(w3) to any plane "
      f"span{{bar(G), bar(w2)}}: {min_gap:.8f}")
