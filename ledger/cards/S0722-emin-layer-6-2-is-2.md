---
id: S0722
aliases: [S0722]
kind: theorem
title: e_min(1_{Lambda_2}) = 2 on F_2^6
status: proved
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0342, S0346, S0349, S0371]
related: [S0183, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: []
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-3]
lean:
statement_sha: 0d96c615b410766f
---

## Statement

On $\mathbb F_2^6$, $e^{\min}(\mathbf 1_{\Lambda_2})=2$. The unique rank-attaining span $V$ ($\dim V=\chi(D^6_2)=3$) has $\lvert\Sigma(V)\rvert=3$ and $L_V/L_S(V)\cong R/\varpi^2$.

## Description

Lower bound: [[S0346]](1) with $\rho_2(\delta_{6,2})=4>3=\chi$ ([[S0342]]). Upper bound: the unique optimal decomposition ([[S0371]]) is a sieve pair on a hyperplane ($\pm\frac12$) minus a point, depth $2$. Exact computation via [[S0101]]: $\varpi^2t\in L_S(V)\not\ni t$, exponents $[0,0,2]$. This meets the rank-3 bound $a_{\max}\le2$ of [[S0183]].

## Evidence

Route file Section 2; `uv run --with numpy python scripts/r29_06_layer.py D62`.

## History

- 2026-10-10 created in round 29 by route 06.
