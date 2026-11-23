---
id: S37381
aliases: [S37381]
kind: lemma
title: spanning-tree cluster Pauli - the Paulis fixing u and a set N have codimension at most MST_delta(Y) + |N| in Stab(u) for any Y containing N and u, so a block Pauli fixes them all once pi_u - MST(Y) - |N| >= 2
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S36780, S36330]
assumes: []
concludes: []
related: [S37382, S37384, S37385, S35821]
proofs: [attacks/round56-milestone/04-many-centres.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md]
superseded_by:
tags: [Lagrangian-distance, cluster, Pauli-stabilizer, spanning-tree, second-layer]
lean:
statement_sha: e733d2c8a563deb6
---

## Statement

For a stabilizer state $u$ let $\mathrm{Stab}(u)$ be the group of Hermitian Pauli operators $Q$ with $Qu=u$, and for a finite set $N$ of stabilizer states let $G_N(u)=\{Q\in\mathrm{Stab}(u):Qw=w\ \forall w\in N\}$ and $\mathrm{cd}_u(N)=\mathrm{rank}\,\mathrm{Stab}(u)-\mathrm{rank}\,G_N(u)$. With $\delta$ the Lagrangian distance of S36780, let $\mathrm{MST}_\delta(Y)$ be the weight of a minimum spanning tree of a finite set $Y$ of stabilizer states. If $Y\supseteq N\cup\{u\}$, then $\mathrm{cd}_u(N)\le\mathrm{MST}_\delta(Y)+|N\setminus\{u\}|$. Consequently, if $B$ is a coordinate set with $\dim\pi_B(V_u)-\mathrm{MST}_\delta(Y)-|N\setminus\{u\}|\ge2$, some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $u$ and every element of $N$.

## Description

The cluster Pauli of S36780(d) pays the star $\sum_i(\delta(u,u_i)+1)$; this lemma pays the spanning tree. Proof: list $Y$ along a minimum spanning tree rooted at $u$; intersecting $L_u$ successively with $L_{y_i}$ costs at most $\delta(y_i,\mathrm{parent})$ each, because the running intersection already lies in the parent's Lagrangian; then one sign character per element of $N$ (S36330 Lemma A(a)); the $X$-part map $\mathrm{Stab}(u)\to V_u$ is onto, and a subspace of $\mathbb F_2^B$ of dimension $\ge2$ has a vector of weight $\ge2$. With the R5 move S35821 a block Pauli fixing $k+1$ terms of an optimal decomposition of $W_a\otimes W_b$ gives $\gamma(a,b)\ge k+1+\gamma(a-2,b)$. Used for budgets in S37382 and for the clusters of S37384, where a set of $k$ terms with consecutive steps $O(H)$ costs $O(kH\log k)$ in the tree but $\Theta(k^2H)$ in the star.

## Evidence

`attacks/round56-milestone/04-many-centres.md`, Section 1.4 (Lemma P).

## History

- 2026-11-23 created in round 56 by line 04 (many centres).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md (fixes listed there).
