# Product-stabilizer word rank of |H>^{(x)k}

Everything in this directory is self-contained Python (numpy, scipy, HiGHS via
`highspy`; `uv pip install highspy` into the project venv).  Run scripts as
`uv run python experiments/hword/<script>.py`.

## Definitions

Work in C^2 with basis a = |0>, b = |1>, unnormalized vectors throughout.

* The six single-qubit stabilizer rays and their letters:
  `0` = a, `1` = b, `+` = a+b, `-` = a-b, `i` = a+ib, `j` = a-ib
  (slopes 0, inf, 1, -1, i, -i).
* Target u = a + w b with w = exp(i pi/4); u^{(x)k} = u (x) ... (x) u.
* A word is a product state d_1 (x) ... (x) d_k, written as a length-k
  string over `01+-ij`.  There are 6^k words.
* W_k = minimum number of words whose C-span contains u^{(x)k}.
* Galois split: u^{(x)k} = E_k + w O_k with E_k = sum_{|x| even} i^{|x|/2}|x>,
  O_k = sum_{|x| odd} i^{(|x|-1)/2}|x>.  Words have entries in {0,+-1,+-i} and
  {1, w} is a Q(i)-basis of Q(w), so a word set spans u^{(x)k} over C iff it
  spans both E_k and O_k over Q(i).  All MILPs use this two-target form.
* Symmetries used for canonical forms: per-qubit SX (swaps 0<->1, +<->i,
  -<->j, maps u to w u), qubit permutations, and the global antiunitary
  S o conj (fixes 0, 1, swaps +<->i, -<->j on every qubit).  The group on k
  qubits has order 2^{k+1} k!.

## The restriction lemma (the source of every lower bound here)

If u^{(x)k} = sum_{s in S} c_s word_s and the letter p occurs n_p times in
position j, apply on qubit j the functional f with f(d_p) = 0, f(u) = 1.
Every word with letter p in position j dies, the others survive with
nonzero factors, and the result is a word expansion of u^{(x)(k-1)} with
|S| - n_p words.  Hence for every position and letter

    n_p  <=  |S| - W_{k-1}.

Taking the most frequent letter (n_p >= ceil(|S|/6)):

    W_k - ceil(W_k / 6)  >=  W_{k-1},     i.e.  W_k >= (6/5) W_{k-1},

so rho = lim W_k^{1/k} >= 6/5 = 1.2.  Together with sub-multiplicativity
(W_{a+b} <= W_a W_b, Fekete) rho = inf_k W_k^{1/k}.

Consequences used below:

* W_k >= k+1 for all k (W_1 = 2 and W_k >= W_{k-1} + 1), so the Vandermonde
  construction is optimal for k <= 5: **W_k = k+1 for k = 1..5**.
* A minimal solution with k+1 words (k <= 5) has n_p <= 1 everywhere: every
  column is a set of k+1 distinct letters ("Latin" solutions).  Killing any
  word of a Latin solution leaves a Latin solution of the next smaller size,
  so all of them can be enumerated bottom-up (`latin_search.py`).
* An |S|-word solution for k = 6 has column multiplicities <= |S| - 6, and
  killing a letter of multiplicity |S| - 6 leaves a minimal 5-qubit solution.

## Classification of minimal solutions, k <= 5 (`results/latin_solutions.json`)

| k | W_k | minimal solutions (all) | up to symmetry | examples |
|---|-----|-------------------------|----------------|----------|
| 1 | 2 | 15 | - | any two distinct rays |
| 2 | 3 | 56 | 10 | `++ 00 11`, `+0 0- i1` |
| 3 | 4 | 32 generated from the k=2 reps | 9 | `++0 00- 11j ii1`, `+++ --- 000 111` |
| 4 | 5 | 12 generated | 3 | pure powers of 5 of the 6 rays (three classes) |
| 5 | 6 | 2 generated | **1** | the Vandermonde set `+++++ ----- 00000 11111 iiiii jjjjj` |

(The "generated" counts are the solutions produced from canonical
representatives of the previous size; the canonical counts are complete.)
For k = 5 the Vandermonde solution is the *only* minimal solution up to
symmetry.  All six letters appear in every column, as the lemma demands.

## W_6: exact lower bound 10, best upper bound TBD6

Everything below is exhaustive modulo the symmetry reductions stated.

**No 8-word solution** (`extend_search.py`, `results/k6_solutions.json`).
An 8-word solution has a doubled letter p in column 1; killing it leaves
six distinct tails that must be the Vandermonde set V (unique).  Lifting
each t in V with a first letter l_t != p forces its coefficient
(c_t / f_p(d_{l_t})), so the remainder D = u^{(x)6} - sum is forced, lies in
d_p (x) C^32, and the two p-words must give an exact word expansion of
rank <= 2 of the 5-qubit vector A (D = d_p (x) A).  Rank <= 2 is decided
exactly by the lemma (shared first letter: recurse; different first
letters: kill one and the other tail is a single word).  p in {0,+,-} by
the SX symmetry on qubit 1.  3 x 8100 assignments, no remainder has rank
<= 2.  Independently re-checked on the cloud box by brute force over all
C(7776,2) word pairs for every one of the 24300 remainders:
`results/bruteforce_k6_plus2.json` (TBDBRUTE).

**No 9-word solution** (`search_w6.py`, `pencil.py`).  Column
multiplicities are <= 3.  Three cases:

* (i) a tripled letter in some column: kill it, V remains, +3 extension
  with an exact rank <= 3 decision (`rank3.py`): 3 x 14300 remainders, none.
* (ii) all multiplicities <= 2, killed letter p leaves seven *distinct*
  tails T': T' has a doubled letter in its first column whose removal leaves
  a Latin k=4 solution, so T' is a +2 extension of one of the 3 Latin k=4
  representatives.  There are 60 such T' (20 up to symmetry, all linearly
  independent, `results/t7_sets.json`); lifting them and asking for a rank
  <= 2 remainder gives nothing.
* (iii) two of the words differ only in position 1 (coincident tails):
  then V remains with one word t0 lifted twice; the two lifts only fix
  f_p(e) for their combined coefficient vector e, leaving a pencil
  A_0 - lambda t0 whose rank must be <= 2 for some lambda.  `pencil.py`
  decides this exactly (lambda is pinned by the finitely many 2-word
  expansions containing the tail of t0).  3 x 18120 pencils, none.

Hence **W_6 >= 10, and in particular W_6 = 7 is false** (also W_6 = 8, 9).

Upper bound: W_6 <= W_1 W_5 = 12 (tensor product; `results/decompositions/W_k6.json`).
No better upper bound was found.

**Is W_6 = 10?  Sub-cases of a 10-word solution** (column multiplicities
<= 4; p = a most frequent letter of column 1, n_p in {2, 3, 4}):

| sub-case | reduction | status |
|----------|-----------|--------|
| n_p = 3, seven distinct tails | lift of one of the 20 T' classes + 3 p-words, exact rank <= 3 remainder (`search_w6_10.py`, box, 60 jobs) | TBD10A |
| n_p = 3, two coincident tails | V with a doubled lift + 3 p-words: pencil A_0 - lambda t0 of rank <= 3; necessary filters (pencil rank <= 2 of some kill: 56250 -> 3076; lambda-free kill of t0's letter: -> 126), then the exact pencil rank <= 3 decision of `pencil3.py` on the 126 | **none** (exhaustive) |
| n_p = 4 | V + 4 p-words; remainder A = sum of all six pure powers with nonzero coefficients, needs word rank <= 4 (no exact rank-4 test here).  Necessary filters: some kill has rank <= 3 (46500 -> 6404); two kills with rank <= 2 (no reduction); symmetric relaxation: the image F = sum alpha_t (x + m_t y)^5 must lie in the span of 4 fully split quintics, decided exactly by a 252-column MILP per candidate (`sym_filter.py`) | TBD10B |
| n_p = 2 (every column <= 2) | kill p -> 8-word 5-qubit set U8 -> kill a doubled letter -> 6-word 4-qubit set U6 -> kill a doubled letter -> Latin k=3.  The coincidence-free chain (all kills leave distinct tails, all sets independent) is enumerated bottom-up with forced coefficients: 105 U6 classes, 760 U8 classes (`search_w6_10_np2.py`), then +2 lifts of the U8 classes (`np2_level3.py`, box) | TBD10C; the coincident-tail (pencil) variants and U6 classes whose first column has six distinct letters are **not covered** |

So 10 words are excluded in two of the four sub-cases outright and in the
others modulo the stated gaps; W_6 is open in [10, 12].

## Lower-bound chain and the W_k table

With W_6 >= 10 the lemma gives W_7 >= 12, W_8 >= 15, W_9 >= 18, W_10 >= 22,
W_11 >= 27 (smallest W with W - ceil(W/6) >= previous bound).

| k | words 6^k | lower bound | best upper bound | status | how / wall time |
|---|-----------|-------------|------------------|--------|-----------------|
| 1 | 6 | 2 | 2 | exact | lemma + Vandermonde; MILP optimal 0.0 s |
| 2 | 36 | 3 | 3 | exact | MILP optimal 0.04 s (also exhaustive) |
| 3 | 216 | 4 | 4 | exact | MILP optimal 14.6 s (403 nodes); exhaustive 0.1 s |
| 4 | 1296 | 5 | 5 | exact | lemma + Vandermonde; MILP times out at 100 s with gap (dual bound 5 from the cuts); exhaustive 0.2 s |
| 5 | 7776 | 6 | 6 | exact | lemma + Vandermonde; exhaustive Latin enumeration 0.1 s |
| 6 | 46656 | 10 | 12 (W_1 x W_5) | open in [10, 12] | exhaustive structured searches 2 s / 223 s / 27 s (laptop); full MILP on the box (374k rows, 233k cols, 23.7M nnz, 6 threads): presolve 78 s, then 40 min in the root node with no incumbent (HiGHS ignored the 12-word warm start) and dual bound 0 -- stopped |
| 7 | 279936 | 12 | 18 (W_2 x W_5) | open in [12, 18] | full MILP on the box (2.24M rows, 1.40M cols, 201M nnz): root LP not finished after 40 min -- stopped |
| 8 | 1679616 | 15 | 24 (W_3 x W_5) | open in [15, 24] | MILP not attempted (10M columns); bounds from the lemma and tensor products |

The full MILP (binary z_w, split complex coefficients bounded by M = 8,
restriction-lemma cuts, tensor-product warm start) is hopeless as a proof
tool beyond k = 3: its LP relaxation only knows the cut bound
(5/6 W >= W_{k-1}), and HiGHS could not even recover the Vandermonde
solution at k = 4 in 100 s.  All lower bounds in the table are therefore
from the lemma and the exhaustive structured searches, not from the MILP.
No solution found hit the coefficient bound M (largest |coef| = 2.83 in the
tensor products, 2.0 in the exact ones).

## Substitutions (Bevins recursion, abstract setting)

Phi: C^2 -> (C^2)^{(x)j} linear with Phi(u) = u^{(x)j}; x = Phi(a),
y = Phi(b); images x, y, x + eta y (eta = 1,-1,i,-i); cost c = max word rank
of the six images; rho <= c^{1/(j-1)}.

**Lower bound.**  Any two images span the plane span(x, y), which contains
u^{(x)j}, so rank(image) + rank(image') >= W_j for every pair:
c >= ceil(W_j / 2).  With the table above: c >= 2, 2, 3, 3, 5, 6, 8 for
j = 3, 4, 5, 6, 7, 8, 9 (using the lower bounds on W_j).

| j | words | lower bound on c | best c found | how | rho <= c^{1/(j-1)} | gamma_H <= (log2 3 + log2 rho)/5 |
|---|-------|------------------|--------------|-----|--------------------|----------------------------------|
| 2 | 36 | 2 | 2 | Galois plane; MILP optimal 0.03 s | 2 | - |
| 3 | 216 | **3** (exact) | 3 | Galois plane x = E_3, y = O_3 (all six images rank 3); cost 2 is impossible: it would force rank(x) = rank(y) = 2 with a 4-word minimal union, and all (2,2) splits of the 9 classes give cost 3 (exhaustive, 1 s); coupled MILP (laptop, 4 threads) timed out at 600 s with incumbent 3 and dual bound 2 (9747 nodes) | 1.732 | 0.475 |
| 4 | 1296 | 3 | 5 | trivial map y = 0 (cost W_4 = 5); the Galois plane has all images of rank > 3; no cost-3 substitution with a (3,2) split of a minimal 5-word union (exhaustive); coupled MILP on the box (4 threads): incumbent 5, dual bound 3, 180 nodes after 26 min, stopped (shared box) -- cost 3 or 4 remains open | 5^{1/3} = 1.710 (found); >= 3^{1/3} = 1.442 | >= 0.423 |
| 5 | 7776 | **4** (exact) | 6 | trivial map (cost W_5 = 6); **no cost-3 substitution exists** (exhaustive, see below); Galois plane images all have rank > 3; coupled MILP on the box never left the root node in 40 min (stopped) | >= 4^{1/4} = 1.414 | >= 0.417 |

**Order 5 is settled: cost 3 is impossible.**  If c = 3 then rank(x) +
rank(y) >= W_5 = 6 forces rank(x) = rank(y) = 3 with disjoint supports
whose union is a 6-word solution, i.e. the Vandermonde set up to symmetry;
x and y are then determined by which 3 words go to x (20 ordered splits).
For every split at least one of x +- y, x +- iy has word rank > 3
(`substitution.py latin_split 5`, exact rank <= 3 decision, 0 s).  So the
best an order-5 substitution can do is c = 4, rho <= 4^{1/4} = 1.414,
gamma_H <= 0.417 -- it cannot reach the published 0.3962 (that needed c = 3).

The same argument at j = 4 (ranks (3,2)/(2,3) splits of the three Latin
k=4 classes) finds no cost-3 substitution of that shape either; cost-3
substitutions with rank(x) = rank(y) = 3 (6-word non-minimal union) are only
covered by the MILP.

**Galois-plane substitution** (x = E_j, y = O_j, the unique Q(i)-rational
choice): cost 1, 2, 3 for j = 1, 2, 3; for j = 4, 5, 6 every image has rank
> 3 (`results/galois_j*.json`).

**First-letter grouping heuristic** (`substitution.py heuristic`): for
every minimal solution with k <= 5 the first-letter groups are single words
(Latin structure), and Phi(d_s) = lambda_s X_{pi(s)} is never linearly
consistent (three pure tensor powers are independent): 0 hits for all 720
permutations and all 23 canonical solutions.  TBDHEUR6

## Exponent implications

* Floor of this approach: rho >= 6/5 from the restriction lemma, so the
  best exponent reachable through the 5-qubit symmetric dictionary is
  gamma_H >= (log2 3 + log2 1.2)/5 = 0.3696.  Beating 3/8 = 0.375 would
  need rho < 1.223, i.e. W_k within a factor ~1.02^k of the (6/5)^k lower
  bound; beating the published 0.3962 needs rho < 1.316.
* Current rigorous window: 1.2 <= rho <= 6^{1/5} = 1.431 (from W_5 = 6 and
  sub-multiplicativity); TBDRHO.
* Order-5 substitutions cannot beat 0.3962 (cost >= 4).  Order j
  substitutions need c < 1.316^{j-1}, i.e. c <= 3 (j=5, ties), 3 (j=6),
  5 (j=7), 6 (j=8), 8 (j=9), 11 (j=10).  The pair lower bound
  c >= ceil(W_j/2) with the chain above gives c >= 4, 5, 6, 8, 9, 11 for
  j = 5..10, so orders 5 through 9 are ruled out outright; the first order
  not excluded by the lemma alone is j = 10, and only if W_10 = 22 exactly
  and a cost-11 substitution exists (rho <= 11^{1/9} = 1.305).

## Files

* `hword.py` -- dictionary, Galois targets, MILP builder/solver, cuts, JSON.
* `latin_search.py` -- exhaustive Latin enumeration k <= 5, symmetry
  canonicalisation.
* `extend_search.py` -- kill functionals, exact rank <= 1 / <= 2 decisions,
  +2 extension (proof that no 8-word k=6 solution exists).
* `rank3.py` -- exact rank <= 3 decision, all 2-word expansions, +n extension.
* `pencil.py` -- pencil rank <= 2 decision and case (iii) of the 9-word proof.
* `search_w6.py` -- cases (i), (ii) of the 9-word proof.
* `search_w6_10.py` -- 10-word search (multiplicity-3 column, distinct tails).
* `bruteforce_rank2.py` -- independent brute-force check of the +2 search.
* `substitution.py` -- Galois costs, heuristic, Latin splits, coupled MILP.
* `run_ilp.py` -- the full W_k MILP with cuts and warm start.
* `make_decompositions.py`, `verify.py` -- write and re-check the explicit
  identities in `results/decompositions/*.json` (words as strings over
  `01+-ij`, coefficients as [re, im]; `verify.py` checks all to 1e-10).
* `box_run.sh`, `box_launch.py` -- launchers used on the Brev box.
* `results/` -- all JSON outputs; `results/decompositions/` the identities.

## Compute

Small cases (k <= 5, the exhaustive k = 6 proofs, j <= 3) ran on the laptop
(Apple Silicon, 11 cores).  The MILPs for k = 6, 7, 8, the coupled
substitution MILPs for j = 4, 5, the brute-force re-check and the 10-word
search ran on a Brev instance `stabrank-hword` (GCP n2d-standard-32, 32
vCPU, 128 GB).  TBDBOX
