# Stabilizer-rank (Dicke program) jobs on Perlmutter, project gen0030

Owner: Vincent Russo (vrusso). Agent stream: stabrank-dicke. Job name prefix: `sd-`.
Everything here lives under /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/
(repo/ code bundles, jobs/ sbatch files, out/ results, logs/). Results are
copied back to the private repository stabrank-research (attacks/dicke-program).
Independent of the fusion-lab Tesseract campaign (prefix `fl-`), which runs one
node at a time.

Budget cap for this stream: 1,000 CPU node-hours (gen0030) until revised by
Vincent; GPU allocation not used. Every job: `-C cpu --exclusive
--cpus-per-task=256` unless it is a sub-node test in `-q shared`; tests in
`-q debug`; a measured probe before any multi-node submission; one line below
per campaign with its budget and actual node-hours.

| campaign | what | estimated node-hours | actual | status |
|---|---|---|---|---|
| sd-wprod | rank-5 decisions on W-products: gamma(4,5) in {5,6}; rank-5 exclusions at (3,7), (3,8), (4,6) (each a test of the conjecture gamma(a,b) >= ab/4) | 100 to 500 (route: slice recursion slicedec.py for the complete five-term lists of g_2 x g_3 and g_2 x g_4, then all-visible lifts; estimate from laptop unit costs: 5 to 40 node-hours) | | probing |
| sd-wprod-probe-k4-22 | debug probe, job 59273275: superseded recursion, cancelled before start | 0 | 0 | cancelled |
| sd-wprod-probe-q5-21 | debug probe, job 59273819: AllDec(g_2 x g_1, 5) by the quotient method with per-subset Fractions elimination; timed out at 30 min with no output | 0.5 | 0.5 | timed out, method revised |
| sd-wprod-probe-q5-21b | debug probe, job 59278176: the same with the finite-field quotient method (0.69 ms per triple on a Perlmutter core) | 0.5 | 0.5 | timed out: the five-term list of g_2 x g_1 is far larger than 2.75e6 and is no longer needed (excess-2 lists abandoned) |
| sd-wprod-val-k4-22 | debug, job 59279948: AllDec(g_2 x g_2, 4) by the slice engine (2.75M three-qubit bases), must reproduce the 16,080 of the item method | 0.5 | 0.5 | timed out at 30 min (the rho-prime=2 pair configurations are slow in Python) |
| sd-wprod-val-k4-22b | regular, 1 node, job 59281646: AllDec(g_2 x g_2, 4) by the slice engine with the C++ kernel | 3 | 0.47 | completed 2026-10-04: 16,080 (record sha256 74388a489b68007a), set comparison with alldec4_gg_2_2.json in CAMPAIGN.log |
| sd-wprod-diag-23 | regular, 1 node, job 59279949: exact item classes of g_2 x g_3 at rank 5, sub-item classes, Lagrangian coverage scan | 1.5 | 0.92 | completed 2026-10-03: 1,984 items = 998 of chi(v) = 4, 924 of chi(v) = 3, 62 of chi(v) = 2; class-1 sub-items only under the chi(v) = 3 items (about 9 of 1,984); 32 non-basis states have all their X-nonzero Lagrangian items in class 2; the scan did not count symmetry sub-items, so the certificate is redone in sd-wprod-cover-23 |
| sd-wprod-val-item-23 | regular, 1 node, job 59282847: AllDec(g_2 x g_3, 4) by the item engine (85 full-group representatives, C++ fiber scans), must reproduce the 11,208; measures the per-item cost of the five-qubit rank-4 enumeration | 2 | 2.0 | timed out at 2 h with 74 of 85 representatives done (chi(v) = 4: 142 to 190 s; chi(v) = 3: 142 to 2,090 s); the 11 unfinished are the class-2 representatives, skipped in production; superseded by sd-wprod-val-item-23b |
| sd-wprod-cover-23 | regular, 1 node, job 59289728: itemdiag.py coverage gg_2_3 (k = 4 only: the --export value was split at the comma), one worker | 1 | 0.69 | completed 2026-10-04: k = 4 certificate sha256 9e0ffc96927bad75 (0 top-level complement decompositions, 55 sub-level ones) |
| sd-wprod-val-runtop-22 | debug, job 59289462: itemdec.py runtop gg_2_2 4 (phased, checkpointed top-level item run, the production code path), must reproduce the 16,080 | 0.25 | 0.33 | completed 2026-10-03: 16,080, identical as sets of normalized term sets to alldec4_gg_2_2.json; record sha256 eed96b12a68e4629 |
| sd-wprod-val-item-23b | regular, 1 node, job 59289729: AllDec(g_2 x g_3, 4) by the item engine in the production configuration (class-2 items skipped, certificate complement added) | 1.5 | 0.65 | completed 2026-10-04: 11,208, IDENTICAL as sets to oneup_gg_2_3.json; record sha256 c1756dc10f24351f |
| sd-wprod-meas-23 | regular, job 59289730: measurement at representatives 0 and 13 | 6 | 0.0 | failed after 5 s: k = 5 certificate missing (comma truncation); resubmitted as sd-wprod-meas-23b |
| sd-wprod-cover-23c | regular, 1 node, job 59304863: itemdiag.py coverage gg_2_3 5, the k = 5 certificate | 0.5 | 0.38 | completed 2026-10-04: sha256 7a95aff29a800916; 0 top-level and 418 sub-level complement decompositions |
| sd-wprod-meas-23b | regular, 1 node, job 59304864: runtop gg_2_3 5 at representatives 0 and 13, per-sub-item cost measurement | 6 | 5.0 | cancelled 2026-10-04 at 4 h 52 min: about 1,325 CPU-s per sub-item measured (1,443 of 3,968 sub-items in 14,937 s on 128 workers); checkpoints empty (defect in _pool_map, fixed); extrapolation >= 420 node-hours for phase 1 of the full run: no-go as the code stands |
| sd-d72 | rank-5 exclusion at D(7,2) (closes the eight-qubit Dicke table); log out/d72/CAMPAIGN.md | measured 2026-10-03: about 30,000 with the present matchers (B 29,000 for 70 M dependent five-term bases, C 640, the rest about 150) | 4 (probes, controls, lists, measurements) + census 15 to 25 if left running | STOPPED at the measurement stage; census jobs 59271920/59271921 pending |
| sd-d9 | witness search (upper bounds) on D(9,k), k = 2, 3, 4, and D(10,k), k = 2..5: annealing witness_search.py, 128 single-chain workers per node, every hit certified exactly; baselines from explicit constructions (D(9,k): 9, 11, 6; D(10,k): 11, 11, 14, 7); log out/d9/CAMPAIGN.log | 20 cap (0.5 debug probe, then regular nodes) | | probing |
| sd-d72b | feasibility of the rank-5 exclusion at D(7,2) after an orbit reduction of the class-B (70.4 M) and class-C (2.6 M) item lists under the twisted symmetry group G-prime of symmetry5.py (order 24,576 on the base dictionary, against 384 for G of Note 5b); orbit counts by orbits5.py, then first-point statistics on orbit representatives; no production | 2 to 4 (two debug jobs for the counts, 59316227 and 59316228; one debug job for the first-point statistics) | | submitted 2026-10-04 |
| sd-s7 | costing of an exact decision of the spanning number S(7) in {9, ..., 12}: design and cost estimates only (attacks/dicke-program/proofs/spanning_vetting/S7_COSTING.md); the measured probe ran on the laptop | 0 | 0 | costing only |
| sd-d72b-census | repair of the sd-d72 five-cover census chain: 56 of 3,221 units never ran because the chain merged pairs of unit lines (trailing blanks in its todo file are line continuations for xargs -L); fixed chain (nersc/census_chain.sbatch) over the same unit list, two parts, regular queue, jobs 59320733 and 59320734 | 1 to 2 | | submitted 2026-10-04 15:05 UTC |
| sd-d72-h3rerun | referee S0328 items F7 and F2: all 3,330 rank-4 H3 items re-run with the memo-fixed hidden matcher (h3_rank4_rerun.py), one node, 12 h regular, job 59321103; the twelve (a,a,b) items without cap | 2 to 6 | | submitted 2026-10-04 15:33 UTC |
