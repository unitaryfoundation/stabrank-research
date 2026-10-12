---
id: S0741
aliases: [S0741]
kind: definition
title: relaxed exchange depth e^(K)(t) - least depth of t in a stabilizer span of dimension at most K
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100]
related: [S0740, S0743, S0744, S0745, S0746, S0111, S0381]
proofs: []
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [definition, exchange, 2-adic, relaxed]
statement_sha: b40867c9feec35e0
---

## Statement

For an integral $t\in R^{2^n}$ and $K\ge\chi(t)$ let
$$e^{(K)}(t)=\min\{e^{\min}(V,t):\ t\in V,\ V\subseteq\mathbb Q(i)^{2^n}\ \text{stabilizer-spanned},\ \dim V\le K\}.$$
For a stabilizer-spanned $V_0$ and $V'\supseteq V_0$ the relative exponent of $V_0$ in $V'$ is the exponent of the $R$-module $(L_{V_0}+L_S(V'))/L_S(V')$.

## Description

Then $e^{(\chi(t))}(t)=e^{\min}(t)$ ([[S0100]]), $e^{(K)}$ is non-increasing in $K$, and $e^{(|\mathrm{supp}\,t|)}(t)=0$ (point states). The reduction of round 24/25 ([[S0111]]) needs only a decomposition with few low pieces and shallow high pieces ([[S0740]]), not a rank-attaining one. So the relevant depth is $e^{(K)}$ at $K$ polynomial in $\chi$ (cards [[S0744]], [[S0745]]). The worst-case barrier [[S0381]] concerns $e^{(\chi)}$ only.

## Evidence

`attacks/round29-depth/07-target-lever.md` Definition 0.3.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): no change needed.
