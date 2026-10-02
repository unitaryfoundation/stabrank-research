# Round 21: exact $\chi(D^n_2)$ (started 2026-09-26)

Pure reasoning round (no computation), up to 10 agents. Brief: `00-brief.md`.

## Recovery instructions
- Each route writes `NN-name.md` in this folder, appending incrementally, ending with `## Summary`.
- Coordinator verdicts go in `REPORT.md` (written as routes finish).
- If the session dies: read `REPORT.md`, then any route file without a `## Summary` is unfinished; relaunch it with "continue from the log in your file".

## PAUSED 2026-09-26 (token limit)
All agents were stopped. Resume from REPORT.md UPDATE 53–57, 77 and 78. The interrupted tasks are:
- 79-joint-junk;
- 64 P4;
- 80-product-cycles;
- 21 P10;
- 40 P17;
- 42 P11;
- 66 P9;
- 75 P2;
- 76 P2;
- 81-referee-triangle-gap.

## Status
| route | file | status |
|---|---|---|
| 1 D7 exact | 01-d7-exact.md | **done** ($\ge4$ by hand), see REPORT |
| 2 many-term projections | 02-many-terms.md | **done** (cap diagnosed; Q1 open), see REPORT |
| rank-4 tiles (route-9 agent) | 12-rank4-tiles.md | parts 1-8 done: all 5-dim support types excluded |
| PHASE 2 (user: keep 10 agents until exact formula) | 00-brief-phase2.md | launched 2026-09-26 |
| 15 referee n=7 chain | 15-referee-d7.md | running |
| 16 exact chi(D^8_2) (route-9 agent) | 16-d8.md | stopped (user moved it to asymptotics) -> 24 |
| 17 small-n upper / formula | 17-small-n-upper.md | stopped (user moved it to asymptotics) -> 25 |
| 24 random restriction f(r)<=Cr | 24-random-restriction.md | done: negative + barrier (sieve family) |
| 26 junk accounting (same agent) | 26-junk-accounting.md | part 1 done (cluster ineq. const 6); part 2 on Conj 3.4 |
| 29 (route-1 agent) | 29-sieve-of-sieves.md | done: local mod-4 wall (Thm 2.3) |
| 32 mod-4 blindness counting (route-1 agent) | 32-mod4-blindness.md | running |
| 23 part 2: Conj 8.4 (slope 2/3) | 23-hybrid.md | running |
| 22 efficiency (a6d0) | 22-efficiency.md | RECORD 120/19 verified; part 2 (Veronese) running |
| 30 archimedean (a724) | 30-archimedean.md | done: negative; -> 34 odd-flat hitting h(n,2) running |
| 21 slope (a005) | 21-slope.md | part II done (combined dichotomy); -> 35 bounded depth running |
| 26 part 2 (aff2b) | 26-junk-accounting.md | done (Thm 7.1, Conj 7.2); -> 36 junk rank lower bound running |
| 33 referee phase 2 (a60e) | 33-referee-phase2.md | running |
| 25 grid g(r) / c** > 0 | 25-grid.md | running |
| 18 f(r) <= Cr structural | 18-linear-tile-bound.md | done: Thm 2.1, chi <= 1+P(n), capped O(r^2) |
| 31 flat-partition P(n), B(m,m) (route-18 agent) | 31-flat-partition.md | running |
| 19 degree method | 19-degree-method.md | done: odd-coset theorem; ultrametric => capped linear |
| 30 archimedean + ultrametric (route-19 agent) | 30-archimedean.md | running |
| 27, 28 (route-1 agent) | 27-rigidity.md, 28-normal-form.md | done: negative (28: normal form <=> conjecture) |
| 29 sieve-of-sieves adversary (route-1 agent) | 29-sieve-of-sieves.md | running |
| 20 gamma(3,b)=b | 20-gamma.md | running |
| 21 slope > 1/2 | 21-slope.md | running |
| 22 efficiency ceiling | 22-efficiency.md | running |
| 23 hybrid kill+cover | 23-hybrid.md | running |
| route 1 parts 7-9 | 01-d7-exact.md | done: chi(D^7_2)>=5, D^6_2 unique, W_5 157 decomps; 5 vs 6 parked |
| 27 rigidity propagation (route-1 agent) | 27-rigidity.md | running |
| W_5 rank-3 classification (route-3 agent) | 14-W5-rank3.md | running (closes type d) |
| route 1 part 5 | 01-d7-exact.md | running: all supports dim <= 4 |
| weighted rank 3 / Q1 (route-5 agent) | 13-weighted-rank3.md | running |
| 3 W x W | 03-WxW.md | **done** (gamma(3,4)=gamma(4,4)=4 by hand), see REPORT |
| 4 constructions | 04-constructions.md | **done** (record eff 6, c* <= 1/12), see REPORT |
| 5 rank-3 tiles | 05-rank3-tiles.md | **done** (f(3)=16), refereed CORRECT (one fixable gap) in `11-verify-rank3.md` |
| 6 arithmetic | 06-arithmetic.md | **done**, see REPORT |
| 7 recursion | 07-recursion.md | **done**, see REPORT |
| 8 literature | 08-literature.md | **done**, see REPORT |
| 9 graph rank | 09-graph-rank.md | **done**, see REPORT |
| 10 algebraic complexity (Cottier–Chabaud template) | 10-algebraic-complexity.md | **done**, see REPORT |
| verification | coordinator does it by hand | — |
