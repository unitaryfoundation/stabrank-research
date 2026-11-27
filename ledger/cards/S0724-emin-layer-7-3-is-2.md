---
id: S0724
aliases: [S0724]
kind: theorem
title: e_min(1_{Lambda_3}) = 2 on F_2^7
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0371, S4200, S4230]
related: [S0183, S0723, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: [attacks/round37-referee/referee-R14.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-3]
lean:
statement_sha: 3b04acc9b10a0594
---

## Statement

On $\mathbb F_2^7$, $e^{\min}(\mathbf 1_{\Lambda_3})=2$. The unique rank-attaining span $V$ has $\lvert\Sigma(V)\rvert=3$ and $L_V/L_S(V)\cong R/\varpi^2$.

## Description

Settles the conjecture of round 25 route 05 Prop 5.2 ($e^{\min}(D^7_3)=2$, uncarded). Lower bound: [[S0346]](1) with $\rho_2(\delta_{7,3})=5>3=\chi$ ([[S0342]]). Upper bound: $D^7_3=\frac12(\mathbf 1_{O_7}-(-1)^{e_2}\mathbf 1_{O_7})-\delta_{\mathbf 1}$, the unique optimal decomposition ([[S0371]]). Exact computation via [[S0101]]: exponents $[0,0,2]$, $\varpi^2t\in L_S(V)\not\ni t$.

## Evidence

Route file Section 2; `uv run --with numpy python scripts/r29_06_layer.py D73`.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-30 Round 36: uses S0346(1) only, which stands in S4200; S0349 not invoked, since $\chi(D^7_3)=3$ comes from S0371. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes the value $\rho_2(\delta_{7,3})=5$ only, which stands in S4230; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R14.md`): Correct. Depth: witness plus S4200. $\lvert\Sigma(V)\rvert=3$ and $R/\varpi^2$ recomputed by hand. Uniqueness follows from S0371; reproved by hand below without S0371, since its certificate is private. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
