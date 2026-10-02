# The (8,2) cell and the tile search

2026-09-30. Scripts: `d82_rank6_witness.py` (construction and exact check),
`tile_search.py` (annealed candidate search; log `tile_search_log.jsonl`,
exact hits `tile_hit_*.json`). Annealer: the stabrank C++ kernel through
`run_sa_pauli_expansion`, 4 chains, 2000 or 3000 iterations per temperature,
cooling 0.99, one process at nice 19.

## 1. chi(D(8,2)) is 5 or 6

Search history in the private notes (`research/private_dicke/NOTES.md`,
`data/anneal_log.jsonl`). The annealer was run only at (7,1) and (7,2): rank
4 (3 seeds), rank 5 (6 short seeds and 5 long seeds with real moves, plateau
residuals 0.156 to 0.183), and rank 6 (one seed, hit in 11 s). No annealing
run at (8,2) at any rank was ever logged. The 7-term witness
`data/D8_2_rank7.json` is the hand construction |00> D(6,2) + W_2 W_6 +
|11>|0^6>, and the (8,2) row of the table says "chi in [4, 7]" (later 5 to 7
after the rank-4 exclusion at (7,2) and slicing). The free-weight search
(Note 8e, `free_weights_and_filtration.tex`) tried ranks 4 and 5 at (8,2)
for 902 s each and found partial layer vectors only (23 of 28 edges). So
there was no rank-6 search at (8,2).

Result: chi(D(8,2)) <= 6, two ways.

Construction (exact, `d82_rank6_witness.json`). Let A = {x in F_2^8 : x_8 =
0, |x| even} (dimension 6) and s(x) = (-1)^{binom(|x|,2)}. Then (1/2)(1_A -
s 1_A) is the indicator of {x in A : |x| = 2 mod 4}, that is E(K_7) on the
first seven vertices together with the seven weight-6 points p_i = 1^7 0 +
e_i. For a pair {i, j} the points p_i, p_j, e_i + e_8, e_j + e_8 form a
2-flat, and

    t_{ij} = -|p_i> - |p_j> + |e_i + e_8> + |e_j + e_8>

is a stabilizer state (linear phase). The pairs {1,2}, {3,4}, {5,6} cancel
six junk points and add six edges at the vertex 8; the line -|p_7> + |e_7 +
e_8> cancels the seventh. The sum is 1_{E(K_8)}, six real terms with
supports 64, 64, 4, 4, 4, 2 and coefficients (2/sqrt7, -2/sqrt7, 1/sqrt7,
1/sqrt7, 1/sqrt7, 1/sqrt14) against the unit D(8,2). Verified with the
challenge verifier's exact `stabilizer_vector` and a sympy solve.

Annealer (`tile_search.py d82`). Rank 6 hit on the first seed in 17 s, a
different decomposition (supports 2, 8, 8, 32, 8, 32, all real, rational
coefficients 1, 1, 1, 1/2, -1, -1/2 after canonicalization), verified
exactly over Q(i); saved as `tile_hit_d82_K8-rank6.json`. Rank 5: six seeds
at 3000 iterations, no hit, plateau residuals 0.2151 to 0.2229 (three seeds
at 0.2178). Compare the (7,2) rank-5 plateau at 0.156 to 0.183.

Consequences: chi(D(8,2)) in {5, 6}, and with the (7,2) result the two open
cells at n = 8 are both {5, 6}. The same template gives nothing new at
(8,3): the odd-weight core on eight coordinates is K_8^(3) plus eight
weight-7 junk points, four pair terms cancel them, six terms again.

## 2. Tile search for the layer constants

Target: a k-uniform H with rank r and r/|E(H)| below the record. That means
|E| >= 17 (rank 3), 22 (rank 4), 11 (rank 2) at k = 2, and |E| >= 37 (rank
3), 49 (rank 4), 25 (rank 2) at k = 3. At k = 4 the record 9/256 needs
|E| >= 86 at rank 3 or 114 at rank 4; K_8^(4) has 70 edges at rank 3 and its
two junk points (0^8, 1^8) can only be traded for one new edge each, so
nothing below 4/72 comes from the template and k = 4 was not annealed.

Positive controls: the 16-edge tile (K_6 plus a pendant edge, 7 qubits) and
the 36-edge tile (K_7^(3) plus one edge through the eighth vertex) were both
found at rank 3 on the first seed, in 4 s and 10 s, and verified exactly.

Runs (all plateaus, no hit; residual is the kernel's best error, and the
same value across seeds is the same local optimum):

| group | k | rank | candidates | edges | seeds | min residual |
|---|---|---|---|---|---|---|
| g7: every graph on 7 vertices with 17 to 21 edges (19 classes) | 2 | 3 | 19 | 17 to 21 | 2 | 0.2045 |
| g8: K_6 plus two or three edges through new vertices | 2 | 3 | 8 | 17, 18 | 2 | 0.2045 |
| g8: K_7 minus one or two edges plus pendants, two K_6 sharing four vertices | 2 | 4 | 6 | 22 to 24 | 2 | 0.2770 |
| r2: K_5 plus a pendant or a disjoint edge | 2 | 2 | 2 | 11 | 2 | 0.3015 |
| h3: K_7^(3) plus two or three edges through vertex 8 (7 link types) | 3 | 3 | 7 | 37, 38 | 2 | 0.1397 |
| h3r4: K_7^(3) plus the K_6 or 16-edge link at vertex 8 | 3 | 4 | 2 | 50, 51 | 2 | 0.1961 |

The smallest k = 2 residual, 0.2045, is K_6 plus a vertex joined to two of
its vertices (17 edges), reached from both 7-qubit and 8-qubit encodings.

Why the record tiles are what the template gives. Every rank-2 pair with a
common flat support A selects the zero set of an F_2-quadratic function on
A, so the core of a tile is a quadric. A core of dimension 6 containing
E(K_7) is forced to be the even-weight space of seven coordinates (a
6-flat cut out by parity classes holds at most 22 edges, at class sizes 7
and 2 in F_2^9, and then 42 junk points), and its smallest quadric has 28
points: 21 edges plus 7 junk. A correction flat can hold at most two junk points (three junk
points sum to a weight-4 point), and each pair term adds exactly two new
edges, so seven junk points cost four terms and give K_8 at rank 6 (ratio
3/14). The dimension-5 core gives K_6 plus one junk point and one line: the
16-edge tile. A 27-edge tile at rank 5 (ratio 5/27 < 3/16) would need the
seventh junk point removed for free, which no flat allows. The same count
at k = 3 gives K_8^(3) plus 8 edges at rank 6 (ratio 3/32 > 1/12), and
larger correction flats fail for the same weight reason. So any improvement
must come from outside the core-plus-corrections template, and the annealer
found none at the sizes it can reach; these are misses, not exclusions.

Records unchanged: c*_2 <= 3/16, c*_3 <= 1/12, c*_4 <= 9/256, c*_5 <= 1/64,
c*_6 <= 27/4096.
