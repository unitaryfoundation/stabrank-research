---
id: S0668
aliases: [S0668]
kind: computation
title: exact two-strand chains - a_max 6, 8, 10 at M = 10, 14, 18 on 7, 8, 10 qubits
status: deprecated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0662]
assumes: []
concludes: []
related: [S0663, S0664, S0426, S0561]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md]
superseded_by: S0663
tags: [exact, computation, a-max, counterexample, round29]
statement_sha: 54853d243eb5a230
---

## Statement

Random non-degenerate two-strand chains ([[S0662]]) built by `scripts/r29_03_halving.py` have, by exact support enumeration of all stabilizer rays and exact Smith exponents: for $(m,L)=(5,2)$, $M=10$, $7$ qubits, $|\Sigma|=12$, $a_{\max}=6$ ($10$ chains, two seeds); for $(6,3)$, $M=14$, $8$ qubits, $|\Sigma|=18$, $a_{\max}=8$ ($4$ chains); for $(7,4)$, $M=18$, $10$ qubits, $|\Sigma|=24$, $a_{\max}=10$ ($2$ chains). In every case $e^{\min}(V,t_k)=2(k+1)$ for each level $k$.

## Description

Commands: `uv run --with numpy python scripts/r29_03_halving.py 5 2 6 1 rand depths`, `... 5 2 4 7 zero depths`, and through the watchdog `scripts/run_capped.py --gib 4 --floor 6 scripts/r29_03_halving.py 6 3 4 2 rand depths` and `... 7 4 2 3 rand depths`. The ray enumeration is `sigma_amax_support(restrict=True)` of `scripts/r28_02_exact_support.py` (validated in round 28 against `sigma_and_amax` and in round 29 by route 02 against an independent enumerator). $M=14$, $a_{\max}=8>2\log_214$ is an exact counterexample to S0426 independent of the proof of [[S0663]].

## Evidence

- Logs `attacks/round29-depth/logs/r29_03_halving_m6_L3.log`, `attacks/round29-depth/logs/r29_03_halving_m7_L4.log`; route file Computation 3.3.

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): own constructor and enumeration of all unions of atoms reproduce $a_{\max}=6,8,10$ at $M=10,14,18$ (plus $12$ at $M=22$); cross-checked with `sigma_and_amax`, the full flat enumeration of $\mathbb F_2^7$, and route 02's `r29_02_rays.py` (referee file Section 3).
- 2026-10-12 deprecated by the coordinator (ledger review): an exact computer check, on random chains at $L=2,3,4$, of the proved theorem [[S0663]], which supersedes it; the data remain cited in S0663's Evidence.
