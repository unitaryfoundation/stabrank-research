---
id: S36133
aliases: [S36133]
kind: theorem
title: layer-k slope (NORM-BASED) - chi(D^n_k) >= (1 - 1/(2k)) n - 12k - 576 sqrt(n log2(32n)) for 1 <= k <= n; chi(D^n_3) >= (5/6) n - O(sqrt(n log n))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0004, S34130, S36132]
assumes: []
concludes: []
related: [S33280, S33281, S0311, S35823, S36134]
proofs: [attacks/round54-second-layer/11-higher-layers.md]
referees: [attacks/round54-second-layer/13-referee-11.md]
superseded_by:
tags: [Dicke, third-layer, lower-bound, NORM-BASED, linear]
lean:
statement_sha: d7ce8d18aed0f292
---

## Statement

For all integers $1\le k\le n$,
$$\chi(D^n_k)\ \ge\ n-\tfrac12\lceil n/k\rceil-E_k(\lceil n/k\rceil)\ \ge\ \big(1-\tfrac1{2k}\big)n-\tfrac12-12(k-1)-576\sqrt{n\log_2(32n)},$$
with $E_k$ as in [[S36132]]. In particular $\liminf_n\chi(D^n_k)/n\ge1-\frac1{2k}$ for each fixed $k$, and $\chi(D^n_3)\ge\frac56n-\frac{39}2-185\sqrt{\lceil n/3\rceil\log_2(40\lceil n/3\rceil)}$.

## Description

NORM-BASED. Balanced blocks and the block-parity projection [[S34130]] reduce to [[S36132]] with $m=\lceil n/k\rceil$; $k\lceil n/k\rceil\le2n$ gives the uniform form. The previous best at fixed $k\ge3$ was $\lfloor(n-k)/2\rfloor+2$ and $\chi(D^n_3)\ge\lceil n/2\rceil$ ([[S33280]]), or $\frac34(n-k+2)-O(\sqrt{n\log n})$ from S33280's slicing into layer 2 plus [[S35823]]. The $k=3$ bound is the best known from $n$ of a few million on (order of magnitude). It is the layer-$k$ form sketched in round 54 line 02, Section 1.8; the constant $1-\frac1{2k}$ is the ceiling of the move-plus-W-law argument ([[S36132]], Description). It does not touch [[S33281]].

## Evidence

`attacks/round54-second-layer/11-higher-layers.md`, Section 1.6 (Corollary F) and 1.9 (comparison).

## History

- 2026-11-22 created in round 54 by line 11.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
