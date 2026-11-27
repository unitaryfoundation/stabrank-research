---
id: S0721
aliases: [S0721]
kind: theorem
title: e_min(1_{Lambda_2}) = 2 on F_2^5
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0371, S4200, S4230]
related: [S0181, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-2]
lean:
statement_sha: eaba198796543368
---

## Statement

On $\mathbb F_2^5$, $e^{\min}(\mathbf 1_{\Lambda_2})=2$. The unique rank-attaining span $V$ has $\lvert\Sigma(V)\rvert=2$ and $L_V/L_S(V)\cong R/\varpi^2$.

## Description

Lower bound: by [[S0346]](1) a decomposition of depth $\le1$ has at least $\rho_2(\delta_{5,2})=3>2=\chi$ terms ([[S0342]]), so every rank-attaining decomposition has depth $\ge2$. Upper bound: the unique optimal decomposition ([[S0371]]) is the sieve pair $\frac12\mathbf 1_E-\frac12(-1)^q\mathbf 1_E$ on the even-weight hyperplane $E$, of depth $2$. Exact computation (via [[S0101]]): $t\notin L_S(V)$, $\varpi^2t\in L_S(V)$, and the span holds no ray besides the two terms.

## Evidence

Route file Sections 2 and 8; `uv run --with numpy python scripts/r29_06_layer.py D52`.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. $V$, $\Sigma(V)$, $L_V/L_S(V)$, $e^{\min}$ recomputed by hand on atoms; uniqueness of the two-term decomposition reproved by hand, independently of S0371. |
- 2026-10-30 Round 36: uses S0346(1) only, which stands in S4200; S0349 was never invoked (referee N47), dropped. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes the value $\rho_2(\delta_{5,2})=3$ only, which stands in S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
