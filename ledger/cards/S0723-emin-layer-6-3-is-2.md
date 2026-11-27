---
id: S0723
aliases: [S0723]
kind: theorem
title: e_min(1_{Lambda_3}) = 2 on F_2^6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0181, S4200, S4201, S4230]
related: [S0182, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, attacks/round25-exchange/05-small-rank-ground-truth.md, scripts/r29_06_layer.py]
referees: [attacks/round37-referee/referee-R14.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-2]
lean:
statement_sha: 76df515476901534
---

## Statement

On $\mathbb F_2^6$, $e^{\min}(\mathbf 1_{\Lambda_3})=2$.

## Description

Cards round 25 Prop 5.1 (every rank-2 decomposition of $D^6_3$ is the same-flat pair $\frac12(\mathbf 1_{O_6}-(-1)^{e_2}\mathbf 1_{O_6})$, depth exactly $2$), which was never carded. Independent lower bound: [[S0346]](1) with $\rho_2(\delta_{6,3})=3>2=\chi$ ([[S0342]]). Exact computation of the Lean witness span `DickeD63Rank2`: $\lvert\Sigma(V)\rvert=2$, exponents $[0,2]$, $e^{\min}(V,t)=2$. This is the mechanism of [[S0181]] and [[S0182]].

## Evidence

Route file Section 3; round 25 route 05 Prop 5.1; `uv run --with numpy python scripts/r29_06_layer.py D63`.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-30 Round 36: uses S0346(1), standing in S4200, and $\chi(D^6_3)=2$, standing in S4201. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes the value $\rho_2(\delta_{6,3})=3$ only, which stands in S4230; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R14.md`): Correct. Witness pair checked at weights 1, 3, 5. Lower bound: S4200, and independently S0180 plus a hand exclusion of $\Lambda_3=A_1\triangle A_2$ by degree, sizes and hyperplane counts. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
