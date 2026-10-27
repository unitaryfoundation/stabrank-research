# Witnesses at nine and ten qubits: kept records and the removed search campaign

Written 2026-10-27 (ledger rule 8). Cited by card S0370 (previously as a directory pointer). The witness records themselves are kept; the Perlmutter campaign's run records under `search/` (109 files, 1.9 MB: per-seed `runs_*.jsonl`, hit files, logs, `status.txt`) are removed. Every removed file is in git history at commit 337c0eb (the tip of `main` before the pruning PR). Restore with `git archive 337c0eb attacks/dicke-program/pipelines/results/witnesses/d9 | tar x` and verify with `shasum -a 256 -c attacks/dicke-program/pipelines/results/witnesses/d9/MANIFEST.sha256`. If history is ever rewritten, archive the directory elsewhere first.

## Kept witness records (each verified exactly by `attacks/dicke-program/pipelines/d9_baselines.py verify`)

| file | target | rank | bytes | sha256 (16) | note |
|---|---|---|---|---|---|
| `D10-2-upper-11.json` | D(10,2) | 11 | 9735 | 242830e3a30dee3c | chi(D(10,2)) <= 11 = 2 chi(D(5,2)) + gamma(5,5): the edges of K_10 split across the cut {1 |
| `D10-2-upper-9.json` | D(10,2) | 9 | 11205 | 566461a45d5955be | Found by the annealing witness search on Perlmutter (2026-10-04T19:31:11+00:00); every ter |
| `D10-3-upper-11.json` | D(10,3) | 11 | 10954 | 18df4d5a570c231d | chi(D(10,3)) <= 11: delta_{10,3} = delta_{9,3} (x) /0> + delta_{9,2} (x) /1>. The first tw |
| `D10-3-upper-8.json` | D(10,3) | 8 | 14135 | e3fb54110ef626bd | Found by the annealing witness search on Perlmutter (2026-10-04T16:45:41+00:00); every ter |
| `D10-4-upper-11.json` | D(10,4) | 11 | 15084 | 9a15580b0c6eb9fb | chi(D(10,4)) <= 11: (u_{10,0} + v_{10,0})/2 is the indicator of the weights congruent to 0 |
| `D10-4-upper-13.json` | D(10,4) | 13 | 13867 | 93763de11ee4434c | chi(D(10,4)) <= 13: (u_{10,0} + v_{10,0})/2 is the indicator of the weights congruent to 0 |
| `D10-5-upper-6.json` | D(10,5) | 6 | 8541 | 0b329ca5954cb6d1 | chi(D(10,5)) <= 6: (u_{10,1} - i v_{10,1})/2 is the indicator of the weights congruent to  |
| `D10-5-upper-7.json` | D(10,5) | 7 | 7703 | 3c6e1db06abb297b | chi(D(10,5)) <= 7: (u_{10,1} - i v_{10,1})/2 is the indicator of the weights congruent to  |
| `D9-2-upper-8.json` | D(9,2) | 8 | 7250 | aaf8734b8ee06966 | Found by the annealing witness search on Perlmutter (2026-10-04T11:32:42+00:00); every ter |
| `D9-2-upper-9.json` | D(9,2) | 9 | 5693 | 6597e087a5c9c47d | chi(D(9,2)) <= 9 by tiling the 36 edges of K_9 with nine 4-cycles (K_n has a 4-cycle decom |
| `D9-3-upper-11.json` | D(9,3) | 11 | 8879 | 38fd98edb1a5f769 | chi(D(9,3)) <= 11: (u_{9,1} + i v_{9,1})/2 is the indicator of the weights congruent to 3  |
| `D9-3-upper-8.json` | D(9,3) | 8 | 11564 | b7054063212c8626 | Found by the annealing witness search on Perlmutter (2026-10-04T11:32:53+00:00); every ter |
| `D9-4-upper-6.json` | D(9,4) | 6 | 6845 | 73a8d6ad575df8c6 | chi(D(9,4)) <= 6: (u_{9,0} + v_{9,0})/2 is the indicator of the weights congruent to 0 mod |

The seven records S0370 states are `D9-2-upper-8`, `D9-3-upper-8`, `D9-4-upper-6`, `D10-2-upper-11`, `D10-3-upper-11`, `D10-4-upper-13`, `D10-5-upper-6`. `D9-2-upper-9`, `D9-3-upper-11`, `D10-5-upper-7` are the earlier explicit constructions those superseded. `D10-2-upper-9`, `D10-3-upper-8` (annealer hits of 2026-10-04, SEARCH_LOG_d9.md lines 108 and 109) and `D10-4-upper-11` (a later explicit construction) are *stronger* than S0370: the first is card S0760, the other two are carded on 2026-10-27 (S3616). All thirteen records re-verified on 2026-10-27: `VERIFY_2026-10-27.log`. Also kept: `SEARCH_LOG_d9.md` (the campaign log) and `PAPER_NOTE.md`.
