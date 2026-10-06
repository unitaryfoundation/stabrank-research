# Witness search log (pod, private Dicke work)

Heuristic upper-bound searches run on the RunPod CPU pod alongside the
gamma(3,5)/(3,6) exclusion chain, in the CPU the chain leaves idle. Driver:
`witness_search.py` (this directory); pod scripts in `pod/wit_*.sh`; the
worker set in `pod/wit_workers.txt`. Run records are pulled into
`results/witnesses/search/runs_<tag>.jsonl` (one line per seed: target,
strategy, settings, seed, wall and CPU seconds, residual), verified hits into
`results/witnesses/search/hits/`, the best final basis of every worker into
`results/witnesses/search/best/`.

Verification of a hit: every term is parametrized exactly
(`to_witness.term_from_vector`, which raises unless the vector is a
stabilizer state), then the target is solved for in two independent exact
ways: Fraction arithmetic over Q(i) on the Gaussian-integer term vectors
(`exact_fit_fraction`, with an entrywise re-check), and sympy on the
challenge verifier's `stabilizer_vector` (`exact_fit_sympy`). Both must
succeed. Checked against the two known six-term witnesses of D(8,2) (both
pass) and against two negative controls (a dropped term, a non-stabilizer
term; both fail).

Pod: 32 vCPU, nice 19, one single-chain annealer process per worker,
`OMP_NUM_THREADS=1`. Budget loop (`wit_budget.sh`): every 10 minutes, the
number of live python processes of the main chain is counted and the
workers above 32 minus that number are SIGSTOPped, lowest priority first.

## 2026-10-01 14:12 UTC: launch

Toolchain on the pod: gcc-10 (the image's gcc 9 has no `<span>`), CMake
via `uv tool install cmake` (the system CMake 3.16 is too old), the
extension built from this worktree with `uv sync`.

Workers (31, priorities 1 to 4; seeds disjoint by worker, seed0 = 1 +
10^6 w):

| prio | target | rank | strategy | settings | workers |
|---|---|---|---|---|---|
| 1 | D(8,2) | 5 | anneal | 3000 it, cooling 0.99 | 6 |
| 1 | D(8,2) | 5 | anneal | 8000 it, cooling 0.995 | 4 |
| 1 | D(8,2) | 5 | anneal, real moves | 4000 it, cooling 0.99 | 2 |
| 1 | D(8,2) | 5 | warm start from d82_rank6_witness.json pruned to 5 | 4000 it, 0.99 | 1 |
| 1 | D(8,2) | 5 | warm start from tile_hit_d82_K8-rank6.json pruned to 5 | 4000 it, 0.99 | 1 |
| 1 | D(8,2) | 5 | cyclic-orbit symmetric ansatz, shift 1 and shift 2, partitions (4,1), (2,2,1), (2,1,1,1), (1^5) | 400 it, 0.999 | 2 |
| 1 | D(8,2) | 5 | anneal, hot start | 5000 it, 0.995, T0 = 2 | 1 |
| 2 | D(7,2) | 5 | anneal | 3000/0.99 (3), 8000/0.995 (2), real 4000/0.99 (1) | 6 |
| 3 | W_5 x W_5 | 6 | anneal | 3000/0.99 (2), 8000/0.995 (1) | 3 |
| 3 | W_5 x W_5 | 6 | symmetric ansatz, interleaved order, shift 2, partitions (5,1), (1^6) | 400/0.999 | 1 |
| 3 | W_5 x W_5 | 5 | anneal 3000/0.99 (1); symmetric shift 2, partition (5) (1) | | 2 |
| 4 | W_3 x W_5 | 4 | anneal | 3000/0.99 | 1 |
| 4 | W_3 x W_6 | 4 | anneal | 3000/0.99 | 1 |

Prior art (NOTES.md 8.13, genesis/dicke proofs/cells_and_tiles.md): six
rank-5 seeds at D(8,2) (4 chains, 3000 iterations), plateau residuals
0.2151 to 0.2229; eleven rank-5 seeds at D(7,2), plateaus 0.156 to 0.183.

14:18 UTC: on the coordinator's budget check, the loop was restarted with a
30 s interval and 31 total slots (one vCPU reserved for the chain's shell,
xargs, and ssh): 28 workers running, 5 stopped; during the item phase (30
chain processes) one worker runs. Two more prio-5 workers were added at
14:14: D(9,2) rank 6 and D(9,3) rank 6 (chi(D(9,2)) <= 7 by slicing from
D(8,2) <= 6 plus a term; a rank-6 hit would be new).

14:34 UTC: the chain was split by the coordinator; precheck, items,
aggregate, and lifts now log to /root/logs/g3b_rest.log (29 item workers)
while the three planted controls run on as orphans. The budget loop reads
markers from both logs; the process count already covers all chain
processes, so the allowance is 0 during items, 2 after the planted controls
finish, 30 after G3B_ITEMS_DONE. At 14:34: main 4, 27 workers running.

## 14:44 UTC snapshot (635 seeds, 10.0 CPU-h, no hit)

| target | rank | strategy | seeds | CPU-h | best | plateaus (value x count) |
|---|---|---|---|---|---|---|
| D(8,2) | 5 | anneal 3000/0.99 | 190 | 2.2 | 0.2178 | 0.2229x69, 0.2178x42, 0.2214x10, 0.2231x9 |
| D(8,2) | 5 | anneal 8000/0.995 | 22 | 1.3 | 0.2178 | 0.2229x7, 0.2178x5, 0.2231x4 |
| D(8,2) | 5 | anneal real moves | 50 | 0.7 | 0.2208 | 0.2273x7, 0.2276x5, 0.4001x5 |
| D(8,2) | 5 | anneal hot (T0 = 2) | 8 | 0.3 | 0.2178 | 0.2229x3, 0.2231x3 |
| D(8,2) | 5 | warm from witness A / B | 23 + 23 | 0.7 | 0.2178 | 0.2229, 0.2178 (same optima as random starts) |
| D(8,2) | 5 | symmetric ansatz shift 1 / 2 | 11 + 30 | 0.7 | 0.5627 | far above the anneal plateaus |
| D(7,2) | 5 | anneal 3000/0.99 | 178 | 1.1 | 0.1562 | 0.1772x61, 0.1796x24, 0.1787x11, 0.1744x9 |
| D(7,2) | 5 | anneal 8000/0.995 | 22 | 0.7 | 0.1744 | 0.1751x5, 0.1744x4, 0.1772x4 |
| D(7,2) | 5 | anneal real moves | 45 | 0.4 | 0.1562 | 0.1828x11, 0.1834x7, 0.1814x6 |
| W5 x W5 | 6 | anneal short / long | 15 + 1 | 0.9 | 0.2833 | 0.2833x4 (a repeated optimum) |
| W5 x W5 | 6 | symmetric shift 2 | 4 | 0.3 | 0.4082 | |
| W5 x W5 | 5 | anneal / symmetric | 8 + 1 | 0.4 | 0.3933 | |
| D(9,2), D(9,3) | 6 | anneal | 2 + 2 | 0.1 | 0.3652, 0.2633 | |
| W3 x W5, W3 x W6 | 4 | anneal | 0 | 0 | (stopped before their first seed finished) | |

The D(8,2) rank-5 optima 0.2178 and 0.2229 are the ones already seen in
the six prior seeds; warm starts from both six-term witnesses fall into the
same two values, so the pruned five-term configurations are in the basins
of the same local optima. Workers paused 14:35:10 (item phase, 32 to 33
chain processes).

14:48 UTC: worker set revised while paused (`pod/wit_workers2.txt`). The
four symmetric-ansatz workers (plateaus 0.56 to 0.68, far above the
annealer's) were killed. Added: four `hop` workers at D(8,2) rank 5
(iterated local search: each seed takes the worker's best basis, replaces
1, 2, or 3 terms by random stabilizer states, and re-anneals from T0 = 0.3
or 0.5), one at D(7,2) rank 5, one at W5 x W5 rank 6; two
support-dimension-constrained workers at D(8,2) (dims 6,6,6,4,4 with no
resets; every term of dimension 6), both with 8000 iterations at 0.995;
one more real-moves worker at D(7,2) (real moves gave its best value,
0.1562). Laptop smoke tests: fixed-dimension moves plateau at 0.34 to
0.47 on D(7,2) rank 6 (where the default move set hits on seed 1), so
they are a low-weight diversification only; hop moved 0.1796 -> 0.1772 on
D(7,2) rank 5 in two hops. 38 workers, all stopped until the chain's item
phase ends.

## 17:50 UTC interim (941 seeds, 14.5 CPU-h, no hit)

Budget rule changed by the coordinator: a public-board H3^4 rank-6 chain
(/root/stabrank-h3m4, log h3m4_chain.log) now also runs on the pod;
allowed workers = 32 - gamma python processes - h3m4 batch.py processes -
4 (structured-rank pilot), floored at 2. At 17:50: 16 + 1 + 4, so 11
workers running (the six short and four long D(8,2) anneals and one
real-moves D(8,2) worker).

| target | rank | strategy | seeds | CPU-h | best | main plateaus |
|---|---|---|---|---|---|---|
| D(8,2) | 5 | anneal 3000/0.99 | 405 | 4.6 | 0.2178 | 0.2229x155, 0.2178x101, 0.2257x17, 0.2214x16 |
| D(8,2) | 5 | anneal 8000/0.995 | 42 | 2.5 | 0.2178 | 0.2229x13, 0.2178x9, 0.2231x6 |
| D(8,2) | 5 | anneal real moves | 80 | 1.2 | 0.2208 | 0.2276x10, 0.2273x9, 0.4001x7 |
| D(8,2) | 5 | anneal hot | 8 | 0.3 | 0.2178 | |
| D(8,2) | 5 | warm from witness A / B | 35 / 36 | 1.1 | 0.2178 | 0.2229, 0.2178 |
| D(8,2) | 5 | hop (2 terms) | 16 | 0.2 | 0.2178 | 0.2229x7, 0.2178x5 |
| D(8,2) | 5 | symmetric ansatz (killed) | 41 | 0.7 | 0.5627 | |
| D(7,2) | 5 | anneal 3000/0.99 | 178 | 1.1 | 0.1562 | 0.1772x61, 0.1796x24 |
| D(7,2) | 5 | anneal 8000/0.995 | 22 | 0.7 | 0.1744 | |
| D(7,2) | 5 | anneal real moves | 45 | 0.4 | 0.1562 | 0.1828x11 |
| W5 x W5 | 6 | anneal | 16 | 0.9 | 0.2833 | 0.2833x4 |
| W5 x W5 | 6 | symmetric (killed) | 4 | 0.3 | 0.4082 | |
| W5 x W5 | 5 | anneal / symmetric | 9 | 0.4 | 0.3933 | |
| D(9,2) / D(9,3) | 6 | anneal | 2 / 2 | 0.1 | 0.3652 / 0.2633 | |
| W3 x W5, W3 x W6 | 4 | anneal | 0 | 0 | no seed finished before the pause | |

20:08 UTC: budget loop extended on the coordinator's instructions. Memory:
the pod cgroup limit is 64 GB (not the 755 GB `free` reports; the OOM
killer took 18 gamma items), so the loop stops every worker while
memory.current exceeds 56 GB and caps the workers' summed RSS at 8 GB
(38 processes hold 3.85 GB, about 115 MB each; a stopped worker keeps its
RSS). Markers: the gamma chain's re-run logs to g3b_rerun.log (4 items at
a time). At 20:08: gamma 4, h3m4 57 (the pgrep count includes the xargs
wrappers), pilot 4, so the floor of 2 workers applies; cgroup at 24 GB.

22:10 UTC: the gamma chain's end markers now come from g3b_finish.log
(authoritative; the loop reads it, hard cap of 2 workers until
G3B_CHAIN_DONE appears there, the 56 GB pause rule stays). Memory is the
binding constraint, so the 32 stopped workers beyond the six D(8,2) short
anneals (workers 1 to 6) were killed, freeing about 3.6 GB; two run, four
stand by (0.68 GB total). `wit_launch.sh` takes SEED_BASE for a relaunch
with unrepeated seeds. Chain state: gamma 6 processes, h3m4 23, cgroup
29 GB.

## 2026-10-03 04:30 UTC: final (pod coming down)

The gamma chain's G3B_CHAIN_DONE was first seen by the loop at
2026-10-03T03:37:07Z; the cap then lifted (allowed 27 to 28) but
only the six kept D(8,2) short-anneal workers existed, so six ran from
then until the stop at 04:29 UTC. Memory pause (56 GB rule) triggered on
76 ticks. All workers and the loop were killed at 04:29:5x UTC; nothing
of this search remains on the pod. Totals: 9,893 seeds, 90.2 CPU-hours,
no verified hit, no residual below 1e-9 at any target.

| target | rank | strategy | seeds | CPU-h | best | plateaus (value x count) |
|---|---|---|---|---|---|---|
| D(8,2) | 5 | anneal 3000/0.99 | 9,256 | 77.6 | 0.2151 | 0.2229x3502, 0.2178x2079, 0.2214x365, 0.2180x360, 0.2151x33 |
| D(8,2) | 5 | anneal 8000/0.995 | 78 | 4.3 | 0.2178 | 0.2229x29, 0.2178x15 |
| D(8,2) | 5 | anneal real moves | 142 | 2.0 | 0.2180 | 0.2273x21, 0.2276x12, 0.4001x9 |
| D(8,2) | 5 | anneal hot (T0 = 2) | 8 | 0.3 | 0.2178 | |
| D(8,2) | 5 | warm from witness A / B | 37 / 36 | 1.1 | 0.2178 | 0.2229, 0.2178 |
| D(8,2) | 5 | hop (2 terms) | 17 | 0.2 | 0.2178 | |
| D(8,2) | 5 | symmetric ansatz | 41 | 0.7 | 0.5627 | |
| D(7,2) | 5 | anneal 3000/0.99 | 178 | 1.1 | 0.1562 | 0.1772x61, 0.1796x24 |
| D(7,2) | 5 | anneal 8000/0.995 | 22 | 0.7 | 0.1744 | |
| D(7,2) | 5 | anneal real moves | 45 | 0.4 | 0.1562 | 0.1828x11 |
| W5 x W5 | 6 | anneal | 16 | 0.9 | 0.2833 | 0.2833x4 |
| W5 x W5 | 6 | symmetric | 4 | 0.3 | 0.4082 | |
| W5 x W5 | 5 | anneal / symmetric | 9 | 0.4 | 0.3933 | |
| D(9,2) / D(9,3) | 6 | anneal | 2 / 2 | 0.1 | 0.3652 / 0.2633 | |
| W3 x W5, W3 x W6 | 4 | anneal | 0 | 0 | no seed completed (paused, then killed) | |
| tiles (priority 5) | | | 0 | 0 | not reached | |

D(8,2) rank 5: the residual spectrum over 9,256 random-start seeds is
discrete, with 0.2151 (33 times, the lowest, and the same value as the
lowest of the six prior seeds), 0.2163 (4), 0.2178 (2,119), 0.2180 (372),
0.2214 (376), 0.2221 (187), 0.2229 (3,575), 0.2231 (355). No seed went
below 0.2151 under any strategy. The lowest-residual final bases are in
results/witnesses/search/best/ (one per worker). Worker logs are in
results/witnesses/search/pod_logs/workers/.
