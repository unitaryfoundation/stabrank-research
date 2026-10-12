#!/usr/bin/env python3
"""Round 29 route 02: independent re-checks of one sign chain built by r29_02_chain.build_chain_rec.
  (A) Sigma(V), a_max by r29_02_rays.sigma_amax_rays (closed flats + DFS);
  (B) Sigma(V), a_max by r28_02_exact_support.sigma_amax_support(restrict=True) (all flats inside
      the union of supports, brute-force mu_4 patterns, Fraction nullspaces) -- optional, slow;
  (C) lattice data of the rays of (A) by the referee code r28_06_lattice.lattice_data (Z-lattices
      in the real embedding, independent Smith form): a_max and e_min(V, t) of the chain target t;
  (D) optional dump of the pieces (one line per piece: point:exponent ...) for rebuilding.
Usage: python3 scripts/r29_02_verify.py L seed trial Mcap maxflats m same|free bias fc [r28 0/1] [dumpfile]
"""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_02_chain import build_chain_rec, emin_list
from r29_02_rays import sigma_amax_rays
from r28_06_lattice import lattice_data

L, seed, trial, Mcap, maxflats, m = (int(a) for a in sys.argv[1:7])
same_T, bias, fc = sys.argv[7] == "same", float(sys.argv[8]), int(sys.argv[9])
do_r28 = len(sys.argv) > 10 and sys.argv[10] == "1"
dump = sys.argv[11] if len(sys.argv) > 11 else None
rng = random.Random(seed)
ch = None
for tr in range(trial + 1):
    ch = build_chain_rec(L, rng, m=m, maxflats=maxflats, same_T=same_T, bias=bias,
                         force_codim=(fc if fc else None))
assert ch is not None, "trial did not produce a chain"
S = ch["states"]
M = len(S)
print("chain: levels %d m %d n %d M %d structure %s" % (L + 1, m, ch["n"], M, ch["info"]), flush=True)
mult = int(sum((s >= 0).astype(int) for s in S).max())
vals = {0: 1, 1: 1j, 2: -1, 3: -1j}
t = sum(c * np.array([vals[int(k)] if k >= 0 else 0 for k in s]) for s, c in zip(S, ch["coeffs"]))
tint = np.round(t.real).astype(int)
print("multiplicity %d; target integral %s, |supp t| %d, values %s" %
      (mult, bool(np.allclose(t, tint) and np.allclose(t.imag, 0)), int((tint != 0).sum()),
       sorted(set(tint[tint != 0].tolist()))), flush=True)
t0 = time.time()
rej = []
A = sigma_amax_rays(S, return_sigma=True, rejected=rej)
from r28_06_sigma import is_flat, clifford_exponent
nbad = sum(1 for sp, zv in rej if is_flat(sorted(sp)) and clifford_exponent(sorted(sp), zv))
code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
nok = 0
for col in A["sigma"]:
    sp = [x for x in range(len(A["atom"])) if col[A["atom"][x]] != (0, 0)]
    zv = {x: code[col[A["atom"][x]]] for x in sp}
    nok += bool(is_flat(sp) and clifford_exponent(sp, zv))
print("(A') mu_4 atom-constant vectors of V_F rejected by is_stabilizer: %d; accepted by the referee's "
      "Clifford test: %d; rays re-accepted by the referee's test: %d of %d" %
      (len(rej), nbad, nok, A["nsigma"]), flush=True)
tdict = {x: int(tint[x]) for x in range(len(tint)) if tint[x]}
print("(A) rays: |Sigma|=%d exps=%s a_max=%s exps_B=%s stats=%s  e_min(t)=%s  %.1fs" %
      (A["nsigma"], A["exps"], A["amax"], A["exps_B"], A["stats"], emin_list(A, [tdict]),
       time.time() - t0), flush=True)
atom = A["atom"]
K = len(A["sigma"][0])
gens = [np.array([complex(*e) for e in col]) for col in A["sigma"]]
tat = np.zeros(K, dtype=np.complex128)
for x, v in tdict.items():
    tat[atom[x]] = v
t0 = time.time()
C = lattice_data(gens, [tat])
print("(C) referee lattice on the rays of (A): %s  %.1fs" % (C, time.time() - t0), flush=True)
if do_r28:
    from r28_02_exact_support import sigma_amax_support
    t0 = time.time()
    B = sigma_amax_support(S, restrict=True)
    print("(B) r28 support enumeration: |Sigma|=%d exps=%s a_max=%s flats=%d  %.1fs" %
          (B["nsigma"], B["exps"], B["amax"], B["nflats_checked"], time.time() - t0), flush=True)
    print("(A) == (B):", B["nsigma"] == A["nsigma"] and B["exps"] == A["exps"], flush=True)
if len(sys.argv) > 10 and sys.argv[10] == "2":
    # (E) fully independent referee pipeline of round 28 route 06 (all flats of F_2^n inside U;
    # feasible for n <= 8): Sigma(V) and lattice data straight from the pieces
    from r28_06_sigma import analyse
    t0 = time.time()
    E = analyse(S, coeffs=ch["coeffs"], verbose=True)
    print("(E) referee sigma_of + lattice_data: |Sigma|=%d a_max=%s e_min(t)=%s z2=%s  %.1fs" %
          (len(E["sigma"]), E["a_max"], E["e_min"], E["z2_invariants"], time.time() - t0), flush=True)
if dump:
    with open(dump, "w") as f:
        f.write("# r29_02_verify.py %s\n" % " ".join(sys.argv[1:10]))
        f.write("# n %d M %d; one line per piece: coefficient then point:exponent (value i^exponent)\n" % (ch["n"], M))
        for s, c in zip(S, ch["coeffs"]):
            f.write("%r %s\n" % (c, " ".join("%d:%d" % (x, s[x]) for x in range(len(s)) if s[x] >= 0)))
    print("dumped to", dump)
