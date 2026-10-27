# H-word gluing: constructive upper bounds on W_k for k >= 6

Companion to `experiments/hword/` (exact side, k <= 6).  Everything here is
plain Python (numpy, scipy, highspy); run scripts as
`uv run python experiments/hword_glue/<script>.py`.  Heavy runs were done on
the shared Brev box `stabrank-hword` under `~/hword_glue` (at most 12 cores,
`nice -n 10`); the laptop only ran the k <= 5 controls and tiny linear
algebra (k <= 12 vectors, pools of a few hundred words).

Definitions are those of `experiments/hword/README.md`: rays `0 1 + - i j`
(a, b, a+b, a-b, a+ib, a-ib), u = a + w b with w = exp(i pi/4), a word is a
length-k string, W_k is the least number of words whose span contains
u^{(x)k}, and u^{(x)k} = E_k + w O_k with E_k, O_k Gaussian-integer vectors
(two-target Galois form used by all MILPs).

## Headline table

| k | lemma lower bound | best upper bound | method (file in `results/`) | wall |
|---|---|---|---|---|
| 1..5 | k+1 | k+1 | Vandermonde; reproduced by glue + pool ILP from W_1 (`test_pipeline_small.py`) | seconds |
| 6 | 10 | **12** | tensor product V_5 (x) {0,1}; also three structurally different balanced 12-word solutions (below); 12 is **optimal among all decompositions invariant under the cyclic or dihedral group times K_all** (symmetric MILP over all 46656 words, proved: dual bound 12) | 38 s (D_6 x K_all), 1400 s (C_6 x K_all) |
| 7 | 12 | **16** | pool ILP on the 36 words d^3 (x) e^4 (`ilp_blocks_k7_3_4_16w.json`); glue of 12-word solutions never beats 18 | 300 s |
| 8 | 15 | **22** | pool ILP on the 36 words d^4 (x) e^4 (`ilp_k8_file_p2.json`) | 900 s |
| 9 | 18 | 30 | product V_4 (x) V_5 = the 36 words d^4 (x) e^5 (ILP optimal within that pool, 30 = dim Sym^4 (x) Sym^5); cube blocks d^3 e^3 f^3 give 42 with the block-dihedral symmetry | 1 s / 14 s |
| 10 | 22 | 36 | product V_5 (x) V_5 (all 36 words d^5 (x) e^5 are needed: they are a basis of Sym^5 (x) Sym^5) (`ilp_k10_file_p2.json`) | 0 s |
| 11 | 27 | 72 | product (balanced 12-word k=6) (x) V_5 (`product_k11_72w.json`) | - |
| 12 | 33 | 96 | product (16-word k=7) (x) V_5 (`product_k12_96w.json`) | - |

All files named above are in `results/` and pass `check.py` (residual
< 1e-13 for u^{(x)k}, E_k and O_k).  Additional 12-word k = 6 solutions:
`best_k6.json` (V_5 (x) {0,1}), `ilp_k6_classconst.json` (balanced,
class-constant), `sym_k6_shift_rev_Kall.json` and `sym_k6_shift_Kall.json`
(balanced, period 2); cube blocks at k = 9: `sym_k9_periodic_k9_p3_*_42w.json`.

**Ratios** along the best chain: W_7/W_6 <= 16/12 = 1.333, W_8/W_7 <= 22/16 =
1.375, W_9/W_8 <= 30/22 = 1.364, W_10/W_9 <= 36/30 = 1.2 (only because the
products V_4 x V_5 and V_5 x V_5 are the best at k = 9, 10), then 2.0 and
1.33 for the trivial products at k = 11, 12.  Root bounds W_k^{1/k}:
12^{1/6} = 1.513, 16^{1/7} = 1.486, 22^{1/8} = 1.471, 30^{1/9} = 1.459,
36^{1/10} = 1.431 (= 6^{1/5}, the Fekete bound from W_5 = 6).  The
constructions beat the tensor products at k = 7 (16 < 18) and k = 8
(22 < 24), but no bound on rho from them is below 6^{1/5} = 1.431; the best
rigorous upper bound on rho is still the one from W_5.

**Lifting is sterile (proved within pools).**  For every solution S found,
the pool {w (x) d^m : w in S, d a ray} (6|S| words) was solved to optimality
with HiGHS: the optimum is exactly |S| (m+1), i.e. the product S (x) V_m, for
(S, m) = (16-word k=7, 1), (22-word k=8, 1), (16-word, 2), (12-word balanced,
2), (12-word balanced, 3), (12-word period-2, 3), (16-word, 3), (22-word, 2),
(16-word, 4) (k = 8..11; optimal in 18-330 s each; lost with the box, seen in
the logs).  So the gains have to come from new two-block structures, not
from extending old solutions one qubit at a time.

## What was tried, and what works

### Symmetry orbit of a decomposition (`core.py`)

The target u^{(x)k} is fixed up to a phase by K = SX on any subset of qubits
(letters 0<->1, +<->i, -<->j there) and by qubit permutations; the
antiunitary A = (conjugation, then X everywhere) maps u to conj(w) u (letters
0<->1 everywhere); Z on every qubit (letters +<->-, i<->j) maps u^{(x)k} to
the Galois conjugate E_k - w O_k, and since a Q(i)-rational word set spans
u^{(x)k} iff it spans E_k and O_k, this B is also a symmetry of the set of
spanning supports.  Coefficients are always re-fitted from the support, so
the group is implemented purely on letter strings (`core.act`,
`core.orbit_sample`).  Checked at k <= 5 (`test_core.py`).

### Append-and-merge gluing (`glue.py`)

u^{(x)(k+1)} = p D1 (x) d1 + q D2 (x) d2 for any ray pair with u = p d1 + q d2;
a word shared by D1 and D2 merges into w (x) d3 iff c1(w)/c2(w) equals one of
the four merging ratios alpha q / (beta p) (d3 = alpha d1 + beta d2).  The
search runs over all pairs in an orbit-expanded pool and all 30 ordered ray
pairs.  It reproduces W_k = k+1 for k <= 5 from W_1 (control), but from k = 5
on it never beats the tensor product: the Vandermonde orbit has 16 supports
and no shared word ever hits a merging ratio (12 at k = 6), and at k = 7 the
best glue of 12-word solutions (400-support pool including the balanced ones)
is 12 + 12 - 6 = 18 (all six shared words merge or none do, because the
coefficient ratio is constant on a tensor factor).

### Pool MILP (`poolilp.py`, `run_pool_ilp.py`)

Binary per word, Gaussian-rational coefficients split into real/imag parts
for the two targets E_k, O_k, big-M = 8, restriction-lemma cuts
(sum over words avoiding letter p at position j >= L_{k-1}), HiGHS with warm
starts.  The LP relaxation is weak (dual bounds stay at the cut bound), so
the MILP is a *polisher* for pools of <= ~1000 words, not a proof tool; it
rarely improves a warm start on larger pools, and without a warm start its
incumbents on 216-word pools are poor (54 words at k = 9).  Note: the
`A.real` / `eliminate_zeros()` aliasing bug in the sibling's `hword.py`
(a scipy sparse `.real` shares index arrays with the complex matrix) silently
disabled its warm starts; fixed here by building the real/imag blocks from
the dense array.

### Local search (`localsearch.py`, `als.py`, `l1.py`): negative result

Simulated annealing over supports (Hamming-1 swaps, residual objective),
projected alternating least squares (solve the 2n continuous factors of one
position exactly, snap to rays) and reweighted group-L1 basis pursuit over
all 6^k words all fail to find *any* decomposition at k = 5 (n = 6) or k = 6
(n = 12) from random starts (0/8 and 0/4 hits, residuals stuck at 1.1 and
1.0 for target norms 5.7 and 8; L1 returns 10 words at k = 4 where 5 exist).
The spanning supports are needles in a haystack with no gradient toward
them; everything useful below is algebraic/structural.

### Structured pools (`make_pools.py`, `ilp_batch.py`)

* **Class-constant words** (letters of one K-class {0,1}, {+,i} or {-,j} in
  every position, 3 * 2^k words): at k = 6 the MILP finds the balanced
  solution `001111 110000 010101 101010 ++iiii ii++++ +i+i+i i+i+i+ --jjjj
  jj---- -j-j-j j-j-j-` (every letter exactly twice in every column; it is
  the orbit of three words under K on {1,4,6} and K on {2,3,5}).  In the
  "function on the hypercube" picture (words over +i-j are Z_4 characters
  i^{y.z}, 0/1 letters are deltas, the target is w^{|z|}) it is two
  complementary character pairs per parity that reproduce w^s except at four
  points, each patched by one delta word.  The patch count grows with k, and
  class-constant pools give only 20 (k = 7, dihedral) and 24 (k = 8).
* **Periodic words / pure-power blocks**: words d_1^{m_1} ... d_p^{m_p}
  (6^p words).  Two blocks give the best counts found: (3,4): 16 at k = 7,
  (4,4): 22 at k = 8 (dim Sym^4 (x) Sym^4 = 25, so 22 of the 36 product
  vectors suffice), (2,5): 18, (3,5): 24, (4,5): 30 (all optimal in their
  36-word pools).  Three cube blocks (3,3,3) at k = 9: 42 (block-dihedral
  symmetric, optimal under that symmetry).
* **Symmetric ansatz MILP** (`symilp.py`, `sym_batch.py`): restrict to
  decompositions invariant under a subgroup H generated by qubit
  permutations and K-flips; the H-average of a decomposition is a
  decomposition supported on twisted orbit sums, so the MILP has one binary
  per orbit (cost = orbit size).  Over *all* 6^k words this is exact for the
  H-invariant problem: at k = 6, C_6 x K_all (3932 orbits) and D_6 x K_all
  (2182 orbits) both give optimum 12 (proved).  At k = 7 (D_7 x K_all, 10323
  orbits of size 14 and 28) the MILP times out; no 16-word solution can be
  dihedral-symmetric at prime k anyway.

### Substitution test (`subst.py`)

For every identity found, grouping by the letter at each position and
testing Phi(d_s) = lambda_s X_{pi(s)} over all 720 permutations and positions
(linear least squares in the six lambdas): no hit for any solution at any
k (consistent with the sibling's exhaustive k <= 5 result).

## Results that exist only on the box (lost when it became unreachable)

The box `stabrank-hword` became overloaded and ssh-unreachable (another
agent's unpinned BLAS jobs) during the wind-down; the last successful copy
of `~/hword_glue/results/` was at about 07:35 UTC.  Known only from logs
read before that: the 3600 s runs on the 36-word pools confirmed 16 (k=7,
(3,4), dual bound 13 after 1.46M nodes) and 22 (k=8, (4,4), dual bound 18
after 1.40M nodes); the lift optimality results listed above; class-constant
x pure-power pools: 16 at k=7 (cc_3 x pure_4, 144 words) and 25 at k=8
(cc_4 x pure_4, 288 words, no warm start); block pools (2,2,3) 20 and
(1,3,3) 28 at k=7, (2,3,3) 44 at k=8 (time limits, poor incumbents);
periodic (= equal-block) symmetric runs at k=10 (p=5: 106), k=12 (p=3: 114,
p=4: 150, 184).  None of these beats the table.  Jobs still running on the
box when contact was lost (all with time limits <= 40 min): warm-started
k=8 (4,4) and cc_4 x pure_4 ILPs, and the last three lifts of batch B
(22-word x pure_3, 16-word x pure_5, 22-word x pure_4).  The box was not
stopped or deleted.

## Honest assessment

* Counts found: 12, 16, 22, 30, 36, 72, 96 for k = 6..12.  The ratio
  W_{k+1}/W_k along the best known chain is 1.33, 1.375, 1.36, 1.2 (the last
  two only because the products V_4 x V_5 and V_5 x V_5 are still the best
  at k = 9, 10), nowhere near a steady 1.2; the chain is not lemma-tight at
  any k >= 6 (lemma-tightness would need 10, 12, 15, 18, 22).
* Verdict on the growth rate: the constructions are compatible with
  rho close to 6^{1/5} = 1.431 and give no evidence for 1.2; what they show
  is that two-block pure-power structures shave a constant off the product
  bound (dim Sym^a (x) Sym^b minus a few) but do not compound, and that
  one-qubit extensions of any good solution are provably sterile.  Whether
  W_6 is 10, 11 or 12 is untouched by this work: 12 is optimal among all
  cyclic/dihedral-symmetric decompositions, and every heuristic (SA, ALS,
  reweighted L1, gluing, lift pools) found nothing below 12.
* The gains over products (18 -> 16, 24 -> 22) come from two-block
  pure-power pools and are of the "dimension of Sym^a (x) Sym^b minus a few"
  kind; three-block pools are worse than products so far.  Nothing suggests
  polynomial growth; the data are consistent with rho between 6/5 and
  6^{1/5} with the constructions much closer to 1.43.
* Everything that was proved optimal is optimal only within a pool or a
  symmetry class; the only rigorous facts about W_6, W_7 remain the sibling's
  W_6 >= 10 and the products.

## Files

* `core.py` rays, targets, fitting, symmetry group, ray relations, JSON.
* `glue.py` gluing; `poolilp.py` MILP; `localsearch.py`, `als.py`, `l1.py`
  heuristics (negative); `symilp.py`, `sym_batch.py` symmetric ansatz;
  `run_level.py` level driver (orbit pool -> glue -> MILP); `run_pool_ilp.py`,
  `ilp_batch.py`, `make_pools.py`, `periodic.py`, `block_ansatz.py`,
  `tensor_warm.py`, `pooltool.py` structured pools and warm starts;
  `lift_sym.py` Vandermonde lift with symmetric remainder (none);
  `subst.py` substitution test; `check.py` independent checker
  (`uv run python experiments/hword_glue/check.py results/*.json`);
  `box_launch.py` detached launcher used on the box.
* `results/` all JSON outputs; `results/best_k*.json` and the named
  solution files are verified to 1e-10 by `check.py`.
