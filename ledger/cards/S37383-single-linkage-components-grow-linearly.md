---
id: S37383
aliases: [S37383]
kind: lemma
title: single-linkage components grow linearly - every component C of the graph delta <= t with |C| <= k and all block projections >= P_k has at least floor(t/H_k)+1 elements and spanning tree weight at most |C| H_k h(ceil(t/H_k))
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37382, S37381, S36780]
assumes: []
concludes: []
related: [S37384, S37385, S37023]
proofs: [attacks/round56-milestone/04-many-centres.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md]
superseded_by:
tags: [Lagrangian-distance, ball-growth, spanning-tree, single-linkage, NORM-BASED, second-layer]
lean:
statement_sha: c3aaa0b64f1f8ec4
---

## Statement

Setting and notation of S37382; $\delta$ takes integer values. For an integer $t\ge0$ let $\mathcal G_t$ be the graph on $T$ with an edge between $w\ne w'$ when $\delta(w,w')\le t$. Fix an integer $k\ge1$, let $H=H_k$, $h(j)=\sum_{i=1}^j\frac1i$ ($h(0)=0$), $h_k=h(k)$, $P_k=kHh_k+k+1$, and call $C\subseteq T$ admissible if $|C|\le k$ and $\pi_x\ge P_k$ for all $x\in C$. If $C$ is a connected component of $\mathcal G_t$ and $C$ is admissible, then $\lfloor t/H\rfloor\le k-1$, $|C|\ge\lfloor t/H\rfloor+1$, and $\mathrm{MST}_\delta(C)\le|C|\,H\,h(\lceil t/H\rceil)$.

## Description

Strong induction on $t$. The spanning-tree bound at $t$ is Kruskal's identity $\mathrm{MST}_\delta(C)=\sum_{s<t}(\kappa_s-1)$ ($\kappa_s$ = number of $\mathcal G_s$-components inside $C$) with the size bound at every $s<t$, giving a harmonic sum. The size bound at $t$ is S37382 applied at radii $\rho=jH<t$ at any member $x$: the ball $B(x,\rho)$ lies in the admissible component $C_\rho(x)$, whose spanning tree pays the budget through S37381 ($\mathrm{cd}_x\le kHh_k+k-1=P_k-2$), and each application adds a term in $(jH,(j+1)H]$, inside $C$. This is the many-centres mechanism that replaces Theorem M (S37023): the closure is used at every member of the cluster, each in its own frame, with budgets shared through spanning trees; it gives linear single-linkage growth and spanning-tree cost $O(H\log)$ per element instead of doubling per factor 22.

## Evidence

`attacks/round56-milestone/04-many-centres.md`, Section 1.5 (Lemma K).

## History

- 2026-11-23 created in round 56 by line 04 (many centres).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md (fixes listed there).
