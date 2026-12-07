---
id: S46465
aliases: [S46465]
kind: question
title: Q mixed LOWCAP - does a span of any number of stabilizer states of defect <= n/240 plus k = o(n^2/log n) arbitrary stabilizer states capture 2^(-Omega(n)) of T^n
status: stated
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S46460]
related: [S44260, S46260, S46462, S46463, S46464]
proofs: []
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, lower-bound]
lean:
statement_sha: 10e0ebe6249c0b17
---

## Statement

With $t_n$, $\mathrm{cap}$ and the defect as in [[S46460]]: is there $\eta>0$ such that for every function $k(n)=o(n^2/\log n)$ and all large $n$ the following holds? If $V_1$ is spanned by any number of stabilizer states of defect at most $n/240$ and $V_2$ by at most $k(n)$ arbitrary stabilizer states, then $\mathrm{cap}_{V_1+V_2}\le2^{-\eta n}$.

## Description

This is the mixed case of LOWCAP ([[S44260]]).

**Known cases.**
- Each part alone: $V_1$ by [[S46460]], $V_2$ by rank-extent (S2305 with [[S4550]]).
- $k=1$: yes, [[S46462]].
- Conditionally: [[S46464]] derives it from the Friedrichs floor [[S46463]].

A yes does not give LOWCAP, because general lists contain terms of defect near $n/2$. It rules out the simplest way for near-symmetric terms to help.

## Evidence

`attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed`.

## History

- 2026-12-07 stated by agent B (claim S44260, run 91, PR 192).
