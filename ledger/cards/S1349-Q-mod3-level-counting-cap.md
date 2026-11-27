---
id: S1349
aliases: [S1349]
kind: question
title: the level-counting cap for MOD_3 - is the loss 2^(D/2) in the depth intrinsic, or can it be poly(D)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S1340, S1346, S4200]
related: [S1348, S0341]
proofs: []
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [question, level-counting, targets, MOD3, round29]
lean:
statement_sha: d86f97020401e48c
---

## Statement

Let $r_D(n)$ be the least $r$ for which there are $4r$ subsets of $\mathbb F_2^n$, each a flat, a hyperplane of a flat, a quadric of a flat, or the intersection of a hyperplane and a quadric of the same flat, such that $\bar t_{3,0}$ is an $\mathbb F_2$-sum of indicators of intersections of at most $2^{\lfloor D/2\rfloor}$ of them. [[S1346]] gives $\log_2(4r_D(n))\ge c_0\sqrt n\,2^{-\lfloor D/2\rfloor}-O(1)$. What is the order of $\log_2r_D(n)$? In particular, is $\log_2r_D(n)\ge\sqrt n/\mathrm{poly}(D)$ for $D\le n^{c}$, some $c>0$?

## Description

$r_D$ is the best lower bound that counting the sets of the level relations of [[S0346]] (item 3) can give for $t_{3,0}$ at depth $D$; at the layer $k=2$ the analogous quantity is $n/2+O(\log n)$ at $D=2,3$ and $O(n^{2^{1-\lfloor D/2\rfloor}})$ beyond (S0346(4)), so counting collapses there. For MOD$_3$ it does not collapse at bounded depth. The loss $2^{D/2}$ comes from the Lucas carry: digit $D$ of a sum is $e_{2^{\lfloor D/2\rfloor}}$ of the summands, of $\mathbb F_2$-degree exactly $2^{\lfloor D/2\rfloor}$. Heuristic (route 37, not a theorem): once $2^{D/2}$ is comparable to $r$ the top digit can carry a threshold of the summands, and threshold circuits compute MOD$_3$ in polynomial size, so the answer to the second question is probably no for $D\ge2\log_2r$; whether a $\mathrm{poly}(D)$ loss holds for $D\le n^c$ (which would widen the depth bar of [[S1348]] from $(1-\delta)\log_2n$ to $n^{c'}$) is the open part. A positive answer would make MOD$_3$ a strictly better target than every Dicke layer for the depth lever.

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 3 (c').

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 checked by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1349): well posed ($r_D(n)$ is a finite combinatorial quantity, and the quoted lower bound uses only its defining condition, S1346 Steps 2-5). Question, status stays `stated`.
- 2026-10-10 round 29 route 41 (referee route 43): the second question is answered **no** by [[S1422]]: for every $0/1$ target the counting relation is met by $r\le(n+1)/4+1$ once $D\ge2\log_2n+2$, so the method certifies depth at most about $2\log_2n$; the first question is narrowed to $c_0\sqrt n\,2^{-\lfloor D/2\rfloor}-O(1)\le\log_2r_D\le n2^{-\lfloor D/2\rfloor}+\lfloor D/2\rfloor$ and stays open; the actual-decomposition version is [[S1427]].
- 2026-10-30 Round 36: the counting relation of item 3 for $t_{3,0}$ is S4200(3), which covers general 0/1 targets. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
