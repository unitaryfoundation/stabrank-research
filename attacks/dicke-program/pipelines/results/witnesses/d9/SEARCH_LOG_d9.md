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

## Campaign

| job | queue | list | wall | node-hours | seeds | verified hits |
|---|---|---|---|---|---|---|
| 59315799 sd-d9-probe | debug | probe.txt | 11 s (workers launched in a pipeline subshell, so `wait` returned at once; fixed) | 0.003 | 0 | 0 |
| 59315816 sd-d9-probe | debug | probe.txt, budget 1380 s | 28 min | 0.47 | 1,292 | 46 (D(9,2) r8: 20; D(9,3) r10: 8, r8: 8; 20-point target r4: 10) |
| 59315907 sd-d9-reg1 | regular | regular1.txt, rank chains, budget 20,700 s | 5 h 52 min | 5.87 | about 36,000 | 17 (D(10,2) r10: 4; D(10,3) r10: 7, r9: 2; 20-point target r4: 4) |
| 59319947 sd-d9-reg2 | regular | regular2.txt (warm, hop, sym, fixed dimensions, more n = 10), budget 20,700 s | 5 h 52 min | 5.87 | about 35,000 | 4 (D(10,3) r9: 3, r8: 1) |
| total | | | | 12.2 of the 20 cap | 72,172 (1,463 CPU-hours) | 67 hit files |

Seed cost: 80 to 85 s per seed at n = 9 (3000 iterations per temperature,
any rank 5 to 8), 160 to 195 s at n = 10 (rank 6 to 12), 460 s for the
8000-iteration anneals, 28 to 34 s for the fixed-dimension runs, 240 to
370 s per symmetric-ansatz seed; 128 workers per node, so about 5,400
nine-qubit seeds per node-hour.

## Results by target (final, `search/status.txt` has every tag)

| target | rank | strategies | seeds | CPU-h | best residual | hits | plateaus (value x count) |
|---|---|---|---|---|---|---|---|
| D(9,2) | 8 | anneal | 29 | 0.7 | 0 | 20 | hit on 20 of 29 random starts |
| D(9,2) | 7 | anneal short/long/real, hop, warm from the rank-8 hit, sym (shift 1), dims 5,5,4,4,3,3,2 and 5,5,4,4,3,2,2 | 22,880 | 420 | 0.2600 | 0 | 0.3199x443, 0.3010x180, 0.2974x140, 0.2600x55 (anneal and hop); warm 0.2896x1310; sym 0.3410; dims 0.53 to 0.55 |
| D(9,2) | 6 | anneal | 144 | 3.2 | 0.3428 | 0 | 0.3603x21, 0.3601x17 |
| D(9,3) | 10, 8 | anneal | 26, 29 | 1.4 | 0 | 8, 8 | the rank-10 hits have two zero coefficients, so they are rank-8 decompositions |
| D(9,3) | 7 | as for D(9,2) rank 7, dims 8,8,8,8,4,4,4 and 8,8,8,4,4,4,4 | 21,385 | 391 | 0.1920 | 0 | 0.1920x1255 (anneal, hop, real), 0.2726x803, 0.2032x577, 0.2472x432; warm 0.1920x1948 (the pruned rank-8 witness); sym 0.2724; dims 0.49 to 0.58 |
| D(9,4) | 5 | anneal short/long/real, hop, sym, dims 8,8,2,2,2 and 8,8,4,2,2 | 20,939 | 363 | 0.1576 | 0 | 0.1585x3977, 0.1576x2008 (also the sym floor, 0.1576x173), 0.1628x672, 0.1629x623; real moves 0.2041; dims 0.66 to 0.67 |
| D(10,2) | 10 | anneal | 2,475 | 127 | 0 | 4 | three of the four hits have a zero coefficient (rank 9) |
| D(10,2) | 9 | anneal (chained after the rank-10 hits) | 168 | 8.4 | 0.1370 | 0 | 0.1374x2, 0.1417x2 |
| D(10,3) | 10, 9, 8 | anneal | 879, 93, 31 | 52 | 0 | 7, 5, 1 | the rank-10 hits have two zero coefficients and four of the five rank-9 hits one, all rank 8 |
| D(10,4) | 12 | anneal | 426 | 23 | 0.2804 | 0 | 0.3488x5, 0.3323x4 |
| D(10,5) | 6 | anneal | 1,077 | 49 | 0.1824 | 0 | 0.2665x30, 0.2662x29, 0.2668x29 |
| D(10,5) | 5 | dims 9,9,3,3,3 | 1,577 | 23 | 0.8627 | 0 | far above |
| delta_{10,1} + delta_{10,9} | 4 | anneal | 14 | 0.6 | 0 | 14 | every seed hit |

The residual spectra at D(9,2) rank 7, D(9,3) rank 7, and D(9,4) rank 5
are discrete, as at D(8,2) rank 5 on the pod: a handful of values carry
thousands of seeds each and nothing falls below the lowest value under
any strategy (long anneals, real moves, hop, warm starts, the cyclic
ansatz). Warm starts from a rank-8 witness pruned to 7 settle on one
value (0.2896 at (9,2), 0.1920 at (9,3)), the local optimum of the pruned
witness. The fixed-dimension runs (`--dims`) are far worse than free
anneals at every cell; the dimension profiles of the found witnesses are
not what the annealer needs as a constraint.

Zero coefficients: `d9_baselines.py from-hit` drops a term whose exact
coefficient is 0 and records the smaller decomposition. This lowered
D(10,2) from 10 to 9 and D(10,3) from 9 to 8 (the direct rank-8 hit at
D(10,3) came later and has no zero coefficient). `verify` rejects any
record with a zero coefficient.

## Verified upper bounds (records in this directory)

| cell | lower | best verified upper | record | how | explicit identity |
|---|---|---|---|---|---|
| D(9,2) | 5 | 8 | D9-2-upper-8.json | search, supports 4,4,8,8,16,16,32,32 | 9 (D9-2-upper-9.json) |
| D(9,3) | 5 | 8 | D9-3-upper-8.json | search, four 8-flats and four 4-flats | 11 (D9-3-upper-11.json) |
| D(9,4) | 5 | 6 | D9-4-upper-6.json | construction | 6 |
| D(10,2) | 5 | 9 | D10-2-upper-9.json | search (rank-10 hit with one zero coefficient) | 11 (D10-2-upper-11.json) |
| D(10,3) | 5 | 8 | D10-3-upper-8.json | search (rank-9 hit with one zero coefficient) | 11 (D10-3-upper-11.json) |
| D(10,4) | 5 | 11 | D10-4-upper-11.json | parity terms plus the X-images of the nine D(10,2) terms (the point |0^10> is in their span) | 13 (D10-4-upper-13.json) |
| D(10,5) | 5 | 6 | D10-5-upper-6.json | parity terms plus the rank-4 search decomposition of delta_{10,1} + delta_{10,9} | 7 (D10-5-upper-7.json) |

Every record passes `d9_baselines.py verify` (terms rebuilt with the
challenge verifier's `stabilizer_vector`, sum compared with the unit-norm
indicator symbolically, no zero coefficient, no two parallel terms). The
records use the public board's bounds JSON layout with `target`, `n`,
`k` in place of `orbit`, `m`; they are not schema-valid for the public
board (its orbit enumeration has no Dicke family) and are not published.
Perlmutter state after the campaign: the output directory
out/d9 holds the same run records, hits, and best bases; nothing is
left running.
