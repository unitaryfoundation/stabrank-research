---
id: S0745
aliases: [S0745]
kind: question
title: Q - layer enlargement law - does 1_{Lambda_k} have a representation with (n chi)^C low pieces and shallow high pieces (any number)?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0041, S0100]
related: [S0740, S0112, S0111, S0741, S0744, S0746, S0747, S0748, S0625]
proofs: []
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [question, exchange, relaxed, Dicke, reduction-target]
statement_sha: e80726f888751e39
---

## Statement

Are there $k\ge3$, $C\ge1$ and $\delta\in(0,1)$ with $k\delta>3C$ such that, for all large $n$, with $T_n=\lfloor n^{1-\delta}\rfloor$, $N=\binom nk$ and $a_N=\lceil\log_2N\rceil$, the layer has a representation $\mathbf 1_{\Lambda_k}=\sum_{s\in\mathcal F}c_ss$ by stabilizer states satisfying both of the following?
1. At most $(n\,\chi(D^n_k))^C$ pieces have support dimension $\le T_n$.
2. Every other piece has $v(c_s)\ge3-\frac2k(T_n+1-a_N)$.

There is no bound on the number of pieces in item 2.

## Description

The weakest hypothesis found in round 29 route 07 from which the goal follows ([[S0744]]): neither rank-attainment nor a bound on the high count is needed ([[S0740]]). A rank-attaining decomposition of depth $\le n^{1-2/k-\delta'}$ (route 01's form, [[S0112]] at general $k$) is a special case when $k\delta'>1$. The $(n\chi)^C$ form costs one power of $n$. Route 01's [[S0625]] covers the rank-attaining case with any $\delta'>0$. So is any stabilizer span of dimension $\le(n\chi)^C$ in which the layer has depth $\le n^{1-\delta'}$ (take a lattice-maximal basis). Implied by the universal enlargement law [[S0746]] ([[S0747]]).

By [[S0740]], the same with an absolute bound $n^{C'}$ in item 1 ($k\delta>C'$) is false for all large $n$. So a positive answer can only come from an argument that turns a cheap decomposition into a shallow one with polynomially more low pieces. The answer is relative to $\chi$.

## Evidence

`attacks/round29-depth/07-target-lever.md` Corollary 0.2, Corollary 4.3, Question 0.7.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): "special case" qualified ($k\delta'>1$); S0740 moved from uses to related.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
