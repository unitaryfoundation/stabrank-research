---
id: S0720
aliases: [S0720]
kind: theorem
title: e_min(1_{Lambda_2}) = 0 on F_2^4
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S4201]
related: [S0181, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: [attacks/round37-referee/referee-R14.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-2]
lean:
statement_sha: dc10010a11ad1445
---

## Statement

On $\mathbb F_2^4$, $e^{\min}(\mathbf 1_{\Lambda_2})=0$: $\mathbf 1_{\Lambda_2}=\mathbf 1_{A}-\mathbf 1_{B}$ for a $3$-flat $A$ and a $1$-flat $B\subset A$, a rank-attaining decomposition ($\chi(D^4_2)=2$) with integral coefficients.

## Description

The only cell with $k\ge2$ and $n\le8$ at which the layer has exchange depth $0$. The witness is the Lean module `DickeD42Rank2`; its span has three rays, exponents $[0,0]$. Consistent with [[S0181]] (type (N), nested flats) and with $\rho_2(\delta_{4,2})=2=\chi$ ([[S0342]]).

## Evidence

Route file Section 3 (Computed 3.1, Proved 3.2); `uv run --with numpy python scripts/r29_06_layer.py D42`.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-30 Round 36: S0349 refuted for dropping $k\le n/2$; the equality at $(4,2)$ used here stands in S4201. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R14.md`): Correct. The even subspace minus $\{0,\mathbf 1\}$ is exactly the six weight-2 points. Coefficients $\pm1$, $\chi=2$ by S4201, so depth $0$ in a rank-attaining span. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
