---
id: S0725
aliases: [S0725]
kind: computation
title: e_min(1_{Lambda_4}) = 2 on F_2^8
status: proved
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0371]
related: [S0183, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: []
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-3, computation]
lean:
statement_sha: dc9aa64607337e0b
---

## Statement

On $\mathbb F_2^8$, $e^{\min}(\mathbf 1_{\Lambda_4})=2$. The unique rank-attaining span $V$ has $\lvert\Sigma(V)\rvert=3$ and $L_V/L_S(V)\cong R/\varpi^2$.

## Description

$D^8_4$ has exactly one optimal decomposition ([[S0371]]), so exactly one rank-attaining span, and $e^{\min}(t)=e^{\min}(V,t)$. Exact enumeration of $\Sigma(V)$ and the Smith form over $R$, with the membership test of [[S0101]], give $t\notin L_S(V)$ and $\varpi^2t\in L_S(V)$. The witness (Lean `DickeD84Rank3`) is a same-flat sign pair on a hyperplane with coefficients $\frac12,\frac12$ plus a $1$-flat. Unlike S0721 to S0724 there is no flat-rank lower bound ($\rho_2(\delta_{8,4})$ is not in the ledger), so the value rests on the uniqueness computation of S0371.

## Evidence

Route file Section 2; `uv run --with numpy python scripts/r29_06_layer.py D84`.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-10 round 29 route 08 (referee route 21): the value $e^{\min}=2$ also follows without the uniqueness of [[S0371]], from $\rho_2(\delta_{8,4})=5>4$ ([[S0762]]) with [[S0346]](1) for the lower bound and the witness for the upper bound, as at the cells of S0721 to S0724; the Description's sentence that no flat-rank bound is in the ledger is superseded by S0762.
- 2026-10-30 Round 36: S0349 not invoked, since $\chi(D^8_4)=3$ and uniqueness come from S0371; edge dropped. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
