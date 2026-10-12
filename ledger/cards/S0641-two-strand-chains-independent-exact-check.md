---
id: S0641
aliases: [S0641]
kind: computation
title: independent exact check of the two-strand sign chains - a_max = 2L+2 and |Sigma| = 6L at dim 4L+2 for L = 2..8
status: deprecated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0392, S0662]
related: [S0663, S0664, S0668, S0426, S0640]
proofs: [attacks/round29-depth/02-sign-chains.md, scripts/r29_02_check03.py, scripts/r29_03_halving.py, scripts/r29_02_rays.py]
referees: [attacks/round29-depth/15-referee-02.md]
superseded_by: S0663
tags: [exact, 2-adic, lattice, chain, computer-assisted, independent-check, round29]
statement_sha: 712ecc77763a2467
---

## Statement

For $2\le L\le8$, the two-strand sign chains of [[S0662]] with $L+1$ levels on base $\mathbb F_2^{L+3}$ built by `scripts/r29_03_halving.py` (seeds and trials listed in the Evidence) span $V$ with $\dim V=4L+2$, $|\Sigma(V)|=6L$ and $L_V/L_S(V)\cong R/\varpi^{2L+2}$, so $a_{\max}(V)=2L+2$, with $e^{\min}(V,t_k)=2(k+1)$ for every level target $t_k$, $k=0,\dots,L$.

## Description

An exact re-computation, with code independent of the one used by route 03, of the values predicted by Theorem 3.2 of `attacks/round29-depth/03-catch-up.md` ([[S0663]]): route 03 computed $L=2,3,4$ with the round-28 restricted support enumeration; here every chain is rebuilt from route 03's own constructor (same random stream) and evaluated by the closed-flat ray enumerator `scripts/r29_02_rays.py` and the round-28 referee lattice code. All values agree with the theorem, including the ray count, for $L=2,\dots,8$ ($n=7,8,10,11,12,13,15$ qubits). It is computational support for [[S0663]], not a referee report of its proof.

## Evidence

- `attacks/round29-depth/02-sign-chains.md` Section 4.5; script `scripts/r29_02_check03.py m L trials seed rand`.
- Laptop: `uv run --with numpy python scripts/r29_02_check03.py 5 2 6 1 rand` (6 chains), `... 6 3 4 2 rand` (4), `... 7 4 2 3 rand` (2). Box: `python3 -u scripts/r29_02_check03.py 8 5 4 4 rand`, `9 6 3 5 rand`, `10 7 2 6 rand`, `11 8 2 7 rand` (4, 3, 2, 2 chains), log `logs/r29_02_check03.log`.
- Referee lattice code `scripts/r28_06_lattice.py` on the rays: $\mathbb Z_2$-invariants $[L+1,L+1]$, $a_{\max}=e^{\min}(V,t_L)=2L+2$ in every chain.

## History

- 2026-10-10 created in round 29 by route 02.
- 2026-10-10 refereed Correct after fixes by round 29 route 15 (`attacks/round29-depth/15-referee-02.md` Sections 2.2, 2.3): all $23$ chains of the seven listed runs re-evaluated with independent code `scripts/r29_15_ref.py two m L trials seed rand` (own atoms, flat enumeration, $\mu_4$ solver, Clifford test and Smith form over $R$): $|\Sigma|=6L$, exps $[0^{M-1},2L+2]$, $e^{\min}(V,t_k)=2(k+1)$ for every $k$, $L=2,\dots,8$. Fix: S0101 added to `uses` (the Statement uses $e^{\min}$); scripts added to `proofs`.
- 2026-10-12 deprecated by the coordinator (ledger review): an exact computer check, for $2\le L\le8$, of the proved theorem [[S0663]], which supersedes it; the data remain cited in S0663's Evidence.
