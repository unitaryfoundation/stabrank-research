"""Two-block check of the restriction argument.  H = S_a x S_b acting on m = a+b qubits; an H-invariant stabilizer state is a
function F(wA, wB).  Restriction lemma: for every fixed x_B the slice wA -> F(wA, |x_B|) is 0 or one of the 18 S_a-symmetric
stabilizer rays (restricting a stabilizer state to a subcube gives a stabilizer state or 0, and S_a-invariance survives).
So the complete dictionary is found among {slices in the 19-set, relative phases in i^Z}, filtered by the stabilizer test.
Then: is T^m / cat_m in the span of the H-invariant stabilizer states?
usage (from stabrank/): uv run python ../attacks/round15-symmetric/blocks.py"""
import sys, os, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import symstab_lib as SL
t0 = time.time(); w8 = np.exp(1j * np.pi / 4)

def dictionary(a, b):
    m = a + b; Da = SL.classify(a) if a >= 1 else []
    sl = [np.zeros(a + 1, complex)] + [np.array(f) for f in Da]
    xs = np.arange(1 << m); wA = np.array([bin(x >> b).count('1') for x in xs]); wB = np.array([bin(x & ((1 << b) - 1)).count('1') for x in xs])
    out = {}
    for choice in itertools.product(range(len(sl)), repeat=b + 1):
        if all(c == 0 for c in choice): continue
        nzs = [j for j in range(b + 1) if choice[j]]
        for ph in itertools.product(range(4), repeat=len(nzs) - 1):
            F = np.zeros((a + 1, b + 1), complex)
            for t, j in enumerate(nzs): F[:, j] = sl[choice[j]] * (1j ** (ph[t - 1] if t else 0))
            psi = F[wA, wB]; n = int((np.abs(psi) > 0.5).sum())
            if n & (n - 1): continue
            if SL.is_stabilizer(psi, m):
                nz = F[np.abs(F) > 0.5][0]; out[np.round(F / nz, 6).tobytes()] = F / nz
    return list(out.values())

for a, b in [(3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (3, 2), (4, 2), (5, 2), (6, 2), (3, 3), (4, 3)]:
    m = a + b; D = dictionary(a, b); A = np.array([F.ravel() for F in D]).T
    WA, WB = np.meshgrid(np.arange(a + 1), np.arange(b + 1), indexing='ij'); W = WA + WB
    res = {}
    for name, tgt in (('T', w8 ** W), ('cat', np.where(W % 2 == 0, 1j ** (W // 2), 0))):
        t = tgt.ravel().astype(complex); c = np.linalg.lstsq(A, t, rcond=None)[0]; res[name] = np.linalg.norm(A @ c - t) < 1e-9
    print(f'H = S_{a} x S_{b} (m={m}): {len(D)} invariant stabilizer rays, span dim {np.linalg.matrix_rank(A)} of {(a+1)*(b+1)};  T^{m} in span: {res["T"]};  cat_{m} in span: {res["cat"]}   ({time.time()-t0:.0f}s)', flush=True)
