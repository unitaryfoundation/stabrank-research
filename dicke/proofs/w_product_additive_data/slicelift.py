"""Second, slice-and-lift certificate for chi(g_2 (x) g_3) >= 4.

A three-term decomposition of psi = g_2 (x) g_3 on 5 qubits (g_3 on the high bits,
sliced along the top bit) restricts at x_5 = 0 to a three-term decomposition of
g_2 (x) g_2 (rank 3, so all three terms are visible there), and at x_5 = 1 each term
is 0 or mu P (term at x_5 = 0) for a 4-qubit Pauli P and a fourth root of unity mu
(Note 5, Lemma 4).  We enumerate all three-term decompositions of g_2 (x) g_2 and all
lifts, and check the slice equation at x_5 = 1 exactly.
"""
import time, itertools
import numpy as np
from stabdict import StabDict, encode_codes, TOL
from rank3 import Rank3, Paulis, gvec, dedupe_rows

t0 = time.time()
D4 = StabDict(4); R4 = Rank3(4, D4); P4 = Paulis(4)
v0 = np.kron(gvec(2), gvec(2))           # slice x_5 = 0
e00 = np.zeros(4, complex); e00[0] = 1
v1 = np.kron(e00, gvec(2))               # slice x_5 = 1

decs = R4.search(v0, verbose=False, stop_at_first=False)
# dedupe decompositions as sets of exact vectors
def vkey(v):
    return R4._vkey(v)
uniq = {}
for item in decs:
    terms = item[2]
    key = tuple(sorted(vkey(t) for t in terms))
    uniq.setdefault(key, terms)
print(f"g_2 (x) g_2: {len(decs)} decomposition records, {len(uniq)} distinct "
      f"three-term decompositions ({time.time() - t0:.1f}s)", flush=True)

ROOTS = np.array([1, 1j, -1, -1j])
def lifts(a):
    """All mu sigma_P a (P over the 256 Hermitian Paulis, mu fourth root), plus 0."""
    out = [np.zeros_like(a)]
    for pa in range(16):
        for pb in range(16):
            s = P4.sigma(pa, pb, a)
            for mu in ROOTS:
                out.append(mu * s)
    return dedupe_rows(D4, np.array(out))

def keyset(M):
    codes, ok, zero = D4.normalize_codes(M)
    hi, lo = encode_codes(codes)
    nz = np.abs(M) > TOL
    first = np.argmax(nz, axis=1)
    piv = M[np.arange(len(M)), first]
    return {(int(h), int(l), round(p.real, 6), round(p.imag, 6), bool(z))
            for h, l, p, z in zip(hi, lo, piv, zero)}

D5 = StabDict(5); R5 = Rank3(5, D5)
found = 0; checked = 0
for key, (a1, a2, a3) in uniq.items():
    M1, M2, M3 = lifts(a1), lifts(a2), lifts(a3)
    K3 = keyset(M3)
    res = v1[None, None, :] - M1[:, None, :] - M2[None, :, :]
    res = res.reshape(-1, 16)
    codes, ok, zero = D4.normalize_codes(res)
    hi, lo = encode_codes(codes)
    nz = np.abs(res) > TOL
    first = np.argmax(nz, axis=1)
    piv = res[np.arange(len(res)), first]
    checked += len(res)
    for idx in range(len(res)):
        k = (int(hi[idx]), int(lo[idx]), round(piv[idx].real, 6), round(piv[idx].imag, 6),
             bool(zero[idx]))
        if k in K3:
            i1, i2 = divmod(idx, len(M2))
            m1, m2, m3 = M1[i1], M2[i2], res[idx]
            terms = [np.concatenate([a, m]) for a, m in ((a1, m1), (a2, m2), (a3, m3))]
            st = R5.stab_or_zero(np.array(terms))
            psi = np.kron(gvec(3), gvec(2))
            print(f"  slice equation solved: lifted terms stabilizer = {st.tolist()}, "
                  f"sum ok = {np.max(np.abs(sum(terms) - psi)) < 1e-7}")
            if st.all():
                found += 1
print(f"lifts checked: {checked}; decompositions of g_2 (x) g_3 with three terms found: "
      f"{found}  ({time.time() - t0:.1f}s)")
