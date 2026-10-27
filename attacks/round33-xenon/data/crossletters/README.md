# Cross letters in the block dictionaries V_4 (x) V_4 and Sym^5 (x) Sym^5

Question (2026-10-15/16). The product-word decompositions of |H>^8 in
V_4 (x) V_4 and of |H>^10 in Sym^5 (x) Sym^5 stop at 15 and 18 words, and a
monomial-projection argument says no product-word decomposition can beat
3^k words on k blocks. Do the subspaces V_4 (x) V_4 (16-dim, 8 qubits) and
Sym^5 (x) Sym^5 (36-dim, 10 qubits) contain stabilizer states that are not
products across the two blocks, and does the enlarged letter set give a
smaller decomposition? Targets: chi(H^8) <= 8, chi(H^10) <= 15, anything
below the board's 12 / 18.

Answer in one line: the census finds 24 cross letters in V_4 (x) V_4 (useless:
the rank over the 88 letters is 15, proved) and 216 in Sym^5 (x) Sym^5
(rank(E_10) = rank(O_10) = 9, proved, with unique and disjoint supports, so
the joint decompositions found have 18 letters); over all 540 invariant
states of Sym^4 (x) Sym^4 the best joint decomposition found has 13 letters
(beats the 15 of product words, not the board's 12), with 13 proved optimal
over the 108 letters that any optimal E- or O-support uses.

Everything here is under `experiments/crossletters/`; nothing in `bounds/`,
`wiki/`, `research/`, `certs/`, or `docs/` was touched. Scripts run from the
repository root with `uv run --extra challenge python experiments/crossletters/<script>`.

## Method

**Census (`census.py`).** Every vector of Sym^{n1} (x) Sym^{n2} is invariant
under G = S_{n1} x S_{n2}, so a stabilizer state in a dictionary subspace is a
G-invariant stabilizer state. A stabilizer state is i^{phi(y)} on an affine
flat x0 + yW of F_2^n with phi(y) = l.y + 2q(y) mod 4. The flat is
G-invariant iff W is a G-invariant subspace and g x0 - x0 in W for every
generator g (adjacent transpositions inside each block); the invariant
subspaces come from closing {0} under "add the G-orbit of a vector" as in
`research/constructions/cyclic_symmetric.py`. On an invariant flat each g
acts on y by an affine map T_g, and the state is invariant up to the phase
i^{c_g} iff phi(T_g y) = phi(y) + c_g. Mod 2 this pins the odd part l0 of l
(checked over all 2^k candidates); for each surviving l0 the rest of the
form is an F_2 quadratic polynomial psi with phi = l0.y + 2 psi, and the
invariance is an F_2-linear system in the coefficients of psi (and the even
parts of the c_g), solved by Gaussian elimination and enumerated over its
null space. Every state is confirmed by `to_witness.term_from_vector`, the
repository's exact stabilizer test, then flagged: exactly invariant
(c_g = 0, i.e. inside Sym (x) Sym), inside the dictionary subspace
(projection onto an orthonormal basis of V_4 (x) V_4, resp. Sym^5 (x) Sym^5),
and product (rank-one reshape across the blocks). Cross-checks: the 64
(resp. 324) product letters are found and flagged; every nonzero parity
projection (I +/- Z^n)/2 of a product letter that is a stabilizer state is
found.

**Galois split.** With w = e^{i pi/4}, |H>^n = E_n + w O_n where
E_n = sum_{|x| even} i^{|x|/2} |x> and O_n = sum_{|x| odd} i^{(|x|-1)/2} |x>
are Gaussian-integer vectors, as are all letters. The automorphism w -> -w
of Q(i, sqrt 2) over Q(i) fixes every letter, so span(L) contains |H>^n iff
it contains both E_n and O_n.

**Joint rank MILP (`rank_ilp.py`).** Binary z_j per letter, two complex
coefficient vectors (real and imaginary parts bounded by M z_j, M = 16),
equalities on a maximal set of linearly independent coordinate rows of
[L | E_n | O_n] (pivoted QR), minimize sum z_j; HiGHS via
`scipy.optimize.milp`, `mip_rel_gap = 0`. "optimal" is a proof of minimality
over the letter set; otherwise the incumbent and the dual bound are
reported. Every support is checked numerically on all 2^n coordinates and
re-fitted exactly with `verify_challenge/fit_coeffs.fit` after mapping to
the repository frame: the repository's `qubit_H` state is
cos(pi/8)|0> + sin(pi/8)|1>, and C = S H maps (|0> + w|1>)/sqrt 2 to
e^{i pi/8} times it, so C is applied to every qubit of every letter (C is
Clifford, so the letters stay stabilizer states). This MILP closes for
<= ~100 letters and is hopeless beyond (see the table).

**E/O ranks and support enumeration (`eo_enum.py`).** The single-target
MILPs (E_n alone, O_n alone) close in minutes even at 540 letters. Since the
joint rank can only fall below rank(E) + rank(O) through letters shared by
an E-support and an O-support, every optimal (and, with `--slack`,
near-optimal) support is enumerated: each solve yields one support, its
orbit under the set-preserving symmetries (block swap, Z^{(x)n},
S^{(x)n} composed with complex conjugation, K = SX on a whole block; each
maps E_n to a multiple of E_n or of O_n, and at n = 10 K on one block swaps
the two classes) is recorded and excluded by no-good cuts
sum_{j in S} z_j <= |S| - 1, and the loop ends when the MILP becomes
infeasible (then the enumeration is complete) or at a cap/budget.

**Overlap search and restricted joint MILP (`joint.py`).** For every pair
(S_E, S_O) the union spans |H>^n; min |S_E cup S_O| is an upper bound on
the joint rank, re-fitted exactly. The joint MILP is then run restricted to
the letters occurring in any enumerated support (a far smaller instance).

**Enlargements (`enlarge.py`).** K = S X = [[0, 1], [i, 0]] has
K |T> = w |T>, so K_A(L) for any subset A of qubits is another letter set
whose span contains the target; `--closure K` takes the union over all 2^n
subsets A (`--k-subsets blocks` restricts A to unions of whole blocks,
`maxweight:W` to |A| <= W). `--closure P` takes the union over the
C(n-1, n/2-1) block partitions of the qubits (the S_n-closure). Sets are
deduped by projective fingerprint.

**Compute.** The 8-qubit census and its sanity checks ran on the laptop
(M-series, 11 cores). Everything else ran on the Brev box
`stabrank-crossletters` (GCP n2d-standard-32, 32 vCPU, 128 GB), set up by
`box/setup.sh`. The first wave (`box/run_all.sh`: both censuses, the
enlargements, 14 joint MILPs with a 4 h limit each) crashed the box (out of
resources, 26 oversubscribed HiGHS processes); after a restart the second
wave ran through `box/queue.py` (at most 10 niced solvers pinned to CPUs
0-19, the box being shared with a sibling study) with `box/jobs_eo.txt`,
`jobs_joint.txt`, `jobs_eo2.txt`, `jobs_final.txt`, and was stopped after a
one-hour wind-down cap. Wall times below are box times.

## Census

| n | dict dim | inv. subspaces | inv. flats | invariant states | exactly invariant | products | in dict | dict products | cross letters | cross by k | parity proj. stab. | time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 16 | 20 | 44 | 540 | 540 | 324 | 88 | 64 | 24 | {7: 8, 8: 16} | 112 | 1.5 (laptop) |
| 10 | 36 | 20 | 44 | 540 | 540 | 324 | 540 | 324 | 216 | {1: 8, 2: 16, 5: 32, 6: 64, 9: 32, 10: 64} | 612 | 5 (laptop) |

Both cases have exactly 540 G-invariant stabilizer states, all of them
exactly invariant (no state is invariant only up to the sign character: for
four or five qubits the sign representation of S_m does not occur in
(C^2)^{(x)m}), and 540 = 18^2: the S_m-invariant stabilizer states of a
4- or 5-qubit block are the 18 states w_0, w_m, w_0 + eta w_m, E_+, O_+,
E_+ + eta O_+, E_-, O_-, E_- + eta O_- (eta in {1, -1, i, -i}), and the
other 216 states of Sym (x) Sym are genuine cross letters.

*n = 8, V_4 (x) V_4.* 88 of the 540 lie in the 16-dim dictionary subspace:
the 64 products and 24 cross letters on three flats (`describe.py --case 8`):

- 16 of full support (k = 8): Q has every cross-block pair (the complete
  bipartite coupling K_{4,4}, i.e. prod_{i in B1, j in B2} CZ_ij) plus all,
  one, or none of the within-block pairs, and l constant on each block.
- 4 on the even-parity code (k = 7, x0 = 0) and 4 on the odd coset
  (x0 = 00000001), again with the complete cross-block coupling.

So every cross letter of V_4 (x) V_4 is a product of block letters dressed by
the all-pairs cross CZ, possibly parity-projected. All 112 nonzero
stabilizer parity projections of product letters lie in the dictionary.

*n = 10, Sym^5 (x) Sym^5.* The dictionary is the whole invariant subspace, so
all 540 states are letters: 324 products and 216 cross letters on 12 flats,
including entangled low-dimensional ones: the line {0^10, 1^10} and its
coset (4 + 4 letters), the plane spanned by 1^5 0^5 and 0^5 1^5 (16 letters),
k = 5 and k = 6 flats mixing a block's full space with the other block's
repetition or parity code (8 + 8 + 8 + 8 + 32 + 32), the even and odd parity
codes (16 + 16), and full support (64).

## Ranks

Joint MILP (`rank_ilp.py`, `results/rank_*.json`), M = 16, 4 h limit:

| n | letter set | L | rank(H) | status | dual bound | exact re-fit | rank(E) | rank(O) | wall (s) |
|---|---|---|---|---|---|---|---|---|---|
| 8 | products of V_4 letters | 64 | **15** | optimal (proved) | 15 | PASS | 8 (proved) | 8 (proved) | 43 |
| 8 | V_4 (x) V_4 incl. 24 cross letters | 88 | **15** | optimal (proved) | 15 | PASS | 8 (proved) | 7 (proved) | 191 |
| 8 | all 540 of Sym^4 (x) Sym^4 | 540 | 21 (incumbent) | time limit | 9 | PASS | 7 (proved, 208 s) | 6 (proved, 341 s) | 20219 |
| 8 | K on whole blocks of V_4 (x) V_4 | 292 | 16 (incumbent) | time limit | 10 | PASS | 8 (proved) | 6 (proved) | 19853 |
| 8 | all K_A images of V_4 (x) V_4 | 18688 | none | time limit, no incumbent | - | - | - | - | 19829 |
| 8 | partitions x block-K of V_4 (x) V_4 | 11172 | none | time limit, no incumbent | - | - | - | - | 20215 |
| 8 | all K_A images of the 540 | 34560 | none | time limit, no incumbent | - | - | - | - | 20204 |
| 8 | 35 partitions of the 540 | 18288 | none | time limit, no incumbent | - | - | - | - | 20202 |
| 8 | 35 partitions of V_4 (x) V_4 | 2876 | none | lost in the box crash | - | - | - | - | - |
| 10 | products of Sym^5 letters | 324 | none | lost in the box crash | - | - | 18 (proved, 115 s) | 18 (proved, 103 s) | - |
| 10 | all 540 of Sym^5 (x) Sym^5 | 540 | none | lost in the box crash | - | - | **9** (proved, 47 s) | **9** (proved, 34 s) | - |
| 10 | K_A, abs(A) <= 1, of the 540 | 5940 | none | lost in the box crash | - | - | - | - | - |
| 10 | K_A, abs(A) <= 2, of the 540 | 30240 | none | time limit, no incumbent | - | - | - | - | 19749 |
| 10 | 126 partitions of the 540 | 65790 | none | time limit, no incumbent | - | - | - | - | 20602 |

The large sets are inconclusive: the big-M formulation never even produced
an incumbent there. The E/O columns come from `eo_enum.py`
(`results/eo_<n>_<set>_<target>_s<slack>.json`, each with every support
found; the n = 8 dict and K-block E/O values from `rank_ilp.py`).

Support enumeration (`eo_enum.py`; "complete" means the no-good-cut loop
ended with an infeasible MILP, i.e. the list is exhaustive):

| n | letter set | target | rank | optimal supports | orbits | complete | near-optimal supports found (size: count) |
|---|---|---|---|---|---|---|---|
| 8 | V_4 (x) V_4 (88) | E | 8 | 15 | 15 | yes | - |
| 8 | V_4 (x) V_4 (88) | O | 7 | 1 | 1 | yes | - |
| 8 | Sym^4 (x) Sym^4 (540) | E | 7 | **124** | 14 | yes | slack 1: 8 found (budget), slack 2: 16 found (budget) |
| 8 | Sym^4 (x) Sym^4 (540) | O | 6 | **2** | 1 | yes | slack 1: 2 + 152 of size 7 (stopped at wind-down); slack 2: 2 + 56 of size 7 |
| 10 | products (324) | E | 18 | >= 104 | >= 13 | stopped | - |
| 10 | products (324) | O | 18 | >= 128 | >= 16 | stopped | - |
| 10 | Sym^5 (x) Sym^5 (540) | E | 9 | **1** | 1 | yes | slack 1: 1 + 184 of size 10 (stopped) |
| 10 | Sym^5 (x) Sym^5 (540) | O | 9 | **1** | 1 | yes | slack 1: 1 + 158 of size 10 (stopped) |

Overlap search and restricted joint MILP (`joint.py`, logs
`results/joint_*.log`, `results/jointf_*.log`, JSON `results/joint_*.json`):

| n | letter set | E-supports x O-supports | best union | union histogram | exact re-fit | restricted joint MILP |
|---|---|---|---|---|---|---|
| 8 | V_4 (x) V_4 | 15 x 1 (all optimal) | 15 | {15: 15} | PASS | 15 proved over the 22 letters used (0.1 s) |
| 8 | Sym^4 (x) Sym^4 | 124 x 2 (all optimal) | **13** | {13: 248} | PASS | **13 proved** over the 108 letters used (1685 s) |
| 8 | Sym^4 (x) Sym^4 | 124 optimal E x 154 O of size 6-7 | 13 | {13: 440, 14: 18656} | PASS | incumbent 18, bound 9 over the 250 letters used (900 s limit) |
| 8 | Sym^4 (x) Sym^4 | 16 E of size 7 x 58 O of size 6-7 (slack 2 files) | 13 | {13: 32, 14: 896} | PASS | not run |
| 10 | Sym^5 (x) Sym^5 | 1 x 1 (optimal) | 18 | {18: 1} | PASS | 18 proved over the 18 letters used |
| 10 | Sym^5 (x) Sym^5 | 185 E of size 9-10 x 159 O of size 9-10 | 18 | {18: 1, 19: 762, 20: 28652} | PASS | killed at the wind-down (320 letters) |

Comparison points: product words 15 (n = 8) and 18 (n = 10); the monomial
projection bound 9 for product words; the board 12 (n = 8) and 18 (n = 10);
the goals 8 (exponent 0.375) and 15 (exponent 0.3907).

What this says. At n = 8 the 24 cross letters of V_4 (x) V_4 change nothing
(rank 15 proved with or without them; the optimal E- and O-supports are
disjoint, 8 + 7 = 15). Over all 540 invariant states the optimal supports
(7 and 6) are again always disjoint: 13 = 7 + 6, 13 is proved optimal over
the 108 letters any optimal support uses, and no near-optimal O-support of
size 7 overlaps an optimal E-support by more than one letter (unions 13 or
14), so nothing below 13 appeared; the true joint rank over the 540 letters
is between 9 (dual bound) and 13. At n = 10 the optimal E_10- and
O_10-supports over Sym^5 (x) Sym^5 are unique and consist entirely of cross
letters: E_10 is a |cat_10>-type decomposition with the i-twisted GHZ line
|0^10> + i|1^10>, four letters on the k = 5 flats mixing one block's parity
code with the other block's repetition line, and four on the parity codes.
This reproduces chi(cat_10) <= 9 (QPG) and shows 9 is optimal within these
letters; the O_10 support is its image under K on one block. The two are
disjoint and the size-10 supports never overlap enough, so the joint rank
over the 540 letters stays at 18 in this search (the proof that 18 is
optimal over the 540 would need the joint MILP, which did not close). No
witness beats the board, so nothing was exported (`witnesses/` is empty).

## Best decompositions found

Indices refer to the `states` list of `results/census_<n>.json`; the vectors
are rebuilt by `rank_ilp.term_to_vector` from each entry's `term`, and the
exact coefficients in the repository frame by `rank_ilp.exact_check`.

n = 8, 13 letters of Sym^4 (x) Sym^4 (`results/joint_8_sym.json`,
`exact[0]`; exact re-fit PASS):

```json
{"n": 8, "set": "sym", "rank": 13,
 "census_indices": [23, 61, 71, 137, 138, 153, 154, 348, 349, 354, 355, 364, 367],
 "letters": ["k1:00000000:3", "k3:00000000:2,2,2", "k3:00001111:2,2,2",
             "O- (x) S_i", "k4:00010000:0,0,0,3", "S_i (x) O-", "k4:00000001:3,0,0,0",
             "k7:00000000:0,0,0,0,0,0,0", "k7:00000000:0,0,0,0,2,2,2",
             "k7:00000000:2,2,2,2,0,0,0", "k7:00000000:2,2,2,2,2,2,2",
             "k7:00000001:0,0,0,0,0,0,0", "k7:00000001:0,0,0,0,0,0,0"]}
```

(E_8-support: the first three and the four k = 7 letters at x0 = 0;
O_8-support: the two products O- (x) S_i, S_i (x) O-, the two k = 4 letters
and the two odd-parity k = 7 letters. Names are `k<k>:<x0>:<l>` and are not
unique; the indices are.)

n = 10, 18 letters of Sym^5 (x) Sym^5 (`results/joint_10_dict.json`; the
unique optimal E_10-support is the first nine indices, the unique optimal
O_10-support the last nine; exact re-fit PASS):

```json
{"n": 10, "set": "dict", "rank": 18,
 "census_indices": [22, 109, 110, 157, 158, 356, 359, 361, 362,
                    24, 121, 122, 169, 170, 364, 367, 369, 370]}
```

n = 8, 15 letters of V_4 (x) V_4 with exact witness terms and coefficients:
`results/rank_8_dict.json`, key `H.witness` (and the product-only version
in `results/rank_8_products.json`).

## Verification

`export_witness.py results/rank_8_dict.json --set dict` writes the 15-term
decomposition in the `bounds/` schema under `witnesses/`, and
`joint.py --threshold R` exports any union below R the same way; such a file
is checked in exact arithmetic with

    uv run --extra challenge python verify_challenge/stabrank_verify.py experiments/crossletters/witnesses/<file>.json

Nothing below the board was found, so no file was exported.

## Files

| file | role |
|---|---|
| `census.py` | invariant flats, invariant Z_4 phase forms, dictionary and product flags, cross-checks; writes `results/census_<n>.json` |
| `describe.py` | cross letters grouped by support flat with their (l, Q) pattern |
| `rank_ilp.py` | joint Galois-split MILP, numeric guard, exact re-fit in the repository frame; `--set` census subsets or `--letters` an npz |
| `eo_enum.py` | E-only / O-only rank and exhaustive support enumeration with symmetry orbits and no-good cuts |
| `joint.py` | overlap search over enumerated supports, exact re-fit, restricted joint MILP, witness export |
| `enlarge.py` | K_A and block-partition closures, written as npz letter sets |
| `export_witness.py` | one exact decomposition from a `rank_*.json` into the `bounds/` schema under `witnesses/` |
| `summarize.py` | `results/summary.md` / `summary.json` from every `rank_*.json` |
| `poll.py` | laptop-side status poll of the box |
| `box/` | Brev box setup, job lists and queue, launch/status/kill scripts, result packing |
| `results/` | census JSON, MILP results and logs, enumerations (`eo_*.json`), overlap results (`joint_*`); npz letter sets are regenerated, not committed |
