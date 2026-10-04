# Witness search at nine and ten qubits (Perlmutter, campaign sd-d9)

Upper bounds on chi(D(9,k)), k = 2, 3, 4 (k = 5, 6, 7 follow by the reflection
chi(D(n,k)) = chi(D(n,n-k)); k = 1, 8 is the W state, exact), and on
chi(D(10,k)), k = 2..5. Known before this campaign: chi >= 5 at every one
of these cells (propagation of the rank-4 exclusion at (7,2) through
slices), no upper bound recorded in the paper (Figure 2, row n = 9, "lower
bound only").

Driver: `witness_search.py` (this directory's parent), strategies as on the
pod (SEARCH_LOG.md): single-chain annealer, random stabilizer start, 3000
iterations per temperature at cooling 0.99 ("short"), 8000 at 0.995
("long"), real-qubit moves ("real"). Job files: `nersc/wit_d9.sbatch` (one
full CPU node, 128 workers, one per physical core, OMP_NUM_THREADS=1),
`nersc/wit_chain.sh` (a worker that hits moves down one rank with the
remaining time), worker lists `nersc/d9/*.txt`. Seeds are disjoint by
worker and job (seed0 = 1 + 10^6 worker + SEEDBASE, SEEDBASE 5e8 for the
probe, 6e8 for the first regular job). Perlmutter paths:
/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/{jobs,logs,out}/d9; the
run records (`runs_<tag>.jsonl`, one line per seed) are copied to
`search/` here.

Verification of a hit: every term parametrized exactly
(`to_witness.term_from_vector`, canonical form, raises unless the vector is
a stabilizer state), then the target solved for in two independent exact
ways (Fraction arithmetic over Q(i) on the Gaussian-integer term vectors,
and a sympy solve on the challenge verifier's `stabilizer_vector`). The
records written here (`d9_baselines.py from-hit`) were re-verified on the
laptop by `d9_baselines.py verify`, which rebuilds every term with
`stabilizer_vector` and checks the sum against the unit-norm indicator
symbolically. Only verified hits count below.

## Baselines (explicit constructions, `d9_baselines.py build`)

| cell | rank | construction | record |
|---|---|---|---|
| D(9,2) | 9 | nine 4-cycles partitioning E(K_9) (each a rank-1 affine plane); the 16-edge K_6-plus-pendant tile cannot be completed to a cheaper partition, and K_4 + K_5 + K_{4,5} gives 2 + 2 + gamma(4,5) >= 9 | D9-2-upper-9.json |
| D(9,3) | 11 | (u_{9,1} + i v_{9,1})/2 = delta_{9,3} + delta_{9,7}, minus the complements of the nine 4-cycles | D9-3-upper-11.json |
| D(9,4) | 6 | (u_{9,0} + v_{9,0})/2 = |0^9> + delta_{9,4} + delta_{9,8}; the 10-point vector |0^9> + delta_{9,8} has rank 4 by a slice-lemma lift of the four-line pairing of X^8 delta_{8,1} (so delta_{9,1} + |1^9> has rank 4 while chi(W_9) = 5) | D9-4-upper-6.json |
| D(10,2) | 11 | K_5 + K_5 + K_{5,5}: 2 + 2 + gamma(5,5), the seven-term W_5 x W_5 identity of Note 6b (the bound stated in Note 6h) | D10-2-upper-11.json |
| D(10,3) | 11 | (u_{9,1} + i v_{9,1})/2 (x) |0> plus, per 4-cycle C of K_9, the 3-flat sum_{e in C} (|e,1> - |1^9 + e, 0>) | D10-3-upper-11.json |
| D(10,4) | 13 | (u_{10,0} + v_{10,0})/2 minus X^10 of the eleven D(10,2) terms (the image of the point term |1^5 1^5> is |0^10>) | D10-4-upper-13.json |
| D(10,5) | 7 | (u_{10,1} - i v_{10,1})/2 = delta_{10,1} + delta_{10,5} + delta_{10,9}, minus the five product terms b^(j) (x) g_8 | D10-5-upper-7.json |

Not baselines: the pod log's remark "chi(D(9,2)) <= 7 by slicing from
D(8,2) <= 6 plus a term" was never constructed; the slice
delta_{9,2} = |0> delta_{8,2} + |1> delta_{8,1} costs 6 + 4 = 10 unless the
six (8,2) terms lift, and no lift was exhibited. Product bounds across a
cut: D(9,3) 13 to 15, D(10,3) 16, D(10,4) 15 (cut 2|8).
