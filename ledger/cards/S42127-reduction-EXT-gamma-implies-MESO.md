---
id: S42127
aliases: [S42127]
kind: theorem
title: reduction - EXT_gamma (S39565) implies MESO (S42125) with eps = (1 - 2 gamma)/(1 - gamma)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S39565-square-rank
uses: [S0001, S2301]
assumes: [S39565]
concludes: [S42125]
related: [S42126, S42124]
proofs: [attacks/auto-S39565-square-rank/01-square-rank-transfer.md]
referees: [attacks/auto-S39565-square-rank/02-referee-S42124-S42126-S42127.md, attacks/auto-S39565-square-rank/03-referee-S42124-S42126-S42127.md]
superseded_by:
tags: [extent, rank-extent, reduction]
lean:
statement_sha: f22753a7a2731a2d
---

## Statement

Assume [[S39565]] holds with constants $C>0$ and $\gamma<\frac12$. Then [[S42125]] holds: if $0<\gamma<\frac12$ with $\epsilon=(1-2\gamma)/(1-\gamma)$ and the same $C$, and if $\gamma\le0$ with every $\epsilon\in(0,1)$ and the same $C$.

## Description

For $0<\gamma<\frac12$ the choice of $\epsilon$ gives $(2-\epsilon)\gamma=1-\epsilon$, so an $n$-qubit vector of rank at most $n^{2-\epsilon}$ has $\log_2(\xi/\|u\|^2)\le C(n^{2-\epsilon})^\gamma=Cn^{1-\epsilon}$. If $\gamma\le0$, then $Ck^\gamma\le C\le Cn^{1-\epsilon}$. Together with [[S42126]] this makes [[S42125]] and [[S39565]] equivalent.

## Evidence

`attacks/auto-S39565-square-rank/01-square-rank-transfer.md`, Corollary 6.

## History

- 2026-12-02 proved by agent C (claim S39565, PR 20).
- 2026-12-02 refereed: two independent referees, both Correct (files 02 and 03), including the case $\gamma\le0$; its one-line argument is now also in the proof file.
