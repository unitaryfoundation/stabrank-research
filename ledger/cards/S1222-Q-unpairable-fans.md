---
id: S1222
aliases: [S1222]
kind: question
title: Q - can a chain with many unpairable over-spending leaves carry a rank-attaining full-depth 0/1 vector (residual form of S1063)
status: deprecated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0920, S1220]
related: [S0925, S1063, S1221, S0627, S2127, S2128, S2129]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round29-depth/34-referee-31.md]
superseded_by: S2129
tags: [question, chain, 0/1-target, rank-attaining, round29]
lean:
statement_sha: 9976c81ef7b60307
---

## Statement

Is there a same-mode sign chain satisfying (i) and (iii) of [[S0920]], with linearly independent pieces, and a $t\in V\cap\{0,1\}^{2^n}$ with $e^{\min}(V,t)=2(L+1)$ and $\chi(t)=M$? Call a leaf $j$ over-spending for $t$ if $t\mathbf 1_{T_j}$ is the indicator of a level set $Y_j$ of $u'_j$ with $Y_j$ and $T_j\setminus Y_j$ both non-flat and $g_j\ne n_{p(j)}$, and call two leaves parallel if their parent cells have the same direction space. By [[S1220]] such a pair $(V,t)$ has at least $\#\mathrm{spine}$ parallel classes of leaves that consist of an odd number of over-spending leaves and no other leaf. Is there a family of such pairs with $L\to\infty$?

## Description

This is the residual form of [[S1063]]. By [[S1220]], the minimum of $u$ over parallel pairings is exactly the number of classes described in the Statement. Inside a class, an over-spending leaf can be paired with another over-spending leaf or with any other leaf, and only a class made of an odd number of over-spending leaves and nothing else leaves one unpaired. So a rank-attaining $0/1$ vector of any depth in such a chain needs at least $\#\mathrm{spine}$ such classes. The fans of route 23 do not qualify: their leaves come in parallel sibling pairs, or there are at most $2\le2L-2$ leaves, or ($s=L=1$, $m=5$) two frames share a parallel line ([[S1221]]). More generally, every chain with fewer leaves than spine blocks is excluded. Pairing works across different parents, too.

A positive answer for growing $L$ refutes [[S0925]], with depth linear in $M$. A negative answer excludes rank-attaining $0/1$ vectors of full depth only. To prove S0925 on these chain spans one needs the same with the depth condition dropped, or with $e^{\min}(V,t)>C\log_2M$. The count of [[S1220]] does not use the depth, so the question may as well be asked in that form. Classes counted here can sometimes still be fused by other merges, such as the line merge of frames in [[S1221]].

## Evidence

- `attacks/round29-depth/31-fan-rank.md` Remark 2.3.

## History

- 2026-10-10 created in round 29 by route 31.
- 2026-10-10 refereed by round 29 route 34 (`attacks/round29-depth/34-referee-31.md` Section 5): well-posed, stays `stated`. Fixes before first build: (1) Statement. Old: "..., and a $t\in V\cap\{0,1\}^{2^n}$ with $e^{\min}(V,t)=2(L+1)$ and $\chi(t)=M$, in which at least $\#\mathrm{spine}$ leaves $j$ are half-block and doubly non-flat with $g_j\ne n_{p(j)}$ and have parent cells $F_j$ pairwise non-parallel (so that no parallel pairing in the sense of [[S1220]] reduces $u$ below $\#\mathrm{spine}$)? Is there a family of such chains with $L\to\infty$?" The parenthetical was false, because an over-spending leaf can also be paired with a parallel leaf that is not over-spending. New: the current Statement, which gives the exact class condition and notes that S1220 makes it automatic. (2) Description: "A negative answer would prove S0925 for every chain satisfying (iii)" overclaimed (the question fixes full depth); the garbled sentence on cells of one parent was removed.
- 2026-10-14 settled negatively by round 30 route 23 (`attacks/round30-structure/23-cell-01-rank.md`, [[S2129]]): applying the Truncated-Spine Edge Theorem ([[S2127]]) at every cut level $k_0\in\{1,\dots,L'\}$ forces $\beta_{k_0}\ge\sum_{k=0}^{k_0-1}\beta_k$, so $M\ge 2^{L'+1}$ and $e^{\min}(V,t)\le 2(L'+1)\le 2\log_2 M$ on all same-mode sign chains satisfying [[S0920]](i),(iii). Superseded by [[S2129]].
