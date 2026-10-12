"""Round 30 route 07: the finite test of S1623 at (7,2) (depth 3, I_1 empty, common odd part).

S1623 leaves one shape: an even top pair on a flat A with common odd part H (A, a hyperplane
coset of A, or empty), three level-2 terms (A_k, H_k), and
    delta-bar = 1_A + sum_k (1_{H cap A_k} + 1_{A_k minus H_k}),  sum_k 1_{A_k} = 1_G,
G = A minus (Q_1 xor Q_2) a quadric of A.  Since sum_k 1_{H cap A_k} = 1_H 1_G and
1_{A_k minus H_k} = 1_{A_k} + 1_{H_k}, this is delta-bar + 1_A + 1_{G minus H} = sum_k 1_{H_k}
with G minus H a quadric of the flat A' = A minus H.  Necessary condition tested here:
    delta-bar + 1_A  in  Quad(A') + {sum of <= 3 flats},
for every flat A up to S_7 (117 orbit representatives) and every A' in {A, empty} and every
hyperplane coset A' of A.  Exhaustive k-flat search of scripts/r29_42_ref.py (no pivot, no
prune; every witness re-checked unreduced).
usage: python3 r30_07_s1623.py PART NPARTS
"""
import sys
import time
import numpy as np

PART, NPART = int(sys.argv[1]), int(sys.argv[2])
sys.argv = [sys.argv[0], "none", "7"]
sys.path.insert(0, "scripts")
import r29_42_ref as R  # noqa: E402

def solve3(tau, Wvecs, Ap):
    """Is tau + (sum of <= 3 flats) in span(Wvecs) (Wvecs supported on Ap)?  Pivot: off Ap
    the three flats must sum to tau, so if tau has a point p outside Ap some flat contains p."""
    out = tau & ~Ap & ((1 << 64) - 1)
    if out == 0:
        return R.solve(tau, Wvecs, 3)[0]
    p = (out & -out).bit_length() - 1
    B = R.basis_of(Wvecs)
    Rd = R.redA(R.FLA, B)
    U = np.unique(np.append(Rd, np.uint64(0)))
    t = np.uint64(R.red1(tau, B))
    for j in np.nonzero((R.FLA >> np.uint64(p)) & np.uint64(1))[0]:
        X = t ^ Rd[j] ^ U
        ix = np.searchsorted(U, X)
        ix[ix >= len(U)] = 0
        hit = np.nonzero(U[ix] == X)[0]
        if len(hit):
            u2 = U[hit[0]]
            u3 = t ^ Rd[j] ^ u2
            f2 = 0 if u2 == 0 else R.FL[int(np.nonzero(Rd == u2)[0][0])]
            f3 = 0 if u3 == 0 else R.FL[int(np.nonzero(Rd == u3)[0][0])]
            wit = [R.FL[j], f2, f3]
            assert R.in_span(tau ^ wit[0] ^ f2 ^ f3, Wvecs)
            return wit
    return None


reps, size = R.orbits(range(len(R.FL)), [R.TRANS, R.CYCLE])
print(f"flats {len(R.FL)}, orbit reps {len(reps)}", flush=True)
if PART < 0:
    # positive control: plant tau = 1_A + (quadric of a hyperplane coset A') + two flats
    A = (1 << 64) - 1                              # A = E
    Ap = sum(1 << y for y in range(64) if not (y & 1))
    quadric = sum(1 << y for y in range(64) if not (y & 1) and ((y >> 1) & (y >> 2) & 1))
    f1, f2 = R.FL[5000], R.FL[17000]
    tau = A ^ quadric ^ f1 ^ f2
    wit = solve3(tau ^ A, R.quad(Ap), Ap)
    print("control (planted, expect a witness):", wit is not None, wit, flush=True)
    for (Aq, Apq) in ((R.FL[100], 0), (R.FL[20000], R.FL[20000])):
        w1 = solve3(R.G ^ Aq, R.quad(Apq) if Apq else [], Apq)
        w2 = R.solve(R.G ^ Aq, R.quad(Apq) if Apq else [], 3)[0]
        print("pivot vs plain agree:", (w1 is None) == (w2 is None), flush=True)
    wit = solve3(R.G ^ A, R.quad(Ap), Ap)
    print("true target, A=E, A'={y_1=0}: witness", wit, flush=True)
    sys.exit(0)
tot = surv = 0
t0 = time.time()
for ir, r in enumerate(reps):
    if ir % NPART != PART:
        continue
    A = R.FL[r]
    half = R.pc(A) // 2
    subs = [A, 0]
    if half >= 1:
        sel = ((R.FLA & np.uint64(~A & ((1 << 64) - 1))) == 0)
        for j in np.nonzero(sel)[0]:
            if R.pc(R.FL[j]) == half:
                subs.append(R.FL[j])
    for Ap in subs:
        tot += 1
        wit = solve3(R.G ^ A, R.quad(Ap) if Ap else [], Ap)
        if wit is not None:
            surv += 1
            print(f"SURV A={A} A'={Ap} wit={wit}", flush=True)
    print(f"rep {r} |A|={R.pc(A)} A'-choices {len(subs)} total {tot} surv {surv} "
          f"({time.time() - t0:.0f}s)", flush=True)
print(f"DONE s1623 part {PART}/{NPART}: {tot} (A, A') tests, {surv} surviving", flush=True)
